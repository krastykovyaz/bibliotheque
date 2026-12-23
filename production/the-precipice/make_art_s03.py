#!/usr/bin/env python3
"""The Precipice, segment 03: chapters 2.VII - 2.XVI (Kozlov's, the arbour, the tea, the yard, the cliff, Mark at night, the supper, dawn, Vera)."""
import os, json, sys, math
sys.dont_write_bytecode = True
import artlib
from artlib import *
from chars import *

# ------------------------------------------------------------ helpers
def sky(top, bot, h=620):
    return vgrad(0, 0, W, h, top, bot)

def bookshelf(x, y, w, h, seed=1):
    r = R(seed)
    b = rect(x, y, w, h, "#3a2418", 4)
    rows = 5
    rh = h / rows
    for i in range(rows):
        yy = y + i * rh
        b += rect(x, yy + rh - 8, w, 8, "#24150e")
        xx = x + 8
        while xx < x + w - 16:
            bw = r.uniform(12, 26); bh = r.uniform(rh * .55, rh - 14)
            b += rect(xx, yy + rh - 8 - bh, bw, bh, r.choice(["#7a3a2a", "#4a5a40", "#8a6a3a", "#3a4a6a", "#a8482a", "#5a4a3a"]), 2)
            xx += bw + 2
    return b

def papers(x, y, s=1.0):
    return g(rect(-60, -8, 120, 10, "#efe6d2", 2) + rect(-50, -16, 100, 10, "#e2d8c0", 2) + rect(-30, -22, 60, 8, "#f4efe2", 2), x, y, s)

def books_stack(x, y, s=1.0):
    return g(rect(-40, -16, 80, 16, "#7a3a2a", 2) + rect(-34, -32, 70, 16, "#3a4a6a", 2) + rect(-38, -46, 74, 14, "#8a6a3a", 2), x, y, s)

def fence(y, x0=0, x1=W, h=170, col="#6a5a46", step=44):
    b = rect(x0, y - h * .72, x1 - x0, 12, "#4a3c2c") + rect(x0, y - h * .3, x1 - x0, 12, "#4a3c2c")
    for x in range(x0, x1, step):
        b += path(f"M{x} {y} L{x} {y-h} L{x+17} {y-h-14} L{x+34} {y-h} L{x+34} {y} Z", col)
    return b

def bench(x, y, w=300, col="#4a3626"):
    return rect(x - w / 2, y - 96, w, 14, col, 3) + rect(x - w / 2 + 16, y - 82, 14, 82, col) + rect(x + w / 2 - 30, y - 82, 14, 82, col) + \
        rect(x - w / 2, y - 190, w, 12, col, 3) + rect(x - w / 2 + 20, y - 182, 12, 90, col) + rect(x + w / 2 - 32, y - 182, 12, 90, col)

def volga(y0, y1, c1="#7aa0b8", c2="#4a6c88", bank="#6a7a50"):
    b = vgrad(0, y0, W, y1 - y0, c1, c2)
    r = R(21)
    for _ in range(26):
        x, y = r.uniform(0, W), r.uniform(y0 + 10, y1 - 6)
        b += line(x, y, x + r.uniform(40, 130), y, "#ffffff", 3, op(f"{r.uniform(.12, .35):.2f}"))
    return b

def window_lit(x, y, w=110, h=130):
    return rect(x, y, w, h, "#ffc873") + line(x + w / 2, y, x + w / 2, y + h, "#3a2a1a", 6) + line(x, y + h / 2, x + w, y + h / 2, "#3a2a1a", 6) + rect(x - 6, y - 6, w + 12, 8, "#2a1a14") + glow(x + w / 2, y + h / 2, 260, "#ffc873", .45)

# ------------------------------------------------------------ pictures
def kozlov_study():
    b = wall("#8a6a4a", "#7a5a3a", "#4a3022", 640, 4)
    b += bookshelf(40, 120, 330, 480, 3) + bookshelf(1230, 120, 330, 480, 5)
    b += window(520, 150, 560, 340, ("#a8c6dc", "#e0e6e0"), rain=False, seed=7, curtain=None)
    b += rug(800, 800, 520, "#5a3a3a")
    b += table(800, 560, 380, 200, "#6a4a30") + papers(740, 566, 1.1) + books_stack(900, 566, 1.0) + cup(840, 560, 1.0)
    b += glow(800, 400, 700, "#ffe0a0", .22)
    b += kozlov(560, 800, 1.9, 1, arm=[(30, 40), (50, 0)], arm2=[(30, 40), (50, 0)]) if False else ""
    b += raisky(430, 800, 1.9, 1)
    b += kozlov(640, 800, 1.9, -1)
    b += ulyana(1180, 800, 1.9, -1)
    return b

def arbour():
    b = sky("#a8cce0", "#e6ecd8", 560) + hill(520, "#6a8a58", 4, 20) + hill(580, "#587a48", 6, 16)
    b += rect(0, 560, W, 340, "#5a7a42") + tufts(2, 600, 880, 90, "#3c5a2c")
    b += tree(160, 640, 480, seed=3) + tree(1450, 650, 520, seed=8) + tree(1320, 600, 380, seed=9, leaf=("#4f6a3a", "#5e7a44", "#3c5632"))
    # arbour: posts, lattice roof
    for x in (330, 1270):
        b += rect(x - 14, 150, 28, 600, "#5a4430")
    b += path("M290 170 L800 40 L1310 170 L1310 200 L290 200 Z", "#6e5a40") + rect(290, 196, 1020, 20, "#3e2e20")
    for x in range(340, 1260, 70):
        b += line(x, 216, x, 300, "#6e5a40", 8)
    b += rect(330, 500, 940, 14, "#4a3626") 
    b += rect(330, 740, 940, 160, "#7a6a50", 0, op(.55))
    b += table(800, 640, 380, 140, "#c9b88a") + books_stack(700, 646, .9) + samovar(930, 650, .7) + cup(820, 640, .8)
    b += rect(410, 622, 140, 14, "#4a3626", 3) + rect(424, 636, 14, 154, "#4a3626") + rect(522, 636, 14, 154, "#4a3626")
    b += kozlov(480, 790, 1.7, 1, sit=True, seat=None) if False else kozlov(480, 790, 1.7, 1, sit=True)
    b += raisky(1050, 800, 1.8, -1)
    return b

def evening_tea():
    b = sky("#e0a070", "#8a6a8a", 600) + hill(520, "#4a5a50", 5, 20) + hill(590, "#3a4a3e", 7, 14)
    b += rect(0, 600, W, 300, "#3f5238") + tufts(4, 640, 880, 80, "#2c3e26")
    b += tree(140, 650, 520, seed=2, leaf=("#34482c", "#425a34", "#2c3e26")) + tree(1480, 640, 480, seed=6, leaf=("#34482c", "#425a34", "#2c3e26"))
    b += rect(260, 120, 1080, 440, "#c9b88a") + rect(240, 100, 1120, 40, "#6a4a38")
    for x in range(260, 1340, 80):
        b += rect(x, 140, 14, 420, "#a8946a")
    b += rect(260, 560, 1080, 340, "#8a7050") + rect(260, 560, 1080, 14, "#5a4630")
    for cx in (430, 560, 800, 1130):
        b += rect(cx - 50, 690, 100, 12, "#4a3626", 3) + rect(cx - 44, 702, 10, 190, "#4a3626") + rect(cx + 34, 702, 10, 190, "#4a3626")
    b += tatiana(430, 880, 1.7, 1, sit=True)
    b += tit(1130, 880, 1.65, -1, sit=True)
    b += marfinka(560, 884, 1.5, 1, sit=True)
    b += raisky(800, 890, 1.55, 1, sit=True)
    b += table(800, 700, 560, 150, "#efe6d2") + samovar(690, 704, .9) + cup(840, 700, .8) + cup(930, 706, .8) + plate(1010, 702, "#b8602c", .8)
    b += lamp(560, 706, .7) + glow(800, 560, 700, "#ffc873", .25)
    b += polina(1300, 880, 1.6, -1)
    return b

def yard():
    b = sky("#b4d4e8", "#f0e8cc", 520) + rect(0, 480, W, 420, "#9a8a62") + tufts(11, 700, 880, 50, "#6a7a44")
    # long outbuildings
    b += rect(0, 220, 700, 300, "#8a6a48") + path("M-30 230 L350 90 L730 230 Z", "#5a4838")
    for x in range(20, 700, 56):
        b += line(x, 230, x, 520, "#00000022", 3)
    b += rect(80, 300, 130, 140, "#ffb060") + glow(145, 370, 220, "#ff9a3c", .5) + rect(260, 330, 120, 190, "#3a2a20") + rect(440, 300, 120, 150, "#4a3a2c")
    b += rect(1000, 260, 600, 260, "#a8885a") + path("M970 270 L1300 130 L1630 270 Z", "#4a5a40")
    b += rect(1060, 330, 180, 190, "#2e2018") + rect(1300, 340, 80, 90, "#4a4450") + rect(1440, 340, 80, 90, "#4a4450")
    b += tree(840, 540, 420, seed=4)
    # cart and horse
    b += rect(1180, 690, 240, 60, "#6a4a30", 6) + circ(1220, 770, 46, "#3a2a1c") + circ(1220, 770, 20, "#8a6a40") + circ(1380, 770, 46, "#3a2a1c") + circ(1380, 770, 20, "#8a6a40")
    b += line(1420, 710, 1470, 690, "#4a3626", 10)
    b += horse(1530, 830, .62, -1)
    b += marina(200, 850, 1.55, 1)
    b += egorka(470, 850, 1.4, 1)
    b += peasant(1070, 850, 1.5, -1)
    b += raisky(680, 870, 1.8, 1) + marfinka(850, 870, 1.65, -1)
    return b

def cliff_bench():
    b = sky("#8cc0e4", "#f0e8c8", 480) + glow(1200, 160, 520, "#fff0b0", .5)
    b += hill(430, "#8aa06a", 3, 14) + volga(450, 600) + path("M0 600 L1600 600 L1600 520 Q800 500 0 530 Z", "#6a8a54", None, 0, op(.9))
    b += hill(660, "#5a7a42", 9, 12) + rect(0, 700, W, 200, "#4a6a34") + tufts(6, 720, 880, 90, "#2f4a24")
    # cliff edge with bushes
    b += path("M0 640 C300 620 700 650 1000 640 C1300 630 1500 660 1600 640 L1600 720 L0 720 Z", "#5f7e48")
    for x, h in ((120, 120), (420, 90), (1180, 110), (1520, 130)):
        b += ell(x, 650, h * .7, h * .5, "#3c5a2c") + ell(x + 40, 640, h * .5, h * .4, "#4a6a38")
    b += tree(1330, 760, 640, seed=12, leaf=("#3f5a34", "#4e6a3a", "#33482c")) + glow(1330, 300, 400, "#bcd890", .2)
    b += bench(740, 850, 360)
    b += marfinka(640, 852, 1.55, 1, sit=True)
    b += raisky(880, 852, 1.6, -1, sit=True)
    return b

def night_fence():
    b = sky("#0e1a34", "#2c3e60", 700) + glow(1250, 150, 360, "#cfe0ff", .55) + circ(1250, 150, 54, "#f4f0e0")
    r = R(2)
    for _ in range(60):
        b += circ(r.uniform(0, 1100), r.uniform(0, 340), r.uniform(1, 2.4), "#f6f2e0", op(f"{r.uniform(.3, .9):.2f}"))
    b += hill(560, "#14202c", 4, 22) + rect(0, 620, W, 280, "#16241f")
    # small house with lit window
    b += rect(980, 340, 540, 320, "#3a3a46") + path("M950 350 L1250 220 L1550 350 Z", "#22202a") + window_lit(1100, 430, 130, 150) + rect(1340, 470, 100, 190, "#201a22")
    b += tree(300, 700, 520, seed=14, leaf=("#16301e", "#1e3a26", "#10261a")) + tree(120, 700, 380, seed=15, leaf=("#16301e", "#1e3a26", "#10261a"))
    # fence in foreground
    b += rect(0, 700, W, 200, "#10181a")
    b += raisky(430, 760, 1.5, 1)
    b += fence(780, 0, 1600, 170, "#2a2c30")
    b += mark(800, 625, 1.3, 1)
    return b

def supper():
    b = wall("#6a5a50", "#5a4a42", "#3a2418", 620, 5)
    b += window(1160, 130, 300, 400, ("#101a30", "#1c2a48"), rain=False, seed=3, curtain="#6e2a34", garden=False)
    b += rug(800, 830, 640, "#5a2a2c")
    b += table(780, 590, 760, 230, "#e9e2d0")
    b += plate(520, 596, "#d8a060", .9) + plate(1020, 596, "#d8a060", .9)
    # sterlet platter
    b += ell(780, 590, 130, 22, "#dfe3ea") + path("M680 580 C730 546 840 546 890 580 C840 598 730 598 680 580 Z", "#c89458") + path("M890 580 L920 566 L920 596 Z", "#c89458")
    # punch bowl with blue flame
    b += glow(650, 540, 200, "#6ea8ff", .5) + ell(650, 596, 56, 14, "#c0c8d4") + path("M596 570 C600 606 700 606 704 570 Z", "#d0d6e0") + ell(650, 570, 54, 10, "#4a2a18")
    for dx, hh in ((-24, 40), (-6, 62), (14, 48), (30, 30)):
        b += path(f"M{650+dx-8} 568 C{650+dx-8} {568-hh*.6} {650+dx} {568-hh*.7} {650+dx} {568-hh} C{650+dx+8} {568-hh*.6} {650+dx+9} {568-hh*.3} {650+dx+8} 568 Z", "#7ab4ff", None, 0, op(.85))
    b += lamp(930, 590, .8) + glow(780, 400, 800, "#ffc873", .25)
    b += mark(380, 880, 1.8, 1, sit=True)
    b += raisky(1180, 880, 1.8, -1, sit=True)
    b += marina(1440, 880, 1.7, -1)
    return b

def dawn_cliff():
    b = sky("#5a7aa8", "#f4c890", 560) + glow(980, 470, 700, "#ffd890", .6) + circ(980, 500, 70, "#ffe8b0", op(.9))
    b += hill(520, "#7a8a9a", 4, 18)
    b += volga(540, 700, "#f0c898", "#8aa0b8")
    b += rect(0, 540, W, 20, "#ffffff", 0, op(.15))
    b += path("M0 700 C400 680 900 710 1300 690 C1450 680 1550 690 1600 700 L1600 900 L0 900 Z", "#4a6a38")
    b += tufts(9, 740, 880, 100, "#32502a")
    b += tree(1400, 860, 640, seed=20, leaf=("#3f5a34", "#4e6a3a", "#33482c")) + tree(140, 860, 560, seed=22, leaf=("#3f5a34", "#4e6a3a", "#33482c"))
    # tiny figure of Mark far below on the shore
    b += mark(700, 690, .22, 1)
    # Raisky seen from behind at the edge
    b += raisky(900, 870, 1.2, 1)
    return b

def vera_window():
    b = wall("#b0a088", "#a09078", "#5a4030", 650, 6)
    b += window(480, 100, 640, 440, ("#a8cce4", "#e8e4cc"), rain=False, seed=8, curtain="#4a5a54", garden=True)
    # Volga strip within window
    b += rect(496, 360, 608, 60, "#7aa0b8", 0, op(.8))
    b += rug(800, 840, 560, "#3a4a46")
    b += table(1300, 600, 300, 160, "#6a4a30") + papers(1260, 606, 1.0) + books_stack(1360, 606, .9)
    b += rect(100, 300, 160, 330, "#4a3626", 4) + rect(112, 312, 136, 306, "#5a4636")  # cupboard
    b += glow(800, 320, 600, "#fff4d0", .2)
    b += vera(660, 860, 1.9, 1, arm=[(20, 50), (70, 20)])
    b += raisky(1050, 870, 1.8, -1)
    return b

ITEMS = [
    dict(name="s03_kozlov_study", fn=kozlov_study, part="2.VII", para=5, alt="Raisky embraces his old friend Leonti Kozlov in a cluttered study full of books while Kozlov's quick little wife Ulenka comes in from the garden.",
         fig={"caption": "Kozlov's study and Ulenka", "caption_ru": "Кабинет Козлова и Уленька"}, art_part=False),
    dict(name="s03_kozlov_arbour", fn=arbour, part="2.VIII", para=1, alt="In a garden arbour after dinner, shabby Kozlov sits with his books while Raisky stands over him, urging him to want more from life.",
         fig={"caption": "Raisky and Kozlov in the arbour", "caption_ru": "Райский и Козлов в беседке"}, art_part=False),
    dict(name="s03_evening_tea", fn=evening_tea, part="2.IX", para=125, alt="At dusk the family and guests take tea around a samovar on the garden veranda: the grandmother, old Tit Nikonych, Polina Karpovna, Marfenka and Raisky.",
         fig={"caption": "Evening tea on the veranda", "caption_ru": "Вечерний чай на крыльце"}, art_part=False),
    dict(name="s03_manor_yard", fn=yard, part="2.XII", para=2, alt="Raisky and Marfenka walk through the busy back yard of the estate: a kitchen glowing, a cart and horse, the maid, the house boy and a peasant.",
         fig={"caption": "The back yard of the estate", "caption_ru": "Задний двор усадьбы"}, art_part=False),
    dict(name="s03_cliff_bench", fn=cliff_bench, part="2.XIII", para=139, alt="Raisky and Marfenka sit together on a bench on the cliff above the Volga on a bright summer day, a wide river and far bank behind them.",
         fig={"caption": "Raisky and Marfenka above the Volga", "caption_ru": "Райский и Марфенька над Волгой"}, art_part=False),
    dict(name="s03_night_fence", fn=night_fence, part="2.XIV", para=4, alt="On a moonlit night a dark figure climbs over a fence towards the lit window of Kozlov's small house while Raisky watches from the shadows.",
         fig={"caption": "Mark at Kozlov's fence", "caption_ru": "Марк у забора Козлова"}, art_part=False),
    dict(name="s03_night_supper", fn=supper, part="2.XV", para=3, alt="Late at night Mark and Raisky sit at a lamplit table with a sterlet and a bowl of blue-flamed punch while Marina serves them.",
         fig={"caption": "Midnight supper with Mark", "caption_ru": "Ночной ужин с Марком"}, art_part=False),
    dict(name="s03_dawn_cliff", fn=dawn_cliff, part="2.XVI", para=4, alt="At sunrise Raisky stands on the cliff above the misty Volga and watches Mark, a tiny figure, walking away along the shore.",
         fig={"caption": "Dawn on the cliff", "caption_ru": "Рассвет на обрыве"}, art_part=False),
    dict(name="s03_vera_window", fn=vera_window, part="2.XVI", para=111, alt="In the old house Vera stands at the window looking at the Volga, the cliff and the garden she loves, while Raisky stands behind her, questioning.",
         fig={"caption": "Raisky meets Vera", "caption_ru": "Райский и Вера"}, art_part=False),
]

if __name__ == "__main__":
    os.makedirs("art", exist_ok=True); meta = []
    for it in ITEMS:
        artlib._ids[0] = 0; open(f"art/{it['name']}.svg", "w").write(svg(it['fn']()))
        meta.append({k: v for k, v in it.items() if k != "fn"})
    json.dump(meta, open("art_meta_s03.json", "w"), ensure_ascii=False, indent=1)

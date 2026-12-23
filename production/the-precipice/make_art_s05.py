#!/usr/bin/env python3
"""The Precipice, segment 05: chapters 3.VI - 3.XVIII."""
import os, json, sys, math
sys.dont_write_bytecode = True
import artlib
from artlib import *
from chars import *

# ---------------------------------------------------------------- helpers
def bush(x, y, s=1.0, cols=("#2f4a2c", "#3b5a34", "#26402a"), seed=1):
    r = R(seed); b = ""
    for _ in range(9):
        b += ell(x + r.uniform(-60, 60) * s, y - r.uniform(10, 60) * s, r.uniform(30, 52) * s, r.uniform(22, 38) * s, r.choice(cols))
    return b

def stars(seed, n, y1=400):
    r = R(seed)
    return "".join(circ(r.uniform(0, W), r.uniform(0, y1), r.uniform(1, 2.4), "#f4efe2", op(f"{r.uniform(.4, .95):.2f}")) for _ in range(n))

def moon(x, y, r=46, col="#f1e8c4"):
    return glow(x, y, r * 5, "#cfd8f0", .35) + circ(x, y, r, col)

def bolt(x, y, seed=3, n=7, step=62):
    r = R(seed); pts = [(x, y)]
    for _ in range(n): pts.append((pts[-1][0] + r.uniform(-34, 34), pts[-1][1] + step))
    d = "M" + " L".join(f"{a:.0f} {b:.0f}" for a, b in pts)
    return path(d, "none", "#fffbe8", 7) + path(d, "none", "#ffffff", 3) + glow(pts[len(pts) // 2][0], pts[len(pts) // 2][1], 260, "#e8eeff", .5)

def bookshelf(x, y, w, h, seed=2):
    r = R(seed); b = rect(x, y, w, h, "#3a261a", 4)
    rows = 4; rh = h / rows
    for k in range(rows):
        b += rect(x + 8, y + (k + 1) * rh - 10, w - 16, 8, "#241610")
        xx = x + 14
        while xx < x + w - 40:
            bw = r.uniform(14, 28); bh = r.uniform(rh * .5, rh - 22)
            b += rect(xx, y + (k + 1) * rh - 10 - bh, bw, bh, r.choice(["#6a3a30", "#3a4a5a", "#7a6a3a", "#4a5a3a", "#5a4048"]), 2)
            xx += bw + 3
    return b

def armchair(x, y, col="#5a3a3a", s=1.0):
    b = rect(-70, -150, 140, 150, col, 22) + rect(-90, -90, 40, 90, col, 14) + rect(50, -90, 40, 90, col, 14) + rect(-56, -80, 112, 50, "#00000022", 10)
    b += rect(-80, -10, 12, 10, "#2a1a14") + rect(68, -10, 12, 10, "#2a1a14")
    return g(b, x, y, s)

def shawl_book(x, y, s=1.0, col="#6a2a2e"):
    return g(rect(-40, -10, 80, 16, col, 3) + rect(-36, -16, 72, 10, "#e8e0c8", 2) + line(-36, -12, 36, -12, "#b8a880", 2), x, y, s)

def keys(x, y, s=1.0):
    return g(path("M0 0 C-8 -14 8 -14 0 0", "none", "#b58a42", 5) + "".join(circ(k * 14, 10, 8, "none", 'stroke="#b58a42" stroke-width="4"') + line(k * 14, 18, k * 14, 40, "#b58a42", 4) for k in (-1, 0, 1)), x, y, s)

def arbour(x, y, s=1.0, col="#6a5a44"):
    b = rect(-70, -110, 10, 110, col) + rect(60, -110, 10, 110, col) + rect(-70, -112, 140, 8, col)
    b += path("M-90 -110 L0 -190 L90 -110 Z", "#4a3a2c") + rect(-60, -50, 120, 8, col)
    return g(b, x, y, s)

def sofa(x, y, w=300, col="#5a4a3a", s=1.0):
    b = rect(-w / 2, -150, w, 100, col, 18) + rect(-w / 2 - 20, -110, 36, 80, col, 14) + rect(w / 2 - 16, -110, 36, 80, col, 14) + rect(-w / 2, -80, w, 50, "#00000022", 10)
    b += rect(-w / 2 + 10, -50, 14, 50, "#2a1a14") + rect(w / 2 - 24, -50, 14, 50, "#2a1a14")
    return g(b, x, y, s)

# ---------------------------------------------------------------- 1. dusk on the slope of the Precipice
def dusk_thicket():
    b = vgrad(0, 0, W, 560, "#3a3a5e", "#a8607a", "#f0b878")
    b += glow(1100, 470, 520, "#ffd58a", .5)
    b += hill(430, "#5a4a62", 4, 20) + hill(480, "#463e54", 7, 16)
    b += rect(0, 520, W, 40, "#7a8aa6", 0, op(.7)) + line(0, 530, W, 530, "#d8a67a", 3, op(.5))   # the Volga far below
    b += path("M0 560 C300 540 700 590 1100 640 C1400 680 1600 700 1600 700 L1600 900 L0 900 Z", "#2a3a2c")
    b += hill(640, "#233424", 11, 22) + vgrad(0, 700, W, 200, "#1f2e22", "#0f1a12")
    r = R(5)
    for k in range(18):
        b += bush(r.uniform(-20, 1620), r.uniform(640, 880), r.uniform(1.0, 1.9), seed=k + 20)
    b += tree(150, 900, 700, seed=3) + tree(1500, 900, 760, seed=9) + tree(1330, 880, 560, seed=13)
    b += vera(760, 800, 1.35, -1, dress="#2f3a3a", arm=[(10, 56), (20, 100)])
    b += glow(760, 640, 160, "#ffd8a0", .18)
    b += raisky(1010, 830, 1.5, -1, arm=[(30, 50), (50, 20)])
    b += tufts(8, 760, 900, 40, "#3d5a34")
    return b

# ---------------------------------------------------------------- 2. Vera at her window
def vera_window():
    b = wall("#8a8a72", "#7a7a62", "#4a3220", 650)
    b += window(560, 110, 480, 380, sky=("#9fb4c8", "#e8dcc0"), rain=False, curtain="#4a5a54")
    b += glow(800, 300, 600, "#ffe8b0", .25)
    b += bookshelf(120, 150, 280, 420, 4)
    b += rug(800, 800, 640, "#4a5a54")
    b += table(1290, 570, 260, 180, "#d8d0b8")
    b += shawl_book(1250, 568, 1.2, "#4a5a54")
    b += cup(1340, 566, 1.0)
    b += rect(1190, 380, 200, 100, "#a89870", 3) + path("M1190 380 L1290 330 L1390 380", "none", "#6a5a42", 6)
    b += vera(800, 780, 1.95, -1, arm=[(26, 56), (50, 10)], arm2=[(-10, 60), (-4, 110)])
    b += raisky(300, 850, 1.65, 1, arm=[(30, 56), (52, 26)])
    b += glow(800, 300, 340, "#fff0c8", .22)
    return b

# ---------------------------------------------------------------- 3. Mark at night, Raisky's room
def mark_night():
    b = wall("#3a3030", "#463838", "#2a1c14", 650)
    b += window(1180, 130, 220, 340, sky=("#0e1424", "#1c2a44"), rain=False, garden=False, curtain="#4a2a30")
    b += stars(3, 10, 0) + circ(1250, 180, 20, "#f1e8c4", op(.9))
    b += frame(260, 150, 190, 250, "#3a4a50") + rect(520, 130, 150, 260, "#2a2024", 4) + circ(595, 260, 68, "#5a6a7a", op(.55))   # a mirror
    b += rug(760, 810, 640, "#4a2a2e")
    b += table(780, 540, 420, 200, "#6a4a30")
    # stack of books on the table
    for k, (col, dx) in enumerate([("#6a3a30", 0), ("#3a4a5a", 8), ("#7a6a3a", -4), ("#4a5a3a", 6)]):
        b += rect(850 + dx, 522 - k * 16, 100, 16, col, 3)
    b += rect(700, 524, 90, 8, "#e8e0c8", 2)
    b += candle(740, 530, 1.4) + glow(780, 500, 520, "#ffc873", .38)
    b += mark(1000, 830, 1.8, -1, sit=True, seat="#4a2e1c", arm=[(30, 40), (40, 20)])
    b += raisky(500, 840, 1.75, 1, arm=[(30, 50), (50, 30)])
    return b

# ---------------------------------------------------------------- 4. the grandmother's study
def grandmother_study():
    b = wall("#b49a6a", "#a68a5a", "#5a3a22", 650)
    b += window(1150, 120, 280, 340, sky=("#9fc0d8", "#e6e8d4"), rain=False, curtain="#6a3a34")
    b += bookshelf(120, 140, 300, 440, 6)
    b += frame(560, 130, 170, 220, "#5a6a4a")
    b += glow(1250, 280, 520, "#fff0c0", .28)
    b += rug(800, 810, 640, "#6a3a32")
    # desk with account-books and keys
    b += rect(560, 540, 520, 24, "#4a2e1c", 4) + rect(580, 564, 20, 180, "#3a2416") + rect(1040, 564, 20, 180, "#3a2416") + rect(600, 564, 440, 60, "#3a2416")
    b += rect(640, 500, 150, 40, "#7a2a2a", 3) + rect(660, 478, 150, 24, "#2a3a5a", 3) + rect(820, 514, 90, 26, "#e8e0c8", 2)
    b += keys(980, 520, 1.3) + candle(930, 540, .9)
    b += tatiana(560, 830, 1.9, 1, sit=True, seat="#4a2e1c", arm=[(34, 40), (62, 14)])
    b += raisky(1260, 860, 1.75, -1, arm=[(26, 52), (40, 30)])
    return b

# ---------------------------------------------------------------- 5. the storm on the Precipice
def storm_precipice():
    b = vgrad(0, 0, W, 900, "#10131e", "#2a3040", "#4a5262")
    r = R(2)
    for k in range(14):
        b += ell(r.uniform(0, W), r.uniform(20, 300), r.uniform(150, 280), r.uniform(40, 80), r.choice(["#1c2030", "#2a2e3e", "#161a28"]), op(".8"))
    b += bolt(1020, 20, 4, 8, 58) + glow(1000, 260, 520, "#dfe8ff", .25)
    b += hill(560, "#1a2a24", 5, 20) + vgrad(0, 640, W, 260, "#18261e", "#0a120e")
    b += arbour(420, 770, 2.2, "#4a4034")
    # bent trees
    for xx, hh, sd in ((130, 760, 3), (1470, 820, 6), (1260, 640, 9), (260, 600, 4)):
        b += g(tree(0, 0, hh, trunk="#1a1410", leaf=("#1f3224", "#2a4030", "#16261c"), seed=sd), xx, 900, 1, 1, 'transform="skewX(-8)"') if False else tree(xx, 900, hh, trunk="#1a1410", leaf=("#1f3224", "#2a4030", "#16261c"), seed=sd)
    b += bush(700, 840, 2.0, ("#1c3022", "#26402c", "#142418"), 31) + bush(1000, 880, 2.2, ("#1c3022", "#26402c", "#142418"), 32) + bush(1220, 830, 1.8, ("#1c3022", "#26402c", "#142418"), 33)
    b += raisky(860, 800, 1.1, -1, coat="#4a4e5c", arm=[(26, 40), (34, 4)])
    b += rain(7, 260, .5, "#c8d4e6") + rain(8, 120, .3, "#e8eef6")
    return b

# ---------------------------------------------------------------- 6. Vera calm in the lime alley
def vera_garden():
    b = vgrad(0, 0, W, 520, "#9cc4dc", "#dfe8d0")
    b += glow(800, 220, 520, "#fff4c8", .5)
    b += rect(0, 520, W, 380, "#5a7a42") + path("M640 520 L960 520 L1260 900 L340 900 Z", "#c8b284")
    for k in range(7):
        t = k / 6.0
        y = 520 + 380 * t * t * 1.0
        sc = .35 + 1.5 * t * t + .1
        b += tree(800 - (170 + 560 * t * t + 40 * t), y + 20, 120 + 640 * t * t + 180 * t, seed=k + 3) + tree(800 + (170 + 560 * t * t + 40 * t), y + 20, 120 + 640 * t * t + 180 * t, seed=k + 12)
    b += vera(790, 700, 1.15, 1, arm=[(10, 56), (14, 100)])
    b += glow(790, 560, 130, "#fff4d0", .3)
    # bench with Raisky, small, watching, at the right
    b += rect(1190, 790, 190, 14, "#6a4a30", 3) + rect(1200, 804, 12, 40, "#4a3220") + rect(1360, 804, 12, 40, "#4a3220") + rect(1190, 740, 190, 12, "#6a4a30", 3)
    b += raisky(1260, 806, 1.3, -1, sit=True)
    b += tufts(9, 780, 890, 30, "#3d5a34")
    return b

# ---------------------------------------------------------------- 7. the old moral novel read aloud
def old_book():
    b = wall("#4a3a34", "#54443c", "#2e1e16", 650)
    b += window(1200, 120, 230, 340, sky=("#141c34", "#26304a"), rain=True, curtain="#6a3030", garden=False, seed=9)
    b += frame(240, 140, 170, 230, "#4a5a50")
    b += rug(800, 810, 680, "#5a2a2a")
    b += table(820, 560, 520, 190, "#7a3a38")
    b += lamp(760, 550, 1.3, "#d87040") + glow(800, 480, 640, "#ffc873", .3)
    b += shawl_book(950, 548, 1.2, "#2a3a5a")
    b += rect(1010, 538, 90, 12, "#e8e0c8", 2) + keys(1060, 538, .8)
    b += tatiana(380, 840, 1.85, 1, sit=True, seat="#5a2a2a", arm=[(30, 56), (54, 40)])
    b += marfinka(900, 880, 1.7, -1, sit=True, seat="#3a2418", arm=[(26, 56), (50, 38)])
    b += vera(1290, 720, 1.5, -1, arm=[(20, 56), (24, 100)])
    b += raisky(1480, 850, 1.45, -1, arm=[(16, 56), (26, 100)])
    return b

# ---------------------------------------------------------------- 8. the nightingale grove
def nightingale():
    b = vgrad(0, 0, W, 900, "#0c1228", "#1a2842", "#243a4a")
    b += stars(5, 80, 380) + moon(1180, 160, 44)
    b += hill(520, "#142026", 6, 18) + vgrad(0, 600, W, 300, "#122018", "#08100c")
    # lit window of the manor far away
    b += rect(150, 440, 170, 110, "#2a2a34") + path("M130 440 L235 380 L340 440 Z", "#1a1a26") + rect(190, 470, 36, 44, "#ffc873") + glow(208, 492, 130, "#ffc873", .5)
    for xx, hh, sd in ((100, 760, 2), (480, 640, 5), (1480, 780, 8), (1250, 600, 11), (700, 520, 14)):
        b += tree(xx, 880 if hh > 600 else 700, hh, trunk="#0e0c0a", leaf=("#16281e", "#1e3426", "#10201a"), seed=sd)
    # nightingale on a branch
    b += path("M780 330 C900 300 1000 340 1120 310", "none", "#0e0c0a", 10)
    b += g(ell(0, 0, 22, 14, "#3a2e26") + circ(-20, -8, 9, "#3a2e26") + path("M-30 -8 L-40 -5 L-30 -3 Z", "#6a4a2a") + path("M18 2 L44 14 L16 8 Z", "#2a201a") + glow(0, -20, 70, "#cfe0ff", .14), 960, 318, 1.5)
    b += glow(1180, 640, 380, "#cfd8f0", .1)
    b += vikentev(780, 840, 1.55, 1, coat="#6a6a78", arm=[(30, 44), (52, 22)])
    b += marfinka(960, 836, 1.5, -1, dress="#cdb6bc", arm=[(10, 56), (-4, 96)], arm2=[(-12, 56), (6, 92)])
    b += tufts(4, 760, 890, 30, "#2a4630")
    return b

# ---------------------------------------------------------------- 9. Marya Egorovna comes to the grandmother
def marya_egorovna():
    b = wall("#b8a47c", "#a89468", "#5a3a22", 650)
    b += window(1170, 120, 270, 340, sky=("#a8c8dc", "#ece6cc"), rain=False, curtain="#7a3a3a")
    b += frame(200, 130, 170, 220, "#5a6a4a") + frame(430, 150, 140, 190, "#6a5a4a")
    b += glow(1300, 280, 500, "#fff0c0", .25)
    b += rug(760, 820, 700, "#6a3a32")
    b += sofa(470, 700, 340, "#4a5a6a")
    b += table(1010, 580, 250, 150, "#d8d0b8") + samovar(1010, 574, .65)
    # the visitor in finery with fan and yellow gloves
    b += lady(340, 840, 1.9, 1, dress="#a05a74", arm=[(34, 50), (56, 10)], arm2=[(-4, 60), (4, 108)])
    b += path("M385 650 L440 610 L450 660 Z", "#d8c068")
    b += tatiana(820, 850, 1.9, -1, dress="#3a2a42", arm=[(8, 60), (-2, 106)], arm2=[(-8, 60), (4, 106)])
    b += keys(770, 760, 1.0)
    # Marfinka behind the half-open door
    b += rect(1380, 250, 150, 410, "#3a2216") + rect(1396, 270, 118, 380, "#4a2e1e") + marfinka(1440, 660, 1.1, -1, arm=[(10, 56), (14, 96)])
    b += rect(1360, 250, 24, 410, "#241610")
    return b

ITEMS = [
 dict(name="s05_dusk_thicket", fn=dusk_thicket, part="3.VI", para=49, alt="At dusk Raisky meets Vera among the bushes on the slope of the Precipice, the Volga glowing far below.",
      fig={"caption": "Dusk on the Precipice slope", "caption_ru": "Сумерки на склоне обрыва"}, art_part=False),
 dict(name="s05_vera_window", fn=vera_window, part="3.VIII", para=73, alt="In her room Vera stands at the window with her back half turned while Raisky pleads with her.",
      fig={"caption": "Vera at her window", "caption_ru": "Вера у окна"}, art_part=False),
 dict(name="s05_mark_night", fn=mark_night, part="3.IX", para=36, alt="By candlelight Mark sits in Raisky's room, a stack of books on the table, while Raisky stands facing him.",
      fig={"caption": "Mark's night visit", "caption_ru": "Ночной визит Марка"}, art_part=False),
 dict(name="s05_grandmother_study", fn=grandmother_study, part="3.X", para=85, alt="In her study Grandmother sits at the desk with account-books and keys, talking with Raisky about Vera.",
      fig={"caption": "Grandmother and Raisky talk of Vera", "caption_ru": "Бабушка и Райский говорят о Вере"}, art_part=False),
 dict(name="s05_storm_precipice", fn=storm_precipice, part="3.XIII", para=27, alt="In a thunderstorm Raisky, a tiny figure, makes his way through dark bushes toward the arbour at the bottom of the Precipice.",
      fig={"caption": "The storm on the Precipice", "caption_ru": "Гроза на обрыве"}, art_part=False),
 dict(name="s05_vera_garden", fn=vera_garden, part="3.XIV", para=47, alt="Vera walks calmly down the sunlit lime alley, quietly radiant, while Raisky watches from a bench.",
      fig={"caption": "Vera's hidden joy", "caption_ru": "Тайная радость Веры"}, art_part=False),
 dict(name="s05_old_book", fn=old_book, part="3.XV", para=73, alt="On a rainy evening Grandmother, Marfenka, Vera and Raisky gather round the lamp and the old moral book.",
      fig={"caption": "The old moral book", "caption_ru": "Старая назидательная книга"}, art_part=False),
 dict(name="s05_nightingale", fn=nightingale, part="3.XVI", para=49, alt="Marfenka and Vikentev stand in the dark grove under the moon while a nightingale sings on a branch.",
      fig={"caption": "The nightingale grove", "caption_ru": "Соловьиная роща"}, art_part=False),
 dict(name="s05_marya_egorovna", fn=marya_egorovna, part="3.XVIII", para=25, alt="Marya Egorovna in her finery asks Grandmother for Marfenka's hand for her son, while Marfenka peeks from behind a door.",
      fig={"caption": "Marya Egorovna's visit", "caption_ru": "Визит Марьи Егоровны"}, art_part=False),
]

if __name__ == "__main__":
    os.makedirs("art", exist_ok=True); meta = []
    for it in ITEMS:
        artlib._ids[0] = 0; open(f"art/{it['name']}.svg", "w").write(svg(it['fn']()))
        meta.append({k: v for k, v in it.items() if k != "fn"})
    json.dump(meta, open("art_meta_s05.json", "w"), ensure_ascii=False, indent=1)

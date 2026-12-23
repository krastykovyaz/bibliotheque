#!/usr/bin/env python3
"""Demons: pictures d05 (chapters 2.VI, 2.VII, 2.VIII)."""
import os, json, sys
sys.dont_write_bytecode = True
import artlib
from artlib import *
from chars import *


def shelves(x, y, w, h, seed=2):
    r = R(seed)
    b = rect(x, y, w, h, "#3a281c")
    for k in range(4):
        yy = y + k * h / 4
        b += rect(x, yy, w, 12, "#6a4a2c")
        for j in range(int(w // 70)):
            cx = x + 20 + j * 70 + r.uniform(-6, 6)
            b += rect(cx, yy - r.uniform(34, 62), r.uniform(38, 58), 52, r.choice(["#8a7a5a", "#6a5a4a", "#9a6a4a", "#7a8a8a", "#a89870"]), 4) if k > 0 else ""
    return b


def sofa(x, y, w=380, col="#5a2e34"):
    return g(rect(-w / 2, -150, w, 120, col, 22) + rect(-w / 2 - 22, -118, 52, 118, col, 18) + rect(w / 2 - 30, -118, 52, 118, col, 18) + rect(-w / 2 + 20, -60, w - 40, 56, "#6e3a40", 14), x, y, 1, 1)


def floor_(y, c1, c2): return vgrad(0, y, W, H - y, c1, c2)


def shpigulin():
    b = vgrad(0, 0, W, 560, "#9aa59a", "#d8d2b8")
    b += hill(470, "#7a8a74", 4, 18) + floor_(560, "#6a6250", "#3a3428")
    # factory buildings
    b += rect(80, 250, 620, 320, "#8a4a38") + path("M60 252 L390 170 L720 252 Z", "#4a3a34")
    for i in range(8):
        b += rect(110 + i * 72, 330, 36, 70, "#2a2a30") + rect(110 + i * 72, 440, 36, 70, "#2a2a30")
    b += rect(900, 200, 56, 370, "#7a3e30") + rect(890, 190, 76, 18, "#4a2a24") + rect(1160, 280, 330, 290, "#9a5a42") + path("M1140 282 L1325 216 L1510 282 Z", "#4a3a34")
    b += rect(1240, 360, 60, 80, "#2a2a30")
    b += ell(930, 150, 60, 24, "#c8c8c0", op(.4)) + ell(990, 110, 80, 26, "#c8c8c0", op(.3))
    # gate and fence
    b += rect(0, 500, W, 18, "#4a3a2a") + "".join(rect(x, 470, 12, 70, "#5a4630") for x in range(0, W, 46))
    b += rect(740, 430, 20, 130, "#2a1a14") + rect(840, 430, 20, 130, "#2a1a14") + rect(740, 420, 120, 16, "#2a1a14")
    # paper bundle on the ground, cart
    b += rect(780, 610, 70, 42, "#e8e2cc", 3, op(.95)) + line(780, 631, 850, 631, "#9a8a6a", 3)
    b += tufts(3, 590, 880, 40, "#4a5a3a")
    # workers
    for i, (x, y, s) in enumerate(((330, 700, 1.0), (430, 730, 1.05), (520, 690, .95), (1000, 720, 1.0), (1090, 750, 1.05), (1190, 700, .95), (260, 760, 1.1))):
        b += peasant(x, y, s, 1 if x < 800 else -1, coat=["#6a6258", "#7a5a44", "#4a5a60"][i % 3])
    b += baba(1280, 740, 1.0, -1)
    b += servant(660, 700, 1.0, 1, coat="#3a3a2a")
    return b


def lembke_study():
    b = wall("#56654f", "#4c5a46", "#4a3020", 640)
    b += window(1180, 130, 280, 330, sky=("#aab4be", "#d4d8d2"), rain=False, garden=False, curtain="#7a4a34")
    b += shelves(90, 150, 260, 420, 5) + frame(520, 190, 180, 230)
    b += rug(760, 800, 620)
    # desk
    b += rect(520, 560, 520, 28, "#5a3a22", 4) + rect(540, 588, 480, 120, "#4a2e1c") + rect(550, 600, 20, 100, "#2a1a10") + rect(980, 600, 20, 100, "#2a1a10")
    b += rect(620, 540, 130, 20, "#d8d2c0", 2) + rect(660, 522, 130, 22, "#e8e2cc", 2, 'transform="rotate(-4 700 530)"') + rect(850, 530, 90, 30, "#2a2430", 3)
    b += path("M690 540 q40 -30 90 -4 l-6 20 l-84 0 Z", "#b8c8e0")
    b += lamp(960, 548, .7, "#4a6a4a")
    b += lembke(430, 800, 1.55, 1, arm=[(30, 60), (70, 40)])
    b += pyotr(1090, 800, 1.45, -1, arm=[(-30, 60), (-80, 60)])
    b += servant(1490, 820, 1.2, -1, coat="#3a3a40")
    return b


def karmazinov_lunch():
    b = wall("#c8b88a", "#bfae80", "#7a5a3a", 640)
    b += window(1120, 120, 330, 360, sky=("#bcd0e0", "#f0ead0"), rain=False, garden=True, curtain="#b0a070")
    b += frame(160, 150, 240, 300, "#6a7a6a") + frame(450, 190, 170, 220, "#7a6a5a")
    b += rug(800, 800, 640, "#8a5a3a")
    b += sofa(300, 700, 380, "#7a4a3a")
    # table
    b += table(820, 580, 520, 210, "#f4efe0")
    b += plate(740, 590, "#a8602c", 1.0) + cup(920, 586, 1.2) + rect(960, 520, 24, 70, "#4a1a28", 6) + rect(965, 500, 14, 24, "#4a1a28")
    b += karmazinov(1010, 820, 1.55, -1, sit=True, seat="#6a4a2e", coat="#4a4a58")
    b += pyotr(600, 830, 1.45, 1, sit=True, seat="#6a4a2e")
    b += servant(1480, 830, 1.2, -1)
    return b


def kirillov_room():
    b = wall("#9a948a", "#8e887e", "#4a3a2c", 660)
    b += window(1080, 140, 250, 300, sky=("#c8d0d8", "#e8e4d4"), rain=False, garden=False, curtain=None)
    b += rect(150, 300, 200, 230, "#b8b2a4", 4) + line(150, 530, 350, 530, "#4a4034", 6)
    # bare table with tea
    b += table(480, 600, 380, 180, "#a8864a") + samovar(420, 604, .7) + cup(540, 604, 1.0)
    # ball
    b += ell(1500, 862, 40, 10, "#00000055") + circ(1500, 820, 40, "#b84a3a") + path("M1470 806 q30 -22 60 0", "none", "#f0d8c0", 4)
    b += kirillov(980, 820, 1.7, 1, arm=[(-50, 40), (-80, 10)], arm2=[(50, 40), (80, 10)])
    b += pyotr(1260, 830, 1.35, -1, sit=True, seat="#4a2e1c")
    b += glow(1200, 300, 300, "#fff0c0", .25)
    return b


def walk_dusk():
    b = vgrad(0, 0, W, 520, "#3a3e5a", "#c8806a") + hill(500, "#2a2a3a", 8, 12)
    b += floor_(520, "#4a4038", "#241c18")
    b += ell(700, 700, 520, 60, "#2e3a4a", op(.6)) + ell(1200, 800, 380, 40, "#2e3a4a", op(.5))
    # wooden fences and houses
    b += "".join(rect(x, 340, 40, 190, "#2a2018") + path(f"M{x} 340 L{x+20} 322 L{x+40} 340 Z", "#2a2018") for x in range(0, 560, 46))
    b += rect(40, 220, 420, 150, "#4a3a30") + path("M20 222 L250 150 L480 222 Z", "#2a2220") + rect(140, 270, 56, 60, "#e8b060") + rect(300, 270, 56, 60, "#e8b060")
    b += glow(168, 300, 150, "#ffc060", .5) + glow(328, 300, 150, "#ffc060", .5)
    b += rect(1250, 320, 360, 210, "#3a3028") + path("M1230 322 L1430 250 L1630 322 Z", "#241c18") + rect(1330, 380, 50, 60, "#e8b060") + glow(1355, 410, 140, "#ffc060", .5)
    b += rect(1010, 200, 10, 320, "#2a2018") + rect(990, 180, 50, 50, "#f0d080") + glow(1015, 205, 180, "#ffd890", .55)
    b += stavrogin(660, 820, 1.75, 1, coat="#1c1a22", arm=[(10, 60), (10, 110)])
    b += pyotr(960, 840, 1.5, 1, arm=[(30, 40), (60, 20)])
    return b


def virginsky_house():
    b = vgrad(0, 0, W, 540, "#1a2038", "#4a4a68") + circ(1280, 150, 52, "#ece6c8") + glow(1280, 150, 260, "#ece6c8", .3)
    b += floor_(540, "#3a3a38", "#1c1c1c") + ell(800, 780, 760, 60, "#2a3440", op(.5))
    # the house
    b += rect(380, 300, 760, 260, "#6a5038") + path("M340 304 L760 180 L1180 304 Z", "#2a2026")
    for i in range(5):
        x = 440 + i * 140
        b += rect(x, 370, 80, 100, "#ffc060") + glow(x + 40, 420, 150, "#ffc060", .45) + line(x + 40, 370, x + 40, 470, "#3a2a1c", 5) + line(x, 420, x + 80, 420, "#3a2a1c", 5)
    b += rect(1000, 400, 70, 160, "#3a2418") + rect(1010, 330, 30, 40, "#4a4450")
    # fence and lantern
    b += "".join(rect(x, 560, 14, 110, "#2a2018") for x in range(0, W, 38)) + rect(0, 590, W, 12, "#2a2018") + rect(0, 640, W, 12, "#2a2018")
    b += rect(1400, 380, 12, 290, "#2a2018") + rect(1384, 360, 44, 44, "#f0d080") + glow(1406, 382, 220, "#ffd890", .5)
    b += tree(180, 560, 380, leaf=("#243a2c", "#2c4634", "#1c3024"), seed=3) + tree(1540, 560, 300, leaf=("#243a2c", "#2c4634", "#1c3024"), seed=5)
    # arriving guests
    b += virginsky(540, 780, 1.35, 1, coat="#4a3a2e") + liputin(660, 800, 1.25, 1)
    b += man(1180, 790, 1.3, -1, coat="#3a4a40", hair="#4a3a28") + pyotr(1050, 820, 1.35, -1)
    return b


def meeting_table():
    b = wall("#6a4e3a", "#5e4432", "#2e2018", 630)
    b += window(100, 160, 220, 280, sky=("#10162a", "#2a3050"), rain=False, garden=False, curtain=None)
    b += frame(1250, 190, 200, 240, "#5a4a3a") + rect(700, 120, 210, 160, "#2a1a14", 3) + rect(712, 132, 186, 136, "#b8a888")
    b += table(800, 560, 1180, 190, "#e0d8c0")
    b += samovar(560, 562, .8) + lamp(800, 556, .9, "#c8603c") + cup(680, 568, 1.0) + cup(1000, 568, 1.0) + cup(900, 570, 1.0) + cup(1180, 568, 1.0)
    seat = "#4a2e1c"
    # far side, seated behind the table
    for i, (x, f) in enumerate(((330, virginsky), (450, liputin), (1000, None), (1120, None), (1240, None))):
        if f: b += f(x, 700, 1.15, 1, sit=True, seat=seat)
    b += woman(1000, 700, 1.1, -1, sit=True, seat=seat, dress="#6a4a5a", hair="#3a2a20", style="bun")
    b += man(1120, 700, 1.1, -1, sit=True, seat=seat, coat="#4a5a4a", hair="#2a2018", style="short")
    b += woman(1240, 700, 1.1, -1, sit=True, seat=seat, dress="#3a3a4a", hair="#5a4030", style="short")
    b += man(600, 700, 1.1, 1, sit=True, seat=seat, coat="#5a3a3a", hair="#7a6a5a", style="bald", moust="#7a6a5a")
    # head of the table: Verhovensky, lounging
    b += pyotr(1420, 860, 1.5, -1, sit=True, seat=seat, arm=[(-30, 70), (-60, 100)])
    # Shatov in the far corner, chair pushed back
    b += shatov(180, 700, 1.15, 1, sit=True, seat=seat, tilt=6)
    b += stavrogin(260, 880, 1.45, 1, sit=True, seat=seat) if False else ""
    b += glow(800, 440, 520, "#ffc873", .3)
    return b


def shigalov_rises():
    b = wall("#4a5a58", "#425250", "#2a1c18", 650)
    b += window(1240, 150, 240, 300, sky=("#0c1224", "#252c48"), rain=False, garden=False, curtain=None)
    b += table(560, 600, 1000, 180, "#cfc8b4") + lamp(560, 590, .85, "#b8704a") + samovar(260, 596, .7)
    seat = "#4a2e1c"
    b += man(180, 840, 1.2, 1, sit=True, seat=seat, coat="#4a3a3a", hair="#6a5a4a", style="short")
    b += woman(380, 840, 1.15, 1, sit=True, seat=seat, dress="#6a4a5a", hair="#3a2a20", style="bun")
    b += virginsky(1040, 840, 1.2, -1, sit=True, seat=seat)
    b += pyotr(1250, 850, 1.3, -1, sit=True, seat=seat)
    # Shigalov, tall, long ears, notebook, rising
    b += man(700, 880, 1.8, 1, coat="#2e3038", hair="#3a3430", style="short", tall=1.1, wide=.95, arm=[(10, 60), (40, 40)], arm2=[(20, 60), (60, 30)])
    # ears
    b += ell(752, 300, 11, 26, "#d29c80") + ell(672, 296, 10, 24, "#d29c80")
    b += rect(745, 600, 80, 100, "#e8dcc0", 4, 'transform="rotate(-14 780 650)"') + line(755, 625, 815, 612, "#6a5a4a", 3)
    b += glow(700, 420, 420, "#ffc873", .25)
    return b


def fedka_night():
    b = vgrad(0, 0, W, 560, "#0a0e1c", "#2a3050") + ell(1220, 130, 40, 40, "#d8d8c8", op(.9)) + glow(1220, 130, 200, "#d8d8c8", .22)
    b += floor_(560, "#2a2a2a", "#101010") + ell(800, 840, 760, 40, "#1a2434", op(.7))
    b += rect(0, 360, 760, 200, "#1c1a1e") + "".join(rect(x, 330, 16, 230, "#16120e") for x in range(0, 760, 44))
    b += rect(1100, 250, 460, 310, "#28222a") + path("M1080 252 L1330 180 L1580 252 Z", "#16121a") + rect(1200, 330, 60, 70, "#e0b060") + glow(1230, 365, 170, "#e0b060", .4)
    # lantern on a post
    b += rect(900, 300, 12, 270, "#1a1612") + rect(884, 278, 44, 44, "#f0d080") + glow(906, 300, 300, "#ffd890", .55)
    b += tree(120, 560, 360, leaf=("#16241c", "#1c2c22", "#101c16"), seed=7)
    b += stavrogin(560, 800, 1.7, 1, arm=[(10, 60), (14, 108)])
    b += pyotr(760, 830, 1.5, -1, arm=[(-30, 40), (-60, 20)])
    b += fedka(1060, 780, 1.55, -1)
    return b


ITEMS = [
    dict(name="d05_shpigulin", fn=shpigulin, part="2.VI", en=10,
         alt="The closed Shpigulin factory under a pale sky, workmen and women waiting at the gate, a packet of leaflets lying on the ground.",
         fig={"caption": "The Shpigulin factory", "caption_ru": "Шпигулинская фабрика"}),
    dict(name="d05_lembke_study", fn=lembke_study, part="2.VI", en=46,
         alt="In the governor's study Von Lembke stands at his desk of papers while Pyotr Stepanovitch talks, and the clerk Blum waits at the door.",
         fig={"caption": "In the governor's study", "caption_ru": "В кабинете губернатора"}),
    dict(name="d05_karmazinov", fn=karmazinov_lunch, part="2.VI", en=205,
         alt="The great writer Karmazinov at his table with a cutlet and red wine, and Pyotr Stepanovitch seated across from him.",
         fig={"caption": "Karmazinov at lunch", "caption_ru": "Карамзинов за завтраком"}),
    dict(name="d05_kirillov", fn=kirillov_room, part="2.VI", en=274,
         alt="Kirillov, in his bare room with a samovar and a rubber ball, stands in exercise pose while Pyotr Stepanovitch sits waiting.",
         fig={"caption": "Kirillov's bare room", "caption_ru": "Голая комната Кириллова"}),
    dict(name="d05_dusk_walk", fn=walk_dusk, part="2.VI", en=431,
         alt="At dusk Stavrogin and Pyotr Stepanovitch walk along a muddy street of wooden houses and fences, a lantern glowing ahead.",
         fig={"caption": "Walking to the meeting", "caption_ru": "Идут на собрание"}),
    dict(name="d05_virginsky_house", fn=virginsky_house, part="2.VII", en=1,
         alt="The Virginskys' one-storey wooden house at night with lit windows, a fence and a lantern, guests arriving along the street.",
         fig={"caption": "Virginsky's house at night", "caption_ru": "Дом Виргинского ночью"}),
    dict(name="d05_meeting", fn=meeting_table, part="2.VII", en=11,
         alt="Around a long table with tea and a lamp sit the provincial conspirators, Pyotr Stepanovitch lounging at the head and Shatov apart in the corner.",
         fig={"caption": "The meeting at Virginsky's", "caption_ru": "Собрание у Виргинского"}),
    dict(name="d05_shigalov", fn=shigalov_rises, part="2.VII", en=107,
         alt="Shigalov, tall with long ears, rises beside the lamp with his thick notebook while the company watches.",
         fig={"caption": "Shigalov rises to speak", "caption_ru": "Шигалёв берёт слово"}),
    dict(name="d05_fedka", fn=fedka_night, part="2.VIII", en=29,
         alt="On a moonlit night street beside a lantern Fedka the convict in a sheepskin steps out toward Stavrogin and Pyotr Stepanovitch.",
         fig={"caption": "Fedka out of the dark", "caption_ru": "Федька из темноты"}),
]

if __name__ == "__main__":
    os.makedirs("art", exist_ok=True)
    meta = []
    for it in ITEMS:
        artlib._ids[0] = 0
        open(f"art/{it['name']}.svg", "w").write(svg(it["fn"]()))
        meta.append({k: v for k, v in it.items() if k != "fn"} | {"art_part": False})
    json.dump(meta, open("art_meta_d05.json", "w"), ensure_ascii=False, indent=1)

#!/usr/bin/env python3
"""The Brothers Karamazov, segment 08: 11.VII - 12.V (Smerdyakov's confession, Ivan's devil, the trial opens)."""
import os, json, sys
sys.dont_write_bytecode = True
import artlib
from artlib import *
from chars import *

# ------------------------------------------------------------ helpers
def night_window(x, y, w, h, snow=True, sky=("#0e1424", "#1c2640"), seed=3):
    b = window(x, y, w, h, sky=sky, rain=False, garden=False, curtain=None)
    if snow:
        r = R(seed)
        for _ in range(int(w * h / 2200)):
            b += circ(r.uniform(x + 8, x + w - 8), r.uniform(y + 8, y + h - 8), r.uniform(1.5, 3.2), "#e8eef6", op(f"{r.uniform(.4, .9):.2f}"))
    return b

def stove(x, y, w=240, h=420, col="#e6e0cf"):
    b = rect(x, y - h, w, h, col, 6) + rect(x - 10, y - h - 12, w + 20, 20, "#c9c1ae", 4)
    for k in range(1, 5): b += line(x, y - h + k * h / 5, x + w, y - h + k * h / 5, "#00000018", 3)
    b += rect(x + w * .3, y - h * .42, w * .4, h * .2, "#2a2018", 6) + rect(x + w * .34, y - h * .38, w * .32, h * .12, "#6a3418", 4) + glow(x + w / 2, y - h * .3, 200, "#ff9a3c", .35)
    return b

def icon_corner(x, y):
    b = rect(x - 40, y - 60, 80, 110, "#5a3a1c", 4) + rect(x - 30, y - 50, 60, 90, "#c9a24a", 3) + circ(x, y - 22, 18, "#d9b88a") + rect(x - 14, y, 28, 30, "#7a2a2a")
    b += line(x, y + 62, x, y + 88, "#8a6a30", 3) + path(f"M{x-12} {y+88} h24 l-4 14 h-16 Z", "#c0392b") + glow(x, y + 82, 100, "#ff9a58", .5)
    return b

def packet(x, y, s=1.0, rot=0):
    b = rect(-60, -22, 120, 44, "#e4dcc0", 3) + rect(-60, -5, 120, 10, "#9a3a30") + rect(-6, -22, 12, 44, "#9a3a30") + line(-60, -22, 60, -22, "#ffffff", 2, op(.5))
    return g(b, x, y, s, 1, f'transform="rotate({rot})"') if False else g(b, x, y, s)

def pane_rows(x0, x1, y):
    pass

# ------------------------------------------------------------ 1. Ivan visits Smerdyakov (11.VII)
def smerd_izba():
    b = vgrad(0, 0, W, 640, "#b9a982", "#9a8a68") + "".join(rect(x, 0, 6, 640, "#00000014") for x in range(0, W, 80))
    b += vgrad(0, 640, W, 260, "#6a4a30", "#2a180e") + rect(0, 630, W, 14, "#3a2416")
    b += night_window(1180, 130, 250, 320, sky=("#26304c", "#5a6a86"), seed=4)
    b += stove(60, 650, 260, 470)
    b += icon_corner(560, 190)
    b += rug(800, 800, 600, "#7a4a3a")
    b += table(830, 560, 380, 180, "#d9cfb2")
    b += g(rect(-40, -10, 80, 10, "#c9c1ae") + rect(-32, -40, 64, 34, "#7a5a3a", 3) + rect(-26, -34, 52, 4, "#e0d4a8"), 760, 560)  # a book
    b += cup(930, 552, 1.0) + lamp(840, 548, .9)
    b += smerdyakov(1100, 800, 1.95, -1, sit=True, seat="#5a3a28", coat="#4a4a52", arm=[(30, 70), (70, 40)])
    b += ivan(470, 850, 1.95, 1, coat="#3a3d4a", arm=[(14, 66), (26, 114)], arm2=[(-8, 60), (6, 108)])
    b += glow(830, 440, 520, "#ffc873", .22)
    return b

# ------------------------------------------------------------ 2. the packets on the table (11.VIII)
def notes_table():
    b = vgrad(0, 0, W, 620, "#2a1e1c", "#4a362a") + "".join(rect(x, 0, 6, 620, "#00000022") for x in range(0, W, 80))
    b += vgrad(0, 620, W, 280, "#3a2416", "#120a08")
    b += night_window(110, 120, 190, 280, sky=("#0a0e1c", "#18203a"), seed=9)
    b += icon_corner(1380, 200)
    b += table(800, 640, 520, 200, "#d6ccae")
    b += lamp(800, 630, 1.15)
    b += packet(700, 622, 1.2) + packet(910, 628, 1.0) + packet(820, 626, .9)
    b += g(rect(-44, -14, 88, 14, "#2a1a10") + rect(-38, -28, 76, 14, "#6a4a30"), 1010, 630)
    b += ivan(430, 880, 2.1, 1, sit=True, seat="#4a2e1c", coat="#3a3d4a", arm=[(40, 90), (96, 90)], arm2=[(10, 80), (60, 90)])
    b += smerdyakov(1180, 880, 2.1, -1, sit=True, seat="#4a2e1c", coat="#4a4a52", arm=[(46, 80), (90, 78)], arm2=[(10, 80), (60, 82)])
    b += glow(800, 520, 560, "#ffc873", .3)
    return b

# ------------------------------------------------------------ 3. the devil in Ivan's room (11.IX)
def devil_room():
    b = vgrad(0, 0, W, 640, "#1c1822", "#2c242c") + "".join(rect(x, 0, 12, 640, "#ffffff08") for x in range(40, W, 110))
    b += vgrad(0, 640, W, 260, "#2a1c16", "#0c0707") + rect(0, 630, W, 12, "#00000050")
    b += night_window(1140, 110, 260, 340, sky=("#080c18", "#141c30"), seed=11)
    b += frame(200, 150, 170, 220, "#3a3a48")
    # sofa and the guest
    b += rect(980, 560, 400, 110, "#5a3a3a", 18) + rect(970, 470, 44, 200, "#5a3a3a", 14) + rect(1346, 520, 44, 150, "#5a3a3a", 14) + rect(1000, 670, 18, 36, "#2a1a14") + rect(1350, 670, 18, 36, "#2a1a14")
    b += table(640, 600, 340, 170, "#4a3a34")
    b += lamp(600, 590, 1.2, shade="#a05a38")
    b += g(path("M-14 -48 L14 -48 L10 0 L-10 0 Z", "#e8eef6", None, 0, op(.85)) + path("M-12 -34 L12 -34 L9 -2 L-9 -2 Z", "#b0602a", None, 0, op(.7)) + rect(-3, -62, 4, 30, "#c9c1ae"), 760, 600, 1.2)
    guest = gentleman(1190, 770, 2.0, -1, sit=True, seat="#5a3a3a", coat="#6a5a46", trousers="#8a7a62", arm=[(10, 70), (46, 40)], arm2=[(-4, 66), (20, 96)])
    b += g(guest, 0, 0, 1, 1, op(.9) if False else 'opacity=".9"')
    b += glow(1190, 500, 300, "#9ab0d0", .12)
    b += ivan(430, 860, 2.15, 1, coat="#35384a", arm=[(30, 40), (44, -30)], arm2=[(-10, 60), (4, 110)], tilt=-4)
    b += glow(600, 460, 560, "#ffc873", .26)
    return b

# ------------------------------------------------------------ 4. Alyosha at Ivan's bedside (11.X)
def alyosha_ivan():
    b = vgrad(0, 0, W, 600, "#1a1620", "#2a2028") + vgrad(0, 600, W, 300, "#2a1a14", "#0b0606")
    b += night_window(1110, 140, 250, 330, sky=("#070a14", "#121a2c"), seed=13)
    # bed / couch with a blanket
    b += rect(150, 540, 620, 100, "#4a3a44", 20) + rect(130, 440, 60, 200, "#4a3a44", 16) + rect(170, 510, 580, 40, "#d8d0c0", 14) + rect(190, 600, 14, 70, "#2a1a14") + rect(720, 600, 14, 70, "#2a1a14")
    b += table(1010, 640, 300, 160, "#3a2a24")
    b += g(rect(-12, -50, 24, 50, "#d8e4ea", 4, op(.8)) + rect(-6, -62, 12, 14, "#d8e4ea", 2, op(.8)), 950, 640, 1.2)
    b += g(path("M-34 0 Q-20 -22 0 -16 Q22 -26 36 0 Z", "#e8e4d8"), 1080, 640)
    b += candle(1020, 630, 1.5)
    b += ivan(470, 780, 2.2, 1, sit=True, seat=None, coat="#3a3d4a", arm=[(30, 76), (30, 20)], arm2=[(10, 64), (40, 88)], tilt=6)
    b += alyosha(780, 870, 2.2, -1, arm=[(26, 60), (-4, 40)], arm2=[(-8, 62), (4, 110)])
    b += glow(900, 520, 600, "#ffcf8a", .28)
    return b

# ------------------------------------------------------------ the court-room
def silhouettes(y, x0, x1, seed, n, s=1.0, cols=("#1a1418", "#241a20", "#2a2028")):
    r = R(seed); b = ""
    for k in range(n):
        x = x0 + (x1 - x0) * (k + r.uniform(-.2, .2)) / n
        c = r.choice(cols); sc = s * r.uniform(.9, 1.1)
        b += ell(x, y + 70 * sc, 56 * sc, 80 * sc, c) + circ(x, y - 4 * sc, 30 * sc, c)
        if r.random() < .3: b += ell(x, y - 30 * sc, 44 * sc, 10 * sc, c) + ell(x + 20 * sc, y - 34 * sc, 16 * sc, 12 * sc, "#4a2a34") if r.random() < .5 else ell(x, y - 30 * sc, 44 * sc, 8 * sc, c)
    return b

def hall(dais_people=True, jury=True):
    b = vgrad(0, 0, W, 620, "#cdc19c", "#a89c78") + rect(0, 0, W, 60, "#8a7c58") + rect(0, 560, W, 70, "#6a5a3a")
    b += vgrad(0, 620, W, 280, "#6a4a30", "#2a1a10") + "".join(line(800 + (x - 800) * .5, 620, x, H, "#00000030", 3) for x in range(-600, 2300, 140))
    for wx in (90, 1370):
        b += rect(wx, 90, 140, 360, "#4a3a28", 4) + vgrad(wx + 10, 100, 120, 340, "#cfd9e2", "#e8eef4") + line(wx + 70, 100, wx + 70, 440, "#4a3a28", 8) + line(wx + 10, 220, wx + 130, 220, "#4a3a28", 8) + path(f"M{wx} 90 Q{wx+70} 20 {wx+140} 90", "#4a3a28")
    b += frame(730, 80, 140, 190, "#5a4a40")
    # raised dais with the court
    b += rect(430, 540, 740, 40, "#5a3a24") + rect(430, 536, 740, 8, "#8a6a3c")
    if dais_people:
        b += judge(800, 548, .95, 1, sit=True, seat="#3a2418") + official(640, 548, .9, 1, sit=True, seat="#3a2418") + official(960, 548, .9, -1, sit=True, seat="#3a2418")
    b += rect(470, 450, 660, 90, "#2f4a34", 4) + rect(470, 446, 660, 10, "#c79a4a") + rect(780, 470, 40, 40, "#c79a4a", 4)
    if jury:
        for row, (yy, off) in enumerate(((660, 0), (720, 40))):
            b += rect(1160 + off - 30, yy + 6, 400, 14, "#4a3020")
            for k in range(5):
                fn = [gentleman, peasant, gentleman, peasant, gentleman][k]
                b += fn(1210 + off + k * 78, yy, .64, -1, sit=True)
        b += rect(1130, 790, 460, 22, "#3a2418")
    return b

def lectern(x, y, s=1.0):
    return rect(x - 46 * s, y - 150 * s, 92 * s, 150 * s, "#4a3020", 4) + rect(x - 56 * s, y - 160 * s, 112 * s, 14 * s, "#6a4a2c", 4)

def court_wide():
    b = hall()
    b += rect(560, 730, 480, 14, "#3a2418") + rect(580, 744, 12, 60, "#3a2418") + rect(1020, 744, 12, 60, "#3a2418")  # barrier of the dock
    b += dmitri(800, 790, .95, 1, sit=True, seat="#3a2418") + official(690, 800, .9, 1, coat="#4a5a4a") + official(920, 800, .9, -1, coat="#4a5a4a")
    b += lectern(330, 740, 1.2) + fetyukovich(330, 740, 1.2, 1)
    b += lectern(470, 700, 1.0) + prosecutor(500, 760, 1.0, 1) if False else ""
    b += prosecutor(1060, 740, 1.0, -1)
    b += silhouettes(840, 0, 1600, 5, 14, 1.25)
    b += silhouettes(790, 20, 520, 6, 5, .9, ("#32242c", "#2a2028"))
    b += glow(800, 300, 800, "#fff0c0", .15)
    return b

def court_grigory():
    b = hall(True, True)
    b += rect(440, 770, 400, 130, "#3a2418") + lectern(430, 790, 1.5)
    b += grigory(430, 800, 2.1, 1, arm=[(18, 70), (30, 36)], arm2=[(-8, 62), (4, 112)])
    b += fetyukovich(1010, 860, 2.3, -1, arm=[(24, 40), (60, 24)], arm2=[(-8, 62), (4, 112)])
    b += silhouettes(900, 0, 340, 7, 3, 1.5) + silhouettes(900, 1260, 1600, 8, 2, 1.5)
    b += glow(800, 300, 800, "#fff0c0", .12)
    return b

def court_katerina():
    b = hall(True, True)
    b += rect(560, 700, 480, 14, "#3a2418") + dmitri(1010, 780, 1.15, -1, sit=True, seat="#3a2418", arm=[(30, 50), (60, 60)]) + official(1190, 790, 1.1, -1, coat="#4a5a4a")
    b += katerina(560, 870, 2.4, 1, dress="#1c1c22", arm=[(8, 60), (16, 106)], arm2=[(-8, 60), (10, 106)])
    b += silhouettes(880, 0, 340, 9, 3, 1.5) + silhouettes(880, 1200, 1600, 10, 3, 1.5)
    b += glow(560, 420, 520, "#fff0d0", .16)
    return b

def court_ivan():
    b = hall(True, True)
    b += rect(540, 720, 480, 14, "#3a2418") + dmitri(1200, 780, 1.4, -1, arm=[(18, 50), (42, 10)]) + official(1370, 800, 1.2, -1, coat="#4a5a4a")
    b += ivan(640, 880, 2.1, 1, coat="#2a2c36", arm=[(40, 10), (62, -40)], arm2=[(-10, 60), (6, 110)])
    b += packet(776, 208, .7)
    b += alyosha(220, 900, 1.9, 1)
    b += doctor(940, 880, 1.8, -1, arm=[(20, 40), (40, 0)])
    b += silhouettes(890, 0, 180, 12, 1, 1.5) + silhouettes(890, 1100, 1600, 13, 3, 1.5)
    b += glow(660, 440, 500, "#fff0d0", .14)
    return b

ITEMS = [
    dict(name="k08_smerdyakov_izba", fn=smerd_izba, part="11.VII", para=1, alt="In a clean whitewashed room by a tiled stove, Ivan in an unbuttoned overcoat stands before Smerdyakov, who sits at the table under a lamp.",
         focus=[[0.5, 0.55], [0.3, 0.62], [0.69, 0.55]], fx=None, fig={"caption": "Ivan visits Smerdyakov", "caption_ru": "Иван у Смердякова"}, art_part=False),
    dict(name="k08_notes_on_table", fn=notes_table, part="11.VIII", para=57, alt="By lamplight Ivan and Smerdyakov face each other across a table on which lie the packets of banknotes.",
         focus=[[0.5, 0.6], [0.28, 0.5], [0.72, 0.5]], fx="flicker", fig={"caption": "The packets of banknotes", "caption_ru": "Пачки кредиток"}, art_part=False),
    dict(name="k08_ivan_devil", fn=devil_room, part="11.IX", para=23, alt="At night Ivan stands pale beside a lamp and a glass of tea while a shabby gentleman sits quietly on the sofa, half unreal.",
         focus=[[0.5, 0.55], [0.27, 0.6], [0.74, 0.62]], fx="flicker", fig={"caption": "Ivan and his visitor", "caption_ru": "Иван и его гость"}, art_part=False),
    dict(name="k08_alyosha_ivan", fn=alyosha_ivan, part="11.X", para=1, alt="Late at night Alyosha stands anxiously over Ivan, who sits on his couch holding a wet towel, a candle burning on the table beside them.",
         focus=[[0.5, 0.6], [0.3, 0.55], [0.5, 0.7]], fx="flicker", fig=None, art_part=False),
    dict(name="k08_court_opens", fn=court_wide, part="12.I", para=1, alt="The crowded district court-room on the morning of the trial: judges on the dais, the jury on benches, Mitya between guards, lawyers at their desks, a packed public.",
         focus=[[0.5, 0.5], [0.5, 0.78], [0.8, 0.8]], fx=None, fig=None, art_part=True),
    dict(name="k08_grigory_witness", fn=court_grigory, part="12.II", para=31, alt="Old Grigory stands at the witness stand while the tall defence lawyer questions him before the judges and the jury.",
         focus=[[0.5, 0.55], [0.27, 0.78], [0.64, 0.72]], fx=None, fig={"caption": "Grigory on the witness stand", "caption_ru": "Григорий свидетелем"}, art_part=False),
    dict(name="k08_katerina_testifies", fn=court_katerina, part="12.IV", para=31, alt="Katerina Ivanovna in black stands before the court to give her evidence while Mitya watches from the dock.",
         focus=[[0.5, 0.55], [0.35, 0.7], [0.66, 0.85]], fx=None, fig={"caption": "Katerina Ivanovna testifies", "caption_ru": "Показания Катерины Ивановны"}, art_part=False),
    dict(name="k08_ivan_in_court", fn=court_ivan, part="12.V", para=15, alt="Ivan, feverish and pale, raises a packet of banknotes in the court-room while the public and Mitya stare.",
         focus=[[0.5, 0.55], [0.42, 0.45], [0.74, 0.8]], fx=None, fig={"caption": "Ivan in the witness box", "caption_ru": "Иван на суде"}, art_part=False),
]

if __name__ == "__main__":
    os.makedirs("art", exist_ok=True)
    meta = []
    for it in ITEMS:
        artlib._ids[0] = 0
        open(f"art/{it['name']}.svg", "w").write(svg(it["fn"]()))
        meta.append({k: v for k, v in it.items() if k != "fn"})
    json.dump(meta, open("art_meta_k08.json", "w"), ensure_ascii=False, indent=1)
    print("ok", len(meta))

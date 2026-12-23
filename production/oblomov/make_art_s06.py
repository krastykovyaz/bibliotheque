#!/usr/bin/env python3
"""Oblomov, segment 06 (3.VIII-4.IV): seven illustrations."""
import os, json, sys, math
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import artlib
from artlib import *
from chars import *


def sofa(x, y, w=520, col="#7a6a3c", dark="#5a4c2a"):
    b = rect(x - w / 2, y - 190, w, 120, dark, 18) + rect(x - w / 2 - 30, y - 120, 60, 120, col, 22) + rect(x + w / 2 - 30, y - 120, 60, 120, col, 22)
    b += rect(x - w / 2 + 20, y - 100, w - 40, 70, col, 14) + rect(x - w / 2 + 10, y - 32, w - 20, 32, dark, 6)
    b += "".join(circ(x - w / 2 + 70 + i * 90, y - 150, 5, "#3a2e18") for i in range(int((w - 120) / 90) + 1))
    return b


def cobweb(x, y, s=1.0):
    b = ""
    for a in range(0, 90, 18):
        r = math.radians(a)
        b += line(x, y, x + 90 * s * math.cos(r), y + 90 * s * math.sin(r), "#d8d4c8", 1.5, op(.6))
    for k in (30, 55, 80):
        b += path(f"M{x+k*s} {y} Q{x+k*s*.8} {y+k*s*.8} {x} {y+k*s}", "none", "#d8d4c8", 1.5, op(.6))
    return b


def glove(x, y, s=1.0, rot=0):
    b = path("M-14 14 C-18 -4 -16 -22 -10 -26 C-6 -26 -6 -14 -4 -8 L-4 -34 C0 -38 4 -36 4 -30 L4 -10 L6 -36 C10 -40 14 -36 12 -30 L12 -10 L16 -28 C20 -30 22 -26 20 -20 L18 0 C26 -6 28 0 24 6 C20 20 12 26 -2 26 C-8 26 -12 22 -14 14 Z", "#f2ecdc", "#b8aa88", 2)
    b += path("M-14 14 L-16 32 L22 32 L24 6", "#e0d6bc", "#b8aa88", 2)
    return g(b, x, y, s, 1, f'transform-origin="0 0"') if not rot else f'<g transform="translate({x:.0f} {y:.0f}) rotate({rot}) scale({s})">{b}</g>'


# 1 -------------------------------------------------------- the glove found on the desk
def glove_study():
    b = wall("#8a7a5a", "#7a6a4a", "#4a3022", 640)
    b += window(560, 150, 330, 330, ("#cfd8e0", "#f0ecd8"), rain=False, curtain="#6a5a4a", garden=True, seed=9)
    b += glow(720, 330, 520, "#fff2c8", .35)
    b += cobweb(300, 70, 1.1) + cobweb(1500, 60, 1.0)
    # the writing desk, with inkpot, quill and the little glove
    b += rect(1020, 480, 420, 22, "#5a3a22", 4) + rect(1040, 502, 18, 140, "#3a2414") + rect(1400, 502, 18, 140, "#3a2414") + rect(1070, 502, 320, 70, "#4a2e1a")
    b += rect(1100, 462, 120, 18, "#efe6d2") + rect(1240, 452, 30, 28, "#2a2a30", 4) + line(1255, 452, 1300, 396, "#f4efe2", 4)
    b += glove(1340, 466, .9, -8)
    b += sofa(290, 640, 460)
    # the dressing-gown thrown on the sofa
    b += path("M170 520 C220 440 330 452 380 520 L360 560 L190 560 Z", "#7a3a3e")
    zx, zy, zs = 760, 760, 1.85
    b += zakhar(zx, zy, zs, 1, arm=[(30, 70), (84, 38)])
    b += glove(zx + 84 * zs, zy + (-262 + 38) * zs - 6, 1.0, 12)
    b += oblomov(1070, 770, 1.85, -1, arm=[(40, 40), (90, 10)], arm2=[(-8, 62), (4, 112)])
    b += rug(900, 840, 560, "#5a2a2c")
    return b


# 2 -------------------------------------------------------- Olga at the bedroom door: "that's all"
def parting():
    b = wall("#9a9a9c", "#8a8a90", "#3a3438", 640)
    # open door behind Olga: the dim bedroom with a bed corner
    b += rect(620, 130, 300, 510, "#1e1a22", 4) + rect(640, 150, 260, 490, "#3a3440") + rect(640, 420, 260, 100, "#5a5062") + rect(640, 400, 260, 26, "#d8d0e0", 8)
    b += rect(610, 120, 320, 24, "#4a3a44", 4)
    b += window(1130, 190, 260, 300, ("#aab4bc", "#d4d8d4"), rain=True, curtain="#7a6a8a", garden=False, seed=11)
    b += glow(1260, 330, 420, "#e8f0f8", .25)
    # little armchair with an open book
    b += rect(190, 470, 210, 110, "#4a5a6a", 18) + rect(170, 540, 250, 90, "#586a7a", 16) + rect(200, 520, 70, 14, "#efe6d2", 3) + rect(200, 506, 70, 16, "#d6ccb2", 3)
    b += rug(790, 840, 640, "#5a4a62")
    b += olga(730, 800, 1.9, 1, dress="#d2cde0", arm=[(10, 56), (24, 100)], arm2=[(4, 50), (22, 90)])
    b += oblomov_town(1040, 810, 1.9, -1, arm=[(30, 54), (70, 62)], arm2=[(-10, 62), (-2, 112)], tilt=-6)
    return b


# 3 -------------------------------------------------------- the Vyborg yard, a year later
def vyborg_year():
    b = vgrad(0, 0, W, 560, "#e8c890", "#f0d8a8", "#c8d0b0")
    b += glow(1250, 250, 460, "#fff0b8", .55)
    b += hill(520, "#7d8a5a", 4, 16) + hill(580, "#6a7a4c", 7, 14)
    # fence of planks across the back
    b += rect(0, 560, W, 20, "#8a6a42") + "".join(rect(x, 470, 34, 120, "#9a7a4c", 4) + path(f"M{x} 470 L{x+17} 450 L{x+34} 470 Z", "#9a7a4c") for x in range(-10, W, 44))
    b += rect(0, 580, W, 320, "#8a7a52") + vgrad(0, 580, W, 320, "#9a8a5c", "#6a5a3a")
    b += tufts(3, 600, 880, 40, "#6a7a3c")
    # the wooden house, brown planks, a green roof, lit window, small porch
    hx, hy = 560, 640
    b += rect(hx - 260, hy - 300, 520, 300, "#a8744a") + "".join(rect(hx - 260, hy - 300 + i * 38, 520, 3, "#7a4a2a") for i in range(8))
    b += path(f"M{hx-300} {hy-296} L{hx-200} {hy-420} L{hx+200} {hy-420} L{hx+300} {hy-296} Z", "#4a6a4a") + rect(hx - 40, hy - 520, 80, 110, "#a8744a") + path(f"M{hx-56} {hy-516} L{hx} {hy-570} L{hx+56} {hy-516} Z", "#4a6a4a")
    for dx in (-190, -90, 70, 170):
        b += rect(hx + dx, hy - 230, 56, 80, "#f0c878" if dx == 70 else "#4a4a56") + rect(hx + dx - 8, hy - 240, 72, 8, "#d8c090") + line(hx + dx + 28, hy - 230, hx + dx + 28, hy - 150, "#d8c090", 4)
    b += rect(hx - 20, hy - 170, 56, 170, "#5a3a24") + rect(hx - 40, hy - 18, 96, 18, "#6a4a2c")
    b += glow(hx + 98, hy - 190, 140, "#ffd890", .4)
    # a birch with autumn leaves, cabbage and bean rows in the garden
    b += line(1320, 700, 1320, 380, "#e8e4d8", 22) + "".join(rect(1312, 410 + i * 50, 16, 5, "#2a2a28") for i in range(6))
    r = R(12)
    for _ in range(26): b += ell(1320 + r.uniform(-130, 130), 340 + r.uniform(-90, 60), r.uniform(28, 52), r.uniform(18, 32), r.choice(["#d8a43c", "#c8883a", "#e8c050"]))
    for i in range(4):
        yy = 740 + i * 32
        for j in range(9):
            b += ell(940 + j * 62 + i * 14, yy, 26, 14, "#5a8a48") + ell(940 + j * 62 + i * 14, yy - 6, 16, 9, "#7aaa5a")
    # dog on a chain beside its kennel
    b += rect(150, 700, 130, 90, "#6a4a2c", 4) + path("M140 702 L215 650 L290 702 Z", "#4a3220") + ell(215, 750, 26, 34, "#241a14")
    b += ell(330, 780, 46, 24, "#8a6a42") + circ(376, 762, 20, "#8a6a42") + path("M392 758 L418 764 L392 774 Z", "#7a5a38") + path("M304 772 C284 748 290 736 276 730", "none", "#8a6a42", 8) + path("M290 722 L310 772", "none", "#4a3a2a", 3)
    # hens
    for hxx, hyy, f in ((860, 830, 1), (980, 850, -1), (780, 862, 1), (1100, 836, -1)):
        h = ell(0, -26, 28, 20, "#efe6d6") + circ(26 * 1, -48, 12, "#efe6d6") + path("M32 -56 L40 -62 L36 -52 Z", "#c8402c") + path("M38 -48 L48 -46 L38 -44 Z", "#d8a43c") + path("M-26 -34 C-44 -52 -36 -58 -30 -50 Z", "#d8c8a8") + line(-6, -8, -6, 6, "#c8903c", 3) + line(8, -8, 8, 6, "#c8903c", 3)
        b += g(h, hxx, hyy, 1.1, f)
    b += agafya(1180, 870, 1.0, -1, arm=[(10, 60), (-10, 100)]) + ell(1136, 800, 30, 10, "#a8743c") + path("M1108 798 Q1136 756 1164 798 Z", "none", "#8a5a2c", 5)
    return b


# 4 -------------------------------------------------------- the kitchen: pounding cinnamon
def cinnamon():
    b = rect(0, 0, W, 660, "#cdb98a") + "".join(rect(x, 0, 6, 660, "#b8a474", 0, op(.5)) for x in range(20, W, 120))
    b += vgrad(0, 640, W, 260, "#7a5232", "#3a2418")
    # the stove and the shelf of copper pots
    b += rect(1090, 190, 440, 450, "#e8e0d0", 6) + rect(1090, 190, 440, 30, "#a8a090") + rect(1130, 360, 160, 150, "#2a2224", 20) + glow(1210, 440, 200, "#ff9a44", .5)
    b += rect(1320, 300, 150, 90, "#3a3030", 6) + circ(1395, 345, 24, "#5a4040")
    b += rect(150, 190, 580, 14, "#5a3a22") + "".join(rect(190 + i * 100, 214, 44, 52, "#c08a3a", 6) + path(f"M{188+i*100} 214 L{236+i*100} 214 L{230+i*100} 204 L{194+i*100} 204 Z", "#9a6a28") for i in range(5))
    b += rect(150, 330, 580, 14, "#5a3a22") + "".join(circ(210 + i * 110, 396, 38 - (i % 2) * 6, "#d8a850") + circ(210 + i * 110, 396, 30 - (i % 2) * 6, "#b8843a") for i in range(5))
    b += window(760, 170, 220, 260, ("#d4e4ec", "#f4f0d8"), rain=False, curtain="#c8a898", garden=True, seed=4)
    b += glow(870, 300, 380, "#fff2c8", .3)
    # Agafya at the mortar, Oblomov behind her taking her elbows; the table in front of them
    b += oblomov_late(840, 800, 2.0, 1, arm=[(30, 56), (88, 40)], arm2=[(10, 62), (60, 66)])
    b += agafya(960, 800, 2.0, 1, dress="#7a6a5a", arm=[(22, 54), (50, 60)], arm2=[(16, 56), (46, 70)])
    b += table(760, 540, 880, 230, "#d8c9a8")
    b += ell(1040, 536, 54, 14, "#4a3a2a") + path("M996 536 L1012 470 L1068 470 L1084 536 Z", "#8a8a8a") + ell(1040, 470, 28, 8, "#3a3a3a") + line(1050, 470, 1062, 440, "#c8b890", 14)
    b += cup(540, 536, 1.0) + ell(470, 530, 36, 10, "#d8a84a") + rect(420, 510, 70, 14, "#c8884a", 6)
    return b


# 5 -------------------------------------------------------- Stolz looks around: "the same Oblomovka, only worse"
def stolz_looks():
    b = wall("#8a7c5c", "#7a6c4c", "#4a3a2a", 650)
    b += window(1010, 140, 330, 340, ("#c8d4dc", "#ece6cc"), rain=False, curtain="#6a5a4a", garden=False)
    b += glow(1175, 310, 560, "#fff0c0", .35)
    # dust in the light
    r = R(21)
    for _ in range(50): b += circ(r.uniform(760, 1120), r.uniform(260, 700), r.uniform(1.5, 3), "#fff8dc", op(.6))
    b += cobweb(40, 40, 1.4) + cobweb(1560, 30, 1.2) + "".join(line(0, 0, 0, 0, "#000", 0) for _ in range(0))
    b += rect(200, 120, 160, 210, "#c9b98a", 4) + rect(214, 134, 132, 182, "#5a6a5a") + rect(660, 130, 120, 130, "#c9b98a", 4) + rect(672, 142, 96, 106, "#4a4a58")
    # old sofa with the quilted gown, a table with a plate and a coffee cup, boots in the corner
    b += sofa(440, 690, 520, "#6a5a30", "#4a3e20")
    b += table(1200, 560, 360, 190, "#c8b890")
    b += plate(1130, 552, "#a8602c", .8) + cup(1260, 552, .9) + rect(1180, 500, 8, 40, "#4a4a4a")
    b += rug(840, 850, 600, "#4a2a2c")
    b += oblomov_late(470, 690, 1.95, 1, sit=True, seat=None, arm=[(20, 62), (60, 90)])
    b += stolz(930, 830, 1.95, -1, arm=[(30, 40), (86, 10)], arm2=[(-8, 62), (4, 112)])
    return b


# 6 -------------------------------------------------------- Switzerland: lake and mountains
def switzerland():
    b = vgrad(0, 0, W, 520, "#8ab8e0", "#c8e0f0", "#f0f0e0")
    b += ell(300, 120, 160, 30, "#fff", op(.7)) + ell(1180, 180, 220, 34, "#fff", op(.6)) + ell(800, 90, 120, 22, "#fff", op(.5))
    b += path("M-40 440 L180 230 L260 300 L400 130 L560 330 L720 210 L900 360 L1080 160 L1280 330 L1440 220 L1660 440 Z", "#a8b4c8")
    b += path("M400 130 L340 214 L384 200 L420 240 L450 200 L490 240 L560 330 L400 130 Z", "#f4f6fa") + path("M1080 160 L1010 252 L1060 240 L1100 280 L1150 240 L1200 270 L1280 330 Z", "#f4f6fa") + path("M180 230 L140 280 L180 272 L220 296 L260 300 Z", "#f4f6fa")
    b += hill(430, "#5a7a5a", 3, 20) + hill(480, "#4a6a4c", 6, 16)
    # the lake and its reflection
    b += vgrad(0, 500, W, 220, "#5a98b8", "#7ab4cc", "#4a88a8")
    r = R(5)
    for _ in range(40): b += line(r.uniform(0, W), r.uniform(520, 700), 0, 0, "#000", 0) if False else rect(r.uniform(0, W), r.uniform(520, 700), r.uniform(40, 120), 3, "#d8ecf4", 0, op(.5))
    # the near shore: a meadow with a path, trees and a villa on the left
    b += path("M0 700 C300 640 700 690 1000 720 C1300 750 1500 700 1600 720 L1600 900 L0 900 Z", "#6a9a4a") + path("M0 760 C400 740 900 800 1600 820 L1600 900 L0 900 Z", "#5a8a3c")
    b += path("M360 900 C560 800 760 760 980 724", "none", "#c8b890", 36)
    b += tufts(8, 740, 880, 50, "#4a7a30")
    b += house(240, 720, .85, "#e8dcc0", "#a8483a", lit=False)
    b += tree(1330, 760, 330, leaf=("#3a6a3a", "#4a7a42", "#2e5a30"), seed=3) + tree(1500, 770, 250, leaf=("#3a6a3a", "#4a7a42", "#2e5a30"), seed=9)
    b += g(path("M-90 0 Q0 30 90 0 L70 -22 L-70 -22 Z", "#7a4a2a") + line(0, -22, 0, -150, "#4a3a2a", 5) + path("M0 -146 L64 -40 L0 -40 Z", "#f4efe2"), 640, 640, .8)
    # Olga with the aunt's parasol-less walk, Stolz beside her, on the path
    b += stolz(780, 790, 1.0, 1, arm=[(20, 62), (44, 86)])
    b += olga(850, 800, 1.0, -1, dress="#f0ecde", arm=[(10, 60), (26, 100)])
    b += path("M860 560 Q900 500 960 560 Z", "#c8486a") if False else ""
    return b


# 7 -------------------------------------------------------- the evening talk at the window
def window_talk():
    b = wall("#6a5a6a", "#5a4a5a", "#3a2a2a", 650)
    b += window(640, 120, 340, 400, ("#2a3a6a", "#7a6a8a", "#e8a878"), rain=False, curtain="#4a2a3a", garden=True, seed=17)
    b += glow(810, 300, 520, "#f8c8a0", .3)
    # a lilac in a vase on a small table, a piano in the dark at the left
    b += piano(260, 660, .95)
    b += rect(1190, 470, 130, 12, "#3a2414", 4) + rect(1250, 482, 12, 170, "#3a2414") + ell(1255, 640, 50, 10, "#2a1a14") + path("M1230 470 L1220 420 L1290 420 L1280 470 Z", "#c8c8d8") + "".join(ell(1255 + dx, 400 - dy, 18, 14, c) for dx, dy, c in ((-20, 4, "#b898d8"), (18, 14, "#a888c8"), (0, 36, "#c8a8e0"), (-8, -4, "#9878b8")))
    b += rug(790, 830, 640, "#4a2a3a")
    # two armchairs at the window; Olga bowed, Stolz leaning to her
    b += rect(450, 470, 150, 190, "#5a3a4a", 22) + rect(430, 600, 190, 60, "#6a4a5a", 12)
    b += olga(560, 810, 1.9, 1, dress="#d8d0e0", sit=True, seat="#6a4a5a", tilt=8, arm=[(4, 54), (30, 86)], arm2=[(6, 50), (24, 72)])
    b += stolz(970, 820, 1.9, -1, sit=True, seat="#5a4a3a", arm=[(30, 56), (-10, 80)], arm2=[(-4, 62), (10, 100)])
    b += glow(900, 760, 380, "#f4a878", .12)
    return b


ITEMS = [
    dict(name="s06_glove_on_desk", fn=glove_study, part="3.VIII", para=1, alt="In Oblomov's study Zakhar holds up a small lady's glove found on the desk, and Oblomov in his gown snatches at it.",
         focus=[[0.5, 0.55], [0.48, 0.5], [0.64, 0.58]], fx=None, fig={"caption": "The little glove", "caption_ru": "Маленькая перчатка"}, art_part=False),
    dict(name="s06_parting", fn=parting, part="3.XI", para=43, alt="Pale Olga stands at the door of her bedroom facing Oblomov, who lowers his head; grey rain on the window behind them.",
         focus=[[0.5, 0.55], [0.46, 0.6], [0.65, 0.62]], fx="rain", fig={"caption": "The parting", "caption_ru": "Разрыв"}, art_part=False),
    dict(name="s06_vyborg_year_later", fn=vyborg_year, part="4.I", para=1, alt="A year later in the quiet yard of the widow's wooden house on the Vyborg side: a dog by its kennel, hens, vegetable beds, a birch turning yellow.",
         focus=[[0.5, 0.55], [0.35, 0.6], [0.72, 0.85]], fx="leaves", fig=None, art_part=True),
    dict(name="s06_cinnamon", fn=cinnamon, part="4.I", para=94, alt="In the sunny kitchen Agafya Matveevna pounds cinnamon in a mortar while Oblomov, standing close behind her, takes her by the elbows.",
         focus=[[0.5, 0.6], [0.55, 0.6], [0.7, 0.4]], fx=None, fig={"caption": "Pounding the cinnamon", "caption_ru": "Корица в ступке"}, art_part=False),
    dict(name="s06_stolz_looks_round", fn=stolz_looks, part="4.II", para=64, alt="Stolz stands in the dusty shabby room, cobwebs in the corners, and looks round at Oblomov sunk in the old sofa.",
         focus=[[0.5, 0.55], [0.3, 0.6], [0.58, 0.62]], fx=None, fig={"caption": "Stolz in the dusty room", "caption_ru": "Штольц в пыльной комнате"}, art_part=False),
    dict(name="s06_switzerland", fn=switzerland, part="4.IV", para=51, alt="In spring in Switzerland, Stolz and Olga walk along a path above a blue lake with snowy mountains and a small boat.",
         focus=[[0.5, 0.5], [0.52, 0.88], [0.7, 0.55]], fx=None, fig={"caption": "Spring in Switzerland", "caption_ru": "Весна в Швейцарии"}, art_part=False),
    dict(name="s06_window_talk", fn=window_talk, part="4.IV", para=131, alt="At dusk by the window Stolz draws his chair close to Olga, who sits with her head bowed, to say what he has long wanted to say.",
         focus=[[0.5, 0.55], [0.35, 0.7], [0.6, 0.7]], fx=None, fig={"caption": "The talk by the window", "caption_ru": "Разговор у окна"}, art_part=False),
]
if __name__ == "__main__":
    meta = [{k: v for k, v in it.items() if k != "fn"} for it in ITEMS]
    for it in ITEMS: artlib._ids[0] = 0; open(f"art/{it['name']}.svg", "w").write(svg(it['fn']()))
    json.dump(meta, open("art_meta_s06.json", "w"), ensure_ascii=False, indent=1)

#!/usr/bin/env python3
"""Oblomov, segment 07 (4.V-4.XI): seven illustrations."""
import os, json, sys, math
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import artlib
from artlib import *
from chars import *

def dog(x, y, s=1.0, flip=1, col="#5a4030"):
    b = "".join(line(a, -34, a + (3 if a > 0 else -3), 0, col, 9) for a in (-46, -30, 30, 46)) + ell(0, -50, 60, 26, col)
    b += path("M50 -62 L82 -86 C98 -90 112 -78 112 -70 C100 -62 82 -56 62 -42 Z", col) + path("M62 -82 C54 -62 58 -46 70 -44 L72 -70 Z", "#2a1a10")
    b += circ(96, -78, 3, INK) + circ(113, -72, 4, INK) + path("M-58 -56 C-84 -70 -92 -86 -100 -100", "none", col, 9)
    return g(b, x, y, s, flip)

def wheel(x, y, r, col="#3a2a1c"):
    b = circ(x, y, r, "none", f'stroke="{col}" stroke-width="7"')
    for i in range(8):
        a = i * math.pi / 4
        b += line(x, y, x + r * math.cos(a), y + r * math.sin(a), col, 3)
    return b + circ(x, y, 7, col)

def sofa(x, y, w=620, col="#6a5a3c"):
    b = rect(x, y - 150, w, 70, col, 18) + rect(x - 20, y - 110, 50, 110, col, 14) + rect(x + w - 30, y - 110, 50, 110, col, 14)
    b += rect(x, y - 90, w, 70, "#7a6a48", 10) + rect(x + 10, y - 20, w - 20, 20, "#2a1a14")
    b += path(f"M{x+80} {y-60} q40 -14 80 0", "none", "#5a4a30", 3) + rect(x + 40, y - 150, 6, 50, "#00000030")
    return b

def cobweb(x, y, s=1.0, d=1):
    b = ""
    for a in (0, 22, 45, 68, 90):
        r = math.radians(a)
        b += line(x, y, x + d * 110 * s * math.cos(r), y + 110 * s * math.sin(r), "#e8e4d8", 1.6, op(.55))
    for k in (35, 70, 105):
        pts = " ".join(f"{x + d*k*s*math.cos(math.radians(a)):.0f} {y + k*s*math.sin(math.radians(a)):.0f}" for a in (0, 22, 45, 68, 90))
        b += path("M" + pts.replace(" ", " L", 0), "none", "#e8e4d8", 1.2, op(.5)) if False else ""
        coords = [(x + d*k*s*math.cos(math.radians(a)), y + k*s*math.sin(math.radians(a))) for a in (0, 22, 45, 68, 90)]
        b += path("M" + " L".join(f"{p:.0f} {q:.0f}" for p, q in coords), "none", "#e8e4d8", 1.2, op(.5))
    return b

def hen(x, y, s=1.0, flip=1, col="#a8602c"):
    b = ell(0, -22, 22, 16, col) + circ(20, -40, 8, col) + path("M27 -40 l10 3 l-10 4 Z", "#d8a030") + circ(21, -42, 2, INK)
    b += path("M-20 -28 l-14 -18 l8 18 l-10 -8 l12 18 Z", "#6a3418") + path("M19 -48 l4 -8 l4 8 Z", "#b83030") + line(-4, -8, -4, 0, "#c8a030", 3) + line(6, -8, 6, 0, "#c8a030", 3)
    return g(b, x, y, s, flip)

def cow(x, y, s=1.0, flip=1):
    b = ell(0, -90, 100, 46, "#c8b89a") + ell(-30, -96, 30, 20, "#6a4a34") + ell(40, -80, 26, 18, "#6a4a34")
    for a in (-70, -40, 50, 80): b += rect(a - 7, -64, 14, 64, "#b8a888") + rect(a - 8, -8, 16, 8, "#2a1a14")
    b += path("M88 -112 L140 -104 L146 -78 L98 -70 Z", "#c8b89a") + circ(130, -92, 3, INK) + path("M98 -116 l-4 -22 M112 -118 l6 -20", "none", "#e8dcc0", 6)
    b += path("M-98 -108 Q-130 -100 -122 -50", "none", "#6a4a34", 6)
    return g(b, x, y, s, flip)

def fence(x0, x1, y, h=110, col="#6a5238"):
    b = ""
    for x in range(int(x0), int(x1), 44): b += rect(x, y - h, 26, h, col, 3) + path(f"M{x} {y-h} L{x+13} {y-h-14} L{x+26} {y-h} Z", col)
    return b + rect(x0, y - h * .72, x1 - x0, 12, "#523e2a") + rect(x0, y - h * .3, x1 - x0, 12, "#523e2a")

def wood_house(x, y, w, h, wall_="#b89868", roof="#5a3a2a", lit=True):
    b = rect(x, y - h, w, h, wall_) + "".join(line(x, y - h + i * 22, x + w, y - h + i * 22, "#00000022", 2) for i in range(1, int(h / 22)))
    b += path(f"M{x-24} {y-h} L{x+w/2} {y-h-w*.28:.0f} L{x+w+24} {y-h} Z", roof)
    for i in range(3):
        wx = x + 40 + i * (w - 120) / 2
        b += rect(wx, y - h + 50, 56, 66, "#f0d890" if lit else "#6a7480") + rect(wx - 4, y - h + 46, 64, 74, "none", 0, 'stroke="#f2ead8" stroke-width="6"') + line(wx + 28, y - h + 50, wx + 28, y - h + 116, "#f2ead8", 4)
        b += rect(wx + 8, y - h + 96, 16, 20, "#b04a5a") + ell(wx + 40, y - h + 104, 10, 6, "#d86a78")
    b += rect(x + w / 2 - 28, y - 92, 56, 92, "#4a3220")
    return b

# 1 ------------------------------------------------ the shabby study, a year and a half later
def shabby_study():
    b = wall("#8a7c5e", "#7a6c4e", "#4a3220", 640)
    b += window(1010, 130, 330, 340, sky=("#8e98a2", "#bdbfb4"), rain=False, curtain="#8a6a60", seed=9)
    b += glow(1180, 330, 460, "#e8e0c8", .35)
    b += cobweb(0, 0, 3.2, 1) + cobweb(1600, 0, 2.6, -1) + cobweb(1010, 120, 1.4, 1)
    b += frame(150, 150, 220, 170, "#5a5a48") + line(250, 0, 250, 150, "#2a1a14", 3)
    b += rect(0, 640, W, 14, "#00000030") + rug(560, 800, 380, "#5a3a3a")
    b += sofa(180, 650, 640)
    b += oblomov_late(520, 690, 2.0, 1, sit=True, arm2=[(-10, 70), (30, 110)], tilt=-.1) if False else ""
    b += oblomov_late(520, 745, 2.0, 1, sit=True)
    b += rect(1040, 610, 300, 24, "#4a3220") + rect(1060, 634, 18, 60, "#3a281a") + rect(1300, 634, 18, 60, "#3a281a")
    b += plate(1130, 612, "#8a6a40", 1.0) + cup(1250, 612, 1.1) + rect(1190, 590, 50, 22, "#c8c0a8", 3)
    b += zakhar(1460, 800, 2.1, -1, arm=[(10, 70), (-30, 100)])
    b += circ(1262, 640, 0, "none")
    # patch on elbow of Zakhar and on the dressing gown
    b += rect(1418, 566, 22, 18, "#6a6a5a", 3)
    b += rect(430, 540, 24, 18, "#5a2a2e", 3)
    b += line(470, 548, 482, 562, "#e8dcc0", 2)
    b += rect(0, 610, 120, 40, "#2a1a14", 0, op(.4))
    return b

# 2 ------------------------------------------------ Stolz watches Oblomov eat
def stolz_dinner():
    b = wall("#a89a78", "#9a8c6a", "#4a3220", 620)
    b += window(110, 150, 260, 300, sky=("#a8b0b8", "#d4d2c0"), rain=False, curtain="#9a7a66", seed=4)
    b += glow(260, 330, 420, "#f2ead0", .35) + rug(800, 810, 520, "#6a3a38")
    b += table(820, 560, 640, 240, "#e4dcc4")
    b += plate(680, 556, "#b87a40", 1.2) + plate(960, 556, "#c89048", 1.2) + plate(820, 580, "#8a5a2c", 1.0)
    b += rect(780, 500, 70, 52, "#c8d0d8", 5) + rect(796, 482, 14, 20, "#c8d0d8") + cup(1060, 560, 1.0)
    b += oblomov(540, 800, 2.1, 1, sit=True, seat="#5a3a2a", arm=[(30, 80), (90, 110)])
    b += stolz(1130, 800, 2.1, -1, sit=True, seat="#5a3a2a", arm=[(20, 70), (-10, 100)], tilt=.05)
    b += zakhar(1450, 780, 1.8, -1)
    b += path("M880 520 q-4 -26 4 -40", "none", "#ffffff", 5, op(.4))
    return b

# 3 ------------------------------------------------ the slap: Tarantiev thrown out
def door_slap():
    b = wall("#7a6a50", "#6e5e44", "#4a3220", 640)
    b += rect(560, 120, 300, 520, "#2a1a14") + rect(580, 140, 260, 500, "#a8b4b0") + glow(710, 400, 300, "#f2ead0", .35)
    b += rect(560, 110, 300, 14, "#4a3220")
    b += rect(70, 150, 200, 320, "#4a3a2c") + circ(170, 270, 36, "#d9a850") + path("M150 360 L190 360 L170 330 Z", "#6a4a2c")
    b += rect(1180, 180, 220, 300, "#4a3a2c", 6) + rect(1196, 196, 188, 268, "#6a7a74")
    b += rug(800, 790, 520, "#5a3434")
    b += tarantiev(900, 800, 1.85, -1, sit=False, arm=[(20, 40), (14, 10)], arm2=[(30, 70), (60, 90)], tilt=.12)
    b += oblomov(1220, 800, 1.8, -1, arm=[(18, 40), (-30, 20)], arm2=[(10, 70), (0, 114)])
    b += glow(1000, 530, 80, "#ffd0b0", .5)
    b += agafya(560, 800, 1.7, 1, arm=[(10, 60), (20, 20)]) + anisya(400, 800, 1.7, 1, arm=[(10, 60), (20, 20)])
    b += zakhar(1440, 830, 1.7, -1, arm=[(10, 40), (-80, 30)])
    b += line(1405, 560, 1500, 330, "#00000000", 1)
    return b

# 4 ------------------------------------------------ the alley by the sea, dusk
def alley_dusk():
    b = vgrad(0, 0, W, 560, "#2c3a5a", "#9a6a6a", "#e0a870")
    b += glow(1250, 470, 460, "#ffd090", .5)
    b += rect(0, 430, W, 130, "#3c5a7a") + rect(0, 430, W, 8, "#e8b080", 0, op(.6))
    for i in range(7): b += line(900 + i * 70, 470 + i * 14, 1180 + i * 60, 470 + i * 14, "#f0c090", 3, op(.5))
    b += hill(470, "#3a3a50", 7, 14)
    b += rect(0, 540, W, 360, "#6a5a48") + vgrad(0, 540, W, 360, "#7a6a54", "#463a2e")
    b += path("M500 900 L860 540 L1060 540 L1500 900 Z", "#9a8868") + path("M600 900 L900 560 L1020 560 L1380 900 Z", "#a89876", op(.0)) if False else path("M450 900 L850 548 L1050 548 L1550 900 Z", "#a89a78")
    for xx, hh, bs in ((90, 560, 760), (300, 520, 640), (1420, 560, 760), (1180, 420, 600), (860, 300, 560)):
        b += tree(xx, bs, hh, leaf=("#2e4a34", "#3a5a3c", "#264030"), seed=int(xx))
    b += stolz(930, 830, 2.0, -1, coat="#3a3028", arm=[(24, 70), (50, 110)], tilt=.05)
    b += olga_married(1110, 830, 2.0, -1, arm=[(-4, 70), (-40, 40)], tilt=-.05)
    b += line(1020, 590, 1040, 570, "#00000000", 1)
    return b

# 5 ------------------------------------------------ the quiet yard on the Vyborg side
def vyborg_yard():
    b = vgrad(0, 0, W, 560, "#9cc4e0", "#d8e6ee", "#f6ecd0")
    b += ell(300, 120, 190, 40, "#ffffff", op(.7)) + ell(1180, 90, 240, 36, "#ffffff", op(.6))
    b += hill(470, "#6a8a5a", 3, 16) + rect(0, 520, W, 380, "#7a9a58") + vgrad(0, 520, W, 380, "#8aa862", "#587a42")
    b += tufts(8, 560, 880, 40, "#4a6a32")
    b += tree(1480, 560, 360, seed=12) + tree(120, 560, 320, seed=14)
    b += wood_house(480, 640, 640, 260)
    b += rect(0, 700, 400, 200, "#8a7a52", 0, op(.0))
    b += fence(0, 460, 650) + fence(1140, 1600, 650)
    b += rect(0, 650, W, 250, "#b8a478", 0, op(.0))
    b += ell(800, 800, 560, 80, "#a89468", 0, op(.8)) if False else ell(800, 790, 700, 90, "#b4a070")
    b += rect(1200, 720, 200, 60, "#8a6a48") + "".join(rect(1210 + i * 40, 700, 34, 26, "#a87a50", 4) for i in range(5))
    b += cow(300, 780, 1.4, 1)
    b += hen(660, 800, 1.6, 1) + hen(780, 840, 1.5, -1) + hen(920, 800, 1.3, 1, "#c8c0a8") + hen(1020, 860, 1.4, -1, "#c8c0a8")
    b += dog(1180, 860, 1.4, -1) + line(1220, 790, 1300, 700, "#3a2a1c", 3)
    b += woman(1330, 760, 1.2, -1, dress="#6a4a3a", style="bun", arm=[(14, 60), (40, 50)])
    return b

# 6 ------------------------------------------------ Stolz at the door of the Vyborg house
def stolz_arrives():
    b = wall("#b8a47a", "#a8946a", "#5a3a28", 640)
    b += window(1100, 120, 340, 380, sky=("#a8c4d8", "#e0e4d8"), rain=False, curtain="#e8dcc0", seed=6)
    b += glow(1270, 330, 520, "#fff0c0", .35)
    b += rect(100, 150, 180, 320, "#3a2a1c", 6) + rect(116, 166, 148, 288, "#a89a80") + circ(190, 310, 12, "#4a3a2c")
    b += rect(560, 660, 460, 30, "#e8e0cc")
    b += rug(750, 840, 600, "#8a3a3a")
    b += table(620, 590, 380, 230, "#d8c8a4") + samovar(720, 586, 1.2) + cup(540, 590, 1.1) + cup(810, 590, 1.1)
    b += agafya(400, 840, 1.6, 1, arm=[(18, 60), (60, 70)], arm2=[(-4, 70), (6, 110)])
    b += child(300, 840, 1.9, 1) + vanya(880, 840, 1.4, -1)
    b += oblomov_late(1130, 800, 1.8, -1, sit=True, seat="#6a5a3c", tilt=.1)
    b += stolz(1450, 860, 1.8, -1, arm=[(18, 62), (0, 100)])
    b += glow(1300, 400, 100, "#ffffff", .15)
    return b

# 7 ------------------------------------------------ the beggar Zakhar meets Stolz outside the church
def beggar_zakhar():
    b = vgrad(0, 0, W, 520, "#9aa8b4", "#c8ccc4", "#e4dcc4")
    b += hill(420, "#8a8a7a", 5, 10)
    b += rect(0, 500, W, 400, "#8a7c68") + vgrad(0, 500, W, 400, "#9a8a70", "#5a4a38")
    b += rect(0, 700, W, 200, "#7a6040") + "".join(line(0, 700 + i * 36, W, 700 + i * 36, "#4a3622", 3) for i in range(6)) + "".join(line(x, 700, x - 100 + (x - 800) * .3, 900, "#4a3622", 3) for x in range(-200, 1800, 190))
    # church
    b += rect(980, 250, 380, 300, "#e0d8c0") + path("M960 250 L1170 130 L1380 250 Z", "#6a8a6a") + rect(1120, 20, 100, 130, "#e0d8c0") + path("M1110 30 L1170 -40 L1230 30 Z", "#4a6a8a")
    b += circ(1170, -50, 12, GOLD) + rect(1130, 340, 80, 210, "#5a4630") + path("M1130 340 Q1170 290 1210 340 Z", "#5a4630")
    for xx in (1010, 1250): b += rect(xx, 330, 50, 100, "#7a8a98") + path(f"M{xx} 330 Q{xx+25} 300 {xx+50} 330 Z", "#7a8a98")
    b += fence(0, 700, 560, 100, "#6a5238")
    b += tree(120, 560, 360, leaf=("#5a6a3a", "#6a7a40", "#4a5a30"), seed=3) + tree(640, 560, 300, leaf=("#6a6a3a", "#7a7a40", "#5a5a30"), seed=6)
    # carriage behind
    b += horse(520, 660, 1.5, 1) + rect(120, 560, 300, 90, "#2a2a30", 12) + wheel(180, 660, 44) + wheel(360, 660, 44)
    # other beggars: tiny, kept soft
    b += woman(1260, 640, 1.1, -1, dress="#5a5048", style="short") + man(1420, 640, 1.2, -1, coat="#4a4238", trousers="#3a3228")
    b += zakhar(980, 850, 1.9, -1, coat="#4a4a50", arm=[(18, 60), (60, 40)], arm2=[(-4, 70), (6, 110)], tilt=.15)
    b += stolz(560, 850, 1.9, 1, coat="#3a3028", arm=[(14, 66), (24, 112)])
    b += man(330, 840, 1.9, 1, coat="#3a3a4a", trousers="#2a2a34", hair="#5a4a3a", style="short", wide=1.15)
    return b

ITEMS = [
 dict(name="s07_shabby_study", fn=shabby_study, part="4.V", para=1,
      alt="The study a year and a half later: Oblomov slumped on the sofa in a patched gown, Zakhar with a patch on his elbow, cobwebs and faded curtains.",
      focus=[[0.5,0.55],[0.35,0.55],[0.8,0.6]], fx=None, fig={"caption": "The faded study", "caption_ru": "Поблёкший кабинет"}, art_part=False),
 dict(name="s07_stolz_dinner", fn=stolz_dinner, part="4.VI", para=72,
      alt="At the dinner table Stolz puts down his fork and watches Oblomov eat with appetite while Zakhar waits by the door.",
      focus=[[0.5,0.55],[0.37,0.6],[0.66,0.6]], fx=None, fig={"caption": "Stolz watches him eat", "caption_ru": "Штольц смотрит, как он ест"}, art_part=False),
 dict(name="s07_the_slap", fn=door_slap, part="4.VII", para=98,
      alt="Tarantiev stumbles back with a hand to his cheek, Oblomov stands pale with anger, Zakhar points to the door and the two women watch.",
      focus=[[0.5,0.55],[0.56,0.55],[0.8,0.55]], fx=None, fig=None, art_part=False),
 dict(name="s07_alley_dusk", fn=alley_dusk, part="4.VIII", para=84,
      alt="At dusk Stolz and Olga walk silently along a garden alley by the sea, their quiet life uneasy.",
      focus=[[0.5,0.55],[0.62,0.7],[0.78,0.5]], fx=None, fig={"caption": "The alley at dusk", "caption_ru": "Аллея в сумерках"}, art_part=False),
 dict(name="s07_vyborg_yard", fn=vyborg_yard, part="4.IX", para=2,
      alt="The quiet yard of Agafya's house on the Vyborg side: hens, a cow, a dog on its chain, a wooden fence and a sunny sky.",
      focus=[[0.5,0.55],[0.4,0.78],[0.72,0.82]], fx=None, fig={"caption": "The quiet Vyborg yard", "caption_ru": "Тихий двор Выборгской стороны"}, art_part=False),
 dict(name="s07_stolz_arrives", fn=stolz_arrives, part="4.IX", para=120,
      alt="Oblomov wakes from his daydream and sees Stolz standing in the doorway while Agafya hurries the children away.",
      focus=[[0.5,0.55],[0.7,0.65],[0.93,0.6]], fx=None, fig=None, art_part=False),
 dict(name="s07_beggar_zakhar", fn=beggar_zakhar, part="4.XI", para=1,
      alt="Outside a church on the Vyborg side Stolz and a friend meet the old beggar Zakhar, who has taken off his cap.",
      focus=[[0.5,0.55],[0.62,0.6],[0.34,0.6]], fx=None, fig={"caption": "Old Zakhar on the road", "caption_ru": "Старый Захар на дороге"}, art_part=False),
]

if __name__ == "__main__":
    meta = [{k: v for k, v in it.items() if k != "fn"} for it in ITEMS]
    for it in ITEMS:
        artlib._ids[0] = 0
        open(f"art/{it['name']}.svg", "w").write(svg(it['fn']()))
    json.dump(meta, open("art_meta_s07.json", "w"), ensure_ascii=False, indent=1)

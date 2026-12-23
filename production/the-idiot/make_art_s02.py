#!/usr/bin/env python3
"""The Idiot, segment 02 (1.VII - 1.XIII): seven pictures."""
import os, json, sys
sys.dont_write_bytecode = True
import artlib
from artlib import *
from chars import *


def sofa_(x, y, w=380, col="#5a2e34"):
    return rect(x - w / 2, y - 150, w, 120, col, 22) + rect(x - w / 2 - 22, y - 118, 52, 118, col, 18) + rect(x + w / 2 - 30, y - 118, 52, 118, col, 18) + rect(x - w / 2 + 20, y - 60, w - 40, 56, "#00000022", 14)


def door(x, y, w, h, col="#4a3024", knob=True, open_=None):
    b = rect(x - 12, y - 12, w + 24, h + 12, "#2a1a14", 3)
    if open_:
        b += rect(x, y, w, h, open_)
    else:
        b += rect(x, y, w, h, col, 3) + rect(x + 14, y + 16, w - 28, h * .38, "#00000026", 4) + rect(x + 14, y + h * .5, w - 28, h * .4, "#00000026", 4)
        if knob: b += circ(x + w - 16, y + h * .55, 6, GOLD)
    return b


# ------------------------------------------------------------------ a. Epanchin drawing room
def epanchin_room():
    b = wall("#b79a62", "#a68a52", "#4a2e22", 640)
    b += window(1030, 120, 300, 340, sky=("#aab0b8", "#d4d6d4"), rain=False, curtain="#6a2a34", seed=4)
    b += frame(210, 150, 190, 150, "#5a6a58") + frame(470, 200, 130, 110, "#6a5a48")
    b += rug(760, 790, 620, "#7a3434")
    b += sofa_(380, 690, 420, "#6a3a3c")
    b += table(1230, 640, 260, 150, "#d9cfb6") + samovar(1180, 632, .8) + cup(1300, 640, .9)
    b += lizaveta(330, 760, 1.5, arm=[(20, 60), (60, 20)], sit=True, seat="#6a3a3c") if False else ""
    b += lizaveta(300, 770, 1.62, arm=[(30, 40), (70, 0)], arm2=[(-4, 60), (4, 104)])
    b += alexandra(500, 790, 1.5, tilt=-3)
    b += adelaida(650, 800, 1.5, flip=-1)
    b += aglaya(820, 790, 1.55, flip=-1, arm=[(20, 50), (36, 20)])
    b += myshkin_town(1030, 840, 1.75, flip=-1, arm=[(26, 50), (50, 20)])
    b += epanchin(1420, 800, 1.55, flip=-1)
    return b


# ------------------------------------------------------------------ b. Ivolgin flat corridor
def ivolgin_corridor():
    b = rect(0, 0, W, H, "#7a6a4e")
    b += "".join(rect(x, 0, 12, 640, "#6a5a40", 0, op(.6)) for x in range(20, W, 80))
    b += rect(0, 560, W, 80, "#00000030") + rect(0, 640, W, 8, "#00000040")
    b += vgrad(0, 640, W, 260, "#4a3626", "#1e120e")
    b += "".join(line(800 + (x - 800) * .5, 640, x, H, "#000", 3, op(.25)) for x in range(-500, 2200, 140))
    # runner
    b += path("M560 900 L1040 900 L930 640 L670 640 Z", "#6a3030") + path("M600 900 L650 640 M1000 900 L950 640", "none", GOLD, 4, op(.5))
    # doors left (three), far end door with light
    for i, x in enumerate((60, 330, 560)):
        b += door(x, 180, 150, 400, "#4a3024")
    b += door(1160, 180, 150, 400, "#4a3024") + door(1390, 180, 150, 400, "#5a3a28")
    b += rect(740, 290, 120, 350, "#2a1a14") + rect(750, 300, 100, 340, "#c8b890") + glow(800, 460, 190, "#ffd89a", .55)
    b += lamp(1030, 300, .5, "#c8603c", True) if False else ""
    b += glow(800, 120, 340, "#ffc873", .5) + line(800, 0, 800, 100, "#2a1a14", 4) + path("M770 100 L830 100 L850 150 L750 150 Z", "#c8603c") + ell(800, 152, 40, 7, "#fff0c0")
    # shabby details: coat hooks, a small chest
    b += rect(1150, 560, 170, 80, "#3a261c", 4) + rect(1160, 548, 150, 16, "#5a3a28", 4)
    b += rect(30, 120, 4, 40, "#2a1a14") + "".join(circ(1380 + i * 40, 120, 6, "#2a1a14") for i in range(4))
    b += kolya(700, 840, 1.8, flip=-1, arm=[(26, 50), (60, 20)])
    b += myshkin(960, 850, 1.75, flip=-1)
    # his bundle
    b += rect(1030, 720, 70, 60, "#6a5a48", 8) + line(1030, 750, 1100, 750, "#3a2a20", 4)
    b += g(path("M-20 -30 L20 -30 L24 0 L-24 0 Z", "#6a5a48"), 1090, 860, 1.6)
    return b


# ------------------------------------------------------------------ c. the General's tale
def general_tale():
    b = wall("#8f8466", "#7e7458", "#40291f", 650)
    b += window(110, 150, 260, 320, sky=("#8a929c", "#b8bcc0"), rain=True, curtain="#5a4a42", seed=8)
    b += frame(560, 160, 150, 190, "#4a4a3a") + frame(1260, 150, 170, 130, "#4a5a50")
    b += rug(840, 800, 640, "#5e3a34")
    b += sofa_(1170, 700, 380, "#5a4a4c")
    b += table(700, 640, 240, 150, "#c9c0a8") + cup(660, 646, .9) + cup(760, 648, .9)
    b += nina(1100, 790, 1.45, arm=[(20, 60), (50, 50)], sit=True, seat="#5a4a4c") if False else ""
    b += nina(1040, 790, 1.5, sit=True, seat="#40291f")
    b += varya(1290, 800, 1.5, flip=-1, tilt=2)
    b += ivolgin(540, 800, 1.7, arm=[(30, 40), (70, -10)], arm2=[(-8, 60), (30, 78)])
    b += myshkin(260, 850, 1.7, arm=[(16, 60), (20, 108)]) if False else ""
    b += myshkin_town(830, 800, 1.55, flip=-1, sit=True, seat="#40291f")
    b += kolya(1440, 830, 1.7, flip=-1)
    return b


# ------------------------------------------------------------------ d. Nastasya Filippovna enters
def nastasya_enters():
    b = wall("#6a6a50", "#5e5e46", "#33201a", 650)
    # the open doorway to the hall on the right, lit
    b += rect(1090, 100, 380, 600, "#2a1a14") + rect(1110, 120, 340, 580, "#a89870") + glow(1280, 400, 360, "#ffe0a0", .55)
    b += rect(1130, 130, 6, 560, "#00000030") + rect(1410, 140, 36, 560, "#4a3024", 0, op(.8))
    b += lamp(520, 620, .9, "#c8603c") + table(520, 620, 230, 150, "#d4cab0")
    b += rug(560, 810, 560, "#5a2e34")
    b += frame(150, 140, 190, 150, "#4a5a50") + frame(780, 160, 130, 170, "#6a5a48")
    b += nina(300, 790, 1.5, sit=True, seat="#40291f", flip=1)
    b += varya(120, 830, 1.5, tilt=3) if False else ""
    b += varya(470, 790, 1.5, flip=1)
    b += ganya(720, 830, 1.8, flip=-1, arm=[(10, 60), (4, 112)], arm2=[(-4, 40), (-10, 20)])
    b += kolya(880, 830, 1.6, flip=-1)
    b += myshkin_town(960, 850, 1.8, flip=-1, arm=[(14, 60), (24, 110)])
    b += nastasya(1260, 850, 2.05, flip=-1, dress="#2e1a2e", arm=[(24, 50), (10, 4)])
    # her fur mantle and muff
    b += path("M1180 560 C1230 520 1330 520 1380 560 L1390 660 L1170 660 Z", "#d8d0c6", op(.9)) if False else ""
    return b


# ------------------------------------------------------------------ e. Rogozhin and company burst in
def rogozhin_crowd():
    b = rect(0, 0, W, H, "#50382c") + "".join(rect(x, 0, 12, 620, "#432e24", 0, op(.7)) for x in range(10, W, 70))
    b += rect(0, 620, W, 280, "#2a1814") + rect(0, 612, W, 12, "#00000050")
    b += "".join(line(800 + (x - 800) * .5, 620, x, H, "#000", 3, op(.3)) for x in range(-500, 2200, 140))
    b += glow(800, 200, 520, "#ffc873", .45) + line(800, 0, 800, 70, "#2a1a14", 4) + path("M766 70 L834 70 L860 130 L740 130 Z", "#b85a3a") + ell(800, 132, 44, 8, "#fff0c0")
    # coat rack with coats
    for i, x in enumerate((70, 150, 230)):
        b += path(f"M{x} 150 L{x-40} 260 L{x-50} 520 L{x+50} 520 L{x+44} 260 Z", ["#3a2c28", "#2a3040", "#4a3a30"][i])
    b += rect(30, 140, 260, 14, "#2a1a14", 4)
    b += rect(1260, 100, 300, 420, "#2a1a14") + rect(1274, 114, 272, 406, "#7a6a54") + glow(1410, 300, 220, "#ffd89a", .4)
    # people
    b += varya(1130, 800, 1.55, flip=-1, arm=[(30, 20), (60, -30)])
    b += ganya(1300, 840, 1.8, flip=-1, arm=[(30, 20), (70, -30)], arm2=[(-12, 40), (-30, 10)])
    b += myshkin_town(1480, 850, 1.7, flip=-1)
    b += nastasya(820, 840, 2.0, flip=1, dress="#2e1a2e", arm=[(26, 50), (40, 20)])
    b += rogozhin(560, 860, 2.0, flip=1, coat="#3a2c28", arm=[(30, 30), (60, -20)])
    b += keller(380, 830, 1.7, flip=1)
    b += ferdyshchenko(250, 810, 1.6, flip=1)
    b += gentleman(960, 790, 1.5, flip=-1, coat="#3a3844")
    b += peasant(110, 820, 1.55, flip=1, coat="#4a4638")
    return b


# ------------------------------------------------------------------ f. the Litaynaya tavern
def litaynaya_tavern():
    b = wall("#6a4a34", "#5a3c2a", "#2e1c14", 650)
    b += window(1180, 130, 280, 330, sky=("#9aa2aa", "#c8cac8"), rain=False, curtain=None, garden=False, seed=11)
    # snow-thaw street seen through the window: roofs
    b += path("M1180 360 L1260 300 L1340 360 Z", "#6a6a74") + rect(1200, 350, 240, 110, "#8a8478")
    # shelves of bottles
    b += rect(80, 150, 420, 14, "#2a1a10") + rect(80, 300, 420, 14, "#2a1a10")
    for i in range(9):
        b += rect(100 + i * 44, 90, 22, 60, ["#3a5a3a", "#6a3a20", "#2a4a5a"][i % 3], 5) + rect(100 + i * 44, 240, 22, 60, ["#6a3a20", "#3a5a3a", "#8a6a3a"][i % 3], 5)
    b += rect(620, 130, 380, 14, "#2a1a10") + glow(800, 330, 300, "#ffc873", .45)
    b += table(760, 640, 520, 190, "#d6c9a6")
    b += rect(560, 618, 30, 40, "#3a5a3a", 6) + rect(566, 596, 18, 24, "#3a5a3a", 4)   # decanter
    b += rect(640, 622, 20, 22, "#e8e4d4", 4) + rect(930, 624, 20, 22, "#e8e4d4", 4) + plate(800, 650, "#a8602c", .8)
    b += lamp(1000, 640, .75, "#b85a3a")
    b += ivolgin(640, 830, 1.7, sit=True, seat="#3a261c", flip=1, arm=[(30, 40), (60, 20)], coat="#3c3a46")
    b += kolya(1300, 860, 1.9, flip=-1)
    b += myshkin_town(1000, 880, 1.8, flip=-1, sit=True, seat="#3a261c") if False else ""
    b += myshkin_town(1130, 880, 1.8, flip=-1)
    b += rect(60, 700, 200, 8, "#00000030")
    return b


# ------------------------------------------------------------------ g. Nastasya Filippovna's evening
def nastasya_evening():
    b = wall("#4a2a3a", "#3e2230", "#2a1816", 650)
    # fireplace
    b += rect(60, 280, 330, 370, "#2a1c22") + rect(90, 360, 270, 290, "#0e0808") + rect(40, 260, 370, 30, "#6a5040", 6)
    b += glow(225, 560, 260, "#ff9a3a", .6) + "".join(path(f"M{190+i*28} 640 C{180+i*28} 590 {215+i*28} 580 {205+i*28} 540 C{240+i*28} 580 {250+i*28} 620 {230+i*28} 640 Z", c) for i, c in enumerate(("#e8602a", "#ffb84a", "#e8602a")))
    b += candle(130, 260, .9) + candle(320, 260, .9)
    b += frame(150, 90, 150, 140, "#6a5a48")
    b += window(1180, 110, 260, 340, sky=("#2a3040", "#4a5060"), rain=False, curtain="#7a2a40", garden=False)
    b += piano(1520, 800, .9) if False else ""
    b += rug(800, 800, 700, "#7a3040")
    b += sofa_(780, 710, 440, "#5a2a44")
    b += table(1300, 650, 220, 150, "#2a1a20") + candle(1300, 645, .9)
    b += lamp(560, 640, .0001, "#c8603c", False) if False else ""
    b += glow(800, 120, 600, "#ffc873", .35)
    # chandelier
    b += line(800, 0, 800, 80, "#b58a42", 5) + ell(800, 90, 110, 14, "#b58a42") + "".join(candle(800 + d, 96, .45) for d in (-90, -45, 0, 45, 90))
    b += nastasya(780, 790, 1.55, sit=True, seat="#5a2a44", dress="#1e1218", flip=1) if False else ""
    b += nastasya(780, 800, 1.95, sit=True, seat="#4a2038", dress="#1e1620", arm=[(20, 50), (46, 30)])
    b += totsky(540, 800, 1.7, flip=1, arm=[(20, 50), (30, 30)])
    b += epanchin(1000, 810, 1.7, flip=-1)
    b += ferdyshchenko(1140, 830, 1.7, flip=-1, arm=[(30, 20), (50, -20)])
    b += ganya(300, 860, 1.75, flip=1)
    b += myshkin_town(1440, 870, 1.9, flip=-1)
    b += lady(1250, 800, 1.5, flip=-1, dress="#a8486a")
    b += door(1530, 130, 90, 500, "#3a261c") if False else ""
    return b


ITEMS = [
    dict(name="s02_epanchin_drawing_room", fn=epanchin_room, part="1.VII", para=1,
         alt="In the Epanchins' drawing room the ladies laugh warmly at the young prince who has just told his stories.",
         focus=[[0.5, 0.58], [0.2, 0.6], [0.65, 0.65]], fx=None, fig={"caption": "The prince among the Epanchins", "caption_ru": "Князь у Епанчиных"}, art_part=False),
    dict(name="s02_ivolgin_corridor", fn=ivolgin_corridor, part="1.VIII", para=1,
         alt="Kolya leads the prince with his small bundle along the narrow corridor of the Ivolgins' third-floor flat.",
         focus=[[0.5, 0.55], [0.44, 0.7], [0.6, 0.7]], fx=None, fig=None, art_part=False),
    dict(name="s02_general_tale", fn=general_tale, part="1.VIII", para=85,
         alt="General Ivolgin tells his tall tale in the shabby drawing room while Nina Alexandrovna and Varya listen uneasily.",
         focus=[[0.5, 0.58], [0.34, 0.6], [0.7, 0.62]], fx=None, fig={"caption": "General Ivolgin's tall tale", "caption_ru": "Рассказ генерала Иволгина"}, art_part=False),
    dict(name="s02_nastasya_enters", fn=nastasya_enters, part="1.IX", para=1,
         alt="Nastasya Filippovna appears in the lit doorway of the Ivolgins' drawing room and everyone freezes, Ganya most of all.",
         focus=[[0.55, 0.55], [0.8, 0.6], [0.45, 0.7]], fx="flicker", fig={"caption": "Nastasya Filippovna arrives", "caption_ru": "Приход Настасьи Филипповны"}, art_part=False),
    dict(name="s02_rogozhin_crowd", fn=rogozhin_crowd, part="1.X", para=31,
         alt="Rogozhin and his rowdy company crowd the hall of the flat, with Nastasya Filippovna laughing among them.",
         focus=[[0.5, 0.58], [0.35, 0.65], [0.76, 0.65]], fx="flicker", fig={"caption": "Rogozhin's company bursts in", "caption_ru": "Ватага Рогожина"}, art_part=False),
    dict(name="s02_litaynaya_tavern", fn=litaynaya_tavern, part="1.XII", para=1,
         alt="In a back room of a tavern on Litaynaya Street, the old General sits with a decanter while Kolya and the prince look on.",
         focus=[[0.5, 0.58], [0.4, 0.62], [0.78, 0.7]], fx="flicker", fig=None, art_part=False),
    dict(name="s02_nastasya_evening", fn=nastasya_evening, part="1.XIII", para=1,
         alt="At Nastasya Filippovna's evening the guests sit in a candle-lit drawing room by the fire as the prince arrives.",
         focus=[[0.5, 0.6], [0.5, 0.6], [0.88, 0.7]], fx="flicker", fig={"caption": "Nastasya Filippovna's evening", "caption_ru": "Вечер у Настасьи Филипповны"}, art_part=False),
]

if __name__ == "__main__":
    os.makedirs("art", exist_ok=True)
    meta = []
    for it in ITEMS:
        artlib._ids[0] = 0
        open(f"art/{it['name']}.svg", "w").write(svg(it['fn']()))
        meta.append({k: v for k, v in it.items() if k != "fn"})
    json.dump(meta, open("art_meta_s02.json", "w"), ensure_ascii=False, indent=1)

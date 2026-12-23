#!/usr/bin/env python3
"""The Idiot, segment 01 (1.I-1.VI): eight illustrations."""
import os, json, sys, math
sys.dont_write_bytecode = True
import artlib
from artlib import *
from chars import *

def fog(y0, y1, col="#cfcfc4", o=.5, bands=5):
    out = ""
    for i in range(bands):
        yy = y0 + (y1 - y0) * i / bands
        out += rect(0, yy, W, (y1 - y0) / bands + 30, col, 0, op(f"{o*(1-i/bands*.5):.2f}"))
    return out

def pole(x, base, h, col="#2a2622"):
    return line(x, base, x, base - h, col, 8) + line(x - 34, base - h + 22, x + 34, base - h + 22, col, 6) + line(x - 24, base - h + 50, x + 24, base - h + 50, col, 5)

def bench(x, y, w, col="#6a4a2c"):
    return rect(x, y - 100, w, 18, col, 5) + rect(x + 14, y - 82, 14, 82, "#3a281a") + rect(x + w - 28, y - 82, 14, 82, "#3a281a")

# 1 ------------------------------------------------ the train in fog
def train_fog():
    b = vgrad(0, 0, W, 560, "#c9c8b8", "#d8d4bf", "#bdbcae")
    b += glow(1000, 340, 420, "#f2ead0", .4)
    b += rect(0, 470, W, 430, "#6a6a5a") + vgrad(0, 470, W, 430, "#7a7a68", "#4a4a40")
    b += tufts(4, 480, 560, 30, "#8a8a70")
    for i, (px, base, h) in enumerate(((140, 560, 300), (420, 540, 230), (680, 528, 170), (880, 520, 120))):
        b += pole(px, base, h, "#3a3630")
    b += path("M140 262 Q420 330 420 330 Q680 358 680 358 Q880 400 880 400", "none", "#3a3630", 2)
    # rails converging to vanishing point at ~ (1040, 500)
    for dx in (-1, 1):
        b += path(f"M{1040+dx*18} 506 L{1040+dx*470} 900", "none", "#2a2824", 9)
        b += path(f"M{1040+dx*18} 506 L{1040+dx*700} 900", "none", "#2a2824", 5, op(.4))
    for i in range(12):
        t = (i / 12) ** 1.6
        yy = 520 + t * 380
        b += line(1040 - 500 * t - 40, yy, 1040 + 500 * t + 40, yy, "#3c3126", 4 + t * 12, op(.8))
    b += fog(380, 640, "#d4d0bc", .55, 6)
    # the locomotive coming straight on
    b += ell(1040, 640, 240, 40, "#2a2824", op(.45))
    b += path("M880 560 L880 410 Q880 380 920 380 L1160 380 Q1200 380 1200 410 L1200 560 Q1200 610 1160 616 L920 616 Q880 610 880 560 Z", "#1f1e22")
    b += rect(920, 330, 240, 60, "#26252a", 6) + rect(1010, 290, 56, 46, "#26252a") + path("M996 292 L1080 292 L1096 262 L980 262 Z", "#3a3836")
    b += circ(1040, 470, 62, "#2c2b30") + circ(1040, 470, 48, "#44413c") + glow(1040, 470, 300, "#ffe9a8", .85) + circ(1040, 470, 30, "#fff4cc")
    b += rect(900, 590, 280, 26, "#7a2a22") + rect(880, 620, 320, 12, "#3a3630")
    b += circ(930, 510, 10, "#e8d88a") + circ(1150, 510, 10, "#e8d88a")
    # smoke
    r = R(8)
    for i in range(16):
        b += ell(1040 + r.uniform(-60, 220) * (i / 14), 250 - i * 14 + r.uniform(-10, 10), 70 + i * 6, 40 + i * 3, "#a9a69a", op(f"{.55 - i*.02:.2f}"))
    b += fog(520, 900, "#cfcab4", .22, 4)
    return b

# 2 ------------------------------------------------ the third-class carriage
def carriage():
    b = rect(0, 0, W, 900, "#6a4a2c") + "".join(rect(x, 0, 6, 700, "#4a301c", 0, op(.5)) for x in range(0, W, 70))
    b += rect(0, 640, W, 260, "#3a2a1c") + rect(0, 620, W, 24, "#2a1c12")
    # window with fog, between the two travellers
    b += rect(500, 90, 600, 420, "#2a1a10", 8) + vgrad(520, 110, 560, 380, "#bdbcae", "#d6d2bd", "#c5c3b0")
    b += path("M520 470 L1080 470 L1080 490 L520 490 Z", "#8a8a76") + pole(640, 470, 190, "#7a786c") + pole(900, 470, 120, "#9a988a")
    b += line(800, 110, 800, 490, "#2a1a10", 12) + rect(520, 110, 560, 380, "#d8d4c0", 0, op(.25))
    b += ell(840, 330, 160, 40, "#c0bfae", op(.5))
    # overhead lamp + luggage rack
    b += rect(380, 60, 840, 14, "#3a281a") + rect(420, 66, 6, 40, "#3a281a") + rect(1170, 66, 6, 40, "#3a281a")
    b += rect(780, 30, 40, 30, "#a8802c", 4) + glow(800, 90, 360, "#ffc873", .35)
    # benches
    b += rect(220, 462, 380, 24, "#7a5632", 6) + rect(230, 330, 22, 140, "#5a3a22") + rect(1010, 462, 380, 24, "#7a5632", 6) + rect(1350, 330, 22, 140, "#5a3a22")
    b += rect(230, 486, 360, 154, "#4a301c") + rect(1020, 486, 360, 154, "#4a301c")
    # Rogozhin (left, sheepskin coat, facing right) and Myshkin (right, cloak)
    b += rogozhin(340, 640, 1.95, 1, sit=True, arm=[(26, 58), (74, 110)], coat="#1e1a1a")
    b += myshkin(1260, 640, 1.95, -1, sit=True, arm2=[(20, 70), (4, 130)])
    b += ell(1075, 612, 36, 28, "#8a7a5a") + line(1060, 596, 1090, 600, "#5a4a30", 3)  # the bundle on his knees
    # the clerk with the red nose
    b += gentleman(1470, 640, 1.9, -1, coat="#5a4a3a", sit=True) if False else ""
    b += lebedev(1480, 640, 1.9, -1, coat="#6a5a46", sit=True, arm=[(14, 60), (-10, 110)]) if False else ""
    return b

# 3 ------------------------------------------------ the Epanchin house
def house_street():
    b = vgrad(0, 0, W, 520, "#bfc2c4", "#d6d4c8", "#cfc8b4")
    b += rect(0, 470, W, 430, "#6e6a5c") + vgrad(0, 540, W, 360, "#7a7464", "#3e3a34")
    # a row of street houses far left and right
    for x0, col in ((-40, "#a49a86"), (1120, "#9a9484")):
        b += rect(x0, 190, 520, 340, col) + "".join(rect(x0 + 30 + i * 82, 230 + j * 100, 40, 62, "#58606a") for i in range(6) for j in range(3)) + rect(x0 - 10, 180, 540, 18, "#7a7060")
    # the big house in the middle
    b += rect(430, 150, 740, 400, "#d8c9a0") + rect(430, 130, 740, 28, "#a89a70") + rect(400, 118, 800, 20, "#6a6660")
    for j in range(3):
        for i in range(8):
            lit = (i + j) % 3 == 0
            b += rect(466 + i * 88, 186 + j * 108, 46, 70, "#e8c070" if lit else "#4a5058") + line(489 + i * 88, 186 + j * 108, 489 + i * 88, 256 + j * 108, "#d8c9a0", 3) + rect(458 + i * 88, 178 + j * 108, 62, 8, "#b8a878")
    b += rect(740, 420, 120, 130, "#3a2a22") + rect(728, 408, 144, 18, "#a89a70") + rect(760, 440, 80, 110, "#5a3a28")
    b += rect(430, 540, 740, 30, "#8a8a80")
    b += glow(800, 480, 260, "#ffc873", .35)
    # fog
    b += fog(0, 300, "#d6d2c2", .3, 4)
    # puddles
    b += ell(500, 700, 240, 26, "#9aa0a6", op(.6)) + ell(1180, 780, 300, 30, "#9aa0a6", op(.5)) + ell(840, 640, 140, 14, "#aab0b4", op(.5))
    # lamp-post
    b += rect(1090, 300, 12, 270, "#2a2a2c") + path("M1074 300 L1118 300 L1106 262 L1086 262 Z", "#3a3a3a") + glow(1096, 280, 120, "#ffd890", .4)
    # a sledge-cab: horse and cabman
    b += horse(260, 730, 1.15, 1, "#4a3224") + g(rect(-20, -100, 200, 40, "#2a2a2c", 6) + circ(10, -40, 44, "#1c1c20") + circ(170, -40, 44, "#1c1c20") + path("M0 -160 L180 -160 L170 -100 L0 -100 Z", "#26282e"), 280, 730, 1.0)
    b += peasant(470, 740, 1.5, -1, coat="#4a4a5a")
    # the Prince arriving on foot with his bundle
    b += myshkin(1260, 860, 1.55, -1, arm=[(10, 60), (-6, 116)])
    b += ell(1196, 740, 18, 22, "#8a7a5a")
    return b

# 4 ------------------------------------------------ the anteroom, the footman and the Prince
def anteroom():
    b = wall("#8a7658", "#7a664a", "#4a3226", 640)
    # door to the study, with brass handle
    b += rect(640, 180, 280, 460, "#3a2418", 6) + rect(662, 204, 108, 190, "#4a2e20") + rect(790, 204, 108, 190, "#4a2e20") + rect(662, 420, 108, 190, "#4a2e20") + rect(790, 420, 108, 190, "#4a2e20") + circ(900, 420, 10, GOLD)
    b += rect(620, 160, 320, 26, "#2a1a10", 4)
    # coat-rack with a great coat, and a candle bracket
    b += rect(1280, 130, 14, 510, "#2a1a10") + path("M1230 150 L1344 150", "none", "#2a1a10", 10) + path("M1236 164 C1190 300 1210 440 1250 560 L1330 560 C1360 440 1350 300 1300 164 Z", "#3a3a48")
    b += rect(150, 140, 160, 220, "#c9b98a", 4) + rect(162, 152, 136, 196, "#4a5a60") + path("M162 330 Q230 220 298 300 L298 348 L162 348 Z", "#2c3a3e")
    b += window(1000, 220, 200, 240, ("#b6b8b6", "#cfcfc4"), rain=False, curtain=None, garden=False)
    # the footman (big, in livery, sitting at a table, surprised)
    b += rect(260, 520, 260, 14, "#4a301c") + rect(280, 534, 14, 106, "#2a1a10") + rect(486, 534, 14, 106, "#2a1a10")
    b += servant(400, 640, 1.9, 1, arm=[(20, 62), (66, 98)], coat="#2a3a4a")
    # the Prince, on a hall chair, hands on the bundle, calm
    b += g(rect(-60, -100, 120, 16, "#4a2e1c", 5) + rect(-56, -86, 14, 86, "#3a2418") + rect(42, -86, 14, 86, "#3a2418") + rect(-60, -240, 14, 146, "#3a2418"), 960, 640, 1.9)
    b += myshkin(970, 640, 1.9, -1, sit=True, arm=[(26, 70), (64, 130)], arm2=[(12, 80), (40, 138)])
    b += ell(1060, 560, 34, 26, "#8a7a5a")
    return b

# 5 ------------------------------------------------ the General's study
def study():
    b = wall("#5a4a38", "#4a3a2a", "#3a2418", 650)
    # bookcases
    for x0 in (60, 1180):
        b += rect(x0, 110, 360, 540, "#3a2418", 6)
        for r_ in range(5):
            yy = 130 + r_ * 100
            b += rect(x0 + 14, yy + 80, 332, 8, "#2a1810")
            rr = R(x0 + r_)
            xx = x0 + 18
            while xx < x0 + 336:
                w_ = rr.randint(14, 30)
                b += rect(xx, yy + 80 - rr.randint(56, 76), w_, 78, rr.choice(["#7a2a2a", "#2a4a3a", "#4a3a6a", "#8a6a2a", "#3a4a6a", "#5a4630"]))
                xx += w_ + 2
    b += window(620, 150, 360, 300, ("#b9bcbc", "#d4d2c4"), rain=False, curtain="#2e4a34", garden=False)
    b += rug(800, 800, 520, "#4a2430")
    b += epanchin(800, 650, 1.55, -1, arm=[(18, 70), (-52, 100)], arm2=[(-8, 62), (-46, 122)])
    # the desk
    b += rect(520, 560, 580, 30, "#2a1a10", 6) + rect(540, 590, 540, 70, "#3a2418") + rect(560, 590, 30, 80, "#2a1810") + rect(1010, 590, 30, 80, "#2a1810")
    b += rect(560, 548, 500, 14, "#2c4a38", 3)
    b += lamp(1010, 550, .8, "#2e6a48") + g(rect(-30, -4, 60, 10, "#cfc8b4"), 760, 548, 1.0) + g(rect(-26, -50, 26, 50, "#e8e0cc") + path("M-4 -50 L24 -90", "none", "#2a1a10", 4), 700, 546, 1.0)
    # the General behind the desk, the Prince before it, Ganya aside
    b += myshkin(560, 830, 1.85, 1, arm=[(10, 64), (22, 118)])
    b += ganya(1190, 830, 1.8, -1, arm=[(10, 66), (-8, 118)])
    return b

# 6 ------------------------------------------------ the portrait of Nastasya Filippovna
def portrait_scene():
    b = wall("#3f4a3e", "#35402f", "#2c1c14", 700)
    b += rect(0, 700, W, 200, "#2a1c14")
    b += glow(800, 300, 700, "#f0d8a0", .25)
    # the photograph: large cream card with a pale face, dark hair, wine dress
    cx, top = 800, 120
    b += rect(cx - 220, top, 440, 560, "#1c1612", 8) + rect(cx - 206, top + 14, 412, 532, "#e6dfc8", 3)
    b += rect(cx - 170, top + 50, 340, 460, "#8e8a7c") + path(f"M{cx-170} {top+510} L{cx-170} {top+330} Q{cx} {top+250} {cx+170} {top+330} L{cx+170} {top+510} Z", "#5a1e2c")
    b += path(f"M{cx-140} {top+510} Q{cx-100} {top+400} {cx} {top+380} Q{cx+100} {top+400} {cx+140} {top+510} Z", "#6e2638")
    b += path(f"M{cx-64} {top+120} C{cx-80} {top+30} {cx+80} {top+30} {cx+64} {top+120} C{cx+60} {top+200} {cx+34} {top+250} {cx} {top+262} C{cx-34} {top+250} {cx-60} {top+200} {cx-64} {top+120} Z", "#1a1416")
    b += ell(cx, top + 170, 50, 66, "#efe0d0") + path(f"M{cx-66} {top+130} C{cx-60} {top+60} {cx+60} {top+60} {cx+66} {top+130} C{cx+40} {top+100} {cx-40} {top+100} {cx-66} {top+130} Z", "#1a1416")
    b += ell(cx - 20, top + 168, 7, 4, "#2a1c1c") + ell(cx + 20, top + 168, 7, 4, "#2a1c1c") + path(f"M{cx-14} {top+206} Q{cx} {top+214} {cx+14} {top+206}", "none", "#8a3a3a", 4)
    b += rect(cx - 30, top + 236, 60, 40, "#efe0d0") + path(f"M{cx-52} {top+300} L{cx} {top+330} L{cx+52} {top+300}", "none", "#efe0d0", 6)
    # Ganya's hand holding it (left), Myshkin's face leaning in (right), the General behind
    b += ganya(300, 900, 2.5, 1, arm=[(30, 100), (110, 200)])
    b += myshkin_town(1320, 900, 2.5, -1, arm=[(-20, 80), (-70, 176)])
    return b

# 7 ------------------------------------------------ the Epanchin drawing room: the ladies meet the Prince
def drawing_room():
    b = wall("#8a5a62", "#7a4a54", "#4a3022", 640)
    b += window(100, 150, 300, 330, ("#c6c8c6", "#dcd8c8"), rain=False, curtain="#4a2a3c", garden=True)
    b += piano(1450, 640, 1.15) + frame(560, 120, 190, 150, "#556a5a") + frame(1140, 140, 160, 120, "#6a5a4a")
    b += rug(800, 830, 640, "#5a2a3a")
    # sofa
    b += rect(430, 470, 540, 120, "#3a4a3e", 20) + rect(430, 560, 540, 60, "#4a5a4a", 12) + rect(400, 500, 50, 120, "#3a4a3e", 14) + rect(950, 500, 50, 120, "#3a4a3e", 14)
    b += rect(450, 620, 16, 24, "#2a1a10") + rect(930, 620, 16, 24, "#2a1a10")
    b += alexandra(520, 625, 1.35, 1, sit=True) + adelaida(900, 625, 1.35, -1, sit=True)
    b += aglaya(710, 625, 1.45, 1, sit=True)
    b += lamp(210, 640, .7, "#c8603c")
    b += lizaveta(1200, 700, 1.7, -1, sit=True, seat="#5a3a2a") if False else ""
    b += lizaveta(1160, 800, 1.75, -1, arm=[(-16, 70), (-60, 100)])
    b += epanchin(1370, 800, 1.55, -1, arm=[(10, 70), (-14, 110)])
    b += myshkin_town(290, 850, 1.9, 1, arm=[(18, 64), (30, 118)])
    return b

# 8 ------------------------------------------------ Switzerland: the village, Marie and the children
def swiss_village():
    b = vgrad(0, 0, W, 560, "#7fb0d8", "#bcd8ea", "#f0e8d0")
    # snow peaks
    b += path("M-40 520 L180 250 L260 320 L420 120 L580 320 L700 220 L900 420 L1120 200 L1300 380 L1460 260 L1680 520 Z", "#c9d4dc")
    b += path("M420 120 L360 230 L400 210 L430 250 L470 200 L500 230 Z", "#ffffff") + path("M1120 200 L1060 300 L1100 280 L1130 320 L1170 270 L1200 300 Z", "#ffffff") + path("M180 250 L130 330 L170 310 L200 350 L230 300 Z", "#ffffff")
    b += hill(500, "#5f7f6a", 11, 30) + hill(560, "#4f8a48", 12, 26)
    # waterfall
    b += path("M980 420 C990 520 975 600 985 700 L1030 700 C1020 600 1030 520 1020 420 Z", "#e8f4fa", None, 0, op(.85)) + ell(1008, 710, 60, 14, "#e8f4fa", op(.7))
    # chalets and church
    b += house(300, 640, .8, "#b88a5a", "#5a3a28")
    b += rect(660, 520, 90, 120, "#e8e0d0") + path("M650 522 L705 440 L760 522 Z", "#6a3a2a") + rect(694, 380, 22, 70, "#e8e0d0") + path("M690 384 L705 330 L720 384 Z", "#6a3a2a")
    b += hill(660, "#5a9a50", 14, 18) + rect(0, 700, W, 200, "#5a9a50") + vgrad(0, 700, W, 200, "#5a9a50", "#3a6a38")
    b += tufts(15, 700, 880, 50, "#2e5a2c")
    for x_ in (110, 1430, 1520):
        b += tree(x_, 700, 260, "#3a2a1c", ("#2f5a3a", "#3a6a44", "#264a32"), x_)
    # flowers
    r = R(21)
    for _ in range(70):
        b += circ(r.uniform(0, W), r.uniform(720, 890), 4, r.choice(["#f4e8a0", "#f0f0f0", "#e08aa0"]))
    # Marie on the stone, children around, the Prince standing
    b += ell(780, 800, 120, 36, "#8a8a84") + ell(780, 780, 100, 40, "#a4a49c")
    b += woman(780, 800, 1.55, 1, dress="#7a6a58", hair="#6a4a30", style="long", sit=True, tilt=4)
    for i, (xx, col) in enumerate(((560, "#a8484a"), (640, "#4a6aa0"), (940, "#6a8a4a"), (1010, "#a07a3a"))):
        b += child(xx, 840 + (i % 2) * 20, 1.4, 1 if xx < 780 else -1, col, "#c8a060")
    b += myshkin_town(1230, 860, 1.9, -1, coat="#4a5060", arm=[(14, 60), (30, 112)])
    return b

ITEMS = [
 dict(name="s01_fog_train", fn=train_fog, part="1.I", para=1, alt="A train comes out of the November fog towards St Petersburg, its headlamp glowing, telegraph poles fading behind it.",
      focus=[[.5,.5],[.65,.52],[.3,.4]], fx=None, fig=None, art_part=True),
 dict(name="s01_third_class_carriage", fn=carriage, part="1.I", para=2, alt="In a third-class carriage the dark Rogozhin in a sheepskin coat sits facing the fair prince in his Swiss cloak, a misty window between them.",
      focus=[[.5,.5],[.2,.55],[.8,.55]], fx=None, fig={"caption": "Two travellers face to face", "caption_ru": "Двое друг против друга"}, art_part=False),
 dict(name="s01_epanchin_house", fn=house_street, part="1.II", para=1, alt="General Epanchin's tall house on a wet misty morning; the prince with his bundle walks towards it past a cab.",
      focus=[[.5,.45],[.78,.9],[.18,.8]], fx=None, fig={"caption": "The General's house", "caption_ru": "Дом генерала Епанчина"}, art_part=False),
 dict(name="s01_anteroom", fn=anteroom, part="1.II", para=37, alt="In the anteroom the footman talks with the Prince, who sits on a hall chair with his bundle, beside the General's study door.",
      focus=[[.5,.5],[.25,.7],[.62,.7]], fx=None, fig={"caption": "In the anteroom", "caption_ru": "В передней"}, art_part=False),
 dict(name="s01_study", fn=study, part="1.III", para=1, alt="General Epanchin at his desk in a book-lined study looks at the prince standing before him; Ganya waits by the wall.",
      focus=[[.5,.5],[.5,.6],[.35,.75]], fx=None, fig={"caption": "The General's study", "caption_ru": "В кабинете генерала"}, art_part=False),
 dict(name="s01_portrait", fn=portrait_scene, part="1.III", para=63, alt="Ganya holds out the photograph of Nastasya Filippovna and the prince bends to look at it, struck by her face.",
      focus=[[.5,.4],[.5,.35],[.8,.55]], fx=None, fig={"caption": "The portrait", "caption_ru": "Портрет"}, art_part=False),
 dict(name="s01_drawing_room", fn=drawing_room, part="1.V", para=19, alt="In the drawing room the three Epanchin sisters sit on the sofa while their mother and the General look at the prince.",
      focus=[[.5,.55],[.4,.6],[.2,.7]], fx=None, fig=None, art_part=False),
 dict(name="s01_swiss_village", fn=swiss_village, part="1.VI", para=1, alt="A Swiss mountain village with a waterfall and a church; Marie sits on a stone among the children while the prince stands near.",
      focus=[[.5,.5],[.5,.85],[.75,.5]], fx=None, fig={"caption": "Marie and the children", "caption_ru": "Мари и дети"}, art_part=False),
]

if __name__ == "__main__":
    os.makedirs("art", exist_ok=True)
    meta = []
    for it in ITEMS:
        artlib._ids[0] = 0
        open(f"art/{it['name']}.svg", "w").write(svg(it['fn']()))
        meta.append({k: v for k, v in it.items() if k != "fn"})
    json.dump(meta, open("art_meta_s01.json", "w"), ensure_ascii=False, indent=1)

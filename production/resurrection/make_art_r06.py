#!/usr/bin/env python3
"""Resurrection, pictures r06 (2.XXIV - 2.XXXVI): Petersburg drawing room, Shustova's room, Toporov's study, the theatre box, the prison hospital, the convoy leaving, the heat-stricken convict."""
import os, json, sys
sys.dont_write_bytecode = True
import artlib
from artlib import *

def nekh(x, y, s=1.0, flip=1, **k):
    k.setdefault("coat", "#2a2a36")
    return man(x, y, s, flip, hair="#3a281c", style="short", beard=("#3a281c", 36), moust="#3a281c", tall=1.04, **k)

def maslova(x, y, s=1.0, flip=1, **k):
    k.setdefault("dress", "#8a8a8c")
    return woman(x, y, s, flip, hair="#1c1416", style="scarf", **k)

def grey_man(x, y, s=1.0, flip=1, **k):
    return man(x, y, s, flip, coat="#7a7a76", trousers="#68675f", hair="#2a2220", style="short", **k)

def soldier(x, y, s=1.0, flip=1, **k):
    b = man(0, 0, 1, 1, coat="#7a7a52", trousers="#4a4a3a", hair="#3a2a20", style="short", moust="#3a2a20", arm=[(18, 50), (30, 70)])
    b += line(34, -20, 42, -330, "#2a2018", 7) + line(42, -330, 44, -352, "#c8ccd0", 5)
    return g(b, x, y, s, flip)

def sofa(x, y, w=380, col="#5a2e34", flip=1):
    return g(rect(-w / 2, -150, w, 120, col, 22) + rect(-w / 2 - 22, -118, 52, 118, col, 18) + rect(w / 2 - 30, -118, 52, 118, col, 18) + rect(-w / 2 + 20, -60, w - 40, 56, "#00000022", 14), x, y, 1, flip)

def drawing_room():
    b = wall("#c9b79a", "#b5a07e", "#4a3022", 640)
    b += window(1100, 120, 260, 330, sky=("#d9d4c4", "#efe6cf"), rain=False, garden=False, curtain="#5a6a7a")
    b += frame(300, 150, 160, 200, "#7a8a78") + frame(560, 190, 120, 150, "#8a7a66")
    b += rug(760, 800, 620, "#5a3040")
    b += g(rect(-110, -200, 220, 200, "#6a4a38", 6) + rect(-96, -186, 190, 150, "#3a2820", 3), 1470, 640, 1)
    # stout aunt on a sofa at the left
    b += sofa(300, 700, 380, "#5a6a52")
    b += woman(300, 640, 1.0, 1, dress="#4a3a52", hair="#bdb8b0", style="bun", sit=True, wide=1.4, arm=[(30, 60), (60, 80)])
    # tea table
    b += table(800, 620, 300, 200, "#efe8d6")
    b += samovar(720, 640, .62) + cup(860, 628, 1.0) + cup(910, 636, .9) + plate(800, 614, "#d49a52", .6)
    # silver spirit kettle
    b += path("M846 590 C846 560 884 560 884 590 Z", "#d4d8dc") + rect(840, 590, 50, 14, "#9aa0a6", 3)
    # Mariette in light summer dress, seated, little finger raised
    b += woman(1010, 820, 1.0, -1, dress="#e6c9a8", hair="#3a2a24", style="bun", sit=True, seat="#6a2a34", wide=1.1, arm=[(-16, 60), (-44, 40)])
    # Nekhludov seated, left of the table
    b += nekh(590, 810, .98, 1, sit=True, seat="#5a3a2c")
    return b

def shustova():
    b = rect(0, 0, W, 640, "#bdb29a") + "".join(rect(x, 0, 6, 640, "#a99d84") for x in range(0, W, 70))
    b += rect(0, 560, W, 80, "#00000022") + vgrad(0, 640, W, 260, "#6a5038", "#2a1c14")
    b += window(1060, 130, 300, 340, sky=("#bcc9d4", "#e4e6df"), rain=False, garden=False, curtain=None)
    # gymnasium boy on window sill
    b += man(1210, 478, .55, -1, coat="#3a4256", trousers="#2c3040", hair="#4a3024", style="short", sit=True, arm=[(14, 50), (30, 40)])
    # shabby sofa
    b += sofa(520, 760, 440, "#6a5a48")
    # Lida, pale girl, hands nervous
    b += woman(470, 700, .98, 1, dress="#7a6a7a", hair="#5a4030", style="long", sit=True, arm=[(20, 50), (36, 20)])
    # mother in apron-like dark dress standing
    b += woman(300, 820, 1.0, 1, dress="#4a4036", hair="#8a8480", style="bun", arm=[(10, 70), (30, 90)])
    # aunt in white blouse with leather belt
    b += woman(640, 700, .98, -1, dress="#ece8dc", hair="#6a5040", style="bun", sit=True)
    # broken armchair with Nekhludov
    b += g(rect(-60, -110, 120, 24, "#5a3a2a", 6) + rect(-70, -230, 20, 140, "#5a3a2a", 6) + rect(-56, -86, 10, 86, "#3a281c") + rect(46, -86, 10, 86, "#3a281c") + path("M-40 -110 L-20 -60 L-60 -50 Z", "#7a6a5a"), 1000, 790, 1)
    b += nekh(1000, 790, .98, -1, sit=True)
    # table with a cup, a samovar in the corner and plant
    b += table(780, 720, 160, 150, "#c9c0ac") + cup(790, 716, .8)
    b += g(rect(-18, -50, 36, 50, "#8a5a3a", 4) + "".join(ell(dx, -80 + dy, 22, 14, "#4a6a3a") for dx, dy in ((-14, 0), (14, -14), (0, -30))), 1450, 640, 1.2)
    return b

def toporov():
    b = rect(0, 0, W, 680, "#4a5a4a") + "".join(rect(x, 0, 10, 680, "#3e4e3e") for x in range(0, W, 90))
    b += rect(0, 590, W, 90, "#00000030") + vgrad(0, 680, W, 220, "#4a3020", "#1c120e")
    # icon corner with lamp, big portrait
    b += rect(150, 150, 200, 290, "#2a1a14", 6) + rect(168, 168, 164, 254, "#b8902f", 4) + ell(250, 270, 40, 52, "#e4b89a") + path("M205 420 C210 340 290 340 295 420 Z", "#7a2a2a")
    b += glow(250, 100, 150, "#ffd27a", .5) + line(250, 60, 250, 140, "#9a7a30", 3) + ell(250, 148, 12, 16, "#d94a2a")
    b += rect(1100, 90, 260, 340, "#6a4a2a", 6) + rect(1116, 106, 228, 308, "#c8bca0") + ell(1230, 220, 54, 66, "#e4b89a") + path("M1170 410 C1180 300 1280 300 1290 410 Z", "#2a3a6a") + rect(1210, 290, 40, 16, "#c8a03a")
    # windows with cold light
    b += window(620, 120, 280, 330, sky=("#c8d4de", "#e8e6dc"), rain=False, garden=False, curtain="#2e3a30")
    # Toporov: thin bald man at desk, writing; visible from front-side, sat behind desk
    b += man(840, 690, 1.0, -1, coat="#20262e", hair="#d8d2c8", style="bald", sit=True, seat="#3a2418", arm=[(-30, 70), (-70, 70)], arm2=[(-24, 70), (-50, 80)], wide=.8)
    # desk
    b += rect(430, 600, 760, 30, "#2a1a14") + rect(450, 630, 40, 200, "#2a1a14") + rect(1130, 630, 40, 200, "#2a1a14") + rect(440, 580, 740, 30, "#1c3a2c") + rect(460, 560, 100, 20, "#e6dfcf") + rect(1030, 560, 70, 24, "#2a1a14")
    b += rect(780, 573, 130, 8, "#efe9dc")
    # Nekhludov standing before the desk, seen from behind-ish at right
    b += nekh(1320, 880, 1.1, -1)
    # empty chair
    b += g(rect(-40, -90, 80, 14, "#3a2418", 5) + rect(-38, -76, 10, 76, "#3a2418") + rect(28, -76, 10, 76, "#3a2418") + rect(-42, -210, 12, 130, "#3a2418", 5), 260, 840, 1)
    return b

def theatre():
    b = vgrad(0, 0, W, H, "#1c1018", "#3a1a20")
    # stage far, bright
    b += glow(800, 330, 520, "#ffd27a", .6) + rect(520, 250, 560, 240, "#d9a85c", 6) + rect(540, 270, 520, 200, "#e8c786") + rect(520, 490, 560, 22, "#5a2a28")
    b += rect(470, 190, 70, 330, "#7a1e2c") + rect(1060, 190, 70, 330, "#7a1e2c") + path("M470 190 Q800 120 1130 190 L1130 250 Q800 190 470 250 Z", "#8a2434")
    b += "".join(path(f"M{x} 270 q4 40 0 80", "none", "#c8a060", 3, op(.4)) for x in range(600, 1020, 60))
    # actress tiny
    b += g(woman(0, 0, 1, 1, dress="#f0d0d0", hair="#2a1a1a", style="bun"), 800, 470, .36)
    # horseshoe tiers: boxes with tiny audience
    for i, y in enumerate((120, 250, 380)):
        b += path(f"M0 {y} Q330 {y+90} 470 {y+110} L470 {y+130} Q330 {y+110} 0 {y+40} Z", "#7a2a30") + path(f"M1600 {y} Q1270 {y+90} 1130 {y+110} L1130 {y+130} Q1270 {y+110} 1600 {y+40} Z", "#7a2a30")
        for k in range(5):
            xs = 60 + k * 80
            b += circ(xs, y + 20 + k * 14, 11, SKIN2) + rect(xs - 12, y + 32 + k * 14, 24, 30, ("#3a3a5a", "#6a2a3a", "#2a4a3a")[k % 3], 6)
            b += circ(1600 - xs, y + 20 + k * 14, 11, SKIN2) + rect(1600 - xs - 12, y + 32 + k * 14, 24, 30, ("#6a2a3a", "#3a3a5a", "#2a4a3a")[k % 3], 6)
    # chandelier
    b += line(800, 0, 800, 70, "#9a7a30", 4) + glow(800, 110, 190, "#ffd27a", .6) + path("M740 100 L860 100 L840 130 L760 130 Z", "#d9a850") + "".join(circ(748 + i * 24, 94, 6, "#ffefb0") for i in range(6))
    # foreground box: dark rail
    b += nekh(760, 840, 1.1, 1)
    b += rect(0, 700, W, 200, "#4a1620") + rect(0, 680, W, 34, "#b58a42") + rect(0, 714, W, 20, "#7a5a28")
    b += path("M0 734 Q200 780 400 734 T800 734 T1200 734 T1600 734 L1600 900 L0 900 Z", "#5a1a26")
    # Mariette seated, glittering; Nekhludov behind
    b += woman(560, 890, 1.1, 1, dress="#e8c8d4", hair="#2a1e22", style="bun", sit=True, seat="#6a1a28", arm=[(20, 50), (46, 24)])
    b += glow(560, 500, 150, "#ffd27a", .2)
    return b

def hospital():
    b = rect(0, 0, W, 900, "#dcd8c8") + rect(0, 0, W, 90, "#cfcbbb")
    b += rect(0, 620, W, 280, "#8a6a4a") + "".join(line(x, 620, 800 + (x - 800) * 2.4, 900, "#6a4e34", 3) for x in range(0, 1700, 100))
    b += rect(0, 580, W, 50, "#a8a090")
    # long corridor: doors on left, barred windows on right, perspective narrow
    for i in range(5):
        x = 100 + i * 270
        b += rect(x, 150, 160, 440, "#8a6a40", 6) + rect(x + 14, 164, 132, 410, "#9a7a4a") + circ(x + 134, 380, 8, "#d4b060") + rect(x + 40, 190, 80, 50, "#5a4428")
    b += path("M1420 150 L1600 90 L1600 640 L1420 600 Z", "#e8e4d4")
    b += rect(1440, 220, 140, 220, "#bcd0dc") + "".join(line(1440 + i * 35, 220, 1440 + i * 35, 440, "#2a2a2a", 6) for i in range(5)) + line(1440, 330, 1580, 330, "#2a2a2a", 5)
    b += path("M1420 640 L1600 650 L1600 900 L1420 840 Z", "#f0e8c0", e=op(.35))
    # nurse's stool + a basin
    b += g(rect(-50, -70, 100, 12, "#5a3a2a", 4) + rect(-40, -60, 10, 60, "#3a2418") + rect(30, -60, 10, 60, "#3a2418"), 1180, 760, 1)
    b += maslova(950, 840, 1.12, 1, arm=[(6, 60), (4, 100)], arm2=[(-10, 70), (-22, 90)])
    b += nekh(560, 840, 1.12, 1, arm=[(20, 70), (40, 110)])
    b += glow(1000, 400, 400, "#ffeec0", .25)
    return b

def convoy():
    b = vgrad(0, 0, W, 480, "#e8d49a", "#f4e8bc")
    b += circ(1180, 130, 70, "#fff6d8") + rect(0, 470, W, 230, "#c8b890")
    # houses lining the street, perspective
    for i, (x, hh, c) in enumerate(((0, 420, "#c9b89a"), (230, 360, "#b8c0b0"), (430, 320, "#d8b88a"))):
        b += rect(x, 480 - hh, 200 + i * 20, hh + 200, c) + "".join(rect(x + 24 + j * 54, 480 - hh + 40 + k * 90, 28, 52, "#4a4450") for j in range(3) for k in range(max(1, hh // 90 - 1)))
    for i, (x, hh, c) in enumerate(((1400, 420, "#c9b89a"), (1190, 350, "#d0b090"), (1010, 300, "#b0b8a8"))):
        b += rect(x, 480 - hh, 200, hh + 200, c) + "".join(rect(x + 24 + j * 54, 480 - hh + 40 + k * 90, 28, 52, "#4a4450") for j in range(3) for k in range(max(1, hh // 90 - 1)))
    # street: cobbles in perspective
    b += path("M0 900 L0 600 L560 470 L1040 470 L1600 600 L1600 900 Z", "#9a9484")
    b += "".join(line(800 + (x - 800) * .2, 470, x, 900, "#7a7466", 3, op(.5)) for x in range(-400, 2000, 150))
    # prison wall and open gate on the left-centre background
    b += rect(560, 380, 480, 110, "#8a7e6a") + rect(740, 300, 120, 190, "#4a3e32") + path("M740 300 Q800 240 860 300 Z", "#4a3e32") + rect(762, 340, 76, 150, "#1c1612")
    # columns of grey prisoners coming through the gate and down the street
    rows = ((800, 500, .22), (790, 540, .28), (780, 590, .36), (770, 650, .46), (760, 730, .6), (750, 840, .78))
    for k, (cx, cy, s) in enumerate(rows):
        for j in (-1, 0, 1):
            xx = cx + j * 120 * s * 1.3 + (k % 2) * 10
            if k % 2 == 0:
                b += grey_man(xx, cy, s * 1.0, 1)
            else:
                b += grey_man(xx, cy, s, -1)
        b += soldier(cx - 230 * s * 1.1, cy, s, 1) + soldier(cx + 230 * s * 1.1, cy, s, -1)
    # cart with sacks, near
    b += g(rect(-120, -90, 240, 44, "#6a4a2a", 4) + circ(-70, -30, 40, "#3a281c") + circ(70, -30, 40, "#3a281c") + ell(-30, -120, 60, 34, "#b8a47a") + ell(40, -120, 56, 30, "#a89468"), 1260, 840, 1)
    b += horse(1480, 850, .62, -1)
    # dust haze
    b += rect(0, 460, W, 300, "#f0e0b0", 0, op(.18)) + ell(800, 880, 700, 60, "#cfc08a", op(.3))
    return b

def faint():
    b = vgrad(0, 0, W, 460, "#f0e0a0", "#f8f0cc") + circ(300, 120, 80, "#fffbe4")
    # shops on the right, with awning and tea table at a window
    b += rect(980, 120, 620, 520, "#c8a878") + rect(980, 120, 620, 34, "#8a5a38")
    b += rect(1040, 240, 220, 260, "#2a2018") + rect(1050, 250, 200, 240, "#6a8aa0") + line(1150, 250, 1150, 490, "#2a2018", 8)
    b += rect(1320, 230, 230, 300, "#e8d49a") + path("M1300 220 L1570 220 L1590 270 L1280 270 Z", "#8a2a2a")
    b += table(1230, 600, 150, 120, "#efe8d6")
    b += rect(1180, 570, 30, 20, "#e6e6e0") + circ(1260, 576, 12, "#f4f4f0")
    b += "".join(rect(x, 540 - j * 20, 80, 20, "#8a6a40") for j, x in enumerate((1450, 1460, 1470)))
    b += rect(360, 460, 620, 180, "#c8bfa8") + rect(360, 400, 620, 60, "#d8c8a0", 0, op(.7))
    # left houses
    b += rect(0, 160, 360, 480, "#b8b0a0") + "".join(rect(40 + j * 90, 220 + k * 120, 46, 70, "#4a4450") for j in range(3) for k in range(3))
    # street
    b += rect(0, 640, W, 260, "#a8a090") + "".join(line(x, 640, x - 300 + x * .4, 900, "#8a8474", 3, op(.5)) for x in range(0, 1700, 140))
    b += rect(0, 630, W, 20, "#c4bca8") + ell(800, 880, 900, 70, "#c8b888", op(.3))
    # crowd, backs turned, around the fallen (a low grey shape seen over shoulders)
    # the pail and the pancake cap lie on the stones
    b += rect(868, 760, 34, 30, "#6a6a70", 3) + ell(885, 760, 17, 5, "#2a3a46") + ell(430, 790, 44, 10, "#1c1c1e") + ell(430, 786, 40, 7, "#2a2a2a")
    figs = ((470, 790, .7), (540, 730, .6), (790, 730, .6), (880, 790, .72), (700, 700, .5), (620, 700, .5))
    for k, (x, y, s) in enumerate(figs):
        b += man(x, y, s, 1 if k % 2 else -1, coat=("#5a4a3a", "#3a4a5a", "#6a5a4a", "#4a3a3a")[k % 4], trousers="#2a2420", hair="#3a2a20", style="short")
    b += woman(900, 740, .6, -1, dress="#7a4a4a", hair="#8a7a6a", style="scarf")
    # policeman in white tunic, kneeling-ish: tall, bareheaded
    b += man(560, 840, .85, 1, coat="#e4dfd0", trousers="#2a3a5a", hair="#6a4a30", style="bald", beard=("#6a4a30", 30), arm=[(14, 50), (24, 90)], arm2=[(20, 60), (36, 100)])
    b += ell(700, 830, 120, 22, "#6e6e6a") + ell(780, 818, 34, 16, "#8a8a84") + circ(800, 812, 18, SKIN2) + ell(700, 842, 120, 10, "#00000030")
    # convoy soldier looking at his heel, apart; cart with prisoners moving off to the right
    b += soldier(240, 830, .85, -1)
    return b

ITEMS = [
    dict(name="r06_petersburg_tea", fn=drawing_room, part="2.XXIV", para=8, alt="In the Petersburg drawing room Mariette pours tea at a silver kettle for Nekhludov while the old countess sits on a sofa.",
         fig={"caption": "Tea with Mariette", "caption_ru": "Чай у Mariette"}, art_part=False),
    dict(name="r06_shustova_room", fn=shustova, part="2.XXV", para=11, alt="In a small shabby room a pale young woman sits on a sofa, her mother and aunt near her, a schoolboy on the window sill; Nekhludov in a broken armchair.",
         fig={"caption": "In Lida Shustova's room", "caption_ru": "У Лиды Шустовой"}, art_part=False),
    dict(name="r06_toporov_study", fn=toporov, part="2.XXVII", para=20, alt="A thin bald official writes at a green desk under an icon lamp and a portrait while Nekhludov stands before him.",
         fig={"caption": "Toporov's study", "caption_ru": "Кабинет Топорова"}, art_part=False),
    dict(name="r06_theatre_box", fn=theatre, part="2.XXVIII", para=5, alt="In a theatre box with a red velvet rail, Mariette and Nekhludov look toward a bright stage, tiers of boxes around them.",
         fig={"caption": "The box at the theatre", "caption_ru": "Ложа в театре"}, art_part=False),
    dict(name="r06_prison_hospital", fn=hospital, part="2.XXIX", para=30, alt="In the long corridor of the Moscow prison hospital Nekhludov stands facing Maslova in her grey gown and white kerchief.",
         fig={"caption": "In the prison hospital", "caption_ru": "В тюремной больнице"}, art_part=False),
    dict(name="r06_convoy_leaves", fn=convoy, part="2.XXXIV", para=15, alt="On a hot July street the gate opens and a long column of grey convicts and guards with rifles marches out, a cart with sacks behind.",
         fig={"caption": "The convoy leaves the prison", "caption_ru": "Партия выходит из тюрьмы"}, art_part=False),
    dict(name="r06_heat_stroke", fn=faint, part="2.XXXVI", para=10, alt="In the July heat a crowd gathers on a street around a fallen convict, a policeman, a pail and a cap on the stones.",
         fig={"caption": "In the July heat", "caption_ru": "В июльскую жару"}, art_part=False),
]

if __name__ == "__main__":
    os.makedirs("art", exist_ok=True)
    meta = []
    for it in ITEMS:
        artlib._ids[0] = 0
        open(f"art/{it['name']}.svg", "w").write(svg(it["fn"]()))
        meta.append({k: it[k] for k in ("name", "part", "para", "alt", "fig", "art_part")})
    json.dump(meta, open("art_meta_r06.json", "w"), ensure_ascii=False, indent=1)
    print(len(meta), "pictures")

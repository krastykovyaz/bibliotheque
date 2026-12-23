#!/usr/bin/env python3
"""Demons, pictures d08: chapters 3.V and 3.VI (Marie's return, the birth, the night park and the pond, Kirillov's last night)."""
import os, json, sys, math
sys.dont_write_bytecode = True
import artlib
from artlib import *
from chars import *

def marie(x, y, s=1.0, flip=1, **k):
    k.setdefault("dress", "#5a5a6c")
    return woman(x, y, s, flip, hair="#3a2618", style="bun", **k)

def night_sky(top="#0e1224", mid="#1c2440", low="#34405a", h=620):
    b = vgrad(0, 0, W, h, top, mid, low)
    r = R(11)
    for _ in range(60):
        b += circ(r.uniform(0, W), r.uniform(0, h * .6), r.uniform(1, 2.4), "#dfe6f4", op(f"{r.uniform(.3, .8):.2f}"))
    return b

def lantern(x, y, s=1.0, col="#ffc060"):
    b = glow(x, y - 30 * s, 150 * s, col, .75)
    b += g(line(0, -70, 0, -52, "#2a2018", 4) + rect(-12, -56, 24, 36, "#ffd98a", 4) + rect(-15, -60, 30, 7, "#2a2018", 2) + rect(-15, -22, 30, 7, "#2a2018", 2) + circ(0, -38, 8, "#fff4c8"), x, y, s)
    return b

def cart_wheel(x, y, r):
    b = circ(x, y, r, "none", 'stroke="#2a2018" stroke-width="7"')
    for i in range(8):
        a = i * math.pi / 4
        b += line(x, y, x + r * math.cos(a), y + r * math.sin(a), "#2a2018", 3)
    return b

def pine(x, base, h, seed=1, leaf=("#1c3028", "#24382e", "#162620")):
    r = R(seed)
    b = rect(x - 7, base - h * .3, 14, h * .3, "#241812")
    for i in range(7):
        yy = base - h * .22 - i * h * .115
        ww = h * (.28 - i * .03)
        b += path(f"M{x-ww:.0f} {yy:.0f} L{x:.0f} {yy-h*.2:.0f} L{x+ww:.0f} {yy:.0f} Z", r.choice(leaf))
    return b

# ------------------------------------------------------------------ 1 the gate in the rain
def gate_rain():
    b = night_sky("#0c1020", "#1a2238", "#2c3650", 560)
    b += rect(0, 520, W, 380, "#2a2a30") + rect(0, 520, W, 22, "#3a3a44")
    # wet street, puddles reflecting the lantern
    b += ell(820, 800, 360, 40, "#46546e", op(.5)) + ell(500, 860, 220, 26, "#3c4860", op(.5))
    # wooden fence and gate, house behind with one lit window up high
    b += rect(0, 380, W, 150, "#2e2218") + "".join(rect(x, 360, 40, 170, "#3a2a1e") + path(f"M{x} 360 L{x+20} 340 L{x+40} 360 Z", "#3a2a1e") for x in range(0, W, 48))
    b += rect(1020, 150, 440, 380, "#4a3a2c") + path("M1000 160 L1240 70 L1480 160 Z", "#2a2220")
    b += rect(1100, 210, 70, 90, "#ffc873") + glow(1135, 255, 150, "#ffb860", .5) + line(1135, 210, 1135, 300, "#2a1a14", 5) + rect(1330, 210, 70, 90, "#262a3a")
    b += rect(1170, 330, 150, 230, "#241812") + rect(1180, 340, 130, 210, "#33241a")
    b += lantern(1060, 520, 1.1)
    # the cab: a droshky driving off to the left
    b += horse(330, 780, .8, -1, "#3a2a22")
    b += rect(430, 610, 260, 22, "#2a1e1a", 6) + path("M450 610 L450 540 L650 540 L690 610 Z", "#3a2a24") + cart_wheel(500, 700, 62) + cart_wheel(660, 700, 62)
    b += peasant(570, 604, .8, -1, coat="#3a3a42", sit=True)
    # the woman with the umbrella-less cloak, Shatov holding the bag
    b += marie(900, 830, 1.35, 1, dress="#4e4a5e", arm=[(20, 60), (60, 70)])
    b += shatov(1050, 830, 1.4, -1, arm=[(18, 60), (-40, 110)], arm2=[(8, 62), (-30, 140)])
    b += rect(990, 770, 60, 44, "#7a6a50", 4) + circ(1000, 790, 4, "#d8b050") + circ(1040, 790, 4, "#d8b050")
    b += rain(31, 260, .55, "#cfd8ee")
    return b

# ------------------------------------------------------------------ 2 Marie asleep, Shatov in the corner
def sleeping_marie():
    b = wall("#5a4a3a", "#4a3a2c", "#2c1c14", 640)
    b += window(1150, 120, 300, 340, sky=("#0e1424", "#1c2640"), rain=False, curtain=None, garden=False, seed=4)
    # the bed with Marie asleep under Shatov's brown overcoat
    b += rect(190, 640, 760, 40, "#3a2a1c", 6) + rect(190, 560, 20, 200, "#3a2a1c") + rect(930, 590, 20, 170, "#3a2a1c")
    b += rect(210, 560, 720, 90, "#c9c0ac", 14) + ell(300, 556, 100, 38, "#efe9dc") + circ(310, 540, 40, "#e0b496") + path("M268 528 C270 490 350 492 354 534 C336 520 292 520 268 528 Z", "#3a2618")
    b += path("M270 560 L270 540 M290 546 q10 6 24 0", "none", "#3a2a22", 3)
    b += path("M380 572 C440 520 780 524 930 580 L930 660 L380 660 Z", "#5a4030") + path("M450 590 q60 -20 120 0 M640 580 q80 -16 150 6", "none", "#3a281c", 4)
    # icon shelf with a small lamp in the corner
    b += rect(60, 240, 190, 14, "#2a1a10") + rect(90, 130, 70, 108, "#b88a3a", 6) + rect(98, 138, 54, 92, "#4a2c1e") + circ(125, 160, 12, "#d8b090")
    b += line(125, 60, 125, 120, "#8a6a30", 3) + path("M110 120 L140 120 L134 140 L116 140 Z", "#b0262e") + glow(125, 130, 90, "#ff6a40", .6)
    # Shatov in his shabby jacket sits on the floor corner, face in hands; candle on a stool
    b += rect(980, 690, 90, 14, "#4a3424", 3) + rect(990, 704, 12, 90, "#4a3424") + rect(1050, 704, 12, 90, "#4a3424")
    b += candle(1025, 690, 1.1)
    b += shatov(1230, 880, 1.25, -1, sit=True, seat="#4a3424", coat="#6a5238", arm=[(40, 70), (50, 22)], arm2=[(20, 80), (44, 30)])
    b += glow(900, 640, 520, "#ffb060", .3)
    b += rug(560, 840, 420, "#4a2a2c")
    return b

# ------------------------------------------------------------------ 3 knocking at the midwife's window
def midwife_window():
    b = night_sky("#0a0e1c", "#161e34", "#2a3550", 600)
    b += rect(0, 560, W, 340, "#262a2e") + ell(1000, 840, 520, 38, "#3a4458", op(.45))
    # a row of dark wooden houses with shutters; one window thrown open, lit
    for i, (x, c) in enumerate(((60, "#34281e"), (500, "#3a2c20"), (940, "#2e241c"))):
        b += rect(x, 250, 380, 320, c) + path(f"M{x-24} 256 L{x+190} 150 L{x+404} 256 Z", "#1c1612")
        b += rect(x + 40, 330, 90, 120, "#1a1a24") + rect(x + 250, 330, 90, 120, "#1a1a24") + rect(x + 30, 320, 24, 140, "#3f5a46") + rect(x + 126, 320, 24, 140, "#3f5a46")
    # lit open window in the middle house with a figure's silhouette and a candle
    b += rect(750, 330, 90, 120, "#ffc873") + glow(795, 400, 260, "#ffb050", .55) + line(795, 330, 795, 450, "#3a2418", 5)
    b += circ(795, 380, 22, "#2a1a14") + path("M766 450 C766 410 824 410 824 450 Z", "#2a1a14")
    b += rect(1040, 330, 24, 120, "#3f5a46") + rect(1130, 330, 24, 120, "#3f5a46") + rect(1064, 330, 66, 120, "#1a1a24")
    # fence, street lamp
    b += rect(0, 560, W, 14, "#3a2e22") + "".join(rect(x, 520, 22, 70, "#33281e") for x in range(10, W, 44))
    b += rect(1450, 280, 12, 300, "#1c1814") + lantern(1456, 300, 1.2, "#ffd070")
    # Shatov below the window, arm raised, hammering
    b += shatov(690, 840, 1.15, 1, arm=[(30, -50), (50, -130)], arm2=[(-4, 70), (6, 116)])
    b += rain(8, 60, .25, "#b8c4e0")
    return b

# ------------------------------------------------------------------ 4 the newborn
def newborn():
    b = wall("#8a7a62", "#7a6a52", "#4a3224", 640)
    b += window(1100, 110, 320, 380, sky=("#5a6a8a", "#f2c890"), rain=False, curtain="#5a3a3a", garden=False, seed=7)
    b += glow(1260, 300, 620, "#ffd8a0", .5)
    # sofa-bed, Marie propped on the pillow, the child bundled in the crook of her arm
    b += rect(260, 610, 780, 50, "#4a3220", 8) + rect(250, 560, 20, 200, "#4a3220") + rect(1030, 590, 20, 170, "#4a3220")
    b += rect(270, 550, 760, 100, "#e8e0cc", 16) + ell(380, 545, 120, 44, "#f6f0e4") + circ(396, 520, 44, "#e8bea0") + path("M350 500 C354 456 450 458 452 506 C430 490 380 490 350 500 Z", "#3a2618")
    b += circ(412, 526, 3, "#3a2a22") + path("M400 540 q12 8 24 0", "none", "#a85a50", 3)
    b += path("M440 580 C520 540 800 548 1030 600 L1030 660 L440 660 Z", "#6a5a78")
    b += ell(560, 552, 60, 30, "#f6efe0") + circ(530, 546, 22, "#e8bea0") + path("M514 538 q16 -16 32 -2", "none", "#b8946a", 4)
    # Shatov kneeling by the pillow, hands clasped, bright face
    b += shatov(250, 880, 1.3, 1, sit=True, seat="#4a3424", arm=[(40, 70), (62, 100)], arm2=[(30, 80), (60, 100)])
    # midwife leaving at the door, bundle of cloths
    b += rect(1360, 280, 160, 380, "#4a3020") + rect(1372, 292, 136, 356, "#5a3c28") + baba(1290, 840, 1.3, -1, dress="#6a5a64", arm=[(10, 60), (-10, 110)], arm2=[(-10, 60), (-24, 100)])
    # table: teapot, cutlets, bread sent by Kirillov
    b += table(760, 720, 320, 190, "#b8a888") + plate(740, 724, "#a8602c", .9) + cup(850, 722, .9) + samovar(660, 722, .7)
    b += rug(620, 860, 560, "#4a2a2c")
    return b

# ------------------------------------------------------------------ 5 the night park, lanterns among the pines
def park_lanterns():
    b = night_sky("#080c18", "#121a2c", "#222e44", 640)
    b += ell(1200, 120, 70, 70, "#e8e6d8", op(.9)) + glow(1200, 120, 300, "#c8d4f0", .35)
    b += hill(560, "#10182a", 3, 18) + rect(0, 580, W, 320, "#101a16") + tufts(5, 600, 880, 70, "#1c2a22")
    for i, x in enumerate(range(40, 1600, 150)):
        b += pine(x + (i % 3) * 20, 600 + (i % 2) * 24, 380 + (i * 37) % 120, i + 2)
    # grotto: a small stone arch at the left foot of the slope
    b += path("M240 620 C240 520 420 520 420 620 L420 660 L240 660 Z", "#2a2e34") + path("M280 640 C280 570 380 570 380 640 Z", "#080a10") + rect(220, 650, 220, 18, "#3a4048")
    # the little group, small, a lantern held up in the middle; a few apart and one with a rug behind a tree
    xs = (700, 760, 830, 890, 960)
    for j, x in enumerate(xs):
        b += man(x, 800 + (j % 2) * 24, .55, 1 if j < 3 else -1, coat=["#2a2a34", "#3a3028", "#2a3a34", "#343040", "#3a3a3a"][j])
    b += lantern(830, 650, 1.1)
    b += man(1300, 780, .55, -1, coat="#4a4438") + man(1380, 790, .5, -1, coat="#3a3a42")
    b += lantern(1340, 700, .9)
    b += tree(1100, 800, 300, "#1a1410", ("#1c3028", "#24382e"), 4)
    b += ell(800, 840, 420, 30, "#1a2a22", op(.6))
    return b

# ------------------------------------------------------------------ 6 the pond at night
def pond_night():
    b = night_sky("#06080f", "#101626", "#1e2a40", 520)
    b += ell(1150, 150, 62, 62, "#dcdcd0", op(.85)) + glow(1150, 150, 280, "#bcc8e8", .3)
    b += hill(470, "#0c121c", 6, 16)
    b += rect(0, 500, W, 400, "#0c1824")
    b += ell(800, 700, 900, 190, "#16263a") + ell(800, 700, 800, 150, "#1c3048") + ell(700, 650, 300, 40, "#2a4262", op(.5))
    # ripples spreading from the far end, moon track
    for rx, ry in ((1230, 640), (1250, 650), (1280, 660)):
        b += ell(rx, ry, 70 + (rx - 1230) * 1.2, 14 + (rx - 1230) * .2, "none", f'stroke="#9ab4d8" stroke-width="2" opacity=".5"')
    b += ell(1150, 560, 14, 60, "#ccd8f0", op(.18))
    # reeds and weedy banks
    r = R(9)
    for _ in range(90):
        x, y = r.uniform(0, W), r.uniform(790, 900) if r.random() < .5 else r.uniform(560, 620)
        b += line(x, y, x + r.uniform(-12, 12), y - r.uniform(40, 100), "#0a1410", 3)
    b += tree(160, 640, 380, "#0c0a0a", ("#142418", "#1a2c20"), 3) + tree(1480, 620, 340, "#0c0a0a", ("#142418", "#1a2c20"), 5)
    # far off: four tiny lanterns along the bank, tiny dark figures
    for x, y in ((1020, 590), (1050, 596), (1082, 590), (1112, 598)):
        b += lantern(x, y, .35)
    for x in (1030, 1066, 1100):
        b += man(x, 604, .13, -1, coat="#0c0c14", trousers="#0c0c14")
    # a fallen branch and a rowan with late leaves in front
    b += path("M60 900 C300 860 500 880 700 900", "none", "#0c0c10", 14)
    b += rain(40, 20, .15, "#8aa0c8")
    return b

# ------------------------------------------------------------------ 7 Kirillov's room, the icon lamp
def kirillov_room():
    b = wall("#3a3430", "#322c28", "#1c1410", 640)
    b += window(110, 130, 260, 330, sky=("#0a0e18", "#1a2236"), rain=False, curtain=None, garden=False, seed=2)
    # icon corner with a burning lamp
    b += rect(1180, 170, 330, 20, "#2a1810") + rect(1240, 40, 90, 120, "#b88a3a", 6) + rect(1250, 50, 70, 100, "#4a2c1e") + circ(1285, 80, 14, "#d8b090") + path("M1255 150 C1260 110 1310 110 1316 150 Z", "#2a4a7a")
    b += rect(1370, 50, 90, 112, "#b88a3a", 6) + rect(1380, 60, 70, 92, "#3a3a52") + circ(1415, 90, 14, "#d8b090")
    b += line(1285, -10, 1285, 20, "#8a6a30", 3) + glow(1315, 200, 260, "#ff6a40", .65) + path("M1296 190 L1334 190 L1326 214 L1304 214 Z", "#c0262e") + circ(1315, 202, 6, "#ffd070")
    # table: kettle-less samovar, two cups, ink pot, paper, revolver-shape omitted, the cold chicken on a plate
    b += table(620, 650, 560, 220, "#b8a888") + samovar(470, 654, .85) + cup(620, 650) + cup(700, 654, .9) + plate(800, 656, "#c8a050", .9)
    b += rect(560, 624, 80, 22, "#f2eee0") + rect(600, 610, 12, 40, "#2a2a30") + line(606, 610, 640, 560, "#e8e0d0", 4)
    # a small ball lies on the floor
    b += circ(1000, 840, 24, "#a8383a") + ell(1000, 866, 26, 6, "#00000050")
    # Kirillov standing in the middle, slim, upright, hands behind; Pyotr small on the sofa
    b += rect(1080, 590, 340, 60, "#4a3828", 10) + rect(1080, 520, 340, 100, "#5a4632", 12) + rect(1060, 540, 30, 120, "#4a3828", 8)
    b += pyotr(1260, 650, .95, -1, sit=True)
    b += kirillov(900, 880, 1.65, 1, arm=[(-4, 66), (-14, 112)], arm2=[(-6, 70), (-16, 114)])
    b += glow(900, 500, 640, "#ffb060", .22) + rug(760, 870, 520, "#3a2428")
    return b

ITEMS = [
    dict(name="d08_gate_rain", fn=gate_rain, part="3.V", en=9,
         alt="On a rainy night a woman stands at a wooden gate with a cab driving away; a bearded man in a shabby coat takes her small canvas bag under a lantern.",
         fig={"caption": "Marie arrives in the rain", "caption_ru": "Мари приехала под дождём"}, art_part=False),
    dict(name="d08_sleeping_marie", fn=sleeping_marie, part="3.V", en=107,
         alt="In a bare attic by one candle a tired woman sleeps in a narrow bed under a man's coat, while he sits dozing in the corner beneath a small icon lamp.",
         fig={"caption": "The long night in the attic", "caption_ru": "Долгая ночь на чердаке"}, art_part=False),
    dict(name="d08_midwife_window", fn=midwife_window, part="3.V", en=193,
         alt="On a dark rainy street a man in a shabby coat bangs at the shutters of a wooden house; a single window above is lit and a figure leans out.",
         fig={"caption": "Knocking at the midwife's", "caption_ru": "У дома акушерки"}, art_part=False),
    dict(name="d08_newborn", fn=newborn, part="3.V", en=288,
         alt="In the pale light of morning a mother lies on a narrow bed with her newborn in her arm, the father kneels beside her and the midwife leaves.",
         fig={"caption": "A new life in the attic", "caption_ru": "Новая жизнь на чердаке"}, art_part=False),
    dict(name="d08_park_lanterns", fn=park_lanterns, part="3.VI", en=4,
         alt="A night park of tall dark pines under a pale moon; a few small men with a raised lantern wait near a stone grotto, others at a distance.",
         fig={"caption": "The park at night", "caption_ru": "Ночной парк"}, art_part=False),
    dict(name="d08_pond_night", fn=pond_night, part="3.VI", en=49,
         alt="A still dark pond at the far end of a park under a faint moon, ripples fading on the water and four tiny lanterns on the distant bank.",
         fig={"caption": "The far pond", "caption_ru": "Дальний пруд"}, art_part=False),
    dict(name="d08_kirillov_room", fn=kirillov_room, part="3.VI", en=182,
         alt="At night in a bare room a slim dark-bearded man stands upright under a burning icon lamp while a small visitor in a grey coat sits tensely on the sofa.",
         fig={"caption": "Kirillov's last night", "caption_ru": "Последняя ночь Кириллова"}, art_part=False),
]

if __name__ == "__main__":
    os.makedirs("art", exist_ok=True)
    meta = []
    for it in ITEMS:
        artlib._ids[0] = 0
        open(f"art/{it['name']}.svg", "w").write(svg(it['fn']()))
        meta.append({k: v for k, v in it.items() if k != "fn"})
    json.dump(meta, open("art_meta_d08.json", "w"), ensure_ascii=False, indent=1)

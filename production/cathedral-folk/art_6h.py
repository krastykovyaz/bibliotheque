#!/usr/bin/env python3
"""Cathedral Folk, block 6 (I.16 - II.3): the no-people illustrations (II.1 morning, II.1 tea table, II.2 captain's house, II.3 church, carts, empty room)."""
from leskov_common import *

OAK = "#4a2e1c"


# ---------------------------------------------------------------- local helpers (prefix k6_)
def k6_dust(seed, n, x0, x1, y0, y1, col="#fff4d0"):
    r = R(seed)
    return "".join(circ(r.uniform(x0, x1), r.uniform(y0, y1), r.uniform(1.2, 3.2), col, e=op(f"{r.uniform(.3, .8):.2f}")) for _ in range(n))


def k6_far_church(x, y, s=1.0, col="#b4b0c2", shade="#9c98b0"):
    b = rect(-120, -150, 240, 150, col) + rect(-120, -150, 34, 150, shade, 0, e=op(.45))
    b += rect(-170, -200, 44, 200, col) + path("M-170 -200 L-148 -250 L-126 -200 Z", shade)
    b += rect(126, -200, 44, 200, col) + path("M126 -200 L148 -250 L170 -200 Z", shade)
    b += path("M-64 -150 L-64 -230 C-64 -300 -10 -320 0 -362 C10 -320 64 -300 64 -230 L64 -150 Z", col)
    b += line(0, -362, 0, -390, GOLD, 4) + line(-7, -374, 7, -374, GOLD, 3)
    for dx in (-80, 80, -150, 150):
        b += rect(dx - 5, -124, 10, 24, "#4a4660")
    b += rect(-8, -190, 16, 24, "#4a4660")
    return g(b, x, y, s)


def k6_wood_house(x, y, s=1.0, wall_="#c49a68", trim="#efe6d0", roof="#6a4a36"):
    """Modest wooden house with a porch and festive green branches by the door; y = ground line."""
    b = rect(-170, -150, 340, 150, wall_)
    b += "".join(line(-170, yy, 170, yy, "#8a6444", 2, e=op(".55")) for yy in range(-140, 0, 16))
    b += path("M-200 -146 L0 -264 L200 -146 Z", roof) + path("M-184 -146 L0 -244 L184 -146 Z", "#8a5a44", e=op(".35"))
    b += rect(-200, -150, 400, 12, trim)
    for dx in (-128, 74):
        b += rect(dx - 6, -116, 76, 68, trim) + rect(dx, -110, 64, 56, "#9cc0cc")
        b += line(dx + 32, -110, dx + 32, -54, trim, 4) + line(dx, -82, dx + 64, -82, trim, 4)
        b += rect(dx - 20, -110, 14, 56, "#4a6a8a") + rect(dx + 70, -110, 14, 56, "#4a6a8a")
    # door with porch
    b += rect(-26, -112, 52, 112, "#4a6a8a") + circ(16, -54, 3, GOLD) + rect(-44, -8, 88, 10, "#9a8a70") + rect(-30, 2, 60, 6, "#7a6a54")
    # festive branches: green birch sprays bound either side of the door
    for sx in (-40, 40):
        b += line(sx, -4, sx + (-8 if sx < 0 else 8), -120, "#5a4a30", 3)
        r = R(int(sx) + 99)
        for k in range(12):
            yy = -10 - k * 9
            xx = sx + (-14 if sx < 0 else 14) * (1 if k % 2 else -0.3) * (0.8 + r.uniform(0, .7))
            b += ell(xx, yy, 11, 5, r.choice(["#6e9a4a", "#7ea85a", "#5a8240"]), f'transform="rotate({r.uniform(-50, 50):.0f} {xx:.0f} {yy:.0f})"')
    b += rect(-44, -186, 88, 6, "#8a6a40")
    for xx in (-22, 0, 22):
        b += ell(xx, -190, 8, 5, "#e0c060") + ell(xx + 8, -186, 4, 3, "#c84a4a")
    # garden in front of the house
    r = R(77)
    for _ in range(34):
        fx, fy = r.uniform(-300, 300), r.uniform(14, 44)
        b += circ(fx, fy, r.uniform(3, 5.5), r.choice(["#d84a6a", "#f2c04a", "#f4f0e8", "#c4558a"]))
    b += fence(-300, 300, 34, "#e8e0cc")
    return g(b, x, y, s)


def k6_cart(x, y, s=1.0, load="#c8b080"):
    """Peasant cart, x = centre of its bed, y = ground under the wheels; its shafts point right."""
    b = ell(0, 4, 250, 12, "#000000", e=op(".22"))
    b += rect(-150, -120, 300, 22, "#6a4a30", 6) + rect(-150, -170, 12, 52, "#5a3e28") + rect(138, -170, 12, 52, "#5a3e28") + rect(-150, -172, 300, 10, "#5a3e28")
    b += rect(-120, -226, 96, 52, load, 16) + line(-118, -206, -30, -206, "#8a6a40", 4)
    b += rect(-12, -214, 112, 92, "#6a3a22", 8) + line(4, -214, 4, -122, "#c8a060", 5) + line(88, -214, 88, -122, "#c8a060", 5)
    b += ell(-60, -228, 40, 14, "#e8dcc0", e=op(".9")) + ell(-60, -232, 22, 8, "#c8b080")
    b += rect(-170, -252, 40, 24, "#8a7a54", 6) + path("M-166 -252 L-150 -270 L-134 -252 Z", "#6a5a3c")
    b += samovar(128, -226, .34)
    b += carriage_wheel(-100, -52, 52) + carriage_wheel(106, -52, 52)
    b += line(150, -100, 280, -110, "#4a3020", 10)
    return g(b, x, y, s)



# ---------------------------------------------------------------- 1. the morning after the rain
def morning_after():
    b = vgrad(0, 0, W, 600, "#c8c6d8", "#eed6ae", "#fbeccb")
    b += glow(1140, 430, 520, "#fff3c8", .9) + circ(1140, 430, 54, "#fff8e0")
    b += clouds(12, 4, 90, 250, "#fff8ec", .45)
    b += hill(398, "#a9ab94", 3, 14) + hill(446, "#8f9c84", 5, 16)
    b += k6_far_church(520, 500, 1.0) + k6_far_church(1240, 490, .78, "#c0b8c6", "#a8a0b2")
    for x, s, roof in ((210, .62, "#7a5a4a"), (352, .5, "#5a6a5a"), (1380, .6, "#806050"), (1510, .5, "#5e6e62")):
        b += house(x, 548, s, "#e4d6b8", roof, lit=False)
        b += line(x - 170 * s, 548 - 140 * s, x + 170 * s, 548 - 140 * s, "#f8f4e8", 4, e=op(".6"))
    b += tree(64, 600, 360, leaf=("#6f9a5a", "#7fa868", "#5c8450"), seed=4)
    b += tree(1540, 604, 390, leaf=("#6f9a5a", "#7fa868", "#5c8450"), seed=6)
    # river at the foot of the town, washed and still
    b += vgrad(0, 596, W, 96, "#a8c0c8", "#6e8e9c")
    r = R(9)
    for _ in range(26):
        x, yy = r.uniform(0, W), r.uniform(604, 684)
        b += line(x, yy, x + r.uniform(60, 160), yy, "#e8f0f6", 3, e=op(f"{r.uniform(.25, .5):.2f}"))
    for _ in range(14):
        b += ell(r.uniform(0, W), r.uniform(600, 690), r.uniform(120, 260), r.uniform(12, 24), "#fbf6ec", e=op(f"{r.uniform(.25, .5):.2f}"))
    # wooden footbridge
    b += rect(560, 628, 480, 22, "#6a5036", 4) + "".join(rect(x, 600, 12, 56, "#4a3424") for x in (580, 800, 1000, 1020))
    b += grass(684, ("#8fae6a", "#5c7e44"), 7, 90)
    # wet road down to the bank
    b += path("M700 690 L900 690 L1180 900 L420 900 Z", "#c9b78e")
    for x, yy, rx in ((760, 760, 40), (1020, 820, 56), (600, 870, 46)):
        b += ell(x, yy, rx, rx * .18, "#dfe8ec", e=op(".75")) + ell(x - 8, yy - 3, rx * .5, rx * .08, "#ffffff", e=op(".5"))
    # wet roofs and dew
    b += spots(21, 70, 700, 900, ["#ffffff", "#fff6d8"], 1.5, 3.2)
    for x, yy in ((300, 150), (420, 116), (1260, 170), (1350, 130)):
        b += path(f"M{x} {yy} q8 -8 16 0 q8 -8 16 0", "none", INK, 3, e=op(".6"))
    return b


# ---------------------------------------------------------------- 2. the tea table by the window
def tea_table():
    b = wall("#9a8a6a", "#8a7a5a", "#4a3020", 660)
    b += window(1000, 110, 360, 300, ("#c8dce6", "#f4ead0"), rain=False, seed=3, curtain="#c49a6a", garden=True)
    b += glow(1180, 240, 520, "#ffe2a0", .35)
    b += path("M1000 410 L1360 410 L1560 660 L800 660 Z", "#ffe6a8", e=op(".16"))
    b += frame(150, 140, 200, 150, "#5a4a60")
    b += rug(560, 830, 720, "#7a3a2e")
    # worn leather sofa with folded bedding
    b += sofa(230, 720, 420, "#6a3a2a")
    b += rect(70, 548, 170, 56, "#d8c8a0", 10) + line(90, 548, 90, 604, "#b8a880", 3, e=op(".7")) + line(150, 548, 150, 604, "#b8a880", 3, e=op(".7"))
    b += rect(170, 520, 120, 36, "#8a4a3a", 10)
    # the table
    b += table(800, 520, 620, 240, "#ece4d0")
    b += path("M500 520 L1100 520 L1100 532 Q800 546 500 532 Z", "#d8cfb8", e=op(".8"))
    # glass in a metal holder
    gx, gy = 680, 520
    b += ell(gx, gy, 20, 6, "#9a8a6a") + rect(gx - 22, gy - 58, 44, 50, "#b8a060", 8) + path(f"M{gx-16} {gy-50} L{gx+16} {gy-50} L{gx+12} {gy-8} L{gx-12} {gy-8} Z", "#e89a4a", e=op(".9"))
    b += path(f"M{gx+22} {gy-40} q18 -4 6 22", "none", "#b8a060", 5)
    b += cup(760, 520, 1.0) + cup(880, 520, .9)
    b += samovar(580, 520, 1.25)
    # prosphora bread on a little dish, with crumbs
    b += plate(968, 514, "#b07a48", .9)
    r = R(5)
    for _ in range(14):
        cx, cy = 968 + r.uniform(-40, 40), 512 + r.uniform(-8, 8)
        b += circ(cx, cy, r.uniform(2, 4.5), r.choice(["#c89858", "#a86e3a", "#e8c890"]))
    # canary cage on a hook
    b += line(1420, 0, 1420, 150, "#5a4a3a", 4) + ell(1420, 150, 12, 5, "#5a4a3a")
    b += path("M1374 300 C1374 218 1466 218 1466 300 L1466 332 L1374 332 Z", "none", GOLD, 6)
    b += "".join(line(1374 + i * 16, 300, 1374 + i * 16, 332, GOLD, 2, e=op(".8")) for i in range(1, 6))
    b += circ(1420, 292, 18, "#f4d84a") + path("M1436 292 L1450 296 L1436 300 Z", "#e8902a") + circ(1426, 288, 2.4, INK)
    # three cherry-wood pipe stems in the corner
    for i, (x0, lean) in enumerate(((1480, -20), (1504, -10), (1528, -26))):
        b += line(x0, 662, x0 + lean, 420 + i * 12, "#7a3a20" if i != 1 else "#8a4a2a", 14) + circ(x0 + lean, 412 + i * 12, 10, "#c89a40")
        b += line(x0 + lean, 412 + i * 12, x0 + lean + 12, 402 + i * 12, "#e8c880", 4)
    b += k6_dust(4, 60, 920, 1380, 140, 600, "#fff4d0")
    return b


# ---------------------------------------------------------------- 3. the captain's house on the hill road
def captain_house_hill():
    b = vgrad(0, 0, W, 600, "#7fb4e0", "#c4e2f2", "#eef6f4")
    b += glow(1280, 120, 380, "#fff8d8", .6) + circ(1280, 120, 40, "#fff8e0")
    b += clouds(31, 6, 50, 260, "#ffffff", .75)
    b += hill(390, "#8aa67a", 4, 30) + hill(452, "#6e9266", 7, 26)
    b += rect(0, 380, W, 120, "#f0f4ee", e=op(".22"))
    for i, x in enumerate((120, 320, 500, 1060, 1500)):
        b += tree(x, 470 + (i % 2) * 14, 200 + (i % 3) * 30, leaf=("#8fb36a", "#a0c078", "#7ea058"), seed=40 + i)
    # the town below: a few houses
    for x, s in ((420, .42), (560, .36), (1000, .4)):
        b += house(x, 520, s, "#e4d6b8", "#7a5a4a", lit=False)
    # the winding hill road coming down into the town
    b += path("M760 430 L800 430 C830 520 740 560 780 640 C820 720 680 770 720 900 L1000 900 C960 790 1000 700 900 640 C840 600 880 520 830 430 Z", "#d6c49c")
    b += path("M790 430 L810 430 C830 500 800 540 790 560", "none", "#f0e4c4", 4, e=op(".6"))
    # fences and a lime-tree avenue on the left
    b += fence(40, 620, 620, "#8a7050") + fence(40, 560, 690, "#8a7050")
    b += tree(260, 660, 430, leaf=("#6f9a4a", "#82a85a", "#5c8a40"), seed=50)
    b += tree(620, 600, 300, leaf=("#6f9a4a", "#82a85a", "#5c8a40"), seed=51)
    # the police captain's house with garden, on the right
    b += tree(1490, 560, 330, leaf=("#6f9a4a", "#82a85a", "#5c8a40"), seed=52)
    b += k6_wood_house(1230, 650, 1.05)
    # grass and foreground hedge
    b += grass(600, ("#8ab060", "#557c3c"), 13, 110)
    b += path("M0 880 C300 840 500 850 800 880 L1600 860 L1600 900 L0 900 Z", "#3e5e2e")
    return b


# ---------------------------------------------------------------- 4. the name-day church
def name_day_church():
    b = rect(0, 0, W, 660, "#e4d8bc")
    b += "".join(rect(x, 0, 6, 660, "#cfc2a4", e=op(".6")) for x in range(0, W, 200))
    b += ell(300, 240, 70, 34, "#d4c6a6", e=op(".5")) + ell(1000, 520, 80, 40, "#d0c2a0", e=op(".4")) + ell(120, 430, 50, 26, "#d4c6a6", e=op(".4"))
    # high window with gold frame and glass
    b += rect(1164, 44, 252, 268, GOLD, 8) + vgrad(1180, 60, 220, 236, "#fff6d8", "#f0d890")
    b += line(1290, 60, 1290, 296, GOLD, 6) + line(1180, 178, 1400, 178, GOLD, 6)
    # sunlight in dusty beams
    b += path("M1200 300 L1380 300 L1000 660 L640 660 Z", "#fff4c8", e=op(".22"))
    b += path("M1260 300 L1350 300 L1520 660 L1260 660 Z", "#fff4c8", e=op(".14"))
    b += k6_dust(5, 70, 700, 1400, 120, 640)
    # chandelier and lamps
    b += line(800, 0, 800, 120, "#4a3a2a", 4) + path("M740 120 Q800 150 860 120", "none", GOLD, 5)
    b += glow(800, 150, 260, "#ffc873", .5) + circ(800, 150, 8, "#ffd27a")
    b += glow(1010, 190, 90, "#ff5a3a", .5) + circ(1010, 190, 6, "#e83a2a")
    # the iconostasis
    b += rect(440, 200, 720, 470, "#5a3e24", 6) + rect(448, 210, 704, 450, "#6a4a2a", 4)
    b += rect(440, 252, 720, 16, GOLD) + rect(440, 420, 720, 14, GOLD) + rect(440, 500, 720, 12, GOLD)
    for x in (480, 600, 920, 1040):
        for y in (300, 440):
            b += rect(x, y, 100, 116, "#2a2030", 4) + rect(x + 8, y + 8, 84, 100, "#b8862e", 2)
            b += circ(x + 50, y + 44, 22, "#e8c070") + ell(x + 50, y + 52, 14, 16, "#e4b89a") + path(f"M{x+24} {y+100} Q{x+50} {y+80} {x+76} {y+100}", "#8a2a2a")
    b += path("M730 660 L730 330 Q800 280 870 330 L870 660 Z", "#8a6a34") + path("M754 660 L754 344 Q800 310 846 344 L846 660 Z", "#c8a050")
    b += circ(800, 380, 14, "none", f'stroke="{GOLD}" stroke-width="4"') + rect(790, 230, 20, 90, GOLD, 2)
    b += rect(780, 250, 40, 6, GOLD) + rect(792, 226, 16, 14, GOLD)
    # candles on a stand
    b += rect(420, 668, 760, 14, "#8a6a34", 4)
    for x in (470, 560, 1080, 1170):
        b += candle(x, 668, 1.15)
    b += glow(800, 610, 240, "#ffd27a", .25)
    # the worn floor
    b += vgrad(0, 660, W, 240, "#8a6a48", "#4a3020")
    b += "".join(line(800 + (x - 800) * .55, 660, x, 900, "#000", 3, e=op(".28")) for x in range(-600, 2300, 130))
    b += "".join(line(0, yy, W, yy, "#000", 2, e=op(".22")) for yy in (700, 760, 830))
    b += ell(360, 780, 120, 30, "#3a2418", e=op(".3")) + ell(1200, 820, 160, 34, "#3a2418", e=op(".25"))
    # choir stand on the left with a small low step for a tiny singer
    b += rect(40, 500, 290, 14, "#5a3a24", 4) + "".join(rect(50 + i * 24, 514, 8, 118, OAK) for i in range(12))
    b += rect(40, 630, 290, 10, "#6a4a2c", 4) + rect(120, 616, 110, 22, "#6a4a2c", 4) + line(124, 620, 226, 620, "#8a6a40", 3)
    b += paper_sheet(180, 470, 60, 40, -5) + paper_sheet(240, 462, 54, 36, 6, "#f6f0e0")
    # pillar on the right and a shelf of books
    b += rect(1250, 280, 64, 380, "#d8ccb0") + rect(1238, 270, 88, 16, "#c8bc9c") + rect(1238, 652, 88, 14, "#c8bc9c")
    return b


# ---------------------------------------------------------------- 5. the carts at the manor steps
def three_carts():
    b = vgrad(0, 0, W, 600, "#9cc6e4", "#e8f0d8", "#f8e8c0")
    b += glow(170, 180, 520, "#fff2c0", .55) + circ(170, 170, 40, "#fff8dc")
    b += clouds(44, 3, 60, 200, "#ffffff", .6)
    b += hill(420, "#8aa468", 8, 16) + hill(470, "#7a9860", 9, 14)
    # lime trees on both sides
    b += tree(60, 640, 430, leaf=("#8ab060", "#9cc070", "#7aa052"), seed=60, trunk="#4a3424")
    b += tree(1440, 540, 380, leaf=("#8ab060", "#9cc070", "#7aa052"), seed=61, trunk="#4a3424")
    # the yellow manor with its steps
    b += manor(1160, 600, 1.15, lit=False, wall_="#ecc86a")
    b += rect(1040, 600, 240, 22, "#d8c8a8", 2) + rect(1010, 622, 300, 18, "#c8b898", 2)
    # gravel drive and long morning shadows
    b += path("M0 640 L1600 640 L1600 900 L0 900 Z", "#b8a880")
    b += path("M0 640 C400 630 900 650 1600 638 L1600 660 L0 660 Z", "#8aa058", e=op(".7"))
    b += path("M60 640 L460 664 L500 712 L90 686 Z", "#000000", e=op(".12")) + path("M1040 630 L1600 650 L1600 700 L1040 660 Z", "#000000", e=op(".1"))
    b += tufts(8, 660, 900, 40, "#8aaa5a")
    # three carts, one behind the other, with harnessed horses facing right
    specs3 = ((260, 690, .62, "#c8b080"), (620, 740, .78, "#b8a888"), (1000, 830, .92, "#d0b890"))
    for x, y, s, load in specs3:
        b += ell(x + 260 * s, y + 6 * s, 270 * s, 10 * s, "#000000", e=op(".22"))
        b += k6_cart(x, y, s, load)
        b += horse(x + 286 * s, y, .9 * s, 1, col="#6a3c24" if x < 700 else "#4a2e1c")
    # luggage on the ground by the steps: bundles and a small trunk
    b += rect(1130, 900 - 60, 110, 46, "#6a3a22", 6) + rect(1138, 836, 96, 30, "#8a5a3a", 6)
    return b


# ---------------------------------------------------------------- 6. the empty knitting room
def k6_screen(x, y, h=440, col="#6a3a2a"):
    b = ""
    for i in range(3):
        px = x + i * 92
        b += rect(px, y - h, 88, h, col, 4) + rect(px + 10, y - h + 12, 68, h - 24, "#c8a878", 3)
        for k in range(3):
            b += circ(px + 44, y - h + 90 + k * 120, 22, ["#e8d8b0", "#d8b0a0", "#b8c8a0"][(i + k) % 3], e=op(".9"))
            b += path(f"M{px+44} {y-h+90+k*120-22} q-18 18 0 44 q18 -26 0 -44", "none", "#7a4a3a", 3)
    return b


def k6_armchair(x, y, s=1.0, col="#7a3a34", dark="#4a2420"):
    b = ell(0, 6, 180, 12, "#000000", e=op(".2"))
    b += rect(-130, -300, 260, 210, col, 40) + rect(-172, -180, 58, 180, col, 26) + rect(114, -180, 58, 180, col, 26)
    b += rect(-96, -150, 192, 92, "#8a4a40", 18)
    b += rect(-92, -292, 184, 46, "#efe6d0", 12, e=op(".85")) + "".join(line(-80 + i * 30, -290, -80 + i * 30, -250, "#c8b890", 2) for i in range(6))
    b += rect(-150, -6, 24, 8, dark) + rect(126, -6, 24, 8, dark)
    # knitting on the seat: the bag, the needles and the wool
    b += ell(-20, -132, 36, 22, "#4a8a7a") + ell(-20, -132, 22, 12, "#6aa89a", e=op(".7"))
    b += line(-14, -146, 44, -236, "#d8d0c0", 4) + line(-4, -146, 56, -240, "#d8d0c0", 4)
    b += path("M30 -128 C60 -100 84 -150 116 -106", "none", "#4a8a7a", 3)
    b += circ(118, -102, 14, "#c04a4a") + circ(118, -102, 6, "#e8b0a0", e=op(".7"))
    return g(b, x, y, s)


def empty_knitting_room():
    b = wall("#8c6a4a", "#7c5a3c", "#3a251c", 660)
    b += window(1060, 120, 300, 340, ("#e8a460", "#f8d898"), rain=False, seed=5, curtain="#7a3a3a", garden=True)
    b += glow(1210, 280, 600, "#ffc878", .45)
    b += path("M1060 470 L1360 470 L1500 660 L930 660 Z", "#ffd890", e=op(".14"))
    b += rect(0, 0, W, H, "#ffb860", e=op(".1"))
    b += k6_screen(60, 660, 440, "#6a3a2a")
    b += rug(760, 840, 640, "#5a3a4a")
    # the armchair with the knitting, the footstool and a smaller stool
    b += k6_armchair(700, 700, 1.0)
    b += rect(930, 660, 120, 18, "#6a4a2c", 6) + rect(940, 678, 12, 56, "#4a3020") + rect(1028, 678, 12, 56, "#4a3020")
    b += rect(1040, 600, 56, 14, "#6a4a2c", 4) + rect(1046, 614, 10, 90, "#4a3020") + rect(1078, 614, 10, 90, "#4a3020")
    # balls of wool on the floor and a tangled thread
    b += circ(850, 806, 22, "#c04a4a") + line(828, 806, 872, 806, "#f0e0c0", 2, e=op(".7")) + path("M872 806 C900 830 920 790 948 812", "none", "#c04a4a", 3)
    b += circ(1120, 800, 18, "#4a8a7a") + line(1104, 796, 1136, 806, "#e0d0b0", 2, e=op(".7"))
    b += circ(980, 812, 14, "#e8c060")
    # one fly on the window pane
    b += ell(1210, 240, 6, 4, "#2a2420") + line(1200, 236, 1190, 226, "#2a2420", 1.5) + line(1220, 236, 1232, 226, "#2a2420", 1.5)
    b += k6_dust(7, 40, 900, 1400, 140, 620, "#ffe8b0")
    return b

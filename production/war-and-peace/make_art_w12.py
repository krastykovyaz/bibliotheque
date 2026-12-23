import os, json, sys
sys.dont_write_bytecode = True
import artlib
from artlib import *
from chars import *


def dome_church(x, y, s=1.0, wall_="#efe6d2", dome="#4a7a6a"):
    b = rect(-46, -120, 92, 120, wall_) + rect(-12, -160, 24, 44, wall_) + rect(-30, -78, 16, 40, "#4a3a3a", 8) + rect(14, -78, 16, 40, "#4a3a3a", 8)
    b += path("M-30 -120 C-52 -164 -10 -184 0 -226 C10 -184 52 -164 30 -120 Z", dome) + line(0, -226, 0, -256, GOLD, 4) + line(-9, -243, 9, -243, GOLD, 4)
    b += rect(56, -170, 30, 170, wall_) + path("M52 -170 L71 -214 L90 -170 Z", dome)
    return g(b, x, y, s)


def roof_house(x, y, s=1.0, wall_="#d8c498", roof="#a8584a"):
    b = rect(-60, -60, 120, 60, wall_) + path("M-72 -58 L-40 -100 L40 -100 L72 -58 Z", roof) + rect(-40, -44, 18, 22, "#4a4450") + rect(22, -44, 18, 22, "#4a4450")
    return g(b, x, y, s)


def w12_01():
    b = vgrad(0, 0, W, 520, "#9cc0dc", "#e8dcc0", "#fbe6b8") + glow(1150, 400, 520, "#fff0c0", .8)
    r = R(4)
    for _ in range(7):
        b += ell(r.uniform(100, 1500), r.uniform(80, 280), r.uniform(90, 200), 20, "#fbf4e4", op(.7))
    b += hill(470, "#b4c0a2", 3, 14) + rect(0, 520, W, 380, "#88a068")
    # the river
    b += path("M-40 600 C300 570 640 620 900 590 C1200 560 1500 610 1700 584 L1700 690 C1500 716 1200 668 900 700 C640 726 300 684 -40 716 Z", "#8fb0c8") + path("M-40 626 C300 600 640 646 900 618", "none", "#dcecf4", 3, op(.5))
    # the city of rebuilt houses and domes
    cols = [("#d8c498", "#a8584a"), ("#e8d8b0", "#7a5a4a"), ("#c9a878", "#6a4a3a"), ("#efe0c0", "#5a6a50")]
    for i in range(16):
        w, rf = cols[i % 4]
        b += roof_house(40 + i * 96 + (i % 3) * 14, 560 + (i % 2) * 22, .8 + (i % 3) * .1, w, rf)
    for k, (x, y, s) in enumerate([(330, 560, 1.1), (700, 566, 1.4), (1010, 560, 1.0), (1330, 564, 1.2)]):
        b += dome_church(x, y, s, dome=["#4a7a6a", "#3f5f86", "#4a7a6a", "#7a5a3a"][k])
    # the new scaffolding on one house
    for dx in range(0, 120, 30):
        b += line(1190 + dx, 560, 1190 + dx, 480, "#7a5a3a", 5)
    for yy in (500, 530):
        b += line(1190, yy, 1310, yy, "#7a5a3a", 5)
    # the road and the foreground
    b += vgrad(0, 700, W, 200, "#7e9a5a", "#4e6a3a") + path("M-40 900 C300 820 700 770 1100 740 C1300 726 1500 720 1700 726 L1700 780 C1400 770 1100 800 800 850 C600 880 500 900 500 900 Z", "#c9b48a")
    b += tufts(6, 760, 890, 40, "#3a5a2c")
    b += tree(150, 800, 380, "#3a2a1e", ("#4f7a3a", "#5e8a44", "#40662f"), seed=8) + tree(1480, 790, 340, "#3a2a1e", ("#4f7a3a", "#5e8a44", "#40662f"), seed=9)
    # a cart and walkers
    b += g(rect(-60, -50, 120, 40, "#8a6a3a") + circ(-36, -6, 20, "#3a2a1e") + circ(36, -6, 20, "#3a2a1e") + rect(-60, -76, 120, 30, "#c9a85a"), 760, 800, 1.0)
    b += horse(900, 806, .5, 1, "#6a4a30") + peasant(660, 810, .5) + peasant(1150, 800, .42, -1) + woman(1220, 802, .42, -1, "#a8484a", "#5a3a24", "scarf")
    return b


def sheaf(x, y, s=1.0):
    b = "".join(path(f"M{dx} 0 L{dx*1.5:.0f} -62", "none", "#d9b45a", 6) for dx in range(-18, 20, 6)) + path("M-16 -30 L16 -30", "none", "#8a5a2a", 6)
    return g(b, x, y, s)


def w12_02():
    b = vgrad(0, 0, W, 560, "#8cb6d8", "#cfe0e4", "#f6e6b8") + glow(1300, 160, 380, "#fff6d0", .8)
    r = R(2)
    for _ in range(5):
        b += ell(r.uniform(100, 1500), r.uniform(70, 260), r.uniform(100, 220), 24, "#fbf6ea", op(.8))
    b += hill(430, "#b8c4a0", 5, 18) + hill(480, "#a4b484", 7, 20)
    # the manor far off
    b += house(260, 500, .55, "#efe3c4", "#4f7a58") + tree(100, 510, 150, "#3a2a1e", ("#4a6a38", "#5a7a40", "#3a5a2c"), 11) + tree(470, 510, 130, "#3a2a1e", ("#4a6a38", "#5a7a40", "#3a5a2c"), 12)
    # fields: stripes of ripe rye and stubble
    b += rect(0, 500, W, 400, "#d9b85a")
    for k, (y0, c) in enumerate([(520, "#e0c068"), (580, "#d4ae52"), (650, "#c9a246"), (740, "#b88e3a")]):
        b += path(f"M0 {y0} C400 {y0-16} 900 {y0+14} 1600 {y0-8} L1600 900 L0 900 Z", c)
    b += tufts(3, 560, 890, 80, "#8a6a2a")
    for i in range(14):
        b += sheaf(80 + i * 105 + (i % 3) * 12, 640 + (i % 4) * 42, .6 + (i % 4) * .12)
    # reapers
    for i, x in enumerate((420, 600, 780, 960)):
        y = 700 + (i % 2) * 40
        b += peasant(x, y, .7 + (i % 2) * .1, 1 if i % 2 else -1, coat=["#8a7a5a", "#7a6a50", "#a89a78", "#6a6050"][i], arm=[(26, 50), (60, 90)], arm2=[(-4, 50), (22, 96)])
        b += path(f"M{x+44} {y-88} q40 -10 60 20", "none", "#7a7a80", 5)
    # the master on a horse
    b += horse(1240, 790, .85, -1, "#4a2e22") + nikolai(1230, 760, .65, -1, coat="#4a6a4a", trousers="#6a6a60") + peasant(1420, 850, .8, -1, coat="#a88a5a")
    return b


def chair(x, y, col="#4a2e24"):
    return rect(x - 30, y - 120, 60, 12, col, 4) + rect(x - 30, y - 120, 10, 120, col) + rect(x + 20, y - 80, 10, 80, col)


def w12_03():
    b = wall("#8a5a44", "#7a4a38", "#3a251c", 640)
    b += window(1180, 120, 260, 320, ("#1a2038", "#2c3454"), False, 3, "#4a2a34", False)
    b += rug(760, 820, 640, "#5a2630")
    # the old countess at her card table (left)
    b += rect(70, 590, 220, 22, "#5a3a24", 4) + rect(90, 612, 14, 130, "#3a2418") + rect(256, 612, 14, 130, "#3a2418") + rect(100, 574, 160, 16, "#2c6a4a", 3)
    for i in range(6):
        b += rect(110 + i * 24, 566, 18, 24, "#f4efe2", 2) + rect(112 + i * 24, 569, 14, 8, "#a8363a")
    b += countess_rostov(360, 760, 1.15, -1, sit=True, seat="#5a3a30", arm=[(-18, 56), (-60, 82)])
    b += glow(180, 540, 300, "#ffc873", .35)
    # the round tea table
    figs = ""
    figs += chair(620, 700) + denisov(630, 700, 1.1, 1, sit=True)
    figs += chair(1020, 700) + nikolai(1020, 700, 1.1, -1, sit=True)
    figs += chair(760, 640) + pierre(760, 650, 1.0, 1, sit=True)
    figs += chair(900, 640) + marya(900, 650, 1.0, -1, sit=True)
    b += figs
    b += table(820, 640, 560, 200, "#efe8d6")
    b += samovar(700, 628, 1.0) + cup(910, 636, .9) + cup(990, 632, .9) + cup(820, 640, .9) + plate(1040, 630, "#b8602c", .7)
    b += sonya(1200, 820, 1.25, -1, arm=[(30, 60), (60, 86)])
    b += lamp(820, 330, 1.0, "#c8603c", True) + line(820, 90, 820, 250, "#b58a42", 4)
    return b


def w12_04():
    b = rect(0, 0, W, H, "#15162a") + vgrad(0, 0, W, 700, "#1a1c34", "#2a2638", "#3a2c3c")
    b += rect(0, 640, W, 260, "#2a1c1c") + vgrad(0, 640, W, 260, "#3a2420", "#150c0c")
    b += window(1160, 80, 240, 330, ("#0e1430", "#242c54"), False, 4, "#3a2030", False)
    b += circ(1260, 190, 26, "#efe6c0") + circ(1316, 280, 3, "#fff") + circ(1220, 150, 3, "#fff")
    # the dream above the bed: soft light, a column of men and two figures
    b += glow(560, 280, 420, "#dce6ff", .45)
    b += glow(560, 280, 220, "#ffffff", .25)
    b += andrei(520, 400, .75, 1, e="") if False else ""
    b += g(andrei(0, 0, 1, 1) + "", 500, 420, .7, 1, op(.55)) + g(pierre(0, 0, 1, 1), 640, 420, .7, -1, op(.55))
    for i in range(7):
        b += path(f"M{300+i*80} 120 L{300+i*80} 190", "none", "#c8d4f0", 3, op(.4))
        b += g(path("M-14 0 L0 -50 L14 0 Z", "#c8d4f0", e=op(.35)) + circ(0, -58, 9, "#c8d4f0", op(.35)), 300 + i * 80, 190, 1)
    # the bed
    b += rect(280, 560, 560, 150, "#5a3a30", 10) + rect(260, 520, 40, 250, "#4a2e26", 8) + rect(820, 540, 40, 230, "#4a2e26", 8)
    b += rect(300, 540, 520, 80, "#e8e0cc", 14) + ell(620, 540, 90, 38, "#f6f1e4") + path("M300 600 C420 570 600 590 820 580 L820 690 L300 690 Z", "#6a7aa8")
    b += child(660, 575, 1.0, 1, "#e8e0cc", "#5a3a24") if False else ell(640, 536, 44, 36, SKIN) + path("M600 520 C620 486 668 490 682 524 C650 508 626 510 600 520 Z", "#4a2e1c") + ell(560, 560, 80, 30, "#d8d0bc")
    b += rect(250, 700, 640, 20, "#00000044")
    # the little lamp on a stand and the tutor asleep in a chair
    b += rect(940, 560, 120, 18, "#3a2418", 3) + rect(990, 578, 20, 180, "#3a2418") + lamp(1000, 560, .55, "#c8603c", True)
    b += chair(1160, 780, "#5a3a30") + man(1160, 780, 1.2, -1, sit=True, coat="#3a3a4a", trousers="#2a2a34", hair="#7a6a5a", tilt=-10, arm=[(14, 50), (-6, 90)], arm2=[(-6, 50), (14, 94)])
    b += glow(1000, 480, 480, "#ffc873", .3)
    return b


def w12_05():
    b = vgrad(0, 0, W, 560, "#7ea0c8", "#b7cde0", "#f0e2c4") + glow(800, 520, 760, "#fff0d0", .55)
    r = R(7)
    for i in range(9):
        b += ell(r.uniform(60, 1540), r.uniform(60, 330), r.uniform(160, 340), r.uniform(18, 34), "#f8f4ec", op(f"{r.uniform(.4, .85):.2f}"))
    for i in range(6):
        b += ell(r.uniform(60, 1540), r.uniform(350, 480), r.uniform(200, 380), 14, "#f4e4cc", op(.55))
    b += hill(560, "#a8b8a0", 9, 10) + rect(0, 580, W, 320, "#97ac78")
    b += path("M0 590 C400 580 1000 600 1600 585 L1600 900 L0 900 Z", "#8aa06a") + vgrad(0, 640, W, 260, "#8aa06a", "#5a7a46")
    b += path("M760 900 C780 800 800 720 840 640 C860 610 880 600 900 596 L910 602 C880 640 850 700 840 760 C830 820 860 900 860 900 Z", "#c9b48a")
    b += tufts(5, 650, 890, 70, "#3f5e30")
    b += g(man(0, 0, 1, 1, coat="#3a3a40", trousers="#2a2a30", hair="#2a2018"), 880, 640, .17, 1)
    return b


def w12_06():
    b = vgrad(0, 0, W, 520, "#3e5a8a", "#c88a78", "#f6d49a") + glow(1250, 480, 520, "#ffe6a8", .8)
    r = R(3)
    for i in range(6):
        b += ell(r.uniform(60, 1540), r.uniform(80, 360), r.uniform(120, 260), 18, "#f4c8a0", op(.5))
    b += vgrad(0, 520, W, 380, "#3a5a84", "#2a4468", "#1a2c48")
    for i in range(14):
        y = 540 + i * 26
        b += path(f"M0 {y} " + " ".join(f"q{60+i*4} {-10 - i*.6:.0f} {120+i*8} 0" for _ in range(14)), "none", "#8aaad0", 3, op(f"{.5-i*.02:.2f}"))
    b += path("M1100 520 L1500 520", "none", "#ffe6a8", 6, op(.5))
    # the ship, sailing right, with a big bow wave rushing ahead of it
    hull = path("M300 640 L1000 640 C1060 640 1120 610 1170 570 L1180 556 L300 556 C290 590 290 620 300 640 Z", "#4a2e22") + rect(300, 556, 880, 14, "#c9a85a") + rect(320, 600, 800, 6, "#2a1a14")
    for i in range(10):
        hull += circ(380 + i * 76, 586, 7, "#efe3c4")
    masts = rect(504, 150, 12, 410, "#3a2418") + rect(764, 110, 12, 450, "#3a2418") + rect(1000, 190, 12, 370, "#3a2418") + line(1170, 556, 1300, 480, "#3a2418", 10)
    sails = ""
    for mx, top, wd in ((510, 180, 190), (770, 140, 230), (1006, 220, 170)):
        for k in range(3):
            y0 = top + k * 116
            sails += path(f"M{mx-wd/2:.0f} {y0} L{mx+wd/2:.0f} {y0} C{mx+wd/2+18:.0f} {y0+50} {mx+wd/2+10:.0f} {y0+90} {mx+wd/2-8:.0f} {y0+104} L{mx-wd/2+8:.0f} {y0+104} C{mx-wd/2-10:.0f} {y0+80} {mx-wd/2-18:.0f} {y0+40} {mx-wd/2:.0f} {y0} Z", "#f2e8d0") + line(mx - wd / 2, y0, mx + wd / 2, y0, "#3a2418", 6)
    sails += path("M1170 556 L1300 480 L1210 400 Z", "#f2e8d0")
    b += hull + masts + sails
    # the waves cut by the bow, foam
    b += path("M1050 650 C1120 620 1180 600 1230 560 C1250 600 1300 620 1420 630 C1500 640 1560 660 1600 676 L1600 720 L1000 720 Z", "#9ec0dc", e=op(.9))
    b += path("M1120 640 C1190 620 1230 590 1260 570 C1280 610 1360 626 1480 640", "none", "#f4f8fc", 7, op(.9))
    for i, x in enumerate(range(1250, 1560, 60)):
        b += path(f"M{x} {676+ (i%3)*8} q30 -26 60 0", "none", "#eef6fa", 5, op(.8))
    b += path("M300 650 C230 670 160 676 40 680", "none", "#cfe0ec", 6, op(.7)) + path("M300 662 C220 684 140 692 0 700", "none", "#cfe0ec", 4, op(.5))
    for k in range(3):
        b += path(f"M{360+k*140} {664+k*6} q60 -14 120 0", "none", "#dbe9f2", 4, op(.7))
    b += rect(0, 720, W, 180, "#13243c", 0, op(.35)) + vgrad(0, 720, W, 180, "#2a4468", "#1a2c48")
    for i in range(10):
        b += path(f"M0 {740+i*18} " + " ".join(f"q70 {-8:.0f} 140 0" for _ in range(12)), "none", "#6a8ab0", 3, op(.4))
    # tiny sailors
    b += g(man(0, 0, 1, 1, coat="#2a3a58", trousers="#d8d4c8"), 1120, 560, .22, -1) + g(man(0, 0, 1, 1, coat="#8a4a3a", trousers="#d8d4c8"), 640, 556, .2, 1)
    return b


ITEMS = [
    dict(name="w12_01_moscow_rebuilt", fn=w12_01, part="5.1.I", en=0,
         alt="Moscow rebuilt after the fire: new houses and church domes by the river on a bright morning, scaffolding, a cart on the road.",
         fig={"caption": "Moscow rebuilt", "caption_ru": "Москва отстроилась"}, art_part=True),
    dict(name="w12_02_nikolai_harvest", fn=w12_02, part="5.1.VII", en=3,
         alt="Nicholas on horseback beside his ripe rye fields at Bald Hills, with reapers and sheaves under a summer sky.",
         fig={"caption": "Nicholas the farmer", "caption_ru": "Николай-хозяин"}, art_part=False),
    dict(name="w12_03_tea_at_bald_hills", fn=w12_03, part="5.1.XIII", en=0,
         alt="Evening tea at Bald Hills: the old countess at patience, the family and Denisov round the samovar, Sonya pouring.",
         fig={"caption": "Tea at Bald Hills", "caption_ru": "Чай в Лысых Горах"}, art_part=False),
    dict(name="w12_04_nikolenkas_dream", fn=w12_04, part="5.1.XVI", en=40,
         alt="Night in a boy's bedroom: a small lamp burns, the tutor dozes in a chair, and above the bed glow two dreamed figures.",
         fig={"caption": "Nikolenka's dream", "caption_ru": "Сон Николеньки"}, art_part=False),
    dict(name="w12_05_open_field_sky", fn=w12_05, part="5.2.I", en=0,
         alt="A wide empty field and an immense pale sky, with one tiny figure walking a path toward the horizon.",
         fig={"caption": "History and the open sky", "caption_ru": "История и небо"}, art_part=True),
    dict(name="w12_06_ship_and_wave", fn=w12_06, part="5.2.VII", en=8,
         alt="A sailing ship at dusk with a white wave rushing ahead of its bow, the image Tolstoy uses for power and events.",
         fig={"caption": "The wave before the ship", "caption_ru": "Волна перед кораблём"}, art_part=False),
]

if __name__ == "__main__":
    os.makedirs("art", exist_ok=True)
    meta = []
    for it in ITEMS:
        artlib._ids[0] = 0
        open(f"art/{it['name']}.svg", "w").write(svg(it["fn"]()))
        meta.append({k: v for k, v in it.items() if k != "fn"})
    json.dump(meta, open("art_meta_w12.json", "w"), ensure_ascii=False, indent=1)

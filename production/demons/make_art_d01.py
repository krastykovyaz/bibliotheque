import os, json, sys
sys.dont_write_bytecode = True
import artlib
from artlib import *
from chars import *


def church(x, y, s=1.0, wall_="#efe6d2", dome="#4a7a6a"):
    b = rect(-50, -130, 100, 130, wall_) + rect(-14, -170, 28, 44, wall_) + rect(-8, -150, 16, 26, "#4a3a3a")
    b += path("M-34 -130 C-56 -176 -10 -196 0 -240 C10 -196 56 -176 34 -130 Z", dome) + line(0, -240, 0, -274, GOLD, 4) + line(-10, -258, 10, -258, GOLD, 4)
    b += rect(60, -190, 34, 190, wall_) + path("M56 -190 L77 -236 L98 -190 Z", dome)
    b += rect(-30, -84, 18, 46, "#4a3a3a", 8) + rect(12, -84, 18, 46, "#4a3a3a", 8)
    return g(b, x, y, s)


def small_house(x, y, s=1.0, wall_="#c9a878", roof="#6a4a3a", lit=False):
    b = rect(-70, -70, 140, 70, wall_) + path("M-84 -68 L-50 -112 L50 -112 L84 -68 Z", roof)
    b += rect(-50, -50, 20, 26, "#ffc873" if lit else "#4a4450") + rect(24, -50, 20, 26, "#ffc873" if lit else "#4a4450") + rect(-8, -40, 16, 40, "#4a3024")
    return g(b, x, y, s)


def birch(x, base, h, seed=1):
    r = R(seed)
    b = rect(x - 7, base - h, 14, h, "#e8e4da")
    for _ in range(int(h / 26)):
        b += rect(x - 7, base - r.uniform(10, h), r.uniform(6, 14), 5, "#2a2624")
    for _ in range(5):
        yy = base - h * r.uniform(.45, .95)
        d = r.choice([-1, 1])
        b += path(f"M{x} {yy:.0f} q{d*30} -30 {d*r.uniform(40, 80):.0f} {-r.uniform(30, 70):.0f}", "none", "#cfc8bc", 4)
    return b


def umbrella(x, hand_y, top_y, w):
    return path(f"M{x-w} {top_y+34} C{x-w*.7:.0f} {top_y-30} {x+w*.7:.0f} {top_y-30} {x+w} {top_y+34} Q{x+w*.5:.0f} {top_y+14} {x} {top_y+34} Q{x-w*.5:.0f} {top_y+14} {x-w} {top_y+34} Z", "#1e1a22") + line(x, top_y + 30, x, hand_y, "#2a2024", 5)


def d01_01():
    b = vgrad(0, 0, W, 600, "#8fb4d0", "#d8dcc8", "#f6dca8") + glow(1180, 380, 420, "#fff0c0", .7)
    b += hill(470, "#b9c4a6", 3, 20) + hill(520, "#97ad82", 5, 24)
    # the river
    b += path("M-40 640 C300 600 620 650 900 618 C1200 586 1500 640 1700 612 L1700 680 C1500 700 1200 650 900 684 C620 712 300 664 -40 700 Z", "#8fb0c8") + path("M-40 650 C300 620 620 664 900 634", "none", "#d8ecf4", 3, op(.5))
    # the town on the left bank
    b += rect(0, 560, 760, 100, "#7f9a68")
    for i, (x, y, s) in enumerate([(70, 612, .55), (170, 600, .5), (290, 618, .6), (520, 604, .5), (640, 616, .55), (730, 602, .45)]):
        b += small_house(x, y, s, ["#c9a878", "#d8c498", "#b89a74"][i % 3], ["#6a4a3a", "#7a5a4a", "#5a6a50"][i % 3])
    b += church(410, 610, .8)
    # the estate on the rise
    b += hill(560, "#7c9a5e", 8, 18) + hill(600, "#6d8c52", 9, 18)
    b += house(1170, 610, 1.05, "#efe3c4", "#4f7a58") + glow(1170, 520, 260, "#fff0c0", .25)
    for i, x in enumerate(range(980, 880, -40)):
        pass
    # the lime avenue running down to the front
    pts = [(1010, 630, 130), (960, 660, 160), (900, 700, 190), (820, 750, 230)]
    for k, (x, y, h) in enumerate(pts):
        b += tree(x, y, h, "#3a2a1e", ("#3f5a34", "#4e6a3a", "#5a7a40"), seed=20 + k)
    for k, (x, y, h) in enumerate([(1330, 640, 130), (1390, 680, 170), (1470, 730, 210), (1560, 790, 250)]):
        b += tree(x, y, h, "#3a2a1e", ("#3f5a34", "#4e6a3a", "#5a7a40"), seed=30 + k)
    b += vgrad(0, 700, W, 200, "#7a9a58", "#4a6a3a") + path("M300 900 C500 800 700 760 960 700 C1100 668 1180 650 1200 648 L1230 652 C1160 690 1000 750 860 820 C760 870 700 900 700 900 Z", "#c9b48a")
    b += tufts(4, 740, 890, 40, "#3a5a2c")
    b += stepan(610, 850, 1.1) + varvara(720, 850, 1.1)
    return b


def d01_02():
    b = vgrad(0, 0, W, 640, "#f1b27a", "#f6d49a", "#f8e6b8") + glow(1250, 470, 520, "#fff0c0", .8)
    b += hill(520, "#8a9a62", 11, 20) + rect(0, 560, W, 340, "#6a7e46")
    b += house(1180, 560, .8, "#efe3c4", "#6a7a5a")
    b += "".join(tree(x, 600, 200, "#3a2a1e", ("#3f5a34", "#4e6a3a", "#33482c"), seed=40 + i) for i, x in enumerate((90, 470, 960, 1480)))
    b += vgrad(0, 640, W, 260, "#6f8a48", "#3f5a2e") + tufts(6, 660, 890, 60, "#33502a")
    cherry = ("#fbf2f0", "#f0d4de", "#f8e4e6")
    b += tree(220, 800, 420, "#3a2a22", cherry, seed=51) + tree(1380, 790, 400, "#3a2a22", cherry, seed=52)
    b += tree(1020, 700, 300, "#3a2a22", cherry, seed=53)
    r = R(9)
    for _ in range(70):
        b += ell(r.uniform(0, W), r.uniform(300, 880), 6, 3, r.choice(["#fbe8ec", "#f4d4de"]), op(.8))
    b += stepan(620, 850, 1.55) + varvara(830, 850, 1.55)
    return b


def d01_03():
    b = vgrad(0, 0, W, 520, "#b4babe", "#cfd0cc", "#e2dfd6")
    b += hill(480, "#c8c6bc", 14, 14) + rect(0, 520, W, 380, "#cfcbc0") + vgrad(0, 540, W, 360, "#d8d4c8", "#a89c88")
    b += path("M-40 790 C400 740 900 730 1700 700 L1700 800 C1000 830 500 850 -40 880 Z", "#8a7864")
    b += path("M-40 800 C400 780 900 770 1700 745", "none", "#6a5a48", 4, op(.5))
    for i, x in enumerate((120, 330, 1380, 1540, 1000, 700)):
        b += birch(x, 560 + (i % 3) * 20, 300 + (i * 47) % 120, seed=60 + i)
    b += tufts(8, 600, 700, 18, "#8a8a6a")
    # carriage
    cb = rect(0, -190, 330, 150, "#2f4a3c", 14) + rect(10, -176, 100, 70, "#c8d6dc", 6) + rect(150, -176, 100, 70, "#c8d6dc", 6) + rect(0, -50, 330, 12, "#1a2a22")
    cb += path("M-16 -190 L346 -190 L330 -216 L0 -216 Z", "#1a2a22") + rect(300, -300, 80, 20, "#2a2a30") + rect(330, -140, 70, 10, "#3a2a1e")
    cb += circ(60, 0, 52, "none", 'stroke="#3a2a1e" stroke-width="10"') + circ(270, 0, 52, "none", 'stroke="#3a2a1e" stroke-width="10"')
    for cx in (60, 270):
        for a in range(0, 180, 30):
            cb += line(cx + 50 * math.cos(math.radians(a)), 50 * math.sin(math.radians(a)), cx - 50 * math.cos(math.radians(a)), -50 * math.sin(math.radians(a)), "#3a2a1e", 4)
    b += g(cb, 330, 770, 1.0)
    b += peasant(690, 600, 1.0, sit=True, seat="#3a2a1e") if False else ""
    b += rect(650, 560, 110, 80, "#3a2a1e") + rect(650, 552, 110, 10, "#5a3e28") + peasant(700, 644, .95, sit=True)
    b += line(660, 740, 830, 700, "#3a2a1e", 8)
    b += horse(1080, 730, .78, 1, "#5a3a26") + horse(930, 744, .78, 1, "#8a5a38")
    b += rain(15, 60, .3, "#dfe6ee")
    return b


def d01_04():
    b = wall("#6f5a48", "#7c6652", "#3a251c", 660)
    b += window(1250, 150, 230, 330, ("#26304a", "#3a4258"), rain=False, curtain="#6e2a34", garden=False) + frame(120, 140, 200, 150, "#5a4a3a")
    b += rug(800, 780, 620, "#5a2a2e")
    b += table(800, 560, 400, 190, "#8a5a38") + samovar(720, 556, .9) + cup(880, 556, 1.0) + cup(940, 560, .9) + lamp(650, 556, .8)
    chair = "#4a2c24"
    b += man(470, 790, 1.3, 1, coat="#3a2c46", hair="#b8b4ac", sit=True, seat=chair, wide=1.05, arm=[(40, 40), (70, 20)])
    b += man(300, 790, 1.2, 1, coat="#5a3e28", hair="#3a2a1e", sit=True, seat=chair, beard=("#3a2a1e", 70), arm=[(10, 60), (20, 100)])
    b += varvara(1130, 790, 1.35, -1, sit=True, seat=chair, arm=[(10, 60), (-20, 90)])
    b += man(1320, 790, 1.2, -1, coat="#6a5a46", hair="#2a2224", sit=True, seat=chair)
    b += liputin(1010, 800, 1.1, -1) if False else ""
    b += liputin(180, 800, 1.2, 1)
    b += glow(720, 500, 380, "#ffc873", .25)
    return b


def d01_05():
    b = wall("#3a2c3a", "#46344a", "#2a1a1a", 680)
    # bookshelves
    shelf = rect(60, 100, 420, 580, "#2a1a14", 4)
    r = R(21)
    for row in range(5):
        yy = 120 + row * 112
        b += rect(70, yy + 96, 400, 8, "#4a3024")
        x = 78
        while x < 456:
            w = r.uniform(14, 30)
            h = r.uniform(64, 92)
            b += rect(x, yy + 96 - h, w, h, r.choice(["#6a2a2c", "#2c4a5a", "#7a5a2a", "#3a4a2c", "#5a3a58", "#8a7a5a"]))
            x += w + 2
    b = b[:0] + b if False else b
    b = b.replace("", "", 0)
    b = wall("#3a2c3a", "#46344a", "#2a1a1a", 680) + shelf + b[len(wall("#3a2c3a", "#46344a", "#2a1a1a", 680)):]
    b += window(1180, 140, 260, 340, ("#10142a", "#222a4a"), rain=False, curtain="#4a2a3a", garden=False) + circ(1310, 230, 30, "#f2ecc8") + glow(1310, 230, 150, "#f2ecc8", .3)
    b += rug(820, 800, 560, "#4a2428")
    b += table(820, 570, 420, 180, "#8a5a38") + lamp(820, 566, 1.0, "#c8603c")
    b += rect(930, 548, 70, 14, "#6a2a2c") + rect(934, 538, 62, 12, "#e8dcc0") + rect(650, 552, 70, 12, "#2c4a5a")
    b += stepan(560, 800, 1.35, 1, sit=True, seat="#4a2c24", arm=[(30, 50), (60, 20)])
    b += child(1100, 790, 2.0, -1, col="#3a5a7a", hair="#2a2024", arm=[(10, 50), (-16, 70)])
    b += glow(820, 460, 440, "#ffc873", .3)
    return b


def d01_06():
    b = wall("#5a4a3a", "#66543f", "#3a2a22", 660)
    b += window(130, 150, 260, 340, ("#a8b6c4", "#cdd6dc"), rain=False, curtain="#2a4a3a", garden=True, seed=7) + frame(1250, 130, 220, 170, "#4a3a2a")
    b += rug(850, 790, 560, "#3a4a38")
    b += table(1150, 560, 560, 200, "#4a3024") + rect(1000, 520, 200, 36, "#1a2a22") + circ(1250, 530, 14, GOLD)
    b += man(1010, 780, 1.45, -1, coat="#2e4a3a", hair="#d8d4cc", style="short", wide=1.15, chain=True, arm=[(10, 70), (-24, 100)])
    b += stavrogin(660, 790, 1.6, 1, tilt=8, arm=[(30, 40), (66, 50)])
    b += man(1380, 790, 1.3, -1, coat="#2e4a3a", hair="#6a4a3a", moust="#6a4a3a")
    b += man(1500, 800, 1.2, -1, coat="#3a3a4a", hair="#2a2224")
    return b


def d01_07():
    b = wall("#8a6a58", "#977562", "#4a2c24", 660)
    b += window(1200, 140, 260, 340, ("#a8cde0", "#e4eadc"), rain=False, curtain="#6e2a34", garden=True, seed=9) + frame(120, 130, 220, 160, "#5a6a58")
    b += rug(800, 790, 600, "#6e2a2c")
    b += piano(340, 640, .9)
    b += table(1000, 590, 240, 160, "#e9e2d0") + cup(1000, 582, 1.0)
    b += varvara(1000, 790, 1.5, -1, sit=True, seat="#5a2a30", arm=[(14, 60), (-10, 96)])
    b += stepan(620, 800, 1.5, 1, arm=[(26, 50), (56, 20)])
    b += rect(626, 800 - 262 * 1.5 + 6, 22, 14, "#c0282c", 3)
    return b


def d01_08():
    b = wall("#a89a86", "#b3a692", "#5a3a2c", 660)
    b += window(1160, 130, 290, 380, ("#8e98a0", "#b4bcc2"), rain=True, curtain="#4a6a5a", garden=True, seed=12)
    b += rug(760, 800, 560, "#4a5a6a")
    b += table(840, 590, 260, 150, "#d8d0bc")
    b += woman(540, 800, 1.5, 1, dress="#5a7a9c", hair="#6a4a34", style="bun", sit=True, seat="#6a4a38", arm=[(18, 60), (60, 100)], arm2=[(0, 62), (50, 110)])
    b += circ(650, 800 - 175 * 1.5, 44, "#f0e8d4", 'stroke="#6a4a2a" stroke-width="6"') + circ(650, 800 - 175 * 1.5, 22, "none", 'stroke="#b8484a" stroke-width="5"')
    b += varvara(1010, 790, 1.55, -1, arm=[(16, 60), (-6, 100)])
    return b


def d01_09():
    b = vgrad(0, 0, W, 560, "#7a838c", "#98a2aa", "#b6bcbe")
    b += rect(0, 380, W, 520, "#6a6a5e")
    # wooden fences and little houses
    for i, x in enumerate((80, 330, 1180, 1440)):
        b += small_house(x, 470, 1.5, ["#8a6a48", "#6a7a58", "#8a7a5a", "#7a5a48"][i], "#4a3a34", lit=(i % 2 == 0))
    b += rect(0, 470, W, 90, "#5a4a3a") + "".join(rect(x, 440, 18, 120, "#3a2c22") for x in range(10, W, 70)) + rect(0, 466, W, 12, "#3a2c22") + rect(0, 520, W, 10, "#3a2c22")
    b += vgrad(0, 560, W, 340, "#5a5448", "#34302a")
    # the planks of the walkway
    b += path("M-40 700 L1700 660 L1700 900 L-40 900 Z", "#6a5238")
    for x in range(-40, 1700, 120):
        b += line(x, 700 - (x + 40) * .023, x - 60, 900, "#3a2a1c", 4, op(.7))
    for k, (x, y) in enumerate([(240, 800), (1180, 760), (1420, 850)]):
        b += ell(x, y, 120, 18, "#6a7884", op(.8))
    b += tree(1000, 480, 230, "#2a2018", ("#5a6a40", "#6a7a48", "#4a5a38"), seed=70)
    b += varvara(780, 860, 1.6, 1, dress="#1c181e", arm=[(40, 40), (74, -10)])
    b += umbrella(780 + 74 * 1.6, 860 - 272 * 1.6, 860 - 440 * 1.6, 130)
    b += rain(33, 160, .5, "#e8eef6")
    return b


ITEMS = [
    dict(name="d01_01", fn=d01_01, part="1.I", en=0, alt="A quiet provincial town with a church by a river, and on the rise beyond it the Skvoreshniki house with its lime avenue; two figures walk the road.",
         fig={"caption": "The town and Skvoreshniki", "caption_ru": "Город и Скворешники"}, art_part=True),
    dict(name="d01_02", fn=d01_02, part="1.I", en=38, alt="A May evening in the park at Skvoreshniki: wild cherry trees in blossom, and two old friends walking side by side.",
         fig={"caption": "May evening under the cherry", "caption_ru": "Майский вечер, вишни в цвету"}),
    dict(name="d01_03", fn=d01_03, part="1.I", en=56, alt="A closed carriage with two horses and a driver on a grey thawing road among birches, leaving Petersburg.",
         fig={"caption": "The road away from Petersburg", "caption_ru": "Дорога из Петербурга"}),
    dict(name="d01_04", fn=d01_04, part="1.I", en=75, alt="The Thursday circle in a lamp-lit drawing-room around the samovar: the professor, the lady of the house and the town's free-thinkers.",
         fig={"caption": "The Thursday circle", "caption_ru": "Кружок по четвергам"}),
    dict(name="d01_05", fn=d01_05, part="1.II", en=2, alt="A night study full of books: the tutor sits by the lamp and a boy stands beside him, listening.",
         fig={"caption": "The tutor and the boy", "caption_ru": "Наставник и мальчик"}),
    dict(name="d01_06", fn=d01_06, part="1.II", en=24, alt="In the governor's study a tall pale young man stands very close to the stout old governor, who looks alarmed; two officers stand back.",
         fig={"caption": "In the governor's study", "caption_ru": "В кабинете губернатора"}),
    dict(name="d01_07", fn=d01_07, part="1.II", en=58, alt="In her drawing-room a stately lady sits sternly while the plump old tutor, in a red cravat, talks to her airily.",
         fig={"caption": "A talk in the drawing-room", "caption_ru": "Разговор в гостиной"}),
    dict(name="d01_08", fn=d01_08, part="1.II", en=140, alt="On a rainy morning a stern lady in black stands over a quiet young woman who sits with her embroidery.",
         fig={"caption": "Varvara Petrovna and Dasha", "caption_ru": "Варвара Петровна и Даша"}),
    dict(name="d01_09", fn=d01_09, part="1.II", en=168, alt="A lady in black with an umbrella strides along the wet wooden planks of a small town street in the rain.",
         fig={"caption": "Through the wet streets", "caption_ru": "По мокрым улицам"}),
]

if __name__ == "__main__":
    os.makedirs("art", exist_ok=True)
    meta = []
    for it in ITEMS:
        artlib._ids[0] = 0
        open(f"art/{it['name']}.svg", "w").write(svg(it['fn']()))
        meta.append({k: v for k, v in it.items() if k != "fn"})
    json.dump(meta, open("art_meta_d01.json", "w"), ensure_ascii=False, indent=1)

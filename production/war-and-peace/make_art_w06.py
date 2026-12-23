import os, json, sys, math
sys.dont_write_bytecode = True
import artlib
from artlib import *
from chars import *


# ------------------------------------------------------------ local helpers
def stars(seed, n, y1=420):
    r = R(seed)
    return "".join(circ(r.uniform(0, W), r.uniform(0, y1), r.uniform(1, 2.6), "#fff6dc", op(f"{r.uniform(.4, .95):.2f}")) for _ in range(n))

def moon(x, y, r=46):
    return glow(x, y, r * 5, "#dfe8ff", .35) + circ(x, y, r, "#f6f2e0")

def sleigh(x, y, s=1.0, flip=1, col="#7a2a2a", people=""):
    b = path("M-120 0 Q-150 0 -150 -30 M120 0 Q150 0 150 -30", "none", "#2a1a14", 8) + line(-120, 0, 120, 0, "#2a1a14", 8)
    b += path("M-130 -30 L130 -30 L110 -80 Q0 -96 -110 -80 Z", col) + rect(-126, -40, 252, 12, "#3a1a1a", 4)
    b += path("M-130 -78 Q-150 -120 -120 -130 L-90 -80 Z", "#5a1a1e")
    return g(b + people, x, y, s, flip)

def troika(x, y, s=1.0, flip=1, cols=("#6a3c24", "#2a2024", "#8a5a38"), dist=380):
    b = ""
    for dx, dy, c, sc in ((-50, -60, cols[0], .92), (-10, 40, cols[2], .92), (0, -10, cols[1], 1.0)):
        b += horse(dx * 1.0 + dist, dy, sc, 1, c)
    return g(b, x, y, s, flip)

def snow(y0, col1="#dfe8f2", col2="#b8c8dc", seed=7):
    r = R(seed)
    b = vgrad(0, y0, W, H - y0, col1, col2)
    for _ in range(40):
        x, y = r.uniform(0, W), r.uniform(y0 + 10, H - 5)
        b += ell(x, y, r.uniform(30, 90), r.uniform(3, 8), "#ffffff", op(.35))
    return b

def snow_tree(x, base, h, seed=1):
    r = R(seed)
    b = rect(x - 6, base - h * .3, 12, h * .3, "#2e2018")
    for i in range(5):
        w = h * (.34 - i * .05); yy = base - h * (.2 + i * .18)
        b += path(f"M{x-w:.0f} {yy:.0f} L{x:.0f} {yy-h*.3:.0f} L{x+w:.0f} {yy:.0f} Z", "#2f4a44") + path(f"M{x-w*.8:.0f} {yy-4:.0f} L{x:.0f} {yy-h*.3:.0f} L{x+w*.6:.0f} {yy-8:.0f} Q{x:.0f} {yy-h*.12:.0f} {x-w*.8:.0f} {yy-4:.0f} Z", "#e6eef6", None, 0, op(.85))
    return b

def onion(x, y, s=1.0, wall_="#efe6d2", dome="#3f7a5a"):
    b = rect(-26, -120, 52, 120, wall_) + path("M-34 -118 C-52 -168 -8 -176 0 -214 C8 -176 52 -168 34 -118 Z", dome) + line(0, -214, 0, -250, GOLD, 4) + line(-9, -234, 9, -234, GOLD, 4)
    b += rect(-9, -86, 18, 40, "#4a3a3a", 8)
    return g(b, x, y, s)

def tower(x, y, s=1.0, wall_="#a8382c"):
    b = rect(-34, -200, 68, 200, wall_) + path("M-46 -198 L0 -300 L46 -198 Z", "#2f6a56") + rect(-12, -150, 24, 40, "#3a2a2c", 10) + circ(0, -300, 8, GOLD)
    return g(b, x, y, s)

def kremlin_wall(y, x0=0, x1=W, h=90, col="#a8382c"):
    b = rect(x0, y - h, x1 - x0, h, col)
    for x in range(int(x0), int(x1), 36):
        b += rect(x + 4, y - h - 22, 22, 24, col) + path(f"M{x+2} {y-h-22} L{x+15} {y-h-34} L{x+28} {y-h-22} Z", col)
    return b + rect(x0, y - h, x1 - x0, 8, "#00000030")

def chandelier(x, y, s=1.0):
    b = line(0, -400, 0, 0, "#6a5a30", 4) + ell(0, 0, 90, 14, GOLD) + ell(0, -30, 60, 10, GOLD) + ell(0, 14, 54, 9, "#d9a850")
    for dx in (-80, -44, 0, 44, 80):
        b += rect(dx - 4, -20, 8, 20, "#f4efe2") + path(f"M{dx} -36 C{dx+8} -24 {dx+4} -20 {dx} -20 C{dx-4} -20 {dx-8} -26 {dx} -36 Z", "#ffd04a")
    return glow(x, y, 360 * s, "#ffd27a", .5) + g(b, x, y, s)

def lantern(x, y, s=1.0):
    return glow(x, y, 120 * s, "#ffc873", .6) + g(line(0, 0, 0, 160, "#2a1a14", 5) + rect(-12, -10, 24, 32, "#ffd27a", 4) + rect(-14, -16, 28, 8, "#2a1a14"), x, y, s)

def soldier_line(xs, y, s, fn, flip=1):
    return "".join(fn(x, y + (i % 2) * 6, s, flip) for i, x in enumerate(xs))

def balashev(x, y, s=1.0, flip=1):
    return man(0, 0, 1, 1, coat="#2f5a3c", trousers="#e8e4d8", hair="#6a4a2c", moust=None).join(["", ""]) if False else g(man(0, 0, 1, 1, coat="#2f5a3c", trousers="#e8e4d8", hair="#4a3a2c") + _eps_local(), x, y, s, flip)

def _eps_local():
    return rect(-34, -250, 22, 8, GOLD, 3) + rect(14, -250, 22, 8, GOLD, 3)

def arakcheev(x, y, s=1.0, flip=1):
    return g(man(0, 0, 1, 1, coat="#3a4a3a", trousers="#e0dccc", hair="#3a3a3a", style="short") + _eps_local(), x, y, s, flip)


# ------------------------------------------------------------ pictures
def w06_01():   # 2.4.X: the mummers' troikas in the moonlight
    b = vgrad(0, 0, W, 560, "#15203a", "#2c4468", "#5a7898") + stars(3, 120) + moon(1220, 170)
    b += hill(470, "#3f566e", 4, 20) + hill(520, "#546e88", 6, 18)
    b += "".join(snow_tree(x, 560, h, i) for i, (x, h) in enumerate([(120, 190), (230, 140), (1420, 210), (1540, 160), (700, 120), (760, 100)]))
    b += snow(540, "#c9d8ea", "#8fa6c4") + path("M-40 780 C300 700 700 640 1100 600 C1300 580 1500 570 1700 560 L1700 650 C1400 660 1100 700 760 760 C500 810 200 860 -40 900 Z", "#e8f0fa")
    b += path("M-40 760 C300 690 700 630 1100 592", "none", "#b8c8dc", 3)
    # far troika, small
    b += g(troika(0, 0, 1, 1, dist=0), 560, 640, .26)
    # near troika
    ppl = natasha(-40, -76, .5, 1, girl=False) + sonya(30, -76, .5, 1) + nikolai(90, -76, .44, 1)
    b += sleigh(720, 800, 1.0, 1, "#7a2a2a", ppl)
    b += g(troika(0, 0, 1, 1, dist=0), 960, 800, .55)
    r = R(11)
    for _ in range(60):
        b += ell(r.uniform(300, 1500), r.uniform(560, 880), r.uniform(8, 22), 3, "#ffffff", op(.6))
    return b

def w06_02():   # 2.5.I opener: Moscow in winter, Pierre drives past the shrine
    b = vgrad(0, 0, W, 560, "#9fb4cc", "#d9dfe6", "#f1e2c8") + glow(1300, 300, 420, "#fff0c0", .5)
    b += kremlin_wall(520, 0, W, 90) + tower(1040, 520, 1.2) + tower(300, 520, .9)
    b += "".join(onion(x, 470, s, w, d) for x, s, w, d in [(520, 1.5, "#efe6d2", "#3f7a5a"), (700, 1.1, "#efe6d2", "#c79a4a"), (860, 1.3, "#efe6d2", "#4a5f9a"), (1230, 1.0, "#efe6d2", "#3f7a5a"), (1420, 1.4, "#efe6d2", "#c79a4a")])
    b += snow(520, "#e6eef6", "#b8c6dc") + path("M-40 900 C300 760 700 700 1100 680 L1700 680 L1700 760 C1300 760 800 820 500 900 Z", "#c9d2e0")
    # the Iberian shrine gate with tapers
    b += rect(60, 440, 150, 160, "#b8a47a") + path("M50 442 L135 380 L220 442 Z", "#3f6a56") + rect(100, 490, 70, 110, "#3a1e1a", 30) + "".join(candle(112 + i * 18, 580, .5) for i in range(4))
    # people with bundles
    b += peasant(380, 700, .5, 1) + peasant(430, 710, .46, -1)
    b += sleigh(940, 860, 1.05, 1, "#3a3a56", pierre(10, -78, .56, 1, coat="#5a4630"))
    b += troika(0, 0, 1, 1, dist=0) if False else g(horse(0, 0, 1, 1, "#4a3a30"), 1190, 860, .56)
    b += lantern(740, 600, .9)
    return b

def w06_03():   # 2.5.IV: Marya and Pierre in the drawing room after the dinner
    b = wall("#8a6a58", "#7a5a48", fy=660) + window(150, 130, 260, 330, sky=("#8a98ac", "#c9d0d8"), rain=False, curtain="#4a3a52")
    b += frame(1000, 140, 230, 150, "#4a5a50") + frame(1280, 170, 170, 120, "#5a4a3a")
    b += rect(560, 380, 340, 280, "#3a2a22", 6) + rect(574, 394, 312, 250, "#4a362c") + rect(540, 366, 380, 20, "#2a1a14", 4)
    b += rug(800, 800, 560, "#5a2a34")
    b += rect(1160, 520, 300, 22, "#2a1a14", 4) + rect(1170, 542, 20, 120, "#2a1a14") + rect(1430, 542, 20, 120, "#2a1a14") + lamp(1310, 520, .9, "#d8a050")
    seat = "#6a3a3e"
    b += marya(620, 800, 1.5, 1, sit=True, seat=seat)
    b += pierre(980, 800, 1.5, -1, sit=True, seat=seat)
    b += glow(800, 400, 700, "#ffc873", .15)
    return b

def w06_04():   # 2.5.IX: the opera
    b = rect(0, 0, W, H, "#2a0e16") + vgrad(0, 0, W, 620, "#3a1220", "#5a1e28", "#8a3a2c")
    # the stage far away
    b += rect(420, 330, 760, 330, "#1a0c14") + vgrad(450, 350, 700, 280, "#6a7a98", "#c9bfa0", "#d8c488")
    b += "".join(tree(x, 590, 130, "#3a2a1e", ("#4a6a44", "#5a7a4c", "#3a5a3a"), seed=i) for i, x in enumerate((520, 640, 1020, 1120)))
    for i, x in enumerate((690, 760, 840, 900)):
        b += woman(x, 640, .26, 1, dress=("#c8403c", "#f2eadb")[i % 2], hair="#2a1a1a")
    b += man(960, 640, .28, -1, coat="#3a5a9a", trousers="#e8e4d8")
    b += glow(800, 640, 380, "#ffd8a0", .45)
    b += rect(420, 650, 760, 40, "#3a2018") + path("M380 330 L420 330 L420 690 L330 700 Z M1180 330 L1220 330 L1270 700 L1180 690 Z", "#8a2a34") + rect(400, 300, 800, 36, "#8a2a34")
    # tiers of boxes at the sides
    for side in (0, 1):
        for k in range(3):
            x = 20 + k * 90 if side == 0 else 1350 - k * 90
            for j in range(3):
                y = 120 + j * 170 + k * 14
                b += rect(x, y, 230 if side == 0 else 230, 150, "#1a0c12", 6) + rect(x, y + 118, 230, 32, "#8a2a34", 4) + rect(x, y + 114, 230, 6, GOLD)
                if (k + j) % 2 == 0:
                    b += woman(x + 70, y + 118, .26, 1, dress=["#e8d8e0", "#a8d0c8", "#d8b0b0"][(j + k) % 3], hair="#2a1a1a") + man(x + 150, y + 118, .26, -1, coat="#2a2a3a")
    b += chandelier(800, 150, .9)
    # the Rostovs' box in the foreground, right, with Natasha
    b += rect(900, 640, 700, 260, "#1a0c12") + rect(880, 628, 740, 40, "#8a2a34", 6) + rect(880, 624, 740, 8, GOLD)
    b += rect(900, 640, 700, 260, "#22101a") + glow(1250, 720, 300, "#ffc873", .2)
    b += natasha(1100, 900, 1.05, -1, sit=False) + sonya(1260, 900, .98, -1) + count_rostov(1430, 900, 1.0, -1)
    b += rect(880, 760, 740, 140, "#8a2a34") + rect(880, 752, 740, 12, GOLD)
    # Helene's box, left foreground
    b += rect(0, 640, 640, 260, "#22101a") + rect(0, 620, 660, 36, "#8a2a34", 6) + rect(0, 616, 660, 8, GOLD) + glow(300, 720, 300, "#ffc873", .2)
    b += helene(240, 900, 1.05, 1) + prince_vasili(470, 900, .95, 1) if False else helene(240, 900, 1.05, 1)
    b += rect(0, 760, 640, 140, "#8a2a34") + rect(0, 752, 640, 12, GOLD)
    # stalls: Anatole and Dolokhov small, in front of the stage
    b += rect(0, 700, W, 20, "#00000000") + anatole(700, 790, .55, -1) + dolokhov(780, 794, .52, -1)
    return b

def w06_05():   # 2.5.XIII: Helene's evening, Mlle George recites
    b = wall("#5a2a38", "#6a3444", fy=680) + chandelier(800, 70, 1.2) + chandelier(300, 90, .7) + chandelier(1300, 90, .7)
    b += rect(80, 130, 160, 360, "#2a1a14", 6) + rect(94, 144, 132, 332, "#3a4a58") + frame(1340, 150, 190, 250, "#4a3a3a")
    b += rug(800, 800, 600, "#3a2a50")
    # the actress in a red shawl
    sh = path("M-34 -270 L50 -250 L44 -160 L-10 -120 Z", "#b8242a")
    b += g(woman(0, 0, 1, 1, dress="#e8e0d0", hair="#2a1a1a", arm=[(-30, 50), (-20, 120)], arm2=[(40, -10), (60, -70)]) + sh, 800, 790, 1.35)
    # audience on chairs in a half-circle
    seat = "#a88a4a"
    b += natasha(430, 880, 1.2, 1, sit=True, seat=seat) + count_rostov(280, 880, 1.15, 1, sit=True, seat=seat)
    b += helene(1180, 860, 1.2, -1, sit=True, seat=seat)
    b += anatole(520, 880, 1.25, 1) if False else ""
    b += anatole(1360, 900, 1.3, -1)
    b += man(160, 880, 1.15, 1, coat="#2a2a3a", sit=True, seat=seat) + woman(1480, 880, 1.15, -1, dress="#8a3a5a", sit=True, seat=seat)
    return b

def w06_06():   # 2.5.XVII: the troikas tear down the Moscow boulevard
    b = vgrad(0, 0, W, 520, "#141a30", "#2a3550", "#4a5a74") + stars(8, 80, 300) + moon(240, 130, 40)
    b += rect(0, 360, 520, 360, "#5a4a44") + rect(1080, 340, 520, 380, "#6a5a4c")
    for k in range(5):
        for j in range(3):
            b += rect(30 + k * 96, 400 + j * 100, 50, 64, "#ffc873" if (k + j) % 3 else "#3a3640") + rect(1110 + k * 96, 380 + j * 104, 50, 64, "#ffc873" if (k * 2 + j) % 3 else "#3a3640")
    b += path("M-20 360 L540 360 L520 330 L0 330 Z", "#3a2a28") + path("M1080 340 L1620 340 L1620 310 L1100 310 Z", "#3a2a28")
    b += rect(0, 560, W, 340, "#3a4252") + path("M560 540 L1040 540 L1700 900 L-100 900 Z", "#cfd8e6") + path("M600 540 L1000 540 L1260 900 L340 900 Z", "#e6ecf4", None, 0, op(.6))
    b += "".join(lantern(x, 520 + (x - 400) * 0.0, 1.1) for x in (380, 1220)) 
    for lx, ly, s in ((330, 470, 1.0),):
        pass
    # the troika in the front
    ppl = anatole(0, -74, .58, 1, coat="#6a4a30") + dolokhov(70, -74, .54, 1) + man(-90, -74, .5, 1, coat="#2a2a3a", hat=None) if False else anatole(10, -74, .6, 1, coat="#6a4a30") + dolokhov(86, -74, .55, 1)
    b += g(troika(0, 0, 1, 1, dist=0), 1000, 790, .78)
    b += sleigh(520, 830, 1.15, 1, "#2a3a6a", ppl)
    b += man(430, 740, .6, 1, coat="#4a3a2a")  # the young driver on the box
    r = R(5)
    for _ in range(80):
        b += ell(r.uniform(200, 1500), r.uniform(600, 890), r.uniform(8, 24), 3, "#ffffff", op(.6))
    return b

def w06_07():   # 3.1.I opener: the armies move east
    b = vgrad(0, 0, W, 520, "#f2b27a", "#f6d49a", "#f8e8c4") + glow(300, 440, 520, "#fff0c0", .8)
    b += hill(470, "#a8a67a", 3, 18) + hill(520, "#8a9a62", 5, 20)
    b += path("M-40 560 C300 520 700 580 1000 540 C1300 500 1500 560 1700 530 L1700 600 C1500 620 1300 570 1000 610 C700 650 300 590 -40 630 Z", "#8fb0c8")
    b += rect(0, 600, W, 300, "#8a8a52") + vgrad(0, 600, W, 300, "#9a9a58", "#5a6a3a")
    b += path("M-100 880 C300 780 700 700 1000 650 C1200 620 1500 590 1700 580 L1700 640 C1400 660 1200 690 900 740 C600 800 200 900 -100 920 Z", "#c9b48a")
    b += tufts(3, 640, 890, 40, "#4a5a30")
    # columns of marching men, getting smaller with distance
    for row, (y, s, n) in enumerate([(650, .2, 22), (690, .27, 16), (740, .36, 12), (810, .5, 8)]):
        xs = [1500 - i * (1500 / n) * .9 + (row * 13) % 40 for i in range(n)]
        xs = [x * (1 - (y - 650) / 900) + 180 for x in xs]
        b += soldier_line(sorted(xs, reverse=True), y, s, soldier_fr, -1)
    b += g(horse(0, 0, 1, -1, "#4a3a30"), 560, 700, .3)
    # guns on the road, dust
    b += "".join(ell(300 + i * 120, 700 + i * 12, 90, 16, "#e8d4a0", op(.4)) for i in range(6))
    b += napoleon(1330, 880, .7, -1) 
    b += "".join(path(f"M{x} {y} q-6 -30 6 -60", "none", "#8a6a50", 6, op(.35)) for x, y in ((1200, 640), (1100, 650)))
    return b

def w06_08():   # 3.1.III: the ball at Bennigsen's country house; the Emperor and Balashev in the garden
    b = vgrad(0, 0, W, 600, "#101a38", "#243558", "#4a5a80") + stars(12, 90, 300) + moon(1380, 140, 34)
    b += hill(480, "#1e3a3a", 3, 20)
    b += house(560, 640, 1.9, "#efe3c4", "#3f5a4a", lit=True)
    b += "".join(rect(560 - 190 * 1.9 + 28 + i * 106, 640 - 102 * 1.9, 60, 100, "#ffd27a", 0, op(.9)) for i in range(0, 7, 1))
    b += glow(560, 480, 700, "#ffd27a", .35)
    b += rect(0, 640, W, 260, "#2e4a38") + vgrad(0, 640, W, 260, "#2e4a38", "#142418") + tufts(5, 660, 890, 40, "#3a5a40")
    b += path("M300 900 C500 780 700 700 900 660 L1000 660 C860 740 760 800 680 900 Z", "#8a8a74")
    b += "".join(tree(x, 700, h, "#2a1a14", ("#2e4a34", "#3a5a3a", "#244030"), seed=i) for i, (x, h) in enumerate([(1180, 260), (1320, 300), (1470, 260), (60, 240)]))
    b += "".join(lantern(x, y, 1.0) for x, y in ((1040, 640), (1130, 660), (800, 600)))
    b += alexander(1000, 880, 1.15, -1) + balashev(1160, 880, 1.1, 1) + arakcheev(1520, 900, 1.0, -1)
    b += "".join(circ(150 + i * 48, 720 + (i % 2) * 8, 3, "#ffe090") for i in range(0))
    return b


ITEMS = [
    dict(name="w06_01", fn=w06_01, part="2.4.X", en=54,
         alt="Under a full moon on the snow, the Rostovs' mummers race in troikas along a frozen road toward a neighbour's house.",
         fig={"caption": "The mummers' moonlit sleigh ride", "caption_ru": "Святочная поездка при луне"}, art_part=False),
    dict(name="w06_02", fn=w06_02, part="2.5.I", en=0,
         alt="Winter Moscow: Pierre drives in a sleigh past the Kremlin wall, onion domes and a shrine lit with candles.",
         fig={"caption": "Pierre in winter Moscow", "caption_ru": "Пьер в зимней Москве"}, art_part=True),
    dict(name="w06_03", fn=w06_03, part="2.5.IV", en=1,
         alt="In a lamplit drawing room Princess Marya sits beside Pierre after dinner and speaks of her troubles.",
         fig={"caption": "Marya and Pierre after dinner", "caption_ru": "Марья и Пьер после обеда"}, art_part=False),
    dict(name="w06_04", fn=w06_04, part="2.5.IX", en=0,
         alt="At the Moscow opera Natasha sits in the Rostovs' box, while Helene's box glows opposite and Anatole watches from the stalls.",
         fig={"caption": "Natasha at the opera", "caption_ru": "Наташа в опере"}, art_part=False),
    dict(name="w06_05", fn=w06_05, part="2.5.XIII", en=3,
         alt="In Helene's candlelit salon an actress in a red shawl recites to seated guests, Natasha among them and Anatole standing near.",
         fig={"caption": "Mademoiselle George recites", "caption_ru": "Декламация мадемуазель Жорж"}, art_part=False),
    dict(name="w06_06", fn=w06_06, part="2.5.XVII", en=22,
         alt="At night two men in a sleigh with three horses dash along a snowy Moscow street lined with lit windows.",
         fig={"caption": "The troika races through Moscow", "caption_ru": "Тройка мчится по Москве"}, art_part=False),
    dict(name="w06_07", fn=w06_07, part="3.1.I", en=0,
         alt="At dawn long columns of French soldiers, riders and dust move east across a wide plain toward the Russian frontier.",
         fig={"caption": "The armies move east", "caption_ru": "Армии идут на восток"}, art_part=True),
    dict(name="w06_08", fn=w06_08, part="3.1.III", en=3,
         alt="On a summer night at a brightly lit country house, the Emperor walks in the garden with an adjutant bringing urgent news.",
         fig={"caption": "News in the garden at Vilna", "caption_ru": "Известие в саду, Вильна"}, art_part=False),
]

if __name__ == "__main__":
    os.makedirs("art", exist_ok=True)
    meta = []
    for it in ITEMS:
        artlib._ids[0] = 0
        open(f"art/{it['name']}.svg", "w").write(svg(it['fn']()))
        meta.append({k: v for k, v in it.items() if k != "fn"})
    json.dump(meta, open("art_meta_w06.json", "w"), ensure_ascii=False, indent=1)

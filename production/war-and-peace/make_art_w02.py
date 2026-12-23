import os, json, sys
sys.dont_write_bytecode = True
import artlib
from artlib import *
from chars import *


def puff(x, y, r, col="#d8d4cc", o=.8, seed=1):
    rr = R(seed)
    return "".join(ell(x + rr.uniform(-r, r), y + rr.uniform(-r * .5, r * .5), rr.uniform(.4, .8) * r, rr.uniform(.3, .6) * r, col, op(o)) for _ in range(7))


def spire_church(x, y, s=1.0, wall_="#e6dcc4", roof="#7a4a3c"):
    b = rect(-40, -90, 80, 90, wall_) + path("M-48 -88 L0 -140 L48 -88 Z", roof) + rect(-64, -150, 28, 150, wall_) + path("M-70 -148 L-50 -224 L-30 -148 Z", "#4a6a5a")
    b += rect(-8, -62, 16, 36, "#4a3a3a", 8)
    return g(b, x, y, s)


def cottage(x, y, s=1.0, wall_="#d8c8a0", roof="#8a4a38", lit=False):
    b = rect(-60, -60, 120, 60, wall_) + path("M-72 -58 L-40 -104 L40 -104 L72 -58 Z", roof)
    b += rect(-42, -44, 20, 22, "#ffc873" if lit else "#4a4450") + rect(20, -44, 20, 22, "#ffc873" if lit else "#4a4450")
    b += line(-60, -60, 60, 0, "#6a4a38", 3) + line(60, -60, -60, 0, "#6a4a38", 3)
    return g(b, x, y, s)


def cannon(x, y, s=1.0, flip=1):
    b = path("M-70 -46 L-70 -34 L40 -26 L90 -34 L90 -52 L40 -52 Z", "#2e2c2c") + ell(88, -44, 7, 10, "#1a1818")
    b += path("M-100 -10 L-40 -34 L-40 -22 L-100 4 Z", "#5a3c28")
    b += circ(-20, -34, 36, "#5a3c28") + circ(-20, -34, 28, "none", 'stroke="#2a1a14" stroke-width="5"') + circ(-20, -34, 7, "#2a1a14")
    b += "".join(line(-20, -34, -20 + 28 * math.cos(a * math.pi / 4), -34 + 28 * math.sin(a * math.pi / 4), "#2a1a14", 4) for a in range(8))
    return g(b, x, y, s, flip)


def ranks(x0, y, n, s, dx, rows=1, dy=14, seed=1, coat="#4a5e3a", fn=None):
    b = ""
    fn = fn or soldier_ru
    for r_ in range(rows):
        for i in range(n):
            b += fn(x0 + i * dx + (r_ % 2) * dx / 2, y + r_ * dy, s)
    return b


# ---------------------------------------------------------------- 1. 1.2.I opener: the regiment drawn up at Braunau
def p01():
    b = vgrad(0, 0, W, 520, "#a9b4c0", "#d8d2c0", "#ecdcb4") + glow(1200, 380, 380, "#fff0d0", .5)
    b += hill(430, "#a8a888", 4, 20) + hill(480, "#8f9a74", 6, 22)
    b += spire_church(1120, 520, 1.0) + cottage(940, 540, .9, "#d8c8a0") + cottage(1290, 545, .8, "#cdb890", "#6a4a3a") + cottage(1420, 536, .7, "#d8c8a0", "#7a5a40")
    b += "".join(tree(x, 540, h, "#3a2a1e", ("#a8883a", "#b8943c", "#8a7a32"), seed=s) for x, h, s in [(780, 150, 1), (1530, 170, 2), (250, 140, 3), (90, 180, 4)])
    b += vgrad(0, 520, W, 380, "#8d9a62", "#5a6e3e") + tufts(3, 560, 880, 50, "#4a5e30")
    b += path("M1100 900 C1050 760 980 640 960 548 L1004 548 C1040 650 1150 760 1260 900 Z", "#c9b48a")
    # the squares in grey greatcoats on the meadow
    for (x0, y0, n, sc) in [(150, 630, 11, .34), (170, 690, 12, .4), (130, 770, 12, .5)]:
        b += ranks(x0, y0, n, sc, 62 * sc / .34 * .8 if False else int(sc * 190), rows=3 if sc < .45 else 2, dy=int(sc * 38))
    b += ranks(150, 640, 8, .34, 64, rows=2, dy=12, fn=lambda x, y, s: soldier_ru(x, y, s, coat="#8a8a82", trousers="#6c6a60"))
    # the regimental commander on his horse before the line, and two riders on the far road
    b += horse(900, 830, .62, -1, "#5a3a28") + man(700, 830, .62, 1, coat="#41593a", trousers="#e8e4d8", wide=1.3)
    b += horse(1010, 600, .22, -1, "#3a2a22") + horse(1060, 606, .22, -1, "#7a5a3a")
    return b


# ---------------------------------------------------------------- 2. 1.2.IV: Rostov rides back to the German village
def p04():
    b = vgrad(0, 0, W, 560, "#b8c8d0", "#e4dcc0", "#f0dcae") + glow(300, 300, 340, "#fff0c0", .5)
    b += hill(430, "#a8a078", 5, 20) + rect(0, 540, W, 360, "#8a8a58")
    # the German house with timbered wall
    b += rect(760, 300, 600, 280, "#e0d0a8") + path("M730 304 L1060 150 L1390 304 Z", "#9a4a3a") + rect(1030, 120, 36, 70, "#5a3a30")
    for xx in range(790, 1360, 90):
        b += line(xx, 306, xx, 580, "#5a3a2a", 8)
    b += line(760, 440, 1360, 440, "#5a3a2a", 8)
    for xx in (830, 1000, 1180):
        b += rect(xx, 340, 56, 68, "#4a5668") + line(xx + 28, 340, xx + 28, 408, "#e0d0a8", 4)
    b += rect(1100, 456, 80, 124, "#5a3a24", 6) + rect(1060, 570, 160, 18, "#a89878") + rect(1080, 590, 120, 14, "#a89878")
    b += tree(640, 600, 260, "#3a2a1e", ("#c8923a", "#d8a840", "#b87a2e"), seed=11) + tree(1480, 620, 240, "#3a2a1e", ("#c8923a", "#a8742e", "#d8a840"), seed=12)
    b += vgrad(0, 600, W, 300, "#7a7a4a", "#4e5634") + tufts(8, 640, 880, 40, "#3c4a28")
    b += path("M0 780 C400 730 800 700 1100 640 L1160 650 C800 740 400 800 0 850 Z", "#a89870")
    b += rect(1440, 640, 90, 14, "#6a4a30") + line(1450, 654, 1450, 700, "#4a3020", 6) + line(1520, 654, 1520, 700, "#4a3020", 6)
    # Rostov dismounting, a hussar holding the horse
    b += horse(420, 800, .78, 1, "#7a4a28") + nikolai(640, 790, .95, -1) + hussar(250, 800, .78, 1)
    return b


# ---------------------------------------------------------------- 3. 1.2.VII: the bridge over the Enns
def p07():
    b = vgrad(0, 0, W, 460, "#a8b0b8", "#d4cdbc", "#e0d2b0")
    b += hill(300, "#8a9a88", 7, 22) + hill(360, "#7a8c6e", 9, 18)
    b += cottage(150, 380, 1.0, "#d8c8a0") + cottage(1450, 372, .9, "#c8b890", "#6a4a3a") + spire_church(1300, 400, .8)
    b += vgrad(0, 400, W, 500, "#7a9aa8", "#3e5a68")
    b += "".join(path(f"M{x} {y} q30 -12 60 0", "none", "#c8dce4", 3, op(.5)) for x, y in [(80, 760), (360, 700), (700, 800), (1000, 730), (1320, 790), (1500, 690)])
    # bridge deck, piles and railings
    b += rect(0, 560, W, 26, "#6a4a30")
    for x in range(40, W, 160):
        b += rect(x, 586, 22, 150, "#4a3424") + ell(x + 11, 738, 40, 10, "#d8ecf4", op(.6))
    b += rect(0, 470, W, 8, "#8a6a44") + "".join(rect(x, 470, 8, 92, "#8a6a44") for x in range(0, W, 120))
    # the dense crowd on the bridge
    r = R(13)
    for row, (sy, sc) in enumerate([(540, .34), (556, .36)]):
        for i in range(60):
            x = i * 28 + r.uniform(-6, 6) + row * 12
            b += soldier_ru(x, sy + r.uniform(-4, 4), sc, 1, coat=r.choice(["#4a5e3a", "#7a7a72", "#6a7060"]))
    b += "".join(line(x, 330, x - 4, 440, "#2a2a30", 3) for x in range(10, W, 46))
    # a wagon and the Cossack with two horses, Nesvitski against the rail
    b += rect(980, 480, 150, 50, "#6a4a30") + path("M970 480 Q1055 410 1140 480 Z", "#c8c0a8") + circ(1010, 540, 20, "#3a2a1e") + circ(1100, 540, 20, "#3a2a1e")
    b += horse(520, 560, .5, 1, "#3a2a22") + horse(600, 560, .5, 1, "#7a5a3a") + cossack(440, 572, .52, 1)
    b += man(720, 575, .5, 1, coat="#41593a", trousers="#e8e4d8", wide=1.45, tall=.95, hair="#4a3a2a")
    # shots: smoke over the water
    b += puff(1180, 340, 60, "#cfcbc4", .7, 3) + puff(1220, 300, 80, "#d8d4cc", .6, 4) + circ(340, 740, 6, "#ffffff", op(.7)) + ell(340, 748, 40, 10, "#e8f2f6", op(.7))
    return b


# ---------------------------------------------------------------- 4. 1.2.X: Bilibin's study at Brunn
def p10():
    b = wall("#6a4a46", "#7a5a52", "#4a3226", 650, 3)
    b += window(130, 110, 220, 330, ("#2a3652", "#5a6a8a"), False, 9, "#5a2a34", False)
    # fireplace
    b += rect(1050, 280, 420, 380, "#c8bca8") + rect(1100, 380, 320, 280, "#1a100e") + glow(1260, 600, 280, "#ff9a3a", .8)
    b += path("M1180 650 L1210 560 L1240 650 Z M1250 650 L1280 540 L1320 650 Z M1320 650 L1350 580 L1380 650 Z", "#ff9a3a") + rect(1030, 262, 460, 30, "#e0d4bc", 4)
    b += rect(1180, 190, 20, 72, "#b58a42") + ell(1190, 180, 40, 12, "#c8a050") + frame(780, 120, 190, 150, "#6a5a4a")
    b += rug(760, 760, 560, "#7a2a30")
    b += table(560, 520, 420, 180, "#f0e8d6") + plate(480, 520, "#b8602c", 1.0) + cup(620, 516, 1.2) + candle(700, 510, 1.1) + glow(560, 460, 320, "#ffc873", .35)
    b += man(430, 700, 1.45, 1, sit=True, coat="#3a5638", trousers="#e8e4d8", hair="#2a2018", wide=.88, seat="#5a2a2a", arm=[(28, 70), (86, 100)]) if False else ""
    b += man(430, 740, 1.15, 1, sit=True, coat="#3a5638", trousers="#e8e4d8", hair="#2a1c18", wide=.9, seat="#5a2a2a", arm=[(30, 70), (88, 104)])
    b += man(1010, 760, 1.15, -1, coat="#4a3a58", trousers="#2a2430", hair="#b8a888", wide=1.12, sit=True, seat="#3a4a5a", arm=[(30, 66), (70, 96)])
    return b


# ---------------------------------------------------------------- 5. 1.2.XV: Tushin's battery above Schongrabern
def p15():
    b = vgrad(0, 0, W, 540, "#8c94a0", "#b8b8b0", "#d8d0b8")
    b += puff(1000, 250, 150, "#c4c2c0", .6, 21) + puff(500, 200, 180, "#b8b8bc", .5, 22) + puff(1350, 330, 130, "#b0b0b4", .6, 23)
    b += hill(430, "#9a9c88", 15, 14) + hill(470, "#7e8a68", 16, 16)
    b += cottage(1300, 480, .6, "#cdb890", "#6a4a3a") + cottage(1400, 486, .5, "#d8c8a0", "#7a5a40") + spire_church(1180, 486, .5)
    # the French lines far off: blue dots in rows and dark smoke
    for x in range(700, 1100, 30):
        b += soldier_fr(x, 500, .1)
    b += puff(900, 440, 40, "#d8d4cc", .5, 31)
    b += vgrad(0, 520, W, 380, "#778860", "#46563a") + tufts(5, 580, 880, 50, "#37462c")
    b += path("M0 700 C400 680 900 640 1300 560 L1340 580 C900 700 400 760 0 780 Z", "#7a6a48", e=op(.5))
    # the battery on the highest point
    b += cannon(720, 740, .95, 1) + cannon(1050, 700, .85, 1) + cannon(380, 790, 1.05, 1)
    b += puff(840, 700, 50, "#e0dcd4", .8, 41) + puff(1170, 660, 40, "#e0dcd4", .7, 42)
    b += tushin(560, 790, 1.2, 1, arm=[(20, 62), (40, 100)]) + soldier_ru(250, 800, 1.0, 1, arm=[(26, 40), (50, 40)]) + soldier_ru(900, 760, .9, -1)
    b += rect(430, 800, 80, 10, "#5a3c28") + circ(470, 796, 8, "#2a2a2a")
    b += horse(1280, 880, .7, -1, "#6a3c24") + andrei(1290, 870, .8, -1) if False else ""
    b += horse(1330, 890, .72, -1, "#3a2a22") + andrei(1330, 770, .62, -1)
    return b


# ---------------------------------------------------------------- 6. 1.2.XXI: Bagration's hut, Tushin at the door
def p21():
    b = rect(0, 0, W, 640, "#5a4030") + "".join(rect(0, y, W, 6, "#3a281c") for y in range(0, 640, 52)) + vgrad(0, 640, W, 260, "#3a281c", "#1a100c")
    b += glow(800, 360, 760, "#ffb860", .55) + rect(1280, 200, 200, 240, "#ececd8", 0, op(.0))
    # captured French standard in the corner
    b += line(1450, 100, 1450, 700, "#6a4a30", 10) + path("M1450 110 L1580 130 L1560 220 L1450 210 Z", "#2a3a68") + path("M1450 150 L1570 170 L1565 190 L1450 180 Z", "#efeadc")
    b += table(700, 520, 640, 200, "#d8c8a8") + candle(640, 510, 1.4) + candle(880, 512, 1.2) + plate(540, 518, "#8a5a38", 1.2) + cup(980, 514, 1.3) + plate(760, 522, "#a8683a", 1.1)
    b += bagration(660, 640, 1.2, 1, sit=True, seat="#4a3020", arm=[(26, 60), (70, 92)])
    b += man(960, 650, 1.1, -1, coat="#3a5236", trousers="#e0dccf", hair="#8a847a", wide=1.1, sit=True, seat="#4a3020", arm=[(24, 60), (60, 92)])
    b += man(430, 650, 1.1, 1, coat="#44583a", trousers="#e0dccf", hair="#6a5a4a", wide=1.2, sit=True, seat="#4a3020")
    b += andrei(1130, 800, 1.2, -1) + man(300, 800, 1.1, 1, coat="#3a5236", trousers="#e0dccf", hair="#2a2018", wide=1.0) 
    # Tushin small and hesitant at the threshold (doorway on the right)
    b += rect(1180, 300, 200, 340, "#1a2034") + glow(1280, 540, 200, "#8aa0c8", .35) + tushin(1280, 800, 1.1, -1)
    return b


# ---------------------------------------------------------------- 7. 1.3.I opener: Petersburg, a palace on a winter evening
def p31():
    b = vgrad(0, 0, W, 560, "#2a3a62", "#7a7aa0", "#e4b888") + glow(1300, 470, 420, "#ffd8a0", .45)
    # the river and the far bank
    b += rect(0, 470, W, 70, "#3a4a70") + "".join(rect(x, 440, 60, 40, c) for x, c in [(60, "#5a5a74"), (240, "#6a647c"), (900, "#5a5a74"), (1320, "#6a647c")])
    b += rect(0, 520, W, 160, "#8a96b8") + path("M0 520 C400 500 900 540 1600 510 L1600 540 L0 560 Z", "#c8d0e4", e=op(.5))
    # the palace front with rows of lit windows
    b += rect(150, 250, 1300, 330, "#c8b090") + rect(150, 250, 1300, 26, "#e4d4b4") + rect(150, 560, 1300, 20, "#a89070")
    b += rect(670, 150, 260, 130, "#d8c8a8") + path("M650 154 L800 80 L950 154 Z", "#6a5a50")
    b += "".join(rect(670 + 40 * i, 170, 28, 70, "#e4d4b4") for i in range(0, 6, 2)) if False else ""
    for row in (300, 420):
        for i in range(16):
            x = 176 + i * 80
            lit = (i * 7 + row) % 3 != 0
            b += rect(x, row, 36, 80, "#ffc873" if lit else "#4a4a68", 3)
            if lit: b += glow(x + 18, row + 40, 70, "#ffc873", .35)
    b += rect(740, 440, 120, 140, "#4a3a34", 8) + glow(800, 560, 200, "#ffc873", .5)
    b += rect(150, 574, 1300, 12, "#7a6a60")
    # snowy square, a sleigh and a lamp
    b += vgrad(0, 580, W, 320, "#c8d0e0", "#8a96b8") + "".join(ell(x, y, w, 8, "#ffffff", op(.6)) for x, y, w in [(300, 700, 160), (1000, 760, 220), (1400, 820, 180), (600, 850, 200)])
    b += path("M1050 820 q150 -10 260 -20 l20 -40 l-120 -10 l-20 30 q-80 8 -150 10 Z", "#2a2630") + path("M1040 840 q130 20 280 -10", "none", "#8a8890", 5)
    b += horse(1010, 820, .52, 1, "#2a2224") + g(rect(-6, -140, 12, 140, "#2a2630") + circ(0, -150, 22, "#ffd88a") + glow(0, -150, 160, "#ffc873", .6), 190, 800, 1.2)
    b += prince_vasili(600, 840, .85, 1, arm=[(18, 62), (30, 100)]) + pierre(690, 850, .85, 1, coat="#6a4a30")
    return b


# ---------------------------------------------------------------- 8. 1.3.II: after supper in Prince Vasili's drawing room
def p32():
    b = wall("#3e5a56", "#4a6a64", "#4a2a20", 650, 5)
    b += rect(120, 120, 160, 260, "#241a2a") + glow(200, 250, 320, "#ffc873", .2)
    b += rug(800, 790, 640, "#5a2a34")
    b += piano(1330, 660, .9)
    b += table(620, 610, 300, 120, "#e8e0cc") + samovar(660, 586, .7) + cup(560, 600, 1.0) + lamp(520, 600, 1.0)
    b += candle(1060, 640, 1.2) + glow(900, 420, 600, "#ffc873", .3)
    b += helene(880, 780, 1.55, 1, arm=[(18, 52), (40, 88)]) + pierre(1080, 790, 1.5, -1)
    b += anna_pavlovna(300, 770, 1.0, 1) if False else ""
    b += prince_vasili(360, 770, 1.15, 1, arm=[(14, 60), (26, 100)]) + countess_rostov(180, 750, 1.1, 1, dress="#4a4a6a") if False else ""
    b += prince_vasili(1480, 760, 1.1, -1) + woman(1380, 760, 1.1, -1, dress="#5a4a6a", hair="#6a5a4a", style="bun", wide=1.1)
    return b


ITEMS = [
    dict(name="w02_01", fn=p01, part="1.2.I", en=0, alt="A Russian regiment in squares on an autumn meadow before an Austrian village and a church spire, awaiting the commander in chief.",
         fig={"caption": "The regiment waits at Braunau", "caption_ru": "Полк ждёт у Браунау"}, art_part=True),
    dict(name="w02_04", fn=p04, part="1.2.IV", en=1, alt="Young Rostov swings down from his horse before a timbered German house while a hussar takes the reins.",
         fig={"caption": "Rostov returns to quarters", "caption_ru": "Ростов возвращается на квартиру"}, art_part=False),
    dict(name="w02_07", fn=p07, part="1.2.VII", en=0, alt="Soldiers, wagons and horses crush together on a wooden bridge over a river as shells splash near it.",
         fig={"caption": "The crush on the bridge", "caption_ru": "Давка на мосту"}, art_part=False),
    dict(name="w02_10", fn=p10, part="1.2.X", en=2, alt="Prince Andrei dines in a warm study while the diplomat Bilibin sits by the fireplace.",
         fig={"caption": "Andrei at Bilibin's fireside", "caption_ru": "Андрей у камина Билибина"}, art_part=False),
    dict(name="w02_15", fn=p15, part="1.2.XV", en=18, alt="Guns of a small battery on a hill above a village, an officer on horseback beyond them, the enemy far off in smoke.",
         fig={"caption": "Tushin's battery on the hill", "caption_ru": "Батарея Тушина на холме"}, art_part=False),
    dict(name="w02_21", fn=p21, part="1.2.XXI", en=38, alt="Generals dine by candlelight in a hut with a captured banner; a shy captain stands at the door.",
         fig={"caption": "Bagration's supper after the battle", "caption_ru": "Ужин у Багратиона"}, art_part=False),
    dict(name="w02_31", fn=p31, part="1.3.I", en=0, alt="A lit palace on the Neva embankment at dusk in snow, a sleigh waiting and two men crossing the square.",
         fig={"caption": "Petersburg, a winter evening", "caption_ru": "Петербург, зимний вечер"}, art_part=True),
    dict(name="w02_32", fn=p32, part="1.3.II", en=20, alt="In a lamplit drawing room Pierre stands beside Helene while the elders talk apart.",
         fig={"caption": "Pierre and Hélène after supper", "caption_ru": "Пьер и Элен после ужина"}, art_part=False),
]

if __name__ == "__main__":
    os.makedirs("art", exist_ok=True)
    meta = []
    for it in ITEMS:
        artlib._ids[0] = 0
        open(f"art/{it['name']}.svg", "w").write(svg(it['fn']()))
        meta.append({k: v for k, v in it.items() if k != "fn"})
    json.dump(meta, open("art_meta_w02.json", "w"), ensure_ascii=False, indent=1)

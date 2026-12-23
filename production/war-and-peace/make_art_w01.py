import os, json, sys
sys.dont_write_bytecode = True
import artlib
from artlib import *
from chars import *


def sofa(x, y, w, col="#8a4a58", back=150):
    """y = floor; drawn behind the sitter (sitter hip about y-100)."""
    b = rect(x - w / 2, y - back - 40, w, back, col, 22) + rect(x - w / 2 - 20, y - 130, 40, 110, col, 14) + rect(x + w / 2 - 20, y - 130, 40, 110, col, 14)
    b += rect(x - w / 2, y - 100, w, 74, col, 14) + rect(x - w / 2 + 16, y - 100, w - 32, 12, "#ffffff", 6, op(.12))
    b += rect(x - w / 2 + 14, y - 30, 14, 30, "#2a1a14") + rect(x + w / 2 - 28, y - 30, 14, 30, "#2a1a14")
    return b


def armchair(x, y, col="#5a7a6a", flip=1):
    b = rect(-52, -230, 100, 150, col, 18) + rect(-62, -120, 22, 90, col, 10) + rect(40, -120, 22, 90, col, 10) + rect(-52, -100, 104, 46, col, 10)
    b += rect(-50, -30, 12, 30, "#2a1a14") + rect(38, -30, 12, 30, "#2a1a14")
    return g(b, x, y, 1.0, flip)


def pierre_sit(x, y, s=1.0, flip=1, **k):
    import chars
    k.setdefault("coat", "#6a4a30")
    over = g(chars._curls("#2a1c14") + chars._spectacles(), 0, 40)
    return g(man(0, 0, 1, 1, hair="#2a1c14", style="short", wide=1.4, sit=True, **k) + over, x, y, s * 1.08, flip)


def chandelier(x, y, s=1.0):
    b = line(0, -400, 0, 0, "#6a5a3a", 4) + ell(0, 0, 70, 12, GOLD) + path("M-70 0 Q0 60 70 0", "none", GOLD, 5)
    for dx in (-60, -30, 0, 30, 60):
        b += rect(dx - 3, -26, 6, 24, "#f4efe2") + path(f"M{dx} -44 C{dx+7} -34 {dx+4} -28 {dx} -27 C{dx-5} -28 {dx-7} -34 {dx} -44 Z", "#ffd04a")
    return glow(x, y - 20 * s, 300 * s, "#ffd27a", .55) + g(b, x, y, s)


def parquet(fy, c1="#7a5232", c2="#2a160e"):
    return vgrad(0, fy, W, H - fy, c1, c2) + "".join(line(800 + (x - 800) * .5, fy, x, H, "#000", 3, op(.22)) for x in range(-500, 2200, 150))


def icon_small(x, y, s=1.0):
    return g(rect(-22, -30, 44, 60, GOLD, 5) + rect(-16, -24, 32, 48, "#7a4a2a", 3) + circ(0, -8, 8, "#e4b89a") + path("M-12 24 Q0 2 12 24 Z", "#b0382a"), x, y, s)


# ---------------------------------------------------------------- 1.1.I opener: Anna Pavlovna's soiree
def w01_01():
    b = rect(0, 0, W, 640, "#c9a17a") + "".join(rect(x, 0, 18, 640, "#b98a64", 0, op(.5)) for x in range(20, W, 110))
    b += rect(0, 560, W, 80, "#00000028") + rect(0, 552, W, 10, "#8a5a3a")
    b += parquet(640)
    b += window(110, 120, 230, 330, sky=("#5a6a96", "#e8b890"), rain=False, garden=False, curtain="#8a3a4a")
    b += window(1240, 120, 230, 330, sky=("#5a6a96", "#e8b890"), rain=False, garden=False, curtain="#8a3a4a")
    b += chandelier(790, 120, 1.25)
    b += frame(600, 200, 190, 230, "#7a6a50") + frame(850, 200, 150, 200, "#6a7a60")
    b += rug(800, 800, 640, "#6e2a2c")
    # the sofa with Prince Vasili, Anna Pavlovna in the chair opposite
    b += sofa(520, 700, 420, "#8a4a58")
    b += prince_vasili(500, 720, 1.5, 1, sit=True)
    b += armchair(1000, 730, "#4a6a5a", -1)
    b += anna_pavlovna(1010, 730, 1.5, -1, sit=True, arm=[(18, 62), (40, 90)])
    # a little round table with tea
    b += table(780, 640, 130, 150, "#e9e2d0") + samovar(760, 624, .62) + cup(826, 620, .9)
    b += lamp(1360, 560, .8, shade="#c8603c") + rect(1330, 560, 60, 130, "#5a3a28")
    return b


# ---------------------------------------------------------------- 1.1.VI: Andrei, Pierre and the little princess
def w01_02():
    b = rect(0, 0, W, 640, "#6a4a3a") + "".join(rect(x, 0, 14, 640, "#5a3a2c", 0, op(.55)) for x in range(10, W, 90))
    b += rect(0, 560, W, 90, "#00000035") + rect(0, 552, W, 10, "#3a2418")
    b += parquet(640, "#4a2e1c", "#1a0e0a")
    b += window(1180, 110, 240, 340, sky=("#1c2036", "#3a3e60"), rain=False, garden=False, curtain="#5a2a34")
    # bookcase
    b += rect(80, 110, 360, 430, "#3a2418", 6) + "".join(rect(96, 130 + r * 100, 328, 80, "#2a1810") + "".join(rect(100 + i * 24, 134 + r * 100 + (i * 7 % 12), 18, 70 - (i * 7 % 12), c) for i, c in enumerate(["#7a2a2a", "#2a4a6a", "#8a6a2a", "#3a5a3a", "#6a3a5a", "#9a7a4a"] * 2)) for r in range(4))
    b += glow(800, 420, 560, "#ffc873", .45)
    # sofa with Pierre, feet up no; he sits big
    b += sofa(440, 740, 420, "#6a3a3a")
    b += pierre_sit(430, 760, 1.4, 1, arm=[(20, 60), (50, 80)])
    # table with lamp
    b += table(800, 600, 200, 200, "#7a3a3a") + lamp(800, 600, 1.0, shade="#d0703c")
    b += cup(730, 596, .9)
    # Andrei standing by the window, looking at his wife
    b += andrei(1130, 780, 1.75, -1, arm=[(10, 70), (-4, 100)], arm2=[(-14, 60), (-4, 90)])
    # Lise in the chair, hands up
    b += armchair(1380, 800, "#8a6a4a", -1)
    b += g(woman(0, 0, 1, 1, dress="#d4a8b0", hair="#6a4a2c", style="bun", sit=True, wide=1.25, arm=[(20, 40), (36, 10)], arm2=[(0, 40), (22, 6)]), 1390, 800, 1.45, -1)
    return b


# ---------------------------------------------------------------- 1.1.X: the conservatory, the doll
def palm(x, base, h, seed=1):
    r = R(seed)
    b = path(f"M{x-8} {base} Q{x} {base-h*.5:.0f} {x+r.uniform(-20, 20):.0f} {base-h}", "none", "#5a4a32", 12)
    top = (x, base - h)
    for i in range(9):
        a = -2.9 + i * .42
        L = r.uniform(110, 170)
        ex, ey = top[0] + math.cos(a) * L, top[1] + math.sin(a) * L * .5 + L * .35
        b += path(f"M{top[0]:.0f} {top[1]:.0f} Q{top[0]+math.cos(a)*L*.5:.0f} {top[1]-40:.0f} {ex:.0f} {ey:.0f}", "none", r.choice(["#2f6a3c", "#3f7a48", "#2a5a34"]), 14)
    return b


def tub(x, y, w=110, h=90, plant=True, seed=1):
    r = R(seed)
    b = path(f"M{x-w/2} {y-h} L{x+w/2} {y-h} L{x+w/2-12} {y} L{x-w/2+12} {y} Z", "#7a4a2a") + rect(x - w / 2 - 6, y - h - 12, w + 12, 16, "#8a5a32", 4)
    if plant:
        for _ in range(9):
            b += ell(x + r.uniform(-w * .5, w * .5), y - h - r.uniform(20, 80), r.uniform(16, 30), r.uniform(26, 50), r.choice(["#3f7a48", "#2f6a3c", "#4f8a50"]))
    return b


def w01_03():
    b = vgrad(0, 0, W, 560, "#cfe0d0", "#a8c8b0")
    # glass roof ribs
    b += "".join(line(x, 0, x - 60 + (x - 800) * .05, 560, "#e8f0ea", 6, op(.6)) for x in range(0, W + 100, 160))
    b += line(0, 180, W, 180, "#e8f0ea", 6, op(.6)) + line(0, 360, W, 360, "#e8f0ea", 6, op(.6))
    b += glow(1000, 120, 500, "#fff6d0", .5)
    b += rect(0, 540, W, 360, "#8a7a62") + vgrad(0, 560, W, 340, "#9a8a70", "#5a4a38")
    b += "".join(line(x, 560, x + (x - 800) * .6, H, "#000", 3, op(.15)) for x in range(-400, 2000, 120))
    b += palm(170, 610, 360, 3) + palm(1470, 620, 400, 5) + palm(1250, 600, 300, 7)
    b += tub(170, 650, 140, 110, False) + tub(1470, 660, 150, 120, False) + tub(1250, 640, 120, 100, False)
    b += tub(520, 700, 150, 120, True, 11) + tub(1090, 700, 150, 120, True, 12)
    # the doll lies on the floor between
    b += g(path("M-22 0 L22 0 L14 -50 L-14 -50 Z", "#e8d8c8") + circ(0, -62, 14, "#e4c4a4") + rect(-22, -30, 44, 30, "#b8506a"), 640, 840, 1.0, 1, 'transform-origin="center"')
    # Natasha on a tub, kissing Boris
    b += tub(800, 830, 190, 130, False)
    b += natasha(800, 700, 1.7, 1, girl=True, dress="#f2e6e0", arm=[(18, 40), (36, 4)], arm2=[(0, 40), (32, 0)])
    b += g(man(0, 0, 1, 1, coat="#41593a", trousers="#e8e4d8", hair="#3a2a1c", style="short", wide=.9, tilt=6), 910, 880, 1.7, -1)
    return b


# ---------------------------------------------------------------- 1.1.XV: the name-day dinner
def w01_04():
    b = rect(0, 0, W, 560, "#d8c8a0") + "".join(rect(x, 0, 16, 560, "#c9b488", 0, op(.5)) for x in range(10, W, 100))
    b += rect(0, 470, W, 90, "#00000020")
    b += chandelier(800, 90, 1.4)
    b += window(90, 100, 200, 300, sky=("#a8b8d8", "#f4e0b8"), rain=False, garden=True, curtain="#6a2a34")
    b += window(1310, 100, 200, 300, sky=("#a8b8d8", "#f4e0b8"), rain=False, garden=True, curtain="#6a2a34")
    b += parquet(560, "#8a6240", "#3a2012")
    # guests far side of the table (facing alternately), feet at 640 hidden
    y0 = 770
    rows = [
        (count_rostov, 300, 1, dict()), (countess_rostov, 490, 1, dict()),
        (pierre, 690, 1, dict()), (natasha, 880, -1, dict(dress="#f2e6e0")),
        (sonya, 1060, -1, dict()), (nikolai, 1250, -1, dict()),
    ]
    for fn, x, fl, kw in rows:
        b += fn(x, y0, 1.2, fl, **kw)
    # Marya Dmitrievna: a big woman in dark red, standing at the head with her reticule
    b += g(woman(0, 0, 1, 1, dress="#7a2a3a", hair="#5a4a4a", style="bun", wide=1.5, arm=[(24, 50), (50, 20)]), 1450, 700, 1.55, -1)
    # the table across the front
    b += rect(120, 580, 1360, 30, "#f4efe2", 6) + path("M120 600 L1480 600 L1500 900 L100 900 Z", "#efe9dc") + path("M120 600 L1480 600", "none", "#c8bfa8", 4)
    for i in range(6):
        x = 260 + i * 195
        b += plate(x, 636, ["#b8602c", "#9a4a3a", "#c89048"][i % 3], .9)
        b += g(rect(-6, -56, 12, 56, "#a8c0d0", 4) + rect(-10, -64, 20, 10, "#8aa0b0", 3), x + 78, 640, 1.0)
        b += g(path("M-14 -40 L14 -40 L10 0 L-10 0 Z", "#f4efe2", None, 0, op(.85)) + rect(-3, -50, 6, 12, "#e8d8b0"), x - 70, 644, 1.0)
    b += samovar(800, 668, .9) + candle(560, 668, 1.2) + candle(1040, 668, 1.2) + candle(300, 700, 1.0) + candle(1300, 700, 1.0)
    b += plate(700, 780, "#b8602c", 1.3) + plate(930, 800, "#c89048", 1.3) + plate(460, 800, "#9a4a3a", 1.2) + plate(1150, 790, "#b8602c", 1.2)
    return b


# ---------------------------------------------------------------- 1.1.XIX: Pierre's carriage at the dying count's house
def carriage(x, y, s=1.0, flip=1):
    b = ""
    for wx in (-96, 100):
        b += circ(wx, -50, 50, "#2a1a14") + circ(wx, -50, 40, "#8a6a3a") + circ(wx, -50, 8, "#2a1a14") + "".join(line(wx, -50, wx + 40 * math.cos(a * .785), -50 + 40 * math.sin(a * .785), "#2a1a14", 4) for a in range(8))
    b += path("M-150 -92 L150 -92 L160 -170 L-140 -170 Z", "#2a3a58") + path("M-110 -170 L-96 -270 L90 -270 L110 -170 Z", "#2a3a58") + path("M-84 -176 L-74 -256 L74 -256 L84 -176 Z", "#f0d890")
    b += rect(-150, -100, 310, 14, "#c79a4a", 4) + path("M-120 -270 Q0 -300 124 -270", "none", "#1a1420", 14)
    b += rect(-170, -168, 36, 70, "#2a3a58") + circ(-176, -190, 12, "#ffd27a")
    return g(b, x, y, s, flip)


def w01_05():
    b = vgrad(0, 0, W, 640, "#2a3058", "#a8607a", "#f0b078") + glow(1250, 520, 500, "#ffd090", .5)
    b += hill(560, "#4a4458", 4, 18) + rect(0, 600, W, 300, "#4a4048")
    # the big Moscow house
    b += g(rect(-300, -240, 600, 240, "#d8c8a8") + rect(-340, -262, 680, 26, "#b8a888") + path("M-340 -260 L-300 -320 L300 -320 L340 -260 Z", "#4f5a58")
           + "".join(rect(dx, -200 + r * 90, 36, 58, "#ffc873" if (dx // 80 + r) % 2 == 0 else "#5a5058") + rect(dx - 6, -208 + r * 90, 48, 8, "#b8a888") for r in (0, 1) for dx in range(-270, 260, 80))
           + "".join(rect(dx, -240, 20, 240, "#e8dcc0") for dx in (-60, -20, 20, 60)) + rect(-60, -240, 140, 14, "#e8dcc0") + path("M-70 -240 L0 -290 L70 -240 Z", "#e8dcc0") + rect(-40, -110, 80, 110, "#3a2a22") + rect(-90, -8, 180, 10, "#a89878") + rect(-110, 2, 220, 10, "#988868"), 800, 660, 1.35)
    b += glow(800, 540, 340, "#ffd27a", .45)
    b += vgrad(0, 700, W, 200, "#5a5058", "#2a2428") + path("M700 900 C720 800 780 740 800 700 L860 700 C900 760 1000 840 1180 900 Z", "#7a6c60", None, 0, op(.9))
    # the carriage with a pair of horses in the courtyard
    b += horse(470, 830, .72, 1, "#4a2c1c") + horse(560, 840, .72, 1, "#2a1a14")
    b += carriage(820, 870, 1.0, -1) if False else carriage(840, 880, 1.15, 1)
    b += g(man(0, 0, 1, 1, coat="#6a2a2a", hair="#2a1a14", style="short"), 340, 850, 1.1, 1)
    # footmen on the steps and lanterns
    b += g(man(0, 0, 1, 1, coat="#6a2a2a", hair="#2a1a14", style="short"), 1060, 700, .8, -1)
    b += g(man(0, 0, 1, 1, coat="#6a2a2a", hair="#2a1a14", style="short"), 1180, 690, .8, -1)
    b += lamp(1380, 800, .6, shade="#c8603c") + line(1380, 800, 1380, 620, "#2a1a14", 8)
    return b


# ---------------------------------------------------------------- 1.1.XXII: the lesson in the old prince's study
def w01_06():
    b = rect(0, 0, W, 640, "#b89a72") + "".join(rect(x, 0, 12, 640, "#a88a62", 0, op(.5)) for x in range(0, W, 84))
    b += rect(0, 570, W, 70, "#00000028") + parquet(640, "#7a5a3a", "#2a1a10")
    b += window(110, 110, 300, 380, sky=("#9ab4d0", "#e4e8d8"), rain=False, garden=True, curtain=None)
    # globe, bookcase, lathe
    b += rect(1200, 90, 330, 470, "#4a2e1c", 6) + "".join(rect(1214, 106 + r * 114, 302, 96, "#32200f") + "".join(rect(1220 + i * 22, 108 + r * 114 + (i * 5 % 10), 16, 92 - (i * 5 % 10), c) for i, c in enumerate(["#6a2a2a", "#2a4a5a", "#8a6a2a", "#3a4a2a", "#5a3a4a", "#8a7a4a"] * 2)) for r in range(4))
    b += rect(980, 470, 130, 20, "#5a3a22") + rect(1010, 490, 14, 150, "#3a2418") + rect(1070, 490, 14, 150, "#3a2418") + circ(1045, 440, 50, "#4a6a7a") + path("M995 440 Q1045 400 1095 440", "none", "#7a9a6a", 10) + rect(1040, 484, 10, 14, "#3a2418")
    # the lathe in the corner
    b += rect(560, 540, 280, 24, "#4a3220") + rect(590, 564, 16, 80, "#3a2418") + rect(800, 564, 16, 80, "#3a2418") + circ(640, 520, 40, "#6a4a2a") + rect(660, 508, 130, 24, "#7a5a3a")
    # desk with copybook and lamp
    b += rect(280, 596, 640, 28, "#6a4a2a", 4) + rect(300, 624, 24, 150, "#3a2418") + rect(870, 624, 24, 150, "#3a2418")
    b += rect(420, 586, 200, 16, "#f4efe2", 3) + line(440, 592, 600, 592, "#8a7a6a", 2) + path("M440 584 L600 584", "none", "#6a5a4a", 2)
    b += old_bolkonsky(380, 790, 1.7, 1, sit=True, seat="#5a2a2a", arm=[(34, 54), (74, 24)])
    b += marya(840, 800, 1.7, -1, arm=[(20, 70), (-10, 100)])
    b += glow(300, 340, 300, "#fff0c0", .3)
    return b


# ---------------------------------------------------------------- 1.1.XXV: Marya gives Andrei the icon
def w01_07():
    b = rect(0, 0, W, 640, "#4a3a3a") + "".join(rect(x, 0, 12, 640, "#3a2a2a", 0, op(.5)) for x in range(0, W, 84))
    b += rect(0, 570, W, 70, "#00000030") + parquet(640, "#4a2e1c", "#180e0a")
    b += window(1160, 110, 260, 360, sky=("#3a3a58", "#8a6a6a"), rain=False, garden=False, curtain="#4a2a34")
    # the icon corner with a small lamp
    b += rect(150, 70, 6, 120, "#6a5a3a") + g(rect(-60, -80, 120, 160, "#8a6a2a", 8) + rect(-50, -70, 100, 140, "#5a3a22", 5) + circ(0, -30, 22, "#d8b898") + circ(0, -30, 30, "none", f'stroke="{GOLD}" stroke-width="4"') + path("M-34 60 Q0 -4 34 60 Z", "#8a2a2a"), 153, 260, 1.4)
    b += glow(153, 400, 220, "#ffb050", .6) + g(path("M-14 0 L14 0 L8 18 L-8 18 Z", "#c79a4a") + path("M0 -22 C10 -8 6 -2 0 -2 C-6 -2 -10 -8 0 -22 Z", "#ffd04a"), 153, 420, 1.3)
    b += glow(800, 500, 520, "#ffb860", .35)
    b += rug(800, 800, 560, "#5a2a34")
    b += andrei(560, 800, 1.8, 1, arm=[(14, 70), (20, 60)], arm2=[(-8, 62), (4, 100)])
    b += marya(920, 800, 1.75, -1, arm=[(10, 50), (-34, 8)], arm2=[(-6, 56), (-30, 24)])
    b += icon_small(728, 480, 1.6)
    b += g(path("M-24 0 Q0 60 24 0", "none", GOLD, 4), 728, 454, 1.6)
    return b


ITEMS = [
    dict(name="w01_soiree", fn=w01_01, part="1.1.I", en=0,
         alt="Anna Pavlovna's lamplit drawing room in Petersburg: Prince Vasili on a sofa and the hostess in a chair beside a tea table with a samovar.",
         fig={"caption": "Anna Pavlovna's soiree, July 1805", "caption_ru": "Вечер у Анны Павловны"}, art_part=True),
    dict(name="w01_lise", fn=w01_02, part="1.1.VI", en=0,
         alt="Night in Prince Andrei's study: Pierre sits on the sofa, Andrei stands stern by the window, and his young wife weeps in an armchair.",
         fig={"caption": "Andrei, Pierre and the little princess", "caption_ru": "Андрей, Пьер и маленькая княгиня"}, art_part=False),
    dict(name="w01_doll", fn=w01_03, part="1.1.X", en=15,
         alt="In a Moscow conservatory full of palms and tubs, thirteen-year-old Natasha stands on a tub and kisses young officer Boris; her doll lies on the floor.",
         fig={"caption": "Natasha and Boris in the conservatory", "caption_ru": "Наташа и Борис в зимнем саду"}, art_part=False),
    dict(name="w01_dinner", fn=w01_04, part="1.1.XV", en=12,
         alt="The Rostovs' name-day dinner: guests sit along a laid table with candles and a samovar, Pierre awkward among them, a stout lady looming at the end.",
         fig={"caption": "The name-day dinner at the Rostovs'", "caption_ru": "Именинный обед у Ростовых"}, art_part=False),
    dict(name="w01_carriage", fn=w01_05, part="1.1.XIX", en=0,
         alt="At dusk a carriage with two horses drives into the courtyard of Count Bezukhov's great Moscow house, its windows lit.",
         fig={"caption": "Pierre arrives at his father's house", "caption_ru": "Пьер у дома отца"}, art_part=False),
    dict(name="w01_lesson", fn=w01_06, part="1.1.XXII", en=15,
         alt="In his study at Bald Hills the old Prince Bolkonsky sits at a desk and drills his timid daughter Marya over a geometry copybook.",
         fig={"caption": "The geometry lesson at Bald Hills", "caption_ru": "Урок геометрии в Лысых Горах"}, art_part=False),
    dict(name="w01_icon", fn=w01_07, part="1.1.XXV", en=28,
         alt="By the glow of the icon-lamp Princess Marya holds out a small icon to her brother Andrei on the eve of his leaving for the war.",
         fig={"caption": "Marya blesses Andrei with an icon", "caption_ru": "Мария с образком для Андрея"}, art_part=False),
]

if __name__ == "__main__":
    os.makedirs("art", exist_ok=True)
    for it in ITEMS:
        artlib._ids[0] = 0
        open(f"art/{it['name']}.svg", "w").write(svg(it['fn']()))
    meta = [dict(name=i["name"], part=i["part"], en=i["en"], alt=i["alt"], fig=i["fig"], art_part=i["art_part"]) for i in ITEMS]
    json.dump(meta, open("art_meta_w01.json", "w"), ensure_ascii=False, indent=1)

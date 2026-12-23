#!/usr/bin/env python3
"""Pictures 01-23: the minister's night, the court, Yanson, Tsiganok."""
from art_kit import *

PAL = {"night": ("#0a0c20", "#232c52"), "dusk": ("#1c1a30", "#4a3a58")}


# ---------------------------------------------------------------- I. the minister
def minister_report():
    b = wall("#3a4438", "#323a2f", "#2a1c18", 650) + window(110, 130, 320, 420, ("#b8c4d0", "#e8e8e0"), rain=False, curtain="#4a2a2a", garden=False)
    b += glow(270, 340, 560, "#fff0d0", .22) + frame(1180, 140, 200, 150, "#4a5248") + circ(820, 190, 70, "#d8d0b8") + circ(820, 190, 58, "#f2eee0") + line(820, 190, 820, 142, INK, 5) + line(820, 190, 850, 200, INK, 5)
    b += rect(540, 590, 720, 26, "#3a2418", 6) + rect(560, 616, 680, 150, "#2e1c12") + rect(900, 560, 90, 30, "#e8e2d0", 3) + lamp(1180, 590, .8, "#2a6a3a", halo=False)
    b += minister(1300, 905, 1.5, -1, chain=True, arm=[(-30, 60), (-52, 66)], arm2=[(-8, 70), (-12, 108)])
    b += official(420, 905, 1.55, 1, arm=[(34, 40), (78, 24)], arm2=[(-30, 40), (-70, 28)])
    return b


def _bedroom(dark=1.0):
    b = rect(0, 0, W, H, "#1a1a2c") + vgrad(0, 0, W, 640, "#161a30", "#262c4a") + vgrad(0, 640, W, 260, "#241e2a", "#0c0a12")
    b += window(1000, 120, 330, 430, ("#0a0c22", "#2a3860"), rain=False, curtain="#2a2038", garden=False, seed=11)
    b += path("M1000 550 L1330 550 L1700 900 L640 900 Z", "#c8d4f0", e=op(.08))
    lace = "".join(path(f"M{x} {y} q30 -22 60 0 q-30 22 -60 0", "none", "#c8d4f0", 3, op(.16)) for x in range(80, 900, 80) for y in range(60, 360, 60))
    b += lace + rect(120, 640, 700, 26, "#2c2030") + path("M150 520 C200 420 700 420 760 520 L760 650 L150 650 Z", "#2c2a40") + rect(120, 300, 30, 360, "#1c1420")
    return b


def minister_bedroom():
    b = _bedroom()
    b += path("M150 560 C220 470 700 470 780 560 L780 650 L150 650 Z", "#4a4a68") + ell(330, 470, 130, 56, "#d8d4e0") + path("M270 520 C270 440 330 420 400 430 C470 440 500 480 500 540 Z", "#e6e1d6") + g(head(0, 0, "#cfcfc8", "bald", ("#c0c0b8", 40)), 376, 376, 1.5, 1)
    b += path("M260 470 C250 560 520 560 600 520 L600 640 L190 640 Z", "#8a88a8", e=op(.7))
    return b


def gramophones():
    b = _bedroom()
    b += path("M150 560 C220 470 700 470 780 560 L780 650 L150 650 Z", "#4a4a68") + path("M270 520 C270 440 330 420 400 430 C470 440 500 480 500 540 Z", "#e6e1d6") + g(head(0, 0, "#cfcfc8", "bald", ("#c0c0b8", 40)), 376, 376, 1.5, 1) + path("M340 400 L318 340 M420 390 L440 330", "none", "#e6e1d6", 18)
    for i in range(7):
        x, y = 880 + i * 105, 700 - (i % 3) * 60
        b += g(path("M0 0 L20 0 L100 -90 L-60 -90 Z", "#0a0810") + rect(-4, 0, 12, 90, "#0a0810") + ell(20, -92, 82, 14, "#14101a"), x, y, 1.1 - .06 * (i % 3))
    b += rect(1340, 0, 120, 700, "#030308", 0, op(.9)) + rect(1380, 0, 40, 700, "#000", 0, op(.5)) + glow(1400, 120, 220, "#f4e8c0", .12)
    return b


def minister_armchair():
    b = wall("#4c4660", "#3e3852", "#2a2030", 660) + hang_lamp(800, 120, 1.0, .5, 700) + wall_lamp(260, 330, 1.0, .55) + wall_lamp(1340, 330, 1.0, .55)
    b += path("M300 80 L1300 80 L1240 130 L360 130 Z", "#d8d0c0", e=op(.14)) + ell(800, 100, 520, 36, "none", 'stroke="#d8d0c0" stroke-width="5" opacity=".22"')
    b += g(rect(-120, -140, 240, 130, "#6a2a34", 24) + rect(-130, -300, 60, 220, "#5a2028", 26) + rect(-136, -170, 40, 170, "#5a2028", 18) + rect(100, -170, 40, 170, "#5a2028", 18), 860, 880, 1.7)
    b += minister(830, 880, 1.55, 1, sit=True, arm=[(30, 70), (70, 52)], arm2=[(10, 80), (40, 40)], tilt=-6)
    b += path("M560 880 C520 840 450 860 430 900 Z", "#2a1c34") + "".join(ell(1150 + k * 40, 890 - (k % 2) * 8, 40, 12, "#7a2230") for k in range(1))
    return b


def minister_window():
    b = rect(0, 0, W, H, "#10142c") + vgrad(0, 0, W, 560, "#0a0c20", "#2a3258") + star_field(21, 40, 380)
    b += "".join(rect(x, y, w, h, "#14162c") + "".join(rect(x + 14 + (i % 3) * (w // 3), y + 14 + (i // 3) * 40, 18, 22, "#ffd890" if (i + x) % 4 == 0 else "#242a44") for i in range(9)) for x, y, w, h in ((80, 330, 200, 330), (380, 270, 240, 400), (700, 350, 180, 310), (1000, 300, 260, 360), (1330, 380, 200, 280)))
    b += "".join(glow(x, 640, 150, "#ffe0a0", .45) + rect(x - 3, 640, 6, 120, "#14121a") for x in (300, 760, 1180))
    b += rect(0, 0, 420, H, "#241830") + rect(1180, 0, 420, H, "#241830") + rect(0, 0, W, 90, "#1c1224") + rect(0, 780, W, 120, "#14101c")
    b += minister(800, 900, 1.55, 1, arm=[(10, 70), (30, 40)], arm2=[(-10, 70), (-6, 110)])
    return b


def palace_shadows():
    b = vgrad(0, 0, W, 700, "#1c1824", "#3a3044") + vgrad(0, 700, W, 200, "#2a2030", "#0e0a14")
    for x in (260, 800, 1340):
        b += g(circ(0, 0, 8, "#ffe9b0") + "".join(line(0, 0, 40 * math.cos(a), 40 * math.sin(a) + 20, "#c8a850", 3) for a in (0, .8, 1.6, 2.4, 3.14)) + glow(0, 20, 300, LAMPCOL, .3), x, 180, 1.4)
    r = R(31)
    for k in range(9):
        x = r.uniform(60, 1540)
        b += path(f"M{x:.0f} 650 L{x + r.uniform(-300, 300):.0f} 0 L{x + r.uniform(-300, 300) + 60:.0f} 0 Z", "#05040a", e=op(.35))
    for x, fl in ((300, 1), (640, -1), (1000, 1), (1300, -1)):
        b += shadow_fig(x, 880, 1.2, fl, "#0a0810", .95) + path(f"M{x} 880 L{x + fl * 340} 760 L{x + fl * 480} 660 L{x + fl * 120} 840 Z", "#05040a", e=op(.55))
    b += "".join(rect(x, 140, 70, 400, "#2a2236", 0, op(.5)) for x in (110, 500, 900, 1240, 1480))
    return b


# ---------------------------------------------------------------- II. the court
def _hall(day=True, seed=40):
    sky = ("#a8c0d8", "#eef0ee") if day else ("#06081a", "#161c3c")
    b = rect(0, 0, W, 700, "#4a4640") + "".join(rect(x, 0, 40, 700, "#3a3630", 0, op(.5)) for x in range(60, W, 220)) + vgrad(0, 700, W, 200, "#3a2a22", "#100a08")
    b += vgrad(0, 0, W, 90, "#2a2620", "#4a4640") + rect(260, 60, 220, 330, "#2a2824", 4) + vgrad(280, 80, 180, 290, *sky)
    b += "".join(rect(280, 80 + k * 72, 180, 5, "#2a2824") for k in range(5)) + rect(366, 80, 6, 290, "#2a2824")
    if day:
        b += lines_of_light(370, 370, 640, 880, "#fff4d0", .16, 70) + glow(370, 220, 360, "#fff0c8", .3)
    else:
        b += hang_lamp(800, 40, 1.2, .5, 600) + hang_lamp(1250, 40, 1.0, .4, 500)
    b += "".join(line(x, 640, x, 880, "#00000030", 4) for x in range(0, W, 120))
    r = R(seed)
    b += "".join(circ(r.uniform(300, 440), r.uniform(80, 360), r.uniform(1, 2.2), "#fff8e0", op(.5)) for _ in range(26)) if day else ""
    return b


def _judges(x=960, y=560, n=3, dark=False):
    b = ""
    for k in range(n):
        xx = x - 190 + k * 190
        b += man(xx, y + 64, .95, -1, coat="#2e3a50", hair="#3a2a20" if k != 1 else "#d8d4c8", style="short", moust="#3a2a20", wide=1.05, arm=[(-14, 56), (-34, 70)], arm2=[(-6, 62), (-20, 74)])
    b += rect(x - 330, y, 660, 38, "#2a3a30", 4) + rect(x - 310, y + 38, 620, 130, "#1c2a22") + rect(x - 36, y - 6, 70, 14, "#c8a850", 3)
    return b


def courtroom_window():
    b = _hall(True) + _judges(1000, 520) + bar_rail()
    b += sergei(560, 900, 1.5, 1, sit=True, seat="#5a4630", tilt=-6, arm=[(26, 50), (44, 30)], arm2=[(0, 60), (8, 80)])
    b += musya(800, 900, 1.45, 1, sit=True, seat="#5a4630", arm=[(10, 70), (46, 80)], arm2=[(0, 70), (20, 80)])
    b += soldier(1320, 900, 1.5, -1) + soldier(180, 900, 1.5, 1)
    return b


def bar_rail():
    return rect(100, 760, 1400, 16, "#4a3624", 4) + "".join(rect(x, 776, 12, 124, "#3a2a1c") for x in range(120, 1500, 140))


def five_on_bench():
    b = _hall(True) + rect(0, 560, W, 30, "#3a2a1c") + rect(0, 590, W, 12, "#00000050")
    xs = [250, 520, 790, 1060, 1330]
    figs = [sergei, musya, werner, vasily, tanya]
    for x, f in zip(xs, figs):
        b += f(x, 880, 1.5, 1, sit=True, seat="#5a4630", arm=[(8, 70), (30, 90)], arm2=[(0, 70), (10, 96)])
    b += soldier(80, 900, 1.5, 1) + soldier(1520, 900, 1.5, -1)
    return b


def kashirin_tanya():
    b = _hall(True) + rect(0, 620, W, 20, "#3a2a1c")
    b += tanya(380, 960, 1.9, 1, sit=True, seat="#5a4630", tilt=-4, arm=[(30, 60), (70, 40)], arm2=[(10, 70), (20, 90)])
    b += vasily(820, 960, 1.9, 1, sit=True, seat="#5a4630", tilt=4, arm=[(22, 70), (36, 100)], arm2=[(4, 70), (10, 110)])
    b += werner(1220, 960, 1.9, 1, sit=True, seat="#5a4630", arm=[(30, 80), (-130, 150)], arm2=[(4, 70), (10, 100)])
    b += "".join(ell(760 + k * 22, 540 + k * 8, 4, 8, "#bcd0e0", op(.7)) for k in range(4))
    return b


def courtroom_dusk():
    b = _hall(False) + _judges(1000, 520) + bar_rail()
    for x, f in ((380, sergei), (610, musya), (840, werner), (1070, vasily), (1300, tanya)):
        b += f(x, 900, 1.45, 1, arm=[(10, 70), (20, 100)], arm2=[(0, 70), (6, 104)])
    b += g(path("M0 0 L60 -30 L120 10 M30 -12 L60 -60 L90 -10", "none", "#c8c8d0", 2, op(.5)), 1300, 150, 1)
    return b


# ---------------------------------------------------------------- III. Yanson
def janson_sleigh():
    b = vgrad(0, 0, W, 520, "#8e9aaa", "#d8dce0") + snow_ground(520, ("#f0f4f8", "#c8d2e0"), 5) + hill(520, "#e8eef4", 7, 12)
    b += "".join(line(x, 360, x, 560, "#3a2e28", 7) + line(x - 40, 380, x + 40, 380, "#3a2e28", 5) for x in (240, 760, 1280))
    b += path("M-100 400 Q400 360 900 400 T1800 380", "none", "#4a3e38", 2) + "".join(path(f"M{x} 420 Q{x+60} 440 {x+120} 420", "none", "#4a3e38", 2) for x in (60, 440, 820))
    b += rect(1320, 440, 160, 70, "#8a5a3a") + path("M1300 440 L1400 380 L1500 440 Z", "#5a3a2a") + g(rect(0, 0, 3, 130, "#c8c8c8") + path("M3 0 C20 -40 -10 -70 20 -120 C0 -80 20 -50 3 0 Z", "#b8b8c0", e=op(.5)), 1420, 380)
    b += sleigh(640, 800, 1.5) + horse(300, 820, 1.2, 1, "#6a4a30") + yanson(760, 790, 1.2, 1, sit=False, arm=[(20, 60), (50, 80)])
    return b


def janson_gallop():
    b = vgrad(0, 0, W, 500, "#2a2e4a", "#7a7488") + snow_ground(500, ("#b8c0d4", "#6a7088"), 8)
    b += "".join(line(x, 280, x, 640, "#1a1620", 8) for x in (180, 620, 1060, 1500))
    b += "".join(line(rx, 640 + k * 6, rx + 120, 560 + k * 10, "#e8eef8", 3, op(.35)) for k, rx in enumerate(range(0, 1600, 70)))
    b += horse(1180, 800, 1.5, 1, "#4a3020") + sleigh(520, 810, 1.7, 1) + yanson(480, 760, 1.5, 1, sit=False, tilt=14, arm=[(20, 60), (80, 90)])
    b += "".join(ell(280 - k * 70, 790 - (k % 3) * 18, 50 + k * 6, 22, "#e8eef8", op(.35 - k * .04)) for k in range(5))
    return b


def farm_night():
    b = rect(0, 0, W, H, "#10142c") + vgrad(0, 0, W, 560, "#080a1c", "#20284a") + star_field(9, 90, 480) + circ(1300, 140, 44, "#f0e8d0") + glow(1300, 140, 260, "#f0e8d0", .2)
    b += snow_ground(560, ("#5a6684", "#2a3250"), 11) + tree(220, 620, 300, "#1c1620", ("#1c2c2c", "#14222a"), 3)
    b += house(760, 700, 1.9, "#7a6a58", "#2c2a38", lit=False)
    b += rect(660, 430, 56, 84, "#ffd890") + glow(688, 470, 240, LAMPCOL, .5) + rect(686, 430, 5, 84, "#3a2a1c")
    b += rect(1140, 560, 260, 130, "#2a2018") + path("M1120 560 L1270 490 L1420 560 Z", "#1a1410") + g(circ(0, 0, 5, "#ffd890") + glow(0, 0, 70, "#ffd890", .6), 1180, 690)
    b += "".join(ell(x, 800, 30, 7, "#6a7090", op(.4)) for x in (300, 900, 1200))
    return b


def janson_court():
    b = _hall(True) + _judges(1000, 520, 3) + rect(0, 700, W, 20, "#3a2a1c")
    b += yanson(520, 900, 1.9, 1, arm=[(30, 40), (110, 40)], arm2=[(0, 60), (-6, 100)]) + soldier(240, 900, 1.5, 1) + soldier(1440, 900, 1.5, -1)
    return b


def _cell(day=True, lamp=False, win_x=1060, spring=False):
    sky = ("#7a8494", "#b8c0cc") if day else ("#0c1230", "#2a3866")
    b = stone() + bars_window(win_x, 100, 240, 260, sky, moon=None if day else (.7, .3, 22), spring=spring)
    b += door(120, 250, 190, 390, light=False) + cot(1000, 640, 1.5) + stool(560, 700, 1.0)
    if lamp:
        b += wall_lamp(700, 220, 1.0, .5)
    return b


def janson_cell():
    b = _cell(True)
    b += yanson(760, 760, 1.8, 1, cap=False, scarf=True, sit=True, seat="#3a2e24", arm=[(20, 70), (60, 60)])
    b += g(ell(0, 0, 40, 10, "#5a5a62") + path("M-34 0 C-30 -20 30 -20 34 0 Z", "#7a7a84"), 560, 702, 1.0)
    return b


def warder_laughs():
    b = _cell(True)
    b += warder(1200, 880, 1.6, -1, arm=[(-30, 40), (-50, 20)], arm2=[(-10, 80), (-20, 110)])
    b += yanson(640, 880, 1.9, 1, cap=False, tilt=-8, arm=[(20, 70), (40, 100)], arm2=[(0, 70), (6, 100)])
    b += g(path("M0 0 L36 -4 M0 12 L30 24 M-6 -10 L20 -34", "none", "#e8e0c8", 5), 1000, 260, 1.4)
    return b


def janson_night():
    b = _cell(False)
    b += dim(.32) + glow(1180, 230, 380, "#c8d4f0", .22)
    b += yanson(820, 870, 1.9, 1, cap=False, sit=True, seat="#2a2018", arm=[(20, 70), (50, 100)], arm2=[(0, 70), (6, 100)])
    b += shadow_fig(1420, 880, 2.4, -1, "#020206", .95) + path("M1300 640 L1600 640 L1600 900 L1420 900 Z", "#000", e=op(.3))
    b += g(ell(0, 0, 9, 7, "#f4f0e0") + ell(30, 0, 9, 7, "#f4f0e0"), 780, 578, 1.0)
    return b


def janson_soup():
    b = _cell(True)
    b += yanson(700, 870, 2.0, 1, cap=False, tilt=-6, arm=[(30, 70), (70, 56)], arm2=[(0, 70), (6, 100)])
    b += g(ell(0, 0, 70, 20, "#5a5a62") + ell(0, -8, 56, 12, "#a8b078") + "".join(path(f"M{x} -10 c8 -24 -8 -40 6 -64", "none", "#e8e4dc", 4, op(.5)) for x in (-24, 4, 30)), 1080, 700, 1.4)
    b += warder(1380, 880, 1.7, -1)
    return b


# ---------------------------------------------------------------- IV. Tsiganok
def tsiganok_court():
    b = _hall(True) + _judges(1000, 520, 3) + rect(0, 700, W, 20, "#3a2a1c")
    b += tsiganok(520, 900, 2.0, 1, tilt=-4, arm=[(30, 50), (70, 20)], arm2=[(0, 60), (10, 90)]) + soldier(260, 900, 1.5, 1) + soldier(1430, 900, 1.5, -1)
    return b


def tsiganok_whistle():
    b = _hall(True) + _judges(1000, 520, 3)
    b += tsiganok(560, 920, 2.4, 1, tilt=6, arm=[(30, 40), (50, -20)], arm2=[(18, 40), (40, -10)])
    for k in range(4):
        b += ell(900 + k * 90, 520 - k * 5, 40 + k * 22, 120 + k * 36, "none", 'stroke="#fff4d0" stroke-width="4" opacity="%.2f"' % (.5 - k * .1))
    return b


def tsiganok_cell():
    b = _cell(True, lamp=False) + door(120, 250, 190, 390, light=True)
    b += tsiganok(700, 880, 1.9, 1, tilt=8, arm=[(36, 40), (84, 6)], arm2=[(10, 70), (20, 100)])
    b += "".join(ell(1060 + k * 40, 840 - k * 10, 5, 8, "#e8f0f8", op(.6)) for k in range(3))
    return b


def tsiganok_market():
    b = vgrad(0, 0, W, 520, "#b0d0e8", "#f8f0d0") + circ(1240, 150, 80, "#fff4c0") + glow(1240, 150, 460, "#fff0b0", .4) + vgrad(0, 520, W, 380, "#cdb890", "#8a7050")
    b += "".join(rect(x, 330, 170, 190, c, 4) + path(f"M{x-10} 330 L{x+85} 270 L{x+180} 330 Z", "#8a3a2a") for x, c in ((60, "#e0d4b0"), (330, "#d8c8a0"), (1130, "#e4d8b8"), (1380, "#d4c498")))
    r = R(51)
    for k in range(34):
        x = r.uniform(60, 1540)
        b += g(ell(0, -118, 20, 24, "#2a2430") + path("M-26 0 C-26 -80 -20 -100 0 -100 C20 -100 26 -80 26 0 Z", "#" + r.choice(["3a3040", "4a3a30", "2a3440", "5a3a3a"])), x, 700 + r.uniform(-40, 160), 1.0 + r.uniform(0, .5))
    b += tsiganok(800, 900, 2.0, 1, coat="#b8302c", trousers="#24202c", beard=None, arm=[(20, 50), (60, 24)], arm2=[(0, 70), (8, 100)]) + g(line(0, 0, 0, -70, "#4a3a28", 8) + path("M-4 -70 L22 -86 L22 -58 Z", "#a8a8b4"), 900, 770, 1.4)
    b += "".join(g(horse(0, 0, 1, 1, "#7a5a40"), x, 560, .45) for x in (260, 1300))
    return b


def tsiganok_howl():
    b = _cell(False, lamp=True)
    b += dim(.28)
    # on all fours: a dark crouching shape against the lamp, head thrown back
    sil = "#0c0a10"
    body = path("M-130 -80 C-70 -150 100 -150 150 -90 L150 -30 L-130 -30 Z", sil) + limb("M-100 -60 L-112 0", sil, 28) + limb("M130 -60 L142 0", sil, 28) + limb("M-60 -70 L-60 0", sil, 24) + limb("M90 -70 L102 0", sil, 24)
    body += path("M130 -100 C170 -140 196 -190 200 -250", "none", sil, 50) + ell(206, -262, 36, 40, sil) + path("M188 -240 C200 -214 232 -214 240 -240 Z", "#e8a898") + path("M200 -300 L214 -340 L228 -300 Z", sil)
    b += glow(780, 600, 520, LAMPCOL, .35) + g(body, 760, 880, 1.8) + g(path("M-150 40 C-60 -180 90 -240 240 -330 L280 -300 C200 -200 150 -60 220 40 Z", "#020206", e=op(.5)), 1300, 640, 1.5)
    return b


# ---------------------------------------------------------------- the picture table
A = {"01_minister_report": minister_report, "02_minister_bedroom": minister_bedroom, "03_gramophones": gramophones, "04_minister_armchair": minister_armchair,
     "05_minister_window": minister_window, "06_palace_shadows": palace_shadows, "07_courtroom_window": courtroom_window, "08_five_on_bench": five_on_bench,
     "09_kashirin_tanya": kashirin_tanya, "10_courtroom_dusk": courtroom_dusk, "11_janson_sleigh": janson_sleigh, "12_janson_gallop": janson_gallop,
     "13_farm_night": farm_night, "14_janson_court": janson_court, "15_janson_cell": janson_cell, "16_warder_laughs": warder_laughs, "17_janson_night": janson_night,
     "18_janson_soup": janson_soup, "19_tsiganok_court": tsiganok_court, "20_tsiganok_whistle": tsiganok_whistle, "21_tsiganok_cell": tsiganok_cell,
     "22_tsiganok_market": tsiganok_market, "23_tsiganok_howl": tsiganok_howl}

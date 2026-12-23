#!/usr/bin/env python3
"""Pictures of chapters VII-X and the two covers."""
from art2 import *

NIGHT = ("#0c1228", "#2a3454")


def night_ground(seed, y=540, hills=500):
    return vgrad(0, 0, W, y, *NIGHT) + snow_hills(hills, seed, "#3a4668", 12) + snow_ground(y, seed + 1, ("#5a6888", "#3a4668"), 8, "#2a3858")


def mugwort(x, base, h, seed=1, lean=.35, col="#2a2620"):
    r = R(seed)
    b = ""
    for k in range(5):
        l = lean + r.uniform(-.2, .2)
        x2, y2 = x + h * l * r.uniform(.8, 1.2), base - h * r.uniform(.8, 1.1)
        b += path(f"M{x + k * 6 - 12} {base} Q{x + h * l * .3:.0f} {base - h * .5:.0f} {x2:.0f} {y2:.0f}", "none", col, 7 - k * .6)
        for t in (.45, .6, .75, .9):
            bx, by = x + (x2 - x) * t, base + (y2 - base) * t
            b += line(bx, by, bx + r.uniform(30, 70), by - r.uniform(10, 40), col, 3) + ell(bx + r.uniform(34, 70), by - r.uniform(12, 40), 9, 5, "#7a6a50")
    return b


def nikita_calm():
    b = night_ground(83) + "".join(ell(300 + k * 300, 130 + (k % 2) * 80, 260, 40, "#26304c", op(.8)) for k in range(6))
    b += glow(1250, 170, 700, "#f4d890", .55) + "".join(path(f"M1250 170 L{1250 + 900 * math.cos(a):.0f} {170 + 900 * math.sin(a):.0f} L{1250 + 900 * math.cos(a + .05):.0f} {170 + 900 * math.sin(a + .05):.0f} Z", "#f4d890", e=op(.07)) for a in (1.7, 1.9, 2.1, 2.3, 2.5, 2.7))
    b += sleigh(700, 870, 1.7, 1, True, back=True, snow=.2)
    b += ell(560, 800, 200, 70, "#f0f4fa", op(.9)) + nikita(520, 880, 1.05, 1, sit=True, hat=("cap", "#4a3c30", "#2a1c14"), arm=[(30, 60), (46, 40)], arm2=[(30, 50), (40, 36)]) + path("M410 650 Q520 590 640 650 L680 840 L400 840 Z", "#8a7a5c", e=op(.8))
    b += blizzard(84, 40, .4, .0, "#dfe6f6")
    return b


def nikita_lies():
    b = night_ground(85) + glow(800, 300, 600, "#cfd8f0", .1)
    b += sleigh(740, 850, 1.9, 1, True, back=True, snow=.7) + path("M500 700 Q700 600 960 700 L980 780 L480 780 Z", "#f4f8fc") + circ(560, 690, 30, "#d8dde8")
    b += "".join(ell(1380 + k * 70, 780 + k * 3, 14, 7, "#26304c") + ell(1380 + k * 70 + 30, 794 + k * 3, 14, 7, "#26304c") for k in range(-5, 3)) + harness_horse(1380, 840, .72, 1, blanket=False, bow=False, frost=True) if False else ""
    b += "".join(ell(1260 + k * 62, 800 - k * 8, 13, 6, "#1a2238") + ell(1290 + k * 62, 816 - k * 8, 13, 6, "#1a2238") for k in range(0, 5))
    b += harness_horse(1530, 850, .6, -1, blanket=True, bow=False, frost=True) if False else ""
    b += blizzard(86, 70, .55, .12, "#dfe6f6")
    return b


def mugwort_field():
    b = vgrad(0, 0, W, 520, "#7a86a0", "#b0b8c8") + snow_hills(480, 87, "#b8c2d0", 16) + snow_ground(520, 88, (SNOW2, SNOW3))
    b += harness_horse(680, 740, .8, 1, bow=False, frost=True) + vasily(700, 520, .7, 1, sit=True, arm=[(30, 20), (70, 30)]) if False else ""
    b += g(harness_horse(0, 0, 1, 1, bow=False, frost=True, blanket=False), 640, 790, .72) + vasily(650, 650, .6, 1, sit=True, arm=[(40, 20), (70, 30)], arm2=[(10, 40), (30, 70)])
    b += mugwort(1150, 900, 520, 3, .35) + mugwort(1350, 920, 440, 4, .4) + mugwort(150, 920, 480, 5, -.3) + mugwort(980, 700, 200, 6, .3)
    b += blizzard(89, 100, .65, .22) + streaks(90, 20, .5, 1.0, "#ffffff", 300, 900)
    return b


def neigh_in_snow():
    b = vgrad(0, 0, W, 540, "#7a86a0", "#b0b8c8") + snow_hills(500, 91, "#b8c2d0", 16) + snow_ground(540, 92, (SNOW2, SNOW3))
    b += harness_horse(480, 1020, 2.5, 1, bow=False, frost=True, blanket=False)
    b += path("M1010 350 q-30 8 -34 40 q30 6 52 -12 Z", "#1a0c08") + path("M950 382 l60 22 l-12 30 l-52 -24 Z", "#f4e8d0", e=op(.0))
    b += g(vasily(0, 0, 1, 1, sit=True, arm=[(40, 0), (90, -30)], arm2=[(30, -20), (80, -10)], tilt=18), 700, 760, 1.5)
    for k in range(4):
        b += path(f"M{1150 + k * 60} {380 - k * 40} q50 {40 + k * 20} 0 {110 + k * 24}", "none", "#e6ecf8", 6, op(f"{.7 - k * .14:.2f}"))
    b += blizzard(93, 60, .5, .12)
    return b


def prayer_nicholas():
    b = vgrad(0, 0, W, 520, "#9aa4b8", "#cdd4de") + snow_hills(480, 94, "#c8d0da", 16) + snow_ground(520, 95, (SNOW2, SNOW3))
    b += glow(1230, 250, 420, "#ffd890", .38) + rect(1130, 90, 210, 290, "#5a3a22", 6) + rect(1144, 104, 182, 262, "#c8963a", 4) + path("M1150 360 L1150 230 Q1235 150 1320 230 L1320 360 Z", "#e0b050") + circ(1235, 190, 46, "#2a1c14") + circ(1235, 190, 58, "none", 'stroke="#f4d070" stroke-width="5"')
    b += "".join(rect(1140 + k * 64, 392, 10, 48, "#f4efe0", 2) + path(f"M{1145 + k * 64} 392 q-8 -18 0 -30 q10 12 0 30 Z", "#ffd04a") for k in range(4))
    b += vasily(540, 860, 1.4, 1, arm=[(40, -30), (80, -90)], arm2=[(10, 70), (30, 110)]) + ell(520, 850, 200, 50, "#ffffff", op(.5))
    b += g(harness_horse(0, 0, 1, 1, bow=False, frost=True), 1120, 700, .35) + g(sleigh(0, 0, 1, 1, True), 940, 700, .35)
    b += blizzard(96, 90, .55, .2)
    return b


def vasily_returns():
    b = vgrad(0, 0, W, 540, "#16224a", "#4a5a88") + moon(1300, 170, 56) + snow_hills(520, 97, "#6a78a0", 14) + snow_ground(560, 98, ("#9aa6c6", "#6a78a0"), 8, "#5a6890")
    b += sleigh(800, 850, 1.7, 1, True, back=True, snow=.5) + path("M600 720 Q760 650 900 720 L940 800 L580 800 Z", "#f2f6fc") + circ(640, 718, 26, "#d8dde8")
    b += vasily(480, 880, 1.15, 1, arm=[(70, 20), (110, 10)], arm2=[(60, 30), (100, 40)], tilt=14) + harness_horse(1300, 850, .95, -1, blanket=False, bow=False, frost=True)
    b += blizzard(99, 60, .5, .08, "#e6ecf8")
    return b


def lying_on_nikita():
    b = vgrad(0, 0, W, 540, "#16224a", "#4a5a88") + moon(1330, 150, 52) + snow_hills(520, 100, "#6a78a0", 14) + snow_ground(560, 101, ("#9aa6c6", "#6a78a0"), 8, "#5a6890")
    b += glow(760, 720, 560, "#ffd890", .38) + sleigh(760, 860, 2.0, 1, True, back=True, snow=0)
    b += path("M440 760 Q520 660 760 650 Q960 640 1060 730 L1080 800 L420 800 Z", "#5a4232") + path("M440 760 Q520 660 760 650 Q960 640 1060 730", "none", "#8a6a50", 8)
    b += ell(480, 736, 42, 34, "#e4b89a") + path("M446 724 Q470 690 520 720 L500 740 Z", "#3a2a22") + circ(1070, 770, 30, "#d8c0a0") + path("M1050 750 Q1090 740 1100 780 L1050 790 Z", "#8a7a68")
    b += harness_horse(1400, 860, .72, -1, blanket=False, bow=False, frost=True) + blizzard(102, 60, .5, .08, "#e6ecf8")
    return b


def dream_candle_box():
    b = rect(0, 0, W, 560, "#d8cdb8") + rect(0, 0, W, 560, "#ffffff", 0, op(.22)) + "".join(rect(x, 0, 6, 560, "#b8a888", 0, op(.35)) for x in range(30, W, 120))
    b += rect(0, 560, W, 340, "#a8a090") + "".join(rect(x, 560, 4, 340, "#7a7468", 0, op(.5)) for x in range(0, W, 160)) + "".join(rect(0, y, W, 4, "#7a7468", 0, op(.5)) for y in (640, 740, 850))
    b += icon_corner(1250, 230, 1.5) + window(180, 120, 260, 300, ("#e8eef6", "#f6f8fc"), False, 3, "#c8a8a0", False)
    b += "".join(g(rect(0, 0, 16, 120, "#f4efe0", 4) + rect(2, -8, 12, 12, "#c8963a", 3), 560 + k * 48, 120, 1.0) for k in range(10))
    b += rect(420, 560, 700, 120, "#7a5230", 6) + rect(420, 540, 700, 30, "#5a3a22", 4) + rect(440, 580, 660, 70, "#3a2616", 4) + "".join(rect(460 + k * 38, 590, 12, 54, "#f4efe0", 2) for k in range(16)) + rect(420, 520, 700, 24, "#c8963a", 4, op(.0))
    b += vasily(640, 880, 1.05, 1, hat=None, arm=[(30, 80), (30, 110)], arm2=[(14, 90), (18, 112)], coat="#4a3a2c") + rect(420, 560, 700, 120, "#7a5230", 6)
    b += ell(610, 876, 34, 14, "#1a1a22") + ell(690, 876, 34, 14, "#1a1a22") + rect(420, 520, 700, 24, "#5a3a22", 4)
    b += woman(1380, 880, 1.0, -1, dress="#6a5a8a", hair="#7a5a38", style="scarf", arm=[(30, 20), (80, 10)]) + rect(0, 0, W, 900, "#fff6e0", 0, op(.14))
    return b


def free_snow():
    b = vgrad(0, 0, W, 540, "#16224a", "#6a78a8") + snow_hills(520, 103, "#6a78a0", 14) + snow_ground(560, 104, ("#9aa6c6", "#6a78a0"), 8, "#5a6890")
    b += glow(800, 250, 760, "#ffe8a8", .5) + "".join(path(f"M800 250 L{800 + 1200 * math.cos(a):.0f} {250 + 1200 * math.sin(a):.0f} L{800 + 1200 * math.cos(a + .06):.0f} {250 + 1200 * math.sin(a + .06):.0f} Z", "#fff0c0", e=op(.1)) for a in (.9, 1.15, 1.4, 1.65, 1.9, 2.15, 2.4))
    b += ell(800, 200, 90, 160, "#fff8e0", op(.7)) if False else ""
    b += sleigh(800, 880, 1.8, 1, True, back=True, snow=1.0) + harness_horse(1330, 870, .8, -1, blanket=True, bow=False, frost=True)
    b += blizzard(105, 70, .5, .06, "#f4f0e0")
    return b


def cart_dream():
    b = vgrad(0, 0, W, 560, "#d8d4b8", "#f0e8c8") + hill(520, "#b8c090", 106, 20) + vgrad(0, 560, W, 340, "#5a8a9a", "#2a5a6a")
    b += "".join(path(f"M{x} {600 + k * 40} q40 -12 80 0 t80 0", "none", "#e8f4f8", 3, op(.6)) for k in range(5) for x in range(-40, W, 160))
    b += rect(90, 500, 340, 40, "#8a6a40", 4) + "".join(rect(100 + k * 70, 480, 12, 70, "#6a4a2a") for k in range(5)) + rect(60, 470, 400, 20, "#a8844a", 4)
    b += g(rect(0, 0, 330, 120, "#8a6a40", 6) + "".join(rect(14 + k * 80, -50, 70, 56, "#efe8d8", 8) + line(24 + k * 80, -30, 60 + k * 80, -30, "#c8c0a8", 3) for k in range(4)), 780, 700, 1.0)
    b += g("".join(circ(40 + k * 100, 130, 54, "#5a4a30") + circ(40 + k * 100, 130, 22, "#a8844a") for k in (0, 2)), 780, 700, 1.0)
    b += nikita(760, 920, 1.0, 1, arm=[(30, -30), (46, -90)], arm2=[(40, -20), (60, -80)], tilt=-10) if False else ""
    b += g(nikita(0, 0, 1, 1, arm=[(30, -50), (46, -100)], arm2=[(40, -40), (60, -90)], hat=None), 1180, 910, 1.2) + ell(1180, 880, 160, 30, "#e8f4f8", op(.5))
    return b


def dug_out():
    b = vgrad(0, 0, W, 560, "#7fa2c8", "#d4e0ee") + snow_hills(500, 107, "#e0e8f2", 14) + snow_ground(560, 108, ("#f4f8fc", "#d8e2ee"), 7, "#bccade")
    b += ell(780, 760, 560, 80, "#ffffff") + sleigh(760, 800, 1.6, 1, True, back=True, snow=.6) + line(980, 690, 1180, 640, "#4a3424", 10) + path("M1170 640 Q1230 620 1290 654 Q1240 690 1186 676 Z", "#d03a30")
    b += harness_horse(1370, 860, .85, -1, blanket=False, bow=False, frost=True) + "".join(line(1250 - k * 10, 620 + k * 4, 1250 - k * 10 - 2, 650 + k * 4, "#e8f4fc", 4) for k in range(5))
    b += peasant(360, 880, 1.05, 1, arm=[(40, 40), (70, 90)], arm2=[(30, 60), (60, 110)]) + line(420, 780, 500, 880, "#6a5030", 8) + peasant(560, 900, 1.0, 1, hat=("fur", "#4a3a2c", "#8a7a68"), arm=[(40, 60), (74, 100)]) + line(630, 800, 720, 890, "#6a5030", 8)
    b += g(vasily(0, 0, 1, 1, arm=[(60, 30), (100, 10)], arm2=[(50, 40), (100, 60)]), 1010, 905, .95) if False else ""
    b += g(vasily(0, 0, 1, 1, arm=[(70, 20), (110, 0)], arm2=[(70, 40), (110, 50)], tilt=-70), 1180, 950, .8) if False else ""
    b += path("M980 860 Q1040 820 1120 850 L1180 880 L1000 900 Z", "#5a4232") + circ(990, 870, 22, "#c8a88a") + path("M1100 850 L1180 836 L1176 860 L1110 874 Z", "#2a2220")
    b += g("".join(ell(1260 + k * 80, 700 + k * 5, 8, 4, "#9ab0c8") for k in range(2)), 0, 0)
    b += flakes(109, 20, .5)
    return b


def nikita_deathbed():
    b = cottage_room_c()
    b += rect(430, 600, 760, 90, "#5a3a22", 6) + rect(450, 540, 720, 80, "#a8744a", 6) + rect(470, 520, 640, 60, "#efe6d0", 18)         # the bench-bed
    b += ell(560, 540, 70, 36, "#efe6d0") + circ(580, 518, 34, "#e4b89a") + path("M550 506 Q580 470 610 502 L610 520 L552 520 Z", "#d8d4cc") + path("M552 520 Q580 560 610 520 L608 548 Q580 574 556 548 Z", "#d8d4cc")
    b += path("M600 540 L1070 548 L1060 600 L600 588 Z", "#8a8f9c") + g(rect(0, 0, 10, 56, "#f4efe0", 2) + path("M5 0 q-10 -18 0 -30 q10 12 0 30 Z", "#ffd04a"), 700, 540, 1.0) + glow(705, 500, 120, "#ffd890", .7)
    b += grandma(330, 880, 1.15, 1, arm=[(40, 20), (80, 40)], arm2=[(20, 50), (40, 80)]) + peasant(1280, 880, 1.0, -1, hat=None, coat="#8a6a50", arm=[(20, 50), (30, 90)]) + woman(1440, 880, .95, -1, dress="#6a5a8a", hair="#7a5a38", style="scarf", arm=[(14, 60), (30, 100)])
    b += boy(1130, 880, .8, -1) + boy(1200, 884, .7, -1)
    return b


def cottage_room_c():
    from art_b import cottage_room
    return cottage_room(9, wall="#bfa070") + hanging_lamp(900, 0, .8) + vgrad(0, 0, W, 900, "#ffd890", "#ffd890").replace('fill="url', 'opacity="0" fill="url')


def cover(lang="en"):
    S = 3000
    b = f'<rect width="{S}" height="{S}" fill="#0c1228"/>' + vgrad(0, 0, S, 2100, "#0a1030", "#26325a", "#5a6890")
    r = R(701)
    b += "".join(circ(r.uniform(0, S), r.uniform(0, 1500), r.uniform(2, 5), "#f4e8d8", op(f"{r.uniform(.3, .9):.2f}")) for _ in range(80))
    b += circ(2500, 1180, 130, "#f2e6cc") + glow(2500, 1180, 700, "#cfd8f0", .3)
    b += path("M0 2050 C500 1990 1000 2060 1500 2010 C2000 1960 2500 2040 3000 2000 L3000 3000 L0 3000 Z", "#c8d2e2") + vgrad(0, 2200, S, 800, "#aab8d0", "#5a6890")
    b += "".join(ell(r.uniform(0, S), r.uniform(2200, 2950), r.uniform(300, 700), r.uniform(30, 80), "#e8eef6", op(f"{r.uniform(.3, .7):.2f}")) for _ in range(10))
    b += g(team(0, 0, 1, 1, ("V", "N"), {"sweat": True, "frost": True}), 640, 2620, 3.0)
    b += g(line(700, 600, 640, 270, "#4a3424", 12) + line(740, 640, 690, 280, "#5a4430", 12) + path("M690 276 Q760 250 840 290 Q790 330 720 316 Z", "#d03a30"), 330, 1950, 1.0) if False else ""
    b += g(streaks(702, 150, .6, 1.0, "#ffffff", 0, 1600) + flakes(703, 220, .8), 0, 0, 1.875)
    if lang == "ru":
        a, t, sub = "ЛЕВ ТОЛСТОЙ", [("Хозяин и", 300), ("работник", 300)], ["РАССКАЗ · 1895"]
    else:
        a, t, sub = "LEO TOLSTOY", [("Master", 340), ("and Man", 340)], ["A STORY · 1895"]
    txt = f'<g font-family="Lora, Georgia, serif" text-anchor="middle"><text x="1500" y="250" font-size="100" letter-spacing="34" fill="{GOLD}">{a}</text>'
    y = 560
    for w, fs in t:
        txt += f'<text x="1500" y="{y}" font-size="{fs}" font-weight="700" fill="#f4efe0" stroke="#0c1228" stroke-width="10" paint-order="stroke">{w}</text>'; y += fs + 10
    txt += f'<rect x="1270" y="{y}" width="460" height="6" fill="{GOLD}"/>'
    for k, w in enumerate(sub):
        txt += f'<text x="1500" y="{y + 130 + k * 120}" font-size="78" letter-spacing="14" fill="#f4efe0" stroke="#0c1228" stroke-width="8" paint-order="stroke">{w}</text>'
    return svg(b + txt + "</g>", S, S, False)


NAMES = {"35_nikita_calm": nikita_calm, "36_nikita_lies_down": nikita_lies, "37_mugwort": mugwort_field, "38_neigh_in_snow": neigh_in_snow, "39_prayer_nicholas": prayer_nicholas,
         "40_vasily_returns": vasily_returns, "41_lying_on_nikita": lying_on_nikita, "42_dream_candle_box": dream_candle_box, "43_free_snow": free_snow,
         "44_cart_dream": cart_dream, "45_dug_out": dug_out, "46_nikita_deathbed": nikita_deathbed}

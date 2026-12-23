#!/usr/bin/env python3
"""Pictures 47-60: the waiting room, the carriages, the train, the forest, the dawn. Nothing of the execution is shown."""
from art_kit import *


def waiting_room():
    b = rect(0, 0, W, 680, "#3e3c44") + vgrad(0, 680, W, 220, "#28262c", "#0e0c10")
    b += "".join(path(f"M{x} 680 L{x} 280 Q{x + 150} 120 {x + 300} 280 L{x + 300} 680", "none", "#2a2830", 14) for x in (-100, 200, 500, 800, 1100, 1400)) + rect(0, 0, W, 90, "#2a2830")
    b += hang_lamp(500, 120, 1.0, .45, 560) + hang_lamp(1100, 120, 1.0, .45, 560) + rect(1200, 330, 200, 350, "#1c1a20") + door(1230, 360, 150, 320)
    b += rect(80, 640, 400, 30, "#3a2e24") + rect(100, 670, 14, 100, "#2a2018") + rect(450, 670, 14, 100, "#2a2018")
    xs = [560, 700, 820, 940, 1060]
    for x, f, t in zip(xs, (sergei, musya, werner, vasily, tanya), (-6, 0, 4, 12, -10)):
        b += f(x, 900, 1.65, 1 if x < 820 else -1, tilt=t, arm=[(8, 70), (20, 100)], arm2=[(0, 70), (6, 104)])
    b += soldier(1450, 900, 1.5, -1) + gendarme(300, 900, 1.6, 1)
    return b


def werner_musya():
    b = rect(0, 0, W, H, "#1a1822") + glow(800, 400, 900, "#fff4d0", .35) + "".join(path(f"M800 330 L{800 + 1200 * math.cos(a):.0f} {330 + 1200 * math.sin(a):.0f} L{800 + 1200 * math.cos(a + .06):.0f} {330 + 1200 * math.sin(a + .06):.0f} Z", "#fff4d0", e=op(.08)) for a in [k * .4 for k in range(16)])
    b += werner(560, 1000, 2.8, 1, arm=[(40, 90), (150, 150)], arm2=[(10, 100), (20, 140)]) + musya(1040, 1000, 2.8, -1, arm=[(-40, 90), (-150, 150)], arm2=[(-10, 100), (-20, 140)])
    b += circ(800, 640, 24, "#fff4d0") + glow(800, 640, 200, "#fff4d0", .5)
    return b


def courtyard_thaw():
    b = rect(0, 0, W, H, "#0e1228") + vgrad(0, 0, W, 520, "#0a0c20", "#3a3a58") + glow(800, 100, 900, "#8a8aa8", .25)
    b += rect(0, 380, W, 220, "#1a1a28") + rect(560, 180, 480, 420, "#14141e") + path("M520 600 L520 300 Q800 120 1080 300 L1080 600", "none", "#0c0c14", 40) + hang_lamp(800, 300, 1.0, .6, 520)
    b += vgrad(0, 600, W, 300, "#3a3e56", "#161828") + "".join(ell(x, 700 + (x % 5) * 30, 120, 12, "#8a9ab8", op(.35)) for x in range(100, 1500, 220))
    for x, f in ((260, 1), (1260, -1)):
        b += g(rect(-160, -190, 320, 150, "#0a0810", 10) + path("M-150 -190 L-110 -250 L110 -250 L150 -190 Z", "#0a0810") + circ(-100, -30, 36, "#14121a") + circ(100, -30, 36, "#14121a") + rect(-90, -170, 70, 60, "#2a3048") + rect(10, -170, 70, 60, "#2a3048"), x, 860, 1.3, f)
    b += g(horse(0, 0, 1, 1, "#14121a"), 100, 820, .9) + g(horse(0, 0, 1, -1, "#14121a"), 1500, 820, .9)
    b += soldier(640, 880, 1.4, 1, rifle=True) + soldier(960, 880, 1.4, -1)
    b += drips(81, 90, 120, 900)
    return b


def carriage_two():
    b = rect(0, 0, W, H, "#0c0a10") + rect(80, 60, 1440, 780, "#15121a", 20) + rect(80, 600, 1440, 240, "#1e1a22") + rect(80, 760, 1440, 80, "#0a080c")
    b += rect(1180, 150, 150, 200, "#2a3a64", 6, op(.7)) + path("M1180 150 L1330 150 L1330 350 L1180 350", "none", "#10101c", 8) + path("M1180 180 Q1250 260 1330 180", "none", "#1e2a50", 10)
    b += path("M1180 350 L1330 350 L1500 840 L1000 840 Z", "#a8bce8", e=op(.1)) + rect(700, 80, 6, 780, "#2a2430", 0, op(.5))
    b += werner(520, 900, 2.0, 1, sit=True, seat="#2a2018", arm=[(30, 80), (90, 100)], arm2=[(4, 70), (30, 96)])
    b += yanson(780, 880, 2.0, 1, sit=True, seat="#2a2018", arm=[(24, 70), (-20, 100)], arm2=[(4, 70), (10, 100)])
    b += gendarme(1230, 910, 2.0, -1, sit=True, seat="#2a2018", arm=[(-20, 70), (-40, 90)], arm2=[(-4, 70), (-10, 100)])
    b += glow(700, 560, 260, "#c8d4f0", .12)
    return b


def station_platform():
    b = rect(0, 0, W, H, "#0a0c18") + vgrad(0, 0, W, 520, "#080a18", "#242c4a") + vgrad(0, 640, W, 260, "#2a2a38", "#0c0c14") + rect(0, 640, W, 14, "#4a4a5c")
    b += g(rect(-4, -340, 8, 340, "#14121a") + rect(-26, -400, 52, 70, "#e8c878", 4) + rect(-26, -400, 52, 22, "#1c1814") + glow(0, -360, 200, LAMPCOL, .3) + path("M-10 -410 C-30 -450 20 -470 0 -520", "none", "#2a2830", 12, op(.6)), 760, 640, 1.1)
    for k in range(4):
        x = 900 + k * 220
        b += rect(x, 500, 200, 140, "#14121a", 6) + rect(x + 20, 520, 70, 50, "#6a5a3a") + rect(x + 110, 520, 70, 50, "#6a5a3a") + circ(x + 40, 650, 22, "#0a080e") + circ(x + 160, 650, 22, "#0a080e")
    b += path("M1100 600 C1060 560 1120 540 1080 500", "none", "#2a2830", 14, op(.4))
    for x in (120, 360, 600):
        b += soldier(x, 900, 1.4, 1)
    for x, f in ((820, sergei), (940, tanya), (1060, werner), (1180, musya), (1300, vasily)):
        b += f(x, 900, 1.3, -1, arm=[(-8, 70), (-20, 100)], arm2=[(0, 70), (-6, 104)])
    return b


def _railcar_int():
    b = rect(0, 0, W, H, "#1a1612") + rect(60, 60, 1480, 780, "#2a2018", 14) + "".join(rect(x, 60, 10, 540, "#14100c") for x in range(200, 1500, 220))
    b += "".join(rect(x, 190, 130, 190, "#10142c", 4) + rect(x - 6, 184, 142, 8, "#14100c") + line(x + 65, 190, x + 65, 380, "#14100c", 5) for x in (300, 660, 1020, 1380))
    b += hang_lamp(800, 120, 1.0, .5, 700) + rect(60, 600, 1480, 240, "#3a2a1c") + rect(60, 780, 1480, 60, "#14100c")
    return b


def railcar_tsiganok():
    b = _railcar_int()
    b += tsiganok(860, 940, 2.1, 1, sit=True, seat="#4a3220", tilt=10, arm=[(40, 70), (90, 60)], arm2=[(10, 70), (24, 90)])
    b += werner(1230, 940, 2.0, -1, sit=True, seat="#4a3220", arm=[(-30, 80), (-60, 100)], arm2=[(-4, 70), (-10, 100)])
    b += musya(1480, 910, 1.5, -1, sit=True, seat="#4a3220") + yanson(240, 900, 1.8, 1, sit=True, seat="#4a3220", arm=[(10, 70), (20, 100)]) + sergei(560, 920, 1.7, 1, sit=True, seat="#4a3220", arm=[(10, 70), (20, 100)])
    b += gendarme(80, 920, 1.5, 1, sit=True, seat="#4a3220")
    return b


def train_night():
    b = rect(0, 0, W, H, "#0c1028") + vgrad(0, 0, W, 560, "#080a1e", "#2a3256") + star_field(91, 80, 400) + circ(300, 150, 46, "#f0e8d0") + glow(300, 150, 260, "#f0e8d0", .2)
    b += rect(0, 540, W, 360, "#5a6684") + vgrad(0, 560, W, 340, "#6a7694", "#2a3250") + "".join(ell(x, 760 + (x % 4) * 30, 160, 10, "#8a9ab8", op(.35)) for x in range(100, 1500, 260))
    b += "".join(rect(x, 330, 8, 250, "#0a0810") + rect(x - 40, 360, 88, 6, "#0a0810") for x in (200, 700, 1200))
    b += path("M0 620 L1600 620", "none", "#14101c", 8) + path("M0 700 L1600 700", "none", "#14101c", 8)
    b += g(rect(0, -90, 150, 90, "#14101c", 6) + rect(110, -150, 40, 60, "#14101c") + path("M20 -90 L130 -90", "none", "#2a2430", 4) + circ(20, -10, 18, "#0a080e") + circ(80, -10, 18, "#0a080e") + circ(130, -10, 18, "#0a080e") + glow(158, -50, 160, "#ffe8a0", .5) + circ(156, -56, 8, "#ffe8a0")
           + path("M130 -150 C110 -200 150 -240 120 -300 C170 -250 130 -210 150 -150 Z", "#cfd4e0", e=op(.5)), 340, 690, 1.3)
    for k in range(3):
        b += g(rect(0, -80, 170, 80, "#1a1620", 4) + "".join(rect(14 + i * 52, -64, 36, 30, "#e8b860") for i in range(3)) + circ(26, 0, 14, "#0a080e") + circ(140, 0, 14, "#0a080e"), 540 + k * 190, 690, 1.2)
    b += g(path("M0 0 L260 0 L300 40 L-40 40 Z", "#ffe8a0", e=op(.08)), 650, 700, 1)
    return b


def railcar_cigarette():
    b = _railcar_int()
    b += yanson(760, 960, 2.4, 1, sit=True, seat="#4a3220", arm=[(30, 70), (100, 40)], arm2=[(10, 70), (30, 100)])
    b += sergei(300, 960, 2.0, 1, sit=True, seat="#4a3220", tilt=-6, arm=[(30, 70), (70, 60)]) + tanya(1240, 960, 2.0, -1, sit=True, seat="#4a3220", tilt=8, arm=[(-30, 70), (-60, 60)]) + werner(1500, 940, 1.7, -1, sit=True, seat="#4a3220")
    b += g(rect(0, 0, 50, 6, "#f0ecd8") + circ(50, 3, 3, "#ff8a30") + path("M52 0 C70 -30 40 -50 66 -80 C90 -110 50 -130 76 -170", "none", "#cfd4e0", 5, op(.6)), 870, 640, 1.8)
    return b


def forest_road():
    b = rect(0, 0, W, H, "#0e1224") + vgrad(0, 0, W, 560, "#0e1226", "#4a5272") + glow(1250, 300, 700, "#9aa0c0", .28)
    b += vgrad(0, 520, W, 380, "#7a84a0", "#2a3048") + path("M560 520 L1040 520 L1500 900 L0 900 Z", "#4a5470") + "".join(ell(x, y, 120, 10, "#9aa8c8", op(.45)) for x, y in ((420, 700), (800, 640), (1100, 760), (700, 840)))
    b += "".join(bare_tree(x, 560 + (x % 4) * 20, 380 + (x % 6) * 25, "#0c0a14", x) for x in (60, 200, 360, 500, 1060, 1200, 1340, 1500)) + "".join(rect(x, 300, 14, 280, "#14101c") for x in (30, 1560))
    r = R(97)
    for k in range(11):
        x = 380 + k * 90
        b += shadow_fig(x, 780 + (k % 3) * 22, .95 - (k % 3) * .05, 1, "#05040a", .95)
    for x in (360, 700, 1060):
        b += g(circ(0, 0, 6, "#ffd890") + glow(0, 0, 150, "#ffd890", .5), x, 560, 1.0)
    b += "".join(soldier(x, 800, 1.1, 1, rifle=True) for x in (300, 1260)) if False else ""
    b += drips(98, 50, 380, 900)
    return b


def clearing_sea():
    b = vgrad(0, 0, W, 560, "#2a3050", "#8a90a8") + path("M0 380 L520 380 L520 560 L0 560 Z", "#c8d0e0") + glow(260, 440, 500, "#e8ecf4", .35) + rect(0, 560, W, 340, "#c8d0dc") + vgrad(0, 560, W, 340, "#b4bece", "#4a5470")
    b += "".join(ell(x, y, 150, 9, "#8a98b4", op(.5)) for x, y in ((300, 660), (700, 720), (1100, 780), (500, 840), (1300, 650)))
    b += "".join(bare_tree(x, 560 + (x % 4) * 26, 330 + (x % 6) * 30, "#14101c", x) for x in (620, 760, 900, 1030, 1180, 1320, 1470))
    b += g(rect(-4, -120, 8, 120, "#0a0810") + rect(-70, -126, 140, 8, "#0a0810") + path("M-40 -120 L-60 -90 M40 -120 L60 -90", "none", "#0a0810", 4), 1000, 600, .8, 1, op(.8))
    b += "".join(g(circ(0, 0, 6, "#ffd890") + glow(0, 0, 110, "#ffd890", .6), x, y, 1.0) for x, y in ((930, 520), (1070, 524)))
    b += "".join(shadow_fig(x, 880, 1.5, 1, "#0a0810", .95) for x in (260, 760)) + "".join(soldier(x, 890, 1.4, -1) for x in (1320, 1480))
    return b


def dark_lantern():
    b = rect(0, 0, W, H, "#08080e") + path("M200 300 L700 520 L560 900 L-100 900 Z", "#ffe9b0", e=op(.16)) + glow(300, 360, 600, "#ffe9b0", .3)
    b += g(rect(0, 0, 160, 210, "#f4efe0", 3, 'transform="rotate(-6)"') + "".join(line(24, 28 + i * 26, 130 - (i % 3) * 20, 28 + i * 26, "#8a8478", 4) for i in range(6)), 560, 380, 1.6)
    b += g(ell(0, 0, 46, 22, "#e8c8a8") + path("M-46 0 L-100 30 L-96 60 L-30 24 Z", "#e8c8a8") + path("M-30 -10 L-130 -4 L-130 20 L-30 14 Z", "#e8c8a8"), 500, 520, 1.6, 1, op(.95))
    b += g(ell(0, 0, 46, 22, "#e8c8a8") + path("M46 0 L100 30 L96 60 L30 24 Z", "#e8c8a8"), 900, 540, 1.6, 1, op(.95))
    b += g(circ(0, 0, 12, "#ffe9b0") + glow(0, 0, 160, "#ffe9b0", .6) + rect(-14, 10, 28, 30, "#14101a"), 1320, 330, 1.2)
    b += shadow_fig(1250, 900, 1.9, 1, "#020204", .95) + shadow_fig(1500, 900, 1.5, -1, "#020204", .9)
    b += path("M120 880 L520 880 L520 840 L120 840 Z", "#cfd4e0", e=op(.6)) + g(werner(0, 0, 1, 1, coat="#6a6a74", arm=[(10, 70), (20, 100)]), 200, 880, 0.0)
    return b


def musya_tsiganok():
    b = rect(0, 0, W, H, "#1c2034") + vgrad(0, 0, W, 560, "#2a3050", "#a8aec4") + vgrad(0, 560, W, 340, "#8a96ae", "#38405a") + hill(560, "#3a4258", 5, 20)
    b += "".join(bare_tree(x, 600, 360, "#14101c", x) for x in (100, 260, 1380, 1520)) + "".join(g(circ(0, 0, 6, "#ffd890") + glow(0, 0, 100, "#ffd890", .5), x, 560, 1.0) for x in (520, 640))
    b += tsiganok(700, 990, 2.7, 1, tilt=-8, arm=[(30, 70), (130, 20)], arm2=[(20, 80), (120, 60)]) + musya(1010, 990, 2.5, -1, tilt=-6, arm=[(-30, 90), (-110, 20)], arm2=[(-10, 80), (-100, 40)])
    return b


def dawn_soldiers():
    b = vgrad(0, 0, W, 520, "#6a7090", "#d4d0d4") + glow(800, 540, 900, "#f4e8d8", .3) + rect(0, 520, W, 380, "#c4ccd8") + vgrad(0, 520, W, 380, "#aeb8c8", "#5a6480")
    b += "".join(bare_tree(x, 560 + (x % 4) * 24, 320 + (x % 6) * 24, "#2a2430", x) for x in (80, 240, 1380, 1500))
    b += "".join(g(circ(0, 0, 6, "#ffd890") + glow(0, 0, 100, "#ffd890", .5), x, y, 1.0) for x, y in ((1020, 560), (1120, 566)))
    for x, fl in ((300, 1), (520, 1), (1120, -1), (1320, -1)):
        b += soldier(x, 900, 1.5, fl)
    b += tanya(800, 910, 1.6, 1, tilt=-4, arm=[(10, 70), (20, 100)], arm2=[(0, 70), (6, 104)])
    b += g(line(0, 0, 90, -20, "#2a2428", 8) + path("M80 -20 L100 -26 L96 -10 Z", "#4a3a2a"), 1000, 850, 1.2)
    return b


def sunrise_galosh():
    b = vgrad(0, 0, W, 520, "#6a5a90", "#ffc48a") + circ(800, 470, 130, "#fff0b8") + glow(800, 470, 900, "#ffd890", .6)
    b += vgrad(0, 470, W, 130, "#e8a88a", "#7a7aa8") + "".join(path(f"M{x} {y} q30 -6 60 0 t60 0", "none", "#fff0d0", 3, op(.5)) for x, y in ((200, 520), (620, 560), (1000, 510), (1280, 570), (420, 580)))
    b += hill(600, "#c8c8d8", 7, 14) + vgrad(0, 600, W, 300, "#e4e0e8", "#8a8aa8") + path("M0 900 C400 760 900 700 1600 640 L1600 900 Z", "#a8a8c0", e=op(.5))
    b += "".join(ell(x, y, 140, 12, "#7a7a9c", op(.4)) for x, y in ((300, 820), (900, 760), (1300, 700)))
    b += g(path("M-120 0 L120 0 L100 -16 L-100 -16 Z", "#0a080c") + path("M-90 -16 C-80 -70 -10 -80 40 -50 L60 -16 Z", "#14101a") + ell(0, 2, 130, 10, "#00000040"), 620, 840, 1.5)
    b += g(rect(-60, -40, 120, 40, "#0a080c", 4) + circ(-36, 4, 14, "#0a080c") + circ(36, 4, 14, "#0a080c") + shadow_fig(0, -40, .26, 1, "#0a080c", 1), 1180, 640, 1.0, 1, op(.8))
    return b


C = {"47_waiting_room": waiting_room, "48_werner_musya": werner_musya, "49_courtyard_thaw": courtyard_thaw, "50_carriage_two": carriage_two,
     "51_station_platform": station_platform, "52_railcar_tsiganok": railcar_tsiganok, "53_train_night": train_night, "54_railcar_cigarette": railcar_cigarette,
     "55_forest_road": forest_road, "56_clearing_sea": clearing_sea, "57_dark_lantern": dark_lantern, "58_musya_tsiganok": musya_tsiganok,
     "59_dawn_soldiers": dawn_soldiers, "60_sunrise_galosh": sunrise_galosh}

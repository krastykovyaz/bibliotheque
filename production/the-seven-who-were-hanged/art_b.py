#!/usr/bin/env python3
"""Pictures 24-46: the visits, the clock, the cells of Musya, Sergei, Vasily and Werner."""
from art_kit import *
from art_a import _cell, _hall


def _visit_room(seed=3):
    b = rect(0, 0, W, 660, "#5a5648") + "".join(rect(x, 0, 30, 660, "#4a4638", 0, op(.5)) for x in range(40, W, 200)) + vgrad(0, 660, W, 240, "#3a2e24", "#120e0c")
    b += rect(1180, 90, 260, 340, "#2a2824", 4) + vgrad(1196, 106, 228, 308, "#c8d0d8", "#f0eee4") + rect(1306, 106, 8, 308, "#2a2824") + rect(1196, 250, 228, 8, "#2a2824")
    b += lines_of_light(1310, 414, 1000, 880, "#fff4d0", .14, 80) + door(100, 250, 180, 410, "#3a3028")
    return b


def golovin_cell():
    b = _cell(True, spring=True)
    b += sergei(760, 880, 1.9, 1, tilt=-4, arm=[(26, 50), (50, 16)], arm2=[(0, 60), (8, 90)])
    return b


def parents_visit():
    b = _visit_room()
    b += colonel(500, 900, 1.8, 1, arm=[(30, 40), (44, 66)], arm2=[(-4, 62), (8, 110)]) + old_woman(330, 900, 1.45, 1, arm=[(10, 70), (30, 90)], arm2=[(0, 70), (6, 100)])
    b += sergei(1000, 900, 1.8, -1, tilt=-3, arm=[(-18, 60), (-30, 100)], arm2=[(-4, 62), (-8, 108)]) + soldier(1500, 900, 1.5, -1)
    return b


def parents_silence():
    b = _visit_room()
    b += g(rect(-300, -20, 600, 22, "#3a2418", 4) + rect(-270, 2, 22, 150, "#2e1c12") + rect(248, 2, 22, 150, "#2e1c12"), 800, 700, 1.0)
    b += old_woman(380, 900, 1.9, 1, sit=True, arm=[(18, 70), (44, 70)], arm2=[(8, 70), (24, 84)]) if False else ""
    b += g(old_woman(0, 0, 1, 1, arm=[(10, 70), (30, 90)], arm2=[(0, 70), (6, 100)]), 380, 900, 1.9)
    b += colonel(790, 900, 1.9, 1, arm=[(30, 40), (46, 66)], arm2=[(-4, 62), (8, 110)])
    b += sergei(1180, 900, 1.9, -1, sit=True, seat="#4a3a2c", arm=[(-20, 60), (-50, 90)], arm2=[(-6, 62), (-20, 100)])
    return b


def parents_parting():
    b = _visit_room()
    b += sergei(820, 900, 1.9, -1, arm=[(-30, 60), (-60, 20)], arm2=[(-14, 50), (-70, 40)]) + colonel(690, 920, 1.62, 1, tilt=20, arm=[(30, 40), (44, 20)], arm2=[(-4, 62), (8, 90)])
    b += g(old_woman(0, 0, 1, 1, arm=[(30, 40), (60, 20)], arm2=[(0, 70), (6, 100)]), 1250, 900, 1.8, -1)
    b += g(path("M0 0 L20 -40 L40 0 M-10 20 L10 -20", "none", "#fff4d0", 3, op(.3)), 1180, 340, 1.4)
    return b


def kashirin_mother():
    b = _visit_room()
    b += vasily(900, 900, 1.9, 1, tilt=6, arm=[(26, 50), (-16, 90)], arm2=[(-26, 60), (30, 96)])
    b += g(old_woman(0, 0, 1, 1, sit=True, arm=[(18, 70), (44, 50)], arm2=[(8, 70), (24, 84)]), 420, 900, 1.9) if False else ""
    b += g(stool(0, 0, 1.0), 440, 900, 2.0) + old_woman(440, 800, 1.75, 1, arm=[(20, 70), (36, 40)], arm2=[(0, 70), (6, 100)])
    b += "".join(ell(1000 + k * 24, 480 + k * 8, 4, 8, "#bcd0e0", op(.6)) for k in range(3))
    return b


def mother_garden():
    b = vgrad(0, 0, W, 560, "#9aa4b4", "#d4d6d8") + hill(560, "#7c8a76", 61, 16) + rect(0, 520, W, 380, "#9a9a88") + vgrad(0, 560, W, 340, "#8c9486", "#5a6256")
    b += rect(0, 380, 560, 190, "#6a665c") + rect(0, 360, 560, 24, "#8a867a") + rect(180, 200, 120, 180, "#6a665c") + path("M170 200 L240 140 L310 200 Z", "#4a463e") + rect(230, 240, 20, 40, "#2a2620")
    b += "".join(bare_tree(x, 700 + (x % 3) * 20, 340 + (x % 5) * 20, "#2a2420", x) for x in (700, 980, 1300, 1500))
    b += path("M300 900 C500 760 800 740 1000 700", "none", "#a8b8c4", 90, op(.45)) + "".join(ell(x, y, 60, 12, "#bccad4", op(.55)) for x, y in ((420, 840), (700, 770), (900, 730)))
    b += g(rect(-120, -80, 240, 14, "#3a2e24", 4) + rect(-110, -66, 12, 66, "#2a2018") + rect(98, -66, 12, 66, "#2a2018") + rect(-120, -160, 240, 10, "#3a2e24", 3), 820, 780, 1.4)
    b += old_woman(820, 725, 1.35, 1, arm=[(10, 70), (20, 100)], arm2=[(0, 70), (6, 100)])
    b += drips(62, 30, 100, 700)
    return b


def belltower():
    b = rect(0, 0, W, H, "#10142c") + vgrad(0, 0, W, 760, "#080a1e", "#2a3052") + star_field(65, 70, 520) + circ(240, 150, 40, "#f0e8d0") + glow(240, 150, 240, "#f0e8d0", .18)
    b += path("M0 760 L0 560 L1600 560 L1600 760 Z", "#171520") + rect(0, 560, W, 14, "#0e0c14") + "".join(rect(x, 520, 30, 40, "#171520") for x in range(0, W, 90))
    b += rect(980, 200, 200, 400, "#1a1722") + path("M960 200 L1080 100 L1200 200 Z", "#14121c") + circ(1080, 330, 62, "#e8e0c0") + circ(1080, 330, 52, "#f6f0d8") + line(1080, 330, 1080, 290, INK, 5) + line(1080, 330, 1106, 340, INK, 5)
    b += glow(1080, 330, 300, "#f0e0a0", .35) + rect(1050, 220, 60, 60, "#0a0810") + g(path("M0 0 C-24 0 -24 -34 0 -40 C24 -34 24 0 0 0 Z", "#c8a850"), 1080, 266, 1.1)
    b += rect(0, 760, W, 140, "#0c0a14") + "".join(rect(x, 790, 12, 10, "#ffd890") for x in range(80, 700, 46)) + glow(300, 800, 560, "#ffc873", .25)
    b += "".join(g(path("M0 0 q14 -12 28 0 q14 -12 28 0", "none", "#d0d4e0", 3), 300 + k * 90 + (k % 2) * 26, 150 + k * 28 - (k % 3) * 30, 1.0) for k in range(7))
    return b


def tanya_cell():
    b = _cell(False)
    b += dim(.2) + tanya(760, 640, 1.8, 1, sit=True, seat=None, tilt=14, arm=[(14, 50), (40, 18)], arm2=[(0, 50), (30, 22)]) if False else ""
    b += g(cot(0, 0, 1.0), 800, 880, 1.8) + tanya(800, 860, 1.8, 1, sit=True, tilt=18, arm=[(20, 50), (46, 16)], arm2=[(0, 60), (36, 22)])
    return b


def musya_pacing():
    b = _cell(True)
    b += musya(760, 890, 1.95, 1, tilt=-2, arm=[(-8, 70), (-26, 110)], arm2=[(-12, 70), (-22, 108)])
    b += g(path("M0 0 L420 -40 L620 0 Z", "#05040a", e=op(.28)), 760, 892, 1.0)
    return b


def musya_immortal():
    b = stone("#3e3c46", 640, 2, ("#2a2830", "#100e14")) + bars_window(1080, 100, 240, 260, ("#e8d8a8", "#fff4d0"), spring=True)
    b += glow(800, 520, 900, "#ffe8b0", .45) + "".join(path(f"M800 400 L{800 + 900 * math.cos(a):.0f} {400 + 900 * math.sin(a):.0f} L{800 + 900 * math.cos(a + .05):.0f} {400 + 900 * math.sin(a + .05):.0f} Z", "#fff4d0", e=op(.1)) for a in [k * .32 for k in range(20)])
    b += musya(800, 900, 2.0, 1, tilt=-6, arm=[(-4, 70), (-6, 112)], arm2=[(-8, 70), (-6, 110)])
    for k, x in enumerate((260, 380, 1280, 1400)):
        b += shadow_fig(x, 840, .75 - k % 2 * .08, 1 if x < 800 else -1, "#14101c", .55) + rect(x - 20, 700, 40, 30, "#3a3040", 2)
    return b


def musya_werner_road():
    b = rect(0, 0, W, H, "#0c1030") + vgrad(0, 0, W, 560, "#080a22", "#1c2450") + star_field(71, 100, 460) + circ(1300, 140, 42, "#f4ecd0") + glow(1300, 140, 260, "#f4ecd0", .22)
    b += hill(560, "#10122a", 72, 20) + path("M700 560 L900 560 L1500 900 L100 900 Z", "#2a2a48") + path("M790 560 L810 560 L860 900 L740 900 Z", "#3a3a5c", e=op(.5))
    b += "".join(g(circ(0, 0, 6, "#ffe0a0") + glow(0, 0, 100, "#ffe0a0", .5) + rect(-2, 0, 4, 60, "#0a0810"), x, y, s) for x, y, s in ((560, 600, .7), (1020, 600, .7), (380, 660, 1.0), (1220, 660, 1.0)))
    b += musya(760, 890, 1.8, 1, arm=[(-4, 70), (-6, 110)], arm2=[(10, 60), (36, 70)]) + shadow_fig(1010, 880, 1.65, 1, "#c8d0f0", .22) + werner(1010, 880, 1.7, 1, coat="#3a4050", trousers="#2a3040", arm=[(10, 70), (20, 108)], arm2=[(0, 70), (-20, 100)]) if False else ""
    b += musya(740, 890, 1.8, 1, arm=[(-4, 70), (-6, 110)], arm2=[(10, 60), (36, 70)])
    b += g(werner(0, 0, 1, 1, coat="#c8d0f0", trousers="#c8d0f0", arm=[(10, 70), (20, 108)], arm2=[(0, 70), (-20, 100)]), 1010, 880, 1.7) + rect(0, 0, 0, 0, "#000")
    b += g(path("M0 0 L2 -50 M-20 -14 C-20 -54 20 -54 20 -14 Z", "none", "#d8c880", 3), 1400, 400, 1)
    return b


def musya_music():
    b = _cell(False) + dim(.18)
    b += rect(1060, 100, 240, 260, "#f4d890") + glow(1180, 230, 500, "#ffe0a0", .35)
    for k in range(9):
        x = 1070 + k * 26
        b += shadow_fig(x, 360, .22, 1, "#14101a", 1)
    b += g(path("M0 0 L30 -8 L60 -22 L60 6 L30 6 Z", "#14101a"), 1250, 190, 1.0) + bars_window(1060, 100, 240, 260, ("#00000000", "#00000000"), beam=False)
    b += g(cot(0, 0, 1.0), 640, 880, 1.8) + musya(680, 790, 1.55, 1, sit=True, tilt=-8, arm=[(10, 60), (36, 70)], arm2=[(0, 60), (24, 82)])
    b += g(path("M0 0 q6 -20 18 -14 M26 -6 q8 -26 20 -18", "none", "#ffe0a0", 4), 1000, 540, 1.6)
    return b


def musya_birds():
    b = rect(0, 0, W, H, "#10142c") + vgrad(0, 0, W, 600, "#10163a", "#3a5a96") + star_field(75, 40, 280)
    b += "".join(rect(x, 460 + (x % 3) * 30, 70, 160, "#0e1230") + "".join(rect(x + 10 + (i % 2) * 28, 480 + (x % 3) * 30 + (i // 2) * 40, 14, 18, "#ffe0a0") for i in range(6)) for x in range(60, 1560, 95))
    b += glow(800, 500, 800, "#6aa8e8", .3)
    for k in range(11):
        x, y = 200 + k * 120, 120 + (k % 4) * 60 + (k // 4) * 40
        b += g(path("M0 0 Q30 -26 60 6 Q30 -6 0 0 Z M60 6 Q90 -26 120 0 Q90 -6 60 6 Z", "#e8ecf8"), x, y, 1.2 - (k % 3) * .2)
    b += rect(0, 700, W, 200, "#1a1820") + g(cot(0, 0, 1.0), 700, 880, 1.9) + musya(760, 790, 1.55, 1, sit=True, tilt=22, arm=[(8, 60), (30, 78)], arm2=[(0, 60), (20, 80)])
    return b


def sergei_breakfast():
    b = rect(0, 0, W, 640, "#5c5448") + "".join(rect(x, 0, 24, 640, "#4c443a", 0, op(.5)) for x in range(40, W, 180)) + vgrad(0, 640, W, 260, "#3a2c22", "#140e0a")
    b += rect(1120, 110, 280, 360, "#2a2824", 4) + vgrad(1134, 124, 252, 332, "#e8b890", "#f8e8c8") + rect(1256, 124, 8, 332, "#2a2824") + glow(1260, 300, 700, "#ffd8a0", .3)
    b += table(780, 640, 900, 240, "#d8d0bc") + samovar(1020, 640, .9) + plate(620, 630, "#c89048", .9) + cup(860, 626, 1.1) + cup(700, 626, 1.0)
    b += sergei(420, 905, 1.8, 1, sit=True, seat="#3a2a1c", tilt=-4, arm=[(30, 60), (80, 50)], arm2=[(10, 70), (20, 90)]) + werner(1180, 905, 1.8, -1, sit=True, seat="#3a2a1c", arm=[(-30, 80), (-80, 70)], arm2=[(-4, 70), (-10, 96)])
    b += tanya(1480, 900, 1.5, -1, arm=[(-20, 60), (-40, 40)], arm2=[(0, 70), (6, 100)])
    return b


def sergei_gymnastics():
    b = _cell(True) + door(120, 250, 190, 390, light=True)
    b += sergei(800, 880, 1.95, 1, coat="#d8d4c8", trousers=GOWN2, arm=[(8, -40), (6, -110)], arm2=[(-8, -40), (-6, -110)])
    b += g(path("M-40 0 L40 0", "none", "#fff4d0", 4, op(.0)), 0, 0, 1)
    return b


def sergei_night():
    b = _cell(False) + dim(.3) + glow(1180, 230, 380, "#c8d4f0", .22)
    b += g(cot(0, 0, 1.0), 800, 880, 1.8) + sergei(810, 850, 1.7, 1, sit=True, tilt=22, arm=[(20, 60), (50, 24)], arm2=[(0, 60), (40, 20)])
    return b


def sergei_shadow():
    b = stone("#403e46") + wall_lamp(1180, 330, 1.3, .6) + door(120, 250, 190, 390)
    b += path("M200 900 L440 140 L1100 140 L1300 900 Z", "#05040a", e=op(.0))
    b += g(sergei(0, 0, 1, 1, coat="#05040a", trousers="#05040a", shirt="#05040a", hair="#05040a", beard=("#05040a", 22), arm=[(8, -40), (6, -110)], arm2=[(-8, -40), (-6, -110)]), 780, 760, 3.0, 1, op(.55))
    b += sergei(1000, 900, 1.9, -1, arm=[(-8, -30), (-10, -100)], arm2=[(8, 40), (16, 90)])
    return b


def vasily_pacing():
    b = _cell(False, lamp=True) + dim(.28)
    b += vasily(760, 900, 2.0, 1, tilt=10, arm=[(14, 60), (-10, 96)], arm2=[(-12, 62), (28, 96)])
    b += g(shadow_fig(0, 0, 1, -1, "#020206", .7), 1300, 900, 2.1) + "".join(ell(660 + k * 14, 560 + k * 16, 3, 7, "#bcd0e0", op(.6)) for k in range(4))
    return b


def vasily_furniture():
    b = rect(0, 0, W, 640, "#2a2230") + vgrad(0, 640, W, 260, "#241c28", "#0a080c") + glow(800, 400, 1000, "#6a5a8a", .25)
    items = [rect(1180, 220, 200, 460, "#1a1220", 6) + rect(1190, 240, 80, 420, "#2a1c30"), rect(1010, 330, 140, 350, "#2a1c28") , rect(840, 450, 240, 40, "#2a1a1a") + rect(860, 490, 14, 190, "#2a1a1a") + rect(1040, 490, 14, 190, "#2a1a1a"), rect(560, 480, 260, 80, "#3a1c24", 16) + rect(560, 400, 260, 90, "#3a1c24", 16) + rect(580, 560, 20, 120, "#2a1218") + rect(780, 560, 20, 120, "#2a1218")]
    b += "".join(items)
    for x, y in ((1250, 340), (1080, 410), (960, 520), (690, 470)):
        b += circ(x - 14, y, 9, "#f0ecd8") + circ(x + 14, y, 9, "#f0ecd8") + circ(x - 12, y, 4, INK) + circ(x + 16, y, 4, INK)
    b += vasily(330, 900, 1.9, 1, tilt=8, arm=[(14, 60), (40, 36)], arm2=[(-12, 62), (10, 96)])
    return b


def vasily_prayer():
    b = _cell(False, lamp=False) + dim(.4) + glow(800, 360, 560, "#f0d890", .22)
    b += g(rect(-60, -80, 120, 160, "#2a2018", 6) + rect(-48, -68, 96, 136, "#c8a050", 4) + circ(0, -20, 26, "#e8d0b0") + path("M-30 60 C-30 0 30 0 30 60 Z", "#3a5a8a") + circ(0, -20, 38, "none", 'stroke="#fff0b0" stroke-width="4" opacity=".6"'), 800, 340, 1.4, 1, op(.5))
    b += vasily(560, 900, 2.0, 1, tilt=-5, arm=[(24, 70), (44, 56)], arm2=[(-4, 70), (30, 60)])
    b += "".join(candle(x, 760, 1.0) for x in (1200, 1320)) if False else ""
    return b


def werner_cell():
    b = _cell(False, lamp=False) + dim(.2)
    b += g(stool(0, 0, 1.0, "#2a2018"), 760, 880, 1.7) + werner(770, 880, 1.9, 1, sit=True, seat=None, tilt=0, arm=[(20, 70), (50, 90)], arm2=[(4, 70), (30, 90)])
    return b


def werner_chess():
    b = _cell(False) + dim(.3)
    b += werner(520, 890, 1.9, 1, arm=[(20, 60), (40, 40)], arm2=[(0, 70), (6, 100)])
    cells = "".join(rect(920 + (i % 8) * 56, 300 + (i // 8) * 36, 56, 36, "#e8e0c8" if (i % 8 + i // 8) % 2 == 0 else "#2a2230", 0, op(.55)) for i in range(64))
    pieces = "".join(g(ell(0, 0, 14, 6, "#f4efe2") + path("M-9 0 L-5 -40 L5 -40 L9 0 Z", "#f4efe2") + circ(0, -46, 9, "#f4efe2"), 940 + (i * 3 % 8) * 56 + 14, 336 + (i % 5) * 36, 1.0) for i in range(5))
    pieces += "".join(g(ell(0, 0, 14, 6, "#14101a") + path("M-9 0 L-5 -40 L5 -40 L9 0 Z", "#14101a") + circ(0, -46, 9, "#14101a"), 1060 + i * 100, 300 + (i % 3) * 36 + 36, 1.0) for i in range(4))
    b += g(cells + pieces, 0, 0, 1.0) + glow(1170, 440, 400, "#f0e0b0", .25)
    return b


def werner_vision():
    b = vgrad(0, 0, W, 560, "#ffd8a0", "#f8f0e0") + glow(800, 420, 900, "#fff4d0", .5)
    b += vgrad(0, 440, 800, 460, "#6ac0e0", "#1c5a9a") + vgrad(800, 440, 800, 460, "#a898d8", "#2a2a6a")
    b += "".join(path(f"M{x} {y} q30 -8 60 0 t60 0", "none", "#ffffff", 3, op(.45)) for x, y in ((80, 620), (340, 700), (560, 560), (900, 640), (1200, 720), (1380, 600)))
    b += path("M300 900 C560 820 720 520 800 300 C880 520 1040 820 1300 900 Z", "#2a2a38") + path("M800 300 C760 460 700 620 560 760 C700 640 760 500 800 300 Z", "#4a4a5c", e=op(.6))
    b += g(werner(0, 0, 1, 1, coat="#1c1a24", trousers="#1c1a24", arm=[(30, 30), (70, -30)], arm2=[(-30, 30), (-70, -30)]), 800, 310, .55)
    b += glow(800, 300, 420, "#fff4d0", .4)
    return b


B = {"24_golovin_cell": golovin_cell, "25_parents_visit": parents_visit, "26_parents_silence": parents_silence, "27_parents_parting": parents_parting,
     "28_kashirin_mother": kashirin_mother, "29_mother_garden": mother_garden, "30_belltower": belltower, "31_tanya_cell": tanya_cell, "32_musya_pacing": musya_pacing,
     "33_musya_immortal": musya_immortal, "34_musya_werner_road": musya_werner_road, "35_musya_music": musya_music, "36_musya_birds": musya_birds,
     "37_sergei_breakfast": sergei_breakfast, "38_sergei_gymnastics": sergei_gymnastics, "39_sergei_night": sergei_night, "40_sergei_shadow": sergei_shadow,
     "41_vasily_pacing": vasily_pacing, "42_vasily_furniture": vasily_furniture, "43_vasily_prayer": vasily_prayer, "44_werner_cell": werner_cell,
     "45_werner_chess": werner_chess, "46_werner_vision": werner_vision}

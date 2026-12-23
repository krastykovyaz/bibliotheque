#!/usr/bin/env python3
"""Illustrations of On the Eve, block 4: chapters XVI-XX (Elena's diary, Insarov's decision to leave, the storm and the chapel, the secret, Shubin's studio)."""
from eve_common import *

PLASTER, PLASTER2 = "#e9e4d6", "#cbc3ae"


# ------------------------------------------------------------------ helpers
def b4_birds(pts, col="#2a2a34", w=3):
    return "".join(path(f"M{x:.0f} {y:.0f} q{12*s:.0f} {-12*s:.0f} {24*s:.0f} 0 q{12*s:.0f} {-12*s:.0f} {24*s:.0f} 0", "none", col, w) for x, y, s in pts)


def b4_notebook(x, y, rot=-4):
    return paper_sheet(x, y, 150, 74, rot, "#f1ead6") + paper_sheet(x + 6, y - 4, 150, 74, rot, "#e8e0c8") if False else paper_sheet(x, y, 150, 74, rot)


def b4_vase(x, y, s=1.0):
    b = path("M-16 0 L-12 -50 L12 -50 L16 0 Z", "#7a9ab8") + "".join(circ(dx, dy, 11, c) + circ(dx, dy, 4, "#f2d86a") for dx, dy, c in ((-16, -78, "#f4efe2"), (10, -90, "#f4efe2"), (22, -66, "#f0c0cc"), (-4, -62, "#f4efe2")))
    b += "".join(line(dx, -50, dx2, dy2, "#4a8a3a", 4) for dx, dx2, dy2 in ((-8, -16, -72), (4, 10, -84), (10, 22, -62)))
    return g(b, x, y, s)


def b4_road(time="day", seed=3, ry=500, wheat=True):
    b = sky(time) + clouds(seed, 4, 60, 240) + hill(ry - 20, "#9aa86a", seed + 1, 20) + (ryefield(ry, seed) if wheat else grass(ry, seed=seed))
    b += pathway(640, 760, ry + 20, "#d8c8a0")
    return b


def b4_icon_corner(x, y):
    return rect(x, y, 80, 110, "#3a2412", 4) + rect(x + 8, y + 8, 64, 94, "#b88a3a", 3) + circ(x + 40, y + 40, 18, "#e8c870") + glow(x + 40, y + 120, 90, "#ff6a40", .45) + circ(x + 40, y + 126, 6, "#ff7a50")


# ------------------------------------------------------------------ chapter XVI
def b4_desk_diary():
    b = wallroom("#9a8e70", "#8a7e60", seed=41, rugcol="#5a2a3c", wx=1110, curtain="#6a3040")
    b += table(880, 600, 460, 200, "#7a5a3a") + b4_vase(1040, 598, 1.2) + b4_notebook(820, 596) + books(700, 600, 3)
    b += elena(580, 850, 1.5, 1, sit=True, seat="#4a2e1c", tilt=6, arm=[(40, 40), (110, 50)], arm2=[(-4, 60), (30, 70)])
    return b


def b4_window_birds():
    b = wallroom("#9a8e70", "#8a7e60", seed=42, rugcol="#5a2a3c", wx=1060, curtain="#6a3040")
    b += rect(1060, 100, 300, 360, "#bcd2e6") + vgrad(1060, 100, 300, 300, "#8cb8e0", "#e4eef2") + ell(1180, 420, 120, 36, "#4c5e50") + ell(1300, 430, 90, 30, "#3d5044")
    b += b4_birds([(1110, 170, 1.4), (1190, 230, 1.0), (1260, 150, 1.2), (1300, 270, 0.8)], "#2a2a34", 4)
    b += line(1210, 100, 1210, 460, "#2a1a14", 10) + line(1060, 220, 1360, 220, "#2a1a14", 8)
    b += elena(850, 860, 1.7, 1, arm=[(20, 70), (80, 60)], tilt=-6)
    return b


def b4_night_prayer():
    b = wallroom("#6a6048", "#5c523c", lit=True, night=True, seed=43, rugcol="#3a2030", curtain="#4a2a38", wx=1180)
    b += b4_icon_corner(300, 220) + table(780, 600, 300, 160, "#6a4a2c") + candle(780, 596, 1.1) + books(840, 600, 2)
    b += elena(520, 850, 1.6, 1, sit=True, seat="#4a2e1c", tilt=10, arm=[(30, 70), (70, 100)], arm2=[(20, 70), (60, 104)])
    b += glow(560, 600, 520, "#ffc873", .22)
    return b


def b4_beggar_lane():
    b = b4_road("day", 44) + tree(250, 640, 470, seed=45) + tree(1470, 620, 430, seed=46)
    b += fence(900, 1250, 600)
    b += elena(560, 870, 1.6, 1, arm=[(26, 60), (84, 60)])
    b += peasantwoman(1000, 880, 1.5, -1, dress="#6a5a48", arm=[(-30, 50), (-80, 60)], arm2=[(10, 70), (30, 120)])
    b += line(1100, 880, 1112, 560, "#4a3a28", 8)
    return b


def b4_garden_talk():
    b = garden_alley("day", seed=47, bench=True)
    b += insarov(640, 880, 1.65, 1, arm=[(20, 60), (50, 70)]) + elena(930, 870, 1.6, -1, arm=[(-14, 60), (-30, 100)])
    b += "".join(circ(x, y, 7, c) for x, y, c in ((300, 840, "#f4efe2"), (340, 860, "#f0c0cc"), (1320, 850, "#f4efe2")))
    return b


def b4_terrace_dusk():
    b = terrace_bg("dusk", seed=48)
    b += rect(0, 700, W, 30, "#e0d8c4") + rect(0, 730, W, 20, "#c8bfa8")
    b += elena(700, 860, 1.6, 1, sit=True, seat="#e8e0cc", tilt=8, arm=[(30, 60), (50, 100)], arm2=[(10, 60), (30, 96)])
    b += glow(1100, 400, 520, "#f6c070", .3) + b4_birds([(1000, 200, 1.0), (1090, 160, 0.8), (1200, 230, 1.1)], "#3a2a40", 3)
    return b


def b4_river_dusk():
    b = pond_bg("dusk", seed=49)
    b += "".join(ell(1000, 610 + i * 18, 40 + i * 36, 8 + i * 6, "none", 'stroke="#d8e4ea" stroke-width="3" opacity=".55"') for i in range(3))
    b += "".join(line(x, 720, x + 8, 640, "#4a5a30", 4) for x in range(1300, 1560, 28))
    b += tarantass(1360, 800, .75, -1)
    b += insarov(520, 880, 1.75, 1, arm=[(14, 70), (24, 108)], arm2=[(-6, 70), (4, 110)], tilt=-4)
    b += elena(920, 880, 1.6, -1, arm=[(-14, 60), (-26, 98)])
    return b


def b4_night_window():
    b = wallroom("#5a5040", "#4c4234", lit=False, night=True, seed=50, rugcol="#3a2030", curtain="#3a2a38", wx=900)
    b += moon(1180, 190, 46) + circ(1130, 230, 3, "#f4ecd0") + lamp(420, 640, .8, "#c8603c", halo=True) + table(420, 640, 240, 140, "#5a4a3a") + b4_notebook(420, 628)
    b += elena(760, 880, 1.7, 1, arm=[(20, 70), (40, 62)], arm2=[(0, 50), (24, 40)], tilt=-5)
    return b


# ------------------------------------------------------------------ chapter XVII
def b4_bersenev_room():
    b = study(False, 51)
    b += g(rect(-60, -50, 120, 50, "#6a4a2a", 6) + rect(-60, -38, 120, 6, "#3a2412") + rect(-8, -34, 16, 14, "#c79a4a"), 300, 880, 1.2)
    b += insarov(680, 860, 1.55, 1, sit=True, seat="#4a2e1c", arm=[(30, 40), (80, 50)], arm2=[(-4, 60), (26, 70)])
    b += bersenev(1120, 880, 1.6, -1, arm=[(-30, 50), (-70, 20)], arm2=[(30, 50), (60, 20)], tilt=-4)
    b += rect(560, 540, 280, 14, "#4a2e1c") + g(rect(0, 0, 18, 100, "#4a2e1c"), 570, 550) + g(rect(0, 0, 18, 100, "#4a2e1c"), 810, 550)
    return b


def b4_terrace_talk():
    b = terrace_bg("day", seed=52)
    b += bersenev(640, 880, 1.65, 1, arm=[(26, 60), (70, 78)], arm2=[(0, 60), (20, 100)], tilt=-4)
    b += elena(900, 880, 1.6, -1, arm=[(-30, 54), (-72, 76)], tilt=14)
    return b


def b4_bersenev_walk():
    b = b4_road("dusk", 53, 520) + tree(1380, 640, 500, seed=54) + g(manor(0, 0, 1.0, lit=True), 1150, 560, .45)
    b += bersenev(780, 880, 1.65, 1, tilt=9, arm=[(-4, 70), (-2, 110)], arm2=[(4, 70), (6, 112)])
    return b


def b4_visitor_room():
    b = wallroom("#9a8e70", "#8a7e60", lit=False, seed=55, rugcol="#5a2a3c", wx=1150, curtain="#6a3040")
    b += g(sofa(0, 0, 400, "#5a2e34"), 470, 790, 1.4)
    b += anna(400, 857, 1.4, 1, sit=True, arm=[(26, 60), (80, 80)], arm2=[(8, 60), (30, 90)])
    b += woman(640, 857, 1.4, -1, dress="#4a4a58", hair="#6a5a4a", style="bun", sit=True, wide=1.2, arm=[(26, 60), (70, 84)])
    b += rect(650, 660, 56, 40, "#c04050", 8, op(".0"))
    b += insarov(1330, 880, 1.65, -1, arm=[(-20, 70), (-34, 102)], tilt=8)
    b += elena(1090, 870, 1.6, 1, arm=[(10, 60), (30, 96)], tilt=-4)
    return b


def b4_night_bed():
    b = wall("#5a5040", "#4c4234", "#2a1c18", 640) + window(180, 120, 300, 380, ("#0e1230", "#2a2c58"), rain=False, seed=56, curtain="#3a2a38", garden=False)
    b += moon(360, 230, 40) + b4_birds([], "#000") + rug(700, 830, 560, "#3a2030")
    b += bed(1180, 860, 1.5, quilt="#5a3040", sheet="#d8d0c0") + glow(300, 330, 500, "#8aa0d8", .2)
    b += elena(760, 850, 1.5, 1, sit=True, seat="#4a2e1c", tilt=12, arm=[(36, 66), (60, 100)], arm2=[(24, 66), (50, 104)])
    return b


def b4_dressing_mirror():
    b = wallroom("#a89c80", "#988c70", seed=57, rugcol="#5a2a3c", wx=300, curtain="#8a5060")
    b += g(ell(0, 0, 80, 110, "#f0ece0", 'stroke="#7a5a3a" stroke-width="14"') + path("M-40 -50 L-10 -80 M-50 -10 L0 -80", "none", "#ffffff", 6, op(".5")), 1020, 440, 1.5)
    b += rect(780, 650, 420, 24, "#7a5a3a", 6) + rect(800, 674, 20, 190, "#5a3a22") + rect(1160, 674, 20, 190, "#5a3a22") + circ(920, 636, 16, "#c8a0b0") + rect(1060, 632, 80, 18, "#c79a4a", 4)
    b += g(rect(-3, 0, 6, 60, "#3a2a1c") + circ(0, 80, 40, "#f8f4ea", 'stroke="#3a2a1c" stroke-width="6"') + line(0, 80, 10, 54, "#17121a", 4) + line(0, 80, 20, 90, "#17121a", 4), 1380, 120, 1.2)
    b += elena(640, 880, 1.6, 1, sit=True, seat="#4a2e1c", dress="#aab6c8", tilt=6, arm=[(30, 70), (100, 50)], arm2=[(0, 70), (-10, 110)])
    return b


def b4_night_bed_again():
    return b4_night_bed()


# ------------------------------------------------------------------ chapter XVIII
def b4_rain_streaks(seed, n, o=.45):
    return rain(seed, n, o, "#dfe7f0")


def b4_storm_road():
    b = sky("storm") + clouds(60, 7, 40, 300, "#222a34", .7) + hill(520, "#4a5a48", 61, 20) + grass(540, ("#4a6a40", "#2a4228"), 62, 60)
    b += pathway(660, 800, 560, "#8a7e62")
    b += tree(180, 640, 520, seed=63, leaf=("#2e4a2a", "#3a5a30", "#264022")) + tree(1450, 660, 560, seed=64, leaf=("#2e4a2a", "#3a5a30", "#264022"))
    b += path("M1160 90 L1100 250 L1150 250 L1070 440", "none", "#f6f0b0", 8) + glow(1100, 260, 220, "#f6f0b0", .3)
    b += g(rect(-40, -60, 80, 60, "#a89c80") + path("M-52 -58 L0 -100 L52 -58 Z", "#5a4030") + rect(-10, -34, 20, 34, "#2a2018"), 1160, 590, 1.1)
    b += elena(620, 890, 1.7, 1, tilt=10, arm=[(18, 60), (30, 100)], arm2=[(-16, 60), (-30, 96)])
    b += b4_rain_streaks(65, 160, .5) + path("M420 600 q-50 20 -120 10 M440 660 q-60 6 -110 30", "none", "#dfe7f0", 5, op(".4"))
    return b


def b4_chapel(mode="rain", ax=1100, aw=420):
    b = ""
    out_top, out_bot = ("#3a404c", "#6a727c") if mode == "rain" else ("#8aa0b0", "#e8e0c0")
    b += vgrad(0, 0, W, 640, out_top, out_bot) + hill(560, "#5a7a50", 71, 14) + rect(0, 600, W, 300, "#4e6a44")
    if mode == "sun":
        b += glow(ax + aw / 2 + 120, 250, 380, "#fff0b0", .7) + "".join(path(f"M{ax - 80 + i * 14} 640 C{ax - 80 + i * 14} {150 + i * 8} {ax + aw + 200 - i * 14} {150 + i * 8} {ax + aw + 200 - i * 14} 640", "none", c, 12, op(".35"))
                                                                         for i, c in enumerate(("#d86a6a", "#e8b060", "#e8e070", "#80c880", "#80a0e0")))
    b += b4_rain_streaks(72, 230 if mode == "rain" else 70, .6 if mode == "rain" else .3)
    # wall with an arched opening
    arch = f"M{ax} 780 L{ax} 360 Q{ax} 150 {ax + aw / 2} 150 Q{ax + aw} 150 {ax + aw} 360 L{ax + aw} 780 Z"
    b += path(f"M-40 -40 L{W + 40} -40 L{W + 40} 800 L-40 800 Z " + arch, "#5e5a52", e='fill-rule="evenodd"')
    b += "".join(line(x, y, x + 90, y, "#47433c", 3) for y in range(60, 780, 60) for x in range(-40 + (y // 60 % 2) * 45, W, 180) if not (ax - 60 < x < ax + aw))
    b += path(f"M{ax - 14} 790 L{ax - 14} 360 Q{ax - 14} 138 {ax + aw / 2} 138 Q{ax + aw + 14} 138 {ax + aw + 14} 360 L{ax + aw + 14} 790", "none", "#3a362f", 14)
    b += rect(0, 0, W, 90, "#2a2218") + path("M0 90 L400 90 L300 150 L0 150 Z", "#2a2218", e=op(".5")) + rect(0, 780, W, 120, "#3a322a") + rect(0, 770, W, 14, "#4a4034")
    b += g(rect(-120, -90, 240, 90, "#7a766c") + ell(0, -90, 120, 26, "#3a362f") + ell(0, -92, 90, 16, "#0c1014"), 300, 800, 1.1)
    b += b4_icon_corner(560, 260)
    return b


def b4_chapel_beggar():
    b = b4_chapel("rain", 1120, 400)
    b += rect(150, 740, 360, 26, "#5a3e2a") + rect(160, 766, 18, 60, "#4a3220") + rect(480, 766, 18, 60, "#4a3220")
    b += peasantwoman(380, 846, 1.45, 1, sit=True, dress="#6a5a48", arm=[(26, 60), (90, 72)], arm2=[(0, 70), (10, 110)])
    b += elena(860, 880, 1.7, 1, arm=[(20, 70), (40, 106)], arm2=[(-10, 70), (-14, 108)], tilt=6)
    return b


def b4_chapel_talk():
    b = b4_chapel("sun", 1060, 440)
    b += insarov(1280, 880, 1.75, -1, coat="#3a3a42", arm=[(-24, 70), (-36, 104)], arm2=[(12, 70), (20, 110)])
    b += elena(620, 880, 1.7, 1, arm=[(18, 70), (30, 104)], arm2=[(-8, 70), (-6, 108)], tilt=-5)
    return b


def b4_chapel_embrace():
    b = b4_chapel("sun", 520, 560)
    b += insarov(740, 890, 1.95, 1, arm=[(26, 50), (82, 18)], arm2=[(20, 60), (62, 36)], tilt=-6)
    b += elena(900, 890, 1.9, -1, arm=[(-4, 40), (-40, 10)], arm2=[(-10, 54), (-50, 40)], tilt=-14)
    return b


# ------------------------------------------------------------------ chapter XIX
def b4_dacha_uvar():
    b = wallroom("#a89e80", "#988e70", seed=81, rugcol="#5a2a3c", wx=1150, curtain="#7a5a3a")
    b += g(rect(-60, -30, 120, 30, "#8a6a4a", 6), 400, 700) if False else ""
    b += chair(1050, 880, 1.5, "#4a2e1c", -1)
    b += uvar(1010, 880, 1.55, -1, sit=True, arm=[(-30, 50), (-76, 66)], arm2=[(-4, 60), (-30, 100)])
    b += elena(720, 890, 1.7, 1, tilt=-8, arm=[(30, 40), (100, 12)], arm2=[(-8, 64), (-20, 104)])
    b += g(path("M-30 0 C-34 -34 -20 -60 0 -60 C28 -60 34 -30 30 0 Z", "#6a5a78") + rect(-4, -66, 8, 12, "#c8b0a0"), 520, 780, .0001) if False else ""
    b += g(ell(0, 0, 54, 12, "#e8d8a0") + path("M-26 -2 Q0 -50 26 -2 Z", "#e8d8a0") + path("M-26 -8 L26 -8", "none", "#c0405a", 5), 520, 830, .9)
    return b


def b4_elena_happy():
    b = wallroom("#b0a488", "#a09478", seed=82, rugcol="#6a3a4a", wx=250, curtain="#9a6a7a")
    b += glow(420, 360, 520, "#ffd890", .35) + b4_vase(1100, 650, 1.4) + table(1100, 650, 260, 130, "#8a6a4a")
    b += chair(740, 860, 1.5, "#4a2e1c") if False else ""
    b += elena(760, 870, 1.7, -1, sit=True, seat="#4a2e1c", tilt=-8, arm=[(-20, 70), (-60, 64)], arm2=[(10, 70), (30, 100)])
    b += b4_birds([(330, 220, 1.0)], "#2a2a34", 3)
    return b


def b4_tea_evening():
    b = wallroom("#9a8e70", "#8a7e60", lit=True, night=True, seed=83, rugcol="#5a2a3c", wx=1250, curtain="#6a3040")
    b += table(1000, 640, 380, 170, "#e9e2d0") + samovar(1060, 628, 1.0) + cup(920, 626) + cup(960, 630, .9) + lamp(840, 626, .85, "#e0a04a", halo=True)
    b += anna(1260, 880, 1.45, -1, sit=True, seat="#5a2e34", tilt=10, arm=[(-20, 60), (-40, 80)])
    b += g(sofa(0, 0, 360, "#4a3a54"), 470, 800, 1.2) + elena(440, 880, 1.5, 1, sit=True, tilt=12, arm=[(20, 60), (50, 90)], arm2=[(0, 60), (20, 90)])
    b += shubin(160, 880, 1.6, 1, arm=[(30, 50), (90, 10)])
    b += bersenev(700, 880, 1.65, -1, arm=[(-30, 40), (-70, 10)])
    return b


def b4_threshold():
    b = wall("#7a6e54", "#6a5e44", "#2e1e18", 700)
    b += rect(560, 160, 460, 560, "#241a14") + rect(580, 180, 420, 540, "#0e0a0c") + glow(800, 480, 400, "#ffc873", .15)
    b += rect(1160, 320, 100, 340, "#9aa4ac", 0) if False else ""
    b += lamp(1320, 560, .7, "#e0a04a", halo=True) + table(1320, 560, 200, 120, "#6a4a2c")
    b += elena(1030, 880, 1.7, -1, arm=[(-4, 60), (-30, 40)], tilt=6)
    b += shubin(720, 880, 1.7, 1, arm=[(20, 70), (36, 106)], tilt=-8)
    return b


# ------------------------------------------------------------------ chapter XX
def b4_head_plaster(x, y, s=1.0, kind="insarov", flip=1):
    b = rect(-16, -34, 32, 40, PLASTER2, 6)
    if kind == "insarov":
        b += ell(0, -78, 38, 48, PLASTER) + path("M-40 -78 C-46 -126 30 -134 38 -88 C20 -100 -10 -96 -24 -70 Z", PLASTER2) + path("M30 -80 L48 -58 L30 -54 Z", PLASTER2) + path("M-6 -96 L26 -96", "none", "#8a8270", 5) + path("M2 -50 L24 -50", "none", "#8a8270", 4)
        b += path("M-22 -60 C-14 -30 18 -30 30 -58", "none", PLASTER2, 12)
    elif kind == "anushka":
        b += ell(0, -72, 42, 40, PLASTER) + path("M-38 -76 C-30 -122 32 -120 40 -80 C20 -92 -16 -92 -28 -66 Z", PLASTER2) + path("M30 -76 L44 -88 L36 -62 Z", PLASTER2) + ell(10, -62, 20, 8, "#b8b09a", op(".6")) + path("M4 -50 Q20 -44 34 -52", "none", "#8a8270", 5)
    else:
        b += ell(0, -86, 30, 50, PLASTER) + path("M-30 -92 C-30 -134 28 -134 30 -94 C16 -104 -14 -102 -22 -80 Z", PLASTER2) + "".join(line(-26 + i * 8, -126, -34 + i * 9, -80, PLASTER2, 3) for i in range(4)) + path("M24 -84 L46 -60 L24 -60 Z", PLASTER2) + path("M-14 -62 C-6 -50 10 -50 18 -64", "none", "#8a8270", 5) + ell(-10, -86, 6, 4, "#a8a08a")
    return g(b, x, y, s, flip)


def b4_ram(x, y, s=1.0):
    b = rect(-34, -10, 16, 60, PLASTER2) + rect(14, -10, 16, 60, PLASTER2) + ell(-4, -66, 52, 66, PLASTER) + path("M30 -90 L74 -70 L70 -30 L36 -40 Z", PLASTER2)
    b += ell(50, -140, 30, 34, PLASTER) + path("M30 -150 C0 -190 -20 -140 6 -118 C-10 -140 10 -160 30 -150 Z", PLASTER2, e=op(.9)) + path("M52 -164 C80 -200 110 -170 92 -140 C96 -166 76 -176 60 -150", PLASTER2)
    b += path("M40 -120 C34 -96 50 -90 64 -112 Z", PLASTER2) + circ(62, -146, 3, "#6a6250") + path("M66 -112 Q84 -108 78 -88", "none", PLASTER2, 10)
    b += path("M50 -70 L96 -96 L100 -80", "none", PLASTER, 16) + path("M14 -100 L-30 -140", "none", PLASTER2, 0)
    return g(b, x, y, s)


def b4_pedestal(x, y, s=1.0, h=190):
    return g(rect(-110, -h, 220, h, "#8a6a46") + rect(-126, -h - 18, 252, 20, "#a4825a", 4) + rect(-126, -14, 252, 14, "#6a4a30"), x, y, s)


def b4_studio():
    b = wall("#b8ae98", "#a89e88", "#5a4630", 690)
    b += window(100, 90, 330, 400, ("#cfd8dc", "#f2f2ea"), rain=False, seed=91, curtain=None, garden=False) + glow(270, 300, 500, "#f6f0d8", .3)
    b += "".join(rect(1000, y, 560, 16, "#6a4a2c") for y in (260, 460)) + rect(990, 260, 14, 440, "#6a4a2c")
    for i, k in enumerate(("insarov", "anushka", "x", "insarov")):
        b += b4_head_plaster(1060 + i * 130, 460, .75, k if k != "x" else "anushka")
    for i in range(4):
        b += g(path("M-30 0 C-34 -60 -20 -110 0 -112 C24 -110 36 -60 30 0 Z", "#9a9488") + path("M-20 -50 L-14 -10 M0 -70 L4 -20 M18 -40 L22 -6", "none", "#7a7468", 4), 1070 + i * 140, 260, 1.0)
    b += g(rect(-20, -40, 40, 40, "#6a4a2a") + ell(0, -40, 20, 6, "#2a1c12") + path("M-30 -80 C-30 -150 30 -150 30 -80", "none", "#7a7a80", 0), 1380, 880, 1.0)
    b += g(rect(-60, -50, 120, 50, "#7a5a3a", 6) + ell(0, -50, 60, 12, "#5a8aa0"), 260, 860, 1.1)
    return b


def b4_studio_enter():
    b = b4_studio()
    b += shubin(900, 880, 1.65, -1, arm=[(-30, 50), (-70, 20)], arm2=[(10, 70), (20, 108)])
    b += bersenev(500, 880, 1.7, 1, arm=[(26, 60), (60, 40)], tilt=-5)
    return b


def b4_studio_bust():
    b = b4_studio() + b4_pedestal(800, 860, 1.4, 190) + b4_head_plaster(800, 562, 2.2, "insarov")
    b += shubin(1120, 880, 1.65, -1, arm=[(-30, 50), (-70, 20)], arm2=[(-10, 60), (-20, 100)])
    b += bersenev(500, 880, 1.7, 1, arm=[(24, 50), (60, 14)], tilt=-5)
    return b


def b4_studio_ram():
    b = b4_studio() + b4_pedestal(800, 860, 1.4, 190) + b4_ram(800, 491, 1.55)
    b += shubin(1140, 880, 1.65, -1, arm=[(-30, 50), (-90, 0)], arm2=[(-8, 70), (-4, 110)])
    b += bersenev(480, 880, 1.7, 1, tilt=-12, arm=[(30, 40), (60, 50)], arm2=[(0, 70), (20, 70)])
    return b


def b4_studio_pair():
    b = b4_studio() + b4_pedestal(800, 860, 1.4, 190) + b4_head_plaster(765, 556, 1.9, "anushka") + b4_head_plaster(838, 556, 1.9, "shubin", -1)
    b += shubin(1140, 880, 1.65, -1, arm=[(-30, 50), (-60, 30)], arm2=[(-8, 70), (-4, 110)])
    b += bersenev(450, 880, 1.7, -1, tilt=-6, arm=[(-20, 50), (-60, 24)], arm2=[(0, 60), (10, 100)])
    return b


# ------------------------------------------------------------------ export
S = lambda part, para, name, fn: (part, para, name, fn)

SCENES_4 = [
    ("XVI", 1, "401_diary_desk", b4_desk_diary),
    ("XVI", 3, "402_window_birds", b4_window_birds),
    ("XVI", 5, "403_night_prayer", b4_night_prayer),
    ("XVI", 6, "404_beggar_lane", b4_beggar_lane),
    ("XVI", 12, "405_garden_talk", b4_garden_talk),
    ("XVI", 13, "406_terrace_dusk", b4_terrace_dusk),
    ("XVI", 24, "407_river_dusk", b4_river_dusk),
    ("XVI", 26, "408_night_window", b4_night_window),
    ("XVII", 1, "409_bersenev_room", b4_bersenev_room),
    ("XVII", 10, "410_terrace_talk", b4_terrace_talk),
    ("XVII", 28, "411_bersenev_walk", b4_bersenev_walk),
    ("XVII", 30, "412_visitor_room", b4_visitor_room),
    ("XVII", 39, "413_night_bed", b4_night_bed),
    ("XVII", 40, "414_dressing_mirror", b4_dressing_mirror),
    ("XVII", 41, "413_night_bed", b4_night_bed),
    ("XVIII", 1, "415_storm_road", b4_storm_road),
    ("XVIII", 2, "416_chapel_beggar", b4_chapel_beggar),
    ("XVIII", 16, "417_chapel_talk", b4_chapel_talk),
    ("XVIII", 53, "418_chapel_embrace", b4_chapel_embrace),
    ("XIX", 1, "419_dacha_uvar", b4_dacha_uvar),
    ("XIX", 8, "420_elena_happy", b4_elena_happy),
    ("XIX", 9, "421_tea_evening", b4_tea_evening),
    ("XIX", 12, "422_threshold", b4_threshold),
    ("XX", 1, "423_studio_enter", b4_studio_enter),
    ("XX", 7, "424_studio_bust", b4_studio_bust),
    ("XX", 12, "425_studio_ram", b4_studio_ram),
    ("XX", 17, "426_studio_pair", b4_studio_pair),
]

PART_ART_4 = {"XVI": "402_window_birds", "XVII": "410_terrace_talk", "XVIII": "415_storm_road", "XIX": "420_elena_happy", "XX": "423_studio_enter"}

FIGURES_4 = [
    {"part": "XVI", "after": 6, "art": "404_beggar_lane", "caption": "Elena gives a copper to a beggar woman, who asks why she is so sad.", "caption_ru": "Елена подаёт нищей, и та спрашивает, отчего она так печальна."},
    {"part": "XVI", "after": 24, "art": "407_river_dusk", "caption": "Insarov by the water, stern after the quarrel on the outing.", "caption_ru": "Инсаров у воды, суровый после ссоры на прогулке."},
    {"part": "XVII", "after": 8, "art": "409_bersenev_room", "caption": "Insarov tells Bersenev that he is leaving for Moscow.", "caption_ru": "Инсаров сообщает Берсеневу, что уезжает в Москву."},
    {"part": "XVII", "after": 40, "art": "414_dressing_mirror", "caption": "Elena waits, half-dressed before her mirror, for eleven o'clock.", "caption_ru": "Елена, не одевшись, ждёт перед зеркалом одиннадцати часов."},
    {"part": "XVIII", "after": 11, "art": "416_chapel_beggar", "caption": "In the ruined chapel the old beggar woman guesses Elena's secret.", "caption_ru": "В ветхой часовне старая нищая угадывает тайну Елены."},
    {"part": "XVIII", "after": 55, "art": "418_chapel_embrace", "caption": "Elena and Insarov, in the chapel after the storm.", "caption_ru": "Елена и Инсаров в часовне после грозы."},
    {"part": "XIX", "after": 9, "art": "421_tea_evening", "caption": "Evening tea at the Stakhovs'; Shubin watches Elena.", "caption_ru": "Вечерний чай у Стаховых; Шубин наблюдает за Еленой."},
    {"part": "XX", "after": 12, "art": "425_studio_ram", "caption": "Shubin's caricature of Insarov as a ram.", "caption_ru": "Карикатура Шубина: Инсаров в виде барана."},
]

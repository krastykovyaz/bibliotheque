"""Pictures of the foreword and of The Shot."""
from cast import *


def neighbour_letter():
    b = room("#6a5c48", "#5e5040", 650, sky=("#a8a0b8", "#e8d8c0"), seed=11, curtain="#5a3a3a")
    b += rug(760, 840, 560, "#4a3040") + desk(760, 590, 540) + chair(690, 780, 1.15)
    b += neighbour(730, 800, 1.35, -1, sit=True, arm=[(30, 70), (60, 50)], arm2=[(20, 80), (50, 70)]) + notebook(780, 592, 1.0) + candle(960, 590, .9)
    b += bookshelf(1430, 700) + stove(190, 700, 1.1, False) + "".join(rect(1020 + i * 14, 560 - i * 4, 70, 10, "#efe6d2", 2) for i in range(5))
    return b


def ledgers_snoring():
    b = room("#7a6a50", "#6c5c44", 650, sky=("#c0cad0", "#e8e4d4"), seed=12, curtain="#6a4a3a", x=1050, w=360)
    b += rug(700, 840, 640, "#5a3a30") + table(700, 600, 640, 170, "#d8c9a8")
    b += "".join(rect(480 + i * 120, 580 - i * 4, 90, 14, c, 2) for i, c in enumerate(("#6a2a2a", "#2a3a5a", "#5a5a2a"))) + rect(560, 560, 150, 20, "#efe6d2", 2)
    b += belkin(1000, 880, 1.5, -1, sit=True, seat="#4a2e1c", tilt=-14, arm=[(20, 50), (30, 90)])
    b += "".join(f'<text x="{1060 + i * 46}" y="{380 - i * 54}" font-size="{38 + i * 10}" font-family="Lora,serif" fill="#f4efe2" opacity=".85">z</text>' for i in range(3))
    b += neighbour(330, 880, 1.5, 1, arm=[(40, 20), (90, 0)]) + bailiff(560, 880, 1.35, 1, arm=[(10, 60), (-10, 100)], tilt=4)
    b += "".join(circ(300 + i * 28, 820 + (i % 2) * 12, 9, "#8a5a2a") for i in range(5))
    return b


def manuscripts_windows():
    b = vgrad(0, 0, W, 520, "#8a96ae", "#d6dce6") + snow_ground(520) + snowfall(121, 80, .8)
    b += rect(300, 280, 1000, 360, "#8a6a46") + path("M260 284 L800 120 L1340 284 Z", "#e6ecf4") + rect(260, 276, 1080, 14, "#d0d8e4")
    for x in (360, 700, 1040):
        b += rect(x, 350, 220, 180, "#2a1a14", 4) + rect(x + 10, 360, 200, 160, "#f0e8d2") + "".join(line(x + 20, 380 + k * 18, x + 190, 380 + k * 18, "#5a4a3a", 2) for k in range(8)) + line(x + 110, 360, x + 110, 520, "#2a1a14", 6) + line(x + 10, 440, x + 210, 440, "#2a1a14", 6)
    b += rect(800, 560, 80, 80, "#4a3024") + housekeeper(1450, 880, 1.45, -1, arm=[(-30, 50), (-50, 30)]) + tree(150, 640, 380, trunk="#3a2a20", leaf=("#e0e8ee", "#d0dae4", "#c4d0dc"), seed=122)
    b += "".join(path(f"M{560 + k * 90} {330 - k * 16} q10 -24 22 -10 q12 -14 24 6", "none", "#f4efe2", 2, op(.6)) for k in range(3))
    return b


def silvio_wall():
    b = rect(0, 0, W, 660, "#a89878") + rect(0, 660, W, 240, "#4a3a2c") + rect(0, 640, W, 24, "#3a2c20")
    b += bullet_holes(60, 80, 1540, 620, 190, 131)
    b += rect(980, 120, 480, 280, "#3a2216", 6) + "".join(rect(1010 + k * 110, 150 + (k % 2) * 4, 76, 230, "#241810", 4) + rect(1030 + k * 110, 170, 36, 120, "#6a6a76") for k in range(4))
    b += table(560, 640, 620, 190, "#6a4a2a") + "".join(pistol(380 + k * 130, 628 - k * 3, 1.0, 1) for k in range(3)) + candle(860, 630, 1.0) + bottle_set(1030, 640)
    b += silvio(1170, 890, 1.65, -1, arm=[(-20, 70), (-40, 60)]) + glow(800, 420, 600, "#ffc873", .25)
    return b


def bottle_set(x, y):
    return "".join(rect(x + k * 26, y - 70 + (k % 2) * 10, 18, 70 - (k % 2) * 10, c, 4) + rect(x + k * 26 + 4, y - 86 + (k % 2) * 10, 10, 16, c) for k, c in enumerate(("#2a5a3a", "#3a6a4a", "#2a5a3a")))


def faro_candlestick():
    b = room("#6a5040", "#5c4434", 640, window_=False) + glow(800, 480, 640, "#ffc873", .4) + frame(180, 140, 190, 140, "#4a4a5a") + frame(1250, 160, 150, 120)
    b += table(800, 610, 840, 190, "#2a4a3a") + candle(800, 600, 1.1) + "".join(rect(560 + k * 40, 590 - k * 2, 26, 36, "#f4efe2", 3, f'transform="rotate({k * 9 - 20} {573 + k * 40} 610)"') for k in range(5))
    b += "".join(circ(1000 + k * 22, 596 - (k % 2) * 6, 11, "#e8c04a") for k in range(7))
    b += silvio(800, 700, 1.25, 1, sit=True, arm=[(20, 70), (40, 60)])
    for k, (x, fl) in enumerate(((340, 1), (500, 1), (1100, -1), (1270, -1))):
        b += officer(x, 790 + (k % 2) * 40, 1.25, fl, coat=["#2f4468", "#3a4a58", "#2f4468", "#4a3a58"][k], arm=[(10, 60), (20, 90)])
    b += rival(1400, 880, 1.45, -1, arm=[(10, -30), (-10, -90)], tilt=10) + g(candlestick(0, 0, 1.0), 1170, 500, 1.4) + path("M1210 480 q-60 4 -110 30", "none", "#f4efe2", 3, op(.4))
    return b


def ace_on_the_gate():
    b = vgrad(0, 0, W, 460, "#9ab8d4", "#e4e6d4") + hill(440, "#8a9a62", 141, 16) + vgrad(0, 440, W, 460, "#8a7a56", "#4a3c2a")
    b += rect(560, 220, 440, 500, "#6a4a2c") + "".join(rect(560 + k * 55, 220, 6, 500, "#4a3220") for k in range(1, 8)) + rect(540, 200, 480, 26, "#4a3220") + rect(560, 460, 440, 14, "#4a3220")
    b += rect(740, 320, 70, 100, "#f4efe2", 4) + "".join(circ(775 + dx, 370 + dy, 5, "#1a120e") for dx, dy in ((0, 0), (-4, 3), (3, -3), (-2, 6), (5, 4))) + path("M763 340 L775 326 L787 340 Z", "#a82a2a") + circ(775, 372, 13, "#a82a2a")
    b += silvio(1180, 880, 1.7, -1, arm=[(-50, 40), (-120, 20)]) + pistol(1070, 676, 1.1, -1)
    b += "".join(officer(180 + k * 150, 880 - (k % 2) * 20, 1.25, 1, coat=["#2f4468", "#3a4a58", "#4a3a58"][k]) for k in range(3))
    b += tufts(142, 760, 890, 70, "#4a5a30")
    return b


def post_day():
    b = room("#8a7a5e", "#7a6a50", 650, sky=("#b8c8d8", "#ece6d0"), seed=15, curtain="#5a4a3a", x=1150, w=320)
    b += rect(200, 540, 1000, 24, "#4a2e1c", 4) + rect(240, 564, 20, 120, "#4a2e1c") + rect(1100, 564, 20, 120, "#4a2e1c") + "".join(rect(300 + k * 130, 520 - k % 2 * 4, 80, 20, "#efe6d2", 2) for k in range(5))
    for k, x in enumerate((260, 420, 640, 800, 960)):
        b += officer(x, 880 - (k % 2) * 30, 1.3, 1 if k < 3 else -1, coat=["#2f4468", "#3a4a58", "#4a3a58", "#2f4468", "#3a4a58"][k], arm=[(20, 50), (36, 70)])
    b += silvio(1280, 890, 1.55, -1, arm=[(-30, 50), (-60, 30)]) + rect(1150, 590, 60, 78, "#f4efe2", 3, 'transform="rotate(-12 1180 630)"') + glow(1190, 610, 160, "#ffe08a", .5)
    return b


def night_pipes():
    b = wall("#8a7a5e", "#7a6a50", "#3a2a1e", 650) + bullet_holes(60, 100, 1540, 600, 120, 153) + glow(800, 500, 640, "#ffc873", .35)
    b += table(800, 640, 520, 170, "#6a4a2a") + lamp(800, 630, 1.1, "#c8603c") + "".join(path(f"M{630 + k * 40} {470 - k * 60} q30 -40 -10 -80 q-30 -50 20 -90", "none", "#d8d0c0", 18, op(.18)) for k in range(2))
    b += silvio(1150, 880, 1.6, -1, sit=True, seat="#3a2216", arm=[(-30, 60), (-70, 30)]) + officer(430, 880, 1.5, 1, sit=True, seat="#3a2216", arm=[(30, 60), (70, 30)])
    b += rect(1330, 620, 100, 140, "#3a2216", 4) + g(path("M0 0 L50 0 L40 -40 L10 -40 Z", "#a82a2a") + rect(-6, -48, 62, 10, "#e8c04a", 3), 1380, 630, 1.1)
    return b


def ball_slap():
    b = vgrad(0, 0, W, 900, "#3a2a4a", "#6a4a3a") + rect(0, 650, W, 250, "#8a6a44") + "".join(line(0, 650 + k * 40, W, 650 + k * 40, "#6a4a2c", 3) for k in range(7))
    b += "".join(rect(60 + k * 300, 120, 140, 400, "#e4c880", 4) + rect(70 + k * 300, 130, 120, 380, "#2a2a52") for k in range(5))
    for x in (400, 1200):
        b += line(x, 0, x, 240, "#c8a040", 4) + glow(x, 260, 300, "#ffe0a0", .5) + "".join(circ(x + k * 22 - 44, 250 + abs(k - 2) * 8, 9, "#ffe08a") for k in range(5))
    b += silvio(520, 890, 1.65, 1, coat="#2a4a6a", arm=[(20, 50), (30, 80)], tilt=-8) + rival(850, 890, 1.65, -1, arm=[(-20, -30), (-60, -50)])
    b += "".join(countess(1100 + k * 150, 880, 1.45, -1, dress=c, tilt=-10 - k * 4, arm=[(10, 40), (20, 70)]) for k, c in enumerate(("#c85a7a", "#5a8ac8", "#d8a84a")))
    b += "".join(path(f"M{820 + k * 20} {460 - k * 10} l10 -20 l8 20", "none", "#ffe08a", 4) for k in range(3))
    return b


def cherries_duel():
    b = vgrad(0, 0, W, 520, "#f2c890", "#f8e8c4", "#b8d4e0") + circ(1250, 380, 70, "#fff0c0") + glow(1250, 380, 400, "#ffe0a0", .8) + hill(500, "#8a9a60", 161, 18) + vgrad(0, 520, W, 380, "#7a9a4a", "#3a5a2a")
    b += tufts(162, 600, 880, 110, "#3a5a28") + "".join(tree(x, 560, h, trunk="#e8e4da", leaf=("#6a9a4a", "#7ab05a", "#4e8038"), seed=163 + i) for i, (x, h) in enumerate(((100, 380), (230, 320), (1480, 360))))
    b += silvio(360, 890, 1.65, 1, coat="#3a4a6a", arm=[(60, 20), (140, 0)]) + pistol(540, 660, 1.1, 1)
    b += rival(1100, 890, 1.65, -1, coat="#e8e2cf", arm=[(-10, 60), (-30, 40)]) + ell(1040, 740, 52, 20, "#6a3a2a") + "".join(circ(1010 + k * 22, 726 + (k % 2) * 8, 11, "#b81c34") for k in range(5))
    b += "".join(circ(1200 + k * 26, 640 - k * 18, 7, "#8a1c2a") for k in range(4)) + officer(760, 890, 1.0, 1, coat="#2f4468") + officer(1380, 890, 1.0, -1, coat="#4a3a58")
    return b


def lonely_estate():
    b = room("#6a5c48", "#5e5040", 650, sky=("#6a7088", "#a8a8b0"), seed=17, curtain="#4a3a3a", x=1020, w=340) + rain(171, 0)
    b += rug(700, 850, 560, "#4a3040") + table(640, 610, 520, 170, "#8a6a44") + lamp(640, 600, 1.0, "#c8603c") + bottle_set(520, 612)
    b += officer(430, 880, 1.5, 1, sit=True, seat="#3a2216", tilt=10, arm=[(30, 70), (50, 40)], arm2=[(20, 70), (40, 50)]) + housekeeper(900, 880, 1.45, -1, sit=True, seat="#3a2216", arm=[(-20, 50), (-40, 30)])
    b += rect(1000, 90, 380, 400, "#3a4258", 4) + "".join(line(1010 + k * 7, 100 + k * 40, 1000 + k * 7 - 14, 130 + k * 40, "#a8b8d0", 2, op(.5)) for k in range(0, 9))
    b += "".join(path(f"M{1050 + k * 90} 380 q-10 26 0 52", "none", "#8a98b8", 3, op(.6)) for k in range(4)) + bookshelf(250, 640)
    return b


def count_study():
    b = wall("#4a5a46", "#40503c", "#2e4a34", 650) + glow(800, 300, 800, "#ffe0a0", .22)
    b += rect(560, 200, 480, 300, "#8a6a3a", 8) + vgrad(580, 220, 440, 260, "#8da0a8", "#4d5e64") + rect(470, 480, 660, 60, "#ddd6c6") + rect(540, 540, 520, 120, "#2a2428") + glow(800, 590, 160, "#ff9a3a", .35)
    b += bookshelf(220, 650) + bookshelf(1380, 650) + g(circ(0, 0, 30, "#b8884a") + rect(-24, 20, 48, 30, "#b8884a"), 220, 230, 1.0) + g(circ(0, 0, 30, "#b8884a") + rect(-24, 20, 48, 30, "#b8884a"), 1380, 230, 1.0)
    b += rect(170, 280, 270, 190, "#c8a040", 4) + rect(184, 294, 242, 162, "#a8c0d4") + path("M184 440 L260 350 L320 410 L360 370 L426 440 Z", "#6a7a8a") + circ(300, 340, 9, "#1a120e") + circ(302, 344, 8, "#1a120e") + "".join(line(300, 340, 300 + k * 7, 340 + k * 6, "#1a120e", 1.5) for k in (-3, -2, 3, 4))
    b += count(900, 890, 1.65, -1, arm=[(-10, 60), (-20, 90)]) + countess(1130, 880, 1.5, -1, dress="#d9d2e8", arm=[(-10, 50), (-20, 80)]) + officer(520, 890, 1.55, 1, arm=[(30, 50), (60, 30)]) + "".join(rect(0, 700 + k * 0, 0, 0, "#000") for k in range(0))
    return b


def fly_on_the_wall():
    b = wall("#4a5a46", "#40503c", "#2e4a34", 650) + glow(900, 300, 700, "#ffe0a0", .22) + bookshelf(250, 650) + sofa(1000, 760, 440, "#6a3a40") + rug(700, 850, 700, "#4a3040")
    b += circ(1340, 300, 10, "#1a120e") + "".join(path(f"M{1340 + k * 18} {300 - k * 6} q14 -10 24 0", "none", "#6a6a74", 2) for k in (-1, 1)) + g(rect(0, 0, 2, 2, "#000"), 0, 0)
    b += count(1020, 790, 1.35, -1, sit=True, arm=[(-20, 60), (-30, 80)]) + countess(1200, 790, 1.3, -1, sit=True, arm=[(-10, 60), (-20, 80)], tilt=-6)
    b += officer(520, 890, 1.65, 1, tilt=-4, arm=[(50, -10), (110, -60)], arm2=[(30, 40), (40, 90)]) + pistol(740, 540, .9, 1) + count(0, 0, .001)
    b += g(bailiff(0, 0, 1, -1, coat="#3a3a4a"), 330, 890, 0.001)
    return b


def night_duel():
    b = wall("#2a2e3a", "#242834", "#1a1a1e", 650) + glow(900, 420, 700, "#ff9a3a", .22) + rect(170, 280, 270, 190, "#a88a3a", 4) + rect(184, 294, 242, 162, "#3a4a58") + circ(300, 340, 9, "#050505") + circ(302, 344, 8, "#050505")
    b += candle(1180, 620, 1.2) + table(1180, 630, 220, 140, "#3a2a22")
    b += count(1400, 880, 1.6, -1, coat="#2a4a3a", arm=[(-20, 70), (-30, 100)]) + silvio(380, 890, 1.7, 1, coat="#101018", arm=[(80, 0), (180, -30)]) + pistol(560, 700, 1.1, 1)
    b += g(path("M-10 0 L10 0 L16 -150 L-16 -150 Z", "#2a2e38"), 720, 640, 0.001)
    return b


def masha_rushes_in():
    b = wall("#2a2e3a", "#242834", "#1a1a1e", 650) + glow(900, 420, 700, "#ffc873", .3) + door(1300, 250, 150, 400, "#4a3024", True) + glow(1380, 480, 360, "#ffe0a0", .5)
    b += countess(1210, 880, 1.7, -1, dress="#e6e0ec", arm=[(-40, 20), (-70, -40)], arm2=[(-30, 30), (-50, -20)], tilt=-10) + count(780, 890, 1.65, 1, arm=[(30, 60), (40, 100)])
    b += silvio(330, 890, 1.7, 1, coat="#101018", arm=[(80, 10), (170, 0)]) + pistol(500, 700, 1.1, 1) + candle(1050, 620, 1.0)
    return b


def mrs_prostakova_placeholder():
    return ""

"""Pictures of The Stationmaster and The Young Lady Turned Peasant."""
from cast import *
from art_b import pines, sleigh


def station_room(old=False, night=False, seed=401):
    sky = ("#1c2444", "#3a4a78") if night else (("#9aa4b0", "#cfd2d4") if old else ("#a8c8e4", "#f0ecd0"))
    b = wall("#8a7a5a" if not old else "#6a5e4c", "#7a6a4c" if not old else "#5e5242", "#4a3a2c", 650) + window(1080, 100, 320, 340, sky, rain=False, seed=seed, curtain=None, garden=False)
    if not old:
        b += "".join(g(rect(-22, -34, 44, 34, "#9a5a3a", 4) + "".join(circ(dx, -50 - dy, 14, c) for dx, dy, c in ((-12, 0, "#c84a6a"), (8, 8, "#d86a8a"), (0, -6, "#e88aa8"))) + path("M0 -34 L0 -60", "none", "#3a6a3a", 4), 1110 + k * 100, 450, 1.0) for k in range(3))
    for k in range(4):
        b += frame(160 + (k % 2) * 220, 140 + (k // 2) * 190, 190, 150, ["#8a9a7a", "#7a8a9a", "#9a8a6a", "#6a7a6a"][k]) + rect(184 + (k % 2) * 220, 262 + (k // 2) * 190 - 22, 140, 8, "#efe6d2", 2)
    b += icons(800, 330, 1.0) + g(rect(0, 0, 220, 20, "#4a2e1c", 4), 640, 620, 1.0) * 0 + bed(1330, 770, 1.0, quilt="#a85a4a" if not old else "#6a5a4a", sheet="#e6dfcf") + path("M1170 560 C1180 620 1170 690 1180 770 L1220 770 L1230 560 Z", "#b85a3a" if not old else "#6a4a3a")
    return b


def post_station_bell():
    b = vgrad(0, 0, W, 480, "#8a96a8", "#d2d8dc") + vgrad(0, 460, W, 440, "#7a6a50", "#3a3024") + rain(411, 90, .35)
    b += g(rect(-300, -240, 600, 240, "#a89868") + path("M-330 -238 L0 -380 L330 -238 Z", "#4a3a30") + rect(-60, -180, 120, 180, "#4a3024") + rect(-250, -190, 100, 80, "#2a2a3a") + rect(150, -190, 100, 80, "#2a2a3a") + rect(-90, -330, 180, 50, "#efe6d2", 3), 560, 700, 1.1)
    b += samson(300, 900, 1.65, 1, coat="#4a6a3a", arm=[(30, 20), (60, -10)], arm2=[(-10, 30), (10, 60)], tilt=-4) + man(540, 900, 1.55, -1, coat="#5a5a6a", hair="#3a2a20", style="short", arm=[(-30, -30), (-70, -70)], tilt=6)
    b += g(path("M-30 0 L-18 -90 L18 -90 L30 0 Z", "#6a4a30") + rect(-6, -140, 12, 50, "#8a8a96") + path("M-20 -140 Q0 -186 20 -140 Z", "#c8a040"), 940, 330, 1.2) + glow(940, 280, 120, "#fff0b0", .0)
    b += horse(1190, 880, 1.0, -1, col="#4a3a2c") + horse(1360, 890, .95, -1, col="#6a5a4a") + sleigh(1030, 900, .95, -1, "#3a3a4a") * 0 + g(rect(-70, -60, 140, 40, "#3a3a4a", 8) + rect(-60, -130, 120, 76, "#2a3a5a", 10) + "".join(circ(x, 4, 32, "#14100c") + circ(x, 4, 20, "#8a6a3a") for x in (-50, 50)), 940, 880, 1.2, -1)
    return b


def general_courier():
    b = vgrad(0, 0, W, 480, "#a8b4c4", "#e4e0d0") + hill(450, "#8a9a62", 421, 16) + vgrad(0, 460, W, 440, "#8a7a56", "#4a3c2a") + path("M0 800 C400 740 900 700 1600 680 L1600 780 C1000 820 500 870 0 900 Z", "#a8987a")
    b += g(rect(-300, -200, 600, 200, "#b8a878") + path("M-330 -198 L0 -300 L330 -198 Z", "#5a4a38") + rect(-40, -130, 80, 130, "#4a3024") + rect(-240, -150, 90, 70, "#2a2a3a"), 380, 640, 1.0)
    b += horse(1150, 870, 1.05, 1, col="#2a2a30") + horse(1000, 880, 1.0, 1, col="#4a3a34") + horse(850, 885, .95, 1, col="#6a5a44") + g(rect(-90, -70, 190, 50, "#2a3a5a", 10) + rect(-80, -150, 160, 84, "#3a4a6a", 12) + "".join(circ(x, 4, 38, "#14100c") + circ(x, 4, 24, "#8a6a3a") for x in (-60, 70)), 540, 880, 1.25, 1)
    b += g(man(0, 0, 1, 1, coat="#2a3a2a", hair="#bfb8a0", style="short", moust="#bfb8a0", wide=1.3, chain=True), 660, 760, 1.0, 1) + samson(260, 900, 1.6, 1, arm=[(-10, 60), (-30, 90)], tilt=12) + man(1420, 900, 1.5, -1, coat="#3a3a4a", hair="#3a2a20", style="short", arm=[(-30, -10), (-60, -40)])
    b += "".join(circ(1500 + k * 14, 560, 5, GOLD) for k in range(3))
    return b


def prodigal_son_pictures():
    b = station_room(False, seed=431)
    b += table(560, 660, 380, 150, "#d8c9a8") + samson(430, 890, 1.65, 1, coat="#4a6a3a", arm=[(30, 40), (50, 40)]) + chair(730, 880, 1.1, flip=-1)
    b += man(1000, 890, 1.55, -1, coat="#4a4a5a", hair="#6a4a2a", style="short", arm=[(-20, 60), (-30, 100)], tilt=4) + dunya(780, 890, 1.45, -1, arm=[(-20, 50), (-40, 30)])
    b += "".join(path(f"M{1020 + k * 40} 690 q4 20 0 40", "none", "#6a8ab4", 3) for k in range(4))
    return b


def dunya_tea():
    b = station_room(False, seed=441)
    b += table(800, 650, 520, 160, "#e8e0cc") + samovar(800, 640, 1.1) + cup(640, 636) + cup(960, 636) + g(path("M-20 0 L-20 -20 L20 -20 L20 0 Z", "#cfd6e4"), 800, 600, 0.001)
    b += samson(430, 890, 1.65, 1, arm=[(30, 40), (50, 40)], sit=True, seat="#4a2e1c") + man(1170, 890, 1.6, -1, coat="#4a4a5a", hair="#6a4a2a", style="short", sit=True, seat="#4a2e1c", arm=[(-30, 60), (-50, 40)])
    b += dunya(800, 890, 1.0, 1, arm=[(10, 50), (20, 70)]) + "".join(circ(560 + k * 30, 630, 7, "#f0c0d0") for k in range(0))
    return b


def samson_old():
    b = station_room(True, seed=451)
    b += table(560, 670, 360, 140, "#8a7a64") + bench_sleeper() + man(1180, 890, 1.6, -1, coat="#4a4a5a", hair="#6a4a2a", style="short", arm=[(-20, 60), (-30, 100)], tilt=4)
    b += rect(980, 540, 200, 10, "#4a3a2c") + "".join(g(rect(-22, -34, 44, 34, "#6a4a3a", 4) + path("M0 -34 L-8 -60 M0 -34 L10 -56", "none", "#6a5a3a", 3), 1110 + k * 100, 458, 1.0) for k in range(3))
    return b


def bench_sleeper():
    return rect(240, 700, 480, 22, "#4a3a2c", 4) + rect(260, 722, 18, 100, "#4a3a2c") + rect(680, 722, 18, 100, "#4a3a2c") + path("M270 700 C300 640 560 620 700 690 L700 700 Z", "#8a7a56") + ell(300, 676, 34, 34, SKIN) + path("M268 676 C262 640 330 630 336 670 Z", "#d8d4cc") + path("M270 696 q40 -10 90 0", "none", "#d8d4cc", 6)


def hussar_arrives():
    b = station_room(False, True, 461) + rect(1080, 100, 320, 340, "#1c2444", 4, op(.0)) + snowfall(462, 60, .9, 1090, 1390, 110, 430) + glow(700, 400, 700, "#ffc873", .25)
    b += rect(180, 640, 380, 20, "#4a2e1c", 4) + rect(200, 660, 18, 100, "#4a2e1c") + rect(520, 660, 18, 100, "#4a2e1c") + samson(300, 880, 1.45, 1, sit=True, seat="#4a2e1c", arm=[(30, 60), (56, 30)]) + candle(450, 640, .9)
    b += dunya(760, 890, 1.5, 1, dress="#7a9ac8", arm=[(20, 40), (40, 20)]) + hussar(1190, 890, 1.65, -1, coat="#4a4a5a", arm=[(-30, 60), (-50, 90)], arm2=[(-10, 60), (-16, 96)]) + g(path("M-34 -20 Q0 -70 34 -20 Z", "#3a2a22") + rect(-34, -24, 68, 14, "#2a1c18", 4), 1190, 400, 1.5)
    b += g(path("M0 0 q20 -10 40 0", "none", "#e8dcc0", 10), 0, 0, 0.001)
    return b


def dunya_nursing():
    b = station_room(False, seed=471) + glow(700, 600, 500, "#ffc873", .25)
    b += bed(560, 790, 1.7, quilt="#a85a4a", sheet="#e6dfcf") + g(ell(0, 0, 46, 50, SKIN) + path("M-50 -6 C-52 -50 40 -56 50 -6 Z", "#1c1418") + path("M-4 22 q16 -4 32 0 l-4 10 q-12 6 -24 0 Z", "#1c1418") + rect(-52, -24, 104, 18, "#e8e2d4", 8), 396, 520, 1.0)
    b += dunya(780, 890, 1.6, -1, sit=True, seat="#4a2e1c", arm=[(-30, 60), (-60, 20)]) + samson(1130, 890, 1.55, -1, arm=[(-10, 60), (-30, 100)]) + man(1330, 890, 1.5, -1, coat="#4a3a5a", hair="#a89a80", style="bald", beard=("#a89a80", 28), arm=[(-30, 40), (-50, 70)])
    b += table(1000, 700, 200, 120, "#8a6a44") + rect(950, 650, 30, 50, "#d8c8a0", 5) + rect(1000, 660, 24, 40, "#3a8a6a", 5)
    return b


def empty_church():
    b = rect(0, 0, W, H, "#4a3a2e") + rect(0, 0, W, 640, "#7a6a52") + "".join(rect(100 + k * 300, 100, 120, 380, "#8aa4c0") + path(f"M{100 + k * 300} 100 Q{160 + k * 300} 20 {220 + k * 300} 100", "#8aa4c0") for k in range(5))
    b += rect(0, 640, W, 260, "#6a5a48") + rect(600, 330, 400, 310, "#a8802a") + icons(800, 460, 2.2) + g(candle(0, 0, 1.0), 560, 640, 1.0) + candle(1040, 640, 1.0)
    b += samson(300, 890, 1.65, 1, arm=[(10, 60), (20, 90)], tilt=4) + man(1180, 890, 1.5, -1, coat="#3a2a4a", hair="#8a8a7a", style="short", arm=[(-30, 50), (-60, 30)]) + woman(1330, 880, 1.2, -1, dress="#4a4a3a", hair="#6a5a7a", style="scarf") + woman(1430, 880, 1.2, -1, dress="#4a3a3a", hair="#6a5a7a", style="scarf")
    return b


def minsky_study():
    b = wall("#4a5a6a", "#40505e", "#3a2a30", 650) + window(120, 100, 260, 340, ("#a8b4c0", "#d8dcd8"), rain=False, seed=481, curtain="#3a3a50", garden=False) + bookshelf(1440, 700) + rug(760, 840, 600, "#6a2a3a")
    b += desk(800, 600, 500, "#3a2216") + candle(960, 596, .9) + glow(800, 500, 480, "#ffc873", .25)
    b += hussar(950, 890, 1.65, -1, coat="#8a3a4a", sit=False, arm=[(-30, 60), (-50, 50)]) + g(path("M-30 -10 L30 -10 L22 -46 L-22 -46 Z", "#a82a2a") + rect(-34, -14, 68, 10, "#e8c04a", 3), 950, 372, 1.2)
    b += samson(480, 890, 1.65, 1, arm=[(30, 60), (60, 80)], tilt=10) + door(1210, 270, 120, 380, "#4a3024")
    return b


def dunya_room():
    b = wall("#8a5a6a", "#7a4a5a", "#4a3028", 650) + window(1160, 100, 260, 340, ("#2a3258", "#4a5a88"), rain=False, seed=491, curtain="#7a2a3a", garden=False) + frame(180, 140, 200, 160, "#6a5a7a") + rug(760, 840, 600, "#6a2a3a") + glow(700, 450, 700, "#ffc873", .3)
    b += g(rect(-90, -200, 180, 200, "#7a2a3a", 22) + rect(-110, -150, 40, 150, "#7a2a3a", 16) + rect(70, -150, 40, 150, "#7a2a3a", 16), 760, 890, 1.5)
    b += hussar(800, 890, 1.5, 1, coat="#26365a", sit=True, tilt=-8, arm=[(30, 60), (56, 50)]) + dunya(870, 640, 1.2, 1, dress="#e8c0d0", sit=True, tilt=-10, arm=[(20, 20), (40, -20)])
    b += door(1330, 270, 140, 390, "#4a3024", True) + samson(1420, 890, 1.5, -1, arm=[(-10, 60), (-20, 100)])
    return b


def samson_punch():
    b = station_room(True, True, 501) + glow(660, 480, 600, "#ffc873", .3)
    b += table(660, 650, 480, 150, "#8a7a64") + candle(520, 640, 1.0) + g(rect(-9, -10, 18, 50, "#3a6a4a", 3), 700, 610, 1.0) + cup(820, 640)
    b += samson(380, 890, 1.65, 1, old=True, coat="#4a6a3a", sit=True, seat="#4a2e1c", arm=[(40, 60), (60, 20)], tilt=6) + man(1000, 890, 1.6, -1, coat="#4a4a5a", hair="#6a4a2a", style="short", sit=True, seat="#4a2e1c", arm=[(-30, 60), (-50, 40)])
    return b


def autumn_village():
    b = vgrad(0, 0, W, 520, "#8a8a98", "#d8cfc0") + hill(490, "#9a8a58", 511, 14) + vgrad(0, 500, W, 400, "#8a7240", "#3a2e1c")
    b += "".join(tree(x, 560, h, trunk="#3a2a20", leaf=("#c8782a", "#d89a3a", "#a8542a"), seed=512 + i) for i, (x, h) in enumerate(((90, 440), (230, 360), (1500, 420), (1380, 340))))
    b += g(rect(-200, -150, 400, 150, "#b8a070") + path("M-230 -148 L0 -250 L230 -148 Z", "#5a4a34") + rect(-30, -90, 60, 90, "#4a3024") + rect(-160, -110, 70, 56, "#2a2a3a") + rect(90, -110, 70, 56, "#2a2a3a") + rect(-110, -260, 220, 60, "#efe6d2", 3), 760, 640, 1.3)
    b += "".join(path(f"M{100 + k * 190} {200 + (k % 3) * 70} q16 -10 20 10 q-10 16 -20 -10", "#d8782a") for k in range(8)) + path("M0 760 C500 720 1000 780 1600 740 L1600 800 C1000 830 500 790 0 830 Z", "#7a6a4a")
    b += man(380, 890, 1.55, 1, coat="#4a4a5a", hair="#6a4a2a", style="short", arm=[(30, 60), (50, 40)]) + woman(1120, 890, 1.6, -1, dress="#8a6a5a", hair="#8a6a4a", style="scarf", wide=1.4, arm=[(-20, 60), (-40, 40)])
    return b


def graveyard():
    b = vgrad(0, 0, W, 560, "#7a7a8a", "#cfc8bc") + hill(540, "#8a8058", 521, 12) + vgrad(0, 540, W, 360, "#7a7048", "#3a3220")
    b += "".join(g(rect(-5, -110, 10, 110, "#3a2a20") + rect(-30, -84, 60, 9, "#3a2a20"), 140 + k * 190, 620 + (k % 3) * 70, 0.7 + (k % 3) * .1) for k in range(8))
    b += g(ell(0, 0, 120, 18, "#8a7a58") + path("M-90 0 C-70 -60 70 -60 90 0 Z", "#9a8a68") + rect(-8, -190, 16, 190, "#14100c") + rect(-46, -150, 92, 16, "#14100c") + rect(-18, -168, 36, 28, "#b88a3a", 3), 820, 760, 1.5)
    b += man(520, 900, 1.55, 1, coat="#4a4a5a", hair="#6a4a2a", style="short", arm=[(20, 50), (30, 90)]) + vanka(1200, 900, 2.0, -1, arm=[(-20, 30), (-50, 30)]) + tufts(522, 780, 890, 40, "#4a4a2a")
    return b


# ------------------------------------------------------------------ The Young Lady Turned Peasant
def two_estates():
    b = vgrad(0, 0, W, 480, "#a8c8e4", "#f0ecd0") + hill(450, "#8aa860", 601, 16) + vgrad(0, 440, W, 460, "#7a9a4a", "#2e4426") + rect(796, 0, 8, 900, "#2e4426", 0, op(.35))
    b += g(rect(-190, -130, 380, 130, "#b8a068") + path("M-214 -128 L-140 -206 L140 -206 L214 -128 Z", "#5a3a2a") + "".join(rect(dx, -100, 30, 50, "#4a4450") for dx in (-150, -90, 60, 120)) + rect(-24, -80, 48, 80, "#4a3024"), 360, 640, 1.3)
    b += g(rect(-40, -260, 80, 260, "#7a4a34") + path("M-50 -258 L0 -300 L50 -258 Z", "#4a3024"), 140, 600, 1.0) + "".join(circ(140 + k * 14, 330 - k * 50, 26 + k * 6, "#cfcfd4", op(.5)) for k in range(3))
    b += "".join(ell(1020 + k * 120, 660 + (k % 2) * 40, 54, 36, "#3f7a44") + circ(1020 + k * 120, 640 + (k % 2) * 40, 22, "#4f8a54") for k in range(5)) + "".join(rect(1000 + k * 110, 770, 56, 56, "#6a9a4a") for k in range(0))
    b += g(rect(-190, -130, 380, 130, "#e6dcc0") + "".join(rect(-190 + k * 76, -130, 8, 130, "#fff", 0) for k in range(6)) + path("M-200 -130 L0 -240 L200 -130 Z", "#a8aab8") + rect(-30, -100, 60, 100, "#4a5a8a"), 1260, 640, 1.2)
    b += berestov(520, 890, 1.65, 1, arm=[(20, 50), (40, 80)]) + muromsky(1100, 890, 1.65, -1, arm=[(-10, 60), (-20, 100)]) + g(rect(0, 0, 0, 0, "#000"), 0, 0)
    b += "".join(man(1430 + k * 60, 800 + k * 10, .7, -1, coat="#3a4a8a", hair=DARK, style="short") + rect(1450 + k * 60 - 20, 590, 40, 12, "#1a1a2a") * 0 for k in range(1))
    return b


def alexey_hunter():
    b = vgrad(0, 0, W, 460, "#a8c0d4", "#e6dcc0") + hill(440, "#a89048", 611, 16) + vgrad(0, 460, W, 440, "#8a7a42", "#3a3220")
    b += "".join(tree(x, 540, h, trunk="#e8e4da", leaf=("#d8a83a", "#e8c050", "#c8842a"), seed=612 + i) for i, (x, h) in enumerate(((90, 420), (240, 340), (1500, 400))))
    b += horse(780, 840, 1.25, 1, col="#4a3224") + alexey(800, 560, 1.3, 1, sit=True, coat="#3a3a4a", arm=[(30, 30), (60, 40)]) + dog(1150, 880, 1.0, -1, col="#e8e2d4") + dog(1330, 890, 0.95, -1, col="#d8d2c4") + dog(380, 890, .9, 1, col="#2a2a2e")
    b += path("M600 480 l70 -28", "none", "#2a1c14", 8) + tufts(613, 780, 890, 60, "#6a5a2a") + "".join(path(f"M{300 + k * 160} {250 - (k % 2) * 40} q14 -10 20 10 q-10 16 -20 -10", "#d8a83a") for k in range(8))
    return b


def liza_room(seed=621):
    b = wall("#d8c8b0", "#cdbda4", "#6a4a34", 650) + window(1140, 100, 300, 360, ("#a8d0f0", "#f0ecd0"), rain=False, seed=seed, curtain="#e8c8c8", garden=False)
    b += rug(700, 840, 560, "#a8586a") + bed(260, 780, 1.1, quilt="#e8b8c0", sheet="#f6f0e8") + frame(520, 140, 160, 130, "#a8b098") + mirror(820, 130, 160, 260)
    return b


def young_ladies():
    b = liza_room(631)
    b += liza(760, 890, 1.65, -1, dress="#f6f0e8", arm=[(-10, 60), (-30, 40)]) + nastya(560, 890, 1.55, 1, arm=[(30, 60), (50, 30)]) + jackson(1250, 890, 1.75, -1, arm=[(-30, 50), (-60, 30)])
    b += g(rect(0, 0, 60, 80, "#6a2a3a", 4) + rect(6, 8, 48, 64, "#efe6d2", 2), 1180, 560, 1.0)
    return b


def nastya_tells():
    b = liza_room(641) + glow(700, 500, 500, "#ffe8c0", .25)
    b += g(rect(-60, -120, 120, 120, "#a8586a", 10) + rect(-70, -140, 140, 30, "#c8788a", 10), 820, 880, 1.2)
    b += liza(820, 890, 1.55, -1, dress="#f6f0e8", sit=True, tilt=-4, arm=[(-20, 60), (-40, 40)]) + nastya(480, 890, 1.65, 1, arm=[(40, 10), (80, -40)], arm2=[(30, 50), (50, 20)], tilt=-6)
    b += "".join(circ(1180 + k * 40, 700 - k * 10, 8, c) for k, c in enumerate(("#e8a8b8", "#f0d870", "#b8d8e8")))
    return b


def sarafan_sewing():
    b = wall("#b8a68a", "#a8967a", "#5a4430", 650) + window(1160, 100, 280, 340, ("#a8d0f0", "#f0ecd0"), rain=False, seed=651, curtain=None, garden=False) + rug(700, 850, 600, "#8a5a4a")
    b += mirror(780, 150, 170, 290) + liza(868, 890, 1.65, -1, dress="#3a58a8", arm=[(-10, 60), (-20, 90)]) + g(rect(0, 0, 60, 10, "#d8c8a0", 4), 0, 0, 0.001)
    b += "".join(maid(260 + k * 150, 890, 1.35, 1, sit=True, seat="#6a4a2a", dress=["#8a5a4a", "#5a7a8a", "#8a7a4a"][k], arm=[(30, 50), (50, 40)]) for k in range(3)) + nastya(1200, 890, 1.5, -1, arm=[(-20, 50), (-40, 80)])
    b += g(path("M0 0 q18 -22 40 -4 l8 14 q-26 12 -48 -10 Z", "#b89a58") + path("M0 0 l-4 -14", "none", "#8a6a3a", 3), 1000, 880, 1.0)
    b += g(path("M0 0 q18 -22 40 -4 l8 14 q-26 12 -48 -10 Z", "#b89a58"), 1050, 886, 0.9) + path("M300 700 l120 -30 l20 30 Z", "#3a58a8")
    return b


def dawn_run():
    b = vgrad(0, 0, W, 520, "#d87a5a", "#f4b878", "#f4e4b8") + circ(520, 470, 80, "#fff0b0") + glow(520, 470, 500, "#ffe0a0", .8)
    b += "".join(path(f"M{100 + k * 240} {130 + (k % 2) * 40} q200 -40 420 0", "none", "#f6c878", 24, op(.8)) for k in range(6)) + hill(520, "#7a8a58", 661, 18) + vgrad(0, 530, W, 370, "#7a9a4a", "#2e4426")
    b += "".join(path(f"M{40 + k * 70} 700 q10 -40 20 0 q10 -30 20 0", "none", "#3e6a2a", 6) for k in range(0)) + tufts(662, 640, 890, 120, "#2e4a24") + pines(663, 640, 6, 1200, 1600, 260, 380, col=("#2a4a2a", "#3a5a34", "#244024"))
    b += "".join(path(f"M{60 + k * 140} 760 q70 -20 140 0", "none", "#4a7a34", 8) for k in range(0)) + liza(620, 890, 1.6, 1, dress="#3a58a8", tilt=-10, arm=[(30, 60), (50, 90)], arm2=[(-30, 40), (-50, 80)])
    b += "".join(g(ell(0, 0, 24, 14, c) + circ(20, -10, 10, c) + rect(-14, 6, 6, 24, "#4a3a2c") + rect(10, 6, 6, 24, "#4a3a2c"), 1000 + k * 120, 600 + (k % 2) * 30, 1.0) for k, c in enumerate(("#e8e2d4", "#b8a898", "#6a5a4a", "#e8e2d4")))
    b += g(man(0, 0, 1, 1, coat="#6a5a46", hair="#5a4a3a", style="short", arm=[(20, 50), (40, 20)]), 900, 640, .7)
    return b


def grove_scene(seed, light="#f4e8b8"):
    b = vgrad(0, 0, W, 500, "#a8d0b8", light) + vgrad(0, 460, W, 440, "#5a7a3a", "#223a1e") + tufts(seed, 620, 890, 120, "#2e4a24")
    b += path("M500 900 C640 760 780 640 840 500 L920 500 C960 640 1100 780 1260 900 Z", "#8a7a5a", e=op(.8))
    b += "".join(tree(x, 560, h, trunk="#e8e4da", leaf=("#4f8a4a", "#5a9a54", "#3a7a3a"), seed=seed + 1 + i) for i, (x, h) in enumerate(((90, 520), (260, 460), (430, 380), (1180, 380), (1360, 470), (1520, 520))))
    b += "".join(line(x, 0, x - 120, 900, "#fff6c8", 40, op(.07)) for x in (500, 700, 900, 1100))
    return b


def grove_meeting():
    b = grove_scene(671)
    b += liza(1000, 890, 1.6, -1, dress="#3a58a8", arm=[(-10, 60), (-30, 70)]) + g(ell(0, 0, 36, 24, "#b8884a") + path("M-30 -6 C-24 -30 24 -30 30 -6", "none", "#8a6a3a", 5), 1100, 790, 1.0)
    b += alexey(540, 890, 1.7, 1, coat="#3a3a4a", arm=[(40, 20), (80, 10)]) + dog(740, 890, 1.0, 1, col="#e8e2d4") + path("M470 560 l-10 100", "none", "#2a1c14", 6)
    return b


def akulina_promise():
    b = grove_scene(681, "#f8ecc0")
    b += liza(900, 890, 1.65, -1, dress="#3a58a8", arm=[(-30, 20), (-40, -30)], tilt=-4) + alexey(560, 890, 1.7, 1, coat="#3a3a4a", arm=[(30, 20), (60, -10)], arm2=[(30, 50), (60, 70)]) + dog(1180, 890, 1.0, -1, col="#e8e2d4")
    b += g(ell(0, 0, 36, 24, "#b8884a"), 1000, 790, 1.0) + glow(740, 460, 300, "#fff6c8", .3)
    return b


def breakfast_jackson():
    b = wall("#d8c8a0", "#c8b890", "#6a4a34", 650) + window(130, 100, 300, 360, ("#a8d0f0", "#f0ecd0"), rain=False, seed=691, curtain="#8a5a4a", garden=False) + frame(900, 140, 220, 160, "#8a9a78") + rug(780, 850, 700, "#7a3a4a")
    b += table(800, 640, 640, 180, "#f0e8d8") + samovar(800, 630, 1.0) + plate(620, 628) + plate(980, 628) + "".join(rect(560 + k * 30, 600 - k * 3, 40, 12, "#e0b868", 3) for k in range(5)) * 0
    b += muromsky(560, 880, 1.45, 1, sit=True, seat="#4a2e1c", arm=[(30, 60), (60, 40)]) + liza(1040, 880, 1.45, -1, sit=True, seat="#4a2e1c", dress="#f6f0e8", arm=[(-30, 60), (-50, 40)]) + jackson(1310, 890, 1.75, -1, arm=[(-30, 60), (-50, 40)])
    b += g(rect(0, 0, 120, 14, "#e0b868", 3) + rect(0, -14, 120, 14, "#f4e0a0", 3), 760, 610, 1.0)
    return b


def second_meeting():
    b = grove_scene(701, "#e8e0b8")
    b += liza(1060, 890, 1.65, -1, dress="#3a58a8", tilt=6, arm=[(-30, 50), (-60, 60)]) + alexey(600, 890, 1.7, 1, coat="#3a3a4a", arm=[(30, 20), (70, 10)], arm2=[(30, 50), (50, 40)], tilt=-4) + dog(820, 890, 1.0, 1, col="#e8e2d4")
    b += g(ell(0, 0, 36, 24, "#b8884a"), 1170, 800, 1.0)
    return b


def happy_lovers():
    b = grove_scene(711, "#fff2c0")
    b += liza(830, 890, 1.65, 1, dress="#3a58a8", arm=[(30, 50), (50, 40)]) + alexey(980, 890, 1.7, -1, coat="#3a3a4a", arm=[(-20, 60), (-60, 50)]) + glow(800, 400, 700, "#fff6c8", .35)
    b += "".join(path(f"M{300 + k * 160} {300 + (k % 3) * 40} q14 -10 20 8 q-10 14 -20 -8", "#f0e070") for k in range(9)) + "".join(circ(200 + k * 130, 840 + (k % 3) * 20, 8, c) for k, c in enumerate(("#e8d048", "#f0f0f0", "#e878a8", "#e8d048", "#f0f0f0", "#e878a8", "#e8d048", "#f0f0f0", "#e878a8", "#e8d048", "#f0f0f0")))
    return b


def muromsky_falls():
    b = vgrad(0, 0, W, 480, "#a8c0d4", "#e6dcc0") + hill(450, "#a89048", 721, 16) + vgrad(0, 470, W, 430, "#7a7048", "#3a3220") + ell(1180, 720, 200, 24, "#3a3220") + path("M1100 740 l250 0", "none", "#2a2418", 20)
    b += "".join(tree(x, 540, h, trunk="#e8e4da", leaf=("#d8a83a", "#e8c050", "#c8842a"), seed=722 + i) for i, (x, h) in enumerate(((90, 400), (230, 330), (1500, 420))))
    b += g(muromsky(0, 0, 1.0, 1, coat="#3a4a8a", tilt=70, arm=[(20, 50), (30, 90)]), 520, 830, 1.5) + horse(300, 880, .95, -1, col="#4a3224") + berestov(1000, 590, 1.0, 1, sit=True, coat="#8a5a2a", arm=[(30, 40), (60, 30)]) + horse(1020, 800, 1.1, 1, col="#6a4a2a")
    b += g(ell(0, 0, 26, 14, "#d8c8a0") + circ(22, -10, 11, "#d8c8a0") + path("M26 -22 l8 -26 M32 -20 l14 -22", "none", "#d8c8a0", 5), 1380, 780, 1.0) + "".join(dog(1150 + k * 100, 890 - k * 4, .8, 1, col="#e8e2d4") for k in range(0))
    b += "".join(child(1250 + k * 60, 890, 1.6, 1, col="#6a5a4a", hair="#4a3020") for k in range(2))
    return b


def muromsky_limping():
    b = vgrad(0, 0, W, 480, "#a8c0d4", "#e6dcc0") + vgrad(0, 460, W, 440, "#8a7a56", "#4a3c2a")
    b += g(rect(-300, -240, 600, 240, "#e6dcc0") + "".join(rect(-300 + k * 100, -240, 14, 240, "#fff", 0) for k in range(7)) + path("M-330 -240 L0 -340 L330 -240 Z", "#a8aab8") + rect(-50, -160, 100, 160, "#4a5a8a") + rect(-250, -190, 100, 80, "#2a3a5a") + rect(150, -190, 100, 80, "#2a3a5a"), 700, 690, 1.3)
    b += muromsky(980, 890, 1.6, -1, tilt=-10, arm=[(-30, 50), (-60, 70)]) + liza(1280, 890, 1.55, -1, dress="#f6f0e8", arm=[(-30, 20), (-50, -20)]) + horse(220, 880, .9, 1, col="#4a3224") + g(rect(-50, -40, 110, 30, "#2a2a36", 8) + "".join(circ(x, 4, 32, "#14100c") + circ(x, 4, 20, "#8a6a3a") for x in (-30, 40)) + rect(-30, -90, 70, 54, "#3a3a4a", 8), 420, 880, 1.3)
    return b


def liza_whitened():
    b = drawing_room(731, warm=True, lamp_on=True)
    b += liza(840, 890, 1.75, -1, dress="#d8a8c8", wide=1.9, arm=[(-30, 50), (-50, 40)]) + g(ell(0, 0, 70, 38, "#e8e0d0") + ell(0, -26, 54, 26, "#f4e6a0"), 780, 340, 0.001)
    b += g(ell(0, 0, 44, 24, "#f4f0ea"), 0, 0, 0.001) + muromsky(1220, 890, 1.55, -1, arm=[(-30, 60), (-50, 90)], tilt=4) + berestov(470, 890, 1.65, 1, arm=[(40, 40), (90, 10)]) + alexey(300, 890, 1.6, 1, arm=[(10, 50), (20, 90)], tilt=-6)
    b += jackson(1420, 900, 1.65, -1, dress="#3a3a4a", arm=[(-20, 50), (-40, 90)])
    b += "".join(circ(790 + k * 12, 540 - k * 4, 6, "#e8e8ff") for k in range(5))
    return b


def french_dinner():
    b = drawing_room(741, warm=True, lamp_on=True)
    b += table(800, 640, 760, 190, "#f0e8d8") + lamp(800, 630, 1.0, "#c8603c") + plate(560, 630) + plate(1040, 630) + plate(680, 636) + plate(920, 636)
    b += berestov(380, 900, 1.35, 1, sit=True, seat="#4a2e1c", arm=[(30, 60), (60, 40)]) + alexey(640, 900, 1.35, 1, sit=True, seat="#4a2e1c", tilt=4, arm=[(30, 60), (50, 90)]) + liza(960, 900, 1.35, -1, sit=True, seat="#4a2e1c", dress="#d8a8c8", wide=1.5, tilt=-8, arm=[(-30, 60), (-50, 30)])
    b += muromsky(1180, 900, 1.35, -1, sit=True, seat="#4a2e1c", arm=[(-30, 60), (-50, 40)]) + jackson(1440, 900, 1.45, -1, sit=True, seat="#4a2e1c", arm=[(-30, 60), (-50, 90)])
    return b


def reading_lesson():
    b = grove_scene(751, "#f0ecc0")
    b += g(rect(-120, -60, 240, 60, "#6a4a2a", 18) + ell(100, -60, 40, 6, "#8a6a3a"), 800, 860, 1.4)
    b += alexey(700, 760, 1.35, 1, sit=True, arm=[(40, 50), (80, 70)]) + liza(980, 760, 1.35, -1, sit=True, dress="#3a58a8", arm=[(-30, 60), (-50, 40)]) + notebook(850, 740, 1.4) + dog(520, 890, 1.0, 1, col="#e8e2d4")
    return b


def oak_post_office():
    b = grove_scene(761, "#d8e0b8")
    b += g(path("M-90 0 C-60 -120 -50 -240 -30 -480 L50 -480 C60 -240 80 -120 100 0 Z", "#4a3426") + ell(10, -250, 22, 70, "#120c08") + path("M-30 -480 C-200 -560 -300 -540 -420 -480 M50 -480 C200 -580 320 -560 440 -500", "none", "#4a3426", 40) + "".join(ell(-120 + k * 80, -560 - (k % 2) * 40, 120, 70, c) for k, c in enumerate(("#3a6a34", "#4a7a3a", "#2e5a2a", "#3a6a34", "#4a7a3a"))), 800, 800, 1.2)
    b += g(rect(0, 0, 30, 40, "#8fb0e0", 2), 810, 520, 1.0) + nastya(1130, 890, 1.55, -1, arm=[(-30, 40), (-60, 20)]) + alexey(470, 890, 1.65, 1, arm=[(40, 20), (100, -20)]) + g(rect(0, 0, 40, 28, "#efe6d2", 2), 600, 560, 1.0)
    return b


def berestov_ultimatum():
    b = wall("#5a4a3a", "#4c3c2e", "#33211a", 650) + window(150, 100, 280, 340, ("#a8b4c0", "#d8dcd8"), rain=False, seed=771, curtain="#3a3a50", garden=False) + bookshelf(1440, 700) + rug(760, 840, 560, "#3a2a40") + glow(800, 420, 640, "#ffc873", .3)
    b += desk(800, 600, 460, "#3a2216") + candle(980, 596, .9) + berestov(1000, 880, 1.75, -1, sit=True, seat="#3a2216", arm=[(-50, 40), (-100, 10)]) + g(rect(-70, -4, 90, 10, "#3a2a22", 5) + ell(-70, -2, 14, 14, "#2a1c14") + path("M-72 -14 q-10 -30 6 -60", "none", "#d8d0c0", 12, op(.25)), 850, 520, 1.0)
    b += alexey(480, 890, 1.7, 1, coat="#2a2e3a", arm=[(10, 60), (20, 100)], tilt=-4)
    return b


def alexey_writes():
    b = room("#4a4a5a", "#40404e", 650, sky=("#2a3258", "#4a5a88"), seed=781, curtain="#4a3a5a", x=1050, w=330) + rain(782, 70, .5) + rug(760, 850, 520, "#3a3050")
    b += desk(640, 590, 520, "#3a2216") + candle(860, 584, 1.1) + glow(700, 480, 520, "#ffc873", .35) + chair(560, 780, 1.1)
    b += alexey(620, 800, 1.35, -1, sit=True, arm=[(30, 70), (60, 56)], arm2=[(20, 80), (46, 76)], tilt=10) + notebook(690, 592, 1.1) + dog(1000, 890, 1.0, -1, col="#e8e2d4") + bookshelf(250, 650)
    b += g(rect(0, 0, 70, 90, "#8fb0e0", 3) + rect(14, 12, 40, 4, "#2a2a3a") + rect(14, 24, 30, 4, "#2a2a3a"), 1280, 600, 1.0)
    return b

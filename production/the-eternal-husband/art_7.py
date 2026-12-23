from characters import *
from picreg import pic, scene

WN = ("#a9bab2", "#e2e4d0")          # white-night window light
DAYW = ("#aebcc8", "#dce0dc")


# ------------------------------------------------------------------ helpers (prefix n7_)
def n7_sky(kind="white"):
    if kind == "white":
        return vgrad(0, 0, W, 640, "#93a8a6", "#d4dccb", "#f2e8c6")
    if kind == "sun":
        return vgrad(0, 0, W, 640, "#7fa8d0", "#e6eef0", "#f6e6b8")
    return vgrad(0, 0, W, 640, "#7a86b0", "#e7a56c", "#f7d78c")


def n7_facade(x0, w, top, base, col, seed, shop=True, lit=False):
    r = R(seed)
    b = rect(x0, top, w, base - top, col) + rect(x0 - 6, top - 14, w + 12, 18, "#00000030") + rect(x0, top + 18, w, 6, "#ffffff", e=op(.25))
    nx = max(2, int(w // 90))
    for row in range(int((base - top - 150) // 110)):
        for i in range(nx):
            wx, wy = x0 + 22 + i * (w - 44) / nx, top + 50 + row * 110
            on = lit and r.random() < .35
            b += rect(wx, wy, 44, 70, "#ffc873" if on else r.choice(["#3a4452", "#445060", "#34404e"]), 3) + rect(wx - 6, wy - 8, 56, 8, "#00000035")
    if shop:
        b += rect(x0, base - 120, w, 120, "#00000028")
        for i in range(max(1, int(w // 150))):
            sx = x0 + 14 + i * (w - 20) / max(1, int(w // 150))
            b += rect(sx, base - 108, 100, 108, r.choice(["#4a3424", "#2e3c3a", "#5a3a3a"]), 3) + rect(sx + 10, base - 96, 50, 60, "#e6c97a", 3, op(.7)) + path(f"M{sx-4} {base-112} L{sx+104} {base-112} L{sx+94} {base-134} L{sx+6} {base-134} Z", r.choice(["#7a3a34", "#3a5a4a", "#7a6a3a"]))
    return b


def n7_street(seed=3, kind="white", lit=False):
    b = n7_sky(kind) + n7_facade(0, 460, 90, 640, "#b9a98a", seed, True, lit) + n7_facade(470, 360, 150, 640, "#a8b0a0", seed + 1, True, lit) + n7_facade(840, 330, 60, 640, "#c4b08c", seed + 2, True, lit) + n7_facade(1180, 460, 120, 640, "#9ea6a8", seed + 3, True, lit)
    b += vgrad(0, 640, W, 260, "#6c6a64", "#3a3834") + rect(0, 640, W, 14, "#8a867c")
    for k in range(-6, 22):
        b += line(800 + (k * 120 - 800) * .35, 650, k * 120 - 600, H, "#000", 3, op(.18))
    for yy in (700, 770, 850):
        b += line(0, yy, W, yy, "#000", 2, op(.12))
    return b


def n7_gate(seed=5):
    b = n7_sky("white") + n7_facade(0, 1600, 40, 700, "#b4a68a", seed, False, True)
    b += path("M440 700 L440 330 Q800 130 1160 330 L1160 700 Z", "#1b1c24") + path("M500 700 L500 360 Q800 190 1100 360 L1100 700 Z", "#3a4a54")
    b += rect(520, 330, 560, 380, "#cfd4c8", 0, op(.35)) + rect(560, 450, 480, 250, "#6a665a", e=op(.6)) + "".join(rect(600 + i * 120, 470, 60, 100, "#b4a68a", 3, op(.8)) for i in range(4))
    b += vgrad(0, 700, W, 200, "#5c5a54", "#2e2c28") + path("M500 700 L1100 700 L1260 900 L340 900 Z", "#7a766a", e=op(.5))
    return b


def n7_station(hall=False, seed=7, sun="sun"):
    b = n7_sky(sun) + rect(0, 220, W, 420, "#cbb990") + rect(0, 200, W, 30, "#7a4a3a") + path("M-20 200 L800 100 L1620 200 Z", "#5a3a34")
    for i in range(5):
        b += path(f"M{70+i*310} 640 L{70+i*310} 400 Q{150+i*310} 300 {230+i*310} 400 L{230+i*310} 640 Z", "#3a4048") + rect(90 + i * 310, 430, 120, 210, "#e9d8a8", e=op(.35))
    b += rect(0, 640, W, 260, "#8a7e68") + rect(0, 640, W, 16, "#5a4e3c") + "".join(line(k * 160, 656, k * 160 - 120, H, "#000", 3, op(.15)) for k in range(0, 12))
    return b


def n7_train(x, y, s=1.0, win_faces=False, flip=1):
    b = rect(-320, -230, 640, 170, "#2e5a46", 8) + rect(-320, -230, 640, 14, "#c8a850") + rect(-320, -76, 640, 12, "#1a1a20") + rect(-300, -60, 600, 26, "#17121a")
    for i in range(5):
        b += rect(-290 + i * 124, -200, 82, 92, "#e6d8a8", 4) + rect(-284 + i * 124, -194, 70, 80, "#a8b8b0", 3)
    b += carriage_wheel(-200, -26, 28, "#3a3a40") + carriage_wheel(0, -26, 28, "#3a3a40") + carriage_wheel(200, -26, 28, "#3a3a40")
    return g(b, x, y, s, flip)


def n7_carriage_in():
    b = rect(0, 0, W, 640, "#7a5a3a") + rect(0, 0, W, 90, "#4e3826") + vgrad(0, 640, W, 260, "#4a3a2c", "#1e1610")
    b += rect(560, 90, 1040, 460, "#2c2018") + vgrad(600, 130, 960, 380, "#8ab4d8", "#dce8dc") + hill(400, "#7aa066", 3, 30, 1600, 520) + grass(440, ("#8cae5a", "#587a3a"), 6, 40)
    b += line(560, 320, 1600, 320, "#00000000", 1) + rect(1060, 90, 30, 460, "#2c2018") + rect(600, 520, 960, 40, "#3e2c1e")
    b += rect(60, 250, 440, 22, "#3a2a1a") + rect(60, 400, 70, 360, "#6a2a30", 14) + rect(60, 700, 520, 24, "#4a2428") + rect(130, 640, 470, 70, "#6a2a30", 14) + rect(60, 400, 70, 40, "#7a3a40", 12)
    return b


# ------------------------------------------------------------------ XVI
@pic("16_01_towel_joy")
def p():
    b = wallroom("#8e8a68", "#807c5c", seed=31, wx=1060) + g(table(0, 0, 360, 150, "#d8d0bc"), 420, 660, 1.0) + cup(360, 665) + samovar(500, 664, .8)
    b += g(paper_sheet(0, 0, 70, 46, -8) + path("M-34 -20 C-10 -34 20 -30 34 -18 L26 22 L-30 24 Z", "#f4efe2") + circ(-8, 0, 7, "#b8383c", op(.8)) + circ(14, -6, 5, "#b8383c", op(.8)), 440, 650, 1.0)
    b += velchaninov(850, 890, 1.75, arm=[(50, 34), (44, -70)], arm2=[(-8, 62), (4, 112)])
    b += g(rect(-30, -26, 62, 40, "#f4efe2", 6) + circ(-8, -4, 8, "#b8383c", op(.85)) + circ(12, 0, 6, "#b8383c", op(.8)) + circ(6, -12, 5, "#b8383c", op(.7)), 905 + 0, 380, 1.0)
    return b


@pic("16_02_doctor_hand")
def p():
    b = study(False, 41) + lamp(840, 640, .7, "#3a8a5a", halo=False)
    b += doctor(1070, 890, 1.75, flip=-1, arm=[(-60, 40), (-150, 96)]) + chair(560, 890, 1.5, "#4a2e1c")
    b += velchaninov(610, 890, 1.75, sit=True, arm=[(70, 24), (190, 6)], arm2=[(-8, 62), (-4, 112)])
    b += g(rect(-18, -9, 66, 20, "#f4efe2", 8), 745, 590, 1.0)
    return b


@pic("16_03_razor_case")
def p():
    b = wall("#6a6450", "#5e5844", "#2e2018", 640) + window(1040, 110, 300, 360, WN, rain=False, seed=33, curtain="#4a5a50", garden=True)
    b += rect(1040, 110, 300, 360, "#d8e0d0", e=op(.18)) + glow(1190, 290, 520, "#e8f0d0", .3)
    # bureau
    b += rect(150, 360, 520, 300, "#4a2e1c", 6) + rect(130, 340, 560, 30, "#5e3c26", 5) + "".join(rect(176 + c * 252, 392 + r_ * 124, 236, 106, "#5a3a24", 4) + circ(294 + c * 252, 445 + r_ * 124, 8, GOLD) for c in range(2) for r_ in range(2))
    # the open case and the razor
    b += g(rect(-120, -14, 240, 28, "#2a1a14", 6) + rect(-108, -10, 216, 16, "#6a1a2a", 4) + rect(-70, -8, 130, 8, "#d8dce0", 3) + rect(30, -10, 70, 12, "#efe6d0", 5) + circ(-98, -16, 4, "#a8b0b8"), 410, 346, 1.0)
    b += candle(240, 340, 1.0)
    b += velchaninov(1000, 890, 1.75, flip=-1, arm=[(-34, 56), (-120, 30)])
    b += rect(0, 0, W, 900, "#0a1020", e=op(.12))
    return b


@pic("16_04_bed_thinking")
def p():
    b = wallroom("#6e6a58", "#625e4c", night=True, win=False, seed=35, rugcol="#3e2a30")
    b += window(1080, 110, 300, 360, WN, rain=False, seed=36, curtain="#4a4a40", garden=True) + glow(1230, 300, 460, "#e8f0d0", .25)
    b += bed(420, 760, 1.35, "#4e2a34", "#cfc8b4")
    b += velchaninov(790, 890, 1.7, sit=True, flip=-1, tilt=-4, arm=[(40, 20), (18, -72)], arm2=[(-8, 62), (4, 112)])
    b += g(pavel(0, 0, 1.0), 1150, 880, 1.6, 1, 'opacity=".28"')
    b += rect(0, 0, W, 900, "#0a1020", e=op(.14))
    return b


@pic("16_05_zakhlebinin_house_memory")
def p():
    b = n7_sky("white") + hill(520, "#7c8e78", 4, 20) + grass(560, ("#6a8460", "#3e5a3a"), 5, 50)
    b += house(1040, 640, 1.9, "#d8c9a4", "#5a6a56", lit=True) + tree(300, 690, 520, seed=8, leaf=("#3a5a34", "#4a6a3a", "#2e4a2c")) + tree(1500, 700, 480, seed=9)
    b += rect(0, 640, W, 260, "#a39a80") + path("M300 900 L560 700 L760 700 L1000 900 Z", "#bdb292") + rect(0, 650, W, 12, "#6a5a3a")
    b += g(pavel(0, 0, 1.0, arm=[(30, 40), (70, 14)]), 700, 860, 1.5) + g(velchaninov(0, 0, 1.0), 900, 880, 1.65)
    b += rect(0, 0, W, 900, "#f0e8d0", e=op(.1))
    return b


@pic("16_06_under_the_gateway")
def p():
    b = n7_gate(5) + glow(800, 560, 380, "#ffe9b0", .25)
    b += velchaninov(790, 895, 1.7, flip=1, arm=[(20, 50), (16, 22)], arm2=[(-8, 62), (4, 112)])
    b += rect(0, 0, W, 900, "#0a1020", e=op(.1))
    return b


@pic("16_07_lobov_drunk_street")
def p():
    b = n7_street(11, "white", True)
    b += lobov(470, 890, 1.75, flip=1, arm=[(70, -20), (110, -100)], arm2=[(40, 30), (120, 40)])
    b += velchaninov(1050, 890, 1.75, flip=-1, arm=[(-30, 60), (-50, 10)])
    b += g(rect(-18, -14, 38, 34, "#f4efe2", 6) + circ(2, 2, 5, "#b8383c", op(.7)), 1000, 640, 1.0)
    return b


@pic("16_08_old_letter_mirror")
def p():
    b = study(True, 43) + frame(1180, 120, 160, 250, "#4a5a50") + rect(1200, 140, 120, 210, "#aab4ae") + glow(1260, 240, 160, "#e8f0e8", .35)
    b += g(velchaninov(0, 0, 0.5, flip=-1), 1260, 340, 1.0, 1, 'opacity=".7"')
    b += velchaninov(640, 890, 1.75, sit=True, arm=[(60, 30), (130, 8)], arm2=[(30, 40), (110, 26)], seat="#4a2e1c")
    b += g(paper_sheet(0, 0, 150, 190, -4, "#e0d0a0"), 870, 590, 1.0, 1)
    b += g(rect(-60, -50, 120, 56, "#17121a", 6) + rect(-50, -44, 100, 10, "#d8d0e0", e=op(.8)), 1010, 650, 1.0)
    return b


scene("XVI", 1, "16_01_towel_joy", "Velchaninov, relieved and almost laughing, raises his cut hand wrapped in a bloody towel in his sunlit room the morning after the razor night.")
scene("XVI", 3, "16_02_doctor_hand", "At a doctor's study the doctor examines Velchaninov's cut fingers while Velchaninov laughs and nearly tells everything.")
scene("XVI", 5, "16_03_razor_case", "In his room at night Velchaninov, alone, looks at the open razor case on the bureau, the ivory-handled razor with faint stains of blood.")
scene("XVI", 11, "16_04_bed_thinking", "Sleepless in the pale light of a white night, Velchaninov sits by his bed with his head in his hands while a faint ghost of Pavel Pavlovich stands in the room.")
scene("XVI", 13, "16_05_zakhlebinin_house_memory", "In a memory, Pavel Pavlovich leads Velchaninov along the path to the house of the Zakhlebinin family where his bride lives.")
scene("XVI", 16, "16_06_under_the_gateway", "Velchaninov stops under the dark archway of a Petersburg courtyard gate, torn by the mad urge to go to Pavel Pavlovich.")
scene("XVI", 20, "16_07_lobov_drunk_street", "On the street young Lobov, flushed and tipsy, waves his arms and laughs at Velchaninov, who stands with his bandaged hand.")
scene("XVI", 40, "16_08_old_letter_mirror", "Back in his study Velchaninov reads the yellowed letter of Natalya Vasilyevna, pale, his face seen in the mirror, an ebony casket beside him.")


# ------------------------------------------------------------------ XVII
@pic("17_01_railway_carriage")
def p():
    b = n7_carriage_in() + velchaninov(330, 890, 1.7, sit=True, arm=[(50, 30), (110, 18)])
    b += g(paper_sheet(0, 0, 120, 160, 12, "#e8e0cc"), 560, 520, 1.0)
    b += g(rect(-60, -36, 120, 36, "#5a3a24", 6) + rect(-8, -44, 16, 12, "#c79a4a"), 280, 250, 1.0)
    return b


@pic("17_02_station_scandal")
def p():
    b = n7_station() + n7_train(1280, 700, .9)
    b += lady(560, 880, 1.7, flip=1, dress="#a8486a", arm=[(60, 10), (140, 30)], arm2=[(40, 20), (120, 56)])
    b += man(780, 880, 1.7, flip=-1, coat="#2c3a6a", trousers="#c8c0b0", hair="#6a4a2a", style="short", tilt=6, arm=[(-60, 40), (-100, 70)])
    b += velchaninov(1100, 880, 1.7, flip=-1, arm=[(-40, 20), (-70, 70)])
    b += stranger(220, 880, 1.5, coat="#7a5a34", arm=[(30, 30), (40, 20)]) + stranger(1450, 880, 1.45, flip=-1, coat="#5a4a5a")
    return b


@pic("17_03_pavel_appears")
def p():
    b = wall("#8a7a5a", "#7a6a4a", "#3a2a1c", 640) + window(1180, 120, 280, 330, DAYW, rain=False, seed=51, curtain=None) + rug(800, 840, 700, "#4a3028")
    b += chair(420, 880, 1.5, "#4a2e1c") + lady(520, 890, 1.7, dress="#a8486a", sit=True, arm=[(60, 10), (110, 30)])
    b += man(300, 890, 1.0, coat="#2c3a6a", trousers="#c8c0b0", hair="#6a4a2a", tilt=14, sit=True) if False else ""
    b += velchaninov(900, 890, 1.75, flip=-1, tilt=-4, arm=[(-30, 20), (-60, -20)])
    b += pavel(1230, 890, 1.75, flip=-1, hat=True, arm=[(-30, -10), (-40, -70)], arm2=[(-20, 10), (-30, -50)])
    b += man(120, 890, 1.6, coat="#2c3a6a", trousers="#c8c0b0", hair="#6a4a2a", style="short", sit=True, tilt=12, seat="#4a2e1c")
    return b


@pic("17_04_buffet_invitation")
def p():
    b = wall("#8a7a5a", "#7a6a4a", "#3a2a1c", 640) + window(100, 120, 280, 330, DAYW, rain=False, seed=52, curtain=None) + rug(800, 840, 700, "#4a3028")
    b += g(table(0, 0, 520, 180, "#d8d0bc"), 800, 640, 1.0) + cup(700, 655) + cup(880, 655) + plate(790, 650, "#b8602c")
    b += lady(520, 890, 1.7, dress="#a8486a", arm=[(40, 20), (120, 6)]) + velchaninov(1110, 890, 1.75, flip=-1, arm=[(-30, 40), (-90, 40)], tilt=-3)
    b += man(1440, 890, 1.55, flip=-1, coat="#2c3a6a", trousers="#c8c0b0", hair="#6a4a2a", style="short", sit=True, tilt=14, seat="#4a2e1c")
    b += pavel(250, 890, 1.55, flip=1, hat=True, arm=[(30, 60), (60, 80)])
    return b


@pic("17_05_platform_talk")
def p():
    b = n7_station() + n7_train(1060, 680, 1.15)
    b += velchaninov(640, 890, 1.8, flip=1, arm=[(70, -4), (130, -50)], arm2=[(30, 40), (70, 70)])
    b += pavel(950, 890, 1.8, flip=-1, hat=True, tilt=-6, arm=[(-30, 50), (-20, 70)], arm2=[(-10, 40), (-30, 30)])
    b += g(woman(0, 0, 1.0, 1, "#a8486a", "#6a4a2a", "bun"), 1290, 612, 1.0, 1)
    return b


@pic("17_06_the_scarred_hand")
def p():
    b = n7_station("dusk") + rect(0, 0, W, 900, "#2a1a30", e=op(.12)) + glow(1000, 480, 500, "#ffd9a0", .25)
    b += velchaninov(520, 900, 2.0, flip=1, tilt=2, arm=[(80, 20), (210, 14)], arm2=[(30, 40), (50, 80)])
    b += pavel(1080, 900, 2.0, flip=-1, hat=True, tilt=-8, arm=[(-10, 70), (6, 40)], arm2=[(-8, 70), (0, 40)])
    b += g(ell(0, 0, 24, 18, SKIN) + path("M-14 -4 L12 6", "none", "#a8484a", 5), 735, 600, 1.0)
    return b


@pic("17_07_train_leaves")
def p():
    b = n7_station("dusk") + rect(0, 0, W, 900, "#20203a", e=op(.1))
    b += n7_train(1050, 700, 1.3) + "".join(circ(1550 - i * 30, 300 - i * 20, 60 + i * 14, "#dcd6d0", op(.5 - i * .06)) for i in range(5))
    b += pavel(1020, 715, 1.45, flip=-1, hat=True, tilt=10, arm=[(-60, -20), (-90, -60)])
    b += velchaninov(400, 900, 1.8, flip=1, tilt=2, arm=[(24, 70), (24, 108)])
    return b


scene("XVII", 1, "17_01_railway_carriage", "Two years later Velchaninov, calmer and altered, rides alone in a railway carriage on a bright summer day.")
scene("XVII", 2, "17_02_station_scandal", "At a station a showily dressed lady drags a drunk young uhlan along while Velchaninov watches the scuffle with a merchant.")
scene("XVII", 14, "17_03_pavel_appears", "In the station hall Pavel Pavlovich in his crape hat freezes in terror before the laughing Velchaninov while his wife sits with the drunk uhlan.")
scene("XVII", 33, "17_04_buffet_invitation", "Over coffee at the station Lipochka invites Velchaninov to their country house while Pavel Pavlovich hovers, sent off for coffee and broth.")
scene("XVII", 36, "17_05_platform_talk", "On the platform beside the train Velchaninov teases the cringing Pavel Pavlovich, who anxiously glances at the carriage where his wife calls.")
scene("XVII", 63, "17_06_the_scarred_hand", "Velchaninov holds out his scarred left palm to Pavel Pavlovich, who has pulled back his own hand, both men pale as the third bell rings.")
scene("XVII", 70, "17_07_train_leaves", "Pavel Pavlovich leaps onto the departing train while Velchaninov is left alone on the empty platform.")

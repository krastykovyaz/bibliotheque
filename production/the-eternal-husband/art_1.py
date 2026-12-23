"""Pictures for chapters I, II, III of The Eternal Husband (author 1). Helpers are prefixed n1_."""
from characters import *
from picreg import pic, scene

WN = ("#a3bbb0", "#ebe7cc")      # white-night sky, pale green-grey to cream


# ------------------------------------------------------------------ helpers
def n1_room(night=True, lit=False, seed=3, bed_=True):
    """A shabby rented room in Petersburg: striped wall, a window with the white night (or hot day), a bed, a small table."""
    sk = WN if night else ("#c8d0c0", "#f4ecd0")
    b = wall("#7e7a5c", "#706c50", "#3a2a1e", 640) + window(1090, 110, 300, 380, sk, rain=False, seed=seed, curtain="#5a4a4a", garden=False)
    b += glow(1240, 300, 520, "#dfe6cc", .22) + frame(210, 160, 200, 150, "#4a5a50") + rug(700, 840, 640, "#4a2e30")
    if bed_:
        b += bed(330, 700, 1.0, "#5a3a3a")
    if lit:
        b += glow(800, 480, 500, "#ffc873", .3)
    return b


def n1_seat(fn, x, y, s=1.0, flip=1, **k):
    """A person sitting on a plain chair."""
    return chair(x, y, s, flip=flip) + fn(x, y, s, flip, sit=True, **k)


def n1_hat(x, y, s=1.0, flip=1, tilt=0):
    """Round hat with the black crape band (as a prop). (x, y) = the middle of the brim."""
    b = ell(0, 0, 54, 12, "#17171c") + rect(-32, -42, 64, 44, "#1c1c22", 8) + rect(-33, -16, 66, 14, "#050507") + path("M33 -12 q28 8 22 44 q-8 -22 -22 -26 Z", "#050507") + ell(-10, -40, 14, 4, "#3a3a44", op(.6))
    return g(b, x, y, s, flip)


def n1_hp(x, y, s, flip, dx, dy, sit=False, tall=.94, k=.93):
    """Global position of a hand of pavel(): (dx, dy) from his shoulder in local units."""
    s2 = s * k
    sh = (-100 if sit else -140 * tall) - 122 * tall
    return x + dx * s2 * flip, y + (sh + dy) * s2


def n1_street(seed=1, sky_cols=WN, shops=True, trees=False):
    """A street of tall Petersburg houses with shopfronts, cobbles, lamp posts."""
    r = R(seed)
    b = vgrad(0, 0, W, 640, *sky_cols)
    cols = ["#c9b896", "#b8a88a", "#a8b0a0", "#d4c4a0", "#9ea4a8", "#c8b090", "#b9a6a0"]
    x = -40
    while x < W:
        w, h = r.randint(210, 300), r.randint(360, 520)
        c = r.choice(cols)
        b += rect(x, 640 - h, w, h, c) + rect(x - 6, 640 - h - 14, w + 12, 16, "#00000030")
        for row in range((h - 120) // 92):
            for col in range(max(2, (w - 30) // 72)):
                b += rect(x + 22 + col * 70, 640 - h + 30 + row * 92, 36, 56, r.choice(["#56626c", "#56626c", "#e6d8a0"]), 3) + rect(x + 18 + col * 70, 640 - h + 24 + row * 92, 44, 8, "#00000030")
        if shops:
            b += rect(x + 8, 540, w - 16, 100, "#3a2e28") + path(f"M{x+4} 540 L{x+w-4} 540 L{x+w-18} 572 L{x+18} 572 Z", r.choice(["#7a3a34", "#3a5a4a", "#8a6a34"])) + rect(x + 28, 580, w - 56, 56, "#d9c590", e=op(.55))
        x += w
    b += vgrad(0, 640, W, 260, "#8c887c", "#4e4a44") + "".join(line(800 + (xx - 800) * .08, 640, xx, H, "#00000044", 3) for xx in range(-700, 2400, 190))
    b += "".join(line(0, yy, W, yy, "#00000022", 2) for yy in (700, 770, 850))
    for lx in (330, 1280):
        b += line(lx, 660, lx, 360, "#1e1c22", 9) + rect(lx - 18, 330, 36, 36, "#e8dca0", 4) + glow(lx, 350, 90, "#fff0b0", .3)
    if trees:
        b += tree(140, 700, 330, seed=seed) + tree(1470, 700, 330, seed=seed + 1)
    return b


def n1_courtyard():
    """A dusty Petersburg courtyard: high yellow walls, window rows, a well, washing lines, a gate to the street."""
    b = vgrad(0, 0, W, 900, "#c9b98e", "#ece0b8")
    b += rect(0, 0, 460, 700, "#c7a964") + rect(1140, 0, 460, 700, "#b9996a") + rect(460, 80, 680, 520, "#d6c08a")
    r = R(5)
    for xx0, xx1 in ((20, 440), (1160, 1580), (480, 1120)):
        for row in range(5):
            for xx in range(xx0, xx1 - 50, 78):
                b += rect(xx, 110 + row * 110, 40, 64, r.choice(["#4a4a50", "#5a5a60", "#e3cf8a"]), 3)
    b += rect(0, 700, W, 200, "#a39172") + "".join(ell(r.uniform(0, W), r.uniform(720, 890), r.uniform(30, 90), 7, "#8a7a5a", op(.5)) for _ in range(22))
    b += rect(640, 520, 320, 180, "#3a2e28") + path("M620 520 Q800 410 980 520 Z", "#3a2e28") + rect(690, 560, 220, 140, "#a9bdb0", e=op(.5))
    b += line(60, 300, 420, 340, "#4a3a2a", 3) + "".join(rect(100 + i * 80, 304 + i * 4, 50, 70, c) for i, c in enumerate(("#f4efe2", "#c8d0e0", "#f4efe2", "#d8b8b0")))
    b += g(rect(-50, -70, 100, 70, "#6a5a4a") + ell(0, -70, 50, 12, "#3a3228") + line(-50, -70, -50, -170, "#3a2a1c", 8) + line(50, -70, 50, -170, "#3a2a1c", 8) + rect(-60, -180, 120, 14, "#3a2a1c"), 400, 880, 1)
    return b


def n1_stairs():
    """A dark stair going down to the left, a lit door on the top landing at the right."""
    b = vgrad(0, 0, W, 900, "#3a3a3c", "#1c1a1c") + rect(0, 0, 160, 900, "#2a2a2e")
    b += rect(1020, 160, 580, 500, "#6a6454") + rect(1100, 190, 260, 470, "#2a2018") + rect(1120, 210, 220, 450, "#e6dcb0", e=op(.5)) + glow(1230, 450, 400, "#ffe0a0", .3)
    b += rect(1020, 660, 580, 240, "#4a4438")
    for i in range(9):
        x = 160 + i * 100
        b += rect(x, 820 - i * 36 - 10, 110, 90 + i * 36, "#5a5448" if i % 2 else "#4e483e") + rect(x, 820 - i * 36 - 10, 110, 10, "#8a8270")
    b += path("M120 640 L1000 280 L1000 330 L120 700 Z", "#14100e") + "".join(line(160 + i * 110, 660 - i * 40, 160 + i * 110, 760 - i * 40, "#14100e", 8) for i in range(8))
    b += glow(500, 120, 300, "#b8c8b8", .25)
    return b


def n1_resto():
    """A cheap Petersburg restaurant in the afternoon heat: warm walls, two windows on a hot street, tables with cloths, hanging lamps."""
    b = wall("#8a6a4a", "#7a5a3c", "#3a2418", 640) + window(130, 130, 300, 360, ("#e8dca0", "#f6ecc0"), rain=False, curtain="#6a2a2c", garden=False) + window(1170, 130, 300, 360, ("#e8dca0", "#f6ecc0"), rain=False, curtain="#6a2a2c", garden=False)
    b += glow(280, 300, 400, "#fff0b0", .35) + glow(1320, 300, 400, "#fff0b0", .35)
    for lx in (620, 1000):
        b += line(lx, 0, lx, 130, "#2a1a14", 4) + lamp(lx, 190, .5, "#d89a40", halo=False) + glow(lx, 150, 160, "#ffc873", .3)
    b += g(table(0, 0, 220, 100), 700, 690, 1) + g(table(0, 0, 200, 100), 1300, 720, 1) + g(table(0, 0, 200, 100), 160, 740, 1)
    return b


def n1_hall():
    """The dark entrance hall of the lodging: a door on the stairs, a bell on a cord, a coat hook."""
    b = wall("#4a4238", "#3e362c", "#241a14", 660) + rect(180, 120, 300, 540, "#2a1e16") + rect(196, 138, 268, 522, "#c8d0c0", e=op(.18)) + rect(1220, 140, 20, 520, "#1e1610")
    b += line(900, 0, 900, 280, "#2a2018", 3) + path("M880 280 L920 280 L930 330 L870 330 Z", "#b58a42") + circ(900, 336, 7, "#8a6a30") + line(1000, 220, 1000, 330, "#2a2018", 8) + path("M960 330 L1040 330 L1030 280 L970 280 Z", "#3a2a1c")
    b += glow(700, 420, 520, "#ffc873", .16)
    return b


# ------------------------------------------------------------------ CHAPTER I
@pic("01_01_lawsuit_papers")
def p():
    b = study(False) + glow(700, 400, 600, "#fff0b0", .12)
    b += "".join(paper_sheet(x, y, 70, 46, r) for x, y, r in ((650, 622, -8), (730, 626, 6), (860, 620, -3), (950, 624, 10))) + paper_sheet(300, 800, 90, 60, 20) + paper_sheet(380, 850, 90, 60, -14)
    b += n1_seat(velchaninov, 540, 820, 1.5, 1, arm=[(30, 80), (170, 106)], arm2=[(40, 70), (120, 114)])
    return b
scene("I", 1, "01_01_lawsuit_papers", "Velchaninov sits at his desk in a stuffy room, buried in lawsuit papers.")


@pic("01_02_velchaninov_at_window")
def p():
    b = n1_room(True, False, 7) + g(table(0, 0, 220, 100, "#7a5a3a"), 640, 690, 1) + candle(640, 690, .9)
    b += velchaninov(930, 900, 1.75, 1, arm=[(30, 70), (80, 30)], arm2=[(20, 60), (60, 20)])
    return b
scene("I", 2, "01_02_velchaninov_at_window", "In his rented room in the white night, Velchaninov stands at the window, a tall, stout, bearded man in a dark frock coat, restless with memories.")


@pic("01_03_night_remembering")
def p():
    b = n1_room(True, False, 9) + glow(500, 520, 380, "#cdd8c0", .15)
    b += n1_seat(velchaninov, 760, 900, 1.7, -1, arm=[(70, 90), (40, -30)], arm2=[(10, 80), (-20, 120)], tilt=-6)
    return b
scene("I", 3, "01_03_night_remembering", "At night Velchaninov sits hunched in a chair, his head in his hand, tormented by memories.")


@pic("01_04_old_clerk_memory")
def p():
    b = drawing_room(True, 4) + rect(0, 0, W, H, "#ffe0a0", e=op(.08))
    b += velchaninov(430, 860, 1.5, 1, arm=[(50, 40), (110, 10)], arm2=[(10, 70), (-10, 110)]) + man(860, 880, 1.4, -1, coat="#5a5a58", trousers="#3a3a3a", hair="#d8d8d4", style="bald", wide=.9, tilt=10, arm=[(10, 70), (20, 120)], arm2=[(10, 70), (30, 110)])
    b += woman(1130, 880, 1.3, -1, dress="#8a7a8a", hair="#7a5a38", style="bun", tilt=10, arm=[(10, 40), (-6, -30)]) + lady(1360, 860, 1.2, -1) + stranger(190, 860, 1.2, 1)
    return b
scene("I", 6, "01_04_old_clerk_memory", "In a remembered drawing room, Velchaninov mocks a small grey old clerk before the guests while the old man's daughter weeps.")


@pic("01_05_shabby_walk")
def p():
    b = n1_street(3) + velchaninov(800, 890, 1.55, 1, coat="#3a3f52", arm=[(24, 70), (30, 120)], arm2=[(-26, 70), (-20, 120)])
    b += bagautov(260, 800, .95, 1) + lady(1330, 780, .9, -1)
    return b
scene("I", 8, "01_05_shabby_walk", "Velchaninov, going carelessly dressed on foot along a dusty street, passes an old acquaintance who looks him over.")


@pic("01_06_dusty_courtyard")
def p():
    b = n1_courtyard() + velchaninov(780, 890, 1.6, 1, arm=[(30, 70), (60, 80)], arm2=[(-16, 70), (-10, 118)])
    return b
scene("I", 11, "01_06_dusty_courtyard", "Through the dusty courtyard of his house in the summer heat Velchaninov walks out, thinking of leaving for the south.")


# ------------------------------------------------------------------ CHAPTER II
@pic("02_01_restaurant_hat")
def p():
    b = n1_resto() + g(table(0, 0, 360, 170, "#ece6d4"), 820, 640, 1) + plate(800, 650) + cup(920, 636)
    b += n1_seat(velchaninov, 560, 870, 1.5, 1, arm=[(70, 60), (150, 100)], arm2=[(40, 90), (80, 130)])
    b += servant(1330, 840, 1.15, -1, coat="#e8e4d8", arm=[(0, 60), (40, 60)])
    b += pavel(300, 560, .5, 1, hat=True)
    return b
scene("II", 1, "02_01_restaurant_hat", "In a hot restaurant Velchaninov drops his soup spoon, struck by the thought of the man with the crape on his hat.")


@pic("02_02_corner_crape_man")
def p():
    b = n1_street(5) + velchaninov(420, 880, 1.55, 1, arm=[(24, 70), (30, 120)], arm2=[(-10, 70), (-10, 120)])
    b += pavel(1120, 840, 1.4, -1, hat=True, arm=[(8, 60), (10, 110)], arm2=[(-8, 60), (4, 110)])
    return b
scene("II", 7, "02_02_corner_crape_man", "On a street corner a small man with a crape band on his round hat passes Velchaninov and looks at him strangely hard.")


@pic("02_03_crape_hat_crowd")
def p():
    b = n1_street(6, ("#b4bfb0", "#eee8cc"))
    for x, y, s_, f in ((200, 790, .8, 1), (420, 810, .85, -1), (640, 790, .75, 1), (1000, 800, .8, -1), (1180, 790, .75, 1)):
        b += man(x, y, s_, f, coat="#4a4048", trousers="#2a2630", hair="#6a5a40") if x % 2 else lady(x, y, s_, f)
    b += velchaninov(470, 880, 1.2, 1, arm=[(20, 70), (24, 118)], arm2=[(-10, 70), (-8, 118)]) + pavel(1280, 900, 2.0, -1, hat=True)
    return b
scene("II", 8, "02_03_crape_hat_crowd", "In the street crowd the crape-banded hat turns up again, and Velchaninov, uneasy, glances back at it.")


@pic("02_04_official_dacha_street")
def p():
    b = n1_street(8, ("#bfd0b8", "#f0e8c8"), shops=False, trees=True)
    b += man(1000, 860, 1.5, -1, coat="#3a3a40", trousers="#2a2a30", hair="#9a9a96", style="bald", wide=1.25, arm=[(30, 60), (50, 90)], arm2=[(-10, 70), (-14, 118)])
    b += velchaninov(480, 880, 1.6, 1, arm=[(50, 40), (110, 20)], arm2=[(10, 70), (20, 120)]) + pavel(1370, 700, .8, -1, hat=True)
    return b
scene("II", 13, "02_04_official_dacha_street", "Velchaninov hurries beside a reluctant councillor on a leafy road while the man with the crape hat watches from across the way.")
scene("II", 15, "02_01_restaurant_hat")


@pic("02_05_shout_in_street")
def p():
    b = n1_street(11) + pavel(360, 850, 1.1, -1, hat=True, arm=[(0, 60), (4, 112)], arm2=[(-6, 60), (-4, 112)])
    b += velchaninov(1100, 890, 1.6, -1, arm=[(70, 20), (140, -30)], arm2=[(0, 80), (0, 120)]) + lady(780, 780, .9, 1) + stranger(1440, 780, .9, -1)
    return b
scene("II", 17, "02_05_shout_in_street", "Velchaninov shouts after the man with the crape hat, who hurries away down the street while passers-by stare.")


@pic("02_06_lodging_evening")
def p():
    b = n1_room(False, True, 12) + g(table(0, 0, 240, 100, "#7a5a3a"), 760, 700, 1) + lamp(760, 690, .7, "#d89a40")
    b += velchaninov(520, 890, 1.6, 1, arm=[(20, 70), (30, 118)], arm2=[(30, 50), (80, 70)]) + mavra(1250, 880, 1.4, -1)
    return b
scene("II", 22, "02_06_lodging_evening", "Evening in his stuffy rented rooms: Velchaninov comes home tired while the old servant stands by to meet him.")


@pic("02_07_fever_dream")
def p():
    b = n1_room(True, False, 14, bed_=False) + rect(0, 0, W, H, "#5a1a20", e=op(.22)) + bed(1180, 760, 1.2, "#3a2a3a") + man(1190, 640, 1.0, -1, coat="#4a4a5a", sit=True, arm=[(20, 50), (60, 70)])
    for i, (x, y, s_) in enumerate(((560, 700, 1.0), (700, 740, 1.15), (440, 780, 1.1), (820, 700, .9), (330, 720, .95), (960, 760, 1.2))):
        b += man(x, y, s_, 1 if i % 2 else -1, coat="#1e1c26", trousers="#16141c", hair="#2a2024", style="short", arm=[(10, 70), (16, 118)])
    b += line(1000, 0, 1000, 240, "#2a2018", 3) + path("M980 240 L1020 240 L1030 290 L970 290 Z", "#b58a42")
    return b
scene("II", 24, "02_07_fever_dream", "In a feverish dream Velchaninov lies in bed while a crowd of dark figures files into his room and accuses him.")


@pic("02_08_night_candle_room")
def p():
    b = n1_hall() + velchaninov(700, 900, 1.8, -1, coat="#d8d2c4", trousers="#cfc9b8", arm=[(70, 50), (110, 10)], arm2=[(10, 70), (0, 120)])
    cx, cy = 700 - 110 * 1.8 * 1.04 * 1 - 40, 900 - (272 - 10) * 1.8 * 1.04
    b += candle(cx, cy + 60, .5)
    return b
scene("II", 25, "02_08_night_candle_room", "Awakened in the night, Velchaninov, in his shirt, stands with a candle in the dark hall beside the motionless bell and the open door to the stairs.")


@pic("02_09_window_watching")
def p():
    b = n1_room(True, False, 15, bed_=False) + window(1000, 100, 420, 520, ("#a3bbb0", "#e0dcc0"), rain=False, seed=3, curtain=None, garden=False)
    b += rect(1000, 460, 420, 160, "#8a8678") + rect(1000, 330, 160, 130, "#b9a98a") + rect(1260, 300, 160, 160, "#c9b896") + rect(1000, 580, 420, 40, "#6a665c")
    b += pavel(1180, 588, .62, -1, hat=True) + rect(0, 0, 30, 0, "#000")
    b += rect(830, 100, 160, 540, "#7e7a5c") + velchaninov(640, 900, 1.8, 1, tilt=8, arm=[(60, 10), (120, -40)], arm2=[(10, 70), (0, 118)])
    return b
scene("II", 32, "02_09_window_watching", "Velchaninov hides beside the window and sees the man with the crape hat on the empty pavement opposite, about to cross to his house.")


@pic("02_10_door_hook")
def p():
    b = n1_hall() + rect(120, 100, 400, 560, "#3a2a1c") + rect(140, 120, 360, 520, "#4a3626") + rect(430, 360, 40, 8, "#b58a42") + path("M420 380 L470 380 L470 410 L440 410", "none", "#8a8a90", 6)
    b += velchaninov(940, 900, 2.0, -1, coat="#d8d2c4", trousers="#cfc9b8", tilt=-6, arm=[(60, 80), (120, 100)], arm2=[(40, 40), (100, 0)])
    return b
scene("II", 33, "02_10_door_hook", "In the dark hall Velchaninov waits with his hand ready at the door hook, listening to the stranger creep up the stairs.")


# ------------------------------------------------------------------ CHAPTER III
@pic("03_01_threshold_meeting")
def p():
    b = n1_room(True, False, 16, bed_=False) + rect(0, 0, 640, H, "#2c2a2e") + rect(520, 90, 160, 800, "#2a1c14") + rect(540, 110, 120, 790, "#bfc8b8", e=op(.35))
    b += glow(320, 400, 380, "#cfd8c4", .25)
    b += pavel(300, 900, 1.9, 1, hat=True, arm=[(0, 70), (0, 118)], arm2=[(10, 60), (40, 40)]) + velchaninov(930, 900, 1.8, -1, coat="#d8d2c4", trousers="#cfc9b8", arm=[(0, 70), (-20, 118)], arm2=[(-10, 60), (-20, 110)])
    return b
scene("III", 1, "03_01_threshold_meeting", "Velchaninov, in his shirt, stands face to face with the man with the crape hat on the threshold of his door.")


@pic("03_02_hat_with_crape")
def p():
    b = n1_room(True, False, 17, bed_=False) + g(table(0, 0, 220, 100, "#7a5a3a"), 1230, 700, 1)
    hx, hy = n1_hp(430, 880, 1.8, 1, 130, 40, True)
    b += n1_seat(pavel, 430, 880, 1.8, 1, arm=[(70, 40), (130, 40)], arm2=[(30, 80), (30, 120)])
    b += n1_hat(hx + 30, hy - 8, 1.1) + velchaninov(1000, 900, 1.7, -1, arm=[(20, 80), (-30, 40)], arm2=[(0, 80), (-6, 120)])
    return b
scene("III", 10, "03_02_hat_with_crape", "Pavel Pavlovich, seated, holds out his hat with the black mourning band to show Velchaninov why he is in black.")


@pic("03_03_arms_spread")
def p():
    b = n1_room(True, False, 18) + glow(800, 450, 380, "#dfe6cc", .12)
    hx, hy = n1_hp(760, 900, 1.9, 1, 130, 20)
    b += pavel(760, 900, 1.9, 1, arm=[(70, 30), (130, 20)], arm2=[(-60, 40), (-120, 60)], tilt=-6) + n1_hat(hx + 24, hy + 4, 1.2, 1, 8)
    b += n1_seat(velchaninov, 1250, 900, 1.6, -1, arm=[(40, 60), (10, 110)])
    return b
scene("III", 21, "03_03_arms_spread", "Pavel Pavlovich stands with arms spread wide in grief, hat held out, while Velchaninov sits on the bed and a mocking smile crosses his face.")


@pic("03_04_cigarette_laughing")
def p():
    b = n1_room(True, True, 19) + g(table(0, 0, 160, 80, "#7a5a3a"), 820, 700, 1) + paper_sheet(830, 690, 70, 40, 5)
    b += n1_seat(velchaninov, 380, 890, 1.65, 1, arm=[(70, 50), (90, -40)], arm2=[(40, 80), (60, 120)], tilt=-8) + n1_seat(pavel, 1230, 880, 1.6, -1, arm=[(10, 60), (-10, 100)], arm2=[(10, 80), (0, 110)], tilt=-4)
    b += path("M480 440 q20 -30 0 -60 q-20 -30 10 -60", "none", "#e8e8e0", 4, op(.5))
    return b
scene("III", 31, "03_04_cigarette_laughing", "Velchaninov laughs aloud and lights a cigar while Pavel Pavlovich, seated opposite, offers his pock-marked explanation.")


@pic("03_05_grief_speech")
def p():
    b = n1_room(True, False, 20, bed_=False)
    b += velchaninov(1330, 760, 1.0, -1, coat="#2a2e48", arm=[(20, 60), (10, 90)], arm2=[(0, 70), (0, 118)], tilt=-4)
    b += n1_seat(pavel, 640, 900, 2.1, 1, arm=[(30, 80), (40, 60)], arm2=[(10, 70), (30, 40)], tilt=8)
    return b
scene("III", 49, "03_05_grief_speech", "Pavel Pavlovich, sitting close in the foreground, talks of his lonely grief with a hand to his chest while Velchaninov listens darkly by the window.")


@pic("03_06_you_have_changed")
def p():
    b = n1_room(True, False, 21, bed_=False) + frame(560, 170, 150, 120, "#4a5a50")
    b += velchaninov(620, 900, 1.8, 1, arm=[(70, 40), (150, 20)], arm2=[(0, 70), (0, 118)]) + n1_seat(pavel, 1180, 890, 1.55, -1, arm=[(10, 70), (-30, 20)], arm2=[(10, 70), (10, 110)], tilt=-5)
    return b
scene("III", 57, "03_06_you_have_changed", "Velchaninov stops short before the seated Pavel Pavlovich and tells him how much he has changed, while Pavel giggles with delight.")


@pic("03_07_hat_over_face")
def p():
    b = n1_room(True, False, 22, bed_=False) + glow(1000, 400, 400, "#dfe6cc", .12)
    hx, hy = n1_hp(1130, 900, 1.9, -1, 70, -20)
    b += velchaninov(430, 900, 1.7, 1, tilt=3, arm=[(10, 70), (20, 118)], arm2=[(30, 60), (40, 50)])
    b += pavel(1130, 900, 1.9, -1, tilt=12, arm=[(40, 20), (70, -20)], arm2=[(30, 30), (66, -10)]) + n1_hat(hx - 20, hy - 10, 1.3, 1, -14)
    return b
scene("III", 68, "03_07_hat_over_face", "Pavel Pavlovich, carried away, hides his face behind his hat and cries out about the past while Velchaninov listens with disgust.")


@pic("03_08_bagautov_memory")
def p():
    b = drawing_room(True, 8) + rect(0, 0, W, H, "#ffe0a0", e=op(.07)) + g(table(0, 0, 400, 150, "#e9e2d0"), 800, 690, 1) + samovar(880, 690, .9) + cup(700, 676) + cup(1000, 676)
    b += natalya_v(560, 900, 1.5, 1, arm=[(30, 60), (60, 70)]) + bagautov(360, 900, 1.6, 1, tilt=6, arm=[(60, 50), (100, 30)]) + pavel(1250, 900, 1.5, -1, arm=[(30, 60), (60, 70)])
    return b
scene("III", 77, "03_08_bagautov_memory", "In a memory of the provincial town, the handsome Bagautov leans toward Natalya Vasilyevna at the tea table while her husband Pavel Pavlovich smiles on.")


@pic("03_09_farewell_on_stairs")
def p():
    b = n1_stairs() + pavel(580, 667, 1.35, 1, hat=True, tilt=0, arm=[(0, 60), (4, 110)], arm2=[(10, 60), (36, 40)]) + velchaninov(1190, 780, 1.55, -1, coat="#d8d2c4", trousers="#cfc9b8", arm=[(-30, 20), (-70, -60)], arm2=[(0, 70), (0, 118)])
    return b
scene("III", 85, "03_09_farewell_on_stairs", "Pavel Pavlovich, hat with crape on, goes smiling down the stairs while Velchaninov calls after him from the doorway above.")


@pic("03_10_locked_door")
def p():
    b = n1_room(True, False, 23) + rect(120, 90, 220, 570, "#3a2a1c") + rect(136, 106, 188, 540, "#4a3626") + path("M300 380 L330 380 L330 400", "none", "#8a8a90", 5)
    b += glow(1240, 300, 500, "#f4e8c0", .2) + velchaninov(850, 900, 1.7, 1, coat="#d8d2c4", trousers="#cfc9b8", tilt=-3, arm=[(10, 70), (40, 50)], arm2=[(0, 70), (0, 118)])
    return b
scene("III", 101, "03_10_locked_door", "Alone in the pale morning light, Velchaninov has slammed and hooked the door and stands in the middle of his room before throwing himself on the bed.")

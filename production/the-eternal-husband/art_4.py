"""Chapters X (At the cemetery) and XI (Pavel Pavlovich marries) of The Eternal Husband."""
from characters import *
from picreg import pic, scene

PALE = ("#8fa6a4", "#d9d5b8")


# ---------------------------------------------------------------- helpers (prefix n4_)
def n4_street(sky_cols=PALE, lit=0.3, seed=3, ground="#5d5b55"):
    r = R(seed)
    b = vgrad(0, 0, W, 560, *sky_cols) + rect(0, 520, W, 380, ground)
    b += "".join(rect(x, 250 + (x % 3) * 20, 120, 300, c) for x, c in ((560, "#8d8a7c"), (690, "#9a9484"), (830, "#858676"), (950, "#948f80")))
    for x0, x1, top, col in ((0, 500, 60, "#7d7a6e"), (1130, 1600, 90, "#76786c")):
        b += rect(x0, top, x1 - x0, 520 - top, col) + rect(x0, 500, x1 - x0, 22, "#5a574e")
        for yy in range(top + 40, 460, 90):
            for xx in range(x0 + 30, x1 - 50, 90):
                b += rect(xx, yy, 44, 60, "#f2cf86" if r.random() < lit else "#4c5360") + line(xx + 22, yy, xx + 22, yy + 60, col, 3)
    b += "".join(line(x, 520, x + (x - 800) * 1.4, H, "#00000030", 3) for x in range(560, 1060, 60))
    b += "".join(rect(x, 560 + (x % 5) * 6, 70, 8, "#00000022") for x in range(200, 1500, 190))
    b += rect(430, 360, 8, 200, "#2a2a2c") + circ(434, 352, 12, "#f5e6a8") + glow(434, 352, 90, "#ffe9a0", .35)
    return b


def n4_lying(x, y, s=1.0, cover="#e6dfcf", dress=None):
    """Lisa lying (head at x,y), body to the right."""
    b = ell(-14, -8, 52, 42, "#ecd9a6") + ell(0, 0, 40, 38, "#efd8c4") + path("M-6 4 q10 -8 20 0 M18 4 q10 -8 20 0".replace("M-6", "M-12").replace("q10", "q8", 1), "none", "#5a4a4a", 3)
    b += path("M20 20 C60 -10 330 -6 340 22 L336 48 L30 48 Z", dress or cover) + ell(310, 30, 40, 18, dress or cover)
    return g(b, x, y, s)


def n4_hat(x, y, s=1.0, flip=1):
    return g(ell(0, 0, 44, 8, "#17121a") + rect(-26, -34, 52, 34, "#17121a", 6) + rect(-27, -12, 54, 9, "#050507"), x, y, s, flip)


def n4_calash(x, y, s=1.0, flip=1):
    b = path("M-150 -120 L-150 -190 C-100 -200 -40 -200 60 -170 L170 -150 L170 -110 Z", "#1e2230") + rect(-150, -120, 320, 30, "#171a26", 10)
    b += path("M-150 -190 C-190 -180 -190 -110 -150 -110", "#2a2e40") + rect(-140, -135, 290, 18, "#7a2a34", 6)
    b += carriage_wheel(-95, -56, 56) + carriage_wheel(105, -56, 52) + line(170, -100, 330, -88, "#17121a", 8)
    b += rect(-150, -190, 12, 70, "#2a2e40") + path("M-60 -250 q-30 40 0 60", "none", "#17121a", 3)
    return g(b, x, y, s, flip)


def n4_dacha_room(lit=False, night=False):
    return wallroom("#a39a7c", "#948b6e", lit=lit, night=night, seed=5, rugcol="#5a3a3c", curtain="#7a4a4a", wx=1130)


def n4_money(x, y):
    return "".join(rect(x + i * 14, y - i * 3, 70, 34, c, 3) for i, c in enumerate(("#a8b08a", "#b9a47a", "#9fb09a")))


# ---------------------------------------------------------------- X
@pic("10_01_fever")
def p():
    b = n4_dacha_room(night=False) + rect(0, 0, W, H, "#1a1a3a", 0, op(.22))
    b += bed(900, 770, 1.35, "#7a3a44", "#ece6d6") + n4_lying(660, 580, 1.2, "#e6dfcf", "#e6dfcf") + glow(660, 570, 120, "#ffb090", .35)
    b += g(table(0, 0, 150, 90, "#6a4a30"), 1360, 690, 1.0) + candle(1360, 664, 1.6) + glow(1360, 600, 200, "#ffc873", .4)
    b += velchaninov(430, 800, 1.3, 1, sit=True, seat="#4a2e1c", tilt=-6, arm=[(30, 60), (130, 70)]) + klavdia(1220, 840, 1.25, -1, arm=[(10, 30), (-20, -40)])
    return b


@pic("10_02_laid_out")
def p():
    b = n4_dacha_room(night=False) + rect(0, 0, W, H, "#1a2040", 0, op(.28))
    b += g(table(0, 0, 640, 160, "#d8d0c0"), 800, 640, 1.0) + g(n4_lying(0, 0, 1.0, "#f6f2ea", "#f6f2ea"), 560, 600, 1.0)
    b += "".join(circ(540 + i * 36, 606 + (i % 2) * 6, 11, c) for i, c in enumerate(("#e8a0b0", "#f4e8a0", "#a0c8e8", "#f0f0f0", "#e8a0b0"))) + path("M520 640 q-60 20 -100 10", "none", "#6a8a5a", 6)
    b += "".join(candle(x, 600, 1.7) + glow(x, 520, 150, "#ffc873", .35) for x in (330, 1130)) + g(table(0, 0, 100, 60, "#6a4a30"), 330, 700, 1.0)
    b += klavdia(1250, 860, 1.3, -1, arm=[(0, 40), (-30, 10)], arm2=[(-8, 60), (-24, 20)]) + velchaninov(230, 870, 1.5, 1, arm=[(20, 70), (90, 100)], tilt=-8)
    return b


@pic("10_03_night_search")
def p():
    b = n4_street(("#6f8590", "#bfc6b0"), .25, 4) + rect(0, 0, W, H, "#101830", 0, op(.2))
    b += velchaninov(640, 880, 1.45, 1, arm=[(30, 60), (80, 40)]) + lady(1000, 870, 1.3, -1, dress="#b04a5a", hair="#6a3a2a", arm=[(30, 40), (-50, 60)])
    b += line(1460, 520, 1460, 700, "#2a2a2c", 6) + glow(1462, 510, 80, "#ffe9a0", .3)
    return b


@pic("10_04_drunk_kerb")
def p():
    b = n4_street(("#5f7380", "#a9b4a8"), .5, 6) + rect(0, 0, W, H, "#101830", 0, op(.22))
    b += rect(780, 760, 100, 110, "#6a6860", 14) + rect(770, 750, 120, 24, "#7a786e", 10)
    b += pavel(780, 760, 1.5, 1, sit=True, arm=[(20, 50), (70, 40)], tilt=14) + n4_hat(788, 372, 1.39) + woman(1130, 880, 1.25, -1, dress="#a84a62", hair="#4a2a22", arm=[(-30, 50), (-80, 20)])
    b += velchaninov(430, 890, 1.6, 1, arm=[(50, 40), (120, 60)]) + glow(430, 700, 300, "#ffc873", .12)
    return b


@pic("10_05_trembling_hand")
def p():
    b = n4_street(("#4d5f72", "#8b98a2"), .35, 8) + rect(0, 0, W, H, "#0c1228", 0, op(.35)) + glow(900, 520, 380, "#d8e0c8", .22)
    b += pavel(930, 910, 1.85, 1, hat=True, arm=[(60, -20), (100, -110)], tilt=6) + velchaninov(330, 910, 1.7, 1, arm=[(20, 10), (50, -40)], tilt=-6)
    return b


@pic("10_06_letter")
def p():
    b = n4_dacha_room(night=False) + g(table(0, 0, 420, 150, "#e9e2d0"), 800, 650, 1.0) + n4_money(840, 650) + paper_sheet(700, 630, 90, 120, -8)
    b += klavdia(1100, 860, 1.35, -1, arm=[(-10, 50), (-70, 60)], arm2=[(-12, 70), (-60, 90)]) + man(470, 880, 1.4, 1, coat="#2f4a3a", trousers="#2a2a30", hair="#4a3a2a", style="short", moust=None, arm=[(20, 70), (60, 120)])
    b += n4_hat(380, 720, .7) + glow(1130, 360, 240, "#fff2c8", .25)
    return b


@pic("10_07_sofa_days")
def p():
    b = wall("#6a6652", "#5e5a46", "#2e2018", 640) + window(1000, 120, 280, 340, ("#f0e8c0", "#fff6d8"), rain=False, seed=2, curtain="#5a4a3a", garden=False) + glow(1140, 300, 520, "#fff0b0", .35)
    b += sofa(520, 790, 520, "#4a3a3a") + velchaninov(520, 800, 1.55, 1, sit=True, tilt=12, arm=[(10, 70), (60, 120)], arm2=[(0, 80), (30, 130)])
    b += paper_sheet(1000, 830, 150, 110, 12) + paper_sheet(1180, 860, 140, 100, -20) + paper_sheet(1360, 820, 120, 90, 30) + books(1280, 700, 4) + rect(1250, 700, 220, 14, "#3a2a1c")
    return b


@pic("10_08_memory_lisa")
def p():
    b = wall("#6a6652", "#5e5a46", "#2e2018", 640) + window(560, 80, 520, 460, ("#e8d890", "#fff0c0"), rain=False, seed=3, curtain="#5a4a3a", garden=False) + glow(820, 300, 700, "#fff0b0", .35)
    b += velchaninov(1150, 880, 1.7, -1, tilt=8, arm=[(-30, 70), (-70, 20)]) + g(lisa(700, 900, 1.9, 1, arm=[(10, 40), (30, 60)]), 0, 0, 1.0, 1, op(.4)) + glow(700, 520, 260, "#ffffff", .3)
    return b


@pic("10_09_grave")
def p():
    b = vgrad(0, 0, W, 560, "#9ab0b8", "#f2d6a0", "#f8e6b8") + hill(520, "#6e8a5a", 4, 20) + grass(540, seed=7) + tree(160, 640, 420, seed=3) + tree(1450, 650, 400, seed=5)
    b += "".join(rect(x, y - 100, 12, 100, "#3a2a1c") + rect(x - 24, y - 80, 60, 10, "#3a2a1c") for x, y in ((330, 640), (520, 610), (1280, 630), (1110, 600)))
    b += ell(820, 760, 250, 60, "#5a4a30") + ell(820, 740, 220, 44, "#7a6a48") + "".join(circ(720 + i * 44, 735 + (i % 3) * 12, 9, c) for i, c in enumerate(("#e8a0b0", "#f4e8a0", "#f0f0f0", "#a0c8e8", "#e8a0b0", "#f4e8a0")))
    b += "".join(circ(1230 + (i % 4) * 22, 700 + (i // 4) * 24, 9, "#d86a8a") for i in range(8)) + ell(1270, 740, 70, 50, "#3f5a34", op(.8))
    b += velchaninov(540, 800, 1.5, 1, sit=True, tilt=24, arm=[(40, 80), (110, 100)])
    return b


@pic("10_10_tavern_road")
def p():
    b = vgrad(0, 0, W, 560, "#6d7b94", "#c8a88a", "#e8c89a") + hill(500, "#4e5a4a", 9, 22) + rect(0, 540, W, 360, "#6a604a") + tufts(5, 560, 900, 40, "#7a8a5a")
    b += rect(60, 300, 560, 280, "#6a4a30") + path("M30 310 L90 240 L590 240 L650 310 Z", "#3a2a22") + "".join(rect(100 + i * 180, 380, 120, 90, "#f2cf86") for i in range(3))
    b += glow(300, 430, 380, "#ffc873", .3) + g(path("M0 0 L0 -70 L40 -70 L40 0 Z", "#2a1c14"), 180, 560, 1.0)
    b += pavel(500, 860, 1.5, 1, hat=True, arm=[(50, 50), (110, 30)], arm2=[(-30, 50), (-60, 30)]) + velchaninov(1000, 870, 1.55, 1, tilt=-4, arm=[(10, 60), (30, 110)])
    return b


scene("X", 1, "10_01_fever", "Little Lisa lies burning with fever in a bed at the dacha while Velchaninov sits beside her and Klavdia Petrovna stands anxious by a candle.", fx="flicker", focus=[[.5, .6], [.45, .6], [.4, .62]])
scene("X", 4, "10_02_laid_out", "Dead Lisa lies on a table in the hall in a white dress with flowers in her folded hands, between two candles, Velchaninov and Klavdia Petrovna standing near.", fx="flicker")
scene("X", 5, "10_03_night_search", "Velchaninov searches the white-night streets of Petersburg with a girl who knows where Pavel Pavlovich drinks.")
scene("X", 7, "10_04_drunk_kerb", "A drunken Pavel Pavlovich in his crape hat sits on a street post held by a woman while Velchaninov looms over him with the news.")
scene("X", 12, "10_05_trembling_hand", "Pavel Pavlovich tries to cross himself with a shaking hand while Velchaninov, fist clenched, towers beside him in the night street.")
scene("X", 21, "10_06_letter", "At the dacha Klavdia Petrovna reads Pavel Pavlovich's polite letter with three hundred roubles brought by a neat official in uniform.")
scene("X", 22, "10_07_sofa_days", "Velchaninov lies slumped on his sofa in a stuffy room in the July heat, unanswered papers scattered on the floor.")
scene("X", 24, "10_08_memory_lisa", "At the sunlit window Velchaninov bows his head, haunted by the faint pale image of Lisa.")
scene("X", 25, "10_09_grave", "In the golden evening at the cemetery Velchaninov kneels at Lisa's small grave with fading wreaths and a wild rose bush nearby.")
scene("X", 26, "10_10_tavern_road", "At dusk on the road by the cemetery Pavel Pavlovich runs out of a wooden tavern after Velchaninov.", fx="flicker")
scene("XI", 1, "10_10_tavern_road")


# ---------------------------------------------------------------- XI
@pic("11_01_pavel_dandy")
def p():
    b = study(night=False, seed=8)
    b += pavel(900, 880, 1.6, -1, hat=False, coat="#d9cfb4", trousers="#c9c2ae", arm=[(20, 70), (40, 120)], arm2=[(-20, 60), (-60, 40)]) + specs(900, 880, 1.6, -1)
    b += chair(450, 880, 1.5, "#4a2e1c") + velchaninov(450, 880, 1.45, 1, sit=True, tilt=-4, arm=[(20, 70), (60, 120)])
    return b


@pic("11_02_pavel_asks")
def p():
    b = study(night=False, seed=9) + rect(0, 0, W, H, "#0000002a")
    b += pavel(1050, 910, 1.95, -1, coat="#d9cfb4", trousers="#c9c2ae", arm=[(-30, 60), (-80, 40)], arm2=[(-20, 70), (-70, 60)], tilt=8) + n4_hat(880, 720, .9)
    b += velchaninov(420, 900, 1.75, 1, tilt=-6, arm=[(10, 70), (30, 120)])
    return b


@pic("11_03_papirosa")
def p():
    b = wall("#5a4a3a", "#4e3e2e", "#2e2018", 640) + window(1160, 120, 260, 320, ("#a8b2a0", "#e0dcb8"), rain=False, seed=4, curtain="#3a4a3a") + frame(240, 160, 220, 150, "#4a5a50")
    b += sofa(380, 790, 440, "#5a2e34") + velchaninov(380, 770, 1.3, 1, sit=True, arm=[(20, 60), (60, 110)], tilt=-4)
    b += chair(960, 880, 1.55) + pavel(960, 880, 1.5, -1, coat="#d9cfb4", trousers="#c9c2ae", sit=True, arm=[(-20, 50), (-70, 10)], tilt=6)
    b += g(table(0, 0, 160, 90, "#6a4a30"), 700, 780, 1.0) + path("M650 740 q-20 -50 20 -90 q20 -30 -10 -60", "none", "#d0d0d0", 6, op(.4)) + rect(690, 762, 60, 8, "#c0b090")
    return b


@pic("11_04_begging")
def p():
    b = study(night=False, seed=11)
    b += pavel(620, 900, 1.9, 1, coat="#d9cfb4", trousers="#c9c2ae", arm=[(40, -10), (80, -90)], arm2=[(30, 20), (60, -60)], tilt=10)
    b += velchaninov(1100, 900, 1.75, -1, arm=[(10, 80), (-30, 60)], arm2=[(-20, 60), (-50, 70)], tilt=-4)
    return b


@pic("11_05_carriage_gate")
def p():
    b = vgrad(0, 0, W, 560, "#8fb0c4", "#e4eef2") + hill(500, "#7a8a6a", 6, 20) + grass(560, seed=5) + tree(120, 640, 420, seed=2) + tree(1480, 650, 420, seed=3)
    b += rect(0, 700, W, 200, "#a39a80") + rect(60, 400, 260, 300, "#d2c6a8") + path("M40 410 L190 300 L340 410 Z", "#6a4a3a") + rect(140, 520, 80, 180, "#4a3024")
    b += n4_calash(880, 800, 1.55, 1) + horse(1400, 800, 1.2, 1, "#2a2220")
    b += man(1010, 700, 0.8, 1, seat="#3a2a1c", coat="#3a3a42", trousers="#2a2a30", sit=True, style="short", hair="#4a3a24", beard=("#4a3a24", 40))
    b += pavel(330, 880, 1.55, 1, hat=True, coat="#d9cfb4", trousers="#c9c2ae", arm=[(30, 50), (90, 30)], arm2=[(20, 60), (60, 20)]) + velchaninov(600, 880, 1.6, 1, tilt=-6, coat="#2a2f44", arm=[(10, 70), (40, 120)])
    return b


@pic("11_06_jeweller")
def p():
    b = wall("#6a5a42", "#5a4a34", "#2a1c12", 640) + glow(800, 520, 700, "#ffc873", .25)
    b += rect(220, 560, 1160, 24, "#3a2418") + rect(220, 584, 1160, 300, "#5a3a24") + rect(260, 470, 520, 90, "#1a1620") + rect(260, 470, 520, 90, "none", 0, 'stroke="#c79a4a" stroke-width="6"')
    b += path("M300 530 q60 -60 130 0", "none", "#f0e8c8", 6) + "".join(circ(480 + i * 60, 520, 12, "#cfe8f8") for i in range(4)) + glow(560, 510, 150, "#e8f4ff", .4)
    b += servant(1130, 880, 1.45, -1, arm=[(-20, 60), (-80, 50)]) + pavel(520, 900, 1.65, 1, coat="#d9cfb4", trousers="#c9c2ae", arm=[(60, 40), (130, 30)], arm2=[(30, 70), (60, 120)], tilt=10) + velchaninov(900, 900, 1.65, -1, arm=[(-10, 60), (-50, 40)])
    return b


@pic("11_07_crape_thrown")
def p():
    b = vgrad(0, 0, W, 560, "#9ab4c8", "#ecf0e8") + hill(480, "#7a8a6a", 3, 20) + rect(0, 560, W, 340, "#a89c80") + tree(160, 560, 380, seed=4) + tree(1400, 570, 400, seed=6) + "".join(line(x, 560, x + (x - 800), H, "#00000020", 3) for x in range(0, 1600, 200))
    b += n4_calash(780, 800, 1.7, 1) + horse(1330, 800, 1.3, 1, "#4a3224")
    b += velchaninov(740, 680, 1.15, 1, sit=True, coat="#2a2f44", tilt=-6, arm=[(10, 60), (50, 90)]) + pavel(900, 680, 1.15, -1, sit=True, coat="#d9cfb4", trousers="#c9c2ae", arm=[(-60, -30), (-110, -90)], arm2=[(-20, 60), (-40, 80)])
    b += path("M1050 330 q70 -70 150 -20 q60 30 110 -10 q-40 60 -120 40 q-80 -30 -140 -10 Z", "#050507")
    return b


scene("XI", 23, "11_01_pavel_dandy", "A strangely dandified Pavel Pavlovich in a light summer jacket and lorgnette sits uninvited in Velchaninov's study while Velchaninov stares at him.")
scene("XI", 28, "11_02_pavel_asks", "Pavel Pavlovich humbly asks Velchaninov to come with him to meet his bride's family, his crape hat held out.")
scene("XI", 48, "11_03_papirosa", "Pavel Pavlovich, smoking a cigarette, explains his marriage plans to Velchaninov, who sits listening on the sofa.")
scene("XI", 62, "11_04_begging", "Pavel Pavlovich pleads with raised hands for Velchaninov to ride along while Velchaninov refuses.")
scene("XI", 78, "11_05_carriage_gate", "Pavel Pavlovich and the smartly dressed Velchaninov come out to a fine carriage waiting at the gate.")
scene("XI", 96, "11_06_jeweller", "In a jeweller's shop Pavel Pavlovich eagerly wants the whole set while Velchaninov points to a single bracelet.")
scene("XI", 99, "11_07_crape_thrown", "Riding in the carriage, Pavel Pavlovich rips the black crape from his hat and flings it onto the road while Velchaninov watches darkly.")

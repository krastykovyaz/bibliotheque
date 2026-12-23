from characters import *
from picreg import pic, scene
import artlib

STORM = ("#3a4250", "#6a7480")
DUSK = ("#7f8d92", "#c4cbbf")


def n6_flat(sky=STORM, rain_=True, lit=True, curtain="#4a3a3a", seed=31):
    """Velchaninov's town flat: wall, window, a plain rug."""
    b = wall("#8a7a60", "#7a6a50", "#3a251c", 640)
    b += window(1150, 110, 280, 360, sky, rain=rain_, seed=seed, curtain=curtain, garden=False)
    b += frame(200, 150, 200, 150, "#5a4a60") + rug(760, 840, 720, "#4a3028")
    if lit:
        b += glow(700, 420, 600, "#ffc873", .3)
    return b


def n6_table(x=820, y=690, w=400, bottle=True):
    b = g(table(0, 0, w, 150, "#6a5236"), x, y, 1.0)
    if bottle:
        b += g(rect(-11, -78, 22, 78, "#27412c", 4) + rect(-7, -102, 14, 30, "#27412c") + rect(-8, -108, 16, 8, "#d9c070"), x - 80, y, 1.0)
        b += cup(x + 40, y - 6) + cup(x + 110, y - 4)
    return b + lamp(x + 150, y - 8, .6, "#d89a40", halo=False)


def n6_case(x, y, s=1.0, open_=False):
    b = rect(-34, -22, 68, 44, "#7a2c34", 6) + rect(-34, -6, 68, 5, "#c9a14a") + circ(0, -6, 5, "#c9a14a")
    if open_:
        b += path("M-30 -22 C-20 -50 20 -50 30 -22", "#8a3a42") + ell(0, -12, 24, 7, "#e8d9a0")
    return g(b, x, y, s)


def n6_dark(a=.55):
    return rect(0, 0, 1600, 900, "#0a0e1c", 0, op(a))


def n6_sofa_sleeper(x, y, flip=1, rug_="#6a7a8a"):
    """Velchaninov asleep on the sofa under a plaid."""
    b = sofa(x, y, 440, "#4a3a2a")
    b += g(ell(0, 0, 46, 30, "#a98a5a") + ell(-4, 0, 80, 36, "#efe9dc"), x - 150 * flip, y - 112, 1.0)
    b += g(path("M-140 0 C-110 -40 100 -44 190 -10 L190 40 L-140 40 Z", rug_), x - 130, y - 100, 1.0)
    return b


# ------------------------------------------------------------------ XIV
@pic("14_01_lobov_enters")
def p():
    b = n6_flat() + n6_table()
    b += velchaninov(330, 850, 1.15, 1, sit=True, seat="#4a2e1c", arm=[(30, 70), (10, 40)])
    b += pavel(1000, 880, 1.25, -1, arm=[(10, 60), (20, 100)])
    b += lobov(620, 900, 1.35, 1, arm=[(30, 40), (70, -20)], coat="#4e3a3a")
    b += g(circ(0, 0, 14, "none", 'stroke="#c8c8d0" stroke-width="3"') + line(0, 0, -30, 40, "#6a5a40", 2), 755, 635, 1.0)
    return b
scene("XIV", 1, "14_01_lobov_enters", "Young Lobov, black-haired and self-assured, strides into the lamplit room and eyes the champagne bottle through a lorgnette while Pavel Pavlovich stands stiffly and Velchaninov sits by.", fx="flicker")


@pic("14_02_pavel_pales")
def p():
    b = n6_flat() + n6_table(1050, 700, 320)
    b += lobov(520, 900, 1.8, 1, sit=True, seat="#4a2e1c", arm=[(40, 60), (80, 30)], arm2=[(-10, 70), (30, 100)])
    b += pavel(1100, 910, 1.9, -1, tilt=6, arm=[(-10, 70), (20, 40)], arm2=[(10, 70), (30, 110)])
    return b
scene("XIV", 19, "14_02_pavel_pales", "Lobov, lounging in an armchair, announces that he and Nadya will marry, and Pavel Pavlovich turns pale and sways on his feet.", fx="flicker")


@pic("14_03_bracelet_case")
def p():
    b = n6_flat(lit=True) + n6_table(800, 700, 520, False) + n6_case(780, 690, 2.2)
    b += velchaninov(240, 900, 1.8, 1, arm=[(50, 70), (150, 120)], arm2=[(30, 60), (90, 90)])
    b += pavel(1330, 910, 1.8, -1, arm=[(0, 70), (10, 110)])
    b += lobov(1480, 860, 1.0, -1)
    return b
scene("XIV", 30, "14_03_bracelet_case", "Velchaninov frowns and sets the little red case with the bracelet on the table before a stunned Pavel Pavlovich while Lobov looks on.", fx="flicker")


@pic("14_04_a_noble_trick")
def p():
    b = n6_flat() + n6_table(1100, 700, 300)
    b += lobov(640, 910, 1.9, 1, sit=True, seat="#4a2e1c", arm=[(40, 70), (90, 30)])
    b += velchaninov(260, 910, 1.8, 1, tilt=-3, arm=[(0, 60), (30, 20)], arm2=[(30, 50), (50, 20)])
    b += pavel(1280, 890, 1.45, -1, arm=[(0, 60), (10, 100)])
    return b
scene("XIV", 45, "14_04_a_noble_trick", "Lobov leans back and boasts of the clever plan to marry Nadya under the new law while Velchaninov listens with disgust and Pavel Pavlovich sniggers.", fx="flicker")


@pic("14_05_orphan_taken_in")
def p():
    b = study(False, 5) + glow(840, 480, 520, "#ffc873", .25)
    b += chair(900, 860, 1.7, "#3a2616")
    b += zakhlebinin(960, 850, 1.65, -1, sit=True, seat="#3a2616", arm=[(0, 60), (-20, 100)])
    b += child(640, 880, 2.6, 1, col="#2a3a4a", hair="#0c0a0a")
    return b
scene("XIV", 53, "14_05_orphan_taken_in", "In old Zakhlebinin's study the eight-year-old orphan Sasha Lobov is taken in by the kindly old councillor, a memory the young man recounts.", fx=None)


def n6_house_night():
    b = starsky(11, 60, 560, "#34425a", "#8a96a0") + hill(640, "#2f3e34", 3, 20)
    b += house(560, 640, 2.4, "#a8a08a", "#3a4a46", lit=False)
    return b


@pic("14_06_mezzanine_and_fence")
def p():
    b = n6_house_night() + rect(0, 650, 1600, 250, "#2c3a2c") + fence(0, 1600, 760, "#4a3a28")
    b += rect(980, 170, 150, 130, "#e6d08a", 4) + glow(1055, 235, 160, "#ffc873", .5)
    b += nadya(1055, 300, .7, -1, arm=[(10, -50), (30, -80)]) if False else ""
    b += g(nadya(0, 0, 1, -1), 1055, 330, .75)
    b += lobov(540, 900, 1.5, 1, arm=[(30, -30), (50, -100)])
    b += katerina(1300, 890, 1.3, -1)
    return b
scene("XIV", 65, "14_06_mezzanine_and_fence", "Little dark Nadya waits at a lit window under the roof while Lobov and tall Katerina speak across the garden fence at evening.")


@pic("14_07_lobov_leaves")
def p():
    b = n6_flat(("#222a38", "#5a6470")) + n6_table() + g(rect(-4, 0, 8, 260, "#fff6c0", 0, op(.8)), 1290, 110, 1.0) + glow(1290, 300, 300, "#e6eeff", .35)
    b += lobov(300, 900, 1.7, 1, arm=[(40, -30), (80, -90)])
    b += pavel(900, 890, 1.65, -1, arm=[(0, 60), (10, 100)])
    b += velchaninov(1230, 880, 1.5, -1, tilt=4, arm=[(-20, 60), (-30, 30)], arm2=[(-30, 50), (-40, 20)])
    return b
scene("XIV", 75, "14_07_lobov_leaves", "Lobov wags a finger at Pavel Pavlovich in warning while a flash of lightning lights the window and Velchaninov, hand pressed to his chest, stands by.", fx="rain")


# ------------------------------------------------------------------ XV
@pic("15_01_pavel_pounces")
def p():
    b = n6_flat() + n6_table()
    b += pavel(780, 920, 2.0, 1, arm=[(30, 40), (60, 20)], arm2=[(30, 50), (50, 10)])
    b += g(velchaninov(0, 0, 1.4, 1, sit=True, seat="#4a2e1c", tilt=-4, arm=[(0, 70), (20, 30)]), 250, 880, 1.0)
    return b
scene("XV", 1, "15_01_pavel_pounces", "As soon as the young man has gone, Pavel Pavlovich skips up to Velchaninov, who sits grimacing with pain, and needles him about the bracelet.", fx="rain")


@pic("15_02_thunder_and_wine")
def p():
    b = n6_flat(("#1c2230", "#4a5460")) + g(path("M0 0 L-30 120 L10 120 L-24 250", "none", "#fff6c0", 8) + glow(0, 120, 200, "#e6eeff", .5), 1280, 120, 1.0)
    b += n6_table(780, 700, 420)
    b += pavel(1100, 900, 1.6, -1, arm=[(30, 60), (50, 30)], arm2=[(0, 60), (-10, 20)])
    b += g(sofa(0, 0, 420, "#4a3a2a"), 360, 870, 1.0) + g(velchaninov(0, 0, 1.3, 1, sit=True, tilt=-4, arm=[(10, 70), (30, 50)]), 360, 860, 1.0)
    return b
scene("XV", 16, "15_02_thunder_and_wine", "Thunder and a downpour outside, Pavel Pavlovich pours himself wine and refuses to leave while Velchaninov stretches out on the sofa in pain.", fx="rain")


@pic("15_03_the_pain")
def p():
    b = n6_flat(("#1c2230", "#4a5460"), rain_=True) + glow(500, 420, 500, "#ffc873", .25)
    b += n6_sofa_sleeper(520, 800)
    b += pavel(1080, 910, 1.8, -1, tilt=8, arm=[(-40, 60), (-80, 90)], arm2=[(0, 70), (10, 110)])
    b += mavra(1400, 900, 1.3, -1) + g(candle(0, 0, 1.2), 1000, 680, 1.0) + rect(960, 690, 90, 14, "#4a2e1c")
    return b
scene("XV", 28, "15_03_the_pain", "Velchaninov lies on the sofa in the grip of his old liver pain while Pavel Pavlovich bends over him eagerly offering remedies and the maid Mavra looks on half asleep.", fx="flicker")


@pic("15_04_hot_plates")
def p():
    b = wall("#6a5a40", "#5a4a30", "#2a1c12", 640) + glow(800, 450, 600, "#ffc873", .3) + rug(800, 840, 700, "#4a3028")
    b += n6_sofa_sleeper(560, 860)
    b += g(ell(0, 0, 64, 16, "#efe9dc") + ell(0, -8, 48, 12, "#f8f6ee") + path("M-20 -22 q5 -26 0 -40 M10 -22 q6 -26 0 -36", "none", "#ffffffaa", 5), 620, 770, 1.0)
    b += pavel(1000, 920, 2.1, -1, tilt=6, arm=[(-60, 60), (-110, 120)], arm2=[(-60, 60), (-140, 110)])
    b += mavra(1420, 880, 1.2, -1, tilt=8) + g(samovar(0, 0, 1.0), 1300, 700, 1.0) if False else mavra(1440, 880, 1.2, -1)
    return b
scene("XV", 31, "15_04_hot_plates", "Pavel Pavlovich, flushed and delighted, lays plates heated in the oven and wrapped in a napkin on Velchaninov's aching chest.", fx="flicker")


def n6_night_flat(lit=False):
    b = wall("#3a3e48", "#343842", "#1a1218", 640) + window(1150, 110, 280, 360, ("#8fa0a6", "#d5dccf"), rain=False, seed=33, curtain="#3a2e34", garden=False)
    b += glow(1290, 300, 600, "#d8e4d8", .25) + rug(760, 840, 720, "#2a2430")
    return b + rect(0, 0, 1600, 900, "#10162a", 0, op(.35))


@pic("15_05_white_night")
def p():
    b = n6_night_flat()
    b += g(sofa(0, 0, 460, "#3a3028"), 440, 830, 1.0) + g(ell(0, 0, 50, 30, "#8a6f48") + ell(-6, 0, 90, 38, "#cfc9bc"), 300, 700, 1.0)
    b += g(path("M-140 0 C-110 -40 100 -44 190 -10 L190 40 L-140 40 Z", "#4a5666"), 320, 710, 1.0)
    b += pavel(700, 880, 1.7, -1, coat="#cfc9bc", trousers="#cfc9bc", arm=[(-50, 70), (-100, 80)], arm2=[(-10, 70), (-20, 120)])
    b += g(rect(-3, 0, 6, 70, "#e8eef6") + rect(-3, -20, 6, 26, "#2a1a14"), 640, 780, 1.0, 1, 'transform-origin="center"') if False else ""
    b += g(path("M0 0 L70 -14 L72 -4 L2 12 Z", "#f4f8ff") + rect(-44, 2, 50, 14, "#2a1a14", 4), 540, 640, 1.0) + glow(610, 630, 60, "#ffffff", .6)
    return b
scene("XV", 47, "15_05_white_night", "In the pale white-night gloom of the flat, Velchaninov sleeps restlessly on the sofa while a figure in white underclothes stands over him with something glinting in his hand.")


@pic("15_06_struggle")
def p():
    b = n6_night_flat()
    cord = path("M1150 40 C1135 200 1160 330 1152 470", "none", "#8a4a3a", 5)
    b += cord + g(sofa(0, 0, 460, "#3a3028"), 330, 830, 1.0)
    b += '<g transform="rotate(88 880 860)">' + pavel(880, 860, 1.7, 1, coat="#cfc9bc", trousers="#cfc9bc") + '</g>'
    b += velchaninov(760, 830, 1.9, 1, tilt=10, coat="#d8d2c4", trousers="#d8d2c4", arm=[(60, 80), (120, 140)], arm2=[(50, 90), (110, 150)])
    b += path("M1100 480 C1120 560 1160 600 1190 640", "none", "#8a4a3a", 5)
    return b
scene("XV", 49, "15_06_struggle", "Velchaninov, stronger, has seized Pavel Pavlovich in the dark and bears him down to the floor, groping for the window curtain cord to bind his hands.")


@pic("15_07_bound_in_the_chair")
def p():
    b = wall("#6a6a60", "#5e5e54", "#2a1c18", 640) + window(1150, 110, 280, 360, ("#aebcc8", "#e8ece0"), rain=False, seed=34, curtain="#3a2e34", garden=False)
    b += glow(1290, 300, 600, "#e8f0e0", .3) + rug(700, 840, 700, "#3a3038") + g(chair(0, 0, 1.0, "#4a2e1c"), 560, 880, 2.0)
    b += g(pavel(0, 0, 1.9, 1, sit=True, coat="#e0dacc", trousers="#e0dacc", arm=[(-30, 60), (-60, 100)], arm2=[(-30, 60), (-60, 100)], tilt=-6), 560, 880, 1.0)
    b += n6_table(1000, 720, 300, False) + g(rect(-12, -70, 24, 70, "#cfd6e4", 5) + rect(-8, -92, 16, 28, "#cfd6e4"), 1000, 700, 1.0) + cup(1070, 696)
    b += velchaninov(900, 900, 1.8, -1, coat="#d8d2c4", trousers="#26283a", arm=[(-70, 50), (-134, 40)], arm2=[(-10, 60), (-30, 80)]) + cup(650, 480, 1.3)
    b += g(rect(-14, -10, 28, 20, "#efe9dc", 4), 1040, 780, 1.0) if False else ""
    return b
scene("XV", 50, "15_07_bound_in_the_chair", "Pavel Pavlovich sits drawn and grey in an armchair with his hands bound behind him while Velchaninov, a cloth wrapped round his own hand, holds a glass of water to his lips.")


@pic("15_08_the_landing")
def p():
    b = wall("#8c8a76", "#7e7c68", "#4a3a2a", 640) + rect(0, 0, 1600, 900, "#fff0c0", 0, op(.05))
    b += rect(980, 120, 330, 520, "#4a2e1c", 6) + rect(1000, 140, 290, 480, "#6a4a2c", 4) + circ(1270, 400, 12, GOLD)
    b += path("M0 700 L700 700 L1000 900 L0 900 Z", "#4a3a2a") + "".join(rect(40 + i * 120, 690 + i * 16, 130 - i * 0, 14 + i * 5, "#3a2a1c") for i in range(0, 4)) if False else ""
    b += path("M0 640 L620 640 L620 900 L0 900 Z", "#1e1612") + "".join(rect(0, 660 + i * 56, 620, 10, "#4a3a2a") for i in range(5)) + line(0, 430, 620, 640, "#3a2a1c", 10) + "".join(line(40 + i * 130, 450 + i * 28, 40 + i * 130, 560 + i * 28, "#3a2a1c", 6) for i in range(5)) + glow(1100, 400, 500, "#ffe9b0", .2)
    b += pavel(540, 900, 1.9, -1, hat=True, arm=[(0, 60), (30, 40)])
    b += velchaninov(1100, 900, 1.9, -1, coat="#2f3550", arm=[(-40, 70), (-70, 100)], arm2=[(0, 70), (0, 110)])
    b += n6_case(540, 560, 1.0) if False else ""
    return b
scene("XV", 55, "15_08_the_landing", "At six in the morning Velchaninov unlocks the door and Pavel Pavlovich, dressed, in his crape hat, takes his case from the table and leaves down the stairs.")


@pic("15_05b_awake")
def p():
    b = n6_night_flat() + g(sofa(0, 0, 460, "#3a3028"), 330, 830, 1.0)
    b += pavel(900, 900, 1.9, -1, coat="#cfc9bc", trousers="#cfc9bc", tilt=-6, arm=[(-40, 60), (-100, 30)], arm2=[(-40, 70), (-100, 50)])
    b += velchaninov(560, 900, 1.9, 1, coat="#d8d2c4", trousers="#d8d2c4", arm=[(50, 40), (130, 20)], arm2=[(50, 50), (130, 40)])
    return b
scene("XV", 48, "15_05b_awake", "Velchaninov springs from the sofa with arms thrust out and his hands meet other hands reaching over him in the half-dark.")

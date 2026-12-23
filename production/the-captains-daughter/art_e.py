from artlib import *
from scenelib import *
from cast import *


# ---------------------------------------------------------------- helpers (prefix e)
def e_hat(kind, x, y, s, flip, col="#2a2a2e", fac=1.0, tall=1.0, sit=False):
    """A cap that fits a cast figure drawn with the same x, y, s (fac = the figure's own scale factor in cast.py)."""
    return hat(kind, x, y, s * fac, flip, col, tall, sit)


def e_kneel(fn, x, y, s, flip=1, **k):
    """A kneeling figure: shortened legs, boots tucked behind."""
    back = -flip
    shin = ell(x + back * 34 * s, y - 8 * s, 40 * s, 11 * s, "#17121a")
    return shin + fn(x, y, s, flip, **{**dict(tall=.66), **k})


def e_room(night=False, window_at=1150, stove_at=None, icon_at=None, floorcol=None):
    b = planked_room(night)
    if window_at:
        b += window_frost(window_at, 150, 250, 290, night)
    if stove_at:
        b += stove(stove_at, 660, 1.35)
    if icon_at:
        b += icon_corner(icon_at, 330, 1.5)
    return b


def e_shadow(x, y, rx, o=.35):
    return ell(x, y, rx, rx * .10, "#000", op(o))


def e_sack(x, y, s=1.0):
    return g(path("M-70 0 C-92 -60 -50 -110 -10 -112 C40 -110 82 -62 66 0 Z", "#b49a68") + path("M-20 -112 Q0 -140 24 -112", "none", "#8a6a3a", 8)
             + path("M-50 -52 Q0 -40 52 -56", "none", "#6a4a28", 6) + ell(60, 6, 40, 8, "#000", op(.25)), x, y, s)


def e_far_lights(x, y, n=7, seed=3):
    r = R(seed)
    b = ""
    for i in range(n):
        xx = x + i * 38 + r.uniform(-8, 8)
        b += rect(xx, y - 16 - r.uniform(0, 10), 30, 16, "#3a3040") + path(f"M{xx-4:.0f} {y-26:.0f} L{xx+15:.0f} {y-40:.0f} L{xx+34:.0f} {y-26:.0f} Z", "#d8dce4") + rect(xx + 10, y - 12, 8, 7, "#ffd070") + glow(xx + 14, y - 8, 36, "#ffc060", .5)
    return b


def e_rider(x, y, s, flip, horsecol, person, hatcol="#2a2a2e", fac=1.0):
    """Horse with a rider on it (rider drawn sitting, facing the way the horse goes)."""
    b = horse(x, y, s, flip, horsecol)
    px = x + flip * 14 * s
    b += person(px, y - 118 * s, s * .9, flip, sit=True, arm=[(30, 40), (70, 30)])
    return b


def e_raven(x, y, s=1.0, flip=1, col="#14121a"):
    b = path("M-40 -2 Q-80 -50 -110 -34 Q-80 -14 -60 10 Q-40 14 -10 8 Q-70 -14 -90 -26 Z", col)
    b = (path("M-26 0 C-40 -48 -80 -64 -116 -48 C-94 -36 -76 -22 -62 -6 Z", col) + path("M-6 -2 C-20 -60 -60 -90 -90 -86 C-70 -62 -50 -38 -30 -4 Z", col)
         + path("M-28 8 L-84 22 L-76 12 L-34 -2 Z", col) + ell(0, 0, 36, 15, col) + circ(34, -10, 12, col) + path("M42 -14 L64 -8 L42 -2 Z", col) + circ(38, -12, 2, "#e8e0d0"))
    return g(b, x, y, s, flip)


def e_eagle(x, y, s=1.0, flip=1, col="#3a2a1c"):
    b = (path("M-20 -8 C-70 -70 -150 -96 -240 -70 C-200 -64 -190 -50 -170 -42 C-150 -40 -130 -20 -110 -6 C-80 8 -50 8 -20 6 Z", col)
         + path("M10 -10 C-10 -90 -90 -150 -170 -170 C-140 -140 -120 -110 -100 -70 C-80 -50 -50 -30 -20 -2 Z", "#4a3624")
         + path("M-40 4 L-130 30 L-136 16 L-70 -4 Z", col) + ell(0, 0, 54, 20, col) + circ(54, -12, 17, "#e8e0d0")
         + path("M68 -16 L96 -4 Q80 4 68 -2 Z", "#d8a84a") + circ(60, -16, 3, INK))
    return g(b, x, y, s, flip)


def e_snow_spray(x, y, n=14, seed=2, L=120):
    r = R(seed)
    return "".join(path(f"M{x - r.uniform(0, L):.0f} {y + r.uniform(-30, 30):.0f} q-30 -12 -70 {r.uniform(-8, 10):.0f}", "none", "#ffffff", r.uniform(4, 9), op(f"{r.uniform(.3, .7):.2f}")) for _ in range(n))


def e_driver(x, y, s, flip=1, sit=True):
    """The broad-shouldered Tatar driver of Pugachev's troika, with reins in his hands."""
    return peasant(x, y, s, flip, coat="#5a6a8a", trousers="#2a2420", hair="#17110e", beard=None, moust="#17110e", wide=1.5, sit=sit, arm=[(34, 50), (80, 30)], arm2=[(30, 56), (84, 40)]) + hat("fur", x, y, s, flip, "#3a2a1c", 1.0, sit)


def e_fence_wall(y=640, seed=1):
    return log_wall(0, W, y, 150, "#8a6a42") + rect(0, y, W, 6, "#e8f0f4")


def e_door(x, y, w, h, col="#5a3c24"):
    b = rect(x - 14, y - 14, w + 28, h + 14, "#3a2616") + rect(x, y, w, h, col)
    b += "".join(line(x + k * w / 4, y, x + k * w / 4, y + h, "#00000040", 3) for k in range(1, 4))
    b += rect(x + 20, y + h * .22, w - 40, 14, "#3a2616") + rect(x + 20, y + h * .72, w - 40, 14, "#3a2616")
    return b


# ---------------------------------------------------------------- 62
def savelich_begs():
    b = e_room(False, 1180, stove_at=190, icon_at=720)
    b += rect(0, 660, W, 6, "#00000030") + glow(1300, 330, 520, "#f4f0e0", .25)
    b += e_sack(1000, 820, 1.5) + line(960, 760, 1040, 756, "#6a4a28", 6)
    b += e_shadow(540, 835, 220) + e_shadow(1230, 850, 180)
    b += e_kneel(savelich, 540, 830, 1.65, 1, arm=[(46, -40), (78, -88)], arm2=[(34, -20), (68, -70)], tilt=-6)
    b += grinyov(1240, 850, 1.75, -1, arm=[(30, 54), (70, 82)])
    b += e_hat("fur", 1240, 850, 1.75, -1, "#4a3a2c", .98)
    return b


# ---------------------------------------------------------------- 63
def road_to_berda():
    b = snow_sky("dusk") + glow(1380, 520, 520, "#f6c880", .45)
    b += hills_far(31, 500, ("#9a94b0", "#8a88a8")) + snow_ground(540, 6, ("#dcd8e4", "#aab0c6"), 40)
    b += e_far_lights(1230, 548, 8, 5) + snowy_fir(1180, 560, 200, 2) + snowy_fir(1520, 566, 240, 4)
    b += "".join(ell(300 + k * 150, 760 + (k % 2) * 6, 22, 6, "#8a90aa", op(.5)) for k in range(0, 8))
    b += e_shadow(520, 790, 260) + e_shadow(1000, 800, 260)
    b += e_rider(520, 790, 1.5, 1, "#4a2e22", savelich)
    b += e_rider(1010, 800, 1.6, 1, "#6a3c24", grinyov_fur)
    b += e_hat("fur", 1010 + 14 * 1.6, 800 - 118 * 1.6, 1.6 * .9, 1, "#4a3a2c", .98, 1.0, True)
    b += e_hat("fur", 520 + 14 * 1.5, 790 - 118 * 1.5, 1.5 * .9, 1, "#3a2a1c", .95, .95, True)
    b += snowfall(8, 90, .6, 0, 900, False)
    return b


# ---------------------------------------------------------------- 64
def seized_ravine():
    b = snow_sky("night") + glow(1300, 160, 380, "#d8e0f0", .2) + circ(1300, 160, 40, "#e8ecf4", op(.8))
    b += path("M0 330 C200 360 330 420 420 520 L560 900 L0 900 Z", "#dfe6f0") + path("M1600 300 C1400 340 1240 430 1160 540 L1060 900 L1600 900 Z", "#d4dcea")
    b += vgrad(380, 480, 840, 420, "#9aa6c0", "#46506e") + path("M0 330 C200 360 330 420 420 520 L560 900 L0 900 Z", "#c8d2e4", op(.55))
    b += bare_tree(120, 470, 250, 3, "#241c22") + bare_tree(1450, 450, 260, 5, "#241c22") + snowy_fir(250, 560, 280, 2) + snowy_fir(1340, 590, 300, 6)
    b += rect(0, 0, W, H, "#0a0e28", op(.22))
    # Savelich on his horse behind, crying out
    b += e_rider(360, 800, 1.2, 1, "#4a2e22", savelich)
    b += e_hat("fur", 360 + 14 * 1.2, 800 - 118 * 1.2, 1.2 * .9, 1, "#3a2a1c", .95, .95, True)
    b += e_rider(850, 830, 1.7, 1, "#6a3c24", grinyov_fur)
    b += e_hat("fur", 850 + 14 * 1.7, 830 - 118 * 1.7, 1.7 * .9, 1, "#4a3a2c", .98, 1.0, True)
    # armed peasants seize the horse
    b += peasant(1190, 860, 1.7, -1, coat="#6a5a46", arm=[(-24, 40), (-70, -10)], arm2=[(10, -50), (6, -100)])
    b += line(1240, 600, 1250, 880, "#6a4a2c", 7) + path("M1226 600 L1240 560 L1254 600", "none", "#9aa0a8", 6)
    b += peasant(1040, 880, 1.6, -1, coat="#5a4a3a", hair="#2a1a12", arm=[(-20, 30), (-62, -4)], arm2=[(20, -20), (40, -50)])
    b += line(1170, 790, 1010, 560, "#6a4a2c", 8)
    b += peasant(560, 870, 1.6, 1, coat="#7a6a54", arm=[(30, 30), (80, -4)], arm2=[(-12, -40), (-4, -100)])
    b += line(560 + 20, 600, 560 + 24, 880, "#6a4a2c", 7)
    b += snowfall(12, 60, .5, 0, 900, False)
    return b


# ---------------------------------------------------------------- 65 / 66  (the "palace" hut)
def e_palace(seed=3):
    b = planked_room(True) + rect(0, 0, W, 660, "#1a0e08", op(.45))
    b += window_frost(1330, 160, 190, 240, True) + icon_corner(250, 330, 1.5)
    b += rect(100, 250, 6, 6, "#000")
    return b


def pugachev_hut():
    b = e_palace() + glow(820, 560, 700, "#ffc060", .42)
    # chiefs sitting behind the table
    seat = "#4a3220"
    b += khlopusha(640, 745, 1.3, -1, sit=True, seat=seat, arm=[(20, 50), (60, 80)])
    b += beloborodov(1010, 745, 1.35, -1, sit=True, seat=seat, arm=[(20, 50), (60, 80)])
    b += cossack(1230, 745, 1.3, -1, sit=True, seat=seat, arm=[(20, 50), (60, 70)])
    b += e_hat("kolpak", 1230, 745, 1.3, -1, "#2a2a2e", 1.0, 1.0, True)
    # Pugachev at the table's head
    b += pugachev(830, 770, 1.55, -1, sit=True, seat=seat, arm=[(30, 60), (78, 66)], arm2=[(20, 70), (60, 74)])
    b += table(840, 650, 760, 160, "#cdbf98") + plate(1000, 656, "#b8602c", .9) + cup(670, 660, 1.2) + rect(760, 630, 24, 36, "#6a8a9a", 4)
    b += candle(860, 656, 1.6) + candle(930, 660, 1.5)
    # Grinyov stands at the left, facing them
    b += e_shadow(310, 870, 200) + grinyov(310, 870, 1.8, 1, arm=[(26, 56), (60, 90)])
    return b


def pugachev_laughs():
    b = e_palace() + glow(780, 560, 700, "#ffc060", .42)
    seat = "#4a3220"
    b += khlopusha(1060, 740, 1.25, -1, sit=True, seat=seat, arm=[(20, 50), (60, 80)])
    b += beloborodov(1260, 740, 1.3, -1, sit=True, seat=seat, arm=[(20, 50), (60, 80)])
    b += cossack(1450, 740, 1.25, -1, sit=True, seat=seat, arm=[(20, 50), (60, 70)])
    b += e_hat("kolpak", 1450, 740, 1.25, -1, "#2a2a2e", 1.0, 1.0, True)
    b += pugachev(430, 790, 1.9, 1, sit=True, seat=seat, tilt=-10, arm=[(36, -6), (66, -74)], arm2=[(10, 70), (50, 80)])
    b += table(800, 650, 640, 160, "#cdbf98") + candle(780, 656, 1.7) + candle(870, 662, 1.6) + cup(1000, 662, 1.2)
    b += e_shadow(1240, 860, 160) + grinyov(1000, 870, 1.8, -1, arm=[(30, 60), (60, 94)])
    return b


# ---------------------------------------------------------------- 67
def troika_gate():
    b = snow_sky("dawn") + glow(1250, 500, 600, "#fbe0a8", .5) + hills_far(8, 470, ("#cdbcc8", "#bcb2c4"))
    b += snow_ground(540, 12, ("#f2eef0", "#ccd2e0"), 50)
    b += log_wall(0, 640, 600, 170, "#8a6a42") + isba(1480, 590, 1.0, 1, True) + snowy_fir(1180, 600, 240, 1)
    b += fortress_gate(330, 700, 1.7)
    b += e_shadow(760, 800, 380) + e_shadow(1300, 800, 260)
    b += g(sledge(0, 0, 1, 1, "#7a3a2a", False), 760, 790, 1.35)
    b += troika(1260, 800, 1.2, 1)
    # people in the sledge: Pugachev and Grinyov, the driver on the box
    b += grinyov_fur(710, 740, 1.4, 1, sit=True, arm=[(24, 50), (58, 66)]) + e_hat("fur", 710, 740, 1.4, 1, "#4a3a2c", .98, 1.0, True)
    b += pugachev(830, 740, 1.4, 1, sit=True, arm=[(24, 50), (58, 66)]) + e_hat("fur", 830, 740, 1.4, 1, "#2a2a2e", 1.04, 1.0, True)
    b += e_driver(980, 730, 1.3, 1)
    b += savelich(300, 870, 1.65, 1, tilt=10, arm=[(34, -10), (70, -64)], arm2=[(-20, 40), (-34, 96)]) + e_hat("fur", 300, 870, 1.65, 1, "#3a2a1c", .95, .95)
    b += e_snow_spray(560, 870, 8, 4, 160)
    return b


# ---------------------------------------------------------------- 68
def troika_steppe():
    b = snow_sky("dawn") + glow(1300, 520, 700, "#ffd890", .6) + circ(1300, 520, 70, "#fff0c0") + hills_far(21, 500, ("#e0c4c0", "#d0bcc8"))
    b += snow_ground(520, 9, ("#f8f0ee", "#c8d0e2"), 70)
    b += "".join(path(f"M{x} {y} q200 -20 420 0", "none", "#ffd8a8", 6, op(".35")) for x, y in ((100, 590), (700, 640), (1000, 600)))
    b += e_shadow(320, 770, 330, .25) + e_shadow(1000, 800, 340, .25)
    b += g(sledge(0, 0, 1, 1, "#7a3a2a", False), 380, 780, 1.3)
    b += pugachev(330, 730, 1.5, 1, sit=True, arm=[(24, 50), (58, 66)]) + e_hat("fur", 330, 730, 1.5, 1, "#2a2a2e", 1.04, 1.0, True)
    b += grinyov_fur(450, 730, 1.5, 1, sit=True, arm=[(24, 50), (58, 66)]) + e_hat("fur", 450, 730, 1.5, 1, "#4a3a2c", .98, 1.0, True)
    b += e_driver(580, 718, 1.3, 1)
    b += "".join(line(540, 770 + k * 8, 860, 760 + k * 12, "#4a3020", 3) for k in range(3))
    b += troika(1020, 790, 1.5, 1)
    b += e_snow_spray(240, 800, 16, 3, 260) + snowfall(5, 40, .5, 200, 880, False)
    return b


# ---------------------------------------------------------------- 69
def raven_eagle():
    b = snow_sky("dusk") + glow(1200, 520, 700, "#f4b878", .45)
    b += clouds(7, 5, 80, 330, "#f6d0b0", .45) + hills_far(14, 560, ("#7a7498", "#66608a")) + snow_ground(600, 11, ("#d4d0e0", "#8a90b4"), 40)
    b += e_eagle(560, 300, 1.7, 1) + e_raven(1010, 400, 1.3, -1)
    b += e_shadow(560, 810, 300, .25)
    b += g(sledge(0, 0, 1, 1, "#7a3a2a", False), 640, 800, 1.1)
    b += pugachev(590, 760, 1.2, 1, sit=True, arm=[(26, 40), (60, -30)]) + e_hat("fur", 590, 760, 1.2, 1, "#2a2a2e", 1.04, 1.0, True)
    b += grinyov_fur(700, 760, 1.2, -1, sit=True, arm=[(24, 50), (58, 66)]) + e_hat("fur", 700, 760, 1.2, -1, "#4a3a2c", .98, 1.0, True)
    b += e_driver(850, 750, 1.1, 1) + troika(1180, 810, 1.0, 1)
    b += e_snow_spray(480, 800, 8, 5, 140)
    return b


# ---------------------------------------------------------------- 70
def arrive_fortress():
    b = snow_sky("grey") + hills_far(40, 480, ("#c4cedc", "#b0bccf")) + snow_ground(560, 14, ("#f0f4f8", "#c8d4e0"), 50)
    b += log_wall(0, 1000, 600, 150, "#8a6a42") + snowy_fir(80, 610, 300, 1) + flag(900, 600, .9)
    # the commandant's house with its porch
    b += isba(1290, 770, 2.0, 1, True) + rect(1330, 700, 150, 14, "#6a4a2c") + rect(1318, 712, 16, 66, "#5a3c22") + rect(1470, 712, 16, 66, "#5a3c22") + rect(1300, 770, 200, 10, "#4a3220")
    b += e_shadow(540, 800, 380, .25)
    b += g(sledge(0, 0, 1, 1, "#7a3a2a", False), 270, 800, 1.0)
    b += pugachev(230, 760, 1.15, 1, sit=True, arm=[(24, 50), (58, 66)]) + e_hat("fur", 230, 760, 1.15, 1, "#2a2a2e", 1.04, 1.0, True)
    b += grinyov_fur(330, 760, 1.15, 1, sit=True, arm=[(24, 50), (58, 66)]) + e_hat("fur", 330, 760, 1.15, 1, "#4a3a2c", .98, 1.0, True)
    b += e_driver(440, 750, 1.05, 1) + troika(700, 810, 1.0, 1)
    # the people run out
    b += vasilisa(940, 860, 1.55, -1, arm=[(-26, 50), (-60, 20)]) + ivan_ignatyich(1070, 860, 1.5, -1, arm=[(-24, 30), (-50, -10)])
    b += akulina(1170, 860, 1.4, -1, arm=[(-20, 60), (-50, 90)]) + cossack(830, 870, 1.5, -1, arm=[(-20, 40), (-50, 20)])
    b += shvabrin(1400, 770, 1.45, -1, tilt=14, arm=[(-30, 54), (-64, 90)]) + e_shadow(1400, 774, 70)
    b += snowfall(19, 70, .55, 0, 800, False)
    return b


# ---------------------------------------------------------------- 71
def door_upper_room():
    b = planked_room(True) + rect(0, 0, W, 660, "#0c0806", op(.5))
    # stairs rising at the left
    b += path("M0 300 L520 640 L520 900 L0 900 Z", "#2a1c12") + "".join(rect(40 + k * 52, 330 + k * 40, 56, 14, "#6a4a2c") for k in range(0, 9))
    b += line(0, 250, 500, 590, "#4a3220", 12) + "".join(line(30 + k * 70, 270 + k * 47, 30 + k * 70, 470 + k * 47, "#4a3220", 8) for k in range(0, 7))
    b += e_door(1170, 230, 260, 520) + circ(1190, 520, 11, "#c8a850") + rect(1181, 508, 20, 28, "#2a2420", 3)
    b += glow(1060, 250, 460, "#ffc060", .5) + rect(1040, 190, 14, 56, "#3a2a1e") + rect(1022, 240, 50, 36, "#c8a850", 4) + rect(1030, 246, 34, 24, "#ffe08a")
    b += glow(1046, 258, 140, "#ffd070", .8)
    b += e_shadow(760, 880, 700, .4)
    b += grinyov(330, 880, 1.8, 1, arm=[(26, 50), (56, 90)])
    b += pugachev(700, 880, 1.8, 1, arm=[(24, 40), (60, 66)])
    b += shvabrin(1040, 880, 1.7, 1, tilt=6, arm=[(36, 40), (96, 20)], arm2=[(26, 50), (52, 90)])
    b += path("M1118 640 q14 -12 30 0", "none", "#c8a850", 5)
    return b


# ---------------------------------------------------------------- 72
def masha_on_floor():
    b = planked_room(False) + rect(0, 0, W, 660, "#0c0806", op(.4))
    b += rect(220, 190, 160, 200, "#3a2616") + rect(236, 206, 128, 168, "#aebccc") + "".join(line(260 + k * 40, 206, 260 + k * 40, 374, "#2a1c12", 8) for k in range(3))
    b += rect(70, 590, 440, 14, "#4a3220") + rect(110, 604, 14, 60, "#4a3220") + rect(450, 604, 14, 60, "#4a3220")
    # light from the opening door on the right
    b += path("M1300 150 L1600 40 L1600 900 L1300 760 Z", "#ffe6a8", op(.33)) + path("M1300 760 L1600 900 L900 900 L1000 790 Z", "#ffe6a8", op(.2))
    b += path("M1300 150 L1470 118 L1470 840 L1300 760 Z", "#2a1c14") + path("M1296 140 L1440 128 L1440 160 Z", "#3a2616")
    b += glow(1360, 500, 480, "#ffd88a", .35)
    b += e_shadow(640, 860, 340)
    b += woman(620, 840, 1.9, 1, dress="#7a6a58", hair="#b8905a", style="long", sit=True, wide=1.0, arm=[(30, 30), (70, 30)], arm2=[(0, 50), (40, 76)])
    b += g(rect(-34, -64, 68, 64, "#a8643a", 12) + rect(-26, -76, 52, 16, "#8a4a28", 6) + path("M34 -50 q36 6 4 36", "none", "#a8643a", 9) + ell(0, 0, 38, 8, "#000", op(.3)), 880, 860, 1.5)
    b += ell(1010, 856, 56, 14, "#000", op(.25)) + ell(1010, 846, 52, 18, "#c89048") + ell(1000, 836, 40, 10, "#e0b870")
    return b


# ---------------------------------------------------------------- 73
def shvabrin_accuses():
    b = planked_room(True) + rect(0, 0, W, 660, "#0c0806", op(.42)) + glow(800, 520, 800, "#ffc060", .32)
    b += icon_corner(1280, 340, 1.4) + window_frost(120, 190, 190, 220, True)
    b += e_shadow(800, 870, 760)
    b += woman(230, 850, 1.75, 1, dress="#7a6a58", hair="#b8905a", style="long", sit=True, tilt=-6, arm=[(26, 10), (36, -60)], arm2=[(10, 50), (30, 80)])
    b += grinyov(540, 870, 1.8, 1, arm=[(26, 56), (60, 90)])
    b += pugachev(880, 870, 1.9, 1, tilt=-4, arm=[(40, 30), (96, -16)], arm2=[(10, 70), (40, 20)])
    b += e_kneel(shvabrin, 1280, 860, 1.8, -1, tilt=8, arm=[(-36, -20), (-92, -60)], arm2=[(-20, 50), (-34, 96)])
    b += candle(800, 560, 1.4)
    return b


# ---------------------------------------------------------------- 74
def masha_reunion():
    b = planked_room(False) + glow(1000, 480, 900, "#fff0d0", .28)
    b += stove(190, 660, 1.5) + icon_corner(620, 300, 1.6) + window_frost(880, 160, 220, 260, False)
    b += e_door(1300, 290, 220, 400, "#6a4a2c")
    b += e_shadow(880, 870, 420)
    b += grinyov(740, 870, 1.8, 1, arm=[(34, 60), (96, 84)])
    b += masha(1010, 870, 1.8, -1, arm=[(26, 60), (86, 86)])
    b += palashka(1340, 720, 1.25, -1, arm=[(-20, 60), (-40, 40)]) + akulina(1460, 730, 1.3, -1, arm=[(-18, 60), (-30, 90)])
    return b


# ---------------------------------------------------------------- 75
def pugachev_farewell():
    b = snow_sky("pale") + hills_far(44, 480, ("#d4dcea", "#c4d0e0")) + snow_ground(560, 16, ("#f4f8fa", "#c8d4e2"), 60)
    b += log_wall(0, 700, 600, 140, "#8a6a42") + isba(250, 600, 1.0, 1, True) + snowy_fir(1500, 640, 320, 3) + bare_tree(1380, 590, 230, 4)
    b += e_shadow(1080, 790, 360, .25)
    b += g(sledge(0, 0, 1, 1, "#7a3a2a", False), 1000, 790, 1.05) + troika(1330, 800, 1.0, 1)
    b += pugachev(960, 748, 1.2, -1, sit=True, arm=[(-34, 36), (-72, -36)], arm2=[(10, 70), (50, 80)]) + e_hat("fur", 960, 748, 1.2, -1, "#2a2a2e", 1.04, 1.0, True)
    b += e_driver(1110, 740, 1.1, 1)
    b += e_snow_spray(900, 800, 10, 6, 180)
    # the crowd of the fortress people at the left, Akulina with her finger shaken at
    b += akulina(430, 840, 1.55, 1, arm=[(26, 60), (34, 100)]) + gerasim(250, 850, 1.5, 1, arm=[(20, 60), (30, 100)]) + palashka(110, 850, 1.35, 1)
    b += soldier(560, 850, 1.45, 1)
    b += grinyov(740, 880, 1.8, 1, arm=[(26, 56), (60, 90)]) + masha(640, 880, 1.8, 1, arm=[(20, 60), (50, 90)])
    b += snowfall(23, 80, .6, 0, 880, False)
    return b


PICS = {
    "62_savelich_begs": savelich_begs,
    "63_road_to_berda": road_to_berda,
    "64_seized_ravine": seized_ravine,
    "65_pugachev_hut": pugachev_hut,
    "66_pugachev_laughs": pugachev_laughs,
    "67_troika_gate": troika_gate,
    "68_troika_steppe": troika_steppe,
    "69_raven_eagle": raven_eagle,
    "70_arrive_fortress": arrive_fortress,
    "71_door_upper_room": door_upper_room,
    "72_masha_on_floor": masha_on_floor,
    "73_shvabrin_accuses": shvabrin_accuses,
    "74_masha_reunion": masha_reunion,
    "75_pugachev_farewell": pugachev_farewell,
}

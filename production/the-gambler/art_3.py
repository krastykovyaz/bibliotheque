#!/usr/bin/env python3
"""Artist 3: The Gambler, Babushka arrives and wins (pictures 54-87)."""
from gam_lib import *
import math

WOOD = "#4a2e1c"


# ---------------------------------------------------------------- local helpers
def bhand(cx, cy, s, flip, a):
    """Where the front hand of the seated Babushka lands for arm=a, chair at (cx, cy) scale s."""
    lx = -24 + .88 * a[1][0]
    ly = -56 + .88 * (-220 + a[1][1])
    return (cx + flip * lx * s, cy + ly * s)


def stick_from(p, ang, ln=260, back=70, w=8):
    """A walking stick through point p at angle ang (degrees, 0 = right, 90 = up)."""
    a = math.radians(ang)
    back = min(back, 22)
    x1, y1 = p[0] - back * math.cos(a), p[1] + back * math.sin(a)
    x2, y2 = p[0] + ln * math.cos(a), p[1] - ln * math.sin(a)
    return line(x1, y1, x2, y2, "#3a2a1c", w) + circ(x2, y2, w * .8, "#c8a050") + circ(p[0], p[1], 10, SKIN)


def sq_wheel(x, y, r=120):
    return ell(x, y + 10, r * 1.02, r * .38, "#2a180c") + f'<g transform="translate({x} {y}) scale(1 .34)">{wheel(0, 0, r)}</g>'


def rouleau(x, y, s=1.0):
    return g(rect(-9, -30, 18, 30, "#d8b040", 3) + ell(0, -30, 9, 4, "#f0d870") + rect(-9, -20, 18, 4, "#a07820"), x, y, s)


def plumes(x, y, s=1.0, flip=1):
    b = path("M-6 -318 C-40 -380 -20 -430 20 -450 C0 -400 10 -360 6 -318 Z", "#d86a8a") + path("M0 -318 C10 -390 50 -420 70 -430 C40 -390 30 -350 14 -316 Z", "#f1ece0") + path("M-4 -316 C-60 -350 -80 -390 -70 -420 C-50 -380 -30 -350 2 -316 Z", "#8a3a6a")
    b += ell(2, -318, 30, 9, "#2a1a30")
    return g(b, x, y, s, flip)


def crowd(seed, xs, y, s=.85, dy=6, coats=None):
    r = R(seed)
    out = ""
    for i, x in enumerate(xs):
        yy = y + r.uniform(-dy, dy)
        f = r.choice([1, -1])
        if i % 3 == 2:
            out += woman(x, yy, s, f, dress=r.choice(["#6a3a5a", "#3a5a6a", "#7a5a3a", "#5a3a4a", "#3a4a5a"]), hair=r.choice(["#2a1c14", "#8a5a30", "#d8b070"]), wide=1.25)
        else:
            out += gambler(x, yy, s * r.uniform(.97, 1.08), f, coat=r.choice(coats or ["#3a3036", "#2a2a38", "#4a3a2a", "#2a3a38", "#4a4a52"]), hair=r.choice(["#2a1c14", "#6a5a4a", "#cfc9c0"]))
    return out


def tbl_back(tx, ty, w, h, wheel_x=None, croup_xs=(), crowd_seed=3, crowd_xs=(), crowd_y=650, extra_back=""):
    """Hall + back crowd + croupiers + table (+ wheel). Table front edge at ty."""
    b = hall(crowd=False)
    b += crowd(crowd_seed, crowd_xs, 650, .9)
    for i, x in enumerate(croup_xs):
        b += croupier(x, ty - 40, 1.0, 1 if i % 2 else -1)
    b += extra_back
    b += rect(tx - w / 2 + 14, ty + 20, w - 28, 60, "#2a180c") + gaming_table(tx, ty, w, h)
    if wheel_x is not None:
        b += sq_wheel(wheel_x, ty - h * .5, 100)
    return b


def kursaal_front():
    b = vgrad(0, 0, W, 560, "#7a8cae", "#e8c8a0")
    b += rect(120, 120, 1360, 460, "#e6dcc4") + path("M90 130 L800 20 L1510 130 Z", "#c8bc9e") + path("M200 124 L800 50 L1400 124 Z", "#d8ccb0")
    b += "".join(column(x, 580, 420, 56) for x in range(200, 1500, 190))
    b += rect(560, 300, 480, 280, "#3a2a30") + path("M560 300 Q800 180 1040 300 Z", "#3a2a30") + glow(800, 440, 260, "#ffd890", .6)
    b += "".join(rect(x, 300, 90, 150, "#ffd890", 4, op(.55)) + line(x + 45, 300, x + 45, 450, "#c8bc9e", 4) for x in (260, 450, 1080, 1260))
    b += rect(0, 580, W, 320, "#b8a47a") + vgrad(0, 580, W, 320, "#b8a47a", "#7a6a48")
    b += "".join(rect(100 + i * 12, 580 + i * 14, 1400 - i * 24, 16, "#d8cfb6" if i % 2 else "#c8bea4") for i in range(4))
    b += gas_lamp(110, 700, 1.0) + gas_lamp(1490, 700, 1.0)
    return b


def study():
    """The General's study: dark panelled wall, bookcase, desk, a window with a heavy curtain; floor y=640."""
    b = wall("#4a3a34", "#3e302c", "#2a1a12", 640)
    b += rect(60, 60, 380, 520, "#2a1a12", 6) + "".join(rect(76, 76 + i * 100, 348, 90, "#3a2418") + "".join(rect(84 + k * 22, 80 + i * 100 + (k % 3) * 8, 16, 80 - (k % 3) * 8, c) for k, c in zip(range(15), ["#6a2a2a", "#2a4a5a", "#6a5a2a", "#3a3a5a", "#5a3a2a"] * 3)) for i in range(5))
    b += window(1100, 90, 260, 340, ("#14183a", "#3a3c68"), rain=False, curtain="#5a2a34", garden=False)
    b += frame(560, 120, 220, 170, "#3a4a50") + glow(800, 360, 620, "#ffc873", .3)
    return b


def desk(x, y, w=420):
    b = rect(x - w / 2, y, w, 26, "#3a2214", 4) + rect(x - w / 2 + 16, y + 26, 40, 150, "#2a180c") + rect(x + w / 2 - 56, y + 26, 40, 150, "#2a180c") + rect(x - w / 2 + 56, y + 26, w - 112, 40, "#321c10")
    b += lamp(x - w / 3, y, .7, "#3a8a5a") + rect(x + 20, y - 8, 90, 8, "#efe6d2") + banknotes(x + 140, y - 14, .6)
    return b


# ---------------------------------------------------------------- 54
@pic("54_babushka_polina")
def _54():
    b = hotel_room("#8a7c6a", "#7a6c5a", lit=True, curtain="#6a3040")
    b += table(250, 520, 220) + cup(210, 516) + cup(290, 514) + lamp(250, 440, .5, "#c8603c", False)
    b += glow(700, 520, 520, "#ffe0a0", .3)
    b += babushka_chair(610, 840, 1.5, 1, carried=False, arm=[(56, 44), (110, 34)])
    b += polina(815, 850, 1.5, -1, arm=[(26, 50), (52, 30)], tilt=-6)
    b += tufts(4, 700, 880, 0, "#000")
    return b


# ---------------------------------------------------------------- 55
@pic("55_rooms_inspection")
def _55():
    b = wall("#8a7c5a", "#7c6e50", "#3a251c", 640)
    # open door to the bath, left
    b += rect(60, 120, 250, 520, "#2a1a12") + rect(76, 136, 218, 504, "#d8e4e8") + rect(76, 136, 218, 504, "#ffffff", 0, op(.15))
    b += ell(190, 600, 100, 22, "#e8eef0") + path("M90 560 L290 560 L270 620 Q190 640 110 620 Z", "#f4f6f6") + line(110, 560, 110, 520, "#c8a050", 8) + circ(110, 514, 10, "#c8a050")
    # classical painting
    b += rect(500, 90, 520, 330, GOLD, 6) + rect(520, 110, 480, 290, "#a8c4d8") + rect(520, 300, 480, 100, "#5a7a4a")
    b += "".join(rect(600 + i * 70, 190, 18, 120, "#efe6d2") for i in range(4)) + path("M580 190 L710 130 L840 190 Z", "#efe6d2") + circ(900, 200, 26, "#e8d8b0")
    b += path("M880 400 L930 300 L970 400 Z", "#c88a6a")
    b += rug(760, 840, 800, "#5a2a3c") + chandelier(780, 40, .9) + glow(800, 400, 700, "#ffc873", .28)
    b += column(1400, 640, 540, 60)
    # carried chair, left-centre; Potapych behind
    b += babushka_chair(660, 870, 1.5, 1, carried=True, arm=[(30, 30), (70, 40)])
    b += potapych(330, 890, 1.4, 1, arm=[(20, 70), (40, 90)])
    b += marfa(1000, 850, 1.4, -1)
    b += man(1230, 840, 1.45, -1, coat="#1a1a22", trousers="#14141a", hair="#d8d4cc", style="short", beard=("#d8d4cc", 20), wide=.95, tilt=16, arm=[(18, 70), (30, 108)], apron=True)
    return b


# ---------------------------------------------------------------- 56
@pic("56_babushka_scolds_general")
def _56():
    b = hotel_room("#7a8470", "#6a7460", lit=True, curtain="#4a3a58")
    b += glow(600, 500, 500, "#ffe0a0", .25)
    a = [(40, -10), (76, -70)]
    cx, cy, s = 560, 840, 1.5
    b += babushka_chair(cx, cy, s, 1, carried=False, arm=a)
    p = bhand(cx, cy, s, 1, a)
    b += stick_from(p, 22, 330, 80)
    b += general(1040, 850, 1.5, -1, tilt=-8, arm=[(26, 34), (36, -8)], arm2=[(10, 40), (26, -20)])
    b += alexei(1420, 780, 1.1, -1, arm=[(18, 24), (24, -8)], tilt=10)
    return b


# ---------------------------------------------------------------- 57
@pic("57_babushka_wants_roulette")
def _57():
    b = hotel_room("#8a7a5a", "#7a6c4e", lit=True, curtain="#7a3a30")
    b += potapych(180, 770, 1.0, 1) + glow(800, 500, 520, "#ffe0a0", .25)
    a = [(40, -10), (90, -30)]
    cx, cy, s = 760, 850, 1.5
    b += babushka_chair(cx, cy, s, 1, carried=False, arm=a)
    p = bhand(cx, cy, s, 1, a)
    b += stick_from(p, 25, 240, 50)
    b += marfa(400, 850, 1.4, 1, arm=[(30, 20), (42, -10)], arm2=[(10, 30), (24, -4)], tilt=-6)
    b += general(1260, 850, 1.45, -1, tilt=8, arm=[(26, 30), (30, 4)], arm2=[(10, 34), (22, 6)])
    b += table(1480, 560, 160) + cup(1480, 556)
    return b


# ---------------------------------------------------------------- 58
@pic("58_chair_avenue_procession")
def _58():
    b = avenue(seed=11)
    # passers-by
    b += woman(250, 620, .7, 1, dress="#5a6a8a", hair="#2a1c14", wide=1.4, tilt=-4) + gambler(150, 640, .75, 1, coat="#3a3036", tilt=-6)
    b += woman(1390, 620, .7, -1, dress="#8a5a6a", hair="#8a5a30", wide=1.4, tilt=4) + gambler(1470, 640, .75, -1, coat="#2a3a38", tilt=6)
    b += general(190, 650, .8, 1, arm=[(26, 30), (30, -20)], arm2=[(10, 34), (24, -24)], tilt=8)
    b += desgrieux(330, 636, .78, 1, arm=[(26, 40), (44, 10)], tilt=6)
    b += blanche(470, 626, .76, 1, arm=[(26, 40), (50, 0)], tilt=6)
    cx, cy, s = 900, 790, 1.2
    b += babushka_chair(cx, cy, s, 1, carried=True, arm=[(30, 30), (70, 40)])
    b += porter(cx - 176 * s - 24, cy + 6, 1.15, 1) + porter(cx + 150 * s - 24, cy + 6, 1.15, 1)
    b += potapych(1190, 860, 1.35, -1, arm=[(10, 70), (30, 110)]) + marfa(1400, 860, 1.35, -1, arm=[(30, 40), (60, 90)])
    return b


# ---------------------------------------------------------------- 60
@pic("60_babushka_hall_gaze")
def _60():
    b = tbl_back(800, 690, 1100, 140, 520, (700, 880, 1060), 5, range(120, 1500, 140))
    b += chips(1000, 630, 5, 1.0) + gold_coins(790, 650, 1.0)
    cx, cy, s = 760, 880, 1.5
    b += babushka_chair(cx, cy, s, 1, carried=False, arm=[(30, 20), (62, -20)], tilt=-6)
    b += alexei(1060, 880, 1.5, -1, arm=[(20, 50), (30, 70)])
    b += crowd(8, (160, 1400), 860, 1.3)
    return b


# ---------------------------------------------------------------- 61
@pic("61_babushka_examines_players")
def _61():
    b = tbl_back(800, 690, 1200, 140, 560, (560, 800, 1040), 9, range(100, 1500, 150))
    b += chips(900, 630, 4) + gold_coins(1040, 650) + rake(330, 640, .8, 1)
    cx, cy, s = 560, 880, 1.5
    a = [(40, 0), (90, -20)]
    b += babushka_chair(cx, cy, s, 1, carried=False, arm=a)
    b += stick_from(bhand(cx, cy, s, 1, a), 12, 250, 60)
    b += woman(1150, 880, 1.5, -1, dress="#7a2a5a", hair="#2a1c14", wide=1.7, arm=[(10, 60), (-6, 30)])
    b += plumes(1150, 880, 1.5, -1) + alexei(250, 880, 1.45, 1, arm=[(20, 50), (30, 70)])
    return b


# ---------------------------------------------------------------- 63
@pic("63_potapych_stakes")
def _63():
    b = tbl_back(800, 700, 1300, 150, 1000, (560, 760), 12, range(100, 1500, 170))
    b += rect(450, 600, 330, 80, "none", 0, 'stroke="#e8e0c8" stroke-width="3" opacity=".5"') + path("M520 615 L610 615 L565 670 Z", "#c8283a") + path("M640 615 L730 615 L685 670 Z", "#14141a")
    b += gold_coins(1150, 665) + gold_coins(660, 664, .8, 1)
    a = [(40, 20), (84, 0)]
    cx, cy, s = 1180, 890, 1.45
    b += babushka_chair(cx, cy, s, -1, carried=False, arm=a, tilt=8)
    p = bhand(cx, cy, s, -1, a)
    b += line(p[0] + 40, p[1] + 90, p[0] - 10, p[1] - 10, "#3a2a1c", 8) + circ(p[0] - 10, p[1] - 12, 9, "#c8a050")
    b += potapych(480, 890, 1.45, 1, arm=[(50, 50), (112, 90)], arm2=[(-4, 60), (6, 108)], tilt=6)
    return b


# ---------------------------------------------------------------- 64
@pic("64_zero_comes_up")
def _64():
    b = hall(crowd=False) + crowd(14, range(100, 1500, 160), 650, .9)
    b += croupier(1000, 664, 1.1, -1, arm=[(30, -20), (50, -90)]) + croupier(560, 664, 1.1, 1, arm=[(20, 60), (80, 100)])
    b += rect(150, 720, 1300, 60, "#2a180c") + gaming_table(800, 700, 1300, 170)
    b += sq_wheel(420, 615, 150)
    b += circ(441, 612, 7, "#f4f0e4")
    b += rake(700, 650, 1.0, 1) + chips(900, 640, 5) + chips(1000, 660, 6, 1.1) + gold_coins(1100, 670, 1.1, 3)
    cx, cy, s = 1130, 900, 1.45
    b += babushka_chair(cx, cy, s, -1, carried=False, arm=[(30, -30), (46, -100)], arm2=[(10, -30), (14, -90)])
    b += alexei(380, 900, 1.5, 1, arm=[(30, -10), (60, -60)], arm2=[(10, 0), (20, -70)], tilt=-10)
    return b


# ---------------------------------------------------------------- 65
@pic("65_babushka_wins_big")
def _65():
    b = hall(crowd=False) + crowd(21, range(60, 1560, 120), 650, .9)
    b += croupier(520, 664, 1.1, 1, arm=[(20, 60), (60, 100)]) + croupier(800, 664, 1.1, -1, arm=[(20, 60), (60, 100)]) + croupier(1080, 664, 1.1, -1, arm=[(20, 60), (60, 100)])
    b += rect(120, 720, 1360, 60, "#2a180c") + gaming_table(800, 700, 1400, 190)
    b += sq_wheel(300, 610, 120)
    for i, x in enumerate(range(480, 1350, 90)):
        b += chips(x, 650 + (i % 2) * 22, 3 + (i * 7) % 6, 1.0 + (i % 3) * .1) if i % 3 else gold_coins(x, 660 + (i % 2) * 10, 1.2, 3)
    b += "".join(rouleau(560 + i * 70, 640 + (i % 2) * 14, 1.1) for i in range(0, 10, 2))
    b += babushka_chair(800, 900, 1.5, 1, carried=False, arm=[(30, -30), (46, -100)], arm2=[(10, -30), (14, -90)])
    b += crowd(5, (130, 280, 1330, 1470), 890, 1.4) + crowd(6, (60, 1540), 840, 1.2)
    b += potapych(1130, 900, 1.5, -1, arm=[(30, 20), (40, -30)])
    return b


# ---------------------------------------------------------------- 66
@pic("66_settled_with_attention")
def _66():
    off = man(760, 660, 1.4, 1, coat="#22222c", hair="#bdb8b0", style="bald", beard=("#bdb8b0", 24), chain=True, arm=[(40, 80), (100, 140)], arm2=[(10, 60), (30, 90)], wide=1.1)
    b = tbl_back(800, 700, 1300, 170, None, (1100,), 31, range(80, 1560, 130), extra_back=off)
    b += chips(1000, 660, 5) + chips(1060, 670, 4)
    b += "".join(rouleau(430 + i * 50, 650 + (i % 2) * 14, 1.3) for i in range(5))
    b += banknotes(920, 540, 1.0) + banknotes(980, 600, 1.2)
    cx, cy, s = 1130, 900, 1.5
    b += babushka_chair(cx, cy, s, -1, carried=False, arm=[(40, 20), (100, 0)])
    b += crowd(41, (120, 300, 1500), 880, 1.35) + alexei(1380, 900, 1.5, -1, arm=[(10, 40), (20, 70)])
    return b


# ---------------------------------------------------------------- 67
@pic("67_babushka_beaming")
def _67():
    b = tbl_back(380, 690, 700, 130, 250, (200, 480), 17, range(60, 700, 140))
    b += crowd(18, range(700, 1560, 130), 650, .9)
    b += general(430, 900, 1.45, 1, tilt=8, arm=[(40, 20), (84, -20)], arm2=[(20, 30), (60, 10)])
    b += desgrieux(660, 880, 1.4, 1, tilt=8, arm=[(40, 20), (80, 0)])
    b += blanche(880, 890, 1.45, 1, tilt=6, arm=[(40, 20), (90, 20)])
    cx, cy, s = 1250, 880, 1.5
    a = [(50, -30), (86, -90)]
    b += babushka_chair(cx, cy, s, 1, carried=False, arm=a)
    p = bhand(cx, cy, s, 1, a)
    b += g(path("M-16 0 C-20 30 20 30 16 0 Z", "#6a4a2a") + path("M-16 0 Q0 -14 16 0", "none", "#c8a050", 5) + circ(0, 14, 6, "#d8b040"), p[0], p[1] - 4, 1.4)
    return b


# ---------------------------------------------------------------- 68
@pic("68_porters_tipped")
def _68():
    b = kursaal_front()
    cx, cy, s = 760, 800, 1.45
    a = [(50, 20), (110, 10)]
    b += babushka_chair(cx, cy, s, 1, carried=False, arm=a)
    p = bhand(cx, cy, s, 1, a)
    b += gold_coins(p[0] + 6, p[1] - 10, .7, 2)
    b += porter(1100, 830, 1.45, -1, tilt=12, arm=[(-20, 60), (-50, 40)], arm2=[(0, 60), (-30, 60)]) + porter(1330, 790, 1.2, -1, tilt=10, arm=[(20, 60), (26, 100)])
    # ragged Frenchman
    b += man(160, 840, 1.45, 1, coat="#5a5248", trousers="#3a362e", hair="#4a3a2a", style="short", moust="#4a3a2a", wide=.9, tilt=10, arm=[(30, 50), (62, 40)]) 
    b += path("M130 520 L190 520 L186 560 L134 560 Z", "#4a4238") + ell(160, 520, 40, 8, "#3a3228")
    b += blanche(450, 840, 1.4, 1, tilt=8, arm=[(20, 70), (30, 108)], arm2=[(20, 70), (30, 108)])
    b += gold_coins(560, 720, .7, 2) * 0
    b += potapych(480 + 330, 840, 1.4, 1, arm=[(10, 70), (30, 110)]) if False else ""
    return b


# ---------------------------------------------------------------- 71
@pic("71_alexei_staircase_thoughts")
def _71():
    b = stairs_hall()
    b += rect(0, 0, W, H, "#10101c", 0, op(.38))
    b += rect(640, 110, 320, 240, "#0e1230") + path("M640 110 Q800 40 960 110 Z", "#0e1230") + path("M652 340 L652 130 Q800 70 948 130 L948 340 Z", "#2a3a68") + line(800, 80, 800, 340, "#cfc6ae", 8) + line(652, 220, 948, 220, "#cfc6ae", 8)
    b += circ(740, 170, 18, "#f4efe2") + glow(740, 170, 160, "#cfd8ff", .35)
    b += gas_lamp(230, 520, .9) + gas_lamp(1370, 520, .9)
    b += glow(800, 700, 520, "#ffc873", .18)
    # figure going up, a hand to the chin
    b += alexei(700, 664, .95, 1, arm=[(24, 50), (26, 20)], arm2=[(-10, 60), (4, 100)], tilt=8)
    return b


# ---------------------------------------------------------------- 74
@pic("74_conclave_study")
def _74():
    b = study() + desk(640, 600, 460)
    # door on the right
    b += rect(1380, 160, 180, 480, "#2a1a12") + rect(1392, 172, 156, 468, "#6a4a2a") + circ(1410, 420, 8, "#c8a050") + glow(1470, 360, 260, "#ffd890", .25)
    b += mme_cominges(400, 830, 1.5, 1, arm=[(30, 50), (50, 30)])
    b += general(620, 880, 1.5, 1, tilt=8, arm=[(40, 30), (86, 0)], arm2=[(20, 40), (60, 30)])
    b += desgrieux(870, 830, 1.45, 1, arm=[(30, 40), (70, 30)])
    b += blanche(1070, 860, 1.5, 1, arm=[(40, 30), (84, 10)])
    b += alexei(1350, 850, 1.5, -1)
    return b


# ---------------------------------------------------------------- 75
@pic("75_blanche_pleads")
def _75():
    b = hotel_room("#7a5a60", "#6a4a52", lit=True, curtain="#3a3a58")
    b += glow(800, 480, 560, "#ffe0a0", .3)
    b += blanche(620, 880, 1.6, 1, arm=[(40, 50), (96, 70)], arm2=[(30, 50), (80, 82)], tilt=-6)
    b += alexei(960, 880, 1.6, -1, arm=[(30, 50), (80, 66)], arm2=[(20, 50), (60, 82)])
    b += general(1360, 860, 1.45, -1, arm=[(30, 70), (14, 56)], arm2=[(10, 70), (22, 54)], tilt=8)
    b += table(220, 600, 220) + cup(200, 596) + lamp(260, 590, .5, "#c8603c", False)
    return b


# ---------------------------------------------------------------- 77
@pic("77_cleared_for_babushka")
def _77():
    bow = croupier(800, 664, 1.1, 1, tilt=10, arm=[(30, 50), (70, 40)])
    b = tbl_back(800, 700, 1300, 170, 1130, (440, 620, 980), 23, range(80, 1560, 130), extra_back=bow)
    b += chips(480, 650, 5) + gold_coins(640, 660) + chips(930, 660, 4)
    for x in (330, 1110):
        b += rect(x - 40, 740, 90, 14, "#6a4a2a", 5) + rect(x - 40, 750, 10, 60, "#6a4a2a") + rect(x + 40, 750, 10, 60, "#6a4a2a") + rect(x - 44, 650, 10, 100, "#6a4a2a", 4)
    b += crowd(24, (170, 260, 1380, 1480), 880, 1.4) + crowd(25, (520, 1260), 820, 1.2)
    b += babushka_chair(800, 900, 1.5, 1, carried=False, arm=[(30, 20), (62, -10)])
    b += potapych(480, 900, 1.5, 1, arm=[(10, 70), (30, 110)])
    return b


# ---------------------------------------------------------------- 78
@pic("78_red_lost")
def _78():
    cr = croupier(1010, 668, 1.15, -1, arm=[(30, 60), (90, 90)])
    b = tbl_back(800, 700, 1300, 170, 300, (600,), 29, range(80, 1560, 130), extra_back=cr)
    b += path("M560 620 L690 568 L820 620 L690 672 Z", "#c8283a") + path("M560 620 L690 568 L820 620 L690 672 Z", "none", "#e8e0c8", 3)
    b += gold_coins(690, 622, 1.1, 3) + chips(1180, 650, 4)
    b += rake(700, 645, 1.2, 1)
    b += babushka_chair(1080, 900, 1.5, -1, carried=False, arm=[(30, 20), (60, 0)], arm2=[(20, 40), (40, -10)], tilt=-14)
    b += alexei(420, 900, 1.5, 1, arm=[(24, 50), (40, 20)], arm2=[(10, 56), (26, 24)], tilt=-10)
    b += potapych(720, 900, 1.45, 1, arm=[(24, 50), (40, 20)], arm2=[(10, 56), (26, 24)], tilt=-10)
    return b


# ---------------------------------------------------------------- 81
@pic("81_avenue_meeting_company")
def _81():
    b = avenue(seed=33)
    cx, cy, s = 640, 800, 1.3
    a = [(40, -10), (80, -60)]
    b += potapych(130, cy + 20, 1.15, 1, arm=[(10, 70), (30, 110)])
    b += babushka_chair(cx, cy, s, 1, carried=True, arm=a)
    b += porter(cx - 176 * s - 24, cy + 6, 1.2, 1) + porter(cx + 150 * s - 24, cy + 6, 1.2, 1)
    p = bhand(cx, cy, s, 1, a)
    b += stick_from(p, 40, 260, 60)
    b += general(1030, 800, 1.2, -1, tilt=14, arm=[(20, 70), (30, 108)], arm2=[(10, 40), (22, 20)])
    b += desgrieux(1190, 760, 1.15, -1, tilt=14, arm=[(30, 40), (60, 20)])
    b += blanche(1330, 740, 1.15, -1, tilt=8, arm=[(20, 70), (30, 108)])
    b += mme_cominges(1460, 700, 1.0, -1, tilt=8)
    b += prince(1280, 800, 1.2, -1, tilt=14)
    return b


# ---------------------------------------------------------------- 82
@pic("82_bank_office")
def _82():
    b = wall("#6a5238", "#5c4630", "#2a1a12", 640)
    # the door, left, open on the street
    b += rect(60, 140, 360, 500, "#2a1a12") + vgrad(76, 156, 328, 484, "#aebcc8", "#d8d0b0") + rect(76, 560, 328, 80, "#b8a47a") + rect(76, 500, 328, 6, "#8a7a5a")
    b += tree(110, 560, 260, seed=3) 
    b += babushka_chair(250, 700, .95, 1, carried=False, arm=[(30, 30), (60, 40)])
    b += rect(76, 640, 328, 20, "#3a2214")
    # shelves with ledgers, safe
    b += rect(520, 100, 700, 280, "#2a180c", 6) + "".join(rect(536 + k * 28, 116 + (k % 2) * 6, 22, 110 - (k % 2) * 6, c) for k, c in zip(range(24), ["#6a2a2a", "#2a3a2a", "#4a3a2a", "#2a2a4a"] * 6))
    b += "".join(rect(536 + k * 28, 246 + (k % 2) * 6, 22, 110 - (k % 2) * 6, c) for k, c in zip(range(24), ["#4a3a2a", "#6a2a2a", "#2a2a4a", "#2a3a2a"] * 6))
    b += rect(1300, 220, 220, 360, "#2a2e34", 8) + circ(1410, 400, 46, "#4a5058") + circ(1410, 400, 14, "#c8a050") + glow(800, 380, 560, "#ffc873", .25)
    # counter with a brass grille
    b += "".join(line(540 + k * 40, 380, 540 + k * 40, 560, "#c8a050", 4) for k in range(20)) + rect(500, 372, 960, 12, "#c8a050")
    # clerk, bored, head on hand
    b += man(1000, 600, 1.4, -1, coat="#3a3a4a", hair="#8a7a5a", style="short", moust="#8a7a5a", wide=.9, tilt=8, arm=[(20, 60), (24, 20)], arm2=[(-10, 60), (10, 100)])
    b += rect(480, 560, 1000, 30, "#4a2e1c", 4) + rect(500, 590, 960, 300, "#3a2214") + "".join(rect(500 + i * 120, 600, 100, 280, "#4a2e1c", 4) for i in range(8))
    # Alexei counting notes at the counter
    b += alexei(660, 890, 1.55, 1, arm=[(40, 40), (84, 70)], arm2=[(30, 50), (70, 80)], tilt=10)
    b += banknotes(790, 572, 1.2) + banknotes(860, 566, 1.2) + banknotes(930, 574, 1.0)
    b += lamp(1200, 560, .8, "#3a8a5a")
    return b


# ---------------------------------------------------------------- 84
@pic("84_desgrieux_darts_up")
def _84():
    b = avenue(seed=44)
    b += mme_cominges(1040, 640, .85, -1, arm=[(20, 50), (30, 70)]) + blanche(1170, 630, .85, -1, arm=[(20, 50), (30, 70)])
    cx, cy, s = 480, 850, 1.55
    b += babushka_chair(cx, cy, s, 1, carried=False, arm=[(30, 20), (70, 20)])
    b += potapych(180, 850, 1.45, 1, arm=[(10, 70), (30, 110)]) 
    b += desgrieux(920, 870, 1.55, -1, tilt=16, arm=[(30, 30), (60, -20)], arm2=[(-10, 50), (0, 90)])
    return b


# ---------------------------------------------------------------- 85
@pic("85_babushka_scolds_desgrieux")
def _85():
    b = avenue(seed=55)
    r = R(7)
    b += crowd(52, (160, 330, 1330, 1470), 650, .8)
    cx, cy, s = 470, 860, 1.5
    a = [(40, -10), (80, -70)]
    b += babushka_chair(cx, cy, s, 1, carried=False, arm=a)
    p = bhand(cx, cy, s, 1, a)
    b += stick_from(p, 35, 330, 80)
    b += desgrieux(980, 880, 1.55, -1, tilt=-6, arm=[(10, 50), (-20, 40)], arm2=[(30, 50), (50, 40)])
    b += crowd(53, (800, 1220), 700, 1.0)
    return b


# ---------------------------------------------------------------- 87
@pic("87_family_at_babushka")
def _87():
    b = hotel_room("#7a6a5a", "#6a5c4e", lit=True, window_on=False) + frame(850, 110, 240, 190, "#3a4a50")
    b += rect(1240, 120, 240, 520, "#2a1a12") + rect(1254, 134, 212, 506, "#6a4a2a") + circ(1270, 400, 9, "#c8a050")
    b += glow(700, 480, 560, "#ffe0a0", .3)
    cx, cy, s = 760, 880, 1.5
    a = [(40, -10), (80, -50)]
    b += babushka_chair(cx, cy, s, 1, carried=False, arm=a)
    p = bhand(cx, cy, s, 1, a)
    b += stick_from(p, 40, 240, 60)
    b += general(1060, 900, 1.5, -1, tilt=14, arm=[(40, 50), (70, 20)], arm2=[(20, 50), (56, 30)])
    b += desgrieux(380, 760, 1.2, 1, arm=[(20, 50), (40, 60)])
    b += blanche(260, 880, 1.35, 1, arm=[(20, 50), (40, 60)])
    b += mme_cominges(560, 760, 1.15, 1, arm=[(30, 60), (20, 30)])
    b += polina(1160, 760, 1.2, -1, arm=[(10, 70), (10, 108)])
    b += marfa(1370, 780, 1.4, -1, arm=[(30, 20), (66, -30)], arm2=[(10, 40), (50, 10)], tilt=-6)
    return b


if __name__ == "__main__":
    import sys
    render_all(sys.argv[1:] or None)

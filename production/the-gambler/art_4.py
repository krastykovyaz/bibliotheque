#!/usr/bin/env python3
"""Pictures 88-116 (part 4) of The Gambler."""
from gam_lib import *
import random

# ------------------------------------------------------------------ helpers (local)
def P(x, y, s, flip, dx, dy):
    """World point for a local point (dx, dy) of a figure at (x, y), scale s."""
    return x + flip * s * dx, y + s * dy


def rot(inner, a, cx, cy):
    return f'<g transform="rotate({a} {cx:.0f} {cy:.0f})">{inner}</g>'


def door(x, y, w=180, h=400, col="#4a3024", lit=False):
    b = rect(x - 10, y - h - 10, w + 20, h + 10, "#2a1a14") + rect(x, y - h, w, h, col) + rect(x + 16, y - h + 16, w - 32, h * .4, "#00000022") + rect(x + 16, y - h * .5, w - 32, h * .42, "#00000022")
    b += circ(x + w - 22, y - h * .48, 8, GOLD)
    if lit:
        b += rect(x + 6, y - 6, w - 12, 6, "#ffd890")
    return b


def sofa(x, y, w=420, col="#6a3040", s=1.0):
    """Sofa seen from the front/side, floor at y; seat top at y-100."""
    b = rect(-w / 2, -190, w, 120, col, 24) + rect(-w / 2 - 20, -130, 44, 110, col, 18) + rect(w / 2 - 24, -130, 44, 110, col, 18) + rect(-w / 2 + 14, -110, w - 28, 44, "#00000028", 14)
    b += rect(-w / 2 - 6, -30, 20, 30, "#2a1a14") + rect(w / 2 - 14, -30, 20, 30, "#2a1a14")
    return g(b, x, y, s)


def chair_side(x, y, s=1.0, col="#6a4a2a"):
    """A plain chair (back on the left, seat at -100)."""
    return g(rect(-40, -100, 90, 14, col, 5) + rect(-40, -86, 10, 86, col) + rect(40, -86, 10, 86, col) + rect(-44, -230, 12, 136, col, 5), x, y, s)


def bed(x, y, s=1.0):
    b = rect(-40, -150, 560, 44, "#3a251c", 6) + rect(-40, -260, 28, 260, "#3a251c", 8) + rect(500, -190, 24, 190, "#3a251c", 8)
    b += rect(-14, -170, 520, 52, "#d8d0bc", 14) + rect(-10, -126, 510, 30, "#8a3a40", 8)
    b += rect(-6, -196, 110, 40, "#efe9dc", 18)
    return g(b, x, y, s)


def trunk(x, y, w=200, h=110, col="#6a4a2a", s=1.0):
    b = rect(0, -h, w, h, col, 8) + rect(0, -h, w, 16, "#4a3220", 6) + rect(w * .2, -h, 10, h, "#2a1a14") + rect(w * .75, -h, 10, h, "#2a1a14") + rect(w / 2 - 10, -h * .55, 20, 24, GOLD, 3)
    return g(b, x, y, s)


def bag(x, y, s=1.0, col="#7a5a3a"):
    return g(path("M-34 0 C-44 -50 -30 -84 0 -84 C30 -84 44 -50 34 0 Z", col) + path("M-18 -80 C-12 -108 12 -108 18 -80", "none", "#2a1a14", 7), x, y, s)


def parcel(x, y, w=70, h=50, col="#b89a6a", s=1.0):
    return g(rect(0, -h, w, h, col, 3) + line(w / 2, -h, w / 2, 0, "#6a4a2a", 4) + line(0, -h / 2, w, -h / 2, "#6a4a2a", 4), x, y, s)


def note(x, y, a=0, s=1.0):
    return g(rect(-40, -16, 80, 32, "#d8d4a8", 3) + rect(-33, -10, 66, 20, "none", 0, 'stroke="#8a8a60" stroke-width="2"') + circ(0, 0, 7, "#a0a070"), x, y, s, 1, f'transform-origin="0 0"').replace('<g transform="translate(%.0f %.0f)' % (x, y), '<g transform="translate(%.0f %.0f) rotate(%d)' % (x, y, a)) if False else \
        f'<g transform="translate({x:.0f} {y:.0f}) rotate({a}) scale({s})">' + rect(-40, -16, 80, 32, "#d8d4a8", 3) + rect(-33, -10, 66, 20, "none", 0, 'stroke="#8a8a60" stroke-width="2"') + circ(0, 0, 7, "#a0a070") + '</g>'


def coin_roll(x, y, a=0, s=1.0):
    return f'<g transform="translate({x:.0f} {y:.0f}) rotate({a}) scale({s})">' + rect(-34, -12, 68, 24, "#d8b040", 8) + "".join(line(-26 + i * 12, -12, -26 + i * 12, 12, "#a07a20", 2) for i in range(5)) + rect(-34, -12, 68, 6, "#f4dc78", 3) + '</g>'


def dark(op_=0.55, col="#05060e"):
    return rect(0, 0, W, H, col, 0, op(op_))


def moon(x, y, r=40):
    return glow(x, y, r * 4, "#c8d4f0", .35) + circ(x, y, r, "#e8ecf4")


def hat(x, y, s=1.0):
    return g(ell(0, 0, 54, 12, "#14141a") + rect(-34, -64, 68, 64, "#14141a", 6) + rect(-34, -16, 68, 10, "#3a3a46"), x, y, s)


def stick(x, y, a=20, ln=200):
    return f'<g transform="translate({x} {y}) rotate({a})">' + line(0, 0, 0, -ln, "#4a3220", 8) + circ(0, -ln, 9, GOLD) + '</g>'


def shadow(x, y, rx, ry=10, o=.35):
    return ell(x, y, rx, ry, "#000", op(o))


def letter(x, y, a=-10, s=1.0):
    return f'<g transform="translate({x:.0f} {y:.0f}) rotate({a}) scale({s})">' + rect(-30, -22, 60, 44, "#f4efe2", 2) + line(-20, -8, 20, -8, "#8a8470", 2) + line(-20, 2, 20, 2, "#8a8470", 2) + line(-20, 12, 6, 12, "#8a8470", 2) + '</g>'


def sconce(x, y):
    return glow(x, y - 20, 150, "#ffd890", .6) + rect(x - 6, y - 10, 12, 40, "#8a6a30") + rect(x - 5, y - 40, 10, 32, "#f4efe2") + path(f"M{x} {y-64} C{x+10} {y-52} {x+6} {y-44} {x} {y-42} C{x-6} {y-44} {x-8} {y-52} {x} {y-64} Z", "#ffd04a")


def noshadow(): return ""


# ------------------------------------------------------------------ 88
@pic("88_babushka_polina_talk")
def p88():
    b = hotel_room(wall_col="#6a6048", stripe="#5c5440", night=True, lit=True, rugcol="#5a2a3c")
    b += dark(.25)
    b += table(520, 480, 220, 220, "#3a2a40") + lamp(520, 482, 1.25) + glow(520, 380, 560, "#ffc873", .3)
    b += shadow(1050, 790, 200, 18)
    b += babushka_chair(1090, 800, 1.55, -1, carried=False, arm=[(40, 30), (96, -8)])
    b += shadow(260, 800, 90, 12)
    b += polina(260, 800, 1.5, 1, arm=[(10, 60), (40, 96)], arm2=[(6, 60), (30, 94)])
    b += glow(620, 560, 700, "#ffb860", .18)
    return b


# ------------------------------------------------------------------ 89
@pic("89_alexei_lying_room")
def p89():
    b = rect(0, 0, W, 600, "#2e2a3c") + "".join(rect(x, 0, 14, 600, "#3a3648", 0, op(.5)) for x in range(30, W, 96))
    b += vgrad(0, 600, W, 300, "#2a1a14", "#0e0808") + rect(0, 520, W, 80, "#00000040")
    b += window(1180, 90, 260, 340, ("#0a0e26", "#26305a"), rain=False, curtain="#4a2a3a", garden=False) + moon(1330, 190, 30)
    # ceiling cracks and the candle-light pool
    b += glow(560, 40, 520, "#ffc873", .22) + path("M300 0 L360 70 L330 120 L400 170", "none", "#14101a", 3, op(.6)) + path("M900 0 L860 60 L930 110", "none", "#14101a", 3, op(.5))
    b += frame(160, 150, 210, 150, "#3a3a4a")
    # bed along the bottom, lying figure
    b += bed(260, 800, 1.55)
    hx, hy = 340, 530
    b += g(rect(0, -50, 600, 56, "#3a4236", 24) + rect(480, -44, 240, 46, "#2a2a30", 20) + ell(740, -20, 20, 30, "#14141a"), 372, 594, 1.0)
    b += f'<g transform="translate({hx} {hy}) rotate(-80)">' + head(0, 0, "#2a1c14", "short") + '</g>'
    b += g(rect(0, -60, 520, 36, "#efe9dc", 14) if False else "", 0, 0)
    b += path("M420 560 C480 530 560 540 600 580", "none", "#3a4236", 24)
    b += circ(604, 582, 10, SKIN)
    # night table with a candle
    b += rect(60, 560, 150, 18, "#3a251c", 4) + rect(70, 578, 130, 160, "#2a1a14") + rect(80, 590, 110, 60, "#00000030", 4)
    b += candle(135, 560, 1.6)
    b += glow(135, 460, 520, "#ffb860", .3)
    b += ell(1040, 740, 360, 22, "#5a2a3c", op(.5))
    return b


# ------------------------------------------------------------------ 90
@pic("90_potapych_report")
def p90():
    b = rect(0, 0, W, 620, "#7a6c50") + "".join(rect(x, 0, 12, 620, "#6a5e44", 0, op(.5)) for x in range(20, W, 80)) + rect(0, 540, W, 80, "#00000030")
    b += vgrad(0, 620, W, 280, "#4a2a30", "#1a0c10") + path("M0 700 L1600 700 L1600 840 L0 840 Z", "#7a2230", 0, 0, op(.9))
    b += rect(0, 700, W, 8, GOLD, 0, op(.6)) + rect(0, 832, W, 8, GOLD, 0, op(.6))
    for x in (120, 460, 1380):
        b += door(x, 620, 140, 330, "#4a3024")
    b += door(1000, 620, 200, 380, "#5a3a28", lit=True)  # Babushka's door
    b += sconce(330, 330) + sconce(790, 330) + sconce(1280, 330)
    b += dark(.38) + glow(790, 380, 900, "#ffc873", .15)
    b += shadow(560, 770, 90, 12) + shadow(1010, 780, 100, 12)
    b += alexei(540, 780, 1.55, 1, arm=[(14, 70), (36, 112)], arm2=[(30, 40), (56, 14)])
    b += potapych(1050, 790, 1.55, -1, arm=[(46, -10), (60, -70)], arm2=[(40, -4), (70, -56)])
    return b


# ------------------------------------------------------------------ 91
@pic("91_alexei_writes")
def p91():
    b = wall("#4a4234", "#3e382c", "#2a1a14", 640)
    b += rect(0, 0, W, 640, "#05060e", 0, op(.35))
    b += window(120, 110, 220, 300, ("#0a0e26", "#1e2850"), rain=False, curtain=None, garden=False)
    # wall clock, shelf with books
    b += circ(560, 200, 62, "#8a6a30") + circ(560, 200, 52, "#efe9dc") + line(560, 200, 560, 160, INK, 5) + line(560, 200, 588, 214, INK, 5) + circ(560, 200, 5, INK)
    b += rect(760, 180, 360, 14, "#3a251c") + "".join(rect(772 + i * 36, 110 + (i % 3) * 8, 28, 70 - (i % 3) * 8, c) for i, c in enumerate(["#6a3a40", "#3a4a6a", "#5a6a3a", "#8a6a3a", "#4a3a5a", "#6a4a3a", "#3a5a5a", "#7a3a3a", "#4a4a3a", "#5a3a4a"]))
    b += rect(760, 330, 360, 14, "#3a251c") + "".join(rect(772 + i * 40, 262 + (i % 2) * 10, 32, 68 - (i % 2) * 10, c) for i, c in enumerate(["#3a4a6a", "#8a6a3a", "#6a3a40", "#4a5a4a", "#7a5a3a", "#4a3a5a", "#6a6a4a", "#5a3a3a"]))
    # desk
    b += rect(560, 560, 960, 28, "#4a2e1c", 4) + rect(580, 588, 920, 70, "#3a251c") + rect(1440, 588, 40, 250, "#2a1a14") + rect(620, 588, 40, 250, "#2a1a14")
    # stacks of paper
    for i in range(6):
        b += rect(1120 + (i % 2) * 6, 540 - i * 12, 130, 14, "#efe9dc" if i % 2 else "#e0d8c0", 2)
    for i in range(4):
        b += rect(1300, 540 - i * 12, 110, 14, "#e0d8c0" if i % 2 else "#efe9dc", 2)
    b += rect(820, 534, 200, 28, "#3a4a6a", 3) + rect(826, 530, 190, 10, "#efe9dc", 2) + line(840, 538, 990, 538, "#6a6a5a", 2)  # notebook
    b += chair_side(640, 820, 1.4)
    b += alexei(640, 820, 1.4, 1, sit=True, arm=[(48, 44), (110, 48)], arm2=[(40, 40), (96, 44)], tilt=14)
    b += line(930, 530, 960, 520, "#14101a", 4)
    b += candle(1010, 560, 1.2) + glow(1010, 450, 560, "#ffb860", .3)
    return b


# ------------------------------------------------------------------ Kursaal people helpers
def hall_front(x, y, w=1000, h=140, cloth="#1f6a3e"):
    return gaming_table(x, y, w, h, cloth)


def little_poles(xs, y, s=1.2, flip=1):
    out = ""
    cols = ["#5a4a3a", "#4a4036", "#6a5a46", "#3e382e"]
    for i, x in enumerate(xs):
        out += pole(x, y + (i % 2) * 14, s * (.95 + (i % 3) * .05), flip, coat=cols[i % 4])
    return out


# ------------------------------------------------------------------ 92
@pic("92_babushka_loses_all")
def p92():
    b = hall(True, seed=92, crowd=True)
    b += dark(.18)
    b += hall_front(1060, 770, 1100, 170)
    b += wheel(1490, 700, 60, 1.0)
    b += chips(900, 700, 6, 1.1) + chips(1000, 706, 3, 1.1) + gold_coins(1130, 690, 1.2, 3)
    b += croupier(1080, 600, 1.15, -1, arm=[(30, 40), (110, 60)]) + rake(1000, 700, .9, -1)
    # Babushka in front, grey and furious
    b += shadow(560, 840, 230, 20)
    b += babushka_chair(570, 850, 1.65, 1, carried=False, arm=[(50, 30), (110, 6)], arm2=[(30, 40), (60, 60)])
    b += stick(740, 760, 14, 220)
    b += potapych(300, 850, 1.5, 1, arm=[(16, 60), (30, 98)])
    b += little_poles([930, 1110, 1290], 880, 1.4, -1)
    return b


# ------------------------------------------------------------------ 93
@pic("93_poles_babushka")
def p93():
    b = hall(True, seed=93, crowd=False)
    b += dark(.15)
    b += hall_front(1000, 790, 1500, 180)
    b += chips(700, 720, 4, 1.2) + gold_coins(860, 700, 1.3, 3) + gold_coins(560, 720, 1.1, 2)
    b += croupier(1170, 620, 1.1, -1) + croupier(1380, 622, 1.0, -1, coat="#22222c")
    # Babushka in the middle, a Pole bent over by the table whose hair she holds
    b += shadow(600, 860, 250, 20)
    b += babushka_chair(560, 870, 1.8, 1, carried=False, arm=[(50, 20), (126, -30)], arm2=[(40, 36), (70, 60)])
    b += pole(850, 860, 1.5, -1, arm=[(30, 20), (70, -4)], tilt=-12) if False else ""
    pxs, pys = P(830, 870, 1.45, -1, 0, 0)
    b += g(rot(pole(0, 0, 1.0, 1, arm=[(-30, 60), (-60, 110)], arm2=[(30, 20), (74, -14)], tilt=8), 18, 0, -140), 830, 880, 1.45, -1)
    b += coin_roll(940, 770, 8, .9)
    b += pole(260, 880, 1.45, 1, arm=[(16, 40), (26, -30)], coat="#4a4036") + pole(1090, 880, 1.3, -1, coat="#3e382e", arm=[(30, 40), (60, 8)])
    b += potapych(120, 880, 1.45, 1, arm=[(14, 60), (28, 100)])
    return b


# ------------------------------------------------------------------ 94
@pic("94_general_blanche_prince")
def p94():
    b = vgrad(0, 0, W, 470, "#2a2a50", "#d88860") + rect(0, 470, W, 430, "#8a7a62")
    # the Kursaal facade
    b += rect(80, 130, 1440, 420, "#d8cfb6") + rect(60, 110, 1480, 36, "#b8ae96") + path("M60 110 L800 40 L1540 110 Z", "#a89e86")
    for i in range(9):
        x = 130 + i * 150
        b += rect(x, 220, 80, 200, "#ffd890") + glow(x + 40, 320, 160, "#ffc873", .5) + line(x + 40, 220, x + 40, 420, "#7a6a50", 4) + line(x, 320, x + 80, 320, "#7a6a50", 4)
    b += "".join(column(x, 560, 420, 40) for x in (200, 560, 1040, 1400))
    # steps
    for i in range(5):
        b += rect(100 - i * 30, 560 + i * 62, 1400 + i * 60, 62, "#cfc6ae" if i % 2 else "#e0d8c0") + rect(100 - i * 30, 560 + i * 62, 1400 + i * 60, 8, "#fff", 0, op(.4))
    b += gas_lamp(70, 700, 1.1) + gas_lamp(1540, 700, 1.1)
    b += dark(.15)
    # figures on the lower steps
    b += shadow(1000, 860, 150, 14)
    b += blanche(980, 860, 1.5, 1, arm=[(34, 50), (66, 70)], arm2=[(-6, 58), (14, 98)])
    b += prince(1100, 860, 1.55, 1, arm=[(10, 60), (22, 108)], arm2=[(20, 50), (-24, 70)], coat="#7a7a96")
    b += general(330, 860, 1.5, 1, arm=[(50, -10), (100, -60)], arm2=[(-10, 50), (-30, 90)], tilt=-10)
    b += mme_cominges(1380, 760, 1.35, -1, arm=[(10, 50), (24, 90)])
    return b


# ------------------------------------------------------------------ 95
@pic("95_astley_morning_search")
def p95():
    b = rect(0, 0, W, 660, "#d8cfb6") + "".join(rect(x, 0, 10, 660, "#cfc6ae") for x in range(40, W, 110)) + rect(0, 560, W, 100, "#00000018")
    # open door onto the park (right)
    b += rect(1080, 150, 360, 500, "#aebcc8") + vgrad(1090, 160, 340, 480, "#9ab8d0", "#e8e4d0") + tree(1180, 640, 330, seed=3) + tree(1360, 640, 250, seed=5) + rect(1090, 560, 340, 90, "#c8b48a")
    b += rect(1066, 136, 20, 520, "#4a3024") + rect(1436, 136, 20, 520, "#4a3024") + rect(1066, 130, 390, 26, "#4a3024")
    b += glow(1260, 400, 500, "#fff0d0", .35)
    # chequered floor
    b += rect(0, 660, W, 240, "#e8e0cc")
    for j in range(5):
        for i in range(22):
            if (i + j) % 2:
                y0 = 660 + j * 48
                b += rect(i * 80 - 100 + j * 20, y0, 80, 48, "#6a5a4a", 0, op(.5))
    b += rect(60, 200, 300, 200, "#efe9dc", 4) + frame(450, 180, 200, 160, "#5a6a50") + rect(60, 200, 300, 200, "none", 0, 'stroke="#8a6a30" stroke-width="8"')
    b += sign_text(210, 320, "HOTEL", 48, "#6a5a3a")
    # Astley's baggage
    b += shadow(560, 810, 280, 18)
    b += trunk(380, 810, 260, 160, "#5a3a24") + trunk(420, 650, 190, 120, "#7a5a3a") + trunk(660, 810, 170, 110, "#3a4a5a") + bag(900, 810, 1.5, "#6a4a30") + bag(780, 800, 1.1, "#7a6a50")
    b += parcel(300, 810, 90, 70)
    b += porter(900, 880, 1.45, -1, arm=[(30, 40), (60, 70)], coat="#5a3a2a")
    b += alexei(130, 880, 1.5, 1, arm=[(30, 40), (60, 14)])
    return b


# ------------------------------------------------------------------ 96
@pic("96_polina_park_children")
def p96():
    b = avenue(480, False, 21)
    b += glow(800, 400, 700, "#fff0c0", .22)
    # bench far away, with Alexei
    bx, by = 330, 600
    b += rect(bx - 60, by - 30, 130, 8, "#5a3a24") + rect(bx - 60, by - 62, 130, 6, "#5a3a24") + rect(bx - 54, by - 24, 6, 24, "#2a1a14") + rect(bx + 56, by - 24, 6, 24, "#2a1a14")
    b += alexei(bx, by, .62, 1, sit=True, arm=[(14, 40), (30, 34)], tilt=0)
    # walkers
    b += shadow(820, 810, 260, 16)
    b += polina(760, 800, 1.5, 1, arm=[(20, 50), (36, 90)], arm2=[(0, 56), (16, 96)], tilt=10)
    b += misha(930, 800, 1.55, 1) + nadya(1010, 810, 1.55, 1)
    b += woman(1180, 830, 1.35, -1, dress="#6a5a46", hair="#6a4a30", style="scarf", wide=1.3, arm=[(20, 50), (40, 80)])
    return b


# ------------------------------------------------------------------ 98
@pic("98_general_study_madness")
def p98():
    b = wall("#4a3a30", "#3e3028", "#2a1a14", 640)
    b += rect(0, 0, W, 640, "#000", 0, op(.2))
    b += window(120, 100, 260, 330, ("#aebcc8", "#dce0dc"), rain=False, curtain="#3a4a3a", garden=True)
    # bookcase and portrait
    b += rect(1180, 80, 360, 560, "#2a1a14") + "".join(rect(1196, 100 + k * 100, 328, 8, "#4a3220") + "".join(rect(1202 + i * 30, 40 + 100 * k + 100 - 70 + (i % 3) * 6, 24, 60 - (i % 3) * 6, c) for i, c in enumerate(["#6a3a40", "#3a4a6a", "#5a6a3a", "#8a6a3a", "#4a3a5a", "#6a4a3a", "#3a5a5a", "#7a3a3a", "#4a4a3a", "#5a3a4a"])) for k in range(5))
    b += frame(560, 110, 180, 230, "#4a3a30")
    # sofa with hat and stick
    b += sofa(480, 700, 440, "#3a4a3a") 
    b += hat(430, 600, 1.2) + stick(560, 640, 70, 190)
    # the General waving, Alexei seated confounded
    b += shadow(900, 850, 120, 14)
    b += general(920, 860, 1.6, 1, arm=[(80, -10), (110, -120)], arm2=[(-60, -20), (-90, -130)], tilt=-8)
    b += chair_side(1330, 880, 1.35, "#6a4a2a")
    b += alexei(1290, 880, 1.4, -1, sit=True, arm=[(14, 40), (4, -20)], arm2=[(10, 50), (-30, 90)], seat=None, tilt=-6)
    return b


# ------------------------------------------------------------------ 99
@pic("99_babushka_summons")
def p99():
    b = hotel_room(wall_col="#8a8468", stripe="#7c7656", night=False, lit=False, rugcol="#5a2a3c")
    b += dark(.05)
    b += door(60, 650, 190, 420, "#4a3024")
    # packed baggage
    b += trunk(1150, 780, 260, 170, "#5a3a24") + trunk(1220, 610, 180, 120, "#7a5a3a") + trunk(1430, 780, 150, 110, "#3a4a5a")
    b += shadow(800, 840, 220, 18)
    b += babushka_chair(790, 850, 1.6, 1, carried=False, arm=[(40, 30), (90, 20)])
    # Astley bowing in front of her
    ax, ay = 400, 860
    b += rot(astley(ax, ay, 1.5, 1, arm=[(-4, 60), (-6, 112)]), 24, ax, ay - 190)
    b += potapych(1050, 880, 1.5, -1, arm=[(30, 40), (60, 20)]) + parcel(1090, 880, 80, 60, "#b89a6a", 1.1)
    b += marfa(1330, 890, 1.4, -1, arm=[(30, 40), (50, 28)], arm2=[(30, 40), (50, 28)]) + parcel(1330, 860, 70, 50, "#a08a6a", 1.1)
    b += alexei(220, 860, 1.4, 1, arm=[(14, 66), (22, 112)])
    return b


# ------------------------------------------------------------------ 100
@pic("100_station_babushka")
def p100():
    b = vgrad(0, 0, W, 520, "#9ab0c8", "#e4dcc8")
    b += hill(430, "#8aa07a", 5, 20) + hill(480, "#6f8a5e", 9, 14)
    b += rect(0, 560, W, 340, "#8a8070") + rect(0, 560, W, 30, "#6a6050")
    # canopy
    b += rect(0, 40, W, 34, "#3a2e28") + "".join(rect(x, 74, 20, 480, "#4a3a30") for x in (120, 760, 1400)) + path("M0 74 L1600 74 L1600 130 L0 130 Z", "#2a2420")
    b += circ(800, 190, 58, "#efe9dc") + circ(800, 190, 50, "#f8f4ea") + line(800, 190, 800, 154, INK, 4) + line(800, 190, 826, 202, INK, 4)
    # carriage
    b += rect(260, 280, 1260, 300, "#2e5a48", 8) + rect(260, 270, 1260, 16, "#1c3c30") + rect(260, 560, 1260, 24, "#1a1a20")
    for i in range(4):
        b += rect(620 + i * 220, 330, 150, 130, "#ffe6a8", 6) + rect(620 + i * 220, 330, 150, 130, "none", 6, 'stroke="#1c3c30" stroke-width="8"')
    b += rect(300, 330, 260, 250, "#0c0c10") + glow(430, 450, 320, "#ffd890", .45)  # open door
    b += babushka_chair(430, 700, 0.0001, 1) if False else ""
    b += circ(380, 640, 40, "#1a1a20") + circ(1300, 640, 40, "#1a1a20")
    b += rect(260, 586, 1260, 14, "#4a4038")
    # steam
    for i, (x, y, r) in enumerate([(1500, 330, 90), (1420, 250, 110), (1330, 160, 100), (1560, 440, 70), (1230, 110, 90)]):
        b += circ(x, y, r, "#f4f4f4", op(.7))
    # platform foreground
    b += rect(0, 700, W, 200, "#a89a82") + "".join(line(x, 700, x - 60, 900, "#00000030", 3) for x in range(0, 1700, 140))
    b += shadow(560, 850, 240, 18)
    b += babushka_chair(570, 860, 1.5, 1, carried=True, arm=[(30, 40), (50, 56)])
    b += alexei(260, 860, 1.5, 1, arm=[(30, 40), (70, 30)], arm2=[(40, 20), (80, 4)])
    b += potapych(900, 850, 1.4, -1, arm=[(30, 40), (60, 30)]) + bag(960, 850, 1.3) + trunk(1040, 850, 170, 110, "#5a3a24", 1.1)
    b += marfa(1260, 870, 1.35, -1, arm=[(30, 40), (46, 26)], arm2=[(30, 40), (46, 26)]) + parcel(1280, 840, 70, 50, "#b89a6a")
    b += g(porter(0, 0, 1, 1, coat="#2a3a5a", arm=[(30, -30), (50, -90)]) + circ(70, -280, 8, GOLD), 1470, 700, .75)
    return b


# ------------------------------------------------------------------ 101
@pic("101_desgrieux_letter")
def p101():
    b = hotel_room(wall_col="#5a5444", stripe="#4c4636", night=True, lit=False, rugcol="#4a2a3c", curtain="#4a2a3a")
    b += dark(.55)
    b += table(800, 520, 200, 200, "#2a2430") + lamp(800, 522, 1.1) + glow(800, 420, 640, "#ffc873", .4)
    b += shadow(480, 820, 90, 12) + shadow(1100, 820, 90, 12)
    b += polina(480, 830, 1.55, 1, arm=[(40, 40), (96, 44)], arm2=[(-4, 60), (10, 100)])
    lx, ly = P(480, 830, 1.55, 1, 96, -252 + 44)
    b += letter(lx + 22, ly, -8, 1.2)
    b += alexei(1120, 830, 1.55, -1, arm=[(30, 36), (60, 20)])
    return b


# ------------------------------------------------------------------ 102
@pic("102_polina_asks_money")
def p102():
    b = hotel_room(wall_col="#5a5444", stripe="#4c4636", night=True, lit=False, rugcol="#4a2a3c", curtain="#4a2a3a")
    b += dark(.5)
    b += table(800, 560, 300, 220, "#2a3a30") + lamp(800, 562, 1.3) + glow(800, 440, 700, "#ffc873", .4)
    b += chair_side(480, 860, 1.5)
    b += polina(560, 860, 1.5, 1, sit=True, arm=[(30, 40), (86, 20)], arm2=[(10, 50), (60, 70)], seat="#6a4a2a")
    b += shadow(1180, 860, 100, 12)
    b += alexei(1180, 860, 1.6, -1, arm=[(30, 30), (60, 0)], arm2=[(30, 50), (50, 20)], tilt=8)
    return b


# ------------------------------------------------------------------ 105
@pic("105_kursaal_night")
def p105():
    b = vgrad(0, 0, W, 560, "#080a1c", "#26305a") + moon(1250, 120, 30)
    b += rect(0, 480, W, 420, "#1a2a1c") + vgrad(0, 480, W, 420, "#243824", "#0a140c")
    b += path("M740 480 L860 480 L1500 900 L100 900 Z", "#4a4a50")
    # far Kursaal
    b += rect(560, 330, 480, 150, "#8a8070") + path("M540 330 L800 270 L1060 330 Z", "#6a6258")
    for i in range(7):
        b += rect(580 + i * 66, 370, 36, 74, "#ffd890")
    b += glow(800, 420, 500, "#ffc873", .6) + "".join(column(x, 480, 150, 14, "#c8bfa6") for x in (572, 1028))
    for xl, base, hh in ((560, 520, 150), (420, 560, 230), (260, 640, 360), (60, 790, 540)):
        b += tree(xl, base, hh, seed=xl, leaf=("#16301c", "#1c3a22", "#10261a"), trunk="#0a0a0e") + tree(W - xl, base, hh, seed=xl + 3, leaf=("#16301c", "#1c3a22", "#10261a"), trunk="#0a0a0e")
    b += gas_lamp(520, 600, .8) + gas_lamp(1080, 600, .8) + gas_lamp(230, 760, 1.1) + gas_lamp(1380, 760, 1.1)
    b += dark(.18)
    # late gamblers
    b += gambler(880, 560, .5, -1, coat="#2a2a38") + woman(950, 560, .5, -1, dress="#6a3a5a", wide=1.2) + gambler(700, 570, .5, 1, coat="#3a3036")
    b += shadow(640, 860, 90, 12)
    b += rot(alexei(640, 860, 1.3, 1, arm=[(40, 30), (66, -6)], arm2=[(-30, 40), (-50, 80)]), 6, 640, 700)
    return b


# ------------------------------------------------------------------ 106
@pic("106_gold_rolls")
def p106():
    b = hall(True, seed=106, crowd=False)
    b += dark(.12)
    b += gambler(260, 640, 1.0, 1, coat="#2a2a38") + woman(1420, 640, 1.0, -1, dress="#5a3a6a", wide=1.2) + gambler(1500, 640, .95, -1, coat="#4a3a2a", hair="#cfc9c0") + gambler(140, 640, .95, 1, coat="#3a3036")
    b += croupier(1000, 650, 1.2, -1, arm=[(40, 40), (100, 66)], arm2=[(30, 60), (60, 90)])
    b += hall_front(960, 790, 1200, 170)
    b += wheel(1340, 720, 66)
    for i, a in enumerate((-6, 4, -2)):
        b += coin_roll(520 + i * 80, 720 + (i % 2) * 8, a, 1.4)
    b += gold_coins(790, 726, 1.5, 4) + chips(940, 720, 5, 1.2)
    b += shadow(330, 880, 110, 14)
    b += alexei(340, 890, 1.65, 1, arm=[(50, 30), (100, 36)], arm2=[(10, 60), (14, 108)])
    b += gambler(100, 890, 1.2, 1, coat="#5a3a2a") + woman(1480, 900, 1.4, -1, dress="#3a5a6a", wide=1.2)
    return b


# ------------------------------------------------------------------ 108
@pic("108_trente_et_quarante")
def p108():
    b = hall(True, seed=108, crowd=False)
    b += dark(.1)
    men = ["#16161c", "#1a1a22"]
    far = [(300, "m"), (470, "w"), (640, "m"), (1000, "w"), (1170, "m"), (1340, "w")]
    for i, (x, k) in enumerate(far):
        if k == "m":
            b += man(x, 670, 1.05, 1 if x < 800 else -1, coat=men[i % 2], hair=["#2a1c14", "#cfc9c0", "#6a5a4a"][i % 3], moust=["#2a1c14", "#cfc9c0", None][i % 3], wide=1.0)
        else:
            b += woman(x, 670, 1.05, 1 if x < 800 else -1, dress=["#6a2a5a", "#2a5a6a", "#7a3a3a"][i % 3], hair="#2a1c14", wide=1.2)
    # the table: green trapezoid with rows of cards
    b += path("M300 690 L1300 690 L1480 840 L120 840 Z", "#1f6a3e") + path("M300 690 L1300 690 L1480 840 L120 840 Z", "none", "#c8a050", 6) + rect(120, 840, 1360, 28, "#4a2e1c")
    for r in range(2):
        for i in range(8):
            cx = 620 + i * 48 - r * 6 + (r * 20)
            b += rect(cx, 710 + r * 40, 40, 26, "#f4efe2", 2) + circ(cx + 20, 723 + r * 40, 5, "#b3243a" if (i + r) % 2 else INK)
    b += line(800, 700, 800, 830, "#e8e0c8", 2, op(.5)) + ell(800, 800, 180, 24, "none", 'stroke="#e8e0c8" stroke-width="2" opacity=".5"')
    b += gold_coins(790, 810, 1.7, 5) + chips(700, 810, 6, 1.1) + chips(900, 812, 7, 1.1) + gold_coins(580, 770, 1.1, 3)
    b += croupier(800, 692, 1.05, -1, arm=[(30, 50), (70, 80)])
    b += shadow(260, 900, 100, 12)
    b += alexei(260, 905, 1.7, 1, arm=[(50, 40), (110, 70)], arm2=[(10, 60), (14, 108)])
    b += woman(1450, 905, 1.6, -1, dress="#2a4a7a", hair="#8a5a30", wide=1.3)
    return b


# ------------------------------------------------------------------ 110
@pic("110_dark_avenue_run")
def p110():
    b = vgrad(0, 0, W, 520, "#04050c", "#141a36") + moon(300, 130, 24)
    b += rect(0, 480, W, 420, "#0c140e") + path("M720 480 L880 480 L1500 900 L100 900 Z", "#2a2a30")
    ds = ("#0a1410", "#0e1c16", "#081008")
    for xl, base, hh in ((560, 520, 150), (420, 560, 230), (260, 640, 360), (60, 790, 540)):
        b += tree(xl, base, hh, seed=xl, leaf=ds, trunk="#050508") + tree(W - xl, base, hh, seed=xl + 3, leaf=ds, trunk="#050508")
    b += gas_lamp(790, 520, .5)
    b += glow(790, 380, 260, "#ffc873", .35)
    b += glow(780, 760, 520, "#8a9ac8", .18)
    b += shadow(780, 860, 190, 14, .5)
    fig = alexei(780, 860, 1.7, 1, arm=[(40, 20), (74, 30)], arm2=[(-34, 30), (-60, 70)])
    b += rot(fig, 12, 780, 860)
    bx, by = P(780, 860, 1.7, 1, 74, -262 + 30)
    b += bag(985, 592, 1.1, "#7a5a3a") + gold_coins(990, 600, .5, 2)
    return b


# ------------------------------------------------------------------ 111
@pic("111_polina_on_sofa")
def p111():
    b = hotel_room(wall_col="#6a5a48", stripe="#5c4e3c", night=True, lit=False, rugcol="#5a2a3c", curtain="#4a2a3a")
    b += dark(.4)
    b += table(880, 560, 150, 170, "#3a2a30") + candle(880, 562, 1.3) + glow(880, 460, 700, "#ffb860", .4)
    b += sofa(480, 800, 460, "#6a3040", 1.3)
    b += polina(480, 770, 1.45, 1, sit=True, arm=[(20, 60), (50, 90)], arm2=[(0, 56), (20, 92)])
    b += door(1340, 700, 190, 440, "#4a3024", lit=True)
    # the heap on the floor
    b += shadow(900, 840, 220, 16)
    for i, (dx, a) in enumerate([(-80, 10), (-30, -20), (20, 30), (70, -8), (-50, 50), (40, -40)]):
        b += note(900 + dx, 810 - (i % 3) * 8, a, 1.1)
    b += gold_coins(860, 800, 1.6, 4) + gold_coins(980, 822, 1.4, 3) + coin_roll(930, 780, 20, 1.0)
    b += shadow(1180, 880, 100, 12)
    b += alexei(1150, 890, 1.65, -1, arm=[(50, -40), (90, -110)], arm2=[(30, 50), (60, 80)], tilt=-8)
    return b


# ------------------------------------------------------------------ 113
@pic("113_polina_hysterics")
def p113():
    b = hotel_room(wall_col="#5a4e40", stripe="#4c4234", night=True, lit=False, rugcol="#5a2a3c", curtain="#4a2a3a")
    b += dark(.5)
    # big shadows on the wall
    b += glow(1100, 360, 330, "#000", .4) + glow(780, 380, 260, "#000", .35)
    b += table(300, 560, 200, 190, "#2a2430") + lamp(300, 562, 1.4) + glow(300, 430, 760, "#ffc873", .38)
    b += sofa(900, 860, 700, "#6a3040", 1.3)
    b += polina(800, 790, 1.55, 1, sit=True, arm=[(24, 30), (40, -30)], arm2=[(10, 50), (34, 20)], tilt=22)
    b += alexei(1000, 790, 1.6, -1, sit=True, arm=[(40, 20), (70, 0)], arm2=[(30, 30), (60, 20)])
    return b


# ------------------------------------------------------------------ 114
@pic("114_going_away")
def p114():
    b = rect(0, 0, W, 640, "#7a6a60") + "".join(rect(x, 0, 14, 640, "#6c5c52", 0, op(.5)) for x in range(30, W, 96))
    b += rect(0, 540, W, 100, "#00000025") + vgrad(0, 640, W, 260, "#3a251c", "#180e0e")
    b += rect(430, 70, 740, 500, "#2a1a14", 6) + vgrad(450, 90, 700, 460, "#2a2c58", "#e8905a", "#ffd890") + hill(470, "#3a3a52", 3, 20) + hill(520, "#2a2a40", 8, 14)
    b += line(800, 90, 800, 550, "#2a1a14", 10) + line(450, 270, 1150, 270, "#2a1a14", 8)
    b += glow(800, 520, 900, "#ffb870", .5)
    b += path("M360 40 L460 40 C470 300 440 400 520 640 L330 640 Z", "#6a3040") + path("M1240 40 L1140 40 C1130 300 1160 400 1080 640 L1270 640 Z", "#6a3040")
    b += shadow(800, 850, 180, 14)
    b += polina(840, 860, 1.7, -1, arm=[(30, 20), (60, -20)], arm2=[(40, 30), (64, -10)])
    b += alexei(750, 860, 1.7, 1, arm=[(46, 30), (80, 0)], arm2=[(40, 40), (74, 18)])
    b += g(trunk(0, 0, 170, 110, "#5a3a24"), 1300, 870, 1.0) + bag(1230, 870, 1.2, "#6a4a30")
    return b


# ------------------------------------------------------------------ 115
@pic("115_morning_money_thrown")
def p115():
    b = hotel_room(wall_col="#9a9470", stripe="#8c8666", night=False, lit=False, rugcol="#6a2a3c", curtain="#8a5a3a")
    b += glow(1240, 260, 800, "#fff0b0", .35)
    b += rect(1090, 100, 300, 360, "#ffe6a0", 0, op(.35)) + circ(1300, 170, 36, "#fff4c0")
    b += door(80, 650, 190, 440, "#4a3024", lit=False)
    # flying notes
    r = R(115)
    for i in range(26):
        x = r.uniform(520, 1040)
        y = r.uniform(240, 700)
        b += note(x, y, r.randint(-60, 60), r.uniform(.8, 1.3))
    b += shadow(480, 870, 120, 14)
    b += polina(470, 880, 1.65, 1, arm=[(40, -20), (96, -100)], arm2=[(-10, 60), (10, 100)], tilt=-8)
    b += shadow(1130, 880, 110, 14)
    b += alexei(1130, 890, 1.65, -1, arm=[(30, 20), (50, -20)], arm2=[(20, 40), (40, 0)], tilt=-6)
    for i in range(8):
        b += note(r.uniform(700, 1100), r.uniform(790, 860), r.randint(-30, 30), 1.0)
    return b


# ------------------------------------------------------------------ 116
@pic("116_hotel_rumour")
def p116():
    b = rect(0, 0, W, 640, "#d8cfb6") + "".join(rect(x, 0, 10, 640, "#cfc6ae") for x in range(40, W, 110))
    b += vgrad(0, 640, W, 260, "#e8e0cc", "#b8ae96")
    for j in range(5):
        for i in range(22):
            if (i + j) % 2:
                b += rect(i * 80 - 100 + j * 20, 640 + j * 52, 80, 52, "#6a5a4a", 0, op(.4))
    # window with morning sun
    b += window(1150, 120, 280, 360, ("#aebcc8", "#fff0c8"), rain=False, curtain="#8a3a40") + glow(1290, 300, 600, "#fff0c0", .3)
    b += porter(940, 600, 1.15, -1, arm=[(20, 30), (50, 20)], coat="#5a3a2a")
    # door to the stairs on the left, reception counter
    b += door(90, 640, 240, 470, "#5a3a28") + rect(90, 600, 240, 40, "#8a1c2a", 0, op(.8)) + glow(210, 400, 260, "#ffd890", .2)
    b += rect(760, 610, 380, 40, "#4a2e1c", 6) + rect(760, 590, 380, 22, "#6a4a2a", 4) + rect(780, 650, 340, 200, "#3a251c") + rect(800, 670, 300, 160, "#00000030", 6)
    b += g(rect(-4, -60, 8, 60, "#8a6a30") + circ(0, -66, 10, "#f0d870"), 1060, 590, 1)
    b += frame(620, 140, 200, 150, "#5a6a50")
    # the whisperers
    b += shadow(560, 840, 220, 14)
    b += waiter(400, 850, 1.5, 1, coat="#1a1a22", arm=[(14, 40), (34, 0)])
    b += woman(560, 860, 1.45, -1, dress="#3a3a46", hair="#6a4a30", style="scarf", wide=1.2, arm=[(8, 24), (30, -30)], collar="#f1ece0")
    b += woman(700, 880, 1.4, -1, dress="#4a4a5a", hair="#2a1c14", wide=1.2, arm=[(8, 24), (28, -26)], collar="#f1ece0")
    b += shadow(1240, 880, 100, 12)
    b += alexei(1260, 890, 1.6, -1, tilt=16, arm=[(14, 66), (22, 112)])
    return b


if __name__ == "__main__":
    import sys
    render_all(sys.argv[1:] or None)

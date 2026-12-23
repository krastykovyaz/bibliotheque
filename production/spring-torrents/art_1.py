"""Spring Torrents, block 1: chapters 0 (opening) to VIII. Pictures b1_*."""
import json, math, os
import artlib
from artlib import *
from make_art_base import *


# ---------------------------------------------------------------- helpers
def hp(x, y, s, dx, dy, flip=1, tall=1.0):
    """World position of a hand given the arm offset (dx, dy) from the shoulder of a figure placed at x,y with effective scale s."""
    return (x + flip * dx * s, y + (-262 * tall + dy) * s)


def b1_lying(fig, x, y, s=1.0, head_left=True):
    """A figure (string drawn at 0,0 standing) laid on its back; feet at x,y."""
    return f'<g transform="translate({x} {y}) rotate({-90 if head_left else 90}) scale({s})">{fig}</g>'


def b1_doctor(x, y, s=1.0, flip=1, **k):
    return man(x, y, s, flip, **{**dict(coat="#33303a", trousers="#2a2830", hair="#cfcfca", style="short", moust="#cfcfca", wide=1.05, tall=.98), **k})


def b1_bottle(x, y, s=1.0, col="#6aa27a"):
    return g(rect(-9, -44, 18, 44, col, 4) + rect(-4, -62, 8, 20, col) + rect(-5, -66, 10, 6, "#8a5a2a") + rect(-9, -26, 18, 12, "#f0e8d0"), x, y, s)


def b1_cat(x, y, s=1.0, flip=1):
    b = ell(0, -26, 34, 22, "#c8a070") + circ(34, -44, 17, "#c8a070") + path("M22 -56 L26 -76 L36 -60 Z M38 -60 L48 -76 L50 -54 Z", "#c8a070") + circ(40, -46, 2.5, INK) + circ(30, -46, 2.5, INK)
    b += path("M-34 -26 C-70 -30 -70 -70 -50 -80", "none", "#c8a070", 9) + rect(-18, -14, 10, 14, "#b88a5a") + rect(14, -14, 10, 14, "#b88a5a")
    return g(b, x, y, s, flip)


def b1_cross(x, y, s=1.0):
    b = line(0, -60, 0, 0, "#6a5a3a", 2) + rect(-7, 0, 14, 62, "#a82636", 2) + rect(-24, 14, 48, 14, "#a82636", 2) + rect(-7, 0, 14, 62, "none", 0, 'stroke="#d9a850" stroke-width="3"')
    b += rect(-24, 14, 48, 14, "none", 0, 'stroke="#d9a850" stroke-width="3"') + circ(0, 21, 4, "#f0c0c8")
    return glow(x, y + 30 * s, 90 * s, "#ffcf90", .5) + g(b, x, y, s)


def b1_book(x, y, s=1.0, rot=0):
    return f'<g transform="translate({x} {y}) rotate({rot}) scale({s})">' + path("M-50 -4 L0 6 L50 -4 L50 -50 L0 -40 L-50 -50 Z", "#f4eedc") + rect(-54, -2, 108, 8, "#5a2a2a", 2) + line(0, -40, 0, 6, "#a89a78", 3) + "".join(line(-40, -40 + i * 7, -8, -32 + i * 7, "#9a8a6a", 2) + line(8, -32 + i * 7, 40, -40 + i * 7, "#9a8a6a", 2) for i in range(4)) + "</g>"


def b1_clock(x, y, r=80, h=10, m=0):
    b = circ(x, y, r + 14, "#4a2e1c") + circ(x, y, r, "#f4efe2") + "".join(line(x + (r - 8) * math.cos(a), y + (r - 8) * math.sin(a), x + (r - 18) * math.cos(a), y + (r - 18) * math.sin(a), INK, 4) for a in [i * math.pi / 6 for i in range(12)])
    ah, am = (h % 12 + m / 60) * math.pi / 6 - math.pi / 2, m * math.pi / 30 - math.pi / 2
    return b + line(x, y, x + r * .5 * math.cos(ah), y + r * .5 * math.sin(ah), INK, 7) + line(x, y, x + r * .75 * math.cos(am), y + r * .75 * math.sin(am), INK, 5) + circ(x, y, 6, INK)


def b1_fireplace(x, y, s=1.0):
    b = rect(-170, -300, 340, 300, "#4a3a34", 6) + rect(-196, -330, 392, 36, "#6a5448", 6) + rect(-110, -210, 220, 210, "#120a08") + glow(0, -90, 240, "#ff9a3a", .6)
    b += path("M-70 0 C-60 -70 -20 -100 0 -150 C20 -100 60 -70 70 0 Z", "#f08a2a") + path("M-34 0 C-30 -50 -8 -70 0 -100 C10 -70 34 -50 34 0 Z", "#ffd25a") + rect(-80, -10, 160, 14, "#2a1c18", 5)
    return g(b, x, y, s)


def b1_cobbles(y0=640, col=("#a09480", "#6c6050"), seed=3):
    r = R(seed)
    b = vgrad(0, y0, W, H - y0, *col)
    for _ in range(150):
        x, y = r.uniform(0, W), r.uniform(y0 + 6, H)
        k = (y - y0) / (H - y0)
        b += ell(x, y, 16 + 28 * k, 6 + 10 * k, r.choice(["#8a7e6a", "#b0a48e", "#7a6e5c"]), op(".55"))
    return b


def b1_houses(night=False, seed=5, x0=-40, x1=1640):
    r = R(seed)
    cols = ["#e8d4a8", "#d9b8a0", "#b8cdb0", "#cfc0d8", "#e6c88a", "#c8d4dc"]
    b = ""
    x = x0
    while x < x1:
        w, h = r.randint(220, 330), r.randint(380, 520)
        c = r.choice(cols)
        b += rect(x, 640 - h, w, h, c) + path(f"M{x-14} {640-h} L{x+w/2} {640-h-110} L{x+w+14} {640-h} Z", r.choice(["#7a4a3a", "#5a4a44", "#8a5a42"]))
        b += rect(x, 640 - h + 4, w, 8, "#00000022")
        for ry in range(640 - h + 50, 560, 120):
            for wx in range(int(x) + 36, int(x + w) - 50, 90):
                b += rect(wx - 8, ry - 6, 52, 72, "#4a6a50") + rect(wx, ry, 36, 60, "#ffc873" if (night and r.random() < .7) else "#4a5a6a") + line(wx + 18, ry, wx + 18, ry + 60, "#e8dcc0", 3)
        x += w + 6
    if night:
        b = rect(0, 0, W, 640, "#0a1030", e=op(".0")) + b + rect(0, 0, W, 640, "#101840", e=op(".42"))
    return b


def b1_street(night=False, seed=5):
    b = (starsky(12, 40, 640) if night else vgrad(0, 0, W, 640, "#9cc4e4", "#f0ecd8")) + b1_houses(night, seed) + b1_cobbles(640, ("#6a6458", "#2e2a28") if night else ("#a09480", "#6c6050"))
    return b


def b1_shopfront(x, y, s=1.0):
    b = rect(-290, -460, 580, 460, "#e6cfa0") + path("M-310 -456 L0 -580 L310 -456 Z", "#7a4a3a") + rect(-250, -300, 280, 190, "#3a2a22") + rect(-238, -288, 256, 166, "#d8e6e4")
    b += "".join(ell(-210 + i * 52, -142, 20, 12, c) + rect(-228 + i * 52, -202, 36, 60, "#6aa27a" if i % 2 else "#d9a850") for i, c in enumerate(["#c8704a", "#e0b070", "#c8704a", "#e0b070", "#c8704a"]))
    b += line(-110, -288, -110, -122, "#3a2a22", 8) + rect(70, -330, 130, 330, "#5a3a2a") + rect(84, -316, 102, 150, "#c8dcdc") + circ(180, -150, 7, GOLD) + rect(-290, -4, 580, 12, "#8a7a64")
    b += rect(-250, -420, 360, 70, "#2e4a3a", 6) + f'<text x="-70" y="-370" font-family="Georgia, serif" font-size="38" fill="#f0d890" text-anchor="middle">Giovanni Roselli</text>' + f'<text x="-70" y="-342" font-family="Georgia, serif" font-size="20" fill="#d8c890" text-anchor="middle">Pasticceria Italiana</text>'
    b += line(210, -420, 280, -420, "#3a2a22", 6) + rect(236, -420, 56, 70, "#e8c070", 4) + circ(264, -386, 14, "#c8704a")
    return g(b, x, y, s)


def b1_shop():
    """The confectioner's front room: painted cupboard with bottles, counter, glass door."""
    b = wall("#b8a47c", "#a8946c", "#6a4a34", 640)
    b += rect(70, 120, 460, 520, "#3e6a56", 8) + rect(88, 138, 424, 484, "#2a4a3a")
    for ry in (190, 310, 430, 550):
        b += rect(88, ry, 424, 10, "#d9c898")
        b += "".join(rect(106 + i * 52, ry - 70, 28, 70, ["#6aa27a", "#a86a3a", "#d9a850", "#7a5aa0"][(i + ry) % 4], 5) + rect(106 + i * 52, ry - 40, 28, 18, "#f0e8d0") + rect(112 + i * 52, ry - 86, 16, 18, "#6a5030") for i in range(8))
    b += rect(700, 160, 300, 480, "#4a3022") + rect(716, 176, 268, 260, "#c8dcdc") + line(850, 176, 850, 436, "#4a3022", 8) + glow(850, 300, 300, "#fff0c0", .22) + rect(716, 440, 268, 200, "#5a3a2a")
    b += rect(60, 560, 760, 20, "#5a3a24") + rect(70, 580, 740, 100, "#7a5236") + "".join(rect(100 + i * 100, 590, 70, 80, "#8a6040", 4) for i in range(7))
    b += ell(260, 546, 70, 14, "#f4efe2") + ell(260, 526, 46, 26, "#e8c070") + ell(520, 546, 70, 14, "#f4efe2") + ell(520, 528, 40, 22, "#c8704a")
    return b


def b1_back(window_=True):
    """The back room of the confectioner's: warm walls, window, picture."""
    b = wall("#b0986c", "#a08858", "#5a3a28", 640)
    if window_:
        b += window(1180, 120, 280, 340, ("#aebcc8", "#dce0dc"), rain=False, seed=7, curtain="#8a3a3a", garden=True)
    b += frame(180, 160, 220, 160, "#5a6a60") + frame(500, 190, 150, 120, "#6a5a50") + rug(800, 840, 760, "#7a3a3c") + glow(800, 380, 700, "#ffe0a0", .16)
    return b


def b1_salon(night=True, clock=True):
    b = wallroom("#a69870", "#968860", lit=night, night=night, seed=3, rugcol="#6a2a3c", curtain="#7a3a3a", wx=1200)
    b += g(piano(0, 0, 1.0), 150, 660, 1.0)
    if clock:
        b += b1_clock(790, 190, 62, 10, 0)
    return b


def b1_notes(x, y):
    return "".join(circ(x + i * 70, y - (i % 2) * 40, 12, "#4a3a2a", op(".7")) + line(x + i * 70 + 11, y - (i % 2) * 40, x + i * 70 + 11, y - 56 - (i % 2) * 40, "#4a3a2a", 3, op(".7")) for i in range(5))


def b1_chair_seat(x, y, s=1.0, col="#5a2e34", flip=1):
    return chair(x, y, s, col, flip)


# ---------------------------------------------------------------- scenes
def b1_night_study():
    b = study(night=True, seed=4) + b1_fireplace(430, 640, 1.0)
    b += glow(430, 540, 560, "#ff9a3a", .22)
    b += g(table(0, 0, 150, 90, "#5a3a24"), 1000, 680, 1.0) + candle(990, 676, 1.1) + candle(1040, 676, .9)
    b += servant(1370, 800, 1.45, -1) + rect(1250, 160, 220, 640, "#3a2a1c", 0, op(".0"))
    b += sanin_old(740, 880, 1.75, -1, sit=True, seat="#5a2e34", arm=[(34, 54), (16, -34)], arm2=[(22, 58), (8, -30)])
    return b


def b1_desk_drawer():
    b = study(night=True, seed=4) + glow(900, 600, 520, "#ffc873", .25)
    b += rect(700, 640, 440, 16, "#5a3e28") + rect(1090, 656, 26, 40, "#3a2616") + paper_sheet(860, 636, 120, 14, 3) + paper_sheet(990, 632, 90, 10, -5, "#e6dcc0") + candle(1060, 636, 1.0) + books(740, 636, 3)
    b += rect(700, 656, 160, 50, "#4a2e1c") + rect(760, 676, 50, 8, GOLD)
    b += sanin_old(560, 890, 1.65, 1, sit=True, seat="#4a2e1c", arm=[(60, 66), (120, 120)], arm2=[(40, 70), (92, 118)], tilt=6)
    return b


def b1_the_cross():
    b = rect(0, 0, W, H, "#1a1214") + vgrad(0, 0, W, H, "#241a1c", "#0e0a0c") + glow(1000, 500, 800, "#ffc873", .35)
    x, y, s = 560, 1160, 2.8
    b += sanin_old(x, y, s, 1, arm=[(70, 60), (100, 10)], arm2=[(40, 80), (96, 40)], tilt=-3)
    hx, hy = hp(x, y, s, 100, 10)
    b += b1_cross(hx, hy + 14, 1.8)
    b += g(rect(0, -40, 520, 30, "#3a2616"), 1000, 960, 1.0)
    b += candle(1180, 920, 1.8)
    return b


def b1_frankfurt_street():
    b = b1_street(False, 5) + glow(1000, 400, 900, "#ffd890", .14)
    b += b1_shopfront(1180, 700, 1.0)
    b += rect(0, 0, 0, 0, "#000")
    b += sanin(480, 890, 1.75, 1, arm=[(6, 70), (-4, 118)], arm2=[(30, 56), (50, 100)])
    b += dress_coat_hat(0, 0, 0.0001)
    b += lady(120, 760, 1.2, 1, dress="#9a6a8a") + servant(260, 740, 1.15, -1, coat="#5a5a40")
    return b


def b1_girl_runs_in():
    b = b1_shop()
    b += sanin(430, 900, 1.8, 1, arm=[(12, 66), (20, 116)], arm2=[(26, 54), (50, 90)])
    b += gemma(1040, 900, 1.85, -1, dress="#e6dcc4", arm=[(-40, 20), (-96, 60)], arm2=[(-30, 30), (-90, 80)])
    return b


def b1_emil_on_sofa():
    b = b1_back() + sofa(900, 760, 520, "#6a4a38")
    b += b1_lying(emilio(0, 0, 1.0), 1120, 650, 1.55, True)
    b += gemma(560, 900, 1.9, 1, arm=[(50, 30), (96, 96)], arm2=[(30, 50), (84, 120)], tilt=-6)
    b += sanin(250, 900, 1.8, 1, arm=[(30, 50), (50, 104)])
    return b


def b1_pantaleone_bottle():
    b = b1_back() + sofa(380, 760, 460, "#6a4a38") + b1_lying(emilio(0, 0, 1.0), 560, 650, 1.55, True)
    b += gemma(740, 900, 1.9, 1, arm=[(50, 20), (110, 50)], arm2=[(36, 24), (96, 70)])
    b += sanin(1010, 900, 1.8, -1, arm=[(20, 70), (30, 120)], tilt=2)
    s2 = 1.9 * .84
    b += pantaleone(1400, 900, 1.9, -1, arm=[(34, 50), (66, 100)], arm2=[(20, 60), (40, 100)])
    hx, hy = hp(1400, 900, s2, 66, 100, -1, .95)
    b += b1_bottle(hx, hy + 24, 1.6)
    b += luisa(1560, 900, 1.5, -1)
    return b


def b1_brushes():
    b = b1_back() + g(luisa(0, 0, 1.0), 0, 0, 0.0001) + gemma(840, 735, 1.6, -1, arm=[(-20, 60), (-40, 110)])
    b += sofa(850, 780, 600, "#6a4a38") + b1_lying(emilio(0, 0, 1.0, arm=[(10, 60), (20, 110)], arm2=[(-4, 66), (0, 112)]), 1140, 660, 1.5, True)
    b += sanin(520, 900, 1.8, 1, tilt=4, arm=[(70, 40), (150, 66)], arm2=[(60, 50), (130, 90)])
    hx, hy = hp(520, 900, 1.8, 150, 66)
    b += rect(hx - 6, hy - 12, 56, 20, "#8a5a32", 6) + rect(hx + 40, hy - 8, 24, 12, "#d8c8a0", 3)
    b += pantaleone(1320, 900, 1.8, -1, arm=[(-30, 60), (-60, 20)], arm2=[(-16, 66), (-34, 100)])
    b += poodle(1010, 900, 1.1, 1)
    return b


def b1_pantaleone_poodle():
    b = b1_back() + sofa(1100, 780, 600, "#6a4a38") + b1_lying(emilio(0, 0, 1.0), 1330, 660, 1.5, True)
    b += pantaleone(560, 930, 2.3, 1, tilt=-6, arm=[(46, 30), (64, -10)], arm2=[(30, 70), (70, 130)])
    b += poodle(1000, 900, 1.25, -1)
    b += sanin(1330, 900, 1.6, -1, tilt=3, arm=[(-30, 50), (-80, 70)])
    b += gemma(860, 905, 1.0, 1, dress="#e6dcc4") if False else ""
    return b


def b1_gemma_beauty():
    b = b1_back()
    b += sofa(400, 760, 460, "#6a4a38") + b1_lying(emilio(0, 0, 1.0), 560, 650, 1.1, True) + sanin(250, 800, 1.3, 1, arm=[(50, 40), (110, 70)], tilt=4)
    b += glow(1120, 380, 520, "#ffe8b0", .22)
    b += gemma(1160, 1260, 3.3, -1, tilt=-2, arm=[(-20, 70), (-50, 120)])
    return b


def b1_emil_wakes():
    b = b1_back() + sofa(900, 760, 520, "#6a4a38")
    b += emilio(870, 790, 1.7, 1, sit=True, tilt=-6, arm=[(30, 60), (60, 90)])
    b += gemma(560, 910, 1.95, 1, tilt=-4, arm=[(40, 30), (92, 20)], arm2=[(30, 50), (84, 80)])
    b += sanin(1300, 900, 1.8, -1, arm=[(-10, 70), (-4, 118)])
    b += pantaleone(1480, 900, 1.5, -1) + poodle(1130, 900, 1.0, -1)
    return b


def b1_lenore_doctor():
    b = b1_back() + sofa(330, 760, 420, "#6a4a38") + emilio(330, 790, 1.55, 1, sit=True, tilt=-4)
    b += gemma(780, 910, 1.95, 1, tilt=3, arm=[(40, 30), (90, 10)], arm2=[(20, 60), (60, 40)])
    b += lenore(940, 910, 1.95, -1, arm=[(-30, 40), (-80, 22)], arm2=[(-10, 60), (-60, 50)])
    b += b1_doctor(1330, 900, 1.8, -1, arm=[(-30, 60), (-60, 100)])
    b += sanin(1530, 880, 1.5, -1, arm=[(-10, 70), (-4, 118)])
    return b


def b1_shop_door():
    b = b1_shop()
    b += sanin(1010, 900, 1.8, -1, arm=[(-40, 40), (-80, 56)], arm2=[(0, 70), (6, 116)])
    b += gemma(640, 900, 1.9, 1, tilt=-3, arm=[(50, 30), (110, 56)], arm2=[(20, 60), (60, 90)])
    b += glow(850, 330, 340, "#fff4d0", .2)
    return b


def b1_hot_chocolate(v=0):
    b = b1_back(False) + rect(1020, 130, 360, 420, "#2a1c14", 0, op(".0"))
    b += window(1180, 120, 280, 340, ("#1c2448", "#4a5078"), rain=False, seed=7, curtain="#8a3a3a", garden=False) + glow(800, 420, 800, "#ffc873", .3)
    b += sofa(340, 780, 480, "#7a3a40")
    b += emilio(300, 800, 1.55, 1, sit=True, coat="#8a7a5a", arm=[(30, 60), (60, 90)])
    b += rect(250, 590, 60, 20, "#4a6aa0", 8, op(".0"))
    b += lenore(520, 800, 1.7, 1, sit=True, arm=[(30, 50), (80, 70)])
    # round table with chocolate pot, cups, candles
    b += g(table(0, 0, 250, 140, "#f2ecdc"), 860, 700, 1.0)
    b += g(path("M-26 0 L26 0 L20 -70 L-20 -70 Z", "#f4f0e6") + rect(-22, -86, 44, 16, "#f4f0e6", 6) + path("M26 -56 q30 -4 20 -30", "none", "#f4f0e6", 6) + circ(0, -92, 8, "#d9a850"), 860, 690, 1.0)
    b += cup(790, 696, 1) + cup(930, 696, 1) + plate(900, 704, "#d8b070", .7) + "".join(g(rect(-3, -50, 6, 50, "#c8a050") + rect(-12, -2, 24, 6, "#cfd6e4"), x, 700, 1) for x in ())
    b += g(rect(-5, -40, 10, 40, "#f4efe2") + rect(-14, 0, 28, 8, "#cfd6e4") + rect(-4, 8, 8, 20, "#cfd6e4") + path("M0 -66 C8 -52 4 -46 0 -44 C-5 -46 -8 -54 0 -66 Z", "#ffd04a"), 740, 700, 1.0) + glow(740, 650, 120, "#ffd27a", .5)
    b += g(rect(-5, -40, 10, 40, "#f4efe2") + rect(-14, 0, 28, 8, "#cfd6e4") + rect(-4, 8, 8, 20, "#cfd6e4") + path("M0 -66 C8 -52 4 -46 0 -44 C-5 -46 -8 -54 0 -66 Z", "#ffd04a"), 990, 700, 1.0) + glow(990, 650, 120, "#ffd27a", .5)
    if v == 0:
        b += gemma(840, 790, 1.7, -1, arm=[(-30, 50), (-70, 60)])
        b += g(rect(-60, -220, 14, 140, "#5a2e34", 8) + rect(-60, -108, 120, 20, "#6a3a2a", 8), 1260, 880, 1.3)
        b += sanin(1240, 890, 1.6, -1, sit=True, seat="#6a3a2a", arm=[(-30, 60), (-70, 70)])
        b += pantaleone(1500, 900, 1.5, -1, arm=[(-30, 50), (-50, 20)])
    else:
        b += gemma(1050, 910, 1.8, -1, arm=[(-46, 30), (-100, 20)], arm2=[(-10, 60), (-6, 100)])
        b += sanin(1300, 890, 1.6, -1, sit=True, seat="#6a3a2a", arm=[(-30, 60), (-70, 70)], tilt=-3)
        b += pantaleone(120, 900, 1.5, 1, tilt=3, arm=[(30, 50), (50, 20)])
        b += plate(980, 704, "#c8904a", .8)
    b += poodle(640, 905, 1.05, 1) + b1_cat(1120, 905, 1.0, -1)
    return b


def b1_chocolate():
    return b1_hot_chocolate(0)


def b1_biscuits():
    return b1_hot_chocolate(1)


def b1_gemma_reads():
    b = b1_salon(True, False) + g(table(0, 0, 360, 150, "#6a4a38"), 800, 690, 1.0) + lamp(810, 690, 1.0, "#d8884a")
    b += gemma(560, 910, 1.8, 1, sit=True, seat="#5a2e34", arm=[(50, 40), (90, 30)], arm2=[(30, 50), (80, 66)])
    b += b1_book(710, 700, 1.0)
    b += lenore(1080, 910, 1.8, -1, sit=True, seat="#5a2e34", arm=[(-30, 60), (-60, 80)])
    b += sanin(1420, 910, 1.7, -1, sit=True, seat="#4a3a2a", tilt=-4, arm=[(-20, 70), (-50, 80)])
    b += poodle(930, 905, 1.0, -1)
    return b


def b1_pantaleone_sings():
    b = b1_salon(True, False) + b1_notes(1060, 360)
    b += pantaleone(800, 960, 2.4, 1, tilt=-6, arm=[(36, 40), (24, -16)], arm2=[(-60, 20), (-110, -60)])
    b += lenore(250, 900, 1.6, 1, sit=True, seat="#5a2e34", arm=[(30, 60), (50, 30)])
    b += gemma(450, 890, 1.0, 1, dress="#e6dcc4") if False else ""
    b += sanin(1400, 910, 1.6, -1, sit=True, seat="#4a3a2a", arm=[(-20, 70), (-40, 80)])
    b += poodle(1170, 905, 1.0, -1)
    return b


def b1_ten_oclock():
    b = b1_salon(True, True) + g(table(0, 0, 220, 130, "#6a4a38"), 1090, 690, 1.0) + lamp(1090, 690, .9, "#d8884a")
    b += gemma(320, 910, 1.8, 1, sit=True, seat="#5a2e34", tilt=-6, arm=[(40, 60), (70, 90)], arm2=[(30, 50), (50, 30)])
    b += b1_book(430, 760, .8, -8)
    b += sanin(780, 900, 1.9, -1, tilt=-4, arm=[(-40, -10), (-70, -76)], arm2=[(-36, 10), (-60, -40)])
    b += lenore(1380, 910, 1.8, -1, sit=True, seat="#5a2e34", arm=[(-30, 50), (-70, 60)])
    return b


def b1_night_corner():
    b = b1_street(True, 9) + glow(900, 560, 520, "#ffc873", .3)
    b += g(rect(-5, -300, 10, 300, "#2a2a30") + rect(-22, -352, 44, 52, "#fff0b0") + path("M-30 -352 L0 -386 L30 -352 Z", "#2a2a30"), 900, 760, 1.2)
    b += sanin(1220, 900, 1.8, -1, arm=[(-10, 70), (-4, 118)], arm2=[(-30, 40), (-60, -10)])
    b += pantaleone(700, 900, 1.8, 1, arm=[(50, 20), (86, -50)], arm2=[(30, 50), (50, 100)], tilt=4)
    b += emilio(460, 900, 1.8, 1) + poodle(920, 905, 1.1, 1)
    return b


def b1_swan_bed():
    b = wallroom("#8a7a60", "#7a6a50", lit=True, night=True, seed=21, rugcol="#4a3028", curtain="#4a3a3a", wx=1180) + glow(1100, 600, 380, "#ffc873", .3)
    b += bed(760, 880, 1.65, "#6a2c34", "#e6dfcf")
    b += b1_lying(sanin(0, 0, 1.0, 1, arm=[(10, 70), (4, 118)], arm2=[(-6, 66), (0, 112)]), 1070, 656, 1.2, True)
    b += g(path("M-60 -140 C-20 -170 140 -170 170 -140 L170 -86 L-60 -86 Z", "#6a2c34"), 760, 880, 1.65)
    b += g(table(0, 0, 150, 90, "#5a3a24"), 1290, 720, 1.0) + candle(1290, 716, 1.3)
    b += g(rect(-26, -90, 52, 90, "#3a2a1e") + rect(-34, -98, 68, 12, "#4a3424"), 190, 890, 1.0)
    return b


def b1_kluber_visit():
    b = wallroom("#9a8a68", "#8a7a58", lit=False, night=False, seed=23, rugcol="#5a3a34", curtain="#6a4a4a", wx=1160)
    b += b1_clock(450, 190, 0, 0, 0) if False else ""
    b += kluber(560, 900, 1.85, 1, tilt=8, arm=[(50, 40), (112, 70)], arm2=[(10, 56), (30, 30)])
    hx, hy = hp(560, 900, 1.85 * 1.04, 30, 30, 1, 1.1)
    b += g(rect(-28, -4, 56, 6, "#101018") + rect(-20, -50, 40, 48, "#101018", 4), hx, hy, 1.0)
    b += sanin(980, 900, 1.8, -1, coat="#d8d0c0", arm=[(-40, 60), (-100, 70)], arm2=[(0, 70), (6, 116)])
    b += emilio(1400, 900, 1.7, 1, tilt=-4, arm=[(20, 60), (6, -30)])
    return b


# ---------------------------------------------------------------- the list
SCENES = [
    ("0", 3, "b1_01_night_study", b1_night_study),
    ("0", 6, "b1_02_desk_drawer", b1_desk_drawer),
    ("0", 7, "b1_03_the_cross", b1_the_cross),
    ("I", 1, "b1_04_frankfurt_street", b1_frankfurt_street),
    ("II", 1, "b1_05_girl_runs_in", b1_girl_runs_in),
    ("II", 2, "b1_06_emil_on_sofa", b1_emil_on_sofa),
    ("II", 5, "b1_07_pantaleone_bottle", b1_pantaleone_bottle),
    ("II", 20, "b1_08_brushes", b1_brushes),
    ("III", 1, "b1_09_gemma_beauty", b1_gemma_beauty),
    ("III", 2, "b1_10_pantaleone_poodle", b1_pantaleone_poodle),
    ("III", 6, "b1_11_emil_wakes", b1_emil_wakes),
    ("III", 11, "b1_12_lenore_doctor", b1_lenore_doctor),
    ("III", 18, "b1_13_shop_door", b1_shop_door),
    ("IV", 1, "b1_14_chocolate", b1_chocolate),
    ("V", 1, "b1_15_biscuits", b1_biscuits),
    ("VI", 1, "b1_16_gemma_reads", b1_gemma_reads),
    ("VI", 3, "b1_17_pantaleone_sings", b1_pantaleone_sings),
    ("VII", 1, "b1_16_gemma_reads", b1_gemma_reads),
    ("VII", 2, "b1_18_ten_oclock", b1_ten_oclock),
    ("VII", 22, "b1_19_night_corner", b1_night_corner),
    ("VII", 24, "b1_20_swan_bed", b1_swan_bed),
    ("VIII", 1, "b1_21_kluber_visit", b1_kluber_visit),
]

ALT = {
    "b1_01_night_study": "An elderly man in a black coat sits slumped in an armchair by the fireplace in his candlelit study at night, his face in his hands.",
    "b1_02_desk_drawer": "The same grey-haired man sits at his writing desk by candlelight, pulling out a drawer and searching among old papers.",
    "b1_03_the_cross": "Close view of the old man holding up a small red garnet cross on a thin chain in the candlelight, deeply moved.",
    "b1_04_frankfurt_street": "Young Sanin in a dark blue coat walks down a narrow Frankfurt street towards a confectioner's shop with the sign Giovanni Roselli.",
    "b1_05_girl_runs_in": "Inside the confectioner's shop a dark-haired girl with loose curls runs in, arms stretched out, towards the startled young Sanin.",
    "b1_06_emil_on_sofa": "A pale boy lies motionless on an old sofa while the girl bends over him in despair and Sanin looks on.",
    "b1_07_pantaleone_bottle": "A little old man in a red-brown coat hobbles in clutching a bottle of water while the girl pleads with Sanin.",
    "b1_08_brushes": "Sanin rubs the fainted boy on the sofa with a brush, the old man helps, the girl watches and the white poodle waits.",
    "b1_09_gemma_beauty": "In the foreground the beautiful dark-haired girl Gemma; behind her Sanin rubs the unconscious boy on the sofa.",
    "b1_10_pantaleone_poodle": "The breathless old Pantaleone mops his brow with a brush while the white poodle Tartaglia barks at him beside the sofa.",
    "b1_11_emil_wakes": "The boy sits up on the sofa with a faint smile as Gemma greets him joyfully, and Sanin and old Pantaleone look on.",
    "b1_12_lenore_doctor": "Gemma embraces her stout mother Frau Lenore, who has just entered with the grey-haired doctor, while the boy smiles on the sofa.",
    "b1_13_shop_door": "In the shop by the street door Gemma holds Sanin's hand and begs him to come back that evening for chocolate.",
    "b1_14_chocolate": "In the candlelit back room a table holds a large chocolate pot and cups; Sanin sits in an armchair among the whole smiling family and the poodle and cat.",
    "b1_15_biscuits": "Gemma offers Sanin another biscuit at the chocolate table while the boy eats sweets and old Pantaleone bows.",
    "b1_16_gemma_reads": "By the lamp Gemma reads aloud from a comedy book while her mother listens and Sanin sits a little behind, watching her.",
    "b1_17_pantaleone_sings": "Old Pantaleone stands in a grand pose, hand on chest, singing an opera aria while the family and Sanin listen.",
    "b1_18_ten_oclock": "The clock shows ten; Sanin jumps up in dismay as Gemma laughs and her mother looks on.",
    "b1_19_night_corner": "At a lamplit street corner at night Sanin takes leave of Emil, old Pantaleone and the poodle.",
    "b1_20_swan_bed": "Sanin lies awake in bed in his room at the White Swan hotel, a candle burning, thinking of the beautiful bride-to-be.",
    "b1_21_kluber_visit": "Herr Klüber in a flawless black tailcoat bows stiffly to Sanin in his hotel room, hat in hand, while Emil stands shyly by the window.",
}
FX = {"b1_01_night_study": "flicker", "b1_02_desk_drawer": "flicker", "b1_03_the_cross": "flicker", "b1_14_chocolate": "flicker",
      "b1_15_biscuits": "flicker", "b1_16_gemma_reads": "flicker", "b1_17_pantaleone_sings": "flicker", "b1_18_ten_oclock": "flicker",
      "b1_19_night_corner": "flicker", "b1_20_swan_bed": "flicker"}

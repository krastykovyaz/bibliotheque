#!/usr/bin/env python3
"""Cathedral Folk, block 2 (chapter I.5, paragraphs 1-128: the first part of Tuberozov's diary): the illustrations with people."""
from leskov_common import *

try:
    import art_2h as HM
except ImportError:
    HM = None

CASSOCK = "#4a3226"


# ---------------------------------------------------------------- helpers
def b2_hand(x, y, s, flip, hx, hy, tall=1.0, sit=False, woman_=False):
    """World position of a hand given in the local coordinates of man()/woman() (hx, hy from the shoulder line)."""
    if woman_:
        sh = (-108 if sit else -140) - 112
    else:
        sh = (-100 if sit else -140 * tall) - 122 * tall
    return x + flip * s * hx, y + s * (sh + hy)


def b2_icon(x, y, s=1.0):
    b = rect(-34, -46, 68, 92, "#7a5a2a", 6) + rect(-26, -38, 52, 76, "#3a5a5a") + circ(0, -14, 12, "#e8c878") + path("M-18 36 Q0 0 18 36 Z", "#8a2a2a")
    b += glow(0, 80, 80, "#ff6a40", .8) + rect(-3, 56, 6, 20, "#c8a040") + circ(0, 52, 5, "#ff7a50")
    return g(b, x, y, s)


def b2_book(x, y, w=180, s=1.0, ink=False):
    b = path(f"M{-w/2} 0 L{-w/2+10} -26 L0 -22 L{w/2-10} -26 L{w/2} 0 L0 8 Z", "#e8dcb8") + path(f"M0 -22 L0 8", "none", "#8a7a5a", 3)
    b += "".join(line(-w/2 + 22, -3 - i * 4 - 3, -12, -6 - i * 4 - 5, "#6a5a3a", 2) for i in range(5)) + "".join(line(14, -6 - i * 4 - 5, w/2 - 22, -3 - i * 4 - 3, "#6a5a3a", 2) for i in range(5))
    b += path(f"M{-w/2-6} 4 L0 12 L{w/2+6} 4 L{w/2+6} 12 L0 20 L{-w/2-6} 12 Z", "#3a2a24")
    if ink:
        b += ell(30, -12, 40, 13, "#1a1218", op(.85)) + ell(50, -6, 22, 8, "#1a1218")
    return g(b, x, y, s)


def b2_bishop(x, y, s=1.0, flip=1):
    """The old bishop, seated, with the black klobuk and a panagia."""
    b = man(0, 0, 1, 1, coat="#241c2e", hair="#d0ccc8", style="long", beard=("#d4d0cc", 110), sit=True, wide=1.25, chain=True, arm=[(20, 50), (60, 70)], seat="#6a2a34")
    hy = -100 - 122 - 40
    b += path(f"M-26 {hy-16} L-28 {hy-68} Q6 {hy-82} 36 {hy-68} L30 {hy-14} Z", "#16121c") + path(f"M-24 {hy-6} C-52 {hy+30} -48 {hy+80} -42 {hy+100} L-20 {hy+20} Z", "#16121c")
    b += ell(4, hy - 68, 34, 8, "#241c2e") + circ(4, hy - 50, 6, GOLD)
    return g(b, x, y, s, flip)


def b2_gown_cross(x, y, s=1.0):
    return g(rect(-4, -28, 8, 56, GOLD) + rect(-18, -14, 36, 8, GOLD), x, y, s)


def b2_window_view(x, y, w, h, kind="day"):
    cols = {"day": ("#a8b8c8", "#e0e4dc"), "dusk": ("#6a78b0", "#f0b890"), "night": ("#0e1230", "#2a2c58"), "grey": ("#8a909a", "#c4c8cc")}[kind]
    return window(x, y, w, h, cols, rain=False, curtain=None, garden=kind != "night")


def b2_door(x, y, w, h, col="#4a3024", light=False):
    b = rect(x - 8, y - 8, w + 16, h + 8, "#2a1a14") + rect(x, y, w, h, "#ffc873" if light else col)
    if not light:
        b += rect(x + 12, y + 14, w - 24, h * .4, "#00000022") + rect(x + 12, y + h * .5, w - 24, h * .4, "#00000022") + circ(x + w - 18, y + h * .55, 6, GOLD)
    return b


def b2_bird(x, y, s=1.0, flip=1, col="#14121a"):
    b = ell(0, 0, 22, 12, col) + path("M18 -4 L38 2 L18 6 Z", "#c89a3a") + circ(14, -6, 8, col) + path("M-18 -2 L-42 6 L-16 8 Z", col) + line(-4, 10, -6, 24, "#4a3a2a", 3) + line(6, 10, 8, 24, "#4a3a2a", 3)
    return g(b, x, y, s, flip)


def b2_hen(x, y, s=1.0, flip=1, col="#a86a30"):
    b = ell(0, -26, 28, 20, col) + circ(24, -46, 12, col) + path("M34 -50 L48 -46 L34 -42 Z", "#e0b040") + circ(26, -58, 5, "#c0302a") + path("M-26 -34 L-46 -52 L-30 -20 Z", "#6a3a1a") + line(-4, -8, -4, 0, "#c8902a", 4) + line(8, -8, 8, 0, "#c8902a", 4)
    return g(b, x, y, s, flip)


def b2_lamp_wall(x, y, w=1600, h=640):
    return ""


def b2_apple(x, y, r=11):
    return circ(x, y, r, "#c8453a") + path(f"M{x} {y-r} q4 -8 9 -9", "none", "#3a5a2a", 3)


# ---------------------------------------------------------------- 201: the old archpriest at his desk (the frame)
def desk_calendar():
    b = study(night=True, seed=4)
    b += b2_icon(560, 250, 1.1) + glow(560, 290, 160, "#ff7a50", .25) + glow(840, 520, 460, "#ffc873", .35)
    b += b2_book(740, 628, 190, 1.0) + candle(930, 636, .9)
    ax = [(70, 44), (150, 92)]
    b += tuberozov(560, 778, 1.0, 1, sit=True, seat="#4a2e1c", coat="#3a2a26", arm=[(64, 52), (136, 96)], arm2=[(46, 76), (110, 100)], tilt=12)
    b += rect(0, 0, W, H, "#0a0610", e=op(.12))
    return b


# ---------------------------------------------------------------- 203: the bishop
def bishop_audience():
    b = wall("#4a2e3a", "#3e2430", "#2a1a1a", 640) + rect(0, 560, W, 80, "#2a1a20", e=op(.35))
    b += b2_window_view(1120, 120, 280, 360, "grey") + frame(180, 140, 190, 250, "#3a3a50") + b2_icon(470, 330, 1.2)
    b += rect(760, 520, 460, 140, "#3a2218") + rect(740, 508, 500, 20, "#4a2e1c") + rect(770, 660, 20, 120, "#2a1810") + rect(1170, 660, 20, 120, "#2a1810")
    b += b2_book(930, 506, 140, 1.0) + candle(1080, 510, .8) + rug(600, 800, 560, "#3a1e2a")
    b += b2_bishop(1030, 780, 1.0, -1)
    b += glow(1000, 460, 520, "#ffc873", .25)
    b += tuberozov(520, 800, 1.0, 1, coat="#34261f", arm=[(40, 70), (30, 120)], arm2=[(30, 60), (70, 40)], tilt=-6)
    return b


# ---------------------------------------------------------------- 204: the evening table at the warden's house
def dinner_story():
    b = wall("#7a6048", "#6a5038", "#3a2418", 650) + b2_icon(800, 200, 1.4) + frame(160, 150, 190, 150, "#4a5a50") + frame(1250, 150, 190, 150, "#4a4a5a")
    b += glow(800, 400, 700, "#ffc873", .35)
    ty = 640
    # seated: left side facing right, right side facing left
    b += man(420, 800, 1.0, 1, coat="#3a2a52", hair="#9a9488", style="short", beard=("#a8a498", 70), sit=True, wide=1.2, chain=True, tilt=-6, arm=[(36, 60), (70, 104)])
    b += man(1180, 800, 1.0, -1, coat="#3a3a3a", hair="#5a4a3a", style="short", moust="#5a4a3a", sit=True, wide=.9, tilt=-10, arm=[(40, 60), (80, 90)])
    b += man(1010, 760, .92, -1, coat="#4a2a3a", hair="#7a6a5a", style="short", sit=True, wide=1.4, tilt=-8, arm=[(36, 60), (90, 100)])
    b += tuberozov(640, 830, 1.0, 1, sit=True, coat=CASSOCK, tilt=16, arm=[(36, 58), (74, 100)])
    b += g(table(0, 0, 900, 220, "#efe8d6"), 800, 640, 1.0)
    b += plate(520, 668, "#b8602c", .8) + plate(1080, 668, "#8a5a2c", .8) + plate(800, 690, "#a85a30", .9) + samovar(800, 640, .7) + cup(670, 654, .8) + cup(930, 654, .8) + candle(1210, 650, 1.0) + candle(380, 650, 1.0)
    return b


# ---------------------------------------------------------------- 206: before the chief of the governor's chancery
def governor_chancery():
    b = wall("#3e4650", "#364048", "#2a2420", 650) + b2_window_view(1180, 100, 260, 380, "grey") + frame(150, 130, 220, 280, "#2e3a5a") + frame(420, 150, 160, 130, "#4a3a3a")
    b += rect(560, 540, 640, 150, "#3a2a1c") + rect(540, 524, 680, 22, "#5a3e28") + rect(580, 690, 22, 110, "#2a1a10") + rect(1160, 690, 22, 110, "#2a1a10")
    b += paper_sheet(700, 520, 120, 70, -6) + paper_sheet(830, 516, 110, 64, 4, "#e8dfc8") + candle(1090, 528, .9)
    # the chief: standing behind the desk, shouting
    b += man(930, 700, 1.0, -1, coat="#2e4a38", hair="#2a2018", style="short", moust="#2a2018", wide=1.2, arm=[(-50, 20), (-110, -30)], arm2=[(40, 50), (70, 20)], tilt=-8, chain=True)
    b += rect(560, 524, 680, 36, "#3a2a1c", e=op(.0))
    b += rug(760, 840, 620, "#3a2230")
    b += tuberozov(420, 830, 1.0, 1, coat="#4a3426", arm=[(10, 70), (4, 120)], arm2=[(14, 70), (18, 118)], tilt=14)
    b += glow(900, 440, 480, "#ffc873", .15)
    return b


# ---------------------------------------------------------------- 207: Pizonsky sows, the baby on the mat
def pizonsky_sowing():
    b = vgrad(0, 0, W, 520, "#f2b890", "#f6dca8", "#f8ecc8") + glow(300, 330, 420, "#ffe2a0", .7) + circ(300, 350, 80, "#fff0c0", op(.9))
    b += hill(430, "#8a8a6a", 31, 14) + hill(470, "#6a7a5a", 32, 14)
    # village behind
    for x in (900, 1180, 1420):
        b += thatch_hut(x, 520, .35, 1)
    b += fence(560, 1600, 520)
    # ploughed earth
    b += vgrad(0, 500, W, 400, "#3a3a4a", "#1e1e2a")
    r = R(8)
    for i in range(18):
        yy = 540 + i * 22
        b += path(f"M-20 {yy} Q800 {yy-26-i} 1640 {yy+4}", "none", "#4a4a5e" if i % 2 else "#2a2a38", 9, op(.7))
    # the seed-bed on posts and the ladder
    bx, by = 1040, 330
    for px in (bx - 130, bx + 130):
        b += rect(px - 8, by + 40, 16, 400, "#3a2a1c")
    b += rect(bx - 160, by, 320, 54, "#4a3424") + rect(bx - 150, by - 14, 300, 20, "#2a2230") + tufts(3, by - 20, by - 10, 6, "#6a5a40", 600)[:0]
    # ladder
    b += line(bx - 40, 860, bx + 12, by + 40, "#6a4a2a", 14) + line(bx + 80, 860, bx + 96, by + 40, "#6a4a2a", 14)
    for k in range(7):
        t = k / 6
        b += line(bx - 40 + 120 * t * 0 + (12 + 40) * t * 0 + (-30 + 118 * 0) * 0 + 0, 0, 0, 0, "#0000", 0) if False else ""
        yy = 830 - k * 70
        xa = (bx - 40) + (bx + 12 - (bx - 40)) * (860 - yy) / (860 - by - 40)
        xb = (bx + 80) + (bx + 96 - (bx + 80)) * (860 - yy) / (860 - by - 40)
        b += line(xa, yy, xb, yy, "#6a4a2a", 10)
    b += peasant(bx + 40, 598, 1.0, 1, style="bald", hair="#b0a898", coat="#7a6a58", beard=("#d0c8b8", 60), arm=[(34, -30), (66, -14)], arm2=[(30, 24), (50, 42)], tilt=-12)
    b += circ(bx + 108, 398, 20, "#c89a52") + ell(bx + 108, 402, 20, 8, "#8a6a30")
    # birds on the field, hens, cock
    for x, y, f in ((250, 640, 1), (420, 720, -1), (150, 780, 1), (600, 690, 1), (720, 800, -1), (360, 850, 1)):
        b += b2_bird(x, y, 1.1, f)
    b += b2_hen(560, 800, 1.0, 1) + b2_hen(860, 760, .9, -1) + b2_hen(1380, 840, 1.2, -1, "#8a4a2a")
    # the boy on the bast mat
    b += ell(1220, 840, 120, 26, "#b09a60") + ell(1220, 836, 100, 18, "#c4ae72")
    b += child(1220, 838, 1.15, 1, "#a8484a", "#c8a860", arm=[(30, 0), (50, -30)]) + b2_hen(1330, 790, .6, -1, "#e8e0d0")
    b += rect(0, 0, W, H, "#ffb870", e=op(.07))
    return b


# ---------------------------------------------------------------- 208: the Transfiguration sermon in the church
def sermon_transfiguration():
    b = vgrad(0, 0, W, H, "#1e1618", "#3a2822")
    # the arches and columns
    for x in (0, 1380):
        b += rect(x, 0, 220, 900, "#4a3a34") + rect(x + 20, 0, 40, 900, "#00000030", 0)
    b += path("M220 0 Q800 250 1380 0 L1380 40 Q800 300 220 40 Z", "#4a3a34")
    # iconostasis
    b += rect(430, 150, 760, 420, "#4a3418") + "".join(rect(450 + i * 124, 170 + j * 110, 106, 96, "#2a2a30" if (i + j) % 2 else "#3a2a2a") + circ(503 + i * 124, 210 + j * 110, 16, "#e8c070") for i in range(6) for j in range(3))
    b += rect(430, 150, 760, 16, GOLD) + rect(430, 560, 760, 14, GOLD) + rect(740, 230, 140, 330, "#6a4a1c") + rect(760, 250, 100, 300, "#1a1218") + path("M740 232 Q810 190 880 232 Z", GOLD)
    b += glow(810, 360, 640, "#ffc873", .35)
    # candles
    for x in (480, 640, 980, 1140):
        b += glow(x, 596, 110, "#ffd27a", .5) + rect(x - 4, 600, 8, 40, "#f4efe2") + circ(x, 592, 5, "#ffd04a")
    # the solea and the preacher
    b += rect(260, 620, 800, 24, "#6a2a2a") + rect(300, 644, 720, 240, "#2a1c1c")
    b += tuberozov(680, 636, 1.0, 1, coat="#7a6430", arm=[(60, 22), (96, -34)], arm2=[(8, 70), (-6, 118)], tilt=-6)
    b += path("M644 346 L664 590 L734 590 L752 346 Q700 330 644 346 Z", "#8a2a30", e=op(.0))
    # the congregation, their backs and profiles
    rows = [(1000, 1.15, 0), (940, 1.0, 40), (900, .9, 80)]
    pal = ["#5a4a3a", "#3a4a5a", "#6a3a3a", "#4a4a3a", "#5a3a4a", "#3a3a3a"]
    for ri, (yy, ss, off) in enumerate(rows):
        for k in range(7 if ri < 2 else 8):
            xx = 760 + off + k * 120 + (ri * 37) % 50
            if xx > 1560: continue
            if (k + ri) % 3 == 0:
                b += peasantwoman(xx, yy, ss, -1, dress=pal[(k + ri) % 6], hair="#c8b890")
            else:
                b += peasant(xx, yy, ss, -1, coat=pal[(k * 2 + ri) % 6])
    b += peasantwoman(240, 1010, 1.2, 1, dress="#5a3a4a") + townsman(110, 960, 1.1, 1, coat="#3a3a4a")
    # Pizonsky by the door, far right
    b += rect(1440, 520, 100, 300, "#ffe2a0", e=op(.45)) + man(1488, 822, .66, -1, coat="#6a5a48", hair="#b0a898", style="bald", beard=("#d0c8b8", 60), wide=.8)
    b += rect(0, 0, W, H, "#ffb050", e=op(.06))
    return b


# ---------------------------------------------------------------- 209: Natalya on the threshold with river lilies
def threshold_lilies():
    b = sky("dawn") + hill(430, "#8a9a6a", 41, 18) + grass(520, ("#7a9a5a", "#4a6a3a"), 41, 50)
    b += tree(120, 640, 440, seed=42, leaf=("#4a6a3a", "#5a7a42", "#3a5a30")) + tree(1500, 600, 380, seed=43, leaf=("#4a6a3a", "#5a7a42", "#3a5a30"))
    # the little house, at right
    hx = 1060
    b += rect(hx - 340, 220, 640, 400, "#cdbb94") + path(f"M{hx-380} 232 L{hx-250} 90 L{hx+210} 90 L{hx+340} 232 Z", "#6a4a3a") + rect(hx - 340, 560, 640, 60, "#a89870")
    b += rect(hx - 300, 330, 120, 130, "#ffc873") + line(hx - 240, 330, hx - 240, 460, "#cdbb94", 5) + line(hx - 300, 395, hx - 180, 395, "#cdbb94", 5) + rect(hx - 310, 320, 140, 12, "#6a4a3a")
    b += rect(hx + 120, 330, 120, 130, "#ffc873") + line(hx + 180, 330, hx + 180, 460, "#cdbb94", 5) + line(hx + 120, 395, hx + 240, 395, "#cdbb94", 5) + rect(hx + 110, 320, 140, 12, "#6a4a3a")
    b += rect(hx - 80, 300, 170, 320, "#2a1c14") + rect(hx - 70, 312, 150, 306, "#ffd890") + glow(hx + 5, 480, 220, "#ffc873", .5)
    b += rect(hx - 130, 612, 270, 28, "#8a7a54") + rect(hx - 100, 636, 210, 24, "#6a5a3a")
    # flowers by the path
    r = R(5)
    for i in range(22):
        fx, fy = r.uniform(700, 1500), r.uniform(690, 860)
        b += line(fx, fy, fx, fy - 30, "#4a6a3a", 4) + circ(fx, fy - 34, 8, r.choice(["#e8a0b0", "#f0e0f0", "#c88ad0"]))
    b += path("M900 640 L1130 640 L1200 H L560 H Z".replace("H", str(H)), "#cdbb90", e=op(.8))
    # Natalya on the threshold, facing left, with the bouquet
    nx, ny = hx + 6, 640
    b += natalya(nx, ny, 1.0, -1, dress="#8a7a98", arm=[(24, 50), (60, 40)], arm2=[(10, 64), (36, 70)])
    bx_, by_ = b2_hand(nx, ny, .96, -1, 60, 40, woman_=True)
    b += "".join(circ(bx_ + dx, by_ + dy - 8, 10, c) for dx, dy, c in ((-10, -18, "#f4f0f8"), (8, -24, "#e8a0c0"), (-22, -6, "#f8f0f4"), (14, -8, "#c88ad0"), (-4, -4, "#ffffff"))) + line(bx_ - 4, by_ - 8, bx_ + 2, by_ + 14, "#4a6a3a", 5)
    # Tuberozov coming home from the liturgy with five apples
    tx, ty = 640, 840
    b += tuberozov(tx, ty, 1.0, 1, coat="#2c2226", arm=[(40, 60), (74, 80)], arm2=[(6, 74), (14, 114)], tilt=4)
    ax, ay = b2_hand(tx, ty, 1.06, 1, 74, 80, tall=1.05)
    b += "".join(b2_apple(ax + 4 + dx, ay - 16 + dy) for dx, dy in ((-8, -6), (12, -8), (0, -22), (-16, -20), (16, -24)))
    b += glow(900, 280, 520, "#ffe0a0", .3)
    return b


# ---------------------------------------------------------------- 210: "perhaps there is some little orphan"
def orphan_question():
    b = wallroom("#9a8a68", "#8a7a5a", lit=False, night=False, win=False, seed=6, rugcol="#5a3a3a")
    b += b2_window_view(1000, 90, 360, 440, "dusk") + b2_icon(380, 250, 1.2) + glow(1180, 300, 420, "#ffd8a0", .3)
    b += rect(70, 560, 300, 24, "#4a2e1c") + rect(80, 584, 16, 100, "#4a2e1c") + rect(344, 584, 16, 100, "#4a2e1c")
    # Tuberozov at the window, hand to the beard
    tx = 980
    b += tuberozov(tx, 840, 1.12, 1, coat=CASSOCK, arm=[(54, 40), (50, 0)], arm2=[(0, 70), (10, 110)], tilt=-6)
    # Natalya behind, laying her little paws on his shoulders
    b += natalya(tx - 100, 850, 1.0, 1, arm=[(22, 4), (50, -34)], arm2=[(20, 20), (44, -26)], tilt=-8)
    b += chair(380, 840, 1.0, "#4a2e1c", -1) + b2_book(222, 560, 120, .9)
    return b


# ---------------------------------------------------------------- 212: carrying Natalya about the garden
def garden_swing():
    b = sky("day") + hill(420, "#9ab07a", 51, 18) + grass(500, ("#7aa05a", "#4a7038"), 51, 70)
    # raspberry fence at the back
    b += rect(0, 440, W, 12, "#6a5236", e=op(.0))
    b += fence(0, 1600, 560)
    r = R(9)
    for i in range(70):
        fx, fy = r.uniform(0, W), r.uniform(430, 560)
        b += ell(fx, fy, r.uniform(20, 36), r.uniform(18, 30), r.choice(["#4a7a3a", "#5a8a42", "#3a6a30"]))
    for i in range(25):
        b += circ(r.uniform(0, W), r.uniform(450, 550), 5, "#c0304a")
    # the apple tree at right with the swing flung to its top
    b += tree(1260, 760, 640, seed=52, leaf=("#4a7a3a", "#5a8a42", "#3a6a30"))
    b += line(1190, 300, 1190, 380, "#6a4a2a", 3) + line(1230, 300, 1230, 380, "#6a4a2a", 3) + rect(1180, 376, 60, 8, "#8a6a3a")
    b += "".join(b2_apple(1060 + (i * 71) % 400, 260 + (i * 53) % 150, 9) for i in range(8))
    # flowers
    for i in range(18):
        fx, fy = r.uniform(0, 900), r.uniform(640, 880)
        b += line(fx, fy, fx, fy - 26, "#4a6a3a", 3) + circ(fx, fy - 30, 7, r.choice(["#f0e0f0", "#f4d870", "#e8a0b0"]))
    # Tuberozov carrying Natalya across his arms
    tx, ty = 700, 860
    hx_, hy_ = b2_hand(tx, ty, 1.06, 1, 80, 90, tall=1.05)
    nat = f'<g transform="translate({hx_-20:.0f} {hy_-30:.0f}) rotate(-86) scale(.96)">' + woman(0, 0, 1, 1, dress="#8a7a98", hair="#e0dcd4", style="bun", wide=1.15, arm=[(10, 60), (16, 20)]) + "</g>"
    b += tuberozov(tx, ty, 1.0, 1, coat=CASSOCK, arm=[(60, 80), (80, 94)], arm2=[(40, 90), (60, 106)], tilt=-8)
    b += nat
    b += rect(0, 0, W, H, "#ffe9a8", e=op(.06))
    return b


# ---------------------------------------------------------------- 213: who is the cleverest of all?
def dispute_solomon():
    b = wallroom("#9a8e70", "#8a7e60", lit=False, night=False, win=False, seed=7, rugcol="#5a2a3c")
    b += b2_window_view(1150, 110, 300, 360, "day") + frame(520, 150, 170, 130, "#4a5a50")
    # the bedroom door at left with Tuberozov in it, one hand over his mouth
    b += b2_door(70, 190, 230, 450, light=True) + glow(185, 430, 260, "#ffd890", .35)
    b += tuberozov(180, 640, .86, 1, coat="#3a2a26", arm=[(40, 20), (52, -40)], arm2=[(0, 70), (6, 110)], tilt=-8)
    b += rect(300, 590, 20, 60, "#00000000")
    b += rug(900, 840, 640, "#5a2a3c")
    b += g(table(0, 0, 320, 120, "#7a5a3a"), 890, 700, 1.0) + b2_book(850, 692, 120, .8) + cup(960, 690, .8)
    b += man(700, 830, .98, 1, coat="#5a5a62", hair="#3a2a1c", style="short", wide=.85, arm=[(40, 50), (90, 10)], arm2=[(8, 70), (18, 112)])
    b += natalya(1070, 840, 1.0, -1, arm=[(26, 40), (70, 14)], arm2=[(8, 64), (20, 108)], tilt=-4)
    b += zakhary(1370, 840, 1.0, -1, arm=[(30, 40), (48, -20)], arm2=[(8, 64), (14, 108)])
    b += glow(1250, 380, 420, "#ffe0a0", .25)
    return b


# ---------------------------------------------------------------- 214: thirty-six days on fish-soup without the fish
def fish_soup_wait():
    b = wall("#8a8470", "#7a7460", "#4a3a2c", 650) + b2_window_view(1100, 80, 220, 380, "grey")
    b += rect(60, 450, 360, 200, "#6a5a40") + rect(60, 450, 360, 14, "#8a7a5a") + rect(560, 360, 12, 290, "#3a2a1c") + "".join(rect(1, 1, 0, 0, "#000") for _ in range(0))
    # clerks' high desks
    for dx in (1250, 1420):
        b += rect(dx - 70, 540, 140, 18, "#4a3420") + rect(dx - 60, 558, 14, 160, "#3a281a") + rect(dx + 48, 558, 14, 160, "#3a281a")
    b += townsman(1300, 720, .9, -1, coat="#2e3a4a", sit=False, arm=[(20, 50), (0, 100)]) + b2_book(1330, 540, 90, .6) + townsman(1470, 730, .9, -1, coat="#4a3a2e", tilt=8)
    # the long bench and Tuberozov
    b += rect(260, 700, 760, 24, "#4a3420") + rect(280, 724, 20, 120, "#3a281a") + rect(980, 724, 20, 120, "#3a281a") + rect(260, 560, 760, 16, "#4a3420", e=op(.0))
    b += tuberozov(640, 724, 1.0, 1, sit=True, coat=CASSOCK, tilt=18, arm=[(46, 70), (78, 120)], arm2=[(30, 80), (60, 110)])
    # the bowl of thin soup on his knee
    bx_, by_ = 730, 640
    b += ell(bx_, by_, 62, 20, "#d8d0c0") + ell(bx_, by_ - 4, 50, 11, "#b89a52") + line(bx_ + 20, by_ - 14, bx_ + 74, by_ - 50, "#8a6a3a", 8) + ell(bx_ + 78, by_ - 52, 12, 8, "#8a6a3a")
    b += rug(520, 850, 640, "#4a3a30") + glow(1150, 300, 400, "#c8d0d8", .2)
    # a sleeping old priest at the other end of the bench
    b += man(960, 724, .86, -1, coat="#4a4a52", hair="#9a9488", style="short", beard=("#a8a498", 70), sit=True, tilt=22, wide=1.0)
    return b


# ---------------------------------------------------------------- 216: the dwarf arrives in the droshky
def droshky_dwarf():
    b = sky("noon") + hill(470, "#8a9a7a", 61, 18) + grass(540, ("#7a9a5a", "#4a6a3a"), 61, 50) + path("M0 650 L1600 640 L1600 900 L0 900 Z", "#c0aa80", e=op(.8))
    # the little priest's house at left
    b += rect(40, 250, 560, 360, "#cdbb94") + path("M10 262 L130 120 L510 120 L630 262 Z", "#7a5a3a") + rect(80, 330, 120, 120, "#ffc873") + line(140, 330, 140, 450, "#cdbb94", 5) + line(80, 390, 200, 390, "#cdbb94", 5) + rect(300, 330, 120, 120, "#ffc873") + line(360, 330, 360, 450, "#cdbb94", 5) + line(300, 390, 420, 390, "#cdbb94", 5)
    b += rect(450, 360, 100, 250, "#2a1c14") + rect(430, 600, 150, 26, "#8a7a54") + rect(40, 600, 560, 40, "#a89870")
    b += fence(0, 80, 700) + tree(680, 700, 380, seed=62, leaf=("#4a6a3a", "#5a7a42", "#3a5a30"))
    # the troika and the droshky, facing left
    for k, (hx, hy, c) in enumerate(((1130, 760, "#8a4a2a"), (1180, 790, "#9a5a30"), (1230, 820, "#8a4a2a"))):
        b += horse(hx, hy, .64, -1, c)
    b += droshky(1500, 840, 1.15, -1)
    # dwarf stepping from the box, bowing before the porch
    b += dwarf(780, 760, 1.0, 1, coat="#6a4a2a", hair="#d8d8d4", arm=[(18, 70), (30, 110)], arm2=[(30, 60), (40, 40)], tilt=10)
    b += tuberozov(500, 640, .95, 1, coat="#3a2a26", arm=[(30, 70), (40, 108)], arm2=[(40, 40), (70, 46)])
    b += natalya(300, 640, .9, 1, hair="#e0dcd4")
    b += rect(0, 0, W, H, "#fff0c0", e=op(.05))
    return b


# ---------------------------------------------------------------- 218: Marfa Andrevna and the priest
def b2_round_room(time="day", lit=False):
    b = rect(0, 0, W, 700, "#e4dcc4") + rect(0, 0, W, 90, "#d8c898")
    b += "".join(rect(x, 0, 6, 700, GOLD, 0, op(.5)) for x in range(60, W, 140))
    cols = ["#d84a3a", "#3a6ac8", "#e8b030", "#3aa060"]
    for row, y0 in enumerate((120, 330)):
        for k, x in enumerate(range(80, W - 120, 250)):
            b += rect(x, y0, 150, 170, "#f4f0e0", 4) + path(f"M{x+6} {y0+60} Q{x+75} {y0-50} {x+144} {y0+60} Z", cols[(k + row) % 4], e=op(.75)) + rect(x + 8, y0 + 64, 134, 100, "#cfe0ec" if time == "day" else "#6a78b0")
            b += line(x + 75, y0 + 64, x + 75, y0 + 164, "#f4f0e0", 6)
    b += vgrad(0, 700, W, 200, "#a67a4a", "#6a4a2a") + "".join(line(0, 760 + i * 36, W, 760 + i * 36, "#7a5430", 2, op(.5)) for i in range(5))
    b += "".join(path(f"M{x} 700 L{x+60} 900", "none", "#7a5430", 2, op(.3)) for x in range(-200, 1800, 200))
    return b


def marfa_audience():
    b = b2_round_room("day")
    # colour patches on the floor
    for x, c in ((260, "#d84a3a"), (560, "#3a6ac8"), (860, "#e8b030"), (1160, "#3aa060")):
        b += path(f"M{x} 780 l140 0 l30 100 l-200 0 Z", c, e=op(.22))
    b += g(rect(-60, -90, 200, 90, "#3a2418", 6) + rect(-50, -250, 20, 160, "#3a2418") + circ(-40, -256, 10, GOLD), 1300, 780, 1.0)
    b += rug(900, 860, 700, "#6a2a2c")
    # Marfa in the high armchair, facing left
    b += marfa(1060, 800, 1.0, -1, sit=True, seat="#7a2a30", arm=[(24, 60), (40, 100)], arm2=[(8, 66), (28, 104)], collar="#f4f0e8")
    # Tuberozov bends, the blessing hand out to her
    b += tuberozov(560, 840, 1.0, 1, coat=CASSOCK, arm=[(70, 20), (140, 10)], arm2=[(8, 70), (14, 112)], tilt=10)
    # dwarfs beside: Nikolai and his sister
    b += dwarf(1250, 810, 1.15, -1, arm=[(10, 70), (16, 108)])
    b += woman(1360, 810, .5, -1, dress="#4a3a46", hair="#c8c4bc", style="bun", wide=1.1)
    b += glow(900, 400, 600, "#ffe8b0", .25)
    return b


# ---------------------------------------------------------------- 219: "and yet you are alone in your thoughts"
def loneliness():
    b = b2_round_room("dusk")
    b += rect(0, 0, W, H, "#e08a50", e=op(.22))
    for x, c in ((300, "#d84a3a"), (640, "#3a6ac8"), (980, "#e8b030")):
        b += path(f"M{x} 780 l120 0 l60 120 l-220 0 Z", c, e=op(.18))
    b += rug(800, 860, 760, "#5a2a34")
    b += g(table(0, 0, 220, 100, "#6a4a30"), 800, 720, 1.0) + lamp(800, 718, .8, "#d89a40", True) + cup(730, 714, .7)
    b += marfa(1010, 840, 1.0, -1, sit=True, seat="#7a2a30", arm=[(24, 66), (46, 106)], arm2=[(10, 66), (30, 106)], collar="#f4f0e8", tilt=-4)
    b += tuberozov(600, 840, 1.0, 1, sit=True, seat="#4a2e1c", coat=CASSOCK, tilt=6, arm=[(30, 70), (62, 110)])
    b += dwarf(1230, 810, 1.15, -1, arm=[(10, 70), (16, 108)]) + woman(1330, 810, .5, -1, dress="#4a3a46", hair="#c8c4bc", style="bun", wide=1.1)
    b += rect(0, 0, W, H, "#10081a", e=op(.1))
    return b


# ---------------------------------------------------------------- 220: the parcel from the boyarina
def gifts():
    b = b2_round_room("day")
    b += rug(800, 860, 760, "#6a2a2c") + g(rect(-60, -90, 200, 90, "#3a2418", 6) + rect(-50, -250, 20, 160, "#3a2418"), 1350, 790, 1.0)
    # small table with the gifts
    b += g(table(0, 0, 360, 130, "#7a5a3a"), 820, 720, 1.0)
    for i in range(14):
        a = math.pi * i / 13
        b += circ(720 + 180 * (a / math.pi) * 1.0, 700 + 26 * math.sin(a) - 4, 10, "#d8302a")
    b += path("M660 705 Q780 640 900 705", "none", "#d8302a", 10) + path("M690 700 Q780 650 880 700", "none", "#e85a40", 6)
    b += rect(930, 690, 90, 28, "#3a8a58", 4) + rect(930, 662, 90, 28, "#8a3a6a", 4) + rect(1010, 676, 70, 44, "#e8dfc4", 6) + line(1010, 698, 1080, 698, "#b8a880", 3)
    b += marfa(1250, 820, .9, -1, sit=True, seat="#7a2a30", arm=[(20, 60), (40, 100)], collar="#f4f0e8")
    b += woman(560, 830, .54, 1, dress="#4a3a46", hair="#c8c4bc", style="bun", wide=1.1, arm=[(22, 30), (46, 22)])
    b += tuberozov(280, 850, 1.0, 1, coat=CASSOCK, tilt=12, arm=[(34, 52), (70, 30)], arm2=[(10, 70), (14, 114)])
    b += dwarf(1020, 800, 1.1, -1, arm=[(10, 70), (16, 108)])
    b += glow(820, 500, 500, "#ffe8b0", .22)
    return b


# ---------------------------------------------------------------- 221: the new silk cassock on the table
def cassock_gift():
    b = wall("#6e5a3e", "#5e4a30", "#2e2018", 640) + b2_window_view(1180, 110, 240, 320, "night") + b2_icon(260, 240, 1.2)
    b += rug(800, 850, 760, "#4a2a30") + g(table(0, 0, 620, 150, "#8a6a42"), 800, 640, 1.0)
    # the new vestments laid on the table
    b += path("M600 628 L760 618 L860 604 L1010 626 L1000 650 L840 640 L700 652 L600 650 Z", "#3a2418") + path("M640 600 L800 580 L940 600 L920 636 L780 620 L650 640 Z", "#4a2e1e") + path("M690 612 Q800 590 920 612", "none", "#2a1810", 5)
    b += path("M720 650 L900 640 L910 664 L720 670 Z", "#c0302a") + rect(900, 600, 120, 26, "#a83038", 6, 'transform="rotate(10 900 600)"') + path("M1030 640 L1130 628 L1130 650 L1030 664 Z", "#2e5a3a")
    b += rect(780, 606, 26, 34, "#f4efe2", 2, 'transform="rotate(-8 780 606)"') + rect(930, 620, 52, 30, "#f0e6d0", 2, 'transform="rotate(14 930 620)"')
    b += lamp(1210, 632, .7, "#d89a40") + glow(800, 520, 600, "#ffc873", .35)
    b += tuberozov(400, 850, 1.0, 1, coat=CASSOCK, tilt=8, arm=[(60, 74), (100, 106)], arm2=[(10, 70), (14, 112)])
    b += natalya(1100, 850, 1.0, -1, arm=[(14, 40), (34, 4)], arm2=[(30, 64), (60, 80)], tilt=-6)
    b += peasantwoman(1430, 850, 1.0, -1, dress="#6a5a48", hair="#7a6a58", arm=[(20, 50), (40, 20)], tilt=-4) + candle(1330, 632, .8)
    b += rect(0, 0, W, H, "#0a0610", e=op(.1))
    return b


# ---------------------------------------------------------------- the lists
_NP = ["consistory_chancery", "chapel_wrecked", "ink_blot_diary", "plodomasovo_manor", "round_room"]
_S = [
    ("I.5", 1, "201_desk_calendar", "desk_calendar"),
    ("I.5", 4, "202_consistory_chancery", "consistory_chancery"),
    ("I.5", 5, "203_bishop_audience", "bishop_audience"),
    ("I.5", 6, "204_dinner_story", "dinner_story"),
    ("I.5", 22, "205_chapel_wrecked", "chapel_wrecked"),
    ("I.5", 26, "206_governor_chancery", "governor_chancery"),
    ("I.5", 29, "207_pizonsky_sowing", "pizonsky_sowing"),
    ("I.5", 30, "208_sermon_transfiguration", "sermon_transfiguration"),
    ("I.5", 32, "209_threshold_lilies", "threshold_lilies"),
    ("I.5", 33, "210_orphan_question", "orphan_question"),
    ("I.5", 40, "211_ink_blot_diary", "ink_blot_diary"),
    ("I.5", 42, "212_garden_swing", "garden_swing"),
    ("I.5", 43, "213_dispute_solomon", "dispute_solomon"),
    ("I.5", 46, "214_fish_soup_wait", "fish_soup_wait"),
    ("I.5", 49, "215_plodomasovo_manor", "plodomasovo_manor"),
    ("I.5", 50, "216_droshky_dwarf", "droshky_dwarf"),
    ("I.5", 60, "217_round_room", "round_room"),
    ("I.5", 63, "218_marfa_audience", "marfa_audience"),
    ("I.5", 98, "219_loneliness", "loneliness"),
    ("I.5", 119, "220_gifts", "gifts"),
    ("I.5", 125, "221_cassock_gift", "cassock_gift"),
]
SCENES_2 = []
for _p, _q, _n, _f in _S:
    if _f in _NP:
        if HM is not None:
            SCENES_2.append((_p, _q, _n, getattr(HM, _f)))
    else:
        SCENES_2.append((_p, _q, _n, globals()[_f]))

PART_ART_2 = {"I.5": "207_pizonsky_sowing"}

FIGURES_2 = [
    {"part": "I.5", "after": 5, "art": "203_bishop_audience", "caption": "Father Savely before the bishop", "caption_ru": "Отец Савелий у владыки"},
    {"part": "I.5", "after": 29, "art": "207_pizonsky_sowing", "caption": "Old Pizonsky sows for the hungry and the orphaned", "caption_ru": "Старый Пизонский сеет за голодного и сиротного"},
    {"part": "I.5", "after": 33, "art": "210_orphan_question", "caption": "Natalya Nikolaevna: perhaps there is some little orphan", "caption_ru": "Наталья Николаевна: не найдётся ли где сиротка"},
    {"part": "I.5", "after": 43, "art": "213_dispute_solomon", "caption": "Who is the cleverest of all?", "caption_ru": "Кто всех умнее?"},
    {"part": "I.5", "after": 63, "art": "218_marfa_audience", "caption": "Marfa Andrevna Plodomasova kisses the priest's hand", "caption_ru": "Марфа Андревна Плодомасова целует руку священнику"},
]

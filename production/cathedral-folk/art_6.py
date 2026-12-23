#!/usr/bin/env python3
"""Cathedral Folk, block 6 (I.16 - II.3): the illustrations."""
from leskov_common import *
try:
    import art_6h as H
except ImportError:
    H = None


# ---------------------------------------------------------------- helpers
def b6_hand(x, y, s, fac, sh, dx, dy, flip=1):
    """Position of a man's hand: figure at (x, y), scale s, cast factor fac, shoulder height sh (negative)."""
    return x + flip * dx * s * fac, y + (sh + dy) * s * fac


def b6_bones(seed, cx, cy, spread=240, n=14, flat=.35):
    r = R(seed)
    out = ""
    for _ in range(n):
        x, y = cx + r.uniform(-spread, spread), cy + r.uniform(-spread * flat, spread * flat)
        a, l = r.uniform(-.7, .7), r.uniform(30, 58)
        x2, y2 = x + l * math.cos(a), y + l * math.sin(a)
        out += line(x, y, x2, y2, "#efe8d4", 8) + circ(x, y, 7, "#efe8d4") + circ(x2, y2, 7, "#efe8d4")
    return out


def b6_trough(x, y, w=230, bones=True, seed=3):
    b = ell(x, y, w / 2, 30, "#c8a468") + ell(x, y - 6, w / 2 - 12, 22, "#e4c88c") + path(f"M{x-w/2} {y} Q{x} {y+60} {x+w/2} {y}", "#b08c52")
    if bones:
        r = R(seed)
        for _ in range(9):
            bx = x + r.uniform(-w * .36, w * .36)
            by = y - 12 + r.uniform(-8, 6)
            b += line(bx, by, bx + r.uniform(-30, 30), by - r.uniform(8, 22), "#f4eedc", 8) + circ(bx, by, 6, "#f4eedc")
        b += circ(x + 20, y - 24, 22, "#f1ead6") + circ(x + 12, y - 28, 5, "#5a5048") + circ(x + 28, y - 28, 5, "#5a5048")
    return b


def b6_street(time="day", seed=3, ground="#c9b78e", far="#7a8a6a"):
    b = sky(time) + hill(470, far, seed, 20) + vgrad(0, 520, W, 380, ground, "#8e7a54")
    b += tufts(seed, 560, 900, 26, "#7a8a50")
    return b


def b6_fence_line(y, x0=0, x1=W, col="#7a6240"):
    return "".join(rect(x, y - 90, 14, 90, col) + path(f"M{x} {y-90} l7 -14 l7 14 Z", col) for x in range(x0, x1, 56)) + rect(x0, y - 66, x1 - x0, 10, col) + rect(x0, y - 30, x1 - x0, 10, col)


def b6_window_wall(x0, yw, face="#d8c8a0", roof="#6a5038", day=True):
    """A house wall on the right with a window opening. Returns (back, front-after-figure) strings; opening x 1120..1400, y 240..500."""
    back = rect(x0, 120, W - x0, 700, face) + "".join(rect(x0, 120 + i * 60, W - x0, 4, "#00000018") for i in range(12)) + path(f"M{x0-40} 130 L{x0+40} 40 L{W} 40 L{W} 130 Z", roof)
    back += rect(1100, 220, 320, 310, "#6a5a40") + rect(1120, 240, 280, 270, "#2c1c18")
    front = rect(1090, 500, 340, 36, "#8a7048") + rect(x0, 536, W - x0, 290, face) + "".join(rect(x0, 546 + i * 60, W - x0, 4, "#00000018") for i in range(5))
    front += line(1260, 240, 1260, 500, "#6a5a40", 8) + rect(x0, 800, W - x0, 26, "#7a6a50")
    return back, front


def b6_cathedral_tag():
    return ""


def b6_paper(x, y, w=70, h=90, rot=0):
    return f'<g transform="translate({x} {y}) rotate({rot})">' + rect(-w / 2, -h / 2, w, h, "#f1ead6", 3) + "".join(line(-w / 2 + 8, -h / 2 + 14 + i * 12, w / 2 - 8, -h / 2 + 14 + i * 12, "#8a7a5a", 2) for i in range(int(h / 12) - 1)) + "</g>"


def b6_needles(x1, y1, x2, y2, wool="#c04a52"):
    return line(x1, y1, x1 + 70, y1 - 60, "#e8d8b0", 4) + line(x2, y2, x2 - 66, y2 - 62, "#e8d8b0", 4) + path(f"M{x1+10} {y1+14} Q{(x1+x2)/2:.0f} {y1+60} {x2-10} {y2+14}", "none", wool, 5)


def b6_icon_corner(x, y, s=1.0):
    return g(rect(-70, -120, 140, 190, "#5a3a22", 6) + rect(-56, -106, 112, 162, "#c89a42", 4) + circ(0, -40, 34, "#e4c080") + rect(-18, -10, 36, 46, "#7a2a2a")
             + line(0, 70, 0, 110, "#3a2a1c", 3) + glow(0, 124, 70, "#ffb050", .8) + circ(0, 124, 9, "#ffd070"), x, y, s)


# ---------------------------------------------------------------- 601
def shed_bones():
    b = wall("#6e5232", "#5a4026", "#3a2a18", 700)
    b += rect(0, 0, W, 110, "#2a1c10") + rect(520, 0, 380, 110, "#1a110a") + glow(700, 40, 260, "#e8c870", .45)
    r = R(5)
    for i in range(30):
        x = r.uniform(520, 900)
        b += line(x, 0, x + r.uniform(-14, 14), r.uniform(40, 120), "#c8a850", 3)
    b += rect(60, 40, 14, 640, "#3a2616") + rect(1480, 40, 14, 640, "#3a2616") + rect(0, 110, W, 16, "#3a2616")
    # door ajar with a stripe of daylight
    b += rect(1180, 220, 220, 480, "#2a1c12") + path("M1180 220 L1300 240 L1300 700 L1180 700 Z", "#e8dcb0", e=op(.5))
    # hams and bunches of herbs
    b += line(260, 126, 260, 230, "#3a2616", 4) + ell(260, 290, 38, 66, "#b0603c") + ell(250, 270, 14, 30, "#c8805a")
    for x, c in ((380, "#5a7a3a"), (430, "#6a8a3a"), (480, "#7a9a4a")):
        b += line(x, 126, x, 170, "#3a2616", 3) + path(f"M{x} 170 l-14 70 M{x} 170 l0 80 M{x} 170 l14 70", "none", c, 9)
    # barrels and tubs on the left
    for x, y, w in ((170, 760, 130), (330, 780, 100)):
        b += rect(x - w / 2, y - 110, w, 110, "#8a6a3c", 6) + ell(x, y - 110, w / 2, 14, "#a88450") + rect(x - w / 2, y - 80, w, 8, "#3a2616") + rect(x - w / 2, y - 30, w, 8, "#3a2616")
    # the pine chest with a sloping lid
    b += rect(1000, 560, 320, 190, "#a8864c", 4) + path("M990 560 L1010 480 L1310 480 L1330 560 Z", "#c8a462") + rect(1000, 640, 320, 8, "#6a4a28")
    b += glow(800, 820, 560, "#d8b070", .18)
    # Varnava, holding the clean linden trough with the bones
    s = 1.55
    b += varnava(780, 850, s, arm2=[(-30, 50), (-70, 30)], arm=[(40, 50), (96, 24)])
    hx, hy = b6_hand(780, 850, s, 1.02, -288, 96, 24)
    b += b6_trough(hx - 70, hy - 4, 280, True, 7)
    return b


# ---------------------------------------------------------------- 602
def trough_parade():
    b = sky("day") + hill(440, "#7a9068", 4, 18) + vgrad(0, 500, W, 400, "#cdbb90", "#9a8860")
    b += tree(130, 560, 440, seed=2) + tree(1520, 540, 420, seed=7)
    # the prosphora-baker's low house with an open porch and a tea table
    b += rect(30, 330, 560, 260, "#d8cba4") + path("M0 340 L110 240 L520 240 L620 340 Z", "#7a6a3a") + rect(90, 400, 70, 80, "#4a4a58") + rect(260, 400, 70, 80, "#4a4a58")
    b += rect(430, 410, 100, 180, "#5a3e2a") + rect(20, 590, 600, 32, "#9a8864") + rect(40, 622, 560, 20, "#7a6a4a")
    b += g(table(0, 0, 150, 90, "#f6f1e4"), 220, 560, 1.0) + cup(190, 560) + cup(250, 560) + samovar(225, 538, .5)
    b += tuberozov(300, 632, 1.0, 1, arm=[(30, 44), (60, 60)], arm2=[(-4, 56), (14, 112)])
    b += prosvirnya(500, 632, 1.0, -1, arm=[(10, 46), (-4, 20)])
    b += daryanov(115, 632, 1.0, 1) + townswoman(60, 632, 1.0, 1, dress="#6a7a5a")
    b += tufts(3, 640, 900, 22, "#8a9a58")
    # the teacher marches past, the trough on his head
    s = 1.12
    b += varnava(1050, 830, s, arm=[(46, -50), (100, -130)], arm2=[(-40, -50), (-94, -128)])
    ty = 830 - 405 * 1.02 * s
    b += b6_trough(1052, ty, 230, True, 9)
    # onlookers on the road
    b += townsman(1420, 800, 1.0, -1, coat="#5a4a3a") + townswoman(1500, 830, .9, -1)
    return b


# ---------------------------------------------------------------- 603
def akhilla_meets_teacher():
    back, front = b6_window_wall(900, 0)
    b = b6_street("day", 6) + back
    b += bizyukina(1260, 640, 1.0, -1, arm=[(-30, 40), (-70, 20)], arm2=[(-10, 40), (-40, 30)]) + front
    b += tree(120, 640, 420, seed=3) + b6_fence_line(700, 0, 380)
    b += b6_bones(4, 880, 800, 300, 12, .12)
    b += b6_trough(1000, 840, 220, False)
    b += akhilla(520, 820, 1.0, 1, arm=[(46, 50), (70, 100)], arm2=[(-16, 60), (-8, 110)])
    b += varnava(780, 840, 1.0, 1, tilt=16, arm=[(34, 80), (46, 140)], arm2=[(10, 80), (20, 140)])
    return b


# ---------------------------------------------------------------- 604
def boulder():
    back, front = b6_window_wall(900, 0)
    b = b6_street("grey", 8, "#bfae88", "#6a7a64") + back
    b += man(1260, 640, 1.0, -1, coat="#5a3a4a", hair="#3a2a1a", style="short", moust="#3a2a1a", arm=[(-30, 40), (-70, 10)], arm2=[(-20, 20), (-60, -10)]) + front
    s = 1.12
    b += akhilla(700, 840, s, 1, arm=[(34, -40), (28, -150)], arm2=[(-34, -40), (-20, -150)])
    hx, hy = b6_hand(700, 840, s, 1.18, -272, 4, -158)
    b += ell(hx, hy - 20, 100, 78, "#8a8680") + ell(hx - 24, hy - 44, 46, 26, "#a8a49c") + ell(hx + 30, hy + 10, 70, 38, "#6a6660")
    b += tuberozov(250, 840, 1.0, 1, arm=[(50, -20), (110, -70)], arm2=[(-10, 60), (6, 110)])
    b += tree(1500, 720, 380, seed=5) + b6_fence_line(790, 0, 120)
    return b


# ---------------------------------------------------------------- 606
def akhilla_drags_danilka():
    b = sky("day") + hill(430, "#7a9468", 12, 18) + grass(520, seed=12)
    b += house(1180, 540, 1.5, "#d9cdb0", "#5a6a4a")
    b += natalya(1100, 560, 1.0, -1, arm=[(0, 40), (10, 6)], arm2=[(0, 40), (-6, 10)])
    b += rect(940, 520, 340, 12, "#8a7a5a")
    b += tree(150, 640, 460, seed=4) + b6_fence_line(640, 0, 700, "#8a7048")
    b += path("M540 880 L760 560 L940 560 L1240 H Z".replace("H", "900"), "#d4c49a", e=op(.8))
    s = 1.12
    b += akhilla(640, 830, s, 1, arm=[(70, 40), (150, 100)], arm2=[(-60, 40), (-90, -10)], tilt=8)
    b += ell(440, 840, 150, 18, "#bdae88", op(.5)) + ell(500, 850, 90, 12, "#d8cca8", op(.5))
    b += danilka(850, 840, 1.0, -1)
    return b


# ---------------------------------------------------------------- 608
def pipes_and_canary():
    b = wall("#8a7a5a", "#7a6a4a", "#3a251c", 660)
    b += window(1160, 120, 240, 320, ("#c0d0e0", "#f0ecd8"), rain=False, seed=6, curtain="#7a5a3a")
        # the corner with the three cherry pipes
    b += path("M60 0 L60 660 L330 660 L330 0 Z", "#00000018")
    for x, lean in ((110, 4), (162, 0), (214, -4)):
        b += line(x, 640, x + lean * 3, 230, "#7a2a18", 16) + line(x, 640, x + lean * 3, 232, "#a8482a", 6) + circ(x + lean * 3, 220, 20, "#5a3a22") + rect(x + lean * 3 - 14, 202, 28, 10, "#c8a050")
    b += rect(70, 640, 190, 14, "#2a1a10")
    # canary cage on the wall
    b += line(990, 120, 990, 248, "#3a2a1a", 3)
    cage = circ(990, 340, 62, "none", 'stroke="#c8a448" stroke-width="5"') + "".join(line(990 + dx, 280, 990 + dx * 1.0, 400, "#c8a448", 3) for dx in (-40, -20, 0, 20, 40)) + ell(990, 400, 62, 10, "#b08a38") + circ(990, 360, 14, "#f0d048") + path("M1000 356 l22 -6 l-8 14 Z", "#f0d048")
    b += cage
    # a chair with Tuberozov on it
    b += chair(700, 770, 1.0, "#a8864c", 1)
    b += rect(560, 660, 0, 0, "#000")
    b += tuberozov(720, 690, 1.0, 1, arm=[(52, -66), (110, -150)], arm2=[(14, -40), (60, -120)])
    b += akhilla(380, 830, 1.0, 1, arm=[(30, 40), (24, 100)], arm2=[(-10, 60), (30, -60)])
    return b


# ---------------------------------------------------------------- 609
def zakhary_house():
    b = wall("#b8aa84", "#a89a74", "#6a4a2a", 650)
    b += window(1100, 120, 260, 330, ("#c8d8e4", "#f4f0dc"), rain=False, seed=8, curtain="#ffffff") + b6_icon_corner(560, 330, 1.2)
    b += g(table(0, 0, 340, 150, "#e8dec8"), 1000, 640, 1.0) + samovar(1000, 650, .7) + cup(920, 650) + cup(1080, 650)
    b += rect(60, 180, 150, 470, "#4a2e1a", 6) + rect(76, 196, 54, 200, "#5a3a22") + rect(140, 196, 54, 200, "#5a3a22") + rect(76, 410, 54, 220, "#5a3a22") + rect(140, 410, 54, 220, "#5a3a22") + circ(190, 420, 8, "#c8a050")
    b += zakhary(740, 800, 1.65, 1, arm=[(-30, 60), (-34, 120)], arm2=[(-26, 60), (-20, 120)])
    # kids underfoot
    b += child(560, 840, 1.2, 1, "#9a6a6a", "#d8b060") + child(640, 860, 1.1, 1, "#6a8a9a", "#5a3a22") + child(910, 830, 1.1, -1, "#8a9a6a", "#e0b458")
    b += akhilla(1280, 850, 1.0, -1, arm=[(30, 50), (50, -30)], arm2=[(0, 50), (-10, 100)])
    b += rect(1160, 780, 12, 0, "#000")
    return b


# ---------------------------------------------------------------- 610
def street_danilka():
    b = sky("day") + hill(420, "#7a9068", 14, 16)
    for x, w_, wl, rf in ((40, 300, "#cdb88a", "#6a4a3a"), (1180, 340, "#b8a888", "#5a4a3a")):
        b += rect(x, 340, w_, 220, wl) + path(f"M{x-24} 346 L{x+60} 270 L{x+w_-60} 270 L{x+w_+24} 346 Z", rf) + rect(x + 40, 400, 56, 66, "#4a4a58") + rect(x + w_ - 100, 400, 56, 66, "#4a4a58")
    b += vgrad(0, 560, W, 340, "#cdbb90", "#8e7a54") + tufts(14, 600, 900, 18, "#7a8a50") + b6_fence_line(600, 380, 1160)
    b += tree(960, 600, 340, seed=11)
    s = 1.0
    b += townsman(520, 800, 1.0, 1, coat="#6a4a3a", beard=("#5a4a3a", 40))
    b += townsman(880, 800, 1.0, -1, coat="#3a4a5a")
    b += akhilla(700, 830, 1.1, 1, arm=[(70, 50), (150, 80)], arm2=[(-70, 50), (-150, 80)])
    b += danilka(1120, 830, 1.0, 1) 
    b += townswoman(1420, 850, .95, -1)
    return b


# ---------------------------------------------------------------- 612
def dwarfs_enter():
    b = drawing_room(False, 3)
    b += porokhontsev(330, 800, 1.0, 1, tilt=8, arm=[(36, 40), (70, 80)], arm2=[(-10, 60), (6, 110)])
    b += townswoman(190, 800, 1.0, 1, dress="#8a5a6a", arm=[(20, 40), (38, 30)]) + townswoman(110, 810, .9, 1, dress="#5a7a6a", arm=[(20, 40), (40, 30)])
    b += tuberozov(1320, 810, 1.0, -1, arm=[(30, 56), (50, 80)]) + zakhary(1180, 820, 1.2, -1) + akhilla(1450, 830, 0.9, -1)
    # the dwarf and his sister, a little cart-sized pair
    b += dwarf(780, 830, 1.75, -1, arm=[(26, 50), (44, 14)], arm2=[(-4, 60), (6, 110)])
    b += woman(940, 830, .64, -1, dress="#6a5a78", hair="#d8d8d0", style="bun", wide=1.1)
    b += ell(860, 840, 150, 16, "#00000030", )
    return b


# ---------------------------------------------------------------- 613
def dwarf_sister_table():
    b = wallroom("#9a8e70", "#8a7e60", lit=False, night=False, seed=5, rugcol="#5a2a3c", wx=1180)
    b += g(sofa(0, 0, 300, "#5a2e34"), 220, 710, 1.0)
    # seated pair behind the table
    b += dwarf(700, 735, 1.95, 1, sit=True, arm=[(30, 40), (44, 66)], arm2=[(10, 60), (24, 86)])
    b += woman(900, 735, .74, 1, dress="#6a5a78", hair="#d8d8d0", style="bun", sit=True)
    b += g(table(0, 0, 640, 150, "#f4efe2"), 800, 630, 1.0)
    b += plate(640, 640, "#b8602c", 1.0) + plate(840, 650, "#c89048", 1.0) + cup(740, 646) + cup(940, 650) + samovar(1030, 646, .9)
    b += townswoman(1220, 830, 1.0, -1, dress="#7a5a8a", arm=[(-20, 40), (-60, 60)]) + townswoman(450, 840, .95, 1, dress="#4a6a5a", arm=[(30, 40), (60, 60)])
    b += tuberozov(1380, 840, .95, -1) + porokhontsev(250, 850, .95, 1)
    return b


# ---------------------------------------------------------------- 614
def marfa_knitting():
    b = wall("#a89a6c", "#988a5c", "#4a3020", 650)
    b += window(1080, 110, 280, 340, ("#f0c898", "#f8e8c0"), rain=False, seed=9, curtain="#6a3040") + glow(1220, 300, 520, "#ffc873", .3)
    b += b6_icon_corner(260, 300, 1.1)
    b += rug(760, 800, 700, "#6a3a2c")
    # armchair
    b += rect(520, 360, 40, 400, "#4a2a1a", 8) + rect(500, 640, 360, 40, "#5a3a22", 8) + rect(500, 680, 22, 100, "#4a2a1a") + rect(838, 680, 22, 100, "#4a2a1a")
    b += marfa(650, 800, 1.0, 1, sit=True, arm=[(40, 50), (80, 80)], arm2=[(24, 60), (66, 90)])
    b += b6_needles(726, 704, 790, 700, "#c04a52")
    # footstool and little Nikolai knitting a stocking, facing right
    b += rect(880, 770, 100, 50, "#7a2a34", 8) + rect(890, 810, 14, 30, "#3a2616") + rect(956, 810, 14, 30, "#3a2616")
    b += dwarf(925, 780, 2.0, -1, sit=True, arm=[(30, 40), (46, 66)], arm2=[(10, 60), (26, 86)])
    b += woman(260, 850, .62, 1, dress="#7a6a58", hair="#d0d0c8", style="bun", sit=False, wide=1.1)
    b += ell(480, 828, 20, 14, "#c04a52") + circ(460, 836, 12, "#e8d8b0")
    return b


# ---------------------------------------------------------------- 616
def rubles_porch():
    b = sky("day") + hill(400, "#7a9468", 15, 18) + grass(500, seed=15)
    b += rect(0, 120, 760, 560, "#efe7d2") + rect(0, 120, 760, 30, "#d8cba8") + path("M-20 130 L120 20 L640 20 L780 130 Z", "#5a6a8a") + rect(280, 310, 190, 370, "#6a4a2a", 90) + rect(310, 340, 130, 340, "#4a2e1a", 70)
    b += circ(375, 220, 38, "#e8c870") + line(375, 140, 375, 20, "#c89a42", 8) + line(345, 80, 405, 80, "#c89a42", 8)
    b += rect(0, 660, 800, 30, "#b8ab8a") + rect(0, 690, 900, 24, "#a09474") + rect(0, 714, 1000, 24, "#8e8264")
    b += tree(1450, 640, 440, seed=17) + tree(1250, 600, 360, seed=19) + path("M900 740 L1100 560 L1200 560 L1500 H L700 H Z".replace("H", "900"), "#d4c49a", e=op(.9))
    # Marfa on the top step
    b += marfa(520, 662, 1.0, 1, arm=[(20, 50), (60, 90)], arm2=[(20, 50), (50, 70)])
    b += g(path("M0 -10 Q16 -30 32 -10 Q16 6 0 -10 Z", "#c04a52") + circ(16, -10, 4, "#e8c850"), 590, 590, 1.0)
    # Nikolai holding out a silver ruble to his father
    b += dwarf(880, 840, 1.8, 1, arm=[(30, 50), (80, 70)], arm2=[(-4, 60), (6, 112)])
    b += circ(1010, 770, 9, "#e8e8f0")
    b += peasant(1100, 850, 1.0, -1, coat="#6a5a44", arm=[(-30, 44), (-60, 70)]) + peasantwoman(1240, 860, 1.0, -1, arm=[(0, 40), (-20, 10)]) + man(1380, 870, 1.05, -1, coat="#4a4a3a", hair="#3a2a1a", style="short", moust="#3a2a1a")
    b += child(1160, 880, .95, -1, "#8a6a4a", "#8a6a3a") + child(1300, 890, .85, -1, "#6a6a5a", "#d8b060") + woman(700, 880, .62, 1, dress="#7a6a58", hair="#d0d0c8", style="bun", wide=1.1)
    return b


# ---------------------------------------------------------------- 618
def reading_letters():
    b = wall("#8e8058", "#7e7048", "#3a2418", 650)
    b += window(1100, 110, 260, 340, ("#101430", "#2a2c58"), rain=False, seed=4, curtain="#6a3040", garden=False)
    b += glow(560, 420, 640, "#ffc873", .36) + b6_icon_corner(300, 280, 1.0)
    b += rug(700, 810, 720, "#5a2a3a")
    b += g(table(0, 0, 220, 130, "#7a5a3a"), 1000, 640, 1.0) + lamp(1000, 636, .9, "#c8603c")
    b += rect(430, 340, 38, 380, "#4a2a1a", 8) + rect(420, 650, 320, 38, "#5a3a22", 8) + rect(420, 690, 22, 100, "#4a2a1a") + rect(718, 690, 22, 100, "#4a2a1a")
    b += marfa(590, 800, 1.0, 1, sit=True, arm=[(50, 40), (100, 20)], arm2=[(30, 70), (86, 52)])
    b += b6_paper(706, 704, 90, 100, -12)
    b += dwarf(860, 820, 2.1, -1, arm=[(30, 54), (48, 80)], arm2=[(10, 64), (28, 96)])
    b += b6_needles(840, 700, 880, 700, "#4a7ac0")
    b += woman(270, 860, .66, 1, dress="#7a6a58", hair="#d0d0c8", style="bun", wide=1.1)
    return b


# ---------------------------------------------------------------- 620
def ladies_plead():
    b = drawing_room(False, 4)
    b += dwarf(780, 810, 1.7, 1, arm=[(30, 40), (36, 14)], arm2=[(-4, 60), (6, 112)])
    b += townswoman(620, 830, 1.0, 1, dress="#7a5a8a", tilt=10, arm=[(24, 40), (50, 20)]) + townswoman(960, 830, 1.0, -1, dress="#6a8a6a", tilt=10, arm=[(24, 40), (50, 20)])
    b += townswoman(500, 850, .95, 1, dress="#8a5a5a", arm=[(20, 50), (40, 70)]) + townswoman(1080, 850, .95, -1, dress="#5a6a8a", arm=[(20, 50), (40, 70)])
    b += akhilla(1280, 1090, 1.0, -1, arm=[(40, -20), (60, -80)], arm2=[(10, -20), (30, -90)])
    b += porokhontsev(300, 850, .95, 1) + tuberozov(1450, 840, .9, -1)
    return b


# ---------------------------------------------------------------- the picture list
if H is not None:
    _NP = [("II.1", 1, "605_morning_after", H.morning_after), ("II.1", 27, "607_tea_table", H.tea_table), ("II.2", 1, "611_captain_house_hill", H.captain_house_hill),
           ("II.3", 28, "615_name_day_church", H.name_day_church), ("II.3", 31, "617_three_carts", H.three_carts), ("II.3", 43, "619_empty_knitting_room", H.empty_knitting_room)]
else:
    _NP = []
_P = {"601_shed_bones": ("I.16", 1, shed_bones), "602_trough_parade": ("I.16", 12, trough_parade), "603_akhilla_meets_teacher": ("I.17", 1, akhilla_meets_teacher),
      "604_boulder": ("I.17", 10, boulder), "606_akhilla_drags_danilka": ("II.1", 13, akhilla_drags_danilka), "608_pipes_and_canary": ("II.1", 50, pipes_and_canary),
      "609_zakhary_house": ("II.1", 60, zakhary_house), "610_street_danilka": ("II.1", 83, street_danilka), "612_dwarfs_enter": ("II.2", 8, dwarfs_enter),
      "613_dwarf_sister_table": ("II.2", 27, dwarf_sister_table), "614_marfa_knitting": ("II.3", 1, marfa_knitting), "616_rubles_porch": ("II.3", 30, rubles_porch),
      "618_reading_letters": ("II.3", 37, reading_letters), "620_ladies_plead": ("II.3", 60, ladies_plead)}
_ORDER = ["I.16", "I.17", "II.1", "II.2", "II.3"]
SCENES_6 = sorted([(p, q, n, f) for n, (p, q, f) in _P.items()] + _NP, key=lambda t: (_ORDER.index(t[0]), t[1]))

PART_ART_6 = {"I.16": "602_trough_parade", "I.17": "604_boulder", "II.1": "606_akhilla_drags_danilka", "II.2": "612_dwarfs_enter", "II.3": "614_marfa_knitting"}

FIGURES_6 = [
    {"part": "I.16", "after": 13, "art": "602_trough_parade", "caption": "The teacher marches past the porch with the trough of bones on his head.", "caption_ru": "Учитель шествует мимо крыльца с ночвами, полными костей."},
    {"part": "I.17", "after": 11, "art": "604_boulder", "caption": "\"Drop it!\" Tuberozov stops the deacon's stone.", "caption_ru": "«Брось!» Туберозов останавливает дьякона с камнем."},
    {"part": "II.1", "after": 14, "art": "606_akhilla_drags_danilka", "caption": "Akhilla hauls the sceptic Danilka to the archpriest.", "caption_ru": "Ахилла тащит вольнодумца Данилку к протопопу."},
    {"part": "II.1", "after": 58, "art": "608_pipes_and_canary", "caption": "\"I do not smoke with the shop clerks!\"", "caption_ru": "«А не с приказчиками же-с я ее у лавок курю!»"},
    {"part": "II.2", "after": 12, "art": "612_dwarfs_enter", "caption": "The dwarfs of the Plodomasov house arrive for the name-day.", "caption_ru": "Плодомасовские карлики приехали на именины."},
    {"part": "II.3", "after": 12, "art": "614_marfa_knitting", "caption": "Little Nikolai knits at the feet of Marfa Andrevna.", "caption_ru": "Карлик Николай вяжет у ног Марфы Андревны."},
    {"part": "II.3", "after": 44, "art": "618_reading_letters", "caption": "Marfa Andrevna reads her son's letter aloud.", "caption_ru": "Марфа Андревна читает вслух письмо сына."},
]

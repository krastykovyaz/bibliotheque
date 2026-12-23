#!/usr/bin/env python3
"""On the Eve, block 2: chapters VI-X."""
from eve_common import *


# ------------------------------------------------------------------ helpers (b2_)
def b2_cat(x, y, s=1.0, flip=1, col="#c8a070"):
    b = ell(0, -26, 36, 22, col) + circ(36, -42, 16, col) + path("M26 -54 L28 -74 L38 -58 Z M42 -58 L50 -72 L52 -52 Z", col) + path("M-34 -30 C-70 -50 -64 -80 -50 -86", "none", col, 9)
    b += circ(40, -44, 2.4, INK) + rect(-24, -12, 10, 12, col) + rect(18, -12, 10, 12, col)
    return g(b, x, y, s, flip)


def b2_dog(x, y, s=1.0, flip=1, col="#7a5a3a"):
    b = ell(0, -48, 52, 26, col) + ell(60, -76, 22, 18, col) + path("M70 -92 L84 -112 L84 -86 Z", "#4a3220") + ell(80, -70, 11, 8, "#2a1c14")
    b += "".join(rect(dx, -42, 12, 42, col) for dx in (-40, -22, 28, 44)) + path("M-50 -60 C-76 -76 -78 -96 -70 -104", "none", col, 9) + circ(66, -80, 2.6, INK)
    return g(b, x, y, s, flip)


def b2_goat(x, y, s=1.0, flip=1):
    b = ell(0, -62, 54, 28, "#18161a") + ell(66, -96, 20, 17, "#18161a") + path("M70 -80 C80 -60 84 -54 74 -48 C70 -60 64 -70 62 -80 Z", "#26242a")
    b += "".join(rect(dx, -50, 9, 50, "#18161a") for dx in (-40, -24, 26, 42)) + path("M-52 -76 L-62 -90 L-46 -84 Z", "#18161a") + circ(74, -100, 2.5, "#e8d890") + path("M62 -110 L56 -134 M70 -112 L72 -134", "none", "#18161a", 4)
    return g(b, x, y, s, flip)


def b2_bird(x, y, s=1.0, flip=1, col="#7a5a3a"):
    b = path("M0 0 C14 -16 36 -14 50 0 C36 -6 14 -4 0 0 Z", col) + path("M10 -4 C0 -30 -20 -40 -34 -44 C-14 -30 -4 -16 4 -4 Z", col) + path("M30 -8 C40 -34 60 -44 76 -46 C60 -30 52 -16 44 -4 Z", col) + circ(50, -4, 7, col)
    return g(b, x, y, s, flip)


def b2_cage(x, y, s=1.0, open_=True):
    b = line(0, 0, 0, -60, "#3a2a1c", 4) + path("M-40 60 C-44 0 44 0 40 60 Z", "none", GOLD, 5)
    b += "".join(path(f"M{dx} 60 C{dx*1.3:.0f} 20 {dx*.8:.0f} 6 0 -2", "none", GOLD, 3) for dx in (-38, -22, 22, 38)) + ell(0, 62, 44, 8, "#8a6a30") + circ(0, -62, 8, GOLD)
    if open_:
        b += path("M22 24 L50 14 L50 60 L26 60 Z", "#00000000", "#ffffff", 0)
    return g(b, x, y, s)


def b2_bench(x, y, s=1.0, w=240, col="#5a3a24"):
    return g(rect(-w / 2, -92, w, 16, col, 4) + rect(-w / 2, -150, w, 12, col, 4) + rect(-w / 2 + 10, -138, 10, 46, col) + rect(w / 2 - 20, -138, 10, 46, col)
             + rect(-w / 2 + 10, -76, 12, 76, col) + rect(w / 2 - 22, -76, 12, 76, col), x, y, s)


def b2_door(x, y, w=170, h=420, col="#4a3024", frame_="#2a1a14"):
    return rect(x - 14, y - h - 14, w + 28, h + 14, frame_, 4) + rect(x, y - h, w, h, col, 3) + rect(x + 16, y - h + 20, w - 32, h * .4, "#00000030", 3) + rect(x + 16, y - h * .5, w - 32, h * .42, "#00000030", 3) + circ(x + w - 18, y - h * .46, 8, GOLD)


def b2_coins(x, y, n=5, s=1.0):
    b = ""
    for i in range(n):
        for j in range(3 + (i % 3)):
            b += ell(i * 46, -j * 9, 20, 6, "#d8dce4") + ell(i * 46, -j * 9 - 3, 20, 5, "#f0f2f6")
    return g(b, x, y, s)


def b2_book(x, y, w=110, h=18, col="#6a2a2a", rot=0):
    return f'<g transform="translate({x} {y}) rotate({rot})">' + rect(-w / 2, -h, w, h, col, 3) + rect(-w / 2 + 6, -h + 3, w - 12, h - 6, "#efe6d2") + "</g>"


def b2_glass(x, y, s=1.0):
    return g(path("M-12 -34 L12 -34 L8 0 L-8 0 Z", "#dfe8f0", e=op(.85)) + rect(-12, -22, 24, 6, "#f0f4f8", 0, op(.9)) + rect(-8, 0, 16, 4, "#dfe8f0"), x, y, s)


def b2_smoke(x, y, n=5, s=1.0):
    return "".join(circ(x + i * 14 * s + (i % 2) * 6, y - i * 26 * s, (10 + i * 4) * s, "#dcd8d0", op(f"{.5 - i * .07:.2f}")) for i in range(n))


def b2_shawl(x, y, s=1.0):
    return g(path("M-34 0 C-44 -40 -20 -70 0 -70 C20 -70 44 -40 34 0 Z", "#c0503a") + "".join(rect(-30 + i * 12, -64 + (i % 3) * 18, 10, 20, ["#3a6a9a", "#e0b840", "#4a8a5a"][i % 3], 0, op(.85)) for i in range(5)), x, y, s)


def b2_curtain_dark():
    return rect(0, 0, W, H, "#0a0610", 0, op(.0))


def b2_window_dusk(x, y, w, h, curtain="#6e2a34"):
    return window(x, y, w, h, ("#4a5890", "#e8a870"), rain=False, seed=4, curtain=curtain)


def b2_uvar_chair(x, y, s=1.0, flip=1, **k):
    return uvar(x, y, s, flip, sit=True, seat="#4a2e1c", **k)


# ------------------------------------------------------------------ VI
def b2_window_evening():
    b = wall("#8a7e66", "#7a6e56", "#3a251c", 640) + b2_window_dusk(980, 110, 380, 440, "#5a2e44")
    b += rect(80, 200, 6, 0, "#000") + frame(160, 170, 210, 160, "#5a4a60") + frame(430, 190, 150, 120, "#4a5a50") + rug(700, 840, 640, "#4a2a3c")
    b += bed(330, 700, 1.1, "#7a5a8a") + glow(1170, 330, 520, "#f0b070", .3)
    b += elena(1030, 835, 1.55, 1, sit=True, seat="#4a2e1c", arm=[(40, 58), (44, -4)], arm2=[(30, 62), (40, 12)])
    b += rect(1180, 720, 140, 16, "#4a2e1c") + rect(1240, 736, 16, 110, "#4a2e1c") + candle(1250, 720, .8)
    return b


def b2_fly_web():
    b = terrace_bg("day", 12)
    cx, cy = 1130, 410
    b += "".join(line(cx, cy, cx + 160 * math.cos(a * .785), cy + 120 * math.sin(a * .785), "#f2f2f2", 2, op(.8)) for a in range(8))
    b += "".join(path(f"M{cx+r*math.cos(a*.785):.0f} {cy+r*.75*math.sin(a*.785):.0f} " + " ".join(f"L{cx+r*math.cos((a+k)*.785):.0f} {cy+r*.75*math.sin((a+k)*.785):.0f}" for k in (1,)), "none", "#f2f2f2", 2, op(.7)) for r in (40, 80, 120, 160) for a in range(8))
    b += ell(cx + 26, cy + 12, 10, 14, "#2a2420") + ell(cx - 30, cy - 20, 8, 5, "#4a4a58") + line(cx - 38, cy - 22, cx - 24, cy - 14, "#e8e8f0", 3)
    b += nikolai(360, 800, 1.5, 1, arm=[(70, 34), (120, 6)], arm2=[(-20, 60), (-8, 110)])
    b += child(850, 830, 2.0, 1, col="#aab6c8", hair="#4a2e20", arm=[(40, 20), (60, -60)])
    b += b2_cat(1250, 850, 1.5, -1) + b2_dog(1420, 860, 1.5, -1)
    return b


def b2_katya():
    b = garden_alley("dusk", 14)
    b += rect(0, 640, W, 22, "#6a5236") + "".join(rect(x, 560, 14, 90, "#6a5236") for x in range(0, W, 60)) + rect(0, 590, W, 10, "#6a5236") + rect(0, 620, W, 10, "#6a5236")
    b += rect(560, 540, 14, 110, "#3a2a1c") + rect(760, 540, 14, 110, "#3a2a1c")
    b += anna(1330, 780, 1.15, -1, arm=[(30, 40), (60, 30)])
    b += child(780, 880, 2.0, -1, col="#aab6c8", hair="#4a2e20", arm=[(40, 40), (74, 70)])
    b += child(430, 880, 2.0, 1, col="#6a5a48", hair="#5a4a3a", arm=[(30, 60), (40, 100)])
    b += ell(380, 842, 40, 22, "#8a7a5a") + rect(360, 800, 34, 24, "#8a7a5a", 3)
    return b


def b2_garden_years():
    b = garden_alley("dusk", 18, bench=False)
    b += b2_bench(300, 840, 1.5, 260) + tree(1380, 880, 700, seed=33, leaf=("#3a5a30", "#4a6a38", "#2a4a28"))
    b += line(1280, 330, 1280, 420, "#3a2a1c", 4) + b2_cage(1280, 440, 1.6) + b2_bird(1100, 220, 1.5, -1, "#8a6a3a")
    b += elena(900, 860, 1.6, 1, arm=[(30, 40), (44, 6)], arm2=[(30, 40), (60, -30)], tilt=-6)
    return b


def b2_night_weep():
    b = wall("#4a4258", "#3e364a", "#2a1c18", 640) + window(900, 80, 420, 420, ("#0a0c28", "#2a2c58"), rain=False, curtain="#4a2a44", garden=False)
    b += spots(7, 18, 100, 420, ["#f4efe0"], 2, 4)
    b += moon(1150, 190, 36, .9) + rect(900, 80, 420, 420, "#0a0c28", 0, op(.0))
    b += bed(560, 840, 1.9, "#7a5a8a") + rug(1100, 860, 520, "#3a2a3c")
    b += elena(930, 860, 1.5, -1, sit=True, arm=[(50, 48), (90, 74)], arm2=[(50, 40), (88, 66)], tilt=28)
    b += glow(1100, 300, 480, "#7a8ac0", .22)
    return b


# ------------------------------------------------------------------ VII
def b2_courtyard():
    b = vgrad(0, 0, W, 900, "#9aa0a6", "#c8c8c0")
    b += rect(0, 0, 560, 820, "#a89c88") + rect(1060, 0, 540, 820, "#9a8e7c")
    for x0, wd in ((0, 560), (1060, 540)):
        b += "".join(rect(x0 + 30 + (i % 3) * 170, 60 + (i // 3) * 170, 100, 120, "#4a4650") + line(x0 + 80 + (i % 3) * 170, 60 + (i // 3) * 170, x0 + 80 + (i % 3) * 170, 180 + (i // 3) * 170, "#a89c88", 4) for i in range(12))
    b += rect(560, 120, 500, 560, "#8e826e") + rect(700, 180, 220, 150, "#4a4650") + rect(850, 215, 70, 40, "#3a3640")
    b += head(885, 260, "#4a3a2a", "short", ("#8a7a68", 24)) + rect(836, 280, 100, 60, "#7a6a5a")
    b += rect(0, 680, W, 220, "#7a6e58") + tufts(5, 700, 900, 30, "#7a8a58")
    b += ell(380, 760, 190, 64, "#4a3a28") + b2_goat(400, 745, 1.3, -1)
    b += g(rect(-26, -140, 52, 140, "#4a3a2a", 6) + rect(-30, -150, 60, 14, "#3a2a1c"), 1010, 700, 1.0)
    b += bersenev(740, 850, 1.45, 1, arm=[(30, 40), (46, 6)])
    b += peasantwoman(1170, 830, 1.35, -1, dress="#5a5058", arm=[(40, 36), (90, 16)])
    return b


def b2_green_room(lit=False, alt=False):
    b = wall("#3a5a46", "#32503e", "#2a1c14", 640)
    for wx in ((200, 560, 920) if not alt else (150, 520, 1150)):
        b += rect(wx - 8, 120, 196, 276, "#2a1a14") + vgrad(wx, 130, 180, 256, "#aebcc8", "#dce0dc") + line(wx + 90, 130, wx + 90, 386, "#2a1a14", 8) + line(wx, 258, wx + 180, 258, "#2a1a14", 8)
    b += rect(1250, 440, 300, 110, "#5a4a30", 6) + rect(1250, 550, 12, 90, "#3a2a18") + rect(1538, 550, 12, 90, "#3a2a18") + rect(1262, 450, 276, 40, "#c8c0b0", 0, op(.8))
    b += b2_cage(1100, 150, 1.0, False) + g(rect(0, -10, 440, 24, "#2a1c12"), 100, 720, 1.0)
    b += b2_book(250, 780, 110, 20, "#6a2a2a") + b2_book(260, 760, 100, 18, "#2a4a5a", 3) + b2_book(580, 860, 120, 20, "#8a6a2a", -4)
    b += rug(760, 850, 520, "#4a2a30")
    return b


def b2_insarov_room():
    b = b2_green_room()
    b += rect(430, 640, 360, 24, "#6a4a2c") + rect(450, 664, 18, 100, "#4a3020") + rect(750, 664, 18, 100, "#4a3020") + b2_book(520, 640, 100, 18, "#2a4a5a") + b2_book(640, 640, 90, 16, "#6a2a2a", 2)
    b += insarov(560, 760, 1.5, 1, sit=True, arm=[(30, 40), (60, 40)], arm2=[(10, 60), (40, 100)])
    b += rect(930, 600, 400, 36, "#3a2a1c", 8) + rect(940, 636, 20, 100, "#3a2a1c") + rect(1290, 636, 20, 100, "#3a2a1c")
    b += bersenev(1160, 850, 1.45, -1, sit=True, seat="#3a2a1c", arm=[(30, 40), (60, 20)])
    return b


def b2_pipe_room():
    b = b2_green_room(alt=True)
    b += rect(300, 560, 520, 28, "#5a4028") + rect(320, 588, 22, 150, "#4a3020") + rect(770, 588, 22, 150, "#4a3020") + b2_book(450, 560, 100, 16, "#2a4a5a") + b2_book(600, 560, 90, 14, "#8a6a2a", 2)
    b += insarov(560, 850, 1.6, 1, sit=True, seat="#3a2a1c", arm=[(30, 40), (70, 40)], arm2=[(10, 60), (30, 90)])
    b += bersenev(1080, 880, 1.5, -1, arm=[(30, 20), (24, -20)], arm2=[(0, 60), (-6, 112)])
    b += b2_smoke(1050, 440, 6, 1.3)
    return b


def b2_pacing():
    b = b2_green_room()
    b += rect(480, 620, 520, 28, "#5a4028") + rect(500, 648, 22, 130, "#4a3020") + rect(960, 648, 22, 130, "#4a3020")
    b += b2_coins(560, 620, 5, 1.2) + b2_book(900, 620, 90, 14, "#2a4a5a") + lamp(820, 620, .7, "#c8603c", halo=False)
    b += insarov(1130, 880, 1.7, -1, arm=[(10, 70), (-40, 98)], arm2=[(-20, 66), (-60, 94)])
    b += bersenev(330, 870, 1.45, 1, sit=True, seat="#3a2a1c", arm=[(30, 50), (50, 30)])
    return b


def b2_landlord():
    b = b2_green_room(alt=True)
    b += b2_door(1060, 780, 230, 560, "#5a4030") + rect(1080, 220, 190, 560, "#1a1210")
    b += peasant(1200, 860, 1.55, -1, coat="#5a6a7a", arm=[(30, 40), (60, 6)])
    b += child(1400, 860, 2.0, -1, col="#c0503a", hair="#c0503a")
    b += peasantwoman(1500, 800, 1.25, -1, dress="#5a4a58", wide=1.25, hair="#8a6a7a")
    b += insarov(520, 860, 1.6, 1, arm=[(40, 40), (70, 30)])
    return b


# ------------------------------------------------------------------ VIII
def b2_door_room(v=0):
    cols = [("#9a8e70", "#8a7e60"), ("#7a8a78", "#6a7a68"), ("#8a7a6a", "#7a6a5a")][v]
    b = wall(cols[0], cols[1], "#3a251c", 640) + rug(780, 840, 720, ["#5a2a3c", "#4a3a2a", "#2a3a4a"][v])
    b += glow(800, 400, 700, "#ffc873", .3)
    return b


def b2_drawing_anna():
    b = b2_door_room(0) + window(1140, 110, 300, 380, ("#2a2c58", "#7a6a8a"), rain=False, curtain="#6a3040", garden=False)
    b += frame(150, 160, 210, 160, "#5a4a60") + g(piano(0, 0, .9), 460, 650, 1.0) + lamp(1000, 680, .8, "#e0a04a")
    b += rect(940, 680, 180, 14, "#5a4028") + rect(1000, 694, 16, 60, "#5a4028")
    b += uvar(1330, 860, 1.5, -1, sit=True, seat="#4a2e1c", arm=[(30, 60), (60, 30)], arm2=[(40, 50), (70, 20)])
    b += anna(840, 880, 1.45, 1, sit=True, seat="#4a2e1c", arm=[(20, 50), (46, 10)], arm2=[(30, 56), (50, 20)], tilt=6)
    b += nikolai(300, 880, 1.5, 1, arm=[(0, 70), (-16, 90)], arm2=[(0, 70), (-6, 88)])
    return b


def b2_page_bell():
    b = b2_door_room(1) + b2_door(1220, 780, 220, 500, "#4a3024")
    b += frame(180, 160, 220, 170, "#5a4a60") + frame(500, 200, 140, 110, "#4a5a50") + line(430, 0, 430, 480, "#8a2a2a", 6) + circ(430, 490, 14, GOLD) + g(table(0, 0, 260, 120, "#7a5a3a"), 800, 690, 1.0) + lamp(800, 676, .8, "#e0a04a")
    b += anna(560, 870, 1.5, 1, arm=[(30, 40), (60, -80)], arm2=[(30, 60), (50, 40)])
    b += page(1230, 880, 2.1, -1)
    b += nikolai(900, 880, 1.45, 1, arm=[(10, 56), (50, 60)], arm2=[(-10, 70), (-10, 100)], tilt=-4)
    return b


def b2_shubin_enters():
    b = b2_door_room(2) + b2_door(120, 780, 200, 520, "#4a3024")
    b += frame(560, 160, 220, 170, "#5a4a60") + window(1180, 120, 260, 340, ("#2a2c58", "#7a6a8a"), rain=False, curtain="#6a3040", garden=False)
    b += g(table(0, 0, 300, 140, "#7a5a3a"), 1050, 700, 1.0)
    b += shubin(520, 880, 1.55, 1, arm=[(30, 56), (40, 100)], arm2=[(0, 70), (20, 106)])
    b += anna(980, 880, 1.45, -1, arm=[(-30, 40), (-60, 0)], arm2=[(0, 60), (10, 100)])
    b += nikolai(1380, 880, 1.45, -1, arm=[(20, 60), (50, 90)], arm2=[(10, 70), (20, 100)])
    return b


def b2_shubin_uvar():
    b = b2_door_room(1) + window(150, 120, 340, 400, ("#2a2c58", "#8a7a8a"), rain=False, curtain="#6a3040", garden=False)
    b += frame(1200, 170, 220, 160, "#5a4a60") + g(rect(-20, -90, 40, 90, "#6a3a2a", 4) + rect(-60, -200, 120, 120, "#4a6a3a", 0, op(.0)) + "".join(ell(dx, -150 + dy, 40, 20, "#3e6a38") for dx, dy in ((-30, 0), (28, -20), (0, -60), (-24, -90))), 90, 780, 1.4)
    b += uvar(1050, 880, 1.8, -1, sit=True, seat="#4a2e1c", arm=[(40, 50), (80, 30)], arm2=[(30, 46), (60, 20)])
    b += shubin(500, 880, 1.7, 1, arm=[(50, 20), (90, 70)], arm2=[(30, 30), (90, 76)])
    return b


def b2_vodka():
    b = b2_door_room(0) + window(160, 130, 320, 380, ("#2a2c58", "#7a6a8a"), rain=False, curtain="#6a3040", garden=False) + lamp(1240, 700, .8, "#e0a04a")
    b += frame(640, 170, 200, 150, "#5a4a60") + g(table(0, 0, 300, 140, "#7a5a3a"), 1240, 710, 1.0)
    b += ell(1230, 700, 70, 14, "#dfe3ea") + ell(1210, 692, 22, 8, "#b8602c") + g(rect(-10, -64, 20, 64, "#2a3a2a", 4) + rect(-6, -86, 12, 26, "#2a3a2a"), 1300, 702, 1.0)
    b += uvar(760, 880, 1.8, 1, sit=True, seat="#4a2e1c", arm=[(50, 60), (80, -10)], arm2=[(40, 50), (70, 20)])
    b += b2_glass(870, 540, 1.6)
    b += rect(280, 800, 140, 40, "#6a5a3a", 14) + page(340, 842, 1.7, 1)
    return b


# ------------------------------------------------------------------ IX
def b2_note():
    b = study(False, 8) + glow(840, 420, 500, "#ffc873", .15)
    b += g(rect(-60, -10, 120, 14, "#efe6d2", 2) + rect(-60, -10, 120, 6, "#c8a050"), 780, 640, 1.0) + b2_book(900, 640, 90, 16, "#6a2a2a")
    b += shubin(780, 880, 1.7, 1, sit=True, seat="#4a2e1c", arm=[(40, 60), (70, 24)], arm2=[(20, 60), (40, 34)])
    b += footman(1220, 880, 1.5, -1, arm=[(40, 60), (70, 30)]) + g(path("M-30 0 L30 0 L0 -50 Z", "#efe6d2") + circ(0, -20, 8, "#8a2a2a"), 1100, 560, 1.0)
    return b


def b2_alley_walk():
    b = garden_alley("day", 21)
    b += elena(780, 860, 1.5, 1, arm=[(10, 70), (20, 110)], arm2=[(-10, 66), (0, 108)])
    b += shubin(440, 880, 1.65, 1, arm=[(30, 50), (40, 100)], arm2=[(10, 66), (30, 100)])
    return b


def b2_handshake():
    b = garden_alley("day", 24, bench=False)
    b += b2_bench(1330, 700, 1.0, 220)
    b += shubin(640, 880, 1.75, 1, arm=[(60, 50), (130, 60)], arm2=[(0, 70), (20, 100)])
    b += elena(1000, 880, 1.65, -1, arm=[(-50, 60), (-110, 70)], arm2=[(-5, 66), (-4, 106)])
    return b


def b2_bench_scene():
    b = garden_alley("dusk", 26)
    b += b2_bench(560, 800, 1.7, 300)
    b += shubin(540, 840, 1.55, 1, sit=True, arm=[(30, 40), (60, 20)], arm2=[(20, 50), (40, 30)], tilt=14)
    b += elena(1010, 880, 1.65, -1, arm=[(0, 70), (14, 108)], arm2=[(-10, 70), (-6, 104)])
    return b


def b2_road_meet():
    b = sky("dusk") + hill(500, "#6a7a5a", 31, 22) + grass(540, ("#6a8a48", "#3e5a30"), 32)
    b += path("M690 540 L900 540 L1500 900 L100 900 Z", "#cdb98e") + tree(160, 700, 520, seed=40) + tree(1450, 720, 560, seed=41) + tree(380, 600, 360, seed=42)
    b += house(1120, 560, .55, "#e8dcc0", "#6a4a3a") + fence(1000, 1300, 580)
    b += shubin(500, 880, 1.75, 1, arm=[(70, 20), (100, -60)], arm2=[(40, 40), (80, 70)])
    b += bersenev(1020, 860, 1.5, -1, arm=[(10, 70), (10, 112)], arm2=[(10, 66), (0, 108)], tilt=8)
    return b


# ------------------------------------------------------------------ X
def b2_conv_room(night=False):
    b = wallroom("#9a8e70", "#8a7e60", lit=False, night=night, seed=5, rugcol="#5a2a3c", wx=1160)
    b += g(piano(0, 0, .9), 180, 650, 1.0) + lamp(700, 650, .7, "#e0a04a", halo=False) + g(table(0, 0, 260, 120, "#7a5a3a"), 700, 690, 1.0)
    return b


def b2_conv():
    b = b2_conv_room()
    b += elena(540, 880, 1.6, 1, sit=True, seat="#5a2e34", arm=[(30, 40), (60, 20)], arm2=[(10, 60), (30, 90)], tilt=4)
    b += bersenev(1120, 880, 1.5, -1, sit=True, seat="#3a2a1c", arm=[(-30, 40), (-70, 10)], arm2=[(-10, 60), (-20, 96)])
    return b


def b2_father_school():
    b = wall("#8a8070", "#7a7060", "#3a3028", 660) + rect(0, 0, W, 660, "#8a8070", 0, op(.4))
    b += "".join(rect(120 + i * 360, 100, 150, 330, "#4a4650") + vgrad(130 + i * 360, 110, 130, 310, "#aebcc8", "#dce0dc") + line(195 + i * 360, 110, 195 + i * 360, 420, "#2a2a30", 8) for i in range(4))
    b += rect(60, 700, 480, 20, "#4a3420") + rect(80, 720, 16, 90, "#4a3420") + rect(500, 720, 16, 90, "#4a3420")
    b += "".join(kid(150 + i * 110, 700, 1.0, 1, col=["#4a6a9a", "#6a4a4a", "#4a6a5a"][i % 3]) for i in range(3))
    b += man(900, 880, 1.6, 1, coat="#7a7a80", hair="#d8d8d0", style="short", wide=.8, tall=1.1, arm=[(30, 60), (60, 30)], arm2=[(10, 70), (30, 40)])
    b += b2_book(1010, 690, 90, 16, "#6a2a2a") + b2_book(1020, 672, 80, 14, "#2a4a5a", 3)
    b += kid(1160, 880, 1.7, -1, col="#4a6a9a") + man(1420, 880, 1.5, -1, coat="#2a2a30", hair="#4a3a2a", style="short", wide=.9, arm=[(30, 60), (50, 90)], arm2=[(10, 70), (20, 100)], tilt=6)
    b += rect(0, 0, W, H, "#c8a060", 0, op(.14))
    return b


def b2_bulgaria():
    b = vgrad(0, 0, W, 600, "#e8a870", "#f6d890", "#f4e8c0")
    b += circ(1100, 300, 70, "#fdf0c8", op(.9)) + hill(320, "#6a6a80", 51, 40) + hill(420, "#586a60", 52, 34) + hill(520, "#4a6a48", 53, 24)
    b += rect(0, 560, W, 340, "#6a8a48") + tufts(55, 580, 900, 50, "#8aaa5a") + path("M500 640 C700 600 900 620 1100 600 L1500 900 L300 900 Z", "#c8b48a")
    for x, y, s in ((300, 620, 1.0), (520, 580, .8), (1300, 600, 1.1), (1480, 640, 1.0)):
        b += g(rect(-90, -110, 180, 110, "#efe6d2") + path("M-110 -108 L0 -190 L110 -108 Z", "#b8502c") + rect(-20, -60, 40, 60, "#6a4a30") + rect(50, -80, 28, 30, "#4a4650"), x, y, s)
    b += g(rect(-14, -260, 28, 260, "#efe6d2") + path("M-18 -260 L0 -330 L18 -260 Z", "#8a8a98"), 960, 600, 1.0)
    b += g(path("M0 0 C-30 -90 -20 -150 0 -190 C20 -150 30 -90 0 0 Z", "#2a4a30"), 140, 700, 1.2) + g(path("M0 0 C-30 -90 -20 -150 0 -190 C20 -150 30 -90 0 0 Z", "#2a4a30"), 1560, 720, 1.4)
    b += peasantwoman(760, 860, 1.5, 1, dress="#5a4a58", arm=[(30, 40), (70, 80)])
    b += child(960, 870, 2.0, 1, col="#6a5a48", hair="#14100e", arm=[(10, 70), (0, 100)])
    b += glow(960, 700, 360, "#ffd08a", .25)
    return b


def b2_elena_window():
    b = wall("#9a8e70", "#8a7e60", "#3a251c", 640) + window(560, 90, 520, 480, ("#7aa0c8", "#dce8dc"), rain=False, seed=9, curtain="#6a3040")
    b += rug(1000, 850, 600, "#5a2a3c") + glow(820, 340, 600, "#fff0c0", .18)
    b += elena(780, 880, 1.8, 1, arm=[(30, 56), (50, 20)], arm2=[(20, 70), (36, 108)], tilt=-5)
    b += bersenev(1330, 870, 1.35, -1, sit=True, seat="#3a2a1c", arm=[(-30, 40), (-60, 20)], arm2=[(-10, 60), (-16, 96)])
    return b


def b2_night_study():
    b = study(True, 6) + glow(840, 520, 500, "#ffc873", .2)
    b += g(rect(-80, -8, 160, 10, "#efe6d2", 2) + rect(-80, -26, 160, 18, "#6a2a2a"), 700, 640, 1.0) + lamp(980, 628, .8, "#3a8a5a")
    b += bersenev(840, 890, 1.7, 1, sit=True, seat="#4a2e1c", arm=[(30, 60), (60, 24)], arm2=[(10, 60), (40, 34)], tilt=12)
    return b


SCENES_2 = [
    ("VI", 1, "201_elena_window", b2_window_evening),
    ("VI", 2, "202_fly_and_spider", b2_fly_web),
    ("VI", 3, "203_beggar_girl", b2_katya),
    ("VI", 6, "204_empty_cage", b2_garden_years),
    ("VI", 7, "205_night_tears", b2_night_weep),
    ("VII", 1, "206_moscow_courtyard", b2_courtyard),
    ("VII", 2, "207_insarov_room", b2_insarov_room),
    ("VII", 12, "208_pipe_and_dacha", b2_pipe_room),
    ("VII", 23, "209_twenty_roubles", b2_pacing),
    ("VII", 34, "210_landlord", b2_landlord),
    ("VIII", 1, "211_drawing_room_tears", b2_drawing_anna),
    ("VIII", 7, "212_page_boy_summoned", b2_page_bell),
    ("VIII", 23, "213_shubin_apologises", b2_shubin_enters),
    ("VIII", 41, "214_uvar_and_shubin", b2_shubin_uvar),
    ("VIII", 58, "215_uvar_vodka", b2_vodka),
    ("IX", 1, "216_the_note", b2_note),
    ("IX", 3, "217_garden_walk", b2_alley_walk),
    ("IX", 17, "218_handshake", b2_handshake),
    ("IX", 28, "219_incurable_case", b2_bench_scene),
    ("IX", 34, "220_road_to_dacha", b2_road_meet),
    ("X", 1, "221_drawing_room_talk", b2_conv),
    ("X", 2, "222_bersenev_father", b2_father_school),
    ("X", 3, "221_drawing_room_talk", b2_conv),
    ("X", 14, "223_bulgarian_village", b2_bulgaria),
    ("X", 21, "224_elena_listens", b2_elena_window),
    ("X", 50, "225_hohenstaufen", b2_night_study),
]

PART_ART_2 = {"VI": "201_elena_window", "VII": "207_insarov_room", "VIII": "211_drawing_room_tears", "IX": "218_handshake", "X": "221_drawing_room_talk"}

FIGURES_2 = [
    {"part": "VI", "after": 2, "art": "202_fly_and_spider", "caption": "Lenochka frees the fly from the spider", "caption_ru": "Леночка спасает муху от паука"},
    {"part": "VII", "after": 12, "art": "208_pipe_and_dacha", "caption": "Bersenev offers Insarov a room at his dacha", "caption_ru": "Берсенев предлагает Инсарову комнату на даче"},
    {"part": "VIII", "after": 52, "art": "214_uvar_and_shubin", "caption": "Shubin teases Uvar Ivanovich", "caption_ru": "Шубин дразнит Увара Ивановича"},
    {"part": "IX", "after": 28, "art": "219_incurable_case", "caption": "“An incurable case,” says Shubin", "caption_ru": "«Неизлечимый случай», — говорит Шубин"},
    {"part": "X", "after": 20, "art": "223_bulgarian_village", "caption": "Insarov's country", "caption_ru": "Родина Инсарова"},
    {"part": "X", "after": 48, "art": "224_elena_listens", "caption": "“To free one's country!”", "caption_ru": "«Освободить свою землю!»"},
]

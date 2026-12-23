#!/usr/bin/env python3
"""Episode 06 of The Life of Arseniev: parts 2.XV - 2.XIX (the spring of youth, Nikolai's wedding, Anchen, Pisarev's death)."""
import os, json, sys, math
sys.dont_write_bytecode = True
import artlib
from artlib import *
from chars import *


# ------------------------------------------------------------------ own helpers
def stars(seed, n, y1=520, w=W):
    r = R(seed)
    return "".join(circ(r.uniform(0, w), r.uniform(0, y1), r.uniform(1, 2.6), "#fff6dc", op(f"{r.uniform(.4, 1):.2f}")) for _ in range(n))


def snowfall(seed, n, o=.8, w=W, h=H, long=0):
    r = R(seed)
    out = ""
    for _ in range(n):
        x, y = r.uniform(0, w), r.uniform(0, h)
        if long:
            out += line(x, y, x - long * r.uniform(.6, 1), y + long * .35, "#f4f8ff", r.uniform(2, 4), op(f"{r.uniform(.3, o):.2f}"))
        else:
            out += circ(x, y, r.uniform(1.5, 4), "#fff", op(f"{r.uniform(.4, o):.2f}"))
    return out


def bird(x, y, s=1.0, col="#f6f2ea"):
    return path(f"M{x-22*s:.0f} {y+6*s:.0f} Q{x-10*s:.0f} {y-14*s:.0f} {x:.0f} {y:.0f} Q{x+10*s:.0f} {y-14*s:.0f} {x+22*s:.0f} {y+6*s:.0f}", "none", col, max(2, 3 * s))


def swan(x, y, s=1.0):
    b = path("M-30 6 Q-6 -14 30 4 Q8 12 -30 6 Z", "#fbf8f0") + path("M30 4 Q44 -2 52 -10 L56 -8 L50 -2 Q44 6 36 8 Z", "#fbf8f0")
    b += path("M-26 4 Q-60 -34 -18 -26 Q-6 -16 -10 -4 Z", "#e8e4da") + path("M20 -2 Q60 -30 78 -14", "none", "#fbf8f0", 5) + circ(79, -14, 4, "#fbf8f0") + path("M82 -14 l10 3 l-9 2 z", "#d88a3a")
    return g(b, x, y, s)


def clouds(seed, n, y0, y1, col="#f4ece0", o=.8, sc=1.0):
    r = R(seed)
    out = ""
    for _ in range(n):
        x, y = r.uniform(0, W), r.uniform(y0, y1)
        for k in range(5):
            out += ell(x + k * 46 * sc - 90 * sc, y + r.uniform(-8, 8), r.uniform(50, 80) * sc, r.uniform(20, 32) * sc, col, op(o))
    return out


def spruce(x, base, h, col="#1f3a2e", snow=False, w=None):
    w = w or h * .34
    b = rect(x - 7, base - h * .1, 14, h * .1, "#2a1c14")
    for i in range(6):
        yy = base - h * .08 - i * h * .15
        ww = w * (1 - i * .15)
        b += path(f"M{x-ww:.0f} {yy:.0f} L{x:.0f} {yy-h*.26:.0f} L{x+ww:.0f} {yy:.0f} Z", col)
        if snow:
            b += path(f"M{x-ww*.8:.0f} {yy-h*.04:.0f} L{x:.0f} {yy-h*.26:.0f} L{x+ww*.8:.0f} {yy-h*.04:.0f} Q{x:.0f} {yy-h*.14:.0f} {x-ww*.8:.0f} {yy-h*.04:.0f} Z", "#eef3fa", e=op(.9))
    return b


def birch(x, base, h, leaf="#8fb060", seed=1):
    r = R(seed)
    b = path(f"M{x-6} {base} L{x-3} {base-h:.0f} L{x+4} {base-h:.0f} L{x+7} {base} Z", "#eae6dc")
    for k in range(6):
        b += rect(x - 6, base - 18 - k * h / 7, 12, 4, "#3a3a38")
    for _ in range(9):
        b += ell(x + r.uniform(-.14, .14) * h, base - h * .8 + r.uniform(-.18, .16) * h, r.uniform(.07, .11) * h, r.uniform(.05, .08) * h, leaf, op(.9))
    return b


def wheel(x, y, r, col="#2a1c14"):
    b = circ(x, y, r, "none", f'stroke="{col}" stroke-width="7"')
    for k in range(8):
        a = k * math.pi / 4
        b += line(x, y, x + r * math.cos(a), y + r * math.sin(a), col, 3)
    return b + circ(x, y, 6, col)


def window_warm(x, y, w, h):
    return rect(x, y, w, h, "#ffcf7a") + glow(x + w / 2, y + h / 2, w * 1.6, "#ffb860", .45) + rect(x + w / 2 - 2, y, 4, h, "#3a2418") + rect(x, y + h * .45, w, 4, "#3a2418")


def ground_snow(y, seed, top="#f0f4fa", bot="#c9d4e6"):
    r = R(seed)
    b = vgrad(0, y, W, H - y, top, bot)
    for _ in range(14):
        b += ell(r.uniform(0, W), r.uniform(y + 10, H - 20), r.uniform(80, 220), r.uniform(8, 18), "#ffffff", op(.5))
    return b


# ------------------------------------------------------------------ 1  the spring tree and the swans
def spring_valley():
    b = vgrad(0, 0, W, 560, "#9fc4e0", "#cfe2e8", "#f6e8c8")
    b += clouds(3, 3, 80, 220, "#ffffff", .75) + path("M900 0 C1080 40 1240 110 1600 90 L1600 0 Z", "#8a98a8", e=op(.55))
    b += hill(470, "#a8c08a", 4, 30) + hill(520, "#8ab070", 5, 24)
    # the valley river, shining
    b += path("M0 640 C300 590 560 640 900 600 C1200 566 1400 610 1600 580 L1600 640 C1400 664 1200 622 900 660 C560 690 300 668 0 700 Z", "#bcdcf0") + path("M200 650 C500 620 800 650 1100 616", "none", "#ffffff", 4, op(.6))
    b += hill(660, "#6f9a52", 6, 16) + rect(0, 700, W, 200, "#5e8a46") + tufts(8, 720, 880, 50, "#3e6a34")
    # birds
    for i, (x, y, s) in enumerate(((560, 150, 1.0), (640, 120, .9), (720, 150, 1.1), (800, 110, .8), (880, 138, .9), (980, 100, .7))):
        b += bird(x, y, s)
    b += swan(1030, 600, .5) + swan(1130, 620, .42)
    # the big tree in first leaf: bare dark twigs, then a cloud of green
    tx = 330
    b += path(f"M{tx-26} 760 C{tx-20} 640 {tx-30} 540 {tx-12} 420 L{tx+12} 420 C{tx+30} 540 {tx+26} 650 {tx+34} 760 Z", "#2e2018")
    for a, (dx, dy) in enumerate(((-160, -120), (-80, -190), (110, -150), (170, -70), (0, -230), (-200, -40))):
        b += path(f"M{tx} 440 Q{tx+dx*.5:.0f} {440+dy*.5:.0f} {tx+dx} {440+dy-60}", "none", "#2e2018", 9)
    r = R(21)
    for _ in range(230):
        x, y = tx + r.uniform(-250, 250), 280 + r.uniform(0, 200)
        if (x - tx) ** 2 / 250 ** 2 + (y - 380) ** 2 / 130 ** 2 < 1.2:
            b += ell(x, y, r.uniform(8, 22), r.uniform(6, 14), r.choice(["#9fd05a", "#b4dc6a", "#7cba48", "#c8e47c"]), op(.92))
    b += glow(tx, 360, 330, "#e8ffa0", .25)
    b += "".join(circ(r.uniform(900, 1500), r.uniform(690, 860), r.uniform(3, 6), r.choice(["#ffffff", "#f8e888", "#f4c8d8"])) for _ in range(40))
    b += alexei_youth(1180, 800, 1.25, -1, arm=[(10, 50), (-10, 10)], tilt=0)
    return b


# ------------------------------------------------------------------ 2  riding out on the great road
def riding_spring():
    b = vgrad(0, 0, W, 520, "#7fa8d6", "#f0d8b0", "#f8c890")
    b += glow(1200, 470, 520, "#ffe0a0", .5) + clouds(7, 3, 90, 260, "#fbe8cc", .8) + clouds(8, 2, 300, 380, "#f7c8a0", .6)
    b += hill(480, "#8aa078", 11, 18) + hill(520, "#6e9462", 12, 14)
    b += "".join(birch(x, 540, h, seed=x) for x, h in ((140, 190), (230, 150), (1380, 170), (1470, 210), (1540, 140)))
    b += rect(0, 540, W, 360, "#6f9a48") + tufts(13, 560, 880, 70, "#4a7a34")
    # the great road: wide, narrowing to the horizon
    b += path("M640 540 L840 540 L1500 900 L-40 900 Z", "#b89868") + path("M720 540 L760 540 L720 900 L420 900 Z", "#9a7a50", e=op(.5)) + path("M800 540 L830 540 L1160 900 L920 900 Z", "#9a7a50", e=op(.4))
    b += "".join(ell(x, y, 28, 5, "#8a6c48", op(.5)) for x, y in ((700, 600), (790, 640), (600, 760), (1000, 780)))
    b += horse(780, 770, 1.45, 1, "#7a4426") + alexei_youth(790, 676, 1.45, 1, sit=True, arm=[(30, 50), (80, 30)], arm2=[(10, 70), (50, 76)])
    b += bird(300, 230, .7, "#3a3028") + bird(380, 190, .6, "#3a3028") + bird(1000, 150, .7, "#3a3028")
    return b


# ------------------------------------------------------------------ 3  the troika through the rye at evening
def troika_rye():
    b = vgrad(0, 0, W, 560, "#6a8cc0", "#f0c88a", "#ffd890")
    b += glow(1240, 400, 600, "#ffe8a0", .6) + path("M1000 330 C1090 270 1260 280 1360 340 C1260 346 1100 350 1000 330 Z", "#f7a860", e=op(.8)) + path("M1180 230 C1260 190 1420 200 1520 250 C1420 262 1260 262 1180 230 Z", "#f4b878", e=op(.7))
    b += clouds(2, 3, 110, 240, "#f8dcb0", .6)
    b += hill(470, "#7a8e64", 21, 12) + rect(0, 462, W, 30, "#7a8e64")
    # birch grove far
    b += "".join(birch(x, 500, h, "#a0bc70", seed=x) for x, h in ((120, 150), (180, 120), (240, 160), (300, 130), (360, 150)))
    # rye field with gold ears
    b += vgrad(0, 490, W, 410, "#9aa84a", "#c8a846", "#7a8a36")
    r = R(33)
    for _ in range(260):
        x, y = r.uniform(0, W), r.uniform(500, 890)
        hh = 18 + (y - 500) * .1
        b += path(f"M{x:.0f} {y:.0f} q{r.uniform(-8, 8):.0f} {-hh*.5:.0f} {r.uniform(-12, 12):.0f} {-hh:.0f}", "none", r.choice(["#d8b64e", "#b8a040", "#a8b050"]), 3)
    # the road rut
    b += path("M-40 720 C400 690 900 700 1640 660 L1640 760 C900 770 400 800 -40 810 Z", "#8a6a44")
    # three horses and the carriage
    for x, y, s, c in ((1040, 740, .95, "#3a2a22"), (1180, 760, .98, "#7a4a2a"), (1320, 730, .9, "#8a8278")):
        b += horse(x, y, s, 1, c)
    b += rect(430, 640, 360, 70, "#3a2a22", 8) + rect(470, 560, 280, 90, "#4a3626", 10) + rect(500, 580, 100, 56, "#e8c890", 0, op(.5)) + line(790, 700, 960, 700, "#2a1c14", 5) + line(790, 676, 1020, 690, "#2a1c14", 4)
    b += wheel(500, 740, 52) + wheel(720, 744, 52)
    b += nikolai(620, 700, 1.15, 1, sit=True, arm=[(30, 56), (80, 40)]) + alexei_youth(720, 700, 1.15, 1, sit=True, arm=[(14, 60), (30, 100)])
    b += bird(180, 160, .8, "#3a3028") + bird(260, 200, .6, "#3a3028")
    return b


# ------------------------------------------------------------------ 4  the wedding carriage in golden rain
def wedding_carriage():
    b = vgrad(0, 0, W, 520, "#5a6a80", "#8a98a4", "#d8c090")
    b += path("M0 220 C400 150 800 250 1200 160 C1400 120 1500 180 1600 160 L1600 0 L0 0 Z", "#46566a", e=op(.7))
    b += glow(1250, 360, 520, "#ffe8a8", .7) + ""
    b += hill(500, "#5a7a50", 41, 14)
    b += rect(0, 500, W, 400, "#4a6a3c")
    r = R(44)
    for _ in range(300):  # heavy wet rye leaning over the road
        x, y = r.uniform(0, W), r.uniform(510, 700)
        b += path(f"M{x:.0f} {y:.0f} q{r.uniform(20, 50):.0f} {-r.uniform(14, 30):.0f} {r.uniform(30, 70):.0f} {r.uniform(0, 12):.0f}", "none", r.choice(["#7a9a6a", "#8aa878", "#6a8a5a"]), 4)
    b += path("M-40 700 C500 660 1100 690 1640 650 L1640 900 L-40 900 Z", "#3a2a24") + path("M-40 780 C500 750 1100 770 1640 740", "none", "#7ab0d8", 6, op(.5))
    b += ell(300, 830, 160, 22, "#6a8aa8", op(.5)) + ell(1180, 800, 140, 18, "#6a8aa8", op(.5))
    # grey pair at a gallop
    b += horse(1130, 780, 1.15, 1, "#8a8c92") + horse(1010, 790, 1.15, 1, "#7a7c84")
    b += "".join(ell(x, y, 16, 10, "#2e2018") for x, y in ((880, 800), (840, 760), (760, 830), (1290, 840)))
    # carriage
    b += path("M300 600 L720 600 L760 700 L270 700 Z", "#1c2438") + rect(320, 520, 400, 100, "#232c48", 12) + rect(344, 540, 150, 64, "#cfe4ff", 0, op(.55), 4) if False else ""
    b += rect(300, 540, 430, 150, "#232c48", 18) + rect(330, 562, 160, 78, "#d6e8ff", 6, op(.6)) + rect(520, 562, 160, 78, "#d6e8ff", 6, op(.6)) + rect(290, 520, 450, 30, "#1a2036", 12)
    b += path("M330 570 L400 562 L360 640 L330 640 Z", "#fff", e=op(.35)) + "".join(line(340 + k * 60, 566, 320 + k * 60, 636, "#fff", 2, op(.5)) for k in range(7))
    b += rect(720, 640, 130, 20, "#1a2036") + line(730, 654, 880, 700, "#2a1c14", 6)
    b += wheel(380, 722, 56, "#8a7a68") + wheel(660, 726, 56, "#8a7a68")
    b += gentleman(900, 640, 1.0, 1, sit=True, coat="#3a3028", arm=[(10, 60), (60, 40)], arm2=[(10, 70), (50, 70)]) if False else ""
    b += peasant(850, 700, 1.0, 1, sit=True, coat="#3a4a6a", arm=[(30, 50), (90, 56)], arm2=[(20, 60), (84, 70)])
    b += rain(5, 140, .5, "#f0f4ff") + "".join(line(x, y, x - 8, y + 26, "#ffe8a8", 3, op(.5)) for x, y in ((1100, 300), (1160, 340), (1220, 280), (1300, 330), (1360, 290), (1180, 410), (1260, 400)))
    return b


# ------------------------------------------------------------------ 5  the station in the blizzard
def station_blizzard():
    b = vgrad(0, 0, W, H, "#14182a", "#2a3248", "#3a4258")
    b += stars(9, 26, 260) + "".join(ell(x, 140 + k * 40, 380, 24, "#6a7690", op(.3)) for k, x in enumerate((300, 900, 1400)))
    # the station building, low, with dim kerosene windows
    b += rect(80, 410, 760, 250, "#5a4a44") + path("M50 414 L120 330 L800 330 L870 414 Z", "#2e2a34") + rect(80, 650, 760, 14, "#2a2224")
    for x in (130, 300, 470, 640):
        b += window_warm(x, 470, 90, 110).replace("#ffcf7a", "#d8b868")
    b += rect(430, 560, 70, 100, "#3a2418") + rect(70, 660, 800, 30, "#2a2830")
    b += path("M0 660 L1600 660 L1600 900 L0 900 Z", "#4a526a") + ground_snow(690, 5, "#9aa6c0", "#5a6482")
    b += line(0, 776, W, 776, "#222", 8) + line(0, 840, W, 840, "#222", 8) + "".join(rect(x, 770, 18, 78, "#2a1e18") for x in range(40, W, 80))
    # the engine, open fire box glowing
    b += rect(1020, 480, 500, 190, "#14141a", 16) + rect(1360, 380, 150, 180, "#1a1a22") + rect(1340, 366, 190, 20, "#2a2a32") + rect(1050, 420, 60, 90, "#14141a") + path("M1040 420 L1120 420 L1100 380 L1060 380 Z", "#14141a")
    b += circ(1070, 560, 80, "#2a2a34") + circ(1250, 700, 60, "#1c1c24") + circ(1420, 700, 60, "#1c1c24") + rect(1020, 668, 500, 24, "#2a2a32")
    b += glow(1380, 640, 380, "#ff8030", .85) + ell(1390, 646, 60, 30, "#ffb050") + path("M1330 710 L1460 710 L1500 800 L1300 800 Z", "#ff7020", e=op(.5))
    b += glow(1060, 380, 200, "#fff", .15) + "".join(ell(1070 + k * 24, 320 - k * 50, 36 + k * 12, 22 + k * 6, "#aab2c4", op(.5 - k * .08)) for k in range(5))
    b += rect(1080, 484, 8, 40, "#ffcf7a")
    # a conductor with a red lantern; Alexei bundled small
    b += peasant(980, 790, 1.15, -1, coat="#2a2a30", arm=[(-14, 64), (-30, 100)]) + circ(932, 696, 16, "#e8402a") + glow(932, 696, 150, "#ff3a20", .6) + line(932, 680, 932, 650, "#222", 3)
    b += alexei_youth(300, 760, 1.35, 1, coat="#6a5a50", arm=[(8, 60), (20, 100)])
    b += snowfall(61, 90, .8, long=70) + snowfall(62, 60, .7)
    return b


# ------------------------------------------------------------------ 6  the Baturino yard in winter
def winter_estate():
    b = vgrad(0, 0, W, 520, "#3a78c8", "#7eb0e0", "#cfe4f2")
    b += circ(1380, 130, 50, "#fff8dc") + glow(1380, 130, 260, "#fff4c8", .4)
    # snowy garden behind, red-black twigs
    b += rect(0, 440, W, 120, "#e4ecf6")
    r = R(71)
    for _ in range(34):
        x = r.uniform(0, W)
        b += path(f"M{x:.0f} 470 q{r.uniform(-30, 30):.0f} -{r.uniform(60, 110):.0f} {r.uniform(-60, 60):.0f} -{r.uniform(110, 190):.0f}", "none", "#8a3a34", 3, op(.8))
    # the house: snow roof, grey columns, two smoking chimneys, the old spruce behind
    b += spruce(560, 400, 560, "#1c4030", True, 120)
    hx = 800
    b += rect(hx - 340, 370, 680, 170, "#c8b894") + path(f"M{hx-380} 376 L{hx-200} 236 L{hx+200} 236 L{hx+380} 376 Z", "#e8eef8") + path(f"M{hx-380} 376 L{hx+380} 376 L{hx+360} 392 L{hx-360} 392 Z", "#b8c4d6")
    b += rect(hx - 180, 168, 40, 78, "#8a4a38") + rect(hx + 140, 168, 40, 78, "#8a4a38") + rect(hx - 190, 160, 60, 14, "#e8eef8") + rect(hx + 130, 160, 60, 14, "#e8eef8")
    b += "".join(ell(hx - 160 + dx * 0, 120 - k * 44, 20 + k * 8, 16 + k * 4, "#e8eef4", op(.8 - k * .15)) for dx in (0,) for k in range(3))
    b += "".join(ell(hx + 160 + 20 * k, 120 - k * 44, 20 + k * 8, 16 + k * 4, "#e8eef4", op(.8 - k * .15)) for k in range(3))
    for i in range(7):
        b += rect(hx - 300 + i * 100, 400, 18, 126, "#8a8e92") + rect(hx - 308 + i * 100, 394, 34, 10, "#a0a4a8")
    for i in range(6):
        b += rect(hx - 250 + i * 100, 430, 46, 70, "#5a7ca8") + rect(hx - 248 + i * 100, 424, 50, 8, "#e8eef8")
    b += rect(hx - 40, 480, 80, 60, "#6a4a38") + rect(hx - 70, 540, 140, 14, "#d8dce6") + "".join(rect(hx - 60 + i * 30, 554, 30, 10, "#d0d6e0") for i in range(4))
    # jackdaws on a porch gable
    for dx in (-30, 10, 50):
        b += ell(hx + dx, 474, 11, 8, "#2a2a30") + circ(hx + dx + 8, 468, 5, "#2a2a30")
    # the yard: sugar-white drifts and sleigh tracks
    b += ground_snow(552, 72, "#f4f8fe", "#d0dcee") + "".join(path(f"M{x} 900 C{x+50} 760 {x+200} 660 {800+(x-800)*.15:.0f} 556", "none", "#b0bed6", 14, op(.7)) for x in (240, 400, 960, 1200))
    # the stone gate posts
    b += rect(60, 380, 90, 400, "#c4c0b4") + rect(46, 366, 118, 26, "#a8a49a") + rect(1450, 380, 90, 400, "#c4c0b4") + rect(1436, 366, 118, 26, "#a8a49a")
    b += rect(60, 380, 14, 400, "#00000030") + rect(46, 366, 118, 8, "#ffffff", 0, op(.8)) + rect(1436, 366, 118, 8, "#ffffff", 0, op(.8))
    b += georgy(1000, 800, 1.3, -1, coat="#5a5a52", arm=[(6, 60), (10, 100)]) + alexei_youth(1120, 810, 1.3, -1, arm=[(20, 50), (-20, 20)])
    b += "".join(ell(x, 820, 120, 12, "#8a9ab8", op(.35)) for x in (1030, 1180))
    b += glow(1380, 130, 500, "#ffffff", .15)
    return b


# ------------------------------------------------------------------ 7  Anchen pours the coffee
def anchen_coffee():
    b = wall("#d8b8a0", "#cfae94", "#7a4a34", 640)
    b += rect(0, 0, W, 640, "#ffd2b0", 0, op(.18))
    b += window(960, 90, 330, 420, ("#9ec0e8", "#f0d0c0"), rain=False, seed=81, curtain="#8a3a4a", garden=False)
    b += rect(960, 90, 330, 420, "#f4fbff", 0, op(.12))
    # frost on glass
    r = R(82)
    for _ in range(26):
        x, y = 960 + r.uniform(0, 320), 90 + r.uniform(250, 420)
        b += path(f"M{x:.0f} {y:.0f} l{r.uniform(-20, 20):.0f} {-r.uniform(20, 60):.0f}", "none", "#fff", 3, op(.7))
    b += path("M960 510 L1290 510 L1500 900 L760 900 Z", "#ffd890", e=op(.28))
    b += frame(160, 160, 260, 170, "#5a7a58") + frame(470, 200, 200, 130, "#6a8a70")  # Westphalian landscapes
    b += piano(300, 650, .8) if False else ""
    b += rect(150, 420, 380, 220, "#5a3424", 6) + rect(160, 428, 360, 20, "#7a4a34") + rect(170, 640, 18, 40, "#3a2018") + rect(490, 640, 18, 40, "#3a2018")
    b += g(circ(0, -30, 36, "#c8403a") + circ(24, -48, 30, "#9a2a30") + circ(-24, -50, 28, "#d8605a") + rect(-20, -6, 40, 40, "#4a3a34"), 340, 420, 1.0)
    b += table(790, 600, 620, 230, "#f4efe4") + samovar(980, 604, .8) + plate(640, 596, "#d09040", .9) + cup(760, 600, 1.3) + cup(860, 612, 1.3)
    b += g(path("M-22 0 L22 0 L18 -60 Q0 -76 -18 -60 Z", "#f2ece0") + rect(-10, -92, 20, 20, "#c9a050") + path("M22 -40 q22 4 8 28", "none", "#f2ece0", 8), 720, 590, 1.3)
    b += lady(1330, 850, 1.6, -1, dress="#5a4a6a", sit=True, seat="#4a2e1c") if False else ""
    b += woman(580, 860, 1.9, 1, dress="#e0a0a8", hair="#e8cc8c", style="long", arm=[(30, 40), (92, 20)], arm2=[(-10, 40), (14, 60)])
    b += alexei_youth(1100, 880, 1.7, -1, coat="#4a3a34", arm=[(0, 60), (4, 100)], arm2=[(-8, 62), (4, 112)])
    b += mother(1400, 880, 1.0, -1, dress="#6a5a74", sit=True, seat="#4a2e1c") if False else ""
    b += glow(900, 360, 520, "#ffc890", .3) + "".join(circ(1040 + k * 40, 280 + (k * 37) % 90, 2, "#fff", op(.8)) for k in range(6))
    return b


# ------------------------------------------------------------------ 8  Easter morning at the gate: the rider with news
def easter_gate():
    b = vgrad(0, 0, W, 520, "#8cc0ec", "#cfe6f4", "#f8f2dc")
    b += clouds(5, 3, 80, 220, "#ffffff", .8) + glow(300, 60, 400, "#fff2c0", .5)
    b += hill(470, "#a8c080", 91, 20) + rect(0, 470, W, 60, "#a8c080")
    # greening willows and the spring flood remains
    b += path("M0 560 C300 530 700 560 1000 540 C1300 520 1500 550 1600 540 L1600 640 L0 640 Z", "#9ccae8") + path("M100 590 C400 570 700 600 1000 580", "none", "#fff", 4, op(.6))
    for x, h in ((200, 220), (360, 180), (1280, 240), (1440, 200)):
        b += path(f"M{x-8} 620 L{x-4} {620-h*.5:.0f} L{x+6} {620-h*.5:.0f} L{x+10} 620 Z", "#4a3a2a") + "".join(path(f"M{x} {620-h*.5:.0f} q{d} -{h*.35:.0f} {d*1.4:.0f} -{h*.55:.0f}", "none", "#9ec058", 4) for d in (-70, -40, -10, 20, 50, 80))
    b += rect(0, 620, W, 280, "#7ea85a") + tufts(92, 650, 880, 60, "#5a8a40") + path("M0 760 C500 700 1100 740 1600 690 L1600 900 L0 900 Z", "#8a7048", e=op(.5))
    # gate posts and the tarantass
    b += rect(40, 420, 90, 400, "#c4c0b4") + rect(26, 406, 118, 26, "#a8a49a") + rect(1470, 420, 90, 400, "#c4c0b4") + rect(1456, 406, 118, 26, "#a8a49a")
    b += horse(520, 790, 1.2, -1, "#6a3c24") + horse(640, 800, 1.2, -1, "#3a2a22")
    b += rect(700, 640, 330, 70, "#3a2a22", 10) + rect(720, 580, 290, 70, "#5a3a28", 10) + wheel(780, 750, 52) + wheel(960, 752, 52) + rect(700, 700, 330, 12, "#2a1c14")
    b += father(1080, 840, 1.45, -1, coat="#3c4a34", arm=[(10, 60), (-30, 90)]) + mother(1200, 840, 1.4, -1, dress="#8a8aa0", arm=[(8, 50), (-20, 80)]) + olga(1290, 840, 1.6, -1) + georgy(1380, 850, 1.45, -1, coat="#5a5a52")
    # the rider in a gig
    b += horse(1450, 880, .8, 1, "#8a8278") if False else ""
    b += horse(210, 800, 1.1, 1, "#7a4a2a") + rect(250, 700, 150, 18, "#2a1c14") + wheel(290, 780, 40) + wheel(380, 782, 40) if False else ""
    b += alexei_youth(900, 850, 1.55, -1, coat="#4a3a34", arm=[(4, 60), (4, 100)]) if False else ""
    # the gig with a man in black waving, entering from the left
    b += horse(300, 830, 1.0, 1, "#5a3a28") + rect(320, 730, 190, 14, "#2a1c14") + path("M330 730 L500 730 L520 650 L350 650 Z", "#2a2220") + wheel(360, 796, 44) + wheel(480, 796, 44)
    b += gentleman(430, 740, 1.2, 1, coat="#1c1c24", sit=True, arm=[(30, 50), (70, 20)], arm2=[(10, 60), (60, 60)]) if False else ""
    b += gentleman(432, 730, 1.0, 1, coat="#1c1c24", sit=True, arm=[(30, 50), (70, 20)]) + alexei_youth(1000, 860, 1.5, -1, coat="#4a3a34")
    b += "".join(bird(x, y, .6, "#2a2a30") for x, y in ((600, 160), (680, 130), (1100, 200)))
    return b


# ------------------------------------------------------------------ 9  the hall at evening: the laid-out table, window sun, candles
def pisarev_hall():
    b = wall("#b8a888", "#ae9e7e", "#6a4a34", 620)
    b += rect(0, 0, W, 620, "#2a1a14", 0, op(.2))
    b += window(1000, 100, 260, 380, ("#e8b070", "#f6d890"), rain=False, seed=95, curtain="#6a5a60", garden=False) + window(1340, 100, 260, 380, ("#e8b070", "#f6d890"), rain=False, seed=96, curtain="#6a5a60", garden=False) if False else ""
    b += window(900, 100, 260, 380, ("#e8a060", "#f8d890"), rain=False, seed=95, curtain="#5a4a58", garden=False) + window(1260, 100, 260, 380, ("#e8a060", "#f8d890"), rain=False, seed=96, curtain="#5a4a58", garden=False)
    b += path("M900 480 L1160 480 L1380 900 L560 900 Z", "#ffc870", e=op(.28)) + path("M1260 480 L1520 480 L1600 760 L1360 900 Z", "#ffc870", e=op(.22))
    # the long table with a white sheet over the still shape: seen from the foot, tactfully
    b += rect(260, 660, 600, 24, "#3a2418") + rect(300, 684, 20, 130, "#2a1810") + rect(800, 684, 20, 130, "#2a1810")
    b += path("M250 664 L880 664 L896 760 L240 760 Z", "#f2ede2") + path("M260 666 C380 600 640 600 860 666 Z", "#e8e2d4") + path("M470 640 C520 604 600 604 650 640 Z", "#f6f2e8") + path("M430 664 q10 -30 30 -30 q20 0 30 30 Z", "#fff", e=op(.6))
    b += "".join(path(f"M{x} 664 Q{x+6} 700 {x} 756", "none", "#d8d2c4", 4) for x in (320, 420, 560, 700, 790))
    # candles in tall stands at the head, icon and lampada
    for x in (210, 920):
        b += rect(x - 5, 480, 10, 200, "#6a5a3a") + ell(x, 684, 22, 8, "#4a3a28") + candle(x, 482, 1.0)
    b += frame(110, 150, 120, 200, "#7a5a30") + rect(144, 360, 6, 8, "#ffd04a") + glow(147, 366, 70, "#ffd27a", .6) + line(147, 332, 147, 358, "#6a5a3a", 2)
    # the foreground: Alexei from behind, small, in the doorway at the right
    b += alexei_youth(1380, 870, 1.8, -1, coat="#4a3a34", arm=[(0, 60), (4, 100)])
    b += glow(1200, 300, 500, "#ffc060", .35)
    return b


# ------------------------------------------------------------------ 10  the requiem: smoke, candles, the mourners from behind
def panikhida():
    b = rect(0, 0, W, H, "#1a1214") + vgrad(0, 0, W, 640, "#1a1216", "#3a2a26") + rect(0, 640, W, 260, "#2a1c18")
    b += "".join(rect(60 + k * 340, 100, 30, 540, "#3a2e28", 0, op(.6)) for k in range(5))
    b += frame(560, 70, 150, 240, "#c8a050") + frame(780, 70, 150, 240, "#c8a050") + rect(630, 330, 6, 8, "#ffd04a") + glow(633, 336, 90, "#ffd27a", .6)
    # the velvet coffin on the joined tables, only its side and the gold edge
    b += rect(300, 560, 760, 90, "#3a2230") + rect(280, 545, 800, 22, "#e0b858") + path("M300 546 L1060 546 L1020 480 L340 480 Z", "#5a2a3c") + path("M340 480 L1020 480 L990 450 L370 450 Z", "#e8c868") + path("M400 456 L960 456", "none", "#fff2b0", 3, op(.6))
    b += rect(360, 650, 20, 130, "#2a1810") + rect(980, 650, 20, 130, "#2a1810") + rect(300, 650, 760, 14, "#f2ede2", 0, op(.8))
    # candle stands round it
    for x in (240, 1120, 420, 940):
        b += rect(x - 5, 420, 10, 250, "#6a5a3a") + candle(x, 424, 1.1)
    # incense smoke
    b += path("M980 420 C960 340 1020 300 990 220 C970 160 1010 120 1000 60", "none", "#c8c0c0", 26, op(.18)) + path("M470 420 C450 340 500 300 470 230", "none", "#c8c0c0", 20, op(.12))
    # priest and deacon at the head, in gold-black
    b += priest(1190, 780, 1.5, -1, coat="#2a2230", arm=[(-10, 60), (-60, 50)], arm2=[(-10, 70), (-20, 100)]) + circ(1090, 700, 7, "#c8a850") + line(1100, 640, 1100, 700, "#c8a850", 3)
    b += priest(1380, 820, 1.4, -1, coat="#1e1e24") if False else ""
    # mourners seen from behind (dark backs; heads with scarves)
    b += baba(180, 860, 1.7, 1, dress="#2a2028") + nurse(320, 880, 1.6, 1, dress="#2a2430") + gentleman(470, 880, 1.7, 1) + peasant(1370, 880, 1.8, -1, coat="#3a3030")
    b += georgy(700, 900, 1.8, 1, coat="#3a3a38") + alexei_youth(840, 910, 1.8, 1, coat="#2a2a30")
    b += glow(680, 450, 760, "#ffb058", .38)
    return b


# ------------------------------------------------------------------ 11  the night yard and the late light across the valley
def night_light():
    b = vgrad(0, 0, W, 620, "#080c1c", "#14224a", "#26385a") + stars(15, 150, 520)
    b += path("M1100 120 C1160 70 1260 80 1320 130", "none", "#fff6dc", 3, op(.15))
    b += path("M0 520 L0 400 C220 380 480 440 760 410 C1100 370 1350 420 1600 380 L1600 520 Z", "#0c1020") + path("M700 520 L1050 470 L1400 520 Z", "#0a0e1a", e=op(.0))
    # the opposite hill with Wiegand's house and ONE red light
    b += path("M900 640 C1060 480 1300 440 1600 470 L1600 640 Z", "#0a0e1a") + rect(1300, 430, 150, 70, "#101426") + path("M1288 432 L1375 392 L1462 432 Z", "#0a0c18")
    b += rect(1330, 456, 18, 26, "#ff5a38") + glow(1339, 469, 120, "#ff5a30", .65) + glow(1339, 469, 40, "#ffa070", .8)
    # mist silvering the ground, the river valley
    b += vgrad(0, 560, W, 120, "#2a3a5a", "#5a6c8a") + "".join(ell(x, 600 + (x % 5) * 6, 260, 14, "#cfe0f4", op(.28)) for x in range(100, 1700, 300))
    b += path("M0 660 L1600 660 L1600 900 L0 900 Z", "#1a2230") + vgrad(0, 640, W, 260, "#20283a", "#12141e") + tufts(16, 700, 880, 40, "#3a4258") + "".join(ell(x, 740 + (x % 7) * 20, 120, 7, "#9ab0d0", op(.18)) for x in range(80, 1600, 270))
    # the house, dark, with the back porch
    b += rect(-20, 360, 520, 300, "#12101a") + path("M-40 366 L120 250 L520 250 L560 366 Z", "#0c0a12") + rect(180, 520, 100, 140, "#1c1620") + rect(160, 508, 140, 14, "#2a2230") + rect(60, 430, 50, 70, "#14182a") + rect(330, 430, 50, 70, "#14182a")
    b += circ(230, 560, 4, "#ffcf7a", op(.5))
    b += alexei_youth(780, 820, 1.7, 1, coat="#3a3430", arm=[(6, 60), (6, 100)], tilt=-4) + ell(780, 828, 70, 8, "#000", op(.35))
    b += glow(1339, 469, 700, "#ff5a30", .06)
    return b


ITEMS = [
    dict(name="e06_spring_valley", fn=spring_valley, part="2.XV", para=1, alt="A great tree bursting into green on a spring slope above a shining river, swans flying over the valley, and a young man watching them.",
         focus=[[0.5, 0.55], [0.2, 0.42], [0.75, 0.2]], fx=None, fig={"caption": "The tree in first leaf", "caption_ru": "Дерево в первой листве"}, art_part=False),
    dict(name="e06_riding_spring", fn=riding_spring, part="2.XVI", para=9, alt="A young man on a brown horse rides along a broad road through spring fields toward a golden evening sky.",
         focus=[[0.5, 0.6], [0.5, 0.8], [0.75, 0.3]], fx=None, fig=None, art_part=False),
    dict(name="e06_troika_rye", fn=troika_rye, part="2.XVII", para=1, alt="A troika with a carriage races through thick rye at sunset toward a birch grove, two brothers sitting in it.",
         focus=[[0.5, 0.6], [0.45, 0.8], [0.8, 0.3]], fx=None, fig={"caption": "The troika through the rye", "caption_ru": "Тройка во ржи"}, art_part=False),
    dict(name="e06_wedding_carriage", fn=wedding_carriage, part="2.XVII", para=2, alt="A closed carriage drawn by two grey horses splashes along a muddy road between wet rye while low sun breaks through golden rain.",
         focus=[[0.5, 0.65], [0.35, 0.7], [0.8, 0.4]], fx="rain", fig=None, art_part=False),
    dict(name="e06_station_blizzard", fn=station_blizzard, part="2.XVII", para=4, alt="A small night station in a snowstorm: dim lit windows, a steaming locomotive with a glowing firebox, a conductor with a red lantern, a bundled boy.",
         focus=[[0.5, 0.6], [0.85, 0.7], [0.2, 0.85]], fx="snow", fig=None, art_part=False),
    dict(name="e06_winter_estate", fn=winter_estate, part="2.XVIII", para=1, alt="A snowy manor yard in bright frost: a long roof between two smoking chimneys, an old spruce behind, jackdaws on the porch, two brothers walking.",
         focus=[[0.5, 0.5], [0.8, 0.9], [0.35, 0.3]], fx=None, fig={"caption": "The estate in winter sun", "caption_ru": "Усадьба зимним солнцем"}, art_part=False),
    dict(name="e06_anchen_coffee", fn=anchen_coffee, part="2.XVIII", para=5, alt="A pink-lit German dining room on a winter morning: a fair girl in a rose dress stands by the coffee table, and a frozen young man looks at her.",
         focus=[[0.5, 0.6], [0.37, 0.8], [0.68, 0.85]], fx=None, fig=None, art_part=False),
    dict(name="e06_easter_gate", fn=easter_gate, part="2.XIX", para=4, alt="Easter morning at the estate gate with spring floods receding: the family stands at the tarantass as a gig with a man in black arrives with news.",
         focus=[[0.5, 0.6], [0.8, 0.8], [0.2, 0.75]], fx=None, fig=None, art_part=False),
    dict(name="e06_pisarev_hall", fn=pisarev_hall, part="2.XIX", para=6, alt="An evening hall with the sun in two windows, a table under a white sheet with tall candles at its head, and a youth standing small in the doorway.",
         focus=[[0.5, 0.6], [0.4, 0.75], [0.8, 0.9]], fx="flicker", fig={"caption": "The hall at evening", "caption_ru": "Зал вечером"}, art_part=False),
    dict(name="e06_panikhida", fn=panikhida, part="2.XIX", para=9, alt="A night requiem in a candlelit hall: smoke of incense, a velvet coffin with gold edging, a priest, and mourners seen from behind.",
         focus=[[0.5, 0.55], [0.75, 0.85], [0.3, 0.35]], fx="flicker", fig=None, art_part=False),
    dict(name="e06_night_light", fn=night_light, part="2.XIX", para=12, alt="A starry cold night; a youth stands alone in the yard looking across a misty valley at one red light in a house on the far hill.",
         focus=[[0.5, 0.6], [0.5, 0.9], [0.85, 0.52]], fx=None, fig={"caption": "One late light across the valley", "caption_ru": "Огонёк за долиной"}, art_part=False),
]

if __name__ == "__main__":
    os.makedirs("art", exist_ok=True)
    meta = []
    for it in ITEMS:
        artlib._ids[0] = 0
        open(f"art/{it['name']}.svg", "w").write(svg(it["fn"]()))
        meta.append({k: v for k, v in it.items() if k != "fn"})
    json.dump(meta, open("art_meta_06.json", "w"), ensure_ascii=False, indent=1)
    print(len(ITEMS), "pictures")

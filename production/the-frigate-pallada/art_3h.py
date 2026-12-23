#!/usr/bin/env python3
"""The Frigate Pallada, block 3: the pictures without people (plan_3.json, "people": false). Each function returns the svg body (no svg() wrapper)."""
from fp_common import *
import math


def f3h_lamp_post(x, base, h=170):
    """Iron gas lamp post standing on base."""
    fl = base - h - 12
    return (rect(x - 4, base - h, 8, h, "#1c1e24") + rect(x - 14, base - h - 4, 28, 8, "#1c1e24")
            + path(f"M{x-12} {base-h-4} L{x} {base-h-20} L{x+12} {base-h-4} Z", "#1c1e24")
            + glow(x, fl, 120, "#ffc860", .75) + circ(x, fl, 6, "#fff0a0"))


def f3h_steamer(x, y, s=1.0, flip=1):
    """Paddle steamer, black funnel and a smoke trail, bow to the right."""
    b = ell(24, -138, 28, 12, "#6e6a74", op(.55)) + ell(58, -164, 34, 14, "#7c7882", op(.42)) + ell(96, -190, 40, 16, "#8c8892", op(.3))
    b += path("M-110 -4 L118 -4 L94 24 L-84 24 Z", "#241e26") + rect(-112, -4, 230, 5, "#c8402e")
    b += rect(-96, -30, 196, 26, "#e4dccb") + rect(-66, -52, 120, 22, "#e4dccb") + rect(-36, -66, 50, 14, "#d2c8b0")
    b += rect(-8, -120, 26, 70, "#120e14") + rect(-8, -120, 26, 8, "#c8402e")
    b += ell(-100, 6, 16, 26, "#120e14") + ell(108, 6, 16, 26, "#120e14")
    for wx in (-84, -66, -48, -30, 0, 20, 40):
        b += rect(wx, -22, 10, 8, "#ffd070")
    return g(b, x, y, s, flip)


def f3h_barge(x, y, s=1.0, flip=1):
    """Moored barge with a brown lug sail."""
    b = path("M-84 -6 L92 -6 L66 18 L-60 18 Z", "#2e2420") + rect(-76, -14, 160, 6, "#7a5a3a")
    b += rect(-6, -140, 6, 134, "#3a2a1c")
    b += path("M-2 -136 Q48 -70 -2 -20 Z", "#8a5a34") + path("M-10 -134 Q-44 -80 -58 -22 L-10 -22 Z", "#6a4428")
    return g(b, x, y, s, flip)


def f3h_parliament(x0, base):
    """Gothic Parliament range with the clock tower, dark blue-grey stone with warm bands."""
    st, dk = "#4e566c", "#353c50"
    b = rect(x0, base - 96, 600, 96, st) + rect(x0 + 60, base - 150, 300, 56, st)
    b += path(f"M{x0+60} {base-150} L{x0+210} {base-206} L{x0+360} {base-150} Z", dk)
    for px in range(x0, 1600, 66):
        b += path(f"M{px} {base-96} L{px+10} {base-126} L{px+20} {base-96} Z", dk)
    b += rect(x0, base - 60, 600, 4, "#8a7458", 0, op(.5))
    for wx in range(x0 + 14, 1600, 36):
        lit = (wx * 7) % 5 == 0
        b += rect(wx, base - 62, 12, 26, "#ffd070" if lit else "#262b3a", 6)
    # clock tower
    b += rect(1436, 170, 64, 300, st) + rect(1444, 140, 48, 40, st) + path("M1440 140 L1468 62 L1496 140 Z", dk)
    b += circ(1468, 215, 22, "#f2e6c0") + line(1468, 215, 1468, 200, dk, 3) + line(1468, 215, 1480, 222, dk, 3)
    b += glow(1468, 215, 110, "#ffd070", .3)
    for yy in (270, 320, 380):
        b += rect(1462, yy, 12, 22, "#ffd070")
    return b


def westminster_thames_dusk():
    r = R(31)
    b = vgrad(0, 0, W, 500, "#5e6278", "#b8b4a0", "#e8c890", "#f0a660")
    b += glow(760, 470, 520, "#ffb060", .55)
    # haze
    b += ell(960, 400, 260, 36, "#c8c4c0", op(.3)) + ell(400, 380, 300, 40, "#b0acb0", op(.28)) + ell(1200, 330, 240, 30, "#d0ccc4", op(.25))
    # far left bank, low silhouette with chimneys
    b += path("M0 470 L0 420 L120 412 L240 430 L360 418 L480 444 L600 470 Z", "#3e4456")
    for cx in (60, 110, 300, 420):
        b += rect(cx, 384, 14, 50, "#3e4456") + rect(cx - 8, 378, 30, 8, "#3e4456")
    # the bridge: arches, piers and a deck across the middle distance
    for px in range(120, 900, 130):
        b += ell(px + 76, 492, 50, 22, "#1d2130", op(.6))
    for px in range(120, 900, 130):
        b += rect(px, 462, 22, 60, "#3a3e4c")
    b += rect(120, 452, 780, 10, "#4a4e5c") + rect(120, 462, 780, 12, "#3a3e4c")
    # water
    b += vgrad(0, 480, W, 420, "#5a5a48", "#20241a")
    b += f3h_parliament(1000, 470)
    # reflections of the lit windows and lamps
    for _ in range(34):
        x, y = r.uniform(620, 1560), r.uniform(500, 620)
        b += ell(x, y, r.uniform(8, 22), 2.5, "#ffd070", op(f"{r.uniform(.25, .6):.2f}"))
    for _ in range(24):
        x, y = r.uniform(640, 1580), r.uniform(640, 880)
        b += line(x, y, x + r.uniform(30, 90), y, "#c8c090", 2, op(f"{r.uniform(.12, .3):.2f}"))
    # steamers and barges
    b += f3h_steamer(1010, 560, 0.7, 1) + f3h_steamer(700, 620, 0.9, -1)
    b += f3h_barge(1290, 720, 1.1, 1) + f3h_barge(930, 790, 0.8, -1)
    # left foreground embankment wall with lamp posts
    b += rect(0, 640, 600, 14, "#6c6e7a") + rect(0, 654, 600, 260, "#3c3e4a")
    for yy in (700, 760, 820):
        b += line(0, yy, 600, yy, "#2a2c36", 3)
    for k, xx in enumerate(range(0, 600, 90)):
        b += line(xx + (45 if k % 2 else 0), 654, xx + (45 if k % 2 else 0), 700, "#2a2c36", 3)
    for lx in (80, 260, 440):
        b += f3h_lamp_post(lx, 640, 170)
    return b


# ---------------------------------------------------------------- Kemperdown
def hulk_kemperdown():
    r = R(307)
    b = vgrad(0, 0, W, 640, "#9fb0c2", "#cfd9e2", "#dfe4e6")
    b += cloud(260, 170, 2.2, "#eef2f6", .8) + cloud(1020, 110, 2.6, "#dfe6ee", .8) + cloud(1450, 260, 1.8, "#cfd8e0", .8)
    b += rect(0, 150, W, 20, "#c4ccd6", 0, op(.35))
    # far Portsmouth shore: dockyard sheds, brick tower with spire
    b += path("M0 600 L0 560 L200 548 L420 560 L700 552 L1000 556 L1300 548 L1600 560 L1600 610 Z", "#6e7a7c")
    for x, w, h in ((120, 140, 40), (300, 110, 30), (980, 160, 46), (1170, 120, 34), (1340, 140, 40)):
        b += rect(x, 560 - h, w, h, "#8a7e72") + path(f"M{x-6} {560-h} L{x+w/2:.0f} {560-h-22} L{x+w+6} {560-h} Z", "#5a5a5e")
    b += rect(60, 380, 56, 180, "#8a4a3a") + rect(52, 370, 72, 14, "#6a3a2e") + path("M56 370 L88 300 L120 370 Z", "#5a6068")
    for yy in range(392, 556, 20):
        b += line(60, yy, 116, yy, "#6a3a2e", 2, op(.6))
    # water
    b += vgrad(0, 600, W, 300, "#7f9488", "#3d5450", "#2a3e3c")
    # distant second warship on the right
    b += distant_ship(1420, 606, 1.4, "#d8d0c0")
    # reflection under the hulk
    b += ell(740, 668, 480, 14, "#101418", op(.35))
    # the hulk: black hull, two ochre stripes, rows of closed gunports
    hull = "M250 470 L1200 470 Q1250 470 1248 520 L1200 620 Q1190 644 1150 644 L330 644 Q284 644 262 610 L240 540 Q232 470 250 470 Z"
    b += path(hull, "#1d1b1f")
    b += rect(252, 508, 966, 24, "#c59a3a") + rect(252, 580, 950, 24, "#c59a3a")
    for yy, hh in ((480, 22), (548, 22), (614, 18)):
        for px in range(300, 1190, 56):
            b += rect(px, yy, 28, hh, "#2b2622", 0, 'stroke="#8a7a5a" stroke-width="2"')
    # upper deck shed and the lit stern cabin windows
    b += path("M312 410 L1186 410 L1150 376 L350 376 Z", "#5a4632") + rect(330, 408, 826, 62, "#3a2e26")
    for wx in (352, 392, 432):
        b += rect(wx, 424, 26, 30, "#ffc873")
    for wx in (740, 780, 820, 1000, 1040):
        b += rect(wx, 426, 22, 26, "#2a2420")
    # stumps of the masts
    for mx in (430, 760, 1080):
        b += rect(mx, 300, 22, 80, "#4a3a2c") + rect(mx - 8, 296, 38, 8, "#3a2a20")
    # stovepipe with smoke
    b += rect(880, 330, 14, 50, "#2a2420") + ell(890, 312, 16, 9, "#9aa0a8", op(.5)) + ell(910, 290, 22, 12, "#9aa0a8", op(.4)) + ell(932, 268, 28, 14, "#9aa0a8", op(.3))
    # gangway ladder down the side
    b += rect(1000, 470, 40, 8, "#6a4a2a") + line(1010, 474, 1046, 640, "#6a4a2a", 10)
    for k in range(6):
        yy = 500 + k * 22
        b += line(1014 + k * 5, yy, 1034 + k * 5, yy, "#8a6a3a", 3)
    # small rowing boats tied alongside
    for bx, by, sc in ((470, 672, 1.0), (940, 690, 0.9), (1110, 704, 0.8)):
        b += line(bx - 8, 640, bx - 8, by - 8, "#2a2a2a", 3)
        b += g(path("M-70 0 L70 0 L48 22 L-52 22 Z", "#4a3020") + rect(-40, -6, 80, 5, "#7a5a3a") + line(-54, 4, -96, -14, "#5a4030", 6) + line(54, 4, 96, -14, "#5a4030", 6), bx, by, sc)
    # water ripples
    for _ in range(34):
        x, y = r.uniform(0, W), r.uniform(660, 890)
        b += line(x, y, x + r.uniform(30, 90), y, "#c8d4cc", 2, op(f"{r.uniform(.2, .45):.2f}"))
    # the soft smoke
    b += ell(1000, 240, 200, 16, "#e6eaee", op(.12))
    return b


# ---------------------------------------------------------------- Spithead
def f3h_crest(x, y, w, h, col="#070d1a", foam="#eef4fb"):
    """A breaking wave: dark body with a white-crested top."""
    b = path(f"M{x} {y} Q{x + w * .5:.0f} {y - h * 2:.0f} {x + w} {y} Z", col)
    b += path(f"M{x + w * .2:.0f} {y - h * .9:.0f} Q{x + w * .45:.0f} {y - h * 1.9:.0f} {x + w * .62:.0f} {y - h * 1.1:.0f}", "none", foam, 9, op(.9))
    b += circ(x + w * .6, y - h * 1.2, 5, foam, op(.8)) + circ(x + w * .38, y - h * 1.3, 4, foam, op(.6))
    return b


def spithead_night_lights():
    r = R(309)
    b = vgrad(0, 0, W, 560, "#060a18", "#0f1a33", "#1f2d4c")
    for _ in range(70):
        y = r.uniform(0, 240)
        b += circ(r.uniform(0, W), y, r.uniform(1.2, 2.6), "#f4efe0", op(f"{r.uniform(.4, 1):.2f}"))
    b += moon(360, 170, 54)
    # torn black clouds over the moon
    for cx, cy, rx, ry in ((330, 196, 170, 24), (520, 132, 190, 20), (150, 80, 140, 16), (940, 90, 240, 22), (1260, 200, 200, 26), (700, 250, 180, 18)):
        b += ell(cx, cy, rx, ry, "#03050b", op(.9))
    # the Isle of Wight line and a small lighthouse light
    b += path("M0 560 L140 540 L300 548 L460 526 L640 544 L820 532 L1000 556 L1200 548 L1600 566 L1600 590 L0 590 Z", "#0b1218")
    b += lighthouse(470, 530, 0.14, lit=True)
    # the sea
    b += vgrad(0, 540, W, 360, "#0c1a2c", "#040812")
    for y, w, h, col in ((600, 260, 22, "#0d1c34"), (680, 320, 34, "#0a1628"), (770, 380, 46, "#070f1e"), (880, 460, 56, "#05090f")):
        x = -40
        while x < W + 40:
            b += f3h_crest(x + r.uniform(-30, 30), y + r.uniform(-8, 8), w * r.uniform(.8, 1.2), h * r.uniform(.8, 1.2), col)
            x += w * r.uniform(.7, 1.0)
    # the frigate, heeling, two lanterns on the stern gallery
    inner = frigate(0, 0, 1.0, 1, sails=False) + lantern(-240, -150, 1.0) + lantern(-212, -150, 1.0)
    b += f'<g transform="rotate(-4 1150 700)">' + g(inner, 1150, 700, 0.8, 1) + "</g>"
    # yellow glow reflected on the black water under the lanterns
    b += ell(958, 726, 70, 16, "#ffcc66", op(.3)) + ell(982, 734, 54, 12, "#ffcc66", op(.25))
    for _ in range(14):
        x, y = r.uniform(930, 1010), r.uniform(724, 800)
        b += line(x, y, x + r.uniform(16, 40), y, "#ffd27a", 2, op(f"{r.uniform(.3, .6):.2f}"))
    # spray and foreground crests
    for _ in range(26):
        x, y = r.uniform(780, 1440), r.uniform(690, 760)
        b += path(f"M{x:.0f} {y:.0f} q8 -18 16 0", "none", "#f0f6ff", 3, op(f"{r.uniform(.5, .9):.2f}"))
    b += path("M-40 900 C120 780 260 760 360 820 C440 760 560 800 600 900 Z", "#08111f")
    b += path("M120 800 q50 -40 100 -4", "none", "#f0f6ff", 10, op(.9)) + path("M380 830 q40 -34 88 -6", "none", "#f0f6ff", 9, op(.8))
    b += circ(90, 760, 8, "#f4f8ff", op(.8)) + circ(470, 780, 6, "#f4f8ff", op(.7))
    return b


# ---------------------------------------------------------------- Morning room
def english_morning_room():
    r = R(312)
    b = rect(0, 0, W, 640, "#e6d8c2")
    b += "".join(rect(x, 0, 6, 540, "#c8b498", 0, op(.6)) for x in range(20, W, 60))
    b += rect(0, 520, W, 26, "#8a6a4a") + rect(0, 546, W, 94, "#b09a7a")
    b += glow(640, 380, 700, "#ffd8a0", .35)
    # floor
    b += vgrad(0, 640, W, 260, "#7a5234", "#4a3020")
    b += "".join(line(0, yy, W, yy, "#3a2414", 2, op(.35)) for yy in range(664, 900, 26))
    # the window with the foggy London morning
    b += rect(1100, 90, 380, 360, "#5a4a3a", 4)
    b += vgrad(1120, 110, 340, 320, "#8a98a8", "#c8d0d8")
    for x in range(1140, 1460, 52):
        ht = r.uniform(170, 230)
        b += rect(x, 430 - ht, 26, ht, "#505460") + rect(x - 4, 420 - ht, 34, 18, "#3e4250")
    b += path("M1120 330 L1200 300 L1280 320 L1360 296 L1460 326 L1460 430 L1120 430 Z", "#6a7280", None, 0, op(.8))
    b += ell(1290, 260, 260, 40, "#eef2f6", op(.45)) + ell(1290, 390, 220, 30, "#eef2f6", op(.5))
    b += line(1290, 110, 1290, 430, "#5a4a3a", 8) + line(1120, 270, 1460, 270, "#5a4a3a", 6)
    # white curtains and the rod
    b += path("M1090 90 L1150 90 C1140 240 1150 340 1110 460 L1080 460 C1100 330 1080 220 1090 90 Z", "#f4efe4")
    b += path("M1510 90 L1470 90 C1480 240 1470 340 1500 460 L1530 460 C1510 330 1530 220 1510 90 Z", "#f4efe4")
    b += rect(1080, 84, 440, 10, "#b58a42")
    # warm dawn light falling on the floor
    b += path("M1120 430 L1480 430 L1520 640 L1000 640 Z", "#ffe6b8", None, 0, op(.12))
    # door, escutcheon and bell-pull on the wall
    b += rect(930, 190, 110, 450, "#5a3a24", 4) + rect(946, 210, 78, 170, "#6a4a30", 3) + rect(946, 410, 78, 200, "#6a4a30", 3)
    b += circ(1020, 430, 7, "#d9b24c")
    b += circ(1070, 260, 14, "#c9a24c") + line(1070, 276, 1070, 480, "#8a6a3a", 4) + ell(1070, 490, 12, 18, "#d9b24c") + circ(1070, 512, 6, "#8a6a3a")
    # brass bed with white eiderdown
    b += rect(56, 250, 250, 14, "#d9b24c") + rect(56, 340, 250, 8, "#d9b24c") + rect(56, 250, 16, 190, "#c9a24c") + rect(290, 250, 16, 190, "#c9a24c")
    for k in range(8):
        b += circ(64 + k * 34, 250, 6, "#f4e09a")
    b += rect(40, 420, 440, 40, "#7a5a3a", 4)
    b += path("M40 440 Q250 410 470 440 L480 560 Q250 580 30 560 Z", "#fdfbf6", "#d8d0c0", 3)
    for k in range(6):
        b += line(70 + k * 70, 452, 60 + k * 72, 556, "#d8d0c0", 3, op(.7))
    b += ell(120, 438, 56, 20, "#ffffff", op(.9)) + ell(210, 430, 58, 22, "#ffffff", op(.9))
    b += rect(50, 560, 16, 80, "#3a2a1c") + rect(440, 560, 16, 80, "#3a2a1c")
    # bedside table with brass alarm clock
    b += rect(490, 530, 110, 14, "#8a6a40") + rect(500, 544, 90, 96, "#6a4a30")
    b += rect(530, 518, 30, 12, "#c9a24c") + circ(545, 496, 30, "#d9b24c") + circ(545, 496, 22, "#fff8e8")
    b += line(545, 496, 545, 482, "#3a2a1c", 3) + line(545, 496, 556, 502, "#3a2a1c", 3)
    b += circ(512, 474, 11, "#c9a24c") + circ(578, 474, 11, "#c9a24c")
    # washstand: marble top, white jug, basin and steam
    b += rect(610, 470, 220, 18, "#e8e4dc") + rect(620, 488, 200, 150, "#8a6a4a", 3)
    b += line(720, 490, 720, 636, "#6a4a30", 3)
    b += path("M660 470 C650 430 660 400 690 396 C720 400 730 430 720 470 Z", "#fbfaf6") + path("M716 420 q24 4 18 26 q-6 12 -18 14", "none", "#fbfaf6", 8)
    b += ell(780, 468, 62, 14, "#f8f6f0") + ell(780, 462, 48, 9, "#dfe8ee") + ell(780, 462, 40, 6, "#9fc2d6", op(.7))
    b += path("M770 430 q-16 -30 0 -54 q16 -26 2 -50", "none", "#ffffff", 5, op(.5)) + path("M796 430 q-12 -26 2 -48 q12 -22 0 -40", "none", "#ffffff", 4, op(.4))
    # small gas ring with a copper kettle
    b += rect(860, 520, 110, 12, "#6a4a30") + ell(905, 512, 40, 10, "#2a2a2a")
    b += ell(905, 512, 32, 6, "#6aa0ff", op(.6))
    b += ell(900, 470, 40, 34, "#c07a40") + ell(900, 438, 14, 5, "#d89050") + path("M938 478 L976 440", "none", "#c07a40", 8)
    b += path("M870 452 Q900 400 930 452", "none", "#8a5a30", 6)
    # tin hip bath on the floor
    b += path("M170 720 Q280 690 400 720 L380 800 Q280 820 190 800 Z", "#b8c0c8")
    b += ell(285, 718, 115, 22, "#d8dce2") + ell(285, 722, 100, 16, "#8a96a0")
    b += rect(146, 716, 14, 20, "#9aa4ae") + rect(390, 716, 14, 20, "#9aa4ae")
    # patterned carpet runner
    b += rect(470, 700, 760, 64, "#7a2a2c", 4) + rect(480, 708, 740, 48, "none", 0, 'stroke="#d8a858" stroke-width="3"')
    for x in range(500, 1220, 36):
        b += circ(x, 732, 6, "#d8a858") + circ(x + 18, 716, 3, "#e0b870") + circ(x + 18, 748, 3, "#e0b870")
    # cast-iron coal stove glowing orange
    b += glow(1370, 600, 320, "#ff8a30", .45)
    b += rect(1290, 540, 150, 110, "#2a2424", 6) + rect(1280, 528, 170, 14, "#3a3030") + rect(1344, 440, 14, 90, "#3a3030")
    b += rect(1330, 570, 50, 46, "#ff8a2a") + rect(1336, 576, 38, 34, "#ffc060") + rect(1300, 650, 20, 12, "#1a1414") + rect(1410, 650, 20, 12, "#1a1414")
    # warm steam wisps rising in the room
    b += path("M1020 560 q-10 -18 0 -30", "none", "#ffffff", 4, op(.2))
    return b


# ---------------------------------------------------------------- Manor in the snow
def f3h_spruce(x, base, h, col="#2a4a3a"):
    b = rect(x - 4, base - h * .12, 8, h * .12, "#3a2a20")
    for k in range(3):
        top = base - h + k * h * .25
        bot = top + h * .5
        wdt = h * (.28 - k * .06)
        b += path(f"M{x} {top:.0f} L{x + wdt:.0f} {bot:.0f} L{x - wdt:.0f} {bot:.0f} Z", col)
        b += path(f"M{x} {top:.0f} L{x - wdt * .35:.0f} {top + h * .14:.0f} L{x + wdt * .35:.0f} {top + h * .14:.0f} Z", "#f4f8ff")
    return b


def f3h_birch(x, base, h):
    b = rect(x - 5, base - h, 10, h, "#eeeae2")
    for yy in range(int(base - h + 30), int(base - 10), 46):
        b += rect(x - 3, yy, 6, 8, "#3a3a40", 0, op(.7))
    for k in range(4):
        yy = base - h * (.5 + k * .12)
        b += line(x, yy, x + 22 - k * 3, yy - 26, "#eeeae2", 3) + line(x, yy + 10, x - 20 + k * 2, yy - 20, "#eeeae2", 3)
    return b


def f3h_barn(x, y):
    b = rect(x, y - 90, 200, 90, "#5a3a26") + path(f"M{x-14} {y-86} L{x+100} {y-140} L{x+214} {y-86} Z", "#3a4a3a")
    b += path(f"M{x} {y-92} L{x+100} {y-142} L{x+200} {y-92} L{x+194} {y-84} L{x+100} {y-134} L{x+6} {y-84} Z", "#f4f8ff")
    b += rect(x + 80, y - 60, 40, 60, "#3a2418") + rect(x + 80, y - 60, 3, 60, "#ffc873")
    for lx in range(x + 10, x + 200, 24):
        b += line(lx, y - 90, lx, y, "#4a2c1a", 2, op(.5))
    return b


def manor_snow_evening():
    r = R(132)
    b = vgrad(0, 0, W, 560, "#2e3a6e", "#6a6ea8", "#c088a8", "#f0a8b0")
    b += glow(900, 500, 420, "#f8b8c0", .35)
    b += hill(470, "#a8b4d8", 3, 26)
    for x, base, h in ((60, 540, 230), (150, 520, 190), (1520, 530, 240), (1590, 520, 200)):
        b += f3h_spruce(x, base, h, "#34506a")
    b += vgrad(0, 520, W, 380, "#e6ecf8", "#b8c4e0")
    b += ell(240, 760, 240, 52, "#a8bce0") + ell(240, 762, 200, 38, "#c4d4ee")
    for k in range(8):
        b += line(90 + k * 46, 752 + (k % 3) * 10, 130 + k * 46, 752 + (k % 3) * 10, "#8ea0cc", 2, op(.6))
    # long blue shadows on the snow
    b += path("M500 560 L340 760 L380 770 L560 580 Z", "#6a7aa8", None, 0, op(.4))
    b += path("M1200 570 L1080 720 L1120 730 L1240 580 Z", "#6a7aa8", None, 0, op(.35))
    # the manor: long log house, green roof with snow, portico
    b += rect(500, 430, 640, 130, "#6a4228")
    for yy in range(446, 560, 14):
        b += line(500, yy, 1140, yy, "#4a2c1a", 2, op(.5))
    b += path("M480 436 L1160 436 L1120 396 L520 396 Z", "#3a5a40")
    b += path("M524 396 L1116 396 L1100 382 L540 382 Z", "#f4f8ff") + path("M486 432 L1154 432 L1148 420 L492 420 Z", "#f4f8ff")
    b += glow(820, 480, 380, "#ffc873", .35)
    # windows with frames, lit
    for wx in (520, 580, 640, 900, 960, 1020, 1080):
        lit = r.random() > .2
        b += rect(wx - 4, 456, 52, 68, "#efe9dc") + rect(wx, 460, 44, 60, "#ffc873" if lit else "#c89a50")
        b += line(wx + 22, 460, wx + 22, 520, "#efe9dc", 3) + line(wx, 490, wx + 44, 490, "#efe9dc", 3)
    # portico with columns and pediment
    b += path("M736 352 L904 352 L820 298 Z", "#e6dccb") + rect(732, 344, 176, 10, "#efe9dc")
    for cx in (748, 780, 840, 872):
        b += rect(cx, 354, 14, 96, "#efe9dc")
    b += rect(730, 450, 180, 12, "#e6e0d0") + rect(720, 462, 200, 22, "#e6e0d0")
    b += rect(808, 470, 24, 6, "#ffc873")
    # hanging lantern by the porch
    b += glow(820, 392, 120, "#ffc873", .7) + line(820, 346, 820, 374, "#2a2418", 3)
    b += rect(808, 374, 24, 30, "#2e2418") + rect(812, 378, 16, 22, "#ffd978") + path("M804 374 L820 360 L836 374 Z", "#2e2418")
    # the stout chimney and its thread of smoke
    b += rect(1070, 300, 44, 120, "#5a3a2a") + rect(1062, 292, 60, 12, "#3a2a20")
    b += path("M1092 290 C1070 250 1120 220 1100 180 C1090 150 1130 130 1140 100", "none", "#d8d8e6", 6, op(.5))
    b += ell(1092, 270, 26, 14, "#d8d8e6", op(.35)) + ell(1110, 236, 30, 16, "#d8d8e6", op(.25))
    # barn and granary on the right
    b += f3h_barn(1200, 560)
    b += rect(1440, 500, 100, 60, "#5a3a26") + path("M1430 504 L1490 466 L1550 504 Z", "#4a3a2a") + rect(1446, 560, 8, 30, "#3a2418") + rect(1526, 560, 8, 30, "#3a2418")
    # birch alley on the left
    for x, base, h in ((30, 690, 430), (110, 650, 380), (190, 620, 340), (262, 600, 300), (330, 585, 270), (390, 572, 240)):
        b += f3h_birch(x, base, h)
    # sleigh with empty shafts in the yard
    b += ell(760, 866, 200, 16, "#5a6a90", op(.4))
    b += line(610, 820, 470, 760, "#5a3a24", 10) + line(640, 840, 500, 792, "#5a3a24", 10)
    b += path("M600 760 L880 760 C900 760 912 780 900 800 L860 840 L620 840 C600 820 596 790 600 760 Z", "#7a2a2a")
    b += rect(600, 786, 270, 8, "#d9b24c") + rect(640, 740, 180, 22, "#4a2c1c")
    b += path("M630 740 Q660 690 700 738", "none", "#4a2c1c", 8)
    b += path("M560 860 Q700 880 920 862 L930 874 Q700 896 556 872 Z", "#3a2a20")
    # a few snow flakes in the air
    for _ in range(60):
        b += circ(r.uniform(0, W), r.uniform(0, 500), r.uniform(1, 2.6), "#ffffff", op(f"{r.uniform(.3, .8):.2f}"))
    return b


# ---------------------------------------------------------------- Channel morning
def f3h_swell(y, col, seed, n, amp=22, foam="#f4fbff"):
    """A rolling swell band with white crests along its top."""
    r = R(seed)
    b = hill(y, col, seed, amp)
    for _ in range(n):
        x = r.uniform(-50, W)
        yy = y + r.uniform(-amp, amp * .5)
        b += path(f"M{x:.0f} {yy:.0f} q{r.uniform(50, 90):.0f} -{r.uniform(16, 30):.0f} {r.uniform(110, 170):.0f} {r.uniform(-4, 6):.0f}",
                  "none", foam, 4, op(f"{r.uniform(.5, .9):.2f}"))
    return b


def channel_morning():
    r = R(319)
    b = vgrad(0, 0, W, 500, "#7fa6c8", "#bcd6e6", "#f4e2c4", "#f8d8b8")
    # torn pink-grey clouds clearing to blue
    for cx, cy, rx, ry, col in ((1200, 130, 260, 14, "#c9b4bc"), (1450, 200, 200, 12, "#b8a8b4"), (1100, 300, 300, 10, "#c9b4bc"),
                                (300, 110, 200, 12, "#d8c8d0"), (620, 210, 170, 9, "#c9b4bc"), (1520, 330, 160, 8, "#b8a8b4"),
                                (900, 360, 240, 8, "#d0bcc4")):
        b += ell(cx, cy, rx, ry, col, op(.8))
    b += sun(1280, 448, 70, "#fff4d0")
    # far pale cliff on the left, with the lighthouse on its rock
    b += path("M0 470 L60 430 L160 420 L240 452 L330 436 L420 470 L470 500 L0 500 Z", "#d4cabb")
    b += path("M60 430 L120 452 L90 470 Z", "#b0a494", None, 0, op(.6)) + path("M300 440 L360 462 L330 470 Z", "#b0a494", None, 0, op(.6))
    b += path("M190 480 L210 468 L250 466 L276 478 L292 500 L180 500 Z", "#8a8478")
    b += lighthouse(236, 470, 0.55, lit=False)
    # the sea: rolling swells with white crests
    b += vgrad(0, 470, W, 430, "#4a9aa8", "#1c5a76", "#123e5c")
    b += f3h_swell(520, "#3f8ea0", 4, 14, 14)
    b += f3h_swell(580, "#2f7a92", 5, 16, 20)
    b += f3h_swell(650, "#246a84", 6, 18, 24)
    # the frigate in full sail, heeling
    inner = frigate(0, 0, 1.0, 1, sails=True)
    b += f'<g transform="rotate(4 1000 640)">' + g(inner, 1000, 640, 0.7, 1) + "</g>"
    b += path("M800 652 Q900 664 1010 650", "none", "#f4fbff", 6, op(.6))
    b += f3h_swell(730, "#1c5878", 7, 20, 30)
    b += f3h_swell(830, "#164a68", 8, 22, 36)
    # gulls
    for gx, gy in ((560, 280), (620, 262), (680, 300), (760, 240), (900, 290)):
        b += path(f"M{gx} {gy} q7 -7 14 0 q7 -7 14 0", "none", "#ffffff", 3, op(.9))
    return b

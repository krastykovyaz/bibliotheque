#!/usr/bin/env python3
"""We, block 4, no-people pictures (from plan_4.json, entries with "people": false). Each function returns the SVG body (no <svg> wrapper), 1600x900.
No people, flat colour, no text: integral_ship() letters the hull with INTEGRAL, so _ship() strips that text element."""
from we_common import *
import math
import re


def _ship(x, y, s=1.0, flames=False):
    return re.sub(r'<text[^>]*>INTEGRAL</text>', '', integral_ship(x, y, s, 1, 0, flames))


# ---------------------------------------------------------------- the Ancient House bedroom
def ancient_bedroom():
    fy = 650
    b = rect(0, 0, W, fy, "#6a2c22")
    # brick courses, a worn plaster band
    for j in range(0, fy, 34):
        off = 60 if (j // 34) % 2 else 0
        for i in range(-1, 16):
            b += rect(i * 120 + off + 2, j + 2, 116, 30, mix("#7e3626", "#5a2218", ((i * 7 + j) % 5) / 5), 2, op(.55))
    b += rect(0, 300, W, 110, "#c8a07a", 0, op(.26))
    b += vgrad(0, fy, W, H - fy, "#8a5630", "#4a2614") + "".join(line(x, fy, x - 90, H, "#3a1a0c", 3, op(.5)) for x in range(0, 1800, 120))
    b += rect(0, fy - 22, W, 22, "#5a3018")
    # the window (the light comes from it)
    b += rect(460, 50, 180, 210, "#ffe9a0", 4) + rect(460, 50, 180, 210, "none", 4, 'stroke="#4a2614" stroke-width="10"') + line(550, 50, 550, 260, "#4a2614", 8) + line(460, 150, 640, 150, "#4a2614", 8)
    # the bed on the left
    b += rect(30, 390, 210, 170, "#5a2e16", 6) + rect(50, 410, 170, 130, "#6a3a1e", 4)
    b += rect(20, 560, 520, 90, "#7a4422", 8) + rect(40, 530, 480, 40, "#f4eee0", 10)
    b += ell(130, 520, 64, 20, "#fbf8ee") + ell(130, 520, 64, 20, "none", 'stroke="#d8cdb8" stroke-width="2"')
    b += path("M200 528 L520 528 L540 602 L200 612 Z", "#6a3e22") + line(340, 528, 350, 606, "#4a2a16", 3) + line(430, 528, 438, 604, "#4a2a16", 2, op(.6))
    # the old mirror on its stand, in the middle
    b += path("M735 480 L705 650 M775 480 L805 650", "none", "#5a3a22", 8) + rect(686, 180, 136, 300, "#6a4a2a", 8)
    b += rect(702, 196, 104, 268, "#c8b8a8") + path("M720 212 L760 212 L728 440 L712 440 Z", "#ffffff", e=op(.35))
    b += rect(686, 180, 136, 300, "none", 8, 'stroke="#c8a040" stroke-width="3"')
    # wardrobe on the right, its mirror door slightly open
    b += rect(1150, 240, 330, 410, "#4a2a1c", 6) + rect(1170, 260, 130, 370, "#5a3424", 4) + rect(1170, 260, 130, 370, "none", 4, 'stroke="#2a1a12" stroke-width="3"')
    b += path("M1380 250 L1446 270 L1446 640 L1380 650 Z", "#9a7c6a") + path("M1392 270 L1416 280 L1402 480 L1388 470 Z", "#ffffff", e=op(.22))
    b += circ(1372, 438, 13, "none", 'stroke="#d8b040" stroke-width="5"') + rect(1368, 450, 7, 42, "#d8b040") + rect(1368, 476, 11, 5, "#d8b040") + rect(1368, 486, 9, 5, "#d8b040")
    b += circ(1366, 432, 3, "#fff6c0") + glow(1372, 440, 46, "#fff0a0", .5)
    # a yellow lamp between the mirror and the bed
    b += yellow_lamp(600, 650, .6)
    # the washbasin in the right foreground, one drop falling
    b += rect(1392, 740, 56, 160, "#f0f0ea", 6) + ell(1420, 892, 90, 14, "#dcdcd4")
    b += ell(1420, 716, 120, 34, "#fbfbf6") + ell(1420, 712, 100, 22, "#d6e6ee")
    b += rect(1410, 626, 14, 44, "#c8ccd0", 4) + path("M1417 628 Q1417 604 1442 612", "none", "#c8ccd0", 7)
    b += ell(1442, 648, 3.5, 7, "#9fd0f0") + ell(1442, 710, 16, 4, "none", 'stroke="#9fd0f0" stroke-width="2"')
    # the shaft of sunlight across the bed and the floor
    b += path("M460 260 L640 260 L960 900 L520 900 Z", "#ffd070", e=op(.2)) + path("M500 260 L620 260 L840 900 L600 900 Z", "#fff0b0", e=op(.16))
    b += glow(560, 240, 260, "#ffe8a0", .35)
    r = R(12)
    b += "".join(circ(r.uniform(470, 980), r.uniform(280, 880), r.uniform(1.6, 3), "#fff4c8", op(f"{r.uniform(.35, .8):.2f}")) for _ in range(34))
    b += rect(0, 560, W, 340, "#2a1830", 0, op(.16))
    return b


# ---------------------------------------------------------------- the ancient corridor under the city
def mephi_corridor():
    b = rect(0, 0, W, H, "#0c0810")
    b += f'<g transform="translate(800 0) scale(.86 1) translate(-800 0)">{tunnel(False)}</g>'
    b += rect(0, 0, W, H, "#0a0614", 0, op(.35))
    # the far vault lamps: a crown line and two spring lines, trembling, receding to the pinpoint
    r = R(21)
    for i in range(2, 26):
        f = .8 ** i
        yc = 430 - 640 * f
        ys = 430 - 180 * f
        xs = 420 * f
        j = 1 + r.uniform(-.1, .1)
        b += glow(800, yc, (110 * f + 24) * j, "#ffcf70", .5) + circ(800, yc, 4 * f + 1.7, "#fff0b0")
        if i % 2 == 0:
            b += glow(800 - xs, ys, 60 * f + 12, "#ffcf70", .4) + circ(800 - xs, ys, 3 * f + 1.4, "#ffe490")
            b += glow(800 + xs, ys, 60 * f + 12, "#ffcf70", .4) + circ(800 + xs, ys, 3 * f + 1.4, "#ffe490")
    # the heavy grey iron door at the far end
    b += rect(770, 394, 60, 90, "#4a4c54") + rect(770, 394, 60, 90, "none", 0, 'stroke="#2a2c34" stroke-width="3"')
    b += line(828, 394, 828, 484, "#ffd870", 2.5, op(.95)) + line(770, 484, 830, 484, "#ffd870", 2, op(.6))
    b += glow(800, 430, 220, "#b8b0d0", .3) + ell(800, 430, 170, 34, "#c8c0d8", op(.14))
    # rust smears on the left wall, where a hand scraped
    for k in range(16):
        x, y = 60 + r.uniform(0, 330), 300 + r.uniform(0, 330)
        b += ell(x, y, r.uniform(8, 22), r.uniform(14, 40), "#7a3a24", op(f"{r.uniform(.18, .34):.2f}"))
    b += path("M150 330 q24 60 6 124", "none", "#8a3a20", 6, op(.35)) + path("M250 380 q20 46 2 92", "none", "#8a3a20", 5, op(.3))
    # a puddle with the lamps in it
    b += ell(640, 820, 220, 26, "#1e1a2a") + ell(640, 818, 190, 18, "#3a3450", op(.6))
    b += "".join(circ(x, 818, 5, "#ffcf70", op(.6)) for x in (560, 640, 720))
    return b


# ---------------------------------------------------------------- the empty glass avenue
def empty_avenue():
    b = avenue("day")
    b += rect(0, 0, W, H, "#f6a0b0", 0, op(.12)) + glow(180, 380, 620, "#ffc880", .5)
    b += glow(300, 560, 700, "#ffb8c8", .22)
    # long soft shadows from the houses
    b += path("M0 520 L320 520 L560 900 L0 900 Z", "#2a3a5a", e=op(.12))
    b += path("M1600 560 L1280 560 L1000 900 L1600 900 Z", "#2a3a5a", e=op(.1))
    # the low sun lays a pink-gold patch on the glass pavement
    b += path("M-50 900 L420 640 L560 640 L120 900 Z", "#ffd0b8", e=op(.42))
    # a few pink sparks on the facades
    r = R(30)
    b += "".join(circ(x, y, r.uniform(2.5, 4), "#ff9ac0", op(f"{r.uniform(.5, .85):.2f}")) for x, y in
                 [(r.uniform(0, 540), r.uniform(180, 380)) for _ in range(14)] + [(r.uniform(1060, 1600), r.uniform(180, 380)) for _ in range(14)])
    # the golden spire of the accumulator tower at the vanishing point, the green line of the Wall
    b += glow(800, 250, 130, "#ffe090", .4)
    b += path("M792 400 L794 250 L786 210 L800 120 L814 210 L806 250 L808 400 Z", "#e6b85a", e=op(.95))
    b += circ(800, 116, 8, "#fff0a0") + line(786, 220, 814, 220, "#fff0a0", 2, op(.7))
    b += rect(560, 396, 480, 8, "#3f8a4a", 0, op(.9)) + rect(560, 392, 480, 3, "#78b85c", 0, op(.8))
    # one glass lamp post on the near right, and dry paper leaves on the pavement
    b += lamp_post(1400, 790, 1.1)
    for x, y, rt in ((300, 820, 20), (640, 860, -30), (980, 780, 60), (1180, 870, 10), (520, 740, -50)):
        b += ell(x, y, 12, 5, "#f0e6d4", f'transform="rotate({rt} {x} {y})" opacity=".85"')
    return b


# ---------------------------------------------------------------- the engine test on the dock
def integral_engine_test():
    b = dock(ship=False)
    # the cradle struts, and the blue shadows of the gantries on the glass
    b += path("M120 640 L400 640 L470 900 L60 900 Z", "#5a7aa8", e=op(.2)) + path("M1520 640 L1260 640 L1200 900 L1600 900 Z", "#5a7aa8", e=op(.2))
    b += "".join(path(f"M{x-34} 650 L{x} 566 L{x+34} 650 Z", "#6e7884") + line(x, 566, x, 650, "#aab6c4", 6) for x in (420, 640, 960, 1180))
    # the blast: a soft billow of soot-smoke and the jet from the stern, rolling right behind the ship
    r = R(44)
    b += "".join(ell(x, y, r.uniform(80, 130), r.uniform(50, 80), "#4a4e58", op(f"{r.uniform(.45, .7):.2f}")) for x, y in
                 [(260 + k * 72 + r.uniform(-20, 20), 470 + r.uniform(-40, 40)) for k in range(14)])
    b += glow(400, 556, 220, "#ff9a30", .55)
    b += path("M410 540 C330 500 220 500 120 548 C220 580 330 590 410 575 Z", "#ff9a30") + path("M410 556 C340 540 260 540 190 556 C260 566 340 570 410 566 Z", "#fff0a0")
    b += _ship(800, 650, 1.05)
    # the fan-shaped pale scorched mark on the glass floor, a few specks of ash
    b += path("M1180 900 L1300 800 Q1400 770 1480 790 L1560 900 Z", "#d8ccc0", e=op(.45))
    b += path("M1240 900 L1320 830 Q1390 812 1440 840 L1480 900 Z", "#7a6a64", e=op(.22))
    r2 = R(55)
    b += "".join(circ(r2.uniform(1220, 1520), r2.uniform(820, 900), r2.uniform(1, 2.2), "#4a4440", op(.6)) for _ in range(12))
    return b


# ---------------------------------------------------------------- the accumulator tower, looking down
def accumulator_parapet():
    b = vgrad(0, 0, W, H, "#2f78d0", "#8ec8f0", "#e4f4fc")
    b += glow(180, 60, 620, "#fff4d0", .55)
    # the glass city far below: rows of small cubes, smaller and further towards the top
    r = R(16)
    b += vgrad(0, 150, W, 750, "#d4e8f8", "#7fb0dc") + "".join(line(800 + (x - 800) * 3, 150, x, 900, "#ffffff", 2, op(.35)) for x in range(-1600, 3200, 260))
    for j in range(12):
        t = j / 11
        y = 170 + 470 * t ** 1.7
        cw = 8 + 56 * t
        ch = cw * .55
        x = -r.uniform(0, cw)
        while x < W:
            hh = ch * r.uniform(.7, 1.3)
            c = mix("#cfe6f6", "#ffffff", r.uniform(0, .5))
            b += rect(x, y - hh, cw * .85, hh, c, 0, op(.9)) + rect(x, y - hh, cw * .85, hh * .3, "#ffffff", 0, op(.5))
            x += cw * 1.25 + r.uniform(2, 10)
    # the green ring of the Wall
    b += ell(800, 450, 520, 210, "none", 'stroke="#3f8a4a" stroke-width="30" opacity=".75"')
    # the tiny lamps of the city
    b += "".join(circ(r.uniform(60, 1540), r.uniform(300, 620), 2.6, "#ffe488", op(f"{r.uniform(.5, .9):.2f}")) for _ in range(60))
    # the gold metal of the tower, a beam going down past the viewer
    b += path("M1600 0 L1520 0 L1300 640 L1344 660 Z", "#d8b050") + path("M1560 0 L1544 0 L1332 650 L1340 652 Z", "#fff0b0", e=op(.6))
    # thin clouds below the viewer
    b += "".join(ell(x, y, r.uniform(180, 320), r.uniform(12, 22), "#ffffff", op(f"{r.uniform(.3, .45):.2f}")) for x, y in ((260, 470), (900, 520), (1300, 430), (620, 580), (1350, 600)))
    # the platform (pale blue glass) below the diagonal edge, the glass handrail above it, steel posts
    b += path("M0 700 L1600 900 L1600 900 L0 900 Z", "#d8ecf8") + line(0, 700, 1600, 900, "#ffffff", 4)
    b += path("M0 630 L1600 830 L1600 900 L0 700 Z", "#e6f6ff", e=op(.35))
    b += line(0, 630, 1600, 830, "#ffffff", 6, op(.9))
    for x in range(40, 1600, 240):
        ye = 700 + .125 * x
        b += line(x, ye, x, ye - 70, "#8e9aa8", 8)
    b += rect(0, 0, W, H, "#ffd890", 0, op(.12))
    return b


# ---------------------------------------------------------------- the balance in the sky
def scales_in_the_blue():
    b = vgrad(0, 0, W, H, "#1c58b8", "#4f98e6", "#b8dcf8")
    b += "".join(path(f"M{x} {y} C{x+160} {y-14} {x+320} {y+10} {x+470} {y-6}", "none", "#ffffff", 3, op(.45)) for x, y in ((120, 120), (700, 90), (980, 250), (260, 360), (1100, 560), (420, 640)))
    b += glow(1380, 140, 300, "#fff6d8", .7) + circ(1380, 140, 40, "#fffbe8")
    cx, py = 800, 330
    L, th = 330, .21
    xl, yl = cx - L * math.cos(th), py - L * math.sin(th)     # the left end, high
    xr, yr = cx + L * math.cos(th), py + L * math.sin(th)     # the right end, low
    BR, IR = "#d8b050", "#4a4e58"
    # hanging ring and the central post
    b += line(cx, py - 20, cx, 200, "#b08a30", 8) + circ(cx, 184, 18, "none", f'stroke="{BR}" stroke-width="6"')
    # strings and pans
    ypl, ypr = yl + 150, yr + 150
    b += line(xl, yl, xl - 75, ypl, "#b08a30", 2.5) + line(xl, yl, xl + 75, ypl, "#b08a30", 2.5)
    b += line(xr, yr, xr - 75, ypr, "#b08a30", 2.5) + line(xr, yr, xr + 75, ypr, "#b08a30", 2.5)
    b += path(f"M{xl-75} {ypl} Q{xl} {ypl+70} {xl+75} {ypl} Z", BR, e=op(.95)) + path(f"M{xr-75} {ypr} Q{xr} {ypr+70} {xr+75} {ypr} Z", BR, e=op(.95))
    # the beam, pivot and end knobs
    b += line(xl, yl, xr, yr, BR, 14) + circ(cx, py, 20, BR) + circ(xl, yl, 9, BR) + circ(xr, yr, 9, BR)
    # the gram weight, a little glass bead, high on the left
    b += circ(xl, ypl - 12, 11, "#f4fbff", 'stroke="#9ec0dc" stroke-width="2"') + circ(xl - 3, ypl - 16, 3, "#ffffff")
    # the ton, a dark iron block, low on the right
    b += rect(xr - 64, ypr - 70, 128, 100, IR, 8) + rect(xr - 64, ypr - 70, 128, 14, "#6e7480", 6)
    # the far world under thin clouds
    r = R(88)
    b += "".join(rect(x, 900 - r.uniform(40, 150), 30, r.uniform(40, 150), "#9ec4e4", 0, op(.8)) for x in range(330, 1290, 44))
    b += path("M620 900 Q800 820 980 900", "none", "#78b85c", 8, op(.8))
    b += "".join(ell(x, y, 160, 28, "#ffffff", op(.55)) for x, y in ((200, 780), (700, 820), (1200, 770), (1450, 700)))
    return b


# ---------------------------------------------------------------- the Zero Cliff at night
def zero_cliff():
    b = vgrad(0, 0, W, 600, "#07050f", "#1a1034", "#2e1f4a") + stars(21, 70, 420)
    b += glow(1560, 560, 380, "#f6d08a", .35)
    b += vgrad(0, 560, W, 340, "#1c1630", "#05040a")
    r = R(9)
    b += "".join(path(f"M{x} {y} q30 -8 60 0 t60 0", "none", "#5a4e7a", 2, op(".35")) for x, y in ((r.uniform(0, 1600), r.uniform(600, 880)) for _ in range(40)))
    # the dawn line on the far horizon
    b += rect(980, 556, 620, 6, "#f4d890", 0, op(.8))
    # the cliff: a thin knife of rock, lilac on the left, black on the right
    b += glow(748, 470, 300, "#a890d8", .32)
    b += path("M752 900 L786 120 L786 900 Z", "#7a68b0", e=op(.9))
    b += path("M786 900 L786 120 L812 900 Z", "#07060c")
    b += line(786, 120, 786, 900, "#f0e8ff", 3, op(.9))
    # the ship sailing round the cliff, with its foam trail
    b += path("M190 715 C140 730 90 730 30 722 L30 732 C90 742 150 742 190 728 Z", "#f4f8ff", e=op(.5))
    b += _ship(360, 720, .45)
    b += circ(330, 700, 2.5, "#ffe488") + circ(430, 698, 2.5, "#ffe488")
    b += "".join(line(x - 30, y, x + 30, y, "#5a4e7a", 2, op(.4)) for x, y in ((120, 790), (420, 840), (1000, 800), (1300, 850)))
    return b

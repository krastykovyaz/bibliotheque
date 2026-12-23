#!/usr/bin/env python3
"""Cathedral Folk, block 8: the pictures without people (Haiku). Each function returns the svg body (1600x900)."""
from leskov_common import *


# ---------------------------------------------------------------- helpers
def _poplar(x, base, h, col):
    return ell(x, base - h * .5, h * .11, h * .5, col) + rect(x - 3, base - h * .06, 6, h * .06, "#1a1410")


def _post_fence_left(seed_col="#4a3424"):
    """Posts and rails along the left verge of the street, receding toward the vanishing point (1120, 600)."""
    out = ""
    tops = []
    for k in range(16):
        t = k / 15
        x = -60 + 1160 * t
        base = 900 - 300 * t - 4
        hh = 40 + 170 * (1 - t)
        ww = 6 + 12 * (1 - t)
        out += rect(x - ww / 2, base - hh, ww, hh, seed_col)
        tops.append((x, base - hh + 10))
    d = "M" + " L".join(f"{x:.0f} {y:.0f}" for x, y in tops)
    return out + path(d, "none", seed_col, 6)


def _post_fence_right(seed_col="#4a3424"):
    out = ""
    tops = []
    for k in range(8):
        t = k / 7 * .62
        x = 900 + 225 * t
        base = 900 - 300 * t - 4
        hh = 40 + 170 * (1 - t)
        ww = 6 + 12 * (1 - t)
        out += rect(x - ww / 2, base - hh, ww, hh, seed_col)
        tops.append((x, base - hh + 10))
    d = "M" + " L".join(f"{x:.0f} {y:.0f}" for x, y in tops)
    return out + path(d, "none", seed_col, 6)


# ---------------------------------------------------------------- the archpriest's house at night
def archpriest_house_night():
    b = starsky(31, 110, 600, "#0a1030", "#25335a")
    b += moon(1330, 170, 34, 1) + circ(1346, 158, 30, "#131a40")
    # distant cathedral with dark domes, right
    b += rect(1300, 400, 200, 80, "#c4cad8") + rect(1288, 300, 44, 180, "#c4cad8") + rect(1468, 300, 44, 180, "#c4cad8")
    b += path("M1288 300 C1288 246 1332 246 1332 300 Z", "#2a2e50") + path("M1468 300 C1468 246 1512 246 1512 300 Z", "#2a2e50")
    b += path("M1352 400 C1352 326 1448 326 1448 400 Z", "#2a2e50") + line(1400, 326, 1400, 300, "#2a2e50", 4) + line(1388, 312, 1412, 312, "#2a2e50", 4)
    b += line(1310, 300, 1310, 270, "#2a2e50", 3) + line(1490, 300, 1490, 270, "#2a2e50", 3)
    b += "".join(rect(x, y, 10, 20, "#2a2a40") for x, y in ((1310, 340), (1400, 360), (1484, 340), (1330, 420), (1450, 420)))
    # the clergy quarter: dark roofs and trees
    b += hill(500, "#1a2a38", 5, 12)
    for i in range(9):
        x0 = 640 + i * 76
        b += path(f"M{x0} 520 L{x0 + 38} {476 - (i % 3) * 12} L{x0 + 76} 520 Z", "#1e2a40" if i % 2 else "#24304a")
    b += tree(110, 600, 300, "#14201e", ("#1c3a34", "#24463e", "#163028"), 3) + tree(1000, 560, 220, "#14201e", ("#1c3a34", "#24463e", "#163028"), 9)
    # the house
    b += rect(540, 520, 380, 120, "#5a4232") + "".join(line(x, 520, x, 640, "#4a3426", 3) for x in range(560, 920, 26))
    b += path("M510 530 L730 428 L950 530 Z", "#1f3d34") + path("M510 530 L950 530", "none", "#16281f", 8)
    b += rect(600, 560, 100, 70, "#ffc873") + line(650, 560, 650, 630, "#4a3426", 5) + line(600, 595, 700, 595, "#4a3426", 5)
    b += rect(790, 560, 80, 70, "#2a2630") + line(830, 560, 830, 630, "#4a3426", 5)
    b += path("M812 600 L862 570 L912 600 Z", "#1f3d34") + rect(820, 600, 10, 40, "#2a1e18") + rect(896, 600, 10, 40, "#2a1e18")
    b += rect(850, 576, 30, 64, "#2a1e18")
    b += glow(650, 600, 300, "#ffc873", .5)
    # lilac bushes, bare, near the fence
    for x, y in ((190, 640), (360, 650), (1040, 650), (1420, 640)):
        b += line(x, y, x - 22, y - 80, "#2a2238", 4) + line(x, y, x + 18, y - 70, "#2a2238", 4) + line(x, y, x + 2, y - 96, "#2a2238", 3)
        b += ell(x - 14, y - 60, 44, 30, "#2c2a40") + ell(x + 20, y - 54, 36, 26, "#302c46")
    # clergy fence, ground and street
    b += vgrad(0, 630, W, 280, "#263428", "#141a18")
    b += fence(60, 1560, 700, "#2e2218")
    b += vgrad(0, 716, W, 184, "#3a3030", "#1a1418")
    b += tufts(8, 720, 900, 26, "#2a3a2a")
    b += ell(650, 800, 130, 22, "#8a7a50", op(.7)) + ell(650, 798, 84, 10, "#ffc873", op(.45))
    b += ell(1000, 858, 180, 26, "#1c1e34", op(.8)) + ell(960, 852, 60, 6, "#e8c890", op(.25))
    # kennel
    b += rect(1200, 740, 160, 110, "#3a2c22", 6) + path("M1190 752 L1280 690 L1370 752 Z", "#2a2018") + ell(1280, 812, 38, 46, "#0a0808")
    b += rect(1196, 848, 168, 12, "#2a2018", 4)
    b += line(0, 690, 1600, 690, "#0c0a10", 3, op(.3))
    return b


# ---------------------------------------------------------------- the drawing-room dressed up
def bizyukina_rooms_dressed():
    b = vgrad(0, 0, W, 660, "#e8b8c0", "#d89aa8") + rect(0, 0, W, 660, "#f0c0c8", e=op(.25))
    b += rect(0, 640, W, 260, "#5a3024") + vgrad(0, 660, W, 240, "#6a3a2a", "#2a1610")
    b += "".join(line(0, 660 + i * 34, W, 660 + i * 34, "#3e2216", 2, op(.6)) for i in range(7))
    # many framed pictures crowded on the walls
    b += frame(110, 110, 170, 130, "#6a4a5a") + frame(310, 90, 130, 170, "#3f5a6a") + frame(470, 130, 180, 120, "#8a5a4a")
    b += frame(160, 290, 150, 120, "#5a6a4a") + frame(340, 300, 120, 150, "#6a3a5a") + frame(490, 280, 160, 130, "#4a4a6a")
    b += frame(60, 470, 130, 110, "#7a4a4a")
    # the window and white curtains with pink lining
    b += window(1120, 90, 300, 380, ("#fbe6c2", "#ffd8e4"), rain=False, seed=4, curtain="#f8f0f4", garden=True)
    b += path("M1100 80 Q1080 300 1120 480 L1138 480 Q1110 300 1134 80 Z", "#f2a0bc") + path("M1440 80 Q1464 300 1424 480 L1442 480 Q1472 300 1456 80 Z", "#f2a0bc")
    b += glow(1270, 300, 720, "#fff0c0", .42)
    b += path("M1120 470 L1420 470 L1560 900 L980 900 Z", "#fff4d0", e=op(.12))
    # fireplace, mantel, black clock and bronze figures
    b += rect(720, 500, 300, 150, "#6a4a4a") + rect(780, 560, 180, 90, "#2a1a18") + rect(700, 480, 340, 24, "#d9b060", 4)
    b += rect(820, 300, 100, 110, "#141218", 10) + circ(870, 350, 34, "#d4b86a") + circ(870, 350, 26, "#141218")
    b += line(870, 350, 870, 372, "#f0e0a0", 3) + line(870, 350, 884, 350, "#f0e0a0", 3)
    b += "".join(circ(x, 438, 5, "#ffd060") for x in (760, 800, 840, 900, 940, 980))
    b += ell(760, 460, 22, 14, "#b08040") + ell(960, 462, 18, 12, "#b08040") + rect(748, 448, 24, 14, "#b08040", 3)
    b += ell(905, 456, 10, 7, "#f4e4d0") + ell(980, 458, 12, 8, "#e0a0a8")
    # embroidered screen beside the fireplace
    b += rect(540, 330, 130, 330, "#e8c8a0", 4) + rect(556, 346, 98, 300, "#f0dcc0")
    for yy in (380, 480, 580):
        b += ell(600, yy, 26, 18, "#b83a4a") + ell(580, yy + 16, 16, 10, "#3a7a46") + ell(620, yy + 14, 16, 10, "#3a7a46")
    b += path("M556 346 L654 346", "none", "#c8a060", 6)
    # trellis with ivy leaning on the wall
    b += rect(20, 300, 12, 360, "#8a6a40") + rect(120, 300, 12, 360, "#8a6a40")
    b += "".join(line(20, 300 + i * 60, 132, 300 + i * 60, "#8a6a40", 4) for i in range(7))
    b += "".join(ell(40 + (i * 37) % 80, 320 + (i * 53) % 320, 16, 10, "#4a8a4a" if i % 2 else "#3a7a3a") for i in range(22))
    # table with lace doily and coloured lamp, a sofa with dust cover pulled half off
    b += table(360, 620, 200, 130, "#fff0f4") + ell(360, 620, 40, 12, "#fffafc")
    b += lamp(360, 616, .72, "#d04878")
    b += sofa(1060, 740, 360, "#8a2a48")
    b += path("M1220 780 Q1280 700 1360 730 L1420 830 L1200 840 Z", "#e8e0ec", e=op(.95))
    b += rect(930, 600, 120, 16, "#c8a060", 4) + rect(930, 616, 120, 8, "#8a5a30")
    # chairs, stepladder and a table with curtain-rings
    b += chair(230, 770, 1.1, "#5a2a3a")
    b += line(1440, 520, 1400, 830, "#b08050", 14) + line(1500, 520, 1460, 830, "#b08050", 14) + line(1420, 640, 1480, 640, "#b08050", 10)
    b += table(800, 780, 220, 100, "#e8e0d0")
    b += "".join(circ(x, 774, 10, "none", 'stroke="#c8a040" stroke-width="5"') for x in (740, 790, 840))
    b += rug(760, 860, 480, "#a03060")
    return b


# ---------------------------------------------------------------- the pen on the floor
def pen_on_the_floor():
    b = vgrad(0, 0, W, 640, "#9a9080", "#b8b0a0") + rect(0, 0, W, 640, "#7a6e5e", e=op(.12))
    b += rect(0, 640, W, 260, "#6a5240") + vgrad(0, 660, W, 240, "#7a5e46", "#3a2a1e")
    b += "".join(line(0, 660 + i * 30, W, 660 + i * 30, "#4e3626", 2, op(.6)) for i in range(9))
    # the small window at left, light falling in a shaft
    b += window(120, 110, 240, 300, ("#c8ccc8", "#e8ecea"), rain=False, seed=3, curtain=None, garden=False)
    b += path("M360 110 L700 110 L940 900 L380 900 Z", "#fff6e0", e=op(.14))
    b += "".join(circ(420 + (i * 91) % 500, 200 + (i * 137) % 520, 2 + i % 3, "#fff8e8", op(f"{.3 + (i % 4) * .1:.1f}")) for i in range(26))
    # the iron-latch door at the back
    b += rect(1100, 180, 260, 440, "#4a3a2e", 4) + rect(1120, 200, 220, 400, "#5a4636", 2)
    b += line(1220, 200, 1220, 600, "#3a2c22", 3) + path("M1100 620 L1360 620", "none", "#2a2a2a", 6)
    b += path("M1270 560 Q1278 540 1300 544 Q1290 560 1280 572 Z", "#2a2a2a") + circ(1268, 566, 6, "#2a2a2a")
    # the wooden table with the petition
    b += rect(300, 540, 980, 30, "#7a5a3a", 4) + rect(320, 566, 960, 14, "#5a4028")
    b += rect(340, 580, 26, 230, "#5a4028") + rect(1220, 580, 26, 230, "#5a4028")
    b += paper_sheet(760, 420, 430, 230, -2, "#f1ead6")
    b += path("M600 500 q18 -20 30 4 t30 -6 t34 2 q14 -14 26 4 t34 0", "none", "#2a2030", 3)
    # inkwell with a spilled drop
    b += ell(420, 504, 36, 12, "#2a3a4a") + rect(390, 470, 60, 30, "#3a4a5a", 6) + ell(470, 524, 14, 5, "#1a1a2a")
    # ledgers, brass candlestick and a stamped paper
    b += rect(1000, 470, 160, 24, "#5a4a3a", 2) + rect(1010, 448, 140, 22, "#7a3a2a", 2) + rect(996, 424, 150, 24, "#3a4a4a", 2)
    b += rect(1132, 380, 24, 90, "#b08a4a") + ell(1144, 470, 26, 8, "#b08a4a")
    b += path("M1138 380 C1140 370 1150 368 1150 380 Z", "#f0e4c0")
    b += rect(1150, 524, 110, 12, "#e8e0c8", 2) + circ(1206, 530, 10, "none", 'stroke="#8a2a2a" stroke-width="3"')
    # the fallen quill on the boards, a stool knocked askew
    b += '<g transform="rotate(-8 560 690)">' + ell(560, 674, 70, 18, "#5a3a24") + line(520, 684, 500, 800, "#3a2418", 12) + line(600, 684, 630, 800, "#3a2418", 12) + line(560, 690, 560, 806, "#3a2418", 10) + "</g>"
    b += line(280, 760, 470, 808, "#e8e0d0", 6) + path("M270 752 Q300 730 340 746 Q310 758 282 766 Z", "#f0ece0")
    b += ell(460, 804, 10, 5, "#1a1a2a")
    b += rect(0, 880, W, 20, "#3a2a1e", e=op(.3))
    return b


# ---------------------------------------------------------------- the dusk road to the police chief
def dusk_to_police_chief():
    b = vgrad(0, 0, W, 640, "#3a3470", "#7a4a80", "#d8704a", "#f6b06a")
    b += glow(1170, 560, 620, "#ffb060", .38) + clouds(14, 4, 60, 240, "#f0a080", .22)
    b += circ(230, 120, 2.4, "#fff4e0") + circ(560, 200, 1.8, "#fff4e0") + circ(1420, 150, 2.2, "#fff4e0")
    b += hill(600, "#5a3a50", 17, 14)
    b += vgrad(0, 600, W, 300, "#5a5040", "#2e2a26")
    # sleepy neighbours' houses, dark
    for x, w, hh in ((150, 150, 140), (370, 120, 110), (540, 140, 130), (760, 120, 100)):
        b += rect(x, 600 - hh, w, hh, "#2a2634") + path(f"M{x - 8} {600 - hh} L{x + w / 2} {600 - hh - 44} L{x + w + 8} {600 - hh} Z", "#1e1c28")
    b += _poplar(90, 600, 320, "#2c3a2a") + _poplar(310, 600, 260, "#34402e") + _poplar(1500, 600, 340, "#2c3a2a")
    # the street, from the lower left toward the distance
    b += path("M-60 900 L900 900 L1125 600 L1100 600 Z", "#a88a6a")
    b += "".join(line(x, 900, 1112, 602, "#5a4330", 6, op(.5)) for x in (120, 420, 700))
    b += _post_fence_left() + _post_fence_right()
    # the police captain's house with mezzanine, all windows lit
    b += rect(1010, 520, 330, 80, "#e0c898") + path("M990 530 L1350 530 L1362 512 L978 512 Z", "#4a3a40")
    b += rect(1080, 460, 190, 62, "#d8c08a") + path("M1060 470 L1175 420 L1290 470 Z", "#4a3a40")
    b += "".join(rect(x, 478, 30, 34, "#ffd060") for x in (1098, 1150, 1240))
    b += "".join(rect(x, 544, 46, 56, "#ffd060") for x in (1030, 1100, 1260)) + rect(1190, 556, 46, 44, "#ffd060") 
    b += glow(1170, 520, 420, "#ffd060", .55) + glow(1170, 500, 200, "#fff0a0", .25)
    b += lamp(1000, 616, .5, "#e0a040")
    # empty carriages and a cart outside the house
    b += tarantass(1100, 712, .9, 1) + droshky(1390, 694, .78, -1)
    b += rect(1460, 660, 130, 22, "#6a4a2a", 4) + line(1460, 668, 1420, 690, "#5a3a20", 6) + carriage_wheel(1480, 712, 40) + carriage_wheel(1574, 712, 40)
    # a faint trail of dust where the troika has passed
    b += path("M620 712 Q900 650 1110 612", "none", "#d8b890", 44, op(.16)) + path("M660 690 Q900 640 1100 618", "none", "#f0d0a0", 12, op(.18))
    b += tufts(5, 780, 900, 28, "#5a4a30")
    return b


# ---------------------------------------------------------------- the bishop's dining room
def bishop_dinner_table():
    b = vgrad(0, 0, W, 640, "#f0e8d8", "#d8ceb8") + rect(0, 0, W, 40, "#5a4a3a")
    # tall window with the dusk sky
    b += rect(1070, 80, 280, 500, "#4a3a2a", 6) + vgrad(1094, 104, 232, 452, "#3a4a7a", "#8a6a8a", "#e8a878")
    b += glow(1210, 420, 380, "#ffc080", .3) + circ(1200, 400, 1.8, "#fff4e0") + circ(1140, 250, 1.5, "#fff4e0")
    b += line(1210, 104, 1210, 556, "#4a3a2a", 10) + line(1094, 330, 1326, 330, "#4a3a2a", 10)
    b += rect(1050, 560, 320, 22, "#6a5a4a", 4)
    # the icon corner: a shelf, gold-and-red icon, a steadily burning lamp
    b += rect(150, 440, 260, 18, "#6a4a30", 4) + rect(170, 458, 16, 170, "#5a3e28")
    b += rect(190, 160, 210, 260, "#c9a24a", 8) + rect(208, 178, 174, 224, "#8a2a22", 4)
    b += circ(295, 260, 60, "#e8c060") + circ(295, 260, 44, "#f4d878") + line(295, 200, 295, 320, "#8a2a22", 6) + line(235, 260, 355, 260, "#8a2a22", 6)
    b += glow(295, 400, 300, "#ffb040", .62) + circ(295, 396, 10, "#ff6a20") + rect(288, 380, 14, 24, "#c8a040", 4)
    b += path("M430 470 L460 470 L470 560 L420 560 Z", "#4a3020") + path("M396 536 L490 536 L486 548 L400 548 Z", "#5a3e28")
    b += rect(402, 500, 30, 8, "#f4f0e4") + rect(408, 508, 26, 8, "#e8e0d0")
    # the floor with its worn runner
    b += vgrad(0, 640, W, 260, "#4a3020", "#2a1a12")
    b += path("M620 900 L980 900 L900 640 L700 640 Z", "#7a2a2a") + path("M650 900 L950 900", "none", "#c79a4a", 6)
    b += line(700, 640, 620, 900, "#c79a4a", 4, op(.7)) + line(900, 640, 980, 900, "#c79a4a", 4, op(.7))
    # the long table with its white cloth
    b += rect(300, 600, 1000, 36, "#f8f4ea") + path("M280 636 L1320 636 L1334 760 L266 760 Z", "#efe8d6")
    b += rect(296, 760, 30, 140, "#3a2818") + rect(1274, 760, 30, 140, "#3a2818")
    b += plate(540, 598, "#8aa040", 1.0) + plate(1080, 598, "#8aa040", 1.0)
    b += ell(800, 592, 60, 14, "#dfe3ea") + "".join(ell(776 + (i * 19) % 50, 584 + (i * 7) % 12, 12, 7, "#c8903a") for i in range(5))
    b += line(560, 580, 640, 560, "#8a5a30", 8) + line(1060, 578, 1000, 556, "#8a5a30", 8)
    b += path("M880 600 L880 520 Q898 496 916 520 L916 600 Z", "#6a3a1a") + rect(892, 462, 12, 60, "#6a3a1a", 3) + ell(898, 456, 16, 8, "#4a2a12")
    b += path("M1180 600 L1180 540 Q1200 514 1220 540 L1220 600 Z", "#8a4a20", e=op(.9))
    # the heavy chair pushed back, a worn runner on the dark floor
    b += chair(420, 760, 1.25, "#3a2416", flip=1)
    b += rect(0, 630, W, 12, "#7a6a52")
    b += rect(0, 0, W, 900, "#0a0c20", e=op(.12))
    return b

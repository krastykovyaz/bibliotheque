#!/usr/bin/env python3
"""Illustrations and cover for "The Lady with the Little Dog" as SVG. The palette and the figures follow the book's cover on the site:
violet dusk, a pale gold moon, black cypresses, a lady in a dark beret and a small white spitz. Moscow is frost blue, the town S. is grey."""
import os, random, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "poor-folk"))
import make_art as _pf
svg, sky, stars, win, lamp = _pf.svg, _pf.sky, _pf.stars, _pf.win, _pf.lamp
PAPER, GOLD, MOON = "#f1e6cc", "#f4d27a", "#f3d98b"
INK, SKIN, HAIR, VIOLET, SEA, NEAR = "#17132b", "#f0d6c2", "#e6c26a", "#4b4480", "#6a61a4", "#201c3a"
SNOW, WOOD, DWOOD, GREY = "#e8eefc", "#5a3a2c", "#3a2420", "#8d8c90"
OUT = "art"; os.makedirs(OUT, exist_ok=True)


def R(s): return random.Random(s)


def rect(x, y, w, h, c, op=1, rx=0): return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{c}" opacity="{op}"/>'


def circ(x, y, r, c, op=1): return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}" opacity="{op}"/>'


def path(d, c, op=1): return f'<path d="{d}" fill="{c}" opacity="{op}"/>'


def line(d, c, w, op=1): return f'<path d="{d}" fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round" opacity="{op}"/>'


def glow(x, y, r, a=.16, c=GOLD): return circ(x, y, r, c, a * .6) + circ(x, y, r * .55, c, a)


def lady(x, y, s=1.0, dress=VIOLET, beret=True, hair=HAIR, flip=1, head=0):
    """Feet at (x, y), about 270 units tall at s=1. head > 0 bows the head."""
    h = (path("M-34 -8 L-18 -170 Q0 -184 18 -170 L40 -8 Z", dress) + rect(-30, -210, 60, 84, dress, 1, 24)
         + f'<g transform="rotate({head} 0 -214)">' + circ(0, -240, 27, hair) + circ(2, -234, 22, SKIN) + path("M-27 -244 Q-6 -276 26 -250 Q8 -256 -2 -248 Q-14 -236 -27 -230 Z", hair)
         + (f'<ellipse cx="-2" cy="-264" rx="38" ry="12" fill="{INK}" transform="rotate(-10 -2 -264)"/>' if beret else circ(-22, -252, 15, hair)) + '</g>')
    return f'<g transform="translate({x} {y}) scale({s*flip} {s})">{h}</g>'


def man(x, y, s=1.0, coat="#241f33", hat="boater", hair="#4a3428", flip=1):
    h = (rect(-26, -92, 20, 92, INK) + rect(8, -92, 20, 92, INK) + path("M-38 -200 Q0 -222 38 -200 L44 -80 L-44 -80 Z", coat)
         + circ(0, -240, 27, SKIN) + path("M-28 -242 Q-24 -272 4 -270 Q28 -266 27 -244 Q10 -258 -8 -252 Q-20 -246 -24 -228 Z", hair) + path("M-16 -226 Q2 -200 20 -226 Q2 -218 -16 -226 Z", hair))
    if hat == "boater": h += rect(-40, -270, 80, 8, "#e8d8a8") + rect(-24, -294, 48, 26, "#e8d8a8") + rect(-24, -278, 48, 8, "#6a3a40")
    if hat == "fur": h += path("M-34 -256 Q-32 -304 0 -302 Q32 -304 34 -256 Z", "#2a1c16") + path("M-44 -208 Q0 -180 44 -208 L36 -222 Q0 -202 -36 -222 Z", "#5a4030")
    return f'<g transform="translate({x} {y}) scale({s*flip} {s})">{h}</g>'


def sitter(x, y, s=1.0, col="#241f33", hair="#4a3428", woman=False, flip=1, skin=SKIN):
    """Seated in profile, seat height at (x, y), facing right."""
    legs = path("M-20 -4 L70 -10 L82 76 L60 78 L48 22 L-20 24 Z", col if woman else INK)
    body = path("M-34 4 Q-42 -96 -6 -108 Q28 -100 24 4 Z", col)
    head = circ(0, -138, 28, hair) + circ(6, -134, 23, skin) + (circ(-22, -148, 16, hair) if woman else path("M8 -122 Q22 -104 28 -128 Z", hair))
    return f'<g transform="translate({x} {y}) scale({s*flip} {s})">{legs}{body}{head}</g>'


def spitz(x, y, s=1.0, flip=1):
    w = "#fdfcf7"
    h = (f'<ellipse cx="0" cy="-34" rx="36" ry="22" fill="{w}"/>' + circ(34, -54, 18, w) + path("M28 -68 L36 -86 L46 -66 Z", w) + path("M44 -56 L64 -48 L46 -42 Z", w)
         + path("M-30 -42 Q-60 -62 -46 -78 Q-34 -86 -28 -70 Q-38 -66 -20 -50 Z", w) + "".join(rect(a, -20, 8, 20, w) for a in (-24, -10, 12, 24)) + circ(39, -58, 3, INK) + circ(64, -48, 3, INK))
    return f'<g transform="translate({x} {y}) scale({s*flip} {s})">{h}</g>'


def cypress(x, y, h, c=INK): return f'<ellipse cx="{x}" cy="{y-h/2-20}" rx="{h*.11}" ry="{h/2}" fill="{c}"/>' + rect(x - 8, y - 40, 16, 40, c)


def mountains(y, c, op=1): return path(f"M0 {y} L170 {y-90} L330 {y-30} L560 {y-150} L800 {y-20} L1030 {y-110} L1210 {y-50} L1420 {y-130} L1600 {y-30} L1600 {y} Z", c, op)


def railing(y, c=INK): return rect(0, y, 1600, 12, c) + "".join(rect(x, y, 12, 70, c) for x in range(40, 1600, 190))


def reflections(x, y0, n, w, c="#e0b558", op=.85):
    r = R(x)
    return "".join(rect(x - (ww := w * r.uniform(.4, 1) * (1 - i * .05)) / 2 + r.randint(-30, 30), y0 + i * 30, ww, 9, c, op - i * .05, 4) for i in range(n))


def flakes(seed, n, big=5, op=.8):
    r = R(seed)
    return "".join(f'<circle cx="{r.randint(0,1600)}" cy="{r.randint(0,900)}" r="{r.uniform(2,big):.1f}" fill="#fff" opacity="{op}"/>' for _ in range(n))


def table(x, y, w, cloth=PAPER, leg=DWOOD, h=150): return rect(x + w / 2 - 9, y, 18, h, leg) + rect(x + w / 2 - 60, y + h - 8, 120, 10, leg) + rect(x, y, w, 22, cloth, 1, 6)


def chair(x, y, flip=1, c=DWOOD): return f'<g transform="translate({x} {y}) scale({flip} 1)">' + rect(-50, 0, 100, 14, c) + rect(-52, -120, 12, 120, c) + rect(-46, 12, 10, 90, c) + rect(36, 12, 10, 90, c) + '</g>'


def room(c1, c2, floor, fy=700):
    d, b = sky(c1, c2)
    return d, b + rect(0, fy, 1600, 900 - fy, floor) + rect(0, fy, 1600, 10, "#000", .25) + "".join(rect(x, 0, 5, fy, "#fff", .045) for x in range(60, 1600, 110))


def candle(x, y, h=80): return rect(x - 10, y - h, 20, h, PAPER) + path(f"M{x} {y-h-36} q-14 22 0 32 q14 -10 0 -32", GOLD)


def house(x, y, w, h, wall, roof, lit=(), cols=4, rows=2):
    s = rect(x, y - h, w, h, wall) + path(f"M{x-16} {y-h} L{x+40} {y-h-60} L{x+w-40} {y-h-60} L{x+w+16} {y-h} Z", roof)
    for i in range(rows):
        for j in range(cols):
            s += win(x + 34 + j * (w - 40) / cols, y - h + 40 + i * (h - 60) / rows, 52, 80, (i, j) in lit)
    return s


def bare_tree(x, y, h, c="#2a2230", frost=False):
    s = line(f"M{x} {y} V{y-h}", c, 16)
    for k, (dx, dy) in enumerate(((-90, -90), (80, -100), (-70, -60), (60, -50), (-30, -80), (34, -84))):
        yy = y - h * (.5 + .09 * k)
        s += line(f"M{x} {yy} q{dx*.5} {dy*.2} {dx} {dy}", c, 8) + (line(f"M{x} {yy-6} q{dx*.5} {dy*.2} {dx} {dy}", SNOW, 4, .8) if frost else "")
    return s


# 1 -- the seafront of Yalta in the afternoon: the lady with the spitz, Gurov at a table of Vernet's pavilion
def a_seafront():
    d, b = sky("#7fa6d0", "#f2d9b4")
    b += circ(1270, 210, 60, "#fff4cc") + mountains(520, "#8a86b4") + rect(0, 520, 1600, 200, "#5f8ab0") + reflections(1270, 540, 5, 220, "#fbe8b0", .7)
    b += rect(0, 700, 1600, 200, "#d8c4a4") + railing(640, "#4a3a52") + cypress(1480, 720, 400, "#2c3a34") + cypress(1380, 720, 280, "#2c3a34")
    b += path("M0 330 L420 330 L450 400 L0 400 Z", "#8a3a44") + "".join(path(f"M{x} 400 q30 36 60 0 Z", "#8a3a44") for x in range(0, 420, 60)) + rect(380, 400, 14, 400, DWOOD) + rect(30, 400, 14, 400, DWOOD)
    b += chair(130, 700) + sitter(140, 696, 1.1) + table(190, 680, 170, h=130) + rect(250, 650, 28, 30, "#cfe0ee")
    b += lady(900, 800, 1.15, "#5a5090") + line("M928 640 L1040 760", INK, 3) + spitz(1070, 810, 1.2)
    return svg(b, d)


# 2 -- Moscow memory: the tall wife with dark eyebrows reading, Gurov turning away by the door
def a_wife():
    d, b = room("#4a2f36", "#6a444a", "#33201e")
    b += rect(150, 120, 330, 420, DWOOD) + "".join(rect(170, y, 290, 12, "#7a5a42") + "".join(rect(185 + i * 38, y - 90 + (i * 7) % 30, 30, 90 - (i * 7) % 30, ("#8a3a32", "#3a5a4a", "#c7a05a", "#3a4a6a")[(i + y) % 4]) for i in range(7)) for y in (230, 360, 490))
    b += glow(900, 330, 260, .22) + rect(890, 380, 20, 230, "#b08a3a") + path("M840 390 L870 300 L930 300 L960 390 Z", "#e0b860") + table(800, 610, 220, "#7a4a36", h=160)
    b += chair(640, 700) + sitter(650, 694, 1.45, "#2a1c2c", "#1c1216", True) + line("M652 482 q14 -8 28 -2", "#120a0a", 6) + path("M722 596 L800 570 L808 618 L730 644 Z", PAPER)
    b += rect(1180, 130, 270, 570, "#241618") + rect(1200, 150, 230, 550, "#5a3a30") + circ(1224, 540, 10, GOLD) + man(1170, 790, 1.5, "#231d2c", "none", flip=-1)
    return svg(b, d)


# 3 -- dinner in the garden: two neighbouring tables, the spitz between them
def a_garden():
    d, b = sky("#5c5c92", "#f0b680")
    r = R(3)
    b += mountains(500, "#6a5c8c") + rect(0, 500, 1600, 400, "#4c6a4c") + rect(0, 690, 1600, 210, "#a98a6a")
    b += "".join(circ(x + r.randint(-60, 60), 520 + r.randint(-50, 50), r.randint(50, 90), ("#33503c", "#3d5e44", "#2c4634")[x % 3]) for x in range(0, 1700, 100))
    b += cypress(90, 700, 520, "#22302c") + cypress(1520, 700, 460, "#22302c")
    b += line("M200 150 Q800 280 1400 150", INK, 3) + "".join(glow(x, y + 16, 34, .35) + circ(x, y + 16, 12, GOLD) for x, y in ((350, 182), (550, 208), (800, 216), (1050, 208), (1250, 182)))
    b += chair(330, 700) + sitter(340, 696, 1.3) + table(420, 680, 230) + rect(480, 654, 40, 26, "#fff") + rect(570, 630, 20, 50, "#7a2f3a")
    b += table(950, 680, 230) + chair(1270, 700, -1) + sitter(1260, 696, 1.3, VIOLET, HAIR, True, -1) + f'<ellipse cx="1262" cy="494" rx="46" ry="15" fill="{INK}"/>' + rect(1060, 650, 30, 30, "#cfe0ee")
    b += spitz(830, 810, 1.35, -1)
    return svg(b, d)


# 4 -- the walk by the moonlit lilac sea
def a_moonsea():
    d, b = sky("#2c2452", "#8a74a8")
    b += stars(R(4), 40, 1600, 260) + glow(1050, 240, 150, .2, MOON) + circ(1050, 240, 74, MOON) + mountains(500, VIOLET) + rect(0, 500, 1600, 240, "#7a6cae") + reflections(1050, 520, 7, 320)
    b += rect(0, 720, 1600, 180, NEAR) + railing(660) + cypress(150, 760, 520) + cypress(280, 760, 380)
    b += man(640, 830, 1.15) + lady(780, 830, 1.1, "#8a7ab8") + line("M808 676 L920 800", INK, 3) + spitz(950, 840, 1.15)
    return svg(b, d)


# 5 -- the steamer at the pier: crowd, bouquets, the lorgnette
def a_pier():
    d, b = sky("#3a3466", "#e89a6a")
    r = R(5)
    b += circ(300, 500, 80, "#ffd890", .9) + rect(0, 500, 1600, 400, "#4a4a7a") + "".join(line(f"M{r.randint(0,1500)} {r.randint(520,880)} q30 -18 60 0 t60 0", "#8a86b8", 5, .7) for _ in range(40))
    b += '<g transform="translate(130 0)">' + path("M820 520 L1450 520 L1400 610 L880 610 Z", INK) + rect(940, 450, 400, 70, "#e8e0d0") + rect(1040, 370, 60, 80, "#8a3a3a") + rect(1160, 390, 52, 60, "#8a3a3a") + "".join(circ(x, 488, 11, GOLD) for x in range(970, 1330, 52))
    b += "".join(circ(1070 + i * 55, 340 - i * 34, 30 + i * 12, "#a8a0b8", .5 - i * .09) for i in range(4)) + '</g>'
    b += path("M0 680 L1050 680 L1150 760 L0 760 Z", "#6a4a3a") + rect(0, 760, 1150, 140, "#3a2a28") + "".join(rect(x, 760, 22, 140, "#241a1a") for x in range(60, 1100, 190))
    for i, x in enumerate((90, 190, 300, 400)):
        b += (man(x, 720, .75, "#2a2238", "boater") if i % 2 == 0 else lady(x, 720, .75, ("#7a4a6a", "#4a6a7a")[i // 2], False, "#c8c0b8"))
    b += man(640, 730, 1.0) + lady(770, 730, 1.0, "#8a7ab8") + line("M796 590 L832 540", INK, 4) + circ(840, 532, 12, "none") + f'<circle cx="840" cy="532" r="12" fill="none" stroke="{INK}" stroke-width="4"/><circle cx="866" cy="532" r="12" fill="none" stroke="{INK}" stroke-width="4"/>'
    b += "".join(circ(748 + dx, 600 + dy, 11, c) for dx, dy, c in ((0, 0, "#f4a0b0"), (18, -10, "#fff0d0"), (-14, -14, "#d85a70"), (6, -22, "#f4a0b0")))
    return svg(b, d)


# 6 -- her hotel room: one candle, the watermelon, Anna with bowed head, Gurov with a slice
def a_room():
    d, b = room("#231a30", "#3a2a40", "#1f1620")
    b += rect(1130, 110, 300, 420, "#2a2c58") + circ(1350, 190, 30, MOON, .8) + line("M1280 110 V530 M1130 300 H1430", DWOOD, 12) + path("M1120 100 L1190 100 Q1170 330 1130 540 L1100 540 L1100 100 Z", "#7a3a4a")
    b += glow(800, 480, 430, .2) + chair(430, 700) + sitter(445, 694, 1.4, "#d8d0e0", HAIR, True, 1, SKIN) + path("M414 490 Q384 600 420 650 L446 560 Z", HAIR)
    b += table(620, 640, 360, "#c8b090", h=200) + candle(740, 640, 110) + f'<ellipse cx="866" cy="592" rx="70" ry="50" fill="#2f6a3c"/>' + line("M824 560 q-22 34 4 70 M866 544 q-8 48 2 96 M908 560 q22 34 -4 70", "#8ab060", 8)
    b += path("M920 642 L978 642 L950 604 Z", "#e05a5a") + line("M920 642 H978", "#2f6a3c", 8) + chair(1180, 700, -1) + sitter(1170, 694, 1.4, "#231d2c", flip=-1) + path("M1070 560 a40 40 0 0 0 66 22 L1096 544 Z", "#e05a5a")
    return svg(b, d)


# 7 -- Oreanda at dawn: a bench by the church, the sea, mist, white clouds on the mountains
def a_oreanda():
    d, b = sky("#8f9cc8", "#f6d3b8")
    b += mountains(470, "#9a94bc") + "".join(f'<ellipse cx="{x}" cy="{y}" rx="{w}" ry="30" fill="#fff" opacity=".85"/>' for x, y, w in ((540, 330, 130), (640, 345, 90), (1400, 350, 150), (180, 390, 100)))
    b += rect(0, 470, 1600, 260, "#8fb0c8") + rect(0, 455, 1600, 40, "#fff", .4) + reflections(1000, 520, 5, 260, "#ffe8c8", .8)
    b += path("M780 540 h130 l-20 30 h-90 Z", "#4a4a66") + rect(820, 505, 40, 35, "#4a4a66") + path("M0 640 Q420 580 800 700 T1600 690 L1600 900 L0 900 Z", "#5c7058")
    b += rect(120, 420, 200, 240, "#e8dcc8") + path("M100 425 L220 340 L340 425 Z", "#7a6a8a") + rect(195, 290, 50, 70, "#e8dcc8") + path("M185 295 Q220 230 255 295 Z", "#c7a05a") + rect(216, 220, 8, 40, GOLD) + rect(204, 230, 32, 7, GOLD) + path("M190 660 v-80 q30 -34 60 0 v80 Z", "#5a4a5a")
    b += cypress(1450, 760, 520, "#2c3a3c") + cypress(1350, 730, 340, "#2c3a3c")
    b += rect(640, 720, 380, 20, DWOOD) + rect(660, 740, 16, 90, DWOOD) + rect(986, 740, 16, 90, DWOOD) + rect(640, 640, 380, 16, DWOOD) + sitter(750, 716, 1.15, "#231d2c") + sitter(900, 716, 1.1, "#e8e0f0", HAIR, True, -1)
    return svg(b, d)


# 8 -- the days after: a carriage ride to the waterfall
def a_waterfall():
    d, b = sky("#6fa0cc", "#f4e0b0")
    b += circ(220, 170, 62, "#fff4c0") + path("M880 900 L920 240 Q1100 130 1300 230 L1600 160 L1600 900 Z", "#6a6a78") + path("M0 640 L360 430 L700 640 Z", "#7a7498")
    b += path("M1110 215 Q1160 200 1200 215 L1250 760 L1060 760 Z", "#dff0fa") + "".join(line(f"M{1120+i*22} 240 Q{1100+i*30} 500 {1090+i*34} 750", "#a8d0e8", 6) for i in range(5))
    b += f'<ellipse cx="1150" cy="770" rx="240" ry="50" fill="#7ab0d0"/>' + "".join(circ(x, 750, 34, "#fff", .7) for x in (1080, 1130, 1190, 1230))
    b += path("M0 700 Q500 660 900 760 T1600 800 L1600 900 L0 900 Z", "#6c8050") + "".join(circ(x, y, r_, "#3d5e44") for x, y, r_ in ((940, 430, 80), (990, 480, 60), (1440, 360, 100), (1500, 440, 80), (40, 620, 90)))
    b += man(420, 820, 1.05) + lady(540, 820, 1.0, "#e8e0f0") + path("M470 548 Q545 470 620 548 Z", "#d86a6a") + line("M545 540 L552 690", DWOOD, 5)
    return svg(b, d)


# 9 -- the station at night: the express leaves, Gurov alone on the platform, telegraph wires, autumn
def a_station():
    d, b = sky("#141a38", "#4a4670")
    b += stars(R(9), 60, 1600, 400) + rect(0, 620, 1600, 280, "#1c1a2c")
    b += "".join(rect(x, 200, 12, 420, INK) + rect(x - 40, 215, 92, 9, INK) for x in (180, 620, 1060)) + "".join(line(f"M0 {y} Q400 {y+34} 800 {y+6} T1600 {y+10}", "#8a86a8", 2, .7) for y in (216, 236, 256))
    b += rect(60, 520, 520, 110, "#231a24", 1, 14) + "".join(rect(x, 540, 58, 48, GOLD) for x in range(90, 540, 86)) + rect(580, 500, 60, 130, "#231a24") + "".join(circ(x, 636, 24, INK) for x in range(110, 620, 90)) + circ(612, 560, 13, "#e05a4a") + glow(612, 560, 60, .4, "#e05a4a")
    b += "".join(circ(560 - i * 90, 460 - i * 22, 36 + i * 12, "#8a86a8", .42 - i * .07) for i in range(5))
    b += rect(0, 650, 1600, 8, "#6a6a80") + rect(0, 740, 1600, 160, "#3a3248") + rect(0, 740, 1600, 10, "#6a5a70")
    b += lamp(1300, 480, 280) + man(1100, 850, 1.35, "#231d2c")
    b += "".join(f'<ellipse cx="{x}" cy="{y}" rx="15" ry="7" fill="#c8803a" transform="rotate({x%90} {x} {y})"/>' for x, y in ((260, 800), (520, 860), (880, 790), (1240, 870), (1420, 810), (1500, 760)))
    return svg(b, d)


# 10 -- Moscow in winter: frost, white roofs, a sleigh, bells, Gurov in a fur coat
def a_moscow():
    d, b = sky("#8fa4cc", "#f0d8cc")
    b += circ(1260, 230, 54, "#fff0d8", .9) + house(0, 690, 420, 320, "#a8604e", SNOW, ((0, 1), (1, 2))) + house(440, 690, 340, 250, "#c8a070", SNOW, ((1, 0),), 3)
    b += rect(850, 330, 130, 360, "#e8e0d4") + path("M840 335 Q915 190 990 335 Z", "#c7a05a") + rect(911, 180, 8, 50, GOLD) + rect(897, 194, 36, 8, GOLD) + path("M885 440 q30 -50 60 0 v60 h-60 Z", "#5a4a5a") + circ(915, 465, 16, "#8a6a2a")
    b += house(1040, 690, 560, 290, "#7a7aa0", SNOW, ((0, 0), (1, 3)), 5) + rect(0, 690, 1600, 210, SNOW) + path("M0 760 Q500 720 900 790 T1600 760 V800 Q900 850 0 800 Z", "#ccd6ee")
    b += bare_tree(800, 720, 300, "#3a3040", True) + bare_tree(1520, 740, 340, "#3a3040", True) + lamp(1000, 600, 150, False)
    b += man(420, 850, 1.3, "#3a2a26", "fur", "#3a2a20") + f'<g transform="translate(1180 840)">' + path("M-150 0 q-34 -4 -34 -30", "none") + line("M-150 0 H110 q30 0 30 -30", DWOOD, 11) + path("M-130 -10 L-116 -80 H40 L60 -10 Z", "#6a3a32") + man(-40, -30, .55, "#241f33", "fur") + path("M110 -90 q60 -30 90 -80 l36 12 l8 26 l-30 6 l-30 56 Z", "#2a1c18") + f'<ellipse cx="130" cy="-76" rx="66" ry="34" fill="#2a1c18"/>' + "".join(rect(x, -56, 11, 60, "#2a1c18") for x in (80, 106, 150, 174)) + '</g>'
    b += flakes(10, 80)
    return svg(b, d)


# 11 -- deep winter in the study: the fireplace, and her face remembered above it
def a_study():
    d, b = room("#2a1c24", "#442c30", "#1f1416")
    b += rect(90, 120, 260, 330, "#20285a") + line("M220 120 V450 M90 270 H350", DWOOD, 12) + "".join(circ(x, y, 5, "#fff", .8) for x, y in ((120, 160), (180, 230), (270, 180), (310, 330), (150, 390), (260, 400)))
    b += rect(620, 360, 440, 340, "#6a5a5a") + rect(590, 330, 500, 40, "#8a7a76") + path("M700 700 V500 q140 -90 280 0 V700 Z", "#120a0c") + glow(840, 640, 300, .28, "#ffa040")
    b += path("M780 690 q-30 -80 30 -150 q-6 60 30 70 q6 -70 40 -90 q-10 70 30 110 q20 30 -10 60 Z", "#e8782a") + path("M820 690 q-20 -50 20 -80 q40 40 20 80 Z", GOLD)
    b += f'<ellipse cx="470" cy="470" rx="110" ry="210" fill="#f4d27a" opacity=".12"/><g opacity=".5">' + lady(470, 660, 1.3, "#b8a8d8") + '</g>'
    b += path("M1150 700 L1140 480 Q1170 420 1250 430 L1270 590 L1400 590 L1410 700 Z", "#6a2f32") + sitter(1280, 596, 1.35, "#231d2c", flip=-1) + rect(1160, 700, 20, 40, DWOOD) + rect(1370, 700, 20, 40, DWOOD)
    return svg(b, d)


# 12 -- night outside the Doctors' Club: the official in his sleigh turns to call back
def a_club():
    d, b = sky("#12163a", "#333a66")
    b += stars(R(12), 40, 1600, 200) + house(40, 690, 640, 440, "#4a3a48", SNOW, tuple((i, j) for i in range(2) for j in range(5)), 5) + rect(300, 530, 120, 160, GOLD) + path("M290 540 L360 480 L430 540 Z", DWOOD) + line("M360 530 V690", DWOOD, 7)
    b += rect(0, 690, 1600, 210, "#d4dcf0") + glow(360, 640, 200, .25) + lamp(760, 520, 210) + bare_tree(1520, 720, 380, "#14121c", True)
    b += man(560, 840, 1.25, "#2a2028", "fur")
    b += line("M850 830 H1130 q36 0 36 -34", DWOOD, 12) + path("M870 818 L888 730 H1060 L1085 818 Z", "#6a3a32") + man(950, 800, .85, "#3a2c20", "fur", "#8a5a30", -1)
    b += f'<g transform="translate(1270 820)" fill="#241814"><ellipse cx="0" cy="-76" rx="80" ry="40"/><path d="M56 -96 L108 -164 L148 -150 L152 -128 L118 -120 L84 -66 Z"/>' + "".join(f'<rect x="{x}" y="-54" width="13" height="66"/>' for x in (-60, -34, 30, 58)) + '</g>' + line("M1010 690 L1380 668", "#14100e", 3)
    b += flakes(12, 90)
    return svg(b, d)


# 13 -- the hotel room in the town S.: grey cloth floor, the dusty inkwell with a headless rider, the grey blanket
def a_hotel():
    d, b = room("#8a8890", "#a8a6aa", "#6c6a70", 660)
    b += rect(620, 100, 280, 360, "#c8ccd4") + line("M760 100 V460 M620 240 H900", "#4a484e", 12) + rect(600, 460, 320, 20, "#5a585e")
    b += rect(80, 520, 470, 130, "#8a888c") + rect(90, 490, 200, 50, "#d8d6d8", 1, 20) + path("M240 520 H550 V650 H240 Z", "#74727a") + rect(60, 420, 24, 330, "#3a343a") + rect(550, 500, 24, 250, "#3a343a") + sitter(400, 522, 1.35, "#2a2630")
    b += table(960, 620, 480, "#6a5a52", h=190)
    # the inkwell: a rider with a raised hat, the head broken off
    b += rect(1090, 590, 210, 30, "#8a8478") + rect(1240, 560, 44, 34, "#5a5650") + f'<g transform="translate(1160 590)" fill="#a8a294"><ellipse cx="0" cy="-70" rx="52" ry="26"/><path d="M34 -84 L66 -132 L92 -122 L90 -106 L68 -104 L54 -68 Z"/>' + "".join(f'<rect x="{x}" y="-52" width="9" height="52"/>' for x in (-40, -22, 22, 38)) + '<path d="M-20 -92 L-10 -150 L16 -150 L18 -92 Z"/><path d="M10 -140 L46 -176 L54 -168 L18 -130 Z"/><path d="M38 -186 h34 v7 h-34 Z M46 -202 h18 v18 h-18 Z"/></g>'
    return svg(b, d)


# 14 -- the long grey fence with nails, the house behind it, the white spitz coming out
def a_fence():
    d, b = sky("#a0a4b0", "#d0ced0")
    b += house(80, 640, 700, 430, "#b0907a", SNOW, ((0, 2),), 5) + bare_tree(1480, 620, 400, "#4a444a", True)
    b += rect(0, 640, 1600, 260, "#e4e8f0")
    b += "".join(path(f"M{x} 700 V420 L{x+24} 396 L{x+48} 420 V700 Z", ("#7c7a80", "#86848a")[(x // 52) % 2]) + line(f"M{x+24} 396 v-20", "#3a383e", 4) for x in range(820, 1640, 52)) + rect(816, 470, 800, 14, "#5a585e") + rect(816, 640, 800, 14, "#5a585e")
    b += rect(600, 500, 130, 190, "#4a3428") + circ(710, 600, 8, GOLD) + lady(560, 720, .85, "#3a3440", False, "#c8c4c0", 1, 12) + spitz(760, 780, 1.1)
    b += man(1230, 850, 1.35, "#2a2630", "fur") + "".join(line(f"M{x} 820 h60", "#c0c8dc", 6) for x in (200, 420, 900, 1420)) + flakes(14, 45, 4, .7)
    return svg(b, d)


# 15 -- the provincial theatre: chandelier, red curtain, the stalls, the governor's box
def a_theatre():
    d, b = sky("#2a1420", "#4a2228")
    b += rect(330, 150, 940, 420, "#e0b860") + rect(360, 180, 880, 390, "#8a2a34") + "".join(line(f"M{x} 185 Q{x+18} 380 {x-6} 565", "#6a1c28", 14) for x in range(410, 1230, 76)) + path("M360 180 Q800 300 1240 180 Z", "#a83a40")
    for x in (60, 1360):
        for y in (170, 360):
            b += rect(x, y, 190, 150, "#1c0c14") + rect(x - 10, y + 120, 210, 36, "#c7a05a") + path(f"M{x} {y} q50 20 40 120 h-40 Z", "#8a2a34")
    b += lady(1455, 330, .55, "#e8e0f0", False) + glow(800, 90, 150, .3) + line("M800 0 V70", GOLD, 4) + path("M720 80 Q800 160 880 80 Z", "#c7a05a") + "".join(circ(x, y, 9, "#fff4c0") for x, y in ((730, 76), (765, 68), (800, 66), (835, 68), (870, 76), (760, 126), (800, 134), (840, 126)))
    b += rect(330, 570, 940, 60, "#14080c") + "".join(circ(x, 590, 14, "#2a1c20") + line(f"M{x+14} 595 l34 -40", "#c7a05a", 4) for x in range(430, 1200, 110))
    b += rect(0, 620, 1600, 280, "#3a1820")
    for row, (y, s) in enumerate(((690, .8), (780, .95), (890, 1.1))):
        for k, x in enumerate(range(120 + row * 50, 1560, 170)):
            b += circ(x, y - 70 * s, 28 * s, ("#2a1a14", "#6a4a2a", "#3a2a30", "#8a8078")[(k + row) % 4]) + rect(x - 44 * s, y - 48 * s, 88 * s, 70 * s, "#14101c", 1, 26) + rect(x - 56 * s, y - 14 * s, 112 * s, 50 * s, "#7a2430", 1, 18)
    b += glow(800, 705, 110, .22) + circ(800, 700, 30, HAIR) + rect(752, 726, 96, 70, "#8a7ab8", 1, 28) + rect(740, 766, 120, 54, "#7a2430", 1, 18)
    return svg(b, d)


# 16 -- the narrow gloomy staircase: they stop between the steps, schoolboys smoking above
def a_stairs():
    d, b = sky("#242028", "#3c3438")
    b += "".join(rect(200 + i * 110, 790 - i * 62, 1400 - i * 110, 62, ("#6a5a56", "#5c4e4c")[i % 2]) + rect(200 + i * 110, 790 - i * 62, 1400 - i * 110, 9, "#8a7a72") for i in range(8)) + rect(0, 852, 1600, 48, "#4a3e3c")
    b += rect(1080, 340, 520, 24, "#8a7a72") + line("M1080 262 H1600", INK, 11) + "".join(rect(x, 262, 9, 80, INK) for x in range(1100, 1600, 62))
    for x in (1250, 1390):
        b += rect(x - 26, 232, 52, 108, "#1c2438", 1, 14) + circ(x, 208, 25, SKIN) + rect(x - 28, 176, 56, 16, "#1c2438") + line(f"M{x-14} 218 h-28", PAPER, 5) + line(f"M{x-44} 214 q-14 -24 2 -44 t-4 -44", "#c8c4cc", 4, .6)
    b += glow(220, 240, 220, .25) + rect(208, 200, 24, 50, GOLD) + rect(200, 190, 40, 12, INK)
    b += rect(420, 130, 420, 80, PAPER, .9) + '<text x="630" y="182" text-anchor="middle" font-family="Georgia, serif" font-size="34" fill="#2a1c16">TO THE AMPHITHEATRE</text>'
    b += man(560, 742, 1.35, "#17131f", "none") + lady(700, 700, 1.35, "#9a8ac0", False, HAIR, -1)
    return svg(b, d)


# 17 -- wet snow in Moscow: Gurov takes his daughter to school
def a_snowwalk():
    d, b = sky("#8c93ac", "#cfd0da")
    b += house(0, 680, 460, 380, "#8a7078", SNOW, ((0, 0), (1, 2))) + house(500, 680, 380, 300, "#b09a80", SNOW, ((0, 2),), 3) + house(920, 680, 680, 400, "#6c7490", SNOW, ((1, 1), (0, 4)), 6)
    b += rect(0, 680, 1600, 220, "#dfe4ee") + path("M0 770 Q600 730 1600 790 V840 Q700 790 0 830 Z", "#b8c0d4") + bare_tree(1380, 720, 330, "#3a3444", True) + lamp(340, 560, 180, False)
    b += man(760, 850, 1.4, "#33262a", "fur", "#6a5a50") + line("M806 650 L880 700", "#33262a", 18)
    b += lady(920, 850, .95, "#7a2f3a", False, "#6a4a2a") + path("M884 600 q36 -50 72 0 Z", "#2f4a6a") + rect(948, 700, 40, 52, DWOOD, 1, 6) + flakes(17, 190, 8, .9)
    return svg(b, d)


# 18 -- the room at the Slavyansky Bazaar: the grey dress, the window with winter Moscow, tea
def a_bazaar():
    d, b = room("#5a3a46", "#7a525a", "#3a2428")
    b += rect(600, 100, 380, 480, "#b8c4e0") + path("M600 500 h70 v-60 h90 v40 h50 v-110 q30 -50 60 0 v110 h50 v-50 h60 v150 h-380 Z", "#7a86ac") + line("M790 100 V580 M600 260 H980", PAPER, 14) + "".join(circ(x, y, 5, "#fff", .9) for x, y in ((630, 150), (720, 210), (860, 140), (930, 320), (680, 360), (880, 430), (740, 130)))
    b += "".join(path(p, "#6a2a38") for p in ("M560 80 L650 80 Q630 340 580 610 L540 610 L540 80 Z", "M1020 80 L930 80 Q950 340 1000 610 L1040 610 L1040 80 Z")) + rect(520, 60, 540, 30, "#c7a05a")
    b += man(640, 800, 1.4, "#231d2c", "none") + lady(790, 800, 1.35, "#9a9aa6", False, HAIR, -1, 14)
    b += table(1120, 660, 300, PAPER, h=160) + path("M1190 660 q-30 -80 40 -90 q70 10 40 90 Z", "#c8ccd8") + line("M1266 610 q40 -6 44 -40", "#c8ccd8", 12) + rect(1330, 628, 36, 32, "#fff") + line("M1346 616 q-12 -22 4 -40", "#fff", 4, .6)
    b += rect(130, 440, 250, 260, "#4a2a2a", 1, 40) + rect(110, 580, 300, 100, "#6a3a38", 1, 24)
    return svg(b, d)


# 19 -- the mirror: he sees his hair has turned grey, his hands on her shoulders
def a_mirror():
    d, b = room("#3a2c40", "#54404c", "#241a22")
    b += f'<ellipse cx="800" cy="380" rx="330" ry="350" fill="#c7a05a"/><ellipse cx="800" cy="380" rx="296" ry="316" fill="#9aa4c0"/>' + path("M560 240 Q640 100 780 86 Q620 190 570 360 Z", "#fff", .22)
    b += path("M700 668 Q700 300 860 300 Q1010 300 1000 668 Z", "#231d2c") + circ(850, 250, 74, SKIN) + path("M774 252 Q772 160 858 162 Q932 168 926 258 Q900 200 846 202 Q800 206 790 280 Z", "#8c8a90") + line("M796 232 q14 -22 40 -28 M900 224 q14 14 16 34", "#e8e8ee", 7) + path("M814 292 Q852 352 892 292 Q852 312 814 292 Z", "#7c7a80") + circ(826, 252, 6, INK) + circ(876, 252, 6, INK)
    b += path("M590 668 Q590 420 710 420 Q830 420 830 668 Z", "#9a9aa6") + circ(710, 356, 70, HAIR) + circ(716, 368, 56, SKIN) + path("M650 360 Q660 296 730 306 Q784 318 780 370 Q750 326 706 336 Q664 348 650 400 Z", HAIR) + line("M690 372 q10 6 20 0 M736 372 q10 6 20 0", INK, 5)
    b += f'<ellipse cx="620" cy="470" rx="34" ry="20" fill="{SKIN}"/><ellipse cx="806" cy="458" rx="34" ry="20" fill="{SKIN}"/>'
    b += rect(380, 700, 840, 26, DWOOD) + rect(420, 726, 22, 174, DWOOD) + rect(1160, 726, 22, 174, DWOOD) + candle(480, 700, 90) + glow(480, 590, 160, .22) + rect(1050, 668, 90, 32, PAPER, 1, 6)
    return svg(b, d)


# 20 -- the end: the two at the window over the winter city, two birds of passage in the sky
def a_window():
    d, b = room("#2a2444", "#45365c", "#1e1830", 760)
    b += rect(330, 60, 940, 640, "#e8a888") + rect(330, 60, 940, 240, "#7a74a8") + rect(330, 300, 940, 120, "#b890a8")
    b += path("M330 700 V540 h120 v-60 h130 v90 h110 v-130 q40 -80 80 0 v130 h120 v-70 h140 v50 h110 v-100 h130 v250 Z", "#4a4470") + "".join(rect(x, y, 16, 22, GOLD) for x, y in ((380, 590), (520, 530), (660, 620), (770, 470), (930, 560), (1080, 610), (1190, 520))) + path("M330 640 h940 v60 h-940 Z", "#d8dcf0", .5)
    for x, y, s in ((920, 200, 1.0), (1070, 160, .85)):
        b += f'<g transform="translate({x} {y}) scale({s})">' + line("M-60 -22 Q-26 -36 0 0 Q26 -36 60 -22", INK, 11) + f'<ellipse cx="0" cy="4" rx="15" ry="9" fill="{INK}"/></g>'
    b += line("M800 60 V700 M330 380 H1270", PAPER, 16) + rect(300, 700, 1000, 34, PAPER) + "".join(rect(x, 40, 40, 680, PAPER) for x in (296, 1264)) + rect(296, 40, 1008, 30, PAPER)
    b += man(560, 880, 1.7, INK, "none", "#8c8a90") + lady(690, 880, 1.65, "#17132b", False, HAIR, -1, 8)
    return svg(b, d)


def cover():
    """The same composition as the cover on the site, as a 3000x3000 picture."""
    d, b = sky("#272048", "#6e6296", 3000, 3000)
    b += "".join(circ(x, y, r_, PAPER, .8) for x, y, r_ in ((450, 360, 7), (2460, 270, 8), (240, 990, 6), (2700, 900, 7), (760, 160, 5), (2100, 130, 5)))
    b += circ(1500, 1200, 360, MOON, .18) + circ(1500, 1200, 234, MOON)
    b += path("M0 1644 L270 1550 L560 1620 L1140 1460 L1560 1644 L1950 1530 L2280 1620 L2640 1490 L3000 1644 Z", VIOLET) + rect(0, 1644, 3000, 760, SEA)
    b += "".join(rect(x, y, w, 27, "#e0b558", op, 13) for x, y, w, op in ((1110, 1680, 780, 1), (1200, 1746, 600, 1), (1050, 1812, 900, .9), (1275, 1878, 450, .8), (1140, 1944, 720, .72), (1335, 2010, 330, .66), (1215, 2076, 570, .6), (1380, 2142, 240, .5)))
    b += rect(0, 2400, 3000, 600, NEAR) + rect(0, 2266, 3000, 28, INK) + "".join(rect(x, 2266, 30, 140, INK) for x in range(166, 3000, 450))
    b += f'<ellipse cx="330" cy="2010" rx="93" ry="480" fill="{INK}"/><ellipse cx="540" cy="2100" rx="72" ry="336" fill="{INK}"/>' + rect(312, 2420, 36, 70, INK) + rect(522, 2400, 36, 90, INK)
    b += lady(1465, 2720, 3.1, VIOLET) + line("M1545 2175 L1770 2490", INK, 10) + spitz(1830, 2635, 2.2)
    b += ('<text x="1500" y="380" text-anchor="middle" font-family="Georgia, serif" font-size="92" letter-spacing="30" fill="#f3d98b">ANTON CHEKHOV</text>'
          '<text x="1500" y="625" text-anchor="middle" font-family="Georgia, serif" font-weight="bold" font-size="216" fill="#ffffff">The Lady with</text>'
          '<text x="1500" y="885" text-anchor="middle" font-family="Georgia, serif" font-weight="bold" font-size="216" fill="#ffffff">the Little Dog</text>')
    return svg(b, d, 3000, 3000)


FILES = {"01_seafront": a_seafront, "02_wife": a_wife, "03_garden": a_garden, "04_moonsea": a_moonsea, "05_pier": a_pier, "06_room": a_room,
         "07_oreanda": a_oreanda, "08_waterfall": a_waterfall, "09_station": a_station, "10_moscow": a_moscow, "11_study": a_study, "12_club": a_club,
         "13_hotel": a_hotel, "14_fence": a_fence, "15_theatre": a_theatre, "16_stairs": a_stairs, "17_snowwalk": a_snowwalk, "18_bazaar": a_bazaar,
         "19_mirror": a_mirror, "20_window": a_window, "cover": cover}

if __name__ == "__main__":
    for n, fn in FILES.items():
        open(f"{OUT}/{n}.svg", "w", encoding="utf-8").write(fn())
    print("wrote", len(FILES), "svg files")

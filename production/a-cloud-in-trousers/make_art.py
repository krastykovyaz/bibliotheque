#!/usr/bin/env python3
"""The illustrations of A Cloud in Trousers: flat poster style with hard diagonals, a few loud colours. No blood or wounds are shown.
Writes art/*.svg (1600x900) and the two covers (3000x3000).  Run in this folder:  python3 make_art.py"""
import math, os, random

NIGHT, DEEP, YELLOW, RED, CREAM, INK, BLUE, PINK, GREY, SKIN = (
    "#171c34", "#2b3360", "#f2b705", "#d2402c", "#f6ecd6", "#14121a", "#4a6fa5", "#e58a8a", "#8c8fa3", "#e8bd98")
R = random.Random


def svg(body, bg, w=1600, h=900):
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}"><rect width="{w}" height="{h}" fill="{bg}"/>{body}</svg>'


def rect(x, y, w, h, f, rx=0, e=""):
    return f'<rect x="{x:.0f}" y="{y:.0f}" width="{w:.0f}" height="{h:.0f}" rx="{rx}" fill="{f}" {e}/>'


def circ(x, y, r, f, op=1):
    return f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{r:.0f}" fill="{f}" opacity="{op}"/>'


def path(d, f="none", s=None, sw=0, op=1):
    st = f' stroke="{s}" stroke-width="{sw}" stroke-linecap="round" stroke-linejoin="round"' if s else ""
    return f'<path d="{d}" fill="{f}" opacity="{op}"{st}/>'


def poly(pts, f, op=1):
    return path("M" + " L".join(f"{x:.0f} {y:.0f}" for x, y in pts) + " Z", f, op=op)


def at(x, y, s, body, rot=0, flip=1):
    return f'<g transform="translate({x:.0f} {y:.0f}) rotate({rot}) scale({s*flip:.3f} {s:.3f})">{body}</g>'


def rays(x, y, col, n=14, r=1900, op=.18):
    out = ""
    for i in range(n):
        a, b = i / n * 6.2832, (i + .45) / n * 6.2832
        out += poly([(x, y), (x + r * math.cos(a), y + r * math.sin(a)), (x + r * math.cos(b), y + r * math.sin(b))], col, op)
    return out


def cloud(x, y, s=1.0, col=CREAM, op=1):
    b = "".join(circ(a, c, r, col) for a, c, r in ((0, -20, 90), (95, 0, 66), (-98, 4, 62), (48, -58, 58), (-50, -50, 56), (150, 26, 40), (-150, 28, 40)))
    return at(x, y, s, f'<g opacity="{op}">{b}{rect(-170, 14, 340, 56, col, 28)}</g>')


def city(y, seed, col, lit=YELLOW, w=1600, h=900, hmin=110, hmax=330):
    r, x, out = R(seed), -20, ""
    while x < w:
        bw, bh = r.uniform(80, 170), r.uniform(hmin, hmax)
        out += rect(x, y - bh, bw, bh + h - y, col)
        for i in range(int(bw // 34)):
            for j in range(int(bh // 46)):
                if r.random() < .28:
                    out += rect(x + 14 + i * 34, y - bh + 18 + j * 46, 14, 22, lit)
        x += bw + r.uniform(4, 16)
    return out


def man(x, y, s=1.0, coat=YELLOW, pants=INK, arms=((-80, -120), (80, -120)), rot=0, flip=1, legs=((-30, 0), (30, 0)), hair=INK, head=True):
    """A tall young man, cropped head; feet near (0,0), about 330 high."""
    (lx, ly), (rx, ry) = legs
    g = path(f"M-16 -130 L{lx} {ly} M16 -130 L{rx} {ry}", s=pants, sw=30)
    g += path(f"M{lx-6} {ly+4} h-22 M{rx+6} {ry+4} h22", s=INK, sw=20)
    g += path("M-46 -250 Q0 -272 46 -250 L38 -122 Q0 -110 -38 -122 Z", coat)
    for sx, (hx, hy) in zip((-36, 36), arms):
        g += path(f"M{sx} -238 Q{(sx+hx)/2 + (24 if hx > sx else -24):.0f} {(-238+hy)/2+16:.0f} {hx} {hy}", s=coat, sw=27) + circ(hx, hy, 15, SKIN)
    if head:
        g += rect(-12, -276, 24, 24, SKIN) + circ(0, -296, 34, SKIN) + path("M-35 -298 Q-34 -338 0 -336 Q36 -338 35 -298 Q18 -316 -35 -298 Z", hair)
        g += path("M-20 -301 h13 M7 -301 h13", s=INK, sw=6) + path("M-10 -277 h20", s="#7a3b34", sw=5)
    return at(x, y, s, g, rot, flip)


def woman(x, y, s=1.0, dress=RED, flip=1, gloves=True, hair="#3a2420"):
    g = path("M-34 -250 Q0 -266 34 -250 L24 -170 L70 0 Q0 18 -70 0 L-24 -170 Z", dress)
    g += path("M-30 -240 Q-70 -190 -16 -170 M30 -240 Q70 -190 16 -170", s=dress, sw=18)
    if gloves:
        g += path("M-18 -172 Q0 -190 22 -168", s=CREAM, sw=16) + circ(-14, -170, 12, SKIN) + circ(14, -170, 12, SKIN)
    g += circ(0, -292, 32, SKIN) + path("M-38 -280 Q-46 -340 2 -336 Q48 -338 38 -278 Q28 -314 0 -314 Q-30 -310 -38 -280 Z", hair)
    g += path("M-17 -294 q6 4 12 0 M5 -294 q6 4 12 0", s=INK, sw=4) + path("M-9 -274 q9 6 18 0", s=RED, sw=5)
    g += path("M-52 -318 Q0 -340 54 -316", s=INK, sw=10) + path("M-28 -322 Q-22 -362 4 -360 Q30 -360 30 -322 Z", INK)
    return at(x, y, s, g, 0, flip)


def lamp(x, y, s=1.0):
    return at(x, y, s, circ(0, -330, 74, YELLOW, .18) + rect(-7, -310, 14, 310, INK) + poly([(-26, -352), (26, -352), (16, -306), (-16, -306)], YELLOW) + rect(-30, -366, 60, 14, INK) + rect(-22, -8, 44, 14, INK))


def p_cloud():
    b = rays(800, 260, YELLOW, op=.14) + city(900, 3, NIGHT, hmin=60, hmax=190)
    legs = path("M742 360 L646 850 M858 360 L975 838", s=INK, sw=86) + path("M700 350 H900", s=INK, sw=100) + path("M716 344 H884", s=YELLOW, sw=18)
    legs += path("M646 858 h-92 M975 846 h92", s=RED, sw=46) + path("M735 400 L660 790 M866 400 L950 782", s=DEEP, sw=6)
    return svg(b + legs + cloud(800, 270, 1.75), BLUE)


def p_window():
    b = rect(330, 80, 940, 720, DEEP) + "".join(path(f"M{x} {y} l-26 70", s=GREY, sw=5, op=.8) for x, y in ((R(i).uniform(380, 1260), R(i + 99).uniform(100, 700)) for i in range(120)))
    b += man(800, 1150, 2.5, coat=INK, arms=((-96, -330), (30, -130)), rot=6)
    b += path("M330 80 H1270 V800 H330 Z M800 80 V800 M330 330 H1270", s=CREAM, sw=26) + rect(290, 800, 1020, 34, CREAM, 6)
    b += "".join(path(f"M{x} 800 V690 M{x-60} 720 Q{x} 770 {x+60} 720", s=YELLOW, sw=12) + "".join(path(f"M{x+d} {y} q-14 -24 0 -46 q14 22 0 46", RED) for d, y in ((-60, 716), (0, 686), (60, 716))) for x in (170, 1430))
    return svg(b, NIGHT)


def p_midnight():
    cx, cy = 800, 430
    b = rays(cx, cy, RED, 12, op=.22) + circ(cx, cy, 340, CREAM) + circ(cx, cy, 300, "#efe0bd")
    for i in range(12):
        a = i / 12 * 6.2832
        b += path(f"M{cx+250*math.sin(a):.0f} {cy-250*math.cos(a):.0f} L{cx+290*math.sin(a):.0f} {cy-290*math.cos(a):.0f}", s=INK, sw=22 if i % 3 == 0 else 12)
    b += path(f"M{cx} {cy} V{cy-240} M{cx} {cy} L{cx-6} {cy-170}", s=INK, sw=22) + circ(cx, cy, 30, RED)
    b += poly([(1150, 90), (1550, 30), (1180, 190), (1110, 150)], "#cfd6e4") + rect(1080, 140, 90, 50, INK, 10, 'transform="rotate(-24 1125 165)"')
    b += city(900, 8, INK, hmin=40, hmax=150)
    return svg(b, DEEP)


def p_door():
    b = rect(0, 0, 1600, 760, "#6d3b4a") + "".join(rect(x, 0, 40, 760, "#77445a") for x in range(40, 1600, 140)) + rect(0, 760, 1600, 140, "#3a2430")
    b += rect(930, 110, 420, 660, CREAM) + rect(960, 140, 360, 630, "#f7d97a") + poly([(960, 140), (1110, 200), (1110, 770), (960, 770)], "#8a5a3a")
    b += woman(1200, 790, 1.6, RED, flip=-1) + man(520, 800, 1.55, coat="#5a5f78", arms=((-60, -130), (44, -130)))
    b += rect(150, 190, 250, 320, YELLOW, 6) + rect(172, 212, 206, 276, "#4f6a4a") + circ(275, 320, 54, SKIN) + path("M214 488 Q230 376 275 378 Q322 376 338 488 Z", "#3a2a26") + path("M220 330 Q214 250 275 250 Q340 250 330 340 L312 300 Q276 268 240 302 Z", "#3a2a26") + path("M255 345 q20 12 40 -2", s="#8a4a3a", sw=5) + path("M254 316 h12 M286 316 h12", s=INK, sw=5)
    return svg(b, "#6d3b4a")


def p_nerves():
    b = rays(800, 1000, YELLOW, 18, op=.12)
    r = R(5)
    for i, (x, col) in enumerate(((240, CREAM), (520, YELLOW), (800, CREAM), (1080, PINK), (1360, YELLOW))):
        y = 640 - (i % 2) * 90
        zz = lambda pts: path("M" + " L".join(f"{px:.0f} {py:.0f}" for px, py in pts), s=col, sw=18)
        b += zz([(x, y - 240), (x - 24, y - 190), (x + 22, y - 140), (x, y - 100)]) + circ(x, y - 270, 40, col)
        b += zz([(x - 12, y - 190), (x - 90, y - 230), (x - 120, y - 300 + r.uniform(-20, 20))]) + zz([(x + 14, y - 160), (x + 90, y - 140), (x + 130, y - 220)])
        b += zz([(x, y - 100), (x - 70, y - 40), (x - 40, y + 40)]) + zz([(x, y - 100), (x + 78, y - 60), (x + 120, y + 8)])
        b += path(f"M{x-14} {y-276} h1 M{x+14} {y-276} h1", s=INK, sw=12)
    b += rect(0, 700, 1600, 200, "#7a4c30") + "".join(path(f"M{x} 700 L{x-120} 900", s="#5f3a26", sw=8) for x in range(100, 1800, 160))
    return svg(b, RED)


def p_fire():
    b = city(900, 14, INK, "#ff9a3a", hmin=80, hmax=220)
    flame = lambda x, y, s, c: at(x, y, s, path("M0 0 C-150 -10 -170 -190 -70 -270 C-80 -190 -30 -180 -30 -180 C-60 -320 40 -380 30 -470 C130 -390 110 -270 90 -220 C130 -230 140 -280 140 -280 C200 -140 130 0 0 0 Z", c))
    b += flame(800, 800, 1.6, RED) + flame(790, 800, 1.15, "#f07a1e") + flame(805, 800, .72, YELLOW)
    b += man(800, 800, 1.15, coat=INK, arms=((-130, -360), (130, -360)))
    b += path("M60 900 L640 560", s=GREY, sw=16) + path("M120 900 L700 560", s=GREY, sw=16) + "".join(path(f"M{100+i*72} {877-i*42} l60 0", s=GREY, sw=12) for i in range(8))
    return svg(b, "#3a1a2c")


def p_street():
    b = rays(1250, 120, CREAM, 14, op=.25) + city(560, 21, "#8a5a44", CREAM, hmin=140, hmax=420) + rect(0, 560, 1600, 340, "#4a4550")
    r = R(22)
    cols = (BLUE, "#3d6a4c", RED, "#5a4a6a", "#8a6a3a", GREY)
    for row, (y, s) in enumerate(((650, .62), (740, .78), (870, .96))):
        for i in range(11 - row * 2):
            x = 60 + i * (1500 / (10.4 - row * 2)) + r.uniform(-30, 30)
            b += man(x, y, s, coat=r.choice(cols), arms=((-70, -330) if r.random() < .5 else (-60, -130), (70, -330) if r.random() < .4 else (60, -130)))
    b += rect(0, 885, 1600, 15, INK)
    return svg(b, "#e8a24a")


def p_speaker():
    b = rays(800, 330, RED, 16, op=.5) + rect(0, 700, 1600, 200, INK)
    r = R(31)
    for y, s in ((760, 1.0), (850, 1.2)):
        for i in range(14):
            x = i * 125 + r.uniform(-25, 25)
            if 640 < x < 960 and y < 800:
                continue
            b += circ(x, y, 46 * s, "#3b3650") + path(f"M{x-80*s:.0f} 900 Q{x-70*s:.0f} {y+30:.0f} {x:.0f} {y+34:.0f} Q{x+70*s:.0f} {y+30:.0f} {x+80*s:.0f} 900 Z", "#3b3650")
    b += man(800, 720, 1.75, coat=YELLOW, arms=((-112, -130), (130, -330)))
    b += "".join(path(f"M800 {y} l0 {h}", s=INK, sw=14) for y, h in ((300, 90),)) + rect(660, 600, 280, 140, "#7a4c30", 8) + rect(640, 585, 320, 28, "#8e5c3a", 6)
    return svg(b, YELLOW if False else CREAM)


def p_blouse():
    b = rays(1150, 260, CREAM, 18, op=.35) + circ(1150, 260, 150, CREAM) + rect(0, 760, 1600, 140, "#3d6a4c")
    b += man(620, 790, 2.0, coat=YELLOW, arms=((-92, -150), (104, -200)), legs=((-60, 0), (64, -8)))
    b += path("M620 290 l-30 40 l30 90 l30 -90 Z", INK)
    b += circ(652, 196, 28, "none") + f'<circle cx="646" cy="188" r="22" fill="none" stroke="{INK}" stroke-width="6"/>' + path("M668 190 Q720 260 660 340", s=INK, sw=4)
    b += path("M828 390 Q960 560 1140 690", s=INK, sw=6)
    b += at(1180, 750, 1.0, f'<ellipse cx="0" cy="-60" rx="110" ry="62" fill="#c9a06a"/>' + circ(96, -130, 58, "#c9a06a") + circ(118, -128, 30, INK) + path("M60 -170 l-24 -34 l48 8 Z M128 -176 l30 -26 l4 44 Z", INK) + circ(108, -142, 9, CREAM) + circ(136, -134, 9, CREAM) + path("M-70 -20 V10 M-20 -10 V10 M40 -10 V10 M80 -24 V10", s="#c9a06a", sw=26) + path("M-104 -86 q-46 -10 -30 -50 q20 -20 30 10", s="#c9a06a", sw=16) + path("M110 -190 h-70 q34 -76 104 -40 Z", INK))
    return svg(b, "#e8823a")


def p_thunder():
    b = city(900, 41, INK, YELLOW, hmin=90, hmax=260)
    for x, y, s in ((260, 250, 1.5), (640, 190, 1.9), (1120, 260, 1.7), (1440, 150, 1.3)):
        b += cloud(x, y, s, "#e4e0ee")
    b += poly([(820, 270), (720, 500), (830, 480), (740, 720), (990, 420), (870, 440), (960, 270)], YELLOW)
    b += path("M520 160 l70 30 M760 160 l-70 30", s=INK, sw=18) + circ(580, 215, 16, INK) + circ(700, 215, 16, INK) + path("M570 290 Q640 250 712 290", s=INK, sw=16)
    b += "".join(lamp(x, 900, 1.15) for x in (160, 1420))
    return svg(b, DEEP)


def p_tavern():
    b = rect(0, 0, 1600, 900, "#3b2a3a") + circ(1240, 300, 210, YELLOW, .25) + circ(1240, 300, 150, YELLOW, .9) + circ(1240, 300, 120, "#f6d868")
    b += path("M1166 300 Q1160 180 1240 182 Q1322 180 1314 300 L1346 470 Q1240 430 1134 470 Z", BLUE) + circ(1240, 290, 56, SKIN) + path("M1208 284 q12 -10 24 0 M1248 284 q12 -10 24 0", s=INK, sw=5) + path("M1228 320 q12 6 24 0", s="#8a4a3a", sw=5)
    b += man(520, 1010, 2.3, coat="#2f3a5a", arms=((-20, -150), (120, -150)), rot=8)
    b += rect(200, 690, 1100, 46, "#8a5a38", 10) + rect(260, 736, 36, 170, "#5f3a26") + rect(1190, 736, 36, 170, "#5f3a26")
    b += path("M760 690 V560 Q760 530 782 520 V470 H814 V520 Q836 530 836 560 V690 Z", "#3d6a4c") + path("M900 600 H980 Q976 650 940 652 Q904 650 900 600 Z M940 652 V690 M910 690 H970", "#a8303c", s=CREAM, sw=7)
    return svg(b, "#3b2a3a")


def p_knock():
    b = city(900, 51, "#22284a", hmin=260, hmax=520) + rect(560, 130, 520, 770, "#4a3448") + rect(640, 220, 360, 680, "#7a4c30", 10) + rect(680, 270, 280, 240, "#8e5c3a", 6) + rect(680, 560, 280, 300, "#8e5c3a", 6) + circ(950, 560, 16, YELLOW)
    b += rect(1150, 260, 190, 240, YELLOW) + path("M1245 260 V500 M1150 380 H1340", s="#4a3448", sw=14)
    b += man(440, 870, 1.55, coat=YELLOW, arms=((-44, -130), (140, -250)), rot=5)
    b += "".join(path(f"M{x} {y} l-20 56", s="#9fb0dd", sw=5, op=.65) for x, y in ((R(i).uniform(0, 1620), R(i + 500).uniform(0, 850)) for i in range(200)))
    b += lamp(1460, 900, 1.3)
    return svg(b, NIGHT)


def p_heart():
    b = city(640, 61, "#57456a", CREAM, hmin=60, hmax=200) + rect(0, 640, 1600, 260, "#8a6a5a") + path("M650 900 L790 640 H830 L1100 900 Z", "#c7ab8a")
    b += man(760, 850, 1.35, coat="#3a4468", arms=((8, -200), (44, -214)), legs=((-40, 0), (26, -6)), rot=4)
    heart = "M0 40 C-90 -20 -80 -100 -34 -100 Q-6 -100 0 -66 Q6 -100 34 -100 C80 -100 90 -20 0 40 Z"
    b += at(790, 580, .95, path(heart, RED))
    r = R(62)
    b += "".join(at(x, y, s, path(heart, RED)) for x, y, s in ((640 - i * 80 + r.uniform(-20, 20), 860 + r.uniform(-20, 20), .22) for i in range(7)))
    b += circ(1300, 200, 110, CREAM) + rays(1300, 200, CREAM, 16, 420, .25)
    return svg(b, "#d9788a")


def p_universe():
    r = R(71)
    star = lambda x, y, s: at(x, y, s, path("M0 -30 L7 -7 L30 0 L7 7 L0 30 L-7 7 L-30 0 L-7 -7 Z", CREAM))
    b = "".join(circ(r.uniform(0, 1600), r.uniform(0, 900), r.uniform(1.5, 4), CREAM, round(r.uniform(.4, 1), 2)) for _ in range(260))
    b += "".join(star(r.uniform(80, 1520), r.uniform(60, 420), r.uniform(.6, 1.6)) for _ in range(14))
    b += path("M180 900 C200 560 520 440 800 480 C1120 440 1430 580 1440 900 Z", "#232a52")
    b += path("M760 600 C700 380 1010 300 1110 470 C1190 610 1040 690 990 790 C950 870 830 860 830 790", s="#6b76b4", sw=40) + path("M860 590 C850 500 990 460 1020 540 C1050 610 950 630 940 700", s="#6b76b4", sw=28)
    b += path("M560 700 q90 60 180 0", s="#6b76b4", sw=24) + path("M250 900 q60 -130 200 -110 q120 30 110 110 Z", "#3a447a") + man(130, 900, .5, coat=YELLOW, arms=((-60, -130), (70, -350)))
    return svg(b, "#0f1228")


PICTURES = {
    "01_cloud": (p_cloud, "A great white cloud in black trousers and red boots strides over the roofs of a city"),
    "02_window": (p_window, "A young man leans his forehead against a rainy window between two candelabra"),
    "03_midnight": (p_midnight, "A large clock strikes twelve over the dark roofs, and a knife blade flashes beside it"),
    "04_door": (p_door, "A woman with gloves in her hands stands in a lighted doorway; the young man faces her beneath a painted portrait"),
    "05_nerves": (p_nerves, "Five thin zigzag figures, the nerves, dance a wild tap dance on a wooden floor"),
    "06_fire": (p_fire, "A man with raised arms stands in tall flames above the city; a fire ladder reaches toward him"),
    "07_street": (p_street, "A crowd fills a city street under an orange sky"),
    "08_speaker": (p_speaker, "The poet in a yellow blouse raises his arm on a platform before a dark hall"),
    "09_blouse": (p_blouse, "The poet in a yellow blouse with a monocle walks out into the sun leading a pug in a cocked hat on a chain"),
    "10_thunder": (p_thunder, "Storm clouds with a frowning face hurl lightning at the night city"),
    "11_tavern": (p_tavern, "A man slumps at a tavern table with a bottle and glass; from the corner a round golden icon looks at him"),
    "12_knock": (p_knock, "At night in the rain a man in a yellow blouse knocks at a closed door beside a lighted window"),
    "13_heart": (p_heart, "A man carries his red heart in his hands along a road out of the city, small red petals behind him"),
    "14_universe": (p_universe, "Under a sky full of stars a huge ear rests on a sleeping shape, and a tiny man in yellow raises his hand"),
}


def cover(ru=False):
    b = rays(1500, 1500, YELLOW, 18, 2800, .16) + city(3000, 93, NIGHT, w=3000, h=3000, hmin=150, hmax=520)
    b += path("M1385 1780 L1130 2780 M1615 1780 L1900 2740", s=INK, sw=190) + path("M1300 1760 H1700", s=INK, sw=210) + path("M1335 1740 H1665", s=YELLOW, sw=36)
    b += path("M1130 2800 h-200 M1900 2760 h200", s=RED, sw=100) + cloud(1500, 1580, 3.9)
    author, t1, t2 = ("ВЛАДИМИР МАЯКОВСКИЙ", "Облако", "в штанах") if ru else ("VLADIMIR MAYAKOVSKY", "A Cloud", "in Trousers")
    f = 'font-family="Lora, Georgia, serif" text-anchor="middle"'
    b += f'<text x="1500" y="270" {f} font-size="110" letter-spacing="20" fill="{YELLOW}">{author}</text>' + rect(1200, 350, 600, 10, YELLOW)
    b += f'<text x="1500" y="700" {f} font-size="330" font-weight="700" fill="{CREAM}">{t1}</text><text x="1500" y="1040" {f} font-size="330" font-weight="700" fill="{CREAM}">{t2}</text>'
    return svg(b, BLUE, 3000, 3000)


if __name__ == "__main__":
    os.makedirs("art", exist_ok=True)
    for n, (fn, _) in PICTURES.items():
        open(f"art/{n}.svg", "w", encoding="utf-8").write(fn())
    open("art/cover.svg", "w", encoding="utf-8").write(cover())
    open("art/cover_ru.svg", "w", encoding="utf-8").write(cover(True))
    print(len(PICTURES), "pictures and 2 covers")

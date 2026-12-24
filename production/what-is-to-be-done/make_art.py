#!/usr/bin/env python3
"""Draws the covers and one picture per part as SVG and renders them to art/png/ with headless Chrome. Run: python3 make_art.py"""
import math, os, random, subprocess

D = os.path.dirname(os.path.abspath(__file__))
ART = os.path.join(D, "art"); PNG = os.path.join(ART, "png")
os.makedirs(PNG, exist_ok=True)
CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
FONTS = os.path.join(D, "..", "pipeline", "fonts")


def R(x, y, w, h, fill, extra=""):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{fill}" {extra}/>'


def C(x, y, r, fill, extra=""):
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{fill}" {extra}/>'


def E(x, y, rx, ry, fill, extra=""):
    return f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="{fill}" {extra}/>'


def PATH(d, fill="none", extra=""):
    return f'<path d="{d}" fill="{fill}" {extra}/>'


def line(x1, y1, x2, y2, stroke, w, extra=""):
    return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{stroke}" stroke-width="{w}" stroke-linecap="round" {extra}/>'


def grad(i, stops):
    return f'<linearGradient id="{i}" x1="0" y1="0" x2="0" y2="1">' + "".join(f'<stop offset="{o}" stop-color="{c}"/>' for o, c in stops) + "</linearGradient>"


def glow(i, color, o=0.85):
    return f'<radialGradient id="{i}"><stop offset="0" stop-color="{color}" stop-opacity="{o}"/><stop offset="1" stop-color="{color}" stop-opacity="0"/></radialGradient>'


def dots(n, x0, x1, y0, y1, r0, r1, color, seed):
    g = random.Random(seed)
    return "".join(C(round(g.uniform(x0, x1)), round(g.uniform(y0, y1)), round(g.uniform(r0, r1), 1), color, f'opacity="{g.uniform(.4, .9):.2f}"') for _ in range(n))


def svg(name, defs, body, w=1600, h=900, style=""):
    s = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}">{style}<defs>{defs}</defs>{body}</svg>'
    open(os.path.join(ART, name + ".svg"), "w", encoding="utf-8").write(s)


def woman(x, y, s, dress, skin="#e8c3a4", hair="#3a2620", extra=""):
    """A woman in a long 1860s dress seen from the side or back; (x, y) is where the hem meets the ground."""
    return (f'<g transform="translate({x},{y}) scale({s})" {extra}>'
            + PATH("M-62,0 C-46,-70 -30,-118 -18,-150 L18,-150 C30,-118 46,-70 62,0 Z", dress)
            + PATH("M-19,-148 C-25,-182 -20,-206 -9,-212 L9,-212 C20,-206 25,-182 19,-148 Z", dress)
            + C(0, -233, 20, skin) + PATH("M-21,-232 C-24,-262 22,-264 22,-232 C12,-244 -10,-244 -21,-232 Z", hair) + C(15, -247, 10, hair)
            + "</g>")


# ---------- prologue: the Liteiny bridge, a summer night in 1856 ----------
def prologue():
    body = R(0, 0, 1600, 900, "url(#sky)") + dots(90, 0, 1600, 0, 320, 1, 2.6, "#f4e8c8", 1) + C(1260, 170, 110, "url(#moonglow)") + C(1260, 170, 42, "#f3e6c0")
    g = random.Random(4); x = 0
    while x < 1600:
        w = g.randint(60, 150); h = g.randint(50, 130)
        body += R(x, 520 - h, w, h, "#1a1f3d")
        for _ in range(g.randint(0, 3)):
            body += R(x + g.randint(8, w - 18), 520 - g.randint(20, h - 14), 8, 11, "#e9bd66", 'opacity="0.7"')
        x += w
    body += PATH("M1010,450 L1022,300 L1028,300 L1040,450 Z", "#1a1f3d") + line(1025, 300, 1025, 232, "#c79a4a", 4)
    body += R(0, 520, 1600, 380, "url(#water)")
    for i in range(70):
        g = random.Random(100 + i); y = g.randint(540, 890); x = g.randint(0, 1540)
        body += line(x, y, x + g.randint(20, 70), y, "#8f93bd", 2, 'opacity="0.35"')
    for i in range(12):
        body += line(1260 - 60 + (i % 3) * 18, 545 + i * 26, 1260 + 50 - (i % 4) * 14, 545 + i * 26, "#f3e6c0", 4, 'opacity="0.55"')
    deck = "M0,560 L1600,560 L1600,610 L1460,610 C1400,700 1220,700 1160,610 L1020,610 C960,700 780,700 720,610 L580,610 C520,700 340,700 280,610 L140,610 C100,672 40,690 0,690 Z"
    body += PATH(deck, "#0e1128") + R(0, 548, 1600, 14, "#2b2f52")
    for x in range(10, 1600, 34):
        body += line(x, 516, x, 548, "#0e1128", 6)
    body += R(0, 508, 1600, 10, "#0e1128")
    for x in (300, 800, 1300):
        body += C(x, 396, 90, "url(#lamp)") + line(x, 510, x, 404, "#0e1128", 9) + R(x - 14, 382, 28, 30, "#ffd98a") + PATH(f"M{x-20},382 L{x},362 L{x+20},382 Z", "#0e1128")
    # a man's cap left on the rail
    body += E(690, 505, 46, 8, "#05060f") + PATH("M658,503 C662,474 716,470 724,500 Z", "#05060f") + line(664, 498, 720, 496, "#c79a4a", 3) + C(701, 486, 3.5, "#e9bd66")
    svg("1_bridge", grad("sky", [(0, "#0f132e"), (.6, "#34376a"), (1, "#7a6486")]) + grad("water", [(0, "#2c3060"), (1, "#0c0f26")]) + glow("moonglow", "#f3e6c0", .5) + glow("lamp", "#ffcf7a"), body)


# ---------- I: the house on Gorokhovaya, one window where Verochka sews ----------
def family():
    body = R(0, 0, 1600, 900, "url(#sky)") + R(150, 90, 1300, 750, "#8a5a46") + PATH("M120,96 L1480,96 L1440,52 L160,52 Z", "#3d2a33") + R(150, 96, 1300, 20, "#d8b98a")
    g = random.Random(7)
    for row, y in enumerate((150, 320, 490, 660)):
        for col, x in enumerate(range(230, 1340, 180)):
            if (row, col) == (1, 3) or (row, col) == (1, 2) or (row == 3 and col in (2, 3)):
                continue
            lit = g.random() < .18
            body += R(x - 10, y - 12, 130, 8, "#d8b98a") + R(x, y, 110, 130, "#e7b86a" if lit else "#2b2740") + line(x + 55, y, x + 55, y + 130, "#c9a77b", 6) + line(x, y + 45, x + 110, y + 45, "#c9a77b", 6)
    body += C(880, 385, 250, "url(#warm)") + R(578, 300, 476, 190, "#f6d28a") + R(560, 288, 512, 14, "#d8b98a") + R(560, 488, 512, 18, "#d8b98a")
    body += PATH("M578,300 C640,330 640,430 600,490 L578,490 Z", "#8f3f3a") + PATH("M1054,300 C992,330 992,430 1032,490 L1054,490 Z", "#8f3f3a")
    body += R(815, 300, 8, 190, "#b88a5a") + R(720, 448, 230, 10, "#4a2e2a") + line(735, 458, 735, 490, "#4a2e2a", 8) + line(935, 458, 935, 490, "#4a2e2a", 8)
    body += woman(720, 545, .78, "#40315a") .replace("translate(720,545)", "translate(700,520)") + PATH("M720,412 C748,424 762,438 790,444", "none", 'stroke="#40315a" stroke-width="12" stroke-linecap="round"')
    body += PATH("M770,448 C800,430 850,440 868,458 C840,470 800,462 770,448 Z", "#f4eee0") + R(900, 404, 8, 44, "#e8dcc0") + E(904, 396, 6, 12, "#ffb648")
    body += R(0, 506, 1600, 0, "none") + R(578, 490, 476, 4, "#8a5a46")
    body += R(700, 660, 180, 180, "#35222a") + PATH("M700,660 C700,590 880,590 880,660 Z", "#35222a") + R(0, 840, 1600, 60, "#2a2434")
    for x in (80, 1520):
        body += C(x, 620, 80, "url(#warm)") + line(x, 840, x, 630, "#1b1726", 10) + R(x - 16, 596, 32, 36, "#ffd98a")
    svg("2_house", grad("sky", [(0, "#232a55"), (1, "#b47a78")]) + glow("warm", "#ffd58a", .75), body)


# ---------- II: the first dream, out of the cellar into the field ----------
def dream():
    body = R(0, 0, 1600, 900, "url(#cellar)")
    door = "M540,800 L540,300 C540,110 1060,110 1060,300 L1060,800 Z"
    body += f'<clipPath id="door"><path d="{door}"/></clipPath><g clip-path="url(#door)">' + R(540, 100, 520, 420, "url(#day)") + C(930, 250, 150, "url(#sun)") + C(930, 250, 52, "#fff3c4")
    body += PATH("M540,500 C680,450 820,520 1060,465 L1060,800 L540,800 Z", "#8fb05a") + PATH("M540,590 C720,540 860,650 1060,580 L1060,800 L540,800 Z", "#c9b54e")
    body += PATH("M760,800 C800,700 850,640 800,560 C790,540 800,510 820,495 L836,498 C822,515 822,540 840,560 C920,650 880,720 920,800 Z", "#e8d69a")
    g = random.Random(3)
    for _ in range(170):
        x = g.randint(540, 1060); y = g.randint(600, 790)
        body += line(x, y, x + g.randint(-8, 8), y - g.randint(18, 40), "#e9cf63", 3) + C(x, y - 30, 3, g.choice(["#f4e08a", "#f08a6a", "#ffffff"]))
    body += "</g>" + PATH(door, "none", 'stroke="#c79a4a" stroke-width="14"')
    body += PATH("M540,800 L1060,800 L1280,900 L330,900 Z", "#e9c873", 'opacity="0.45"')
    body += PATH("M540,800 L540,300 L420,240 L420,856 Z", "#5a3a2c") + line(440, 300, 440, 820, "#3b261e", 6) + line(485, 320, 485, 810, "#3b261e", 6) + C(520, 560, 10, "#c79a4a")
    body += woman(800, 800, 1.35, "#7a3550")
    for x, y in ((120, 150), (1340, 180)):
        body += R(x, y, 150, 90, "#111018") + "".join(line(x + i * 30, y, x + i * 30, y + 90, "#4a4658", 8) for i in range(1, 5))
    body += R(1150, 700, 230, 24, "#24202c") + line(1170, 724, 1160, 850, "#24202c", 16) + line(1360, 724, 1370, 850, "#24202c", 16)
    svg("3_dream", grad("cellar", [(0, "#17151f"), (1, "#3a2f38")]) + grad("day", [(0, "#6fa8d8"), (1, "#fbe6b0")]) + glow("sun", "#fff0b0", .9), body)


# ---------- III: the sewing workshop ----------
def workshop():
    body = R(0, 0, 1600, 900, "url(#wall)") + R(0, 690, 1600, 210, "#7a4f36")
    for x in range(0, 1600, 160):
        body += line(x, 690, x - 90, 900, "#64402c", 4)
    for x in (130, 660, 1190):
        body += R(x, 90, 280, 370, "url(#pane)") + PATH(f"M{x},90 L{x+280},90 L{x+280},460 L{x},460 Z", "none", 'stroke="#f2e2c4" stroke-width="16"') + line(x + 140, 90, x + 140, 460, "#f2e2c4", 10) + line(x, 230, x + 280, 230, "#f2e2c4", 10)
        body += PATH(f"M{x-30},72 C{x+50},180 {x+30},320 {x-30},480 Z", "#9c4a2e") + PATH(f"M{x+310},72 C{x+230},180 {x+250},320 {x+310},480 Z", "#9c4a2e")
    body += woman(300, 760, 1.25, "#3f5570") + woman(690, 720, 1.2, "#7a3550", hair="#7a4a26") + woman(1020, 720, 1.2, "#4d6a4a", hair="#22181a") + woman(1340, 760, 1.25, "#5a4478", hair="#8a5a30")
    body += R(250, 585, 1100, 34, "#4a2e22") + R(280, 619, 22, 190, "#3b241b") + R(1298, 619, 22, 190, "#3b241b") + R(780, 619, 22, 170, "#3b241b")
    body += PATH("M370,585 C420,545 500,560 560,578 C600,590 640,568 660,585 L650,660 C560,640 470,680 390,645 Z", "#f4eee0")
    body += PATH("M880,585 C930,556 1010,556 1080,585 L1090,650 C1010,630 940,665 885,635 Z", "#d9a3a0")
    # a hand sewing machine, spools and scissors
    body += R(720, 562, 150, 22, "#1d1a22") + PATH("M735,562 L735,505 C750,478 830,478 855,505 L855,562 L835,562 L835,520 C815,505 775,505 765,520 L765,562 Z", "#1d1a22") + C(862, 515, 20, "#c79a4a") + line(748, 560, 748, 578, "#c9c9d2", 4)
    for i, c in enumerate(("#b8443c", "#2f6c8a", "#d9a940")):
        body += R(1140 + i * 40, 552, 26, 32, c) + R(1136 + i * 40, 548, 34, 6, "#6b4a2e") + R(1136 + i * 40, 582, 34, 6, "#6b4a2e")
    body += C(320, 575, 9, "none", 'stroke="#c9c9d2" stroke-width="5"') + C(345, 575, 9, "none", 'stroke="#c9c9d2" stroke-width="5"')
    svg("4_workshop", grad("wall", [(0, "#c9a981"), (1, "#a9805f")]) + grad("pane", [(0, "#9ecbe6"), (1, "#f8e7bd")]), body)


# ---------- IV: the fourth dream, the palace of iron and glass among fields and gardens ----------
def palace():
    body = R(0, 0, 1600, 900, "url(#sky)") + C(1300, 180, 170, "url(#sun)") + C(1300, 180, 55, "#fff4c8")
    body += PATH("M0,470 C300,400 620,470 900,430 C1180,390 1400,450 1600,420 L1600,900 L0,900 Z", "#8aa66a")
    iron, glass = "#e8eef0", "url(#glass)"
    body += R(330, 400, 940, 210, glass, f'stroke="{iron}" stroke-width="6"')
    body += PATH("M620,400 C620,150 980,150 980,400 Z", glass, f'stroke="{iron}" stroke-width="7"')
    for a in range(1, 8):
        t = math.pi * a / 8
        body += line(800, 400, 800 - 178 * math.cos(t), 400 - 185 * math.sin(t), iron, 4)
    body += line(800, 213, 800, 150, iron, 6) + C(800, 146, 11, "#c79a4a")
    for x0 in (330, 1030):
        body += PATH(f"M{x0},400 C{x0},300 {x0+240},300 {x0+240},400 Z", glass, f'stroke="{iron}" stroke-width="6"')
    for x in range(330, 1271, 47):
        body += line(x, 400, x, 610, iron, 4)
    for y in (400, 470, 540):
        body += line(330, y, 1270, y, iron, 6)
    for x in range(354, 1250, 47):
        body += PATH(f"M{x-23},540 C{x-23},505 {x+23},505 {x+23},540", "none", f'stroke="{iron}" stroke-width="3"')
    body += R(300, 610, 1000, 22, "#e9ddc0") + PATH("M720,632 L880,632 L1010,900 L590,900 Z", "#ead9a8")
    g = random.Random(11)
    for x, y, s in [(110, 600, 1.2), (220, 640, 1), (1390, 620, 1.1), (1500, 590, 1.3), (60, 560, .8), (1330, 560, .7)]:
        body += line(x, y, x, y + 70 * s, "#5a3a26", 12) + C(x, y - 20, 60 * s, "#4f7a44") + C(x - 35 * s, y + 6, 40 * s, "#5f8a4c") + C(x + 34 * s, y + 4, 42 * s, "#43703c")
        for _ in range(12):
            body += C(x + g.randint(-55, 55) * s, y - 20 + g.randint(-45, 35) * s, 6, "#f0b44a")
    for side in ((0, 640), (960, 1600)):
        for row in range(7):
            y = 700 + row * 30
            for x in range(side[0], side[1], 16):
                xx = x + g.randint(-5, 5)
                if 590 - (y - 632) * .1 < xx < 1010 + (y - 632) * .05:
                    continue
                body += line(xx, y + 18, xx + g.randint(-5, 5), y - 6, g.choice(["#d9bd4e", "#e6cc62", "#c9a93f"]), 4)
    body += woman(780, 760, .55, "#7a3550") + woman(830, 752, .6, "#f2ead8", hair="#d9a940")
    svg("5_palace", grad("sky", [(0, "#5f95cc"), (1, "#fce3ae")]) + grad("glass", [(0, "#dff1f6"), (1, "#8fbacb")]) + glow("sun", "#fff0b0", .9), body)


# ---------- V: the sleighing party ----------
def sleigh():
    body = R(0, 0, 1600, 900, "url(#sky)") + C(330, 250, 130, "url(#sun)") + C(330, 250, 46, "#ffd9a0")
    g = random.Random(5)
    for x in range(0, 1601, 46):
        h = g.randint(90, 210); y = 520 + g.randint(-18, 18)
        body += PATH(f"M{x-36},{y} L{x},{y-h} L{x+36},{y} Z", "#3e5168", 'opacity="0.85"')
    body += PATH("M0,500 C350,465 700,540 1050,505 C1300,480 1450,520 1600,500 L1600,900 L0,900 Z", "url(#snow)")

    def horse(x, y, s, col):
        t = f'<g transform="translate({x},{y}) scale({s})">'
        for d in ("M-70,0 L-110,60 L-135,112", "M-40,8 L-44,70 L-22,118", "M58,6 L96,55 L140,70", "M84,-6 L130,30 L126,82"):
            t += PATH(d, "none", f'stroke="{col}" stroke-width="15" stroke-linecap="round" stroke-linejoin="round"')
        t += E(0, -14, 100, 44, col) + PATH("M55,-35 C90,-70 105,-112 122,-128 L152,-112 C136,-90 130,-44 92,-6 Z", col) + PATH("M120,-132 C146,-138 180,-100 190,-82 C186,-68 170,-66 160,-76 L124,-104 Z", col)
        t += PATH("M128,-130 L132,-160 L146,-132 Z", col) + PATH("M118,-126 C90,-112 80,-70 52,-50 C76,-54 108,-82 130,-112 Z", "#1c1416") + PATH("M-92,-32 C-140,-40 -160,0 -195,12 C-160,26 -122,4 -88,-4 Z", "#1c1416")
        return t + "</g>"
    body += horse(1130, 600, .92, "#6a3d2a") + horse(1190, 640, 1.0, "#3a2c2e") + horse(1100, 680, 1.06, "#8a4a2c")
    body += PATH("M1195,520 C1230,420 1330,430 1340,545", "none", 'stroke="#9c2f2a" stroke-width="16"') + C(1262, 458, 12, "#e3c27a")
    body += line(690, 640, 1120, 640, "#3b241b", 9) + PATH("M910,590 C1000,590 1060,565 1190,545", "none", 'stroke="#2a1a14" stroke-width="5"')
    body += woman(580, 690, .72, "#2f5c74") + woman(690, 690, .76, "#7a3550", hair="#7a4a26")
    body += E(800, 505, 30, 45, "#2a2f48") + C(800, 447, 22, "#e8c3a4") + R(778, 410, 44, 30, "#241a1c") + line(815, 500, 912, 578, "#2a2f48", 14)
    body += PATH("M450,565 C470,660 500,700 560,705 L860,705 C930,700 950,650 935,590 C905,630 870,625 850,610 C740,650 560,640 450,565 Z", "#9c2f2a")
    body += PATH("M430,752 L900,752 C970,752 990,700 950,682", "none", 'stroke="#2a1a14" stroke-width="12" stroke-linecap="round"') + line(560, 705, 545, 752, "#2a1a14", 10) + line(820, 705, 835, 752, "#2a1a14", 10)
    for x in range(120, 420, 60):
        body += E(x + g.randint(-15, 15), 750 + g.randint(-40, 20), g.randint(30, 60), g.randint(10, 22), "#ffffff", 'opacity="0.6"')
    body += dots(320, 0, 1600, 0, 900, 1.5, 4.5, "#ffffff", 9)
    svg("6_sleigh", grad("sky", [(0, "#6b7fae"), (.6, "#e7b6a4"), (1, "#f6dcc0")]) + grad("snow", [(0, "#f7f4f2"), (1, "#b9c6dc")]) + glow("sun", "#ffd9a0", .8), body)


# ---------- VI: change of scene, the pink dress and the carriage ----------
def carriage():
    body = R(0, 0, 1600, 900, "url(#sky)")
    for x, w, h, col in ((0, 300, 330, "#d9b48a"), (300, 380, 390, "#e6d3ae"), (680, 270, 320, "#c99478"), (950, 400, 370, "#dfc79c"), (1350, 250, 320, "#caa386")):
        body += R(x, 600 - h, w, h, col) + R(x, 600 - h - 14, w, 16, "#8a6a58")
        for wy in range(640 - h, 520, 100):
            for wx in range(x + 30, x + w - 60, 80):
                body += R(wx, wy, 40, 62, "#5d6f8c") + line(wx + 20, wy, wx + 20, wy + 62, "#efe6d0", 4) + R(wx - 6, wy - 9, 52, 7, "#f4ead2")
    body += R(0, 600, 1600, 300, "url(#road)")
    for x, y in ((140, 600), (1470, 600)):
        body += line(x, y + 70, x, y - 90, "#5a3a26", 16) + C(x, y - 130, 80, "#86a95c") + C(x - 45, y - 90, 55, "#97b866") + C(x + 48, y - 92, 58, "#769a52")
    body += E(760, 800, 420, 26, "#000000", 'opacity="0.18"')
    body += woman(750, 690, 1.3, "#e07a9a")
    body += E(750, 378, 56, 13, "#e88aa8") + PATH("M722,376 C726,344 776,344 780,376 Z", "#e88aa8") + PATH("M778,372 C815,350 832,372 846,362 C836,392 806,388 778,380 Z", "#f8f2ee")
    body += PATH("M716,424 C740,408 764,408 786,424 L800,500 C768,478 734,478 704,500 Z", "#fbf7f2")
    for dx, dy, c in ((0, 0, "#c8364a"), (22, -12, "#f4c34a"), (-20, -10, "#ffffff"), (8, -28, "#e85a7a"), (28, 10, "#ffffff"), (-6, -20, "#8a5ac0")):
        body += C(832 + dx, 500 + dy, 14, c)
    body += PATH("M820,510 L848,510 L836,548 Z", "#4f7a44") + line(778, 460, 830, 515, "#e07a9a", 15)
    # the other passengers and the coachman
    for x, y, coat in ((930, 560, "#2f3a58"), (590, 570, "#3d4a3a"), (1130, 470, "#2a2430")):
        body += PATH(f"M{x-40},{y+80} C{x-40},{y-10} {x+40},{y-10} {x+40},{y+80} Z", coat) + C(x, y - 26, 26, "#e8c3a4") + R(x - 22, y - 76, 44, 40, "#201a1e") + R(x - 34, y - 42, 68, 8, "#201a1e")
    body += PATH("M490,590 C500,680 540,720 620,722 L940,722 C1010,715 1040,670 1050,610 C990,640 930,630 900,605 C780,650 610,645 490,590 Z", "#35222a") + PATH("M520,640 C640,690 900,690 1020,640", "none", 'stroke="#c79a4a" stroke-width="7"')
    body += R(1085, 540, 110, 70, "#35222a") + line(1040, 660, 1140, 610, "#35222a", 14)
    for x, y, r in ((590, 735, 75), (980, 728, 85)):
        body += C(x, y, r, "none", 'stroke="#241619" stroke-width="14"') + "".join(line(x, y, x + r * math.cos(k * math.pi / 6), y + r * math.sin(k * math.pi / 6), "#8a5a36", 6) for k in range(12)) + C(x, y, 14, "#c79a4a")
    body += E(1340, 650, 95, 48, "#7a4a2e") + PATH("M1385,628 L1438,540 L1466,552 L1425,665 Z", "#7a4a2e") + PATH("M1434,536 C1462,530 1500,575 1502,592 C1490,606 1470,598 1440,570 Z", "#7a4a2e")
    body += "".join(PATH(d, "none", 'stroke="#7a4a2e" stroke-width="17" stroke-linecap="round" stroke-linejoin="round"') for d in ("M1280,668 L1262,735 L1268,795", "M1312,680 L1330,740 L1322,795", "M1376,678 L1372,740 L1380,795", "M1408,668 L1446,715 L1420,755"))
    body += PATH("M1252,628 C1210,640 1215,700 1195,725 C1235,715 1250,670 1268,655 Z", "#2a1a14") + line(1130, 610, 1420, 590, "#2a1a14", 4) + line(1045, 690, 1270, 660, "#35222a", 9)
    svg("7_carriage", grad("sky", [(0, "#8ec0e4"), (1, "#f8e8cc")]) + grad("road", [(0, "#c6ab8a"), (1, "#8f765f")]), body)


# ---------- covers ----------
def cover(name, author, lines, size):
    face = ("<style>"
            f"@font-face{{font-family:L;src:url(file://{FONTS}/lora-latin-700-normal.woff2)}}@font-face{{font-family:L;src:url(file://{FONTS}/lora-latin-400-normal.woff2)}}"
            f"@font-face{{font-family:C;src:url(file://{FONTS}/lora-cyrillic-wght-normal.woff2);font-weight:400 700}}</style>")
    fam = "C, L, Lora, Georgia, serif"
    body = R(0, 0, 3000, 3000, "url(#bg)") + dots(150, 0, 3000, 0, 1500, 1.5, 4, "#f4e8c8", 21) + C(1500, 1950, 1000, "url(#halo)")
    door = "M1080,2520 L1080,1600 C1080,1140 1920,1140 1920,1600 L1920,2520 Z"
    body += f'<clipPath id="d"><path d="{door}"/></clipPath><g clip-path="url(#d)">' + R(1080, 1200, 840, 1000, "url(#day)") + C(1500, 1720, 330, "url(#sun)")
    iron = "#f6fbfc"
    body += R(1230, 1900, 540, 150, "#a9d0dc", f'stroke="{iron}" stroke-width="8"') + PATH("M1350,1900 C1350,1690 1650,1690 1650,1900 Z", "#c4e2ea", f'stroke="{iron}" stroke-width="8"') + line(1500, 1742, 1500, 1675, iron, 8)
    body += "".join(line(x, 1900, x, 2050, iron, 6) for x in range(1284, 1770, 54)) + line(1230, 1975, 1770, 1975, iron, 6)
    body += PATH("M1080,2040 C1300,2000 1700,2080 1920,2030 L1920,2520 L1080,2520 Z", "#c7ad4a") + PATH("M1450,2050 L1550,2050 L1760,2520 L1240,2520 Z", "#efdca0")
    body += "</g>" + PATH(door, "none", 'stroke="#c79a4a" stroke-width="30"') + PATH("M1080,2520 L1920,2520 L2250,2760 L750,2760 Z", "#f2d488", 'opacity="0.28"')
    body += woman(1500, 2520, 2.7, "#14101f", skin="#14101f", hair="#14101f")
    body += f'<text x="1500" y="330" text-anchor="middle" font-family="{fam}" font-size="120" letter-spacing="34" fill="#e3c27a">{author}</text>'
    body += line(1270, 420, 1730, 420, "#c79a4a", 8)
    for i, t in enumerate(lines):
        body += f'<text x="1500" y="{740 + i * (size + 40)}" text-anchor="middle" font-family="{fam}" font-weight="700" font-size="{size}" fill="#f7ecd2">{t}</text>'
    svg(name, grad("bg", [(0, "#171c3a"), (.6, "#4a2f52"), (1, "#2a1c28")]) + glow("halo", "#f0b86a", .45) + grad("day", [(0, "#74a9d6"), (1, "#fbe2ae")]) + glow("sun", "#fff0b0", .95), body, 3000, 3000, face)


prologue(); family(); dream(); workshop(); palace(); sleigh(); carriage()
cover("cover", "NIKOLAI CHERNYSHEVSKY", ["What Is", "to Be Done?"], 270)
cover("cover_ru", "НИКОЛАЙ ЧЕРНЫШЕВСКИЙ", ["Что делать?"], 330)

for f in sorted(os.listdir(ART)):
    if not f.endswith(".svg"):
        continue
    n = f[:-4]
    w, h = (3000, 3000) if n.startswith("cover") else (1600, 900)
    page = os.path.join(PNG, "_tmp.html")
    open(page, "w", encoding="utf-8").write(f"<style>html,body{{margin:0}}svg{{display:block}}</style>" + open(os.path.join(ART, f), encoding="utf-8").read())
    subprocess.run([CHROME, "--headless=new", "--disable-gpu", "--hide-scrollbars", "--force-device-scale-factor=1", "--virtual-time-budget=8000",
                    f"--screenshot={PNG}/{n}.png", f"--window-size={w},{h}", f"file://{page}"], check=True, capture_output=True)
    os.remove(page)
print(sorted(os.listdir(PNG)))

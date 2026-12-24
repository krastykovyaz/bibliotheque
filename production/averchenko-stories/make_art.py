#!/usr/bin/env python3
"""Draws the pictures of the book: art/*.svg (one per story, 1600x900, and the covers, 3000x3000). Run from the book folder."""
import math, os, random

os.makedirs("art", exist_ok=True)
INK = "#2a211c"; SKIN = "#e9bd97"; CREAM = "#f4e8c8"; GOLD = "#e3c27a"; RED = "#9c4a2e"; NAVY = "#1d2340"


def r(x, y, w, h, f, rx=0, extra=""):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{f}" {extra}/>'


def c(x, y, rad, f, extra=""):
    return f'<circle cx="{x}" cy="{y}" r="{rad}" fill="{f}" {extra}/>'


def e(x, y, rx, ry, f, extra=""):
    return f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="{f}" {extra}/>'


def p(d, f="none", stroke=None, sw=0, extra=""):
    s = f' stroke="{stroke}" stroke-width="{sw}" stroke-linecap="round" stroke-linejoin="round"' if stroke else ""
    return f'<path d="{d}" fill="{f}"{s} {extra}/>'


def ln(pts, col, sw):
    return p("M" + " L".join(f"{x},{y}" for x, y in pts), "none", col, sw)


def g(body, x=0, y=0, rot=0, s=1, flip=False):
    return f'<g transform="translate({x},{y}) rotate({rot}) scale({-s if flip else s},{s})">{body}</g>'


def grad(i, top, bot):
    return f'<defs><linearGradient id="{i}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{top}"/><stop offset="1" stop-color="{bot}"/></linearGradient></defs>'


def glow(i, x, y, rad, col, op=0.8):
    return (f'<defs><radialGradient id="{i}"><stop offset="0" stop-color="{col}" stop-opacity="{op}"/><stop offset="1" stop-color="{col}" stop-opacity="0"/></radialGradient></defs>'
            + c(x, y, rad, f"url(#{i})"))


def head(x, y, rad, hair="#4a3020", style="short", mouth="smile", skin=SKIN, look=0, extra=""):
    """A round head; style: short, bald, long, bun, curls; mouth: smile, o, frown, flat."""
    o = []
    if style == "long":
        o.append(p(f"M{x-rad*1.2},{y+rad*1.5} C{x-rad*1.5},{y-rad*1.7} {x+rad*1.5},{y-rad*1.7} {x+rad*1.2},{y+rad*1.5} Z", hair))
    if style == "curls":
        for k in range(14):
            a = math.pi * (0.8 + k / 9.3)
            o.append(c(x + math.cos(a) * rad * 1.02, y + math.sin(a) * rad * 1.02, rad * 0.36, hair))
    o.append(c(x, y, rad, skin))
    if style in ("short", "bun", "long", "curls"):
        o.append(p(f"M{x-rad},{y-rad*0.05} C{x-rad*1.05},{y-rad*1.45} {x+rad*1.05},{y-rad*1.45} {x+rad},{y-rad*0.05} C{x+rad*0.45},{y-rad*0.75} {x-rad*0.3},{y-rad*0.35} {x-rad},{y-rad*0.05} Z", hair))
    if style == "bun":
        o.append(c(x, y - rad * 1.18, rad * 0.45, hair))
    if style == "bald":
        o.append(p(f"M{x-rad},{y} q{-rad*0.2},{rad*0.4} {rad*0.15},{rad*0.55} l{0},{-rad*0.7} Z", hair))
        o.append(p(f"M{x+rad},{y} q{rad*0.2},{rad*0.4} {-rad*0.15},{rad*0.55} l{0},{-rad*0.7} Z", hair))
    dx = look * rad * 0.18
    for s in (-1, 1):
        o.append(c(x + s * rad * 0.34 + dx, y + rad * 0.02, rad * 0.09, INK))
    my = y + rad * 0.48
    if mouth == "smile":
        o.append(p(f"M{x-rad*0.3+dx},{my-rad*0.04} q{rad*0.3},{rad*0.26} {rad*0.6},0", "none", "#8a3b2a", rad * 0.08))
    elif mouth == "frown":
        o.append(p(f"M{x-rad*0.26+dx},{my+rad*0.1} q{rad*0.26},{-rad*0.22} {rad*0.52},0", "none", "#8a3b2a", rad * 0.08))
    elif mouth == "o":
        o.append(e(x + dx, my, rad * 0.14, rad * 0.19, "#6d2f24"))
    else:
        o.append(ln([(x - rad * 0.22 + dx, my), (x + rad * 0.22 + dx, my)], "#8a3b2a", rad * 0.08))
    for s in (-1, 1):
        o.append(c(x + s * rad * 0.6 + dx, y + rad * 0.3, rad * 0.16, "#d9826a", 'opacity="0.45"'))
    return "".join(o) + extra


def body(x, y, w, h, col):
    """Torso: shoulders at y, down to y+h."""
    return p(f"M{x-w/2},{y+h} L{x-w*0.46},{y+w*0.22} Q{x-w*0.4},{y} {x},{y} Q{x+w*0.4},{y} {x+w*0.46},{y+w*0.22} L{x+w/2},{y+h} Z", col)


def arm(pts, col, sw=40, hand=True):
    return ln(pts, col, sw) + (c(pts[-1][0], pts[-1][1], sw * 0.52, SKIN) if hand else "")


def legs(x, y, l, col, spread=40, sw=48):
    return "".join(ln([(x + s * 24, y), (x + s * spread, y + l)], col, sw) + e(x + s * spread + s * 14, y + l + 14, 40, 18, INK) for s in (-1, 1))


def paper(x, y, w, h, rot, lines=4, col="#fbf4dd"):
    body_ = r(-w / 2, -h / 2, w, h, col, 4, 'stroke="#c9b58c" stroke-width="3"')
    for k in range(lines):
        yy = -h / 2 + h * (k + 1) / (lines + 1)
        body_ += ln([(-w * 0.34, yy), (w * (0.34 - 0.12 * (k % 2)), yy)], "#6b5a4a", 4)
    return g(body_, x, y, rot)


def window(x, y, w, h, sky="#8fb6c9"):
    return (r(x - 16, y - 16, w + 32, h + 32, "#6b4a34", 6) + r(x, y, w, h, sky) +
            ln([(x + w / 2, y), (x + w / 2, y + h)], "#6b4a34", 14) + ln([(x, y + h / 2), (x + w, y + h / 2)], "#6b4a34", 14))


def room(wall1, wall2, floor, fy=720):
    stripes = "".join(r(k, 0, 6, fy, "#ffffff", 0, 'opacity="0.06"') for k in range(40, 1600, 90))
    boards = "".join(ln([(800 + (k - 800) * 0.6, fy), (800 + (k - 800) * 1.3, 900)], "#000000", 3) for k in range(0, 1700, 170))
    return grad("w", wall1, wall2) + r(0, 0, 1600, fy, "url(#w)") + stripes + r(0, fy, 1600, 900 - fy, floor) + f'<g opacity="0.18">{boards}</g>'


def save(name, body_, w=1600, h=900):
    open(f"art/{name}.svg", "w", encoding="utf-8").write(
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}">{body_}</svg>\n')


# 1 Autobiography: the father, the midwife, the newborn and the gold piece
s = room("#3f5670", "#8a7a6a", "#6b4a34") + window(110, 120, 270, 330, "#1d2a4a")
for bx, by in ((190, 180), (320, 240), (170, 370)):
    s += c(bx, by, 5, CREAM)
s += p("M250,205 q42,6 46,70 l12,16 l-116,0 l12,-16 q4,-64 46,-70", GOLD) + c(250, 298, 10, GOLD)
s += glow("lamp", 1310, 250, 330, "#ffd98a") + r(1296, 280, 26, 320, "#4a3020") + p("M1220,290 L1260,180 L1360,180 L1400,290 Z", "#e0a552")
s += legs(620, 640, 150, "#3a2c2a", 50) + body(620, 390, 250, 280, "#4b3b52") + head(620, 300, 92, "#3a2418", "bald", "smile", look=1,
      extra=p("M575,335 q45,-20 90,0 q-45,22 -90,0", "#3a2418"))
s += body(1010, 390, 230, 420, "#e8e2d2") + p("M950,500 L1070,500 L1100,810 L920,810 Z", "#ffffff") + head(1010, 300, 80, "#8a8078", "bun", "smile", look=-1)
s += e(815, 520, 130, 72, "#fbf4dd", 'stroke="#c9b58c" stroke-width="5"') + p("M720,490 q100,70 220,20", "none", "#c9b58c", 6)
s += head(850, 480, 52, "#8a6a4a", "bald", "o")
s += arm([(540, 450), (640, 580), (760, 560)], "#4b3b52") + arm([(960, 440), (950, 560), (880, 565)], "#e8e2d2")
s += arm([(690, 430), (690, 330), (760, 260)], "#4b3b52", 34) + c(775, 228, 36, "#f2c14a", 'stroke="#a87818" stroke-width="6"') + ln([(775, 212), (775, 244)], "#a87818", 6)
save("01_autobiography", s)

# 2 A Knight of Industry: Tsatskin flies out of the upper window
s = grad("sky", "#8ec0d0", "#f3dcb0") + r(0, 0, 1600, 900, "url(#sky)") + r(120, 0, 760, 830, "#c9764a")
for yy in range(20, 830, 46):
    for xx in range(120 + (yy // 46 % 2) * 45, 850, 92):
        s += r(xx, yy, 82, 36, "#b96a42", 3)
s += window(250, 90, 250, 250, "#3a2a3a") + p("M500,90 q140,30 130,150 q-70,-60 -130,-20 Z", "#e8e2d2")
s += window(250, 500, 250, 250, "#f6d98a") + head(375, 650, 62, "#4a3020", "short", "o", look=1) + body(375, 712, 160, 38, "#43556b")
s += r(0, 830, 1600, 70, "#8a7a6a") + "".join(e(k, 865, 40, 16, "#75675a") for k in range(40, 1600, 100))
tz = (legs(0, 110, 150, "#3a3a4a", 90, 44) + body(0, -80, 190, 210, "#5a6b3a") + p("M-30,-78 L0,10 L30,-78 Z", "#fbf4dd") + ln([(0, -60), (6, 20)], RED, 18)
      + arm([(-70, -30), (-190, -80), (-230, -170)], "#5a6b3a", 36) + arm([(70, -30), (190, -10), (260, -80)], "#5a6b3a", 36)
      + head(0, -160, 76, "#20140c", "short", "smile", extra=p("M-38,-128 q38,-22 76,0 q-38,12 -76,0", "#20140c")))
s += g(tz, 1080, 440, 38)
s += paper(930, 190, 90, 120, -30) + paper(1330, 250, 110, 140, 25) + paper(1450, 560, 90, 120, -15) + paper(1180, 120, 80, 110, 60)
s += g(r(-90, -60, 180, 120, "#6b3f2a", 14) + r(-30, -84, 60, 30, "none", 8, 'stroke="#6b3f2a" stroke-width="12"') + r(-90, -12, 180, 16, GOLD), 1390, 720, -22)
s += g(r(-22, -50, 44, 100, "#6fae8a", 12) + r(-12, -76, 24, 30, "#4a3020"), 940, 640, 40)
for k in range(5):
    s += ln([(860 + k * 30, 250 + k * 40), (930 + k * 40, 300 + k * 40)], "#ffffff", 9)
save("02_knight", s)

# 3 The Poet: the editor drowning in slips of the same verses
random.seed(3)
s = room("#7a5a48", "#b08a68", "#5a3c2a") + r(110, 90, 330, 630, "#4a2e20", 8) + r(135, 115, 280, 605, "#2a1c16")
s += body(280, 330, 170, 390, "#2f2a44") + head(280, 250, 66, "#2a1c10", "long", "smile", look=1) + arm([(330, 380), (420, 430), (500, 390)], "#2f2a44", 32)
s += paper(525, 372, 90, 112, 14)
s += r(1190, 120, 260, 340, "#5c3c28", 6) + "".join(r(1205 + k * 34, 140 + j * 110, 26, 90, col) for j in range(3) for k, col in enumerate(["#9c4a2e", "#43556b", "#c79a4a", "#5a6b3a", "#6b3f52", "#43556b", "#9c4a2e"]))
s += r(820, 420, 200, 320, "#4a2e20", 30) + body(920, 420, 260, 250, "#43506b") + head(920, 325, 90, "#5a3a22", "short", "o",
      extra=c(889, 325, 28, "none", 'stroke="#20140c" stroke-width="6"') + c(951, 325, 28, "none", 'stroke="#20140c" stroke-width="6"') + ln([(917, 322), (923, 322)], INK, 6))
s += arm([(815, 470), (750, 390), (850, 250)], "#43506b") + arm([(1025, 470), (1100, 390), (995, 250)], "#43506b")
s += r(600, 620, 720, 46, "#8a5a38", 8) + r(640, 666, 40, 190, "#6b4028") + r(1240, 666, 40, 190, "#6b4028") + r(800, 666, 320, 150, "#7a4c30", 6)
for _ in range(34):
    s += paper(random.randint(150, 1500), random.randint(60, 860), 74, 92, random.randint(-60, 60), 3) if _ % 3 else paper(random.randint(640, 1280), random.randint(575, 615), 110, 76, random.randint(-20, 20), 3)
s += p("M1360,640 c-60,-40 -40,-120 20,-100 c70,25 20,130 -40,90 c-50,-35 0,-90 30,-55", "none", "#20140c", 16)
save("03_poet", s)

# 4 The Specialist: Usatov tunes the piano with the sugar tongs
s = room("#5b7a70", "#c9b890", "#7a4c30")
s += r(720, 260, 640, 500, "#2a1a14", 14) + r(700, 240, 680, 44, "#3a241a", 8) + r(690, 560, 700, 70, "#3a241a", 6) + r(720, 570, 640, 46, "#fbf4dd")
s += "".join(ln([(720 + k * 32, 570), (720 + k * 32, 616)], "#2a1a14", 4) for k in range(1, 20))
s += "".join(r(742 + k * 32, 570, 18, 28, "#14100c") for k in range(19) if k % 7 not in (2, 6))
s += r(760, 320, 250, 170, "#4a2e1e", 8) + r(1070, 320, 250, 170, "#4a2e1e", 8)
s += legs(480, 630, 170, "#3a3a4a", 60) + body(480, 380, 240, 270, "#e8e2d2") + p("M420,400 L480,400 L450,640 L380,650 Z", "#6b3f52") + p("M540,400 L480,400 L515,640 L585,650 Z", "#6b3f52")
s += head(490, 290, 86, "#9a5a24", "short", "smile", look=1, extra=p("M450,325 q40,-18 85,2 q-40,16 -85,-2", "#9a5a24"))
s += arm([(570, 440), (690, 470), (790, 580)], "#e8e2d2", 44) + arm([(550, 420), (640, 330), (720, 250)], "#e8e2d2", 40)
s += ln([(720, 250), (800, 180), (850, 190)], "#c9ced6", 16) + ln([(720, 250), (815, 225), (850, 240)], "#c9ced6", 16)
for nx, ny in ((880, 130), (1050, 170), (1230, 110), (1420, 320), (1130, 70)):
    s += e(nx, ny, 24, 17, NAVY) + ln([(nx + 22, ny), (nx + 22, ny - 72), (nx + 52, ny - 52)], NAVY, 8)
s += ln([(1470, 0), (1470, 210)], "#4a3020", 7) + p("M1400,280 q70,-110 140,0 Z", "#c79a4a") + p("M1430,300 q40,40 80,0 q-10,-20 -40,-20 q-30,0 -40,20", "#c9ced6")
s += ln([(1350, 780), (1420, 720), (1390, 690), (1500, 660), (1470, 760), (1560, 720)], "#b5522e", 8)
save("04_specialist", s)

# 5 The Robinsons: the island, the house of wreckage, the police spy demanding papers
s = grad("sk", "#f6b36a", "#fbe3b0") + r(0, 0, 1600, 900, "url(#sk)") + glow("sun", 800, 330, 300, "#fff0b8", 0.95) + c(800, 420, 90, "#ffe6a0")
s += r(0, 480, 1600, 420, "#3f8a96") + "".join(p(f"M{(k*233)%1550},{505+(k*47)%130} q30,-16 60,0", "none", "#bfe0dc", 5) for k in range(26))
s += p("M0,900 L0,690 C300,600 620,640 820,660 C1100,610 1400,640 1600,600 L1600,900 Z", "#e8c57e")
s += p("M1400,660 C1380,460 1430,330 1490,240", "none", "#7a5030", 42)
for a, b in ((-190, 60), (-130, -90), (20, -130), (130, -60), (150, 80)):
    s += p(f"M1490,240 q{a*0.5},{b-70} {a},{b+20} q{-a*0.55},{-50} {-a},{-b-20}", "#3f6b3a")
s += g(r(0, 0, 300, 210, "#9a6a40") + "".join(ln([(0, k), (300, k + 6)], "#6b4628", 7) for k in range(34, 210, 40)) + p("M-30,10 L150,-110 L330,10 Z", "#b9874e")
       + r(110, 80, 90, 130, "#3a241a"), 1060, 520, 0)
s += g(e(0, 0, 70, 80, "#8a5a38") + ln([(-64, -34), (64, -34)], "#4a3020", 10) + ln([(-64, 34), (64, 34)], "#4a3020", 10), 960, 710)
for lx in (420, 800):
    s += legs(lx, 640, 160, SKIN, 45, 40)
s += body(420, 440, 200, 200, SKIN) + p("M330,610 L510,610 L540,700 L500,670 L470,710 L430,672 L390,712 L360,672 L310,700 Z", "#4f7a3a")
s += head(420, 355, 76, "#2a1c10", "bald", "frown", look=1) + p("M350,310 q70,-90 140,0 Z", "#2f3a52") + r(335, 302, 170, 20, "#20263a", 8) + c(420, 270, 13, GOLD)
s += arm([(500, 500), (590, 470), (660, 500)], SKIN, 36) + arm([(340, 500), (290, 420), (300, 320)], SKIN, 36) + ln([(300, 305), (300, 265)], SKIN, 18)
s += body(800, 440, 190, 200, SKIN) + p("M712,610 L888,610 L918,696 L880,668 L848,708 L808,670 L768,706 L740,668 L690,694 Z", "#5a8a3a")
s += head(800, 355, 74, "#6b4020", "short", "smile", look=-1, extra=c(773, 355, 24, "none", 'stroke="#20140c" stroke-width="5"') + c(827, 355, 24, "none", 'stroke="#20140c" stroke-width="5"'))
s += arm([(875, 490), (940, 560), (920, 620)], SKIN, 34) + arm([(725, 490), (690, 560), (720, 590)], SKIN, 34)
save("05_robinsons", s)

# 6 Ivanov's case history: the patient leans left with his newspaper
s = room("#6b5a70", "#c0a58a", "#5a3c2a") + window(1220, 100, 250, 300, "#b9cbd4")
s += "".join(paper(1282 + (k % 2) * 125, 175 + (k // 2) * 150, 100, 130, (k % 3) - 1, 5, "#e5dcc0") for k in range(4))
chair = r(-190, -210, 380, 430, "#7a3f34", 90) + r(-250, -30, 90, 240, "#8c4a3c", 40) + r(160, -30, 90, 240, "#8c4a3c", 40) + r(-190, 90, 380, 130, "#8c4a3c", 30) + ln([(-160, 220), (-180, 290)], "#3a241a", 26) + ln([(160, 220), (180, 290)], "#3a241a", 26)
s += g(chair, 700, 500, -14)
man = (body(0, -40, 250, 290, "#43556b") + head(0, -130, 90, "#4a3020", "short", "o", look=-1, skin="#dcc0a0")
       + paper(0, 110, 340, 230, 3, 7, "#e5dcc0") + r(-150, 14, 300, 30, "#2a211c") + arm([(-105, 30), (-190, 130), (-150, 160)], "#43556b") + arm([(105, 30), (190, 130), (150, 160)], "#43556b"))
s += g(man, 660, 470, -24)
s += "".join(p(f"M{330-k*40},{170+k*90} l-120,0 l34,-30 m-34,30 l34,30", "none", "#f4e8c8", 16) for k in range(3))
s += legs(1090, 640, 160, "#26304a", 45) + body(1090, 390, 230, 270, "#2f3f66") + "".join(c(1090, 450 + k * 46, 10, GOLD) for k in range(4))
s += head(1090, 305, 78, "#2a1c10", "short", "flat", look=-1, extra=p("M1052,338 q38,-18 76,0 q-38,10 -76,0", "#2a1c10")) + r(1012, 195, 156, 56, "#26304a", 14) + r(1006, 244, 168, 16, "#14182a", 6) + c(1090, 222, 12, GOLD)
s += arm([(1000, 450), (900, 540), (820, 560)], "#2f3f66", 36)
s += body(1390, 500, 190, 320, "#9a5a6a") + head(1390, 430, 68, "#5a3020", "bun", "frown", look=-1) + arm([(1330, 560), (1300, 480), (1350, 470)], "#9a5a6a", 28) + e(1340, 476, 30, 22, "#fbf4dd")
save("06_ivanov", s)

# 7 The Lie: the ivory ship, a skate and a theatre programme under a lamp
s = room("#2a2440", "#5a3a52", "#3a241a", 640) + glow("l", 800, 200, 520, "#ffd98a", 0.7)
s += r(100, 640, 1400, 60, "#6b3f2a", 10) + r(100, 700, 1400, 200, "#4a2a1c")
ivory, edge = "#fbf1d6", "#b9a27a"
s += p("M500,500 C560,610 960,620 1100,480 L1000,500 L620,505 Z", ivory, edge, 7) + ln([(470, 470), (560, 505)], edge, 10)
for mx, h in ((660, 330), (800, 390), (940, 320)):
    s += ln([(mx, 500), (mx, 500 - h)], edge, 10)
    for k, w in enumerate((130, 105, 75)):
        yy = 500 - h + 30 + (2 - k) * h * 0.24
        s += p(f"M{mx-w/2},{yy} q{w/2},20 {w},0 q-18,35 0,{h*0.19} q{-w/2},22 {-w},0 q18,-35 0,{-h*0.19} Z", ivory, edge, 4)
    s += p(f"M{mx},{500-h} l46,14 l-46,16 Z", RED)
s += ln([(470, 470), (800, 110), (1110, 470)], edge, 3) + ln([(560, 500), (660, 170), (940, 180), (1060, 490)], edge, 3)
s += r(700, 560, 200, 30, "#4a2a1c", 8) + r(640, 590, 320, 50, "#8a5a38", 10)
skate = p("M0,0 L150,0 L156,70 C220,76 280,100 280,140 L0,140 Z", "#7a2f2a") + "".join(ln([(95, 20 + k * 22), (150, 30 + k * 22)], CREAM, 7) for k in range(3)) + ln([(30, 140), (30, 172)], "#c9ced6", 12) + ln([(230, 140), (230, 172)], "#c9ced6", 12) + p("M-30,172 L280,172 q40,0 30,-30", "none", "#c9ced6", 14)
s += g(skate, 170, 450)
s += g(r(0, 0, 200, 250, "#fbf4dd", 6) + r(16, 16, 168, 218, "none", 0, f'stroke="{RED}" stroke-width="5"') + e(75, 90, 40, 48, GOLD) + e(128, 120, 38, 46, "#43556b") + p("M58,104 q18,18 36,0", "none", INK, 6) + p("M112,142 q16,-18 34,0", "none", INK, 6) + ln([(45, 185), (155, 185)], INK, 6) + ln([(60, 208), (140, 208)], INK, 5), 1230, 370, 8)
save("07_lie", s)

# 8 The Incurables: manuscript into the basket, a fly on the dusty window
s = room("#8a7a52", "#c9b48a", "#5a3c2a") + window(900, 80, 560, 520, "#cfd8c8")
random.seed(8)
s += "".join(c(random.randint(910, 1450), random.randint(90, 590), random.randint(2, 6), "#8a8a70", 'opacity="0.5"') for _ in range(130))


def fly(x, y, k, rot):
    return g(e(-34, -40, 26, 56, "#eaf2f4", 'opacity="0.85" stroke="#7a8a90" stroke-width="3" transform="rotate(-38 -34 -40)"') + e(34, -40, 26, 56, "#eaf2f4", 'opacity="0.85" stroke="#7a8a90" stroke-width="3" transform="rotate(38 34 -40)"')
             + "".join(ln([(sx * 24, yy), (sx * 68, yy - 14), (sx * 82, yy + 12)], INK, 6) for sx in (-1, 1) for yy in (-6, 20, 46))
             + e(0, 34, 34, 52, "#2a2a30") + c(0, -20, 28, "#2a2a30") + c(-17, -38, 15, "#9c3a2e") + c(17, -38, 15, "#9c3a2e"), x, y, rot, k)


s += fly(1070, 420, 1.0, 35) + fly(1300, 200, 1.35, -140)
s += p("M1090,380 q20,-60 100,-90 t40,-80", "none", "#6b5a4a", 5, 'stroke-dasharray="14 18"')
s += legs(380, 650, 150, "#3a2c2a", 55) + body(380, 390, 280, 290, "#5a3f2e") + p("M340,395 L380,470 L420,395 Z", "#fbf4dd") + head(380, 295, 90, "#3a2a20", "bald", "frown", look=1, extra=ln([(325, 265), (368, 285)], INK, 10) + ln([(435, 265), (392, 285)], INK, 10))
s += arm([(490, 460), (600, 480), (650, 560)], "#5a3f2e", 46) + ln([(650, 565), (650, 610)], SKIN, 20) + arm([(270, 460), (230, 560), (300, 600)], "#5a3f2e", 46)
s += p("M590,640 L820,640 L790,840 L620,840 Z", "#b9874e") + "".join(ln([(600 + k * 30, 645), (625 + k * 25, 838)], "#7a5030", 7) for k in range(8)) + "".join(ln([(595, 690 + k * 50), (812, 690 + k * 50)], "#7a5030", 7) for k in range(3))
s += paper(680, 600, 130, 160, -20) + paper(750, 620, 120, 150, 24) + paper(880, 800, 100, 130, 55) + paper(520, 830, 90, 120, -70)
save("08_incurables", s)

# 9 Viktor Polikarpovich: the inspector rubs his hands, the angel weeps
s = room("#3f5a52", "#9aa888", "#6b4a34") + r(200, 90, 200, 260, GOLD, 4) + r(216, 106, 168, 228, "#43556b") + head(300, 210, 52, "#8a8078", "bald", "flat") + body(300, 262, 130, 70, "#20263a")
s += body(700, 370, 300, 300, "#26304a") + "".join(c(700, 440 + k * 48, 11, GOLD) for k in range(3)) + head(700, 270, 100, "#9a9088", "bald", "smile",
      extra=ln([(640, 235), (680, 250)], INK, 9) + ln([(760, 235), (720, 250)], INK, 9) + p("M650,310 q50,-20 100,0 q-10,30 -30,5 q-20,-10 -40,0 q-20,25 -30,-5", "#9a9088"))
s += arm([(575, 440), (570, 560), (680, 530)], "#26304a", 50) + arm([(825, 440), (830, 560), (722, 540)], "#26304a", 50) + e(700, 528, 34, 46, SKIN) + ln([(636, 470), (652, 492)], CREAM, 7) + ln([(764, 470), (748, 492)], CREAM, 7)
s += r(330, 610, 760, 50, "#8a5a38", 8) + r(370, 660, 680, 190, "#7a4c30", 6)
for k, (x, y, a) in enumerate(((420, 585, -8), (480, 570, 6), (900, 590, 10), (960, 570, -5), (1010, 595, 3))):
    s += paper(x, y, 150, 80, a, 3)
s += legs(1270, 640, 160, "#26304a", 40) + body(1270, 400, 220, 270, "#2f3f66") + head(1270, 320, 80, "#6b3a1a", "short", "frown", look=-1, extra=p("M1225,350 q45,-25 90,0 q-45,14 -90,0", "#6b3a1a")) + r(1195, 215, 150, 50, "#26304a", 14) + r(1190, 258, 160, 16, "#14182a", 6)
s += r(1330, 640, 110, 14, "#fbf4dd", 6) + r(1425, 640, 16, 14, "#d9642a")
ang = (glow("an", 0, 0, 170, "#fff4c8", 0.9) + e(-85, 0, 75, 36, "#ffffff", 'transform="rotate(-30 -85 0)"') + e(85, 0, 75, 36, "#ffffff", 'transform="rotate(30 85 0)"')
       + p("M-50,110 L-22,10 L22,10 L50,110 Z", "#f4f0e4") + head(0, -20, 40, "#d9a53a", "curls", "frown") + e(0, -82, 40, 12, "none", f'stroke="{GOLD}" stroke-width="9"')
       + p("M-20,-8 q-14,24 0,28 q14,-4 0,-28", "#6fc0e8") + p("M20,-8 q-14,24 0,28 q14,-4 0,-28", "#6fc0e8"))
s += g(ang, 1330, 130, 0, 0.95)
save("09_inspector", s)

# 10 The Rat on a Tray: the exhibition of the new art
s = room("#d8c9a8", "#eadfc4", "#7a5a40")
s += r(170, 100, 500, 390, "#b9955e") + r(170, 100, 500, 390, "none", 0, 'stroke="#6b4a34" stroke-width="18"') + "".join(ln([(190, 130 + k * 36), (650, 122 + k * 36)], "#a5834e", 4) for k in range(10))
s += e(400, 290, 150, 95, "#3f6ec0") + c(550, 250, 66, "#3f6ec0") + e(600, 265, 32, 24, "#6f96d8") + c(592, 265, 6, NAVY) + c(610, 265, 6, NAVY) + p("M515,195 l12,-55 l40,45 Z", "#3f6ec0")
s += "".join(r(x, 350, 34, 100, "#3f6ec0", 10, f'transform="rotate({a} {x+17} 350)"') for x, a in ((270, 12), (325, -6), (385, 8), (445, -10), (505, -22))) + p("M255,270 q-60,-20 -40,-60 q22,-20 26,14", "none", "#3f6ec0", 14)
s += r(890, 90, 560, 430, "#1a1a1e", 40) + r(912, 112, 516, 386, "none", 30, 'stroke="#55555e" stroke-width="10"')
rat = p("M95,20 C190,10 180,90 260,60", "none", "#c98a7a", 12) + e(0, 20, 120, 60, "#8a8288") + p("M-80,0 C-150,-20 -200,30 -190,40 C-150,60 -100,60 -70,50 Z", "#8a8288") + c(-95, -20, 30, "#8a8288") + c(-95, -20, 16, "#d9a09a") + c(-190, 38, 9, "#d9a09a") + ln([(-145, 8), (-125, 28)], INK, 7) + ln([(-125, 8), (-145, 28)], INK, 7) + "".join(ln([(x, 72), (x - 8, 104)], "#c98a7a", 10) for x in (-60, -10, 50, 80)) + "".join(ln([(-178, 36), (-228, 30 + k * 16)], CREAM, 3) for k in range(3))
s += g(rat, 1180, 270)
s += g(p("M-50,0 L-90,-30 L-90,30 Z", RED) + r(-52, -34, 104, 68, "#e05a5a", 20) + p("M50,0 L90,-30 L90,30 Z", RED), 990, 180, 20) + g(p("M-50,0 L-90,-30 L-90,30 Z", "#3f8a5a") + r(-52, -34, 104, 68, "#6fbf7a", 20) + p("M50,0 L90,-30 L90,30 Z", "#3f8a5a"), 1340, 170, -15)
for k in range(4):
    a = (1055 + k * 68, 440) if k % 2 == 0 else (1075 + k * 68, 385)
    b = (1055 + (k + 1) * 68, 440) if k % 2 else (1075 + (k + 1) * 68, 385)
    s += ln([a, b], "#e8c98a", 14) + c(a[0], a[1], 13, "#14100c")
s += r(330, 510, 180, 46, "#fbf4dd", 4) + r(1080, 540, 180, 46, "#fbf4dd", 4) + ln([(350, 533), (490, 533)], "#6b5a4a", 6) + ln([(1100, 563), (1240, 563)], "#6b5a4a", 6)


def aesthete(x, look, col):
    spoon = ln([(34, 505), (58, 430)], "#c79a4a", 14) + e(62, 415, 20, 28, "#c79a4a")
    spots = "".join(c(x + dx, y, 6, "#e06a7a") for dx, y in ((-40, 615), (38, 608), (-22, 640), (26, 645), (0, 570)))
    return (body(x, 660, 220, 240, col) + head(x, 605, 72, "#d9b25a", "long", "smile", look=look) + spots + g(spoon, x, 290))


s += aesthete(730, -1, "#6b3f72") + aesthete(880, 1, "#2f6a66") + body(230, 650, 260, 250, "#43556b") + head(230, 590, 80, "#4a3020", "short", "o", look=1)
save("10_rat", s)

# 11 The Man Behind the Screen
s = room("#8a4a4a", "#c98a6a", "#5a3c2a", 660) + window(1210, 90, 260, 320, "#3a4a70") + c(1280, 170, 34, CREAM)
s += r(640, 470, 620, 190, "#43566b", 60) + r(610, 590, 680, 130, "#4f6680", 30) + ln([(660, 720), (650, 780)], "#3a241a", 26) + ln([(1240, 720), (1250, 780)], "#3a241a", 26)
s += body(860, 390, 200, 240, "#c9587a") + p("M760,600 L960,600 L1010,800 L750,800 Z", "#c9587a") + head(860, 310, 72, "#7a3a1a", "bun", "smile", look=1)
s += body(1090, 370, 240, 270, "#3f6a4a") + "".join(c(1090, 430 + k * 44, 10, GOLD) for k in range(4)) + e(1000, 395, 40, 16, GOLD) + e(1180, 395, 40, 16, GOLD) + legs(1090, 640, 150, "#2a3a30", 60)
s += head(1090, 290, 78, "#2a1c10", "short", "o", look=-1, extra=p("M1048,322 q40,-18 82,0 l14,-14 q-10,34 -55,24 q-42,8 -55,-24 Z", "#2a1c10")) + arm([(1000, 450), (940, 500), (900, 480)], "#3f6a4a", 36) + arm([(1010, 480), (960, 540), (930, 500)], "#3f6a4a", 32)
screen = ""
for k in range(3):
    y0 = 140 if k % 2 == 0 else 165
    screen += r(k * 150, y0, 146, 690 - y0, "#2f5a52", 8, f'stroke="{GOLD}" stroke-width="10"') + p(f"M{k*150+73},{y0+80} c-60,60 60,100 0,170 c-50,60 30,120 0,170", "none", "#c79a4a", 8)
    screen += "".join(c(k * 150 + 73 + dx, y0 + dy, 17, "#e08a72") for dx, dy in ((-32, 130), (30, 260), (-26, 370)))
s += g(screen, 100, 0)
boy = (legs(190, 0, 0, "#43556b", 0, 0) if False else "") + ln([(150, 0), (300, -45)], "#43556b", 40) + ln([(150, 20), (300, 55)], "#43556b", 40) + e(318, -48, 26, 18, INK) + e(318, 58, 26, 18, INK) + r(0, -45, 170, 110, "#e8e2d2", 40) + arm([(40, -30), (80, -120)], "#e8e2d2", 30) + arm([(40, 50), (90, 130)], "#e8e2d2", 30) + g(head(0, 0, 62, "#c98a2a", "short", "o"), -55, 10, -80)
s += g(boy, 270, 760)
save("11_screen", s)

# 12 Grymzin: the supper of ten years ago and the supper of 1920
s = r(0, 0, 800, 900, "#c98a4a") + r(800, 0, 800, 900, "#5a6470") + glow("warm", 400, 260, 430, "#ffe0a0", 0.9)
for x0, mouth, col in ((0, "frown", "#6b3f2a"), (800, "o", "#3f4450")):
    s += body(x0 + 400, 300, 300, 330, col) + head(x0 + 400, 200, 100, "#5a3a20", "short", mouth, extra=p(f"M{x0+345},245 q55,-25 110,0 q-55,18 -110,0", "#5a3a20") + p(f"M{x0+295},155 q105,-110 210,0 l0,12 l-210,0 Z", "#2f3440"))
    s += r(x0 + 40, 600, 720, 50, "#8a5a38" if x0 == 0 else "#5a4a40", 8) + r(x0 + 80, 650, 640, 250, "#6b4028" if x0 == 0 else "#453a34")


def bottle(x, col, h=190):
    return r(x, 600 - h, 62, h, col, 16) + r(x + 17, 600 - h - 64, 28, 70, col, 8) + r(x + 8, 600 - h * 0.6, 46, 60, CREAM, 4)


s += bottle(70, "#c9dde0", 180) + bottle(150, "#7a4a20", 160) + e(330, 585, 100, 28, "#f4f0e4") + e(305, 572, 55, 24, "#e88a8a") + e(360, 570, 48, 22, "#d96a6a")
s += r(470, 545, 120, 55, "#c9ced6", 10) + "".join(e(500 + k * 30, 545, 12, 30, "#8a9aa8") for k in range(3)) + e(660, 575, 80, 34, "#d99a4a") + "".join(ln([(625 + k * 30, 560), (645 + k * 30, 585)], "#8a5a20", 8) for k in range(3))
s += bottle(900, "#a8c870", 150) + p("M1080,600 q0,-80 70,-80 q70,0 70,80 Z", "#9a7a50") + e(1300, 590, 90, 18, "#c9c4b8")
for x, y, a in ((1420, 590, -10), (1470, 570, 14), (1500, 594, -4), (1450, 600, 30)):
    s += g(r(-45, -18, 90, 36, "#b0b890", 3) + c(0, 0, 10, "#6b7050"), x, y, a)
s += r(792, 0, 16, 900, CREAM)
s += f'<g font-family="Georgia, serif" font-weight="bold" font-size="74" text-anchor="middle" fill="{CREAM}"><text x="160" y="110">1910</text><text x="1440" y="110">1920</text></g>'
save("12_grymzin", s)

# 13 The cinema trick: a film run backwards in a dark study
s = r(0, 0, 1600, 900, "#1a1420") + glow("fire", 190, 720, 420, "#ff9a3a", 0.8)
s += r(60, 560, 290, 340, "#5a3a30") + r(100, 620, 210, 280, "#14080a") + p("M140,880 q-20,-110 60,-190 q0,80 50,80 q10,-30 20,-40 q60,100 -10,150 Z", "#f0802a") + p("M175,880 q0,-60 35,-100 q40,50 25,100 Z", "#ffd25a")
s += p("M1480,200 L520,120 L520,640 Z", "#fff0c8", extra='opacity="0.16"')
s += r(500, 110, 700, 540, CREAM, 10) + r(530, 140, 640, 480, "#8a8478")
s += r(530, 440, 640, 180, "#55524c") + p("M850,620 L900,230 L1170,230 L1170,620 Z", "#35322e") + "".join(p(f"M{550+k*70},{480+(k%3)*40} q22,-14 44,0", "none", "#d8d2c4", 6) for k in range(5))
diver = head(0, -92, 34, "#20140c", "short", "o", skin="#e8e0d0") + ln([(0, -60), (0, 40)], "#e8e0d0", 40) + ln([(0, -40), (-70, -100)], "#e8e0d0", 20) + ln([(0, -40), (70, -90)], "#e8e0d0", 20) + ln([(0, 40), (-30, 130)], "#e8e0d0", 24) + ln([(0, 40), (36, 126)], "#e8e0d0", 24)
s += g(diver, 750, 330, -8) + p("M690,560 q-40,-90 20,-120 M820,560 q50,-90 -10,-130 M755,540 l0,-50", "none", "#f4f0e4", 9)
s += p("M640,520 C600,400 610,280 690,210 m-52,6 l52,-6 l-8,52", "none", GOLD, 14)


def reel(x, y, rad):
    return c(x, y, rad, "#6b6a72") + c(x, y, rad * 0.86, "#2a2830") + "".join(c(x + math.cos(k * 1.2566) * rad * 0.5, y + math.sin(k * 1.2566) * rad * 0.5, rad * 0.22, "#9a98a2") for k in range(5)) + c(x, y, rad * 0.12, "#c9c6d0")


s += r(1330, 260, 200, 150, "#3a3844", 16) + r(1290, 300, 60, 66, "#9a98a2", 8) + reel(1390, 180, 100) + reel(1520, 270, 70) + ln([(1400, 410), (1370, 660)], "#3a3844", 26) + ln([(1470, 410), (1530, 660)], "#3a3844", 26)
film = p("M-20,760 C300,680 520,860 850,780 S1350,700 1620,800", "none", "#0c0a10", 110) + p("M-20,760 C300,680 520,860 850,780 S1350,700 1620,800", "none", "#c9b48a", 62) + p("M-20,716 C300,636 520,816 850,736 S1350,656 1620,756", "none", CREAM, 12, 'stroke-dasharray="14 30"') + p("M-20,804 C300,724 520,904 850,824 S1350,744 1620,844", "none", CREAM, 12, 'stroke-dasharray="14 30"') + p("M-20,760 C300,680 520,860 850,780 S1350,700 1620,800", "none", "#2a2420", 62, 'stroke-dasharray="6 130"')
s += film
s += p("M1010,900 q-10,-240 90,-250 l130,0 q90,10 80,250 Z", "#4a2a24") + c(1150, 640, 70, "#2a1a14") + ln([(1215, 700), (1290, 690)], "#8a5a30", 18) + c(1298, 689, 11, "#ff8a2a") + p("M1300,670 q-20,-40 10,-70 t0,-70", "none", "#c9c6d0", 6, 'opacity="0.6"')
s += p("M380,620 l90,0 q0,75 -45,75 q-45,0 -45,-75", "#b9701a", CREAM, 5) + ln([(425, 695), (425, 750)], CREAM, 8) + ln([(395, 752), (455, 752)], CREAM, 8)
save("13_cinema", s)

# 14 Grass trampled by boots: the girl and the narrator on the river stone, boots behind
s = grad("sk2", "#a8c8d8", "#f2e2bc") + r(0, 0, 1600, 900, "url(#sk2)") + p("M0,430 Q300,360 650,420 T1600,400 L1600,520 L0,520 Z", "#7a9a6a")
s += r(0, 470, 1600, 180, "#5a96a8") + "".join(p(f"M{(k*191)%1540},{490+(k*37)%130} q30,-12 60,0", "none", "#dceef0", 5) for k in range(20))
for x, y in ((250, 400), (330, 380), (1180, 390)):
    s += c(x, y, 46, "#b9b4ac", 'opacity="0.85"') + c(x + 40, y - 30, 34, "#cfcac2", 'opacity="0.8"')
s += p("M0,900 L0,640 C400,590 900,660 1600,610 L1600,900 Z", "#8ab05a")
random.seed(14)
s += "".join(ln([(x, y), (x + random.randint(-12, 12), y - random.randint(18, 46))], "#5f8a3a", 5) for x, y in ((random.randint(0, 1600), random.randint(690, 900)) for _ in range(420)))
s += p("M430,700 C420,520 440,360 400,250", "none", "#6b4a30", 46) + "".join(c(x, y, rr, col) for x, y, rr, col in ((340, 210, 110, "#4f7a3a"), (460, 150, 130, "#5f8a44"), (580, 230, 100, "#4f7a3a"), (440, 260, 100, "#6a9a4a")))
s += e(770, 730, 250, 80, "#9a948a") + e(740, 710, 200, 45, "#b0aaa0")
s += ln([(690, 670), (580, 730), (590, 830)], "#4a4038", 58) + e(605, 838, 48, 22, INK) + body(700, 440, 230, 250, "#6b5a46") + head(710, 355, 82, "#3a2a1a", "short", "flat", look=1)
s += p("M840,540 L950,540 L990,700 L810,700 Z", "#d95a5a") + ln([(880, 700), (880, 790)], SKIN, 24) + ln([(930, 700), (945, 785)], SKIN, 24) + e(888, 802, 30, 14, INK) + e(955, 796, 30, 14, INK)
s += body(895, 505, 110, 70, "#d95a5a") + head(895, 440, 68, "#2a160c", "curls", "smile", look=-1) + c(940, 385, 18, "#f2c14a") + arm([(790, 510), (900, 580), (960, 590)], "#6b5a46", 34)


def boot(x, y, k, rot):
    return g(p("M0,-330 L130,-330 L140,-90 C230,-80 290,-40 290,0 L-6,0 Z", "#2a2420") + r(-12, -2, 310, 30, "#14100c", 8) + "".join(c(10 + i * 45, 34, 9, "#8a8880") for i in range(7)) + ln([(8, -300), (126, -300)], "#55483c", 14), x, y, rot, k)


s += boot(1180, 760, 1.0, 6) + boot(1370, 640, 0.85, -10)
for bx, h in ((1090, 70), (1120, 55)):
    s += p(f"M{bx},{830} q10,{-h*0.7} {-h*0.8},{-h*0.55}", "none", "#4f8a2a", 9)
save("14_grass", s)


# covers: the pince-nez, the straw hat and the flying manuscripts of a humorist
def cover(name, author, t1, t2):
    random.seed(42)
    s = grad("bg", "#1d2340", "#7a3a3a") + r(0, 0, 3000, 3000, "url(#bg)") + glow("cl", 1500, 1900, 1300, "#ffcf7a", 0.75)
    for k in range(13):
        a = math.pi * (1.02 + k * 0.08)
        s += paper(int(1500 + math.cos(a) * (1050 + 90 * (k % 2))), int(2130 + math.sin(a) * (850 + 120 * (k % 3))), 190, 250, random.randint(-40, 40), 5)
    s += body(1500, 2200, 1100, 800, "#2f3a52") + p("M1330,2205 L1500,2560 L1670,2205 Z", "#fbf4dd") + p("M1500,2290 l-150,-70 l0,150 l150,-55 l150,55 l0,-150 Z", RED)
    s += head(1500, 1830, 380, "#3a2418", "short", "smile", extra="".join(c(x, 1838, 108, "#ffffff", 'fill-opacity="0.18" stroke="#14100c" stroke-width="20"') for x in (1370, 1630)) + ln([(1478, 1815), (1522, 1815)], INK, 18) + p("M1738,1850 C1840,2000 1760,2250 1650,2330", "none", INK, 9))
    s += e(1500, 1500, 610, 105, "#d9b25a") + p("M1170,1500 L1195,1280 Q1500,1220 1805,1280 L1830,1500 Q1500,1560 1170,1500 Z", "#e8c46a") + p("M1178,1420 Q1500,1475 1822,1420 L1828,1490 Q1500,1550 1172,1490 Z", "#7a2f2a")
    s += f'<g font-family="Georgia, serif" text-anchor="middle"><text x="1500" y="340" font-size="100" letter-spacing="28" fill="{GOLD}">{author}</text><text x="1500" y="640" font-weight="bold" font-size="240" fill="{CREAM}">{t1}</text><text x="1500" y="900" font-weight="bold" font-size="240" fill="{CREAM}">{t2}</text></g>'
    save(name, s, 3000, 3000)


cover("cover", "ARKADY AVERCHENKO", "Selected", "Humorous Stories")
cover("cover_ru", "АРКАДИЙ АВЕРЧЕНКО", "Юмористические", "рассказы")

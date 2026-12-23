from cast import *
import math

NIGHT = ("#0b0d26", "#2a2c58")


# ------------------------------------------------------------ small props
def chair(x, y, s=1.0, col="#6a4a30", rot=0, flip=1):
    b = rect(-30, -70, 60, 10, col, 3) + rect(-30, -70, 8, 70, col) + rect(22, -70, 8, 70, col) + rect(-32, -140, 8, 74, col) + rect(-32, -140, 40, 8, col) + rect(-20, -112, 34, 6, col)
    return f'<g transform="translate({x:.0f} {y:.0f}) rotate({rot}) scale({s*flip:.3f} {s:.3f})">{b}</g>'


def bottle(x, y, s=1.0, col="#3a5a3a"):
    return g(rect(-9, -52, 18, 52, col, 4) + rect(-4, -74, 8, 26, col) + rect(-3, -34, 6, 14, "#d8d0b8"), x, y, s)


def glass(x, y, s=1.0, wine="#a8782c"):
    return g(path("M-10 -26 L10 -26 L7 0 L-7 0 Z", "#dfe6ee", None, 0, op(.85)) + rect(-8, -18, 16, 16, wine, 0, op(.9)), x, y, s)


def wall_lamp(x, y, s=1.0):
    return glow(x, y, 230 * s, "#ffc873", .5) + g(rect(-4, -4, 8, 50, "#8a6a30") + path("M-16 -2 L16 -2 L10 -30 L-10 -30 Z", "#f4d890") + path("M0 -34 C8 -44 4 -50 0 -52 C-4 -50 -6 -44 0 -34 Z", "#ffd04a"), x, y, s)


def hang_lamp(x, y, s=1.0, rot=0):
    b = line(0, -400, 0, 0, "#2a1a14", 4) + path("M-44 0 L44 0 L24 -34 L-24 -34 Z", "#b58a42") + ell(0, 4, 36, 10, "#fff0c0")
    return glow(x, y + 10, 340 * s, "#ffc873", .6) + f'<g transform="translate({x:.0f} {y:.0f}) rotate({rot} 0 -400) scale({s})">{b}</g>'


def smoke(seed, x0, x1, y0, y1, n=7, o=.14):
    r = R(seed)
    return "".join(ell(r.uniform(x0, x1), r.uniform(y0, y1), r.uniform(90, 200), r.uniform(20, 46), "#d8d0c0", op(f"{r.uniform(.05, o):.2f}")) for _ in range(n))


def window_dark(x, y, w, h, moon=False, acacia=False):
    b = rect(x - 12, y - 12, w + 24, h + 24, "#2a1a14", 4) + vgrad(x, y, w, h, "#080a20", "#1e2048")
    if acacia:
        for dx, dy, r in ((.3, .62, 50), (.5, .5, 64), (.7, .66, 46), (.45, .75, 40)):
            b += ell(x + w * dx, y + h * dy, r, r * .7, "#1c2a2c") + ell(x + w * dx + 8, y + h * dy - 10, r * .5, r * .3, "#dfe6d0", op(.5))
    if moon:
        b += circ(x + w * .7, y + h * .6, 22, "#f0e8c0") + circ(x + w * .7 + 10, y + h * .6 - 6, 20, "#12163a")
    b += line(x + w / 2, y, x + w / 2, y + h, "#2a1a14", 8) + rect(x - 18, y + h + 6, w + 36, 14, "#3a261c")
    return b


def stars_small(seed, n=40, h=300):
    r = R(seed)
    return "".join(circ(r.uniform(0, W), r.uniform(0, h), r.uniform(1, 2.4), "#f4efe0", op(f"{r.uniform(.4, 1):.2f}")) for _ in range(n))


def fiddle(x, y, s=1.0, rot=0, broken=False):
    b = ell(0, 0, 26, 18, "#8a4a22") + rect(20, -4, 56, 8, "#2a1a14") + line(-26, 0, 70, 0, "#e8e0c8", 1)
    if broken:
        b += line(-10, -16, 14, 16, INK, 3)
    return f'<g transform="translate({x:.0f} {y:.0f}) rotate({rot}) scale({s})">{b}</g>'


# ------------------------------------------------------------ rooms
def club_hall(wide_door=False):
    """Officers' Club dining-room, lit, warm. Floor line 640."""
    b = wall("#b4a47c", "#a29268", "#4a2e1e", 640)
    b += glow(800, 300, 900, "#ffc873", .28)
    for x in (260, 1340):
        b += wall_lamp(x, 280)
    b += frame(560, 150, 200, 150, "#5a4a60") + frame(900, 140, 160, 130, "#4a5a50")
    return b


def zavalye_hall():
    """Large hall: parquet, Vienna chairs along the walls, red chintz curtains, black windows, lamps."""
    b = rect(0, 0, W, 600, "#a89870") + rect(0, 520, W, 80, "#00000030")
    b += path("M0 600 L1600 600 L1600 900 L0 900 Z", "#6a4428")
    b += "".join(line(x, 600, 800 + (x - 800) * 2.2, 900, "#3a2216", 3, op(.5)) for x in range(-400, 2100, 110))
    b += "".join(line(0, y, W, y, "#3a2216", 2, op(.35)) for y in (640, 700, 780))
    b += vgrad(0, 600, W, 300, "#00000000", "#00000050")
    for x in (120, 760, 1260):
        b += window_dark(x, 120, 200, 320)
        for fx, d in ((x - 16, 1), (x + 216, -1)):
            b += path(f"M{fx-d*26} 90 L{fx+d*46} 90 C{fx+d*40} 250 {fx+d*14} 330 {fx+d*40} 500 L{fx-d*30} 500 Z", "#a8302e")
            for yy in range(150, 480, 60):
                b += circ(fx + d * 6, yy, 7, "#e0c050", op(.8))
    for x in (480, 1060, 1480):
        b += wall_lamp(x, 300)
    for x in range(40, 1560, 130):
        if not any(abs(x - c) < 230 for c in ()):
            b += chair(x, 640, .9, "#7a5a3a")
    return b


def hall_light():
    return glow(800, 420, 800, "#ffc873", .3)


# ------------------------------------------------------------ 18a
def p18a():
    b = vgrad(0, 0, W, 460, "#8aa0b8", "#e8cfa0", "#f0d8a8")
    b += ell(1200, 380, 360, 40, "#f4e0b0", op(.5)) + ell(300, 140, 240, 28, "#f4efe0", op(.5)) + ell(780, 90, 180, 20, "#f4efe0", op(.4))
    b += hill(430, "#8a9a70", 4, 14) + rect(0, 440, W, 460, "#d8b880")
    b += vgrad(0, 440, W, 460, "#d6b67e", "#b8946a")
    for x, h_ in ((60, 420), (1560, 440), (1000, 300)):
        b += tree(x, 470, h_, leaf=("#4a6a3a", "#5a7a44", "#3c5a30"), seed=int(x))
    # long barracks
    b += rect(40, 290, 820, 160, "#ece2c8") + path("M20 296 L60 250 L840 250 L880 296 Z", "#5a4a40") + rect(40, 430, 820, 22, "#c8b894")
    for i in range(6):
        x = 100 + i * 128
        b += rect(x, 322, 70, 76, "#3c4248") + rect(x, 322, 70, 76, "none", 0, 'stroke="#d8ccb0" stroke-width="6"') + line(x + 35, 322, x + 35, 398, "#d8ccb0", 5)
    b += rect(430, 340, 80, 112, "#4a3624") + rect(430, 340, 80, 112, "none", 0, 'stroke="#2a1c14" stroke-width="5"') + circ(496, 400, 5, GOLD) + rect(416, 452, 108, 12, "#a89878")
    b += rect(860, 360, 220, 90, "#a8885a") + path("M850 366 L970 318 L1090 366 Z", "#4a3a30") + rect(930, 392, 80, 58, "#4a3624") + line(970, 392, 970, 450, "#2a1c14", 4)
    # club (right) with lit window
    b += rect(1180, 270, 340, 190, "#d8c8a0") + path("M1160 276 L1200 220 L1500 220 L1540 276 Z", "#3f6a4a") + rect(1180, 440, 340, 22, "#b8a47c")
    b += rect(1240, 316, 120, 100, "#ffcf70") + glow(1300, 366, 190, "#ffc873", .5) + rect(1240, 316, 120, 100, "none", 0, 'stroke="#4a3624" stroke-width="7"') + line(1300, 316, 1300, 416, "#4a3624", 5)
    b += rect(1262, 390, 76, 8, "#2a5a3a") + ell(1300, 394, 40, 6, "#2a5a3a")
    b += ell(1330, 372, 14, 12, "#2a1812") + path("M1306 416 C1304 380 1356 380 1354 416 Z", "#2a1812")
    b += rect(1400, 330, 70, 100, "#3c4248")
    # long shadows, sand, a bucket and a bench
    for x in (60, 1560):
        b += ell(x + 260, 520, 280, 18, "#000", op(.16))
    b += ell(500, 480, 460, 20, "#000", op(.12))
    b += rect(700, 470, 160, 12, "#6a4a30") + rect(710, 482, 10, 30, "#4a3020") + rect(840, 482, 10, 30, "#4a3020")
    b += g(rect(-12, -22, 24, 22, "#6a6a70", 3), 1040, 540)
    b += tufts(3, 560, 860, 18, "#8a7a4a")
    b += line(0, 700, 1600, 640, "#a8845a", 3, op(.3))
    b += ell(800, 740, 700, 60, "#00000014")
    return svg(b)


# ------------------------------------------------------------ 18b
def p18b():
    b = rect(0, 0, W, 640, "#e6dcc0") + rect(0, 560, W, 80, "#00000014") + rect(0, 620, W, 20, "#b8a47c")
    b += vgrad(0, 640, W, 260, "#7a5232", "#3a2418") + "".join(line(800 + (x - 800) * .5, 640, x, 900, "#000", 3, op(.25)) for x in range(-600, 2300, 150))
    # window with golden garden
    wx, wy, ww, wh = 140, 130, 420, 400
    b += rect(wx - 16, wy - 16, ww + 32, wh + 32, "#8a6a40", 4) + vgrad(wx, wy, ww, wh, "#f4d890", "#f0b868")
    r = R(8)
    for _ in range(26):
        b += ell(r.uniform(wx, wx + ww), r.uniform(wy + 90, wy + wh - 20), r.uniform(40, 80), r.uniform(40, 80), r.choice(["#5a7a3c", "#6a8a44", "#4a6a34"]))
    for i in range(5):
        b += ell(wx + 60 + i * 80, wy + wh - 6, 110, 16, "#2a3a1c", op(.5))
    b += line(wx + ww / 2, wy, wx + ww / 2, wy + wh, "#8a6a40", 10) + line(wx, wy + 150, wx + ww, wy + 150, "#8a6a40", 8)
    b += rect(wx - 30, wy + wh + 16, ww + 60, 22, "#a8885a")
    b += glow(wx + ww / 2, wy + wh / 2, 700, "#ffd890", .38)
    b += path(f"M{wx+ww} {wy+wh+30} L{wx+ww+520} 820 L{wx+ww+700} 900 L{wx+ww+40} 880 Z", "#f4c870", op(.18))
    # iron bed in the corner + shelf
    b += bed(1300, 640, .8, "#4a5a50", "#ece4d2")
    b += rect(780, 200, 240, 12, "#6a4a30") + "".join(rect(796 + i * 36, 160, 26, 40, c) for i, c in enumerate(("#6a3a2a", "#3a4a5a", "#8a6a3a", "#4a3a50", "#5a6a4a")))
    # table with bust of Pushkin
    b += table(760, 600, 260, 150, "#9a7a50")
    pb = ell(0, 0, 30, 10, "#cfc6b4") + path("M-26 0 C-26 -30 -20 -42 0 -44 C20 -42 26 -30 26 0 Z", "#ece6d6") + rect(-8, -56, 16, 16, "#ece6d6") + ell(0, -76, 17, 22, "#f2ece0") + path("M-16 -84 C-18 -100 14 -100 16 -84 C6 -92 -8 -90 -16 -84 Z", "#d8d0be") + rect(-26, 0, 52, 10, "#8a7a62")
    b += g(pb, 790, 574, 1.0)
    # Romashov at the window, feet up on a stool at the sill
    b += rect(560, 590, 120, 14, "#6a4a30") + rect(570, 604, 10, 36, "#4a3020") + rect(660, 604, 10, 36, "#4a3020")
    b += chair(930, 760, 1.5, "#6a4a30", 0, -1) if False else ""
    b += romashov(810, 735, 1.15, -1, hat=False, sit=True, seat="#6a4a30", arm=[(-20, 70), (-60, 96)], arm2=[(-8, 62), (-40, 106)])
    # Vetkin drunk at the door (right)
    b += rect(1360, 230, 170, 410, "#7a5a3a") + rect(1372, 242, 146, 398, "#9a7a50") + circ(1388, 450, 7, GOLD)
    b += vetkin(1260, 860, 1.2, -1, hat=True, arm=[(-30, 50), (-60, 20)], arm2=[(20, 60), (40, 100)], tilt=8)
    return svg(b)


# ------------------------------------------------------------ 18d
def p18d():
    b = club_hall()
    # right: archway to the night street with phaetons
    b += rect(1180, 120, 380, 520, "#0a0c22") + vgrad(1196, 136, 348, 504, "#0a0c28", "#222a50")
    b += stars_small(5, 14, 140) if False else ""
    b += rect(1196, 500, 348, 140, "#1a1e30") + rect(1196, 470, 348, 30, "#14182a")
    b += rect(1220, 330, 20, 170, "#3a3a46") + rect(1500, 330, 20, 170, "#3a3a46") + path("M1220 340 Q1380 280 1520 340", "none", "#3a3a46", 14)
    b += glow(1380, 350, 200, "#ffc873", .35) + rect(1368, 338, 22, 34, "#ffd890")
    b += g(horse(0, 0, .5, -1, "#3a2a22") + horse(70, 0, .5, -1, "#2a2220") + rect(150, -90, 120, 50, "#1a1620", 8) + circ(170, -30, 28, "#1a1620") + circ(250, -30, 28, "#1a1620"), 1340, 620, 1.0)
    b += g(horse(0, 0, .5, -1, "#4a3224") + rect(120, -90, 120, 50, "#1a1620", 8) + circ(140, -30, 24, "#1a1620") + circ(220, -30, 24, "#1a1620"), 1380, 560, .6)
    b += rect(1180, 120, 14, 520, "#2a1a14") + rect(1544, 120, 14, 520, "#2a1a14")
    # tables with bottles
    b += table(420, 560, 420, 150, "#e8e0cc") + table(830, 590, 320, 140, "#e8e0cc")
    for x, y in ((330, 546), (380, 548), (470, 546), (700, 576), (760, 578), (850, 576)):
        b += bottle(x, y, .8, "#3a5a3a") if (x // 10) % 2 else glass(x, y, 1.1)
    b += lamp(420, 548, .8) + lamp(830, 578, .7)
    # officers
    b += vetkin(250, 800, 1.1, 1, hat=False, arm=[(40, 20), (70, -20)], arm2=[(40, 20), (70, -30)])
    b += archakovsky(520, 790, 1.1, -1, hat=False, arm=[(40, 30), (70, 0)])
    b += osadchy(690, 780, 1.0, 1, hat=False)
    b += lbov(1000, 780, 1.05, -1, hat=False, arm=[(40, 40), (70, 10)])
    b += romashov(900, 880, 1.25, -1, hat=False, tilt=6)
    b += smoke(2, 100, 1100, 180, 420, 9)
    return svg(b)


# ------------------------------------------------------------ 18e
def p18e():
    b = vgrad(0, 0, W, 900, "#080a24", "#1c2048", "#2a2c58")
    b += stars_small(7, 60, 500)
    # valley with scattered lights far below (right/lower)
    b += hill(470, "#10142e", 11, 20) + hill(560, "#0c1024", 12, 24)
    r = R(21)
    for i in range(16):
        x = 780 + i * 46 + r.uniform(-14, 14)
        y = 640 + math.sin(i * .7) * 36 + r.uniform(-10, 10)
        b += glow(x, y, 34, "#ffc873", .6) + circ(x, y, 3.5, "#ffe8a8")
    b += path("M0 900 L0 520 C300 560 700 780 1100 900 Z", "#0c1020")
    b += path("M0 900 L0 560 C300 600 700 820 1000 900 Z", "#151a2e") + path("M0 640 C300 690 640 840 900 900", "none", "#2a2c40", 10, op(.5))
    # tree and a dark branch hanging over
    b += path("M1600 0 L1600 130 C1300 100 1100 130 880 60 C1100 90 1300 40 1600 0 Z", "#050612") + path("M1000 100 C1000 160 960 190 930 200 M1160 110 C1170 170 1130 200 1110 230", "none", "#050612", 6)
    for i in range(14):
        b += ell(900 + i * 50, 100 + math.sin(i) * 24, 34, 18, "#07081a")
    # phaeton, tilted going downhill
    car = ""
    car += horse(0, 0, .72, 1, "#241c1e") + horse(-10, 14, .72, 1, "#34261e") if False else ""
    car += g(horse(0, 0, 1, 1, "#34261e"), 380, 0, .8)
    car += g(horse(0, 0, 1, 1, "#241c1e"), 330, 10, .8)
    car += line(-80, -20, 330, -120, "#2a2020", 8)
    car += path("M-260 -110 L120 -110 L130 -40 C100 -20 -220 -20 -260 -50 Z", "#1c1824") + path("M-260 -110 C-250 -160 -170 -170 -130 -110", "#1c1824")
    car += circ(-190, 0, 52, "none", 'stroke="#1c1824" stroke-width="10"') + circ(60, 0, 40, "none", 'stroke="#1c1824" stroke-width="10"')
    car += "".join(line(-190 + 52 * math.cos(a), 52 * math.sin(a), -190 - 52 * math.cos(a), -52 * math.sin(a), "#1c1824", 3) for a in (0, 1, 2))
    car += romashov(-160, -50, .95, 1, hat=True, sit=True, tilt=-10) + vetkin(-40, -50, .95, 1, hat=True, sit=True, tilt=12) + officer(60, -50, .95, 1, hair="#5a4632", moust="#5a4632", sit=True)
    car += glow(-60, -230, 160, "#ffc873", .28)
    b += f'<g transform="translate(420 520) rotate(14)">{car}</g>'
    b += glow(880, 560, 160, "#ffc873", .14)
    return svg(b)


# ------------------------------------------------------------ Zavalye hall pieces
def women_group(seed, xs, y, s=1.0):
    cols = ["#c8403c", "#d8a030", "#3a7a9a", "#8a4a8a", "#d86a8a", "#4a9a6a"]
    hairs = ["#241a18", "#c8a050", "#5a3a24", "#1c141a", "#c8582c"]
    r = R(seed)
    return "".join(woman(x, y + r.uniform(-8, 8), s, r.choice((1, -1)), dress=cols[i % len(cols)], hair=hairs[i % len(hairs)], style="bun") for i, x in enumerate(xs))


# ------------------------------------------------------------ 18f
def p18f():
    b = zavalye_hall() + hall_light()
    b += table(1040, 610, 280, 130, "#8a5a32")
    b += woman(1040, 600, 1.0, 1, dress="#d8403c", hair="#e8c870", style="bun", sit=True, wide=1.2, seat=None)
    b += women_group(3, (160, 420, 640), 800, 1.05)
    # musicians
    b += g(man(0, 0, 1, 1, coat="#2a2a2e", hair="#241c18", beard=("#241c18", 34), arm=[(40, 20), (70, -40)], arm2=[(20, 50), (60, -20)]) + fiddle(80, -230, 1, -30), 1380, 740, 1.0)
    b += g(man(0, 0, 1, -1, coat="#3a3036", hair="#3a2a1c", beard=("#3a2a1c", 24), arm=[(30, 30), (50, -10)], arm2=[(20, 50), (40, 10)]), 1500, 760, 1.0) + circ(1470, 560, 26, "#d8b878", op(.9)) + circ(1470, 560, 26, "none", 'stroke="#6a4a2a" stroke-width="5"')
    b += bek(560, 800, 1.1, 1, hat=False) + lbov(740, 790, 1.1, -1, hat=False, arm=[(40, 30), (70, 0)])
    b += vetkin(300, 780, 1.1, 1, hat=False) + archakovsky(880, 790, 1.1, -1, hat=False, arm=[(40, 20), (70, -40)], arm2=[(40, 20), (70, -50)])
    b += romashov(1130, 880, 1.3, -1, hat=False, tilt=5)
    b += officer(1240, 800, 1.1, -1, hair="#4a3a2a", moust="#4a3a2a", hat=False)
    b += smoke(5, 100, 1500, 200, 500, 10)
    return svg(b)


# ------------------------------------------------------------ 18h
def p18h():
    b = zavalye_hall() + hall_light()
    b += fiddle(1000, 850, 1.1, 70, True) + ell(1000, 860, 60, 10, "#000", op(.2))
    for x, y, rt in ((300, 820, 80), (660, 850, -100), (1180, 860, 105), (920, 700, -75)):
        b += chair(x, y, 1.1, "#7a5a3a", rt)
    b += bottle(450, 860, .9) + glass(470, 880, 1.1) + glass(1260, 810, 1.1)
    b += bek(800, 820, 1.2, 1, hat=False, arm=[(20, 70), (10, 100)], arm2=[(-10, 70), (0, 100)])
    b += lbov(500, 800, 1.1, 1, hat=False, arm=[(50, 20), (90, 0)])
    b += g(man(0, 0, 1, -1, coat="#2a2a2e", hair="#241c18", beard=("#241c18", 34), arm=[(30, 20), (60, -20)]), 340, 780, 1.0) + circ(340, 560, 24, "#d8b878", op(.9))
    b += vetkin(1100, 780, 1.1, -1, hat=False, arm=[(40, 20), (70, -50)]) + archakovsky(1260, 800, 1.0, -1, hat=False, arm2=[(40, 20), (70, -50)])
    b += women_group(8, (150, 1400, 1500), 780, 1.0)
    b += glow(480, 320, 140, "#ffe0a0", .3) + smoke(9, 100, 1500, 150, 450, 12, .2)
    return svg(b)


# ------------------------------------------------------------ 18i (and 18j)
def p18i():
    b = zavalye_hall() + hall_light()
    b += glow(800, 560, 300, "#8a6a40", .2)
    # split table
    b += path("M600 700 L900 690 L920 800 L860 790 L820 760 L760 800 L620 790 Z", "#8a5a32") + path("M900 690 L1000 740 L960 790 L920 800 Z", "#6a4428") + line(760, 800, 790, 690, "#2a1a10", 3)
    # glitter of mirror glass
    r = R(31)
    for _ in range(24):
        x, y = r.uniform(520, 1100), r.uniform(790, 880)
        b += path(f"M{x:.0f} {y:.0f} l12 -4 l-4 12 Z", "#dfe6f0", op(.8))
    for x, y in ((460, 840), (1160, 860), (680, 870)):
        b += bottle(x, y, .9, "#3a5a3a")
    # Bek alone, sabre held low at his side
    b += bek(800, 820, 1.35, 1, hat=False, arm=[(30, 70), (90, 118)], arm2=[(-10, 70), (0, 110)])
    b += path("M910 640 L1090 840", "none", "#cfd6e4", 6) + path("M900 636 L916 626", "none", GOLD, 8) if False else ""
    b += path("M880 630 L1010 800", "none", "#cfd6e4", 5) + path("M868 628 L892 620", "none", GOLD, 8)
    # woman in niche behind the stove
    b += rect(60, 280, 170, 340, "#5a3a2a") + rect(80, 300, 130, 320, "#2a1a16") + woman(150, 620, 1.0, 1, dress="#c8a090", hair="#241a18", style="bun", arm=[(20, -60), (40, -120)])
    # crowd in the doorway at right
    b += rect(1380, 200, 200, 440, "#1a1020") + glow(1480, 420, 200, "#ffc873", .2)
    b += officer(1450, 640, .9, -1, hair="#4a3624", moust="#4a3624", hat=False) + officer(1540, 650, .85, -1, hair="#241a14", hat=False) + lbov(1380, 620, .8, -1, hat=False)
    b += romashov(1300, 880, 1.2, -1, hat=False, tilt=4)
    b += women_group(14, (240, 360), 640, .85)
    return svg(b)


# ------------------------------------------------------------ 18k
def p18k():
    b = vgrad(0, 0, W, 900, "#0a0d2a", "#232852", "#3a3a66") + stars_small(41, 90, 500)
    b += glow(1250, 120, 200, "#c8d0f0", .12)
    b += hill(440, "#10142e", 3, 24) + hill(520, "#0c1022", 5, 20)
    b += "".join(tree(x, 470, 220, "#0a0c18", ("#0e1424", "#121a2a"), x) for x in (140, 1460))
    b += path("M0 900 L0 640 C400 680 900 600 1600 380 L1600 900 Z", "#10142a") + path("M0 700 C400 740 900 650 1600 440", "none", "#2a2c46", 12, op(.5))
    car = ""
    car += g(horse(0, 0, 1, 1, "#241c1e"), 560, 0, .72) + g(horse(0, 0, 1, 1, "#34261e"), 500, 6, .72)
    car += line(-20, -20, 500, -90, "#1a1418", 6)
    car += path("M-240 -90 L100 -90 L110 -30 C80 -10 -200 -10 -240 -40 Z", "#16121c") + path("M-240 -90 C-230 -150 -160 -160 -120 -90", "#16121c")
    car += circ(-170, 0, 46, "none", 'stroke="#16121c" stroke-width="9"') + circ(50, 0, 36, "none", 'stroke="#16121c" stroke-width="9"')
    car += romashov(-130, -40, .9, 1, hat=False, sit=True, arm=[(30, 60), (50, 70)]) + bek(-20, -40, .9, 1, hat=False, sit=True, arm=[(30, 60), (50, 70)], arm2=[(-10, 60), (-40, 78)])
    car += glow(-60, -200, 160, "#c8d0f0", .1)
    b += f'<g transform="translate(560 640) rotate(-12)">{car}</g>'
    return svg(b)


# ------------------------------------------------------------ 19a
def p19a(osad_bowed=False):
    b = club_hall() + hall_light()
    b += table(800, 600, 760, 170, "#a89870") + rect(430, 596, 740, 8, "#00000030")
    for x in (520, 640, 960, 1080):
        b += glass(x, 590, 1.1) + (bottle(x + 40, 590, .85) if x % 2 == 0 else "")
    b += lamp(800, 588, .8)
    b += vetkin(800, 596, 1.0, 1, hat=False, arm=[(70, 20), (120, -10)], arm2=[(-70, 20), (-120, -10)])
    b += osadchy(1000, 800, 1.15, -1, hat=False, arm=[(40, 20), (70, -20)]) + nikolaev(1150, 790, 1.1, 1, hat=False, tilt=6)
    b += archakovsky(560, 800, 1.1, 1, hat=False) + bobetinsky(420, 800, 1.1, 1, hat=False) + lbov(300, 800, 1.1, 1, hat=False, arm=[(40, 20), (70, -30)])
    b += g(rect(-60, -300, 120, 300, "#8a6a40") + rect(-48, -290, 96, 290, "#1a1020"), 1480, 640, 1.0)
    b += romashov(1450, 650, 1.0, -1, hat=True, tilt=6)
    b += smoke(12, 100, 1400, 140, 460, 9, .18)
    return svg(b)


# ------------------------------------------------------------ 19b
def p19b():
    b = vgrad(0, 0, W, 620, "#080a24", "#1c2048") + stars_small(17, 50, 300)
    b += rect(0, 560, W, 340, "#1a1620") + vgrad(0, 560, W, 340, "#241e22", "#121018")
    # the club behind, lit windows
    b += rect(940, 160, 700, 420, "#2a2830") + path("M920 168 L980 110 L1600 110 L1640 168 Z", "#1a1c24")
    for x in (990, 1190, 1390):
        b += rect(x, 240, 130, 130, "#ffcf70") + glow(x + 65, 305, 170, "#ffc873", .5) + line(x + 65, 240, x + 65, 370, "#4a3624", 6) + line(x, 305, x + 130, 305, "#4a3624", 6)
    # the cold little building, one window
    b += rect(80, 280, 560, 290, "#3a3a46") + path("M60 288 L100 230 L620 230 L660 288 Z", "#1a1a24") + rect(80, 540, 560, 30, "#2a2a34")
    b += rect(250, 340, 140, 130, "#1c2040") + rect(250, 340, 140, 130, "none", 0, 'stroke="#5a5a68" stroke-width="8"') + line(320, 340, 320, 470, "#5a5a68", 6) + ell(300, 420, 40, 16, "#2a3058", op(.6))
    b += rect(480, 400, 70, 170, "#241c1c") + circ(530, 490, 4, "#8a7a5a")
    b += circ(1500, 140, 24, "#e8e0c0") + circ(1512, 134, 22, "#0c1030")
    b += ell(800, 760, 640, 50, "#00000030") + tufts(5, 640, 880, 14, "#2a3a30")
    b += glow(1200, 600, 400, "#ffc873", .12)
    b += romashov(900, 840, 1.15, -1, hat=False, tilt=5)
    return svg(b)


# ------------------------------------------------------------ 19c
def p19c():
    b = rect(0, 0, W, 640, "#4a4a58") + rect(0, 520, W, 120, "#00000030") + vgrad(0, 640, W, 260, "#2a2230", "#121018")
    b += "".join(line(800 + (x - 800) * .55, 640, x, 900, "#000", 3, op(.3)) for x in range(-600, 2300, 150))
    b += window_dark(1120, 120, 280, 360, moon=True) + glow(1260, 300, 420, "#9aa8d8", .1)
    b += bed(300, 700, 1.0, "#5a5a60", "#a8a8ac") + bed(1060, 720, 1.0, "#5a5a60", "#a8a8ac", -1)
    b += rect(720, 540, 160, 18, "#5a4a3a") + rect(740, 558, 12, 112, "#3a2a20") + rect(850, 558, 12, 112, "#3a2a20")
    b += bottle(780, 540, 1.0, "#8aa88a") + glass(740, 540, 1.2, "#e0e0d0") + glass(830, 540, 1.2, "#e0e0d0")
    b += glow(780, 520, 120, "#dfe6f0", .12)
    b += rect(60, 330, 20, 140, "#8a8a98") + rect(40, 400, 120, 14, "#8a8a98") + ell(100, 450, 50, 20, "#8a8a98")
    b += officer(560, 850, 1.1, 1, hair="#3a2a1c", moust="#3a2a1c", hat=False, sit=True, seat="#3a3028", coat="#242e2a")
    b += officer(990, 850, 1.1, -1, hair="#8a8a8a", style="bald", hat=False, sit=True, seat="#3a3028", coat="#242e2a", tall=1.12)
    b += romashov(790, 880, 1.25, 1, hat=False, tilt=14)
    b += rect(0, 0, W, 900, "#0a0820", 0, op(.28))
    return svg(b)


# ------------------------------------------------------------ 19e
def p19e():
    b = club_hall() + hall_light()
    b += table(800, 610, 860, 170, "#a89870")
    for x in (430, 560, 690, 920, 1050, 1180):
        b += glass(x, 600, 1.2) + (bottle(x + 40, 600, .85) if x % 3 == 0 else "")
    b += lamp(800, 598, .75)
    b += officer(430, 830, 1.1, 1, hair="#5a4632", moust="#5a4632", hat=False, sit=True, seat="#6a4a30") if False else ""
    b += lbov(380, 810, 1.1, 1, hat=False, tilt=-8) + vetkin(560, 810, 1.1, 1, hat=False, tilt=-6) + archakovsky(1120, 810, 1.1, -1, hat=False, tilt=6) + bobetinsky(1280, 810, 1.1, -1, hat=False)
    b += osadchy(1000, 800, 1.15, -1, hat=False, tilt=8)
    b += nikolaev(1420, 800, 1.1, -1, hat=False)
    b += romashov(800, 890, 1.4, 1, hat=False, arm=[(40, 90), (80, 130)], arm2=[(-4, 60), (4, 110)])
    b += smoke(20, 100, 1500, 150, 470, 10, .2)
    return svg(b)


# ------------------------------------------------------------ 19f
def p19f():
    b = club_hall() + rect(0, 0, W, 640, "#ffe8b0", 0, op(.08))
    # huge swinging shadows
    for x, w_, rt in ((260, 200, -12), (1260, 240, 10), (820, 150, 6)):
        b += path(f"M{x} 640 L{x+w_//3} 160 L{x+w_} 640 Z", "#000", op(.2))
    b += hang_lamp(800, 190, 1.2, 14)
    b += chair(330, 820, 1.1, "#7a5a3a", 88) + chair(640, 860, 1.1, "#7a5a3a", -95) + chair(1000, 740, 1.1, "#7a5a3a", 80)
    b += ell(560, 880, 70, 12, "#d8c070", op(.5)) + ell(1150, 880, 90, 12, "#d8c070", op(.4))
    b += table(1000, 620, 520, 150, "#a89870")
    b += glass(900, 608, 1.1) + bottle(1100, 608, .9)
    b += romashov(220, 850, 1.3, 1, hat=False, arm=[(30, 60), (50, 30)], arm2=[(40, 60), (70, 40)], tilt=-8)
    b += rect(246, 560, 14, 36, "#dfe6f0", 0, op(.7))
    b += bek(350, 850, 1.2, -1, hat=False, arm=[(40, 60), (70, 30)])
    b += nikolaev(1240, 840, 1.15, -1, hat=False, arm=[(20, 20), (40, -20)])
    b += archakovsky(1360, 840, 1.1, -1, hat=False, arm=[(30, 40), (50, 50)]) + lbov(1120, 850, 1.1, 1, hat=False, arm=[(30, 40), (60, 10)])
    b += lekh(1500, 830, 1.15, -1, hat=False)
    b += smoke(21, 100, 1400, 200, 480, 6, .14)
    return svg(b)


# ------------------------------------------------------------ 19g
def p19g():
    b = vgrad(0, 0, W, 560, "#9ab0d0", "#e8c0c8", "#f8d8c0")
    b += ell(500, 300, 360, 34, "#f8e0e0", op(.6)) + ell(1200, 380, 420, 30, "#f8e8e0", op(.5))
    b += hill(470, "#a8aeb0", 3, 18) + hill(520, "#90a0a0", 6, 14)
    # low whitewashed houses along the street, hazy
    for x, s_, wc in ((180, .9, "#e8dcc8"), (800, .8, "#e4d8c4"), (1380, .95, "#ecdfca")):
        b += g(rect(-170, -120, 340, 120, wc, 0, op(.9)) + path("M-190 -118 L-130 -170 L130 -170 L190 -118 Z", "#6a5a54", None, 0, op(.9)) + "".join(rect(dx, -96, 30, 46, "#5a5a68") for dx in (-130, -60, 30, 100)), x, 560, s_)
    for x, h_ in ((70, 520), (520, 470), (1100, 500), (1520, 540)):
        b += tree(x, 640, h_, "#3a3a38", ("#8a9a88", "#7a8e7c", "#98a898"), x)
    b += ell(800, 600, 900, 70, "#f8f0f0", op(.5))
    b += vgrad(0, 620, W, 280, "#a8b4a4", "#788a78") + tufts(9, 640, 880, 40, "#9ab0a0")
    b += path("M500 900 C640 780 740 700 800 640 C860 700 960 780 1200 900 Z", "#b8a888", op(.9)) + path("M640 880 C700 790 760 720 800 660", "none", "#d8c8a8", 4, op(.5))
    for x, y in ((220, 700), (1300, 720), (1000, 800)):
        b += tufts(x, y, y + 20, 3, "#d8e8e0")
    # Romashov small, torn tunic, one epaulette hanging
    b += romashov(830, 770, .62, 1, hat=False, tilt=6, arm=[(8, 60), (10, 110)])
    b += rect(808, 580, 20, 6, GOLD, 0, 'transform="rotate(40 818 583)"')
    b += ell(850, 780, 40, 6, "#000", op(.12))
    return svg(b)


PIC = {
    "18a_empty_barracks_yard": p18a, "18b_romashov_window": p18b, "18d_club_evening": p18d, "18e_valley_descent": p18e,
    "18f_shleifersha_hall": p18f, "18h_hall_uproar": p18h, "18i_sabre_drawn": p18i, "18k_night_road_home": p18k,
    "19a_club_late_night": p19a, "19b_officers_rooms": p19b, "19c_dead_room": p19c, "19e_club_outburst": p19e,
    "19f_club_quarrel": p19f, "19g_dawn_street": p19g,
}
ALIAS = {
    "18c_bust_and_revolver": "18b_romashov_window", "18g_musicians_cancan": "18f_shleifersha_hall",
    "18j_standoff_hall": "18i_sabre_drawn", "19d_club_requiem": "19a_club_late_night",
}
if __name__ == "__main__":
    import os, sys
    out = sys.argv[1] if len(sys.argv) > 1 else "art"
    os.makedirs(out, exist_ok=True)
    for k, f in PIC.items(): open(f"{out}/{k}.svg", "w", encoding="utf-8").write(f())

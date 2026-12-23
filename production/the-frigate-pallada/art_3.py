#!/usr/bin/env python3
"""The Frigate Pallada, block 3 (Goncharov, letters from London / Portsmouth / Kemperdown / Spithead / the Russian gentleman and his steward / departure): people pictures."""
from fp_common import *

try:
    import art_3h as H
except ImportError:
    H = None


def _h(n):
    f = getattr(H, n, None) if H else None
    return f if f else (lambda: (_ for _ in ()).throw(RuntimeError("Haiku module missing: " + n)))


# ------------------------------------------------------------------ helpers
def b3_tophat(x, y, s=1.0, flip=1, **k):
    return englishman(x, y, s, flip, **k)


def b3_policeman(x, y, s=1.0, flip=1):
    b = man(0, 0, 1.0, 1, coat="#1f2a4a", trousers="#1f2a4a", hair="#6a4a30", style="short", moust="#6a4a30", wide=1.05)
    b += ell(4, -334, 29, 20, "#1c2236") + rect(-24, -334, 56, 7, "#15192a", 2) + circ(4, -354, 5, "#c9b050")
    b += rect(-6, -250, 20, 7, "#cfcfd8")
    return g(b, x, y, s, flip)


def b3_specs(x, y, s=1.0, flip=1):
    return g(circ(0, 0, 9, "none", 'stroke="#2a2a2a" stroke-width="2.5"') + circ(0, 0, 9, "#bcd8e8", op(.35)) + line(-9, 0, -22, -3, "#2a2a2a", 2), x, y, s, flip)


def b3_box(x, y, w, h, col="#b8905a"):
    return rect(x, y, w, h, col, 3) + rect(x, y + h * .42, w, 5, "#7a5a36") + rect(x + w * .46, y, 5, h, "#7a5a36")


def b3_gaslamp(x, y, s=1.0, lit=True):
    b = rect(-5, -240, 10, 240, "#1e2428") + rect(-12, -12, 24, 12, "#1e2428") + rect(-16, -272, 32, 32, "#ffe9a8" if lit else "#aaa") + path("M-22 -272 L0 -292 L22 -272 Z", "#1e2428")
    if lit:
        b = glow(0, -255, 130, "#ffd56a", .55) + b
    return g(b, x, y, s)


def b3_wheel(x, y, r, col="#2a1e14"):
    b = circ(x, y, r, "none", f'stroke="{col}" stroke-width="{max(4, r*.14):.0f}"')
    for a in range(0, 180, 30):
        t = math.radians(a)
        b += line(x - r * math.cos(t), y - r * math.sin(t), x + r * math.cos(t), y + r * math.sin(t), col, 3)
    return b + circ(x, y, r * .12, col)


def b3_row_houses(y, seed, cols, x0=-40, x1=W + 40, hmin=200, hmax=330, roof="#4a3a38"):
    r = R(seed)
    b, x = "", x0
    while x < x1:
        w, h = r.uniform(120, 190), r.uniform(hmin, hmax)
        c = r.choice(cols)
        b += rect(x, y - h, w, h, c) + rect(x - 4, y - h - 14, w + 8, 16, roof)
        for wx in range(int(x + 16), int(x + w - 30), 52):
            for wy in range(int(y - h + 30), int(y - 70), 70):
                b += rect(wx, wy, 26, 40, "#3a3a46") + rect(wx - 3, wy - 5, 32, 5, "#e8e0d0")
        b += rect(x + w / 2 - 14, y - 66, 28, 66, "#2e2a30")
        x += w
    return b


# ------------------------------------------------------------------ 301 London shop windows
def london_shop_windows():
    b = vgrad(0, 0, W, 900, "#2a2f48", "#58566c") + b3_row_houses(560, 3, ("#4a3f44", "#554842", "#3c3c48"), hmin=300, hmax=420)
    b += rect(0, 560, W, 340, "#46444c") + rect(0, 740, W, 160, "#34323a")
    for i in range(0, 1600, 120):
        b += line(i, 740, i + 30, 900, "#2a2830", 3, op(.5))
    # the shop front (left)
    b += rect(40, 150, 820, 590, "#2c2420") + rect(40, 150, 820, 70, "#6a2a2a") + rect(70, 240, 760, 440, "#ffcf78") + glow(450, 450, 520, "#ffcf70", .5)
    for i in range(3):
        b += rect(70, 330 + i * 120, 760, 10, "#6a4a2c")
    items = [(110, 0), (250, 0), (400, 0), (560, 0), (700, 0)]
    for k, (x, _) in enumerate(items):
        # top shelf: clocks
        b += circ(x + 40, 296, 34, "#f6f0dc", 'stroke="#6a4a2c" stroke-width="6"') + line(x + 40, 296, x + 40, 272, "#222", 3) + line(x + 40, 296, x + 58, 300, "#222", 3)
        # middle: kettles and lamps
        b += path(f"M{x} 450 Q{x+10} 400 {x+50} 400 Q{x+90} 400 {x+100} 450 Z", "#b87a38") + rect(x + 36, 384, 28, 16, "#8a5a28") + path(f"M{x+98} 430 q34 -8 20 -34", "none", "#b87a38", 8)
        # bottom: umbrellas, boxes
        b += path(f"M{x+10} 640 Q{x+50} 560 {x+90} 640 Z", ("#6a2a40", "#2a4a6a", "#4a6a3a", "#6a4a2a", "#3a3a5a")[k]) + line(x + 50, 640, x + 50, 668, "#2a2018", 5)
    b += rect(430, 190, 400, 42, "#e8d8a0", 4)
    b += b3_gaslamp(900, 750, 1.2)
    # people at the window
    b += goncharov(1090, 790, 1.5, -1, arm=[(30, 50), (-8, 80)])
    b += englishman(1300, 800, 1.5, -1, arm=[(34, 54), (60, 40)])
    b += englishwoman(1480, 810, 1.3, -1, dress="#7a3a4a")
    b += glow(1090, 480, 260, "#ffcf70", .25)
    return b


# ------------------------------------------------------------------ 302 London crowd
def london_crowd():
    b = vgrad(0, 0, W, 560, "#aab4bc", "#e2dcd0") + b3_row_houses(520, 11, ("#8a7a6a", "#9a8a7a", "#7a7468", "#a09484"), hmin=260, hmax=380, roof="#5a4a46")
    b += rect(0, 520, W, 380, "#76726e") + rect(0, 760, W, 140, "#8a8680")
    for i in range(0, 1600, 100):
        b += line(i, 520, i * 1.4 - 300, 900, "#5e5a58", 3, op(.4))
    # omnibus
    ob = rect(0, -170, 330, 130, "#b23a30", 8) + rect(10, -300, 310, 110, "#c8483c", 8) + "".join(rect(24 + i * 62, -150, 48, 60, "#e4d8b0") + rect(24 + i * 62, -274, 48, 52, "#e4d8b0") for i in range(5))
    ob += rect(0, -176, 330, 8, "#e8d070") + b3_wheel(70, -26, 38) + b3_wheel(260, -26, 38) + rect(8, -330, 180, 26, "#2a2018", 4)
    for hx in (40, 90):
        ob += circ(hx + 30, -318, 12, "#e4b89a") + rect(hx + 20, -312, 22, 26, "#2a2a30")
    ob += rect(-26, -118, 28, 8, "#2a2018")
    b += g(horse(0, 0, .5, 1, "#6a4a2c"), 440, 612, 1) + g(ob, 90, 612, 1.0)
    b += g(b3_wheel(0, 0, 0), 0, 0)
    b += b3_gaslamp(980, 640, .9, False) + b3_gaslamp(1420, 660, 1.0, False)
    # crowd, far to near
    rows = [(610, .75), (680, .95), (790, 1.25)]
    xs = [[700, 800, 880, 1000, 1180, 1290, 1530], [520, 740, 930, 1110, 1380], [60, 380, 640, 1000, 1330, 1520]]
    k = 0
    for (yy, sc), row in zip(rows, xs):
        for x in row:
            k += 1
            fl = 1 if k % 2 else -1
            if k % 3 == 0:
                b += englishwoman(x, yy, sc, fl, dress=("#5a4a6a", "#7a3a4a", "#3a5a6a", "#6a6a3a")[k % 4], wide=1.5)
            elif k % 5 == 0:
                b += englishman(x, yy, sc, fl, coat="#3a3a42")
            else:
                b += englishman(x, yy, sc, fl)
    b += b3_policeman(1210, 700, 1.15, -1)
    b += goncharov(300, 800, 1.35, 1, kind="blue")
    return b


# ------------------------------------------------------------------ 304 counting house
def london_counting_house():
    b = rect(0, 0, W, 640, "#6a5a44") + rect(0, 640, W, 260, "#3a2a1c") + rect(0, 636, W, 10, "#241810")
    b += window(1080, 110, 320, 300, ("#c8c8bc", "#e6e2d0"), rain=False, curtain=None, garden=False)
    b += rect(1080, 300, 320, 110, "#8a8a84", 0, op(.6))
    # shelves of ledgers on the left wall
    for yy in (130, 250, 370):
        b += rect(60, yy + 100, 520, 12, "#3a2616")
        for i in range(24):
            b += rect(70 + i * 21, yy + 24 + (i * 7) % 18, 17, 76 - (i * 7) % 18, ("#6a2a2a", "#2a3a5a", "#3a5a3a", "#7a5a2a")[i % 4])
    b += lamp(800, 380, 1.0, "#3a6a4a")
    # high desk with ledger
    b += rect(560, 400, 560, 14, "#2a1a10") + rect(580, 414, 520, 240, "#4a301c") + rect(560, 392, 560, 14, "#6a4a2a") + path("M720 392 L960 392 L940 340 L740 340 Z", "#efe6cf")
    b += line(850, 340, 850, 392, "#8a7a60", 3)
    for i in range(6):
        b += line(765 + i * 8, 352 + i * 8, 930 - i * 4, 350 + i * 8, "#9a8a70", 2)
    b += rect(600, 654, 20, 0, "#000")
    # clerk on a high stool behind the desk
    b += rect(1010, 540, 70, 12, "#2a1a10") + line(1030, 552, 1020, 650, "#2a1a10", 8) + line(1060, 552, 1070, 650, "#2a1a10", 8)
    # the Englishman writing at the desk, standing
    b += englishman(700, 640, 1.2, 1, hat=False, arm=[(30, 60), (48, 126)], coat="#2a2a30")
    # clerk at the back
    b += man(1180, 640, 1.0, -1, coat="#4a4a50", trousers="#26262e", hair="#7a6a50", style="short", sit=True, arm=[(30, 50), (-30, 90)], seat=None)
    b += rect(1000, 440, 130, 10, "#2a1a10") + rect(1010, 450, 110, 200, "#4a301c")
    # Goncharov, hat in hand, observing
    b += goncharov(330, 700, 1.5, 1, arm=[(20, 60), (30, 110)])
    b += rect(0, 0, W, 0, "#000")
    return b


# ------------------------------------------------------------------ 305 Hyde Park ladies
def hyde_park_ladies():
    b = sky_day("#a8c0d8", "#f0ece0", 520) + cloud(300, 120, 1.4, "#fff", .8) + cloud(1200, 90, 1.2, "#fff", .7)
    b += hill(470, "#7a8a68", 4, 12) + hill(520, "#6a7a58", 8, 14)
    for x, h, sd in ((130, 380, 1), (480, 330, 2), (1120, 400, 3), (1480, 350, 4)):
        b += tree(x, 570, h, leaf=("#6a6a50", "#7a7a5a", "#5a5a44"), seed=sd)
    b += rect(0, 560, W, 340, "#6e7e5a") + path("M0 900 L0 770 Q700 640 1600 690 L1600 900 Z", "#c8b894") + tufts(5, 580, 700, 40, "#8a9a68")
    # a lake glimpse and a carriage far
    b += ell(900, 560, 260, 24, "#9ab4c4") + g(horse(0, 0, .22, 1, "#3a2a1c"), 1130, 600, 1)
    for x, y, s, c, fl in ((260, 790, 1.55, "#7a3a5a", 1), (610, 760, 1.4, "#3a5a7a", -1), (1000, 780, 1.5, "#6a4a2a", 1), (1360, 770, 1.45, "#3a6a5a", -1)):
        b += englishwoman(x, y, s, fl, dress=c, wide=1.9)
        b += path(f"M{x-22*s} {y-300*s} q{22*s} -34 {44*s} 0", "none", "#7a3a5a", 4) if False else ""
    b += englishman(440, 790, 1.5, 1) + englishman(820, 770, 1.4, -1, coat="#3a3a40") + englishman(1190, 790, 1.5, 1, coat="#2a2a30")
    b += child(720, 840, 1.9, -1, col="#a8484a") + circ(790, 842, 38, "none", 'stroke="#c8883a" stroke-width="5"')
    b += goncharov(1480, 830, 1.6, -1, arm=[(30, 60), (6, 70)])
    return b


# ------------------------------------------------------------------ 306 theatre box
def theatre_box():
    b = vgrad(0, 0, W, 900, "#24101a", "#4a1a28") + glow(800, 120, 700, "#ffcf70", .45)
    # the chandelier
    b += line(800, 0, 800, 70, "#c8a850", 5) + path("M720 90 L880 90 L840 130 L760 130 Z", "#d9b24c") + "".join(circ(730 + i * 35, 80, 8, "#fff0b0") for i in range(5)) + glow(800, 90, 200, "#fff0b0", .6)
    # tiers of boxes
    tiers = [(170, ("#7a3a5a", "#3a5a7a", "#7a5a2a", "#3a6a5a", "#6a3a3a", "#5a4a7a", "#7a6a3a")), (360, ("#3a5a7a", "#7a3a5a", "#6a3a3a", "#7a5a2a", "#5a4a7a", "#3a6a5a", "#7a3a5a"))]
    for ty, cols in tiers:
        b += rect(0, ty + 150, W, 22, "#8a2a3a") + rect(0, ty + 150, W, 6, "#d9b24c")
        for i, c in enumerate(cols):
            x = 40 + i * 225
            b += rect(x, ty - 30, 190, 180, "#1c0c12") + rect(x, ty - 30, 190, 180, "#ffcf78", 0, op(.12))
            b += englishwoman(x + 95, ty + 160, 1.0, -1 if i % 2 else 1, dress=c, wide=1.1, hair=("#6a4a2a", "#2a1c14", "#c8a068")[i % 3])
            b += rect(x - 6, ty + 112, 202, 46, "#8a2a3a") + rect(x - 6, ty + 108, 202, 8, "#d9b24c")
    b += rect(0, 540, W, 360, "#2a0e16") + vgrad(0, 540, W, 360, "#2a0e16", "#120508")
    # heads of the pit audience
    r = R(9)
    for i in range(34):
        b += ell(30 + i * 48, 640 + (i % 3) * 18, 20, 26, "#1a0c10") + ell(30 + i * 48, 622 + (i % 3) * 18, 15, 17, "#2a1a1c")
    b += goncharov(260, 900, 1.9, 1, arm=[(30, 64), (40, 130)], arm2=[(-8, 70), (22, 120)])
    b += b3_specs(0, 0) if False else ""
    return b


# ------------------------------------------------------------------ 308 Christmas Eve boat
def christmas_eve_boat():
    b = vgrad(0, 0, W, 900, "#080c1c", "#1a2440") + circ(1300, 120, 44, "#cfd4dc", op(.35)) + glow(1300, 120, 220, "#9aa8c8", .25)
    r = R(21)
    b += "".join(path(f"M0 {y} q{200} -{r.uniform(40,80):.0f} 400 0 t400 0 t400 0 t400 0", "#0e1a30") for y in (360, 400, 450))
    # sea wall and surf at left
    b += path("M0 330 L420 360 L520 420 L0 460 Z", "#1a1c24") + "".join(circ(r.uniform(300, 520), r.uniform(350, 440), r.uniform(18, 40), "#dfe8f4", op(.5)) for _ in range(14))
    b += glow(70, 300, 160, "#ffd56a", .5) + rect(66, 300, 8, 36, "#ffe9a8")
    b += vgrad(0, 440, W, 460, "#16284a", "#05080f")
    for _ in range(30):
        x, y = r.uniform(0, W), r.uniform(470, 880)
        b += path(f"M{x:.0f} {y:.0f} q40 -22 80 0", "none", "#9ab4d4", 4, op(f"{r.uniform(.2,.6):.2f}"))
    # the boat, tilted
    inner = ""
    for i, (dx, col) in enumerate(((-210, "#d8d8dc"), (-90, "#d8d8dc"), (40, "#d8d8dc"))):
        inner += sailor(dx, 0, 1.15, 1, coat="#3a4458", shirt="#8a6a40", trousers="#2a2e3a", sit=True, arm=[(40, 40), (70, 80)])
    inner += goncharov(210, 0, 1.2, -1, sit=True, kind="grey", arm=[(10, 60), (-40, 70)])
    inner += rect(-250, -3, 100, 6, "#000", 0, op(0))
    for dx in (-210, -90, 40):
        inner += line(dx + 20, -150, dx + 150, -20, "#8a6a3a", 7) + line(dx + 20, -150, dx - 100, -190, "#8a6a3a", 7)
    inner += path("M-330 -80 L330 -80 L260 40 L-250 40 Z", "#2a1c14") + path("M-330 -80 L330 -80 L318 -66 L-318 -66 Z", "#6a4a2a") + path("M-300 -20 L300 -20 L270 20 L-270 20 Z", "#1a100a")
    inner += lantern(300, -110, .8)
    b += g(inner, 880, 700, 1.25, 1, 'transform-origin="880 700"').replace('<g transform="translate(880 700)', '<g transform="rotate(-5 880 700) translate(880 700)')
    b += "".join(path(f"M{x} {y} q30 -40 60 0 q-30 -10 -60 0 Z", "#e8f0f8", e=op(.7)) for x, y in ((420, 760), (1300, 780), (1480, 640), (260, 640)))
    b += rain(5, 120, .35)
    return b


# ------------------------------------------------------------------ 310 great cabin of the Kemperdown
def kemperdown_great_cabin():
    b = rect(0, 0, W, 620, "#6a4a2c") + "".join(rect(0, y, W, 8, "#4a3018", 0, op(.6)) for y in range(40, 620, 90)) + rect(0, 620, W, 280, "#3a2616")
    b += "".join(rect(x, 0, 14, 620, "#4a3018", 0, op(.5)) for x in range(0, W, 200))
    for x in (260, 800, 1340):
        b += rect(x - 70, 150, 140, 190, "#3a2616", 8) + rect(x - 56, 164, 112, 162, "#9fc0d8") + rect(x - 56, 244, 112, 82, "#8aa6b8") + line(x, 164, x, 326, "#3a2616", 6) + line(x - 56, 245, x + 56, 245, "#3a2616", 6)
    b += glow(800, 120, 500, "#ffc873", .3) + lantern(800, 130, 1.0)
    seat = "#3a2616"
    men = [goncharov(340, 700, 1.25, 1, sit=True, seat=seat, arm=[(20, 70), (70, 130)]),
           baron(640, 700, 1.25, -1, sit=True, seat=seat, arm=[(20, 70), (-60, 120)]),
           ded(1000, 700, 1.25, 1, sit=True, seat=seat, arm=[(20, 70), (70, 120)]),
           officer(1290, 700, 1.25, -1, sit=True, seat=seat, arm=[(20, 70), (-50, 120)])]
    b += "".join(men)
    b += rect(90, 640, 1400, 24, "#efe9d4") + path("M90 660 L1490 660 L1520 900 L60 900 Z", "#e6dec8") + rect(90, 640, 1400, 6, "#fff")
    # a mountain of meat and potatoes, vegetables, bottles
    b += ell(800, 640, 190, 28, "#dfe3ea") + ell(800, 620, 150, 40, "#8a4a2a") + ell(760, 590, 90, 36, "#a85a34") + ell(850, 600, 70, 30, "#7a3a22")
    for p in range(10):
        b += circ(670 + p * 24, 640 + (p % 2) * 6, 14, "#d8b868")
    b += plate(320, 680, "#b8602c", 1.1) + plate(1250, 680, "#6a8a4a", 1.1) + plate(560, 700, "#d8b868", 1.0) + plate(1040, 700, "#b8602c", 1.0)
    for x in (470, 1170):
        b += rect(x, 560, 30, 90, "#2e5a3a", 6) + rect(x + 8, 530, 14, 34, "#2e5a3a")
    return b


# ------------------------------------------------------------------ 311 Faddeev in Portsmouth
def faddeev_portsmouth():
    b = vgrad(0, 0, W, 520, "#8a98a8", "#d0d4d0") + b3_row_houses(540, 7, ("#8a4a3a", "#a05a44", "#7a4036", "#9a6a50"), hmin=240, hmax=340, roof="#3a3038")
    b += rect(0, 540, W, 360, "#6a6a70")
    for i in range(0, 1600, 70):
        b += line(i, 540, i * 1.6 - 600, 900, "#4a4a52", 3, op(.4))
    b += b3_gaslamp(1450, 700, 1.0, False)
    # puddle
    b += ell(430, 840, 220, 22, "#a8b4c4", op(.7))
    # Faddeev: bundles
    fx, fy, fs = 560, 840, 1.75
    b += faddeev(fx, fy, fs, 1, arm=[(30, 40), (46, 84)], arm2=[(14, 40), (36, 90)])
    b += b3_box(600, 470, 150, 100) + b3_box(620, 395, 110, 78, "#a07a50") + b3_box(640, 335, 76, 62, "#c8a070")
    b += rect(612, 548, 130, 40, "#8a2a3a", 14) + line(620, 560, 735, 560, "#d8c070", 4)
    b += faddeev(fx, fy, fs, 1, arm=[(30, 40), (46, 84)], arm2=[(14, 40), (36, 90)]) if False else ""
    # an English passer-by stepping aside / the sailor
    b += englishman(1060, 830, 1.65, -1, arm=[(10, 60), (-30, 80)])
    b += englishwoman(1300, 780, 1.4, -1, dress="#4a6a5a", wide=1.5)
    b += g(path("M-6 -70 L14 -70 M-20 0 L-30 -110", "none", "#222", 3), 1250, 700, 1) if False else ""
    b += goncharov(210, 800, 1.5, 1, arm=[(26, 56), (30, 100)])
    # an umbrella dropped
    return b


# ------------------------------------------------------------------ 313 sleeping squire
def sleeping_squire():
    b = rect(0, 0, W, 620, "#a8885a") + rect(0, 620, W, 280, "#6a4a2a") + rect(0, 612, W, 10, "#4a3018")
    for x in range(0, W, 100):
        b += line(x, 0, x, 612, "#8a6a40", 3, op(.5))
    for x in range(0, W, 180):
        b += line(x, 620, x - 200 + (x - 800) * .6, 900, "#4a3018", 3, op(.5))
    b += window(1090, 110, 280, 320, ("#f4e8c0", "#fff4d8"), rain=False, curtain="#a8604a", garden=False) + rect(1090, 110, 280, 320, "#fff4d0", 0, op(.4))
    b += glow(1240, 270, 440, "#fff0b0", .35)
    # icon corner with a lamp
    b += rect(80, 100, 130, 170, "#3a2616") + rect(94, 114, 102, 142, "#c8a040") + circ(145, 160, 22, "#e4b89a") + rect(120, 184, 50, 60, "#7a2a2a") + glow(145, 300, 80, "#ffc873", .6) + circ(145, 296, 8, "#ffcf70") + line(145, 270, 145, 288, "#6a4a2a", 2)
    # grandfather clock
    b += rect(520, 130, 120, 480, "#4a2a18", 8) + rect(532, 150, 96, 90, "#f4efe2") + circ(580, 195, 36, "#f4efe2", 'stroke="#2a1a10" stroke-width="4"') + line(580, 195, 580, 168, "#111", 3) + line(580, 195, 600, 205, "#111", 3)
    b += rect(540, 270, 80, 280, "#2a1a10") + line(580, 280, 580, 480, "#c8a040", 4) + circ(580, 490, 22, "#d9b24c")
    # the bed with three featherbeds
    b += rect(700, 470, 620, 250, "#5a3a22", 8) + rect(690, 330, 30, 400, "#4a2a18")
    for k, (yy, c) in enumerate(((470, "#e6d8c0"), (440, "#d8c8a8"), (410, "#c84a4a"))):
        b += path(f"M720 {yy+60} Q760 {yy-10} 900 {yy} Q1100 {yy-20} 1310 {yy+30} L1310 {yy+90} L720 {yy+110} Z", c)
        b += path(f"M720 {yy+60} Q760 {yy-10} 900 {yy} Q1100 {yy-20} 1310 {yy+30}", "none", "#00000030", 3)
    b += path("M760 380 Q850 340 940 380 L920 450 Q840 470 770 440 Z", "#f4efe8")
    b += ell(850, 392, 56, 44, "#e4b89a") + path("M800 372 q50 -34 100 -2 q-10 16 -50 6 q-30 6 -50 -4 Z", "#5a3a24") + path("M790 400 q10 -4 22 0", "none", "#3a2418", 3) + path("M850 410 q20 6 40 -2", "none", "#3a2418", 3)
    b += path("M830 380 q-40 -20 -64 20 q20 40 70 20 Z", "#d84a4a", e=op(0)) + ell(806, 394, 8, 5, "#000", op(.0))
    # blanket pulled over, a flat mound
    b += path("M740 470 Q800 420 900 440 Q1060 420 1300 470 L1300 500 L740 500 Z", "#d8c8a8", e=op(.6))
    # flies
    for x, y in ((830, 384), (868, 400), (880, 380), (900, 430), (740, 360), (1020, 340)):
        b += circ(x, y, 4, "#111") + ell(x - 4, y - 4, 4, 2, "#ccc", op(.7)) + ell(x + 4, y - 4, 4, 2, "#ccc", op(.7))
    b += path("M1000 300 q30 -30 60 0 q-30 30 -60 0", "none", "#555", 1.5, op(.5)) + path("M700 330 q40 -40 70 10", "none", "#555", 1.5, op(.5))
    # sunbeam on the floor, a chair with clothes, slippers
    b += path("M1090 430 L1380 430 L1500 900 L1020 900 Z", "#ffe9a0", e=op(.18)) + rect(1380, 480, 100, 14, "#4a2a18") + rect(1390, 494, 12, 130, "#4a2a18") + rect(1460, 494, 12, 130, "#4a2a18")
    b += path("M1390 470 q40 -30 80 0 l0 20 l-80 0 Z", "#2a3a6a") + ell(1240, 780, 34, 12, "#6a2a2a") + ell(1300, 790, 34, 12, "#6a2a2a")
    return b


# ------------------------------------------------------------------ 314 the abacus
def abacus_steward():
    b = rect(0, 0, W, 620, "#b89a68") + rect(0, 620, W, 280, "#6a4a2a") + rect(0, 612, W, 10, "#4a3018")
    for x in range(0, W, 120):
        b += line(x, 0, x, 612, "#a08658", 3, op(.5))
    b += window(130, 120, 300, 300, ("#c8d0d4", "#e6e2d4"), rain=False, curtain=None, garden=True, seed=12)
    b += rect(520, 100, 120, 160, "#3a2616") + rect(532, 112, 96, 136, "#c8a040") + circ(580, 150, 20, "#e4b89a") + rect(558, 172, 46, 56, "#6a2a2a") + glow(580, 280, 80, "#ffc873", .5) + circ(580, 278, 7, "#ffcf70")
    b += rect(1130, 140, 330, 200, "#4a3a2a") + rect(1140, 150, 310, 180, "#8aa070") + line(1140, 240, 1450, 240, "#4a3a2a", 4)
    b += glow(800, 430, 600, "#fff0b0", .25)
    # table
    b += rect(780, 540, 640, 20, "#5a3a22") + rect(800, 560, 22, 160, "#4a2a18") + rect(1380, 560, 22, 160, "#4a2a18") + rect(800, 540, 640, 6, "#8a6a40")
    # abacus on table
    ab = rect(0, 0, 220, 130, "#3a2616") + rect(10, 10, 200, 110, "#c8a868")
    for i in range(6):
        ab += line(14, 24 + i * 18, 206, 24 + i * 18, "#4a3018", 2)
        for j in range(4):
            ab += ell(30 + (i * 29 + j * 31) % 140, 24 + i * 18, 11, 8, "#2a1a10" if (i + j) % 2 else "#6a2a2a")
    b += g(ab, 920, 410, 1.0) if False else g(path("M0 0 L240 0 L254 -40 L14 -40 Z", "#3a2616") + ab, 910, 460, .8) if False else ""
    b += g(rect(0, 0, 200, 110, "#3a2616", 4) + rect(8, 8, 184, 94, "#c8a868") + "".join(line(10, 22 + i * 16, 190, 22 + i * 16, "#4a3018", 2) + "".join(ell(26 + (i * 29 + j * 37) % 150, 22 + i * 16, 10, 7, "#2a1a10" if (i + j) % 2 else "#7a2a2a") for j in range(4)) for i in range(5)), 930, 440, 1.0)
    b += rect(1130, 520, 110, 20, "#e8e0cc", 3) + rect(1140, 505, 8, 20, "#222")
    # the master: seated, dressing gown, specs pushed up
    b += man(1250, 740, 1.5, -1, coat="#6a3a3a", trousers="#2a2a34", hair="#a8a29a", style="short", sit=True, seat="#4a2a18", moust="#a8a29a", arm=[(30, 60), (-70, 90)], arm2=[(-4, 60), (-50, 110)])
    # specs on the forehead
    b += g(circ(-8, 0, 12, "none", 'stroke="#222" stroke-width="3"') + circ(16, 0, 12, "none", 'stroke="#222" stroke-width="3"') + line(4, 0, 4, 0, "#222", 3), 1218, 330, 1.5)
    # Prokhor, the steward: standing with one leg out, hands behind
    b += man(420, 800, 1.55, 1, coat="#5a4630", trousers="#2a2420", hair="#3a2a1c", style="short", beard=("#3a2a1c", 56), shirt="#a8403a", arm=[(-6, 70), (-24, 120)], arm2=[(-8, 62), (-26, 114)])
    # cap in hand? boots outlined
    b += ell(500, 805, 38, 10, "#17121a", op(.6))
    return b


# ------------------------------------------------------------------ 315 guests arrive
def guests_arrive():
    b = sky_day("#8ab0d0", "#f0e8d4", 560) + cloud(260, 110, 1.4, "#fff", .8) + cloud(1300, 150, 1.2, "#fff", .7)
    b += hill(520, "#8a9a68", 2, 14) + rect(0, 560, W, 340, "#a89a70") + tufts(3, 580, 880, 50, "#7a8a58")
    b += tree(120, 620, 420, seed=5) + tree(1500, 620, 380, seed=7) + house(800, 600, 1.25, "#e8d8a8", "#4a6a4a")
    b += path("M600 900 L760 600 L840 600 L1000 900 Z", "#c8b888", e=op(.5))
    # carriage on left, horses
    car = rect(0, -190, 280, 120, "#2a4a3a", 12) + rect(20, -280, 240, 100, "#2a4a3a", 12) + rect(40, -260, 90, 60, "#e4d8b0") + rect(150, -260, 90, 60, "#e4d8b0") + b3_wheel(60, -40, 52, "#1a1210") + b3_wheel(230, -40, 52, "#1a1210") + rect(-20, -150, 40, 10, "#1a1210")
    b += g(car, 80, 820, 1.2) + g(horse(0, 0, .8, -1, "#6a3a24"), 520, 800, 1) if False else g(car, 80, 770, 1.1) + g(horse(0, 0, .7, 1, "#6a3a24"), 520, 760, 1)
    # the host with open arms
    b += man(800, 800, 1.6, 1, coat="#7a5a3a", trousers="#2a2a34", hair="#8a7a6a", style="short", moust="#8a7a6a", arm=[(60, 30), (100, 0)], arm2=[(50, 30), (80, -30)])
    # guests
    b += man(1060, 780, 1.55, -1, coat="#3a4a6a", trousers="#2a2a34", hair="#4a3a2a", style="short", moust="#4a3a2a", beard=("#4a3a2a", 40), arm=[(60, 30), (96, 0)], arm2=[(40, 40), (70, -10)])
    b += woman(1250, 780, 1.45, -1, dress="#6a3a5a", hair="#5a3a24", arm=[(20, 50), (-10, 90)])
    b += child(1360, 810, 1.9, -1, col="#4a7a9a", hair="#c8a068") + child(1440, 820, 1.7, -1, col="#a8484a", hair="#6a4a2a")
    b += woman(1500, 800, 1.35, -1, dress="#7a7a8a", hair="#3a2a20", style="scarf")
    b += man(380, 840, 1.45, 1, coat="#1a1a22", trousers="#1a1a22", hair="#c8c0b0", style="short", arm=[(20, 50), (40, 90)])
    b += man(640, 880, 1.35, 1, coat="#7a2a2a", trousers="#2a2a34", hair="#3a2a1c", style="short", arm=[(30, 40), (50, 80)])
    b += g(b3_box(0, 0, 90, 60, "#8a5a3a") + b3_box(100, 10, 70, 50, "#a8803a"), 280, 880, 1.2)
    return b


# ------------------------------------------------------------------ 316 the poor at the gate
def beggars_gate():
    b = vgrad(0, 0, W, 560, "#3a4a7a", "#c8908a", "#f4c890") + hill(530, "#d8dce4", 3, 10) + rect(0, 540, W, 360, "#e4e8f0") + vgrad(0, 540, W, 360, "#dce2ee", "#aab4cc")
    b += tree(1400, 620, 360, trunk="#2a1c14", leaf=("#aab0c0", "#bcc2d0", "#98a0b4"), seed=2) + tree(180, 620, 330, trunk="#2a1c14", leaf=("#aab0c0", "#bcc2d0", "#98a0b4"), seed=6)
    b += house(800, 560, 1.15, "#e8d8a8", "#5a6a5a", lit=True) + glow(800, 500, 360, "#ffc873", .3)
    # fence and gate
    b += rect(0, 590, W, 14, "#3a2a1e") + "".join(rect(x, 560, 12, 70, "#4a3624") for x in range(0, W, 46))
    b += rect(520, 480, 30, 200, "#6a5a48") + rect(1050, 480, 30, 200, "#6a5a48") + rect(512, 470, 46, 14, "#8a7a64") + rect(1042, 470, 46, 14, "#8a7a64")
    b += path("M0 900 L0 790 Q800 680 1600 790 L1600 900 Z", "#cfd6e4", e=op(.5))
    shapes = [
        (180, 800, 1.45, 1, dict(coat="#5a4a3a", hair="#bcb8b0", style="short", beard=("#bcb8b0", 70), arm=[(10, 60), (20, 120)])),
        (460, 790, 1.4, 1, dict(coat="#6a5a46", hair="#6a4a30", style="short", moust="#6a4a30", arm=[(20, 70), (50, 100)])),
        (1180, 790, 1.4, -1, dict(coat="#4a4a40", hair="#8a8478", style="short", beard=("#8a8478", 50), arm=[(20, 70), (40, 110)])),
        (1470, 800, 1.5, -1, dict(coat="#5a3a3a", hair="#4a3424", style="short", moust="#4a3424", arm=[(10, 64), (24, 110)])),
    ]
    for x, y, s, f, k in shapes:
        b += man(x, y, s, f, trousers="#2e2a28", **k)
    # staffs
    for x, y, s in ((210, 800, 1.45), (1150, 790, 1.4)):
        b += line(x + 36 * s, y - 330 * s, x + 30 * s, y, "#5a3a22", 7)
    # a crutch
    b += line(436, 480, 480, 790, "#5a3a22", 7) + line(436, 480, 462, 480, "#5a3a22", 7)
    b += woman(320, 820, 1.4, 1, dress="#6a4a3a", hair="#5a3a24", style="scarf", arm=[(14, 60), (30, 100)]) + child(375, 840, 1.9, 1, col="#8a6a4a", hair="#c8a068")
    b += woman(1330, 800, 1.4, -1, dress="#4a5a6a", hair="#3a2a20", style="scarf") + child(1280, 826, 1.8, -1, col="#7a4a4a", hair="#8a6a40")
    b += woman(1040, 820, 1.35, -1, dress="#5a4a3a", hair="#4a3424", style="scarf", arm=[(20, 50), (46, 70)])
    b += woman(630, 830, 1.35, 1, dress="#6a5a46", hair="#4a3424", style="scarf", arm=[(16, 56), (30, 90)])
    b += lantern(800, 640, .8) if False else ""
    b += "".join(circ(x, y, 3, "#fff", op(.6)) for x, y in ((100, 100), (400, 200), (900, 150), (1300, 80), (600, 60)))
    return b


# ------------------------------------------------------------------ 318 the squall
def squall_deck():
    b = vgrad(0, 0, W, 520, "#2a3040", "#6a7684") + path("M0 200 Q300 120 700 220 T1600 160 L1600 0 L0 0 Z", "#161a26", e=op(.7))
    b += deck(470, "#6a5238", ("#3a4a5a", "#1c2a3a"))
    # the mast with ropes and a straining sail
    b += rect(740, 0, 56, 650, "#2e1e12") + rect(750, 0, 10, 650, "#4a3220") + path("M780 0 L1260 120 L1240 380 L780 330 Z", "#c8c0a8", e=op(.85)) + path("M780 0 Q1180 100 1260 120", "none", "#6a6048", 4)
    b += "".join(line(768, 100 + i * 36, 768 + (i - 3) * 160 + 400, 640 + i * 6, "#2e2418", 2, op(.6)) for i in range(6))
    for x in (160, 1380):
        b += line(x, 330, 768, 40, "#2e2418", 3, op(.6))
    # whitecap waves in the gap
    b += "".join(path(f"M{x} 450 q30 -24 60 0", "none", "#e8f0f8", 3, op(.7)) for x in range(40, 1600, 130))
    # sailors hauling a rope, leaning
    def lean(inner, x, y, ang):
        return f'<g transform="rotate({ang} {x} {y})">{inner}</g>'
    b += lean(sailor(300, 820, 1.4, 1, arm=[(50, 40), (90, 70)], arm2=[(40, 50), (80, 60)]), 300, 820, -7)
    b += lean(sailor(470, 800, 1.35, 1, arm=[(50, 40), (90, 70)], arm2=[(40, 50), (80, 60)]), 470, 800, -7)
    b += lean(sailor(1130, 770, 1.15, -1, arm=[(50, 20), (60, -40)], arm2=[(40, 30), (50, -20)]), 1130, 770, 6)
    b += lean(sailor(1340, 790, 1.2, -1, arm=[(50, 30), (80, 0)], arm2=[(40, 40), (70, 20)]), 1340, 790, 6)
    b += line(360, 680, 700, 700, "#8a6a40", 8) + line(380, 600, 900, 720, "#8a6a40", 6, op(.0))
    b += lean(unkovsky(930, 850, 1.55, -1, arm=[(30, 50), (-10, 80)]), 930, 850, 4)
    b += lean(goncharov(660, 880, 1.55, 1, kind="grey", arm=[(20, 60), (80, 70)], arm2=[(30, 40), (90, 50)]), 660, 880, -4)
    b += line(560, 650, 800, 640, "#6a4a2a", 10)
    b += rain(8, 260, .55) + rect(0, 0, W, 900, "#1a2030", 0, op(.18))
    return b


# ------------------------------------------------------------------ the lists
_PLAN = [
    ("I", 77, "301_london_shop_windows", london_shop_windows),
    ("I", 79, "302_london_crowd", london_crowd),
    ("I", 81, "303_westminster_thames_dusk", _h("westminster_thames_dusk")),
    ("I", 82, "304_english_counting_house", london_counting_house),
    ("I", 84, "305_hyde_park_ladies", hyde_park_ladies),
    ("I", 86, "306_theatre_box", theatre_box),
    ("I", 88, "307_hulk_kemperdown", _h("hulk_kemperdown")),
    ("I", 89, "308_christmas_eve_boat", christmas_eve_boat),
    ("I", 90, "309_spithead_night_lights", _h("spithead_night_lights")),
    ("I", 92, "310_kemperdown_great_cabin", kemperdown_great_cabin),
    ("I", 95, "311_faddeev_portsmouth", faddeev_portsmouth),
    ("I", 99, "312_english_morning_room", _h("english_morning_room")),
    ("I", 101, "313_sleeping_squire", sleeping_squire),
    ("I", 102, "314_abacus_steward", abacus_steward),
    ("I", 125, "315_guests_arrive", guests_arrive),
    ("I", 130, "316_beggars_gate", beggars_gate),
    ("I", 132, "317_manor_snow_evening", _h("manor_snow_evening")),
    ("I", 134, "318_squall_deck", squall_deck),
    ("I", 137, "319_channel_morning", _h("channel_morning")),
]
SCENES_3 = _PLAN
PART_ART_3 = {}
FIGURES_3 = [
    {"part": "I", "after": 80, "art": "302_london_crowd", "caption": "A London street: the omnibus, the policeman and a well-dressed crowd", "caption_ru": "Лондонская улица: омнибус, полисмен и нарядная толпа"},
    {"part": "I", "after": 91, "art": "308_christmas_eve_boat", "caption": "Christmas Eve: a boat in the dark off Portsmouth", "caption_ru": "Сочельник: шлюпка в темноте у Портсмута"},
    {"part": "I", "after": 112, "art": "314_abacus_steward", "caption": "The squire and the steward Prokhor with the abacus", "caption_ru": "Барин и приказчик Прохор со счётами"},
    {"part": "I", "after": 133, "art": "318_squall_deck", "caption": "A squall in the Channel", "caption_ru": "Шквал в Канале"},
]

#!/usr/bin/env python3
"""The Gambler, artist 5: pictures 117-137 (Paris, Homburg, Baden, the end)."""
from gam_lib import *
import math


# ---------------------------------------------------------------- local helpers
def hp(x, y, s, flip, dx, dy, kind="m", tall=1.0, sit=False):
    """World position of a point (dx, dy from the shoulder) of a person drawn with the given scale."""
    if kind == "m":
        sh = (-100 if sit else -140 * tall) - 122 * tall
    else:
        sh = (-108 if sit else -140) - 112
    return x + flip * s * dx, y + s * (sh + dy)


def headpos(x, y, s, flip, kind="m", tall=1.0, sit=False):
    if kind == "m":
        sh = (-100 if sit else -140 * tall) - 122 * tall
        return x + flip * s * 6, y + s * (sh - 40)
    sh = (-108 if sit else -140) - 112
    return x + flip * s * 5, y + s * (sh - 38)


def tophat(x, y, s=1.0, flip=1, col="#17141a"):
    """x, y: head centre of a person (use headpos)."""
    b = ell(0, -22, 40, 8, col) + rect(-26, -74, 52, 54, col, 4) + rect(-26, -40, 52, 8, "#3a3440")
    return g(b, x, y, s, flip)


def bonnet(x, y, s=1.0, flip=1, col="#e8dcc8", ribbon="#b3243a"):
    b = path("M-30 -6 C-34 -50 18 -58 34 -20 C22 -14 8 -22 -2 -10 Z", col) + path("M-30 -6 C-26 14 -10 14 4 4", "none", ribbon, 7) + circ(-6, -42, 8, ribbon)
    return g(b, x, y, s, flip)


def letter(x, y, rot=-10, s=1.0):
    return g(rect(-22, -14, 44, 28, "#f4efe2", 2) + line(-14, -4, 14, -4, "#9a9484", 2) + line(-14, 4, 8, 4, "#9a9484", 2), x, y, s, 1, f'transform="rotate({rot})"') if False else \
        f'<g transform="translate({x:.0f} {y:.0f}) rotate({rot}) scale({s})">' + rect(-22, -14, 44, 28, "#f4efe2", 2) + line(-14, -4, 14, -4, "#9a9484", 2) + line(-14, 4, 8, 4, "#9a9484", 2) + '</g>'


def hanky(x, y, s=1.0):
    return f'<g transform="translate({x:.0f} {y:.0f}) scale({s})">' + path("M-14 -8 C-4 -18 14 -14 16 -2 C10 8 -6 14 -16 6 Z", "#fbf8f0") + path("M-10 -2 L10 -2", "none", "#d8d2c4", 2) + '</g>'


def sofa(x, y, w=620, col="#6a2a40", flip=1):
    """(x, y) = floor under the middle; seat top at y-90."""
    b = rect(-w / 2, -210, w, 120, col, 24) + rect(-w / 2 - 26, -150, 56, 150, col, 22) + rect(w / 2 - 30, -150, 56, 150, col, 22)
    b += rect(-w / 2 + 20, -108, w - 40, 56, "#00000022" if False else col, 14) + rect(-w / 2 + 20, -108, w - 40, 14, "#ffffff22", 6)
    b += "".join(circ(k, -170, 5, GOLD) for k in range(int(-w / 2 + 50), int(w / 2 - 30), 70))
    b += rect(-w / 2 + 6, -30, 20, 30, "#3a2414") + rect(w / 2 - 26, -30, 20, 30, "#3a2414")
    return g(b, x, y, 1.0, flip)


def lying(fn, x, y, s=1.0, **k):
    """A person (function from gam_lib) lying on his back, head to the left, feet at (x, y); the body's axis is y-40*s above."""
    return f'<g transform="translate({x:.0f} {y:.0f}) rotate(-90)">' + fn(0, 0, s, 1, **k) + '</g>'


def trunk(x, y, w=240, h=100, col="#6a4a2c"):
    b = rect(-w / 2, -h, w, h, col, 8) + rect(-w / 2, -h * .62, w, 8, "#3a2a1c") + rect(-w / 2 + 28, -h, 12, h, "#3a2a1c") + rect(w / 2 - 40, -h, 12, h, "#3a2a1c")
    b += rect(-14, -h * .7, 28, 22, "#c8a050", 3) + rect(-w / 2, -h, w, 12, "#ffffff22", 6)
    return g(b, x, y)


def bag(x, y, s=1.0, col="#7a5030"):
    return g(path("M-34 -12 C-30 -30 30 -30 34 -12", "none", "#3a2414", 6) + rect(-44, -14, 88, 54, col, 10) + rect(-44, 10, 88, 6, "#3a2414") + circ(0, 2, 5, "#c8a050"), x, y, s)


def bouquet(x, y, s=1.0):
    b = path("M-6 0 L-34 -50 L34 -50 L6 0 Z", "#f1ece0") + "".join(path(f"M0 -48 L{dx} {-120 - abs(dx) * .3:.0f}", "none", "#3a6a3a", 5) for dx in (-50, -20, 20, 50))
    for dx, dy, r, c in ((-44, -128, 30, "#d8506a"), (6, -150, 34, "#f4a8b8"), (46, -124, 30, "#f1ece0"), (-14, -104, 28, "#c8283a"), (30, -96, 26, "#f4d0a8"), (-60, -92, 22, "#f4a8b8"), (62, -92, 22, "#d8506a")):
        b += circ(dx, dy, r, c) + circ(dx, dy, r * .45, "#00000018")
    return g(b, x, y, s)


def leaves(seed, n=60, y0=620, y1=880, x0=0, x1=W, cols=("#c8982c", "#d8b040", "#9a6a2a", "#b8481e")):
    r = R(seed)
    return "".join(ell(r.uniform(x0, x1), r.uniform(y0, y1), r.uniform(8, 15), r.uniform(4, 7), r.choice(cols), f'transform="rotate({r.uniform(-60, 60):.0f})"' if False else op(f"{r.uniform(.6, 1):.2f}")) for _ in range(n))


def falling(seed, n=22, cols=("#c8982c", "#d8b040", "#b8481e")):
    r = R(seed)
    out = ""
    for _ in range(n):
        x, y = r.uniform(0, W), r.uniform(60, 700)
        out += f'<g transform="translate({x:.0f} {y:.0f}) rotate({r.uniform(0, 180):.0f})">' + ell(0, 0, 11, 5, r.choice(cols)) + '</g>'
    return out


def pine(x, base, h, col="#24402e"):
    b = rect(x - 6, base - h * .15, 12, h * .15, "#3a2a1c")
    for i in range(4):
        w = h * (.34 - i * .06)
        yy = base - h * .12 - i * h * .22
        b += path(f"M{x-w:.0f} {yy:.0f} L{x:.0f} {yy-h*.34:.0f} L{x+w:.0f} {yy:.0f} Z", col)
    return b


def kursaal(x, y, s=1.0, night=True, w=900):
    """The Kursaal building seen from outside: a long classical front with columns, lit windows. (x, y) = ground under the middle."""
    lit = "#ffd27a" if night else "#6a7a96"
    b = rect(-w / 2, -250, w, 250, "#cfc4a8") + rect(-w / 2 - 20, -262, w + 40, 18, "#a89e84") + path(f"M{-w*.22:.0f} -262 L0 -360 L{w*.22:.0f} -262 Z", "#bdb298") + path(f"M{-w*.17:.0f} -272 L0 -338 L{w*.17:.0f} -272 Z", "#a8987a")
    for k in range(-4, 5):
        b += rect(k * w / 10 - 18, -200, 36, 110, lit) + path(f"M{k*w/10-18:.0f} -200 A18 18 0 0 1 {k*w/10+18:.0f} -200 Z", lit) + line(k * w / 10, -218, k * w / 10, -90, "#8a7a5a", 3)
    for k in range(-3, 4):
        b += rect(k * w * .125 - 12, -250, 24, 250, "#ece3cc") if abs(k) <= 1 else ""
    b += rect(-w * .14, -110, w * .28, 110, "#3a2a1c") + rect(-w * .12, -100, w * .24, 100, "#ffd890") + rect(-w / 2 - 20, -8, w + 40, 8, "#a89e84")
    pre = glow(0, -140, w * .6, "#ffc873", .45) if night else ""
    return g(pre + b, x, y, s)


def cobbles(y0, col="#6a6458", dark="#3e3a34", seed=2):
    r = R(seed)
    b = vgrad(0, y0, W, H - y0, col, dark)
    for k in range(70):
        yy = r.uniform(y0 + 6, H - 6)
        sc = (yy - y0) / (H - y0)
        b += ell(r.uniform(0, W), yy, 18 + 30 * sc, 4 + 7 * sc, "#00000022" if k % 2 else "#ffffff12")
    return b


def stool(x, y, w=110, h=50, col="#5a3a2a"):
    return rect(x - w / 2, y - h, w, 14, col, 5) + rect(x - w / 2 + 8, y - h + 10, 10, h - 10, col) + rect(x + w / 2 - 18, y - h + 10, 10, h - 10, col)


def haussmann(y0=0, h=600, col="#d8ccb0", seed=1, lit=False, x0=0, x1=W):
    """A Paris building front: rows of tall windows with iron balconies, a mansard roof."""
    b = rect(x0, y0, x1 - x0, h, col) + rect(x0, y0, x1 - x0, 22, "#9aa0ac") + rect(x0, y0 + 22, x1 - x0, 12, "#b8ad94")
    for r_ in range(3):
        yy = y0 + 70 + r_ * 150
        b += rect(x0, yy + 116, x1 - x0, 8, "#b8ad94")
        for xx in range(int(x0) + 60, int(x1) - 60, 150):
            b += rect(xx, yy, 70, 110, "#ffd890" if (lit and (xx // 150 + r_) % 2) else "#4a566a", 3) + rect(xx - 8, yy - 10, 86, 10, "#a89e84") + line(xx + 35, yy, xx + 35, yy + 110, col, 4)
            b += rect(xx - 10, yy + 94, 90, 6, "#2a2a30") + "".join(line(xx - 6 + k * 14, yy + 94, xx - 6 + k * 14, yy + 116, "#2a2a30", 3) for k in range(7))
    return b


def shop_front(x, y, w, h, awn="#8a2a30", glow_col="#ffd890", items=True):
    b = rect(x, y, w, h, "#2a2024") + rect(x + 12, y + 30, w - 24, h - 42, glow_col) + path(f"M{x-8} {y} L{x+w+8} {y} L{x+w} {y+34} L{x} {y+34} Z", awn)
    b += "".join(rect(x + 8 + k * (w - 16) / 10, y, (w - 16) / 20, 34, "#f1ece0", 0, op(.5)) for k in range(0, 10, 2))
    if items:
        for k in range(4):
            b += rect(x + 30 + k * (w - 60) / 4, y + h - 90, 40, 54, ["#b3243a", "#3a5a8a", "#4a7a4a", "#8a5a3a"][k], 4) + circ(x + 50 + k * (w - 60) / 4, y + h - 100, 12, "#f4d0b0")
    return glow(x + w / 2, y + h / 2, w * .8, "#ffc873", .25) + b


# ================================================================ 117
@pic("117_astley_study")
def p117():
    b = hotel_room(wall_col="#8a8460", stripe="#7c7656", night=False, lit=False, rugcol="#5a3a2c", curtain="#4a5a6a")
    b += glow(1240, 300, 560, "#fff4d0", .35)
    b += trunk(1300, 780, 250, 110) + line(1120, 780, 1480, 780, "#00000030", 10)
    b += rect(190, 460, 120, 12, "#3a251c") + rect(210, 472, 14, 180, "#3a251c") + rect(276, 472, 14, 180, "#3a251c") + rect(200, 640, 100, 12, "#3a251c")
    b += table(700, 590, 280, 190, "#7a6a54") + letter(670, 584, 4, 1.0) + rect(740, 570, 30, 18, "#f4efe2", 2)
    b += ell(700, 770, 70, 12, "#00000030")
    b += astley(420, 770, 1.45, 1, sit=True, seat="#5a3a2a", arm=[(30, 80), (80, 50)], arm2=[(10, 70), (60, 94)])
    hx, hy = hp(420, 770, 1.45, 1, 80, 50, "m", 1.1, True)
    b += letter(hx + 10, hy - 10, -14, 1.2)
    b += alexei(1010, 780, 1.35, -1, arm=[(30, 90), (40, 130)])
    b += glow(900, 700, 300, "#fff4d0", .12)
    return b


# ================================================================ 119
@pic("119_blanche_in_bed")
def p119():
    b = wall("#b898a0", "#a8808c", "#4a2a2c", 640)
    b += window(1180, 110, 260, 330, ("#e8c8c0", "#f8e8d0"), rain=False, curtain="#a05060", garden=True)
    b += frame(150, 130, 180, 140, "#6a5a6a") + frame(1000, 170, 120, 100, "#5a4a5a")
    b += rug(760, 800, 760, "#7a4050")
    # the door with Madame
    b += rect(1480, 220, 100, 440, "#4a2e1c", 4) + rect(1492, 232, 76, 416, "#7a4a30", 3)
    b += glow(1380, 440, 420, "#ffd8a0", .2)
    # the bed
    b += rect(150, 280, 40, 440, "#4a2a1c", 8) + circ(170, 270, 22, "#c8a050") + rect(180, 540, 800, 130, "#5a3a2a", 6) + rect(980, 600, 30, 100, "#4a2a1c", 6)
    b += rect(190, 470, 230, 90, "#f4eef0", 30) + rect(230, 440, 200, 80, "#f8f2f4", 30)
    b += blanche(520, 640, 1.38, 1, sit=True, arm=[(30, 50), (70, 20)], arm2=[(20, 70), (40, 100)], tilt=-6)
    # pink satin quilt with folds
    b += path("M300 640 C340 540 480 520 640 540 C780 520 900 520 990 560 L1000 690 L290 690 Z", "#e88aa8")
    b += path("M360 600 C500 560 700 580 990 600 L990 640 C760 610 520 630 360 650 Z", "#f4b0c4", e=op(.8))
    b += "".join(path(f"M{x} 560 C{x+30} 610 {x-20} 650 {x+10} 690", "none", "#c8607e", 5, op(.6)) for x in (460, 600, 760, 900))
    b += rect(300, 680, 700, 20, "#f4eef0", 4)
    # the foot out of the quilt
    b += path("M980 580 L1070 570", "none", "#f2c8b0", 26) + ell(1090, 568, 18, 11, "#f2c8b0") + path("M980 580 L1020 576", "none", "#fff4f0", 28)
    # Alexei on a low stool putting on the stocking
    b += stool(1180, 790, 120, 70, "#6a4a2a")
    b += alexei(1180, 790, 1.35, -1, sit=True, arm=[(-10, 90), (-60, 130)], arm2=[(0, 100), (-30, 140)], tilt=8) if False else alexei(1190, 790 + 34, 1.35, -1, sit=True, arm=[(50, 30), (78, 45)], arm2=[(40, 60), (70, 62)], tilt=10)
    b += mme_cominges(1480, 700, .95, -1)
    b += lamp(1290, 360, .6, "#e88aa8", True) if False else ""
    b += glow(700, 480, 640, "#ffd0c0", .22)
    return b


# ================================================================ 120
@pic("120_train_family_carriage")
def p120():
    b = rect(0, 0, W, H, "#6a4a30") + "".join(rect(x, 0, 60, 700, "#5a3a24" if (x // 60) % 2 else "#6e4e34") for x in range(0, W, 60))
    # window with countryside (centre)
    wx, wy, ww, wh = 520, 170, 560, 360
    b += rect(wx - 22, wy - 22, ww + 44, wh + 44, "#2a1a10", 6) + vgrad(wx, wy, ww, wh, "#8ab8e0", "#f0e4c8")
    b += hill(wy + 250, "#8aa86a", 3, 14, W, wy + wh).replace("<path", "<path clip-path='url(#cw)'") if False else ""
    cl = f'<clipPath id="cw"><rect x="{wx}" y="{wy}" width="{ww}" height="{wh}"/></clipPath>'
    inner = hill(wy + 210, "#9ab8a4", 5, 18, W, wy + wh) + hill(wy + 260, "#7a9a58", 8, 20, W, wy + wh) + rect(wx, wy + 300, ww, 80, "#5a8a44")
    inner += "".join(rect(wx + 60 + k * 120, wy + 270, 6, 46, "#3a2a1c") + line(wx + 40 + k * 120, wy + 276, wx + 100 + k * 120, wy + 276, "#3a2a1c", 3) for k in range(5))
    inner += ell(wx + 140, wy + 90, 80, 24, "#fffaf0", op(.8)) + ell(wx + 400, wy + 120, 100, 26, "#fffaf0", op(.7)) + "".join(path(f"M{wx+30+k*60} {wy+360} q{-8} -30 {-4} -60", "none", "#2f5a2a", 5) for k in range(0, 9, 2))
    b += cl + f'<g clip-path="url(#cw)">{inner}</g>' + line(wx + ww / 2, wy, wx + ww / 2, wy + wh, "#2a1a10", 12) + rect(wx - 30, wy + wh + 14, ww + 60, 16, "#3a2414", 4)
    b += rect(wx - 26, wy - 36, ww + 52, 12, GOLD, 4) + path(f"M{wx-26} {wy-26} L{wx+60} {wy-26} L{wx} {wy+wh*.7:.0f} L{wx-26} {wy+wh*.7:.0f} Z", "#8a2a3a") + path(f"M{wx+ww+26} {wy-26} L{wx+ww-60} {wy-26} L{wx+ww} {wy+wh*.7:.0f} L{wx+ww+26} {wy+wh*.7:.0f} Z", "#8a2a3a")
    # luggage racks and trunks overhead
    for rx in (40, 1100):
        b += rect(rx, 190, 460, 12, "#c8a050", 4) + "".join(line(rx + k * 110, 190, rx + k * 110 - 20, 240, "#c8a050", 5) for k in range(5)) + rect(rx, 238, 460, 6, "#c8a050")
    b += trunk(180, 190, 220, 120, "#5a3a2a") + trunk(420, 190, 150, 90, "#7a5a3a") + bag(1230, 190, 1.1, "#5a3a2a") + trunk(1400, 190, 200, 100, "#6a4a2c") + hanky(0, 0) * 0
    # floor and benches
    b += rect(0, 700, W, 200, "#3a2418") + rect(0, 696, W, 8, "#2a1810")
    b += rect(60, 560, 680, 40, "#8a2a3a", 14) + rect(40, 330, 60, 270, "#8a2a3a", 20) + rect(60, 600, 680, 100, "#4a2a1c")
    b += rect(940, 560, 600, 40, "#8a2a3a", 14) + rect(1500, 330, 60, 270, "#8a2a3a", 20) + rect(940, 600, 600, 100, "#4a2a1c")
    b += glow(800, 360, 700, "#fff0c0", .22)
    b += mme_cominges(210, 690, 1.3, 1, sit=True, arm=[(20, 70), (60, 60)]) + blanche(500, 690, 1.35, 1, sit=True, tilt=-10, arm=[(30, 60), (60, 90)], arm2=[(0, 60), (-10, 100)])
    hx, hy = headpos(500, 690, 1.35, 1, "w", sit=True)
    b += hanky(hx + 60, hy + 20, 1.0) + path(f"M{hx+16} {hy+22} q10 14 30 4", "none", "#8a1c2a", 6)
    b += alexei(1280, 690, 1.35, -1, sit=True, tilt=0, arm=[(10, 100), (-30, 130)], arm2=[(0, 100), (-20, 130)])
    return b


# ================================================================ 121
@pic("121_paris_apartment")
def p121():
    b = rect(0, 0, W, 620, "#d8c8a4") + "".join(rect(x, 40, 90, 560, "#c8b690", 3) + rect(x + 14, 54, 62, 532, "none", 0, f'stroke="{GOLD}" stroke-width="3" opacity=".6"') for x in range(30, W, 200))
    b += rect(0, 560, W, 70, "#00000028") + rect(0, 620, W, 280, "#5a3a2a") + vgrad(0, 620, W, 280, "#7a4a30", "#2a1a12")
    b += "".join(line(800 + (x - 800) * .5, 640, x, H, "#000", 3, op(.2)) for x in range(-600, 2300, 150))
    b += rug(800, 800, 820, "#8a2a40")
    # gilt mirror and picture
    b += rect(560, 100, 220, 340, GOLD, 40) + rect(578, 118, 184, 304, "#b8d0d8", 30) + path("M590 400 L700 130 L740 130 L630 410 Z", "#ffffff40") + frame(930, 140, 220, 160, "#6a5a4a")
    b += window(1330, 90, 200, 360, ("#aebcc8", "#e8e4d8"), rain=False, curtain="#8a2a40", garden=False)
    b += chandelier(300, 170, .8)
    # sofa and Alexei lying
    b += sofa(1000, 745, 640, "#2a5a5e")
    b += ell(930, 615, 50, 24, "#e8d8c0") + lying(alexei, 1250, 604, 1.0)
    b += rect(740, 560, 80, 90, "#8a6a30", 14) if False else ""
    b += sofa(1000, 745, 640, "#2a5a5e").replace('rect', 'rect') * 0
    # cushions in front of him
        # flower table and Blanche
    b += rect(300, 560, 220, 16, "#4a2e1c", 6) + rect(330, 576, 14, 170, "#4a2e1c") + rect(480, 576, 14, 170, "#4a2e1c") + rect(310, 740, 200, 10, "#4a2e1c", 4)
    b += g(path("M-20 0 L-34 -80 L34 -80 L20 0 Z", "#4a7a9a") + ell(0, -80, 34, 8, "#2a5a7a"), 410, 560)
    b += bouquet(410, 490, .9)
    b += blanche(180, 770, 1.45, 1, arm=[(50, 40), (110, 10)], arm2=[(30, 50), (60, 20)])
    hx, hy = hp(180, 770, 1.45, 1, 110, 10, "w")
    b += bouquet(hx + 10, hy + 20, .38)
    b += g(path("M-14 0 L-20 -50 L20 -50 L14 0 Z", "#c8a050") + circ(-10, -64, 14, "#f4a8b8") + circ(12, -70, 14, "#d8506a") + circ(2, -84, 14, "#f1ece0"), 1450, 790, 1.2)
    b += glow(800, 400, 700, "#ffd890", .2)
    return b


# ================================================================ 122
@pic("122_paris_party")
def p122():
    b = rect(0, 0, W, 620, "#7a2a3a") + "".join(rect(x, 30, 100, 570, "#8a3a48", 4) + rect(x + 10, 42, 80, 546, "none", 0, f'stroke="{GOLD}" stroke-width="3" opacity=".6"') for x in range(30, W, 170))
    b += rect(0, 590, W, 40, "#00000030") + vgrad(0, 630, W, 270, "#7a5030", "#2a1a10") + "".join(line(800 + (x - 800) * .5, 630, x, H, "#000", 3, op(.25)) for x in range(-600, 2300, 150))
    b += chandelier(350, 130, 1.1) + chandelier(1250, 130, 1.1) + chandelier(800, 90, 1.2) + glow(800, 400, 800, "#ffc873", .3)
    b += frame(120, 190, 190, 150, "#5a4a60") + frame(1300, 190, 190, 150, "#4a5a50") + window(660, 140, 280, 330, ("#101440", "#2a2c58"), rain=False, curtain="#5a1a2a", garden=False)
    # Alexei sprawled drunk, back
    b += sofa(1290, 640, 480, "#2a3a5e")
    b += alexei(1290, 640, .95, -1, sit=True, tilt=16, arm=[(20, 100), (40, 120)], arm2=[(40, 50), (90, 30)])
    hx, hy = hp(1290, 640, .95, -1, 90, 30, "m", 1.03, True)
    b += circ(hx, hy, 8, "none", 'stroke="#e8e0c8" stroke-width="3"')
    b += rect(1260, 640, 90, 14, "#00000030", 6) if False else ""
    # buffet table with champagne
    b += rect(560, 560, 480, 22, "#f4efe2", 6) + rect(580, 582, 440, 70, "#e8e0cc") + rect(590, 652, 20, 100, "#4a2e1c") + rect(1000, 652, 20, 100, "#4a2e1c")
    for k in range(5):
        b += g(path("M-9 -50 L9 -50 L5 -16 L-5 -16 Z", "#f8f2d8") + rect(-2, -16, 4, 16, "#f8f2d8") + ell(0, 0, 10, 3, "#f8f2d8") + rect(-7, -44, 14, 24, "#e8c870", 3), 610 + k * 44, 560)
    b += g(path("M-36 0 L-30 -110 L-24 -140 L24 -140 L30 -110 L36 0 Z", "#2a5a3a") + rect(-14, -170, 28, 36, "#2a5a3a") + rect(-16, -176, 32, 10, "#c8a050") + rect(-34, -90, 68, 30, "#f1ece0"), 1010, 560, .8) if False else ""
    b += g(path("M-40 0 L-34 -110 L34 -110 L40 0 Z", "#cfd6e4", op(.4)) + "".join(ell(0, -k * 28, 38 - k * 6, 8, "#e8f0f8") for k in range(4)) + "".join(circ(-14 + 12 * k, -122 - 4 * (k % 2), 4, "#f8f2d8") for k in range(3)), 800, 560, 1.2) if False else ""
    # guests (back to front)
    b += woman(520, 690, 1.0, 1, dress="#3a6a8a", hair="#8a5a30", wide=1.7, arm=[(40, 50), (66, 20)])
    b += gambler(640, 700, 1.05, -1, coat="#17171e", hair="#2a1c14", arm=[(40, 60), (70, 40)])
    b += woman(960, 690, 1.0, -1, dress="#6a3a8a", hair="#2a1c14", wide=1.7, arm=[(40, 50), (66, 20)])
    b += gambler(1060, 700, 1.05, 1, coat="#2a2a38", hair="#6a5a4a", arm=[(40, 60), (70, 40)])
    b += blanche(330, 850, 1.55, 1, arm=[(50, 40), (90, 0)], arm2=[(20, 60), (50, 40)])
    b += gambler(560, 860, 1.5, -1, coat="#17171e", hair="#2a1c14", arm=[(50, 60), (90, 20)], tilt=0)
    b += woman(1180, 850, 1.45, -1, dress="#2a8a6a", hair="#d8b070", wide=1.7, arm=[(50, 50), (84, 10)])
    b += gambler(1400, 860, 1.5, -1, coat="#3a2a30", hair="#7a5a40", arm=[(50, 60), (90, 20)])
    b += woman(830, 880, 1.5, 1, dress="#d8a0b0", hair="#2a1c14", wide=1.8, arm=[(50, 50), (86, 4)])
    for (x, y, s, f, kind, tl) in ((330, 850, 1.55, 1, "w", 1.0), (560, 860, 1.5, -1, "m", 1.0), (1180, 850, 1.45, -1, "w", 1.0), (1400, 860, 1.5, -1, "m", 1.0), (830, 880, 1.5, 1, "w", 1.0)):
        dx, dy = ((90, 0) if (x, y) == (330, 850) else (90, 20) if kind == "m" else (84, 10) if x == 1180 else (86, 4))
        hx, hy = hp(x, y, s, f, dx, dy, kind)
        b += g(path("M-7 -34 L7 -34 L4 -10 L-4 -10 Z", "#f8f2d8", e=op(.9)) + rect(-2, -10, 4, 12, "#f8f2d8") + rect(-6, -30, 12, 20, "#e8c870", 3), hx, hy + 18)
    b += glow(800, 500, 500, "#ffe8a0", .12)
    return b


# ================================================================ 123
@pic("123_blanche_bored")
def p123():
    b = rect(0, 0, W, 640, "#6a3a4a") + "".join(rect(x, 0, 14, 640, "#7a4a58", 0, op(.6)) for x in range(30, W, 90))
    b += rect(0, 570, W, 70, "#00000030") + vgrad(0, 640, W, 260, "#6a3a2a", "#241410") + "".join(line(800 + (x - 800) * .55, 640, x, H, "#000", 3, op(.25)) for x in range(-600, 2300, 130))
    b += rug(800, 820, 800, "#2a3a5e") + window(100, 90, 240, 380, ("#0e1230", "#2a2c58"), rain=False, curtain="#8a2a40", garden=False)
    b += frame(1250, 150, 210, 160, "#6a5a4a") + frame(620, 120, 200, 140, "#5a4a60")
    b += sofa(1300, 700, 560, "#6a2a40")
    b += g(rect(-5, -230, 10, 230, "#2a2a30") + rect(-40, -300, 80, 80, "#e88a60", 8), 450, 640, 1) if False else ""
    b += lamp(1180, 520, .9, "#e88aa8", True) if False else ""
    b += rect(1180, 500, 14, 150, "#4a2e1c") + rect(1100, 500, 180, 16, "#4a2e1c", 6) + lamp(1190, 500, .8, "#e88aa8", True)
    b += glow(800, 400, 600, "#ffc0a0", .25)
    b += blanche(520, 830, 1.55, 1, tilt=-6, arm=[(60, 20), (110, 0)], arm2=[(40, 40), (70, 30)])
    b += alexei(1000, 830, 1.5, -1, tilt=-3, arm=[(60, 50), (120, 30)], arm2=[(40, 70), (80, 80)])
    b += bouquet(700, 860, .5).replace("<g", "<g", 1)
    return b


# ================================================================ 124
@pic("124_general_arrives_paris")
def p124():
    b = vgrad(0, 0, W, 420, "#a8b4c4", "#d8d4c8")
    b += haussmann(0, 640, "#d8ccb0", lit=False, x0=0, x1=W)
    b += rect(0, 640, W, 40, "#8a8678") + rect(0, 680, W, 220, "#7a766a") + vgrad(0, 680, W, 220, "#8a867a", "#4a463e")
    b += rect(0, 676, W, 10, "#bdb8a8")
    # doorway with warm light
    b += rect(1120, 330, 300, 360, "#a89e84", 6) + path("M1150 690 L1150 430 A110 110 0 0 1 1390 430 L1390 690 Z", "#3a2a1c") + path("M1170 690 L1170 440 A90 90 0 0 1 1370 440 L1370 690 Z", "#ffd890")
    b += glow(1270, 560, 380, "#ffd890", .5)
    b += rect(1090, 690, 360, 24, "#bdb8a8") + rect(1060, 714, 420, 24, "#a8a498")
    b += gas_lamp(1000, 700, 1.0)
    b += rect(40, 270, 250, 40, "#2a2a30", 4) if False else ""
    # the cab with horse (pointing left)
    cab = rect(-200, -170, 330, 120, "#1e1e26", 14) + rect(-210, -190, 350, 22, "#2a2a32", 8) + rect(-170, -150, 100, 70, "#8aa0b0", 6) + rect(-50, -150, 100, 70, "#8aa0b0", 6)
    cab += rect(-200, -90, 330, 14, "#c8a030") + rect(-200, -56, 330, 8, "#c8a030") + circ(-120, -42, 62, "#17121a") + circ(-120, -42, 50, "#8a6a30") + circ(-120, -42, 8, "#17121a")
    cab += circ(70, -34, 46, "#17121a") + circ(70, -34, 35, "#8a6a30") + circ(70, -34, 7, "#17121a") + "".join(line(-120, -42, -120 + 50 * math.cos(a), -42 + 50 * math.sin(a), "#17121a", 3) for a in (0, 1, 2, 3, 4, 5))
    cab += rect(100, -250, 60, 70, "#1e1e26", 8) + path("M-210 -190 L-130 -216 L130 -216 L140 -190 Z", "#17141a")
    b += g(cab, 480, 780, 1.05, -1)
    b += g(horse(0, 0, .0) * 0, 0, 0)
    b += horse(215, 775, .85, -1, "#4a2e1c") + line(150, 650, 350, 690, "#3a2a1c", 6)
    b += porter(372, 596, .75, -1, sit=True, coat="#3a3a4a")
    b += tophat(*headpos(372, 596, .75, -1, "m", 1.0, True), .8, -1)
    b += porter(260, 690, .0) * 0
    # General arrives
    b += general(840, 810, 1.5, 1, arm=[(50, 40), (90, 0)], arm2=[(0, 70), (14, 120)])
    hx, hy = hp(840, 810, 1.5, 1, 90, 0, "m", .97)
    b += bouquet(hx + 20, hy + 70, 1.15)
    gx, gy = headpos(840, 810, 1.5, 1, "m", .97)
    b += tophat(gx, gy, 1.5, 1) + circ(gx + 18, gy + 2, 0, "#fff")
    b += path(f"M{gx+22} {gy+12} q4 16 0 24", "none", "#8ab8e0", 4, op(.8))
    # Blanche and Alexei greet him at the door
    b += blanche(1130, 750, 1.35, -1, arm=[(50, 30), (110, 0)], arm2=[(30, 50), (80, 40)])
    b += alexei(1330, 700, 1.15, -1, arm=[(30, 70), (40, 120)], tilt=-4)
    return b


# ================================================================ 125
@pic("125_walking_general_paris")
def p125():
    b = vgrad(0, 0, W, 300, "#9ab0c8", "#e8dcc0")
    b += haussmann(0, 440, "#d4c8aa", lit=False)
    # shop fronts along the pavement
    xs = (30, 440, 850, 1260)
    cols = ("#8a2a30", "#2a5a4a", "#3a4a7a", "#7a4a2a")
    for x, c in zip(xs, cols):
        b += shop_front(x, 360, 330, 290, c)
    b += rect(0, 650, W, 30, "#8a8678") + rect(0, 680, W, 220, "#6e6a5e") + vgrad(0, 680, W, 220, "#8a867a", "#463e36")
    b += rect(0, 646, W, 10, "#bdb8a8") + cobbles(780, "#5a564c", "#38342e", 4)
    # trees and lamps
    b += tree(200, 680, 300, seed=3, leaf=("#6a8a3a", "#7a9a44", "#58782e")) + tree(1380, 680, 300, seed=6, leaf=("#6a8a3a", "#7a9a44", "#58782e"))
    b += gas_lamp(640, 690, 1.0) + gas_lamp(1300, 690, 1.0)
    # little far passers-by
    b += woman(380, 700, .6, 1, dress="#5a6a8a", hair="#8a5a30", wide=1.7) + gambler(1180, 700, .65, -1, coat="#2a2a38") + man(1500, 700, .65, -1, coat="#4a3a2a", hair="#2a2018")
    # Alexei leading the General
    b += alexei(640, 880, 1.45, 1, arm=[(50, 70), (96, 60)], arm2=[(-10, 70), (-4, 120)])
    b += general(1010, 880, 1.45, 1, arm=[(40, 50), (84, 80)], arm2=[(0, 70), (14, 120)])
    hx, hy = hp(640, 880, 1.45, 1, 96, 60, "m", 1.03)
    gx, gy = hp(1010, 880, 1.45, 1, 14, 120, "m", .97)
    b += path(f"M{hx} {hy} Q{(hx+gx)/2:.0f} {hy+90} {gx-30:.0f} {gy-120:.0f}", "none", "#b3243a", 5)
    # cane and hat
    b += line(gx + 20, gy + 10, gx + 40, 878, "#3a2a1c", 8) + circ(gx + 20, gy + 8, 9, GOLD)
    hx2, hy2 = headpos(1010, 880, 1.45, 1, "m", .97)
    b += tophat(hx2, hy2, 1.45, 1)
    # the General tilts like a poodle
    return b


# ================================================================ 126
@pic("126_wedding")
def p126():
    b = rect(0, 0, W, 600, "#d8d0bc") + vgrad(0, 0, W, 600, "#e8e0cc", "#c8bea4")
    for x in range(100, W, 280):
        b += rect(x - 50, 80, 100, 420, "#2a3a5a", 4) + path(f"M{x-50} 80 A50 50 0 0 1 {x+50} 80 Z", "#2a3a5a") + rect(x - 40, 90, 80, 400, "#cfe0f0") + line(x, 60, x, 490, "#a89e84", 4)
        b += rect(x - 56, 490, 112, 10, "#a89e84")
    b += rect(0, 560, W, 40, "#a89e84")
    # chequered floor
    b += rect(0, 600, W, 300, "#e8e0cc")
    for j in range(7):
        y = 600 + j * j * 6 + j * 30
        hgt = 30 + j * 14
        for i in range(-4, 20):
            if (i + j) % 2:
                b += path(f"M{800 + (i*130-800)*(1+j*.12):.0f} {y} l{130*(1+j*.12):.0f} 0 l{14*j:.0f} {hgt} l{-130*(1+j*.12)-14*j:.0f} 0 Z", "#3a3a40", op(.85)) if False else ""
    b += vgrad(0, 600, W, 300, "#b8b0a0", "#7a7266")
    for i in range(-6, 28):
        b += line(800 + (i * 110 - 800) * .35, 600, i * 110 - 400, H, "#00000030", 3)
    for j in range(6):
        b += line(0, 600 + j * j * 10 + 20, W, 600 + j * j * 10 + 20, "#00000025", 3)
    # flag, bust, chandelier
    b += rect(150, 140, 12, 340, "#5a4a2a") + path("M162 150 L360 160 L360 330 L162 320 Z", "#2a4a9a") + path("M262 154 L360 160 L360 330 L262 324 Z", "#c8283a") + path("M162 150 L220 152 L220 322 L162 320 Z", "#2a4a9a") + path("M220 152 L292 154 L292 324 L220 322 Z", "#f4f0e8")
    b += g(rect(-40, -20, 80, 20, "#cfc6ae") + path("M-26 -20 C-34 -80 -30 -140 0 -150 C30 -140 34 -80 26 -20 Z", "#ece4d0") + circ(0, -160, 26, "#ece4d0") + path("M-30 -176 L30 -176 L22 -190 L-22 -190 Z", "#c8a050"), 1330, 400)
    b += rect(1280, 400, 100, 160, "#a89e84", 4)
    b += chandelier(800, 130, 1.0) + glow(800, 400, 700, "#ffe8b0", .25)
    # registrar's desk
    b += man(1200, 600, 1.15, -1, coat="#17171e", hair="#6a6a6a", style="bald", moust="#6a6a6a", wide=1.05, arm=[(30, 80), (60, 120)]) if False else ""
    b += man(1240, 610, 1.2, -1, coat="#1a1a22", hair="#8a8a8a", style="bald", beard=("#8a8a8a", 20), wide=1.0, arm=[(30, 90), (80, 110)])
    b += path("M1214 372 L1260 442 L1292 436 L1250 368 Z", "#2a4a9a") + path("M1228 380 L1264 440 L1274 438 L1240 376 Z", "#f4f0e8") if False else ""
    sx, sy = hp(1240, 610, 1.2, -1, 0, 0, "m")
    b += g(path("M-30 0 L40 120 L52 112 L-14 -6 Z", "#2a4a9a") + path("M-18 2 L48 116 L52 112 L-14 -6 Z", "#f4f0e8", e=op(.9)) + path("M-6 4 L46 114 L52 112 L-14 -6 Z", "#c8283a"), sx + 10, sy + 6, 1.0)
    b += rect(1010, 440, 420, 24, "#3a2414", 6) + rect(1020, 464, 400, 150, "#5a3a24") + rect(1040, 484, 360, 110, "#6a4a30", 4) + rect(1100, 420, 170, 20, "#f4efe2", 3) + rect(1300, 412, 26, 28, "#17121a", 3)
    # witnesses behind
    b += mme_cominges(300, 760, 1.35, 1, arm=[(30, 80), (40, 120)]) + man(480, 760, 1.35, 1, coat="#3a3a4a", hair="#2a1c14", style="short", moust="#2a1c14", wide=.95, arm=[(10, 90), (14, 130)])
    # the couple
    b += blanche(760, 860, 1.65, 1, dress="#f6f2ea", arm=[(30, 80), (60, 110)])
    b += general(1000, 860, 1.6, 1, arm=[(30, 80), (20, 124)])
    # medals
    mx, my = hp(1000, 860, 1.6, 1, 8, 60, "m", .97)
    for k, c in enumerate(("#c8283a", GOLD, "#e8d890", "#2a4a9a", GOLD, "#c8283a")):
        b += circ(mx - 10 + k * 14, my + (k % 2) * 8, 7, c) + circ(mx - 10 + k * 14, my + (k % 2) * 8, 3, "#fff4c0", op(.7))
    b += path(f"M{mx-8} {my-22} L{mx+68} {my-16}", "none", GOLD, 5)
    b += f""
    return b


# ---------------------------------------------------------------- the poor Alexei (years later)
def alexei_poor(x, y, s=1.0, flip=1, **k):
    k.setdefault("coat", "#4a4640")
    k.setdefault("trousers", "#34322e")
    k.setdefault("shirt", "#cfc8b8")
    return man(x, y, s, flip, hair="#2a1c14", style="short", beard=("#3a2c22", 12), wide=.72, tall=1.03, **k)


def bowler(x, y, s=1.0, flip=1, col="#3a3632"):
    return g(ell(0, -22, 38, 8, col) + path("M-26 -24 C-26 -64 26 -64 26 -24 Z", col) + rect(-26, -34, 52, 7, "#1a1816"), x, y, s, flip)


# ================================================================ 127
@pic("127_blanche_farewell")
def p127():
    b = vgrad(0, 0, W, 560, "#9aa4b4", "#e4dcc8")
    # iron canopy
    b += rect(0, 0, W, 90, "#2a2a30") + "".join(path(f"M{x} 90 L{x+160} 90 L{x+80} 20 Z", "#3a3a42") for x in range(-40, W, 160))
    b += rect(0, 84, W, 12, "#1a1a20") + "".join(rect(x, 96, 20, 470, "#3a3a42") + rect(x - 10, 96, 40, 24, "#4a4a52") for x in (160, 760, 1400))
    # the train
    b += rect(560, 250, 1100, 340, "#3a2a24") + rect(560, 250, 1100, 20, "#2a1a14") + rect(560, 330, 1100, 14, "#c8a050") + rect(560, 520, 1100, 10, "#1a1210")
    for k in range(7):
        b += rect(600 + k * 150, 290, 100, 140, "#ffd890") + rect(600 + k * 150, 290, 100, 14, "#2a1a14") + line(650 + k * 150, 290, 650 + k * 150, 430, "#3a2a24", 4)
    b += glow(1100, 360, 600, "#ffd890", .22)
    b += "".join(circ(x, 570, 36, "#17121a") + circ(x, 570, 26, "#5a4a3a") for x in (700, 760, 1250, 1310, 1500))
    b += ell(420, 150, 140, 40, "#ffffff", op(.5)) + ell(330, 90, 100, 30, "#ffffff", op(.4)) + ell(520, 90, 90, 24, "#ffffff", op(.35))
    # platform
    b += rect(0, 590, W, 40, "#8a8070") + vgrad(0, 630, W, 270, "#a89e8a", "#5a5248") + rect(0, 626, W, 8, "#e8e0cc")
    b += "".join(line(x, 630, x - 60, H, "#00000028", 3) for x in range(0, W + 200, 160))
    # clock and lamp
    b += rect(740, 100, 8, 120, "#2a2a30") + circ(744, 250, 46, "#f4efe2") + circ(744, 250, 46, "none", 'stroke="#2a2a30" stroke-width="8"') + line(744, 250, 744, 218, INK, 4) + line(744, 250, 770, 258, INK, 4)
    b += gas_lamp(1450, 640, 1.0) + gas_lamp(130, 640, 1.0)
    # porter with trunks
    b += trunk(1280, 770, 200, 100, "#5a3a2a") + trunk(1280, 670, 150, 80, "#7a5a3a") + porter(1440, 820, 1.2, -1)
    # Blanche and Alexei
    b += blanche(520, 850, 1.65, 1, arm=[(34, 40), (30, -34)], arm2=[(20, 60), (50, 90)], tilt=-5)
    hx, hy = hp(520, 850, 1.65, 1, 30, -34, "w")
    b += hanky(hx + 4, hy - 4, 1.4)
    b += bonnet(*headpos(520, 850, 1.65, 1, "w"), 1.4, 1)
    b += alexei(880, 850, 1.55, -1, arm=[(30, 80), (30, 124)])
    b += g(rect(-3, -100, 6, 100, "#2a2a30") + ell(0, -104, 28, 10, "#17141a") + rect(-18, -104, 36, 4, "#17141a"), 0, 0, 0) if False else ""
    return b


# ================================================================ 128
@pic("128_homburg_street")
def p128():
    b = vgrad(0, 0, W, 520, "#1a1c44", "#c8805a")
    b += "".join(circ(x, y, 2, "#f4efe0", op(.7)) for x, y in ((140, 60), (360, 110), (620, 50), (900, 90), (1100, 40), (1400, 70), (1500, 140)))
    b += hill(470, "#2a2a3a", 4, 20) + hill(520, "#1e2230", 9, 14)
    # row of houses (left) with lit windows
    for k, x in enumerate((-20, 330, 700)):
        b += rect(x, 250 + (k % 2) * 40, 320, 450, ["#4a4048", "#3e3a44", "#52464a"][k], 2) + path(f"M{x-14} {250+(k%2)*40} L{x+160} {170+(k%2)*40} L{x+334} {250+(k%2)*40} Z", "#2a2630")
        for wx in range(x + 36, x + 290, 90):
            for wy in (300 + (k % 2) * 40, 450 + (k % 2) * 40):
                b += rect(wx, wy, 44, 70, "#ffc873" if (wx + wy + k) % 3 else "#2a2630", 3)
    b += kursaal(1260, 640, .9, True, 980) if False else kursaal(1280, 650, .85, True, 1000)
    # street
    b += rect(0, 640, W, 260, "#4a463e") + vgrad(0, 640, W, 260, "#5a5448", "#241e1a") + cobbles(690, "#4a463e", "#1e1a16", 8) + glow(1200, 700, 600, "#ffc873", .25)
    b += gas_lamp(300, 700, 1.1) + gas_lamp(900, 690, .95) + gas_lamp(1500, 700, 1.0)
    # reflections of lamps
    b += "".join(ell(x, 790 + y, 18, 60, "#ffd890", op(.12)) for x, y in ((300, 20), (900, 0), (1500, 20)))
    # shabby Alexei
    b += alexei_poor(560, 860, 1.5, 1, tilt=5, arm=[(10, 100), (20, 130)], arm2=[(10, 70), (30, 100)])
    hx, hy = headpos(560, 860, 1.5, 1, "m", 1.03)
    b += bowler(hx - 2, hy - 8, 1.45, 1, "#34302c")
    b += ell(620, 878, 90, 12, "#00000040")
    return b


# ================================================================ 129
@pic("129_baden_valet")
def p129():
    b = stairs_hall(False)
    b += rect(670, 90, 260, 280, "#4a3a2a", 6) + path("M690 350 L690 180 A110 110 0 0 1 910 180 L910 350 Z", "#a8c0d8") + path("M700 350 L700 190 A100 100 0 0 1 900 190 L900 350 Z", "#d8e4ea") + line(800, 80, 800, 350, "#4a3a2a", 8) + line(690, 230, 910, 230, "#4a3a2a", 6)
    b += glow(800, 250, 500, "#fff4d0", .35) + chandelier(800, 130, .7) if False else glow(800, 250, 500, "#fff4d0", .35)
    # young frivolous gentleman, lower left step
    b += man(560, 760, 1.4, -1, coat="#b8a0c8", trousers="#5a5a70", hair="#e8d090", style="short", moust="#d8b878", wide=.85, tall=1.04, arm=[(40, 70), (90, 40)], arm2=[(-10, 60), (-6, 110)])
    gx, gy = headpos(560, 760, 1.4, -1, "m", 1.04)
    b += tophat(gx - 4, gy - 4, 1.4, -1, "#2a2438")
    hx, hy = hp(560, 760, 1.4, -1, 90, 40, "m", 1.04)
    b += line(hx, hy, hx - 10, 758, "#3a2a1c", 7) + circ(hx, hy - 2, 9, GOLD)
    # Alexei valet higher, with coat, bags
    b += bag(1130, 702, 1.3, "#5a3a2a") + bag(1070, 646, 1.0, "#7a5a3a")
    b += alexei(930, 706, 1.45, -1, coat="#2e3a40", trousers="#1e1e24", arm=[(50, 70), (100, 120)], arm2=[(30, 80), (60, 120)])
    hx, hy = hp(930, 706, 1.45, -1, 100, 120, "m", 1.03)
    b += path(f"M{hx-10} {hy-60} C{hx-50} {hy-70} {hx-70} {hy+70} {hx-30} {hy+110} L{hx+30} {hy+100} C{hx+20} {hy+20} {hx+20} {hy-40} {hx-10} {hy-60} Z", "#5a4630") + path(f"M{hx-14} {hy-60} C{hx-40} {hy-40} {hx-30} {hy-20} {hx-4} {hy-30} Z", "#3a2e22")
    b += bag(hx - 30, hy + 130, .9, "#6a4a2a")
    return b


# ================================================================ 130
@pic("130_baden_roulette_night")
def p130():
    b = hall(True, 5, True)
    b += rect(0, 0, W, H, "#0a0814", 0, op(.2))
    # croupier behind table
    b += croupier(900, 690, 1.3, 1, arm=[(30, 90), (60, 120)])
    b += gaming_table(800, 760, 1200, 170)
    b += f'<g transform="translate(1010 700) scale(1 .42)">' + wheel(0, 0, 130) + "</g>"
    b += chips(480, 700, 6, 1.1) + gold_coins(640, 716, 1.2, 4) + chips(760, 690, 3, .9, ("#c8283a", "#f1ece0")) + gold_coins(900, 690, 1.0, 3)
    b += rake(940, 650, .9)
    # ladies behind at the table
    b += woman(1260, 640, 1.0, -1, dress="#5a3a8a", hair="#2a1c14", wide=1.7) + woman(300, 640, .95, 1, dress="#2a7a6a", hair="#d8b070", wide=1.7, arm=[(40, 60), (70, 30)])
    # Alexei in the foreground
    b += alexei(260, 895, 1.6, 1, arm=[(70, 80), (190, 100)], arm2=[(10, 80), (20, 130)])
    hx, hy = hp(260, 895, 1.65, 1, 200, 100, "m", 1.03)
    b += gold_coins(hx + 20, hy + 20, 1.0, 3)
    cx, cy = hp(260, 895, 1.6, 1, 10, 50, "m", 1.03)
    for r_ in (24, 40, 58):
        b += path(f"M{cx-r_-40} {cy-r_*.6:.0f} Q{cx-r_-52} {cy:.0f} {cx-r_-40} {cy+r_*.6:.0f}", "none", "#e0384a", 3, op(.8 - r_ / 100))
    return b


# ================================================================ 131
@pic("131_homburg_small_stakes")
def p131():
    b = hall(False, 3, True)
    b += rect(0, 0, W, H, "#1a1410", 0, op(.28))
    b += croupier(760, 640, 1.4, 1, arm=[(30, 90), (70, 120)])
    b += croupier(1150, 640, 1.3, -1, arm=[(30, 90), (50, 130)])
    b += gaming_table(860, 800, 1300, 190)
    b += f'<g transform="translate(1250 740) scale(1 .4)">' + wheel(0, 0, 120) + "</g>"
    # a few silver coins
    for (x, y) in ((520, 760), (556, 748), (600, 770), (640, 744)):
        b += ell(x, y, 12, 5, "#c8ccd4") + ell(x, y - 2, 12, 4.5, "#e8ecf2")
    b += rake(980, 690, 1.0)
    b += alexei_poor(300, 895, 1.6, 1, tilt=6, arm=[(60, 100), (160, 130)], arm2=[(10, 80), (20, 130)])
    hx, hy = hp(300, 895, 1.6, 1, 160, 130, "m", 1.03)
    b += ell(hx + 14, hy + 8, 11, 5, "#e8ecf2") + ell(hx + 30, hy + 10, 11, 5, "#c8ccd4")
    b += gambler(1440, 895, 1.45, -1, coat="#17171e", hair="#6a5a4a", arm=[(40, 90), (60, 130)])
    return b


# ================================================================ 132
@pic("132_astley_meets_alexei")
def p132():
    b = avenue(autumn=True, seed=11)
    b += rect(0, 0, W, H, "#ffd090", 0, op(.08)) + leaves(4, 80, 600, 890) + falling(9, 22)
    b += g(rect(-120, -60, 240, 14, "#6a4a2a", 4) + rect(-110, -130, 220, 12, "#6a4a2a", 4) + rect(-100, -50, 10, 50, "#2a2a30") + rect(90, -50, 10, 50, "#2a2a30"), 1380, 690)
    b += astley(560, 870, 1.55, 1, coat="#1a1a22", trousers="#17171e", arm=[(50, 70), (110, 90)], arm2=[(0, 80), (14, 124)])
    hx, hy = headpos(560, 870, 1.55, 1, "m", 1.1)
    b += tophat(hx, hy, 1.55, 1)
    b += alexei_poor(1040, 870, 1.5, -1, tilt=4, arm=[(50, 70), (110, 90)], arm2=[(0, 80), (14, 124)])
    b += glow(800, 520, 500, "#ffd890", .16)
    return b


# ================================================================ 133
@pic("133_you_have_turned_wooden")
def p133():
    b = avenue(autumn=True, seed=21)
    b += rect(0, 0, W, H, "#ffb860", 0, op(.08))
    b += leaves(7, 70, 650, 890) + falling(5, 18)
    # the bench: a slatted back behind both
    b += rect(380, 440, 840, 18, "#5a3a22", 6) + rect(380, 490, 840, 18, "#5a3a22", 6) + rect(380, 560, 840, 24, "#6a4a2a", 6)
    b += rect(400, 580, 22, 120, "#2a2a30") + rect(1170, 580, 22, 120, "#2a2a30") + rect(380, 440, 22, 150, "#2a2a30") + rect(1170, 440, 22, 150, "#2a2a30")
    b += alexei_poor(560, 700, 1.4, -1, sit=True, tilt=-6, arm=[(30, 100), (-10, 70)], arm2=[(20, 100), (40, 130)])
    b += astley(1020, 700, 1.4, -1, sit=True, coat="#1a1a22", trousers="#17171e", arm=[(70, 60), (140, 40)], arm2=[(0, 100), (14, 130)])
    hx, hy = headpos(1020, 700, 1.4, -1, "m", 1.1, True)
    b += tophat(hx, hy, 1.4, -1)
    b += g(path("M0 0 C-20 -30 20 -60 0 -90", "none", "#c8a050", 5, op(.0)), 0, 0)
    return b


# ================================================================ 134
@pic("134_polina_in_switzerland")
def p134():
    b = vgrad(0, 0, W, 430, "#8ab4dc", "#f0eadc")
    # mountains
    b += path("M0 420 L180 260 L260 320 L420 150 L560 300 L700 210 L880 330 L1100 120 L1280 300 L1420 220 L1600 330 L1600 430 L0 430 Z", "#8a9ab8")
    b += path("M420 150 L360 232 L400 222 L420 250 L450 224 L500 240 Z", "#fafaf4") + path("M1100 120 L1030 224 L1080 212 L1100 246 L1140 214 L1190 234 Z", "#fafaf4") + path("M700 210 L660 262 L700 252 L730 262 Z", "#fafaf4")
    b += path("M0 430 L120 340 L300 390 L520 330 L760 400 L1000 340 L1300 395 L1600 340 L1600 440 L0 440 Z", "#5e7a6a")
    # lake
    b += vgrad(0, 430, W, 260, "#6aa0c0", "#3a6a90") + "".join(path(f"M{x} {y} q30 -6 60 0 t60 0", "none", "#e8f4f8", 3, op(.5)) for x, y in ((140, 480), (620, 520), (1000, 470), (1240, 560), (380, 590), (820, 620), (1400, 640)))
    b += path("M300 430 L720 430 L560 690 L260 690 Z", "#ffffff", e=op(.07))
    # shore and grass
    b += path("M0 660 C300 620 700 640 1000 700 C1200 740 1500 720 1600 740 L1600 900 L0 900 Z", "#6a9a4a") + vgrad(0, 700, W, 200, "#6a9a4a", "#3e6a2a") + tufts(5, 700, 890, 40, "#2e5a24")
    b += "".join(circ(x, y, 5, c) for x, y, c in ((120, 780, "#f4d050"), (260, 840, "#f1ece0"), (940, 800, "#f4d050"), (1100, 860, "#f4a0b0"), (1320, 790, "#f1ece0"), (1450, 850, "#f4d050")))
    # chalet and pines
    b += pine(1380, 700, 280) + pine(1470, 710, 220, "#2a4a34") + pine(1260, 690, 200) + pine(90, 720, 260) + pine(190, 700, 190, "#2a4a34")
    b += house(1150, 640, .35, "#e0d0b0", "#7a4a3a") if False else ""
    # Polina
    b += polina(540, 860, 1.55, 1, dress="#6a7268", arm=[(20, 70), (60, 90)], arm2=[(0, 70), (10, 100)], tilt=-6)
    hx, hy = hp(540, 860, 1.55, 1, 60, 90, "w")
    b += letter(hx + 12, hy - 8, -16, 1.2)
    # dreamlike haze
    b += glow(800, 450, 900, "#fff4e0", .22) + rect(0, 0, W, H, "#fffaf0", 0, op(.06))
    b += f'<defs><radialGradient id="dr" cx=".5" cy=".5" r=".7"><stop offset=".55" stop-color="#fffaf0" stop-opacity="0"/><stop offset="1" stop-color="#fffaf0" stop-opacity=".45"/></radialGradient></defs><rect width="{W}" height="{H}" fill="url(#dr)"/>'
    return b


# ================================================================ 135
@pic("135_astley_reveals")
def p135():
    b = hotel_room(wall_col="#6e6a52", stripe="#625e48", night=True, lit=True, rugcol="#4a2a3a", curtain="#3a4a5a")
    b += rect(150, 520, 200, 14, "#4a2e1c", 4) + rect(170, 534, 12, 150, "#4a2e1c") + rect(320, 534, 12, 150, "#4a2e1c") + lamp(250, 520, .9, "#e8a060", True)
    b += glow(900, 360, 600, "#ffc873", .18)
    # Alexei seated on the floor, weeping, hands at his face
    cid = "fl135"
    b += f'<clipPath id="{cid}"><rect x="0" y="0" width="1600" height="805"/></clipPath><g clip-path="url(#{cid})">' + alexei_poor(820, 880, 1.45, -1, sit=True, tilt=28, arm=[(10, 120), (30, 40)], arm2=[(10, 100), (24, 50)]) + "</g>"
    b += ell(800, 800, 150, 14, "#00000030")
    # Astley standing over him, trembling
    b += astley(560, 810, 1.7, 1, coat="#1a1a22", trousers="#17171e", arm=[(40, 70), (90, 50)], arm2=[(0, 80), (16, 130)])
    hx, hy = headpos(560, 810, 1.7, 1, "m", 1.1)
    b += "".join(line(hx + 34 + k * 8, hy - 20 + k * 14, hx + 52 + k * 10, hy - 28 + k * 18, "#f4e8a0", 3, op(.8)) for k in range(3))
    b += "".join(path(f"M{hx-40-k*10} {hy-10+k*28} q-8 6 0 12 t0 12", "none", "#f4e8c0", 3, op(.6)) for k in range(3))
    b += g(circ(0, 0, 6, "#fff8d0") + path("M-12 0 L12 0 M0 -12 L0 12", "none", "#fff8d0", 3), hx + 14, hy - 4, 1)
    b += letter(*hp(560, 810, 1.7, 1, 90, 50, "m", 1.1), -20, 1.3)
    return b


# ================================================================ 137
@pic("137_homburg_last_night")
def p137():
    b = vgrad(0, 0, W, 540, "#080a22", "#26284e")
    r = R(8)
    b += "".join(circ(r.uniform(0, W), r.uniform(0, 400), r.uniform(1, 2.6), "#f4efe0", op(f"{r.uniform(.4, 1):.2f}")) for _ in range(80))
    b += circ(1380, 120, 40, "#f4ecd0") + glow(1380, 120, 200, "#f4ecd0", .35) + circ(1396, 112, 36, "#10123a")
    b += hill(470, "#10142a", 3, 18) + hill(520, "#0c1020", 7, 14)
    # trees along the way
    b += "".join(tree(x, 560, h, seed=s, trunk="#14101a", leaf=("#1a2a2a", "#22362e", "#14221e")) for x, h, s in ((120, 300, 2), (380, 220, 4), (1240, 220, 6), (1480, 300, 8)))
    # the Kursaal far ahead, brightly lit
    b += kursaal(800, 600, .85, True, 1000)
    # the path in perspective
    b += rect(0, 600, W, 300, "#1c2418") + vgrad(0, 600, W, 300, "#2a3220", "#0c1008")
    b += path("M740 600 L860 600 L1300 900 L300 900 Z", "#6a6048") + path("M770 600 L830 600 L1000 900 L560 900 Z", "#7a7058", e=op(.4))
    for k, (xx, yy, ss) in enumerate(((560, 640, .5), (1040, 640, .5), (400, 700, .75), (1200, 700, .75), (180, 820, 1.1), (1420, 820, 1.1))):
        b += gas_lamp(xx, yy, ss)
    b += glow(800, 640, 500, "#ffd890", .35)
    # Alexei hurrying
    b += alexei_poor(700, 880, 1.45, 1, tilt=6, coat="#46423a", arm=[(30, 80), (30, 130)], arm2=[(20, 70), (40, 100)])
    px, py = hp(700, 880, 1.45, 1, 50, 100, "m", 1.03)
    b += glow(px, py + 20, 90, "#ffd868", .55) + gold_coins(px + 10, py + 30, .5, 3)
    hx, hy = headpos(700, 880, 1.45, 1, "m", 1.03)
    b += bowler(hx, hy - 8, 1.4, 1, "#2a2622")
    b += ell(740, 892, 90, 12, "#00000050")
    return b


if __name__ == "__main__":
    import sys
    render_all(sys.argv[1:] or None)

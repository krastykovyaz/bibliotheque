"""Dark Avenues, illustrator 6: stories XXI-XXVII (In a Familiar Street, The River Tavern, The Godmother, The Beginning, Dubki, Miss Clara, Madrid)."""
import math
from artlib import *
from props import *
from cast import stars, moon, door, candlestick
import artlib as _al


def path(d, f="none", s=None, w=0, e=""):
    """artlib.path that also accepts an opacity attribute passed in place of the stroke."""
    if isinstance(s, str) and s.startswith("opacity="):
        e, s = s, None
    return _al.path(d, f, s, w, e)


# ------------------------------------------------------------------ local helpers
def blobs(seed, n, x0, x1, y0, y1, cols, rx=(30, 60), ry=(20, 40), o=None):
    r = R(seed)
    out = ""
    for _ in range(n):
        e = op(f"{r.uniform(*o):.2f}") if o else ""
        out += ell(r.uniform(x0, x1), r.uniform(y0, y1), r.uniform(*rx), r.uniform(*ry), r.choice(cols), e)
    return out


def hat_on(x, y, s=1.0, flip=1, tall=1.0, col="#1a1a1e", kind="bowler"):
    hy = -262 * tall - 40 - 28
    if kind == "bowler":
        b = ell(6, hy + 6, 31, 9, col) + path(f"M{6-26} {hy+4} C{6-26} {hy-26} {6+26} {hy-26} {6+26} {hy+4} Z", col)
    elif kind == "cap":
        b = path(f"M{6-30} {hy+10} C{6-32} {hy-22} {6+32} {hy-22} {6+30} {hy+10} Z", col) + rect(6 - 34, hy + 6, 44, 7, col, 3)
    else:
        b = ell(6, hy - 2, 34, 20, col)
    return g(b, x, y, s, flip)


def fur_cap(x, y, s=1.0, flip=1, col="#1c1a1e"):
    return g(ell(5, -326, 31, 21, col) + ell(5, -310, 33, 8, "#2c2a30"), x, y, s, flip)


def lampglow(x, y, r=180, col="#ffd88a", o=.7, core=9):
    return glow(x, y, r, col, o) + circ(x, y, core, "#fff6d0") + circ(x, y, core * 2.2, col, op(.35))


def post_lamp(x, base, h, col="#1a1c22", s=1.0, lit=True, gcol="#ffd88a"):
    b = rect(x - 5, base - h, 10, h, col) + rect(x - 14, base - 12, 28, 12, col) + rect(x - 11, base - h - 18, 22, 22, "#fff0c0" if lit else "#333")
    b += path(f"M{x-17} {base-h-16} L{x} {base-h-34} L{x+17} {base-h-16} Z", col)
    if lit:
        b = glow(x, base - h - 8, 150 * s, gcol, .75) + b
    return b


def perspective_floor(vp, y0, cols, rays, col="#000", o=.3):
    b = vgrad(0, y0, W, H - y0, *cols)
    b += "".join(line(vp[0], vp[1], x, H, col, 3, op(o)) for x in rays)
    return b


def balalaika(x, y, ang=-30, s=1.0, col="#d8b060"):
    b = path("M0 0 L34 -48 L-34 -48 Z", col) + rect(-4, -48 - 150, 8, 150, "#3a2418") + path("M-6 -198 L6 -198 L8 -214 L-8 -214 Z", "#2a1a14") + circ(0, -30, 5, "#2a1a14")
    return f'<g transform="translate({x:.0f} {y:.0f}) rotate({ang}) scale({s})">{b}</g>'


def pine(x, base, h, seed, col=("#233a30", "#2c4a3a", "#1b2e26"), trunk="#2a1c16", snow=False, bare=True):
    r = R(seed)
    b = rect(x - h * .018, base - h, h * .036, h, trunk)
    n = 9
    for i in range(n):
        yy = base - h * (.18 + .8 * i / n)
        wd = h * .20 * (1 - i / (n + 2)) + h * .03
        b += path(f"M{x-wd:.0f} {yy+h*.07:.0f} Q{x-wd*.2:.0f} {yy-h*.02:.0f} {x:.0f} {yy-h*.06:.0f} Q{x+wd*.2:.0f} {yy-h*.02:.0f} {x+wd:.0f} {yy+h*.07:.0f} Q{x:.0f} {yy+h*.03:.0f} {x-wd:.0f} {yy+h*.07:.0f} Z", r.choice(col))
        if snow:
            b += path(f"M{x-wd*.8:.0f} {yy+h*.04:.0f} Q{x:.0f} {yy-h*.05:.0f} {x+wd*.8:.0f} {yy+h*.04:.0f} Q{x:.0f} {yy-h*.02:.0f} {x-wd*.8:.0f} {yy+h*.04:.0f} Z", "#e8eef6", op(.8))
    return b


def tall_pine(x, base, h, seed, trunk="#7a4a30", crown=("#2a4a34", "#33583c", "#1e3a2a")):
    """a Russian pine: tall bare reddish trunk and a flat dark crown on top."""
    r = R(seed)
    b = path(f"M{x-h*.02:.0f} {base} L{x-h*.012:.0f} {base-h*.8:.0f} L{x+h*.012:.0f} {base-h*.8:.0f} L{x+h*.022:.0f} {base} Z", trunk)
    for _ in range(10):
        b += ell(x + r.uniform(-.1, .1) * h, base - h * .86 + r.uniform(-.06, .08) * h, r.uniform(.05, .1) * h, r.uniform(.025, .045) * h, r.choice(crown))
    return b


def snow_roof_house(x, y, s=1.0, wall_="#6a5a46", lit=None):
    b = rect(-120, -110, 240, 110, wall_) + path("M-140 -108 L-100 -170 L100 -170 L140 -108 Z", "#e8eef6") + rect(-122, -110, 244, 8, "#00000030")
    if lit:
        b += rect(-30, -84, 34, 38, "#ffc873") + glow(-13, -66, 100, "#ffc873", .6)
    return g(b, x, y, s)


# ================================================================== XXI
def pic_21a():
    b = vgrad(0, 0, W, 520, "#0a1018", "#1d2a30")
    # wet boulevard: pavement and roadway converging on (800, 440)
    b += vgrad(0, 440, W, 460, "#262a30", "#101216")
    b += path("M0 520 L760 440 L840 440 L1600 520 L1600 900 L0 900 Z", "#1b1f26")
    b += path("M0 640 L700 450 L720 450 L120 900 L0 900 Z", "#343840") + path("M1600 640 L900 450 L880 450 L1480 900 L1600 900 Z", "#343840")
    for i in range(9):
        t = i / 9
        b += line(800, 450, -200 + 2000 * t, 900, "#000", 2, op(.25))
    # trunks
    for x, top, bw in ((90, 0, 54), (330, 0, 34), (520, 60, 20), (680, 150, 11), (1520, 0, 54), (1260, 0, 34), (1090, 60, 20), (930, 150, 11)):
        base = 450 + (bw - 11) * 7.5 if bw < 30 else 700 + (bw - 34) * 10
        b += path(f"M{x-bw/2:.0f} {top} L{x-bw*.38:.0f} {base:.0f} L{x+bw*.38:.0f} {base:.0f} L{x+bw/2:.0f} {top} Z", "#14100e")
        b += rect(x - bw * .1, top, bw * .12, base - top, "#3a3020", 0, op(.5))
    # canopy
    b += blobs(11, 150, -80, 1700, -30, 270, ["#0f2218", "#16301f", "#0c1a14", "#1c3a24"], (60, 140), (30, 70))
    b += blobs(12, 70, 300, 1300, 140, 330, ["#10241a", "#18321f", "#0e1c15"], (50, 110), (24, 50))
    lamps = ((300, 250, 1.0), (560, 250, .8), (740, 330, .55), (1140, 210, 1.1), (900, 330, .55), (1380, 300, .8))
    for x, y, s in lamps:
        b += glow(x, y, 190 * s, "#d8f0b0", .55)
        b += blobs(int(x), 12, x - 90 * s, x + 90 * s, y - 60 * s, y + 60 * s, ["#6c9a50", "#8aae5a", "#4c7a3c"], (22 * s, 40 * s), (12 * s, 22 * s), (.45, .8))
        b += lampglow(x, y, 120 * s, "#f4f0c0", .9, 8 * s)
        b += rect(x - 3 * s, y + 9 * s, 6 * s, 40 * s, "#101214")
        b += ell(x, y + 30 * s + 330 * s * 1.4, 10 * s, 220 * s, "#e0e8b0", op(.12))
    # reflections on the wet ground
    for x, y, s in lamps:
        b += ell(x if abs(x - 800) > 200 else x * .5 + 400, 700 + 100 * s, 12 * s + 6, 120 * s, "#dfe6b0", op(.16))
    b += blobs(13, 24, 100, 1500, 560, 880, ["#a8802a", "#8a6a28", "#6a5a28"], (8, 14), (4, 8), (.5, .9))
    # the lone man in a long coat and a hat
    b += ell(880, 730, 80, 10, "#000", op(.4))
    b += man(880, 730, .72, 1, coat="#2c2a2c", trousers="#1c1a1c", hair="#2a1c18", style="back", arm=[(8, 70), (6, 118)], arm2=[(-8, 70), (-4, 118)])
    b += hat_on(880, 730, .72, 1)
    b += glow(880, 560, 220, "#f0e8b0", .18)
    return b


# ================================================================== XXII
def pic_22a():
    b = vgrad(0, 0, W, 900, "#4a2a24", "#2a1614")
    b += rect(0, 640, W, 260, "#1c0e0c")
    b += "".join(rect(x, 80, 8, 560, "#a8802a", 0, op(.4)) for x in range(60, 1000, 160))
    b += "".join(rect(x, 90, 110, 440, "#00000030", 6) for x in range(70, 1000, 160))
    # chandeliers
    for cx, cy, sc in ((250, 70, 1.0), (600, 90, .85), (940, 70, 1.0)):
        b += glow(cx, cy + 90 * sc, 330 * sc, "#ffd88a", .8)
        b += line(cx, 0, cx, cy + 20, "#c79a4a", 4) + ell(cx, cy + 40, 90 * sc, 14 * sc, "#c79a4a")
        for k in range(-4, 5):
            b += lampglow(cx + k * 22 * sc, cy + 36 * sc + abs(k) * 4, 40 * sc, "#fff0b0", .9, 7 * sc)
        b += path(f"M{cx-70*sc:.0f} {cy+50*sc:.0f} L{cx+70*sc:.0f} {cy+50*sc:.0f} L{cx:.0f} {cy+130*sc:.0f} Z", "#fff0c8", op(.4))
    # other diners, far side
    r = R(22)
    for i in range(7):
        x = 90 + i * 135
        b += table(x, 520, 110, 120, "#efe8d6")
        b += circ(x - 30, 480, 20, r.choice(["#2a1c18", "#6a4a2a", "#a89a8a"])) + rect(x - 48, 498, 36, 40, r.choice(["#2a2a38", "#3a2a2a", "#4a5a6a"]), 8)
        b += circ(x + 32, 484, 18, r.choice(["#2a1c18", "#8a5a2a", "#d8b868"])) + rect(x + 16, 500, 34, 40, r.choice(["#6a2a3a", "#2a3a4a", "#3a2a38"]), 8)
    # open window on the night street
    wx, wy, ww, wh = 1010, 110, 520, 430
    b += rect(wx - 20, wy - 20, ww + 40, wh + 40, "#2a1a14", 6)
    b += vgrad(wx, wy, ww, wh, "#0c1424", "#2a3a58")
    b += stars(5, 30, 200).replace('cx="', 'cx="').replace("<circle", "<circle") if False else ""
    # houses across the street
    b += rect(wx, wy + 90, 200, 270, "#1c2236") + rect(wx + 220, wy + 150, 300, 210, "#222a42")
    b += "".join(rect(wx + 14 + (i % 4) * 46, wy + 110 + (i // 4) * 56, 24, 34, "#ffc873" if (i * 7) % 5 < 2 else "#111a2a") for i in range(16))
    b += "".join(rect(wx + 240 + (i % 5) * 56, wy + 170 + (i // 5) * 52, 28, 32, "#ffc873" if (i * 3) % 4 == 0 else "#111a2a") for i in range(15))
    b += rect(wx, wy + 350, ww, 80, "#14161e")
    # trams below
    for tx, col in ((wx + 60, "#d8c27a"), (wx + 330, "#c8b068")):
        b += rect(tx, wy + 346, 220, 62, col, 5) + "".join(rect(tx + 12 + i * 40, wy + 356, 28, 26, "#fff0b8") for i in range(5)) + rect(tx, wy + 392, 220, 8, "#5a3a20")
        b += glow(tx + 110, wy + 380, 160, "#ffe8a0", .4) + line(tx + 160, wy + 346, tx + 190, wy + 280, "#222", 3)
    b += line(wx, wy + 280, wx + ww, wy + 290, "#222", 2)
    b += post_lamp(wx + 460, wy + 430, 140, "#101216")
    # window frame, curtains stirring
    b += line(wx + ww / 2, wy, wx + ww / 2, wy + wh, "#2a1a14", 12) + rect(wx - 30, wy + wh + 4, ww + 60, 22, "#3a261c")
    for fx, d in ((wx - 4, 1), (wx + ww + 4, -1)):
        b += path(f"M{fx-d*10} {wy-30} L{fx+d*70} {wy-30} C{fx+d*40} {wy+150} {fx+d*90} {wy+260} {fx+d*30} {wy+wh+30} L{fx-d*14} {wy+wh+30} Z", "#6e2a34")
    # the two men by the window
    b += glow(1280, 520, 300, "#ffd88a", .22)
    b += man(1190, 800, 1.0, 1, coat="#2a2a38", hair="#2a1c18", style="short", moust="#2a1c18", sit=True, seat="#4a2e1c", arm=[(30, 60), (70, 78)], arm2=[(10, 70), (50, 80)])
    b += man(1470, 800, 1.0, -1, coat="#6a5a3a", hair="#8a6a3a", style="short", beard=("#8a6a3a", 24), sit=True, seat="#4a2e1c", arm=[(30, 60), (64, 84)], arm2=[(10, 70), (44, 86)])
    b += table(1330, 670, 360, 200, "#f2ecdc")
    b += ell(1250, 664, 24, 6, "#dfe3ea") + rect(1300, 590, 18, 70, "#2a4a30", 4) + rect(1304, 580, 10, 14, "#2a4a30") + rect(1380, 604, 14, 56, "#d8e0ec", 3) + circ(1430, 656, 7, "#e8eef6")
    b += cup(1350, 666, .9) + plate(1260, 668, "#b8602c", .6)
    # waiter in the foreground
    b += man(560, 900, 1.15, 1, coat="#e8e4da", trousers="#1c1a22", hair="#2a1c18", style="short", apron=False, arm=[(40, 30), (96, 40)], arm2=[(10, 70), (6, 112)])
    b += ell(660, 668, 70, 10, "#c8c8c8")
    return b


def pic_22b():
    b = vgrad(0, 0, W, 900, "#0e0a0a", "#1c1410")
    # low vault
    b += path("M0 0 L1600 0 L1600 150 Q800 60 0 150 Z", "#0a0808")
    b += path("M0 150 Q800 60 1600 150 L1600 190 Q800 100 0 190 Z", "#17110e")
    # iconostasis: gold panels
    b += rect(280, 150, 1040, 520, "#2a1a0e") + rect(280, 150, 1040, 520, "#c79a4a", 0, op(.12))
    for row, (y, h) in enumerate(((190, 110), (330, 150), (510, 150))):
        cols = 9 if row == 0 else 7
        wcell = 1000 / cols
        for i in range(cols):
            x = 300 + i * wcell
            b += rect(x + 6, y, wcell - 12, h, "#b08a36", 5) + rect(x + 14, y + 8, wcell - 28, h - 16, "#3a2412", 4)
            b += ell(x + wcell / 2, y + h * .42, 16, 20, "#8a6a3a") + circ(x + wcell / 2, y + h * .3, 24, "#e0b860", "fill-opacity=\".35\"")
            b += rect(x + wcell / 2 - 18, y + h * .5, 36, h * .4, "#6a2a2c", 4)
    for i in range(14):
        b += circ(300 + i * 76, 176, 7, "#e0b860", op(.9))
    b += rect(280, 668, 1040, 22, "#3a2412")
    # door gates
    b += rect(740, 340, 120, 330, "#8a6a2a", 6) + rect(752, 352, 96, 306, "#2a1a0e", 4) + line(800, 340, 800, 668, "#c79a4a", 4)
    # lamps before icons
    for x in (520, 1080, 680, 920):
        b += lampglow(x, 700, 120, "#ff7040", .55, 5) + line(x, 700, x, 640, "#8a6a2a", 2)
    # yellow light through the barred window (left wall) as a slanted shaft
    wx, wy = 40, 210
    b += path("M60 230 L240 220 L1000 900 L560 900 Z", "#e8b050", op(.18))
    b += rect(wx, wy, 190, 250, "#2a1a14") + vgrad(wx + 14, wy + 14, 162, 222, "#f0c060", "#c88a30")
    b += "".join(rect(wx + 14 + k * 40, wy + 14, 8, 222, "#1a100c") for k in range(1, 4)) + rect(wx + 14, wy + 120, 162, 8, "#1a100c")
    b += glow(130, 340, 300, "#ffc060", .5)
    # floor
    b += vgrad(0, 690, W, 210, "#2a1c14", "#0e0808")
    for k in range(9):
        b += line(0, 690 + k * 26, W, 690 + k * 28, "#000", 2, op(.4))
    for k in range(-6, 14):
        b += line(k * 130 + 200, 690, k * 220 - 100, 900, "#000", 2, op(.3))
    b += path("M300 900 L560 690 L900 690 L1100 900 Z", "#e8b050", op(.12))
    # the girl, kneeling, seen from behind
    gx, gy = 700, 880
    b += ell(gx, gy - 4, 120, 18, "#000", op(.5))
    b += path(f"M{gx-110} {gy} C{gx-96} {gy-70} {gx-60} {gy-130} {gx-46} {gy-200} L{gx+46} {gy-200} C{gx+60} {gy-130} {gx+100} {gy-70} {gx+116} {gy} Z", "#8a8c92")
    b += path(f"M{gx-110} {gy} C{gx-80} {gy-30} {gx+80} {gy-30} {gx+116} {gy}", "none", "#5a5c62", 8)
    b += path(f"M{gx-54} {gy-196} C{gx-60} {gy-250} {gx-40} {gy-296} {gx} {gy-296} C{gx+40} {gy-296} {gx+60} {gy-250} {gx+54} {gy-196} Z", "#a0a2a8")
    b += path(f"M{gx-48} {gy-210} C{gx-84} {gy-170} {gx-100} {gy-120} {gx-92} {gy-90}", "none", "#a0a2a8", 22)
    b += path(f"M{gx+48} {gy-210} C{gx+70} {gy-170} {gx+60} {gy-130} {gx+34} {gy-110}", "none", "#a0a2a8", 22)
    b += rect(gx - 9, gy - 316, 18, 24, SKIN2) + ell(gx, gy - 330, 25, 28, "#6a4a2a") + circ(gx, gy - 366, 15, "#6a4a2a")
    b += glow(gx, gy - 200, 260, "#ffc060", .22)
    # the parasol on the floor
    b += path(f"M{gx+200} {gy-10} L{gx+420} {gy-34} L{gx+426} {gy-22} Z", "#9a9ca2") + line(gx + 420, gy - 28, gx + 500, gy - 36, "#3a2a1a", 5) + path(f"M{gx+500} {gy-36} q18 -4 14 -22", "none", "#3a2a1a", 5)
    return b


def pic_22c():
    b = vgrad(0, 0, W, 900, "#2a1a10", "#150c08")
    b += "".join(line(0, y, W, y, "#000", 2, op(.35)) for y in range(30, 900, 46))
    for wx in (120, 820):
        ww, wh, wy = 660, 520, 90
        b += rect(wx - 22, wy - 22, ww + 44, wh + 44, "#4a301c", 6)
        b += vgrad(wx, wy, ww, wh, "#05070e", "#0c1426")
        b += rect(wx, wy + 300, ww, 220, "#05080f")
        # far bank
        b += path(f"M{wx} {wy+290} L{wx+ww} {wy+280} L{wx+ww} {wy+300} L{wx} {wy+305} Z", "#090c12")
    # (windows are drawn; now their contents)
    r = R(33)
    for wx in (120, 820):
        for _ in range(7):
            x, y = wx + r.uniform(30, 630), r.uniform(395, 590)
            col = r.choice(["#e0503a", "#4ac07a", "#ffd070", "#f08a40"])
            b += lampglow(x, y, 50, col, .7, 4) + ell(x, y + 18, 3, r.uniform(14, 34), col, op(.45))
        b += "".join(circ(wx + r.uniform(30, 630), r.uniform(110, 270), r.uniform(1, 2.4), "#f4efd8", op(.7)) for _ in range(28))
    # raft with a lantern (left window)
    b += rect(190, 520, 280, 16, "#2a1c12") + "".join(rect(200 + k * 36, 508, 20, 14, "#3a2818") for k in range(7)) + rect(360, 470, 6, 50, "#1a1210") + lampglow(363, 466, 90, "#ffb050", .8, 6)
    b += ell(363, 548, 7, 26, "#ffb050", op(.4))
    # steamer (right window)
    sx, sy = 960, 470
    b += rect(sx, sy + 30, 400, 40, "#e8e2d0", 4) + rect(sx + 30, sy - 4, 340, 36, "#d8d0b8", 4) + rect(sx + 90, sy - 36, 200, 34, "#c8c0a8", 3)
    b += "".join(rect(sx + 14 + k * 38, sy + 38, 22, 22, "#ffc873") for k in range(10)) + "".join(rect(sx + 44 + k * 38, sy + 2, 22, 22, "#ffc873") for k in range(8))
    b += rect(sx + 120, sy - 90, 34, 56, "#9a2a2a") + rect(sx + 224, sy - 90, 34, 56, "#9a2a2a") + rect(sx + 120, sy - 74, 34, 8, "#222") + rect(sx + 224, sy - 74, 34, 8, "#222")
    b += lampglow(sx + 10, sy - 6, 60, "#ff4030", .6, 5) + lampglow(sx + 390, sy - 6, 60, "#40d070", .6, 5)
    b += ell(sx + 200, sy + 110, 190, 22, "#ffc873", op(.12)) + "".join(ell(sx + 24 + k * 38, sy + 96 + (k % 2) * 8, 10, 24, "#ffc873", op(.25)) for k in range(10))
    b += path(f"M{sx-30} {sy+70} Q{sx+200} {sy+90} {sx+430} {sy+70}", "none", "#fff", 3, op(.25))
    b += path(f"M{sx+130} {sy-96} C{sx+80} {sy-140} {sx+30} {sy-130} {sx-30} {sy-150}", "none", "#6a6a74", 20, op(.5))
    # the plank sill and a table inside
    b += rect(0, 700, W, 200, "#1e120a") + rect(0, 700, W, 14, "#4a301c")
    b += glow(800, 640, 420, "#ff9a3a", .25)
    b += table(380, 760, 460, 140, "#e8e0cc") + g(path("M0 0 C-4 -50 -30 -60 -28 -110 L28 -110 C30 -60 4 -50 0 0 Z", "#3a6a4a") + rect(-5, -140, 10, 32, "#3a6a4a"), 300, 760, 1.0)
    b += lamp(520, 760, 1.1, "#c8603c", True) + ell(440, 764, 60, 10, "#dfe3ea") + circ(445, 744, 24, "#f8f6ee", op(.9))
    b += table(1230, 770, 400, 130, "#e0d8c4") + cup(1180, 772, 1.0) + cup(1290, 772, .9)
    return b


def pic_22d():
    b = vgrad(0, 0, W, 900, "#6a4224", "#3a2214")
    b += "".join(line(0, y, W, y, "#2a1608", 2, op(.35)) for y in range(20, 700, 40))
    b += "".join(rect(x, 0, 6, 700, "#2a1608", 0, op(.3)) for x in range(0, W, 200))
    # hot hanging lamps
    for lx, ly in ((300, 130), (760, 100), (1200, 130)):
        b += glow(lx, ly + 40, 380, "#ffb050", .85) + line(lx, 0, lx, ly - 20, "#222", 3) + path(f"M{lx-34} {ly+16} L{lx-12} {ly-20} L{lx+12} {ly-20} L{lx+34} {ly+16} Z", "#2a2a2a") + ell(lx, ly + 20, 22, 10, "#fff0c0")
    # stage (planks) in the left/centre
    b += rect(100, 470, 1000, 40, "#8a5a30") + rect(100, 506, 1000, 100, "#4a2c18") + "".join(line(100 + k * 90, 470, 100 + k * 90, 506, "#2a1608", 2) for k in range(12))
    b += rect(100, 200, 1000, 270, "#4a2c18", 0, op(.5))
    # back row, higher; front row
    shirts = ["#b83a34", "#2a5aa0", "#d8b040", "#b83a34", "#2a5aa0", "#b83a34"]
    hairs = ["#2a1c18", "#8a5a2a", "#d8b868", "#4a3020", "#2a1c18", "#8a5a2a"]
    for i in range(6):
        x = 200 + i * 150
        b += man(x, 440, .62, 1, coat=shirts[i], trousers="#1c1a22", hair=hairs[i], style="short", shirt=shirts[i], arm=[(30, 50), (60, 30)], arm2=[(-16, 60), (14, 40)], moust=hairs[i] if i % 2 else None)
        b += balalaika(x + 26, 440 - 80 * .62 - 20 * .62, -50, .46 * .9)
    for i in range(6):
        x = 150 + i * 150
        b += man(x, 500, .78, 1, coat=shirts[(i + 2) % 6], trousers="#1c1a22", hair=hairs[(i + 3) % 6], style="short", shirt=shirts[(i + 2) % 6], arm=[(30, 50), (62, 28)], arm2=[(-16, 60), (16, 40)], beard=(hairs[(i + 3) % 6], 22) if i % 3 == 1 else None)
        b += balalaika(x + 34, 500 - 80 * .78 - 20 * .78, -50, .46 * 1.1)
    # accordionist, big, in front of the stage, boots
    ax, ay = 1010, 760
    b += ell(ax + 12, ay + 4, 80, 12, "#000", op(.4))
    b += man(ax, ay, 1.18, 1, coat="#c8402e", trousers="#1c1a22", hair="#c8a050", style="short", shirt="#c8402e", arm=[(40, 56), (70, 100)], arm2=[(-30, 62), (-52, 100)])
    b += path(f"M{ax-36} {ay-30} L{ax-26} {ay-4} L{ax+6} {ay-4} L{ax+2} {ay-36} Z", "#0e0e12") + path(f"M{ax+20} {ay-30} L{ax+30} {ay-4} L{ax+66} {ay-4} L{ax+58} {ay-36} Z", "#0e0e12")
    b += rect(ax - 30, ay - 14, 24, 4, "#8a8a98", 2) + rect(ax + 34, ay - 14, 24, 4, "#8a8a98", 2) + ell(ax - 18, ay - 24, 4, 12, "#fff", op(.3))
    ay2 = ay - 1.18 * 140 - 1.18 * 40
    b += rect(ax - 90, ay2 + 60, 190, 88, "#3a1a1a", 6) + "".join(rect(ax - 80 + k * 22, ay2 + 62, 10, 84, "#c8a040", 0, op(.5)) for k in range(8))
    b += rect(ax - 94, ay2 + 52, 30, 104, "#14101a", 4) + rect(ax + 70, ay2 + 52, 30, 104, "#14101a", 4)
    # tables and customers (foreground, dark)
    for tx, ty in ((290, 810), (620, 840)):
        b += table(tx, ty, 300, 100, "#efe3c8") + rect(tx - 60, ty - 70, 12, 70, "#3a6a4a", 4) + rect(tx + 20, ty - 56, 14, 56, "#d8e0ec", 3) + cup(tx + 90, ty + 2, .8)
        b += ell(tx - 80, ty - 100, 30, 36, "#1c1418") + rect(tx - 118, ty - 70, 76, 80, "#1c1418", 20)
    # the door at the right, open to the night; a girl in a khaki cap from behind
    b += rect(1290, 190, 270, 640, "#10151e") + rect(1280, 180, 290, 650, "none", 0, 'stroke="#2a1608" stroke-width="22"')
    b += vgrad(1300, 200, 250, 620, "#1a2436", "#0a0e18") + rect(1300, 740, 250, 80, "#2a2c34")
    b += lampglow(1420, 330, 140, "#ffd88a", .5, 5)
    b += g(woman(0, 0, 1, 1, dress="#7a7a4a", hair="#4a3020", style="back", arm=[(8, 70), (6, 112)], arm2=[(-8, 70), (-4, 112)]), 1420, 840, 1.12, 1)
    b += g(path("M-30 -300 C-30 -340 40 -340 40 -300 Z", "#8a8a52") + rect(-34, -304, 76, 8, "#7a7a44", 3), 1420, 840 - 12, 1.12, 1)
    return b


def pic_22e():
    b = vgrad(0, 0, W, 560, "#101a2c", "#3a4a64")
    b += moon(1180, 130, 36, "#e8e8d8")
    b += stars(7, 40, 220)
    # houses: left and right rows, perspective
    for x0, x1, side in ((0, 520, -1), (1080, 1600, 1)):
        b += rect(x0, 160, x1 - x0, 520, "#222a3a") + rect(x0, 160, x1 - x0, 24, "#2e3648")
        for i in range(4):
            for j in range(3):
                xx = x0 + 40 + j * 150 if side < 0 else x0 + 40 + j * 150
                b += rect(xx, 230 + i * 100, 70, 62, "#ffc873" if (i * 3 + j) % 4 == 0 else "#10161f") + rect(xx - 6, 292 + i * 100, 82, 6, "#2e3648")
    b += rect(520, 400, 560, 280, "#2a3248") + "".join(rect(540 + k * 90, 430 + (k % 2) * 40, 40, 50, "#ffc873" if k % 3 == 0 else "#10161f") for k in range(6))
    # boulevard trees with young leaves
    b += rect(0, 560, W, 340, "#1a1e28")
    b += vgrad(0, 640, W, 260, "#2a3040", "#12151c")
    b += path("M0 900 L560 640 L1040 640 L1600 900 Z", "#323a4c", op(.7))
    for x, base, h in ((110, 720, 520), (400, 700, 440), (1200, 700, 440), (1490, 720, 520), (700, 670, 300), (930, 670, 300)):
        b += rect(x - h * .02, base - h, h * .04, h, "#14100e") + blobs(int(x), 20, x - h * .26, x + h * .26, base - h - h * .06, base - h * .62, ["#6aa050", "#86b860", "#4c8a3c", "#a2c870"], (h * .06, h * .12), (h * .04, h * .08), (.8, 1))
    for x, base, h in ((320, 790, 280), (1290, 790, 280), (590, 690, 170), (1020, 690, 170)):
        b += post_lamp(x, base, h, "#10141a", 1, True, "#f0e8b0") + ell(x, base + 30, 60, 160 * .3 + 24, "#f0e8b0", op(.12))
    # wet pavement reflections
    b += "".join(ell(x, 800 + (x % 5) * 5, 18, 80, "#f0e8b0", op(.12)) for x in (320, 1290, 590, 1020))
    b += "".join(ell(x, y, w, 8, "#8aa0c0", op(.22)) for x, y, w in ((700, 700, 160), (900, 740, 190), (500, 820, 220), (1100, 840, 200), (800, 880, 260)))
    # two men in coats saying goodbye
    b += man(700, 800, .9, 1, coat="#3a3a42", trousers="#201d28", hair="#2a1c18", style="short", moust="#2a1c18", arm=[(34, 50), (74, 70)], arm2=[(-8, 62), (4, 112)])
    b += hat_on(700, 800, .9, 1, col="#1c1a22", kind="bowler")
    b += man(860, 800, .9, -1, coat="#5a4a3a", trousers="#2a2420", hair="#8a6a3a", style="short", arm=[(34, 50), (74, 70)], arm2=[(-8, 62), (4, 112)])
    b += hat_on(860, 800, .9, -1, col="#3a2a20", kind="cap")
    b += glow(780, 700, 260, "#f0e8b0", .12)
    b += ell(780, 812, 130, 12, "#000", op(.35))
    return b


# ================================================================== XXIII
def pic_23a():
    b = vgrad(0, 0, W, 520, "#8ab4d8", "#f0e8cc")
    b += blobs(41, 8, 0, 1600, 60, 200, ["#ffffff"], (80, 190), (14, 30), (.5, .85))
    b += hill(450, "#7a9a7a", 42, 14) + hill(500, "#5a8a58", 43, 14)
    # the lake
    b += path("M0 560 C300 520 700 540 1000 560 C1300 580 1500 560 1600 570 L1600 740 C1100 700 500 720 0 740 Z", "#7aa6c0")
    b += path("M60 580 C400 566 800 576 1200 590", "none", "#d8ecf4", 3, op(.6)) + path("M200 650 C500 640 900 650 1300 660", "none", "#d8ecf4", 3, op(.5))
    # marsh banks and reeds
    b += path("M0 540 C300 510 700 530 1000 548 L1000 568 C600 560 300 566 0 576 Z", "#5a7a48")
    b += "".join(path(f"M{x} 560 q4 -30 {(x%3)*4-4} -50", "none", "#6a8a4a", 3) for x in range(40, 1100, 22))
    # bathing houses on the water
    for x, y, s in ((300, 590, 1.0), (560, 580, .85), (1230, 600, 1.1)):
        b += g(rect(-50, -60, 100, 60, "#a87a4a") + path("M-60 -58 L0 -92 L60 -58 Z", "#6a4a34") + rect(-12, -42, 24, 42, "#4a3024") + rect(-70, 0, 140, 10, "#6a4a34") + line(-60, 10, -60, 30, "#4a3024", 5) + line(60, 10, 60, 30, "#4a3024", 5), x, y, s)
        b += ell(x, y + 30 * s, 90 * s, 7, "#486a80", op(.5))
    # pine woods
    for x, base, h, sd in ((60, 700, 620, 1), (200, 680, 520, 2), (420, 640, 330, 3), (700, 640, 300, 4), (1000, 636, 330, 5), (1370, 690, 600, 6), (1520, 700, 680, 7), (1120, 650, 380, 8)):
        b += tall_pine(x, base, h, sd)
    b += vgrad(0, 700, W, 200, "#9ab070", "#5a7a40")
    b += path("M0 780 C500 740 1100 760 1600 740 L1600 900 L0 900 Z", "#c8a878", op(.7))
    # the Swedish-style house with a wide terrace
    hx, hy = 820, 760
    b += g(rect(-250, -200, 500, 200, "#e8d8a8") + path("M-280 -196 L-190 -330 L190 -330 L280 -196 Z", "#a8483a") + rect(-250, -200, 500, 10, "#b8984a")
           + "".join(rect(-220 + i * 106, -160, 56, 80, "#2a3a4a") + line(-192 + i * 106, -160, -192 + i * 106, -80, "#e8d8a8", 4) + line(-220 + i * 106, -120, -164 + i * 106, -120, "#e8d8a8", 4) for i in range(5))
           + rect(-330, -30, 660, 30, "#c8b888") + rect(-330, -46, 660, 14, "#d8c898") + "".join(rect(-320 + k * 40, -90, 6, 60, "#f0e8d0") for k in range(17)) + rect(-330, -94, 660, 8, "#f0e8d0")
           + rect(-60, -330, 14, 60, "#6a4a34") + path("M-40 -328 L40 -328 L40 -282 L-40 -282 Z", "#8a3a30", op(0)), hx, hy, 1.0)
    b += rect(hx - 340, hy, 680, 60, "#b09870", 0, op(.5))
    # flower beds
    cols = ["#d83a4a", "#f0a030", "#f4efe2", "#a050b0", "#e86a8a"]
    r = R(48)
    for bx, bw in ((hx - 480, 340), (hx + 140, 340)):
        b += ell(bx + bw / 2, 830, bw / 2, 36, "#3a5a30")
        for _ in range(60):
            b += circ(bx + r.uniform(0, bw), r.uniform(804, 850), r.uniform(5, 11), r.choice(cols))
    b += "".join(circ(40 + (k * 83) % 560, 850 + (k * 7) % 40, 7, cols[k % 5]) for k in range(14))
    b += glow(1300, 80, 300, "#fff4c0", .5)
    return b


def pic_23c():
    b = vgrad(0, 0, W, 900, "#0c0c14", "#14121a")
    vp = (800, 400)
    # corridor walls in perspective
    b += path("M0 0 L520 250 L520 620 L0 900 Z", "#1c1a26") + path("M1600 0 L1080 250 L1080 620 L1600 900 Z", "#1a1824")
    b += path("M0 0 L1600 0 L1080 250 L520 250 Z", "#0e0d14")
    b += path("M0 900 L520 620 L1080 620 L1600 900 Z", "#241a18")
    b += path("M520 250 L1080 250 L1080 620 L520 620 Z", "#101018")
    # runner on the floor
    b += path("M300 900 L690 620 L910 620 L1300 900 Z", "#4a2a34") + path("M330 900 L700 626 L720 626 L370 900 Z", "#c79a4a", op(.35))
    # doors on both sides
    for k, (x, y0, y1, w) in enumerate(((60, 120, 780, 90), (270, 190, 700, 60), (400, 225, 660, 40))):
        for side in (1, -1):
            xx = x if side > 0 else 1600 - x - w
            b += path(f"M{xx} {y0} L{xx+w} {y0+ (30 if side>0 else -30)*0 + (y1-y0)*.04:.0f} L{xx+w} {y1-(y1-y0)*.04:.0f} L{xx} {y1} Z", "#3a2a22") if False else ""
    for side in (1, -1):
        for (xa, xb, ya, yb) in ((60, 200, 100, 800), (270, 350, 190, 700), (400, 450, 230, 650)):
            pts = [(xa, ya), (xb, ya + (yb - ya) * .0), (xb, yb), (xa, yb)]
            if side < 0:
                pts = [(1600 - x, y) for x, y in pts]
            b += path("M" + " L".join(f"{x} {y}" for x, y in pts) + " Z", "#33241c") + path("M" + " L".join(f"{x} {y}" for x, y in pts) + " Z", "none", "#6a4a34", 3)
    # the clock
    cx = 1330
    b += path("M1250 190 L1420 190 L1400 780 L1270 780 Z", "#2a1a12") + path("M1270 780 L1400 780 L1420 900 L1250 900 Z", "#1a100c", op(.0))
    b += circ(1335, 300, 52, "#e8e0c8") + circ(1335, 300, 52, "none", 'stroke="#c79a4a" stroke-width="6"') + line(1335, 300, 1335, 262, "#17121a", 4) + line(1335, 300, 1362, 310, "#17121a", 4)
    b += rect(1300, 470, 70, 230, "#1a100c", 4) + line(1335, 480, 1335, 640, "#c79a4a", 3) + circ(1335, 650, 18, "#c79a4a")
    # open glass door / window at the end, onto a balcony with the pale June dawn
    b += rect(560, 270, 480, 340, "#1a1a26") + vgrad(580, 290, 440, 320, "#dcd4c8", "#e8e0d4")
    b += vgrad(580, 290, 440, 200, "#a8b8d0", "#f4e8d0") + path("M580 490 L1020 490 L1020 610 L580 610 Z", "#7a8a6a", op(.6))
    b += rect(580, 470, 440, 14, "#3a3a44") + "".join(rect(590 + k * 28, 484, 6, 126, "#2a2a34") for k in range(16)) + rect(580, 600, 440, 12, "#2a2a34")
    b += path("M720 370 q30 -50 70 -10 q20 -30 60 0 q40 -10 50 30 L720 390 Z", "#8a9a7a", op(.7))
    b += path("M580 290 L630 280 L630 600 L580 610 Z", "#2a2a34", op(.9))
    b += glow(800, 460, 520, "#e8f0f8", .55)
    b += path("M600 900 L980 900 L1010 620 L760 620 Z", "#d8e4f0", op(.18)) + path("M690 620 L910 620 L1020 900 L580 900 Z", "#d8e4f0", op(.16))
    # the man in a dressing gown, seen from behind, creeping
    b += ell(780, 712, 70, 9, "#000", op(.4))
    b += man(780, 710, .62, 1, coat="#5a2a3a", trousers="#5a2a3a", hair="#2a1c18", style="back", arm=[(10, 70), (4, 118)], arm2=[(-12, 70), (-12, 118)])
    b += g(path("M-36 -150 L36 -150 L48 -8 L-52 -8 Z", "#6a3446") + path("M-36 -150 L-30 -8", "none", "#3a1a26", 3), 780, 710, .62)
    b += glow(780, 520, 190, "#e8f0f8", .25)
    return b


# ================================================================== XXIV
def pic_24a():
    b = rect(0, 0, W, H, "#3a2418")
    b += "".join(rect(x, 0, 4, 560, "#2a160c", 0, op(.5)) for x in range(0, W, 80))
    b += rect(0, 0, W, 90, "#2a160c") + rect(0, 86, W, 8, "#c79a4a", 0, op(.5))
    # window with the snowy pine forest sliding
    wx, wy, ww, wh = 400, 120, 800, 400
    b += rect(wx - 22, wy - 22, ww + 44, wh + 44, "#1a0e08", 6) + vgrad(wx, wy, ww, wh, "#b8c8dc", "#eef0f4")
    b += rect(wx, wy + 270, ww, 130, "#e8eef6")
    for x, h, sd in ((wx + 40, 340, 1), (wx + 190, 380, 2), (wx + 350, 320, 3), (wx + 520, 400, 4), (wx + 690, 350, 5), (wx + 120, 230, 6), (wx + 440, 240, 7), (wx + 610, 260, 8)):
        b += pine(x, wy + 390, h, sd, ("#2a4a3a", "#365a46", "#203a2e"), snow=True)
    b += "".join(line(wx + 10 + (k * 97) % 760, wy + 60 + (k * 53) % 300, wx + 120 + (k * 97) % 760, wy + 60 + (k * 53) % 300, "#fff", 2, op(.45)) for k in range(14))
    b += line(wx + ww / 2 + 100, wy, wx + ww / 2 + 100, wy + wh, "#1a0e08", 10) + rect(wx - 30, wy + wh + 14, ww + 60, 18, "#4a2a18")
    b += rect(wx, wy + 8, ww, 24, "#1a0e08", 0, op(.35))
    # red velvet sofas
    b += rect(60, 520, 1480, 90, "#7a1a28", 18) + path("M60 520 Q800 470 1540 520 L1540 590 L60 590 Z", "#8a2234")
    b += "".join(circ(100 + k * 64, 548 + (k % 2) * 20, 5, "#c79a4a") for k in range(23))
    b += rect(40, 600, 1520, 120, "#6a1420", 18) + rect(40, 700, 1520, 40, "#2a0e12") + "".join(rect(60 + k * 40, 612, 3, 90, "#3a0a12", 0, op(.5)) for k in range(37))
    b += rect(0, 740, W, 160, "#2a1612") + rect(0, 740, W, 10, "#c79a4a", 0, op(.4))
    # lamp on the wall
    b += lampglow(300, 220, 340, "#ffc873", .6, 12) + rect(290, 232, 20, 40, "#8a6a30") + path("M274 220 L326 220 L316 196 L284 196 Z", "#c8603c")
    b += lampglow(1360, 220, 280, "#ffc873", .45, 10) + rect(1350, 232, 20, 40, "#8a6a30")
    # the lady lying, face turned away to the back
    b += ell(1250, 560, 230, 40, "#6a4a6a") + path("M1030 520 C1130 480 1330 480 1440 520 L1460 580 C1330 600 1150 600 1030 580 Z", "#7a5a7a") + path("M1040 560 C1180 540 1380 540 1450 566", "none", "#5a3a5a", 6)
    b += rect(1406, 482, 70, 90, "#d8c8b8", 20, op(.25)) + ell(1470, 510, 34, 38, "#5a3a22") + path("M1500 520 C1520 560 1500 590 1470 590", "none", "#5a3a22", 20)
    b += ell(1010, 556, 38, 22, "#2a2a30")
    # the schoolboy, alone, at the left
    b += man(250, 750, .66, 1, coat="#3a4a66", trousers="#2a3248", hair="#6a4a2a", style="short", sit=True, arm=[(14, 56), (34, 90)], arm2=[(-4, 62), (14, 88)], shirt="#d8d8e0")
    b += g(rect(-12, -290, 26, 12, "#c8c0b0", 3) + path("M-22 -276 C-22 -300 36 -300 36 -276 Z", "#3a4a66") + rect(-22, -280, 58, 8, "#d8b040", 2), 250, 750, .66)
    # the tall man in a reindeer fur coat
    mx = 830
    b += man(mx, 800, 1.18, 1, coat="#8a7a66", trousers="#4a3a2c", hair="#a8a090", style="short", beard=("#a8a090", 30), wide=1.5, tall=1.08, arm=[(30, 70), (50, 120)], arm2=[(-8, 74), (6, 120)])
    r = R(88)
    for _ in range(60):
        x, y = r.uniform(-60, 60), r.uniform(-360, -150)
        b += g(line(0, 0, r.uniform(-7, 7), 14, r.choice(["#b8a890", "#6a5a46", "#a89880"]), 3), mx + x * 1.18 * 1.5 * .8, 800 + y * 1.18, 1.0)
    b += g(path("M-56 -246 C-30 -262 30 -262 60 -246 L56 -230 C30 -240 -30 -240 -56 -230 Z", "#cdbfa6"), mx, 800, 1.18 * 1.08)
    b += g(ell(6, -366, 36, 18, "#6a5a46") + ell(6, -356, 34, 8, "#8a7a66"), mx, 800, 1.18 * 1.08)
    b += glow(mx, 520, 380, "#ffc873", .2)
    return b


def pic_24b():
    b = vgrad(0, 0, W, 560, "#7a8aa6", "#dcdfe6")
    b += glow(1100, 330, 420, "#fff0d0", .5)
    # far pines
    for i in range(16):
        b += pine(40 + i * 110, 540, 300 + (i * 37) % 80, i + 1, ("#2c4a40", "#35584a", "#243e36"), snow=True)
    b += vgrad(0, 520, W, 380, "#e4eaf2", "#9aa8c0")
    # the road cut through the forest, perspective
    b += path("M600 520 L1000 520 L1500 900 L100 900 Z", "#d0d8e6") + path("M700 540 L880 540 L700 900 L420 900 Z", "#a8b4cc", op(.5)) + path("M900 540 L960 540 L1200 900 L980 900 Z", "#a8b4cc", op(.5))
    # tall pines near, framing
    for x, h, sd in ((80, 900, 21), (250, 780, 22), (420, 640, 23), (1180, 640, 24), (1350, 780, 25), (1530, 900, 26)):
        b += pine(x, 640 + (h - 600) * .3, h, sd, ("#1c3a30", "#264a3c", "#16302a"), snow=True)
    # snow on the ground drifts
    b += path("M0 700 C300 660 500 700 700 690 L520 900 L0 900 Z", "#eef2f8", op(.8)) + path("M1600 700 C1300 670 1100 700 900 690 L1100 900 L1600 900 Z", "#eef2f8", op(.8))
    # troika: sleigh, three horses, driver, the boy in a huge fur coat
    sy = 780
    horses = ""
    for k, (hx, off) in enumerate(((1060, 0), (1220, 14), (1380, 0))):
        horses += horse(hx, sy - 18 + off * .4, .62, 1, "#9a9ca6" if k != 1 else "#8a8c96")
    b += path(f"M700 {sy} Q780 {sy+20} 1020 {sy-4}", "none", "#e4eaf2", 10, op(.9))
    b += horses
    b += "".join(line(1000 + k * 12, sy - 150 + (k % 3) * 40, 1360 + k * 12, sy - 150 + (k % 3) * 40, "#fff", 2, op(.0)) for k in range(0))
    # the sleigh body
    b += path(f"M600 {sy-40} Q600 {sy-120} 660 {sy-120} L880 {sy-120} Q960 {sy-120} 960 {sy-40} Z", "#3a2a22") + path(f"M590 {sy-40} L980 {sy-40}", "none", "#c79a4a", 6)
    b += path(f"M560 {sy+4} Q560 {sy-10} 610 {sy-10} L990 {sy-4}", "none", "#1c1814", 8) + path(f"M560 {sy+4} Q548 {sy-20} 566 {sy-34}", "none", "#1c1814", 8)
    # coachman at the front (back to us), the boy in the fur coat behind him
    b += man(900, sy - 40, .58, 1, coat="#4a4238", trousers="#2a2420", hair="#6a4a30", style="back", sit=True, wide=1.2, arm=[(30, 60), (60, 80)], arm2=[(10, 70), (40, 86)])
    b += g(ell(6, -300, 30, 16, "#3a2a20"), 900, sy - 40, .58)
    b += g(path("M-70 0 C-90 -120 -50 -230 0 -240 C50 -230 90 -120 70 0 Z", "#6a5238") + "".join(line(-60 + k * 12, -190 + (k % 4) * 36, -56 + k * 12, -176 + (k % 4) * 36, "#8a7258", 4) for k in range(10)), 740, sy - 40, .82)
    b += g(ell(0, -250, 34, 38, "#d8b8a0") + path("M-34 -250 C-44 -296 40 -300 36 -246 C20 -270 -20 -268 -34 -250 Z", "#7a5a38") + line(-12, -250, -2, -248, "#5a3a24", 3) + line(8, -250, 18, -248, "#5a3a24", 3) + ell(0, -214, 52, 28, "#6a5238"), 740, sy - 40, .82)
    # snow spray behind and glow
    b += "".join(ell(560 - k * 40, sy + 4 + (k % 3) * 6, 50 - k * 4, 8, "#fff", op(.5 - k * .05)) for k in range(6))
    b += ell(1000, sy + 12, 560, 14, "#6a7a98", op(.35))
    return b


# ================================================================== XXV
def oak(x, base, h, seed, trunk="#2e2420", snow=True):
    r = R(seed)
    w = h * .16
    b = path(f"M{x-w:.0f} {base} C{x-w*.5:.0f} {base-h*.2:.0f} {x-w*.5:.0f} {base-h*.4:.0f} {x-w*.35:.0f} {base-h*.55:.0f} L{x+w*.35:.0f} {base-h*.55:.0f} C{x+w*.5:.0f} {base-h*.4:.0f} {x+w*.5:.0f} {base-h*.2:.0f} {x+w:.0f} {base} Z", trunk)
    b += path(f"M{x-w*.3:.0f} {base-h*.1:.0f} C{x-w*.2:.0f} {base-h*.3:.0f} {x-w*.3:.0f} {base-h*.45:.0f} {x-w*.2:.0f} {base-h*.55:.0f}", "none", "#4a3c34", 6, op(.5))
    for k in range(7):
        a = -150 + k * 50 + r.uniform(-12, 12)
        L = h * r.uniform(.35, .55)
        x0, y0 = x + r.uniform(-.15, .15) * w, base - h * .55
        ex, ey = x0 + math.cos(math.radians(a)) * L, y0 + math.sin(math.radians(a)) * L * .9
        mx, my = (x0 + ex) / 2 + r.uniform(-30, 30), (y0 + ey) / 2 + r.uniform(-20, 20) - 20
        b += path(f"M{x0:.0f} {y0:.0f} Q{mx:.0f} {my:.0f} {ex:.0f} {ey:.0f}", "none", trunk, max(6, w * .3))
        for j in range(3):
            a2 = a + r.uniform(-50, 50)
            e2x, e2y = ex + math.cos(math.radians(a2)) * L * .4, ey + math.sin(math.radians(a2)) * L * .4
            b += path(f"M{ex:.0f} {ey:.0f} L{e2x:.0f} {e2y:.0f}", "none", trunk, max(3, w * .12))
        if snow:
            b += path(f"M{x0:.0f} {y0-4:.0f} Q{mx:.0f} {my-6:.0f} {ex:.0f} {ey-5:.0f}", "none", "#e8eef6", max(3, w * .08), op(.75))
    return b


def pic_25a():
    b = vgrad(0, 0, W, 560, "#aab4c2", "#e0e2e4")
    b += blobs(51, 10, 0, 1600, 40, 260, ["#c8ced6", "#d8dce0"], (100, 220), (20, 40), (.5, .8))
    b += vgrad(0, 520, W, 380, "#e8edf4", "#aab8cc")
    # distant ruin of the big house: long dark windowless shape, columns, broken roof
    hx, hy = 1180, 540
    b += g(rect(-210, -90, 420, 90, "#3a3a44") + path("M-210 -90 L-150 -150 L-60 -110 L10 -160 L100 -120 L210 -90 Z", "#2e2e38") + "".join(rect(-196 + k * 38, -96, 12, 96, "#4a4a54") for k in range(10)) + rect(-30, -150, 60, 60, "#2a2a34"), hx, hy, 1.0)
    b += rect(hx - 240, hy - 2, 480, 12, "#e8edf4", 0, op(.9))
    b += blobs(52, 14, 700, 1500, 500, 560, ["#8a929c"], (50, 110), (14, 26), (.25, .45))
    # felled garden: stumps and buried bare wasteland
    for x, y in ((860, 640), (980, 610), (1100, 670), (700, 660), (1300, 640), (1440, 690), (1220, 610)):
        b += ell(x, y, 22, 8, "#e8eef6") + rect(x - 18, y, 36, 16, "#4a3a30") + ell(x, y - 2, 22, 8, "#c8a878", op(.7))
    b += path("M0 800 C400 740 900 770 1600 730 L1600 900 L0 900 Z", "#f4f7fb", op(.9)) + path("M0 840 C300 810 700 830 1100 800", "none", "#c4d0e0", 5)
    # the hut under the oaks
    hx, hy = 420, 700
    b += oak(220, 740, 640, 53) + oak(620, 735, 560, 54)
    b += g(rect(-120, -110, 240, 110, "#6a5036") + path("M-146 -104 L-96 -168 L96 -168 L146 -104 Z", "#e8eef6") + path("M-146 -104 L-146 -92 L146 -92 L146 -104 Z", "#c8a878", op(.0))
           + rect(-86, -84, 40, 40, "#1a1a20") + rect(36, -76, 44, 76, "#3a2a20") + rect(-130, -116, 260, 14, "#e8eef6", 0, op(.8))
           + "".join(line(-120, -100 + k * 22, 120, -100 + k * 22, "#3a2a1a", 2, op(.5)) for k in range(5)) + rect(60, -190, 26, 40, "#4a3a30") + ell(73, -196, 20, 7, "#e8eef6"), hx, hy, 1.0)
    b += ell(hx + 56, hy + 6, 70, 10, "#c4d0e0", op(.7)) + path(f"M{hx+56} {hy+10} Q{hx+200} {hy+90} {hx+420} {hy+110}", "none", "#bfcadb", 24, op(.8))
    b += oak(120, 800, 760, 55, snow=True)
    return b


def interior_hut(seed=1):
    b = rect(0, 0, W, 900, "#2a1810") + "".join(rect(0, y, W, 4, "#140a06", 0, op(.7)) for y in range(60, 720, 76))
    b += "".join(rect(x, 0, 10, 700, "#140a06", 0, op(.35)) for x in (200, 700, 1300))
    b += rect(0, 700, W, 200, "#1c100a") + rect(0, 696, W, 8, "#3a2418")
    # stove corner at right back
    b += rect(1280, 160, 320, 560, "#7a6a58") + rect(1280, 160, 320, 560, "#3a2a20", 0, op(.4)) + rect(1320, 480, 100, 110, "#140a06", 8)
    b += rect(1400, 260, 200, 20, "#4a3020") + rect(1380, 200, 220, 14, "#3a2416")
    return b


def splinter(x, y, s=1.0):
    """iron holder (stand) with a burning splinter, over a tub of water; (x, y) = floor."""
    out = ""
    out += glow(x, y - 280 * s, 560 * s, "#ff9a3a", .75) + glow(x, y - 280 * s, 220 * s, "#ffd070", .6)
    b = line(0, 0, 0, -250, "#14100e", 8) + path("M0 -250 q20 -10 22 -30 L30 -30", "none", "#14100e", 8) + path("M26 -34 L70 -52", "none", "#3a2a1a", 5)
    b += path("M70 -52 C80 -76 62 -90 70 -116 C88 -94 98 -74 88 -54 Z", "#ffb040") + path("M72 -56 C76 -76 70 -86 72 -100 C82 -86 86 -72 82 -58 Z", "#fff0a0")
    b += ell(46, 14, 62, 16, "#2a1c14") + path("M-16 14 L-10 -26 L100 -26 L106 14 Z", "#4a3020") + ell(46, -26, 56, 12, "#101a2a") + ell(46, -26, 40, 7, "#ff9a3a", op(.5))
    return out + g(b, x, y, s)


def bench(x, y, w, col="#4a2e1c"):
    return rect(x, y, w, 18, col, 5) + rect(x + 14, y + 18, 14, 100, col) + rect(x + w - 28, y + 18, 14, 100, col)


def pic_25b():
    b = interior_hut()
    # window white with snow (left)
    wx, wy, ww, wh = 210, 150, 330, 300
    b += rect(wx - 18, wy - 18, ww + 36, wh + 36, "#4a3020", 4) + vgrad(wx, wy, ww, wh, "#a8b4c6", "#e8eef6")
    b += blobs(61, 40, wx, wx + ww, wy + 60, wy + wh, ["#ffffff", "#e8eef6"], (14, 30), (8, 14)) + "".join(circ(wx + (k * 71) % ww, wy + (k * 43) % wh, 3, "#fff", op(.7)) for k in range(30))
    b += rect(wx + ww / 2 - 5, wy, 10, wh, "#4a3020") + rect(wx, wy + wh * .5 - 5, ww, 10, "#4a3020") + rect(wx - 30, wy + wh + 14, ww + 60, 16, "#5a3a24")
    b += glow(wx + ww / 2, wy + wh / 2, 330, "#cfdaf0", .25)
    # the table with a white cloth, nuts, gingerbread
    b += table(760, 560, 520, 200, "#f2ece0")
    r = R(62)
    for _ in range(16):
        b += ell(r.uniform(560, 680), r.uniform(552, 578), 9, 6, "#9a6a34") + ell(r.uniform(560, 680), r.uniform(552, 574), 3, 2, "#c89a58")
    b += g(rect(-60, -10, 120, 18, "#b88a4a", 3) + rect(-52, -22, 108, 14, "#a47a3c", 3) + "".join(circ(-34 + k * 26, -14, 3, "#f4efe2") for k in range(4)), 800, 566, 1.0)
    b += g(path("M0 0 L-6 -48 L22 -48 L18 0 Z", "#2a5a3a") + rect(-2, -66, 20, 20, "#2a5a3a"), 940, 564, 1.0) + ell(900, 566, 18, 6, "#dfe3ea") + g(ell(0, 4, 14, 5, "#dfe3ea") + path("M-9 -14 L9 -14 L7 3 L-7 3 Z", "#f4efe2", op(.8)), 990, 566, 1.0)
    # bench and the woman in a lilac sarafan, coral necklace, seated before the window
    b += bench(250, 560, 420)
    b += woman(480, 590, 1.0, 1, dress="#9a7ab0", hair="#5a3a22", style="long", sit=True, arm=[(20, 60), (60, 70)], arm2=[(10, 56), (50, 78)], collar="#f0ece0")
    b += g(path("M-14 -272 Q6 -240 24 -272", "none", "#e0503a", 6) + "".join(circ(-12 + k * 6, -266 + (6 - abs(k - 3) * 2) * 2.6, 3.4, "#e0503a") for k in range(7)), 480, 590, 1.0)
    # splinter in the iron holder near the stove
    b += splinter(1220, 770, 1.15)
    b += glow(1100, 560, 520, "#ff9a3a", .22)
    # icon corner, small
    b += rect(1010, 120, 120, 150, "#4a2a14", 4) + rect(1022, 132, 96, 126, "#a8802a") + circ(1070, 170, 18, "#d8b890") + lampglow(1070, 290, 70, "#ff7040", .5, 4)
    return b


def pic_25c():
    b = interior_hut()
    # the low doorway with snow and darkness, at the left
    b += rect(100, 200, 330, 540, "#0a0e18") + vgrad(110, 210, 310, 520, "#0a1020", "#3a4a66")
    b += "".join(line(120 + (k * 53) % 290, 220 + (k * 71) % 480, 100 + (k * 53) % 290, 240 + (k * 71) % 480, "#fff", 3, op(.7)) for k in range(26)) + "".join(circ(130 + (k * 61) % 280, 230 + (k * 47) % 480, 3, "#fff", op(.8)) for k in range(22))
    b += rect(430, 190, 18, 560, "#4a3020") + rect(90, 190, 18, 560, "#4a3020") + rect(90, 180, 360, 24, "#4a3020") + rect(120, 744, 300, 14, "#e8eef6", 0, op(.8))
    # a lintel hook
    b += path("M260 204 L260 232 q10 14 -4 20", "none", "#14100e", 6)
    # the table with white cloth, bench with the officer, woman with lowered eyes
    b += table(1000, 580, 400, 180, "#f2ece0") + ell(940, 572, 14, 5, "#9a6a34") + ell(1040, 574, 24, 7, "#b88a4a") + g(path("M0 0 L-6 -42 L20 -42 L16 0 Z", "#2a5a3a"), 1090, 574, 1.0)
    b += bench(560, 590, 300)
    b += man(640, 640, 1.0, 1, coat="#2f4a38", trousers="#1c2420", hair="#6a4a2a", style="short", moust="#6a4a2a", sit=True, arm=[(20, 50), (50, 72)], arm2=[(0, 60), (24, 84)], shirt="#c8402e")
    b += g(rect(-4, -224, 14, 26, "#c79a4a", 3) + rect(-10, -226, 28, 4, "#e0c060"), 640, 640, 1.0, 1)
    b += woman(1150, 640, 1.0, -1, dress="#9a7ab0", hair="#5a3a22", style="long", sit=True, tilt=-6, arm=[(20, 60), (50, 70)], arm2=[(10, 56), (44, 78)])
    b += g(path("M-14 -272 Q6 -240 24 -272", "none", "#e0503a", 6) + "".join(circ(-12 + k * 6, -266 + (6 - abs(k - 3) * 2) * 2.6, 3.4, "#e0503a") for k in range(7)), 1150, 640, 1.0, -1)
    # Lavr, huge, shaggy with snow, in the doorway
    b += glow(300, 560, 360, "#ff9a3a", .25)
    b += man(290, 756, 1.32, 1, coat="#a89878", trousers="#3a2c22", hair="#4a3424", style="short", beard=("#4a3424", 42), wide=1.65, tall=1.08, arm=[(34, 70), (46, 118)], arm2=[(-8, 74), (-4, 120)], moust="#4a3424")
    b += g(ell(6, -366, 44, 24, "#c8c0b0") + ell(6, -352, 42, 8, "#e8eef6") + ell(-30, -330, 16, 30, "#a89878"), 290, 756, 1.32 * 1.08)
    b += g(path("M-76 -280 C-50 -300 70 -300 90 -270 L110 -80 L-80 -80 Z", "#e8eef6", op(.35)) + rect(-60, -180, 150, 14, "#3a7a3a", 4), 290, 756, 1.32)
    b += "".join(circ(190 + (k * 41) % 240, 400 + (k * 67) % 300, 3.2, "#fff", op(.8)) for k in range(24))
    b += splinter(1400, 760, 1.2)
    b += glow(900, 480, 700, "#ff9a3a", .16)
    return b


def pic_25d():
    b = vgrad(0, 0, W, 560, "#8e98a6", "#d4d8dc")
    b += blobs(71, 10, 0, 1600, 30, 280, ["#a4adb8", "#c0c6ce"], (100, 240), (20, 44), (.5, .8))
    b += vgrad(0, 500, W, 400, "#e4e9f0", "#9aa8be")
    # village far: the hut under oaks, silent and shut
    b += oak(1180, 560, 300, 72) + oak(1340, 552, 260, 73)
    b += g(rect(-60, -52, 120, 52, "#5a4632") + path("M-72 -50 L-48 -86 L48 -86 L72 -50 Z", "#e8eef6") + rect(14, -40, 22, 40, "#2a1e16") + rect(-44, -42, 18, 18, "#1a1a20"), 1250, 560, 1.0)
    for x, y, s in ((1480, 540, .7), (960, 548, .55), (840, 546, .5)):
        b += snow_roof_house(x, y, s, "#4a3a2c")
    b += hill(560, "#aab4c4", 74, 8)
    # trampled track and deep snow
    b += path("M0 880 C300 800 600 720 900 640 L1000 636 C700 730 460 820 300 900 Z", "#c0cade")
    b += path("M0 840 C200 790 500 780 700 790 L700 900 L0 900 Z", "#f0f4fa", op(.7))
    for k in range(6):
        b += ell(180 + k * 120, 770 - k * 20, 60, 6, "#a8b4cc", op(.5))
    # the rider galloping, with spray of snow
    b += "".join(ell(300 - k * 40 + (k % 2) * 10, 700 + (k * 9) % 36, 50 - k * 4, 12 - k * .8, "#fff", op(.8 - k * .1)) for k in range(7))
    b += horse(560, 740, 1.05, 1, "#4a3426")
    b += man(540, 580, .62, 1, coat="#3a3a42", trousers="#2a2420", hair="#6a4a2a", style="short", sit=True, arm=[(40, 40), (90, 10)], arm2=[(30, 40), (70, 20)], tilt=10)
    b += path("M600 440 Q640 400 660 430", "none", "#e8eef6", 10, op(.8)) if False else ""
    b += "".join(ell(x, y, 22, 7, "#fff", op(.9)) for x, y in ((520, 770), (600, 764), (690, 776), (470, 760)))
    b += glow(1250, 520, 380, "#fff0d0", .25)
    return b


# ================================================================== XXVI
def pic_26a():
    b = vgrad(0, 0, W, 900, "#5a3a2c", "#2a1812")
    # tall windows with Nevsky Prospect, snow, trams, cabbies
    for k in range(3):
        wx = 120 + k * 500
        b += rect(wx - 14, 90, 400, 520, "#2a1a14", 6) + vgrad(wx, 100, 372, 500, "#10182a", "#2a3a5a")
        b += rect(wx, 330, 372, 270, "#1c2234") + rect(wx, 510, 372, 90, "#c8d0e0", 0, op(.5))
        b += "".join(rect(wx + 14 + (i % 4) * 84, 130 + (i // 4) * 60, 40, 36, "#ffc873" if (i * 5 + k) % 3 == 0 else "#0e1422") for i in range(12))
        b += line(wx + 186, 100, wx + 186, 600, "#2a1a14", 10)
        b += lampglow(wx + 60, 400, 120, "#ffe8a0", .6, 7) + lampglow(wx + 320, 420, 110, "#ffe8a0", .6, 6)
        b += "".join(circ(wx + (j * 47 + k * 13) % 360, 110 + (j * 37) % 480, 2.4, "#fff", op(.8)) for j in range(34))
    # tram and a cabby in the first window
    b += rect(150, 470, 240, 56, "#d8c27a", 5) + "".join(rect(160 + i * 38, 480, 26, 22, "#fff0b8") for i in range(6)) + glow(270, 500, 130, "#ffe8a0", .4)
    b += g(path("M0 0 L50 0 L50 -30 Q30 -44 0 -30 Z", "#2a1c18") + circ(14, 8, 10, "#222") + circ(40, 8, 10, "#222") + g(ell(0, 0, 14, 14, "#4a3a30") + ell(0, -22, 10, 12, "#d8b8a0"), 22, -44, 1), 620, 536, 1.0)
    b += "".join(rect(x, 600, 6, 300, "#e8d8a8", 0, op(.15)) for x in (30,))
    # a chandelier
    b += glow(800, 80, 520, "#ffd88a", .6) + line(800, 0, 800, 50, "#c79a4a", 4) + ell(800, 66, 100, 14, "#c79a4a") + "".join(lampglow(800 + k * 22, 62 + abs(k) * 3, 40, "#fff0b0", .9, 7) for k in range(-4, 5))
    for cx in (260, 1340):
        b += glow(cx, 70, 280, "#ffd88a", .5) + lampglow(cx, 60, 60, "#fff0b0", .8, 8)
    # the orchestra in the back-right: strings on a small dais
    b += rect(1000, 650, 520, 40, "#3a2418") + rect(1000, 650, 520, 8, "#c79a4a", 0, op(.4))
    for i, cx in enumerate((1060, 1160, 1260, 1360, 1460)):
        b += man(cx, 650, .42, 1, coat="#14121a", trousers="#14121a", hair=["#2a1c18", "#8a6a3a", "#5a4a3a", "#2a1c18", "#a89a8a"][i], style="short", sit=True, arm=[(30, 50), (60, 30)], arm2=[(10, 60), (40, 80)])
        b += g(ell(0, 0, 18, 24, "#8a4a24") + rect(-3, -60, 6, 50, "#2a1408") + line(-34, -30, 40, 0, "#c8b898", 2), cx + 28, 560, .5)
    # tables behind
    r = R(26)
    for i in range(6):
        x = 100 + i * 250
        b += table(x, 760, 120, 110, "#efe8d6", )
    # the main table: swarthy man in a blue suit eating soup
    tx, ty = 560, 790
    b += table(tx, ty, 420, 150, "#f4efe2")
    b += man(tx - 20, 900, 1.12, 1, coat="#2a4a8a", trousers="#1c2a50", hair="#14100e", style="short", moust="#14100e", sit=True, seat="#3a2214", arm=[(40, 60), (82, 74)], arm2=[(20, 70), (60, 80)], shirt="#f4efe2")
    b += table(tx, ty + 0, 420, 150, "#f4efe2")
    b += ell(tx + 80, ty - 2, 70, 14, "#dfe3ea") + ell(tx + 80, ty - 6, 52, 10, "#f8f6ee") + ell(tx + 80, ty - 8, 42, 7, "#c8803c") + path(f"M{tx+120} {ty-12} L{tx+176} {ty-40}", "none", "#c8c8d0", 4)
    b += rect(tx - 130, ty - 74, 16, 74, "#2a4a30", 4) + rect(tx - 100, ty - 40, 12, 40, "#d8e0ec", 3) + ell(tx - 10, ty + 2, 26, 6, "#dfe3ea")
    b += glow(tx + 80, ty - 80, 360, "#ffd88a", .22)
    return b


def pic_26c():
    b = vgrad(0, 0, W, 560, "#0e1424", "#34405a")
    # street canyon in perspective, vp (1160, 420)
    vp = (1180, 430)
    b += path("M0 0 L1040 330 L1040 560 L0 760 Z", "#1c2234") + path("M1600 0 L1300 330 L1300 560 L1600 640 Z", "#1a2032")
    b += path("M1040 330 L1300 330 L1300 560 L1040 560 Z", "#222a40")
    # windows left row
    for k in range(5):
        xa = 60 + k * 190
        sc = 1 - k * .12
        for fl in range(4):
            yy = 80 + fl * 120 * sc + k * 52
            b += rect(xa, yy + k * 30, 70 * sc, 70 * sc, "#ffc873" if (k + fl * 2) % 5 == 0 else "#0e1220")
    # the tall five-storey house ahead with a single lit window at the top
    hx = 1170
    b += rect(hx - 70, 150, 140, 410, "#2a3248") + rect(hx - 76, 142, 152, 14, "#3a4258")
    for fl in range(5):
        for c in range(2):
            lit = fl == 0 and c == 1
            b += rect(hx - 50 + c * 62, 172 + fl * 72, 34, 44, "#ffd070" if lit else "#10141f")
    b += glow(hx + 12, 194, 220, "#ffc060", .7)
    # ground, snow
    b += vgrad(0, 560, W, 340, "#8090aa", "#1c2234")
    b += path("M0 900 L1040 560 L1300 560 L1600 900 Z", "#6a7a98", op(.8)) + path("M300 900 L1100 570 L1230 570 L1500 900 Z", "#9aa8c0", op(.4))
    for x, h in ((80, 300), (560, 210), (860, 140)):
        b += post_lamp(x, 640 + h * .4, h, "#10141a", 1, True, "#ffe8a0")
    # the sleigh racing, plastered with snow
    sx, sy = 560, 800
    b += "".join(ell(sx - 420 + k * 24, sy + 4 + (k % 3) * 5, 90, 10, "#e8eef6", op(.5)) for k in range(0, 4))
    b += path(f"M{sx-300} {sy+8} L{sx-80} {sy+8}", "none", "#e8eef6", 12, op(.6))
    b += horse(sx + 300, sy - 10, .92, 1, "#7a5a48")
    b += path(f"M{sx-120} {sy+6} Q{sx-130} {sy-14} {sx-80} {sy-14} L{sx+160} {sy-8}", "none", "#1c1814", 8)
    b += path(f"M{sx-110} {sy-8} Q{sx-110} {sy-90} {sx-50} {sy-90} L{sx+120} {sy-90} Q{sx+170} {sy-90} {sx+170} {sy-10} Z", "#2a2420") + path(f"M{sx-100} {sy-90} L{sx-60} {sy-120} L{sx+100} {sy-120} L{sx+120} {sy-90} Z", "#e8eef6", op(.9))
    b += man(sx + 130, sy - 12, .72, 1, coat="#3a3a42", trousers="#2a2420", hair="#6a4a2a", style="back", sit=True, wide=1.2, arm=[(30, 50), (64, 70)], arm2=[(10, 56), (40, 74)])
    b += g(ell(6, -300, 30, 16, "#14121a") + ell(6, -288, 32, 6, "#e8eef6"), sx + 130, sy - 12, .72)
    b += man(sx - 10, sy - 14, .66, 1, coat="#5a4a3a", trousers="#2a2420", hair="#2a1c18", style="back", sit=True, arm=[(14, 56), (30, 80)], arm2=[(0, 60), (16, 84)])
    b += hat_on(sx - 10, sy - 14, .66, 1, 1.0, "#1c1a22", "bowler") if False else ""
    b += path(f"M{sx-120} {sy-120} L{sx+130} {sy-130}", "none", "#e8eef6", 8, op(.0))
    b += "".join(line(k * 41 % 1600, (k * 67) % 800, k * 41 % 1600 - 40, (k * 67) % 800 + 12, "#fff", 3, op(.7)) for k in range(70))
    b += glow(hx, 200, 400, "#ffc060", .12)
    return b


def pic_26e():
    b = vgrad(0, 0, W, 560, "#070c1c", "#1c2a4c")
    b += stars(8, 90, 380) + moon(300, 110, 26, "#eaeadc")
    b += vgrad(0, 540, W, 360, "#32415e", "#0c1222")
    # snowy fields, far dark forest line
    b += path("M0 560 C200 540 500 556 800 548 C1100 540 1400 556 1600 546 L1600 580 L0 590 Z", "#0a1020")
    b += "".join(pine(40 + i * 53, 566, 70 + (i * 37) % 40, i + 1, ("#0c1a22", "#10222a", "#0a141c")) for i in range(30))
    b += path("M0 640 C400 610 900 630 1600 600 L1600 900 L0 900 Z", "#c4cee0", op(.35))
    b += path("M0 700 C400 680 900 700 1600 690 L1600 740 L0 750 Z", "#9aa8c4", op(.4))
    # embankment and rails
    b += path("M0 700 L1600 660 L1600 720 L0 770 Z", "#1c2234")
    b += path("M0 740 L1600 698 L1600 704 L0 746 Z", "#14100e") + line(0, 748, 1600, 704, "#5a6070", 3) + line(0, 764, 1600, 722, "#5a6070", 3)
    b += "".join(line(k * 90 + 20, 774 - k * 2.4, k * 90 + 50, 748 - k * 2.4, "#000", 3, op(.4)) for k in range(18))
    # the train: locomotive on the right with plume; carriages streaming left, windows lit
    y0 = 640
    b += path("M1280 660 L1560 640 L1560 700 L1280 706 Z", "#10141c") + rect(1320, 590, 110, 70, "#14181f") + rect(1360, 570, 30, 26, "#0c0e14") + rect(1480, 596, 54, 46, "#1c2028")
    b += glow(1560, 676, 220, "#ffd070", .6) + circ(1566, 668, 12, "#fff0b0") + path("M1566 660 L1900 600 L1900 760 Z", "#ffe8a0", op(.15))
    b += path("M1380 570 C1340 500 1260 470 1160 420 C1020 360 880 380 760 330", "none", "#d8dce8", 60, op(.35)) + path("M1380 570 C1330 510 1230 470 1110 440", "none", "#e8ecf4", 40, op(.35))
    for k in range(7):
        xa = 1280 - (k + 1) * 190
        yy = 662 + (k + 1) * 190 * 0.0 - (xa - 1280) * (-0.0)
        # slope of the rail: y falls to the right (rises to the left): approximate
        yb = 660 + (1280 - xa) * .018
        b += rect(xa, yb - 80, 180, 78, "#1a2028", 3) + rect(xa, yb - 86, 180, 10, "#0e1218")
        for j in range(6):
            b += rect(xa + 10 + j * 28, yb - 66, 18, 30, "#ffd070") + glow(xa + 19 + j * 28, yb - 52, 50, "#ffc060", .4)
        b += path(f"M{xa} {yb-2} L{xa+180} {yb-2}", "none", "#0a0c12", 6) + circ(xa + 24, yb + 4, 8, "#14100e") + circ(xa + 156, yb + 4, 8, "#14100e")
    b += path("M0 780 L1280 700 L1280 740 L0 830 Z", "#ffd070", op(.12))
    b += "".join(line(k * 71 % 1300, 700 + (k * 13) % 120, k * 71 % 1300 + 90, 700 + (k * 13) % 120, "#e8eef6", 2, op(.3)) for k in range(18))
    return b


# ================================================================== XXVII
def pic_27a():
    b = vgrad(0, 0, W, 560, "#0c1428", "#3a4a6c")
    b += stars(9, 70, 300) + moon(1250, 150, 44, "#f0ecd8")
    b += glow(1250, 150, 400, "#d8e4f4", .3)
    b += vgrad(0, 560, W, 340, "#3a4a66", "#161c2c")
    b += path("M0 900 L560 570 L1040 570 L1600 900 Z", "#7a8aa8", op(.55))
    # buildings far
    b += rect(0, 380, 360, 200, "#1c2234") + rect(1240, 400, 360, 180, "#1a2032") + rect(560, 460, 480, 120, "#202840")
    b += "".join(rect(30 + k * 80, 420 + (k % 3) * 40, 28, 36, "#ffc873" if k % 4 == 0 else "#0e1422") for k in range(4)) + "".join(rect(1270 + k * 80, 440 + (k % 3) * 30, 28, 36, "#ffc873" if k % 3 == 1 else "#0e1422") for k in range(4))
    # frosted bare trees in rows (boulevard)
    def bare(x, base, h, seed):
        r = R(seed)
        o = rect(x - h * .018, base - h * .6, h * .036, h * .6, "#1a1618")
        for k in range(9):
            a = -90 + r.uniform(-65, 65)
            L = h * r.uniform(.25, .45)
            x0, y0 = x, base - h * r.uniform(.35, .7)
            ex, ey = x0 + math.cos(math.radians(a)) * L, y0 + math.sin(math.radians(a)) * L
            o += path(f"M{x0:.0f} {y0:.0f} Q{(x0+ex)/2+r.uniform(-20,20):.0f} {(y0+ey)/2:.0f} {ex:.0f} {ey:.0f}", "none", "#1a1618", max(3, h * .014))
            o += path(f"M{x0:.0f} {y0:.0f} Q{(x0+ex)/2+r.uniform(-20,20):.0f} {(y0+ey)/2:.0f} {ex:.0f} {ey:.0f}", "none", "#e8f0fa", max(1.5, h * .006), op(.7))
            for j in range(2):
                a2 = a + r.uniform(-60, 60)
                o += path(f"M{ex:.0f} {ey:.0f} l{math.cos(math.radians(a2))*L*.4:.0f} {math.sin(math.radians(a2))*L*.4:.0f}", "none", "#e8f0fa", 2, op(.6))
        return o
    for x, base, h, sd in ((60, 800, 700, 1), (330, 700, 520, 2), (1250, 700, 520, 3), (1540, 800, 700, 4), (620, 620, 300, 5), (990, 620, 300, 6)):
        b += bare(x, base, h, sd)
    for x, base, h in ((200, 780, 240), (1400, 780, 240)):
        b += post_lamp(x, base, h, "#10141a", 1, True, "#e8e8c8")
    b += ell(800, 820, 600, 20, "#c8d4ea", op(.15))
    # benches
    b += g(rect(-60, -40, 120, 10, "#2a2020") + rect(-60, -74, 120, 8, "#2a2020") + rect(-54, -40, 6, 40, "#14100e") + rect(48, -40, 6, 40, "#14100e") + rect(-60, -76, 120, 6, "#e8f0fa", 0, op(.7)), 400, 640, .8)
    # girl in a small karakul cap, hands in a muff, walking towards a man in an overcoat
    gx, gy = 1030, 800
    b += ell(gx, gy + 6, 80, 9, "#000", op(.35))
    b += woman(gx, gy, 1.0, -1, dress="#3a2a34", hair="#3a2418", style="short", arm=[(10, 70), (30, 110)], arm2=[(0, 70), (24, 108)])
    b += g(ell(14, -150, 52, 34, "#6a5a5a") + ell(14, -150, 40, 22, "#8a7a78", op(.7)), gx, gy, 1.0, -1) if False else ""
    b += g(ell(24, -142, 40, 28, "#2a2428") + ell(24, -144, 30, 18, "#3a3238"), gx, gy, 1.0, -1)
    b += g(ell(5, -322, 30, 19, "#1c1a1e") + "".join(circ(-14 + k * 7, -330 + (k % 2) * 6, 4, "#2c2a30") for k in range(7)), gx, gy, 1.0, -1)
    b += g(path("M-26 -226 C-14 -246 22 -246 32 -224 L28 -210 C16 -226 -14 -226 -26 -210 Z", "#6a5a5a"), gx, gy, 1.0, -1)
    mx, my = 560, 800
    b += ell(mx, my + 6, 80, 9, "#000", op(.35))
    b += man(mx, my, 1.04, 1, coat="#3a3a42", trousers="#201d28", hair="#2a1c18", style="short", arm=[(14, 66), (22, 116)], arm2=[(-8, 62), (4, 112)])
    b += hat_on(mx, my, 1.04, 1, 1.0, "#1c1a22", "bowler")
    b += glow(800, 700, 340, "#d8e4f4", .12)
    return b


def pic_27b():
    b = rect(0, 0, W, H, "#1a1210")
    b += "".join(rect(x, 0, 8, 620, "#0e0806", 0, op(.5)) for x in range(0, W, 120))
    b += rect(0, 580, W, 320, "#110a08") + vgrad(0, 620, W, 280, "#2a1c14", "#0c0806")
    # steep stair at the right with a worn carpet
    stair = path("M1060 150 L1540 40 L1600 40 L1600 640 L1060 660 Z", "#0e0806")
    b += stair
    for k in range(10):
        y = 640 - k * 50
        x = 1090 + k * 38
        b += path(f"M{x} {y} L1600 {y-14} L1600 {y-50} L{x+38} {y-40} Z", "#3a2418") + path(f"M{x} {y} L{x+38} {y-40} L{x+38+4} {y-36} L{x+6} {y+4} Z", "#14100e", 0)
        b += rect(x + 8, y - 40, 30, 12, "#6a2a34", 0, op(.8 - k * .05)) if False else ""
    b += path("M1080 650 L1160 650 L1600 60 L1600 110 L1240 650 L1080 700 Z", "#6a2a34", op(.55))
    b += path("M1090 660 C1160 560 1300 360 1500 120", "none", "#c79a4a", 4, op(.4))
    b += path("M1060 660 L1060 150 L1130 130 L1130 650 Z", "#2a1a14")
    # the board of keys on the wall
    kx, ky = 250, 160
    b += rect(kx, ky, 420, 360, "#3a2416", 6) + rect(kx + 12, ky + 12, 396, 336, "#2a180e", 4)
    for row in range(5):
        for c in range(6):
            x, y = kx + 36 + c * 62, ky + 50 + row * 62
            b += circ(x, y, 3.5, "#c79a4a") + line(x, y + 4, x, y + 26, "#9a7a38", 3) + circ(x, y + 32, 7, "#c79a4a", "fill-opacity=\".0\" stroke=\"#9a7a38\" stroke-width=\"3\"")
            if (row * 6 + c) % 7 == 3:
                b += ""
    b += "".join(rect(kx + 20 + c * 62, ky + 6 + 0, 40, 10, "#0e0806", 0, op(.0)) for c in range(6))
    # the desk, empty, with a small lamp
    b += rect(280, 560, 620, 30, "#4a2e1c", 4) + rect(300, 590, 580, 270, "#2e1c10") + rect(310, 600, 560, 250, "#3a2416") + rect(280, 556, 620, 6, "#6a4a2a")
    b += g(rect(-4, -30, 8, 30, "#c79a4a") + rect(-26, -4, 52, 8, "#8a6a30") + path("M-34 -30 L34 -30 L18 -74 L-18 -74 Z", "#2a6a4a") + rect(-34, -34, 68, 6, "#c79a4a"), 560, 558, 1.0)
    b += glow(560, 500, 520, "#ffc060", .55) + glow(560, 500, 200, "#ffe0a0", .45)
    b += g(rect(0, 0, 70, 12, "#e8dcc0", 2) + rect(6, -10, 60, 10, "#d8cca8", 2) + line(80, -2, 140, -16, "#3a2a1a", 3), 700, 556, 1.0)
    b += g(circ(0, -8, 12, "#c79a4a") + path("M-12 -8 L-12 4 L12 4 L12 -8", "none", "#c79a4a", 2), 810, 556, 1.0)
    # a bell on the desk and a ledger
    # light pools on the floor and the old cheap carpet
    b += path("M300 900 L700 700 L1000 700 L1200 900 Z", "#ffc060", op(.09))
    b += rect(520, 760, 400, 70, "#4a1e26", 0, op(0))
    b += ell(780, 800, 360, 40, "#4a1e26", op(.6)) + ell(780, 800, 330, 30, "none", 'stroke="#c79a4a" stroke-width="3" opacity=".3"')
    # a hat stand / dim doorway on the left edge
    b += rect(40, 220, 170, 420, "#0e0806", 4) + rect(52, 232, 146, 396, "#17100c") + circ(180, 440, 6, "#c79a4a")
    b += rect(1020, 150, 30, 500, "#0e0806")
    return b


def pic_27d():
    b = rect(0, 0, W, H, "#10141e")
    # the window: double-glazed, frosted over at the bottom
    wx, wy, ww, wh = 330, 60, 940, 620
    b += rect(wx - 30, wy - 30, ww + 60, wh + 60, "#2a1e18", 6)
    b += vgrad(wx, wy, ww, wh, "#1c2a46", "#4a5c80")
    # the street outside: lamps, roofs, moonlight
    b += path(f"M{wx} {wy+360} L{wx+160} {wy+300} L{wx+300} {wy+330} L{wx+500} {wy+260} L{wx+700} {wy+320} L{wx+ww} {wy+280} L{wx+ww} {wy+wh} L{wx} {wy+wh} Z", "#14182a")
    b += "".join(rect(wx + 40 + k * 140, wy + 320 + (k % 3) * 20, 34, 44, "#ffc873" if k % 4 == 1 else "#0e1220") for k in range(6))
    b += circ(wx + 760, wy + 110, 40, "#f0ecd8") + glow(wx + 760, wy + 110, 300, "#d8e4f4", .45)
    for lx, ly in ((wx + 140, wy + 360), (wx + 470, wy + 330), (wx + 820, wy + 380)):
        b += lampglow(lx, ly, 150, "#e8f0f8", .7, 9) + line(lx, ly, lx, ly + 220, "#0a0c14", 5)
    b += "".join(circ(wx + (k * 83) % ww, wy + (k * 47) % 200, 1.6, "#f4efd8", op(.7)) for k in range(28))
    # the frost over the lower part of the glass: ferns
    b += path(f"M{wx} {wy+wh} L{wx} {wy+410} C{wx+160} {wy+380} {wx+260} {wy+450} {wx+420} {wy+420} C{wx+560} {wy+390} {wx+700} {wy+450} {wx+ww} {wy+400} L{wx+ww} {wy+wh} Z", "#dce6f2", op(.55))
    r = R(91)
    for _ in range(36):
        x, y = r.uniform(wx + 20, wx + ww - 20), r.uniform(wy + 440, wy + wh - 10)
        a = r.uniform(-120, -60)
        L = r.uniform(30, 90)
        ex, ey = x + math.cos(math.radians(a)) * L, y + math.sin(math.radians(a)) * L
        b += path(f"M{x:.0f} {y:.0f} L{ex:.0f} {ey:.0f}", "none", "#f4f8fc", 2.5, op(.7))
        for t in (.35, .6, .85):
            px, py = x + (ex - x) * t, y + (ey - y) * t
            for sgn in (-1, 1):
                b += path(f"M{px:.0f} {py:.0f} l{sgn*math.cos(math.radians(a+sgn*45))*L*.3:.0f} {sgn*math.sin(math.radians(a+sgn*45))*L*.3:.0f}", "none", "#f4f8fc", 1.8, op(.6))
    b += rect(wx + ww / 2 - 6, wy, 12, wh, "#2a1e18") + rect(wx, wy + 270, ww, 10, "#2a1e18") + rect(wx - 50, wy + wh + 14, ww + 100, 20, "#3a2a20")
    b += glow(wx + ww / 2, wy + wh / 2, 700, "#9ab0d8", .18)
    # the man's back at the window, cigarette glow
    mx, my = 520, 900
    b += man(mx, my, 1.12, 1, coat="#14161e", trousers="#10121a", hair="#2a1c18", style="back", arm=[(14, 70), (30, 52)], arm2=[(-8, 70), (-4, 116)], shirt="#14161e")
    b += g(path("M-36 -130 L-30 -250 L50 -250 L58 -130 Z", "#d8d8e0", op(.1)), mx, my, 1.12)
    b += g(circ(46, -208, 4.5, "#ff8a3a") + glow(46, -208, 60, "#ff8a3a", .6) + path("M52 -216 C60 -240 40 -250 52 -280", "none", "#c8d0e0", 4, op(.3)), mx, my, 1.12)
    # the bed behind, in the dark: the shape of a girl turned away
    b += rect(1020, 560, 600, 340, "#1a1620") + rect(1000, 600, 620, 110, "#2a2430", 16) + rect(1000, 690, 620, 210, "#0e0c14")
    b += path("M1040 640 C1140 590 1340 600 1520 640 C1560 660 1560 700 1520 730 L1040 740 Z", "#2e2a40") + ell(1100, 628, 54, 30, "#e8e0e0", op(.25)) + ell(1112, 620, 36, 24, "#4a3022")
    b += path("M1060 650 C1200 610 1360 620 1500 652", "none", "#4a4468", 6, op(.8))
    b += glow(700, 300, 600, "#aabcdc", .1)
    return b


def pic_27f():
    # seen from above, from behind the pillows: two heads close together, a pale stripe of light across the bed
    b = rect(0, 0, W, H, "#0e0c14")
    b += vgrad(0, 0, W, H, "#14121c", "#0a0810")
    # the bed, from above: sheet, blanket, pillow
    b += rect(200, 60, 1200, 800, "#26222e", 12) + rect(230, 90, 1140, 740, "#2e2a3a", 10)
    b += path("M230 360 L1370 360 L1370 830 L230 830 Z", "#3a2a44") + path("M230 360 C500 330 1100 340 1370 360 L1370 392 C1100 372 500 362 230 392 Z", "#e8e0e6", op(.35))
    # folds of the blanket
    b += "".join(path(f"M{250+k*130} 400 C{300+k*130} 520 {200+k*130} 640 {270+k*130} 820", "none", "#2a1e34", 10, op(.6)) for k in range(9))
    # pillow
    b += rect(430, 110, 740, 250, "#e0dce6", 40, op(.55)) + rect(450, 130, 700, 210, "#f0ecf2", 36, op(.55)) + path("M450 340 C700 316 900 316 1150 340", "none", "#a8a4b8", 6, op(.6))
    # two heads close together: dark hair and fair hair
    b += ell(700, 260, 100, 108, "#2a1c18") + path("M620 190 C660 150 740 150 790 190", "none", "#4a3426", 8, op(.5)) + ell(700, 300, 54, 16, "#2a1c18", op(.0))
    b += rect(670, 340, 62, 24, "#d8b8a0", 0, op(.55))
    b += ell(900, 280, 108, 112, "#8a5a32") + path("M820 200 C870 160 960 164 1000 220", "none", "#b88a56", 8, op(.5))
    b += path("M860 380 C900 410 960 400 1010 370 L1010 340 L860 340 Z", "#d8b8a0", op(.45))
    b += path("M950 200 C1020 220 1050 300 1020 380", "none", "#6a4222", 18, op(.8)) + path("M1010 360 C1050 400 1080 440 1040 480", "none", "#6a4222", 26)
    # pale stripe of street light across the bed (diagonal)
    b += path("M1600 120 L1600 230 L0 640 L0 510 Z", "#cbd8ec", op(.16)) + path("M1600 150 L1600 190 L0 600 L0 560 Z", "#e4ecf8", op(.12))
    b += glow(1400, 100, 500, "#aabcdc", .12)
    return b


PICS = {
    "21a_paris_boulevard_night": pic_21a,
    "22a_prague_restaurant_window": pic_22a,
    "22b_girl_in_empty_church": pic_22b,
    "22c_volga_night_from_tavern": pic_22c,
    "22d_tavern_balalaikas_accordion": pic_22d,
    "22e_arbat_spring_night": pic_22e,
    "23a_pine_dachas_lake": pic_23a,
    "23c_night_corridor_dawn": pic_23c,
    "24a_train_velvet_compartment": pic_24a,
    "24b_troika_pine_road_snow": pic_24b,
    "25a_dubki_oaks_hut": pic_25a,
    "25b_hut_lit_by_splinter": pic_25b,
    "25c_lavr_enters_snow": pic_25c,
    "25d_morning_rider_in_snow": pic_25d,
    "26a_palkin_restaurant_evening": pic_26a,
    "26c_sleigh_to_ligovka": pic_26c,
    "26e_night_express_snow": pic_26e,
    "27a_tverskoy_boulevard_moonlight": pic_27a,
    "27b_madrid_hall_keys": pic_27b,
    "27d_frosted_window_tverskaya": pic_27d,
    "27f_dark_bed_street_light": pic_27f,
}

FX = {
    "22b_girl_in_empty_church": "flicker",
    "24b_troika_pine_road_snow": "snow",
    "25a_dubki_oaks_hut": "snow",
    "25b_hut_lit_by_splinter": "flicker",
    "25c_lavr_enters_snow": "flicker",
    "25d_morning_rider_in_snow": "snow",
    "26c_sleigh_to_ligovka": "snow",
    "27b_madrid_hall_keys": "flicker",
}

#!/usr/bin/env python3
"""The illustrations of Lermontov's Selected Poems: one per poem, art/*.svg (1600x900), and the two covers (3000x3000). Run in this folder."""
import math, os
from art_base import *
from art_base import _ids

DARK = "#1b1a22"
SNOW = ("#e9edf2", "#d5dde8", "#c3cddb")


def stars(seed, n=110, h=480, w=W, col="#f3ecd0"):
    r = R(seed)
    return "".join(circ(r.uniform(0, w), r.uniform(0, h), r.uniform(1, 2.8), col, op(f"{r.uniform(.3, .95):.2f}")) for _ in range(n))


def moon(x, y, r=46):
    return glow(x, y, r * 6, "#f0dca0", .5) + circ(x, y, r, "#f6e6a8") + circ(x - r * .25, y - r * .15, r * .18, "#e4d290")


def ridge(base, peak, col, seed, n=7, w=W, h=H, snow=False):
    r = R(seed)
    xs = [-60 + k * (w + 120) / (2 * n) for k in range(2 * n + 1)]
    pts = [(x, base - r.uniform(0, peak * .25) if k % 2 == 0 else base - r.uniform(peak * .6, peak)) for k, x in enumerate(xs)]
    b = poly([(-60, h)] + pts + [(w + 60, h)], col)
    if snow:
        for k in range(1, len(pts) - 1, 2):
            (ax, ay), (x, y), (cx, cy) = pts[k - 1], pts[k], pts[k + 1]
            t = .28
            L = (x + (ax - x) * t, y + (ay - y) * t); Rt = (x + (cx - x) * t, y + (cy - y) * t)
            b += poly([(x, y), Rt, (x + 14, Rt[1] - 14), (x - 4, L[1] + 4), (x - 16, L[1] - 10), L], "#dfe4ee", op(.9))
    return b


def figure(x, y, s=1.0, flip=1, coat=DARK, hair=DARK, skin=SKIN, arm="down", long=True):
    """A plain standing man, feet at 0,0, facing right."""
    hem = -52 if long else -92
    b = line(-10, -100, -18, -6, "#232028", 18) + line(10, -100, 20, -6, "#232028", 18) + ell(-14, -4, 18, 6, "#141318") + ell(26, -4, 18, 6, "#141318")
    b += path(f"M-26 -196 C-20 -214 20 -214 26 -196 L{34} {hem} L{-34} {hem} Z", coat)
    b += circ(2, -234, 22, skin) + path("M-20 -232 C-26 -268 26 -270 25 -244 C10 -250 -4 -246 -8 -226 L-18 -218 Z", hair)
    d = {"down": "M0 -188 C16 -160 18 -130 14 -108", "out": "M0 -188 L34 -150 L78 -152", "up": "M0 -188 L40 -176 L66 -226",
         "back": "M0 -188 C-18 -160 -20 -130 -8 -112", "chest": "M0 -188 L22 -140 L-4 -164"}[arm]
    end = {"down": (14, -105), "out": (82, -152), "up": (68, -230), "back": (-8, -108), "chest": (-6, -166)}[arm]
    b += path(d, "none", INK, 18, op(.3)) + path(d, "none", coat, 14) + circ(*end, 8, skin)
    return g(b, x, y, s, flip)


def birch(x, y, s=1.0, seed=1, cols=("#c9a03a", "#dab654", "#a88a2e")):
    b = path("M-11 0 L-5 -300 L6 -300 L13 0 Z", "#e8e4d8")
    r = R(seed)
    b += "".join(line(-8, (a := -r.uniform(14, 280)), r.uniform(-1, 7), a - 2, "#3a3630", 3) for _ in range(16))
    b += crown(0, -330, 88, 120, cols, seed, 80) + crown(-40, -240, 40, 50, cols, seed + 3, 18)
    return g(b, x, y, s)


def waves(seed, y0, y1, cols, n=260, w=W, k=1.0):
    r = R(seed)
    out = ""
    for _ in range(n):
        y = r.uniform(y0, y1); x = r.uniform(-60, w)
        ln = (30 + (y - y0) / (y1 - y0) * 90) * k
        out += path(f"M{x:.0f} {y:.0f} q{ln/2:.0f} {-ln*.16:.0f} {ln:.0f} 0", "none", r.choice(cols), 2 + 4 * (y - y0) / (y1 - y0) * k, op(".75"))
    return out


def boat(x, y, s=1.0):
    b = glow(0, -170, 300, "#fff3d0", .35)
    b += path("M-130 -34 L150 -34 C130 6 96 22 40 24 L-60 24 C-98 18 -122 -4 -130 -34 Z", "#4a2e26") + line(-124, -28, 144, -28, "#c79a4a", 5)
    b += line(4, -34, 4, -360, "#3a281c", 8)
    b += path("M12 -350 C130 -300 160 -170 118 -62 L12 -54 Z", "#f7f3e8") + path("M12 -350 C70 -280 80 -160 60 -62 L12 -54 Z", "#e4ded0")
    b += path("M-6 -320 C-60 -230 -92 -140 -112 -60 L-6 -56 Z", "#f1ecdf") + poly([(4, -362), (46, -350), (4, -338)], "#a8433a")
    return g(b, x, y, s)


def lampada(x, y, s=1.0):
    b = glow(0, -30, 260, "#ffb65a", .75)
    b += "".join(line(a, -20, 0, -240, "#b8924a", 3) for a in (-44, 44))
    b += path("M-48 -20 C-44 30 -16 44 0 44 C16 44 44 30 48 -20 Z", "#9a2e2a") + rect(-52, -28, 104, 12, "#c79a4a") + circ(0, 52, 9, "#c79a4a")
    b += path("M0 -76 C18 -52 14 -30 0 -28 C-14 -30 -18 -52 0 -76 Z", "#ffd976") + ell(0, -40, 5, 10, "#fff6d8")
    return g(b, x, y, s)


def palm(x, y, s=1.0, lean=30, col="#3f6a3e", trunk="#6a4a30", seed=1):
    top = (lean, -380)
    b = path(f"M-14 0 C{lean*.1:.0f} -130 {lean*.5:.0f} -260 {top[0]-7} -380 L{top[0]+9} -380 C{lean*.7:.0f} -250 {lean*.4:.0f} -120 18 0 Z", trunk)
    for k in range(1, 12):
        t = k / 12
        b += line(lean * t * t - 10, -380 * t, lean * t * t + 12, -380 * t - 5, "#4a321f", 4)
    r = R(seed)
    for dx, dy in ((-170, 30), (-140, -60), (-60, -120), (50, -125), (140, -70), (175, 25), (-90, 80), (100, 85)):
        X, Y = top
        ex, ey = X + dx + r.uniform(-12, 12), Y + dy
        b += path(f"M{X} {Y} Q{X+dx*.45:.0f} {Y+dy-70:.0f} {ex:.0f} {ey:.0f} Q{X+dx*.45:.0f} {Y+dy-24:.0f} {X} {Y+8} Z", col)
    b += circ(top[0] - 9, top[1] + 12, 12, "#8a5a2a") + circ(top[0] + 12, top[1] + 14, 12, "#8a5a2a")
    return g(b, x, y, s)


def pine(x, y, s=1.0, snow=True):
    b = path("M-14 0 L-6 -330 L8 -330 L18 0 Z", "#3a2a22")
    for k, (yy, wd) in enumerate(((-110, 150), (-170, 126), (-228, 104), (-286, 80), (-340, 52))):
        b += poly([(-wd, yy + 46), (0, yy - 46), (wd, yy + 46), (wd * .4, yy + 30), (0, yy + 50), (-wd * .5, yy + 28)], "#25463c")
        if snow:
            b += path(f"M{-wd*.92:.0f} {yy+38} Q{-wd*.3:.0f} {yy-2} 0 {yy-46} Q{wd*.3:.0f} {yy-2} {wd*.92:.0f} {yy+38} Q{wd*.3:.0f} {yy+2} 0 {yy+10} Q{-wd*.4:.0f} {yy} {-wd*.92:.0f} {yy+38} Z", "#eef2f6")
    return g(b, x, y, s)


def snowfall(seed, n=260, w=W, h=H):
    r = R(seed)
    return "".join(circ(r.uniform(0, w), r.uniform(0, h), r.uniform(1.5, 4.2), "#fff", op(f"{r.uniform(.35, .9):.2f}")) for _ in range(n))


def bare(x, y, s=1.0, seed=1, col="#2c2422"):
    r = R(seed)
    def br(x0, y0, a, ln, wd, d):
        x1, y1 = x0 + ln * math.sin(a), y0 - ln * math.cos(a)
        out = line(x0, y0, x1, y1, col, max(wd, 2))
        if d:
            for da in (-.55, .45, r.uniform(-.2, .2)):
                out += br(x1, y1, a + da + r.uniform(-.15, .15), ln * r.uniform(.62, .76), wd * .6, d - 1)
        return out
    return g(br(0, 0, 0, 130, 26, 4), x, y, s)


def horse_grazing(x, y, s=1.0, col="#33231c"):
    b = "".join(line(a, -130, c, 0, col, 16) for a, c in ((-80, -92), (-48, -44), (48, 40), (80, 94)))
    b += ell(0, -144, 106, 44, col) + path("M66 -164 C118 -156 140 -100 148 -60", "none", col, 38) + ell(156, -44, 19, 36, col, 'transform="rotate(-24 156 -44)"')
    b += path("M-102 -156 C-146 -140 -134 -90 -150 -54", "none", INK, 16) + path("M74 -188 C116 -176 140 -130 150 -90", "none", INK, 9)
    return g(b, x, y, s)


def grass(seed, y0, y1, n, cols=("#8a7a3a", "#a8944a", "#6e6a34"), w=W, k=1.0):
    r = R(seed)
    out = ""
    for _ in range(n):
        x, y = r.uniform(0, w), r.uniform(y0, y1)
        out += path(f"M{x:.0f} {y:.0f} q{r.uniform(2, 10):.0f} {-18*k:.0f} {r.uniform(10, 26)*k:.0f} {-30*k:.0f}", "none", r.choice(cols), 2.4 * k)
    return out


def ears(seed, y0, y1, n, w=W, k=1.0):
    r = R(seed)
    out = ""
    for y in sorted(r.uniform(y0, y1) for _ in range(n)):
        x = r.uniform(-30, w); t = .5 + (y - y0) / (y1 - y0)
        ln = r.uniform(50, 82) * t * k
        col = r.choice(("#e0b646", "#caa03a", "#efcb62"))
        out += path(f"M{x:.0f} {y:.0f} q{ln*.1:.0f} {-ln*.6:.0f} {ln*.45:.0f} {-ln:.0f}", "none", col, 3 * t * k)
        out += ell(x + ln * .5, y - ln - 6 * t, 5 * t * k, 14 * t * k, col, f'transform="rotate(34 {x+ln*.5:.0f} {y-ln-6*t:.0f})"')
    return out


# ------------------------------------------------------------------ the poems
def angel():
    b = vgrad(0, 0, W, H, "#0e1536", "#27386a", "#6a6a96") + stars(1, 170, 600) + moon(1360, 150, 48)
    b += hill(720, "#232a48", 2) + hill(800, "#161c30", 3)
    r = R(4)
    for x in (260, 340, 430, 1050, 1150):
        b += rect(x, 770, 60, 40, "#2c2a3a") + poly([(x - 8, 772), (x + 30, 744), (x + 68, 772)], "#3a3040") + rect(x + 22, 782, 14, 14, "#ffd27a")
    a = glow(0, 0, 420, "#fff2c8", .55)
    for sx in (-1, 1):
        wing = "M0 -40 C90 -200 260 -230 380 -170 C330 -150 340 -120 300 -112 C320 -90 270 -70 240 -68 C250 -40 190 -30 160 -30 C150 -4 80 4 0 10 Z"
        a += f'<g transform="translate({sx*14} 0) scale({sx} 1)">' + path(wing, "#f4efe0") + "".join(path(f"M{30+k*48} {-20-k*14} q60 -40 {110} -{60+k*6}", "none", "#d8cfba", 6) for k in range(4)) + "</g>"
    a += path("M-34 -40 C-20 -58 20 -58 34 -40 C60 60 80 130 150 200 C60 180 -20 200 -80 170 C-60 90 -44 20 -34 -40 Z", "#efe9da")
    a += circ(0, -84, 30, SKIN) + path("M-30 -80 C-40 -130 34 -134 32 -92 C14 -104 -8 -100 -16 -74 L-30 -52 Z", "#d9b25a") + circ(0, -86, 52, "none", 'stroke="#f6e0a0" stroke-width="5" opacity=".8"')
    a += circ(14, -84, 3, INK) + path("M-26 -30 C-6 14 20 14 46 0", "none", "#efe9da", 20) + glow(48, -4, 80, "#fff6c0", .95) + circ(48, -4, 17, "#fffbe4")
    return b + g(a, 780, 380, 1.0, 1, 'transform-origin="0 0"')


def beggar():
    b = vgrad(0, 0, W, H, "#7f95ac", "#c8c2b0") + clouds(5, 14, 0, 260, cols=("#e6e2d6", "#cfd2d4"))
    b += rect(720, 120, 760, 640, "#d8d0bc") + poly([(690, 130), (1100, -40), (1510, 130)], "#8a5a48")
    b += path("M990 700 L990 380 C990 270 1210 270 1210 380 L1210 700 Z", "#3a2a26") + glow(1100, 520, 180, "#ffc46a", .55)
    for x in (800, 1330):
        b += path(f"M{x} 500 L{x} 360 C{x} 300 {x+90} 300 {x+90} 360 L{x+90} 500 Z", "#4a4450", e='stroke="#b8ac92" stroke-width="12"')
    b += ell(1100, 140, 60, 78, "#c79a4a") + line(1100, 62, 1100, 0, "#c79a4a", 8) + line(1074, 24, 1126, 24, "#c79a4a", 8)
    b += rect(0, 760, W, 140, "#8e8674")
    for k in range(3):
        b += rect(900 - k * 50, 690 + k * 34, 400 + k * 100, 36, ("#b6ad98", "#a69d88", "#968d7a")[k])
    # the beggar
    m = path("M-70 0 C-90 -70 -60 -170 -20 -200 C30 -220 62 -170 62 -120 L96 -60 L110 0 Z", "#5c5046")
    m += poly([(-40, -40), (-6, -52), (6, -18), (-34, -12)], "#73604a") + poly([(30, -90), (56, -86), (50, -56), (26, -64)], "#4a3e36")
    m += circ(18, -226, 27, "#c8966e") + path("M-10 -230 C-14 -270 46 -270 46 -238 C30 -244 4 -240 2 -214 L-16 -190 Z", "#b9b4aa")
    m += path("M10 -212 C30 -206 44 -212 46 -222 C50 -180 30 -160 16 -150 C10 -176 4 -192 10 -212 Z", "#cfccc2") + path("M24 -234 l12 2", "none", INK, 3)
    m += path("M10 -170 L70 -130 L132 -152", "none", "#4a3e36", 24) + circ(142, -156, 13, "#c8966e") + ell(146, -172, 15, 11, "#6c6a68")
    m += line(-92, 6, -40, -250, "#4a3220", 10)
    b += g(m, 420, 800, 1.5)
    b += figure(1420, 800, 1.35, -1, "#3c4a66", "#2a1c14", arm="back")
    return b


def sail():
    b = vgrad(0, 0, W, 560, "#2f6aa8", "#8cbcd8", "#f4e8c4") + glow(1320, 130, 420, "#fff0b8", .8) + circ(1320, 130, 62, "#fff3c4")
    b += clouds(6, 9, 300, 480, cols=("#f4f0e4", "#dfe6ee"), k=.6)
    b += poly([(1260, 120), (1380, 130), (900, 560), (620, 560)], "#fff4c0", op(.14))
    b += vgrad(0, 540, W, 360, "#4f93b4", "#1c4a78") + waves(7, 556, 900, ("#9fd4dc", "#5fa8c4", "#d8f0ec"), 340)
    b += boat(720, 690, 1.25) + waves(8, 710, 900, ("#cfeee8", "#6fb8cc"), 70)
    for x, y in ((380, 230), (460, 270), (1040, 200)):
        b += path(f"M{x} {y} q18 -18 36 0 q18 -18 36 0", "none", "#f4f4f0", 5)
    return b


def byron():
    b = vgrad(0, 0, W, 580, "#1e2440", "#4a5478", "#c89a80") + clouds(9, 22, 0, 330, cols=("#2c3150", "#454c6e", "#6a6684"))
    b += vgrad(0, 560, W, 340, "#46586e", "#141e30") + waves(10, 576, 900, ("#8aa0b4", "#566a84"), 300)
    b += poly([(-60, 900), (-60, 470), (170, 430), (330, 510), (470, 500), (560, 620), (520, 700), (640, 900)], "#1a1620")
    b += poly([(120, 470), (330, 540), (300, 700), (180, 620)], "#2a2432")
    b += figure(380, 514, 1.5, 1, "#15131c", "#15131c", "#c99872", "chest")
    b += path("M356 210 C300 250 270 320 240 340 C300 340 340 320 370 300 Z", "#15131c")
    b += path("M1190 250 q24 -24 48 0 q24 -24 48 0", "none", "#e8e4dc", 6)
    return b


def wreath(cx, cy, rx, ry, seed=1):
    b = ell(cx, cy, rx, ry, "none", 'stroke="#4a3a24" stroke-width="10"')
    r = R(seed)
    for k in range(46):
        a = k / 46 * 6.283
        x, y = cx + rx * math.cos(a), cy + ry * math.sin(a)
        d = math.degrees(math.atan2(ry * math.cos(a), -rx * math.sin(a)))
        for off in (-24, 24):
            b += ell(x, y, 26, 8, r.choice(("#47663a", "#5a7a42", "#38542e")), f'transform="rotate({d+off:.0f} {x:.0f} {y:.0f})"')
    return b


def death():
    b = vgrad(0, 0, W, 560, "#38405c", "#8a8aa0", "#e0bca8") + clouds(11, 12, 0, 280, cols=("#5a607a", "#77788e"))
    b += hill(520, "#b8c0d2", 12, 18) + "".join(fir(x, 540 + (x % 37), s, "#39484c") for x, s in zip(range(40, 1600, 92), [1.1, .8, 1.3, .9, .7, 1.0] * 3))
    b += hill(600, SNOW[1], 13, 14) + hill(720, SNOW[0], 14, 10) + bare(180, 700, 1.25, 15) + bare(1450, 660, .85, 16)
    b += ell(820, 740, 250, 66, "#c3cddb", op(.8)) + wreath(780, 712, 160, 58, 17)
    b += path("M860 700 C930 640 1010 590 1100 560 C1080 620 1000 690 880 716 Z", "#f4f1e8") + line(838, 722, 1100, 560, "#5a4a36", 5)
    b += path("M744 760 C760 790 800 790 816 762 C840 800 872 786 884 770", "none", "#a8332c", 14, op(.85))
    r = R(18)
    b += "".join(ell(960 + k * 62 + r.uniform(-8, 8), 790 + k * 14 + (18 if k % 2 else 0), 17, 7, "#a9b6c8") for k in range(8))
    return b + snowfall(19, 260)


def prisoner():
    b = rect(0, 0, W, H, "#3a3236")
    r = R(20)
    for j in range(12):
        x = -60 - (j % 2) * 80
        while x < W:
            wd = r.uniform(140, 210)
            b += rect(x + 3, j * 78 + 3, wd - 6, 72, r.choice(("#4a3f40", "#534644", "#40373a")), 6)
            x += wd
    win = vgrad(590, 90, 440, 430, "#6aa6d8", "#f2e0b0") + rect(590, 390, 440, 130, "#c8a84c") + grass(21, 420, 520, 0)
    win += "".join(line(590 + r.uniform(0, 440), 520, 590 + r.uniform(0, 440), r.uniform(440, 500), "#a88a34", 4) for _ in range(90))
    win += horse_grazing(790, 500, .62, "#1c1614") + circ(950, 160, 34, "#fff0b8")
    b += f'<clipPath id="w"><path d="M590 520 L590 250 C590 40 1030 40 1030 250 L1030 520 Z"/></clipPath><g clip-path="url(#w)">{win}</g>'
    b += path("M590 520 L590 250 C590 40 1030 40 1030 250 L1030 520 Z", "none", "#6a5a54", 34)
    b += "".join(line(x, 100, x, 520, "#211a1c", 16) for x in (678, 766, 854, 942)) + line(590, 300, 1030, 300, "#211a1c", 14) + rect(560, 516, 500, 30, "#6a5a54")
    b += poly([(600, 546), (1030, 546), (1400, 900), (560, 900)], "#f2d890", op(.14))
    b += rect(0, 760, W, 140, "#2a2124") + rect(130, 690, 380, 26, "#5a3e2a") + rect(150, 716, 20, 80, "#3e2a1c") + rect(470, 716, 20, 80, "#3e2a1c")
    # the prisoner sits with his back to us
    m = path("M-70 0 C-70 -120 -40 -170 0 -170 C40 -170 70 -120 70 0 Z", "#2a3048") + circ(0, -200, 34, "#1d1614") + path("M-40 -110 C-70 -70 -60 -30 -30 -20", "none", "#222840", 22)
    b += g(m, 330, 694, 1.35)
    b += path("M1270 620 l60 0 l-8 60 l-44 0 Z", "#8a6a3a") + ell(1300, 608, 44, 18, "#b88a4a") + rect(1180, 680, 240, 24, "#5a3e2a") + rect(1200, 704, 18, 90, "#3e2a1c")
    return b


def niva():
    b = vgrad(0, 0, W, 520, "#5b92c4", "#cfe4e8") + clouds(22, 10, 30, 240, cols=("#fbf7ea", "#e8eef2"), k=.8) + glow(260, 120, 320, "#fff0b0", .7)
    b += "".join(fir(x, 500 + (x % 41), s, c) for x, s, c in zip(range(-20, 1660, 58), [1.3, 1.7, 1.1, 1.5] * 8, ["#2f4a38", "#3a5a40", "#46663c", "#2f4a38"] * 8))
    b += vgrad(0, 500, W, 400, "#d6a83a", "#a87a24") + ears(23, 540, 900, 900)
    b += path("M1240 -20 C1330 120 1440 140 1620 120", "none", "#4a3424", 26) + path("M1370 112 C1350 200 1330 240 1310 290", "none", "#4a3424", 10)
    b += crown(1420, 120, 200, 110, ("#4f7a38", "#6a9444", "#3c5e2e"), 24, 110)
    for x, y in ((1320, 250), (1380, 215), (1450, 235), (1290, 190)):
        b += line(x, y - 40, x, y, "#4a5a2a", 4) + ell(x, y + 18, 27, 32, "#8a2c5a") + ell(x - 9, y + 8, 6, 10, "#c87aa0", op(.8))
    for x, y, s in ((150, 880, 1.35), (330, 900, 1.05)):
        lv = path("M0 0 C-90 -60 -90 -170 -40 -230 C0 -150 14 -70 0 0 Z", "#3f6a3a") + path("M0 0 C50 -90 90 -130 140 -150 C120 -80 70 -20 0 0 Z", "#4f7c44")
        lv += path("M0 0 C10 -120 30 -200 100 -230", "none", "#5a7a34", 7)
        lv += "".join(line(a, c, a + 4, c + 16, "#5a7a34", 3) + path(f"M{a-12} {c+34} C{a-12} {c+8} {a+18} {c+8} {a+18} {c+34} l-7 -5 l-8 6 l-8 -6 Z", "#fbfaf2") for a, c in ((20, -150), (44, -190), (70, -214), (98, -230)))
        b += g(lv, x, y, s)
    return b


def prayer():
    b = vgrad(0, 0, W, H, "#1c1418", "#3a2620") + glow(820, 400, 720, "#d89a4a", .4)
    b += path("M560 760 L560 220 C560 40 1080 40 1080 220 L1080 760 Z", "#7a4e24", e='stroke="#c79a4a" stroke-width="22"')
    b += path("M600 740 L600 240 C600 90 1040 90 1040 240 L1040 740 Z", "#b88a3a")
    # the Mother of God, simply drawn
    b += circ(820, 290, 138, "#e8c466", 'stroke="#8a5a24" stroke-width="7"')
    b += path("M820 176 C710 178 690 300 686 400 C640 520 630 640 640 740 L1000 740 C1010 640 1000 520 954 400 C950 300 930 178 820 176 Z", "#6a2430")
    b += path("M740 470 C770 420 870 420 900 470 L940 740 L700 740 Z", "#2c3a62")
    b += ell(820, 312, 64, 82, "#e2b48c") + path("M754 300 C752 210 888 210 886 300 C860 250 780 250 754 300 Z", "#6a2430")
    b += path("M784 302 q18 10 34 0 M832 302 q18 10 34 0", "none", "#3a2420", 5) + path("M822 312 l-6 30 l12 2 M802 364 q20 10 40 0", "none", "#8a5440", 4)
    b += poly([(820, 196), (826, 212), (842, 214), (830, 224), (834, 240), (820, 231), (806, 240), (810, 224), (798, 214), (814, 212)], "#f0d478")
    b += rect(440, 760, 760, 34, "#4a2e1c") + lampada(1290, 560, 1.3) + line(1290, 0, 1290, 250, "#b8924a", 4)
    for x, h in ((410, 150), (470, 210), (520, 120)):
        b += glow(x, 750 - h, 110, "#ffc060", .7) + rect(x - 9, 760 - h, 18, h, "#e8d8a8") + path(f"M{x} {712-h} c14 18 10 34 0 36 c-12 -2 -14 -18 0 -36 Z", "#ffdc80")
    return b


def duma():
    b = vgrad(0, 0, W, H, "#3c3a4a", "#8a7a78", "#c8a080") + clouds(25, 20, 0, 320, cols=("#514c5c", "#6a626c", "#3e3b4c"))
    b += circ(1300, 520, 70, "#e8b070", op(.8)) + hill(560, "#54484a", 26) + hill(660, "#3a3236", 27)
    b += path("M620 900 C760 760 900 660 1280 560 L1340 566 C1100 680 1000 780 1040 900 Z", "#8a7460")
    b += bare(290, 790, 2.1, 28)
    r = R(29)
    b += "".join(circ(r.uniform(90, 560), r.uniform(770, 850), 13, r.choice(("#8a9a4a", "#a8a04a", "#7a8a3a"))) for _ in range(20))
    b += "".join(circ(x, y, 12, "#8a9a4a") + line(x, y - 22, x, y - 10, "#2c2422", 3) for x, y in ((170, 420), (390, 370), (460, 480)))
    for x, y, s, c in ((900, 830, 1.15, "#2a2834"), (1010, 770, .98, "#34303c"), (1090, 722, .82, "#3e3844"), (1160, 686, .68, "#484048"), (1215, 655, .55, "#544a50"), (1262, 632, .44, "#62565a")):
        b += figure(x, y, s, 1, c, "#1c1a20", "#a8846c", "back")
    return b


def dagger():
    b = rect(0, 0, W, H, "#3a1c1e")
    b += rect(90, 70, 1420, 760, "#7a2428", 10) + rect(130, 110, 1340, 680, "none", 0, 'stroke="#c79a4a" stroke-width="12"') + rect(164, 144, 1272, 612, "none", 0, 'stroke="#2c3a5a" stroke-width="22"')
    for x in range(230, 1440, 120):
        for y in (210, 690):
            b += poly([(x, y - 30), (x + 30, y), (x, y + 30), (x - 30, y)], "#c79a4a", op(.6)) + circ(x, y, 9, "#2c3a5a")
    for y in range(330, 620, 120):
        for x in (230, 1370):
            b += poly([(x, y - 30), (x + 30, y), (x, y + 30), (x - 30, y)], "#c79a4a", op(.6))
    b += glow(800, 450, 620, "#ffcc80", .4)
    d = path("M-520 -10 C-300 -62 0 -66 170 -56 L170 56 C0 62 -300 52 -520 -10 Z", "#cfd6de", e='stroke="#59606c" stroke-width="6"')
    d += path("M-480 -10 C-300 -18 0 -14 170 -8", "none", "#8a94a4", 9) + path("M-440 -22 C-260 -46 -40 -48 150 -40", "none", "#f4f8fc", 7)
    d += rect(170, -100, 46, 200, "#c79a4a", 14) + rect(216, -46, 250, 92, "#2a1c1c", 20) + "".join(line(240 + k * 40, -44, 262 + k * 40, 44, "#c79a4a", 8) for k in range(5))
    d += circ(506, 0, 58, "#c79a4a", 'stroke="#7a5a24" stroke-width="8"') + circ(506, 0, 20, "#8a2430") + circ(193, -66, 10, "#8a2430") + circ(193, 66, 10, "#8a2430")
    b += g(d, 810, 450, 1.0, 1, 'transform="translate(810 450) rotate(-17)"') if False else f'<g transform="translate(810 450) rotate(-17)">{d}</g>'
    b += circ(590, 236, 12, "#c79a4a") + circ(1090, 270, 12, "#c79a4a")
    return b


def camel(x, y, s=1.0, col="#4a2e26"):
    b = "".join(line(a, -110, c, 0, col, 12) for a, c in ((-60, -70), (-34, -26), (34, 28), (60, 72)))
    b += ell(0, -122, 80, 36, col) + ell(-24, -154, 32, 28, col) + ell(34, -152, 28, 24, col)
    b += path("M66 -130 C110 -120 112 -170 124 -200", "none", col, 20) + ell(136, -204, 24, 13, col)
    b += rect(-52, -186, 64, 34, "#a8433a", 10)
    return g(b, x, y, s)


def palms():
    b = vgrad(0, 0, W, 560, "#d87a48", "#eeb060", "#f8e0a0") + circ(1240, 400, 90, "#fff0c0") + glow(1240, 400, 420, "#ffe0a0", .7)
    b += hill(540, "#d8a058", 30, 40) + hill(620, "#c88a46", 31, 30)
    b += "".join(camel(x, y, s) for x, y, s in ((1000, 590, .62), (1140, 580, .56), (1270, 590, .5), (1390, 578, .44)))
    b += figure(890, 596, .55, 1, "#e8e0cc", "#e8e0cc") + hill(720, "#e0ac62", 32, 20)
    b += ell(480, 768, 300, 62, "#6a7a3a") + ell(490, 766, 200, 38, "#3f8aa0") + ell(470, 758, 80, 12, "#a8d8dc")
    b += palm(280, 770, 1.35, -50, seed=33) + palm(470, 735, 1.55, 24, "#4a7a44", seed=34) + palm(690, 775, 1.25, 80, "#356038", seed=35)
    b += grass(36, 740, 830, 70, ("#4a6a2e", "#6a8a3a"), 800) + hill(850, "#b87a3c", 37, 8)
    return b


def rays():
    b = vgrad(0, 0, W, H, "#1c2448", "#55608c", "#e0b890")
    for k, x in enumerate((-60, 240, 520, 900, 1180, 1460, 1760)):
        b += poly([(800, 60), (x - 60, 760), (x + 90, 760)], "#ffe6b0", op(.13))
    b += glow(800, 120, 420, "#fff0c0", .95) + clouds(38, 18, 0, 300, cols=("#2e3660", "#434a74", "#5a5e86")) + glow(800, 130, 200, "#fff6d8", 1)
    b += hill(680, "#4a4464", 39, 50) + hill(770, "#2c2840", 40, 24)
    m = path("M-56 0 C-60 -40 -30 -60 -20 -80 C-22 -130 0 -160 26 -158 C46 -150 46 -110 34 -70 L50 -4 Z", "#14121c") + circ(36, -184, 24, "#14121c")
    m += path("M16 -130 L56 -112 L58 -156", "none", "#14121c", 16)
    b += g(m, 790, 776, 1.35) + grass(41, 780, 900, 220, ("#4a4060", "#2a2638", "#6a5a70"))
    return b


def cradle():
    b = rect(0, 0, W, H, "#7a5436") + "".join(line(0, y, W, y, "#5a3a24", 8) for y in range(80, 700, 92))
    out = vgrad(1000, 110, 340, 330, "#141c42", "#3a4a80") + stars(42, 30, 300, 340)
    b += window(1000, 110, 340, 330, "", "#d9cdb2") if False else ""
    b += rect(980, 90, 380, 370, "#d9cdb2") + f'<g transform="translate(0 0)">{rect(1000, 110, 340, 330, "#1c2858")}</g>'
    r = R(43)
    b += "".join(circ(r.uniform(1010, 1330), r.uniform(120, 420), r.uniform(1.5, 3), "#f3ecd0") for _ in range(30)) + moon(1250, 190, 34)
    b += line(1170, 110, 1170, 440, "#d9cdb2", 14) + line(1000, 270, 1340, 270, "#d9cdb2", 12)
    # sabre on the wall
    b += path("M130 330 C300 240 480 190 640 130", "none", "#2a1c18", 26) + path("M300 252 C420 200 540 168 640 130", "none", "#4a3428", 14) + circ(290, 256, 18, "#c79a4a") + path("M270 232 L322 292", "none", "#c79a4a", 12) + path("M136 327 L250 272", "none", "#c8ced8", 12)
    b += floor(700) + glow(190, 540, 460, "#ffc468", .6) + rect(120, 600, 170, 22, "#4a2e1c") + rect(195, 622, 20, 130, "#3e2616")
    b += path("M175 600 C170 560 240 560 235 600 Z", "#b88a3a") + path("M205 500 c20 26 16 50 0 52 c-18 -2 -20 -26 0 -52 Z", "#ffdc80")
    # the mother
    b += rect(470, 660, 190, 24, "#4a2e1c") + rect(490, 684, 18, 100, "#3e2616") + rect(620, 684, 18, 100, "#3e2616")
    m = path("M-60 -120 C-30 -150 30 -150 70 -130 L190 -100 L200 90 L120 90 L110 -40 L-60 -40 Z", "#7a2e34")
    m += path("M-50 -130 C-46 -250 10 -290 40 -262 C70 -220 50 -160 60 -120 Z", "#2e4a6a") + circ(48, -290, 40, SKIN)
    m += path("M6 -282 C0 -344 90 -346 92 -302 C70 -318 46 -314 38 -286 L20 -240 L-6 -230 Z", "#c8a03a") + path("M62 -292 q8 6 16 0", "none", INK, 4) + path("M62 -266 q8 5 14 -1", "none", "#a0503e", 4)
    m += path("M20 -230 C50 -160 100 -150 180 -168", "none", "#2e4a6a", 30) + circ(188, -170, 16, SKIN)
    b += g(m, 540, 700, 1.0)
    cr = path("M-200 -110 L200 -110 C186 0 100 34 0 34 C-100 34 -186 0 -200 -110 Z", "#8a5a30") + line(-180, -70, 180, -70, "#c79a4a", 8)
    cr += ell(96, -122, 46, 38, SKIN) + path("M66 -152 C90 -176 134 -160 138 -130 C116 -146 90 -148 66 -152 Z", "#caa050") + path("M82 -122 q8 7 16 0 M108 -122 q8 7 16 0", "none", INK, 4)
    cr += path("M-192 -110 C-100 -156 20 -96 80 -104 L120 -96 C150 -92 180 -106 196 -110 Z", "#e8e0cc") + path("M-224 34 C-100 92 100 92 224 34", "none", "#5a3a20", 20)
    b += g(cr, 900, 730, 1.15)
    return b


def bench():
    b = vgrad(0, 0, W, 600, "#4a4660", "#9a7a78", "#e0a870") + clouds(44, 14, 0, 260, cols=("#5a546c", "#7a6a7a"))
    b += hill(580, "#5a4438", 45, 16) + vgrad(0, 640, W, 260, "#6a4a30", "#3a2a20")
    b += bare(1330, 720, 2.0, 46) + bare(130, 640, 1.1, 47)
    r = R(48)
    cols = ("#c9782f", "#d9a03a", "#a8502a", "#8a6a2a")
    b += "".join(ell(r.uniform(0, W), r.uniform(660, 890), r.uniform(9, 17), 6, r.choice(cols), f'transform="rotate({r.uniform(-60, 60):.0f})"' if False else "") for _ in range(330))
    b += "".join(ell(x, y, 13, 7, r.choice(cols), f'transform="rotate({r.uniform(-70, 70):.0f} {x:.0f} {y:.0f})"') for x, y in ((r.uniform(150, 1550), r.uniform(100, 620)) for _ in range(46)))
    b += rect(520, 640, 520, 26, "#3a281c") + rect(520, 540, 520, 20, "#3a281c") + rect(520, 580, 520, 20, "#3a281c") + "".join(rect(x, 530, 18, 240, "#2a1c14") for x in (540, 1000))
    m = path("M-40 -180 C-10 -200 30 -196 44 -170 L50 -60 L140 -60 L150 70 L112 72 L104 -20 L-40 -14 Z", "#232434")
    m += circ(26, -206, 30, SKIN) + path("M-4 -200 C-12 -250 66 -252 58 -214 C40 -228 18 -224 14 -196 L-2 -184 Z", "#241a14") + path("M2 -150 L50 -100 L50 -174", "none", "#2e3048", 24) + circ(52, -180, 13, SKIN)
    b += g(m, 700, 690, 1.15)
    return b


def ball():
    b = rect(0, 0, W, H, "#3c2030") + "".join(rect(x, 0, 60, 640, "#4c2a3c") for x in (60, 420, 1120, 1480))
    b += vgrad(0, 640, W, 260, "#8a5a38", "#3e2618")
    for x in (250, 1330):
        b += glow(x, 130, 300, "#ffd080", .75) + line(x, 0, x, 110, "#c79a4a", 5) + "".join(rect(x + d - 5, 100, 10, 30, "#f4e8c8") + ell(x + d, 92, 6, 12, "#ffdc80") for d in (-70, -35, 0, 35, 70)) + path(f"M{x-90} 130 Q{x} 190 {x+90} 130", "none", "#c79a4a", 9)
    # the memory: a manor, a pond, limes
    mem = vgrad(520, 60, 560, 440, "#8cbcd8", "#f4e0b8") + hill(340, "#6a8a4a", 49, 10, W, 500)
    mem += house(800, 370, .8, "#e8e0cc", "#8a3e34", True, False, 4, 300) + crown(600, 290, 90, 100, ("#4f7a38", "#6a9444", "#3c5e2e"), 50, 90) + crown(1020, 290, 90, 100, ("#4f7a38", "#5f8a44"), 51, 90)
    mem += rect(520, 400, 560, 110, "#5a9ab0") + waves(52, 410, 490, ("#b8dce0",), 40, 1080, .5) + figure(700, 400, .36, 1, "#3c4a66", "#3a2414", long=False)
    b += f'<clipPath id="m"><ellipse cx="800" cy="270" rx="270" ry="200"/></clipPath>' + glow(800, 270, 420, "#fff0d0", .65)
    b += f'<g clip-path="url(#m)">{mem}</g>' + ell(800, 270, 270, 200, "none", 'stroke="#f4e8d0" stroke-width="22" opacity=".55"')
    cols = ("#c8647a", "#6a8ab4", "#c8a04a", "#7a9a6a", "#a878a8")
    for k, x in enumerate((140, 330, 1190, 1420)):
        w_ = woman(x, 860 - (k % 3) * 20, 1.45, 1 if x < 800 else -1, cols[k], None, None, ("#3a2414", "#caa050", "#1d1614", "#8a4a26")[k], "down")
        b += w_ + g(rect(-6, -268, 40, 16, "#141218", 8), x, 860 - (k % 3) * 20, 1.45, 1 if x < 800 else -1)
    b += figure(800, 880, 1.6, 1, "#171620", "#1d1614", arm="chest")
    return b


def clouds_poem():
    b = vgrad(0, 0, W, 640, "#3a6a9c", "#9cc0d4", "#f0e0bc")
    for x, y, s, c in ((250, 190, 1.35, "#fbf7ec"), (800, 300, 1.0, "#eef0f0"), (1280, 170, 1.2, "#f8f0dc"), (1090, 420, .55, "#f4efe0"), (460, 440, .45, "#eef0f0")):
        cl = "".join(circ(dx, dy, rr, c) for dx, dy, rr in ((-120, 10, 56), (-55, -28, 78), (35, -42, 90), (115, -6, 66), (175, 18, 40))) + ell(20, 30, 210, 44, c)
        cl += "".join(path(f"M{-200-k*40} {10+k*22} l-{140-k*20} 0", "none", c, 9, op(.6)) for k in range(3))
        b += g(cl, x, y, s)
    b += hill(620, "#9aa45a", 53, 24) + hill(710, "#c0a44a", 54, 18) + grass(55, 730, 900, 520) + path("M760 900 C820 780 760 700 900 640", "none", "#c8b080", 26)
    b += figure(330, 800, .9, 1, "#2e3450", "#241a14", arm="up")
    return b


def cliff():
    b = vgrad(0, 0, W, 760, "#4a7ab0", "#a8c8d8", "#f8d8a8") + glow(1400, 420, 520, "#ffd890", .7) + ridge(720, 200, "#7a86a0", 56, 6)
    b += hill(760, "#8a9468", 57, 20) + hill(830, "#5e6e4a", 58, 12)
    rock = poly([(330, 900), (430, 620), (500, 560), (520, 380), (610, 300), (660, 180), (760, 150), (860, 230), (900, 370), (1010, 470), (1040, 640), (1180, 900)], "#6e625e")
    rock += poly([(660, 180), (760, 150), (770, 330), (700, 470), (730, 640), (640, 900), (500, 900), (560, 620), (500, 560), (520, 380), (610, 300)], "#877870")
    rock += "".join(path(d, "none", "#40383c", 9) for d in ("M760 160 L770 330 L700 470 L730 640 L690 760", "M860 240 L840 380 L920 560 L900 700", "M610 310 L640 440 L590 560", "M990 470 L960 600", "M520 620 L600 700 L580 800"))
    b += rock
    c = "#f6cf6a"
    cl = "".join(circ(dx, dy, rr, c) for dx, dy, rr in ((-90, 0, 40), (-35, -26, 58), (40, -34, 66), (105, -6, 46))) + ell(12, 20, 160, 32, c) + ell(20, -44, 40, 22, "#fbe4a0")
    b += glow(1240, 130, 230, "#ffe090", .75) + g(cl, 1240, 140, 1.05) + "".join(path(f"M{1050-k*50} {150+k*20} l-{150-k*30} 0", "none", c, 9, op(.55)) for k in range(3))
    b += ell(800, 214, 16, 7, "#b8d4e0") + path("M798 220 C792 250 806 270 796 310", "none", "#b8d4e0", 6, op(.9))
    return b


def north():
    b = vgrad(0, 0, W, H, "#121c3c", "#34507c", "#8aa4c0") + stars(59, 120, 420) + ridge(760, 260, "#7288ac", 60, 6, snow=True)
    dream = glow(1220, 210, 330, "#ffd890", .7) + ell(1220, 330, 190, 34, "#d8a85a", op(.75)) + palm(1210, 335, .58, 26, "#c8a860", "#b08a50", 61) + circ(1340, 130, 34, "#ffe4a0", op(.9))
    b += g(dream, 0, 0, 1.0, 1, op(.72)) + clouds(62, 8, 320, 420, cols=("#8aa0c4", "#a8bcd8"), k=.7)
    b += poly([(-60, 900), (-60, 660), (200, 600), (460, 520), (640, 540), (700, 620), (860, 700), (1000, 900)], "#4a5472")
    b += path("M-60 660 L200 600 L460 520 L640 540 L700 620 C600 590 560 640 470 596 C380 640 300 620 220 672 C140 650 60 710 -60 690 Z", SNOW[0])
    b += pine(470, 556, 1.12) + hill(850, SNOW[1], 63, 14)
    return b + snowfall(64, 200)


def dream():
    b = vgrad(0, 0, W, 560, "#e89a4a", "#f4c468", "#fbe6a8") + glow(820, 150, 520, "#fff4c0", .95) + circ(820, 150, 74, "#fffbe0")
    b += ridge(560, 250, "#c8844a", 65, 5) + poly([(-60, 900), (-60, 120), (120, 170), (210, 330), (330, 380), (430, 620), (520, 900)], "#8a4e30")
    b += poly([(1660, 900), (1660, 90), (1470, 190), (1390, 360), (1250, 420), (1170, 640), (1060, 900)], "#9a5a34")
    b += poly([(120, 170), (210, 330), (330, 380), (300, 600), (180, 420)], "#6e3a26") + poly([(1470, 190), (1390, 360), (1250, 420), (1320, 600), (1420, 420)], "#74402a")
    b += hill(700, "#d8a058", 66, 16) + hill(780, "#b87a42", 67, 10)
    m = path("M-190 -10 L-60 -24 L-50 6 L-188 18 Z", "#232028") + ell(-198, 4, 14, 22, "#141318")
    m += path("M-70 -36 C-20 -62 60 -66 112 -46 L112 10 L-70 10 Z", "#38425e") + rect(104, -40, 34, 22, "#d0a07c") + circ(150, -34, 30, "#d0a07c") + path("M136 -60 C186 -76 196 -30 172 -10 L140 -12 C160 -30 156 -48 136 -60 Z", "#241a14")
    m += path("M138 -36 q8 6 15 0", "none", INK, 4) + path("M60 -30 C40 0 10 6 -20 12", "none", "#2c3450", 20) + circ(-28, 14, 10, "#d0a07c") + circ(36, -40, 12, "#9a2a28")
    b += g(m, 800, 790, 1.55)
    b += path("M855 735 C840 780 870 800 850 830 C835 850 860 860 870 872", "none", "#9a2a28", 7)
    b += path("M1010 340 q30 -26 60 -4 q30 -22 60 4 q-32 -8 -60 8 q-28 -16 -60 -8 Z", "#3a2418") + path("M560 260 q22 -18 44 -2 q22 -16 44 2 q-24 -6 -44 6 q-20 -12 -44 -6 Z", "#3a2418")
    return b


def motherland():
    b = vgrad(0, 0, W, 520, "#232c58", "#5a5a88", "#d8906a") + stars(68, 60, 220) + hill(470, "#3a4a50", 69, 24)
    b += "".join(fir(x, 486, .6, "#2a3c40") for x in range(30, 620, 40))
    b += path("M-20 560 C300 500 520 640 900 560 C1200 500 1400 540 1620 520 L1620 590 C1300 620 1100 570 920 630 C600 720 300 570 -20 640 Z", "#7a90b0")
    b += hill(620, "#8a7a38", 70, 14) + grass(71, 640, 760, 260, ("#b89a40", "#d0b050")) + hill(760, "#3e4428", 72, 10)
    for x, y, s in ((820, 700, .62), (1050, 690, .7), (1300, 705, .6), (940, 730, .5)):
        h = rect(-130, -130, 260, 130, "#6a4a30") + "".join(line(-130, a, 130, a, "#4a3220", 6) for a in (-100, -70, -40)) + poly([(-160, -124), (0, -230), (160, -124)], "#8a7444")
        h += glow(-60, -70, 110, "#ffcc70", .8) + "".join(rect(a, -98, 52, 50, "#ffd98a", 0, 'stroke="#d8e0dc" stroke-width="9"') + line(a + 26, -98, a + 26, -48, "#d8e0dc", 5) for a in (-86, 34))
        b += g(h, x, y, s)
    b += birch(250, 760, 1.55, 73) + birch(390, 744, 1.3, 74)
    b += path("M560 900 C700 820 900 800 1620 800 L1620 850 C1100 850 900 860 800 900 Z", "#7a6448")
    b += g(horse(0, 0, 1.0, 1, "#2e1e18", False) + cart(-220, 0, 1.3), 1330, 840, .55)
    return b + grass(75, 790, 900, 180, ("#5a6434", "#7a7a3c"))


def road():
    b = vgrad(0, 0, W, 580, "#090f28", "#1c2a54", "#4a6090") + stars(76, 240, 500) + glow(1180, 170, 60, "#fff", .9) + circ(1180, 170, 6, "#fff") + glow(520, 250, 40, "#cfe0ff", .9) + circ(520, 250, 4, "#fff")
    b += ridge(600, 150, "#24305a", 77, 6) + hill(580, "#1c2646", 78, 16) + rect(0, 590, W, 310, "#161c2e")
    b += poly([(380, 900), (770, 590), (830, 590), (1140, 900)], "#5a6488") + poly([(560, 900), (792, 590), (808, 590), (900, 900)], "#7a84a6", op(.6))
    r = R(79)
    for _ in range(420):
        y = r.uniform(600, 895); t = (y - 590) / 310
        x = 800 + r.uniform(-1, 1) * (30 + 340 * t)
        b += ell(x, y, 2 + 7 * t * r.random(), 1 + 3 * t * r.random(), r.choice(("#b8c4e0", "#8a94b8", "#dce6ff", "#444c6c")))
    for y, o in ((590, .35), (640, .18)):
        b += ell(800, y, 900, 30, "#9ab0d8", op(o))
    b += figure(792, 800, .95, 1, "#0e1020", "#0e1020", "#3a3440")
    b += g(crown(0, -250, 150, 120, ("#14281e", "#1c3428", "#0e2018"), 80, 140) + path("M-20 0 C-10 -90 -26 -140 -6 -200 L18 -196 C8 -130 16 -60 30 0 Z", "#14141a"), 190, 800, 1.5)
    return b


def prophet():
    b = vgrad(0, 0, W, 600, "#101a3c", "#3a3c70", "#c07a60") + stars(81, 200, 420) + glow(1150, 140, 70, "#fff", 1) + circ(1150, 140, 7, "#fff")
    b += ridge(620, 170, "#4a3a58", 82, 5) + hill(620, "#8a5a50", 83, 30) + hill(720, "#6a4440", 84, 20) + hill(830, "#4c3232", 85, 10)
    m = path("M-60 0 C-46 -80 -34 -150 -24 -196 C-6 -214 26 -210 36 -188 C44 -130 56 -70 70 0 L40 -10 L20 4 L0 -12 L-30 2 Z", "#6a5a4c") + poly([(-20, -70), (14, -82), (20, -40), (-16, -34)], "#857060")
    m += circ(8, -234, 26, "#b8865e") + path("M-18 -236 C-28 -280 40 -282 36 -246 C22 -256 0 -250 -4 -218 L-30 -186 Z", "#c8c4b8") + path("M4 -218 C24 -212 36 -220 36 -228 C46 -186 28 -152 10 -136 C4 -170 -6 -190 4 -218 Z", "#dcd8cc")
    m += circ(20, -238, 3, INK) + path("M4 -176 L50 -140 L76 -160", "none", "#5a4a3e", 20) + circ(82, -164, 11, "#b8865e") + line(96, 4, 76, -270, "#3e2a1a", 10)
    b += g(m, 620, 800, 1.6)
    # birds, a hare and a fox keep him company
    bird = lambda x, y, s: g(ell(0, -18, 24, 16, "#2c2430") + circ(20, -34, 11, "#2c2430") + poly([(30, -36), (44, -32), (30, -28)], "#c89a4a") + poly([(-18, -22), (-48, -12), (-18, -8)], "#2c2430") + line(-4, -4, -4, 8, "#2c2430", 4) + line(8, -4, 8, 8, "#2c2430", 4), x, y, s, -1)
    b += bird(880, 800, 1.2) + bird(960, 830, .95) + bird(420, 836, 1.0)
    hare = ell(0, -28, 40, 30, "#c8b8a0") + circ(32, -62, 21, "#c8b8a0") + ell(24, -98, 7, 26, "#c8b8a0") + ell(42, -96, 7, 26, "#b8a890") + circ(40, -66, 3, INK) + circ(-36, -30, 11, "#efe8da")
    b += g(hare, 1100, 815, 1.1, -1)
    return b + "".join(rect(x, y, 8, 8, "#c89a7a", 4, op(.6)) for x, y in ((200, 850), (760, 870), (1300, 846), (1450, 876))) + grass(86, 800, 900, 90, ("#8a7050", "#6a5440"))


PICTURES = {"01_beggar": beggar, "02_angel": angel, "03_sail": sail, "04_byron": byron, "05_death_of_the_poet": death, "06_prisoner": prisoner,
            "07_cornfield": niva, "08_prayer": prayer, "09_meditation": duma, "10_dagger": dagger, "11_lullaby": cradle, "12_three_palms": palms,
            "13_prayer_rays": rays, "14_weary": bench, "15_masquerade": ball, "16_clouds": clouds_poem, "17_native_land": motherland, "18_dream": dream,
            "19_cliff": cliff, "20_pine": north, "21_road": road, "22_prophet": prophet}


def cover(title, author, sub, size):
    """3000x3000: the lone white sail on a blue sea, the snows of the Caucasus behind."""
    b = vgrad(0, 0, 3000, 2200, "#122048", "#2c5c94", "#8cb8d0", "#f4dcb0") + glow(2400, 1750, 800, "#ffe4a0", .8)
    b += ridge(2240, 520, "#6478a0", 87, 6, 3000, 2300, True) + ridge(2260, 270, "#465a84", 88, 8, 3000, 2300)
    b += vgrad(0, 2220, 3000, 780, "#4a8cb0", "#10305c") + waves(89, 2240, 3000, ("#9fd4dc", "#5fa8c4", "#d8f0ec"), 500, 3000, 1.8)
    b += boat(1500, 2640, 2.5) + waves(90, 2690, 3000, ("#cfeee8", "#6fb8cc"), 110, 3000, 1.8)
    txt = '<g font-family="Lora, Georgia, serif" text-anchor="middle">'
    txt += f'<text x="1500" y="300" font-size="100" letter-spacing="30" fill="#e3c27a">{author}</text>'
    txt += f'<text x="1500" y="720" font-size="{size}" font-weight="700" fill="{CREAM}">{title}</text>'
    txt += rect(1270, 830, 460, 7, GOLD) + rect(1370, 862, 260, 3, GOLD) + f'<text x="1500" y="1000" font-size="88" letter-spacing="18" fill="{CREAM}" opacity=".9">{sub}</text></g>'
    return svg(b + txt, 3000, 3000, vignette=False)


if __name__ == "__main__":
    os.makedirs("art", exist_ok=True)
    for name, f in PICTURES.items():
        _ids[0] = 0
        open(f"art/{name}.svg", "w", encoding="utf-8").write(svg(f()))
    for fn, a in (("cover", ("Selected Poems", "MIKHAIL LERMONTOV", "1830–1841", 300)), ("cover_ru", ("Избранные стихи", "МИХАИЛ ЛЕРМОНТОВ", "1830–1841", 280))):
        _ids[0] = 0
        open(f"art/{fn}.svg", "w", encoding="utf-8").write(cover(*a))
    print(len(PICTURES), "pictures + 2 covers")

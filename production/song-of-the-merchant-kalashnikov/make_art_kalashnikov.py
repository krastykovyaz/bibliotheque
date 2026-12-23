#!/usr/bin/env python3
"""Illustrations and covers for The Song of the Merchant Kalashnikov: flat storybook-epic style, old Moscow in winter (white stone,
gold domes, crimson halls, blue snow). The fight and the execution are shown with restraint: no blood, no axe, no falling man.
Run in this folder:  python3 make_art_kalashnikov.py [--png]"""
import math, os, random, sys

REG = {}     # name -> (function, alt text, camera focus points, effect)
SKIN, INK, GOLD, SILVER = "#e6bd97", "#241a1c", "#e0ac3c", "#d9dfea"
CRIM, DCRIM, BLACK, BLUE, GREEN, WHITE = "#a8302c", "#6c1f24", "#23222c", "#2f5183", "#3d6a4c", "#eef1f7"
WOOD, DWOOD, SNOW, SNOW2, BEARD = "#7a4c30", "#4a2c22", "#e8eef8", "#c6d2e8", "#6a4128"
R = random.Random


def art(name, alt, focus, fx=None):
    def deco(fn):
        REG[name] = (fn, alt, focus, fx)
        return fn
    return deco


def svg(body, c1, c2, w=1600, h=900):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}"><defs><linearGradient id="sky" x1="0" y1="0" x2="0" y2="1">'
            f'<stop offset="0" stop-color="{c1}"/><stop offset="1" stop-color="{c2}"/></linearGradient></defs><rect width="{w}" height="{h}" fill="url(#sky)"/>{body}</svg>')


def rect(x, y, w, h, f, rx=0, extra=""):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{f}" {extra}/>'


def circ(x, y, r, f, op=1):
    return f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{r}" fill="{f}" opacity="{op}"/>'


def path(d, f="none", stroke=None, sw=0, op=1):
    s = f' stroke="{stroke}" stroke-width="{sw}" stroke-linecap="round" stroke-linejoin="round"' if stroke else ""
    return f'<path d="{d}" fill="{f}" opacity="{op}"{s}/>'


def at(x, y, s, body, flip=1, rot=0):
    return f'<g transform="translate({x} {y}) rotate({rot}) scale({s*flip} {s})">{body}</g>'


def glow(x, y, r, a=.2, c="#ffcf70"):
    return circ(x, y, r, c, a * .45) + circ(x, y, r * .62, c, a * .6) + circ(x, y, r * .3, c, a)


def flakes(seed, n, op=.85, h=900, w=1600):
    r = R(seed)
    return "".join(circ(r.uniform(0, w), r.uniform(0, h), round(r.uniform(2, 5), 1), "#fff", op) for _ in range(n))


# ------------------------------------------------------------------ people (feet at 0,0; about 300 high)
def hat(kind, c):
    if kind == "crown":
        return (path("M-38 -282 L-34 -318 Q0 -366 34 -318 L38 -282 Z", GOLD) + path("M-38 -284 Q0 -300 38 -284", "none", "#5a3a22", 15) +
                path("M0 -352 V-384 M-12 -372 H12", "none", GOLD, 7) + circ(0, -322, 7, CRIM) + circ(-18, -308, 5, BLUE) + circ(18, -308, 5, GREEN))
    if kind == "sable":      # cloth crown, fur band
        return path("M-34 -286 Q-30 -344 6 -340 Q38 -332 34 -286 Z", c) + path("M-40 -286 Q0 -304 40 -286", "none", "#3a2418", 19)
    if kind == "boyar":      # the tall fur hat
        return path("M-34 -280 L-40 -372 Q0 -392 40 -372 L34 -280 Z", "#5a3a24") + path("M-36 -284 Q0 -298 36 -284", "none", c, 9)
    if kind == "skufia":     # the oprichnik's black cap
        return path("M-35 -282 Q-34 -330 0 -334 Q34 -330 35 -282 Z", BLACK) + path("M-36 -283 Q0 -298 36 -283", "none", "#0e0d14", 12)
    if kind == "kerchief":
        return path("M-42 -232 Q-54 -312 0 -310 Q54 -312 42 -232 Q34 -284 0 -286 Q-34 -284 -42 -232 Z", c)
    if kind == "kokoshnik":
        return path("M-40 -282 Q-46 -352 0 -368 Q46 -352 40 -282 Q0 -302 -40 -282 Z", c) + "".join(circ(x, y, 5, WHITE) for x, y in ((-22, -312), (0, -330), (22, -312), (0, -304)))
    return ""


def person(x, y, s=1.0, coat=BLUE, trim=GOLD, cap=None, capc=CRIM, hair="#5a3520", beard=None, arms=((-76, -110), (76, -110)), belt=None,
           flip=1, mood="calm", tilt=0, boots=INK, rot=0, fist=False, cross=False):
    (lx, ly), (rx, ry) = arms
    g = path("M-34 -40 L-38 0 L-10 0 L-12 -40 Z M12 -40 L10 0 L38 0 L34 -40 Z", boots)
    arm = lambda sx, hx, hy: (path(f"M{sx} -206 Q{(sx+hx)/2 + (18 if hx > sx else -18)} {(-206+hy)/2 + 14} {hx} {hy}", "none", coat, 30) +
                              circ(hx, hy, 19 if fist else 14, SKIN) + (circ(hx, hy, 21, "#4a2c1e") if fist else ""))
    g += path("M-46 -222 Q0 -246 46 -222 L66 -30 Q0 -14 -66 -30 Z", coat)
    g += path("M0 -232 V-24", "none", trim, 7) + "".join(circ(0, yy, 6, trim) for yy in (-200, -176, -152))
    g += path("M-62 -34 Q0 -18 62 -34", "none", trim, 8)
    g += path("M-54 -128 Q0 -114 54 -128", "none", belt or trim, 16)
    g += arm(-38, lx, ly) + arm(38, rx, ry)
    if cross:
        g += path("M-12 -232 L0 -188 L12 -232", "none", "#8a5a30", 3) + path("M0 -190 V-162 M-9 -181 H9", "none", "#c47a3a", 7)
    h = circ(0, -262, 34, SKIN)
    h += path("M-34 -262 Q-40 -302 0 -300 Q40 -302 34 -262 Q24 -286 0 -286 Q-24 -286 -34 -262 Z", hair)
    ey = -262 + (8 if mood == "bowed" else 0)
    if mood in ("bowed", "closed"):
        h += path(f"M-18 {ey} q7 6 14 0 M4 {ey} q7 6 14 0", "none", INK, 4)
    else:
        h += circ(-12, ey, 4.5, INK) + circ(12, ey, 4.5, INK)
    brows = {"angry": f"M-24 {ey-18} L-5 {ey-9} M24 {ey-18} L5 {ey-9}", "sad": f"M-22 {ey-9} L-6 {ey-17} M22 {ey-9} L6 {ey-17}"}.get(mood, f"M-20 {ey-12} H-6 M6 {ey-12} H20")
    h += path(brows, "none", "#3a2418", 4.5)
    if beard:
        h += path("M-32 -254 Q-36 -204 0 -192 Q36 -204 32 -254 Q18 -236 0 -240 Q-18 -236 -32 -254 Z", beard) + path("M-13 -240 Q0 -247 13 -240", "none", beard, 7)
    else:
        h += path("M-9 -241 Q0 -236 9 -241" if mood != "sad" else "M-9 -238 Q0 -244 9 -238", "none", "#8a4038", 3.5)
    h += hat(cap, capc)
    g += f'<g transform="rotate({tilt} 0 -228)">{h}</g>'
    return at(x, y, s, g, flip, rot)


def woman(x, y, s=1.0, dress=BLUE, trim=GOLD, hair="#b98a45", cap="kerchief", capc=CRIM, arms=((-60, -120), (60, -120)), flip=1, mood="calm", braid=True, loose=False, rot=0):
    (lx, ly), (rx, ry) = arms
    g = path("M-32 -212 Q0 -226 32 -212 L82 0 Q0 18 -82 0 Z", dress) + path("M0 -214 V4", "none", trim, 12) + path("M-78 -4 Q0 14 78 -4", "none", trim, 9)
    for sx, hx, hy in ((-26, lx, ly), (26, rx, ry)):
        g += path(f"M{sx} -198 Q{(sx+hx)/2 + (16 if hx > sx else -16)} {(-198+hy)/2 + 16} {hx} {hy}", "none", WHITE, 24) + circ(hx, hy, 12, SKIN)
    if loose:
        g += path("M-30 -280 Q-80 -230 -62 -170 Q-84 -140 -66 -112 L-34 -150 Q-48 -200 -22 -250 Z M30 -280 Q80 -230 62 -170 Q84 -140 66 -112 L34 -150 Q48 -200 22 -250 Z", hair)
    g += circ(0, -250, 32, "#ecc7a4" if mood != "pale" else "#efe0da")
    g += path("M-32 -250 Q-38 -290 0 -288 Q38 -290 32 -250 Q20 -278 0 -274 Q-20 -278 -32 -250 Z", hair)
    if mood == "closed":
        g += path("M-17 -250 q6 6 12 0 M5 -250 q6 6 12 0", "none", INK, 4)
    else:
        g += circ(-11, -250, 4.5, INK) + circ(11, -250, 4.5, INK)
    if mood in ("pale", "closed", "sad"):
        g += path("M-20 -261 L-6 -267 M20 -261 L6 -267", "none", "#6a4428", 3.5) + path("M-8 -230 Q0 -236 8 -230", "none", "#a05048", 3.5)
    else:
        g += path("M-8 -232 Q0 -227 8 -232", "none", "#a84a42", 4) + circ(-19, -238, 6, "#e0786a", .5) + circ(19, -238, 6, "#e0786a", .5)
    if braid and not loose:
        g += "".join(circ(32 + i * 3, -228 + i * 22, 12 - i, hair) for i in range(5)) + path("M40 -130 l16 20 M44 -134 l-6 26", "none", CRIM, 7)
    if cap == "kokoshnik":
        g += at(0, 14, 1, hat("kokoshnik", capc))
    elif cap == "kerchief":
        g += path("M-38 -222 Q-52 -298 0 -296 Q52 -298 38 -222 Q32 -272 0 -274 Q-32 -272 -38 -222 Z", capc)
    return at(x, y, s, g, flip, rot)


# ------------------------------------------------------------------ things
def candle(x, y, h=70):
    return glow(x, y - h - 16, 120, .22) + rect(x - 8, y - h, 16, h, "#f1e6c8") + path(f"M{x} {y-h-34} q-14 22 0 32 q14 -10 0 -32", "#ffd25a") + rect(x - 18, y - 4, 36, 8, GOLD, 3)


def goblet(x, y, s=1.0):
    return at(x, y, s, path("M-18 -44 H18 Q16 -16 3 -14 V-6 H14 V0 H-14 V-6 H-3 V-14 Q-16 -16 -18 -44 Z", GOLD))


def gusli(x, y, s=1.0, rot=0):
    g = path("M-80 -30 L70 -46 Q96 -6 66 30 L-80 30 Z", "#b9763c", "#6a3c20", 6) + circ(30, -6, 13, DWOOD)
    g += "".join(path(f"M-70 {yy} L66 {yy-6}", "none", "#fff0c0", 2.5) for yy in range(-22, 30, 9))
    return at(x, y, s, g, 1, rot)


def table(x0, x1, y, cloth=None):
    g = rect(x0 + 30, y, 26, 900 - y, DWOOD) + rect(x1 - 56, y, 26, 900 - y, DWOOD)
    if cloth:
        g += path(f"M{x0} {y} H{x1} L{x1+10} {y+80} " + " ".join(f"Q{x1+10-(i+.5)*(x1-x0+20)/10} {y+104} {x1+10-(i+1)*(x1-x0+20)/10} {y+80}" for i in range(10)) + " Z", cloth)
        g += path(f"M{x0} {y+62} H{x1}", "none", CRIM, 9)
    else:
        g += rect(x0, y, x1 - x0, 34, WOOD, 4) + path(f"M{x0+10} {y+17} H{x1-10}", "none", "#5a3420", 3)
    return g


def hall(wall="#7c2c2a", arch="#571c20", floor="#5a3626", vault="#a0522f"):
    b = rect(0, 0, 1600, 900, wall)
    for x in (0, 400, 800, 1200):
        b += path(f"M{x} 0 H{x+400} V230 Q{x+400} 60 {x+200} 60 Q{x} 60 {x} 230 Z", vault) + path(f"M{x+22} 230 Q{x+26} 86 {x+200} 84 Q{x+374} 86 {x+378} 230", "none", GOLD, 5, .7)
        b += path(f"M{x+120} 440 V260 Q{x+200} 150 {x+280} 260 V440 Z", "#1d2748", arch, 18) + path(f"M{x+200} 200 V440 M{x+124} 330 H{x+276}", "none", arch, 7)
        b += "".join(circ(x + 200 + dx, 118, 9, GOLD, .8) for dx in (-60, 0, 60))
    for x in (0, 400, 800, 1200, 1600):
        b += rect(x - 34, 200, 68, 470, arch) + rect(x - 48, 210, 96, 26, GOLD) + rect(x - 44, 640, 88, 30, "#3e1418")
    b += rect(0, 660, 1600, 240, floor) + "".join(path(f"M{800+(i-6)*150} 660 L{800+(i-6)*300} 900", "none", "#442818", 4) for i in range(13))
    return b


def room(wall="#4a3328", floor="#3a261e"):
    b = rect(0, 0, 1600, 900, wall) + "".join(rect(0, y, 1600, 6, "#2e1e16") for y in range(70, 690, 78)) + rect(0, 690, 1600, 210, floor)
    return b + "".join(path(f"M{x} 690 L{(x-800)*1.4+800} 900", "none", "#2a1a12", 4) for x in range(0, 1700, 190))


def window(x, y, w=190, h=230, sky="#1c2a52", snow=True, seed=3):
    g = rect(x - 18, y - 18, w + 36, h + 36, "#8a5a34", 8) + rect(x, y, w, h, sky)
    if snow:
        r = R(seed)
        g += "".join(circ(x + r.uniform(6, w - 6), y + r.uniform(6, h - 6), 3, "#fff", .85) for _ in range(34))
    return g + path(f"M{x+w/2} {y} V{y+h} M{x} {y+h*.46} H{x+w}", "none", "#8a5a34", 9) + rect(x - 30, y + h + 14, w + 60, 18, "#a06c40")


def icon_corner(x, y):
    g = rect(x - 60, y - 80, 120, 150, GOLD, 8) + rect(x - 46, y - 66, 92, 122, "#7a2a22", 4) + circ(x, y - 20, 30, GOLD, .85) + circ(x, y - 18, 17, SKIN) + path(f"M{x-30} {y+54} Q{x} {y-14} {x+30} {y+54} Z", "#2a3a6a")
    g += path(f"M{x-84} {y-60} Q{x-50} {y-108} {x} {y-96} Q{x+50} {y-108} {x+84} {y-60} L{x+70} {y+60} Q{x+64} {y-30} {x+60} {y-70} Z", WHITE, None, 0, .9)
    return g + path(f"M{x} {y+86} V{y+104}", "none", GOLD, 3) + glow(x, y + 118, 70, .28) + circ(x, y + 118, 13, CRIM) + path(f"M{x} {y+92} q-8 14 0 18 q8 -5 0 -18", "#ffd25a")


def door(x, y, w=230, h=430, open_=False):
    g = rect(x - 22, y - 22, w + 44, h + 22, "#8a5a34", 6)
    if open_:
        g += rect(x, y, w, h, "#1b2950") + flakes_box(x, y, w, h, 7) + path(f"M{x+w} {y} L{x+w+110} {y+30} V{y+h+30} L{x+w} {y+h} Z", WOOD, DWOOD, 6)
    else:
        g += rect(x, y, w, h, WOOD) + "".join(path(f"M{x+i*w/4} {y} V{y+h}", "none", DWOOD, 5) for i in (1, 2, 3)) + rect(x, y + 80, w, 18, "#3a3a44") + rect(x, y + h - 100, w, 18, "#3a3a44")
    return g


def flakes_box(x, y, w, h, seed, n=50):
    r = R(seed)
    return "".join(circ(x + r.uniform(4, w - 4), y + r.uniform(4, h - 4), 3.5, "#fff", .9) for _ in range(n))


def dome(x, y, s=1.0, col=GOLD):
    g = rect(-26, -10, 52, 90, "#e9e4da") + path("M-10 8 v34 M10 8 v34", "none", "#6a7090", 7)
    g += path("M-34 -10 Q-62 -62 -18 -88 Q-2 -100 0 -120 Q2 -100 18 -88 Q62 -62 34 -10 Z", col) + path("M0 -118 V-152 M-12 -140 H12", "none", col, 6)
    return at(x, y, s, g)


def church(x, y, s=1.0):
    g = rect(-110, -170, 220, 170, "#efeae0") + "".join(path(f"M{a} -170 Q{a+36} -214 {a+73} -170 Z", "#efeae0") for a in (-110, -37, 37))
    g += "".join(rect(a - 9, -130, 18, 54, "#5a6488", 9) for a in (-70, 0, 70)) + rect(-38, -268, 76, 100, "#e9e4da") + dome(0, -268 - 60, 1.15) + dome(-80, -250, .72) + dome(80, -250, .72)
    return at(x, y, s, g)


def kremlin(y=520, towers=(250, 1050), churches=((560, .95), (760, 1.15), (1360, .8)), wall="#e6ded2", shade="#c9bdb0", x0=0, x1=1600):
    b = "".join(church(x, y - 40, s) for x, s in churches)
    b += rect(x0, y - 40, x1 - x0, 150, wall) + rect(x0, y + 60, x1 - x0, 50, shade)
    b += "".join(path(f"M{x} {y-40} V{y-86} L{x+13} {y-70} L{x+26} {y-86} V{y-40} Z", wall) for x in range(x0 + 6, x1 - 20, 46))
    for tx in towers:
        b += rect(tx - 62, y - 190, 124, 300, wall) + rect(tx + 22, y - 190, 40, 300, shade) + rect(tx - 76, y - 202, 152, 22, shade)
        b += path(f"M{tx-60} {y-200} L{tx} {y-370} L{tx+60} {y-200} Z", "#4d6a5c") + path(f"M{tx} {y-368} V{y-412}", "none", GOLD, 7) + circ(tx, y - 416, 11, GOLD)
        b += "".join(rect(tx - 9, y + dy, 18, 44, "#5a5670", 9) for dy in (-150, -40))
    return b


def snowground(y, c1=SNOW, c2=SNOW2):
    return path(f"M0 {y} Q420 {y-30} 840 {y+4} T1600 {y-8} V900 H0 Z", c1) + path(f"M0 {y+110} Q500 {y+70} 950 {y+124} T1600 {y+90} V900 H0 Z", c2, None, 0, .55)


def loghouse(x, y, s=1.0, wall="#6c4530", lit=True):
    g = "".join(rect(-150, -230 + i * 38, 300, 36, wall, 14) + circ(-150, -212 + i * 38, 18, "#8a5c3c") + circ(150, -212 + i * 38, 18, "#8a5c3c") for i in range(6))
    g += path("M-190 -226 L0 -370 L190 -226 Z", "#573626") + path("M-198 -224 L0 -382 L198 -224", "none", SNOW, 26)
    f = "#ffd06a" if lit else "#27304e"
    g += "".join(rect(a - 30, -170, 60, 72, f) + path(f"M{a} -170 V-98 M{a-30} -134 H{a+30}", "none", "#4a2c1c", 6) + path(f"M{a-38} -174 L{a} -196 L{a+38} -174", "none", "#d9c4a0", 9) for a in (-72, 72))
    return at(x, y, s, g)


def fence(x0, x1, y, h=210):
    return "".join(path(f"M{x} {y} V{y-h} L{x+23} {y-h-22} L{x+46} {y-h} V{y} Z", WOOD, DWOOD, 4) for x in range(x0, x1, 48)) + rect(x0, y - h * .7, x1 - x0, 16, DWOOD)


def horse(x, y, s=1.0, col="#2c2428", mane="#14101a", flip=1):
    g = "".join(path(d, "none", col, 24) for d in ("M-90 -140 L-104 -70 L-92 0", "M-50 -140 L-44 -70 L-58 0", "M60 -140 L66 -72 L56 0", "M96 -150 L142 -104 L126 -58"))
    g += path("M-110 -170 Q-190 -170 -172 -60 Q-150 -128 -104 -130 Z", mane)
    g += '<ellipse cx="0" cy="-160" rx="124" ry="58" fill="%s"/>' % col
    g += path("M62 -192 Q104 -280 142 -300 L202 -252 Q210 -226 184 -226 L148 -246 Q130 -200 112 -140 Z", col) + path("M136 -296 L138 -330 L160 -300 Z", col)
    g += path("M72 -200 Q100 -276 138 -298 L148 -284 Q112 -250 100 -184 Z", mane) + circ(166, -270, 6, WHITE)
    g += path("M-52 -208 Q0 -224 52 -208 L62 -132 Q0 -118 -62 -132 Z", CRIM) + path("M-60 -140 Q0 -126 60 -140", "none", GOLD, 9) + path("M146 -282 L182 -232 M172 -240 Q90 -200 40 -230", "none", GOLD, 5)
    return at(x, y, s, g, flip)


def bolts(x, y):
    cols = (CRIM, BLUE, GREEN, GOLD, "#7a3a78", "#c8607a")
    return "".join(rect(x + i * 58, y - 34 - (i % 2) * 8, 52, 34 + (i % 2) * 8, c, 14) + circ(x + i * 58 + 26, y - 17, 9, "#fff", .45) for i, c in enumerate(cols))


def pine(x, y, h=300, col="#27473f", snow=True):
    g = rect(x - 8, y - h * .22, 16, h * .22, DWOOD)
    for i in range(4):
        w, top, bot = h * .36 * (1 - i * .18), y - h * (.5 + i * .17), y - h * (.18 + i * .19)
        g += path(f"M{x} {top} L{x+w} {bot} L{x-w} {bot} Z", col)
        if snow:
            g += path(f"M{x} {top} L{x+w*.34} {top+(bot-top)*.34} Q{x} {top+(bot-top)*.24} {x-w*.34} {top+(bot-top)*.34} Z", SNOW)
    return g


def chain(x0, x1, y, sag=34, posts=5):
    step = (x1 - x0) / (posts - 1)
    g = "".join(path(f"M{x0+i*step} {y} Q{x0+(i+.5)*step} {y+sag} {x0+(i+1)*step} {y}", "none", SILVER, 10) +
                path(f"M{x0+i*step} {y} Q{x0+(i+.5)*step} {y+sag} {x0+(i+1)*step} {y}", "none", "#8f9ab4", 4).replace('fill="none"', 'fill="none" stroke-dasharray="4 20"') for i in range(posts - 1))
    return g + "".join(rect(x0 + i * step - 9, y - 14, 18, 90, DWOOD, 4) + circ(x0 + i * step, y - 16, 14, GOLD) for i in range(posts))


def crowd(seed, n, x0, x1, y, s=.55):
    r = R(seed)
    out = []
    for i in range(n):
        x = x0 + (x1 - x0) * (i + r.uniform(.2, .8)) / n
        c = r.choice(("#4a3a58", "#2f5560", "#6a3a30", "#3d4a78", "#5a5040", "#33524a"))
        if r.random() < .32:
            out.append(woman(round(x), y + r.randint(-14, 14), s, c, "#d8c090", capc=r.choice((CRIM, "#e8e0d0", GREEN)), braid=False))
        else:
            out.append(person(round(x), y + r.randint(-14, 14), s, c, "#c8a878", r.choice(("sable", "sable", "boyar", None)), r.choice((CRIM, BLUE, GREEN)), beard=r.choice((BEARD, "#3a2818", None, "#c8c0b8"))))
    return "".join(out)


def throne(x, y, s=1.0):
    g = path("M-130 0 V-330 Q-130 -440 0 -470 Q130 -440 130 -330 V0 Z", "#5c1a22", GOLD, 14) + circ(0, -480, 20, GOLD)
    g += rect(-160, -140, 46, 140, GOLD, 8) + rect(114, -140, 46, 140, GOLD, 8) + rect(-180, 0, 360, 34, "#8a2a2c", 6) + rect(-220, 34, 440, 34, "#6c1f24", 6)
    return at(x, y, s, g)


def tsar(x, y, s=1.0, arms=((-90, -130), (90, -130)), mood="calm", flip=1):
    return person(x, y, s, "#b4862c", "#fbe08a", "crown", hair="#4a3a34", beard="#5c4a44", arms=arms, belt=CRIM, mood=mood, flip=flip, boots=DCRIM)


def kirib(x, y, s=1.0, cap="skufia", **kw):
    """The young oprichnik: black kaftan with a crimson sash, fair curls, no beard."""
    kw.setdefault("hair", "#2c1c18")
    return person(x, y, s, BLACK, "#9a3438", cap, CRIM, belt=CRIM, **kw)


def kalash(x, y, s=1.0, cap="sable", **kw):
    """The merchant: deep blue kaftan, gold sash, chestnut beard."""
    kw.setdefault("hair", "#7a4a26")
    kw.setdefault("beard", "#7a4a26")
    return person(x, y, s, BLUE, "#e8c070", cap, GREEN, belt="#d89a34", **kw)


def staff(x0, y0, x1, y1):
    return path(f"M{x0} {y0} L{x1} {y1}", "none", "#3a2216", 15) + circ(x0, y0, 20, GOLD) + path(f"M{x1} {y1-34} L{x1} {y1+12}", "none", "#9aa2b8", 13)


# ------------------------------------------------------------------ scenes
@art("1_gusli", "Three gusli players sing in a candlelit hall before a boyar and his lady, who holds out a silver platter", [[0.3, 0.6], [0.76, 0.58], [0.5, 0.3]], "flicker")
def s_gusli():
    b = hall("#6a3a2c", "#4a2420", "#5a3a28", "#8a5030") + glow(800, 420, 520, .16)
    for x, c, cap in ((230, GREEN, "sable"), (470, "#7a3a2a", None), (710, "#3d4a78", "sable")):
        b += person(x, 840, 1.28, c, GOLD, cap, CRIM, beard="#c9c2b8" if x == 470 else BEARD, hair="#c9c2b8" if x == 470 else "#5a3520",
                    arms=((-52, -150), (60, -140)), mood="closed" if x == 470 else "calm") + gusli(x + 4, 650, 1.05, -12)
        b += circ(x - 66, 648, 17, SKIN) + circ(x + 78, 660, 17, SKIN)
    b += person(1090, 840, 1.34, "#6a2a50", GOLD, "boyar", GOLD, beard="#8a5a30", arms=((-70, -140), (80, -150))) + goblet(1198, 636, 1.5)
    b += woman(1340, 840, 1.3, CRIM, GOLD, cap="kokoshnik", capc="#c8962c", arms=((-86, -128), (30, -140)))
    b += '<ellipse cx="1232" cy="682" rx="86" ry="18" fill="#cfd6e4"/>' + path("M1196 664 H1268 L1274 724 L1190 724 Z", WHITE) + path("M1194 712 H1272", "none", CRIM, 8)
    b += candle(900, 700, 90) + rect(870, 700, 60, 200, DWOOD)
    return svg(b, "#000", "#000")


@art("2_feast", "Tsar Ivan the Terrible sits in a golden crown at a long feast table between boyars in tall fur hats and oprichniks in black", [[0.5, 0.45], [0.2, 0.6], [0.8, 0.6]], "flicker")
def s_feast():
    b = hall() + glow(800, 380, 460, .18) + throne(800, 660, 1.05) + tsar(800, 700, 1.3, arms=((-82, -140), (108, -170))) + goblet(940, 474, 1.6)
    for x, c in ((150, "#5a3a6a"), (330, "#2f5a44"), (510, "#7a4a24")):
        b += person(x, 780, 1.12, c, GOLD, "boyar", GOLD, beard="#c9c2b8" if x == 330 else BEARD, arms=((-50, -140), (66, -150)))
    for x, m in ((1090, "calm"), (1270, "bowed"), (1450, "calm")):
        b += kirib(x, 780, 1.12, arms=((-60, -150), (56, -130)), mood=m, tilt=14 if m == "bowed" else 0)
    b += table(60, 1540, 640, "#efe6d4")
    b += "".join(goblet(x, 640, 1.15) for x in (190, 420, 620, 1000, 1180, 1390))
    b += "".join(f'<ellipse cx="{x}" cy="636" rx="62" ry="13" fill="{SILVER}"/>' + f'<ellipse cx="{x}" cy="618" rx="40" ry="22" fill="#b86a30"/>' for x in (300, 520, 1090, 1290))
    b += path("M738 624 Q800 668 862 624 Z", GOLD) + path("M856 628 L920 590", "none", GOLD, 12) + candle(80, 640) + candle(1520, 640)
    return svg(b, "#000", "#000")


@art("3_staff", "The dread Tsar rises and drives his iron-tipped staff into the oak floor while the young oprichnik stands with bowed head", [[0.34, 0.45], [0.7, 0.45], [0.42, 0.82]], "flicker")
def s_staff():
    b = hall("#5c2026", "#3e1216", "#6a4028", "#7a2c26") + throne(330, 690, .95)
    b += "".join(person(x, 720, .8, c, "#a88a60", "boyar", "#a88a60", beard=BEARD, mood="sad") for x, c in ((1330, "#4a3250"), (1450, "#2f4a3a"), (130, "#5a4020")))
    b += tsar(530, 840, 1.55, arms=((-86, -130), (100, -196)), mood="angry")
    b += staff(686, 434, 724, 820) + path("M724 836 L670 862 L640 858 M724 836 L780 868 L830 862 M724 836 L714 884 M724 836 L790 838", "none", "#241208", 7)
    b += kirib(1090, 840, 1.55, arms=((-60, -104), (60, -104)), mood="bowed", tilt=-20)
    return svg(b, "#000", "#000")


@art("4_ride", "Kiribeyevich rides through a snowy Moscow street while women admire him from the gates and Alyona hides her face in a striped veil", [[0.36, 0.5], [0.82, 0.65], [0.62, 0.3]], "snow")
def s_ride():
    b = kremlin(430, (150,), ((380, .6), (700, .72)), "#d8d4dc", "#bcb6c8", 0, 900) + loghouse(1010, 600, 1.0) + loghouse(1420, 610, 1.15, "#5c3a2c")
    b += snowground(640) + fence(900, 1180, 700, 190) + rect(1330, 480, 30, 230, DWOOD) + rect(1556, 480, 30, 230, DWOOD) + path("M1316 484 L1458 428 L1600 484", "none", DWOOD, 26)
    b += woman(1110, 790, .92, GREEN, GOLD, capc=CRIM, arms=((-30, -160), (50, -110))) + woman(1235, 800, .95, "#7a3a68", GOLD, cap="kokoshnik", capc=BLUE, arms=((-60, -120), (30, -170)))
    al = woman(0, 0, 1.0, BLUE, "#e8d8a0", capc=WHITE, arms=((-14, -232), (34, -200)), mood="closed")
    veil = path("M-52 -292 Q0 -330 52 -292 L80 -150 Q40 -170 20 -232 Q0 -244 -30 -224 L-70 -150 Z", "#f4ead8") + "".join(path(f"M{a} -296 L{a*1.5} -168", "none", CRIM, 6) for a in (-34, -16, 20, 40))
    b += at(1450, 810, 1.05, al + veil)
    b += horse(470, 830, 1.55) + kirib(455, 600, .98, cap="sable", arms=((-30, -130), (110, -140)))
    b += path("M410 560 L396 640 L440 668", "none", BLACK, 34) + rect(420, 656, 50, 24, INK, 8)
    return svg(b + flakes(4, 90), "#8f9ecb", "#f2dcc8")


@art("5_gifts", "The laughing Tsar holds out a ruby ring and a string of pearls to the young oprichnik for his courting", [[0.35, 0.45], [0.68, 0.55], [0.52, 0.6]], "flicker")
def s_gifts():
    b = hall("#6e2a30", "#4c161c", "#5e3a2a", "#98492c") + glow(760, 500, 420, .2) + throne(420, 680, 1.05)
    b += tsar(500, 830, 1.5, arms=((-80, -120), (178, -172)))
    b += kirib(1140, 840, 1.45, arms=((-178, -150), (46, -190)), mood="sad", tilt=-10)
    b += circ(768, 566, 17, "none") + f'<circle cx="772" cy="552" r="19" fill="none" stroke="{GOLD}" stroke-width="9"/>' + circ(772, 530, 13, "#d6264a")
    b += "".join(circ(766 + 62 * math.sin(t / 15 * math.pi), 580 + t * 8.5 if t < 8 else 580 + (15 - t) * 8.5 + 6, 8, "#f6f2ea") for t in range(16))
    b += rect(1360, 660, 170, 110, DWOOD, 10) + rect(1360, 640, 170, 36, GOLD, 12) + "".join(circ(x, 640, 11, c) for x, c in ((1390, "#d6264a"), (1430, "#f6f2ea"), (1470, BLUE), (1505, GOLD)))
    return svg(b, "#000", "#000")


@art("6_shop", "At dusk the merchant Kalashnikov stands behind his counter of bright silks while rich lords walk past without looking", [[0.32, 0.55], [0.78, 0.62], [0.65, 0.2]], "snow")
def s_shop():
    b = path("M0 190 Q200 120 420 190 T900 170 T1600 200 V260 Q1100 220 700 270 T0 250 Z", "#8a6a90", None, 0, .8) + kremlin(470, (1380,), ((1000, .7), (1180, .85)), "#cfc4c8", "#ae9eb0", 880, 1600)
    b += snowground(720)
    b += rect(40, 220, 860, 520, "#e2d4bc") + path("M10 232 L100 130 H840 L930 232 Z", "#7a3a30") + path("M100 136 H840", "none", SNOW, 24)
    b += path("M150 700 V420 Q330 250 510 420 V700 Z", "#4a2a24", "#b8946a", 18) + path("M600 700 V440 Q715 330 830 440 V700 Z", "#3a2620", "#b8946a", 18)
    b += "".join(rect(190 + i * 46, 430 + (i % 2) * 14, 34, 84, c, 12) for i, c in enumerate((CRIM, BLUE, GOLD, GREEN, "#7a3a78", "#c8607a")))
    b += door(640, 450, 150, 250) + kalash(330, 760, 1.25, arms=((-50, -150), (96, -140)))
    b += rect(130, 610, 440, 150, WOOD, 6) + rect(116, 596, 468, 28, "#9a6438", 6) + bolts(150, 596) + path("M498 596 Q540 640 520 740", "none", CRIM, 34) + glow(330, 420, 200, .16)
    b += person(1100, 810, 1.18, "#7a2a50", GOLD, "boyar", GOLD, beard="#3a2818", arms=((-60, -110), (60, -110)))
    b += woman(1310, 815, 1.14, GREEN, GOLD, cap="kokoshnik", capc=CRIM) + person(1470, 800, 1.08, "#5a4a20", GOLD, "boyar", GOLD, beard="#c9c2b8")
    return svg(b + flakes(6, 70), "#3b3f78", "#f0a46c")


@art("7_home", "Kalashnikov comes home to a bare table, a candle barely glimmering by the icon, an old servant and his two weeping children", [[0.28, 0.55], [0.74, 0.65], [0.52, 0.3]], "flicker")
def s_home():
    b = room() + window(700, 190) + icon_corner(1420, 220) + door(90, 260)
    b += kalash(380, 850, 1.45, arms=((-70, -120), (100, -150)), mood="sad")
    b += table(640, 1000, 650) + rect(640, 650, 360, 34, WOOD, 4)
    b += woman(1120, 850, 1.25, "#5a4a52", "#a89878", hair="#c8c4cc", capc="#8a7468", braid=False, arms=((-76, -170), (20, -170)), mood="sad")
    b += woman(1330, 860, .7, "#b86a5a", GOLD, capc="#b86a5a", cap="none", arms=((-14, -234), (14, -234)), mood="closed", hair="#c99a55")
    b += person(1468, 862, .66, GREEN, GOLD, None, hair="#c99a55", arms=((-22, -258), (20, -258)), mood="closed")
    b += rect(0, 0, 1600, 900, "#0a0818", 0, 'opacity=".18"') + candle(820, 650, 44)
    return svg(b, "#000", "#000")


@art("8_return", "The door stands open on the blizzard and Alyona stands pale, her hair unbraided and sprinkled with snow, as her husband turns to her", [[0.7, 0.45], [0.3, 0.5], [0.55, 0.7]], "flicker")
def s_return():
    b = room("#40302c", "#32231d") + window(180, 200, seed=9) + door(1060, 220, 260, 470, True)
    b += path("M1060 690 L900 900 H1360 L1320 690 Z", "#7a8ab8", None, 0, .28)
    b += woman(1050, 850, 1.5, "#46618e", "#d8cfa8", hair="#c9a058", cap="none", loose=True, arms=((-40, -146), (34, -146)), mood="pale")
    r = R(11)
    b += "".join(circ(1050 + r.uniform(-120, 120), r.uniform(390, 700), 4, "#fff", .95) for _ in range(40))
    b += kalash(520, 850, 1.52, cap=None, arms=((-96, -170), (112, -170)), mood="angry")
    b += table(80, 330, 660) + candle(210, 660, 50)
    return svg(b + flakes(8, 14, .7), "#000", "#000")


@art("9_street", "In the snowy evening street Alyona runs from a long dark shadow; her figured kerchief and veil lie in the snow and neighbours watch from a gate", [[0.3, 0.55], [0.56, 0.82], [0.84, 0.6]], "snow")
def s_street():
    b = church(200, 540, .8) + loghouse(560, 600, .9, "#4c3430") + loghouse(1000, 590, .82, "#463238") + snowground(620, "#aebbe0", "#8c9ac8")
    # the long shadow of a man behind her, thrown across the snow: boots at the near edge, then coat, arm, head and cap
    b += at(0, 0, 1, path("M1180 900 L1040 838 L1006 850 L1120 900 Z M1300 900 L1130 828 L1100 842 L1236 900 Z", "#2c3058") +
            path("M1030 846 L1136 830 Q1000 760 850 720 L742 744 Q880 780 1030 846 Z", "#2c3058") +
            path("M850 724 Q760 730 640 716", "none", "#2c3058", 26) +
            '<ellipse cx="742" cy="714" rx="52" ry="27" transform="rotate(18 742 714)" fill="#2c3058"/>' +
            path("M690 710 Q664 668 712 674 L764 696 Z", "#2c3058")).replace("<g ", '<g opacity=".7" ')
    run = woman(0, 0, 1.0, "#3f6096", "#d8cfa8", hair="#c9a058", cap="none", loose=True, arms=((-110, -170), (-60, -220)), mood="pale")
    b += at(430, 800, 1.3, run, 1, -11)
    b += path("M700 800 L770 762 L826 800 L780 842 Z", CRIM) + "".join(circ(x, y, 7, GOLD) for x, y in ((742, 798), (772, 782), (800, 802), (772, 820)))
    b += path("M840 850 Q900 806 960 838 Q1010 866 1060 846 Q1020 892 940 876 Q880 890 840 850 Z", "#f4ead8") + path("M872 850 Q940 838 1030 858", "none", CRIM, 7)
    b += fence(1190, 1620, 740, 240)
    b += woman(1330, 800, .86, GREEN, "#c8a868", capc="#8a3a30", arms=((-124, -190), (20, -140))) + woman(1470, 808, .86, "#6a3a68", "#c8a868", capc="#d8d0c0", arms=((-20, -226), (30, -120)))
    b += fence(1260, 1620, 900, 130)
    return svg(b + flakes(9, 150), "#1f2552", "#6b6ea6")


@art("10_brothers", "By one candle in the frosty night Kalashnikov tells his two younger brothers of the dishonour, and they pledge to stand by him", [[0.5, 0.45], [0.22, 0.55], [0.78, 0.55]], "flicker")
def s_brothers():
    b = room("#46302a", "#34221c") + window(190, 170, seed=12) + window(1220, 170, seed=13) + glow(800, 520, 520, .2)
    b += kalash(800, 800, 1.42, cap=None, arms=((-110, -136), (104, -190)), mood="angry", fist=False)
    b += person(390, 840, 1.34, GREEN, "#d8b070", "sable", CRIM, hair="#8a5a30", beard="#8a5a30", arms=((-60, -120), (140, -150)), mood="sad")
    b += person(1210, 840, 1.34, "#7a3a30", "#d8b070", "sable", BLUE, hair="#a06c38", arms=((-136, -150), (20, -200)))
    b += table(520, 1080, 660) + candle(800, 660, 96) + goblet(660, 660, 1.1) + goblet(950, 660, 1.1)
    return svg(b, "#000", "#000")


@art("11_dawn", "A scarlet dawn rises over the golden domes and white stone walls of the Kremlin and the frozen Moskva River", [[0.5, 0.35], [0.2, 0.45], [0.7, 0.75]], "snow")
def s_dawn():
    b = glow(900, 480, 520, .5, "#ffd27a") + circ(900, 500, 130, "#ffe39a")
    b += path("M0 150 Q260 100 520 170 Q300 196 0 190 Z M1600 210 Q1320 160 1080 230 Q1330 260 1600 250 Z M420 280 Q600 250 800 290 Q620 306 420 280 Z", "#9a7a9c", None, 0, .8)
    b += kremlin(560, (200, 620, 1330), ((380, 1.0), (880, 1.35), (1100, .9), (1500, .7)))
    b += snowground(670, "#f1dfe4", "#cdbbd4") + path("M0 760 Q500 720 900 780 T1600 750 V830 Q1100 860 800 830 T0 850 Z", "#a9b8dc", None, 0, .85)
    b += "".join(loghouse(x, y, s, "#6c4234") for x, y, s in ((130, 730, .42), (300, 712, .34), (1470, 740, .46)))
    return svg(b + flakes(11, 45, .8), "#4a5a9a", "#f4846a")


@art("12_ring", "On the frozen river the Tsar presides over a ring fenced with a silver chain while the herald calls the fighters out", [[0.5, 0.45], [0.2, 0.65], [0.8, 0.65]], "snow")
def s_ring():
    b = kremlin(360, (180, 1420), ((430, .75), (1170, .75))) + snowground(470)
    b += crowd(21, 9, 0, 600, 580, .6) + crowd(22, 9, 1000, 1600, 580, .6)
    b += throne(800, 560, .62) + tsar(800, 590, .82, arms=((-70, -130), (90, -190)))
    b += kirib(670, 610, .68) + kirib(930, 610, .68)
    b += chain(60, 1540, 650, 34, 7)
    b += person(520, 810, 1.1, CRIM, GOLD, "sable", GOLD, beard=BEARD, arms=((-96, -300), (60, -120)), mood="calm")
    b += crowd(23, 3, 1050, 1580, 900, 1.0) + crowd(24, 2, 0, 330, 910, 1.0)
    return svg(b + flakes(12, 60), "#7d9ad0", "#f6d8c8")


@art("13_faceoff", "Kalashnikov and the oprichnik stand face to face in the ring of silver chain, the merchant drawing on his fighting gauntlets", [[0.3, 0.45], [0.7, 0.45], [0.5, 0.25]], "snow")
def s_faceoff():
    b = kremlin(430, (140, 1460), ((520, .8), (800, 1.0), (1080, .8))) + snowground(560) + crowd(31, 22, 0, 1600, 630, .55) + chain(40, 1560, 640, 30, 8)
    b += kirib(490, 860, 1.62, cap="sable", arms=((46, -124), (86, -170)))
    b += kalash(1110, 860, 1.65, arms=((-92, -170), (-34, -180)), mood="angry", fist=True, cross=True)
    return svg(b + flakes(13, 60), "#5f7cbc", "#f2c8b8")


@art("14_fight", "The two fighters swing their gauntleted fists in the swirling snow before the hushed crowd", [[0.4, 0.45], [0.62, 0.45], [0.5, 0.75]], "snow")
def s_fight():
    b = kremlin(400, (250, 1350), ((620, .75), (980, .75))) + snowground(520) + crowd(41, 24, 0, 1600, 590, .52) + chain(40, 1560, 600, 30, 8)
    b += "".join(path(f"M{800+190*math.cos(a)} {470+190*math.sin(a)} L{800+330*math.cos(a)} {470+330*math.sin(a)}", "none", "#fff", 9, .65) for a in (-2.5, -1.9, -1.2, -.6, 2.6, .5))
    b += kirib(540, 850, 1.6, cap="sable", arms=((-92, -170), (150, -214)), mood="angry", fist=True, rot=7)
    b += kalash(1080, 850, 1.64, cap=None, arms=((-168, -250), (84, -150)), mood="angry", fist=True, cross=True, rot=-3)
    b += '<ellipse cx="800" cy="860" rx="420" ry="34" fill="#9cacd0" opacity=".45"/>'
    return svg(b + flakes(14, 190), "#53689f", "#d9c4cc")


@art("15_pine", "A young pine, hewn at the root, lies on the cold snow of a quiet forest, and a scarlet cap rests beside it", [[0.55, 0.7], [0.74, 0.82], [0.25, 0.4]], "snow")
def s_pine():
    b = "".join(pine(x, 640, h, "#5a748c", False) for x, h in ((60, 330), (210, 260), (360, 380), (520, 290), (1060, 300), (1220, 400), (1380, 280), (1530, 360)))
    b += snowground(640) + "".join(pine(x, 760, h) for x, h in ((110, 520), (300, 400), (1450, 560), (1300, 360)))
    b += path("M520 770 L512 700 L528 706 L540 690 L552 712 L568 702 L566 770 Z", "#8a5a3a") + '<ellipse cx="542" cy="772" rx="40" ry="11" fill="#d8a870"/>'
    b += path("M630 748 L760 762", "none", DWOOD, 42) + '<ellipse cx="632" cy="748" rx="12" ry="21" transform="rotate(6 632 748)" fill="#d8a870"/>'
    b += at(640, 749, 1.0, pine(0, 0, 520), 1, 96)
    b += at(1210, 812, 1.5, path("M-46 0 Q-42 -62 8 -58 Q46 -48 44 0 Z", CRIM) + path("M-52 0 Q0 -18 50 0", "none", "#3a2418", 22))
    return svg(b + flakes(15, 120), "#35477c", "#c9c4dc")


@art("16_judgment", "Kalashnikov stands bareheaded and upright before the frowning Tsar and his guards", [[0.35, 0.42], [0.72, 0.48], [0.55, 0.7]], "snow")
def s_judgment():
    b = kremlin(470, (1420,), ((900, .85), (1150, 1.0))) + snowground(640)
    b += throne(390, 700, 1.12) + path("M150 800 L260 740 H540 L650 800 Z", "#8a2a2c")
    b += "".join(kirib(x, 740, .92, arms=((-50, -130), (60, -200)), mood="angry") + path(f"M{x+55} 360 V740", "none", "#4a3020", 12) + path(f"M{x+55} 360 l-26 50 h52 Z", SILVER) for x in (130, 640))
    b += tsar(390, 760, 1.45, arms=((-84, -132), (134, -176)), mood="angry") + staff(588, 450, 604, 790)
    b += kalash(1160, 850, 1.55, cap=None, arms=((-40, -150), (60, -96)), mood="calm") + path("M1096 624 Q1120 590 1150 624 Z", GREEN)
    b += crowd(51, 5, 1300, 1620, 700, .7)
    return svg(b + flakes(16, 50), "#6c7fae", "#e6d4d0")


@art("17_farewell", "While the great bell tolls and the people gather, Kalashnikov embraces his two brothers for the last time; the high place stands far off", [[0.42, 0.6], [0.82, 0.25], [0.78, 0.65]], "snow")
def s_farewell():
    b = kremlin(430, (140,), ((420, .8), (660, .9)), "#cfcad4", "#b4aec0") + snowground(540, "#dfe4f0", "#bcc6de")
    b += rect(1290, 80, 36, 500, "#d8d0c4") + rect(1514, 80, 36, 500, "#d8d0c4") + rect(1268, 56, 304, 40, "#b8ac9c") + path("M1300 56 L1420 -40 L1540 56 Z", "#4d6a5c")
    b += path("M1420 96 V140", "none", INK, 10) + path("M1350 300 Q1370 290 1372 220 Q1376 140 1420 140 Q1464 140 1468 220 Q1470 290 1490 300 Z", "#a8742e") + path("M1346 302 H1494", "none", "#8a5a20", 14) + circ(1420, 322, 18, "#5a3a18")
    b += path("M1316 200 Q1280 240 1316 280 M1524 200 Q1560 240 1524 280", "none", "#fff", 7, .7)
    b += '<ellipse cx="960" cy="590" rx="200" ry="34" fill="#b8b0b4"/>' + rect(760, 540, 400, 52, "#c8c0bc") + '<ellipse cx="960" cy="540" rx="200" ry="32" fill="#ded8d2"/>'
    b += person(1030, 540, .56, CRIM, GOLD, None, hair="#3a2418", beard="#3a2418", arms=((-30, -140), (30, -140)))
    b += crowd(61, 12, 0, 740, 620, .56) + crowd(62, 8, 1170, 1600, 640, .6)
    b += person(450, 860, 1.4, GREEN, "#d8b070", "sable", CRIM, hair="#8a5a30", beard="#8a5a30", arms=((-60, -110), (150, -190)), mood="closed", tilt=10)
    b += person(830, 860, 1.4, "#7a3a30", "#d8b070", "sable", BLUE, hair="#a06c38", arms=((-150, -170), (50, -110)), mood="closed", tilt=-10)
    b += kalash(640, 866, 1.52, cap=None, arms=((-124, -180), (124, -180)), mood="closed")
    return svg(b + flakes(17, 80), "#6a6e92", "#d6ccd2")


@art("18_grave", "A mound with a maple cross where three roads meet in the open field; an old man, a young man, a maiden and a gusli player come by", [[0.5, 0.5], [0.2, 0.75], [0.8, 0.72]], "leaves")
def s_grave():
    b = glow(1280, 420, 340, .4, "#ffd890") + circ(1280, 440, 70, "#ffe6a8")
    b += path("M0 540 Q400 490 800 530 T1600 520 V900 H0 Z", "#6f8a58") + path("M0 640 Q500 590 900 650 T1600 620 V900 H0 Z", "#58754a")
    b += path("M780 640 Q700 570 520 532 L556 528 Q760 560 830 640 Z M820 640 Q940 560 1140 528 L1180 530 Q960 580 900 650 Z", "#cbb28a")
    b += path("M640 900 Q780 760 770 690 L900 690 Q900 780 1060 900 Z", "#cbb28a")
    b += path("M600 700 Q820 470 1040 700 Z", "#4a5e38") + path("M668 660 Q820 524 972 660", "none", "#74904e", 10)
    b += path("M820 600 V300 M744 384 H896", "none", "#9a5c30", 28) + path("M766 304 L820 262 L874 304", "none", "#9a5c30", 20)
    b += path("M0 250 q150 -50 300 0 t300 0 M980 180 q140 -46 280 0 t280 0 M180 400 q110 -36 220 0", "none", "#fff", 8, .5)
    r = R(18)
    b += "".join(path(f"M{x} {y} q14 -16 28 0 q-14 16 -28 0 Z", r.choice(("#d9862c", "#c4502c", "#e0b040"))) for x, y in ((r.uniform(100, 1500), r.uniform(150, 640)) for _ in range(34)))
    b += person(250, 850, 1.15, "#5a5560", "#a89878", None, hair="#d8d4cc", beard="#e4e0d8", arms=((-58, -90), (4, -200)), mood="closed", tilt=12) + path("M178 580 L168 852", "none", WOOD, 13)
    b += person(460, 860, 1.12, CRIM, GOLD, "sable", GREEN, hair="#c89048", arms=((-70, -130), (70, -130)))
    b += woman(1180, 855, 1.15, BLUE, GOLD, capc=WHITE, arms=((-14, -150), (14, -150)), mood="sad")
    b += person(1410, 862, 1.12, GREEN, GOLD, "sable", CRIM, beard=BEARD, arms=((-54, -150), (56, -140))) + gusli(1414, 700, .85, -14) + circ(1354, 698, 15, SKIN) + circ(1478, 710, 15, SKIN)
    return svg(b, "#5a6ca8", "#f2b87c")


# ------------------------------------------------------------------ covers (3000 x 3000)
def cover(ru=False):
    b = glow(1500, 2000, 1100, .42, "#ffd27a") + circ(1500, 2050, 330, "#ffe39a")
    b += at(0, 1130, 1.875, kremlin(560, (170, 1430), ((420, 1.0), (640, 1.2), (960, 1.2), (1180, 1.0))))
    b += path("M0 2330 Q800 2270 1500 2340 T3000 2320 V3000 H0 Z", SNOW) + path("M0 2720 Q900 2620 1700 2750 T3000 2680 V3000 H0 Z", SNOW2, None, 0, .6)
    b += at(0, 1150, 1.875, chain(40, 1560, 660, 30, 7))
    b += kalash(1000, 2880, 4.3, arms=((-84, -130), (66, -128)), mood="angry", fist=True, cross=True)
    b += kirib(2100, 2850, 4.0, cap="sable", arms=((-66, -120), (80, -116)), fist=True)
    b += flakes(99, 220, .8, 3000, 3000)
    author = "МИХАИЛ ЛЕРМОНТОВ" if ru else "MIKHAIL LERMONTOV"
    title = ["Песня про купца", "Калашникова"] if ru else ["The Song of the", "Merchant Kalashnikov"]
    size = 250 if ru else 235
    b += f'<text x="1500" y="270" text-anchor="middle" font-family="Georgia, serif" font-size="108" letter-spacing="24" fill="#ffe08a">{author}</text><path d="M1180 350 H1820" stroke="#e0ac3c" stroke-width="8"/>'
    b += "".join(f'<text x="1500" y="{650+i*size*1.14:.0f}" text-anchor="middle" font-family="Georgia, serif" font-weight="bold" font-size="{size}" fill="#fff8e8">{t}</text>' for i, t in enumerate(title))
    return svg(b, "#1d2a55", "#e8785c", 3000, 3000)


def write():
    os.makedirs("art", exist_ok=True)
    for n, (fn, *_) in REG.items():
        open(f"art/{n}.svg", "w", encoding="utf-8").write(fn())
    open("art/cover.svg", "w", encoding="utf-8").write(cover())
    open("art/cover_ru.svg", "w", encoding="utf-8").write(cover(True))


if __name__ == "__main__":
    write()
    print("wrote", len(REG), "pictures and 2 covers")

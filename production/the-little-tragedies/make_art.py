#!/usr/bin/env python3
"""Illustrations and covers for The Little Tragedies: flat storybook-theatre style (a medieval tower and vault, Salieri's Vienna by
candlelight, moonlit Madrid, a street in a plague town). Death is shown with restraint: no blood, no bodies uncovered.
Run in this folder:  python3 make_art.py"""
import math, os, random

REG = {}     # name -> (function, alt text, camera focus points, effect)
SKIN, PALE, INK, GOLD, SILVER = "#e6bd97", "#e8d6cc", "#241a1c", "#e0ac3c", "#d9dfea"
CRIM, DCRIM, BLACK, BLUE, GREEN, WHITE = "#a8302c", "#6c1f24", "#23222c", "#2f5183", "#3d6a4c", "#eef1f7"
WOOD, DWOOD, STONE, STONE2, STONE3 = "#7a4c30", "#4a2c22", "#7d7a84", "#5d5a68", "#a6a3ae"
R = random.Random


def art(name, alt, focus, fx=None):
    def deco(fn):
        REG[name] = (fn, alt, focus, fx)
        return fn
    return deco


def svg(body, c1, c2, w=1600, h=900):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}"><defs><linearGradient id="sky" x1="0" y1="0" x2="0" y2="1">'
            f'<stop offset="0" stop-color="{c1}"/><stop offset="1" stop-color="{c2}"/></linearGradient></defs><rect width="{w}" height="{h}" fill="url(#sky)"/>{body}</svg>')


def rect(x, y, w, h, f, rx=0, op=1):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{f}" opacity="{op}"/>'


def circ(x, y, r, f, op=1):
    return f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{r}" fill="{f}" opacity="{op}"/>'


def oval(x, y, rx, ry, f, op=1):
    return f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="{f}" opacity="{op}"/>'


def path(d, f="none", stroke=None, sw=0, op=1):
    s = f' stroke="{stroke}" stroke-width="{sw}" stroke-linecap="round" stroke-linejoin="round"' if stroke else ""
    return f'<path d="{d}" fill="{f}" opacity="{op}"{s}/>'


def at(x, y, s, body, flip=1, rot=0, op=1):
    return f'<g transform="translate({x} {y}) rotate({rot}) scale({s*flip} {s})" opacity="{op}">{body}</g>'


def glow(x, y, r, a=.2, c="#ffcf70"):
    return circ(x, y, r, c, a * .45) + circ(x, y, r * .62, c, a * .6) + circ(x, y, r * .3, c, a)


def stars(seed, n, h=420, w=1600):
    r = R(seed)
    return "".join(circ(r.uniform(0, w), r.uniform(0, h), round(r.uniform(1.2, 3), 1), "#fff4d0", .8) for _ in range(n))


# ------------------------------------------------------------------ people (feet at 0,0; about 300 high)
def hat(kind, c):
    if kind == "cap":
        return path("M-36 -282 Q-34 -326 6 -322 Q42 -316 38 -282 Z", c) + path("M-38 -282 Q0 -294 38 -282", "none", "#00000055", 10)
    if kind == "plume":
        return (path("M-58 -280 Q0 -304 58 -280 Q20 -290 0 -290 Q-20 -290 -58 -280 Z", c, c, 14) + path("M-32 -284 Q-30 -328 4 -326 Q34 -322 32 -284 Z", c) +
                path("M22 -312 Q66 -372 100 -330 Q66 -344 40 -302 Z", "#e8e2d6") + path("M30 -310 Q62 -350 92 -334", "none", "#b8b0a0", 3))
    if kind == "wig":
        return (path("M-38 -250 Q-52 -312 0 -312 Q52 -312 38 -250 Q34 -290 0 -288 Q-34 -290 -38 -250 Z", "#e9e6e0") +
                "".join(circ(x, y, 13, "#e9e6e0") for x, y in ((-38, -262), (-40, -242), (38, -262), (40, -242))) + circ(-38, -252, 5, "#c9c4bc") + circ(38, -252, 5, "#c9c4bc"))
    if kind == "hood":
        return path("M-46 -228 Q-60 -330 0 -330 Q60 -330 46 -228 Q40 -292 0 -292 Q-40 -292 -46 -228 Z", c)
    if kind == "veil":
        return path("M-46 -150 Q-66 -310 0 -306 Q66 -310 46 -150 L32 -210 Q40 -274 0 -276 Q-40 -274 -32 -210 Z", c)
    if kind == "coronet":
        return path("M-34 -286 L-38 -322 L-18 -304 L0 -330 L18 -304 L38 -322 L34 -286 Z", GOLD) + circ(0, -298, 5, CRIM)
    if kind == "helm":
        return path("M-38 -252 Q-44 -330 0 -332 Q44 -330 38 -252 L22 -252 Q22 -286 0 -286 Q-22 -286 -22 -252 Z", c) + path("M0 -332 V-352", "none", c, 8)
    return ""


def person(x, y, s=1.0, coat=BLUE, trim=GOLD, cap=None, capc=BLACK, hair="#5a3520", beard=None, arms=((-76, -110), (76, -110)), cape=None,
           flip=1, mood="calm", tilt=0, legs=INK, rot=0, skin=SKIN, robe=False, op=1):
    (lx, ly), (rx, ry) = arms
    g = ""
    if cape:
        g += path("M-44 -222 Q-120 -130 -104 -20 Q0 -44 104 -20 Q120 -130 44 -222 Z", cape)
    if not robe:
        g += path("M-32 -80 L-36 -8 L-12 -8 L-8 -80 Z M8 -80 L12 -8 L36 -8 L32 -80 Z", legs) + path("M-44 0 Q-30 -20 -10 -10 V0 Z M44 0 Q30 -20 10 -10 V0 Z", INK)
        g += path("M-46 -222 Q0 -246 46 -222 L56 -70 Q0 -56 -56 -70 Z", coat) + path("M0 -232 V-66", "none", trim, 6) + "".join(circ(0, yy, 5, trim) for yy in (-200, -172, -144))
        g += path("M-50 -128 Q0 -114 50 -128", "none", trim, 10)
    else:
        g += path("M-46 -222 Q0 -246 46 -222 L72 0 Q0 16 -72 0 Z", coat) + path("M0 -232 V4", "none", trim, 7) + path("M-54 -128 Q0 -114 54 -128", "none", trim, 9)
    arm = lambda sx, hx, hy: path(f"M{sx} -206 Q{(sx+hx)/2 + (18 if hx > sx else -18)} {(-206+hy)/2 + 14} {hx} {hy}", "none", coat, 28) + circ(hx, hy, 14, skin)
    g += arm(-38, lx, ly) + arm(38, rx, ry)
    h = circ(0, -262, 34, skin)
    h += path("M-34 -262 Q-40 -302 0 -300 Q40 -302 34 -262 Q24 -286 0 -286 Q-24 -286 -34 -262 Z", hair)
    ey = -262 + (8 if mood == "bowed" else 0)
    if mood in ("bowed", "closed"):
        h += path(f"M-18 {ey} q7 6 14 0 M4 {ey} q7 6 14 0", "none", INK, 4)
    elif mood == "fear":
        h += circ(-12, ey, 8, WHITE) + circ(12, ey, 8, WHITE) + circ(-12, ey, 3.5, INK) + circ(12, ey, 3.5, INK)
    else:
        h += circ(-12, ey, 4.5, INK) + circ(12, ey, 4.5, INK)
    brows = {"angry": f"M-24 {ey-18} L-5 {ey-9} M24 {ey-18} L5 {ey-9}", "sad": f"M-22 {ey-9} L-6 {ey-17} M22 {ey-9} L6 {ey-17}",
             "fear": f"M-22 {ey-16} L-6 {ey-22} M22 {ey-16} L6 {ey-22}"}.get(mood, f"M-20 {ey-12} H-6 M6 {ey-12} H20")
    h += path(brows, "none", "#3a2418" if hair != "#d8d4cc" else "#8a847c", 4.5)
    if beard:
        h += path("M-32 -254 Q-36 -196 0 -184 Q36 -196 32 -254 Q18 -236 0 -240 Q-18 -236 -32 -254 Z", beard) + path("M-13 -240 Q0 -247 13 -240", "none", beard, 7)
    elif mood == "fear":
        h += oval(0, -236, 7, 9, "#5a2a28")
    else:
        h += path({"sad": "M-9 -238 Q0 -244 9 -238", "joy": "M-13 -243 Q0 -229 13 -243"}.get(mood, "M-9 -241 Q0 -236 9 -241"), "none", "#8a4038", 3.5)
    h += hat(cap, capc)
    g += f'<g transform="rotate({tilt} 0 -228)">{h}</g>'
    return at(x, y, s, g, flip, rot, op)


def woman(x, y, s=1.0, dress=BLUE, trim=GOLD, hair="#8a5a30", cap=None, capc=BLACK, arms=((-60, -120), (60, -120)), flip=1, mood="calm", rot=0, skin="#ecc7a4"):
    (lx, ly), (rx, ry) = arms
    g = path("M-32 -212 Q0 -226 32 -212 L88 0 Q0 18 -88 0 Z", dress) + path("M-84 -4 Q0 14 84 -4", "none", trim, 8) + path("M-30 -140 Q0 -128 30 -140", "none", trim, 9)
    for sx, hx, hy in ((-26, lx, ly), (26, rx, ry)):
        g += path(f"M{sx} -198 Q{(sx+hx)/2 + (16 if hx > sx else -16)} {(-198+hy)/2 + 16} {hx} {hy}", "none", dress, 22) + circ(hx, hy, 12, skin)
    g += path("M-34 -262 Q-52 -190 -36 -168 Q-24 -200 -26 -240 Z M34 -262 Q52 -190 36 -168 Q24 -200 26 -240 Z", hair)
    g += circ(0, -250, 32, skin) + path("M-32 -250 Q-38 -290 0 -288 Q38 -290 32 -250 Q20 -278 0 -274 Q-20 -278 -32 -250 Z", hair)
    if mood == "closed":
        g += path("M-17 -250 q6 6 12 0 M5 -250 q6 6 12 0", "none", INK, 4)
    else:
        g += circ(-11, -250, 4.5, INK) + circ(11, -250, 4.5, INK)
    if mood == "sing":
        g += oval(0, -231, 6, 8, "#8a3a38")
    elif mood in ("closed", "sad"):
        g += path("M-20 -261 L-6 -267 M20 -261 L6 -267", "none", "#6a4428", 3.5) + path("M-8 -230 Q0 -236 8 -230", "none", "#a05048", 3.5)
    else:
        g += path("M-8 -232 Q0 -227 8 -232", "none", "#a84a42", 4) + circ(-19, -238, 6, "#e0786a", .45) + circ(19, -238, 6, "#e0786a", .45)
    g += hat(cap, capc)
    return at(x, y, s, g, flip, rot)


def statue(x, y, s=1.0, arms=((-70, -110), (70, -110)), nod=0, eyes=False):
    (lx, ly), (rx, ry) = arms
    g = path("M-58 -224 Q-124 -110 -108 -4 L108 -4 Q124 -110 58 -224 Z", "#8f969c") + path("M-34 -90 L-40 0 H-8 V-90 Z M8 -90 V0 H40 L34 -90 Z", "#a9b1b6")
    g += path("M-50 -224 Q0 -250 50 -224 L54 -84 Q0 -66 -54 -84 Z", "#b9c1c6") + path("M0 -236 V-80 M-50 -130 Q0 -116 50 -130", "none", "#7c848a", 7)
    for sx, hx, hy in ((-44, lx, ly), (44, rx, ry)):
        g += path(f"M{sx} -208 Q{(sx+hx)/2 + (20 if hx > sx else -20)} {(-208+hy)/2 + 16} {hx} {hy}", "none", "#a9b1b6", 32) + circ(hx, hy, 18, "#c3cacd")
    h = circ(0, -264, 35, "#c3cacd") + path("M-32 -256 Q-36 -200 0 -190 Q36 -200 32 -256 Q18 -238 0 -242 Q-18 -238 -32 -256 Z", "#a2aaaf")
    h += path("M-22 -276 L-5 -270 M22 -276 L5 -270", "none", "#6a7278", 5)
    h += (circ(-12, -264, 5, "#fdf6c8") + circ(12, -264, 5, "#fdf6c8")) if eyes else path("M-18 -264 H-7 M7 -264 H18", "none", "#6a7278", 5)
    h += hat("helm", "#9aa2a8")
    g += f'<g transform="rotate({nod} 0 -228)">{h}</g>'
    return at(x, y, s, g)


# ------------------------------------------------------------------ rooms and things
def stonewall(base=STONE2, line="#46434f", floor="#3b3038", seed=1, fy=690):
    r = R(seed)
    b = rect(0, 0, 1600, 900, base)
    for j, y in enumerate(range(0, fy, 76)):
        for x in range(-120 + (j % 2) * 90, 1600, 182):
            if r.random() < .3:
                b += rect(x + 5, y + 5, 172, 66, "#ffffff", 6, .05)
        b += path(f"M0 {y} H1600", "none", line, 5) + "".join(path(f"M{x} {y} V{y+76}", "none", line, 5) for x in range((j % 2) * 90, 1600, 182))
    return b + rect(0, fy, 1600, 900 - fy, floor) + "".join(path(f"M{800+(i-6)*150} {fy} L{800+(i-6)*300} 900", "none", "#271d24", 4) for i in range(13))


def paneled(wall="#4d5a6a", panel="#5c6a7c", floor="#6a4630", fy=690):
    b = rect(0, 0, 1600, 900, wall)
    b += "".join(rect(x, 80, 330, 360, panel, 10) + rect(x + 24, 104, 282, 312, wall, 8) for x in range(30, 1600, 400))
    b += "".join(rect(x, 480, 330, 170, panel, 8) for x in range(30, 1600, 400)) + rect(0, 452, 1600, 16, GOLD, 0, .55)
    return b + rect(0, fy, 1600, 900 - fy, floor) + "".join(path(f"M{800+(i-6)*150} {fy} L{800+(i-6)*300} 900", "none", "#4a2e1e", 4) for i in range(13))


def archwin(x, y, w=220, h=340, sky="#1c2750", frame="#8d8892", moon=False, seed=5, bars=True):
    d = f"M{x} {y+h} V{y+w/2} A{w/2} {w/2} 0 0 1 {x+w} {y+w/2} V{y+h} Z"
    r = R(seed)
    g = path(d, sky, frame, 24) + "".join(circ(x + r.uniform(16, w - 16), y + r.uniform(60, h - 14), 2.5, "#fff4d0", .8) for _ in range(18))
    if moon:
        g += circ(x + w * .64, y + h * .3, 30, "#fbf0c4")
    if bars:
        g += path(f"M{x+w/2} {y} V{y+h} M{x} {y+h*.55} H{x+w}", "none", frame, 9)
    return g + rect(x - 32, y + h + 10, w + 64, 20, frame, 5)


def candle(x, y, h=70, g=True):
    return (glow(x, y - h - 18, 110, .22) if g else "") + rect(x - 8, y - h, 16, h, "#f1e6c8") + path(f"M{x} {y-h-36} q-14 22 0 32 q14 -10 0 -32", "#ffd25a") + rect(x - 18, y - 4, 36, 8, GOLD, 3)


def goblet(x, y, s=1.0, wine=None, c=GOLD):
    g = path("M-22 -56 H22 Q20 -22 4 -18 V-6 H18 V0 H-18 V-6 H-4 V-18 Q-20 -22 -22 -56 Z", c)
    if wine:
        g += oval(0, -55, 19, 5, wine)
    return at(x, y, s, g)


def table(x0, x1, y, cloth=None, leg=DWOOD):
    g = rect(x0 + 30, y, 26, 900 - y, leg) + rect(x1 - 56, y, 26, 900 - y, leg)
    if cloth:
        n = 10
        g += path(f"M{x0} {y} H{x1} L{x1+10} {y+90} " + " ".join(f"Q{x1+10-(i+.5)*(x1-x0+20)/n} {y+116} {x1+10-(i+1)*(x1-x0+20)/n} {y+90}" for i in range(n)) + " Z", cloth)
    else:
        g += rect(x0, y, x1 - x0, 34, WOOD, 4) + path(f"M{x0+10} {y+17} H{x1-10}", "none", "#5a3420", 3)
    return g


def chest(x, y, s=1.0, opened=False):
    g = rect(-110, -100, 220, 100, WOOD, 6) + "".join(rect(xx, -100, 14, 100, "#39353c") for xx in (-90, -7, 76)) + rect(-110, -16, 220, 16, "#39353c")
    if opened:
        g += path("M-110 -100 L-96 -190 Q0 -214 96 -190 L110 -100 Z", DWOOD) + path("M-96 -190 Q0 -214 96 -190", "none", "#39353c", 12)
        g += glow(0, -110, 120, .3) + path("M-104 -98 Q-60 -150 -20 -128 Q10 -158 50 -130 Q90 -140 104 -98 Z", GOLD)
        r = R(int(abs(x)) + 3)
        g += "".join(circ(r.uniform(-86, 86), r.uniform(-124, -102), 9, "#f6d268") for _ in range(16))
    else:
        g += path("M-110 -100 Q-110 -154 0 -156 Q110 -154 110 -100 Z", "#8a5836") + "".join(path(f"M{xx} -102 V-146", "none", "#39353c", 14) for xx in (-82, 82)) + rect(-14, -112, 28, 34, GOLD, 4) + circ(0, -96, 5, INK)
    return at(x, y, s, g)


def coin(x, y, r=12):
    return circ(x, y, r, GOLD) + circ(x, y, r * .55, "#f6d268")


def helmet(x, y, s=1.0, rot=0):
    g = path("M-70 0 Q-80 -120 0 -124 Q80 -120 70 0 Z", "#aeb6c0") + rect(-50, -62, 100, 16, INK, 6) + path("M0 -124 V0", "none", "#8a929c", 6)
    g += path("M18 -108 L42 -92 L30 -80 L52 -68 L26 -64 Z", INK) + path("M0 -124 Q30 -176 74 -150 Q38 -150 18 -118 Z", CRIM)
    return at(x, y, s, g, 1, rot)


def bottle(x, y, s=1.0, c="#3f6a4a"):
    return at(x, y, s, path("M-22 0 V-60 Q-22 -78 -8 -86 V-116 H8 V-86 Q22 -78 22 -60 V0 Z", c) + rect(-9, -124, 18, 10, "#c9a06a") + rect(-16, -52, 32, 26, "#e9ddba", 3))


def phial(x, y, s=1.0, liquid="#7fd08a"):
    return at(x, y, s, glow(0, -26, 70, .3, "#b8f0b0") + circ(0, -20, 22, "#cfe6e0", .9) + path("M-18 -16 Q0 -8 18 -16 Q14 2 0 2 Q-14 2 -18 -16 Z", liquid) + rect(-7, -60, 14, 22, "#cfe6e0") + rect(-10, -68, 20, 10, "#8a5a34", 3))


def glassware(x, y, s=1.0, wine="#a8303c"):
    return at(x, y, s, path("M-18 -76 H18 Q16 -38 0 -36 Q-16 -38 -18 -76 Z", "#dfe9ee", None, 0, .65) + path("M-15 -64 H15 Q12 -40 0 -38 Q-12 -40 -15 -64 Z", wine) +
              path("M0 -36 V-6 M-16 -3 H16", "none", "#dfe9ee", 5))


def piano(x, y, s=1.0, flip=1):
    """a wooden fortepiano seen from the side; the keys at the left end; feet at y"""
    g = rect(-140, -90, 16, 90, DWOOD) + rect(150, -90, 16, 90, DWOOD)
    g += path("M-168 -150 H180 Q196 -120 176 -90 H-168 Z", "#8a4a2c") + path("M-168 -150 H180", "none", GOLD, 6)
    g += rect(-214, -128, 66, 20, WHITE) + "".join(rect(xx, -128, 6, 12, INK) for xx in range(-208, -150, 13))
    g += path("M-120 -152 L-104 -204 H-30 L-16 -152 Z", "#6a341e") + rect(-98, -208, 62, 44, "#f2ecd8", 3) + "".join(path(f"M-92 {yy} H-42", "none", "#8a8070", 3) for yy in (-198, -188, -178))
    return at(x, y, s, g, flip)


def fiddle(x, y, s=1.0, rot=-20):
    g = path("M-14 -34 Q-40 -30 -28 -4 Q-14 6 -30 20 Q-40 56 0 58 Q40 56 30 20 Q14 6 28 -4 Q40 -30 14 -34 Z", "#b0602c") + rect(-5, -92, 10, 62, DWOOD) + circ(0, -94, 9, DWOOD)
    return at(x, y, s, g + path("M-3 -86 V44 M3 -86 V44", "none", "#fff0c8", 1.5), 1, rot)


def guitar(x, y, s=1.0, rot=0):
    g = circ(0, 20, 54, "#c87f3c") + circ(0, -40, 38, "#c87f3c") + circ(0, 4, 17, DWOOD) + rect(-9, -176, 18, 110, DWOOD) + rect(-14, -204, 28, 32, WOOD, 4)
    return at(x, y, s, g + path("M-5 -176 V52 M0 -176 V52 M5 -176 V52", "none", "#fff0c8", 1.5), 1, rot)


def notes(x, y, seed=1, n=9, w=500, h=220, c="#f6e8b8"):
    r = R(seed)
    out = ""
    for i in range(n):
        nx, ny = x + (i + r.random()) * w / n, y + r.uniform(0, h)
        out += oval(nx, ny, 12, 9, c, .9) + path(f"M{nx+11} {ny} v-44 q14 6 18 20", "none", c, 4, .9)
    return out


def paper(x, y, s=1.0, rot=0, burn=False):
    g = rect(-34, -44, 68, 88, "#f2ecd8", 3) + "".join(path(f"M-24 {yy} H24", "none", "#8a8070", 3) for yy in range(-30, 34, 12))
    if burn:
        g += path("M-34 44 Q-30 0 -12 20 Q-8 -14 8 14 Q20 -6 34 44 Z", "#f0912c") + path("M-16 44 Q-10 14 0 30 Q8 10 18 44 Z", "#ffd25a")
    return at(x, y, s, g, 1, rot)


def rose(x, y, s=1.0):
    return at(x, y, s, path("M0 0 Q-4 30 4 60", "none", "#3d6a4c", 6) + circ(0, -4, 18, CRIM) + circ(-2, -6, 9, "#d05a58"))


def cross(x, y, s=1.0, c=STONE3):
    return at(x, y, s, path("M0 0 V-120 M-34 -86 H34", "none", c, 18))


def cypress(x, y, h=300, c="#16283a"):
    return path(f"M{x} {y-h} Q{x+h*.18} {y-h*.5} {x+h*.1} {y} H{x-h*.1} Q{x-h*.18} {y-h*.5} {x} {y-h} Z", c)


def skyline(y, seed, c="#241f3c", lit="#ffcf70", x0=0, x1=1600):
    r = R(seed)
    x, out = x0, ""
    while x < x1:
        w, h = r.uniform(80, 170), r.uniform(70, 190)
        out += rect(round(x), round(y - h), round(w), round(h), c)
        if r.random() < .55:
            out += path(f"M{x:.0f} {y-h:.0f} L{x+w/2:.0f} {y-h-r.uniform(30, 70):.0f} L{x+w:.0f} {y-h:.0f} Z", c)
        elif r.random() < .3:
            out += path(f"M{x+w*.2:.0f} {y-h:.0f} Q{x+w/2:.0f} {y-h-90:.0f} {x+w*.8:.0f} {y-h:.0f} Z", c) + path(f"M{x+w/2:.0f} {y-h-44:.0f} v-34", "none", c, 5)
        out += "".join(rect(round(x + 18 + i * 38), round(y - h + 24), 14, 22, lit, 0, .8) for i in range(int(w // 42)) if r.random() < .4)
        x += w + 4
    return out


def house(x, y, w, h, c="#4a4252", roof="#33283a", lit=()):
    g = rect(x, y - h, w, h, c) + path(f"M{x-14} {y-h} L{x+w/2} {y-h-w*.34} L{x+w+14} {y-h} Z", roof)
    k = 0
    for yy in range(y - h + 36, y - 90, 92):
        for xx in range(x + 28, x + w - 60, 84):
            g += rect(xx, yy, 40, 56, "#ffcf70" if k in lit else "#221e2c", 3) + path(f"M{xx+20} {yy} v56", "none", c, 5)
            k += 1
    return g + path(f"M{x+w/2-30} {y} V{y-62} Q{x+w/2} {y-100} {x+w/2+30} {y-62} V{y} Z", "#241c26")


def gravestatue(x, y, s=1.0, nod=0, eyes=False):
    """the Commander's monument: pedestal top at y-0, statue standing on it"""
    return (rect(x - 150 * s, y, 300 * s, 34 * s, STONE3) + rect(x - 120 * s, y + 34 * s, 240 * s, 150 * s, "#8b8894") + rect(x - 160 * s, y + 184 * s, 320 * s, 40 * s, STONE3) +
            rect(x - 70 * s, y + 74 * s, 140 * s, 70 * s, "#75727e", 6) + path(f"M{x} {y+86*s} v{46*s} M{x-18*s} {y+102*s} h{36*s}", "none", GOLD, 6 * s) +
            statue(x, y, 1.15 * s, nod=nod, eyes=eyes))


def churchyard(sky_extra="", moon=(1330, 170)):
    b = stars(7, 90) + glow(*moon, 220, .22, "#fbf0c4") + circ(*moon, 70, "#fbf0c4") + sky_extra
    b += "".join(cypress(x, 660, h) for x, h in ((90, 380), (220, 300), (1500, 420), (1390, 280)))
    b += rect(0, 640, 1600, 260, "#2c3350") + path("M0 700 Q800 660 1600 710 V900 H0 Z", "#343a58")
    return b


def grille(x0, x1, y, h=210, c="#171723"):
    return path(f"M{x0} {y-h+30} H{x1} M{x0} {y-30} H{x1}", "none", c, 9) + "".join(path(f"M{x} {y} V{y-h} m-9 16 l9 -18 l9 18", "none", c, 8) for x in range(x0, x1 + 1, 46))


# ------------------------------------------------------------------ the characters
def albert(x, y, s, **kw):
    return person(x, y, s, **{"coat": "#2f5183", "trim": GOLD, "hair": "#a8702f", "legs": "#3a2c4a", **kw})


def ivan(x, y, s, **kw):
    return person(x, y, s, **{"coat": "#7a5a3a", "trim": "#4a3020", "hair": "#4a3020", **kw})


def solomon(x, y, s, **kw):
    return person(x, y, s, **{"coat": "#3c3f4a", "trim": "#8a7a5a", "cap": "cap", "capc": "#23222c", "hair": "#8a847c", "beard": "#a8a29a", "robe": True, **kw})


def baron(x, y, s, **kw):
    return person(x, y, s, **{"coat": "#33262c", "trim": "#7a6a58", "hair": "#d8d4cc", "beard": "#d8d4cc", "cap": "cap", "capc": "#3a2030", "robe": True, **kw})


def duke(x, y, s, **kw):
    return person(x, y, s, **{"coat": "#8a2a34", "trim": GOLD, "cap": "coronet", "hair": "#4a3020", "cape": "#4a1c30", **kw}) + at(x, y, s, path("M-30 -222 Q0 -160 30 -222", "none", GOLD, 9) + circ(0, -184, 11, GOLD))


def salieri(x, y, s, **kw):
    return person(x, y, s, **{"coat": "#2c2f3e", "trim": "#9a9ab0", "cap": "wig", "hair": "#e9e6e0", "legs": "#1c1c28", **kw})


def mozart(x, y, s, **kw):
    return person(x, y, s, **{"coat": "#b23a34", "trim": GOLD, "cap": "wig", "hair": "#e9e6e0", "legs": "#e8e0cc", **kw})


def juan(x, y, s, **kw):
    return person(x, y, s, **{"coat": "#7a2430", "trim": GOLD, "cap": "plume", "capc": "#23222c", "hair": "#241a14", "cape": "#23222c", **kw})


def hermit(x, y, s, **kw):
    return person(x, y, s, **{"coat": "#6a4a32", "trim": "#c8b088", "cap": "hood", "capc": "#563a28", "hair": "#241a14", "robe": True, **kw})


def leporello(x, y, s, **kw):
    return person(x, y, s, **{"coat": "#b8843a", "trim": "#5a3a22", "cap": "cap", "capc": "#6a4a2a", "hair": "#6a3a1e", "legs": "#4a3a2a", **kw})


def anna(x, y, s, **kw):
    return woman(x, y, s, **{"dress": "#262432", "trim": "#8c86a0", "hair": "#1e1712", "cap": "veil", "capc": "#141320", **kw})


def laura(x, y, s, **kw):
    return woman(x, y, s, **{"dress": "#c0383c", "trim": GOLD, "hair": "#24160f", **kw}) + rose(x - 30 * s * kw.get("flip", 1), y - 284 * s, s * .5)


def carlos(x, y, s, **kw):
    return person(x, y, s, **{"coat": "#2f5a48", "trim": SILVER, "cap": "plume", "capc": "#1f3a30", "hair": "#2a1c14", "beard": "#2a1c14", **kw})


def walsingham(x, y, s, **kw):
    return person(x, y, s, **{"coat": "#3a4468", "trim": GOLD, "hair": "#3a2416", **kw})


def mary(x, y, s, **kw):
    return woman(x, y, s, **{"dress": "#4a7068", "trim": "#e0d4b0", "hair": "#e0b455", **kw})


def louisa(x, y, s, **kw):
    return woman(x, y, s, **{"dress": "#8a4a6a", "trim": "#e0c080", "hair": "#4a2416", **kw})


def priest(x, y, s, **kw):
    return person(x, y, s, **{"coat": "#1e1d26", "trim": "#8a8a98", "hair": "#d8d4cc", "beard": "#d8d4cc", "robe": True, **kw}) + at(x, y, s, path("M0 -190 V-140 M-16 -174 H16", "none", GOLD, 9))


def sword(x1, y1, x2, y2, c=SILVER):
    return path(f"M{x1} {y1} L{x2} {y2}", "none", c, 7) + circ(x1, y1, 11, GOLD)


# ================================================================== I. The Covetous Knight
def tower(extra=""):
    return stonewall("#66606c", "#4a4552", "#43343a", 2) + archwin(170, 130, 210, 330, "#8fb3d4", "#9a949e") + extra


@art("01_helmet", "In a stone tower room the young knight Albert frowns over his helmet, pierced by a lance, while his servant Ivan stands by", [[0.45, 0.55], [0.72, 0.6], [0.18, 0.3]])
def s01():
    b = tower(archwin(1230, 130, 210, 330, "#8fb3d4", "#9a949e"))
    b += table(600, 980, 640) + helmet(790, 640, 1.5, -6)
    b += albert(480, 830, 1.55, arms=((-60, -120), (140, -140)), mood="angry") + ivan(1130, 830, 1.45, arms=((-100, -120), (60, -110)), mood="sad")
    return svg(b, "#000", "#000")


@art("02_tourney", "At a tournament Albert, bareheaded, flings Count Delorge from his horse with his lance while ladies rise in the stands", [[0.35, 0.55], [0.7, 0.7], [0.5, 0.22]])
def s02():
    b = rect(0, 560, 1600, 340, "#c8a468")
    for i, x in enumerate(range(60, 1600, 150)):
        b += woman(x, 360, .55, (CRIM, BLUE, GREEN, "#7a4a8a")[i % 4], GOLD, ("#8a5a30", "#e0b455", "#24160f")[i % 3], arms=((-50, -190), (50, -190)) if i % 2 else ((-50, -120), (50, -120)))
    b += rect(0, 330, 1600, 90, "#7a2c34") + "".join(path(f"M{x} 330 L{x+50} 400 L{x+100} 330 Z", GOLD) for x in range(0, 1600, 100))
    b += rect(0, 420, 1600, 160, "#8a6440") + "".join(rect(x, 420, 12, 160, "#6a4a30") for x in range(40, 1600, 130))

    def horse(x, y, c, flip, rear=0):
        g = "".join(path(d, "none", c, 26) for d in ("M-90 -110 L-120 -50 L-100 0", "M-50 -105 L-40 -50 L-60 0", "M60 -110 L90 -60 L130 -40", "M90 -120 L140 -90 L150 -40"))
        g += oval(0, -140, 130, 68, c) + path("M80 -170 Q120 -270 176 -280 L216 -222 L190 -206 L160 -234 Q150 -170 112 -128 Z", c) + path("M-124 -160 Q-190 -150 -176 -60", "none", "#2a1c18", 26)
        g += path("M118 -240 Q96 -200 96 -168", "none", "#2a1c18", 18) + circ(176, -256, 5, INK) + path("M-60 -196 H60 L74 -80 H-74 Z", CRIM if flip > 0 else GREEN)
        return at(x, y, 1.25, g, flip, rear)
    b += horse(420, 830, "#6a3c24", 1) + albert(420, 690, .9, arms=((-40, -150), (90, -160)), mood="angry", cape="#1f3a68")
    b += path("M440 556 L1050 470", "none", "#d8b070", 16) + path("M1040 462 l50 4 l-46 22 Z", SILVER)
    b += horse(1330, 840, "#3a3434", -1, 8) + person(1090, 700, .95, "#6a7078", SILVER, "helm", "#9aa2a8", rot=62, arms=((-90, -240), (96, -230)), mood="fear")
    b += "".join(circ(x, y, r, "#e6cf9a", .8) for x, y, r in ((1000, 840, 44), (1070, 860, 60), (1170, 850, 40), (250, 850, 36)))
    return svg(b, "#8cc0e0", "#e8e0c0")


@art("03_moneylender", "The old moneylender Solomon stands in the tower with his purse held close while Albert, hands spread, argues for a loan", [[0.32, 0.55], [0.7, 0.55], [0.5, 0.75]])
def s03():
    b = tower() + candle(1300, 640, 90) + table(1180, 1450, 640)
    b += albert(560, 830, 1.6, arms=((-130, -150), (140, -170)), mood="angry")
    b += solomon(1010, 830, 1.55, arms=((-30, -130), (24, -126)), mood="sad", flip=1)
    b += at(1006, 636, 1, path("M-34 0 Q-48 56 0 60 Q48 56 34 0 L12 -16 H-12 Z", "#8a5a34") + path("M-18 -4 H18", "none", GOLD, 7))
    return svg(b, "#000", "#000")


@art("04_poison_offer", "In the dim tower the moneylender lowers his voice and speaks of a small phial, and Albert stares at it", [[0.5, 0.55], [0.3, 0.45], [0.72, 0.45]], "flicker")
def s04():
    b = stonewall("#38333f", "#27232d", "#251c22", 4) + glow(800, 520, 460, .14, "#b8f0b0")
    b += albert(480, 860, 1.75, arms=((-80, -110), (74, -170)), mood="fear")
    b += solomon(1120, 860, 1.7, arms=((-150, -176), (40, -110)), tilt=-8)
    b += phial(866, 544, 2.0)
    return svg(b, "#000", "#000")


@art("05_no_wine", "Albert sits alone and weary at a bare table with an empty cup while Ivan shows him that the last bottle is gone", [[0.4, 0.6], [0.72, 0.55], [0.18, 0.3]])
def s05():
    b = tower() + rect(1180, 220, 300, 18, WOOD) + rect(1180, 340, 300, 18, WOOD)
    b += albert(620, 860, 1.6, arms=((-40, -150), (150, -118)), mood="bowed", tilt=10)
    b += table(420, 1000, 660) + goblet(880, 660, 1.5, None, "#8a8f98") + helmet(540, 660, .9, 14)
    b += ivan(1170, 840, 1.45, arms=((-110, -170), (70, -110)), mood="sad") + bottle(1010, 618, 1.1, "#9ab0b8")
    return svg(b, "#000", "#000")


def vault(seed=6):
    b = stonewall("#2e2a38", "#1f1c28", "#221a20", seed)
    for x in (0, 800):
        b += path(f"M{x} 520 Q{x} 20 {x+400} 20 Q{x+800} 20 {x+800} 520", "none", "#57505e", 54)
    return b


@art("06_cellar", "The old Baron comes down the stone stair into his vault with a candle and a small bag of gold, toward six great chests", [[0.2, 0.45], [0.62, 0.7], [0.88, 0.7]], "flicker")
def s06():
    b = vault() + "".join(rect(i * 76, 380 + i * 62, 90, 520 - i * 62, "#4a4452") + rect(i * 76, 380 + i * 62, 90, 14, "#6a6272") for i in range(6))
    b += baron(262, 570, 1.35, arms=((-52, -130), (104, -190))) + candle(404, 316, 54)
    b += at(194, 400, 1.3, path("M-24 0 Q-36 42 0 46 Q36 42 24 0 L8 -12 H-8 Z", "#8a5a34"))
    for x, y, s in ((660, 780, 1.0), (920, 770, 1.0), (1180, 780, 1.0), (1440, 790, 1.0), (790, 880, 1.15), (1090, 885, 1.15)):
        b += chest(x, y, s)
    return svg(b, "#000", "#000")


@art("07_widow", "A memory in the rain: a widow kneels with her three children beneath the Baron's lit window, holding up a gold coin", [[0.4, 0.7], [0.74, 0.3], [0.2, 0.2]])
def s07():
    b = rect(900, 0, 700, 900, "#3c3846") + "".join(path(f"M900 {y} H1600", "none", "#2c2934", 5) for y in range(60, 900, 80))
    b += archwin(1080, 160, 260, 360, "#e8b860", "#7a7482", bars=False) + baron(1210, 524, .95, arms=((-60, -130), (60, -130)))
    b += path("M1078 520 H1342", "none", "#7a7482", 30) + path("M1210 178 V520 M1080 340 H1340", "none", "#7a7482", 8)
    b += rect(0, 720, 1600, 180, "#2a3040") + oval(500, 850, 340, 26, "#5a6a88", .5)
    b += woman(640, 860, 1.35, "#4a3a34", "#8a7a68", "#6a4a30", "veil", "#3a2e2a", arms=((-40, -150), (110, -270)), mood="sad") + coin(790, 492, 20)
    b += person(360, 860, .85, "#5a5a68", "#3a3a48", None, arms=((-40, -90), (60, -150)), mood="sad", robe=True)
    b += woman(470, 870, .72, "#6a4a4a", "#8a7a68", "#a8702f", mood="sad") + woman(860, 870, .6, "#3a5a58", "#8a7a68", "#4a2a18", mood="closed")
    r = R(9)
    b += "".join(path(f"M{x:.0f} {y:.0f} l-10 34", "none", "#b8cbe8", 3, .55) for x, y in ((r.uniform(0, 1620), r.uniform(0, 870)) for _ in range(240)))
    return svg(b, "#1c2236", "#4a5268")


@art("08_candles", "The Baron stands with raised arms among open chests, a candle before each one and heaps of gold shining around him", [[0.5, 0.4], [0.22, 0.75], [0.78, 0.75]], "flicker")
def s08():
    b = vault(8) + glow(800, 520, 620, .24)
    for x, y in ((300, 700), (1300, 700)):
        b += chest(x, y, 1.1, True) + candle(x, y + 70, 60)
    b += baron(800, 800, 1.65, arms=((-140, -300), (140, -300)), mood="joy")
    for x, y in ((200, 870), (520, 880), (1080, 880), (1400, 870)):
        b += chest(x, y, 1.15, True)
    b += "".join(candle(x, 892, 44, False) for x in (370, 690, 910, 1240))
    return svg(b, "#000", "#000")


def palace():
    return paneled("#5a3a52", "#6e4a62", "#7a5236") + "".join(archwin(x, 90, 200, 330, "#9fc0dc", "#c8a86a") for x in (120, 1280))


@art("09_duke", "In the palace the young Duke receives Albert, who bows his head and complains of his poverty", [[0.36, 0.55], [0.66, 0.5], [0.15, 0.25]])
def s09():
    b = palace() + rect(930, 260, 240, 440, "#8a2a34", 24) + rect(950, 284, 200, 390, "#a83a40", 16)
    b += duke(1050, 790, 1.5, arms=((-124, -150), (70, -110)))
    b += albert(540, 820, 1.5, arms=((-40, -150), (100, -160)), mood="bowed", tilt=12)
    return svg(b, "#000", "#000")


@art("10_glove", "The old Baron has thrown down his glove before the astonished Duke, and his son Albert stoops quickly to pick it up", [[0.26, 0.5], [0.55, 0.78], [0.76, 0.5]])
def s10():
    b = palace()
    b += baron(380, 820, 1.6, arms=((-80, -140), (150, -190)), mood="angry")
    b += duke(800, 770, 1.35, arms=((-100, -190), (100, -190)), mood="fear")
    b += albert(1210, 850, 1.5, arms=((-190, -50), (60, -110)), mood="angry", rot=-14)
    b += at(900, 800, 1.5, path("M-34 8 L-30 -14 L18 -14 L28 -30 L40 -24 L32 -4 L48 -2 L46 10 L30 12 L40 22 L28 30 L12 14 Z", "#4a2c1e") + rect(-52, -16, 22, 28, "#6a4028", 4))
    return svg(b, "#000", "#000")


@art("11_keys", "The Baron has sunk into a chair, calling for his keys, which have fallen to the floor, while the Duke and servants stand shaken", [[0.5, 0.5], [0.6, 0.82], [0.22, 0.5]])
def s11():
    b = paneled("#3a2c44", "#483858", "#54392c") + archwin(120, 90, 200, 330, "#4a5a86", "#8a7a5a")
    b += rect(660, 330, 280, 400, DWOOD, 30) + rect(690, 360, 220, 300, "#5a2a34", 16)
    b += baron(800, 820, 1.55, arms=((-110, -70), (40, -190)), mood="closed", tilt=16)
    b += duke(380, 820, 1.45, arms=((-70, -110), (130, -150)), mood="sad")
    b += ivan(1270, 820, 1.35, arms=((-80, -200), (60, -110)), mood="fear")
    b += at(1010, 830, 1.4, f'<circle cx="0" cy="0" r="26" fill="none" stroke="{GOLD}" stroke-width="8"/>' + path("M18 18 L70 40 m-14 -6 l-8 18 M20 -16 L76 -22 m-14 2 l4 18 M2 26 L22 72 m-8 -18 l18 -6", "none", GOLD, 8))
    return svg(b, "#000", "#000")


# ================================================================== II. Mozart and Salieri
def study(night=True):
    return paneled("#2f3a50", "#3a4660", "#4c3226") + archwin(1230, 100, 220, 350, "#141c3c" if night else "#9cc4e0", "#8a7a5a", moon=night)


def organpipes(x, y, op=.28):
    return "".join(rect(x + i * 34, y + abs(i - 4) * 26, 24, 300 - abs(i - 4) * 26, "#e8d8a0", 10, op) for i in range(9))


@art("12_salieri", "Salieri sits alone by candlelight among his scores and remembers the organ that made him weep as a child", [[0.4, 0.55], [0.2, 0.3], [0.75, 0.3]], "flicker")
def s12():
    b = study() + organpipes(200, 90)
    b += salieri(660, 840, 1.65, arms=((-60, -120), (150, -140)), mood="sad", tilt=8)
    b += table(500, 1160, 660) + candle(1070, 660, 110) + paper(930, 646, 1.0, 82) + paper(860, 640, 1.0, -74) + paper(580, 648, .9, 88)
    return svg(b, "#000", "#000")


@art("13_burning", "Salieri watches coldly as the pages of his own music burn in the stove and rise in a light smoke", [[0.62, 0.65], [0.34, 0.5], [0.64, 0.25]], "flicker")
def s13():
    b = study()
    b += rect(880, 420, 320, 380, "#5a5560", 20) + rect(860, 400, 360, 36, STONE3, 8) + path("M920 760 V600 Q1040 500 1160 600 V760 Z", "#1c1216")
    b += glow(1040, 690, 260, .35, "#ff9c3c") + paper(990, 706, 1.2, -18, True) + paper(1090, 712, 1.1, 22, True) + paper(1040, 660, 1.0, 4, True)
    b += "".join(path(f"M{x} 400 q-60 -70 0 -140 q60 -70 0 -150", "none", "#c8c4d0", w, .28) for x, w in ((990, 28), (1060, 18), (1110, 12)))
    b += salieri(520, 850, 1.7, arms=((-60, -110), (150, -150)), mood="calm") + paper(786, 592, 1.1, 14)
    return svg(b, "#000", "#000")


@art("14_fiddler", "Mozart laughs heartily as a blind old fiddler saws away at one of his tunes, while Salieri looks on in disgust", [[0.5, 0.55], [0.76, 0.5], [0.2, 0.5]])
def s14():
    b = study(False) + notes(560, 160, 3, 8, 460, 160)
    b += salieri(290, 830, 1.5, arms=((-60, -110), (40, -170)), mood="angry")
    b += person(800, 830, 1.5, "#6a5a48", "#4a3c2c", "cap", "#4a3c2c", "#d8d4cc", "#d8d4cc", ((-6, -170), (70, -160)), mood="closed", robe=True)
    b += fiddle(826, 530, 1.5, -64) + path("M700 600 L930 470", "none", "#e8d8b0", 6)
    b += mozart(1190, 830, 1.5, arms=((-60, -130), (130, -220)), mood="joy", tilt=14)
    return svg(b, "#000", "#000")


@art("15_piano", "Mozart sits at the fortepiano and plays while Salieri listens, one hand pressed to his heart", [[0.4, 0.6], [0.72, 0.5], [0.4, 0.2]], "flicker")
def s15():
    b = study(False) + notes(300, 120, 5, 10, 700, 220) + glow(600, 520, 360, .16)
    b += mozart(360, 810, 1.5, arms=((40, -128), (116, -130)), mood="joy")
    b += piano(750, 840, 1.55) + candle(860, 604, 56)
    b += salieri(1250, 840, 1.6, arms=((-4, -176), (70, -110)), mood="closed")
    return svg(b, "#000", "#000")


@art("16_isora", "Alone at night Salieri holds up the poison he has carried for eighteen years, Isora's last gift", [[0.52, 0.4], [0.4, 0.55], [0.82, 0.28]], "flicker")
def s16():
    b = study() + rect(0, 0, 1600, 900, "#0a0c1c", 0, .35)
    b += woman(260, 420, .9, "#8a86b0", "#c8c4e0", "#c8c4e0", mood="closed") + rect(0, 0, 560, 460, "#2f3a50", 0, .55)
    b += salieri(700, 900, 2.1, arms=((-50, -120), (112, -250)), mood="sad") + phial(944, 384, 2.0)
    return svg(b, "#000", "#000")


def inn():
    b = paneled("#5a3c2c", "#6c4a36", "#4a3024") + archwin(130, 110, 210, 320, "#e8a868", "#8a5a34")
    b += rect(560, 130, 480, 20, WOOD) + "".join(bottle(x, 130, .9, c) for x, c in zip(range(610, 1040, 80), ("#3f6a4a", "#6a2a34") * 3))
    return b


@art("17_inn", "At a table in a private room of the inn Mozart sits silent and clouded over his dinner and Salieri asks what troubles him", [[0.3, 0.55], [0.7, 0.55], [0.5, 0.7]], "flicker")
def s17():
    b = inn() + piano(1390, 820, 1.0)
    b += salieri(460, 800, 1.55, arms=((-50, -120), (130, -150))) + mozart(1060, 800, 1.55, arms=((-60, -130), (30, -118)), mood="sad", tilt=10)
    b += table(340, 1180, 650, "#e8e0cc") + glassware(640, 650, 1.4) + glassware(880, 650, 1.4) + bottle(760, 650, 1.3) + candle(560, 650, 80) + candle(960, 650, 80)
    return svg(b, "#000", "#000")


@art("18_black_man", "Mozart's story: a stranger dressed all in black stands in the doorway and orders a Requiem while Mozart plays on the floor with his little boy", [[0.72, 0.5], [0.3, 0.7], [0.5, 0.3]])
def s18():
    b = paneled("#6a5a4a", "#7c6a56", "#6a4630")
    b += path("M980 700 V240 Q1160 90 1340 240 V700 Z", "#141626") + path("M980 700 V240 Q1160 90 1340 240 V700", "none", "#3a2a20", 30)
    b += person(1160, 700, 1.55, "#0b0b10", "#2a2a36", "plume", "#050508", "#050508", cape="#0b0b10", arms=((-80, -120), (60, -150)), skin="#b8b4bc", legs="#050508")
    b += path("M1060 700 L500 900 H980 L1300 700 Z", "#101018", None, 0, .35)
    b += mozart(330, 850, 1.15, arms=((-30, -100), (140, -80)), robe=True, tilt=8) + person(620, 860, .68, "#4a7a9a", GOLD, None, hair="#a8702f", arms=((-90, -90), (70, -90)), mood="joy", robe=True)
    b += "".join(rect(x, y, 44, 44, c, 6) for x, y, c in ((470, 820, CRIM), (510, 844, BLUE), (486, 776, GOLD)))
    return svg(b, "#000", "#000")


@art("19_glass", "While Mozart turns away, Salieri's hand lets the poison fall into his friend's glass", [[0.5, 0.65], [0.28, 0.4], [0.74, 0.4]], "flicker")
def s19():
    b = inn() + rect(0, 0, 1600, 900, "#100818", 0, .3)
    b += salieri(430, 880, 1.8, arms=((-60, -110), (180, -210)), mood="sad") + mozart(1220, 880, 1.8, arms=((-40, -120), (70, -120)), flip=-1, mood="joy")
    b += table(300, 1320, 710, "#e8e0cc") + glassware(790, 710, 2.6) + glassware(1030, 710, 1.7) + bottle(600, 710, 1.3)
    b += phial(764, 474, 1.0) + "".join(circ(776 + i * 3, 478 + i * 18, 6, "#9ae0a0") for i in range(3))
    return svg(b, "#000", "#000")


@art("20_requiem", "Mozart plays his Requiem and Salieri weeps, while the music rises like a shadow over them both", [[0.36, 0.6], [0.74, 0.55], [0.5, 0.2]], "flicker")
def s20():
    b = paneled("#2a2438", "#352e48", "#3a2820") + path("M300 900 Q380 60 800 80 Q1220 60 1300 900 Z", "#6a5a9a", None, 0, .22)
    b += notes(230, 90, 11, 14, 1100, 260, "#e8dcff") + glow(800, 330, 420, .14, "#cfc0ff")
    b += mozart(420, 820, 1.55, arms=((40, -128), (118, -130)), mood="closed") + piano(820, 850, 1.6)
    b += salieri(1270, 850, 1.65, arms=((-30, -230), (40, -170)), mood="closed", tilt=12)
    b += "".join(circ(x, y, 7, "#a8d8f8") for x, y in ((1262, 436), (1290, 458), (1258, 474)))
    return svg(b, "#000", "#000")


# ================================================================== III. The Stone Guest
def madrid(moon=True, y=640):
    b = stars(3, 90) + (glow(1250, 180, 240, .22, "#fbf0c4") + circ(1250, 180, 66, "#fbf0c4") if moon else "") + skyline(y, 4)
    return b + rect(0, y, 1600, 900 - y, "#38304a") + "".join(path(f"M{x} {y} L{(x-800)*1.7+800:.0f} 900", "none", "#2a2438", 4) for x in range(100, 1600, 150))


@art("21_gates", "At nightfall Don Juan, muffled in his cloak, and his servant Leporello stand at the gates of Madrid", [[0.34, 0.6], [0.66, 0.65], [0.5, 0.25]])
def s21():
    b = stars(5, 60) + skyline(560, 14, "#43305a")
    b += rect(0, 180, 330, 520, "#6a5062") + rect(1270, 180, 330, 520, "#6a5062") + "".join(rect(x, 140, 56, 46, "#6a5062") for x in (0, 90, 180, 274, 1270, 1364, 1454, 1544))
    b += path("M330 300 Q800 -40 1270 300", "none", "#6a5062", 60) + "".join(archwin(x, 300, 80, 130, "#ffcf70", "#4a3846") for x in (125, 1395))
    b += rect(0, 640, 1600, 260, "#4a3848") + path("M640 640 L420 900 H1180 L960 640 Z", "#6a5258")
    b += juan(610, 850, 1.6, arms=((-60, -110), (-8, -224)), mood="joy") + leporello(1000, 850, 1.45, arms=((-110, -160), (60, -110)), mood="sad")
    b += cypress(1170, 660, 300, "#20182c")
    return svg(b, "#2c2450", "#e08060")


@art("22_monk", "Outside St Anthony's monastery Doña Anna, veiled in black, follows a monk toward her husband's tomb while Don Juan watches", [[0.62, 0.55], [0.22, 0.6], [0.8, 0.25]])
def s22():
    b = skyline(600, 21, "#6a4a66") + house(930, 660, 560, 380, "#b89a80", "#7a4a3a") + path("M1170 150 V20 M1130 70 H1210", "none", "#5a3a30", 18)
    b += "".join(cypress(x, 660, h, "#2a3a34") for x, h in ((860, 340), (1530, 380), (90, 300))) + rect(0, 660, 1600, 240, "#a8846a")
    b += hermit(1190, 800, 1.35, arms=((-90, -130), (50, -110)), beard="#8a847c", hair="#8a847c", flip=-1)
    b += anna(900, 840, 1.45, arms=((-30, -140), (30, -140)), mood="closed")
    b += juan(320, 860, 1.5, arms=((-70, -110), (110, -180))) + leporello(140, 860, 1.3)
    return svg(b, "#5a4a80", "#f0a878")


@art("23_supper", "At Laura's supper she sings to the guitar by candlelight while her guests listen and Don Carlos sits apart, frowning", [[0.36, 0.5], [0.64, 0.55], [0.86, 0.55]], "flicker")
def s23():
    b = paneled("#7a3c40", "#8c4a4a", "#5a3428") + archwin(700, 90, 210, 320, "#18214a", "#c8a86a", moon=True) + notes(300, 160, 8, 7, 420, 150)
    for x, c in ((140, "#4a4a78"), (1000, "#6a5a2a"), (1180, "#4a2a58")):
        b += person(x, 740, 1.25, c, GOLD, hair="#3a2416", arms=((-50, -130), (50, -130)), mood="joy")
    b += laura(500, 850, 1.65, arms=((-26, -130), (76, -150)), mood="sing") + guitar(534, 636, 1.2, 62)
    b += table(900, 1280, 680, "#e8e0cc") + candle(960, 680, 90) + candle(1220, 680, 90) + glassware(1060, 680, 1.2) + bottle(1130, 680, 1.1)
    b += carlos(1420, 860, 1.55, arms=((-20, -150), (20, -140)), mood="angry")
    return svg(b, "#000", "#000")


@art("24_balcony", "Laura opens the balcony to the warm night over Madrid, scented with lemon and laurel, and calls Don Carlos to her side", [[0.4, 0.55], [0.68, 0.55], [0.8, 0.18]])
def s24():
    b = madrid(True, 720)
    b += rect(0, 0, 250, 900, "#7a3c40") + path("M250 0 H330 Q300 400 360 900 H250 Z", "#a84a4a")
    b += laura(620, 800, 1.6, arms=((-60, -130), (160, -230)), mood="calm") + carlos(960, 800, 1.55, arms=((-110, -150), (60, -110)), mood="sad")
    b += rect(250, 660, 1350, 30, "#d8c8a8", 8) + "".join(rect(x, 688, 26, 150, "#c8b494", 12) for x in range(290, 1600, 90)) + rect(250, 836, 1350, 64, "#d8c8a8")
    b += path("M1600 380 Q1380 420 1330 560", "none", "#3a4a30", 16) + "".join(oval(x, y, 38, 17, "#4a7a44") + (oval(x + 14, y + 28, 22, 18, "#f2d440") if i % 2 else "")
                                                                        for i, (x, y) in enumerate(((1560, 380), (1500, 410), (1450, 400), (1420, 460), (1380, 470), (1360, 530), (1500, 470), (1330, 580))))
    return svg(b, "#101a44", "#2c3a78")


@art("25_duel", "Don Juan and Don Carlos cross swords in Laura's room while she throws up her hands", [[0.42, 0.5], [0.64, 0.5], [0.15, 0.55]], "flicker")
def s25():
    b = paneled("#5a2c3c", "#6c3a48", "#4a2c24") + archwin(1250, 90, 210, 320, "#18214a", "#c8a86a", moon=True) + candle(1420, 620, 100) + table(1340, 1520, 620)
    b += laura(230, 810, 1.4, arms=((-90, -250), (70, -260)), mood="sad")
    b += juan(600, 850, 1.65, arms=((-110, -170), (120, -180)), mood="angry") + carlos(1100, 850, 1.65, arms=((-120, -180), (110, -170)), mood="angry")
    b += sword(798, 553, 1000, 420) + sword(902, 553, 706, 410) + path("M846 470 l-26 -26 M858 462 l2 -36 M870 472 l28 -22", "none", "#ffe9a0", 7)
    return svg(b, "#000", "#000")


@art("26_monument", "In the moonlit cemetery Don Juan, disguised as a hermit, looks up at the huge stone statue of the Commander", [[0.64, 0.35], [0.3, 0.65], [0.82, 0.2]])
def s26():
    b = churchyard() + grille(0, 520, 700) + grille(1280, 1600, 700)
    b += gravestatue(960, 580, 1.35)
    b += hermit(420, 860, 1.5, arms=((-50, -110), (96, -170)), tilt=-12)
    return svg(b, "#0e1434", "#3a4678")


@art("27_kneeling", "Beside the monument Don Juan casts off the hermit's part and kneels before Doña Anna, who draws back in alarm", [[0.34, 0.65], [0.55, 0.55], [0.82, 0.3]])
def s27():
    b = churchyard(moon=(220, 160)) + gravestatue(1260, 580, 1.2)
    b += anna(780, 850, 1.65, arms=((-24, -190), (110, -200)), mood="sad")
    b += hermit(470, 975, 1.55, arms=((90, -170), (160, -200)), cap=None, hair="#241a14", rot=8, tilt=-14)
    b += grille(0, 300, 880, 170)
    return svg(b, "#141c40", "#5a5080")


@art("28_nod", "At Don Juan's mocking invitation the stone statue bows its head, and Leporello recoils in terror", [[0.66, 0.2], [0.18, 0.62], [0.4, 0.62]])
def s28():
    b = churchyard(moon=(240, 150)) + glow(1060, 260, 360, .22, "#b8e0ff") + gravestatue(1060, 560, 1.4, nod=24, eyes=True)
    b += leporello(300, 860, 1.45, arms=((-100, -240), (90, -260)), mood="fear", rot=-10) + hermit(630, 860, 1.5, arms=((-60, -120), (130, -190)), mood="fear")
    return svg(b, "#0a1030", "#2c3c6c")


@art("29_anna_room", "By candlelight Doña Anna receives the man she knows as Don Diego in her quiet room, under a portrait of her husband", [[0.34, 0.6], [0.68, 0.6], [0.5, 0.25]], "flicker")
def s29():
    b = paneled("#3a2c48", "#483858", "#4a2e28") + archwin(120, 90, 200, 330, "#18214a", "#8a7a5a", moon=True)
    b += rect(680, 100, 240, 290, GOLD, 10) + rect(700, 120, 200, 250, "#2a2230") + person(800, 420, .9, "#6a7078", SILVER, hair="#4a4040", beard="#4a4040") + rect(680, 370, 240, 200, "#3a2c48") + rect(680, 370, 240, 20, GOLD)
    b += anna(560, 850, 1.55, arms=((-40, -130), (60, -150))) + juan(1100, 850, 1.55, cap=None, arms=((-130, -170), (30, -170)), cape=None)
    b += table(720, 920, 700) + candle(790, 700, 90) + candle(860, 700, 60)
    return svg(b, "#000", "#000")


@art("30_confession", "Don Juan names himself and bares his breast to her dagger, and Doña Anna shrinks back, unable to believe it", [[0.34, 0.55], [0.68, 0.55], [0.5, 0.35]], "flicker")
def s30():
    b = paneled("#4a2240", "#5c2e50", "#3e2420") + candle(1440, 640, 110) + table(1330, 1530, 640)
    b += juan(540, 870, 1.8, cap=None, cape=None, arms=((-130, -190), (6, -170)))
    b += anna(1060, 870, 1.8, arms=((-60, -220), (40, -230)), mood="sad", rot=6)
    b += sword(700, 800, 840, 840) + at(692, 797, 1, path("M-4 -20 L-14 24", "none", GOLD, 9))
    return svg(b, "#000", "#000")


@art("31_statue", "The statue of the Commander fills the doorway and holds out its stone hand to Don Juan as Doña Anna lies fainted", [[0.48, 0.4], [0.68, 0.3], [0.16, 0.85]], "flicker")
def s31():
    b = paneled("#2a1c34", "#372648", "#33201e")
    b += path("M860 700 V230 Q1110 0 1360 230 V700 Z", "#0c1434") + stars(12, 20, 300) + glow(1110, 360, 400, .3, "#b8e0ff") + path("M860 700 V230 Q1110 0 1360 230 V700", "none", "#6a5a48", 34)
    b += path("M880 700 L560 900 H1460 L1340 700 Z", "#8ab0e0", None, 0, .2)
    b += statue(1110, 800, 2.05, arms=((-190, -170), (66, -100)), eyes=True)
    b += juan(520, 840, 1.6, arms=((-100, -230), (130, -180)), mood="fear", rot=-8)
    b += anna(390, 866, 1.15, mood="closed", rot=-80)
    return svg(b, "#000", "#000")


# ================================================================== IV. A Feast in Time of Plague
def street(sky=True, lit=(2, 9), fy=660):
    b = ""
    b += house(-20, fy, 340, 430, "#4c4250", "#30262e", (5,)) + house(340, fy, 300, 360, "#544848", "#362628") + house(960, fy, 320, 400, "#483e54", "#2c2436", (3,)) + house(1300, fy, 330, 450, "#524450", "#32242c")
    b += skyline(fy, 31, "#342c44", "#8a7a5a", 640, 940)
    b += "".join(path(f"M{x} {fy-60} V{fy-120} M{x-20} {fy-102} H{x+20}", "none", "#b83a34", 11) for x in (150, 1450))
    return b + rect(0, fy, 1600, 240, "#5a4c50") + "".join(oval(x, y, 26, 11, "#4a3e44") for y in range(fy + 30, 900, 44) for x in range((y % 88), 1600, 88))


def feasttable(y=700):
    b = table(250, 1350, y, "#e8dcc0")
    b += "".join(goblet(x, y, 1.1, "#8a2430") for x in (350, 560, 760, 1040, 1250)) + bottle(460, y, 1.0) + bottle(890, y, 1.0, "#6a2a34") + candle(660, y, 70) + candle(960, y, 70)
    return b + oval(1150, y - 6, 60, 14, "#b8a478") + circ(1130, y - 20, 18, CRIM) + circ(1166, y - 20, 18, GOLD) + circ(1148, y - 38, 16, GREEN)


@art("32_feast", "In the street of a plague town young men and women feast at a long table, and one chair stands empty for their dead friend", [[0.3, 0.6], [0.52, 0.55], [0.76, 0.6]], "flicker")
def s32():
    b = street()
    b += louisa(330, 790, 1.25, arms=((-50, -130), (50, -150))) + person(520, 790, 1.3, "#7a5a2a", GOLD, hair="#8a5a30", arms=((-50, -120), (90, -250)), mood="joy") + goblet(637, 480, 1.3)
    b += walsingham(800, 790, 1.35, arms=((-60, -120), (60, -120))) + mary(1030, 790, 1.25, arms=((-40, -130), (40, -130)), mood="sad")
    b += rect(1190, 480, 150, 260, DWOOD, 20) + rect(1212, 502, 106, 190, "#6a2a34", 10)
    b += feasttable()
    return svg(b, "#2a2448", "#b87868")


@art("33_mary", "Fair-haired Mary stands and sings a plaintive Scottish song, and the company at the table grows still", [[0.34, 0.45], [0.66, 0.65], [0.5, 0.2]], "flicker")
def s33():
    b = street() + notes(600, 170, 13, 8, 600, 160)
    b += person(760, 790, 1.25, "#7a5a2a", GOLD, hair="#8a5a30", mood="bowed", tilt=8) + walsingham(990, 790, 1.35, mood="closed", arms=((-60, -120), (24, -196))) + louisa(1210, 790, 1.25, mood="sad", arms=((-20, -130), (20, -130)))
    b += feasttable(720)
    b += mary(420, 860, 1.8, arms=((-26, -160), (26, -160)), mood="sing")
    return svg(b, "#241e44", "#8a6078")


@art("34_village", "Mary's song: a silent Scottish village with an empty church and school, ripe corn left unreaped and a crowded churchyard", [[0.3, 0.4], [0.74, 0.7], [0.55, 0.55]])
def s34():
    b = path("M0 480 Q300 300 620 440 T1200 400 T1600 440 V900 H0 Z", "#6a7a84") + path("M0 560 Q400 470 800 560 T1600 540 V900 H0 Z", "#7a8a6a")
    b += house(180, 640, 260, 220, "#a8a098", "#5a4a48") + rect(460, 280, 120, 360, "#bab4ac") + path("M444 284 L520 150 L596 284 Z", "#5a4a48") + path("M520 154 V90 M500 112 H540", "none", "#4a3a38", 9) + path("M496 640 V560 Q520 520 544 560 V640 Z", "#2a2228")
    r = R(41)
    b += rect(0, 640, 1600, 260, "#8a8a5a")
    b += "".join(path(f"M{x} {y} q{r.uniform(8, 26):.0f} -50 {r.uniform(20, 44):.0f} -54", "none", "#d8b04c", 6) for x, y in ((r.randrange(0, 660), r.randrange(690, 900)) for _ in range(260)))
    b += at(420, 790, 1.2, path("M0 0 L130 -90", "none", WOOD, 14) + path("M130 -90 Q40 -140 -50 -90 Q40 -104 124 -76 Z", "#aeb6c0"))
    b += "".join(cross(x, y, s, "#d8d4cc") for x, y, s in ((880, 720, .6), (970, 708, .55), (1060, 724, .6), (1150, 710, .55), (1240, 722, .6), (1330, 712, .55), (1420, 724, .6),
                                                       (920, 800, .8), (1040, 790, .75), (1170, 806, .8), (1300, 792, .75), (1430, 804, .8), (860, 890, 1.0), (1020, 880, .95), (1200, 894, 1.0), (1390, 882, .95)))
    b += "".join(path(f"M{x} {y} q18 -14 34 0 q16 -14 34 0", "none", "#2a2a38", 6) for x, y in ((900, 200), (1040, 260), (1180, 180)))
    return svg(b, "#8c98b0", "#d8ccb8")


@art("35_cart", "A black cart bearing shrouded forms rolls past the feast, driven by a dark figure, and Louisa faints into Mary's arms", [[0.66, 0.55], [0.22, 0.65], [0.4, 0.3]])
def s35():
    b = street(lit=())
    b += person(1330, 640, 1.2, "#14121a", "#3a3844", "hood", "#14121a", "#0c0a10", skin="#6a4632", arms=((-130, -120), (30, -110)), robe=True, flip=1)
    b += path("M560 500 H1240 L1196 660 H610 Z", "#17141c") + path("M560 500 H1240", "none", "#3a3440", 16)
    b += "".join(path(f"M{x} {y} Q{x+40} {y-70} {x+130} {y-50} Q{x+230} {y-60} {x+270} {y} Z", c) for x, y, c in ((600, 500, "#c8c4bc"), (860, 502, "#b4b0aa"), (720, 468, "#d8d4cc")))
    for x in (720, 1100):
        b += circ(x, 690, 96, "#2a2228") + circ(x, 690, 74, "#5a4c50") + "".join(path(f"M{x} 690 L{x+84*math.cos(a):.0f} {690+84*math.sin(a):.0f}", "none", "#2a2228", 13) for a in (i * math.pi / 4 for i in range(8))) + circ(x, 690, 22, "#17141c")
    b += louisa(300, 880, 1.4, mood="closed", rot=-24, arms=((-70, -90), (60, -90))) + mary(160, 880, 1.35, mood="sad", arms=((-40, -120), (110, -170)))
    b += rect(0, 0, 1600, 900, "#101020", 0, .18)
    return svg(b, "#1c1a30", "#6a5460")


@art("36_hymn", "Walsingham rises with his cup and sings a hymn to the Plague while a dark storm gathers over the town", [[0.5, 0.45], [0.5, 0.15], [0.2, 0.65]], "flicker")
def s36():
    b = path("M120 320 Q300 40 620 130 Q800 -40 1040 120 Q1380 50 1500 330 Q1180 240 1000 300 Q800 200 590 310 Q380 230 120 320 Z", "#14101c", None, 0, .85)
    b += oval(730, 160, 26, 16, "#e8e0a0", .8) + oval(880, 160, 26, 16, "#e8e0a0", .8)
    b += path("M300 260 l-40 90 h40 l-30 90", "none", "#f6e8a0", 9) + path("M1330 250 l-30 80 h36 l-40 100", "none", "#f6e8a0", 9)
    b += street()
    b += louisa(380, 800, 1.25, mood="calm") + person(560, 800, 1.3, "#7a5a2a", GOLD, hair="#8a5a30", arms=((-50, -120), (100, -230)), mood="joy") + mary(1180, 800, 1.25, mood="sad")
    b += feasttable(730) + glow(830, 330, 330, .2)
    b += walsingham(850, 760, 1.85, arms=((-110, -230), (100, -296)), mood="joy") + goblet(1035, 232, 1.9, "#8a2430")
    return svg(b, "#2a1830", "#b0483c")


@art("37_priest", "An old priest in black comes upon the feast, raises his cross and calls Walsingham away", [[0.28, 0.5], [0.66, 0.55], [0.5, 0.25]])
def s37():
    b = street() + person(1130, 780, 1.25, "#7a5a2a", GOLD, hair="#8a5a30", arms=((-50, -120), (50, -120)), mood="angry") + louisa(1290, 780, 1.2, mood="angry")
    b += feasttable(730)
    b += priest(430, 870, 1.8, arms=((-70, -120), (130, -280)), mood="angry") + cross(664, 380, 1.1, "#c89a4a")
    b += walsingham(900, 860, 1.7, arms=((-100, -190), (40, -150)), mood="sad")
    return svg(b, "#241c3c", "#9a5a58")


@art("38_thought", "The feast goes on behind him, but Walsingham sits apart, sunk in thought, while the shade of Matilda shines above", [[0.34, 0.65], [0.52, 0.22], [0.78, 0.65]], "flicker")
def s38():
    b = stars(17, 60) + street()
    b += person(1010, 760, 1.05, "#7a5a2a", GOLD, hair="#8a5a30", arms=((-50, -120), (90, -250)), mood="joy") + mary(1170, 760, 1.0, mood="sad") + louisa(1330, 760, 1.0, mood="calm")
    b += table(920, 1440, 690, "#e8dcc0") + "".join(goblet(x, 690, .9, "#8a2430") for x in (980, 1100, 1250, 1380)) + candle(1180, 690, 60)
    b += rect(0, 0, 1600, 900, "#100c24", 0, .42)
    b += glow(780, 250, 300, .34, "#e8f0ff") + at(0, 0, 1, woman(780, 440, 1.25, "#e8eef8", "#c8d4f0", "#f0e8c8", arms=((-90, -130), (90, -130)), mood="closed", skin="#f4ece8"), op=.8)
    b += walsingham(470, 880, 1.75, arms=((-30, -100), (10, -206)), mood="bowed", tilt=18)
    return svg(b, "#1c1838", "#5a4060")


# ------------------------------------------------------------------ covers (3000 x 3000)
def cover(ru=False):
    b = stars(23, 160, 1900, 3000) + glow(1500, 1500, 1200, .22, "#b8d0ff")
    b += path("M760 2350 V1500 Q1500 640 2240 1500 V2350 Z", "#0e1840") + path("M760 2350 V1500 Q1500 640 2240 1500 V2350", "none", "#c89a4a", 36)
    b += circ(1500, 1420, 190, "#fbf0c4") + at(0, 1200, 1.875, skyline(612, 8, "#262048", "#ffcf70", 420, 1180))
    b += statue(1500, 2540, 4.25, arms=((-120, -150), (70, -100)), eyes=True)
    b += rect(0, 2340, 3000, 660, "#2a1c30") + "".join(path(f"M{1500+(i-7)*230} 2340 L{1500+(i-7)*500} 3000", "none", "#1c1222", 9) for i in range(15))
    b += chest(420, 2760, 2.4, True) + candle(760, 2800, 260) + baron(420, 2560, 2.1, arms=((-70, -130), (90, -200)))
    b += chest(420, 2900, 2.4, True)
    b += piano(1500, 2900, 2.0) + mozart(1030, 2900, 2.2, arms=((40, -128), (116, -130)), mood="joy")
    b += goblet(2640, 2330, 3.4, "#8a2430") + walsingham(2400, 2880, 2.5, arms=((-70, -120), (92, -216)), mood="calm")
    b += juan(2760, 2960, 2.3, arms=((-80, -130), (60, -110)), flip=-1)
    author = "АЛЕКСАНДР ПУШКИН" if ru else "ALEXANDER PUSHKIN"
    title = ["Маленькие", "трагедии"] if ru else ["The Little", "Tragedies"]
    b += f'<text x="1500" y="260" text-anchor="middle" font-family="Georgia, serif" font-size="108" letter-spacing="24" fill="#ffe08a">{author}</text><path d="M1180 340 H1820" stroke="#e0ac3c" stroke-width="8"/>'
    b += "".join(f'<text x="1500" y="{640+i*310}" text-anchor="middle" font-family="Georgia, serif" font-weight="bold" font-size="{270 if ru else 290}" fill="#fff8e8">{t}</text>' for i, t in enumerate(title))
    return svg(b, "#171a35", "#4a2a48", 3000, 3000)


def write():
    os.makedirs("art", exist_ok=True)
    for n, (fn, *_) in REG.items():
        open(f"art/{n}.svg", "w", encoding="utf-8").write(fn())
    open("art/cover.svg", "w", encoding="utf-8").write(cover())
    open("art/cover_ru.svg", "w", encoding="utf-8").write(cover(True))


if __name__ == "__main__":
    write()
    print("wrote", len(REG), "pictures and 2 covers")

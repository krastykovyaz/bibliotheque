#!/usr/bin/env python3
"""Drawing helpers for Boris Godunov (flat storybook-theatre style); copied from the verse-drama series and extended with Russian hats and props."""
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
    if kind == "gorlat":      # the tall fur hat of a boyar
        return path("M-40 -270 Q-48 -352 -26 -372 H26 Q48 -352 40 -270 Q0 -282 -40 -270 Z", c) + path("M-42 -272 Q0 -284 42 -272", "none", "#00000040", 9)
    if kind == "kamilavka":   # a monk's black cylindrical hat with a veil
        return path("M-36 -276 V-336 H36 V-276 Z", "#14121a") + path("M-36 -276 Q-60 -250 -52 -170 L-34 -200 Z M36 -276 Q60 -250 52 -170 L34 -200 Z", "#14121a")
    if kind == "mono":        # the cap of Monomakh
        return path("M-38 -284 Q-40 -340 0 -352 Q40 -340 38 -284 Z", GOLD) + path("M-40 -284 Q0 -300 40 -284 L36 -270 Q0 -284 -36 -270 Z", "#5a3a28") + path("M0 -352 V-380 M-12 -368 H12", "none", GOLD, 6) + circ(0, -318, 7, CRIM)
    if kind == "shapka":      # a plain fur cap
        return path("M-38 -278 Q-38 -330 0 -332 Q38 -330 38 -278 Q0 -290 -38 -278 Z", c) + path("M-40 -280 Q0 -294 40 -280", "none", "#d8d0c0", 10)
    if kind == "kokoshnik":
        return path("M-40 -282 Q-46 -340 0 -342 Q46 -340 40 -282 Q0 -294 -40 -282 Z", c) + "".join(circ(x, -306, 4, "#f6e8b8") for x in (-24, -8, 8, 24))
    if kind == "polish":      # a Polish cap with a feather
        return path("M-38 -280 Q-40 -326 0 -322 Q40 -326 38 -280 Q0 -292 -38 -280 Z", c) + path("M10 -318 Q50 -380 92 -352 Q56 -354 30 -312 Z", "#f0ece0")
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



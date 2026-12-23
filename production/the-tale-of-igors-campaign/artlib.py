"""Shared drawing helpers: copied from the art of The Song of the Merchant Kalashnikov and Mtsyri, with a few additions."""
import math, os, random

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
    if kind == "helm":       # the pointed helmet of Rus
        return (path("M-38 -280 Q-36 -332 0 -372 Q36 -332 38 -280 Z", "#b9c0cf") + path("M0 -370 V-396", "none", "#b9c0cf", 7) +
                path("M-40 -281 Q0 -296 40 -281", "none", GOLD, 10) + path("M0 -292 V-250", "none", "#8f98ac", 7))
    if kind == "tricorn":
        return path("M-62 -288 Q-30 -300 -34 -322 Q0 -346 34 -322 Q30 -300 62 -288 Q0 -274 -62 -288 Z", BLACK) + path("M-60 -288 Q0 -274 60 -288", "none", c, 6)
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


def poly(pts, f, op=1):
    return path("M" + " L".join(f"{x:.0f} {y:.0f}" for x, y in pts) + " Z", f, None, 0, op)


def range_(seed, base, top, col, n=7, snow=True, x0=-100, x1=1700, w=1600):
    r = R(seed)
    step = (x1 - x0) / n
    peaks = [(x0 + step * (i + .5) + r.uniform(-.2, .2) * step, base - top * r.uniform(.55, 1)) for i in range(n)]
    pts = [(x0, base)]
    for i, (px, py) in enumerate(peaks):
        pts.append((px, py))
        if i < n - 1:
            nx, ny = peaks[i + 1]
            pts.append(((px + nx) / 2, base - (base - max(py, ny)) * .45))
    pts += [(x1, base), (x1, 1000), (x0, 1000)]
    b = poly(pts, col)
    if snow:
        for px, py in peaks:
            h = (base - py) * .3
            b += poly([(px, py), (px + h * .72, py + h), (px + h * .34, py + h * .76), (px + h * .06, py + h * 1.08), (px - h * .3, py + h * .78), (px - h * .7, py + h)], SNOW)
    return b


def ground(y, col, seed=1):
    r = R(seed)
    return path(f"M0 {y} Q{400+r.uniform(-90,90):.0f} {y-50} 800 {y+r.uniform(-15,15):.0f} T1600 {y-14} V900 H0 Z", col)


def leafy(x, y, s=1.0, c1="#2f5a3c", c2="#3f7348"):
    g = rect(-13, -120, 26, 120, "#4a3226", 8)
    g += "".join(circ(a, b, r, c) for a, b, r, c in ((-52, -150, 62, c1), (52, -150, 62, c1), (0, -215, 72, c1), (-18, -170, 58, c2), (30, -195, 45, c2)))
    return at(x, y, s, g)


def cypress(x, y, s=1.0, col="#26493a"):
    return at(x, y, s, path("M0 -270 Q46 -170 36 -40 Q20 -6 0 -6 Q-20 -6 -36 -40 Q-46 -170 0 -270 Z", col) + rect(-6, -10, 12, 18, "#3a2a20"))


def forest(seed, y, n, c1, c2, s=1.0):
    r = R(seed)
    return "".join(leafy(i * 1700 / n - 40 + r.uniform(-30, 30), y + r.uniform(-18, 18), s * r.uniform(.8, 1.25), c1, c2) for i in range(n + 1))


def grass(seed, y, n, col, h=70, x0=0, x1=1600):
    r = R(seed)
    out = ""
    for _ in range(n):
        x, yy, hh = r.uniform(x0, x1), y + r.uniform(-14, 30), h * r.uniform(.5, 1.2)
        out += path(f"M{x:.0f} {yy:.0f} q{r.uniform(-14,4):.0f} {-hh*.6:.0f} {r.uniform(-24,24):.0f} {-hh:.0f}", "none", col, 6)
    return out


def flowers(seed, y, n, x0=0, x1=1600, dy=120):
    r = R(seed)
    out = ""
    for _ in range(n):
        x, yy, c = r.uniform(x0, x1), y + r.uniform(0, dy), r.choice(("#f2d16b", "#e77f86", "#f4f0e4", "#8f9ee0"))
        out += "".join(circ(x + 9 * math.cos(a * 1.256), yy + 9 * math.sin(a * 1.256), 7, c) for a in range(5)) + circ(x, yy, 6, "#c9822c")
    return out


def stars(seed, n, h=420):
    r = R(seed)
    return "".join(circ(r.uniform(0, 1600), r.uniform(0, h), round(r.uniform(1.4, 3.4), 1), "#fff6d8", .85) for _ in range(n))


def moon(x, y, r=62):
    return glow(x, y, r * 3.2, .2, "#cfe0ff") + circ(x, y, r, "#f3efd8") + circ(x - r * .3, y - r * .2, r // 5, "#dcd8c0") + circ(x + r * .25, y + r * .3, r // 7, "#dcd8c0")


def cloud(x, y, s=1.0, col="#fff", op=.9):
    return at(x, y, s, f'<g opacity="{op}">' + circ(0, 0, 46, col) + circ(48, 8, 34, col) + circ(-52, 10, 32, col) + rect(-70, 12, 140, 30, col, 15) + "</g>")




def rider(x, y, s=1.0, hcol="#4a2e22", mane="#1c120e", flip=1, **kw):
    """A horseman: the horse, then the upper half of a person in the saddle and the near leg."""
    kw.setdefault("arms", ((-20, -130), (80, -135)))
    man = person(0, 0, 1, **kw)
    cid = "cut%d" % (abs(hash((x, y, s, flip))) % 10**8)
    g = f'<clipPath id="{cid}"><rect x="-220" y="-480" width="440" height="372"/></clipPath><g transform="translate(-6 -92)"><g clip-path="url(#{cid})">{man}</g></g>'
    g += path("M-10 -205 Q34 -180 34 -130 L26 -92", "none", kw.get("coat", BLUE), 30) + path("M24 -96 L48 -82", "none", INK, 20)
    return horse(x, y, s, hcol, mane, flip) + at(x, y, s, g, flip)


def spear(x, y, h=330, tip="#c9cfdc", pennon=None, lean=0):
    g = path(f"M{x} {y} L{x+lean} {y-h}", "none", "#5a3a24", 7) + path(f"M{x+lean-10} {y-h} L{x+lean} {y-h-36} L{x+lean+10} {y-h} Z", tip)
    if pennon:
        g += path(f"M{x+lean} {y-h+4} l96 16 l-96 26 Z", pennon)
    return g


def shield(x, y, s=1.0, col=CRIM):
    """The long red shield of Rus."""
    return at(x, y, s, path("M-44 -150 Q0 -176 44 -150 Q48 -60 0 14 Q-48 -60 -44 -150 Z", col, GOLD, 7) + circ(0, -100, 13, GOLD))


def poplar(x, y, h=420, col="#1f3b34"):
    return rect(x - 7, y - h * .14, 14, h * .14, DWOOD) + path(f"M{x} {y-h} Q{x+h*.14} {y-h*.6} {x+h*.1} {y-h*.2} Q{x} {y-h*.05} {x-h*.1} {y-h*.2} Q{x-h*.14} {y-h*.6} {x} {y-h} Z", col)


def bird(x, y, s=1.0, col="#f4f2ea", rot=0):
    return at(x, y, s, path("M-70 -6 Q-34 -54 -4 -6 Q30 -56 72 -20 Q40 -22 14 6 Q0 16 -14 6 Q-36 -12 -70 -6 Z", col), 1, rot)


def smoke(x, y, s=1.0, col="#d9d6d2", op=.8):
    return at(x, y, s, "".join(circ(a, b, r, col, op) for a, b, r in ((0, 0, 60), (58, -18, 46), (-56, 8, 42), (20, -46, 40), (100, 6, 32))))


def cannon(x, y, s=1.0, flip=1):
    g = path("M-70 -70 L96 -108 L104 -80 L-60 -34 Z", "#2b2b33") + circ(-30, -36, 40, "#6a4630") + circ(-30, -36, 24, "#3a2616") + circ(-30, -36, 8, GOLD)
    return at(x, y, s, g, flip)

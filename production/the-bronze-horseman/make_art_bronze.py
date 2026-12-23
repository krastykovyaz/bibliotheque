#!/usr/bin/env python3
"""Illustrations and covers for The Bronze Horseman: flat engraving-like storybook style, old Petersburg: slate water, granite,
pale gold spires, the green-black bronze of the monument. The flood and the death are shown with restraint: no bodies.
Run in this folder:  python3 make_art_bronze.py"""
import math, os, random

REG = {}     # name -> (function, alt text, camera focus points, effect)
SKIN, INK, GOLD, WHITE = "#e3bc99", "#171b26", "#d9ab4a", "#eef1f6"
BRONZE, BRONZE_D, BRONZE_L = "#2f4a42", "#1c2f2b", "#6f9a86"
GRANITE, GRANITE_D, GRANITE_L = "#8d7a78", "#665559", "#b4a09a"
WOOD, DWOOD, MARBLE, MARBLE_D = "#6e4a34", "#3f2a22", "#ddd6cc", "#b3a99f"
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
    return f'<rect x="{x:.0f}" y="{y:.0f}" width="{w:.0f}" height="{h:.0f}" rx="{rx}" fill="{f}" opacity="{op}"/>'


def circ(x, y, r, f, op=1):
    return f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{r}" fill="{f}" opacity="{op}"/>'


def ell(x, y, rx, ry, f, op=1, rot=0):
    return f'<ellipse cx="{x:.0f}" cy="{y:.0f}" rx="{rx}" ry="{ry}" fill="{f}" opacity="{op}" transform="rotate({rot} {x:.0f} {y:.0f})"/>'


def path(d, f="none", stroke=None, sw=0, op=1):
    s = f' stroke="{stroke}" stroke-width="{sw}" stroke-linecap="round" stroke-linejoin="round"' if stroke else ""
    return f'<path d="{d}" fill="{f}" opacity="{op}"{s}/>'


def at(x, y, s, body, flip=1, rot=0):
    return f'<g transform="translate({x} {y}) rotate({rot}) scale({s*flip} {s})">{body}</g>'


def glow(x, y, r, a=.2, c="#fff1c0"):
    return circ(x, y, r, c, a * .35) + circ(x, y, r * .62, c, a * .5) + circ(x, y, r * .34, c, a)


def moon(x, y, r=56):
    return glow(x, y, r * 4.2, .3, "#dfe8ff") + circ(x, y, r, "#f2f0e2") + circ(x - r * .3, y - r * .2, r * .18, "#dcd9c8") + circ(x + r * .28, y + r * .26, r * .12, "#dcd9c8")


def rain(seed, n=260, op=.45, slant=-34):
    r = R(seed)
    return "".join(path(f"M{(x := r.uniform(0, 1750)):.0f} {(y := r.uniform(-40, 880)):.0f} l{slant} {r.uniform(52, 84):.0f}", "none", "#cfd8ea", 3, op) for _ in range(n))


def clouds(seed, col, n=7, y0=40, y1=300, op=.8):
    r = R(seed)
    out = ""
    for _ in range(n):
        x, y, w = r.uniform(-100, 1650), r.uniform(y0, y1), r.uniform(220, 460)
        out += "".join(ell(x + dx * w, y + r.uniform(-14, 14), w * .28, w * .09, col, op) for dx in (-.3, -.08, .14, .34))
    return out


def waves(y0, y1, c1, c2, foam=None, amp=26, seed=1):
    """Layers of water from y0 down to y1; with `foam`, white crests."""
    r = R(seed)
    out, n = "", max(3, int((y1 - y0) / 55))
    for i in range(n):
        y = y0 + (y1 - y0) * i / n
        x, d = -r.uniform(0, 200), ""
        crest = ""
        d = f"M{x:.0f} {y:.0f}"
        while x < 1700:
            w = r.uniform(150, 270)
            a = amp * r.uniform(.6, 1.3) * (.7 + i / n)
            d += f" Q{x+w*.55:.0f} {y-a:.0f} {x+w:.0f} {y:.0f}"
            if foam and r.random() < .65:
                crest += path(f"M{x+w*.3:.0f} {y-a*.42:.0f} Q{x+w*.56:.0f} {y-a*.8:.0f} {x+w*.78:.0f} {y-a*.3:.0f}", "none", foam, 7, .75)
            x += w
        out += path(d + f" V{y1+120:.0f} H-250 Z", c1 if i % 2 == 0 else c2) + crest
    return out


# ------------------------------------------------------------------ architecture
def building(x, y, w, h, wall, roof="#4d5a66", win="#33415e", lit=0, seed=1, columns=False):
    r = R(seed)
    g = rect(x, y - h, w, h, wall) + rect(x - 8, y - h - 16, w + 16, 18, roof) + rect(x - 4, y - h * .1, w + 8, h * .1, "#00000022")
    rows = max(1, int(h // 62))
    cols = max(2, int(w // 46))
    for j in range(rows):
        for i in range(cols):
            c = "#ffd37a" if r.random() < lit else win
            g += rect(x + 12 + i * (w - 24) / cols + 4, y - h + 18 + j * (h - 30) / rows, (w - 24) / cols - 14, (h - 30) / rows - 18, c, 3)
    if columns:
        g += path(f"M{x+w*.25} {y-h-16} L{x+w*.5} {y-h-70} L{x+w*.75} {y-h-16} Z", wall) + "".join(rect(x + w * .27 + i * w * .092, y - h, 12, h * .9, "#efe9dd") for i in range(6))
    return g


def admiralty(x, y, s=1.0, wall="#d8b878"):
    g = building(-170, 0, 340, 110, wall, "#7a6a50", seed=4) + rect(-62, -200, 124, 92, wall) + "".join(rect(-52 + i * 26, -196, 9, 84, "#f2ead8") for i in range(5))
    g += rect(-70, -214, 140, 16, "#efe6d0") + path("M-44 -214 Q-44 -276 0 -280 Q44 -276 44 -214 Z", GOLD) + rect(-17, -312, 34, 36, "#efe6d0")
    g += path("M-14 -312 L0 -520 L14 -312 Z", GOLD) + circ(0, -524, 9, GOLD) + path("M-16 -540 q16 -14 32 0 q-16 6 -32 0 Z M0 -532 V-548", GOLD, GOLD, 3)
    return at(x, y, s, g)


def fortress(x, y, s=1.0, wall="#c9b49c"):
    g = rect(-420, -66, 840, 66, "#8a6f6a") + path("M-420 -66 L-380 -86 H380 L420 -66 Z", "#9d827a")
    g += building(-150, -80, 300, 80, wall, seed=7) + rect(-40, -300, 80, 220, wall) + rect(-52, -312, 104, 16, "#efe6d0")
    g += rect(-28, -372, 56, 62, wall) + path("M-30 -372 Q0 -420 30 -372 Z", GOLD) + path("M-10 -398 L0 -610 L10 -398 Z", GOLD) + path("M0 -612 V-642 M-12 -630 H12", "none", GOLD, 6)
    return at(x, y, s, g)


def skyline(y, seed=5, lit=0.0, cols=("#b7a08c", "#9c8f96", "#c2ae90", "#8f8a9a"), x0=0, x1=1600, hmin=70, hmax=150):
    r = R(seed)
    x, g = x0, ""
    while x < x1:
        w, h = r.randint(130, 250), r.randint(hmin, hmax)
        g += building(x, y, w, h, r.choice(cols), lit=lit, seed=seed + x, columns=r.random() < .3)
        x += w + r.randint(4, 26)
    return g


def embankment(y, h=110):
    g = rect(0, y, 1600, h, GRANITE) + rect(0, y - 8, 1600, 20, GRANITE_L)
    g += "".join(path(f"M0 {y+k} H1600", "none", GRANITE_D, 3) for k in range(40, h, 34))
    return g + "".join(path(f"M{x + (k//34 % 2)*70} {y+k} v34", "none", GRANITE_D, 3) for k in range(6, h - 20, 34) for x in range(0, 1700, 140))


def railing(y, x0=0, x1=1600, h=90, col=INK):
    g = path(f"M{x0} {y-h} H{x1} M{x0} {y-8} H{x1}", "none", col, 8)
    for x in range(x0 + 12, x1, 38):
        g += path(f"M{x} {y-h} V{y}", "none", col, 6)
    for x in range(x0 + 12, x1 - 150, 190):
        g += path(f"M{x+19} {y-h*.5} q19 -26 38 0 q19 26 38 0 q19 -26 38 0", "none", col, 4) + rect(x - 12, y - h - 12, 24, h + 18, col, 4) + circ(x, y - h - 18, 10, col)
    return g


def bridge(y, x0=0, x1=1600, arches=5, col="#7d6a6c"):
    w = (x1 - x0) / arches
    d = f"M{x0} {y} H{x1} V{y+90} " + " ".join(f"H{x1-i*w-14} Q{x1-i*w-w/2:.0f} {y-4} {x1-(i+1)*w+14:.0f} {y+90}" for i in range(arches)) + f" H{x0} Z"
    return path(d, col) + path(f"M{x0} {y} H{x1}", "none", GRANITE_L, 10) + "".join(path(f"M{x} {y} v-34", "none", INK, 5) + circ(x, y - 40, 9, "#ffe29a") for x in range(int(x0) + 60, int(x1), 190))


def ship(x, y, s=1.0, flag="#a8352f", flag2=WHITE, hull="#4a3028", sails="#efe8d8"):
    g = path("M-170 -50 Q-150 20 -90 24 H110 Q170 8 196 -66 L120 -48 H-110 L-170 -76 Z", hull) + path("M-140 -24 H150", "none", GOLD, 6)
    for mx, mh in ((-70, 270), (40, 330)):
        g += path(f"M{mx} -48 V{-48-mh}", "none", DWOOD, 9)
        g += path(f"M{mx-66} {-mh+10} Q{mx+16} {-mh+44} {mx+64} {-mh+4} Q{mx+36} {-mh+66} {mx+68} {-mh+112} Q{mx} {-mh+88} {mx-70} {-mh+110} Q{mx-40} {-mh+60} {mx-66} {-mh+10} Z", sails)
        g += path(f"M{mx-80} {-mh+130} Q{mx} {-mh+162} {mx+78} {-mh+126} Q{mx+48} {-mh+196} {mx+84} {-mh+236} Q{mx} {-mh+214} {mx-84} {-mh+238} Q{mx-50} {-mh+182} {mx-80} {-mh+130} Z", sails)
        g += path(f"M{mx} {-48-mh} h56 l-14 14 l14 14 h-56 Z", flag) + path(f"M{mx} {-34-mh} h44", "none", flag2, 8)
    return at(x, y, s, g)


def boat(x, y, s=1.0, col=WOOD, rot=0):
    return at(x, y, s, path("M-130 -34 Q-96 26 -30 28 H66 Q112 18 140 -44 Q60 -14 -130 -34 Z", col) + path("M-118 -28 Q10 -6 128 -36", "none", "#a8774c", 8), 1, rot)


def hut(x, y, s=1.0, wall="#3a2c28", lit=False):
    g = "".join(rect(-84, -110 + i * 28, 168, 26, wall, 11) for i in range(4)) + path("M-112 -104 L0 -196 L112 -104 Z", "#2a2220")
    return at(x, y, s, g + rect(-20, -82, 40, 38, "#ffc766" if lit else "#17141a"))


def house(x, y, s=1.0, wall="#8a7a6c", roof="#5a4640", lit=True):
    g = rect(-120, -150, 240, 150, wall) + path("M-146 -146 L0 -250 L146 -146 Z", roof) + rect(60, -246, 30, 66, "#6a5048")
    w = "#ffd37a" if lit else "#33304a"
    g += "".join(rect(a, -112, 52, 58, w) + path(f"M{a+26} -112 v58 M{a} -83 h52", "none", WHITE, 5) for a in (-92, 40))
    return at(x, y, s, g + rect(-22, -96, 44, 96, DWOOD))


def willow(x, y, s=1.0, leaf="#6f8a5a", seed=3, op=.95):
    r = R(seed)
    g = path("M-16 0 Q-4 -110 -30 -190 M2 -120 Q30 -180 70 -214 M-14 -150 Q-60 -200 -96 -196", "none", "#4a362a", 22)
    for _ in range(46):
        a, b = r.uniform(-150, 150), r.uniform(-270, -180)
        g += path(f"M{a:.0f} {b:.0f} q{r.uniform(-30,30):.0f} {r.uniform(30,70):.0f} {r.uniform(-18,18):.0f} {r.uniform(80,170):.0f}", "none", leaf, r.randint(5, 9), op)
    return at(x, y, s, g)


def fence(x0, x1, y, h=100, col="#7a6a5a"):
    return "".join(path(f"M{x} {y} V{y-h} l13 -15 l13 15 V{y} Z", col) for x in range(x0, x1, 34)) + rect(x0, y - h * .66, x1 - x0, 11, "#5a4a40")


def forest(y, col, seed=2, h=170, x0=0, x1=1600):
    r = R(seed)
    g = ""
    for x in range(x0, x1 + 40, 46):
        k = h * r.uniform(.55, 1.25)
        g += path(f"M{x} {y-k:.0f} L{x+38} {y+6} L{x-38} {y+6} Z", col)
    return g


# ------------------------------------------------------------------ the monument: origin = where the hind hooves stand, about 640 high
def horseman(c=BRONZE, hi=BRONZE_L, dk=BRONZE_D, snake=True):
    g = ""
    # tail (the third support), far hind leg, far foreleg
    g += path("M-118 -190 C-210 -200 -236 -110 -190 -50 C-176 -28 -160 -8 -168 12 C-130 -20 -140 -60 -150 -90 C-162 -140 -130 -168 -96 -160 Z", dk)
    g += path("M-52 -150 C-6 -112 -14 -76 -52 -54 L-40 -6", "none", dk, 30)
    g += path("M88 -286 C150 -290 180 -270 176 -236 L206 -214", "none", dk, 28)
    # body
    g += path("M-128 -172 C-136 -236 -82 -262 -30 -272 C10 -280 34 -318 66 -352 C104 -392 138 -372 140 -330 C144 -276 100 -238 50 -208 C6 -182 -22 -134 -76 -128 C-112 -124 -126 -144 -128 -172 Z", c)
    # near hind leg
    g += path("M-84 -158 C-32 -140 -26 -104 -66 -72 C-80 -58 -70 -34 -58 -6", "none", c, 40) + path("M-80 -10 L-34 -10 L-26 10 L-82 10 Z", dk)
    # neck, head
    g += path("M52 -340 C70 -420 108 -466 160 -478 L182 -452 C148 -420 142 -384 140 -332 Z", c)
    g += path("M148 -476 C186 -500 214 -470 246 -418 C252 -400 232 -388 218 -398 C202 -420 188 -424 164 -428 C148 -440 142 -464 148 -476 Z", c)
    g += path("M156 -478 l-2 -34 l24 26 Z", c) + circ(188, -460, 6, hi) + circ(237, -406, 5, dk)
    g += path("M150 -482 C110 -482 72 -452 62 -404 C86 -420 96 -420 96 -404 C106 -432 130 -442 150 -440 C132 -454 138 -470 160 -474 Z", dk)
    # near foreleg, raised and bent
    g += path("M104 -290 C176 -318 230 -300 222 -264 C220 -248 238 -240 252 -228", "none", c, 32) + path("M240 -240 L272 -220 L256 -198 L230 -220 Z", dk)
    # saddle cloth (a bear skin)
    g += path("M-72 -262 C-34 -296 22 -308 56 -326 C74 -300 68 -270 42 -238 L26 -196 L8 -230 L-20 -206 L-34 -236 L-70 -222 Z", dk)
    # rider: leg
    g += path("M-24 -300 C24 -296 52 -276 56 -240 L50 -166", "none", c, 34) + path("M36 -176 L82 -160 L80 -144 L36 -154 Z", dk)
    # cloak flowing back
    g += path("M-14 -442 C-62 -428 -96 -380 -118 -322 C-140 -300 -168 -292 -190 -296 C-166 -262 -118 -258 -84 -280 C-58 -300 -36 -316 -2 -318 Z", dk)
    # torso, head with laurel
    g += path("M-46 -296 C-52 -360 -36 -424 -6 -444 C28 -452 50 -432 48 -404 C44 -370 34 -330 30 -296 Z", c)
    g += circ(18, -478, 31, c) + path("M-10 -486 Q8 -520 46 -498", "none", hi, 8) + path("M44 -480 l10 10 l-9 4", "none", c, 8) + circ(32, -480, 4, dk)
    # rein arm, and the right arm stretched far out over the water
    g += path("M-4 -418 C22 -380 56 -364 100 -372", "none", dk, 20) + path("M100 -372 Q150 -390 178 -432", "none", dk, 5)
    g += path("M24 -428 C78 -432 130 -452 204 -466", "none", c, 27) + path("M204 -466 l34 -10 M204 -464 l36 2 M204 -460 l30 10", "none", c, 9)
    # highlights
    g += path("M-110 -214 C-90 -250 -48 -258 -20 -262 M96 -372 C116 -420 134 -442 158 -458 M-10 -428 C-22 -394 -30 -358 -30 -326 M52 -438 C100 -446 140 -460 196 -474", "none", hi, 7, .8)
    if snake:
        g += path("M-250 0 C-200 -26 -170 24 -120 4 C-86 -10 -64 -14 -36 -2 C-14 6 4 -8 8 -30", "none", dk, 17) + circ(9, -34, 12, dk)
    return g


def rock(y_ground):
    """The Thunder Stone, drawn for a horse whose hind hooves stand at (0,0); y_ground = depth of the stone below the hooves."""
    h = y_ground
    g = path(f"M-420 {h} L-330 {h*.62} L-286 {h*.64} L-214 {h*.28} L-170 {h*.3} L-92 6 L40 -6 L96 18 L142 {h*.18} L128 {h*.46} L200 {h*.56} L236 {h} Z", GRANITE)
    g += path(f"M-92 6 L40 -6 L22 {h*.4} L-70 {h*.6} L-150 {h} H-420 L-330 {h*.62} L-286 {h*.64} L-214 {h*.28} L-170 {h*.3} Z", GRANITE_D, None, 0, .75)
    return g + path(f"M-90 12 L40 0 L92 22 M-212 {h*.3} L-170 {h*.34}", "none", GRANITE_L, 8)


def monument(x, y, s=1.0, depth=230, flip=1, c=BRONZE, hi=BRONZE_L, dk=BRONZE_D):
    """x,y: the hind hooves."""
    return at(x, y, s, rock(depth) + horseman(c, hi, dk), flip)


# ------------------------------------------------------------------ people (feet at 0,0; about 300 high)
def man(x, y, s=1.0, coat="#41506e", trim="#8a96b0", cap=None, capc="#2c3048", hair="#6a4428", arms=((-66, -104), (66, -104)), flip=1, mood="calm",
        rot=0, tilt=0, ragged=False, beard=None):
    (lx, ly), (rx, ry) = arms
    g = path("M-30 -66 L-34 0 L-8 0 L-6 -66 Z M6 -66 L8 0 L34 0 L30 -66 Z", INK)
    hem = "M-44 -222 Q0 -244 44 -222 L62 -52 L40 -66 L22 -46 L4 -64 L-20 -44 L-40 -66 L-62 -50 Z" if ragged else "M-44 -222 Q0 -244 44 -222 L62 -52 Q0 -38 -62 -52 Z"
    g += path(hem, coat) + path("M-14 -228 L0 -176 L14 -228 Z", "#d8d4cc") + path("M0 -174 V-56", "none", trim, 5) + "".join(circ(10, yy, 5, trim) for yy in (-162, -136, -110))
    for sx, hx, hy in ((-34, lx, ly), (34, rx, ry)):
        g += path(f"M{sx} -204 Q{(sx+hx)/2 + (18 if hx > sx else -18)} {(-204+hy)/2 + 16} {hx} {hy}", "none", coat, 27) + circ(hx, hy, 13, SKIN)
    if ragged:
        g += path("M-30 -120 l18 8 l-10 14 Z M20 -90 l16 6 l-12 12 Z", "#20263a")
    h = circ(0, -260, 32, "#dcc3ae" if mood == "pale" else SKIN)
    h += path("M-33 -258 Q-40 -300 0 -298 Q40 -300 33 -258 Q24 -284 0 -280 Q-24 -284 -33 -258 Z", hair)
    if mood == "closed":
        h += path("M-18 -260 q7 6 14 0 M4 -260 q7 6 14 0", "none", INK, 4)
    else:
        h += circ(-11, -260, 4.5 if mood != "wild" else 6.5, INK) + circ(11, -260, 4.5 if mood != "wild" else 6.5, INK)
    h += path({"angry": "M-23 -278 L-5 -270 M23 -278 L5 -270", "sad": "M-21 -270 L-6 -277 M21 -270 L6 -277", "pale": "M-21 -270 L-6 -277 M21 -270 L6 -277",
               "wild": "M-22 -280 L-6 -276 M22 -280 L6 -276"}.get(mood, "M-19 -272 H-6 M6 -272 H19"), "none", "#3a2418", 4.5)
    h += path({"wild": "M-8 -240 Q0 -230 8 -240 Z", "calm": "M-8 -241 Q0 -236 8 -241"}.get(mood, "M-8 -238 Q0 -243 8 -238"), "none", "#7a3a34", 4)
    if beard:
        h += path("M-30 -252 Q-32 -208 0 -198 Q32 -208 30 -252 Q16 -234 0 -238 Q-16 -234 -30 -252 Z", beard)
    if cap == "peak":
        h += path("M-34 -282 Q-36 -318 4 -318 Q40 -314 34 -282 Z", capc) + path("M-34 -284 H34 L52 -274 L28 -272 Z", INK)
    elif cap == "tall":
        h += rect(-28, -352, 56, 70, capc, 6) + rect(-44, -290, 88, 12, capc, 6)
    g += f'<g transform="rotate({tilt} 0 -228)">{h}</g>'
    return at(x, y, s, g, flip, rot)


def woman(x, y, s=1.0, dress="#8a5a76", trim="#e8dcc0", hair="#7a4a26", arms=((-54, -116), (54, -116)), flip=1, shawl=None, old=False, mood="calm"):
    (lx, ly), (rx, ry) = arms
    g = path("M-26 -206 Q0 -220 26 -206 L76 0 Q0 16 -76 0 Z", dress) + path("M-72 -6 Q0 10 72 -6", "none", trim, 8) + path("M-30 -160 Q0 -148 30 -160", "none", trim, 7)
    for sx, hx, hy in ((-24, lx, ly), (24, rx, ry)):
        g += path(f"M{sx} -196 Q{(sx+hx)/2 + (16 if hx > sx else -16)} {(-196+hy)/2 + 16} {hx} {hy}", "none", dress, 22) + circ(hx, hy, 11, SKIN)
    if shawl:
        g += path("M-40 -206 Q0 -222 40 -206 L10 -146 L0 -134 L-10 -146 Z", shawl)
    g += circ(0, -246, 31, "#ecc7a4") + path("M-32 -244 Q-40 -288 0 -284 Q40 -288 32 -244 Q22 -274 0 -268 Q-22 -274 -32 -244 Z", "#c9c5c8" if old else hair)
    if old:
        g += path("M-36 -226 Q-48 -292 0 -292 Q48 -292 36 -226 Q30 -270 0 -272 Q-30 -270 -36 -226 Z", "#d8d0c4")
    else:
        g += circ(0, -286, 16, hair)
    g += circ(-11, -246, 4, INK) + circ(11, -246, 4, INK) + path("M-8 -230 Q0 -224 8 -230", "none", "#a84a42", 4)
    return at(x, y, s, g, flip)


def peter(x, y, s=1.0):
    """Peter on the shore, seen from behind: tall, in a long green coat, a tricorn, a cane."""
    g = path("M-34 -150 L-44 0 L-16 0 L-4 -150 Z M4 -150 L16 0 L46 0 L34 -150 Z", INK)
    g += path("M-62 -330 Q0 -356 62 -330 L92 -92 Q40 -72 14 -104 L0 -150 L-12 -104 Q-46 -72 -96 -92 Z", "#2f4a40")
    g += path("M0 -330 V-160", "none", "#1d3028", 5) + path("M-40 -214 H40", "none", "#8a6a3a", 14)
    g += path("M-56 -318 Q-92 -250 -76 -186", "none", "#2f4a40", 30) + circ(-76, -178, 14, SKIN)
    g += path("M56 -318 Q104 -262 122 -228", "none", "#2f4a40", 30) + circ(126, -224, 15, SKIN) + path("M128 -232 L156 0", "none", "#7a5030", 11) + circ(126, -240, 12, GOLD)
    g += path("M-34 -338 h68 v-40 h-68 Z", "#2a1c18") + circ(0, -380, 36, "#2a1c18") + path("M-80 -392 Q0 -454 80 -392 Q40 -400 0 -386 Q-40 -400 -80 -392 Z", INK)
    return at(x, y, s, g)


def lion(x, y, s=1.0, flip=1):
    """A marble guard lion lying on a plinth, one paw raised on a ball; origin = middle of the plinth top."""
    g = rect(-230, 0, 460, 46, GRANITE_L, 6) + rect(-212, 46, 424, 90, GRANITE) + rect(-230, 130, 460, 30, GRANITE_D)
    g += path("M-190 -4 C-210 -90 -150 -150 -70 -146 C-10 -144 40 -150 80 -170 L130 -40 L120 -4 Z", MARBLE)
    g += path("M-196 -20 C-244 -20 -250 -70 -214 -84", "none", MARBLE, 20) + circ(-214, -86, 18, MARBLE_D)
    g += ell(-130, -58, 68, 56, MARBLE) + path("M-176 -30 Q-140 -112 -76 -60 Q-70 -20 -96 -4", "none", MARBLE_D, 8) + path("M-150 -8 H-60", "none", MARBLE, 26)
    g += path("M96 -108 L104 -14 L160 -12", "none", MARBLE, 34) + circ(204, -34, 32, MARBLE_D)
    g += path("M112 -130 C160 -128 190 -104 200 -68", "none", MARBLE, 30) + circ(202, -66, 20, MARBLE)
    r = R(8)
    g += "".join(circ(108 + 62 * math.cos(a) + r.uniform(-6, 6), -188 + 72 * math.sin(a), 26, MARBLE_D if i % 2 else MARBLE) for i, a in enumerate([k * math.pi / 9 for k in range(18)]))
    g += circ(110, -190, 66, MARBLE) + ell(132, -186, 48, 52, MARBLE) + circ(112, -246, 15, MARBLE_D) + circ(168, -240, 13, MARBLE_D)
    g += path("M112 -208 l22 6 M150 -202 l20 -6", "none", "#6a6460", 7) + ell(160, -164, 30, 22, "#ece7df") + path("M150 -174 h24 l-12 14 Z", "#6a6460") + path("M162 -160 v10 q-12 10 -26 4 M162 -150 q12 10 24 2", "none", "#6a6460", 5)
    return at(x, y, s, g, flip)


def candle(x, y, h=60):
    return glow(x, y - h - 18, 150, .3, "#ffcf70") + rect(x - 7, y - h, 14, h, "#f1e6c8") + path(f"M{x} {y-h-34} q-13 22 0 31 q13 -9 0 -31", "#ffd25a") + rect(x - 20, y - 4, 40, 9, "#a8863a", 3)


def window(x, y, w=220, h=270, sky="#1d2948", frame="#6a4c38", drops=True, seed=3):
    g = rect(x - 18, y - 18, w + 36, h + 36, frame, 6) + rect(x, y, w, h, sky)
    if drops:
        r = R(seed)
        g += "".join(path(f"M{x+r.uniform(18, w-6):.0f} {y+r.uniform(6, h-30):.0f} l-10 24", "none", "#c8d6f0", 3, .6) for _ in range(46))
    return g + path(f"M{x+w/2} {y} V{y+h} M{x} {y+h*.42} H{x+w}", "none", frame, 9) + rect(x - 30, y + h + 16, w + 60, 18, "#8a664a")


# ------------------------------------------------------------------ scenes
@art("1_shore", "Peter stands on a desolate shore of the Neva, his back to us, looking far over the broad river, a lone skiff and a few black huts", [[0.3, 0.55], [0.68, 0.68], [0.82, 0.48]], "")
def s_shore():
    b = glow(1050, 430, 520, .35, "#f4dcae") + clouds(1, "#8f98ac", 8, 50, 300)
    b += forest(500, "#4a5a60", 3, 110) + rect(0, 495, 1600, 405, "#77869a") + waves(530, 900, "#6c7d92", "#7b8a9e", None, 10, 4)
    b += path("M900 530 h330 M940 560 h250 M1000 592 h140", "none", "#f2dfb8", 7, .7)
    b += boat(1100, 650, .9, "#3a2c28") + path("M1076 640 l-4 -60", "none", INK, 12) + circ(1070, 568, 16, INK) + path("M1060 610 L1180 668", "none", DWOOD, 7)
    b += path("M1180 900 Q1230 700 1380 640 T1600 560 V900 Z", "#4c523e") + forest(620, "#2e3a38", 9, 190, 1380, 1600)
    b += hut(1370, 740, .9) + hut(1520, 810, 1.0, "#33271f")
    b += path("M0 700 Q260 640 520 710 T900 900 H0 Z", "#555844") + path("M0 790 Q300 750 640 900 H0 Z", "#3f4436")
    r = R(12)
    b += "".join(path(f"M{(x := r.uniform(20, 760)):.0f} {(y := r.uniform(760, 890)):.0f} q{r.uniform(-10,10):.0f} -30 {r.uniform(-18,18):.0f} -52", "none", "#8a8a5a", 5) for _ in range(90))
    b += peter(440, 810, 1.25)
    return svg(b, "#5a6684", "#e8d6b4")


@art("2_window", "Over the open sea ships under many flags sail toward a new city rising from the marsh at dawn", [[0.32, 0.5], [0.72, 0.55], [0.5, 0.25]], "")
def s_window():
    b = glow(800, 470, 640, .55, "#ffe0a0") + circ(800, 500, 96, "#fff0c4") + clouds(2, "#f4c8a8", 6, 60, 260, .75)
    b += path("M0 505 H1600 V520 H0 Z", "#5a6a86")
    b += at(800, 508, .62, fortress(0, 0, 1.0, "#a88a88") + skyline(0, 8, 0, ("#a89098", "#bca08c"), -760, -300, 50, 110) + skyline(0, 9, 0, ("#a89098", "#bca08c"), 320, 760, 50, 110), )
    b += rect(0, 515, 1600, 385, "#5f7596") + waves(545, 900, "#546a8c", "#62789a", "#e8e0d0", 14, 5)
    b += path("M720 540 h170 M690 590 h230 M730 650 h150 M680 720 h250", "none", "#ffe6ae", 8, .75)
    b += ship(300, 770, 1.35, "#2f5aa0", "#f2cc48") + ship(1250, 740, 1.2, "#a8352f", WHITE) + ship(1010, 600, .52, WHITE, "#2f5aa0") + ship(560, 590, .46, "#a8352f", "#2f5aa0")
    return svg(b, "#38507e", "#f2b88a")


@art("3_city", "A hundred years later: palaces, bridges and gardens crowd the granite banks of the Neva, with the golden spire and many ships", [[0.3, 0.4], [0.7, 0.5], [0.5, 0.72]], "")
def s_city():
    b = glow(1200, 200, 420, .35, "#fff2cc") + clouds(4, "#ffffff", 6, 40, 230, .6)
    b += skyline(470, 21, 0, ("#e2c58c", "#d8a89a", "#cfd0c0", "#e8d8b0"), 0, 520, 80, 150) + admiralty(700, 470, 1.0) + skyline(470, 33, 0, ("#e2c58c", "#d8a89a", "#cfd0c0", "#e8d8b0"), 890, 1600, 80, 150)
    b += "".join(circ(x, 462, r, "#3f6a4c") for x, r in zip(range(40, 1600, 92), [30, 22, 36, 26] * 6) if not 520 < x < 880)
    b += embankment(462, 70) + rect(0, 530, 1600, 370, "#5c7ea6") + waves(560, 900, "#53769e", "#6388ae", "#e4ecf4", 10, 6)
    b += bridge(556, 0, 620, 4) + ship(1010, 700, 1.0) + ship(1390, 660, .78, "#2f5aa0", "#f2cc48") + boat(600, 760, .8) + ship(240, 800, .8, "#3a7a4a", WHITE)
    return svg(b, "#6f94c8", "#f4dcc0")


@art("4_white_night", "In the white night a poet writes at his open window without a lamp, and the Admiralty needle shines over the sleeping streets", [[0.24, 0.55], [0.68, 0.3], [0.7, 0.65]], "")
def s_night():
    b = glow(1180, 430, 560, .4, "#ffd8b0") + clouds(6, "#b8b4d4", 5, 60, 240, .6)
    b += skyline(640, 51, 0, ("#8d8aa8", "#9a90a4", "#7f84a2"), 400, 900, 100, 170) + admiralty(1120, 640, 1.05, "#a89ab0") + skyline(640, 57, 0, ("#8d8aa8", "#9a90a4"), 1310, 1600, 90, 160)
    b += rect(0, 640, 1600, 260, "#7c86ac") + waves(668, 900, "#737ea6", "#848eb4", None, 7, 7) + path("M1070 680 h110 M1096 720 h60 M1084 764 h84", "none", "#ffe3a8", 7, .8)
    # the room: a window frame around the left side
    b += path("M0 0 H600 V900 H0 Z M70 70 V690 H560 V70 Z", "#33283a").replace('fill="#33283a"', 'fill="#33283a" fill-rule="evenodd"')
    b += rect(54, 54, 522, 16, "#5a4658") + rect(54, 690, 522, 26, "#5a4658") + path("M70 70 Q190 220 96 690 L70 690 Z", "#8a4a56") + path("M560 70 Q470 240 540 690 L560 690 Z", "#8a4a56")
    b += man(270, 862, 1.5, "#3d4560", "#9aa0b8", None, hair="#33201a", arms=((10, -100), (104, -120)), tilt=10)
    b += rect(230, 704, 420, 30, WOOD, 4) + rect(600, 730, 24, 170, DWOOD) + rect(248, 730, 24, 170, DWOOD) + path("M350 702 l150 -8 l22 10 l-162 8 Z", "#f2ecdc") + path("M430 690 q34 -60 78 -84 q-14 44 -62 90", WHITE)
    b += rect(560, 674, 34, 30, "#26304a", 6)
    return svg(b, "#8f98c4", "#f2cdbc")


@art("5_parade", "On the Field of Mars the infantry and horsemen stand in even ranks with brass caps and bullet-torn banners, the fortress smoking far off", [[0.35, 0.6], [0.7, 0.35], [0.8, 0.7]], "snow")
def s_parade():
    b = clouds(8, "#e8ecf4", 7, 40, 240, .7) + fortress(1240, 480, .8, "#c8bcb4") + "".join(circ(x, y, r, "#f4f2ee", .85) for x, y, r in ((960, 420, 44), (1010, 398, 52), (1070, 424, 36), (1500, 430, 40), (1540, 404, 30)))
    b += skyline(500, 61, 0, ("#e0c48c", "#d4b0a0"), 0, 760, 80, 130) + path("M0 495 Q800 470 1600 500 V900 H0 Z", "#e6ecf4")

    def soldier(x, y, s, gun=True):
        g = path("M-22 -90 L-26 0 L-6 0 L-4 -90 Z M4 -90 L6 0 L26 0 L22 -90 Z", WHITE) + path("M-34 -200 H34 L30 -90 H-30 Z", "#2f5440") + path("M-30 -196 L28 -104 M30 -196 L-28 -104", "none", WHITE, 9)
        g += circ(0, -224, 24, SKIN) + path("M-26 -236 Q-24 -312 0 -318 Q24 -312 26 -236 Z", GOLD) + rect(-28, -244, 56, 12, "#a8352f") + circ(-8, -224, 3, INK) + circ(8, -224, 3, INK)
        if gun:
            g += path("M38 -60 L38 -292", "none", DWOOD, 8) + path("M38 -292 v-34", "none", "#aab2c4", 5)
        return at(x, y, s, g)

    def banner(x, y):
        g = path(f"M{x} {y} V{y-330}", "none", DWOOD, 11) + circ(x, y - 336, 12, GOLD)
        g += path(f"M{x} {y-326} H{x+170} L{x+150} {y-296} L{x+184} {y-262} L{x+140} {y-250} L{x+158} {y-214} L{x+96} {y-232} L{x+70} {y-206} L{x+46} {y-236} L{x} {y-220} Z", "#e8e0cc")
        g += path(f"M{x+4} {y-322} L{x+150} {y-232} M{x+160} {y-322} L{x+8} {y-230}", "none", "#a8352f", 14)
        return g + "".join(circ(x + dx, y + dy, 8, "#b8c4d8") for dx, dy in ((40, -290), (112, -272), (90, -304), (128, -240), (54, -256)))

    for row, (y, s, n) in enumerate(((620, .55, 20), (720, .75, 15), (850, 1.0, 10))):
        b += "".join(soldier(60 + i * (1000 / n) * 1.0 + row * 14, y, s) for i in range(n))
    b += banner(280, 700) + banner(700, 720)
    for x, y, s in ((1250, 760, 1.0), (1450, 840, 1.15)):
        h = "".join(path(d, "none", "#4a3028", 22) for d in ("M-80 -130 L-92 0", "M-40 -130 L-34 0", "M50 -130 L52 0", "M86 -140 L112 -62 L96 0"))
        h += ell(0, -146, 112, 52, "#4a3028") + path("M60 -170 Q96 -260 136 -276 L190 -236 Q192 -214 170 -216 L140 -230 Q122 -180 108 -130 Z", "#4a3028") + path("M-104 -160 q-66 10 -54 100 q20 -64 56 -62", INK)
        h += path("M-26 -160 L-6 -108 L26 -104", "none", WHITE, 20) + path("M-34 -250 H20 L16 -164 H-30 Z", "#8a2c2c") + circ(-6, -276, 24, SKIN) + path("M-32 -284 Q-30 -346 -6 -350 Q18 -346 20 -284 Z", GOLD) + path("M14 -240 L70 -320", "none", "#c8d0dc", 8)
        b += at(x, y, s, h)
    r = R(14)
    b += "".join(circ(r.uniform(0, 1600), r.uniform(0, 900), 4, WHITE, .9) for _ in range(70))
    return svg(b, "#7f9cc8", "#e8dcd4")


@art("6_garret", "On a November night young Yevgeny sits wakeful on his narrow bed in a poor room, while the rain beats on the window", [[0.35, 0.55], [0.72, 0.35], [0.7, 0.7]], "flicker")
def s_garret():
    b = rect(0, 0, 1600, 900, "#3a3440") + path("M0 0 H520 L0 330 Z", "#27222e") + rect(0, 700, 1600, 200, "#2e242a") + "".join(path(f"M{x} 700 L{(x-800)*1.4+800} 900", "none", "#201820", 4) for x in range(0, 1700, 180))
    b += window(980, 150, 300, 340, "#18233e", seed=6) + rect(1400, 130, 90, 190, "#4a3a34", 6) + path("M1430 170 q20 -30 40 0 l10 150 q-30 20 -60 0 Z", "#2f4a58")
    b += path("M1452 150 v-26", "none", "#8a6a4a", 6)
    b += rect(170, 640, 660, 60, "#8a7a74", 14) + rect(180, 610, 190, 50, "#e8e0d4", 24) + path("M420 640 Q620 590 830 640 L820 700 H430 Z", "#5a6a54") + rect(150, 500, 28, 290, DWOOD, 8) + rect(826, 570, 28, 220, DWOOD, 8) + rect(170, 698, 660, 24, DWOOD)
    b += man(500, 812, 1.38, "#cfc8bc", "#a89c8c", None, hair="#5a3a22", arms=((-24, -120), (36, -250)), mood="sad", tilt=12)
    b += rect(940, 660, 330, 26, WOOD, 4) + rect(962, 686, 20, 150, DWOOD) + rect(1228, 686, 20, 150, DWOOD) + candle(1100, 660, 66) + rect(990, 646, 66, 14, "#d8ccb0")
    b += rect(1370, 690, 120, 18, WOOD) + rect(1384, 706, 16, 130, DWOOD) + rect(1460, 706, 16, 130, DWOOD) + rect(1470, 560, 18, 140, DWOOD)
    return svg(b, "#000", "#000")


@art("7_dream", "Yevgeny's dream: a little house under a willow, Parasha at the gate, children at play and an old couple walking hand in hand", [[0.35, 0.6], [0.72, 0.6], [0.55, 0.25]], "leaves")
def s_dream():
    b = glow(800, 330, 640, .55, "#fff0c0") + clouds(9, "#fff4e0", 6, 50, 220, .8)
    b += path("M0 600 Q420 520 860 590 T1600 560 V900 H0 Z", "#a8bc7c") + path("M0 720 Q500 660 980 730 T1600 700 V900 H0 Z", "#8ea866")
    b += house(500, 660, 1.5, "#e8d4ac", "#a8584a") + willow(1040, 700, 1.35) + fence(740, 960, 740, 90, "#c8a880")
    b += woman(780, 800, 1.2, "#c86a76", "#fff0d8", "#8a5a2a", arms=((-60, -130), (46, -176)), shawl="#f4ead8")
    b += man(250, 830, 1.15, "#4a6a8a", "#c8d4e0", None, hair="#5a3a22", arms=((-60, -110), (80, -160)))
    b += man(440, 860, .6, "#8a6a3a", "#e8d4ac", None, hair="#c89048", arms=((-80, -230), (80, -230))) + woman(560, 862, .62, "#6a8ab0", WHITE, "#b97a3a", arms=((-70, -190), (60, -120)))
    b += man(1250, 840, 1.05, "#5a5a6a", "#a8a8b8", None, hair="#d8d4d0", beard="#e4e0d8", arms=((-54, -90), (58, -116)), tilt=5) + woman(1372, 842, 1.05, "#7a6a7a", "#d8ccc0", arms=((-60, -116), (40, -110)), old=True)
    b += "".join(circ(x, y, 90, "#fff6e0", .16) for x, y in ((40, 100), (1560, 120), (60, 860), (1550, 850), (800, -30)))
    return svg(b, "#a8bcdc", "#fbe2bc")


@art("8_surge", "At morning the people crowd the granite embankment to wonder at the spray while the swollen Neva rolls back from the gulf under a black sky", [[0.3, 0.7], [0.65, 0.5], [0.5, 0.2]], "")
def s_surge():
    b = clouds(10, "#2e3448", 11, 20, 260, .95) + fortress(1180, 420, .62, "#7a7484") + skyline(420, 71, 0, ("#6a6a80", "#767084"), 0, 760, 60, 100)
    b += rect(0, 415, 1600, 485, "#45586c") + waves(440, 800, "#3e5266", "#4c6276", "#dce6ee", 56, 8)
    b += "".join(circ(x, y, r, "#e6eef4", .8) for x, y, r in [(R(i).uniform(60, 1550), R(i + 99).uniform(620, 740), R(i + 5).randint(4, 13)) for i in range(90)])
    b += path("M880 700 Q960 520 1080 560 Q1020 580 1040 640 Q1100 600 1150 640 Q1060 660 1070 720 Z", "#dce6ee", None, 0, .85)
    b += embankment(750, 150)
    r = R(16)
    for i, x in enumerate(range(90, 760, 76)):
        y = 786 + r.randint(-6, 20)
        b += (woman(x, y, .62, r.choice(("#7a3a4a", "#3a5a6a", "#6a5a3a")), shawl="#d8d0c0") if i % 3 == 1 else man(x, y, .64, r.choice(("#33405a", "#4a3a34", "#2f4a40")), cap=r.choice(("peak", "tall", "peak")), arms=((-70, -130), (90, -230)) if i % 4 == 0 else ((-50, -104), (60, -110))))
    b += man(1370, 800, .7, "#4a3a34", cap="tall", arms=((-120, -230), (40, -110))) + man(1460, 806, .68, "#33405a", cap="peak")
    return svg(b + rain(18, 160, .35), "#4a526a", "#9a9aa8")


@art("9_flood", "The flood in the streets: waves break at the windows, boats ram the panes, and hawkers' trays, beams, roofs and a bridge float past", [[0.3, 0.5], [0.68, 0.65], [0.55, 0.8]], "")
def s_flood():
    b = clouds(11, "#262c40", 9, 0, 200, .95)
    b += building(-20, 700, 400, 380, "#a07a6c", seed=81, win="#222c46", columns=True) + building(420, 640, 300, 250, "#76788a", seed=83, columns=True) + building(1240, 720, 380, 400, "#a08c68", seed=85, columns=True)
    b += fortress(980, 520, .6, "#74707e")
    b += rect(0, 600, 1600, 300, "#3f5262") + waves(610, 900, "#384a5a", "#485c6c", "#d8e4ea", 46, 9)
    b += boat(330, 620, 1.25, "#5a3c2c", -24) + "".join(path(f"M{360+dx} {520+dy} l{ex} {ey}", "none", "#dce8f0", 6) for dx, dy, ex, ey in ((0, 0, -46, -30), (20, -6, 6, -54), (34, 8, 48, -26), (30, 36, 56, 8)))
    b += at(760, 720, 1.0, path("M-130 -20 L0 -150 L130 -20 Z", "#5a4640") + rect(-96, -22, 192, 40, "#7a6458"), 1, 9)
    b += "".join(at(x, y, 1, rect(-130, -14, 260, 28, WOOD, 12) + ell(130, 0, 8, 14, "#c89a6a"), 1, a) for x, y, a in ((1050, 760, -14), (520, 840, 8), (1380, 790, 21), (150, 810, -6)))
    b += at(980, 640, .9, rect(-80, -30, 160, 36, "#8a6a4a", 4) + path("M-80 -30 Q0 -66 80 -30 Z", "#a8a094") + "".join(circ(x, -34, 13, c) for x, c in ((-34, "#c86a34"), (6, "#d8a83a"), (40, "#a8443a"))), 1, 12)
    b += at(1240, 700, .8, path("M-150 0 Q0 -90 150 0", "none", GRANITE, 40) + "".join(path(f"M{x} {-46 + abs(x)*.28} v-52", "none", DWOOD, 9) for x in (-100, -40, 20, 80)) + path("M-100 -86 L80 -90", "none", DWOOD, 9), 1, -16)
    b += at(680, 850, 1, rect(-54, -36, 108, 60, "#6a4a30", 6) + path("M-54 -16 H54 M-54 8 H54", "none", "#3a2a1c", 6), 1, -10) + ell(1220, 860, 44, 52, "#8a5a34", 1, 70) + path("M1180 846 q40 -16 78 26", "none", "#4a3020", 7)
    return svg(b + rain(19, 240, .45), "#39415a", "#7c8090")


@art("10_balcony", "The late Tsar stands bowed and grave on the palace balcony, looking out over squares turned to lakes", [[0.3, 0.45], [0.72, 0.6], [0.6, 0.3]], "")
def s_balcony():
    b = clouds(12, "#343a50", 9, 20, 240, .9) + skyline(520, 91, 0, ("#6e6a80", "#7a7084"), 560, 1600, 60, 120) + fortress(1260, 520, .66, "#847a88")
    b += rect(560, 515, 1040, 385, "#4a5c6e") + waves(545, 900, "#43546a", "#506478", "#ccd8e2", 18, 10)
    b += boat(1050, 640, .5) + boat(1420, 760, .65, "#4a3428", 12) + path("M820 600 v-90 M800 530 h40", "none", INK, 10)
    b += rect(0, 0, 600, 900, "#a8905e") + "".join(rect(x, 0, 62, 760, "#e4dccc") + rect(x - 10, 80, 82, 24, "#d0c6b2") for x in (30, 488))
    b += path("M160 700 V250 Q290 120 420 250 V700 Z", "#2c2436") + path("M160 700 V250 Q290 120 420 250 V700", "none", "#e4dccc", 20) + glow(290, 400, 130, .3, "#ffcf70")
    b += rect(0, 756, 880, 40, "#d0c6b2") + rect(0, 796, 880, 104, "#8a744c")
    tsar = man(0, 0, 1.0, "#26324c", GOLD, None, hair="#a8845a", arms=((-52, -112), (92, -130)), mood="sad", tilt=8)
    tsar += rect(-62, -224, 36, 18, GOLD, 8) + rect(26, -224, 36, 18, GOLD, 8) + path("M-34 -206 L38 -128", "none", "#3f6aa8", 18)
    b += at(520, 776, 1.6, tsar)
    b += rect(0, 620, 880, 26, "#efe8da", 6) + "".join(path(f"M{x} 646 q-22 54 0 110 q22 -56 0 -110 Z", "#e4dccc") for x in range(30, 880, 62)) + rect(850, 600, 44, 160, "#d0c6b2", 6)
    return svg(b + rain(20, 150, .35), "#4a5068", "#a09aa4")


@art("11_lion", "Yevgeny sits astride a marble lion above the flood, hatless, arms crossed and deathly pale; far off the bronze rider turns his back on him", [[0.32, 0.45], [0.74, 0.35], [0.55, 0.75]], "")
def s_lion():
    b = clouds(13, "#242a40", 12, 0, 300, .95) + skyline(520, 101, 0, ("#5c5a74", "#686078"), 0, 1600, 40, 80)
    b += at(1250, 440, .52, rock(210) + horseman("#2c443e", "#628a78", "#192a28"))
    b += rect(0, 540, 1600, 360, "#3c5064") + waves(552, 900, "#364a5e", "#475e72", "#d4e0ea", 48, 11)
    b += lion(480, 700, 1.3)
    ev = man(0, 0, 1.0, "#39445e", "#8a94b0", None, hair="#5a3a22", arms=((40, -150), (-40, -156)), mood="pale")
    ev = ev.replace('d="M-30 -66 L-34 0 L-8 0 L-6 -66 Z M6 -66 L8 0 L34 0 L30 -66 Z"', 'd="M-6 -60 L-8 -30 Z"')
    b += at(438, 580, 1.2, ev) + path("M440 520 Q486 560 478 656", "none", "#39445e", 36) + ell(484, 668, 28, 17, INK)
    b += at(840, 350, 1.0, path("M-40 0 Q-30 -40 6 -38 Q38 -30 40 0 Z M-62 0 H62 L50 10 H-50 Z", INK), 1, 34) + path("M760 372 q-50 14 -88 44 M780 400 q-40 10 -70 34", "none", "#c8d4e4", 5, .7)
    b += waves(850, 900, "#2e4054", "#3a5064", "#dce8f0", 40, 12)
    return svg(b + rain(21, 230, .42, -52), "#333a56", "#7a7c92")


@art("12_ferry", "A ferryman rows Yevgeny in a small skiff across the dark, still heaving waves toward the far bank", [[0.42, 0.55], [0.8, 0.4], [0.2, 0.7]], "")
def s_ferry():
    b = clouds(14, "#4a5068", 9, 30, 260, .9) + glow(1250, 300, 360, .3, "#f0e0c0")
    b += path("M980 470 Q1200 420 1600 450 V490 H980 Z", "#4a4a5c") + "".join(at(x, 462, s, path("M-60 0 V-60 L-20 -92 L0 -40 L36 -70 L60 -50 V0 Z", "#38384c")) for x, s in ((1120, .8), (1260, 1.1), (1450, .9)))
    b += rect(0, 475, 1600, 425, "#456072") + waves(490, 900, "#3e586a", "#4e6c7e", "#d4e2ea", 44, 13)
    row = man(0, 0, 1.0, "#8a3a30", "#c8a868", "peak", "#4a3a30", beard="#8a5a30", arms=((66, -150), (96, -134)), rot=0)
    ev = man(0, 0, 1.0, "#39445e", "#8a94b0", None, hair="#5a3a22", arms=((30, -130), (58, -150)), mood="pale")
    boatg = at(-150, 30, 1.0, row, 1, 12) + at(150, 40, .98, ev, -1)
    boatg += path("M-340 -70 Q-260 70 -90 78 H170 Q300 56 360 -92 Q140 -30 -340 -70 Z", "#5a3c2a") + path("M-310 -52 Q20 -2 336 -70", "none", "#a8774c", 14) + path("M-66 -110 L-250 150", "none", "#8a6440", 14) + ell(-262, 166, 20, 52, "#8a6440", 1, 35)
    b += at(690, 660, 1.2, boatg, 1, -7)
    b += waves(790, 900, "#35505f", "#43606f", "#dce8f0", 52, 14)
    return svg(b + rain(22, 60, .25), "#59627e", "#c4b4ac")


@art("13_ruins", "On the wrecked shore Yevgeny stands where the cottage should be: only the willow, broken fences and drifted timber remain", [[0.35, 0.55], [0.72, 0.4], [0.6, 0.8]], "")
def s_ruins():
    b = clouds(15, "#6c6a80", 9, 40, 260, .85) + glow(300, 420, 380, .3, "#e8d8c8")
    b += rect(0, 500, 1600, 120, "#6c8090") + waves(520, 620, "#647888", "#728898", None, 9, 15)
    b += path("M0 590 Q500 556 900 600 T1600 580 V900 H0 Z", "#6c5c50") + path("M0 760 Q600 700 1100 770 T1600 740 V900 H0 Z", "#584a42")
    b += at(250, 640, .8, house(0, 0, 1, "#7a6a60", "#4a3c38", False), 1, -11) + willow(1120, 720, 1.5, "#8a8a60", 7)
    b += at(1390, 640, .7, path("M-130 0 L-110 -150 L-40 -110 L10 -170 L40 -60 L130 -90 L120 0 Z", "#6e5e54") + rect(-80, -80, 40, 46, "#2c2630"))
    r = R(23)
    b += "".join(at(round(r.uniform(80, 1520)), round(r.uniform(660, 880)), 1, rect(-80, -9, 160, 18, r.choice((WOOD, "#8a6a50", "#4a362a")), 6), 1, round(r.uniform(-40, 40))) for _ in range(26))
    b += at(1330, 760, 1, fence(-90, 90, 0, 100), 1, 24) + path("M940 720 v-130", "none", DWOOD, 22) + path("M1300 724 L1304 620", "none", DWOOD, 20)
    b += at(420, 800, .9, path("M-60 0 L-40 -66 L50 -66 L70 0 Z", "#8a5040") + circ(0, -30, 14, "#2c2630"), 1, 14)
    b += man(640, 840, 1.45, "#39445e", "#8a94b0", None, hair="#5a3a22", arms=((-96, -150), (30, -262)), mood="wild", tilt=-6)
    return svg(b, "#75799a", "#dcc4b8")


@art("14_wanderer", "Ragged Yevgeny sleeps on the steps of the Neva landing in a windy autumn, a crust beside him and the waves slapping below", [[0.4, 0.65], [0.75, 0.4], [0.2, 0.35]], "leaves")
def s_wander():
    b = clouds(16, "#454a62", 9, 30, 260, .9) + skyline(470, 111, .12, ("#585670", "#625a72"), 0, 1600, 50, 100) + fortress(1220, 470, .6, "#686278")
    b += rect(0, 465, 1600, 435, "#415466") + waves(490, 900, "#3a4c5e", "#48606f", "#c4d2de", 24, 16)
    b += path("M0 480 H300 V570 H420 V640 H560 V710 H980 V780 H1080 V900 H0 Z", GRANITE_D) + path("M0 480 H300 M300 570 H420 M420 640 H560 M560 710 H980 M980 780 H1080", "none", GRANITE_L, 16)
    b += path("M80 480 V220", "none", INK, 16) + rect(46, 170, 70, 72, "#2c2e3c", 8) + rect(58, 182, 46, 48, "#ffd57a") + glow(81, 206, 150, .28, "#ffd57a")
    lying = man(0, 0, 1.0, "#4c4a52", "#7a7880", None, hair="#6a5040", arms=((-70, -150), (16, -240)), mood="closed", ragged=True)
    b += at(900, 668, 1.15, lying, 1, -90)
    b += ell(600, 700, 54, 30, "#7a6a58") + ell(955, 700, 24, 12, "#b8844a")
    r = R(24)
    b += "".join(path(f"M{(x := r.uniform(0, 1600)):.0f} {(y := r.uniform(120, 860)):.0f} q15 -17 30 0 q-15 17 -30 0 Z", r.choice(("#c9802c", "#a8502c", "#d0a83c"))) for _ in range(40))
    return svg(b + rain(25, 60, .25), "#4c526c", "#a89aa0")


@art("15_idol", "In the gloom Yevgeny stands at the foot of the monument and looks up into the face of the rider on the rearing bronze horse", [[0.58, 0.3], [0.3, 0.7], [0.62, 0.7]], "")
def s_idol():
    b = moon(220, 150) + clouds(17, "#2a3354", 8, 40, 300, .85) + skyline(740, 121, .06, ("#323a58", "#3a3c5a"), 0, 1600, 60, 130)
    b += glow(1000, 330, 520, .22, "#9fc0d8") + rect(0, 738, 1600, 162, "#3a3c52")
    b += monument(940, 580, 1.0, 250)
    b += railing(830, 620, 1330, 76, "#12141f")
    b += man(470, 876, 1.15, "#4c4a52", "#7a7880", None, hair="#6a5040", arms=((10, -150), (60, -110)), mood="angry", ragged=True, tilt=16)
    return svg(b, "#151d3c", "#4c587c")


@art("16_chase", "Under the pale moon the Bronze Horseman gallops over the empty square after the fleeing madman, one arm stretched high", [[0.35, 0.4], [0.82, 0.7], [0.55, 0.75]], "")
def s_chase():
    b = moon(1330, 160, 70) + clouds(18, "#232c4c", 7, 60, 300, .8) + skyline(620, 131, .03, ("#29324e", "#323654"), 0, 1600, 90, 190) + admiralty(1150, 620, .8, "#3a3e5c")
    b += rect(0, 615, 1600, 285, "#4a5070")
    b += "".join(ell(x + (j % 2) * 40, 640 + j * 36 + j * j * 2, 30 + j * 4, 9 + j * 1.4, "#5e6688", .8) for j in range(7) for x in range(0, 1650, 96))
    b += ell(560, 868, 360, 36, "#181c30", .6)
    gall = horseman(snake=False)
    b += at(560, 800, 1.18, gall, 1, 8)
    b += "".join(path(d, "none", "#cfe0f4", 7, .65) for d in ("M300 850 l-110 24", "M340 880 l-90 10", "M270 800 l-120 14", "M450 868 l-30 22 M520 870 l24 24"))
    run = man(0, 0, 1.0, "#4c4a52", "#7a7880", None, hair="#6a5040", arms=((-96, -170), (84, -210)), mood="wild", ragged=True, tilt=-18)
    run = run.replace('d="M-30 -66 L-34 0 L-8 0 L-6 -66 Z M6 -66 L8 0 L34 0 L30 -66 Z"', 'd="M-26 -66 L-86 -6 L-62 4 L-2 -60 Z M6 -66 L40 -24 L12 22 L34 28 L74 -26 L30 -70 Z"')
    b += ell(1330, 852, 120, 18, "#181c30", .55) + at(1320, 826, .98, run, 1, 15)
    return svg(b, "#101834", "#46527c")


@art("17_island", "A bare little island off the shore: a fisherman's fire, his net and boat, and a ruined cottage dark as a bush by the water", [[0.62, 0.55], [0.28, 0.7], [0.5, 0.28]], "")
def s_island():
    b = glow(420, 450, 520, .45, "#ffdcae") + circ(420, 480, 62, "#ffeac0") + clouds(19, "#a89ab0", 6, 60, 260, .7)
    b += path("M0 505 H1600 V515 H0 Z", "#6a7090") + rect(0, 512, 1600, 388, "#7d8cac") + waves(540, 900, "#74839f", "#8594b0", None, 10, 17)
    b += path("M250 500 h340 M290 540 h260 M340 590 h160", "none", "#ffe8bc", 7, .7)
    b += path("M180 810 Q420 660 760 690 Q1100 640 1450 800 Q1000 870 700 840 Q420 880 180 810 Z", "#7a6e5c") + path("M300 800 Q700 720 1000 760 Q1240 730 1380 800", "none", "#8e826c", 12)
    wreck = path("M-150 0 L-140 -130 L-110 -100 L-90 -160 L-56 -96 L0 -190 L36 -120 L100 -140 L96 -84 L140 -96 L132 0 Z", "#221c20") + path("M-96 -150 L-130 -200 M0 -188 L22 -236 M96 -136 L150 -176 M-20 -150 L-70 -210", "none", "#221c20", 11) + rect(-66, -76, 36, 44, "#7d8cac") + rect(30, -66, 30, 34, "#4a4450")
    b += at(1100, 756, 1.2, wreck)
    b += boat(260, 818, 1.0, "#4a3428", -4)
    b += man(520, 800, .9, "#5a6a52", "#c8b888", "peak", "#4a4438", beard="#a89880", arms=((-40, -100), (80, -130)))
    b += path("M690 780 l-40 30 M690 780 l40 30 M690 780 v-40", "none", DWOOD, 11) + glow(690, 772, 130, .45, "#ffb858") + path("M690 726 q-34 38 0 58 q34 -20 0 -58 Z", "#ff9a3c") + path("M690 748 q-17 20 0 32 q17 -12 0 -32 Z", "#ffd860")
    b += "".join(path(f"M{x} 830 q40 -60 120 -64", "none", "#d8ccb0", 3) for x in range(330, 470, 24)) + "".join(path(f"M330 {y} q90 -20 230 -26", "none", "#d8ccb0", 3) for y in (800, 816, 832))
    return svg(b, "#6a74a0", "#f0c8a8")


# ------------------------------------------------------------------ covers (3000 x 3000)
def cover(ru=False):
    b = glow(2300, 1180, 900, .4, "#dfe8ff") + circ(2300, 1180, 230, "#f2f0e2") + circ(2230, 1130, 42, "#dcd9c8") + circ(2370, 1240, 28, "#dcd9c8")
    b += at(0, 760, 1.875, clouds(20, "#222c4e", 8, 30, 300, .8))
    b += at(0, 1650, 1.875, skyline(440, 141, .05, ("#29324e", "#323654"), 0, 1600, 40, 90) + fortress(1250, 440, .55, "#343a58"))
    b += rect(0, 2460, 3000, 540, "#33476a") + at(0, 1180, 1.875, waves(700, 975, "#2c3e60", "#3a5076", "#d4e0f0", 40, 18))
    b += at(1520, 2260, 2.05, rock(250) + horseman())
    b += at(0, 1330, 1.875, waves(815, 900, "#233452", "#2f4468", "#e4eefa", 52, 19))
    author = "АЛЕКСАНДР ПУШКИН" if ru else "ALEXANDER PUSHKIN"
    title = ["Медный", "всадник"] if ru else ["The Bronze", "Horseman"]
    b += f'<text x="1500" y="250" text-anchor="middle" font-family="Georgia, serif" font-size="104" letter-spacing="24" fill="#ffe08a">{author}</text><path d="M1180 330 H1820" stroke="#d9ab4a" stroke-width="8"/>'
    b += "".join(f'<text x="1500" y="{640+i*310}" text-anchor="middle" font-family="Georgia, serif" font-weight="bold" font-size="290" fill="#fff8e8">{t}</text>' for i, t in enumerate(title))
    return svg(b, "#141c3a", "#5a6a98", 3000, 3000)


def write():
    os.makedirs("art", exist_ok=True)
    for n, (fn, *_) in REG.items():
        open(f"art/{n}.svg", "w", encoding="utf-8").write(fn())
    open("art/cover.svg", "w", encoding="utf-8").write(cover())
    open("art/cover_ru.svg", "w", encoding="utf-8").write(cover(True))


if __name__ == "__main__":
    write()
    print("wrote", len(REG), "pictures and 2 covers")

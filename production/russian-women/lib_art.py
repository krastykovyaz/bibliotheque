#!/usr/bin/env python3
"""Shared drawing helpers (copied from the verse books of this project); first written for Eugene Onegin: flat storybook style (helpers shared with the house style of the other poems), a Russian
country estate and old Petersburg and Moscow: birches, snow, candle-lit rooms, golden domes. The duel is shown without wounds.
Run in this folder:  python3 make_art_onegin.py"""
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






def candle(x, y, h=60):
    return glow(x, y - h - 18, 150, .3, "#ffcf70") + rect(x - 7, y - h, 14, h, "#f1e6c8") + path(f"M{x} {y-h-34} q-13 22 0 31 q13 -9 0 -31", "#ffd25a") + rect(x - 20, y - 4, 40, 9, "#a8863a", 3)


def window(x, y, w=220, h=270, sky="#1d2948", frame="#6a4c38", drops=True, seed=3):
    g = rect(x - 18, y - 18, w + 36, h + 36, frame, 6) + rect(x, y, w, h, sky)
    if drops:
        r = R(seed)
        g += "".join(path(f"M{x+r.uniform(18, w-6):.0f} {y+r.uniform(6, h-30):.0f} l-10 24", "none", "#c8d6f0", 3, .6) for _ in range(46))
    return g + path(f"M{x+w/2} {y} V{y+h} M{x} {y+h*.42} H{x+w}", "none", frame, 9) + rect(x - 30, y + h + 16, w + 60, 18, "#8a664a")


# ------------------------------------------------------------------ scenes

import math


def horse(x, y, s=1.0, col="#5a3a26", flip=1):
    g = ell(0, -150, 120, 60, col) + path("M90 -180 Q150 -250 170 -230 L190 -190 Q150 -200 118 -150 Z", col) + path("M170 -230 L210 -214 L192 -186 Z", col)
    g += "".join(path(f"M{lx} -120 v120", "none", col, 20) for lx in (-80, -40, 50, 90)) + path("M-118 -170 Q-170 -140 -156 -90", "none", "#2a1a12", 14)
    return at(x, y, s, g, flip)


def birch(x, y, s=1.0, leaf="#9cc468", seed=1):
    r = R(seed)
    g = path("M-9 0 Q-6 -160 -10 -300 L10 -300 Q6 -160 9 0 Z", "#e9e4d6") + "".join(path(f"M-9 {-30-i*52} h{r.choice([14,12,16])}", "none", INK, 5) for i in range(5))
    g += "".join(ell(r.uniform(-60, 60), r.uniform(-400, -250), r.uniform(34, 56), r.uniform(26, 40), leaf, .92) for _ in range(9))
    return at(x, y, s, g)


def pine(x, y, s=1.0, col="#2f5a46"):
    g = rect(-8, -40, 16, 40, "#4a3628")
    g += "".join(path(f"M{-(100-i*17)} {-40-i*58} L0 {-120-i*58} L{100-i*17} {-40-i*58} Z", col) for i in range(5))
    return at(x, y, s, g)


def hills(y, col, seed=1, amp=40):
    r = R(seed)
    d, x = f"M-20 {y}", -20
    while x < 1640:
        w = r.uniform(180, 340)
        d += f" Q{x+w/2:.0f} {y-r.uniform(.4, 1.0)*amp*2:.0f} {x+w:.0f} {y-r.uniform(-.3, .3)*amp:.0f}"
        x += w
    return path(d + " V900 H-20 Z", col)


def izba(x, y, s=1.0, lit=False):
    g = "".join(rect(-100, -130 + i * 26, 200, 24, "#8a6244" if i % 2 else "#7a5238", 11) for i in range(5))
    g += path("M-126 -126 L0 -222 L126 -126 Z", "#6a5a44") + path("M-126 -126 L0 -222 L126 -126", "none", "#b39a5a", 14)
    g += "".join(rect(a, -96, 46, 44, "#ffd37a" if lit else "#2e2a3a") + path(f"M{a-6} -102 h58 M{a-6} -48 h58", "none", "#e9dcc0", 8) for a in (-66, 24))
    return at(x, y, s, g)


def church(x, y, s=1.0):
    g = rect(-90, -150, 180, 150, "#e8e0d2") + dome(0, -150, 100, "#4f7a5a") + rect(110, -240, 60, 240, "#e8e0d2") + path("M106 -240 L140 -340 L174 -240 Z", "#4f7a5a")
    g += path("M140 -340 v-40 M126 -366 h28", "none", GOLD, 6) + rect(-22, -70, 44, 70, "#5a3a26", 20)
    return at(x, y, s, g)


def dome(x, y, w, col):
    h = w * 1.25
    return rect(x - w * .32, y - h * .38, w * .64, h * .38, "#e8e0d2") + path(f"M{x-w*.5} {y-h*.38} Q{x-w*.62} {y-h*.9} {x} {y-h} Q{x+w*.62} {y-h*.9} {x+w*.5} {y-h*.38} Z", col) + \
        path(f"M{x} {y-h} v-{w*.4} M{x-w*.12} {y-h-w*.26} h{w*.24}", "none", GOLD, 5)


def oak(x, y, s=1.0, leaf="#5f8a46"):
    g = path("M-40 0 Q-16 -120 -46 -230 L46 -230 Q16 -120 40 0 Z", "#4a3628") + path("M0 -200 L-130 -300 M0 -190 L140 -290", "none", "#4a3628", 26)
    g += "".join(ell(a, b, c, c * .68, leaf) for a, b, c in ((-130, -320, 110), (0, -390, 150), (140, -310, 120), (-40, -310, 100), (70, -330, 100)))
    return at(x, y, s, g)


def fire(x, y, s=1.0):
    return glow(x, y - 50, 260 * s, .35, "#ffae50") + at(x, y, s, path("M-70 0 L70 -20 M-70 -20 L70 0", "none", DWOOD, 18) + path("M-44 -16 Q-60 -70 -16 -90 Q-20 -130 10 -160 Q4 -110 36 -86 Q64 -50 40 -16 Z", "#f08a30") + path("M-20 -16 Q-30 -50 4 -76 Q10 -40 24 -36 Q28 -24 20 -16 Z", "#ffd860"))

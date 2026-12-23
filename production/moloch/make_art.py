#!/usr/bin/env python3
"""The illustrations of Moloch: art/*.svg (1600x900) and the two covers (3000x3000). The iron works under a grey or burning sky,
the engineer Bobrov, the estate, the station, the picnic. Run in this folder, then render.py."""
import math, os
from art_base import *
from art_base import _ids, _id

for k, r, b in (("bobrov", 25, dict(sh=30, hip=25, leg=112, torso=102, belly=0)), ("kvashnin", 34, dict(sh=70, hip=68, leg=104, torso=132, belly=78)),
                ("lean", 25, dict(sh=28, hip=23, leg=114, torso=104, belly=0)), ("eng", 26, dict(sh=38, hip=31, leg=116, torso=108, belly=4)),
                ("medic", 28, dict(sh=40, hip=34, leg=108, torso=106, belly=14))):
    HEAD[k], BUILD[k] = r, b


# ------------------------------------------------------------------ the people
def top_of(who):
    return -(BUILD[who]["leg"] + BUILD[who]["torso"])


def face(who, hx, hy):
    """Hair, beard and spectacles of the chief persons, over the plain head of art_base."""
    r = HEAD[who]
    cap = lambda col, d=10: path(f"M{hx-r} {hy} C{hx-r-2} {hy-r-12} {hx+r*.8} {hy-r-12} {hx+r*.9} {hy-r*.45} C{hx+2} {hy-r*.72} {hx-r*.4} {hy-r*.3} {hx-r*.55} {hy+d} Z", col)
    if who == "bobrov":
        return (cap("#8a6a45") + path(f"M{hx-2} {hy+14} C{hx+8} {hy+32} {hx+r} {hy+30} {hx+r*.95} {hy+12} C{hx+14} {hy+19} {hx+6} {hy+18} {hx-2} {hy+14} Z", "#b0926a")
                + path(f"M{hx+13} {hy+12} q8 -3 14 1", "none", "#8a6a45", 4) + path(f"M{hx+6} {hy-13} l18 3", "none", "#5a422c", 4))
    if who == "kvashnin":
        return (cap("#d9621f", 14) + ell(hx + 6, hy + 24, 30, 13, SKIN) + path(f"M{hx-6} {hy+25} q22 12 40 -2", "none", "#a8684c", 3) + path(f"M{hx+16} {hy+12} q9 -4 18 1", "none", "#8a3a26", 4)
                + "".join(circ(hx + a, hy + b, 1.8, "#b4683c") for a, b in ((4, 5), (10, 9), (14, 3), (-2, 11), (8, 0))))
    if who == "lean":
        return cap("#2a2420", 4) + path(f"M{hx+12} {hy+14} q10 3 16 -5", "none", "#5a3428", 3)
    if who == "eng":
        return cap("#4a3222") + path(f"M{hx+10} {hy+13} q10 -5 18 1", "none", "#4a3222", 5)
    if who == "medic":
        return (cap("#1f1a18", 16) + path(f"M{hx-4} {hy+12} C{hx+4} {hy+40} {hx+r+4} {hy+38} {hx+r*.95} {hy+10} C{hx+14} {hy+19} {hx+6} {hy+18} {hx-4} {hy+12} Z", "#1f1a18")
                + circ(hx + 14, hy - 5, 10, "none", 'stroke="#c9b37a" stroke-width="3"') + line(hx + 4, hy - 6, hx - 24, hy - 4, "#c9b37a", 3))
    return ""


def person(x, y, s=1.0, flip=1, who="bobrov", coat="#3f4350", arm="down", legs="#2d2b30", hat=None, **kw):
    top = top_of(who)
    hx, hy = 5, top - HEAD[who] + 4
    b = man(0, 0, 1, 1, who, coat, legs, "#1d1a1c", arm, **kw) + face(who, hx, hy)
    if hat == "cap":
        r = HEAD[who]
        b += path(f"M{hx-r-3} {hy-r*.45} C{hx-r} {hy-r-22} {hx+r*.8} {hy-r-24} {hx+r+1} {hy-r*.55} L{hx+r+18} {hy-r*.38} L{hx-r-3} {hy-r*.45} Z", "#23252c")
    elif hat == "hat":
        r = HEAD[who]
        b += ell(hx, hy - r * .66, r + 18, 8, "#3a332c") + path(f"M{hx-r+4} {hy-r*.7} C{hx-r+6} {hy-r-30} {hx+r-6} {hy-r-30} {hx+r-4} {hy-r*.7} Z", "#3a332c")
    return g(b, x, y, s, flip)


def cloaked(x, y, s=1.0, flip=1):
    """Bobrov in his oilskin cloak with the hood up."""
    top = top_of("bobrov")
    hx, hy = 5, top - 21
    b = man(0, 0, 1, 1, "bobrov", "#2e3236", "#24262a", "#151416", "down") + face("bobrov", hx, hy)
    b += path(f"M{hx+4} {hy-40} C{hx-44} {hy-40} {hx-42} {hy+20} {hx-30} {hy+34} L{-62} -84 L{52} -90 L{30} {hy+40} C{hx+6} {hy+34} {hx-12} {hy+22} {hx-10} {hy-2} C{hx-6} {hy-24} {hx+12} {hy-28} {hx+30} {hy-20} C{hx+28} {hy-36} {hx+18} {hy-40} {hx+4} {hy-40} Z", "#3a4046")
    return g(b, x, y, s, flip)


def lady(x, y, s=1.0, flip=1, dress="#e9d68a", hat=True, hair="#3a2418", arm="down"):
    b = woman(0, 0, 1, 1, dress, None, None, hair, arm)
    b += path("M-24 -196 Q2 -186 28 -196", "none", "#f4ecd8", 6, op(.85))
    if hat:
        b += ell(2, -278, 46, 11, "#f2ead6") + path("M-20 -278 C-18 -306 22 -306 24 -278 Z", "#f2ead6") + "".join(circ(a, b_, 7, c) for a, b_, c in ((-14, -284, "#d9888a"), (-2, -288, "#e7b0a0"), (-26, -282, "#7f9a5a")))
    return g(b, x, y, s, flip)


def worker(x, y, s=1.0, flip=1, coat="#4a4038", arm="down", apron=None, cap=True):
    b = man(0, 0, 1, 1, "peasant", coat, "#2e2a28", "#171412", arm, long=False, hat="cap" if cap else None)
    if apron:
        b += path("M-10 -176 L40 -176 L44 -60 L-16 -60 Z", apron, e=op(.92))
    return g(b, x, y, s, flip)


def crowd(seed, y, n, x0=0, x1=W, s=1.0, col="#171418", caps=True):
    r = R(seed)
    out = ""
    for _ in range(n):
        x, k = r.uniform(x0, x1), s * r.uniform(.8, 1.15)
        yy = y + r.uniform(-16, 16)
        out += ell(x, yy - 34 * k, 22 * k, 38 * k, col) + circ(x + r.uniform(-4, 4), yy - 80 * k, 14 * k, col)
        if caps and r.random() < .6:
            out += ell(x + 4 * k, yy - 91 * k, 18 * k, 6 * k, col)
    return out


# ------------------------------------------------------------------ the works
def smoke(x, y, s=1.0, seed=1, col="#8b8f93", drift=1, o=.75, n=12):
    r = R(seed)
    return "".join(ell(x + drift * k * 38 * s + r.uniform(-14, 14) * s, y - k * 24 * s + r.uniform(-10, 10) * s, (22 + k * 10) * s, (16 + k * 6) * s, col, op(f"{o * (1 - k / (n + 3)):.2f}")) for k in range(n))


def chimney(x, y, h, w=24, col="#6b3a30", seed=1, sm="#8b8f93", drift=1):
    b = poly([(x - w / 2 - 3, y), (x - w / 2 + 3, y - h), (x + w / 2 - 3, y - h), (x + w / 2 + 3, y)], col) + rect(x - w / 2, y - h - 6, w, 12, "#2c2224")
    return (smoke(x, y - h - 20, w / 30, seed, sm, drift) if sm else "") + b


def cowper(x, y, h, w=52, col="#4c5058"):
    b = rect(x - w / 2, y - h, w, h, col) + ell(x, y - h, w / 2, w * .46, col) + rect(x - w * .28, y - h, w * .16, h, "#6d727b", 0, op(.55))
    b += "".join(rect(x - w / 2 - 3, y - h * k / 6, w + 6, 5, "#34373e") for k in range(1, 6))
    return b


def furnace(x, y, s=1.0, col="#3c3a40", fire=True):
    """A blast furnace: the tapering shaft on its stone foot, galleries, the inclined pipes."""
    b = rect(-90, -60, 180, 60, "#59524c") + poly([(-58, -60), (-70, -170), (-38, -330), (38, -330), (70, -170), (58, -60)], col) + rect(-46, -380, 92, 52, "#2f2d33")
    b += "".join(rect(-a - 16, h, 2 * a + 32, 8, "#232227") + "".join(line(k, h, k, h - 18, "#232227", 3) for k in range(int(-a - 12), int(a + 14), 18)) for a, h in ((66, -200), (50, -270), (38, -332)))
    b += path("M-20 -378 L-20 -430 L-110 -300 L-112 -60", "none", "#4a474f", 16) + path("M22 -378 L22 -416 L100 -250", "none", "#4a474f", 13)
    if fire:
        b += glow(0, -396, 70, "#ffb050", .9) + path("M-26 -382 C-34 -412 -6 -408 -10 -440 C16 -420 8 -404 30 -410 C34 -396 30 -388 24 -382 Z", "#ffb347") + glow(0, -70, 60, "#ffa040", .8) + rect(-10, -92, 20, 26, "#ffd070", 8)
    return g(b, x, y, s)


def shed(x, y, w, h, col="#6e4338", roof="#3d3236", lit=False, seed=1):
    r = R(seed)
    b = rect(x, y - h, w, h, col) + "".join(poly([(x + k * w / 4, y - h), (x + k * w / 4 + w / 8, y - h - 24), (x + (k + 1) * w / 4, y - h)], roof) for k in range(4))
    for k in range(int(w // 34)):
        b += rect(x + 10 + k * 34, y - h * .7, 16, h * .38, "#ffb45a" if lit and r.random() < .7 else "#26252b", 7)
    return b


def flame(x, y, s=1.0, seed=1):
    r = R(seed)
    out = ""
    for col, k in (("#c8341c", 1.0), ("#ef7a22", .72), ("#ffc848", .45)):
        d = f"M{-60*k} 0 "
        for i in range(3):
            cx = -60 * k + i * 40 * k
            h = r.uniform(80, 170) * k
            d += f"C{cx-8*k} {-h*.5} {cx+26*k} {-h*.6} {cx+18*k} {-h} C{cx+44*k} {-h*.6} {cx+30*k} {-h*.3} {cx+40*k} {-h*.15*k} "
        out += path(d + f"L{60*k} 0 Z", col)
    return g(out, x, y, s)


def sparks(seed, x, y, rx, ry, n=90, col="#ffe29a"):
    r = R(seed)
    out = ""
    for _ in range(n):
        a, d = r.uniform(3.3, 6.1), r.uniform(.15, 1)
        px, py = x + math.cos(a) * d * rx, y + math.sin(a) * d * ry
        out += line(px, py, px + math.cos(a) * 16, py + math.sin(a) * 16, col, r.choice((2, 3, 4)), op(f"{r.uniform(.4, 1):.2f}"))
    return out


def works(y, seed=1, night=False, smokecol="#83878c"):
    """The whole works along the line y: sheds, four furnaces, eight Cowper stoves, chimneys."""
    r = R(seed)
    b = "".join(chimney(x, y - 60, r.uniform(190, 330), r.uniform(16, 26), "#3a2426" if night else "#74453a", seed + i, smokecol) for i, x in enumerate((90, 190, 560, 640, 1120, 1210, 1450)))
    b += "".join(cowper(x, y - 20, h, 46, "#26262e" if night else "#575b64") for x, h in ((370, 250), (426, 262), (482, 250), (538, 262), (860, 262), (916, 250), (972, 262), (1028, 250)))
    b += "".join(furnace(x, y, .72, "#2a2830" if night else "#45434a") for x in (300, 720, 800, 1340))
    b += "".join(shed(x, y + 14, w, h, "#3a2628" if night else c, "#1e1a20" if night else "#443a3e", night, seed + x) for x, w, h, c in ((20, 260, 70, "#8a5244"), (400, 250, 58, "#7c4a40"), (900, 300, 76, "#85503f"), (1400, 220, 64, "#7a4a42")))
    return b


def flowers_ground(seed, y0, y1, n, cols=("#8a8a52", "#a58a4a", "#6f7444")):
    r = R(seed)
    return "".join(line(x := r.uniform(0, W), y := r.uniform(y0, y1), x + r.uniform(-8, 8), y - r.uniform(8, 22), r.choice(cols), 3) for _ in range(n))


def moon(x, y, r=52, col="#f1f0de", halo="#cfe0f0"):
    return glow(x, y, r * 6, halo, .45) + circ(x, y, r, col) + circ(x - 14, y - 9, r * .2, "#000", op(.1)) + circ(x + 16, y + 14, r * .14, "#000", op(.1))


def stars(seed, n=90, h=420, w=W, k=1.0):
    r = R(seed)
    return "".join(circ(r.uniform(0, w), r.uniform(0, h), r.uniform(1, 2.6) * k, "#f3ecd0", op(f"{r.uniform(.3, .9):.2f}")) for _ in range(n))


def rider(x, y, s=1.0, flip=1, horsecol="#6a3a22", who="bobrov", coat="#3f4350", skirt=None):
    """A rider on a horse with its head up; (x, y) under the horse."""
    b = horse(0, 0, 1, 1, horsecol, False)
    torso = BUILD["bobrov"]["torso"]
    top = -188 - torso
    if skirt:
        b += path("M-30 -200 L22 -196 C46 -140 40 -90 62 -60 L-42 -52 C-44 -100 -46 -160 -30 -200 Z", skirt)
    else:
        b += path("M-8 -190 L40 -160 L30 -92", "none", "#2d2b30", 30) + path("M18 -96 L40 -96 L58 -80 L18 -78 Z", "#151314")
    b += path(f"M-26 {top+20} C-22 {top-8} 22 {top-8} 26 {top+20} L24 -184 L-28 -184 Z", coat)
    hy = top - 20
    b += circ(8, hy, 25, SKIN) + circ(32, hy + 3, 4, SKIN) + circ(20, hy - 5, 2.8, INK)
    if skirt:
        b += path(f"M-16 {hy-4} C-22 {hy-34} 30 {hy-36} 32 {hy-12} C12 {hy-14} -2 {hy-6} -2 {hy+18} C-14 {hy+22} -30 {hy+10} -34 {hy+20} Z", "#2a1a12")
        b += ell(8, hy - 24, 32, 6, "#16161a") + rect(-12, hy - 62, 40, 38, "#16161a", 6) + rect(-12, hy - 34, 40, 6, "#4a4a55")
    else:
        b += face("bobrov", 8, hy) + ell(6, hy - 17, 32, 7, "#3a332c") + path(f"M-14 {hy-18} C-12 {hy-46} 26 {hy-46} 28 {hy-18} Z", "#3a332c")
    d = f"M-4 {top+34} L22 {top+78} L70 {top+74}"
    b += path(d, "none", INK, 23, op(.28)) + path(d, "none", coat, 19) + circ(72, top + 76, 10, "#d8c24a" if skirt else SKIN) + path(f"M74 {top+76} Q110 -230 136 -226", "none", "#2e1d10", 4)
    return g(b, x, y, s, flip)


def post(x, y0, y1, col="#d9cdb2"):
    return rect(x - 13, y0, 26, y1 - y0, col) + rect(x - 20, y0, 40, 18, col) + rect(x - 20, y1 - 18, 40, 18, col)


def lantern(x, y, col, s=1.0):
    return glow(x, y, 46 * s, col, .75) + ell(x, y, 13 * s, 17 * s, col) + rect(x - 7 * s, y - 22 * s, 14 * s, 6 * s, "#2a2018") + rect(x - 7 * s, y + 15 * s, 14 * s, 6 * s, "#2a2018")


def string_of_lanterns(seed, x0, x1, y, sag, n):
    cols = ("#ffcf5a", "#ef6a4a", "#7fc48a", "#e98ab0", "#8ab0ee")
    b = path(f"M{x0} {y} Q{(x0+x1)/2} {y+2*sag} {x1} {y}", "none", "#1a1612", 3)
    for k in range(1, n):
        t = k / n
        b += lantern(x0 + (x1 - x0) * t, y + 4 * sag * t * (1 - t) + 20, cols[(k + seed) % 5], .85)
    return b


def bottle(x, y, s=1.0, col="#2f4a34"):
    return g(path("M-13 0 L-13 -52 C-13 -66 -5 -66 -5 -78 L-5 -96 L5 -96 L5 -78 C5 -66 13 -66 13 -52 L13 0 Z", col) + rect(-6, -102, 12, 10, "#c79a4a") + rect(-13, -40, 26, 20, "#e8dfc6"), x, y, s)


def goblet(x, y, s=1.0):
    return g(line(0, 0, 0, -20, "#d9e2e6", 3) + ell(0, 0, 11, 3, "#d9e2e6") + path("M-12 -52 L12 -52 C12 -30 6 -20 0 -20 C-6 -20 -12 -30 -12 -52 Z", "#f1d98a", e='stroke="#e8eef0" stroke-width="2"'), x, y, s)


# ------------------------------------------------------------------ the pictures
def the_works():
    b = grey_sky(11, 620) + works(610, 12) + rect(0, 610, W, 290, "#6e675c") + "".join(rect(0, y, W, 6, "#4a453e") for y in (640, 652, 700, 714)) + train(520, 640, 1.1) + train(1080, 696, 1.3, "#2b2a2e")
    b += path("M-40 900 L-40 690 C180 650 380 700 520 790 C640 860 720 880 760 900 Z", "#565240") + flowers_ground(13, 760, 900, 90)
    b += cloaked(250, 800, 1.25, 1) + rain(14, 420)
    return svg(b)


def rail_shop():
    b = vgrad(0, 0, W, H, "#171318", "#2c2024", "#3a2a28")
    for x in range(80, 1600, 300):
        b += rect(x, 0, 26, 700, "#211b20") + "".join(line(x + 13, y, x + 313, y + 90, "#241d22", 8) for y in (0, 90))
    b += "".join(rect(x, 100, 90, 190, "#5d6a76", 40, op(.55)) + line(x + 45, 100, x + 45, 290, "#241d22", 6) for x in (170, 470, 1370))
    b += rect(830, 210, 520, 470, "#54322c") + "".join(rect(840 + (row % 2) * 40 + k * 80, 220 + row * 38, 72, 30, "#633a31") for row in range(12) for k in range(6))
    b += glow(1090, 500, 520, "#ff8a2a", .75) + path("M970 640 L970 480 C970 380 1210 380 1210 480 L1210 640 Z", "#1a1010") + path("M990 640 L990 486 C990 404 1190 404 1190 486 L1190 640 Z", "#ffb03c") + flame(1090, 640, 1.35, 21) + rect(960, 380, 260, 26, "#2a2024")
    b += rect(0, 700, W, 200, "#241a1a") + "".join(ell(x, 742, 28, 24, "#4a4248") + circ(x, 742, 7, "#1d181c") for x in range(520, 1640, 92)) + rect(500, 716, 1100, 14, "#54484a")
    b += glow(900, 700, 330, "#ff6a20", .8) + rect(560, 686, 700, 34, "#ff8a28", 5) + rect(575, 692, 670, 13, "#ffe08a", 4) + sparks(22, 1190, 690, 240, 190, 60)
    b += cloaked(300, 860, 1.5, 1) + person(150, 866, 1.45, 1, "lean", "#4a4a3a", "front", hat="cap")
    return svg(b)


def the_ride():
    b = vgrad(0, 0, W, 560, "#7d93ac", "#c3cbc9", "#ecdfbc") + clouds(31, 20, 20, 250, cols=("#eef0ea", "#d9dedb", "#bcc6cc"))
    b += hill(470, "#8a8a66", 32) + house(1220, 500, 1.3, "#e6dcc2", "#a5452f", False, False, 5, 250) + "".join(crown(x, y, rx, ry, c, s, 60) for x, y, rx, ry, c, s in (
        (1010, 450, 90, 80, ("#5f7040", "#6f8048", "#526238"), 33), (1420, 440, 100, 90, ("#6a7440", "#7d8448", "#586236"), 34), (1520, 470, 80, 60, ("#a5823a", "#8a7a38"), 35))) + poplar(930, 500, .9, 36)
    b += hill(560, "#a59258", 37) + ell(1210, 590, 190, 30, "#7a94a4") + ell(1210, 582, 170, 18, "#a8bcc4") + rect(0, 640, W, 260, "#8f7a46") + path("M1120 610 C900 660 760 700 560 900 L1100 900 C1000 760 1060 660 1180 612 Z", "#b9a074")
    b += stubble(38, 660, 900, 170, "#c6aa62") + willow(130, 700, 1.1, 39) + rider(640, 800, 1.45, 1, "#7a4222")
    b += "".join(ell(x, y, rx, rx * .5, "#d8c9a0", op(.45)) for x, y, rx in ((390, 796, 50), (320, 780, 36), (260, 794, 24)))
    return svg(b)


def the_balcony():
    b = vgrad(0, 0, W, 640, "#141a3c", "#35406a", "#8a6a7a") + stars(41, 80, 320) + moon(1180, 420, 118, "#e8793a", "#f0904a")
    b += hill(520, "#232440", 42) + "".join(house(x, 556, s, "#2e2a40", "#1d1a2e", False, True, 3, 200) for x, s in ((880, .5), (1080, .42), (1420, .55))) + hill(590, "#171a2a", 43)
    b += rect(0, 650, W, 250, "#4a3a30") + "".join(line(x, 650, x * 1.5 - 400, 900, "#32261f", 4) for x in range(0, 1700, 150))
    b += rect(560, 480, 1040, 30, "#d6c9ac") + "".join(rect(x, 510, 18, 140, "#c2b497") for x in range(590, 1600, 62)) + rect(560, 640, 1040, 20, "#d6c9ac") + post(700, 0, 660)
    b += rect(0, 0, 430, 650, "#3a2e34") + window(110, 190, 230, 300, rect(110, 190, 230, 300, "#f2b85a") + person(225, 560, .9, 1, "eng", "#2a1c18", "front"), "#c9b894") + glow(230, 340, 330, "#ffc070", .35)
    nina = path("M-20 -150 L40 -150 C60 -100 120 -96 128 -20 L60 -14 C50 -70 10 -80 -34 -84 Z", "#e9d68a") + path("M-22 -224 C-8 -238 20 -238 32 -222 L36 -146 L-24 -146 Z", "#e9d68a")
    nina += path("M-24 -268 C-44 -240 -36 -200 -28 -186", "none", "#3a2418", 18) + circ(4, -258, 24, SKIN) + circ(27, -255, 4, SKIN) + circ(16, -263, 2.6, INK) + path("M-20 -256 C-26 -294 28 -296 30 -268 C8 -268 -6 -262 -6 -238 Z", "#3a2418") + path("M15 -245 q6 3 11 -1", "none", "#a0503e", 3)
    nina += path("M0 -212 L-34 -176 L-62 -220", "none", "#e9d68a", 17) + circ(-64, -223, 10, SKIN) + path("M6 -212 L26 -168 L66 -158", "none", "#d8c474", 17) + circ(70, -158, 10, SKIN)
    b += g(nina, 772, 650, 1.18)
    b += rect(960, 750, 260, 20, "#3a2a1e") + line(985, 760, 985, 840, "#3a2a1e", 16) + line(1195, 760, 1195, 840, "#3a2a1e", 16)
    b += seated(1110, 848, 1.15, -1, "bobrov", "#343a4a", "#2d2b30", "down", slippers="#151314") + g(face("bobrov", 6, -92 - 102 - 19), 1110, 848, 1.15, -1)
    return svg(b)


def night_window():
    b = rect(0, 0, W, H, "#1a1822") + floor(720, "#2a1e1c", "#171010")
    out = vgrad(520, 60, 820, 560, "#1a0c14", "#6a1c18", "#d8521f") + glow(930, 520, 520, "#ff7a2a", .8) + g(works(600, 51, True, "#4a2a30"), 505, 190, .55)
    out += "".join(glow(x, 560, 60, c, .9) for x, c in ((640, "#8ad8ff"), (760, "#9affb0"), (1150, "#8ad8ff"), (1260, "#ffd070"))) + rect(520, 580, 820, 60, "#140c10")
    b += window(520, 80, 820, 540, out, "#5a4a42") + rect(440, 60, 70, 560, "#3a2c2a") + rect(1350, 60, 70, 560, "#3a2c2a")
    b += glow(930, 620, 520, "#ff6020", .25)
    b += rect(30, 620, 420, 90, "#3f2e2a", 20) + rect(10, 560, 90, 160, "#3f2e2a", 24) + line(60, 710, 60, 770, "#22140f", 16) + line(420, 710, 420, 770, "#22140f", 16)
    doc = path("M100 610 L250 612 L330 560 L400 590", "none", "#2b3140", 44) + path("M104 588 C110 540 160 530 210 580 L220 628 L100 628 Z", "#39445a") + circ(112, 522, 30, SKIN) + face("medic", 112, 522) + circ(124, 517, 3, INK) + path("M170 590 L170 540 L140 510", "none", "#39445a", 22)
    b += doc + circ(138, 508, 11, SKIN)
    b += person(1420, 856, 1.62, -1, "bobrov", "#d9d4c4", "up", legs="#bdb6a4", long=True)
    return svg(b)


def the_station():
    b = vgrad(0, 0, W, 560, "#8fa6bd", "#d3d6cf") + clouds(61, 18, 20, 220, cols=("#eef0ea", "#c3ccd2"))
    b += rect(0, 90, 420, 480, "#b79a72") + poly([(-20, 92), (0, 40), (400, 40), (444, 92)], "#6a4038") + "".join(window(50 + k * 120, 180, 70, 130, rect(50 + k * 120, 180, 70, 130, "#4a5560"), "#efe2c4") for k in range(3)) + rect(40, 110, 340, 44, "#efe6d2") + text(210, 143, "ИВАНКОВО", 34, "#3a2a20", 'text-anchor="middle" letter-spacing="6"')
    car = rect(440, 190, 1120, 380, "#2c4f86", 26) + rect(430, 176, 1140, 34, "#1f2c44", 14) + rect(440, 420, 1120, 8, GOLD) + rect(440, 228, 1120, 6, GOLD)
    car += "".join(rect(x, 260, 110, 130, "#c9dbe2", 8) + rect(x, 260, 110, 130, "none", 8, f'stroke="{GOLD}" stroke-width="6"') for x in (500, 660, 1290, 1420))
    car += rect(860, 232, 340, 338, "#16243c") + rect(870, 240, 320, 325, "#a9c4d0", 0, op(.35)) + "".join(line(x, 232, x, 560, GOLD, 8) for x in (860, 1200))
    b += car + rect(0, 570, W, 60, "#3a3638") + "".join(circ(x, 590, 46, "#1e1c20") + circ(x, 590, 16, "#4a474e") for x in (560, 690, 1330, 1460))
    b += rect(0, 620, W, 280, "#8d8478") + "".join(line(x, 620, x * 1.6 - 480, 900, "#6e665c", 3) for x in range(0, 1700, 130))
    b += rect(910, 590, 240, 22, "#2a2830") + rect(880, 620, 300, 22, "#2a2830")
    b += person(1030, 640, 1.42, -1, "kvashnin", "#8a8a8e", "down", hat="hat")
    b += person(250, 850, 1.2, 1, "eng", "#2f3b4c", "front", hat="cap") + person(420, 866, 1.25, 1, "lean", "#34332e", "down") + person(590, 846, 1.18, 1, "eng", "#4a3a30", "down")
    b += person(1500, 862, 1.25, -1, "eng", "#2d3040", "down", hat="cap") + lady(1330, 856, 1.15, -1) + cloaked(120, 884, 1.0, 1)
    return svg(b)


def the_service():
    b = vgrad(0, 0, W, 560, "#2f6fae", "#8fc0dc", "#e4ecdc") + works(500, 71, False, "#c6c8c6") + rect(0, 500, W, 400, "#b7a27c")
    b += crowd(72, 600, 140, 0, 1600, .85, "#4a4038") + crowd(73, 650, 110, 0, 1600, 1.0, "#342c28")
    r = R(74)
    for x in (110, 210, 310, 410, 1190, 1290, 1390, 1490):
        b += worker(x + r.uniform(-14, 14), 760 + r.uniform(-12, 18), 1.0, 1 if x < 800 else -1, r.choice(("#4a4038", "#3a3a42", "#54463a")), "down", "#e8e2d2", cap=False)
    b += poly([(380, 790), (1220, 790), (1330, 900), (270, 900)], "#5a4432") + poly([(400, 806), (1200, 806), (1270, 900), (330, 900)], "#33251c")
    b += rect(830, 660, 190, 12, "#8a7a62") + path("M830 660 L1020 660 L1040 770 L812 770 Z", "#f2efe4") + rect(905, 590, 10, 70, GOLD) + rect(884, 608, 52, 10, GOLD) + rect(950, 634, 56, 24, "#7a1f24", 4) + path("M848 660 C850 628 890 628 892 660 Z", "#aab0b6")
    pr = man(0, 0, 1, 1, "peasant", "#2f6a48", "#1d1a1c", "#1d1a1c", "up") + path("M-26 -196 L34 -196 L48 -20 L-42 -20 Z", "#3a7a54") + "".join(path(f"M{a} {b_} h16 m-8 -8 v16", "none", GOLD, 4) for a, b_ in ((-14, -160), (14, -122), (-18, -84), (16, -50))) + path("M-20 -198 L28 -198 L4 -130 Z", "none", GOLD, 5)
    pr += path("M-20 -244 C-30 -290 34 -296 34 -250 C10 -262 -4 -250 -6 -200 L-30 -196 Z", "#6a6258")
    b += g(pr, 690, 790, 1.15) + person(1100, 790, 1.12, -1, "kvashnin", "#6a6a70", "down")
    return svg(b)


def blowing_in():
    b = vgrad(0, 0, W, H, "#1c1820", "#3a2a30", "#5a3a30") + glow(560, 650, 720, "#ff9a30", .8)
    b += rect(0, 80, 600, 640, "#2c2830") + "".join(rect(0, y, 600, 14, "#1a171d") for y in range(120, 640, 130)) + "".join(circ(x, y + 30, 5, "#4a454e") for x in range(30, 590, 56) for y in range(120, 640, 130))
    b += rect(0, 620, 620, 130, "#4a403a") + circ(540, 640, 46, "#1a1010") + circ(540, 640, 30, "#fff2b8") + glow(540, 640, 190, "#ffe080", .95)
    b += rect(0, 750, W, 150, "#6a5236") + path("M530 660 C640 660 660 730 720 770 C900 840 1100 800 1600 850 L1600 900 L1100 900 C900 870 700 880 640 790 C600 730 560 690 520 672 Z", "#ff9a28")
    b += path("M536 662 C630 670 660 740 730 786 C900 850 1100 822 1600 872", "none", "#fff0a8", 16) + sparks(81, 560, 640, 480, 420, 220)
    b += line(560, 640, 1130, 590, "#8a8c94", 14)
    for x, c in ((760, "#3a302c"), (900, "#2e2a34"), (1040, "#40322a")):
        b += worker(x, 760, 1.25, -1, c, "out")
    b += person(1330, 800, 1.2, -1, "eng", "#22242e", "up", hat="cap") + person(1470, 812, 1.2, -1, "kvashnin", "#3a3a42", "up", hat="hat")
    return svg(b)


def the_riders():
    b = vgrad(0, 0, W, 560, "#5f8fc4", "#b9d2df", "#efe8cc") + clouds(91, 12, 40, 210, cols=("#f6f5ee", "#dfe6e6"))
    b += hill(450, "#98a074", 92) + g(works(600, 93, False, "#b9bcbc"), 20, 300, .3) + hill(520, "#b09a5a", 94) + rect(0, 610, W, 290, "#968046")
    b += path("M760 540 C700 640 420 720 120 900 L1380 900 C1080 760 860 660 800 540 Z", "#c2a878") + stubble(95, 640, 900, 150, "#cfb268") + poplar(1480, 620, 1.0, 96, ("#b9903a", "#a57a30", "#caa348")) + willow(90, 660, 1.0, 97)
    b += rider(460, 830, 1.42, 1, "#7a4222") + rider(1080, 826, 1.45, -1, "#8a4a20", "lady", "#22503c", "#22503c") + rider(1470, 640, .55, -1, "#e4ddd0", "lean", "#4a4438")
    return svg(b)


def the_train():
    b = vgrad(0, 0, W, 600, "#4a4a7a", "#d8786a", "#ffd58a") + glow(1350, 480, 560, "#ffd070", .8) + circ(1350, 500, 74, "#fff0b0") + clouds(101, 14, 40, 260, cols=("#b96a72", "#e89a72", "#6a5a80"))
    b += hill(520, "#5a5a48", 102) + "".join(crown(x, 520, 80, 70, ("#8a6a30", "#a57a30", "#5f6a38"), 103 + x, 40) for x in range(60, 1600, 210))
    b += rect(0, 660, W, 240, "#5d5248") + rect(0, 706, W, 12, "#2a2624") + "".join(rect(x, 720, 46, 14, "#3a2a20") for x in range(10, 1600, 92))
    loco = rect(170, -250, 560, 130, "#23242c", 60) + rect(160, -130, 640, 46, "#2e2f38") + rect(690, -340, 210, 260, "#2a2b34", 10) + rect(730, -306, 100, 90, "#ffd98a", 8) + rect(668, -360, 256, 30, "#181920", 8)
    loco += poly([(230, -248), (214, -360), (296, -360), (280, -248)], "#1b1c22") + rect(200, -376, 110, 22, "#1b1c22", 6) + ell(430, -248, 48, 40, "#b98a3a") + circ(170, -185, 68, "#1b1c22") + glow(150, -190, 100, "#ffe9a0", .9) + circ(140, -190, 22, "#fff4c8") + poly([(70, -20), (190, -90), (190, -20)], "#8a3a2a")
    loco += "".join(line(x, -250, x, -120, "#c79a4a", 8) for x in (330, 470, 620))
    for cx, rr in ((260, 46), (380, 46), (500, 62), (640, 62), (780, 62)):
        loco += circ(cx, -rr, rr, "#141418") + circ(cx, -rr, rr * .72, "none", 'stroke="#a8473a" stroke-width="9"') + "".join(line(cx, -rr, cx + rr * .7 * math.cos(k * .785), -rr + rr * .7 * math.sin(k * .785), "#a8473a", 5) for k in range(8))
    loco += line(500, -62, 780, -62, "#b9bec4", 12)
    r = R(104)
    def garland(x0, y0, x1, y1, sag):
        out = ""
        for k in range(41):
            t = k / 40
            x, y = x0 + (x1 - x0) * t, y0 + (y1 - y0) * t + 4 * sag * t * (1 - t)
            out += ell(x + r.uniform(-7, 7), y + r.uniform(-7, 7), 17, 10, r.choice(("#3f6a34", "#56803e", "#2f5430")), f'transform="rotate({r.uniform(0,180):.0f} {x:.0f} {y:.0f})"')
            if k % 4 == 2:
                c = r.choice(("#d8405a", "#e9a0c0", "#f2e8e0", "#e8a22a", "#8a5ab0"))
                out += "".join(circ(x + 9 * math.cos(a), y + 9 * math.sin(a), 7, c) for a in (0, 1.26, 2.5, 3.8, 5.0)) + circ(x, y, 5, "#f2c84a")
        return out
    loco += garland(190, -230, 440, -225, 45) + garland(440, -225, 690, -235, 45) + garland(255, -360, 470, -270, 40) + garland(470, -270, 700, -345, 34) + garland(670, -352, 924, -352, 30) + garland(200, -125, 690, -125, 26)
    for x, c in ((300, "#c8342a"), (560, "#2a5ab0"), (900, "#f2f0e6")):
        loco += line(x, -250, x, -410, "#2a2018", 6) + path(f"M{x} -410 q40 -18 80 0 l0 44 q-40 -18 -80 0 Z", c)
    b += smoke(400, 300, 1.4, 105, "#efe6e0", 1, .8, 10) + g(loco, 40, 700, 1.0)
    for x in (990, 1420):
        b += rect(x, 420, 410, 230, "#33486a", 18) + rect(x - 6, 408, 422, 24, "#222c40", 10) + "".join(rect(x + 30 + k * 96, 460, 66, 80, "#ffe2a0", 6) for k in range(4)) + "".join(circ(x + a, 664, 36, "#18181e") for a in (60, 140, 290, 360))
    b += rect(0, 770, W, 130, "#8a7a68") + person(180, 880, .9, 1, "eng", "#2a2c38", "up", hat="cap") + lady(330, 884, .9, 1, "#d8c0d8") + person(1220, 884, .9, -1, "lean", "#34302a", "up") + lady(1360, 880, .9, -1, "#e9d68a") + person(1500, 888, .9, -1, "eng", "#3a2e2a", "front")
    return svg(b)


def the_women():
    b = vgrad(0, 0, W, 520, "#7a8ab0", "#e0b890", "#f2d9a0") + glow(200, 420, 500, "#ffd890", .6)
    b += rect(980, 100, 620, 500, "#b79a72") + poly([(950, 102), (980, 46), (1600, 46), (1600, 102)], "#6a4038") + "".join(window(1050 + k * 180, 190, 90, 160, rect(1050 + k * 180, 190, 90, 160, "#4a5560"), "#efe2c4") for k in range(3)) + rect(0, 520, W, 380, "#a08a6e")
    carriage = path("M-150 -190 L130 -190 L110 -80 L-120 -80 Z", "#2a1c1a") + path("M-150 -190 C-190 -260 -120 -300 -80 -250 L-90 -190 Z", "#1c1414") + "".join(circ(a, -60, 62, "none", 'stroke="#1a1210" stroke-width="12"') + "".join(line(a, -60, a + 60 * math.cos(k * .785), -60 + 60 * math.sin(k * .785), "#1a1210", 5) for k in range(8)) for a in (-100, 90))
    b += horse(560, 640, .95, -1, "#a8a6a0", False) + g(carriage, 320, 660, 1.0)
    b += person(800, 760, 1.6, 1, "kvashnin", "#8a8a8e", "front", hat="hat")

    def kneeling(x, y, s, flip, dress, scarf, child=False):
        w_ = path("M-60 0 C-66 -50 -30 -70 -20 -130 L28 -132 C34 -80 56 -40 60 0 Z", dress) + circ(8, -156, 24, SKIN) + circ(30, -154, 4, SKIN) + circ(20, -161, 2.6, INK) + path("M18 -144 q6 -4 11 0", "none", "#8a4a3a", 3)
        w_ += path("M-20 -152 C-26 -196 34 -200 34 -164 C12 -174 -2 -162 0 -134 L-30 -112 Z", scarf)
        w_ += path("M4 -112 L44 -86 L82 -124", "none", INK, 19, op(.25)) + path("M4 -112 L44 -86 L82 -124", "none", dress, 15) + circ(84, -126, 9, SKIN)
        if child:
            w_ += ell(74, -108, 20, 34, "#efe6d2", 'transform="rotate(34 74 -108)"') + circ(92, -138, 14, SKIN)
        return g(w_, x, y, s, flip)

    r = R(111)
    cols = (("#7a3b3b", "#d8d0c0"), ("#3f5a6a", "#b0483a"), ("#5a4a6a", "#e2c25a"), ("#6a6a42", "#ece6d8"), ("#8a5a32", "#4a6a8a"))
    for i, (x, y, s, f) in enumerate(((420, 740, .95, 1), (1190, 730, .95, -1), (1370, 750, 1.0, -1), (1530, 742, .95, -1), (230, 800, 1.15, 1), (480, 850, 1.3, 1), (1110, 840, 1.3, -1), (1400, 870, 1.35, -1), (90, 880, 1.3, 1))):
        d, sc = cols[i % 5]
        b += kneeling(x, y, s, f, d, sc, i in (1, 4, 6))
    return svg(b)


def the_ball():
    b = vgrad(0, 0, W, H, "#070a1c", "#141c36", "#233047") + stars(121, 120, 260) + "".join(crown(x, 420 + (x % 3) * 20, 130, 170, ("#1d3a30", "#27483a", "#16302a"), x, 60) for x in range(0, 1700, 190))
    b += rect(0, 560, W, 340, "#9a8260") + ell(800, 700, 800, 150, "#b59a72")
    b += glow(70, 150, 520, "#cfe4ff", .75) + glow(1530, 150, 520, "#cfe4ff", .75) + "".join(rect(x - 6, 150, 12, 470, "#20242c") + circ(x, 150, 24, "#f4f9ff") for x in (70, 1530))
    pav = poly([(540, 260), (800, 140), (1060, 260)], "#7a2e34") + rect(560, 260, 480, 22, "#efe2c4") + "".join(rect(x, 282, 18, 300, "#e2d4b4") for x in (570, 680, 791, 902, 1012)) + rect(588, 282, 424, 270, "#ffd58a", 0, op(.35))
    pav += line(800, 140, 800, 80, "#20242c", 6) + path("M800 80 q36 -16 72 0 l0 36 q-36 -16 -72 0 Z", "#c8342a")
    b += pav + crowd(122, 590, 20, 600, 1000, .9, "#4a3440", False)
    b += string_of_lanterns(0, 70, 570, 190, 50, 8) + string_of_lanterns(2, 1030, 1530, 190, 50, 8) + string_of_lanterns(1, 570, 1030, 290, 24, 9)
    for x, y, s, c, d in ((330, 800, 1.0, "#22242e", "#e8a0b0"), (700, 760, .9, "#2a2230", "#b8d0e8"), (1260, 820, 1.05, "#1f2430", "#e9d68a"), (1010, 730, .8, "#30281e", "#d8d0e8")):
        b += lady(x + 62 * s, y, s, -1, d, False) + person(x - 42 * s, y + 4, s, 1, "eng", c, "front")
    b += cloaked(100, 872, 1.25, 1)
    return svg(b)


def the_toast():
    b = vgrad(0, 0, W, H, "#1a1c34", "#3a2c40", "#6a4438") + glow(800, 330, 600, "#ffd080", .55) + "".join(crown(x, 260, 140, 190, ("#1d3a30", "#27483a", "#16302a"), x + 5, 50) for x in (40, 240, 1360, 1560))
    b += string_of_lanterns(3, -40, 800, 60, 46, 11) + string_of_lanterns(1, 800, 1640, 60, 46, 11)
    for x, who, c in ((190, "eng", "#2a2e3c"), (370, "lean", "#3a322a"), (1220, "eng", "#2d2a38"), (1420, "eng", "#3a2e2a")):
        b += person(x, 800, 1.2, 1 if x < 800 else -1, who, c, "front")
    b += lady(560, 800, 1.15, 1, "#e9d68a") + lady(1060, 800, 1.15, -1, "#d8b0c8")
    b += person(800, 830, 1.62, 1, "kvashnin", "#1f2028", "up", shirt="#f2efe4") + goblet(924, 392, 1.5)
    b += rect(0, 640, W, 26, "#f2eee2") + path("M0 666 L1600 666 L1600 900 L0 900 Z", "#ded8c8") + "".join(path(f"M{x} 670 q20 120 -6 230", "none", "#c2bba8", 8) for x in range(90, 1600, 190))
    for x in (80, 300, 500, 1100, 1310, 1520):
        b += goblet(x, 640, 1.2) + bottle(x + 70, 646, 1.0, "#2f4a34" if x % 3 else "#5a2a20") + ell(x - 46, 650, 44, 9, "#c9c4b6")
    for x in (660, 960):
        b += rect(x - 5, 500, 10, 140, GOLD) + ell(x, 640, 34, 9, GOLD) + "".join(line(x + d, 500, x + d, 462, "#efe9da", 9) + glow(x + d, 448, 40, "#ffd070", .95) + ell(x + d, 450, 5, 12, "#fff0b0") for d in (-36, 0, 36)) + path(f"M{x-36} 500 Q{x} 540 {x+36} 500", "none", GOLD, 9)
    b += rect(10, 776, 190, 24, "#4a2e18", 8) + line(28, 790, 20, 900, "#4a2e18", 18) + line(182, 790, 190, 900, "#4a2e18", 18) + rect(4, 560, 24, 236, "#4a2e18", 10) + rect(4, 560, 70, 26, "#4a2e18", 10)
    b += seated(120, 900, 1.5, 1, "bobrov", "#2e3444", "#2d2b30", "down", slippers="#151314") + g(face("bobrov", 6, -92 - 102 - 19), 120, 900, 1.5, 1)
    return svg(b)


def the_fire():
    b = vgrad(0, 0, W, 660, "#14080e", "#5a1414", "#e86a20") + glow(1080, 470, 720, "#ff9a2a", .85)
    b += smoke(700, 330, 2.0, 131, "#2a1418", 1, .85) + works(520, 132, True, "#3a1c20")
    b += "".join(flame(x, 520, s, 133 + x) for x, s in ((960, 1.3), (1080, 1.9), (1220, 1.5), (1340, 1.0), (880, .8))) + sparks(134, 1100, 420, 520, 380, 160)
    b += rect(0, 520, W, 380, "#1c1014") + path("M0 600 L1600 560 L1600 640 L0 700 Z", "#2a1a18") + crowd(135, 600, 130, 0, 1600, .7, "#0c080a") + crowd(136, 632, 90, 0, 1600, .8, "#100a0c")
    b += rect(0, 700, W, 200, "#3a1410") + vgrad(0, 700, W, 200, "#8a2c14", "#1c0a0c")
    r = R(137)
    b += "".join(rect(r.gauss(1080, 260), r.uniform(712, 880), r.uniform(30, 150), 5, r.choice(("#ffb040", "#ff7a20", "#ffd878")), 3, op(f"{r.uniform(.35, .85):.2f}")) for _ in range(120))
    b += path("M-20 900 L-20 760 C180 740 380 790 520 900 Z", "#0e090b")
    b += horse(300, 846, .72, -1, "#120c0e", False) + cart(150, 850, .9) + person(470, 884, 1.0, 1, "bobrov", "#0e090b", "up", legs="#0e090b")
    return svg(b)


def the_boiler():
    b = rect(0, 0, W, H, "#1a1416") + "".join(rect((row % 2) * 45 + k * 90, row * 42, 82, 34, "#2a1e1e") for row in range(17) for k in range(-1, 19))
    for x in (330, 800, 1270):
        b += rect(x - 215, 60, 430, 360, "#34343c", 170) + "".join(circ(x + 190 * math.cos(k / 4), 240 + 160 * math.sin(k / 4), 7, "#55555f") for k in range(26)) + path(f"M{x-120} 90 C{x-190} 170 {x-190} 300 {x-130} 380", "none", "#6a6a76", 18, op(.5))
    b += path("M330 70 L330 20 L1270 20 L1270 70 M800 70 L800 0", "none", "#4a4a54", 30) + circ(1140, 250, 54, "#e8e2d0") + circ(1140, 250, 54, "none", f'stroke="{GOLD}" stroke-width="10"') + line(1140, 250, 1172, 212, "#a0241c", 7)
    b += rect(0, 420, W, 330, "#4a302a") + "".join(rect((row % 2) * 60 + k * 120, 430 + row * 40, 112, 32, "#57382f") for row in range(8) for k in range(-1, 14))
    for x in (560, 1040):
        b += glow(x, 620, 360, "#ffd070", .85) + path(f"M{x-130} 740 L{x-130} 570 C{x-130} 470 {x+130} 470 {x+130} 570 L{x+130} 740 Z", "#1a0e0c") + path(f"M{x-106} 730 L{x-106} 576 C{x-106} 496 {x+106} 496 {x+106} 576 L{x+106} 730 Z", "#ffc048") + flame(x, 730, 1.55, x) + ell(x + 190, 600, 36, 106, "#2a2428")
    b += rect(0, 744, W, 156, "#171112")
    b += path("M1250 900 C1300 760 1440 700 1620 690 L1620 900 Z", "#0c0a0d") + "".join(poly([(x, y), (x + 34, y - 30), (x + 66, y - 4), (x + 40, y + 20)], "#1e1a22") for x, y in ((1300, 850), (1380, 790), (1470, 740), (1500, 830), (1430, 870), (1540, 760)))
    b += g(man(0, 0, 1, 1, "bobrov", "#24222a", "#1d1b20", "#0e0c0e", "out") + face("bobrov", 5, -235), 210, 866, 1.75, 1)
    b += line(330, 680, 520, 618, "#5a3a20", 16) + path("M506 604 L560 590 L580 628 L526 640 Z", "#8a8c94") + sparks(141, 560, 660, 190, 150, 50)
    return svg(b)


def the_hospital():
    b = rect(0, 0, W, H, "#c9bfa8") + rect(0, 0, W, 660, "#b9ae94") + floor(680, "#7a5a3c", "#5a3e28")
    out = vgrad(1020, 90, 420, 420, "#6a7a96", "#c8b4a8", "#f0d8a8") + circ(1180, 420, 44, "#f2e4b0", op(.9)) + g(works(600, 151, False, "#8a8488"), 1010, 250, .34) + rect(1020, 454, 420, 60, "#6e6258")
    b += window(1020, 100, 420, 400, out, "#efe6d2", "#e8e0cc") + glow(1220, 320, 520, "#ffe8b0", .35)
    b += rect(70, 170, 260, 470, "#6a4a32", 6) + rect(90, 190, 220, 250, "#a8bcb8") + "".join(rect(100, y, 200, 8, "#6a4a32") + "".join(bottle(x, y, .55, c) for x, c in ((130, "#5a3a20"), (170, "#2f4a34"), (215, "#3a4a6a"), (262, "#5a3a20"))) for y in (268, 352, 436)) + line(200, 190, 200, 440, "#6a4a32", 8)
    b += rect(420, 560, 640, 100, "#4a3a30", 18) + rect(410, 470, 90, 200, "#4a3a30", 30) + line(450, 660, 450, 730, "#22140f", 18) + line(1030, 660, 1030, 730, "#22140f", 18)
    b += ell(548, 524, 62, 30, "#efe9da") + path("M580 560 C620 490 760 500 870 520 L1040 540 L1042 572 L580 580 Z", "#3f4350") + path("M860 540 L1046 556", "none", "#2d2b30", 44) + path("M1030 534 L1072 530 L1080 578 L1036 580 Z", "#151314")
    b += circ(566, 496, 34, SKIN) + face("bobrov", 566, 496) + path("M573 492 q8 7 16 0", "none", INK, 3) + rect(534, 462, 66, 17, "#e4ecee", 8) + path("M640 540 L720 580 L792 590", "none", "#3f4350", 24) + circ(800, 592, 12, SKIN)
    b += rect(268, 590, 130, 18, "#3a2414", 6) + line(284, 600, 276, 730, "#3a2414", 14) + line(384, 600, 390, 730, "#3a2414", 14) + rect(262, 420, 18, 190, "#3a2414", 8)
    b += g(seated(0, 0, 1, 1, "medic", "#e8e4d8", "#3a3a44", "up", slippers="#1d1a1c") + face("medic", 6, -92 - 106 - 22), 340, 720, 1.4, 1) + ell(458, 476, 30, 17, "#f4f2ea")
    b += rect(1140, 640, 220, 16, "#5a3e28") + line(1160, 650, 1160, 760, "#3a2414", 14) + line(1340, 650, 1340, 760, "#3a2414", 14) + path("M1180 640 C1184 600 1290 600 1296 640 Z", "#dfe6e4") + ell(1238, 610, 56, 8, "#8aa0b0") + rect(1300, 620, 50, 20, "#1c1a1e", 4)
    return svg(b)


PICTURES = {"01_works": the_works, "02_rail_shop": rail_shop, "03_ride": the_ride, "04_balcony": the_balcony, "05_window": night_window, "06_station": the_station,
            "07_service": the_service, "08_blowing_in": blowing_in, "09_riders": the_riders, "10_train": the_train, "11_women": the_women, "12_ball": the_ball,
            "13_toast": the_toast, "14_fire": the_fire, "15_boilers": the_boiler, "16_hospital": the_hospital}


def cover(title, author, sub, size):
    """3000x3000: the works at night, the great blast furnace burning, one small man before it."""
    b = vgrad(0, 0, 3000, 3000, "#0e0a14", "#2a101a", "#8a2414", "#e8701e", "#2a0e10") + stars(161, 160, 900, 3000, 2.0)
    b += glow(1500, 1900, 1400, "#ff8a20", .85) + smoke(1300, 1500, 4.2, 162, "#241018", -1, .7) + smoke(1800, 1560, 4.2, 163, "#241018", 1, .7)
    b += g(works(600, 164, True, "#2e141c"), 0, 1280, 1.875)
    b += furnace(1500, 2460, 3.0, "#141016") + rect(0, 2440, 3000, 560, "#140a0e") + glow(1500, 2250, 420, "#ffd060", .95) + rect(1455, 2170, 90, 140, "#ffe9a0", 40)
    b += path("M1470 2300 C1500 2500 1300 2640 1480 2760 C1700 2900 1600 2960 1640 3000 L1900 3000 C1860 2900 1900 2820 1700 2720 C1560 2620 1640 2480 1540 2300 Z", "#ff8a28") + path("M1505 2300 C1540 2520 1400 2640 1580 2750 C1780 2870 1720 2940 1760 3000", "none", "#ffe9a0", 22)
    b += sparks(165, 1500, 2300, 900, 700, 240) + crowd(166, 2720, 70, 0, 1150, 2.0, "#0a0608") + crowd(167, 2720, 55, 2050, 3000, 2.0, "#0a0608")
    b += person(880, 2990, 2.5, 1, "bobrov", "#07050a", "down", legs="#07050a", hat="hat")
    txt = '<g font-family="Lora, Georgia, serif" text-anchor="middle">'
    txt += f'<text x="1500" y="300" font-size="100" letter-spacing="30" fill="#e3c27a">{author}</text>'
    txt += f'<text x="1500" y="720" font-size="{size}" font-weight="700" fill="{CREAM}">{title}</text>'
    txt += rect(1270, 830, 460, 7, GOLD) + rect(1370, 862, 260, 3, GOLD) + f'<text x="1500" y="1000" font-size="88" letter-spacing="18" fill="{CREAM}" opacity=".85">{sub}</text></g>'
    return svg(b + txt, 3000, 3000, vignette=False)


if __name__ == "__main__":
    os.makedirs("art", exist_ok=True)
    for name, f in PICTURES.items():
        _ids[0] = 0
        open(f"art/{name}.svg", "w", encoding="utf-8").write(f())
    for fn, a in (("cover", ("Moloch", "ALEXANDER KUPRIN", "A TALE · 1896", 440)), ("cover_ru", ("Молох", "АЛЕКСАНДР КУПРИН", "ПОВЕСТЬ · 1896", 440))):
        _ids[0] = 0
        open(f"art/{fn}.svg", "w", encoding="utf-8").write(cover(*a))
    print(len(PICTURES), "pictures + 2 covers")

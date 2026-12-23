#!/usr/bin/env python3
"""Illustrations and covers for Lermontov's "The Demon": night blues and violets, the snows of the Caucasus, Georgian roofs and churches.
Deaths are shown with restraint (no blood, no bodies of the fallen; the dead bride lies among flowers).
Run in this folder:  python make_art_demon.py [--png]"""
import math, os, random, subprocess, sys

REG = {}     # name -> (function, alt text, camera focus points, effect)
R = random.Random
SKIN, PALE, INK, GOLD, SNOW = "#e8bd98", "#e4dcea", "#17121f", "#e6b84c", "#eef2fb"
CRIM, WHITE, WOOD, DWOOD, STONE, STONE2 = "#a8323c", "#f4f1ea", "#7a5036", "#43291f", "#c9b49a", "#9c8672"


def art(name, alt, focus, fx=None):
    def deco(fn):
        REG[name] = (fn, alt, focus, fx)
        return fn
    return deco


def svg(body, stops, w=1600, h=900):
    g = "".join(f'<stop offset="{i/(len(stops)-1):.2f}" stop-color="{c}"/>' for i, c in enumerate(stops))
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}"><defs><linearGradient id="sky" x1="0" y1="0" x2="0" y2="1">{g}</linearGradient>'
            '<radialGradient id="gl"><stop offset="0" stop-color="#ffd98a" stop-opacity=".75"/><stop offset="1" stop-color="#ffd98a" stop-opacity="0"/></radialGradient>'
            '<radialGradient id="wl"><stop offset="0" stop-color="#fff" stop-opacity=".7"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></radialGradient>'
            '<radialGradient id="vl"><stop offset="0" stop-color="#8a5ad0" stop-opacity=".6"/><stop offset="1" stop-color="#8a5ad0" stop-opacity="0"/></radialGradient>'
            f'</defs><rect width="{w}" height="{h}" fill="url(#sky)"/>{body}</svg>')


def rect(x, y, w, h, f, rx=0, op=1):
    return f'<rect x="{x:.0f}" y="{y:.0f}" width="{w:.0f}" height="{h:.0f}" rx="{rx}" fill="{f}" opacity="{op}"/>'


def circ(x, y, r, f, op=1):
    return f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{r}" fill="{f}" opacity="{op}"/>'


def ell(x, y, rx, ry, f, op=1, rot=0):
    return f'<ellipse cx="{x:.0f}" cy="{y:.0f}" rx="{rx}" ry="{ry}" fill="{f}" opacity="{op}" transform="rotate({rot} {x:.0f} {y:.0f})"/>'


def path(d, f="none", stroke=None, sw=0, op=1):
    s = f' stroke="{stroke}" stroke-width="{sw}" stroke-linecap="round" stroke-linejoin="round"' if stroke else ""
    return f'<path d="{d}" fill="{f}" opacity="{op}"{s}/>'


def at(x, y, s, body, flip=1, rot=0, op=1):
    return f'<g transform="translate({x} {y}) rotate({rot}) scale({s*flip} {s})" opacity="{op}">{body}</g>'


def glow(x, y, r, kind="gl", op=1):
    return circ(x, y, r, f"url(#{kind})", op)


def stars(seed, n, h=560, w=1600, op=.9, big=3.2):
    r = R(seed)
    out = "".join(circ(r.uniform(0, w), r.uniform(0, h), round(r.uniform(1, big), 1), "#fff4d8", round(r.uniform(.4, op), 2)) for _ in range(n))
    return out + "".join(sparkle(r.uniform(40, w - 40), r.uniform(30, h * .8), r.uniform(8, 16)) for _ in range(n // 22))


def sparkle(x, y, k, c="#fff4d8", op=.9):
    return path(f"M{x:.0f} {y-k:.0f} Q{x:.0f} {y:.0f} {x+k:.0f} {y:.0f} Q{x:.0f} {y:.0f} {x:.0f} {y+k:.0f} Q{x:.0f} {y:.0f} {x-k:.0f} {y:.0f} Q{x:.0f} {y:.0f} {x:.0f} {y-k:.0f}Z", c, None, 0, op)


def moon(x, y, r=60):
    return glow(x, y, r * 4, "wl", .55) + circ(x, y, r, "#fbf3d6") + circ(x - r * .3, y - r * .2, r * .18, "#e6dcc0", .8) + circ(x + r * .25, y + r * .3, r * .12, "#e6dcc0", .8)


def clouds(y, c, op=.7, seed=1, x0=0, x1=1600):
    r = R(seed)
    out = ""
    x = x0
    while x < x1:
        w = r.uniform(180, 340)
        out += ell(x, y + r.uniform(-24, 24), w / 2, r.uniform(26, 48), c, op)
        x += w * .6
    return out


def ridge(seed, base, peak, c, snow=None, n=7, x0=-100, x1=1700, bottom=900):
    """A chain of jagged mountains; with `snow` every summit gets a white cap."""
    r = R(seed)
    step = (x1 - x0) / n
    pts, tops = [(x0, base)], []
    for i in range(n):
        tx, ty = x0 + step * (i + r.uniform(.35, .65)), peak + r.uniform(-10, (base - peak) * .45)
        tops.append((len(pts), tx, ty))
        pts += [(tx, ty), (x0 + step * (i + 1), base - r.uniform(0, (base - ty) * .35))]
    out = path("M" + " L".join(f"{x:.0f} {y:.0f}" for x, y in pts) + f" L{x1} {bottom} L{x0} {bottom}Z", c)
    if snow:
        for i, tx, ty in tops:
            (ax, ay), (bx, by) = pts[i - 1], pts[i + 1]
            l = (tx + (ax - tx) * .36, ty + (ay - ty) * .36)
            q = (tx + (bx - tx) * .36, ty + (by - ty) * .36)
            out += path(f"M{tx:.0f} {ty:.0f} L{q[0]:.0f} {q[1]:.0f} L{tx+(q[0]-tx)*.45:.0f} {q[1]-12:.0f} L{tx:.0f} {q[1]+10:.0f} L{tx+(l[0]-tx)*.5:.0f} {l[1]-14:.0f} L{l[0]:.0f} {l[1]:.0f}Z", snow)
    return out


def kazbek(x, y, s=1.0, rock="#5a6396", snow=SNOW, shade="#b8c2e6"):
    """The great two-shouldered dome; (x, y) is the middle of its foot, about 620 high."""
    g = path("M-620 0 L-330 -300 L-230 -330 L-70 -560 Q0 -640 80 -565 L200 -410 L300 -390 L640 0Z", rock)
    g += path("M-262 -285 L-230 -330 L-70 -560 Q0 -640 80 -565 L200 -410 L262 -396 L212 -340 L150 -362 L100 -270 L50 -380 L-10 -300 L-60 -392 L-120 -260 L-160 -320 L-215 -262Z", snow)
    g += path("M0 -602 Q44 -590 80 -565 L200 -410 L262 -396 L212 -340 L150 -362 L100 -270 L50 -380 Q60 -500 0 -602Z", shade)
    return at(x, y, s, g)


def wing(c1, c2, c3, span=1.0, lift=0):
    """One wing spreading to the left from the shoulder at (0, 0)."""
    top = f"M0 -6 C-90 {-130-lift} -220 {-190-lift} {-390*span:.0f} {-150-lift}"
    g = path(top + f" C{-330*span:.0f} -96 {-330*span:.0f} -52 {-372*span:.0f} -14 C-300 -34 -276 6 -292 52 C-236 22 -204 56 -212 108 C-158 66 -128 100 -122 150 C-90 96 -42 104 0 46Z", c1)
    g += path(top.replace("M0 -6", "M0 -2") + " C-300 -102 -250 -92 -262 -44 C-210 -70 -182 -30 -184 8 C-140 -26 -112 6 -104 44 C-78 4 -38 14 0 30Z", c2)
    g += path(f"M-4 -8 C-80 {-112-lift*.8} -180 {-160-lift*.9} {-320*span:.0f} {-148-lift}", "none", c3, 9, .75)
    g += "".join(path(f"M{a} {b} Q{a-46} {b+34} {a-66} {b+80}", "none", c3, 3.5, .5) for a, b in ((-70, -62), (-130, -92), (-196, -116 - lift // 2), (-256, -130 - lift)))
    return g


def face(cx, cy, skin, hair, mood="calm", eyes=INK):
    g = ell(cx, cy, 25, 31, skin)
    if mood in ("closed", "bowed", "sleep"):
        g += path(f"M{cx-17} {cy-1} q7 6 13 0 M{cx+4} {cy-1} q7 6 13 0", "none", INK, 3)
    else:
        g += ell(cx - 10, cy - 2, 4.2, 5, eyes) + ell(cx + 10, cy - 2, 4.2, 5, eyes) + circ(cx - 9, cy - 4, 1.4, "#fff") + circ(cx + 11, cy - 4, 1.4, "#fff")
    brows = {"sad": (-12, -17), "bowed": (-12, -17), "stern": (-18, -10), "dark": (-18, -9), "fear": (-13, -19)}.get(mood, (-14, -15))
    g += path(f"M{cx-19} {cy+brows[0]} L{cx-4} {cy+brows[1]} M{cx+19} {cy+brows[0]} L{cx+4} {cy+brows[1]}", "none", hair, 3.5)
    g += path(f"M{cx} {cy+1} L{cx-3} {cy+10} L{cx+2} {cy+11}", "none", "#9a6a5c", 2, .7)
    mouth = {"sad": f"M{cx-8} {cy+21} q8 -6 16 0", "fear": f"M{cx-5} {cy+20} q5 5 10 0", "dark": f"M{cx-9} {cy+19} H{cx+9}", "smile": f"M{cx-9} {cy+17} q9 8 18 0"}.get(mood, f"M{cx-8} {cy+18} q8 5 16 0")
    return g + path(mouth, "none", "#9a3c48", 3.2)


def demon(x, y, s=1.0, arms=((-70, -150), (70, -150)), mood="sad", wings=True, flip=1, rot=0, tilt=0, lift=0, op=1, tail=True, crown=False):
    """The Demon: pale face, long black hair, a robe that ends in dark mist, great violet wings. Feet/mist at (0, 0), about 330 high."""
    g = ""
    if wings:
        g += at(-20, -222, 1, wing("#231b45", "#3b2c6c", "#8a72c8", 1.0, lift)) + at(20, -222, 1, wing("#231b45", "#3b2c6c", "#8a72c8", 1.0, lift), -1)
    hair = "#120d1e"
    g += path("M-30 -288 C-72 -268 -50 -214 -78 -170 C-46 -184 -34 -200 -28 -226 L28 -226 C34 -200 52 -176 84 -168 C56 -214 70 -270 30 -288Z", hair)
    foot = ("L74 -34 C110 -6 140 -14 168 -34 C140 22 80 20 60 -2 C46 30 6 34 -18 8 C-40 28 -80 22 -96 -6Z" if tail else "L82 0 Q0 22 -82 0Z")
    g += path("M-42 -224 Q0 -244 42 -224 L60 -130 " + foot.replace("Z", "") + " L-60 -130Z", "#191232")
    g += path("M-16 -228 L-34 -30 M18 -226 L40 -40", "none", "#4a3a80", 6, .8)
    g += path("M-50 -140 Q0 -124 50 -140", "none", "#7a5ab8", 9)
    for sx, (hx, hy) in zip((-34, 34), arms):
        g += path(f"M{sx} -208 Q{(sx+hx)/2 + (20 if hx > sx else -20)} {(-208+hy)/2 + 18} {hx} {hy}", "none", "#4c3a88", 24) + ell(hx, hy, 11, 13, PALE)
    head = rect(-9, -240, 18, 22, PALE) + face(0, -262, PALE, hair, mood, "#2c1650")
    head += path("M-27 -262 C-34 -304 -6 -302 4 -294 C26 -302 36 -288 27 -258 C24 -280 8 -282 2 -290 C-6 -276 -22 -280 -27 -262Z", hair)
    if crown:
        head += path("M-26 -288 L-20 -312 L-10 -294 L0 -318 L10 -294 L20 -312 L26 -288", "none", "#b8a4e8", 4)
    g += f'<g transform="rotate({tilt} 0 -230)">{head}</g>'
    return at(x, y, s, g, flip, rot, op)


def angel(x, y, s=1.0, arms=((-70, -160), (70, -160)), mood="calm", flip=1, rot=0, lift=40, wingl=True, wingr=True):
    g = glow(0, -190, 270, "gl", .9)
    if wingl:
        g += at(-20, -222, 1, wing("#f6e8c4", "#fffaf0", "#d6a84a", 1.0, lift))
    if wingr:
        g += at(20, -222, 1, wing("#f6e8c4", "#fffaf0", "#d6a84a", 1.0, lift), -1)
    hair = "#d89c3c"
    g += path("M-30 -286 C-58 -262 -44 -226 -56 -196 L56 -196 C44 -226 58 -262 30 -286Z", hair)
    g += path("M-40 -224 Q0 -244 40 -224 L76 -2 Q0 24 -76 -2Z", "#fbf6e8") + path("M-14 -228 L-30 4 M16 -228 L32 4", "none", "#e2c47a", 5)
    g += path("M-44 -136 Q0 -122 44 -136", "none", GOLD, 8)
    for sx, (hx, hy) in zip((-34, 34), arms):
        g += path(f"M{sx} -208 Q{(sx+hx)/2 + (20 if hx > sx else -20)} {(-208+hy)/2 + 18} {hx} {hy}", "none", "#fffaf0", 24) + ell(hx, hy, 11, 12, SKIN)
    g += face(0, -262, "#f2cfae", "#b8782c", mood, "#2a4470")
    g += path("M-27 -262 C-34 -302 34 -302 27 -262 C20 -286 -20 -286 -27 -262Z", hair)
    g += f'<ellipse cx="0" cy="-312" rx="34" ry="8" fill="none" stroke="{GOLD}" stroke-width="6"/>'
    return at(x, y, s, g, flip, rot)


def tamara(x, y, s=1.0, dress="#a8323c", trim=GOLD, arms=((-56, -130), (56, -130)), mood="calm", veil=None, flip=1, rot=0, tilt=0, nun=False, braids=True):
    """Tamara: long dark braids, a little round cap, a Georgian gown (or a convent habit). Feet at (0, 0), about 300 high."""
    hair = "#241418"
    g = ""
    if veil:
        g += path("M-30 -290 C-86 -258 -78 -130 -112 -40 L-40 -70 L40 -70 L112 -40 C78 -130 86 -258 30 -290 Q0 -306 -30 -290Z", veil, None, 0, .93)
    g += path("M-34 -214 Q0 -230 34 -214 L24 -150 L84 0 Q0 20 -84 0 L-24 -150Z", dress)
    if not nun:
        g += path("M0 -214 L0 6", "none", trim, 10) + path("M-80 -6 Q0 14 80 -6", "none", trim, 9) + path("M-28 -150 Q0 -140 28 -150 M0 -146 L-12 -78 M0 -146 L12 -80", "none", trim, 8)
    for sx, (hx, hy) in zip((-28, 28), arms):
        g += path(f"M{sx} -200 Q{(sx+hx)/2 + (18 if hx > sx else -18)} {(-200+hy)/2 + 18} {hx} {hy}", "none", dress, 22) + ell(hx, hy, 10, 12, SKIN)
    head = rect(-8, -234, 16, 20, "#f0cba8")
    if braids and not nun:
        head += "".join(circ(sg * (28 + i * 3), -240 + i * 22, 11 - i * .6, hair) for sg in (-1, 1) for i in range(6))
        head += path("M-46 -112 l-8 22 M46 -112 l8 22", "none", CRIM, 6)
    head += face(0, -256, "#f0cba8", hair, mood, "#2a1410")
    head += path("M-27 -254 C-34 -294 34 -294 27 -254 C22 -278 6 -280 0 -284 C-6 -280 -22 -278 -27 -254Z", hair)
    if nun:
        head += path("M-36 -214 C-50 -268 -40 -300 0 -300 C40 -300 50 -268 36 -214 L26 -230 C34 -268 20 -282 0 -282 C-20 -282 -34 -268 -26 -230Z", "#1d1b2c")
    elif not veil:
        head += path("M-24 -282 Q0 -308 24 -282Z", CRIM) + path("M-25 -281 Q0 -290 25 -281", "none", GOLD, 6)
    else:
        head += path("M-32 -250 C-40 -302 40 -302 32 -250 C28 -282 -28 -282 -32 -250Z", veil)
    if mood not in ("sleep",):
        head += circ(-16, -244, 5, "#e07a70", .4) + circ(16, -244, 5, "#e07a70", .4)
    g += f'<g transform="rotate({tilt} 0 -228)">{head}</g>'
    return at(x, y, s, g, flip, rot)


def man(x, y, s=1.0, coat="#2c4468", trim="#c8d0e0", hat="papakha", hatc="#1c1618", beard=None, hair="#2a1a14", arms=((-62, -120), (62, -120)), mood="calm", flip=1, rot=0, tilt=0, skirt=True):
    g = path("M-30 -60 L-34 0 L-8 0 L-6 -60Z M8 -60 L8 0 L36 0 L30 -60Z", "#1f1620")
    g += path("M-42 -224 Q0 -244 42 -224 L30 -140 L60 -46 Q0 -30 -60 -46 L-30 -140Z", coat) + path("M0 -230 V-40", "none", trim, 5)
    g += path("M-32 -142 Q0 -132 32 -142", "none", "#3a2418", 12) + path("M12 -140 l24 42", "none", "#c8ccd8", 7)
    g += "".join(path(f"M{a} -206 h18", "none", trim, 5) for a in (-30, 12)) + "".join(path(f"M{a} -192 h18", "none", trim, 5) for a in (-30, 12))
    for sx, (hx, hy) in zip((-36, 36), arms):
        g += path(f"M{sx} -208 Q{(sx+hx)/2 + (20 if hx > sx else -20)} {(-208+hy)/2 + 16} {hx} {hy}", "none", coat, 26) + ell(hx, hy, 12, 13, SKIN)
    head = face(0, -262, SKIN, hair, mood)
    head += path("M-26 -262 C-32 -298 32 -298 26 -262 C18 -280 -18 -280 -26 -262Z", hair)
    if beard:
        head += path("M-25 -254 C-30 -206 0 -192 0 -192 C0 -192 30 -206 25 -254 C14 -232 -14 -232 -25 -254Z", beard) + path("M-13 -243 Q0 -251 13 -243", "none", beard, 6)
    else:
        head += path("M-13 -243 Q0 -250 13 -243", "none", hair, 5)
    if hat == "papakha":
        head += path("M-33 -280 C-46 -334 46 -334 33 -280 Q0 -292 -33 -280Z", hatc) + "".join(circ(a, b, 7, hatc) for a, b in ((-30, -304), (-14, -318), (6, -322), (26, -308), (36, -292), (-36, -290)))
    g += f'<g transform="rotate({tilt} 0 -230)">{head}</g>'
    return at(x, y, s, g, flip, rot)


def horse(x, y, s=1.0, col="#d8a038", mane="#7a4a18", flip=1, gallop=False, saddle=True):
    legs = (("M-82 -132 L-150 -84 L-190 -92", "M-52 -130 L-96 -62 L-140 -42", "M66 -132 L132 -96 L148 -40", "M92 -146 L172 -130 L214 -84") if gallop else
            ("M-88 -134 L-100 -66 L-90 0", "M-50 -134 L-44 -68 L-56 0", "M60 -134 L66 -68 L58 0", "M92 -140 L112 -72 L104 0"))
    g = "".join(path(d, "none", col, 20) for d in legs) + "".join(circ(float(d.split("L")[-1].split()[0]), float(d.split("L")[-1].split()[1]), 11, INK) for d in legs)
    g += path("M-108 -184 C-200 -200 -230 -130 -250 -92 C-190 -130 -160 -132 -104 -140Z" if gallop else "M-110 -178 C-176 -178 -178 -110 -166 -50 C-148 -118 -128 -134 -100 -136Z", mane)
    g += ell(0, -158, 120, 54, col) + path("M58 -190 C90 -250 112 -276 138 -296 L206 -250 C214 -226 192 -218 176 -228 L146 -246 C128 -214 120 -180 108 -138Z", col)
    g += path("M132 -292 L136 -328 L156 -298Z", col) + path("M62 -192 C76 -250 108 -292 140 -300 C108 -296 40 -270 22 -208Z", mane) + circ(166, -268, 6, INK)
    g += path("M146 -280 L182 -232 M180 -236 Q110 -200 36 -222", "none", CRIM, 5)
    if saddle:
        g += path("M-58 -202 Q0 -218 54 -202 L66 -122 Q0 -106 -68 -122Z", CRIM) + path("M-66 -128 Q0 -112 62 -128", "none", GOLD, 9) + "".join(path(f"M{a} -116 v24", "none", GOLD, 6) for a in range(-56, 60, 22))
    return at(x, y, s, g, flip)


def camel(x, y, s=1.0, load=CRIM, flip=1):
    col = "#a8764a"
    g = "".join(path(f"M{a} -150 L{a+b} -74 L{a} 0", "none", col, 18) for a, b in ((-76, -12), (-46, 10), (50, -10), (80, 12)))
    g += path("M-110 -160 C-116 -214 -70 -224 -48 -218 C-34 -290 34 -290 50 -218 C86 -214 100 -196 104 -184 C140 -172 148 -230 154 -276 C170 -300 214 -292 216 -272 C214 -258 190 -262 180 -252 C178 -190 164 -128 100 -134 L-90 -128Z", col)
    g += circ(182, -282, 4.5, INK) + path("M-108 -170 q-22 34 -14 70", "none", col, 8)
    g += path("M-62 -222 Q0 -300 62 -222 L72 -150 Q0 -138 -72 -150Z", load) + path("M-68 -176 Q0 -164 68 -176", "none", GOLD, 8) + ell(-46, -226, 34, 22, "#3d6a74") + ell(42, -230, 36, 24, "#c8903c")
    g += circ(150, -170, 11, GOLD)
    return at(x, y, s, g, flip)


def church(x, y, s=1.0, wall="#d8c3a2", roof="#5c5a78", lit=False):
    """A small Georgian cross-domed church: gabled arms, a drum with a conical cap. Ground at (0, 0), about 360 high."""
    w = "#ffd27a" if lit else "#4a3c50"
    g = rect(-140, -140, 280, 140, wall) + path("M-156 -136 L0 -206 L156 -136Z", roof) + rect(-64, -170, 128, 170, "#e6d4b4") + path("M-78 -166 L0 -222 L78 -166Z", roof)
    g += rect(-44, -276, 88, 76, wall) + path("M-56 -272 L0 -352 L56 -272Z", roof) + path("M0 -350 V-386 M-13 -374 H13", "none", GOLD, 6)
    g += "".join(path(f"M{a} -214 v-30 q8 -14 16 0 v30Z", w) for a in (-30, -8, 14))
    g += path("M-16 0 V-56 q16 -26 32 0 V0Z", DWOOD) + "".join(path(f"M{a} -70 v-34 q9 -16 18 0 v34Z", w) for a in (-112, -54, 36, 94))
    g += path("M-9 -104 v-30 q9 -16 18 0 v30Z", w)
    return at(x, y, s, g)


def tower(x, y, s=1.0, wall=STONE, shade=STONE2, win="#40304a"):
    g = path("M-48 0 L-38 -300 H38 L48 0Z", wall) + path("M8 0 L8 -300 H38 L48 0Z", shade) + rect(-48, -320, 96, 22, shade)
    g += "".join(rect(a, -344, 18, 26, wall) for a in (-48, -13, 24)) + "".join(rect(-14, b, 16, 34, win, 8) for b in (-262, -182, -96))
    return at(x, y, s, g)


def poplar(x, y, h=260, c="#274a44"):
    return rect(x - 5, y - 30, 10, 30, DWOOD) + path(f"M{x} {y-h} C{x+h*.16} {y-h*.7} {x+h*.14} {y-h*.16} {x} {y-h*.08} C{x-h*.14} {y-h*.16} {x-h*.16} {y-h*.7} {x} {y-h}Z", c)


def plane(x, y, s=1.0, c="#2f5c46"):
    g = path("M-18 0 C-8 -90 -20 -130 -60 -190 M0 0 V-150 M6 -100 C20 -140 40 -160 64 -190", "none", "#5a3c2c", 24)
    g += "".join(circ(a, b, r, c) for a, b, r in ((-80, -210, 62), (-10, -250, 82), (72, -212, 66), (-40, -190, 50), (40, -186, 48)))
    g += "".join(circ(a, b, 9, "#6a9a5c", .8) for a, b in ((-92, -228), (-40, -274), (8, -300), (54, -246), (96, -208), (-8, -214), (-60, -176)))
    return at(x, y, s, g)


def roses(x, y, seed, n=16, spread=90):
    r = R(seed)
    out = "".join(circ(x + r.uniform(-spread, spread), y + r.uniform(-spread * .5, spread * .2), r.uniform(18, 30), "#2c5844") for _ in range(10))
    for _ in range(n):
        a, b = x + r.uniform(-spread, spread), y + r.uniform(-spread * .6, spread * .25)
        out += circ(a, b, 10, r.choice(("#d0405c", "#e86a7a", "#b82c4c"))) + circ(a, b, 4, "#ffd0d4", .8)
    return out


def river(d, c="#6ab4cc", w=60):
    return path(d, "none", c, w, .95) + path(d, "none", "#cfeef6", max(4, w // 9), .8)


def candle(x, y, h=60):
    return glow(x, y - h - 14, 130, "gl") + rect(x - 7, y - h, 14, h, "#f1e6c8") + path(f"M{x} {y-h-30} q-12 20 0 28 q12 -8 0 -28", "#ffd25a") + rect(x - 18, y - 4, 36, 8, GOLD, 3)


def lamp(x, y):
    return path(f"M{x} {y-150} V{y-16}", "none", GOLD, 3) + glow(x, y, 130, "gl") + path(f"M{x-28} {y} Q{x} {y+38} {x+28} {y}Z", CRIM) + path(f"M{x-30} {y} H{x+30}", "none", GOLD, 7) + path(f"M{x} {y-30} q-9 16 0 26 q9 -10 0 -26", "#ffe08a")


def icon(x, y, s=1.0):
    g = path("M-84 100 V-60 Q0 -150 84 -60 V100Z", GOLD) + path("M-66 86 V-52 Q0 -124 66 -52 V86Z", "#6a2432") + circ(0, -34, 36, "#f2c860") + ell(0, -30, 17, 21, "#d8a67c")
    g += path("M-46 86 Q-40 -10 0 -6 Q40 -10 46 86Z", "#2c3c70") + path("M-6 -34 h4 M6 -34 h4", "none", INK, 3)
    return at(x, y, s, g)


def arch_window(x, y, w, h, sky, frame=STONE2):
    d = f"M{x} {y+h} V{y+w/2} A{w/2} {w/2} 0 0 1 {x+w} {y+w/2} V{y+h}Z"
    return path(d, sky, frame, 22)


def cell(wall="#4a3a48", floor="#33242c", sky="#1c2658", seed=4, wx=1060):
    """A convent cell: stone wall, an arched window onto the night, a flagged floor."""
    b = rect(0, 0, 1600, 900, wall)
    r = R(seed)
    for row in range(10):
        for col in range(11):
            b += rect(col * 160 - (row % 2) * 80 + 4, row * 74 + 4, 150, 64, "#fff", 8, round(r.uniform(.012, .05), 3))
    b += arch_window(wx, 150, 280, 430, sky) + moon(wx + 190, 270, 30)
    b += "".join(circ(wx + r.uniform(24, 250), r.uniform(220, 540), 2.4, "#fff4d8", .8) for _ in range(26))
    b += path(f"M{wx} 580 L{wx+30} 480 L{wx+90} 530 L{wx+160} 440 L{wx+280} 540 V580Z", "#39447c")
    b += path(f"M{wx+140} 150 V580 M{wx} 380 H{wx+280}", "none", STONE2, 10) + rect(wx - 30, 580, 340, 26, STONE)
    return b + rect(0, 740, 1600, 160, floor) + "".join(path(f"M{800+(i-6)*170} 740 L{800+(i-6)*330} 900", "none", "#221820", 4) for i in range(13))


def bed(x, y, w=560, cover="#7a2c4a"):
    return (rect(x, y, 30, 140, DWOOD, 8) + rect(x + w - 30, y + 20, 30, 120, DWOOD, 8) + rect(x + 10, y + 56, w - 20, 54, WOOD, 8) + rect(x + 22, y + 34, w - 44, 40, WHITE, 18) +
            ell(x + 96, y + 30, 78, 30, "#fdfbf6") + path(f"M{x+190} {y+30} Q{x+w*.7} {y+10} {x+w-34} {y+40} L{x+w-20} {y+100} H{x+190}Z", cover) + path(f"M{x+190} {y+72} H{x+w-24}", "none", GOLD, 8))


def stone_house(x, y, s=1.0, wall=STONE):
    g = rect(-260, -300, 520, 300, wall) + rect(90, -300, 170, 300, STONE2) + rect(-282, -322, 564, 28, "#8a6a52")
    g += "".join(path(f"M{a} -150 v-70 q30 -44 60 0 v70Z", "#4a2c38") for a in (-220, -128, -36, 110, 186))
    g += "".join(rect(a, -100, 16, 100, DWOOD) for a in range(-250, 80, 64)) + rect(-262, -122, 340, 24, WOOD) + rect(-262, -100, 340, 14, DWOOD)
    g += path("M120 0 V-72 q34 -48 68 0 V0Z", DWOOD)
    return at(x, y, s, g)


def carpet(x, y, w, h, c="#8a2430"):
    b = rect(x, y, w, h, c) + rect(x + 10, y + 8, w - 20, h - 16, "#b0443c") + path(f"M{x+16} {y+h/2} " + " ".join(f"L{x+16+i*30+15} {y+12} L{x+16+(i+1)*30} {y+h/2}" for i in range(int((w - 32) // 30))), "none", GOLD, 4)
    return b + "".join(path(f"M{a} {y+h} v16", "none", GOLD, 3) for a in range(int(x + 8), int(x + w), 18))


def tambourine(x, y, r=44):
    return circ(x, y, r, "#8a5030") + circ(x, y, r - 9, "#f2dcb0") + "".join(circ(x + (r - 4) * math.cos(a), y + (r - 4) * math.sin(a), 7, GOLD) for a in (0, 1.05, 2.1, 3.14, 4.2, 5.25))


def cross(x, y, s=1.0, c="#8a5c3c"):
    return at(x, y, s, path("M0 0 V-190 M-48 -138 H48", "none", c, 22) + path("M-30 -30 C30 -60 -34 -90 6 -120 C34 -142 -10 -168 20 -182", "none", "#3d7a4c", 8) + "".join(ell(a, b, 11, 7, "#4c9058", 1, 30) for a, b in ((-18, -40), (14, -78), (-12, -102), (24, -138), (6, -172), (-40, -144))))


# ------------------------------------------------------------------ the pictures
@art("1_exile", "The Demon, a pale winged exile in violet and black, flies alone among the stars above the curve of the sinful earth", [[0.5, 0.4], [0.2, 0.2], [0.7, 0.8]])
def s1():
    b = stars(1, 240, 760) + glow(800, 330, 420, "vl")
    b += path("M0 800 Q800 590 1600 800 V900 H0Z", "#1c3560") + path("M120 812 Q330 730 520 770 Q420 820 300 810Z M900 720 Q1100 690 1260 760 Q1100 770 1010 752Z", "#2c5a64")
    b += path("M0 800 Q800 590 1600 800", "none", "#8ac0e8", 7, .7) + path("M1180 190 Q1300 130 1470 90", "none", "#fff4d8", 5, .8) + sparkle(1180, 190, 30)
    b += demon(780, 560, 1.38, arms=((-110, -170), (96, -118)), mood="sad", rot=-9, lift=20, tilt=8)
    return svg(b, ["#0a0b28", "#1c1850", "#4a3070"])


@art("2_caucasus", "The Demon soars over the Caucasus: Kazbek shines like a diamond, the Terek leaps through the black Daryal gorge past towers on the crags", [[0.5, 0.35], [0.22, 0.62], [0.82, 0.6]], "snow")
def s2():
    b = stars(2, 60, 260) + ridge(21, 620, 330, "#7a84b8", SNOW, 8) + kazbek(780, 720, .98)
    b += path("M0 330 L170 420 L260 400 L420 600 L560 640 L690 900 H0Z", "#33305c") + path("M1600 300 L1430 400 L1320 380 L1170 580 L1040 650 L930 900 H1600Z", "#2a2850")
    b += river("M820 650 C760 700 900 740 790 790 C700 830 880 860 800 920", w=70) + "".join(circ(x, y, 7, "#fff", .8) for x, y in ((760, 712), (848, 744), (742, 806), (860, 862), (790, 884)))
    b += tower(240, 410, .5) + tower(310, 470, .38) + tower(1400, 410, .55) + tower(1250, 480, .36)
    b += clouds(560, "#ffd28c", .55, 5, 1000, 1600) + clouds(600, "#ffd28c", .4, 6, 0, 500)
    b += demon(500, 280, .66, arms=((-70, -140), (110, -170)), rot=16, mood="dark", lift=50)
    return svg(b, ["#1f2a66", "#6a6ab0", "#f0b088"])


@art("3_georgia", "The rich valleys of Georgia spread like a carpet, with tall poplars, a plane tree, rose bushes, a bright stream and deer in a cave's shade", [[0.5, 0.55], [0.18, 0.75], [0.82, 0.68]], "leaves")
def s3():
    b = glow(1200, 260, 380, "gl") + circ(1200, 260, 66, "#fff0b8") + ridge(31, 480, 250, "#8a9ac8", SNOW, 9, bottom=600)
    b += path("M0 470 Q300 420 620 500 T1200 480 T1600 470 V900 H0Z", "#6a9a62") + path("M0 580 Q420 520 800 610 T1600 570 V900 H0Z", "#4f8450")
    b += path("M260 560 l200 -30 l60 40 l-210 34z M900 540 l220 -20 l50 44 l-230 26z", "#c8b858", None, 0, .85) + church(420, 540, .34)
    b += river("M1000 500 C860 580 1120 640 880 720 C700 780 820 840 700 920", w=52)
    b += "".join(poplar(x, y, h) for x, y, h in ((590, 590, 240), (650, 600, 300), (710, 585, 220), (1120, 610, 250), (1180, 620, 200)))
    b += plane(1390, 780, 1.55) + plane(130, 720, 1.1, "#356650") + roses(330, 850, 3, 24, 150) + roses(1050, 870, 4, 18, 120)
    b += path("M1180 800 Q1270 640 1390 800Z", "#3a2c2c", None, 0, .0)
    for x, y, f in ((1230, 800, 1), (1550, 830, -1)):
        deer = ell(0, -62, 52, 28, "#b87a4a") + path("M-34 -48 v48 M-12 -44 v44 M22 -46 v46 M40 -52 v52", "none", "#a8683c", 9) + path("M34 -72 L62 -122", "none", "#b87a4a", 20)
        deer += ell(68, -126, 20, 13, "#b87a4a") + path("M62 -136 q-12 -30 6 -46 M72 -134 q4 -34 28 -40 M66 -166 l-18 -10", "none", "#5a3820", 5) + circ(74, -128, 3.5, INK)
        b += at(x, y, 1.05, deer, f)
    return svg(b, ["#5a7ac0", "#b8c4e0", "#fbd8a8"])


@art("4_house", "Gudal's tall stone house on its crag, and the young princess Tamara in a white veil going down the rock stair with a pitcher to the Aragva", [[0.55, 0.55], [0.32, 0.3], [0.2, 0.82]])
def s4():
    b = glow(1300, 300, 400, "gl") + ridge(41, 560, 240, "#7f8cc0", SNOW, 8) + ridge(42, 700, 480, "#5c6a98", None, 6)
    b += path("M60 900 L130 520 L220 410 L760 400 L840 480 L900 700 L1060 900Z", "#8a6a68") + path("M760 400 L840 480 L900 700 L1060 900 H780 L720 620Z", "#6c5058")
    b += stone_house(410, 412, 1.0) + tower(700, 420, .86) + poplar(110, 520, 230) + poplar(830, 480, 170)
    steps = "".join(path(f"M{720+i*44} {440+i*40} h50 v40", "none", "#e6d2b8", 12) for i in range(10))
    b += steps + path("M0 860 Q400 810 800 870 T1600 820 V900 H0Z", "#4a8a9a") + river("M980 880 C1180 830 1350 880 1620 830", w=46)
    b += tamara(1030, 676, .86, "#c4485a", veil=WHITE, arms=((-30, -140), (52, -222)))
    jug = ell(0, 0, 26, 32, "#b8742c") + rect(-9, -52, 18, 26, "#b8742c", 4) + path("M-14 -54 H14 M24 -14 Q44 -36 10 -46", "none", "#8a541c", 6)
    b += at(1082, 466, .95, jug, 1, 14) + plane(1480, 840, 1.0)
    return svg(b, ["#6a78c0", "#e8b4b0", "#ffd8a0"])


@art("5_dance", "On the carpeted roof at sunset the bride Tamara dances with her tambourine raised while her friends clap and a musician plays the zurna", [[0.5, 0.45], [0.22, 0.65], [0.8, 0.65]])
def s5():
    b = glow(1180, 400, 440, "gl") + circ(1180, 430, 90, "#ffe0a0") + ridge(51, 560, 300, "#6a5a90", "#ffd8cc", 8) + ridge(52, 660, 500, "#4c4070", None, 7)
    b += rect(0, 660, 1600, 240, "#b8946e") + "".join(rect(x, 626, 24, 40, STONE) for x in range(16, 1600, 74)) + rect(0, 620, 1600, 14, STONE)
    b += carpet(80, 700, 1440, 170)
    for x, c, f in ((190, "#2f6a74", 1), (380, "#6a3a78", -1), (1250, "#c8782c", 1), (1440, "#2c5a48", -1)):
        b += tamara(x, 800, .9, c, arms=((-4, -176), (22, -170)), mood="smile", flip=f)
    b += man(1040, 790, .86, "#4a3050", arms=((16, -206), (34, -190)), beard="#4a3020") + path("M1054 616 L1150 664", "none", "#8a5030", 15) + circ(1154, 666, 14, GOLD)
    b += tamara(720, 830, 1.38, "#c8303c", arms=((-96, -150), (78, -312)), mood="smile", rot=-6, tilt=10) + tambourine(852, 388, 50)
    b += path("M590 520 q-60 80 -20 190 M860 560 q60 90 10 190", "none", "#ffe8b0", 5, .7)
    return svg(b, ["#4a3a80", "#d86a70", "#ffc070"])


@art("6_gaze", "From a night cloud the Demon looks down, deeply moved, at the small lit roof where Tamara is dancing", [[0.32, 0.4], [0.8, 0.7], [0.5, 0.3]])
def s6():
    b = stars(6, 150, 560) + moon(1360, 150, 46) + ridge(61, 700, 430, "#2c3470", "#9aa8e0", 7) + ridge(62, 800, 620, "#1c2048", None, 6)
    b += glow(1240, 650, 300, "gl") + stone_house(1270, 810, .62, "#b89a8a") + carpet(1130, 600, 260, 26) + tamara(1230, 612, .46, "#d83c48", arms=((-70, -150), (60, -300)), mood="smile")
    b += tambourine(1258, 468, 17)
    b += glow(470, 380, 400, "vl") + demon(470, 600, 1.34, arms=((-30, -190), (150, -180)), mood="calm", tilt=14, tail=False, lift=-20)
    b += clouds(610, "#4a3c80", .96, 7, 80, 960) + clouds(650, "#33286a", .9, 8, 0, 900)
    return svg(b, ["#101440", "#2c2a68", "#7a4a80"])


@art("7_caravan", "At evening the young prince of Sinodal rides a golden horse along the Aragva, leading a long caravan of camels laden with wedding gifts", [[0.75, 0.55], [0.35, 0.6], [0.55, 0.25]])
def s7():
    b = glow(240, 330, 400, "gl") + ridge(71, 540, 260, "#7a68a0", "#ffd4c0", 8) + ridge(72, 650, 420, "#544478", None, 6)
    b += path("M0 590 Q400 560 800 640 T1600 640 V900 H0Z", "#a87a58") + path("M0 770 Q500 730 900 800 T1600 790 V900 H0Z", "#3c7488") + river("M0 850 C400 800 900 880 1600 840", w=40)
    b += camel(200, 650, .68, "#6a3a70") + camel(470, 685, .82, "#2c6a5c") + camel(780, 725, .96)
    b += horse(1210, 780, 1.3) + man(1195, 566, .9, "#2c4a7a", GOLD, arms=((-30, -130), (112, -140)))
    b += path("M1164 536 L1146 628 L1190 642", "none", "#24203c", 28) + path("M1140 470 L1070 340", "none", "#3a2a24", 12) + path("M1150 420 l-40 -10", "none", GOLD, 9)
    return svg(b, ["#3c3678", "#d87070", "#ffbc78"])


@art("8_chapel", "The bridegroom gallops past the little wayside chapel without stopping to pray, while a dim winged shadow hangs over the road", [[0.3, 0.55], [0.72, 0.58], [0.65, 0.22]])
def s8():
    b = stars(8, 100, 420) + ridge(81, 600, 330, "#3a3c78", "#aab4e4", 8) + ridge(82, 720, 480, "#282856", None, 6)
    b += demon(1120, 330, .9, arms=((-160, -110), (60, -140)), mood="dark", wings=True, op=.5, rot=-14)
    b += path("M0 680 Q500 650 900 720 T1600 690 V900 H0Z", "#4c3c5c") + path("M0 800 Q600 740 1600 820 V900 H0Z", "#6a5668")
    b += church(300, 720, 1.05, "#c8b496") + lamp(300, 612).replace(f'V{612-16}', 'V600') + poplar(80, 720, 300, "#1c3040") + poplar(530, 710, 240, "#1c3040") + cross(520, 760, .6)
    b += horse(1010, 800, 1.3, gallop=True) + man(996, 590, .9, "#2c4a7a", GOLD, arms=((-40, -140), (120, -156)), rot=8)
    b += path("M964 562 L930 640 L976 662", "none", "#24203c", 28) + "".join(path(f"M{x} {y} h-{l}", "none", "#fff", 5, .45) for x, y, l in ((700, 640, 130), (660, 700, 170), (720, 760, 110)))
    return svg(b, ["#12163e", "#34306c", "#8a5478"])


@art("9_night", "Night after the attack: the frightened camels stand huddled by scattered bales under a crescent moon, and a bird circles above a lone cross", [[0.32, 0.65], [0.8, 0.55], [0.55, 0.22]])
def s9():
    b = stars(9, 140, 500) + circ(1310, 170, 52, "#f4ecd0") + circ(1334, 156, 48, "#141a44") + ridge(91, 600, 360, "#2e336a", "#8c98cc", 8) + ridge(92, 710, 520, "#202448", None, 6)
    b += path("M0 700 Q500 660 900 730 T1600 700 V900 H0Z", "#3a3456")
    b += camel(220, 780, .98, "#4a3058") + camel(420, 760, .86, "#274a50", -1) + camel(590, 800, 1.04, "#6a2c3c")
    b += "".join(rect(x, y, w, h, c, 18) + path(f"M{x+w*.3} {y} v{h} M{x+w*.7} {y} v{h}", "none", "#c8a868", 6) for x, y, w, h, c in ((720, 790, 120, 56, "#7a2c4c"), (860, 820, 90, 48, "#2c5a64"), (110, 830, 100, 44, "#8a5a30")))
    b += path("M1060 900 L1120 660 L1260 600 L1420 640 L1500 900Z", "#2a2440") + cross(1270, 612, 1.15, "#9a6c48")
    b += "".join(path(f"M{x} {y} q{w/2} -{w/3} {w} 0 q{w/2} -{w/3} {w} 0", "none", INK, 9) for x, y, w in ((700, 250, 52), (860, 190, 30)))
    b += path("M640 270 C620 150 900 120 980 220", "none", "#8a90c0", 3, .35)
    return svg(b, ["#0c1032", "#1f2458", "#4c3c68"])


@art("10_horse", "The golden horse tears through the night toward Gudal's lit house with its rider slumped upon the mane", [[0.38, 0.55], [0.82, 0.45], [0.55, 0.2]])
def s10():
    b = stars(10, 130, 470) + moon(240, 160, 50) + ridge(101, 600, 330, "#33386e", "#a4b0e0", 8)
    b += path("M1130 900 L1180 560 L1260 480 H1600 V900Z", "#5a465c") + stone_house(1420, 484, .74, "#b49a88") + tower(1220, 500, .6, win="#ffd27a") + glow(1400, 380, 240, "gl")
    b += path("M0 720 Q500 690 900 740 T1600 720 V900 H0Z", "#463858") + path("M0 840 Q500 780 1200 800 L1300 700 L1340 710 L1250 840 Q700 860 0 900Z", "#6c586c")
    rider = path("M-60 -226 C-20 -300 60 -300 96 -262 L74 -232 C40 -250 0 -240 -20 -190Z", "#2c4a7a") + ell(104, -262, 25, 27, SKIN) + path("M80 -274 C84 -306 132 -298 128 -270Z", "#2a1a14")
    rider += path("M98 -262 q8 5 14 0", "none", INK, 3) + path("M60 -258 Q100 -214 132 -204", "none", "#2c4a7a", 22) + ell(136, -202, 11, 12, SKIN) + path("M-36 -208 L-8 -150 L-22 -104", "none", "#24203c", 28)
    b += at(560, 790, 1.55, horse(0, 0, 1.0, gallop=True) + rider)
    b += "".join(path(f"M{x} {y} h-{l}", "none", "#fff", 6, .45) for x, y, l in ((200, 560, 130), (150, 640, 100), (230, 720, 160)))
    return svg(b, ["#111640", "#2c2c68", "#6c4870"])


@art("11_weeping", "Tamara weeps by her bed in the candlelight, while the Demon, hardly more than a shadow with wings, bends over her and speaks", [[0.42, 0.6], [0.66, 0.35], [0.16, 0.45]], "flicker")
def s11():
    b = rect(0, 0, 1600, 900, "#4c2c44") + "".join(path(f"M{x} 0 V740", "none", "#5a3652", 40) for x in range(60, 1600, 160)) + arch_window(110, 140, 260, 420, "#1c2658") + moon(280, 270, 34)
    b += rect(0, 740, 1600, 160, "#33222a") + carpet(300, 780, 900, 90, "#5a2030")
    b += demon(1060, 640, 1.42, arms=((-170, -150), (40, -120)), mood="sad", op=.66, rot=-14, tilt=-10, lift=30)
    b += bed(380, 640, 680)
    up = tamara(0, 0, 1.0, "#e8e0d4", "#c8a060", arms=((-10, -234), (16, -230)), mood="closed", tilt=-8)
    b += at(540, 806, .98, up, 1, -6) + path("M560 692 Q800 640 1030 692 L1046 770 H548Z", "#7a2c4a") + path("M552 736 H1042", "none", GOLD, 8)
    b += circ(528, 576, 4, "#bfe4ff") + circ(558, 586, 4, "#bfe4ff") + rect(1310, 660, 150, 20, WOOD, 4) + rect(1370, 680, 30, 100, DWOOD) + candle(1385, 660, 80)
    return svg(b, ["#000000", "#000000"])


@art("12_stars", "The ocean of the air: choirs of stars and fleecy flocks of cloud drift without rudder or sail above the sleeping peaks", [[0.5, 0.3], [0.2, 0.55], [0.8, 0.45]])
def s12():
    b = stars(12, 300, 760, big=3.6) + glow(500, 300, 420, "vl") + glow(1200, 420, 380, "vl", .8)
    for k, (y0, c) in enumerate(((190, "#ffe6a8"), (330, "#cfe0ff"), (470, "#ffd0e0"))):
        b += path(f"M-40 {y0+60} C300 {y0-90} 700 {y0+150} 1050 {y0} S1500 {y0-30} 1660 {y0-60}", "none", c, 3, .3)
        b += "".join(sparkle(x, y0 + 60 * math.sin(x / 210 + k * 2), 17 - (x // 200 % 3) * 4, c) for x in range(90 + k * 60, 1560, 200))
    for x, y, s in ((300, 560, 1.1), (900, 600, .9), (1350, 540, 1.0), (640, 640, .7)):
        b += at(x, y, s, "".join(circ(a, c, r, "#9a9cd0", .75) for a, c, r in ((-70, 8, 40), (-26, -14, 54), (34, -8, 48), (80, 10, 34))) + "".join(circ(a, c, r, "#c8c8ec", .55) for a, c, r in ((-34, -28, 28), (30, -22, 24))))
    b += ridge(121, 800, 650, "#262c62", "#8e9cd4", 9) + ridge(122, 880, 760, "#141838", None, 7)
    return svg(b, ["#07092a", "#1a1c58", "#3c3478"])


@art("13_dream", "In Tamara's dream a misty, beautiful stranger bends toward her pillow and looks at her with sorrowful love: neither day nor night", [[0.62, 0.4], [0.35, 0.68], [0.85, 0.25]])
def s13():
    b = rect(0, 0, 1600, 900, "url(#sky)") + stars(13, 90, 420) + arch_window(1230, 130, 250, 400, "#e8a8a0", "#5a4468") + path("M1230 530 L1290 420 L1350 480 L1410 400 L1480 500 V530Z", "#7a5a90")
    b += rect(0, 740, 1600, 160, "#2c2040") + glow(880, 400, 420, "vl") + glow(500, 640, 300, "wl", .5)
    b += demon(900, 690, 1.65, arms=((-150, -120), (-30, -150)), mood="sad", rot=-24, tilt=-12, op=.82, lift=-30)
    b += bed(220, 650, 660, "#4a4084")
    sl = ell(0, 0, 25, 30, "#f0cba8") + path("M-25 -4 C-34 -42 34 -42 26 2 C20 -24 -14 -26 -25 -4Z", "#241418") + path("M-14 2 q7 6 12 0 M4 2 q7 6 12 0", "none", INK, 3) + path("M-6 18 q6 4 12 0", "none", "#9a3c48", 3)
    b += path("M330 668 C300 700 340 720 300 730", "none", "#241418", 22) + at(332, 662, 1.1, sl, 1, -38)
    b += "".join(sparkle(x, y, k) for x, y, k in ((560, 520, 14), (640, 440, 10), (470, 450, 8), (720, 560, 9)))
    return svg(b, ["#1c1844", "#4c3070", "#8a5084"])


@art("14_father", "Pale and in white, Tamara begs her grey-haired father Gudal to let her go into a convent", [[0.38, 0.45], [0.68, 0.5], [0.84, 0.28]], "flicker")
def s14():
    b = rect(0, 0, 1600, 900, "#6a3c38") + "".join(path(f"M{x} 0 V700", "none", "#74443e", 70) for x in range(100, 1600, 260))
    b += arch_window(1190, 140, 270, 400, "#7a88c8") + ridge(141, 520, 330, "#4c5690", SNOW, 3, 1200, 1450, 540) + carpet(130, 160, 330, 300)
    b += path("M180 250 L420 380 M420 250 L180 380", "none", "#c8ccd8", 12) + rect(0, 700, 1600, 200, "#422a24") + carpet(260, 770, 1080, 100)
    b += man(560, 850, 1.55, "#3a2c4a", GOLD, beard="#d8d4cc", hair="#c8c4bc", arms=((-60, -110), (96, -160)), mood="sad", tilt=8)
    b += tamara(960, 850, 1.46, "#e6e0d8", "#b8a070", arms=((-110, -168), (-70, -178)), mood="sad", tilt=-10)
    b += rect(1340, 640, 140, 18, WOOD, 4) + rect(1396, 658, 28, 130, DWOOD) + candle(1410, 640, 70)
    return svg(b, ["#000000", "#000000"])


@art("15_convent", "The convent between two hills, ringed with plane trees and poplars, under the lilac snows and the mighty dome of Kazbek at dawn", [[0.5, 0.65], [0.62, 0.22], [0.18, 0.7]], "leaves")
def s15():
    b = glow(200, 380, 420, "gl") + ridge(151, 500, 300, "#a090c8", "#f6e0f0", 9, bottom=640) + kazbek(980, 610, .86, "#8a80b8", "#fff2f4", "#d8c4e8")
    b += clouds(420, "#ffd8d0", .6, 15, 700, 1300) + path("M0 470 Q260 430 500 590 L640 700 H0Z", "#4c7a58") + path("M1600 440 Q1330 400 1100 580 L960 700 H1600Z", "#3f6c52")
    b += path("M0 660 Q500 600 900 660 T1600 640 V900 H0Z", "#5c8a5c")
    b += rect(520, 590, 560, 120, STONE) + "".join(rect(x, 570, 28, 24, STONE) for x in range(524, 1070, 54)) + church(810, 660, .92, lit=True)
    b += rect(600, 560, 110, 120, "#c8ac90") + path("M590 562 L655 524 L720 562Z", "#5c5a78") + rect(640, 590, 30, 44, "#ffd27a", 14) + glow(655, 612, 90, "gl")
    b += path("M760 710 v-56 q34 -44 68 0 v56Z", DWOOD) + "".join(poplar(x, y, h) for x, y, h in ((430, 730, 280), (490, 720, 220), (1120, 725, 260), (1185, 740, 300), (1260, 720, 200)))
    b += plane(250, 770, 1.1) + plane(1420, 780, 1.15) + "".join(path(f"M{x} {y} v-44 M{x-16} {y-30} h32", "none", "#e6dccc", 9) for x, y in ((350, 830), (420, 845), (490, 826)))
    b += river("M900 720 C980 780 780 800 900 850 C980 880 1060 880 1100 920", w=40)
    return svg(b, ["#5c68b0", "#d0a0c8", "#ffd4b0"])


@art("16_icon", "At night in her cell Tamara, in a nun's habit, kneels weeping before the icon and its crimson lamp", [[0.36, 0.55], [0.22, 0.28], [0.78, 0.4]], "flicker")
def s16():
    b = cell() + icon(380, 290, 1.2) + lamp(380, 490) + glow(380, 360, 330, "gl", .6)
    kneel = path("M-60 0 C-80 -50 -30 -70 -10 -150 Q16 -176 46 -154 C60 -90 50 -50 110 0Z", "#242238") + path("M8 -138 Q-40 -110 -66 -150 M30 -134 Q-20 -90 -60 -138", "none", "#2c2a44", 22)
    kneel += ell(-68, -154, 11, 14, SKIN) + face(22, -182, "#f0cba8", "#241418", "bowed") + path("M-14 -140 C-30 -196 -20 -228 22 -228 C64 -228 72 -190 60 -130 L48 -156 C56 -196 42 -210 22 -210 C2 -210 -12 -196 -4 -160Z", "#1d1b2c")
    kneel += circ(10, -170, 3.5, "#bfe4ff") + circ(36, -164, 3.5, "#bfe4ff")
    b += at(600, 810, 1.55, kneel) + demon(1200, 760, .98, arms=((-60, -150), (60, -120)), op=.2, mood="sad")
    return svg(b, ["#000000", "#000000"])


@art("17_song", "At evening the Demon halts beneath the high wall, hearing a song from Tamara's lit window, and one hot tear falls upon the stone", [[0.32, 0.55], [0.74, 0.3], [0.4, 0.82]])
def s17():
    b = stars(17, 130, 430) + moon(190, 140, 44) + ridge(171, 560, 300, "#37407a", "#aab6e8", 7) + poplar(100, 790, 420, "#16283c") + poplar(200, 780, 330, "#16283c")
    b += rect(820, 90, 780, 720, "#8a7480") + "".join(rect(820 + c * 130 - (r % 2) * 60 + 70, 100 + r * 66, 118, 56, "#fff", 8, .05) for r in range(10) for c in range(5)) + rect(796, 66, 804, 30, "#5c4a64")
    b += glow(1190, 320, 340, "gl") + arch_window(1080, 190, 220, 300, "#ffcf70", "#d8c0a0")
    b += tamara(1186, 548, .96, "#3a3458", arms=((-34, -150), (46, -156)), mood="sad", nun=True)
    b += path("M1110 410 Q1150 380 1216 404", "none", "#8a5028", 12) + ell(1236, 416, 34, 24, "#a8642c", 1, 24) + path("M1112 408 L1240 420", "none", "#fff0c0", 2.5)
    b += rect(1060, 492, 260, 76, "#7a6270") + rect(1050, 482, 280, 20, "#d8c0a0")
    b += "".join(path(f"M{x} {y} v-34 q16 4 20 16", "none", "#ffe6a8", 5, .8) + ell(x - 7, y, 10, 7, "#ffe6a8", .8, -20) for x, y in ((960, 330), (870, 250), (1000, 190), (790, 360)))
    b += path("M0 790 Q500 760 900 800 T1600 790 V900 H0Z", "#322c50")
    b += demon(490, 830, 1.42, arms=((-58, -112), (14, -186)), mood="sad", tail=False, tilt=14, lift=-40)
    b += circ(522, 482, 6, "#cfeaff") + ell(560, 848, 92, 26, "#8c809c") + glow(560, 842, 70, "gl") + circ(560, 840, 9, "#ffe8b0") + path("M524 500 C540 620 556 700 560 800", "none", "#cfeaff", 3, .5)
    return svg(b, ["#141a48", "#38327a", "#8a5c84"])


@art("18_angel", "The guardian angel stands radiant in the cell, shielding Tamara with his wing, while the Demon halts darkly on the threshold", [[0.62, 0.42], [0.2, 0.48], [0.78, 0.68]], "flicker")
def s18():
    b = cell("#44364c", wx=130) + path("M60 740 V200 q170 -150 340 0 V740Z", "#150f28", STONE2, 26) + glow(1080, 430, 560, "gl")
    b += demon(280, 770, 1.35, arms=((-70, -140), (130, -190)), mood="dark", tail=False, wings=True, lift=-60)
    b += angel(930, 800, 1.45, arms=((-130, -190), (150, -208)), mood="stern", lift=60, wingr=False)
    b += at(960, 478, 1.5, wing("#f6e8c4", "#fffaf0", "#d6a84a", 1.0, 20), -1, 14)
    b += tamara(1200, 830, 1.2, "#2c2a46", arms=((-30, -160), (-8, -164)), mood="fear", nun=True)
    return svg(b, ["#000000", "#000000"])


@art("19_cell", "In the little cell by lamplight the Demon, folded wings behind him, pleads with Tamara, who draws back yet listens", [[0.34, 0.45], [0.68, 0.5], [0.5, 0.7]], "flicker")
def s19():
    b = cell(wx=660) + icon(1420, 260, .9) + lamp(1420, 420) + glow(520, 430, 420, "vl")
    b += demon(480, 830, 1.62, arms=((-30, -176), (130, -180)), mood="sad", tail=False, tilt=6, lift=-50)
    b += tamara(1130, 836, 1.52, "#2c2a46", arms=((-62, -170), (14, -170)), mood="calm", nun=True, tilt=-8)
    return svg(b, ["#000000", "#000000"])


@art("20_exiled", "The Demon's tale: cast out of paradise, he drifts alone in the blue deserts of space while the crowned stars pass without knowing him", [[0.42, 0.55], [0.8, 0.25], [0.16, 0.3]])
def s20():
    b = stars(20, 220, 900) + glow(1320, 160, 420, "gl") + path("M1180 330 V200 Q1320 40 1460 200 V330", "none", "#ffe6a8", 16, .75) + path("M1240 330 V210 Q1320 120 1400 210 V330Z", "#fff4cc", None, 0, .8)
    for x, y, k in ((190, 220, 62), (420, 120, 40), (760, 190, 50), (1010, 110, 36), (1380, 600, 56), (200, 660, 38)):
        b += glow(x, y, k * 2.4, "wl", .7) + sparkle(x, y, k, "#fff6da", 1) + path(f"M{x-k*.5:.0f} {y-k*1.05:.0f} l{k*.24:.0f} {k*.3:.0f} l{k*.26:.0f} -{k*.4:.0f} l{k*.26:.0f} {k*.4:.0f} l{k*.24:.0f} -{k*.3:.0f} l-{k*.1:.0f} {k*.55:.0f} h-{k*.8:.0f}Z", GOLD)
    b += demon(720, 700, 1.4, arms=((-130, -230), (90, -120)), mood="sad", rot=-24, lift=10, tilt=10)
    return svg(b, ["#0a1448", "#16307a", "#3a4c98"])


@art("21_storm", "Wrapped in lightning and cloud, the Demon races the hurricane above the black mountain gorges", [[0.5, 0.35], [0.2, 0.55], [0.78, 0.7]], "rain")
def s21():
    b = clouds(120, "#2c2c52", .95, 211) + clouds(220, "#3c3a68", .85, 212) + clouds(330, "#2a2a4c", .7, 213)
    b += "".join(path(d, "none", "#fff6c8", 9) + path(d, "none", "#fff", 3) for d in ("M300 150 L250 290 L320 310 L230 500", "M1250 120 L1320 280 L1260 300 L1360 520 L1300 540 L1340 640"))
    b += glow(280, 360, 240, "wl", .45) + glow(1310, 340, 260, "wl", .45) + ridge(214, 760, 480, "#24244a", "#6a6e9c", 6) + ridge(215, 880, 640, "#12122a", None, 5)
    b += demon(800, 620, 1.42, arms=((-176, -250), (150, -130)), mood="dark", rot=24, lift=80, crown=False)
    b += "".join(path(f"M{x} {y} q160 -50 330 -10", "none", "#a8a8d8", 7, .4) for x, y in ((90, 420), (180, 640), (1100, 480), (990, 720), (440, 150)))
    return svg(b, ["#12122c", "#33305c", "#54487a"])


@art("22_oath", "Beneath a sky full of stars the Demon lays one hand upon his heart and raises the other, swearing to Tamara by heaven and hell that he renounces his old revenge", [[0.35, 0.35], [0.7, 0.55], [0.5, 0.2]])
def s22():
    b = stars(22, 230, 700) + glow(560, 330, 480, "vl") + moon(1380, 150, 42) + ridge(221, 700, 430, "#2a2e66", "#98a6dc", 7)
    b += rect(0, 790, 1600, 110, "#4a3a54") + "".join(rect(x, 700, 30, 100, "#8a7488") for x in range(30, 1600, 120)) + rect(0, 690, 1600, 24, "#a8909c")
    b += demon(560, 850, 1.7, arms=((-132, -318), (-4, -178)), mood="calm", tail=False, lift=50)
    b += tamara(1160, 850, 1.45, "#2c2a46", arms=((-24, -168), (6, -166)), mood="calm", nun=True, tilt=-12)
    b += sparkle(336, 296, 44, "#ffe6a8", 1)
    return svg(b, ["#0c0e34", "#262064", "#5c3a78"])


@art("23_realm", "The promise: the Demon bears Tamara in thought above the clouds toward palaces of turquoise and amber, holding out a golden crown from the eastern star", [[0.34, 0.4], [0.78, 0.4], [0.55, 0.65]])
def s23():
    b = stars(23, 200, 700) + glow(1220, 380, 480, "gl") + sparkle(1480, 90, 50, "#ffe6a8", 1)
    for x, y, w, h, c in ((1010, 620, 90, 250, "#3cb0b4"), (1110, 620, 140, 340, "#e8a838"), (1260, 620, 100, 270, "#4cc0c0"), (1370, 620, 80, 190, "#f0bc50")):
        b += rect(x, y - h, w, h, c) + path(f"M{x-8} {y-h} Q{x+w*.1} {y-h-w*.7} {x+w/2} {y-h-w*.95} Q{x+w*.9} {y-h-w*.7} {x+w+8} {y-h}Z", "#fff0c0") + path(f"M{x+w/2} {y-h-w*.95} v-30", "none", GOLD, 5)
        b += "".join(path(f"M{x+w/2-13} {y-h+b_} v-30 q13 -20 26 0 v30Z", "#3a2c60") for b_ in range(70, h - 20, 80))
    b += clouds(640, "#c8a8dc", .95, 231) + clouds(710, "#9a7cc0", .9, 232) + clouds(800, "#6a509c", .95, 233) + clouds(880, "#4a3880", 1, 234)
    b += demon(420, 640, 1.34, arms=((-50, -130), (160, -206)), mood="smile", rot=-6, lift=40, tail=True)
    b += tamara(760, 664, 1.06, "#c4485a", arms=((-96, -168), (40, -120)), mood="calm", veil="#f4eefc")
    crown = path("M-40 0 L-34 -46 L-16 -18 L0 -58 L16 -18 L34 -46 L40 0Z", GOLD) + "".join(circ(x, y, 6, c) for x, y, c in ((0, -58, WHITE), (-34, -46, "#d6264a"), (34, -46, "#d6264a"), (0, -12, "#3cb0b4")))
    b += glow(636, 364, 90, "gl") + at(636, 372, 1.1, crown)
    return svg(b, ["#141450", "#4c2c80", "#d07890"])


@art("24_kiss", "The fatal moment, seen from outside: in the lit window two shadows draw together, and the night convent holds its breath", [[0.52, 0.38], [0.2, 0.6], [0.82, 0.2]])
def s24():
    b = stars(24, 150, 500) + moon(1330, 150, 54) + clouds(190, "#2c2858", .8, 241, 1150, 1600) + ridge(241, 640, 360, "#2c3268", "#8c9ace", 7)
    b += rect(470, 150, 660, 660, "#6c5a70") + path("M440 160 L800 30 L1160 160Z", "#40385c") + "".join(rect(480 + c * 130 - (r % 2) * 50, 170 + r * 70, 118, 58, "#fff", 8, .04) for r in range(9) for c in range(5))
    b += glow(800, 380, 420, "gl") + arch_window(630, 220, 340, 400, "#ffc464", "#c8ac90")
    b += at(728, 628, 1.12, path("M-70 0 C-66 -120 -50 -180 -26 -216 C-50 -240 -42 -292 -4 -294 C30 -296 46 -264 34 -238 L50 -224 C34 -206 60 -150 70 0Z", "#3a1c40"))
    b += at(878, 628, 1.06, path("M70 0 C62 -110 50 -180 26 -210 C48 -232 42 -286 6 -288 C-30 -290 -46 -262 -34 -234 L-46 -224 C-30 -200 -58 -140 -70 0Z", "#3a1c40"))
    b += path("M800 220 V620 M630 420 H970", "none", "#c8ac90", 10) + rect(600, 620, 400, 26, "#c8ac90") + poplar(250, 820, 480, "#141c38") + poplar(380, 830, 340, "#141c38") + poplar(1290, 820, 420, "#141c38")
    b += path("M0 800 Q500 770 900 810 T1600 795 V900 H0Z", "#24203c") + "".join(ell(x, y, 14, 8, "#5a6c60", .85, a) for x, y, a in ((200, 330, 30), (320, 560, -40), (1210, 420, 60), (1400, 620, 10), (1180, 700, -20)))
    return svg(b, ["#0b0e30", "#221e52", "#44305c"])


@art("25_watchman", "The old night watchman, with his lantern and iron striking board, stops beside the cell wall and crosses himself in fear", [[0.35, 0.55], [0.76, 0.32], [0.55, 0.75]])
def s25():
    b = stars(25, 120, 420) + moon(180, 150, 46) + ridge(251, 600, 340, "#303870", "#98a6d8", 7)
    b += rect(840, 140, 760, 660, "#7a6878") + "".join(rect(840 + c * 130 - (r % 2) * 60 + 70, 150 + r * 66, 118, 56, "#fff", 8, .05) for r in range(10) for c in range(5)) + rect(816, 116, 784, 30, "#524260")
    b += arch_window(1130, 240, 180, 240, "#5a4468", "#b8a088") + glow(1220, 400, 90, "gl") + rect(1110, 480, 220, 20, "#b8a088")
    b += path("M0 790 Q500 760 900 800 T1600 790 V900 H0Z", "#2c2848") + poplar(300, 790, 360, "#141c38")
    b += man(620, 850, 1.45, "#3c3448", "#7a6c80", hat="papakha", hatc="#9a948c", beard="#dcd8d0", hair="#c8c4bc", arms=((-86, -150), (4, -194)), mood="fear", tilt=14, rot=3)
    b += path("M500 610 V640", "none", "#c8a868", 5) + rect(450, 640, 100, 74, "#4a4c5c", 8) + circ(500, 677, 8, "#2a2c38")
    b += glow(780, 720, 200, "gl") + rect(752, 690, 56, 74, "#ffd27a", 8) + path("M744 690 L780 662 L816 690Z M744 764 H816", "#3a2c24", "#3a2c24", 8) + path("M780 690 V764", "none", "#3a2c24", 5) + path("M668 660 Q720 640 780 662", "none", "#3a2c24", 7)
    return svg(b, ["#10143c", "#2a2864", "#5c4470"])


@art("26_peri", "Tamara lies as in a quiet sleep, like a slumbering peri, white-veiled among the flowers of her native gorge, with candles at either side", [[0.4, 0.6], [0.7, 0.62], [0.5, 0.25]], "flicker")
def s26():
    b = rect(0, 0, 1600, 900, "#3a2c48") + arch_window(660, 80, 280, 360, "#c8a0b0", "#8a7288") + ridge(261, 420, 260, "#7a6498", "#fff0f4", 2, 674, 926, 440)
    b += glow(800, 520, 600, "wl", .4) + rect(0, 760, 1600, 140, "#241a30") + rect(250, 660, 1100, 60, "#8a5a40", 14) + rect(310, 720, 980, 80, "#5a3a2c", 8)
    b += path("M290 662 H1310 L1340 760 Q800 790 260 760Z", "#7a2c44") + path("M270 740 Q800 770 1332 740", "none", GOLD, 9)
    b += ell(440, 616, 110, 46, WHITE) + path("M500 590 C700 560 1000 580 1250 640 L1280 668 H470Z", "#fbf8f2") + path("M620 600 Q900 600 1180 650", "none", "#d8cce0", 7)
    head = ell(0, 0, 36, 44, "#f4dcc8") + path("M-36 -4 C-52 -64 52 -64 36 -4 C30 -40 -30 -40 -36 -4Z", "#241418") + path("M-22 0 q10 9 18 0 M5 0 q10 9 18 0", "none", INK, 3.5) + path("M-11 25 q11 5 22 0", "none", "#b8606c", 4)
    b += path("M390 590 C330 640 360 650 330 664 M470 640 C520 668 600 650 640 670", "none", "#241418", 22) + at(452, 590, 1.15, head, 1, -66)
    b += ell(800, 598, 20, 14, "#f4dcc8") + ell(822, 604, 20, 14, "#f4dcc8")
    r = R(26)
    for _ in range(85):
        x, y = r.uniform(560, 1260), r.uniform(590, 668)
        c = r.choice(("#e86a7a", "#f4c8e0", "#9a8ae0", "#ffe08a", "#fff"))
        if y > 598 + (x - 800) * .06 or x > 860:
            b += circ(x, y, r.uniform(7, 12), c) + circ(x, y, 3, "#e8a838")
    b += roses(280, 800, 27, 16, 90) + roses(1340, 800, 28, 16, 90) + rect(140, 640, 20, 160, DWOOD) + candle(150, 640, 110) + rect(1440, 640, 20, 160, DWOOD) + candle(1450, 640, 110)
    return svg(b, ["#000000", "#000000"])


@art("27_procession", "Grey Gudal on a white-maned horse leads the slow funeral train up the mountain path toward the little church among the snows", [[0.32, 0.65], [0.74, 0.25], [0.55, 0.55]], "snow")
def s27():
    b = ridge(271, 520, 260, "#8c92bc", SNOW, 8) + kazbek(1180, 640, .82, "#6a709c") + church(1235, 232, .3)
    b += path("M0 560 Q380 520 700 620 T1600 600 V900 H0Z", "#c8cce0") + path("M0 700 Q500 660 1000 730 T1600 690 V900 H0Z", "#e2e6f4")
    b += path("M80 900 C420 800 900 800 960 690 C1010 610 1150 610 1170 540", "none", "#9a94b0", 60, .8)
    for x, y, s, c in ((230, 826, .66, "#2c2a40"), (330, 810, .62, "#3a2c3c"), (700, 742, .5, "#28304a"), (770, 726, .46, "#3c3040"), (832, 706, .42, "#2c2a40")):
        b += man(x, y, s, c, "#8a86a0", arms=((-10, -180), (14, -176)), mood="bowed", tilt=10)
    bier = rect(-120, -190, 240, 44, "#7a2c44", 18) + path("M-100 -190 Q0 -236 100 -190Z", WHITE) + rect(-134, -150, 268, 14, WOOD)
    b += at(545, 790, .78, bier) + man(450, 806, .64, "#2c2a40", "#8a86a0", arms=((10, -224), (40, -220)), mood="bowed") + man(645, 780, .56, "#2c2a40", "#8a86a0", arms=((-40, -220), (-10, -224)), mood="bowed")
    b += horse(1010, 800, .98, "#7a6a70", WHITE, saddle=True) + man(995, 640, .74, "#241f30", "#8a86a0", beard="#e4e0d8", hair="#d8d4cc", arms=((-4, -168), (90, -134)), mood="closed", tilt=16)
    b += path("M972 616 L956 686 L990 702", "none", "#1c1826", 22)
    return svg(b, ["#4c5484", "#9a9cc4", "#e0ccd4"])


@art("28_church", "The lonely church built on the granite height among the snows of Kazbek, with its few grave slabs, where only the vulture flew", [[0.5, 0.5], [0.22, 0.28], [0.7, 0.75]], "snow")
def s28():
    b = stars(28, 70, 300) + kazbek(330, 760, 1.05, "#515a90") + ridge(281, 700, 430, "#6a72a4", SNOW, 6, 700, 1750)
    b += path("M420 900 L560 640 L690 560 L1130 548 L1240 640 L1330 900Z", "#3c3a5c") + path("M560 640 L690 560 L1130 548 L1240 640 L1170 620 L1100 584 L1000 604 L880 572 L760 600 L680 584Z", SNOW)
    b += church(900, 574, 1.0, "#cbb8a4", "#4c5070") + "".join(path(f"M{x} {y} v-34 q16 -18 32 0 v34Z", "#8a86a4") + path(f"M{x+16} {y-30} v18 M{x+8} {y-24} h16", "none", "#4c4864", 4) for x, y in ((700, 604), (746, 614), (1060, 590), (1108, 604)))
    b += path("M1230 200 q40 -34 80 -4 q40 -30 90 2 q-50 -12 -84 14 q-40 -22 -86 -12Z", "#241c30") + clouds(790, "#d8dcf4", .85, 282) + clouds(870, "#eef0fc", .95, 283)
    return svg(b, ["#1c2860", "#5a68a8", "#d8b8c8"])


@art("29_ascent", "The holy angel bears Tamara's soul upward on golden wings while the Demon rises from the abyss to bar their way", [[0.68, 0.32], [0.26, 0.62], [0.5, 0.4]])
def s29():
    b = stars(29, 150, 560) + glow(1330, 90, 640, "gl") + "".join(path(f"M1360 20 L{x} {y}", "none", "#fff0c0", 34, .13) for x, y in ((600, 60), (700, 400), (950, 640), (1300, 700), (1600, 500)))
    b += ridge(291, 900, 720, "#161434", None, 8)
    soul = path("M-26 -150 C-60 -90 -30 -30 -70 40 C-10 0 40 20 70 60 C40 -20 56 -90 26 -150Z", "#dff0ff", None, 0, .85) + face(0, -176, "#fbe8dc", "#5a4458", "closed") + path("M-27 -178 C-36 -224 36 -224 27 -178 C20 -204 -20 -204 -27 -178Z", "#6a5468")
    b += angel(1140, 560, 1.25, arms=((-120, -120), (-50, -90)), mood="stern", rot=14, lift=70) + at(1010, 580, 1.15, soul, 1, 24)
    b += glow(400, 640, 380, "vl") + demon(430, 780, 1.38, arms=((-90, -130), (164, -236)), mood="dark", rot=18, lift=60, tilt=-6)
    return svg(b, ["#1a1c56", "#4c3a80", "#7a4668"])


@art("30_alone", "Vanquished, the Demon sits alone on a bare crag in the empty universe, his wings drooping, without hope or love", [[0.5, 0.55], [0.78, 0.2], [0.22, 0.7]])
def s30():
    b = stars(30, 120, 640) + ridge(301, 760, 520, "#2a2c58", "#6c76a8", 7) + ridge(302, 880, 680, "#1a1a38", None, 6)
    b += path("M520 900 L640 700 L720 650 L900 660 L980 720 L1080 900Z", "#34304c")
    w = wing("#3a2c6a", "#52408c", "#a08cdc", .9, -40)
    seat = at(-30, -170, .95, w, 1, -42) + at(30, -170, .95, w, -1, 42)
    seat += path("M-34 -190 Q0 -206 34 -190 L56 -90 L110 -60 L104 0 L72 0 L72 -40 L-40 -20 Q-70 -60 -44 -110Z", "#2c2054") + path("M-30 -170 Q-40 -90 60 -64 M30 -168 Q60 -110 76 -70", "none", "#4c3a88", 22)
    seat += ell(76, -66, 11, 13, PALE) + path("M-26 -226 C-64 -200 -46 -160 -66 -130 L40 -150 C30 -190 44 -214 26 -236Z", "#120d1e") + face(8, -214, PALE, "#120d1e", "bowed", "#2c1650") + path("M-20 -216 C-28 -258 40 -256 36 -212 C26 -238 -6 -240 -20 -216Z", "#120d1e")
    b += at(790, 690, 1.35, seat) + sparkle(1260, 170, 22) + glow(1260, 170, 90, "wl", .6)
    return svg(b, ["#080a22", "#181a44", "#34305a"])


@art("31_ruins", "Centuries later: the ruined castle above the Koishaur valley, where a spider, green lizards and a snake live, and a village and caravan go by below", [[0.35, 0.45], [0.55, 0.78], [0.82, 0.68]], "leaves")
def s31():
    b = glow(1300, 260, 420, "gl") + circ(1300, 260, 60, "#fff0bc") + ridge(311, 520, 270, "#8c9cc4", SNOW, 9, bottom=640)
    b += path("M600 640 Q1000 540 1600 600 V900 H600Z", "#6c9c64") + "".join(at(x, y, s, rect(-60, -60, 120, 60, "#e0cdb0") + path("M-76 -56 L0 -104 L76 -56Z", "#a85438") + rect(-14, -36, 28, 36, DWOOD)) for x, y, s in ((1130, 690, .9), (1280, 660, .7), (1420, 700, 1.0), (1220, 750, .8)))
    b += river("M1600 640 C1300 680 1460 760 1100 800 C900 830 1000 870 860 920", w=34) + camel(1360, 850, .4) + camel(1470, 842, .38, "#2c6a5c") + camel(1255, 860, .42, "#6a3a70")
    b += path("M0 400 L180 330 L520 350 L700 520 L820 900 H0Z", "#7a6a6c")
    wall = "M110 340 V150 L136 120 L158 160 L190 130 V230 L250 250 L262 190 L300 214 V340Z M360 350 V90 L384 60 L400 96 L430 74 L452 120 L446 350Z M446 350 V250 L500 290 L560 270 L572 356Z"
    b += path(wall, STONE) + "".join(path(f"M{x} {y} v-36 q13 -20 26 0 v36Z", "#4a3c48") for x, y in ((150, 280), (230, 310), (392, 180), (392, 280))) + poplar(70, 400, 220) + plane(640, 520, .8) + plane(330, 420, .4)
    b += path("M60 780 H640 L690 900 H20Z", "#a8988c") + path("M90 820 H660 M220 780 L200 900 M430 780 L450 900", "none", "#7a6c64", 6)
    b += path("M180 826 C240 780 300 870 370 830 C430 796 450 850 520 826", "none", "#5a7a38", 24) + ell(532, 820, 22, 15, "#5a7a38") + circ(540, 816, 3.5, GOLD) + path("M552 822 l24 -4 m-10 2 l10 6", "none", CRIM, 3)
    for x, y, a in ((140, 396, -20), (500, 392, 30)):
        liz = ell(0, 0, 34, 12, "#3c9458") + ell(36, -3, 15, 10, "#3c9458") + path("M-30 0 Q-70 10 -88 -14 M-12 6 l-12 20 M16 6 l12 20 M-12 -6 l-14 -18 M16 -6 l14 -18", "none", "#3c9458", 7) + circ(40, -6, 2.5, INK)
        b += at(x, y, 1.2, liz, 1, a)
    web = "".join(path(f"M600 640 L{600+90*math.cos(a):.0f} {640+90*math.sin(a):.0f}", "none", "#fff", 2, .75) for a in [i * math.pi / 4 for i in range(8)])
    web += "".join(path("M" + " L".join(f"{600+k*math.cos(i*math.pi/4):.0f} {640+k*math.sin(i*math.pi/4):.0f}" for i in range(9)), "none", "#fff", 1.6, .7) for k in (28, 54, 80))
    b += web + ell(618, 660, 13, 16, "#8a8890") + path("M606 654 l-18 -10 M606 664 l-18 6 M630 654 l18 -10 M630 664 l18 6", "none", "#8a8890", 3.5)
    return svg(b, ["#6a80c0", "#c4c0dc", "#ffdca8"])


# ------------------------------------------------------------------ covers (3000 x 3000)
def cover(ru=False):
    b = stars(99, 420, 2200, 3000, big=6) + glow(1500, 1500, 1500, "vl") + moon(2520, 1080, 120)
    b += at(0, 1520, 1.9, ridge(7, 560, 340, "#3c4484", "#aab6ea", 8, bottom=800)) + kazbek(1500, 3000, 2.0, "#454e90")
    b += demon(1500, 2570, 3.55, arms=((-76, -128), (6, -178)), mood="sad", lift=70, tilt=7)
    b += path("M0 2740 Q700 2600 1400 2790 T3000 2700 V3000 H0Z", "#161a42")
    b += at(2330, 2800, 1.25, church(0, 0, 1.0, "#c8b496", "#4c4a70", lit=True)) + glow(2330, 2600, 260, "gl")
    author = "МИХАИЛ ЛЕРМОНТОВ" if ru else "MIKHAIL LERMONTOV"
    title = "Демон" if ru else "The Demon"
    sub = "ВОСТОЧНАЯ ПОВЕСТЬ" if ru else "AN EASTERN TALE"
    b += f'<text x="1500" y="270" text-anchor="middle" font-family="Georgia, serif" font-size="108" letter-spacing="24" fill="#ffe08a">{author}</text><path d="M1180 350 H1820" stroke="#e0ac3c" stroke-width="8"/>'
    b += f'<text x="1500" y="800" text-anchor="middle" font-family="Georgia, serif" font-weight="bold" font-size="{420 if ru else 380}" fill="#fff8e8">{title}</text>'
    b += f'<text x="1500" y="1000" text-anchor="middle" font-family="Georgia, serif" font-size="90" letter-spacing="22" fill="#d8ccf4">{sub}</text>'
    return svg(b, ["#0b0c2c", "#2c2368", "#a05c84"], 3000, 3000)


CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"


def render(name, w, h):
    wrap = os.path.abspath("art/png/_wrap.html")
    open(wrap, "w").write(f'<style>html,body{{margin:0}}img{{display:block;width:{w}px;height:{h}px}}</style><img src="file://{os.path.abspath(f"art/{name}.svg")}">')
    for attempt in range(4):          # headless Chrome now and then exits with an error when several are running: try again
        r = subprocess.run([CHROME, "--headless=new", "--disable-gpu", "--hide-scrollbars", "--force-device-scale-factor=1", "--virtual-time-budget=8000",
                    f"--screenshot={os.path.abspath(f'art/png/{name}.png')}", f"--window-size={w},{h}", f"file://{wrap}"], capture_output=True)
        if r.returncode == 0 or b"bytes written to file" in r.stderr:      # (a slow Chrome teardown exits 2 after the picture is saved)
            break
    else:
        raise SystemExit(f"{name}: Chrome failed {r.returncode}: {r.stderr[-500:]}")
    os.remove(wrap)


def write(png=False, only=()):
    os.makedirs("art/png", exist_ok=True)
    for n, (fn, *_) in REG.items():
        open(f"art/{n}.svg", "w", encoding="utf-8").write(fn())
    open("art/cover.svg", "w", encoding="utf-8").write(cover())
    open("art/cover_ru.svg", "w", encoding="utf-8").write(cover(True))
    if png:
        for n in list(REG) + ["cover", "cover_ru"]:
            if not only or n in only:
                render(n, *((3000, 3000) if n.startswith("cover") else (1600, 900)))


if __name__ == "__main__":
    write("--png" in sys.argv, [a for a in sys.argv[1:] if a != "--png"])
    print("wrote", len(REG), "pictures and 2 covers")

#!/usr/bin/env python3
"""Illustrations and covers for Mtsyri: flat storybook style, the mountains of Georgia. The fight with the leopard is shown without
blood or wounds.  Run in this folder:  python3 make_art_mtsyri.py"""
import math, os, random

REG = {}     # name -> (function, alt text, camera focus points, effect)
SKIN, INK, GOLD, SILVER = "#e6bd97", "#241a1c", "#e0ac3c", "#d9dfea"
CRIM, DCRIM, BLACK, BLUE, GREEN, WHITE = "#a8302c", "#6c1f24", "#23222c", "#2f5183", "#3d6a4c", "#eef1f7"
WOOD, DWOOD, SNOW = "#7a4c30", "#4a2c22", "#e8eef8"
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


# ------------------------------------------------------------------ Mtsyri: people and things
ROBE, CORD, EARTH = "#4d4a63", "#c9a566", "#6b5238"
HAIR = "#2a1c18"


def youth(x, y, s=1.0, arms=((-62, -112), (62, -112)), mood="calm", flip=1, rot=0, tilt=0):
    return person(x, y, s, coat=ROBE, trim=CORD, hair=HAIR, arms=arms, mood=mood, flip=flip, rot=rot, tilt=tilt, boots="#3a2a20")


def monk(x, y, s=1.0, arms=((-50, -130), (50, -130)), mood="calm", flip=1, tilt=0):
    return person(x, y, s, coat=BLACK, trim="#55515f", cap="skufia", hair="#d8d4cc", beard="#e4e0d8", arms=arms, mood=mood, flip=flip, tilt=tilt)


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


def temple(x, y, s=1.0, wall="#d9c3a0", shade="#bfa480", roof="#8a5a44", ruined=False):
    """A Georgian church: gabled body, round drum, pointed cone."""
    g = rect(-120, -130, 240, 130, wall) + rect(55, -130, 65, 130, shade) + path("M-136 -126 L0 -196 L136 -126 Z", roof)
    g += rect(-46, -262, 92, 90, wall) + rect(14, -262, 32, 90, shade)
    if ruined:
        g += path("M-50 -258 L-30 -300 L-8 -272 L14 -292 L22 -262 Z", wall)
    else:
        g += path("M-60 -258 L0 -368 L60 -258 Z", roof) + path("M0 -366 V-400 M-11 -388 H11", "none", GOLD, 6)
    g += "".join(rect(a, -240, 10, 40, "#4a3a44", 5) for a in (-30, -5, 20)) + path("M-22 0 V-58 Q0 -86 22 -58 V0 Z", "#4a3030") + "".join(rect(a, -96, 14, 40, "#4a3a44", 7) for a in (-80, 66))
    return at(x, y, s, g)


def monastery(x, y, s=1.0, ruined=False):
    wall, shade = "#d3bc98", "#b49a78"
    g = temple(0, -40, 1.0, ruined=ruined)
    g += rect(-250, -70, 500, 70, wall) + rect(-250, -22, 500, 22, shade) + "".join(rect(a, -90, 30, 24, wall) for a in range(-246, 230, 62))
    for tx in (-250, 250):
        if ruined and tx < 0:
            g += path(f"M{tx-34} 0 V-130 L{tx-14} -156 L{tx+4} -118 L{tx+34} -140 V0 Z", wall)
        else:
            g += rect(tx - 34, -170, 68, 170, wall) + path(f"M{tx-44} -166 L{tx} -232 L{tx+44} -166 Z", "#8a5a44") + rect(tx - 7, -134, 14, 38, "#4a3a44", 7)
    return at(x, y, s, g)


def river(d, col="#6fa9bf", w=60, shine=True):
    return path(d, "none", col, w) + (path(d, "none", "#d6eef2", max(4, w // 9), .8) if shine else "")


def leopard(x, y, s=1.0, pose="stand", flip=1, rot=0):
    """About 360 wide, feet at 0,0, head to the right."""
    fur, dark, light = "#d9a14e", "#4a2e1c", "#f1d9a8"
    spot = lambda a, b, r=11: f'<circle cx="{a}" cy="{b}" r="{r}" fill="none" stroke="{dark}" stroke-width="6" stroke-dasharray="{r*2.6:.0f} {r*.8:.0f}"/>'
    leg = lambda d: path(d, "none", fur, 30)
    if pose == "play":          # on its back, paws in the air
        g = path("M-130 -46 Q-220 -30 -232 -92 Q-236 -130 -204 -128", "none", fur, 22)
        g += leg("M-96 -62 Q-112 -124 -78 -140") + leg("M-46 -62 Q-40 -132 -4 -134") + leg("M52 -64 Q40 -132 74 -146") + leg("M96 -56 Q122 -112 156 -108")
        g += "".join(circ(a, b, 18, fur) for a, b in ((-78, -142), (-2, -136), (76, -148), (158, -108)))
        g += f'<ellipse cx="0" cy="-48" rx="138" ry="50" fill="{fur}"/>' + f'<ellipse cx="0" cy="-66" rx="104" ry="24" fill="{light}"/>'
        hx, hy = 160, -50
    elif pose == "leap":
        g = path("M-126 -150 Q-224 -150 -246 -92 Q-256 -62 -286 -66", "none", fur, 22)
        g += leg("M-96 -140 Q-132 -86 -186 -60") + leg("M-66 -128 Q-78 -72 -122 -40") + leg("M78 -168 Q150 -150 206 -166") + leg("M82 -142 Q140 -104 204 -108")
        g += "".join(circ(a, b, 18, fur) for a, b in ((-188, -58), (-124, -39), (210, -166), (208, -108)))
        g += f'<ellipse cx="0" cy="-150" rx="136" ry="48" fill="{fur}" transform="rotate(-8 0 -150)"/>'
        hx, hy = 158, -200
    elif pose == "rest":        # lying still, eyes closed
        g = path("M-124 -34 Q-214 -2 -170 14 Q-120 24 -60 8", "none", fur, 22)
        g += f'<ellipse cx="0" cy="-42" rx="140" ry="46" fill="{fur}"/>' + leg("M60 -22 Q120 -2 176 -6") + leg("M-70 -26 Q-30 -2 16 -6") + circ(178, -8, 18, fur) + circ(18, -8, 18, fur)
        hx, hy = 154, -44
    else:                       # crouching
        g = path("M-128 -104 Q-216 -96 -214 -40 Q-212 -8 -250 -10", "none", fur, 22)
        g += leg("M-96 -96 Q-130 -50 -96 -10 L-70 -8") + leg("M-56 -92 L-44 -8") + leg("M66 -92 L78 -8") + leg("M100 -86 L132 -8")
        g += "".join(circ(a, -9, 17, fur) for a in (-70, -40, 82, 136))
        g += f'<ellipse cx="0" cy="-102" rx="140" ry="52" fill="{fur}"/>'
        hx, hy = 146, -126
    sy = {"play": -42, "leap": -150, "rest": -46, "stand": -106}[pose]
    g += "".join(spot(a, sy + b, r) for a, b, r in ((-90, -8, 13), (-52, 18, 11), (-40, -24, 10), (-4, 4, 14), (38, -22, 11), (50, 20, 12), (90, -2, 10)))
    g += "".join(circ(hx + a, hy - 40, 17, fur) + circ(hx + a, hy - 40, 7, dark) for a in (-30, 30))
    g += circ(hx, hy, 50, fur) + f'<ellipse cx="{hx+6}" cy="{hy+18}" rx="32" ry="22" fill="{light}"/>'
    if pose in ("rest", "play"):
        g += path(f"M{hx-26} {hy-10} q10 8 20 0 M{hx+10} {hy-10} q10 8 20 0", "none", dark, 5)
    else:
        g += "".join(f'<ellipse cx="{hx+a}" cy="{hy-9}" rx="10" ry="7" fill="#e9e27a"/>' + circ(hx + a, hy - 9, 4, INK) for a in (-16, 20))
    g += path(f"M{hx-3} {hy+8} h18 l-9 10 Z", dark) + path(f"M{hx+6} {hy+18} v8 q-12 10 -22 0 M{hx+6} {hy+26} q12 10 22 0", "none", dark, 4)
    g += path(f"M{hx+24} {hy+18} l38 -6 M{hx+24} {hy+24} l36 8 M{hx-12} {hy+18} l-36 -6 M{hx-12} {hy+24} l-34 8", "none", WHITE, 2.5)
    return at(x, y, s, g, flip, rot)


def branch(x, y, s=1.0, rot=0):
    return at(x, y, s, path("M0 60 L0 -90 L-34 -150 M0 -90 L40 -146 M-2 -20 L-26 -46", "none", "#8a5c34", 18), 1, rot)


def fish(x, y, s=1.0, col="#f0b937", flip=1):
    g = path("M-70 0 L-128 -46 Q-108 0 -128 46 Z", "#e08a2e") + path("M-14 -34 Q10 -78 46 -36 Z", "#e08a2e")
    g += path("M-78 0 Q-30 -56 48 -40 Q98 -22 104 0 Q98 22 48 40 Q-30 56 -78 0 Z", col)
    g += "".join(path(f"M{a} -22 q18 22 0 44", "none", "#ffe48a", 5) for a in (-40, -12, 16))
    g += circ(64, -10, 13, WHITE) + circ(66, -10, 7, "#2f7a4c") + path("M86 12 q10 -2 16 -10", "none", "#a05a20", 4)
    return at(x, y, s, g, flip)


def dove(x, y, s=1.0, col="#e9e6ee"):
    g = f'<ellipse cx="0" cy="-26" rx="38" ry="26" fill="{col}"/>' + circ(30, -52, 18, col) + path("M-30 -30 L-72 -12 L-34 -10 Z", col) + path("M-18 -36 Q8 -20 22 -34 Q10 -2 -26 -14 Z", "#b9b4c6")
    g += circ(36, -55, 3.5, INK) + path("M46 -52 l16 5 l-16 6 Z", "#e08a4c") + path("M-8 -2 v10 M10 -2 v10", "none", "#c2605a", 5)
    return at(x, y, s, g)


def jug(x, y, s=1.0):
    g = path("M-16 -78 H16 L12 -62 Q44 -44 34 -14 Q26 4 0 4 Q-26 4 -34 -14 Q-44 -44 -12 -62 Z", "#b8693a") + path("M14 -72 Q48 -66 32 -36", "none", "#8e4c28", 8)
    return at(x, y, s, g + path("M-34 -28 Q0 -18 34 -28", "none", "#e8c48a", 6))


def sakli(x, y, s=1.0, lit=True):
    g = ""
    for dx, h in ((-80, 110), (78, 132)):
        g += rect(dx - 82, -h, 164, h, "#b59a7a") + rect(dx - 96, -h - 16, 192, 20, "#7a6450") + "".join(rect(dx + a, -h - 6, 12, 14, "#5a4636") for a in (-70, -20, 30, 70))
        g += rect(dx - 54, -80, 40, 80, "#5a3a2a", 4) + rect(dx + 16, -78, 38, 34, "#ffd06a" if lit else "#38405a", 3)
    return at(x, y, s, g)


def icon_corner(x, y):
    g = rect(x - 60, y - 80, 120, 150, GOLD, 8) + rect(x - 46, y - 66, 92, 122, "#7a2a22", 4) + circ(x, y - 20, 30, GOLD, .85) + circ(x, y - 18, 17, SKIN) + path(f"M{x-30} {y+54} Q{x} {y-14} {x+30} {y+54} Z", "#2a3a6a")
    g += path(f"M{x-84} {y-60} Q{x-50} {y-108} {x} {y-96} Q{x+50} {y-108} {x+84} {y-60} L{x+70} {y+60} Q{x+64} {y-30} {x+60} {y-70} Z", WHITE, None, 0, .9)
    return g + path(f"M{x} {y+86} V{y+104}", "none", GOLD, 3) + glow(x, y + 118, 70, .28) + circ(x, y + 118, 13, CRIM) + path(f"M{x} {y+92} q-8 14 0 18 q8 -5 0 -18", "#ffd25a")


def horse(x, y, s=1.0, col="#2c2428", mane="#14101a", flip=1):
    g = "".join(path(d, "none", col, 24) for d in ("M-90 -140 L-104 -70 L-92 0", "M-50 -140 L-44 -70 L-58 0", "M60 -140 L66 -72 L56 0", "M96 -150 L142 -104 L126 -58"))
    g += path("M-110 -170 Q-190 -170 -172 -60 Q-150 -128 -104 -130 Z", mane)
    g += '<ellipse cx="0" cy="-160" rx="124" ry="58" fill="%s"/>' % col
    g += path("M62 -192 Q104 -280 142 -300 L202 -252 Q210 -226 184 -226 L148 -246 Q130 -200 112 -140 Z", col) + path("M136 -296 L138 -330 L160 -300 Z", col)
    g += path("M72 -200 Q100 -276 138 -298 L148 -284 Q112 -250 100 -184 Z", mane) + circ(166, -270, 6, WHITE)
    g += path("M-52 -208 Q0 -224 52 -208 L62 -132 Q0 -118 -62 -132 Z", CRIM) + path("M-60 -140 Q0 -126 60 -140", "none", GOLD, 9) + path("M146 -282 L182 -232 M172 -240 Q90 -200 40 -230", "none", GOLD, 5)
    return at(x, y, s, g, flip)


def smoke(x, y, s=1.0, col="#a9bcd8", op=.8):
    return at(x, y, s, "".join(circ(a, b, r, col, op) for a, b, r in ((0, 0, 12), (10, -24, 16), (0, -54, 20), (18, -86, 24), (6, -120, 28))))


def bed(x0, y):
    return rect(x0, y - 130, 46, 330, DWOOD, 8) + rect(x0 + 30, y, 640, 46, WOOD, 6) + rect(x0 + 640, y - 40, 40, 240, DWOOD, 8) + rect(x0 + 60, y + 40, 26, 150, DWOOD)


def lying(x, y, s=1.0, eyes="open"):
    """The youth in bed: pillow at the left, blanket to the right."""
    g = f'<ellipse cx="70" cy="-34" rx="96" ry="40" fill="#e8e0d0"/>'
    g += circ(86, -70, 40, "#e2c3a8") + path("M48 -80 Q52 -128 100 -112 Q132 -96 122 -72 Q100 -104 60 -88 Q56 -64 46 -52 Z", HAIR)
    if eyes == "closed":
        g += path("M72 -70 q8 7 16 0 M100 -66 q7 7 14 0", "none", INK, 4)
    else:
        g += circ(80, -72, 5, INK) + circ(106, -68, 5, INK)
    g += path("M72 -72 l16 -12 M116 -76 l-14 -7", "none", HAIR, 4) + path("M84 -46 q8 -5 16 1", "none", "#a0605a", 4)
    g += path("M104 -44 Q230 -92 340 -58 Q470 -96 560 -36 L566 6 H96 Z", "#8a6a58") + path("M110 -40 Q150 -20 140 4 H98 Z", "#e8e0d0") + path("M150 -16 Q350 -40 540 -12", "none", "#a88670", 10)
    return at(x, y, s, g)


def cell(night=True):
    b = rect(0, 0, 1600, 900, "#6a5648") + "".join(rect((i % 2) * 90 + k * 200, 40 + i * 92, 180, 80, "#745f50", 14) for i in range(7) for k in range(-1, 9))
    return b + rect(0, 730, 1600, 170, "#3f3028")


def arch_window(x, y, w, h, sky, inner=""):
    d = f"M{x} {y+h} V{y+w/2} Q{x} {y} {x+w/2} {y} Q{x+w} {y} {x+w} {y+w/2} V{y+h} Z"
    return path(d, sky, "#4a3a30", 30) + inner + path(f"M{x+w/2} {y} V{y+h} M{x} {y+h*.52} H{x+w}", "none", "#4a3a30", 10) + rect(x - 34, y + h + 10, w + 68, 22, "#8a7260", 5)


def acacia(x, y, s=1.0, seed=2):
    r = R(seed)
    g = path("M0 0 Q-10 -90 -50 -170 M0 -60 Q20 -130 60 -200 M-8 -90 Q0 -170 0 -250", "none", "#6a4a34", 20)
    pos = [(-90, -200), (-30, -260), (50, -240), (95, -170), (-10, -180), (30, -300), (-80, -140)]
    g += "".join(circ(a, b, 62, "#5c8f48") for a, b in pos) + "".join(circ(a + 16, b - 16, 34, "#73a654") for a, b in pos)
    for a, b in pos:
        cx, cy = a + r.uniform(-30, 30), b + r.uniform(-10, 30)
        g += "".join(circ(cx + r.uniform(-9, 9), cy + i * 11, 9 - i * .8, "#fbf8ee") for i in range(6))
    return at(x, y, s, g)


# ------------------------------------------------------------------ the pictures
@art("1_confluence", "Where two mountain rivers meet stands a ruined Georgian monastery on a hill; an old grey keeper sweeps a gravestone", [[0.55, 0.35], [0.2, 0.75], [0.8, 0.6]], "leaves")
def p1():
    b = cloud(260, 150, 1.2) + cloud(1220, 110, .9) + range_(3, 520, 330, "#8fa5c4", 6) + range_(9, 600, 220, "#6d8a8c", 5, False)
    b += ground(590, "#7d9a5c", 4)
    b += river("M-40 640 C260 620 520 700 720 760", w=66) + river("M1640 590 C1300 620 960 660 720 760", w=66) + river("M720 760 C700 810 760 860 760 940", w=130)
    b += path("M600 600 Q900 360 1220 590 Z", "#6e8a50") + monastery(910, 500, .86, ruined=True)
    b += cypress(560, 590, .8) + cypress(1230, 590, .9) + cypress(1285, 600, .65)
    b += path("M0 780 Q220 720 520 830 L560 900 H0 Z", "#5f7c44")
    b += "".join(path(f"M{x} 860 V{y} Q{x+34} {y-34} {x+68} {y} V860 Z", "#c9bda8") + path(f"M{x+34} {y+4} v34 M{x+20} {y+18} h28", "none", "#8a7d6a", 6) for x, y in ((40, 760), (150, 790)))
    b += monk(330, 860, .78, arms=((-20, -110), (64, -136)), mood="bowed", tilt=8) + path("M358 770 L296 856", "none", WOOD, 9) + path("M300 840 L268 872 L316 872 Z", "#c9a24c")
    return svg(b, "#7ea3d0", "#f2d9b4")


@art("2_captive", "A Russian general in a green greatcoat rides down a mountain road with a small captive boy before him; a monk waits by the monastery gate", [[0.36, 0.55], [0.8, 0.65], [0.6, 0.25]])
def p2():
    b = range_(5, 480, 340, "#93a6c0", 5) + range_(12, 590, 240, "#6f7f8a", 6, False)
    b += monastery(1290, 600, .62) + ground(610, "#8a8a58", 7)
    b += path("M-40 860 C300 780 700 800 900 720 S1260 640 1290 600", "none", "#cbb78c", 90)
    b += cypress(180, 650, 1.0) + cypress(250, 665, .7) + cypress(1520, 640, .9)
    b += horse(520, 810, 1.15, "#6a4430", "#2e1c14")
    b += person(500, 650, .8, coat="#2f5a48", trim=GOLD, cap="sable", capc="#2f5a48", hair="#6a5a4a", arms=((-30, -90), (92, -120)), mood="calm")
    b += youth(590, 668, .5, arms=((-30, -90), (40, -90)), mood="sad")
    b += monk(1120, 780, .82, arms=((-76, -150), (30, -130)))
    return svg(b, "#8fb0d6", "#f0cfa0")


@art("3_confession", "In a stone cell by candlelight the sick youth raises himself on his bed and speaks to an old monk who sits beside him", [[0.32, 0.55], [0.72, 0.5], [0.52, 0.25]], "flicker")
def p3():
    b = cell() + arch_window(680, 110, 210, 280, "#1c2a52", stars(4, 0) + "".join(circ(x, y, 3, "#fff6d8") for x, y in ((715, 200), (840, 170), (760, 300), (860, 330), (720, 350))))
    b += glow(1030, 420, 380, .2) + bed(150, 640) + lying(190, 648, 1.05)
    b += path("M390 610 Q430 520 520 505", "none", ROBE, 30) + circ(526, 503, 15, SKIN)
    b += rect(930, 640, 140, 30, WOOD, 6) + rect(950, 666, 20, 120, DWOOD) + rect(1030, 666, 20, 120, DWOOD)
    b += monk(1010, 760, 1.2, arms=((-96, -120), (20, -100)), mood="sad", tilt=-8)
    b += rect(1240, 600, 170, 26, WOOD, 4) + rect(1262, 626, 20, 160, DWOOD) + rect(1368, 626, 20, 160, DWOOD) + candle(1325, 600, 90)
    b += icon_corner(1440, 230)
    return svg(b, "#6a5648", "#3f3028")


@art("4_tower", "A boy looks out from a high stone window at the sunny fields and mountains; a young pigeon huddles in a crevice of the wall", [[0.5, 0.35], [0.28, 0.65], [0.78, 0.55]])
def p4():
    view = range_(8, 520, 300, "#9ab0cc", 4, True, 300, 1300) + rect(300, 520, 1000, 300, "#a8b86a") + path("M300 600 Q700 540 1300 640 V820 H300 Z", "#d2b956") + river("M300 560 C600 640 900 520 1300 600", w=26) + "".join(leafy(x, y, .34) for x, y in ((520, 640), (590, 660), (1000, 620), (1080, 650)))
    b = rect(0, 0, 1600, 900, "#8fc0e0") + circ(1060, 200, 70, "#fff2b0") + glow(1060, 200, 260, .3) + view
    wall = "M0 0 H1600 V900 H0 Z M420 780 V330 Q420 90 800 90 Q1180 90 1180 330 V780 Z"
    b += f'<path d="{wall}" fill="#6f5c4e" fill-rule="evenodd"/>'
    b += "".join(rect(x, y, 170, 74, "#7a6656", 14) for y in range(30, 880, 92) for x in (20, 210, 1220, 1410))
    b += path("M420 780 V330 Q420 90 800 90 Q1180 90 1180 330 V780", "none", "#9a8470", 30) + rect(370, 770, 860, 40, "#a8907a", 6)
    b += youth(640, 960, 1.35, arms=((-30, -126), (72, -140)), tilt=5)
    b += rect(1260, 430, 190, 130, "#2e241e", 40) + dove(1345, 548, 1.1) + cloud(560, 240, .6)
    return svg(b, "#8fc0e0", "#d8ecf4")


@art("5_mountains", "At dawn the snowy Caucasus shines beyond rose-coloured ridges; small white clouds travel east like a caravan, and dark crags stretch toward each other across a gorge", [[0.5, 0.3], [0.2, 0.7], [0.8, 0.7]])
def p5():
    b = circ(1180, 330, 80, "#ffe9a8") + glow(1180, 330, 330, .35)
    b += range_(21, 500, 380, "#b9a6c8", 6) + range_(33, 600, 220, "#8a7ea6", 7, False) + range_(41, 700, 150, "#5c6a80", 6, False)
    b += "".join(cloud(x, y, s) for x, y, s in ((260, 200, .8), (470, 165, .65), (650, 190, .5), (800, 160, .4), (930, 180, .3)))
    b += poly([(0, 520), (300, 540), (560, 640), (610, 700), (470, 710), (500, 900), (0, 900)], "#3d3546") + poly([(1600, 500), (1300, 540), (1060, 630), (990, 700), (1140, 715), (1100, 900), (1600, 900)], "#3d3546")
    b += river("M820 700 C780 780 860 830 800 920", w=70)
    b += "".join(leafy(x, y, s) for x, y, s in ((90, 540, .75), (220, 548, .55), (1500, 520, .8), (1370, 545, .55)))
    return svg(b, "#6f86bd", "#f6c1a0")


@art("6_aul", "The remembered home: a mountain village in the evening, a father in chain mail with a long dagger before his house, three young sisters, and horses coming home along a shallow stream", [[0.3, 0.6], [0.55, 0.6], [0.82, 0.68]])
def p6():
    b = moon(1340, 140, 48) + range_(14, 470, 300, "#8d7aa8", 5) + range_(18, 580, 220, "#645a80", 6, False) + ground(600, "#7a7a4c", 3)
    b += sakli(260, 640, 1.2) + smoke(300, 470) + sakli(760, 600, .62) + smoke(780, 515, .6) + sakli(1040, 590, .5)
    b += river("M1640 650 C1300 700 1200 800 700 940", w=90)
    b += person(450, 800, 1.0, coat="#5a3a3a", trim=SILVER, cap="sable", capc="#8a8f9a", hair=HAIR, beard="#2a1c18", arms=((-70, -120), (50, -125)), belt=SILVER)
    b += path("M440 660 L420 750", "none", SILVER, 11) + path("M446 650 L440 668", "none", DWOOD, 14)
    b += woman(640, 800, .74, dress="#b04a5a", hair=HAIR, capc="#e8d8c0") + woman(750, 810, .6, dress="#3f6a8a", hair=HAIR, capc="#c8707a") + woman(850, 805, .52, dress="#c08a3a", hair=HAIR, capc="#7a9a6a")
    b += horse(1240, 720, .62, "#4a3024", flip=-1) + horse(1400, 700, .56, "#2c2428", flip=-1) + horse(1520, 735, .6, "#8a5a38", flip=-1)
    return svg(b, "#38477a", "#f0a878")


@art("7_storm", "In a black night of thunderstorm the youth runs from the monastery with arms flung wide, as a branching lightning lights the mountains and rain slants down", [[0.4, 0.6], [0.66, 0.25], [0.82, 0.6]], "rain")
def p7():
    b = "".join(cloud(x, y, s, "#3a3d5c", 1) for x, y, s in ((150, 80, 2.2), (520, 50, 2.6), (950, 90, 2.4), (1350, 50, 2.7), (760, 170, 1.4), (1550, 170, 1.8)))
    b += glow(1050, 300, 420, .3, "#cfd8ff") + path("M1040 140 L970 310 L1050 305 L960 500 L1100 270 L1020 276 L1090 140 Z", "#fff6c0")
    b += range_(25, 640, 260, "#2c3454", 6, False) + monastery(1300, 650, .6) + ground(660, "#25382e", 5)
    b += "".join(rect(x, y, 10, 34, "#ffd06a", 5) for x, y in ((1285, 548), (1315, 552)))
    b += cypress(130, 720, 1.2) + cypress(220, 760, .9) + youth(610, 830, 1.25, arms=((-120, -250), (122, -230)), tilt=-8, rot=9)
    r = R(7)
    b += "".join(path(f"M{x:.0f} {y:.0f} l-18 52", "none", "#b9c8ee", 3, .55) for x, y in ((r.uniform(0, 1640), r.uniform(0, 860)) for _ in range(190)))
    b += grass(2, 860, 130, "#3c5a3c", 90)
    return svg(b, "#151a34", "#3a4670")


@art("8_garden", "A clear blue morning: the youth sits in a wild garden hung with grapes and flowers, with small birds, above a deep gorge with a rushing torrent", [[0.28, 0.65], [0.55, 0.2], [0.8, 0.7]])
def p8():
    b = range_(31, 520, 280, "#a9c2dc", 5) + range_(37, 640, 170, "#7fa498", 6, False)
    b += rect(900, 560, 700, 340, "#4a5f6a") + river("M1330 540 C1180 660 1420 760 1240 940", "#7fc0d4", 100)
    b += poly([(900, 600), (1000, 650), (960, 710), (1060, 760), (1020, 830), (1100, 900), (780, 900)], "#7a6a5c") + poly([(1600, 560), (1470, 640), (1520, 720), (1420, 800), (1480, 900), (1600, 900)], "#6a5a4e")
    b += path("M0 640 Q500 600 900 600 L860 700 Q900 800 800 900 H0 Z", "#5f8a46")
    b += leafy(110, 700, 2.0) + path("M60 330 Q320 150 640 250 T1120 150", "none", "#6a4a30", 12)
    for gx, gy in ((300, 245), (480, 235), (640, 285), (880, 235), (200, 280)):
        b += "".join(circ(gx + dx, gy + dy, 17, "#6a4a8a") + circ(gx + dx - 5, gy + dy - 5, 5, "#b89ad0") for dx, dy in ((-18, 20), (18, 20), (0, 28), (-10, 50), (12, 52), (0, 74)))
        b += "".join(circ(gx + dx, gy + dy, 25, c) for dx, dy, c in ((-34, -2, "#4f8a4a"), (30, -6, "#6aa456"), (0, -14, "#5a9650")))
    b += youth(470, 810, .95, arms=((-60, -120), (34, -150)), tilt=-12) + grass(5, 815, 90, "#79a650", 70, 0, 820) + flowers(8, 780, 34, 20, 800, 100)
    b += dove(760, 330, .6, "#e8c46a") + dove(980, 280, .5, "#d86a5a") + dove(560, 130, .45, "#6a8ad0")
    return svg(b, "#5f9ad8", "#dff0fa")


@art("9_stream", "A young Georgian woman with a white veil thrown back carries a pitcher on her head down a narrow path to the mountain stream; the youth watches hidden among the bushes", [[0.62, 0.45], [0.18, 0.65], [0.68, 0.8]])
def p9():
    b = range_(43, 480, 260, "#a8b6d0", 4) + ground(520, "#8aa05a", 9) + sakli(1280, 470, .55, False)
    b += path("M1230 480 C1180 580 1010 600 1000 720", "none", "#cbb07a", 70)
    b += river("M-40 800 C350 750 700 860 1000 790 S1400 770 1640 820", "#74b4c8", 150)
    b += "".join(f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{rx*.55:.0f}" fill="#9a8e80"/>' for x, y, rx in ((760, 850, 70), (870, 760, 40), (1220, 850, 90), (1340, 740, 50)))
    b += path("M968 515 Q900 560 890 690 Q930 660 970 600 Z", "#f1ece0")
    b += woman(1010, 730, 1.05, dress="#a8424e", trim="#e8c46a", hair=HAIR, cap="kerchief", capc="#f1ece0", arms=((-56, -300), (54, -112))) + jug(1000, 410, 1.25)
    b += youth(300, 800, .9, arms=((-30, -130), (60, -150)), tilt=6)
    b += "".join(circ(x, y, r, c) for x, y, r, c in ((160, 760, 100, "#3f6e40"), (300, 790, 90, "#4a7e46"), (430, 780, 82, "#3f6e40"), (60, 700, 110, "#356038"), (230, 840, 110, "#356038"), (390, 860, 90, "#4a7e46")))
    b += leafy(1500, 560, 1.5) + flowers(3, 860, 16, 20, 560, 30)
    return svg(b, "#82b4dc", "#fbe3b8")


@art("10_sakli", "By moonlight a small light glows in one of two mountain huts under the cliff; the youth stands far off, looking, with the snowy chain silver behind", [[0.74, 0.62], [0.28, 0.65], [0.45, 0.2]], "flicker")
def p10():
    b = stars(11, 90) + moon(520, 160, 60) + cloud(660, 180, .7, "#6a78a8", .95) + range_(47, 520, 300, "#4a5886", 6) + range_(51, 640, 180, "#2e3a5e", 5, False)
    b += poly([(1000, 640), (1080, 300), (1260, 230), (1430, 300), (1600, 250), (1600, 640)], "#3a3248") + ground(640, "#2a3c38", 6)
    b += sakli(1210, 640, 1.0, False) + glow(1320, 580, 130, .45) + rect(1306, 560, 42, 38, "#ffd06a", 3) + smoke(1140, 500, .9, "#9ab0d8", .55)
    b += river("M-40 780 C300 740 620 820 900 770 S1400 740 1640 800", "#44668e", 90)
    b += youth(430, 880, 1.05, arms=((-52, -110), (76, -190)), tilt=4) + grass(9, 870, 80, "#456048", 70) + cypress(120, 760, 1.0, "#162c28")
    return svg(b, "#141c40", "#35487a")


@art("11_forest", "Lost in a dense dark forest, the youth stands small among huge trunks and thorns while the darkness seems to watch from every bush", [[0.5, 0.65], [0.18, 0.35], [0.82, 0.4]])
def p11():
    b = forest(61, 520, 9, "#14302c", "#1c3c34", 1.5) + forest(62, 650, 7, "#102824", "#17332c", 1.8) + rect(0, 640, 1600, 260, "#0f221e")
    r = R(64)
    for _ in range(26):
        x, y = r.uniform(40, 1560), r.uniform(240, 640)
        if 640 < x < 960 and y > 360:
            continue
        b += "".join(f'<ellipse cx="{x+d:.0f}" cy="{y:.0f}" rx="9" ry="5" fill="#d8e89a" opacity=".65"/>' for d in (0, 28))
    for x, w in ((60, 120), (330, 80), (1180, 90), (1470, 140)):
        b += path(f"M{x} -20 Q{x+30} 450 {x-30} 920 H{x+w+40} Q{x+w-20} 450 {x+w} -20 Z", "#0a1a18")
    b += glow(800, 640, 300, .14, "#bcd0ff") + youth(800, 820, .95, arms=((-96, -190), (90, -170)), mood="sad", tilt=-10)
    b += "".join(path(f"M{x} 900 q{r.uniform(-90,90):.0f} -90 {r.uniform(-140,140):.0f} -{r.uniform(60,190):.0f}", "none", "#2e5040", 9) for x in range(-20, 1640, 62) if not 700 < x < 900)
    return svg(b, "#0c1830", "#244040")


@art("12_leopard", "On a moonlit sandy clearing ringed by forest a leopard rolls playfully on its back; its coat shines silver, and the youth watches from the trees holding a forked branch", [[0.55, 0.7], [0.12, 0.6], [0.72, 0.18]])
def p12():
    b = stars(13, 60, 300) + moon(1150, 150, 72) + forest(71, 520, 11, "#16383a", "#1f4844", 1.35) + rect(0, 500, 1600, 400, "#1c3830")
    b += f'<ellipse cx="860" cy="720" rx="620" ry="170" fill="#b9ac8c"/>' + f'<ellipse cx="900" cy="700" rx="420" ry="100" fill="#cfc4a4"/>'
    b += leopard(900, 730, 1.45, "play")
    b += youth(250, 850, 1.05, arms=((-40, -120), (80, -140)), tilt=6) + branch(338, 696, .95, 14)
    b += leafy(-70, 880, 1.7, "#0f2a26", "#183830") + leafy(1560, 820, 1.8, "#0f2a26", "#183830") + grass(4, 880, 90, "#2f5844", 80)
    return svg(b, "#17244c", "#3c5c80")


@art("13_fight", "The combat in the moonlight: the youth stands firm with his forked branch raised as the leopard leaps toward him across the clearing", [[0.3, 0.55], [0.68, 0.5], [0.5, 0.2]])
def p13():
    b = stars(17, 50, 300) + moon(800, 190, 110) + forest(81, 560, 11, "#14303a", "#1d3e46", 1.3) + rect(0, 550, 1600, 350, "#1c3432")
    b += f'<ellipse cx="800" cy="790" rx="760" ry="130" fill="#b0a488"/>'
    b += youth(420, 810, 1.35, arms=((70, -230), (118, -186)), mood="angry", rot=6)
    b += branch(580, 520, 1.35, 46)
    b += leopard(1140, 640, 1.4, "leap", flip=-1, rot=8)
    b += "".join(circ(x, y, r, "#d8ccae", .7) for x, y, r in ((1420, 770, 34), (1470, 745, 22), (1380, 790, 26), (1500, 780, 16)))
    b += leafy(30, 900, 1.5, "#0f262a", "#17343a") + leafy(1580, 900, 1.6, "#0f262a", "#17343a")
    return svg(b, "#1a2450", "#4a5c8c")


@art("14_victory", "As the sky grows pale the leopard lies still as if asleep, and the youth stands beside it with bowed head, the branch lowered", [[0.62, 0.7], [0.3, 0.5], [0.7, 0.2]])
def p14():
    b = stars(19, 22, 240) + range_(88, 520, 200, "#8a86ac", 5) + forest(89, 580, 11, "#2a4a4a", "#355a54", 1.15) + rect(0, 570, 1600, 330, "#3a5446")
    b += f'<ellipse cx="860" cy="760" rx="660" ry="140" fill="#c4b696"/>'
    b += leopard(1000, 770, 1.35, "rest", flip=-1)
    b += youth(500, 800, 1.2, arms=((-54, -108), (64, -100)), mood="bowed", tilt=10) + path("M578 680 L650 810 M650 810 l34 18 M650 810 l4 40", "none", "#8a5c34", 15)
    b += grass(14, 870, 100, "#527048", 70) + leafy(1560, 880, 1.5)
    return svg(b, "#4a5688", "#f0b8a8")


@art("15_bell", "At sunrise the youth sits on a hillside with his face in his hand, as the bell of the same monastery he fled rings out below", [[0.72, 0.5], [0.28, 0.65], [0.5, 0.2]])
def p15():
    b = circ(760, 420, 76, "#ffe6a0") + glow(760, 420, 320, .35) + range_(91, 520, 260, "#a8a0c4", 6) + ground(560, "#8a9c62", 2)
    b += river("M-40 640 C400 600 700 720 1000 660 S1400 640 1640 690", w=44)
    b += monastery(1180, 600, .9) + "".join(path(f"M{1180+s*d} {300-d*.2:.0f} q{s*34} {d*.45:.0f} 0 {d*.9:.0f}", "none", "#fff4d0", 7, .8) for s in (-1, 1) for d in (70, 110, 150))
    b += cypress(930, 600, .7) + cypress(1440, 610, .8) + path("M0 650 Q330 640 640 780 Q760 850 800 900 H0 Z", "#66804a")
    b += f'<ellipse cx="350" cy="820" rx="150" ry="60" fill="#8f8272"/>' + youth(350, 850, 1.1, arms=((-58, -100), (18, -226)), mood="bowed", tilt=14)
    b += grass(16, 870, 90, "#86a456", 65, 0, 700) + leafy(60, 700, 1.1)
    return svg(b, "#7c8cc4", "#fad0a4")


@art("16_flower", "A pale flower in a pot, grown in a dungeon, droops in a bright garden of red roses under a burning sun", [[0.5, 0.55], [0.18, 0.7], [0.8, 0.2]])
def p16():
    b = circ(1280, 160, 100, "#fff0a0") + glow(1280, 160, 460, .4) + "".join(path(f"M{1280+150*math.cos(a/12*6.283):.0f} {160+150*math.sin(a/12*6.283):.0f} L{1280+240*math.cos(a/12*6.283):.0f} {160+240*math.sin(a/12*6.283):.0f}", "none", "#ffe07a", 10) for a in range(12))
    b += temple(230, 600, .9) + ground(600, "#7f9a4c", 8)
    for cx, cy in ((170, 700), (380, 780), (1250, 720), (1450, 790), (1100, 800)):
        b += "".join(circ(cx + dx, cy + dy, 70, "#3f6e3c") for dx, dy in ((-50, 20), (40, 24), (0, -20)))
        b += "".join(circ(cx + dx, cy + dy, 30, "#c0303e") + circ(cx + dx, cy + dy, 17, "#e0606a") + circ(cx + dx, cy + dy, 6, "#8a1c2c") for dx, dy in ((-60, 0), (0, -50), (55, 6), (6, 30)))
    b += path("M680 760 H920 L890 880 H710 Z", "#a85c38") + rect(664, 744, 272, 30, "#c0704a", 6)
    b += path("M800 748 C790 620 800 500 870 440 Q920 404 936 466", "none", "#b8c490", 16)
    b += path("M796 660 Q720 640 690 700 Q750 712 796 676 Z M806 580 Q870 560 910 620 Q850 628 804 600 Z", "#aab47c")
    b += "".join(f'<ellipse cx="{936+dx}" cy="{500+dy}" rx="22" ry="44" fill="{c}" transform="rotate({a} {936+dx} {500+dy})"/>' for dx, dy, a, c in ((-30, -2, 26, "#e9e2d0"), (30, -2, -26, "#e9e2d0"), (0, 14, 0, "#f6f0e0")))
    return svg(b, "#6fa8dc", "#fbe8b0")


@art("17_noon", "A white-hot noon: rocks shimmer, dry grass stands still, and a yellow snake slides across the sand near the youth, who lies exhausted", [[0.66, 0.78], [0.28, 0.6], [0.5, 0.15]])
def p17():
    b = circ(800, 140, 90, "#fffbe0") + glow(800, 140, 520, .45, "#fff4b0") + range_(95, 520, 240, "#d8c4a8", 5, False)
    b += poly([(1100, 620), (1160, 380), (1260, 330), (1330, 420), (1450, 360), (1600, 440), (1600, 620)], "#e8ddc8") + ground(600, "#d9b878", 5)
    b += "".join(path(f"M{x} {y} q22 -26 0 -52 q-22 -26 0 -52", "none", "#fff8e0", 6, .7) for x, y in ((1200, 330), (1300, 300), (1420, 330), (700, 560), (640, 540)))
    b += f'<ellipse cx="380" cy="760" rx="300" ry="50" fill="#b8975c"/>' + youth(200, 730, 1.15, arms=((-50, -90), (70, -70)), mood="closed", rot=82)
    b += grass(22, 780, 120, "#a8863c", 85)
    d = "M820 840 C900 760 990 880 1080 810 S1240 760 1330 820"
    b += path(d, "none", "#e8b82c", 34) + path(d, "none", "#8a6418", 6) + '<ellipse cx="1346" cy="826" rx="34" ry="22" fill="#e8b82c" transform="rotate(24 1346 826)"/>' + circ(1356, 820, 5, INK) + path("M1378 840 l30 12 m-14 -5 l8 18", "none", CRIM, 4)
    return svg(b, "#a8c8dc", "#fff0c8")


@art("18_fish", "A dream at the bottom of a cool river: the youth lies on the sand while a golden fish with green eyes circles above him and sings among small speckled fish", [[0.56, 0.4], [0.35, 0.75], [0.82, 0.25]])
def p18():
    b = "".join(poly([(x, 0), (x + 90, 0), (x - 120, 900), (x - 300, 900)], "#bfeee8", .09) for x in (260, 560, 900, 1250, 1560))
    b += "".join(path(f"M-20 {y} q100 -34 200 0 t200 0 t200 0 t200 0 t200 0 t200 0 t200 0 t200 0 t200 0", "none", "#d8f8f4", 6, op) for y, op in ((50, .8), (110, .45), (180, .25)))
    b += ground(760, "#b8a878", 6) + "".join(f'<ellipse cx="{x}" cy="{y}" rx="{r}" ry="{r*.6:.0f}" fill="#8a8a80"/>' for x, y, r in ((130, 800, 90), (1330, 810, 110), (1480, 850, 70)))
    for x, h in ((90, 330), (180, 230), (1400, 300), (1500, 380), (1260, 180)):
        b += path(f"M{x} 820 q-40 -{h//3} 0 -{h*2//3} t0 -{h//2}", "none", "#2f7a5a", 16)
    b += youth(250, 790, 1.2, arms=((-60, -110), (60, -110)), mood="closed", rot=86)
    b += glow(900, 360, 260, .3, "#ffe890") + fish(900, 370, 2.0, flip=-1)
    b += "".join(fish(x, y, s, c, f) for x, y, s, c, f in ((300, 240, .55, "#d88a9a", 1), (440, 330, .4, "#9ab8e0", 1), (1260, 230, .5, "#c8d878", -1), (1370, 450, .42, "#d88a9a", -1), (640, 160, .35, "#c8d878", 1)))
    b += "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="none" stroke="#e0fcf8" stroke-width="3" opacity=".7"/>' for x, y, r in ((690, 290, 16), (660, 220, 10), (700, 150, 22), (540, 480, 9), (560, 420, 13), (1120, 150, 12)))
    return svg(b, "#58b8b8", "#0f3e58")


@art("19_farewell", "By a candle burning low the dying youth gives his hand to the old monk; through the narrow window the far mountains grow pale", [[0.3, 0.6], [0.66, 0.55], [0.5, 0.25]], "flicker")
def p19():
    b = cell() + arch_window(650, 90, 260, 320, "#c8a8b8", range_(99, 330, 150, "#6a6a98", 3, True, 650, 910) .replace("1000", "408"))
    b += glow(1280, 520, 340, .22) + bed(180, 640) + lying(220, 648, 1.05, eyes="closed")
    b += path("M500 600 Q640 575 790 590", "none", ROBE, 30) + circ(796, 592, 16, SKIN)
    b += rect(880, 640, 140, 30, WOOD, 6) + rect(900, 666, 20, 120, DWOOD) + rect(980, 666, 20, 120, DWOOD)
    b += monk(950, 770, 1.2, arms=((-128, -148), (-96, -132)), mood="bowed", tilt=-12)
    b += rect(1220, 600, 170, 26, WOOD, 4) + rect(1242, 626, 20, 160, DWOOD) + rect(1348, 626, 20, 160, DWOOD) + candle(1305, 600, 36)
    return svg(b, "#6a5648", "#3f3028")


@art("20_acacias", "In the monastery garden two white acacias bloom over thick grass in the golden light, and far beyond them rises the snowy Caucasus", [[0.5, 0.3], [0.22, 0.6], [0.5, 0.78]], "leaves")
def p20():
    b = circ(800, 300, 70, "#fff0b8") + glow(800, 300, 380, .35) + range_(101, 540, 380, "#8fa0c8", 5) + range_(103, 600, 170, "#7a9488", 6, False)
    b += ground(600, "#78a04e", 12) + temple(1430, 640, .6) + path("M0 650 H1600 V900 H0 Z", "#6a9444")
    b += acacia(330, 760, 1.55, 3) + acacia(1180, 750, 1.45, 5)
    b += path("M640 835 Q800 800 960 835 V880 H640 Z", "#587c38") + grass(31, 840, 260, "#8ab654", 80) + flowers(32, 800, 30, 100, 1500, 80)
    b += dove(690, 600, .7) 
    return svg(b, "#6c9ad4", "#fce4b4")


def cover(ru=False):
    b = glow(1500, 1750, 1100, .4, "#ffe6a0") + circ(1500, 1620, 300, "#f6efd8")
    b += at(0, 560, 1.875, range_(21, 820, 520, "#7d7aa8", 6) + range_(35, 900, 260, "#4e5a7e", 7, False))
    b += at(1000 - 1000, 560, 1.875, monastery(1320, 900, .55))
    b += path("M0 2300 Q800 2180 1500 2330 T3000 2260 V3000 H0 Z", "#2c4438")
    b += path("M0 2560 Q700 2470 1500 2600 T3000 2500 V3000 H0 Z", "#223628")
    b += youth(930, 2800, 4.1, arms=((-70, -130), (88, -186)), tilt=4) + branch(1300, 2000, 3.4, 20)
    b += leopard(2080, 2800, 3.1, "stand", flip=-1)
    author = "МИХАИЛ ЛЕРМОНТОВ" if ru else "MIKHAIL LERMONTOV"
    title = "Мцыри" if ru else "Mtsyri"
    b += f'<text x="1500" y="300" text-anchor="middle" font-family="Georgia, serif" font-size="112" letter-spacing="24" fill="#ffe08a">{author}</text><path d="M1180 390 H1820" stroke="#e0ac3c" stroke-width="8"/>'
    b += f'<text x="1500" y="840" text-anchor="middle" font-family="Georgia, serif" font-weight="bold" font-size="440" fill="#fff8e8">{title}</text>'
    return svg(b, "#141c40", "#e89c7c", 3000, 3000)


def write():
    os.makedirs("art", exist_ok=True)
    for n, (fn, *_) in REG.items():
        open(f"art/{n}.svg", "w", encoding="utf-8").write(fn())
    open("art/cover.svg", "w", encoding="utf-8").write(cover())
    open("art/cover_ru.svg", "w", encoding="utf-8").write(cover(True))


if __name__ == "__main__":
    write()
    print("wrote", len(REG), "pictures and 2 covers")

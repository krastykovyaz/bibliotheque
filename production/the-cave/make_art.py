#!/usr/bin/env python3
"""The illustrations of The Cave: art/*.svg (1600x900) and the two covers (3000x3000). Frozen Petrograd seen as an ice age: houses like cliffs,
a mammoth that may be only the wind, and indoors one red iron stove. People are silhouettes; the end of the story is not shown. Run in this folder."""
import math, os, random

W, H = 1600, 900
INK, CREAM, GOLD, FIRE, ICE, BLUE = "#0d0b12", "#efe6d2", "#c79a4a", "#ff9a45", "#cfdcec", "#2456c8"


def R(s): return random.Random(s)
def rect(x, y, w, h, f, rx=0, e=""): return f'<rect x="{x:.0f}" y="{y:.0f}" width="{w:.0f}" height="{h:.0f}" rx="{rx}" fill="{f}" {e}/>'
def circ(x, y, r, f, e=""): return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r:.1f}" fill="{f}" {e}/>'
def ell(x, y, rx, ry, f, e=""): return f'<ellipse cx="{x:.1f}" cy="{y:.1f}" rx="{rx:.1f}" ry="{ry:.1f}" fill="{f}" {e}/>'
def path(d, f="none", s=None, w=0, e=""):
    st = f' stroke="{s}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"' if s else ""
    return f'<path d="{d}" fill="{f}"{st} {e}/>'
def poly(pts, f, e=""): return path("M" + " L".join(f"{x:.0f} {y:.0f}" for x, y in pts) + " Z", f, e=e)
def line(x1, y1, x2, y2, s, w, e=""): return path(f"M{x1:.0f} {y1:.0f} L{x2:.0f} {y2:.0f}", "none", s, w, e)
def g(inner, x=0, y=0, s=1.0, flip=1, e=""): return f'<g transform="translate({x:.0f} {y:.0f}) scale({s*flip:.3f} {s:.3f})" {e}>{inner}</g>'
def op(o): return f'opacity="{o}"'


_ids = [0]
def _id():
    _ids[0] += 1
    return f"d{_ids[0]}"


def vgrad(x, y, w, h, *cols):
    i = _id()
    st = "".join(f'<stop offset="{k / (len(cols) - 1):.2f}" stop-color="{c}"/>' for k, c in enumerate(cols))
    return f'<defs><linearGradient id="{i}" x1="0" y1="0" x2="0" y2="1">{st}</linearGradient></defs>' + rect(x, y, w, h, f"url(#{i})")


def glow(x, y, r, col=FIRE, o=0.8):
    i = _id()
    return (f'<defs><radialGradient id="{i}"><stop offset="0" stop-color="{col}" stop-opacity="{o}"/><stop offset=".45" stop-color="{col}" stop-opacity="{o*.35:.2f}"/>'
            f'<stop offset="1" stop-color="{col}" stop-opacity="0"/></radialGradient></defs>' + circ(x, y, r, f"url(#{i})"))


def svg(body, w=W, h=H, vignette=True):
    v = ""
    if vignette:
        v = (f'<defs><radialGradient id="vig" cx=".5" cy=".48" r=".74"><stop offset=".55" stop-color="#000" stop-opacity="0"/>'
             f'<stop offset="1" stop-color="#05030a" stop-opacity=".55"/></radialGradient></defs><rect width="{w}" height="{h}" fill="url(#vig)"/>')
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}">{body}{v}</svg>'


def snow(seed, n=260, o=.8, w=W, h=H, k=1.0):
    r = R(seed)
    return "".join(circ(r.uniform(0, w), r.uniform(0, h), r.uniform(1.2, 4) * k, "#fff", op(f"{r.uniform(.2, o):.2f}")) for _ in range(n))


def drift(y, col, seed, amp=26, w=W, h=H):
    r = R(seed)
    xs = list(range(-100, w + 500, 300))
    ys = [y + r.uniform(-amp, amp) for _ in xs]
    d = f"M{xs[0]} {h} L{xs[0]} {ys[0]:.0f} "
    d += " ".join(f"C{xs[i]+110} {ys[i]-14:.0f} {xs[i+1]-110} {ys[i+1]-14:.0f} {xs[i+1]} {ys[i+1]:.0f}" for i in range(len(xs) - 1))
    return path(d + f" L{xs[-1]} {h} Z", col)


# ---------------------------------------------------------------- the city of cliffs
def cliff(x, base, w, h, col, seed, holes=0, windows=True, cap="#aab8d0"):
    """A tall house that has become a rock: a jagged top with snow on it, blind window hollows, here and there a crimson hole."""
    r = R(seed)
    n = 7
    top = [(x + w * i / n, base - h + r.uniform(-38, 30)) for i in range(n + 1)]
    out = poly([(x - 14, base)] + top + [(x + w + 14, base)], col)
    out += path("M" + " L".join(f"{a:.0f} {b:.0f}" for a, b in top), "none", cap, 9, op(.75))
    cols, rows = max(2, int(w // 62)), max(2, int((h - 90) // 86))
    cells = [(x + w * (i + .5) / cols - 13, base - h + 74 + j * 86) for i in range(cols) for j in range(rows)]
    r.shuffle(cells)
    for k, (a, b) in enumerate(cells):
        if k < holes:
            out += glow(a + 13, b + 24, 70, "#e0452c", .65) + path(f"M{a} {b+46} Q{a-3} {b+6} {a+13} {b} Q{a+31} {b+8} {a+27} {b+46} Z", "#c8442a")
            out += ell(a + 13, b + 33, 7, 10, "#ffb45a")
        elif windows:
            out += rect(a, b, 26, 44, "#07060c", 6, op(.55)) + rect(a - 3, b + 44, 32, 5, cap, 2, op(.45))
    return out


def spire(x, base, col):
    return rect(x - 55, base - 150, 110, 150, col) + poly([(x - 34, base - 150), (x, base - 215), (x + 34, base - 150)], col) + poly([(x - 8, base - 200), (x, base - 430), (x + 8, base - 200)], col)


def mammoth(x, y, s=1.0, col="#1b1f33", flip=1, e=""):
    """Facing left; (x, y) is the ground under the middle of the body."""
    b = path("M-190 -150 C-170 -330 40 -370 140 -290 C230 -250 250 -160 236 -60 L230 0 L168 0 L158 -96 C130 -80 96 -76 66 -78 L60 0 L0 0 L-8 -92 "
             "C-40 -92 -70 -96 -96 -112 L-106 0 L-166 0 L-170 -120 Z", col)
    head = path("M-150 -300 C-230 -330 -300 -260 -292 -180 C-288 -130 -300 -80 -318 -54 C-336 -28 -368 -30 -372 -58 C-390 -30 -372 6 -334 2 C-292 -4 -262 -50 -242 -122 "
                "C-210 -108 -170 -118 -148 -150 Z", col)
    tusk = path("M-262 -140 C-270 -50 -350 -26 -420 -62 C-444 -76 -450 -104 -436 -122", "none", "#d9d2bd", 15)
    ear = path("M-168 -262 C-130 -270 -112 -214 -146 -180 C-170 -196 -182 -232 -168 -262 Z", "#252a42")
    hair = "".join(line(i, -90 - (i % 40), i - 6, -52 - (i % 23), col, 7) for i in range(-90, 150, 17))
    return g(b + head + hair + ear + tusk + circ(-232, -224, 5, "#d9d2bd"), x, y, s, flip, e)


# ---------------------------------------------------------------- people
def sit(x, y, s=1.0, col=INK, flip=1):
    """A man squatting on his heels, knees up, head thrown back a little; facing right."""
    b = path("M-52 0 C-66 -40 -54 -92 -20 -116 C-2 -128 18 -122 26 -104 C30 -88 22 -76 14 -66 L52 -82 L66 -66 L44 -6 L60 0 L26 0 L36 -42 L4 -30 C0 -18 -8 -8 -12 0 Z", col)
    return g(b + circ(14, -142, 25, col) + path("M-4 -96 L46 -74 L76 -92", "none", col, 15), x, y, s, flip)


def man(x, y, s=1.0, col=INK, flip=1, arm=0, belt=True):
    """Standing, in a long overcoat tied with a strap; arm=1 holds something out to the right."""
    b = path("M-38 -222 C-20 -240 20 -240 38 -222 L54 -70 L46 -62 L-46 -62 L-54 -70 Z", col) + rect(-30, -66, 22, 66, col) + rect(8, -66, 22, 66, col) + circ(0, -262, 28, col)
    b += path("M24 -212 L72 -160 L112 -176" if arm else "M30 -212 C48 -180 50 -140 46 -116", "none", col, 19) + path("M-30 -212 C-48 -180 -50 -140 -46 -116", "none", col, 19)
    if belt:
        b += rect(-47, -148, 94, 9, "#4a3526", 3)
    return g(b, x, y, s, flip)


def woman(x, y, s=1.0, col=INK, flip=1):
    b = path("M-24 -214 C-8 -226 10 -226 24 -214 L20 -150 C34 -100 52 -40 58 0 L-58 0 C-52 -40 -34 -100 -20 -150 Z", col)
    b += circ(0, -250, 26, col) + ell(-14, -244, 17, 22, col) + ell(14, -244, 17, 22, col) + path("M20 -206 C40 -176 48 -150 46 -122", "none", col, 13)
    return g(b, x, y, s, flip)


# ---------------------------------------------------------------- the cave room
def room(c1="#241b2b", c2="#140f1a", floor="#1b1114", fy=700, vault=True):
    out = vgrad(0, 0, W, fy, c2, c1) + vgrad(0, fy, W, H - fy, floor, "#0a0708")
    out += "".join(line(x, fy, 800 + (x - 800) * 1.7, H, "#000", 3, op(.35)) for x in range(-100, 1800, 130))
    if vault:   # the ceiling hangs like the roof of a cave
        out += path("M0 0 L1600 0 L1600 190 C1500 120 1430 150 1340 96 C1240 40 1160 130 1040 80 C940 40 850 78 760 54 C650 24 560 110 460 76 C340 36 260 150 170 108 C100 80 50 130 0 190 Z", "#0b0810")
    return out


def stove(x, y, s=1.0, fire=1.0, pipe=True, kettle=False):
    """The cave god: a squat rusty cast-iron stove on short legs; (x, y) is the floor under its middle."""
    out = glow(x, y - 90 * s, 520 * s * (.45 + .55 * fire), FIRE, .62 * fire + .08)
    b = ""
    if pipe:
        b += path("M40 -190 L40 -360 L260 -420 L520 -420", "none", "#2a1a17", 38) + path("M40 -190 L40 -360 L260 -420 L520 -420", "none", "#5a3526", 14, op(.6))
    b += rect(-96, -40, 22, 40, "#3a1f18", 6) + rect(74, -40, 22, 40, "#3a1f18", 6) + rect(-122, -178, 244, 146, "#7c3b25", 28) + rect(-138, -198, 276, 30, "#5a2a1c", 10)
    b += rect(-122, -66, 244, 12, "#4a2216", 4) + rect(-58, -150, 116, 78, "#210d09", 14)
    if fire > 0:
        b += rect(-50, -143, 100, 64, "#e2571f", 10, op(f"{min(1, fire + .2):.2f}"))
        b += path("M-42 -80 Q-36 -130 -20 -108 Q-8 -152 8 -112 Q24 -140 30 -104 Q42 -112 44 -80 Z", "#ffcf6a", e=op(f"{fire:.2f}"))
    b += line(-20, -150, -20, -72, "#210d09", 7) + line(20, -150, 20, -72, "#210d09", 7)
    if kettle:
        b += g(kettle_shape(), -52, -198, 1.0)
    return out + g(b, x, y, s)


def kettle_shape(col="#2c2a31"):
    return (path("M-46 0 C-56 -50 -36 -72 0 -72 C36 -72 56 -50 46 0 Z", col) + rect(-22, -84, 44, 14, col, 6) + circ(0, -90, 8, col)
            + path("M-30 -70 C-24 -112 24 -112 30 -70", "none", col, 9) + path("M44 -26 L84 -56 L92 -50", "none", col, 12) + path("M-38 -40 Q-20 -66 4 -66", "none", "#ff9a45", 4, op(.6)))


def bed(x, y, s=1.0, figure=True, flat=False, quilt="#4a2c40"):
    """Nickel bedstead seen from the side; head at the left. A woman lies under blankets."""
    b = "".join(line(i, -250, i, -80, "#9aa0ac", 9) for i in range(0, 101, 33)) + path("M0 -250 Q50 -285 100 -250", "none", "#b9bfca", 11)
    b += line(0, -250, 0, 0, "#b9bfca", 14) + line(100, -250, 100, 0, "#b9bfca", 14) + line(620, -180, 620, 0, "#b9bfca", 14) + circ(0, -260, 14, "#d5dae3") + circ(620, -190, 12, "#d5dae3")
    b += rect(14, -96, 600, 40, "#6a6470", 8) + ell(150, -122, 84, 34, "#cfc8bc")
    if figure:
        h = 36 if flat else 70
        b += circ(168, -150, 31, "#d8c3ae") + path("M138 -164 C150 -196 202 -190 200 -156 C186 -170 168 -176 158 -160 C150 -148 150 -134 156 -124 C136 -130 130 -146 138 -164 Z", "#2a1b1c")
        b += path(f"M196 -96 L196 {-130} C250 {-96-h*1.5:.0f} 340 {-96-h:.0f} 420 {-96-h*.8:.0f} C500 {-96-h*1.1:.0f} 560 {-96-h*.6:.0f} 612 -96 Z", quilt)
        b += path(f"M214 {-122} C290 {-96-h*.9:.0f} 400 {-96-h*.3:.0f} 590 -104", "none", "#6b4058", 6)
    else:
        b += path("M190 -96 C260 -150 380 -120 612 -96 Z", quilt)
    return g(b, x, y, s)


def desk(x, y, s=1.0, top="#4a211c"):
    return g(rect(0, -190, 440, 30, top, 6) + rect(16, -160, 130, 150, "#37170f", 4) + rect(300, -160, 130, 150, "#37170f", 4)
             + "".join(rect(32, -146 + i * 46, 98, 34, "#4a211c", 3) + circ(81, -129 + i * 46, 5, GOLD) for i in range(3))
             + rect(20, -10, 20, 10, "#37170f") + rect(400, -10, 20, 10, "#37170f"), x, y, s)


def books(x, y, seed, n=6, s=1.0):
    r = R(seed)
    out, yy = "", 0
    for _ in range(n):
        w, h = r.uniform(90, 140), r.uniform(16, 24)
        yy -= h
        out += rect(r.uniform(-12, 12), yy, w, h - 2, r.choice(["#5b2a2a", "#2e3b52", "#4a4026", "#3d2a44", "#27433a"]), 3) + line(14, yy + h / 2, 40, yy + h / 2, GOLD, 3, op(.6))
    return g(out, x, y, s)


def iron(x, y, s=1.0):
    return g(path("M0 0 L110 0 L96 -34 C60 -40 20 -26 0 0 Z", "#1d1b22") + path("M26 -34 C34 -72 86 -72 90 -38", "none", "#1d1b22", 11), x, y, s)


def potatoes(x, y, n=5, s=1.0):
    return g("".join(ell(i * 42 + (i % 2) * 5, -17 - (i % 3) * 2, 22, 17, "#e3d3a4") + circ(i * 42 - 5, -20, 2.5, "#8a7648") for i in range(n)), x, y, s)


def axe(x, y, s=1.0, ang=-20):
    return g(f'<g transform="rotate({ang})">' + rect(-8, -190, 16, 190, "#6b4a30", 7) + path("M-10 -190 L-66 -206 Q-84 -170 -66 -136 L-10 -154 Z", "#8d929c") + "</g>", x, y, s)


def chest(x, y, s=1.0, col="#2b1512"):
    return g(rect(0, -330, 200, 330, col, 8) + "".join(rect(14, -312 + i * 62, 172, 50, "#3c1d17", 4) + circ(100, -287 + i * 62, 6, GOLD) for i in range(5)), x, y, s)


def logs(x, y, rows=4, per=7, seed=2, s=1.0):
    r = R(seed)
    out = ""
    for j in range(rows):
        for i in range(per - (j % 2)):
            a, b, rr = i * 66 + (j % 2) * 33 + r.uniform(-4, 4), -34 - j * 56, r.uniform(26, 34)
            out += circ(a, b, rr, "#5d3f28") + circ(a, b, rr * .74, "#c79868") + circ(a, b, rr * .42, "none", 'stroke="#9a6c44" stroke-width="3"') + line(a, b, a + rr * .55, b - rr * .3, "#7a5232", 3)
    return g(out, x, y, s)


def frost_window(x, y, w, h, sk=("#16213f", "#42557e"), seed=4, view="", frost=True):
    r = R(seed)
    out = vgrad(x, y, w, h, *sk) + view
    if frost:
        for cx, cy in ((x, y), (x + w, y), (x, y + h), (x + w, y + h)):
            for _ in range(26):
                a, b = cx + (1 if cx == x else -1) * abs(r.gauss(0, w * .13)), cy + (1 if cy == y else -1) * abs(r.gauss(0, h * .13))
                out += circ(min(max(a, x + 6), x + w - 6), min(max(b, y + 6), y + h - 6), r.uniform(4, 18), ICE, op(f"{r.uniform(.08, .3):.2f}"))
    out += line(x + w / 2, y, x + w / 2, y + h, "#2a2030", 12) + line(x, y + h * .4, x + w, y + h * .4, "#2a2030", 12)
    return out + rect(x - 8, y - 8, w + 16, h + 16, "none", 0, 'stroke="#2a2030" stroke-width="18"') + rect(x - 26, y + h + 8, w + 52, 18, "#3a2c3c", 4)


def phial(x, y, s=1.0):
    b = rect(-20, -66, 40, 66, "#1c3f9e", 9) + rect(-9, -88, 18, 24, "#1c3f9e", 3) + rect(-12, -102, 24, 16, "#6d5236", 4) + rect(-12, -52, 7, 40, "#7fa2f0", 3, op(.8)) + rect(-14, -34, 28, 18, "#d9d2bd", 2, op(.85))
    return glow(x, y - 45 * s, 90 * s, "#4f7dff", .6) + g(b, x, y, s)


def bulb(x, y, length=250):
    return (glow(x, y + length + 28, 520, "#f6f4dc", .6) + line(x, y, x, y + length, "#1a161c", 5) + rect(x - 14, y + length - 4, 28, 26, "#6d6a62", 4)
            + circ(x, y + length + 44, 28, "#fffce6"))


def letters(seed, x, y, n=14, spread=150):
    r = R(seed)
    out = ""
    for _ in range(n):
        a, b = x + r.uniform(-spread, spread), y + r.uniform(-spread * .12, spread * .12)
        col = r.choice(["#e9dcb0", "#c9d6e6", "#efece2", "#e9dcb0"])
        out += f'<g transform="translate({a:.0f} {b:.0f}) rotate({r.uniform(-28, 28):.0f})">' + rect(-34, -22, 68, 44, col, 2) + "".join(line(-24, -10 + i * 10, 18, -10 + i * 10, "#6a5a4a", 2, op(.6)) for i in range(3)) + "</g>"
    return out


def wooden_horse(x, y, s=1.0):
    col = "#b98450"
    b = (ell(0, -62, 52, 28, col) + path("M26 -76 L54 -132 L88 -118 L80 -102 L62 -106 L50 -60 Z", col) + path("M52 -134 L58 -152 L66 -130 Z", col)
         + path("M40 -126 Q22 -100 24 -76", "none", "#5a3524", 11) + path("M-50 -68 Q-82 -58 -72 -20", "none", "#5a3524", 12)
         + "".join(line(a, -46, a2, -8, col, 11) for a, a2 in ((-32, -40), (-10, -8), (22, 20), (40, 50))) + rect(-70, -12, 148, 12, "#7b5030", 6) + circ(64, -122, 3, INK))
    return g(b, x, y, s)


# ---------------------------------------------------------------- the pictures
def p01():
    b = vgrad(0, 0, W, H, "#0b1030", "#25325a", "#6d7f9e") + snow(1, 120, .5, W, 500, .7)
    b += circ(1260, 150, 44, "#e9eefc", op(.85)) + glow(1260, 150, 220, "#dfe6ff", .35)
    b += spire(1010, 600, "#3a4668")
    b += cliff(330, 640, 190, 300, "#333e60", 11, windows=False) + cliff(900, 650, 230, 270, "#333e60", 12, windows=False)
    b += cliff(-40, 760, 330, 640, "#1c2340", 13, 1) + cliff(230, 760, 220, 430, "#222a4a", 14) + cliff(1140, 760, 250, 480, "#222a4a", 15, 1) + cliff(1370, 780, 290, 660, "#1a2038", 16)
    b += drift(716, "#8ea0bf", 3) + mammoth(792, 758, 1.12, "#141828")
    b += drift(786, "#b7c6dc", 4, 30)
    r = R(5)
    b += "".join(path(f"M{x:.0f} {y:.0f} q{r.uniform(60, 150):.0f} {-r.uniform(8, 36):.0f} {r.uniform(180, 330):.0f} {r.uniform(-14, 10):.0f}", "none", "#eef3fb", r.uniform(2, 6), op(f"{r.uniform(.2, .55):.2f}"))
                 for x, y in ((r.uniform(-100, 520), r.uniform(560, 860)) for _ in range(34)))
    return b + snow(6, 300, .85)


def p02():
    b = room()
    b += frost_window(110, 220, 230, 300)
    b += chest(30, 760, 1.05) + axe(300, 752, 1.0, 16)
    b += desk(380, 720, .95) + books(396, 538, 7, 6) + iron(560, 538, .9) + potatoes(690, 540, 4, .8)
    b += bed(1025, 790, .88)
    b += stove(910, 810, 1.0, 1.0, kettle=True)
    b += logs(1280, 884, 2, 5, 8, .8) + sit(720, 846, 1.25, INK)
    return b


def p03():
    b = vgrad(0, 0, W, H, "#1f5fb4", "#5f9fd8", "#cbe1ee")
    r = R(31)

    def branch(x, y, ang, ln, w):
        x2, y2 = x + ln * math.cos(ang), y + ln * math.sin(ang)
        out = path(f"M{x:.0f} {y:.0f} Q{(x+x2)/2 + r.uniform(-18, 18):.0f} {(y+y2)/2 + r.uniform(-18, 18):.0f} {x2:.0f} {y2:.0f}", "none", "#2c201c", w)
        if w > 5:
            for d in (-.55, .5):
                out += branch(x2, y2, ang + d + r.uniform(-.2, .2), ln * .74, w * .62)
        elif r.random() < .55:
            out += f'<g transform="translate({x2:.0f} {y2:.0f}) rotate({r.uniform(-60, 60):.0f})">' + path("M0 0 Q18 16 4 44 Q-18 22 0 0 Z", r.choice(["#d9a02c", "#c9761f", "#e6bd45", "#8d5a24"])) + "</g>"
        return out
    b += branch(-30, 640, -.7, 280, 46) + branch(1640, 520, math.pi + .55, 260, 38) + branch(-20, 120, .2, 220, 20)
    for _ in range(26):
        b += f'<g transform="translate({r.uniform(80, 1520):.0f} {r.uniform(240, 880):.0f}) rotate({r.uniform(-160, 160):.0f}) scale({r.uniform(.6, 1.4):.2f})">' + path("M0 0 Q20 16 4 46 Q-20 24 0 0 Z", r.choice(["#d9a02c", "#c9761f", "#e6bd45"])) + "</g>"
    return b


def p04():
    b = vgrad(0, 0, W, H, "#0b0d18", "#1a2031")
    b += rect(0, 0, 420, H, "#151a29") + frost_window(120, 90, 190, 300, ("#223055", "#5a6c92"), 41)
    b += poly([(120, 470), (310, 470), (900, 900), (420, 900)], "#7f93bd", op(.13))
    for i in range(12):   # the flight going down to the right
        x, y = 360 + i * 82, 330 + i * 48
        b += rect(x, y, 96, H - y, "#242b40" if i % 2 else "#212840") + rect(x - 6, y, 108, 12, "#8fa5c4", 4, op(.85))
        b += path(f"M{x+20} {y+12} l6 {22 + (i * 7) % 30} l6 {-(22 + (i * 7) % 30)} Z", ICE, e=op(.7))
    b += path("M380 170 L1360 746", "none", "#0a0a10", 18) + "".join(line(400 + i * 96, 182 + i * 56.4, 400 + i * 96, 340 + i * 56.4, "#0a0a10", 9) for i in range(10))
    b += rect(1420, 330, 150, 570, "#191420") + poly([(1432, 360), (1462, 372), (1462, 890), (1432, 900)], "#ffb45a", op(.85)) + glow(1440, 640, 330, FIRE, .45)
    b += man(770, 570, 1.12, "#07070c", 1, 1) + path("M880 380 L862 456 L936 456 L918 380 Z", "#6d7484") + path("M882 380 C884 350 914 350 916 380", "none", "#9aa2b2", 6) + ell(899, 380, 18, 5, "#c9d6e6")
    return b + snow(42, 40, .5, 420, 500)


def p05():
    b = room("#2c2218", "#17110d", "#221610", 700, False)
    b += rect(100, 170, 360, 18, "#4a3020") + "".join(path(f"M{x} 170 C{x-34} 150 {x-30} 100 {x} 98 C{x+34} 100 {x+36} 150 {x} 170 Z", "#6b4a30") for x in (150, 250, 380))
    b += frost_window(1230, 150, 250, 300, ("#101a34", "#2f4268"), 51)
    b += glow(620, 330, 520, "#ffc066", .38) + rect(520, 380, 62, 90, "#5a5048", 8) + path("M551 380 Q528 340 551 300 Q574 340 551 380 Z", "#ffd98a") + rect(480, 470, 150, 16, "#4a3020")
    # the sink with the brass tap
    b += rect(1010, 540, 290, 90, "#8c8f93", 26) + rect(1040, 630, 40, 150, "#53565c") + rect(1230, 630, 40, 150, "#53565c")
    b += path("M1180 420 L1120 420 L1120 456", "none", GOLD, 20) + rect(1140, 392, 40, 14, GOLD, 5) + path("M1120 466 L1120 556", "none", "#cfe3f2", 9, op(.85))
    # Obertyshev: a coat tied with rope, a face grown over with reddish weeds, yellow stone teeth
    m = path("M-150 0 C-160 -230 -120 -380 -62 -420 L62 -420 C120 -380 160 -230 150 0 Z", "#100c0c") + circ(0, -490, 86, "#8d6f58")
    r = R(52)
    m += "".join(path(f"M{x:.0f} {y:.0f} q{r.uniform(-14, 14):.0f} {r.uniform(10, 30):.0f} {r.uniform(-22, 22):.0f} {r.uniform(30, 62):.0f}", "none", r.choice(["#a5562a", "#8a431f", "#c0743a"]), 4)
                 for x, y in ((r.uniform(-76, 76), r.uniform(-470, -426)) for _ in range(150)))
    m += "".join(line(r.uniform(-70, 70), -548 - r.uniform(0, 18), r.uniform(-90, 90), -590 - r.uniform(0, 24), "#7a3c1e", 6) for _ in range(40))
    m += path("M-46 -452 Q0 -418 46 -452 L40 -436 Q0 -402 -40 -436 Z", "#2a1008") + "".join(rect(x, -450 + abs(x + 7) * -.16 + 6, 13, 22, "#e6c24a", 3) for x in range(-38, 30, 17))
    m += ell(-30, -510, 12, 6, "#e6c24a") + ell(30, -510, 12, 6, "#e6c24a") + circ(-30, -510, 4, INK) + circ(30, -510, 4, INK)
    m += path("M-136 -190 Q0 -160 136 -190", "none", "#b09262", 16) + path("M20 -178 l30 74 M40 -180 l52 56", "none", "#b09262", 11)
    b += g(m, 830, 880, 1.02)
    b += man(330, 880, 1.7, "#08060a", 1, 1) + path("M520 580 L500 700 L610 700 L590 580 Z", "#535a68") + path("M524 580 C528 532 582 532 586 580", "none", "#8a92a2", 8)
    return b


def p06():
    b = rect(0, 0, W, H, "#0a0a10")
    b += rect(470, 60, 700, 840, "#161420") + glow(1040, 320, 420, "#8fa5c4", .22)
    b += logs(500, 900, 11, 11, 61, 1.0)
    b += poly([(0, 0), (480, 40), (480, 900), (0, 900)], "#20171a") + rect(80, 100, 320, 330, "#291d20", 8) + rect(80, 480, 320, 330, "#291d20", 8) + circ(420, 480, 17, GOLD)
    b += poly([(1170, 40), (1600, 0), (1600, 900), (1170, 900)], "#18121a") + rect(1240, 100, 290, 330, "#211922", 8) + rect(1240, 480, 290, 330, "#211922", 8)
    # his hand and sleeve reaching into the stack
    hand = path("M-640 150 C-480 80 -320 20 -190 -16 L-150 74 C-290 120 -440 200 -560 290 Z", "#0b090d")
    hand += path("M-196 -14 C-150 -40 -96 -40 -70 -26 L14 -34 C34 -34 34 -10 14 -8 L-52 2 L24 6 C46 8 42 32 20 30 L-52 28 L8 38 C28 42 22 64 2 60 L-70 52 C-100 76 -130 80 -152 70 Z", "#b9a493")
    b += g(hand, 700, 520, 1.15)
    # his breath: a dotted line
    b += "".join(circ(180 + i * 46, 300 - math.sin(i / 2.2) * 40 - i * 3, 9 - i * .3, ICE, op(f"{.85 - i * .035:.2f}")) for i in range(18))
    return b


def p07():
    b = room("#4a3038", "#241a2a", "#33201a", 690, False)
    b += frost_window(150, 120, 330, 380, ("#aab4c6", "#dfe3ea"), 71)
    b += chest(1370, 740, 1.0)
    b += stove(840, 800, 1.12, 1.0)
    b += bed(40, 880, .72, figure=False)
    b += woman(430, 848, 1.4, "#171019")
    b += man(1170, 860, 1.36, "#110c14", -1, 1, False)
    b += rect(1180, 600, 270, 20, "#4a211c", 5) + line(1200, 620, 1190, 860, "#37170f", 16) + line(1430, 620, 1440, 860, "#37170f", 16)
    b += "".join(rect(x, 560, 46, 40, "#e9e0d0", 10) + path(f"M{x+46} 570 q20 8 0 20", "none", "#e9e0d0", 6) + path(f"M{x+22} 552 q-14 -24 2 -44 q14 -20 0 -40", "none", CREAM, 4, op(.55)) for x in (1215, 1290))
    b += rect(1360, 566, 76, 34, "#101014", 5) + line(1366, 576, 1430, 576, GOLD, 3)
    return b


def p08():
    b = vgrad(0, 0, W, H, "#28508c", "#4e7cb2") + vgrad(0, 720, W, 180, "#31446a", "#182238")
    view = circ(1215, 205, 62, "#f6efd6") + glow(1215, 205, 230, "#f6efd6", .5) + circ(1196, 190, 6, "#8a8268") + circ(1236, 190, 6, "#8a8268") + path("M1196 230 Q1216 242 1236 230", "none", "#8a8268", 5)
    view += rect(1000, 440, 130, 80, "#123a38") + poly([(1130, 520), (1130, 400), (1190, 360), (1250, 400), (1250, 520)], "#123a38") + rect(1250, 430, 120, 90, "#123a38")
    b += frost_window(1000, 110, 360, 410, ("#2f7a72", "#9fd0a8"), 81, view, False)
    b += path("M960 80 C1050 200 1000 380 940 560 L900 560 L900 80 Z", "#cfd8ea", e=op(.85)) + path("M1400 80 C1320 220 1370 380 1420 560 L1460 560 L1460 80 Z", "#cfd8ea", e=op(.85))
    # the piano under its cover
    b += rect(180, 430, 640, 340, "#171424", 8) + path("M160 420 L840 420 L850 640 Q760 600 680 650 Q590 600 500 650 Q410 600 330 650 Q240 600 150 640 Z", "#8d9cc4") + line(170, 424, 830, 424, "#c6d0ea", 10)
    b += rect(190, 690, 620, 34, CREAM, 4) + "".join(rect(x, 690, 12, 22, INK) for x in range(204, 800, 26) if (x // 26) % 7 not in (2, 6))
    b += wooden_horse(430, 420, 1.35) + ell(600, 412, 52, 12, "#c79a4a") + ell(600, 408, 34, 7, "#6d5236")
    b += woman(640, 880, 1.35, "#141a30", -1) + man(850, 890, 1.45, "#0d1022", -1, 1, False)
    r = R(82)
    b += "".join(g(ell(0, 0, 9, 7, CREAM) + path("M8 0 L8 -34 q14 4 14 18", "none", CREAM, 4), r.uniform(920, 1500), r.uniform(580, 700), 1, e=op(.7)) for _ in range(7))
    return b


def p09():
    b = vgrad(0, 0, W, 560, "#4b6fa8", "#c999b0", "#f6c08c") + circ(1130, 500, 64, "#ffd9a0") + glow(1130, 500, 420, "#ffc08a", .6)
    b += spire(420, 560, "#6b5a7c") + rect(0, 500, 380, 60, "#6b5a7c") + rect(470, 480, 260, 80, "#6b5a7c") + rect(1260, 470, 340, 90, "#6b5a7c")
    b += vgrad(0, 560, W, 340, "#e99c92", "#8a6a94", "#3a3f6c")
    r = R(91)
    b += "".join(line(x, y, x + r.uniform(40, 140), y, "#ffd9b8", r.uniform(2, 5), op(f"{r.uniform(.2, .65):.2f}")) for x, y in ((r.uniform(0, 1550), r.uniform(572, 820)) for _ in range(90)))
    b += poly([(820, 664), (880, 628), (1010, 620), (1170, 636), (1210, 668), (1160, 692), (900, 696)], "#7fa8e0") + poly([(820, 664), (900, 696), (1160, 692), (1210, 668), (1180, 710), (880, 716)], "#3f66a8")
    b += poly([(900, 650), (990, 632), (1110, 645), (980, 660)], "#cfe2f6", op(.8))
    b += rect(0, 790, W, 110, "#33283c") + rect(0, 770, W, 30, "#52425a") + "".join(rect(x, 700, 28, 74, "#3d3048", 6) for x in range(60, 1600, 150)) + rect(0, 686, W, 22, "#52425a", 6)
    for x, s, sd in ((150, 1.0, 92), (1470, .85, 93)):
        r = R(sd)
        t = line(x, 800, x + 6, 330, "#241a24", 24 * s)
        for k in range(11):
            y = 640 - k * 30
            for side in (-1, 1):
                t += path(f"M{x+4} {y} q{side*60*s:.0f} -20 {side*r.uniform(70, 170)*s:.0f} {-r.uniform(40, 110):.0f}", "none", "#241a24", 7 * s)
        b += t
    b += woman(510, 874, 1.12, "#1a1222") + man(630, 876, 1.18, "#100c18", -1, 0, False)
    return b


def p10():
    b = room("#232536", "#12131e", "#17131a", 690, True)
    b += frost_window(660, 200, 250, 300, ("#1a2038", "#50557a"), 101)
    b += chest(30, 700, .86) + desk(150, 760, .8) + books(170, 608, 102, 4)
    b += bed(960, 770, .96, flat=True, quilt="#6b6a78")
    b += stove(770, 800, .78, .35, pipe=False)
    # Selikhov: once a very big man, now rattling about in his jacket
    m = path("M-190 -40 C-200 -250 -150 -370 -60 -390 L60 -390 C150 -370 200 -250 190 -40 L70 -50 L0 -70 L-70 -50 Z", "#0c0a10")
    m += rect(-90, -60, 60, 60, "#0c0a10") + rect(30, -60, 60, 60, "#0c0a10") + ell(-66, -4, 56, 20, "#050408") + ell(70, -4, 56, 20, "#050408")
    m += path("M-60 -388 L0 -250 L60 -388", "none", "#3c3648", 9) + rect(-20, -398, 40, 40, "#8a6a58") + circ(0, -440, 62, "#8a6a58")
    m += path("M-48 -420 Q0 -360 48 -420 Z", "#2a1008") + path("M-62 -468 Q0 -520 62 -468 L66 -456 L-66 -456 Z", "#0c0a10") + circ(-22, -448, 5, INK) + circ(22, -448, 5, INK)
    b += g(m, 540, 878, 1.08)
    return b + sit(330, 872, 1.05, "#07060a")


def p11():
    b = room("#1c2a44", "#0f1628", "#0c1426", 600, True)
    b += frost_window(130, 130, 300, 330, ("#0f1a36", "#46618e"), 111)
    b += vgrad(0, 600, W, 300, "#101b34", "#05080f")
    b += "".join(line(x, y, x + 120, y, "#3d5a86", 4, op(.5)) for x, y in ((60, 650), (300, 860), (1380, 640), (1450, 780), (90, 790), (1240, 872)))
    floe = poly([(240, 690), (420, 640), (900, 620), (1330, 655), (1420, 730), (1240, 800), (640, 830), (300, 780)], "#b8d0ea")
    floe += poly([(240, 690), (300, 780), (640, 830), (1240, 800), (1420, 730), (1400, 786), (1230, 856), (650, 884), (310, 838)], "#5f80ab")
    floe += path("M520 645 L640 700 L610 750 L730 825", "none", "#5f80ab", 6)
    b += floe
    # the grand piano and the sofa adrift
    b += path("M360 520 L660 520 C720 520 700 580 640 580 L360 580 Z", "#0b0c14") + path("M370 520 L600 380 L640 400 L520 520 Z", "#11131e") + "".join(line(x, 580, x, 690, "#0b0c14", 18) for x in (390, 540, 630))
    b += rect(850, 560, 420, 130, "#3b1f2a", 40) + rect(890, 620, 350, 80, "#522b39", 18) + ell(870, 640, 44, 66, "#3b1f2a") + ell(1250, 640, 44, 66, "#3b1f2a")
    b += g(path("M-90 0 C-100 -120 -70 -210 -20 -220 L30 -220 C86 -204 106 -110 96 0 Z", "#080910") + circ(4, -250, 46, "#080910") + ell(4, -284, 66, 18, "#080910"), 1120, 700, 1.0)
    b += man(760, 760, .62, "#080910", 1, 0, False)
    return b + snow(112, 110, .6)


def p12():
    b = room("#2a2430", "#141119", "#1d1416", 690, True)
    b += bed(1010, 770, .92)
    b += desk(420, 700, 1.35) + books(450, 444, 121, 4, 1.0) + iron(655, 446, 1.1) + potatoes(840, 448, 2, .9)
    b += bulb(790, 0, 120)
    b += phial(790, 446, 1.35)
    b += stove(300, 850, 1.2, 1.0, pipe=False)
    b += letters(122, 560, 852, 18, 170) + sit(640, 850, 1.4, "#0a080d", -1) + letters(123, 450, 700, 3, 40)
    return b


def p13():
    b = vgrad(0, 0, W, H, "#05060f", "#12152a", "#333853")
    for k, (y, o) in enumerate(((90, .9), (170, .7), (250, .5))):
        b += g(drift(0, "#1b1e36", 130 + k, 46, W, 90), 0, y - 60, 1, 1, op(o))
    b += mammoth(840, 700, 2.0, "#242a48", 1, op(.6))
    b += cliff(-60, 780, 330, 700, "#0d1020", 131, 3, cap="#5d6d92") + cliff(240, 760, 220, 470, "#141830", 132, 2, cap="#5d6d92") + cliff(430, 720, 140, 300, "#1c2140", 133, 1, cap="#5d6d92")
    b += cliff(1050, 720, 150, 320, "#1c2140", 134, 1, cap="#5d6d92") + cliff(1170, 760, 220, 500, "#141830", 135, 2, cap="#5d6d92") + cliff(1360, 790, 310, 720, "#0d1020", 136, 3, cap="#5d6d92")
    b += drift(740, "#56648a", 137) + drift(806, "#7c8bad", 138, 34)
    for x, y, s, f in ((300, 812, .55, 1), (1290, 804, .5, -1)):
        b += glow(x + 60 * f, y - 20, 130, FIRE, .8) + path(f"M{x+44*f} {y} q{8*f} -44 {18*f} -14 q{10*f} -34 {18*f} 14 Z", "#ffbf5a") + sit(x, y, s, "#07060c", f)
    b += man(790, 800, .55, "#07060c", 1, 0)
    r = R(139)
    b += "".join(path(f"M{x:.0f} {y:.0f} q{r.uniform(60, 130):.0f} {-r.uniform(4, 20):.0f} {r.uniform(180, 300):.0f} 0", "none", ICE, r.uniform(2, 4), op(f"{r.uniform(.15, .4):.2f}"))
                 for x, y in ((r.uniform(-100, 1300), r.uniform(750, 890)) for _ in range(22)))
    return b + snow(140, 220, .7)


PICTURES = {"01_mammoth": p01, "02_cave_bedroom": p02, "03_october": p03, "04_stairs": p04, "05_kitchen": p05, "06_woodpile": p06, "07_name_day": p07,
            "08_blue_room": p08, "09_embankment": p09, "10_selikhov": p10, "11_ice_study": p11, "12_letters": p12, "13_night_caves": p13}


def cover(title, author, sub):
    """3000x3000: among the cliffs of the frozen city one cave, and in it the iron stove."""
    b = vgrad(0, 0, 3000, 3000, "#0a0e28", "#1f2a50", "#3c4a70", "#171224")
    b += snow(201, 260, .5, 3000, 1600, 1.4)
    city = cliff(-60, 760, 300, 620, "#161c36", 202, 1) + cliff(220, 760, 210, 400, "#222b4c", 203) + cliff(1180, 760, 230, 430, "#222b4c", 204) + cliff(1380, 780, 300, 650, "#161c36", 205, 1)
    b += g(city, 0, 1070, 1.875)
    b += mammoth(1560, 2250, 1.75, "#101428")
    b += g(drift(0, "#8394b6", 206, 30, 1600, 300), 0, 2230, 1.875) + g(drift(0, "#aebdd6", 207, 36, 1600, 300), 0, 2420, 1.875)
    # the cave mouth with the stove
    b += path("M880 2760 C860 2300 1100 2060 1500 2050 C1910 2060 2130 2310 2120 2760 Z", "#130c14") + glow(1500, 2560, 780, FIRE, .6)
    b += stove(1500, 2700, 2.0, 1.0, pipe=False) + sit(1140, 2730, 2.5, "#080509") + woman(1850, 2735, 1.7, "#080509", -1)
    b += g(drift(0, "#c3d0e4", 208, 20, 1600, 200), 0, 2725, 1.875) + snow(209, 200, .8, 3000, 3000, 1.8)
    txt = '<g font-family="Lora, Georgia, serif" text-anchor="middle">'
    txt += f'<text x="1500" y="300" font-size="100" letter-spacing="30" fill="{GOLD}">{author}</text>'
    txt += f'<text x="1500" y="720" font-size="330" font-weight="700" fill="{CREAM}">{title}</text>'
    txt += rect(1270, 860, 460, 7, GOLD) + rect(1370, 892, 260, 3, GOLD) + f'<text x="1500" y="1030" font-size="88" letter-spacing="18" fill="{CREAM}" opacity=".85">{sub}</text></g>'
    return svg(b + txt, 3000, 3000, vignette=False)


if __name__ == "__main__":
    os.makedirs("art", exist_ok=True)
    for name, f in PICTURES.items():
        _ids[0] = 0
        open(f"art/{name}.svg", "w", encoding="utf-8").write(svg(f()))
    for fn, a in (("cover", ("The Cave", "YEVGENY ZAMYATIN", "A STORY · 1920")), ("cover_ru", ("Пещера", "ЕВГЕНИЙ ЗАМЯТИН", "РАССКАЗ · 1920"))):
        _ids[0] = 0
        open(f"art/{fn}.svg", "w", encoding="utf-8").write(cover(*a))
    print(len(PICTURES), "pictures + 2 covers")

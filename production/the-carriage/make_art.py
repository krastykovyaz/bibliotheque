#!/usr/bin/env python3
"""The illustrations of The Carriage: art/*.svg (1600x900) and the two covers (3000x3000). A southern district town in summer, a cavalry
regiment with plumes and moustaches, a general who smokes, a bay mare, and one light carriage. Flat comic figures. Run in this folder."""
import math, os, random

W, H = 1600, 900
INK, CREAM, GOLD, SKIN, WHITE = "#2a1c1a", "#f4ead2", "#d2a44a", "#e8b894", "#fbf7ee"
GREEN, RED, NAVY, BROWN, BAY, GRASS, DUST = "#2f5a46", "#a83a2e", "#27345a", "#6b4430", "#8a4524", "#7d9a4a", "#d8bd86"


def R(s): return random.Random(s)
def op(o): return f'opacity="{o}"'
def rect(x, y, w, h, f, rx=0, e=""): return f'<rect x="{x:.0f}" y="{y:.0f}" width="{w:.0f}" height="{h:.0f}" rx="{rx}" fill="{f}" {e}/>'
def circ(x, y, r, f, e=""): return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r:.1f}" fill="{f}" {e}/>'
def ell(x, y, rx, ry, f, e=""): return f'<ellipse cx="{x:.1f}" cy="{y:.1f}" rx="{rx:.1f}" ry="{ry:.1f}" fill="{f}" {e}/>'
def path(d, f="none", s=None, w=0, e=""):
    st = f' stroke="{s}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"' if s else ""
    return f'<path d="{d}" fill="{f}"{st} {e}/>'
def poly(pts, f, e=""): return path("M" + " L".join(f"{x:.0f} {y:.0f}" for x, y in pts) + " Z", f, e=e)
def line(x1, y1, x2, y2, s, w, e=""): return path(f"M{x1:.0f} {y1:.0f} L{x2:.0f} {y2:.0f}", "none", s, w, e)
def g(inner, x=0, y=0, s=1.0, flip=1, rot=0, e=""):
    return f'<g transform="translate({x:.0f} {y:.0f}) rotate({rot}) scale({s*flip:.3f} {s:.3f})" {e}>{inner}</g>'


_ids = [0]
def _id():
    _ids[0] += 1
    return f"d{_ids[0]}"


def vgrad(x, y, w, h, *cols):
    i = _id()
    st = "".join(f'<stop offset="{k / (len(cols) - 1):.2f}" stop-color="{c}"/>' for k, c in enumerate(cols))
    return f'<defs><linearGradient id="{i}" x1="0" y1="0" x2="0" y2="1">{st}</linearGradient></defs>' + rect(x, y, w, h, f"url(#{i})")


def glow(x, y, r, col="#ffd27a", o=0.8):
    i = _id()
    return (f'<defs><radialGradient id="{i}"><stop offset="0" stop-color="{col}" stop-opacity="{o}"/><stop offset=".45" stop-color="{col}" stop-opacity="{o*.35:.2f}"/>'
            f'<stop offset="1" stop-color="{col}" stop-opacity="0"/></radialGradient></defs>' + circ(x, y, r, f"url(#{i})"))


def svg(body, w=W, h=H, vignette=True):
    v = ""
    if vignette:
        v = (f'<defs><radialGradient id="vig" cx=".5" cy=".48" r=".76"><stop offset=".6" stop-color="#000" stop-opacity="0"/>'
             f'<stop offset="1" stop-color="#1a0c06" stop-opacity=".42"/></radialGradient></defs><rect width="{w}" height="{h}" fill="url(#vig)"/>')
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}">{body}{v}</svg>'


# ---------------------------------------------------------------- landscape
def cloud(x, y, s=1.0, o=.85):
    return g("".join(ell(a, b, rx, ry, WHITE) for a, b, rx, ry in ((0, 0, 90, 34), (60, -22, 70, 40), (130, 2, 82, 30), (-60, 8, 60, 22))), x, y, s, e=op(o))


def sky(top="#6fa9d6", bottom="#e9ddb6", sun=(1330, 150), clouds=True):
    out = vgrad(0, 0, W, H, top, bottom)
    if sun:
        out += glow(*sun, 330, "#fff2b8", .75) + circ(*sun, 52, "#fff3c4")
    if clouds:
        out += cloud(250, 150) + cloud(880, 100, .7, .7)
    return out


def ground(y, c1=DUST, c2="#a8864f", seed=3):
    r = R(seed)
    out = vgrad(0, y, W, H - y, c1, c2)
    return out + "".join(ell(r.uniform(0, W), r.uniform(y + 10, H), r.uniform(3, 14), r.uniform(2, 5), "#8a6c3e", op(.45)) for _ in range(120))


def house(x, y, w, h, seed=1, wall="#e6ddc4", roof="#a98a4c", corner=False):
    """A squat daubed house with a reed roof; the rain has made it piebald."""
    r = R(seed)
    out = rect(x, y - h, w, h, wall)
    out += "".join(ell(x + r.uniform(30, w - 30), y - r.uniform(20, h - 20), r.uniform(14, 40), r.uniform(8, 22), "#b09672", op(.65)) for _ in range(4))
    out += poly([(x - 30, y - h + 8), (x + w * .16, y - h - h * .6), (x + w * .84, y - h - h * .6), (x + w + 30, y - h + 8)], roof)
    out += "".join(line(x + w * .16 + i * (w * .68 / 14), y - h - h * .6 + 4, x - 20 + i * ((w + 40) / 14), y - h + 4, "#7c6232", 3, op(.7)) for i in range(15))
    for a in (x + w * .16, x + w * .66):
        out += rect(a, y - h * .72, w * .18, h * .38, "#3b3a44") + line(a + w * .09, y - h * .72, a + w * .09, y - h * .34, wall, 5) + rect(a - 5, y - h * .34, w * .18 + 10, 8, BROWN)
    return out + rect(x + w * .43, y - h * .68, w * .14, h * .68, BROWN)


def wattle(x, y, w, h=100, seed=2):
    out = "".join(line(a, y, a, y - h - 14, "#5a3f26", 13) for a in range(int(x), int(x + w), 80))
    for j in range(int(h // 16)):
        yy = y - 12 - j * 16
        d = f"M{x} {yy} " + " ".join(f"q20 {-12 if (i + j) % 2 else 12} 40 0" for i in range(int(w // 40)))
        out += path(d, "none", "#8a6a3e" if j % 2 else "#74552f", 11)
    return out


def poplar(x, y, s=1.0, col="#4f7040"):
    return g(rect(-8, -80, 16, 80, "#5a3f26") + ell(0, -200, 52, 150, col) + ell(-14, -240, 30, 90, "#678a4e", op(.8)), x, y, s)


def tree(x, y, s=1.0, col="#55763e"):
    r = R(int(x) + 7)
    out = path("M-18 0 C-8 -80 -12 -140 -4 -190 L10 -190 C14 -130 10 -70 20 0 Z", "#4e3522")
    out += "".join(circ(r.uniform(-110, 110), r.uniform(-330, -170), r.uniform(48, 84), r.choice([col, "#678a46", "#44622f"])) for _ in range(16))
    return g(out, x, y, s)


def flowers(seed, x, y, w, h, n=60):
    r = R(seed)
    out = ""
    for _ in range(n):
        a, b = x + r.uniform(0, w), y + r.uniform(0, h)
        out += line(a, b + 22, a, b, "#4f7040", 4) + circ(a, b, r.uniform(6, 13), r.choice(["#d9544a", "#f0c34a", "#e88fb0", "#fbf7ee", "#8f6cc0"])) + circ(a, b, 3.5, "#f6d96a")
    return out


# ---------------------------------------------------------------- animals
def pig(x, y, s=1.0, flip=1):
    b = ell(0, -52, 92, 56, "#d89a8c") + circ(80, -78, 42, "#d89a8c") + ell(120, -70, 22, 18, "#c47f74") + circ(114, -70, 4, INK) + circ(128, -70, 4, INK)
    b += poly([(58, -106), (66, -142), (86, -112)], "#c47f74") + poly([(88, -114), (112, -136), (110, -100)], "#c47f74") + circ(88, -88, 5, INK) + path("M-90 -60 q-26 -16 -14 -30 q14 -8 10 8", "none", "#c47f74", 7)
    b += ell(0, -8, 130, 24, "#7a5b36") + ell(-30, -14, 40, 8, "#9a784c")
    return g(b, x, y, s, flip)


def rooster(x, y, s=1.0, flip=1):
    b = line(-8, -30, -12, 0, "#c8902c", 6) + line(14, -30, 20, 0, "#c8902c", 6) + path("M-34 -60 C-80 -110 -96 -70 -70 -40 C-90 -50 -88 -30 -56 -36 Z", "#1f4a46")
    b += ell(0, -52, 42, 30, "#9c3f22") + path("M18 -66 L34 -112 L52 -100 L36 -50 Z", "#c8692c") + circ(46, -110, 16, "#c8692c")
    b += poly([(60, -114), (78, -108), (60, -102)], "#f0c34a") + path("M36 -122 q6 -18 12 -4 q8 -14 12 4 Z", RED) + circ(50, -114, 3, INK)
    return g(b, x, y, s, flip)


def horse(x, y, s=1.0, col=BAY, flip=1, mane="#2a160e", head_up=0, dapple=False):
    """Facing right; (x, y) is the ground under the middle of the body."""
    b = "".join(path(d, "none", col, 24) for d in ("M-86 -130 L-104 -66 L-92 -8", "M-56 -130 L-52 -62 L-62 -8", "M62 -130 L74 -66 L66 -8", "M92 -136 L116 -80 L110 -8"))
    b += "".join(rect(a - 14, -16, 30, 16, "#1c120e", 4) for a in (-92, -62, 66, 110))
    b += path("M-108 -178 C-170 -160 -160 -70 -190 -50 C-130 -60 -128 -120 -104 -140 Z", mane)
    b += ell(0, -158, 120, 62, col) + circ(-76, -166, 52, col) + circ(78, -164, 50, col)
    hy = -head_up
    b += path(f"M60 -196 L{128} {-292+hy} L{172} {-272+hy} L124 -140 Z", col)
    b += path(f"M126 {-296+hy} C160 {-312+hy} 190 {-270+hy} 226 {-240+hy} C240 {-222+hy} 216 {-204+hy} 198 {-214+hy} C174 {-232+hy} 150 {-246+hy} 134 {-250+hy} Z", col)
    b += poly([(132, -292 + hy), (130, -332 + hy), (154, -300 + hy)], col) + circ(164, -270 + hy, 6, "#110a08") + circ(212, -226 + hy, 4, "#110a08")
    b += path(f"M134 {-300+hy} C110 {-274+hy} 90 -230 54 -196 C86 -214 96 -204 116 {-240+hy} Z", mane)
    b += path(f"M168 {-292+hy} L190 {-232+hy} M182 {-246+hy} L220 {-232+hy}", "none", "#3a2414", 6)
    if dapple:
        r = R(int(x) + 3)
        b += "".join(circ(r.uniform(-100, 90), r.uniform(-192, -128), r.uniform(7, 13), "#c9966a", op(.55)) for _ in range(22))
    return g(b, x, y, s, flip)


def monkey(x, y, s=1.0):
    col = "#6a4a34"
    b = path("M-20 -10 C-80 0 -80 -70 -48 -62", "none", col, 9) + ell(0, -34, 24, 34, col) + circ(2, -84, 24, col) + circ(-22, -86, 10, "#caa080") + circ(26, -86, 10, "#caa080")
    b += ell(4, -78, 15, 14, "#caa080") + circ(-3, -86, 3, INK) + circ(11, -86, 3, INK) + path("M-14 -50 L-34 -24 M16 -50 L40 -66", "none", col, 9) + circ(46, -70, 9, "#d9a02c")
    return g(b, x, y, s)


# ---------------------------------------------------------------- vehicles
def wheel(x, y, r, col="#5a2c1c", rim="#2a160e"):
    out = circ(x, y, r, "none", f'stroke="{rim}" stroke-width="{r*.14:.0f}"') + circ(x, y, r * .88, "none", f'stroke="{col}" stroke-width="{r*.07:.0f}"')
    out += "".join(line(x, y, x + r * .86 * math.cos(i * math.pi / 6), y + r * .86 * math.sin(i * math.pi / 6), col, r * .07) for i in range(12))
    return out + circ(x, y, r * .17, rim) + circ(x, y, r * .08, GOLD)


def carriage(x, y, s=1.0, flip=1, col="#35563f", hood=True, apron=True, steps=False, shafts=True):
    """A light open carriage with a folding leather hood at the back (left); (x, y) is the ground under the middle."""
    b = ""
    if shafts:
        b += path("M150 -110 L380 -76", "none", "#4a2c1a", 14)
    if hood:
        b += path("M-170 -170 C-210 -300 -130 -372 -30 -356 L-52 -318 L-86 -250 L-96 -176 Z", "#241c1c") + path("M-44 -354 L-92 -180 M-102 -352 L-110 -180 M-156 -322 L-132 -180", "none", "#4a3c38", 7)
    b += path("M-178 -180 L-96 -182 C-84 -130 -40 -130 20 -132 C60 -136 70 -190 96 -196 L168 -192 L158 -134 C140 -86 96 -76 50 -76 L-90 -76 C-140 -80 -174 -118 -178 -180 Z", col)
    b += path("M-170 -168 C-160 -110 -120 -90 -80 -90 L56 -90 C112 -92 144 -120 156 -180", "none", GOLD, 6)
    b += path("M-60 -128 L24 -130 L30 -88 L-56 -86 Z", "none", GOLD, 4) + circ(14, -110, 5, GOLD)
    if apron:
        b += path("M-96 -182 C-40 -214 40 -206 96 -196 C70 -190 60 -136 20 -132 C-40 -130 -84 -130 -96 -182 Z", "#3a2a24") + "".join(circ(a, -188 - (6 if -60 < a < 60 else 0), 4, GOLD) for a in range(-60, 70, 30))
    b += path("M96 -196 L120 -236 L176 -232 L168 -192", "none", "#241c1c", 10)
    b += path("M-150 -78 q30 34 76 16 M60 -70 q40 28 76 -4", "none", "#1c1a20", 10)
    if steps:
        b += path("M-24 -76 L-30 -44 L16 -44 M-30 -44 L-36 -16 L12 -16", "none", "#2a1c14", 9)
    b += wheel(-124, -82, 82) + wheel(122, -66, 66)
    return g(b, x, y, s, flip)


def droshky(x, y, s=1.0, flip=1):
    b = path("M80 -80 L270 -60", "none", "#4a2c1a", 10) + path("M-130 -92 L90 -92", "none", "#5a2c1c", 26) + rect(-100, -118, 160, 22, "#3a2a24", 10) + path("M80 -92 q40 -10 40 -60", "none", "#5a2c1c", 12)
    return g(b + wheel(-100, -54, 54) + wheel(78, -48, 48), x, y, s, flip)


# ---------------------------------------------------------------- people
def person(x, y, s=1.0, coat=GREEN, flip=1, hat="plume", moustache=True, belly=0, epaulettes=False, arm="down", legs=NAVY, face=SKIN, mood=0, hair="#3a2418", tails=False, spurs=False):
    """Standing, facing us, (x, y) between the feet; about 330 high. mood: 1 smile, -1 frown, 2 open mouth. arm: down, out, up, akimbo, hip."""
    k = belly
    b = path(f"M-34 -120 L-40 -6 L-12 -6 L-4 -110 L4 -110 L12 -6 L40 -6 L34 -120 Z", legs)
    b += ell(-28, -6, 22, 10, "#14100e") + ell(28, -6, 22, 10, "#14100e")
    if spurs:
        b += line(-44, -8, -62, -4, GOLD, 5) + line(44, -8, 62, -4, GOLD, 5) + circ(-64, -4, 6, GOLD) + circ(64, -4, 6, GOLD)
    if tails:
        b += poly([(-44, -150), (-60, -40), (-24, -50), (-14, -140)], coat) + poly([(44, -150), (60, -40), (24, -50), (14, -140)], coat)
    b += path(f"M-46 -232 C-20 -246 20 -246 46 -232 C{50+k} -200 {56+k} -140 42 -112 L-42 -112 C{-56-k} -140 {-50-k} -200 -46 -232 Z", coat)
    if coat != WHITE:
        b += line(0, -228, 0, -118, GOLD, 4, op(.7)) + "".join(circ(a, b_, 5, GOLD) for a in (-16, 16) for b_ in (-212, -188, -164, -140))
        b += path("M-20 -240 L0 -226 L20 -240", "none", RED if not tails else WHITE, 10)
    arms = {"down": ["M-44 -222 C-66 -190 -66 -150 -58 -120", "M44 -222 C66 -190 66 -150 58 -120"],
            "out": ["M-44 -222 C-66 -190 -66 -150 -58 -120", "M44 -222 L94 -184 L138 -208"],
            "up": ["M-44 -222 L-92 -250 L-106 -312", "M44 -222 L92 -250 L106 -312"],
            "akimbo": ["M-44 -222 L-92 -170 L-44 -138", "M44 -222 L92 -170 L44 -138"],
            "hip": ["M-44 -222 L-90 -170 L-44 -138", "M44 -222 L82 -204 L52 -258"]}[arm]
    for d in arms:
        b += path(d, "none", coat, 24)
        ex, ey = d.split()[-2].lstrip("L"), d.split()[-1]
        b += circ(float(ex.lstrip("C")), float(ey), 13, face)
    if epaulettes:
        for a in (-50, 50):
            b += ell(a, -230, 28, 13, GOLD) + "".join(line(a + i, -226, a + i * 1.15, -204, GOLD, 4) for i in range(-22, 23, 9))
    b += rect(-11, -252, 22, 18, face) + circ(0, -276, 34, face)
    b += circ(-12, -282, 4.5, INK) + circ(12, -282, 4.5, INK) + ell(0, -270, 7, 9, "#d89a7a")
    if mood == 2:
        b += ell(0, -252, 10, 9, "#5a2018")
    elif mood:
        b += path(f"M-12 -254 Q0 {-254 + 12 * mood} 12 -254", "none", "#5a2018", 4)
    if moustache:
        b += path("M0 -262 C-14 -272 -30 -260 -44 -272 C-40 -248 -16 -250 0 -256 C16 -250 40 -248 44 -272 C30 -260 14 -272 0 -262 Z", hair)
    if hat == "plume":
        b += path("M-34 -298 L-30 -340 L30 -340 L34 -298 Z", "#1c1a24") + rect(-40, -302, 80, 10, "#0e0c12", 4) + circ(0, -318, 9, GOLD)
        b += path("M0 -340 C-12 -392 22 -412 50 -388 C24 -392 22 -372 12 -340 Z", WHITE)
    elif hat == "cap":
        b += path("M-36 -298 C-34 -328 34 -328 36 -298 Z", coat) + rect(-37, -304, 74, 11, RED) + path("M-30 -294 L34 -294 L40 -288 L-30 -288 Z", "#14100e")
    elif hat == "top":
        b += rect(-26, -356, 52, 56, "#1c1a20", 4) + rect(-42, -304, 84, 10, "#1c1a20", 4)
    else:
        b += path("M-34 -280 C-42 -330 42 -330 34 -280 C26 -306 -4 -300 -16 -308 C-22 -296 -30 -292 -34 -280 Z", hair)
    return g(b, x, y, s, flip)


def general(x, y, s=1.0, flip=1, arm="down", mood=1, hat="none"):
    return person(x, y, s, "#2c4a6a", flip, hat, True, 26, True, arm, "#1f2a44", "#e0a284", mood, "#8a8480")


def wife(x, y, s=1.0, flip=1, dress=WHITE, arm="down", mood=1, sash="#e88fb0"):
    b = path("M-30 -226 C-10 -238 10 -238 30 -226 L24 -160 C52 -110 80 -40 86 0 L-86 0 C-80 -40 -52 -110 -24 -160 Z", dress)
    b += path("M-26 -162 L26 -162", "none", sash, 14) + path("M-60 -30 Q0 -6 60 -30 M-48 -66 Q0 -46 48 -66", "none", "#d6cdbc", 4)
    arms = {"down": ["M-28 -220 L-52 -176 L-50 -136", "M28 -220 L52 -176 L50 -136"], "up": ["M-28 -220 L-76 -246 L-86 -304", "M28 -220 L76 -246 L86 -304"],
            "out": ["M-28 -220 L-52 -176 L-50 -136", "M28 -220 L82 -188 L130 -196"]}[arm]
    for d in arms:
        b += path(d, "none", dress, 17)
        p = d.split()
        b += circ(float(p[-2].lstrip("L")), float(p[-1]), 10, SKIN)
    b += rect(-9, -248, 18, 18, SKIN) + circ(0, -270, 31, SKIN) + path("M-34 -262 C-46 -320 46 -320 34 -262 C30 -290 4 -296 0 -296 C-4 -296 -30 -290 -34 -262 Z", "#4a2a18")
    b += circ(0, -314, 18, "#4a2a18") + circ(-34, -258, 11, "#4a2a18") + circ(34, -258, 11, "#4a2a18") + circ(-11, -272, 4, INK) + circ(11, -272, 4, INK)
    b += ell(-18, -259, 7, 4, "#e08a80", op(.7)) + ell(18, -259, 7, 4, "#e08a80", op(.7))
    b += ell(0, -254, 7, 8, "#8a2a24") if mood == 2 else path(f"M-9 -255 Q0 {-255 + 9 * mood} 9 -255", "none", "#8a2a24", 4)
    return g(b, x, y, s, flip)


def hero(x, y, s=1.0, flip=1, arm="down", mood=1, hat="none"):
    """Pythagoras Pythagorovich: a high-waisted tailcoat like a uniform, spurs and moustaches."""
    return person(x, y, s, "#7a2f4a", flip, hat, True, 8, False, arm, "#c9b78e", "#efbc9a", mood, "#7a4020", True, True)


def puff(x, y, s=1.0, seed=1, o=.8):
    r = R(seed)
    return g("".join(circ(r.uniform(-60, 60) + i * 9, r.uniform(-30, 30) - i * 13, r.uniform(16, 30) + i * 3, "#eee8dc", op(f"{max(.18, o - i * .06):.2f}")) for i in range(9)), x, y, s)


def pipe(x, y, s=1.0, flip=1):
    return g(path("M0 0 Q60 40 128 52", "none", "#4a2c1a", 8) + path("M122 36 L148 36 L146 66 L124 66 Z", "#8a4a2a"), x, y, s, flip)


# ---------------------------------------------------------------- things
def bottle(x, y, s=1.0, tall=True, col="#2f5236"):
    if tall:
        b = rect(-14, -76, 28, 76, col, 6) + rect(-7, -118, 14, 48, col, 3) + rect(-8, -122, 16, 12, RED, 3) + rect(-14, -56, 28, 28, CREAM, 2)
    else:
        b = path("M-22 0 L-22 -56 C-22 -74 -8 -70 -8 -92 L8 -92 C8 -70 22 -74 22 -56 L22 0 Z", "#6a3418") + rect(-9, -98, 18, 10, GOLD, 3) + rect(-20, -46, 40, 24, CREAM, 2)
    return g(b + line(-8, -66, -8, -10, WHITE, 3, op(.4)), x, y, s)


def glass(x, y, s=1.0, col="#c8692c"):
    return g(path("M-20 -54 L20 -54 L12 0 L-12 0 Z", WHITE, e=op(.55)) + path("M-16 -34 L16 -34 L11 -3 L-11 -3 Z", col), x, y, s)


def candle(x, y, s=1.0):
    b = rect(-18, -8, 36, 8, GOLD, 3) + rect(-5, -44, 10, 38, GOLD) + rect(-8, -104, 16, 62, CREAM, 4) + path("M0 -106 Q-14 -124 0 -146 Q14 -124 0 -106 Z", "#ffcf5a")
    return glow(x, y - 122 * s, 200 * s, "#ffcf7a", .6) + g(b, x, y, s)


def burr(x, y, s=1.0):
    return g("".join(line(0, 0, 24 * math.cos(i * math.pi / 9), 24 * math.sin(i * math.pi / 9), "#6a7a2a", 4) for i in range(18)) + circ(0, 0, 14, "#7c8a34") + circ(-4, -4, 4, "#b06a8a"), x, y, s)


def room(wall="#8a4a42", floor="#7a5230", fy=640):
    out = vgrad(0, 0, W, fy, wall, "#b0705a") + "".join(rect(x, 0, 36, fy, "#fff", 0, op(.05)) for x in range(40, W, 130))
    out += rect(0, fy - 90, W, 90, "#6a3a2a", 0, op(.6)) + vgrad(0, fy, W, H - fy, floor, "#3e2816")
    return out + "".join(line(x, fy, 800 + (x - 800) * 1.8, H, "#2a180c", 3, op(.5)) for x in range(-100, 1800, 120))


def window(x, y, w, h, view=""):
    out = vgrad(x, y, w, h, "#8fc0e4", "#e4ecd0") + view + line(x + w / 2, y, x + w / 2, y + h, WHITE, 10) + line(x, y + h * .4, x + w, y + h * .4, WHITE, 10)
    return out + rect(x - 8, y - 8, w + 16, h + 16, "none", 0, f'stroke="{CREAM}" stroke-width="18"')


def portico(x, y, w, h):
    """The porch of the general's quarters."""
    out = rect(x, y - h - 40, w, h + 40, "#e6d3a4") + poly([(x - 40, y - h - 36), (x + w / 2, y - h - 190), (x + w + 40, y - h - 36)], "#b4604a") + rect(x - 40, y - h - 50, w + 80, 24, CREAM)
    out += rect(x + w / 2 - 62, y - 270, 124, 220, "#5a3524", 6) + line(x + w / 2, y - 270, x + w / 2, y - 50, "#3a2014", 5)
    out += "".join(rect(a, y - 290, 86, 150, "#4a5a6a") + line(a + 43, y - 290, a + 43, y - 140, CREAM, 6) for a in (x + 40, x + w - 126))
    out += "".join(rect(x + i * (w - 40) / 3, y - h, 40, h - 50, CREAM, 6) for i in range(4))
    return out + rect(x - 30, y - 56, w + 60, 28, "#9a6c3e") + rect(x - 60, y - 28, w + 120, 28, "#80552e")


def shed(open_=True):
    """Inside the coach house."""
    out = vgrad(0, 0, W, 700, "#2e1e14", "#55392a") + "".join(line(x, 0, x, 700, "#1c110a", 6, op(.8)) for x in range(0, W + 1, 90))
    out += line(0, 120, W, 120, "#22150c", 34) + line(420, 0, 420, 700, "#22150c", 30) + line(1190, 0, 1190, 700, "#22150c", 30)
    out += vgrad(0, 700, W, 200, "#6a5230", "#38291a")
    r = R(8)
    out += "".join(line(a, b, a + r.uniform(-40, 40), b + r.uniform(-8, 8), "#c9a95a", 3, op(.6)) for a, b in ((r.uniform(0, W), r.uniform(715, 890)) for _ in range(220)))
    out += circ(250, 340, 78, "none", 'stroke="#2a160e" stroke-width="22"') + path("M250 262 L250 170", "none", "#2a160e", 12) + wheel(1420, 420, 96, "#4a2414", "#1c0e08")
    if open_:
        out += poly([(1240, 190), (1560, 190), (1560, 700), (1240, 700)], "#f2e2a8") + poly([(1240, 700), (1560, 700), (1100, 900), (640, 900)], "#ffe7a0", e=op(.22))
    return out


# ---------------------------------------------------------------- the pictures
def p01():
    b = sky("#8db6d2", "#ecdcae") + poplar(90, 560, 1.0) + poplar(1530, 555, .9)
    b += house(150, 600, 330, 170, 11) + house(600, 575, 270, 140, 12, "#ded0b0") + house(990, 595, 350, 165, 13)
    b += ground(590)
    b += ell(560, 790, 330, 66, "#8a6a40") + ell(520, 780, 180, 28, "#a5875a")
    b += pig(430, 800, 1.0) + pig(690, 780, .8, -1) + rooster(1130, 760, 1.1, -1) + rooster(160, 720, .6)
    # the landowner in his half-britzka, half-cart, with sacks of flour
    cart = path("M-150 -130 L100 -130 L80 -60 L-130 -60 Z", BROWN) + "".join(ell(a, -140, 44, 40, "#e8e0cc") for a in (-110, -40, 20)) + wheel(-96, -50, 50) + wheel(60, -50, 50)
    cart += path("M90 -90 L200 -96", "none", "#4a2c1a", 9)
    b += g(person(0, 0, .55, "#c9a85a", 1, "top", False, 10, False, "out"), 1250, 700) + g(cart, 1260, 790, .85) + horse(1450, 792, .66, "#8a4a20") + horse(1120, 800, .3, "#8a4a20")
    return b


def p02():
    b = sky("#8db6d2", "#ecdcae", (200, 130), False) + cloud(700, 130)
    b += ground(600)
    # the tailor's house, one corner forward
    b += poly([(40, 600), (40, 350), (260, 380), (260, 660)], "#e6ddc4") + poly([(260, 660), (260, 380), (430, 340), (430, 590)], "#cfc2a2")
    b += poly([(10, 355), (150, 240), (340, 230), (460, 342), (260, 384)], "#a98a4c") + rect(100, 440, 70, 90, "#3b3a44") + rect(320, 420, 56, 80, "#3b3a44")
    b += path("M300 300 q20 -20 40 0 M300 300 L350 300", "none", INK, 6) + g(path("M-26 -26 L26 26 M-26 26 L26 -26", "none", INK, 7) + circ(-30, 30, 11, "none", f'stroke="{INK}" stroke-width="6"') + circ(30, 30, 11, "none", f'stroke="{INK}" stroke-width="6"'), 210, 420)
    # fifteen years a-building
    b += rect(560, 380, 280, 220, "#b9b0a0") + "".join(rect(560 + (i % 4) * 72 + (j % 2) * 20, 380 + j * 36, 60, 28, "#a59c8c", 3) for i in range(4) for j in range(6))
    b += rect(600, 440, 60, 80, "#3b3a44") + rect(740, 440, 60, 80, "#3b3a44") + poly([(560, 380), (560, 330), (620, 345), (650, 320), (690, 380)], "#b9b0a0") + line(860, 600, 860, 330, BROWN, 12) + line(900, 600, 900, 330, BROWN, 12) + line(850, 420, 910, 420, BROWN, 12)
    # the fashionable grey fence
    b += "".join(rect(x, 420, 46, 190, "#8d8878") + poly([(x, 420), (x + 23, 394), (x + 46, 420)], "#8d8878") for x in range(960, 1560, 52))
    # the little shop
    b += rect(330, 640, 520, 190, "#8a5a34") + poly([(300, 650), (590, 560), (880, 650)], "#6a3f24") + rect(370, 668, 440, 120, "#3a2416")
    b += line(380, 690, 800, 690, "#c9a05a", 5) + "".join(circ(a, 712, 20, "none", 'stroke="#e0a85a" stroke-width="11"') for a in range(410, 600, 36))
    b += "".join(rect(a, 740, 60, 40, "#d9c27a", 6) for a in (640, 710))
    b += rect(350, 786, 480, 24, "#a87040") + person(470, 880, .62, RED, 1, "none", False, 16, False, "akimbo", "#7a2a24", mood=1) + ell(470, 696, 30, 22, RED)
    # two shopmen at their ring-and-spike game
    b += person(1010, 840, .8, "#5a7a9a", 1, "none", False, 0, False, "out", BROWN, mood=1) + person(1330, 840, .8, "#a8763a", -1, "none", False, 0, False, "up", BROWN, mood=2)
    b += ell(1170, 846, 50, 14, "none", 'stroke="#3a3a40" stroke-width="9"') + path("M1160 790 L1180 840", "none", "#3a3a40", 11)
    return b


def p03():
    b = sky() + house(60, 560, 300, 160, 31) + house(520, 545, 260, 140, 32) + house(1180, 565, 330, 165, 33) + poplar(940, 540, 1.1)
    b += ground(560)
    b += wattle(0, 690, 780, 100)
    b += "".join(g(path("M-34 0 C-32 -34 32 -34 34 0 Z", GREEN) + rect(-35, -8, 70, 10, RED), x, 576) for x in (90, 250, 330, 500, 660))
    b += path("M800 640 L830 480 L880 480 L910 640 Z", "#7d7e82") + line(855, 480, 855, 640, "#5c5d62", 4)
    # moustaches peeping from behind the shoulders of a townswoman
    b += person(250, 800, .7, "#6a6a70", 1, "cap", True, 0, False, "down", mood=1) + wife(190, 860, .85, 1, "#c85a4a", mood=1, sash="#f0c34a") + wife(380, 862, .8, -1, "#4a6a9a", mood=0)
    b += person(1010, 860, 1.2, GREEN, 1, "plume", True, 0, True, "akimbo", mood=1) + droshky(1360, 780, 1.0, -1) + person(1370, 692, .55, GREEN, -1, "plume", True, 20, True, "out")
    b += horse(1160, 790, .6, BAY, -1)
    b += person(670, 850, .8, "#e8e2d0", 1, "cap", True, 0, False, "out", mood=0) + g(circ(0, 0, 30, SKIN) + ell(0, 8, 26, 22, WHITE) + circ(-10, -10, 4, INK) + circ(10, -10, 4, INK) + rect(-46, 30, 92, 80, "#8a6a4a", 12), 770, 690)
    return b


def p04():
    b = sky("#74a8d4", "#e9ddb6") + portico(80, 590, 640, 280) + ground(588)
    # the kitchen: smoke, cook, knives
    b += rect(1180, 300, 360, 290, "#c9a870") + poly([(1150, 308), (1360, 190), (1570, 308)], "#8a5a3a") + rect(1440, 170, 54, 90, "#7a4a34") + puff(1470, 150, 1.0, 41) + rect(1230, 380, 150, 130, "#5a3020")
    cook = person(0, 0, .55, WHITE, 1, "none", True, 22, False, "up", "#6a6a70", mood=2) + g(rect(-30, -50, 60, 40, WHITE, 6) + circ(-18, -56, 20, WHITE) + circ(18, -56, 20, WHITE) + circ(0, -66, 22, WHITE), 0, -164)
    b += g(cook, 1305, 545) + "".join(g(path("M0 0 L0 -50 Q16 -40 12 0 Z", "#c9d0d8") + rect(-2, 0, 14, 24, BROWN), x, y, 1, 1, a) for x, y, a in ((1240, 420, -40), (1370, 415, 40)))
    # a courtyard packed with droshkies and carriages
    b += carriage(270, 690, .72) + droshky(700, 668, .8, -1) + carriage(1000, 680, .68, -1, "#6a2e2a") + carriage(1400, 720, .8, 1, "#2c3a5a", False, False)
    b += droshky(150, 830, 1.0) + carriage(590, 868, .9, -1, "#7a5a2a", True, False) + droshky(1130, 850, .95, -1)
    b += horse(870, 800, .62, "#4a3a34", -1) + person(940, 860, .72, GREEN, 1, "cap", True, 0, False, "out") + rooster(1500, 850, .8, -1)
    return b


def p05():
    b = room("#356058", "#7a5230", 660)
    b += window(110, 130, 300, 370, tree(260, 500, .8)) + path("M80 90 C190 200 140 360 90 520 L60 520 L60 90 Z", "#b4503c") + path("M450 90 C340 220 390 360 440 520 L470 520 L470 90 Z", "#b4503c")
    # a gilded lock, a French butler, a monkey
    b += rect(1240, 100, 250, 560, "#6a3a22", 8) + rect(1270, 140, 190, 220, "#7c482a", 6) + rect(1270, 400, 190, 220, "#7c482a", 6) + glow(1290, 380, 110, GOLD, .7) + rect(1266, 356, 50, 60, GOLD, 10) + circ(1291, 378, 9, INK) + rect(1287, 380, 8, 22, INK)
    b += person(1140, 800, 1.05, "#1c1c24", -1, "none", False, 0, False, "out", "#1c1c24", mood=0, tails=True) + ell(1000, 576, 90, 14, "#c9d0d8") + glass(970, 568) + bottle(1030, 566, .7)
    b += rect(150, 650, 280, 26, "#5a2e1a", 6) + line(170, 676, 160, 860, "#4a2414", 18) + line(410, 676, 420, 860, "#4a2414", 18) + monkey(290, 652, 1.5)
    b += glow(730, 420, 430, "#f6d890", .3) + hero(720, 872, 1.9, 1, "akimbo", 1)
    return b


def p06():
    b = sky("#6fa9d6", "#f0dca8") + ground(560)
    for x, col in ((60, "#c85a4a"), (430, "#e8d9a8"), (1040, "#5a7a9a"), (1330, "#c85a4a")):
        b += rect(x + 20, 430, 14, 180, BROWN) + rect(x + 226, 430, 14, 180, BROWN) + poly([(x - 20, 450), (x + 130, 320), (x + 280, 450)], col) + "".join(poly([(x - 20 + i * 50, 450), (x + 5 + i * 50, 482), (x + 30 + i * 50, 450)], col) for i in range(6)) + rect(x, 540, 260, 70, "#8a5a34", 6)
    b += "".join(circ(a, 530, 22, c) for a, c in zip(range(90, 300, 34), ["#d9a02c", RED, GREEN] * 3))
    b += person(600, 690, .62, "#8a6a4a", 1, "top", False, 46) + wife(690, 692, .6, 1, "#c85a8a") + wife(760, 694, .45, 1, "#f0c34a") + wife(540, 694, .5, 1, "#5a9a8a")
    # a coach nobody has seen even in a dream
    coach = (rect(-190, -330, 380, 200, "#6a2e5a", 60) + rect(-60, -430, 130, 110, "#2c6a5a", 40) + rect(-140, -290, 90, 90, "#e4ecd0", 20) + rect(40, -290, 90, 90, "#e4ecd0", 20)
             + circ(5, -436, 22, GOLD) + rect(150, -190, 90, 60, "#c9a05a", 16) + wheel(-130, -90, 90) + wheel(140, -60, 60) + circ(-94, -240, 24, SKIN) + circ(86, -240, 24, SKIN))
    b += g(coach, 1260, 790, .92)
    b += carriage(330, 820, .86, 1, "#35563f", True, False)
    b += hero(740, 860, 1.25, 1, "hip", 1, "top") + person(940, 862, 1.15, GREEN, -1, "plume", True, 0, True, "out", mood=1)
    return b


def p07():
    b = room("#8a3e34", "#6a4426", 560)
    for x in (140, 640, 1140):
        b += window(x, 90, 300, 320, tree(x + 150, 430, .75))
    heads = [(130, GREEN, True), (330, GREEN, True), (520, "#7a2f4a", True), (1080, GREEN, True), (1270, "#8a6a3a", True), (1460, GREEN, True)]
    for i, (x, c, m) in enumerate(heads):
        b += person(x, 760, 1.05, c, 1 if i % 2 == 0 else -1, "none", m, 10 + (i % 3) * 14, c == GREEN, "out" if i % 3 == 0 else "down", mood=1, hair=["#3a2418", "#8a5a24", "#1c1410"][i % 3])
    b += general(800, 740, 1.3, 1, "hip", 2)
    b += rect(0, 620, W, 60, WHITE) + poly([(0, 680), (W, 680), (W, 820), (0, 820)], "#e9e0cc") + "".join(path(f"M{x} 680 q40 60 80 0", "#e9e0cc") for x in range(0, W, 80))
    # sturgeon, a bustard, pies, ice, bottles
    b += ell(420, 640, 200, 22, "#c9d0d8") + path("M250 626 C330 566 480 580 570 626 C480 660 330 660 250 626 Z", "#8a9a8a") + poly([(250, 626), (200, 592), (222, 628), (200, 658)], "#8a9a8a") + circ(536, 618, 5, INK) + "".join(circ(a, 604, 6, "#b8c4b0") for a in range(320, 500, 30))
    b += ell(1100, 646, 130, 18, "#c9d0d8") + ell(1100, 612, 84, 44, "#a8662c") + path("M1150 590 q40 -40 62 -22", "none", "#a8662c", 18) + circ(1214, 566, 14, "#a8662c")
    b += ell(820, 644, 100, 16, "#c9d0d8") + "".join(rect(a, 606 + (a % 3) * 4, 40, 32, "#cfe8f4", 6, op(.85)) for a in range(750, 880, 34))
    for x, t in ((90, True), (170, False), (640, True), (700, False), (940, True), (1290, False), (1380, True), (1500, False)):
        b += bottle(x, 668, 1.15, t)
    b += "".join(glass(x, 672, .9, "#e8c860") for x in (230, 590, 760, 990, 1240, 1440))
    return b


def p08():
    b = sky("#6fa9d6", "#ecdcae") + portico(260, 700, 1080, 420) + ground(698)
    b += person(1180, 690, 1.05, GREEN, -1, "none", True, 0, True, "down", mood=1) + person(1300, 700, 1.05, GREEN, -1, "none", True, 0, True, "akimbo")
    b += person(1010, 668, 1.2, GREEN, -1, "none", True, 40, True, "down", mood=1, hair="#1c1410")
    b += general(710, 672, 1.55, 1, "hip", 0) + pipe(716, 285, 1.4) + puff(930, 330, 1.25, 81) + puff(640, 190, 1.0, 82, .65)
    b += hero(470, 676, 1.25, 1, "down", 1) + pipe(474, 358, .9, -1) + puff(350, 360, .7, 83, .6)
    b += person(140, 860, 1.15, GREEN, 1, "plume", True, 0, True, "down") + person(1470, 870, 1.15, GREEN, -1, "plume", True, 0, True, "out")
    b += bottle(880, 668, .8) + glass(935, 668)
    return b


def p09():
    b = sky("#6fa9d6", "#ecdcae") + portico(40, 640, 520, 300) + ground(638)
    b += general(150, 610, .95, 1, "out", 1) + person(330, 612, .92, GREEN, 1, "none", True, 40, True, "out") + hero(470, 616, .9, 1, "hip")
    b += puff(180, 270, .6, 91)
    # Agrafena Ivanovna strikes the porch; the soldier is lifted moustaches and all
    mare = horse(0, 0, 1.85, BAY, 1, "#1c0e08", 50)
    b += g(mare, 840, 850, 1, -1, 14)
    b += "".join(line(500 + i * 16, 660 + i * 6, 440 + i * 10, 620 + i * 34, "#5a3a20", 7) for i in range(5))
    sold = person(0, 0, .95, WHITE, -1, "cap", True, 6, False, "up", "#e8e2d0", mood=2, hair="#14100e")
    sold += path("M0 -248 C-20 -262 -50 -240 -80 -262 C-74 -224 -30 -230 0 -240 C30 -230 74 -224 80 -262 C50 -240 20 -262 0 -248 Z", "#14100e")
    b += g(sold, 1270, 770, 1.0, 1, -12) + path("M1190 450 Q1220 520 1250 500", "none", "#3a2414", 8)
    b += "".join(ell(a, 862, 52, 16, "#c9a870", op(.7)) for a in (620, 700, 1060, 1130)) + rooster(1480, 800, 1.0) + path("M1440 660 q20 -30 40 0 M1490 640 q20 -30 40 0", "none", INK, 5)
    return b


def p10():
    b = sky("#7fb0d8", "#f2d9b0", None) + ground(720, "#c9ac72", "#8f7040")
    # the carriage of Chertokutsky's dreams, rocking like a cradle among clouds
    b += "".join(ell(a, c, rx, ry, WHITE, op(.92)) for a, c, rx, ry in ((800, 330, 470, 250), (520, 300, 220, 170), (1080, 290, 230, 180), (800, 200, 300, 150)))
    b += circ(520, 610, 26, WHITE) + circ(480, 668, 17, WHITE) + circ(458, 715, 11, WHITE)
    b += path("M560 462 Q810 590 1060 462", "none", "#c79a4a", 24)
    b += general(776, 352, .58, 1, "down", 1)
    b += carriage(820, 452, 1.05, 1, "#35563f", True, True, False, False)
    b += wife(1110, 440, .75, -1, "#e6d3a4", "out", 1, "#a83a2e")
    b += "".join(path(f"M{x} {y} q30 -22 0 -52", "none", "#8aa0b8", 6) for x, y in ((470, 380), (420, 400), (1190, 260), (1240, 280)))
    b += hero(320, 880, 1.5, 1, "out", 2) + general(1330, 878, 1.5, -1, "down", 0) + puff(1230, 450, .8, 101)
    return b


def p11():
    b = sky("#7fb0d8", "#f2e0b8", (1450, 110)) + ground(700)
    b += carriage(800, 780, 2.0, 1, "#35563f", True, False, False, False)
    # ten bottles of rum, twenty pounds of tobacco, six uniforms, two long stems, a whole ox
    b += "".join(bottle(230 + i * 60, 812 - (i % 2) * 14, 1.05, False) for i in range(5)) + "".join(bottle(260 + i * 60, 880, 1.05, False) for i in range(5))
    b += "".join(rect(1190 + i * 90, 770 - (i % 2) * 40, 100, 110, "#c9a870", 14) + path(f"M{1210 + i*90} {810 - (i%2)*40} q30 -24 60 0 q-30 26 -60 0", "#6a7a3a") for i in range(3))
    b += line(120, 190, 1480, 190, "#5a3a20", 8)
    for i, x in enumerate((180, 340, 500, 1010, 1170, 1330)):
        col = [GREEN, "#2c4a6a", "#7a2f4a", GREEN, "#2c4a6a", GREEN][i]
        b += g(path("M-50 0 L50 0 L66 130 L44 134 L38 60 L36 170 L-36 170 L-38 60 L-44 134 L-66 130 Z", col) + "".join(circ(a, c, 5, GOLD) for a in (-14, 14) for c in (30, 60, 90, 120)) + path("M-16 0 L0 22 L16 0", "none", RED, 9), x, 196)
    b += path("M90 640 C300 520 420 660 600 560 C760 470 940 420 1120 520 C1250 590 1380 470 1520 520", "none", "#6a4426", 14) + path("M90 640 l-30 14 M1520 520 l36 -6", "none", "#d9a02c", 22)
    ox = ell(0, -62, 86, 50, "#a8764a") + "".join(rect(a, -30, 18, 30, "#8a5a34", 4) for a in (-64, -32, 22, 52)) + circ(84, -92, 38, "#a8764a") + ell(102, -78, 26, 18, "#d8b894") + path("M64 -120 q-26 -10 -20 -36 M104 -122 q30 -6 26 -34", "none", CREAM, 10) + circ(78, -100, 5, INK) + circ(102, -102, 5, INK)
    b += g(ox, 790, 580, 1.0)
    return b


def p12():
    b = room("#27345a", "#4a3020", 580)
    b += window(660, 90, 280, 300) + rect(660, 90, 280, 300, "#101830", 0, op(.82)) + circ(870, 160, 30, CREAM)
    b += general(300, 720, 1.2, 1, "out", 0) + person(1300, 720, 1.2, GREEN, -1, "none", True, 44, True, "out", hair="#1c1410")
    b += hero(800, 700, 1.4, 1, "out", 2)
    b += puff(240, 290, .8, 121, .55) + puff(1360, 300, .8, 122, .55)
    b += ell(800, 760, 640, 150, "#2f6a44") + ell(800, 750, 600, 126, "#3c8055") + path("M162 770 C200 880 500 912 800 912 C1100 912 1400 880 1438 770", "#5a2e1a")
    for x, y, a, mark in ((590, 730, -22, RED), (650, 716, -4, INK), (712, 724, 14, RED), (960, 780, 30, INK), (1020, 760, -40, RED), (540, 800, 50, INK)):
        b += g(rect(-30, -46, 60, 92, WHITE, 6) + (path("M0 -16 L14 2 L0 20 L-14 2 Z", mark) if mark == RED else path("M0 -18 C26 6 12 22 0 8 C-12 22 -26 6 0 -18 Z", mark) + rect(-3, 8, 6, 14, mark)), x, y, 1.0, 1, a)
    b += candle(420, 760, 1.3) + candle(1180, 760, 1.3) + glass(880, 728, 1.5) + glass(830, 790, 1.3) + bottle(1060, 722, 1.1, False)
    return b


def p13():
    b = room("#6a3a4a", "#5a3a22", 620)
    b += window(90, 100, 240, 300) + rect(90, 100, 240, 300, "#101830", 0, op(.82))
    b += rect(180, 540, 520, 150, "#2c5a52", 40) + rect(160, 650, 560, 110, "#35685e", 30) + line(200, 760, 200, 830, BROWN, 22) + line(690, 760, 690, 830, BROWN, 22)
    b += person(360, 740, 1.15, GREEN, 1, "none", True, 0, True, "up", mood=2, hair="#8a5a24") + ell(268, 690, 56, 40, "#c85a4a") + pipe(364, 438, 1.0) + puff(520, 380, .9, 131)
    b += person(640, 790, .9, "#2c4a6a", -1, "none", True, 0, True, "down", mood=1) + person(760, 830, .9, GREEN, -1, "none", True, 0, True, "down", mood=2, hair="#1c1410")
    # the fat landowner with arms like two potatoes, and his snuffbox
    fat = ell(0, -150, 150, 150, "#8a6a3a") + rect(-80, -30, 60, 30, "#3a2a20", 8) + rect(20, -30, 60, 30, "#3a2a20", 8) + circ(0, -340, 66, "#efbc9a") + path("M-30 -318 Q0 -286 30 -318", "none", "#5a2018", 7)
    fat += path("M-26 -362 q10 -10 20 0 M8 -362 q10 -10 20 0", "none", INK, 6) + ell(-48, -330, 16, 10, "#e08a80", op(.7)) + ell(48, -330, 16, 10, "#e08a80", op(.7)) + path("M-60 -372 C-40 -420 40 -420 60 -372", "none", "#8a7a6a", 16)
    fat += ell(-156, -196, 52, 32, "#c9a05a") + circ(-196, -188, 20, "#efbc9a") + ell(156, -196, 52, 32, "#c9a05a") + circ(196, -188, 20, "#efbc9a") + "".join(circ(0, c, 9, GOLD) for c in (-220, -170, -120))
    b += g(fat, 1030, 830, 1.0)
    b += hero(1420, 850, 1.3, -1, "hip", 2) + glass(1330, 560, 1.4)
    b += candle(860, 560, 1.0) + rect(800, 560, 130, 16, "#4a2414", 4) + line(865, 576, 865, 760, "#4a2414", 16)
    return b


def p14():
    b = vgrad(0, 0, W, H, "#0e1634", "#25325c", "#4a557c")
    r = R(141)
    b += "".join(circ(r.uniform(0, W), r.uniform(0, 420), r.uniform(1.5, 3.6), CREAM, op(f"{r.uniform(.4, 1):.2f}")) for _ in range(150))
    b += circ(1310, 160, 60, CREAM) + circ(1284, 144, 54, "#18234a") + glow(1310, 160, 240, "#cfd8ff", .3)
    b += poplar(120, 640, 1.2, "#1c2c34") + poplar(260, 640, .9, "#1c2c34") + house(1180, 620, 300, 150, 142, "#4a5070", "#2c3050") + rect(1228, 512, 54, 57, "#ffd27a")
    b += ground(620, "#4a4a62", "#22222e")
    b += horse(1120, 780, 1.0, "#3a2a2c") + person(930, 640, .7, "#2a3a34", 1, "cap", True, 20, False, "out")
    # asleep in his carriage, bowing with a great sweep of the head
    b += g(person(0, 0, 1.15, "#7a2f4a", 1, "none", True, 8, False, "down", mood=1, hair="#7a4020", face="#efbc9a"), 592, 686, 1.0, 1, 36)
    b += g(carriage(0, 0, 1.4, 1, "#35563f", True, True, False, True), 640, 800)
    b += burr(842, 458, 1.1) + burr(792, 482, 1.0)
    b += "".join(f'<text x="{x}" y="{y}" font-family="Lora, Georgia, serif" font-size="{f}" fill="{CREAM}" opacity=".8">z</text>' for x, y, f in ((880, 420, 56), (930, 370, 70), (990, 310, 88)))
    b += candle(1520, 700, .8)
    return b


def p15():
    b = sky("#5f9fd8", "#e6ecc4", (800, 110), False) + cloud(1250, 150, .7)
    b += vgrad(0, 520, W, 380, "#9ab05a", GRASS)
    # the high road with its dust
    b += path("M640 520 L760 520 C800 580 640 640 560 900 L300 900 C420 660 660 600 640 520 Z", "#d8c08a")
    b += puff(700, 520, .9, 151, .9) + puff(640, 530, .6, 152, .8)
    b += tree(80, 760, 1.9) + tree(1520, 780, 2.0) + tree(260, 600, .9) + tree(1300, 610, 1.0)
    b += flowers(153, 0, 760, 560, 110, 55) + flowers(154, 900, 760, 700, 110, 70)
    b += rect(1010, 690, 330, 26, "#8a5a34", 8) + line(1030, 716, 1030, 800, "#6a4224", 16) + line(1320, 716, 1320, 800, "#6a4224", 16) + path("M1010 690 L1010 610 M1010 626 L1340 626 M1340 690 L1340 610", "none", "#8a5a34", 16)
    b += wife(1160, 830, 1.5, -1, WHITE, "down", 1)
    b += "".join(g(ell(-16, 0, 18, 12, c) + ell(16, 0, 18, 12, c) + line(0, -10, 0, 12, INK, 4), x, y) for x, y, c in ((880, 420, "#f0c34a"), (420, 600, WHITE), (1420, 480, "#e88fb0")))
    return b


def p16():
    b = sky("#5f9fd8", "#efe2b0", (1420, 120)) + tree(130, 480, .8) + poplar(1180, 470, .9)
    b += vgrad(0, 460, W, 440, "#b8b060", "#7d8a44")
    b += path("M-40 740 C400 700 900 620 1640 480 L1640 640 C1100 760 500 900 -40 910 Z", DUST)
    b += puff(60, 640, 1.8, 161, .75) + puff(1440, 470, .9, 162, .7)
    # the procession, the general's carriage in front (left)
    def riders(x, y, s):
        return horse(x, y, s, "#7a3c1e", -1, dapple=True) + person(x + 10 * s, y - 130 * s, s * .62, GREEN, -1, "plume", True, 0, True, "out")
    b += riders(1500, 560, .45) + riders(1400, 580, .5) + riders(1300, 600, .56)
    b += g("".join(person(x, -84, .55, GREEN, -1, "plume", True, 0, True) for x in (-80, 0, 80)) + rect(-150, -200, 300, 120, "#7a5a2a", 30) + wheel(-96, -60, 60) + wheel(96, -60, 60), 1110, 680, .78)
    b += person(880, 690, .6, GREEN, -1, "plume", True, 34, True) + droshky(880, 720, .85, -1)
    b += person(600, 696, .6, GREEN, -1, "plume", True, 14, True) + person(690, 696, .6, GREEN, -1, "plume", True) + carriage(650, 760, .8, -1, "#6a2e2a", False, False)
    b += general(300, 752, .8, -1, "down", 1, "plume") + person(390, 752, .74, GREEN, -1, "plume", True, 0, True) + carriage(340, 826, .92, -1, "#2c3a5a", False, False)
    b += horse(90, 840, .62, "#5a3020", -1)
    b += flowers(163, 900, 810, 650, 70, 40)
    return b


def p17():
    b = room("#c9a0a8", "#8a5a34", 640)
    b += window(1170, 110, 300, 350, tree(1320, 470, .8) + puff(1250, 380, .35, 171)) + path("M1130 80 C1230 220 1180 340 1140 500 L1110 500 L1110 80 Z", WHITE, e=op(.8))
    b += rect(90, 330, 70, 450, "#6a3a22", 14) + rect(90, 640, 860, 90, "#6a3a22", 14) + line(130, 730, 130, 840, "#4a2414", 26) + line(920, 730, 920, 840, "#4a2414", 26)
    b += rect(150, 590, 780, 70, WHITE, 24) + ell(280, 560, 130, 58, WHITE)
    b += circ(300, 530, 56, "#efbc9a") + path("M262 508 q14 10 28 0 M312 508 q14 10 28 0", "none", INK, 6) + ell(302, 570, 18, 12, "#5a2018") + path("M302 550 C272 536 250 556 224 538 C230 574 272 570 302 560 C332 570 374 574 380 538 C354 556 332 536 302 550 Z", "#7a4020")
    b += path("M250 486 C262 448 350 448 356 492 C330 476 300 478 250 486 Z", "#7a4020") + burr(366, 552, .9) + burr(240, 548, .7)
    b += path("M340 600 C420 500 560 520 640 550 C740 530 860 560 930 600 L930 680 L340 680 Z", "#4a6a9a")
    b += wife(560, 840, 1.5, -1, WHITE, "up", 2)
    b += "".join(f'<text x="{x}" y="{y}" font-family="Lora, Georgia, serif" font-size="{f}" fill="{NAVY}" opacity=".75">z</text>' for x, y, f in ((170, 440, 54), (120, 380, 68), (60, 300, 84)))
    b += ell(1060, 810, 50, 18, RED) + ell(1150, 830, 50, 18, RED) + rect(1220, 640, 220, 24, "#6a3a22", 6) + line(1240, 660, 1240, 830, "#4a2414", 16) + line(1420, 660, 1420, 830, "#4a2414", 16) + bottle(1290, 640, .8) + glass(1370, 640)
    return b


def curled(x, y, s=1.0, mood=2):
    """Pythagoras Pythagorovich doubled up in his dressing gown; (x, y) is the seat under him."""
    gown = "#c8892c"
    b = path("M-120 0 C-150 -90 -90 -170 0 -164 C80 -160 120 -96 106 -30 L150 -96 L190 -70 L150 0 Z", gown) + "".join(path(f"M{a} -150 q20 60 -6 140", "none", "#8a2e2a", 9) for a in (-70, -20, 36))
    b += ell(170, -104, 26, 20, "#efbc9a") + ell(120, -6, 34, 14, "#efbc9a")
    b += circ(66, -176, 58, "#efbc9a") + circ(46, -192, 11, WHITE) + circ(92, -192, 11, WHITE) + circ(48, -191, 5, INK) + circ(90, -191, 5, INK)
    b += path("M26 -214 q20 -16 40 -4 M76 -220 q22 -10 36 8", "none", "#7a4020", 7) + ell(70, -140, 14, 12 if mood == 2 else 5, "#5a2018")
    b += path("M70 -164 C40 -178 18 -156 -8 -176 C-4 -136 38 -140 70 -150 C102 -140 144 -136 148 -176 C122 -156 100 -178 70 -164 Z", "#7a4020")
    b += path("M12 -204 C20 -254 110 -258 122 -206 C96 -230 66 -214 52 -226 C38 -214 24 -212 12 -204 Z", "#7a4020") + burr(140, -168, .7)
    return g(b, x, y, s)


def p18():
    b = shed()
    b += g(carriage(0, 0, 1.75, 1, "#35563f", True, False, True, False), 680, 790)
    # one leg already in, the dressing gown flying
    leap = path("M-60 -150 C-20 -200 60 -190 90 -150 L130 -40 C60 -70 20 -40 -30 -20 L-40 -80 L-150 10 L-170 -20 Z", "#c8892c") + "".join(path(f"M{a} -170 q10 60 -30 120", "none", "#8a2e2a", 9) for a in (-20, 30))
    leap += line(-30, -40, -90, 60, "#efbc9a", 22) + ell(-100, 66, 28, 13, RED) + line(40, -80, 100, 10, "#efbc9a", 22) + ell(114, 14, 28, 13, RED)
    leap += circ(60, -226, 50, "#efbc9a") + circ(44, -238, 8, INK) + circ(80, -238, 8, INK) + ell(62, -196, 11, 10, "#5a2018") + path("M62 -212 C36 -224 18 -204 -4 -222 C0 -188 36 -190 62 -200 C88 -190 124 -188 128 -222 C106 -204 88 -224 62 -212 Z", "#7a4020")
    leap += path("M12 -250 C20 -294 100 -296 108 -252 C80 -272 50 -258 12 -250 Z", "#7a4020") + path("M80 -150 L150 -200", "none", "#c8892c", 24) + circ(156, -204, 14, "#efbc9a")
    b += g(leap, 1010, 540, 1.1, -1, -8)
    b += "".join(line(1130 + i * 20, 380 + i * 60, 1220 + i * 16, 370 + i * 62, CREAM, 6, op(.7)) for i in range(4))
    b += wife(1400, 830, 1.15, -1, WHITE, "up", 2)
    return b


def p19():
    b = sky("#6fa9d6", "#ecdcae") + portico(500, 620, 600, 320) + ground(618) + poplar(150, 620, 1.2) + poplar(1450, 625, 1.0)
    b += person(800, 592, .95, "#3a5a8a", 1, "none", False, 0, False, "up", "#2a3a5a", mood=0)
    b += carriage(140, 700, .62, 1, "#2c3a5a", False, False) + droshky(1450, 700, .7, -1) + horse(1250, 710, .55, "#7a3c1e", -1, dapple=True)
    b += general(560, 862, 1.4, 1, "out", 2, "plume") + person(340, 868, 1.3, GREEN, 1, "plume", True, 0, True, "hip", mood=1)
    b += person(1070, 860, 1.3, GREEN, -1, "plume", True, 44, True, "down", mood=-1, hair="#1c1410") + path("M1170 640 L1236 850", "none", "#c9d0d8", 12) + path("M1150 650 l40 -14", "none", GOLD, 12)
    b += person(1240, 880, 1.15, GREEN, -1, "plume", True, 0, True, "down", mood=2, hair="#8a5a24") + person(150, 880, 1.1, GREEN, 1, "plume", False, 0, True, "akimbo", mood=0)
    return b


def p20():
    b = shed()
    b += g(carriage(0, 0, 1.55, 1, "#35563f", True, True, False, False), 720, 790)
    b += general(300, 860, 1.5, 1, "out", -1, "plume") + puff(380, 330, .6, 201, .6)
    b += person(1110, 850, 1.35, GREEN, -1, "plume", True, 40, True, "out", mood=-1, hair="#1c1410") + person(1270, 862, 1.3, GREEN, -1, "plume", True, 0, True, "hip", mood=1, hair="#8a5a24")
    b += person(120, 880, 1.2, GREEN, 1, "plume", False, 0, True, "down", mood=0) + person(1450, 880, 1.25, "#e8e2d0", -1, "cap", True, 0, False, "out", BROWN, mood=1)
    return b


def p21():
    b = shed()
    b += glow(760, 450, 520, "#ffe7a0", .45)
    b += g(curled(0, 0, 1.55), 720, 560)
    b += g(carriage(0, 0, 1.75, 1, "#35563f", True, False, True, False), 700, 810)
    b += path("M860 545 C960 600 980 680 940 730 C900 690 880 620 830 580 Z", "#3a2a24")
    b += general(270, 875, 1.6, 1, "out", 2, "plume") + person(1230, 862, 1.4, GREEN, -1, "plume", True, 40, True, "up", mood=2, hair="#1c1410")
    b += person(1440, 880, 1.3, GREEN, -1, "plume", True, 0, True, "down", mood=2, hair="#8a5a24")
    return b


PICTURES = {"01_town": p01, "02_market": p02, "03_moustaches": p03, "04_general_yard": p04, "05_chertokutsky": p05, "06_fair": p06, "07_dinner": p07,
            "08_porch": p08, "09_mare": p09, "10_boast": p10, "11_roomy": p11, "12_whist": p12, "13_sofas": p13, "14_night": p14, "15_garden": p15,
            "16_procession": p16, "17_wake": p17, "18_shed": p18, "19_arrival": p19, "20_inspection": p20, "21_discovery": p21}


def cover(title, author, sub):
    """3000x3000: the famous carriage at noon, and a pair of moustaches peeping over the leather."""
    b = vgrad(0, 0, 3000, 3000, "#16264a", "#3a6a9a", "#d9a860", "#6a4426")
    b += glow(1500, 1850, 1200, "#ffe2a0", .75)
    b += g(poplar(200, 520, 1.2, "#2f4a34") + poplar(1420, 520, 1.0, "#2f4a34") + house(60, 560, 300, 150, 301) + house(1230, 565, 320, 160, 302), 0, 1220, 1.875)
    b += vgrad(0, 2260, 3000, 740, "#c9a468", "#5a3c20")
    b += ell(1500, 2640, 900, 90, "#3a2410", op(.45))
    peek = circ(0, -60, 74, "#efbc9a") + circ(-26, -76, 15, WHITE) + circ(26, -76, 15, WHITE) + circ(-22, -74, 7, INK) + circ(30, -74, 7, INK) + path("M-50 -100 q24 -22 46 -6 M8 -108 q26 -14 46 8", "none", "#7a4020", 9)
    peek += path("M0 -42 C-34 -62 -68 -30 -110 -64 C-104 -6 -44 -10 0 -24 C44 -10 104 -6 110 -64 C68 -30 34 -62 0 -42 Z", "#7a4020") + path("M-68 -108 C-62 -180 70 -184 72 -104 C40 -140 0 -122 -16 -138 C-34 -122 -54 -122 -68 -108 Z", "#7a4020") + burr(94, -46, .9)
    b += g(peek, 1420, 1900, 1.9)
    b += g(carriage(0, 0, 3.6, 1, "#2f5a40", True, True, True, True), 1380, 2640)
    b += "".join(circ(x, 1900 + 0 * x, 34, "#efbc9a") for x in (1280, 1570))
    txt = '<g font-family="Lora, Georgia, serif" text-anchor="middle">'
    txt += f'<text x="1500" y="300" font-size="100" letter-spacing="30" fill="#f0c86a">{author}</text>'
    txt += f'<text x="1500" y="720" font-size="{330 if len(title) < 11 else 300}" font-weight="700" fill="{CREAM}">{title}</text>'
    txt += rect(1270, 860, 460, 7, "#f0c86a") + rect(1370, 892, 260, 3, "#f0c86a") + f'<text x="1500" y="1030" font-size="88" letter-spacing="18" fill="{CREAM}" opacity=".9">{sub}</text></g>'
    return svg(b + txt, 3000, 3000, vignette=False)


if __name__ == "__main__":
    os.makedirs("art", exist_ok=True)
    for name, f in PICTURES.items():
        _ids[0] = 0
        open(f"art/{name}.svg", "w", encoding="utf-8").write(svg(f()))
    for fn, a in (("cover", ("The Carriage", "NIKOLAI GOGOL", "A STORY · 1836")), ("cover_ru", ("Коляска", "НИКОЛАЙ ГОГОЛЬ", "ПОВЕСТЬ · 1836"))):
        _ids[0] = 0
        open(f"art/{fn}.svg", "w", encoding="utf-8").write(cover(*a))
    print(len(PICTURES), "pictures + 2 covers")

#!/usr/bin/env python3
"""The illustrations of The Student: art/*.svg (1600x900) and the two covers (3000x3000). A cold spring evening in Holy Week and one bonfire;
the same fire nineteen centuries earlier. People are silhouettes with a rim of firelight. Run in this folder."""
import math, os, random

W, H = 1600, 900
INK, CREAM, GOLD, FIRE = "#0c0a10", "#efe6d2", "#c79a4a", "#ff9a45"
RIM = "#d9783c"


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


# ---------------------------------------------------------------- land and sky
def stars(seed, n=90, h=380, w=W, k=1.0):
    r = R(seed)
    return "".join(circ(r.uniform(0, w), r.uniform(0, h), r.uniform(.8, 2.4) * k, "#e9eefc", op(f"{r.uniform(.2, .8):.2f}")) for _ in range(n))


def hill(y, col, seed, amp=26, w=W, h=H):
    r = R(seed)
    xs = list(range(-100, w + 500, 300))
    ys = [y + r.uniform(-amp, amp) for _ in xs]
    d = f"M{xs[0]} {h} L{xs[0]} {ys[0]:.0f} "
    d += " ".join(f"C{xs[i]+110} {ys[i]-14:.0f} {xs[i+1]-110} {ys[i+1]-14:.0f} {xs[i+1]} {ys[i+1]:.0f}" for i in range(len(xs) - 1))
    return path(d + f" L{xs[-1]} {h} Z", col)


def tree(x, base, h, col, seed, w=15):
    """A bare spring tree."""
    r = R(seed)
    out = []

    def br(x0, y0, ang, ln, wd, depth):
        x1, y1 = x0 + math.sin(ang) * ln, y0 - math.cos(ang) * ln
        out.append(path(f"M{x0:.0f} {y0:.0f} Q{(x0+x1)/2 + r.uniform(-8, 8):.0f} {(y0+y1)/2:.0f} {x1:.0f} {y1:.0f}", "none", col, max(1.5, wd)))
        if depth:
            for s in (-1, 1):
                br(x1, y1, ang + s * r.uniform(.25, .75), ln * r.uniform(.62, .8), wd * .6, depth - 1)

    br(x, base, r.uniform(-.08, .08), h * .42, w, 5)
    return "".join(out)


def tufts(seed, y0, y1, n, col, w=W):
    r = R(seed)
    out = ""
    for _ in range(n):
        x, y = r.uniform(0, w), r.uniform(y0, y1)
        out += "".join(path(f"M{x:.0f} {y:.0f} q{d*.3:.0f} {-18:.0f} {d:.0f} {-r.uniform(18, 36):.0f}", "none", col, 3) for d in (-14, -3, 9, 18))
    return out


def village(x, y, s=1.0, col="#0f0e1a", lit=True):
    """Low thatched huts, a small church; one or two lit windows."""
    b = ""
    for k, (dx, w) in enumerate([(-190, 80), (-95, 66), (60, 90), (165, 70), (250, 60)]):
        b += rect(dx, -38, w, 40, col) + path(f"M{dx-14} -36 Q{dx+w/2} -92 {dx+w+14} -36 Z", col)
        if lit and k in (0, 2):
            b += rect(dx + w / 2 - 6, -28, 12, 14, "#ffc46a")
    b += rect(-6, -92, 46, 94, col) + path("M-8 -92 Q17 -140 42 -92 Z", col) + line(17, -126, 17, -160, col, 5) + line(8, -150, 26, -150, col, 4)
    return g(b, x, y, s)


def fire(x, y, s=1.0, halo=True):
    out = glow(x, y - 60 * s, 520 * s, FIRE, .62) if halo else ""
    b = ell(0, 6, 120, 18, "#3a1c10") + line(-92, 8, 66, -26, "#2a140c", 20) + line(92, 8, -66, -26, "#35190d", 20)
    b += path("M-74 -6 C-92 -66 -42 -80 -44 -132 C-14 -104 -20 -82 -8 -76 C-30 -138 14 -158 6 -214 C48 -170 30 -128 38 -100 C52 -108 52 -128 54 -144 C82 -100 94 -48 70 -6 Z", "#e8581f")
    b += path("M-46 -6 C-58 -48 -22 -56 -22 -96 C0 -74 -4 -56 6 -52 C0 -94 22 -108 18 -138 C44 -104 30 -80 36 -62 C46 -68 48 -78 48 -86 C62 -60 62 -30 44 -6 Z", "#ffb23e")
    b += path("M-22 -6 C-30 -34 -6 -40 -4 -66 C12 -48 8 -36 16 -34 C20 -46 22 -56 24 -60 C38 -34 34 -18 22 -6 Z", "#ffe7a0")
    r = R(int(x + y))
    b += "".join(circ(r.uniform(-80, 90), r.uniform(-330, -190), r.uniform(1.5, 4), "#ffc46a", op(f"{r.uniform(.35, .9):.2f}")) for _ in range(22))
    return out + g(b, x, y, s)


# ---------------------------------------------------------------- people (feet at 0,0; facing right)
def lit(d, col=INK, rim=RIM, w=4):
    """A silhouette part with a thin rim of firelight on its front."""
    return path(d, rim, e='transform="translate(' + str(w) + ' -1)"') + path(d, col)


def student(x, y, s=1.0, flip=1, pose="stand", rim=RIM):
    """A thin young man in a long coat and a peaked cap. pose: stand, warm (hands to the fire), walk (bent against the wind)."""
    coat = "M-30 -226 C-12 -240 18 -238 30 -222 L40 -150 L52 -58 L-46 -58 L-36 -150 Z"
    b = lit("M-24 -62 L-2 -62 L-8 0 L-34 0 Z" if pose != "walk" else "M-30 -62 L-6 -62 L-40 0 L-70 -4 Z", rim=rim)
    b += lit("M6 -62 L28 -62 L32 -4 L50 0 L8 0 Z" if pose != "walk" else "M6 -62 L30 -62 L52 -8 L72 0 L34 0 Z", rim=rim)
    b += lit(coat, rim=rim) + circ(7, -260, 26, rim) + circ(3, -260, 26, INK)
    b += path("M-24 -274 C-18 -300 22 -302 30 -276 L52 -270 L26 -266 Z", INK)
    if pose == "warm":
        arm = "M10 -206 L52 -170 L108 -164"
    elif pose == "walk":
        arm = "M10 -206 L36 -160 L22 -128"
    else:
        arm = "M8 -208 C22 -176 26 -140 24 -112"
    b += path(arm, "none", rim, 21, 'transform="translate(3 -2)"') + path(arm, "none", INK, 19)
    if pose == "warm":
        b += ell(116, -164, 13, 8, rim) + ell(112, -163, 11, 7, INK)
    lean = ' transform="rotate(11)"' if pose == "walk" else ""
    return g(f"<g{lean}>{b}</g>", x, y, s, flip)


def vasilisa(x, y, s=1.0, flip=1, weep=False, rim=RIM):
    """A tall, stout old woman in a man's sheepskin jacket and a headscarf. weep: the sleeve held before her face."""
    b = lit("M-48 -126 L48 -126 L66 0 L-66 0 Z", rim=rim)
    b += lit("M-38 -234 C-14 -250 24 -248 40 -230 L58 -112 L-56 -112 Z", rim=rim)
    b += path("M-56 -112 L58 -112", "none", "#6a4a30", 7)
    hx, hy = (14, -262) if weep else (0, -270)
    b += circ(hx + 4, hy, 30, rim) + circ(hx, hy, 30, INK)
    b += path(f"M{hx-32} {hy+4} C{hx-34} {hy-40} {hx+28} {hy-46} {hx+32} {hy-8} C{hx+6} {hy-22} {hx-12} {hy-6} {hx-12} {hy+30} L{hx-40} {hy+46} Z", "#3b1d24")
    arm = "M8 -214 L70 -188 L36 -258" if weep else "M6 -212 C28 -180 36 -150 22 -128"
    b += path(arm, "none", rim, 31, 'transform="translate(3 -2)"') + path(arm, "none", INK, 28)
    return g(b, x, y, s, flip)


def lukerya(x, y, s=1.0, flip=1, spoon=True, rim=RIM):
    """Small, sitting on the ground."""
    b = lit("M-58 0 C-62 -50 -40 -118 -6 -122 C26 -122 34 -86 34 -62 C70 -60 92 -30 96 0 Z", rim=rim)
    b += circ(10, -142, 25, rim) + circ(6, -142, 25, INK)
    b += path("M-22 -138 C-22 -176 28 -180 34 -146 C14 -156 -2 -146 -4 -116 L-30 -106 Z", "#2c2740")
    b += path("M2 -96 L34 -60 L70 -70", "none", INK, 17)
    if spoon:
        b += line(70, -70, 100, -92, "#b58a52", 6) + ell(104, -95, 11, 7, "#b58a52")
    return g(b, x, y, s, flip)


def cauldron(x, y, s=1.0):
    b = path("M-46 -52 C-50 -6 -26 6 0 6 C26 6 50 -6 46 -52 Z", "#17141b") + ell(0, -52, 46, 12, "#3a2c28") + ell(0, -51, 37, 8, "#0c0a10")
    b += path("M34 -42 C42 -28 38 -14 28 -6", "none", RIM, 4)
    return g(b, x, y, s)


def horse(x, y, s=1.0, flip=1, rider=True, rim=RIM):
    """Facing right; (x, y) on the ground under the body."""
    b = ""
    for a, c in ((-92, -108), (-54, -50), (52, 44), (88, 104)):
        b += path(f"M{a} -130 L{(a+c)/2 + 4:.0f} -64 L{c} 0", "none", INK, 20)
    b += lit("M-118 -170 C-96 -212 -40 -196 6 -194 C46 -196 64 -214 92 -246 L128 -288 L142 -312 L150 -286 L196 -240 L184 -216 L140 -236 C126 -200 126 -150 94 -126 C40 -104 -60 -104 -106 -126 Z", rim=rim)
    b += path("M-114 -176 C-158 -160 -146 -100 -164 -62", "none", INK, 18) + path("M130 -292 C96 -268 80 -232 54 -204", "none", INK, 16)
    if rider:
        b += lit("M-34 -190 C-34 -250 -18 -300 12 -300 C40 -292 32 -240 24 -190 Z", rim=rim) + circ(20, -320, 24, rim) + circ(16, -320, 24, INK)
        b += path("M4 -196 L48 -150 L40 -108", "none", INK, 20) + path("M10 -272 L52 -234 L108 -250", "none", INK, 15)
    return g(b, x, y, s, flip)


def robed(x, y, s=1.0, flip=1, col=INK, rim=RIM, hood=True, arm=None):
    """A figure of the ancient East: a long robe and a head cloth."""
    b = lit("M-34 -222 C-12 -240 16 -240 32 -222 L56 0 L-58 0 Z", col, rim)
    b += circ(4, -258, 26, rim) + circ(0, -258, 26, col)
    if hood:
        b += path("M-30 -258 C-32 -296 28 -300 30 -266 C4 -276 -6 -262 -6 -236 L-42 -206 Z", col)
    a = arm or "M6 -206 C26 -176 32 -146 28 -118"
    b += path(a, "none", rim, 23, 'transform="translate(3 -2)"') + path(a, "none", col, 21)
    return g(b, x, y, s, flip)


def sitting_man(x, y, s=1.0, flip=1, col=INK, rim=RIM):
    """An old man sitting on a stone, hands held to the fire, bearded."""
    b = rect(-62, -62, 82, 62, "#241d26", 12)
    b += lit("M-46 -60 C-54 -130 -28 -176 0 -174 C30 -170 30 -120 22 -92 L84 -96 L96 0 L62 0 L56 -62 L-8 -52 Z", col, rim)
    b += circ(10, -198, 26, rim) + circ(6, -198, 26, col) + path("M8 -186 Q38 -180 24 -146 Q6 -156 0 -178 Z", col)
    b += path("M-2 -142 L40 -110 L96 -128", "none", rim, 20, 'transform="translate(3 -2)"') + path("M-2 -142 L40 -110 L96 -128", "none", col, 18)
    return g(b, x, y, s, flip)


def olive(x, y, s=1.0, col="#0e1620", leaf="#1e3038", seed=1):
    r = R(seed)
    b = path("M-30 0 C-8 -60 -40 -100 -12 -170 L18 -176 C0 -120 34 -88 12 -52 C22 -30 28 -14 40 0 Z", col)
    b += path("M-6 -150 L-78 -214 M4 -156 L70 -226 M0 -164 L2 -238", "none", col, 16)
    for _ in range(46):
        b += ell(r.uniform(-135, 135), r.uniform(-300, -190), r.uniform(26, 52), r.uniform(16, 30), r.choice([leaf, col, leaf]), op(.92))
    return g(b, x, y, s)


def rooster(x, y, s=1.0, col=INK):
    b = path("M-30 -40 C-20 -70 10 -60 22 -78 C20 -104 34 -118 50 -108 L68 -118 L58 -100 C56 -70 50 -34 14 -26 C-6 -22 -22 -28 -30 -40 Z", col)
    b += path("M-28 -42 C-70 -120 -100 -80 -86 -30 C-74 -70 -56 -66 -30 -30 Z", col) + path("M36 -112 q4 -18 12 -6 q6 -16 12 0", "none", "#a8352a", 7)
    b += line(0, -26, -4, 0, col, 6) + line(18, -26, 22, 0, col, 6)
    return g(b, x, y, s)


# ---------------------------------------------------------------- the pictures
def sky_dusk(h=620):
    return vgrad(0, 0, W, h, "#141c3c", "#2e3a62", "#6a5a72", "#c07a5c")


def woodcock():
    b = sky_dusk() + stars(11, 40, 220)
    b += hill(560, "#2b2a45", 12, 30)
    b += "".join(tree(x, 640 + (i % 3) * 14, 240 + (i * 37) % 130, "#211d33", 20 + i, 9) for i, x in enumerate(range(-20, 1660, 105)))
    b += hill(650, "#15151f", 13, 20)
    # puddles with needles of ice
    r = R(14)
    for cx, cy, rx in ((420, 760, 250), (1120, 730, 210), (800, 840, 300)):
        b += ell(cx, cy, rx, rx * .17, "#7d6a80", op(.9)) + ell(cx, cy + 4, rx * .85, rx * .12, "#39406a")
        b += "".join(line(a := cx + r.uniform(-rx*.8, rx*.8), c := cy + r.uniform(-rx*.09, rx*.09), a + r.uniform(24, 70), c + r.uniform(-12, 12), "#dce8f6", 2, op(.8)) for _ in range(16))
    b += tree(120, 880, 780, "#0b0a12", 15, 28) + tree(1480, 900, 700, "#0b0a12", 16, 24) + tufts(17, 690, 890, 50, "#0b0a12")
    # the woodcock: long straight bill, rounded wings
    bird = path("M-46 4 C-20 -14 24 -16 48 -2 C26 16 -14 18 -46 4 Z", INK) + circ(52, -6, 13, INK) + line(60, -4, 120, 14, INK, 5)
    bird += path("M-6 -8 C-40 -70 -88 -80 -108 -66 C-70 -58 -52 -26 -30 -2 Z", INK) + path("M18 -8 C18 -60 -2 -92 -26 -96 C-10 -70 -14 -34 -8 -4 Z", INK) + path("M-44 4 L-76 14 L-44 12 Z", INK)
    b += g(bird, 880, 240, 1.35)
    return b


def meadow_path():
    b = vgrad(0, 0, W, 560, "#0c1330", "#222e55", "#4a4c6e", "#7a5a66") + stars(21, 80, 260)
    b += hill(510, "#1d2140", 22, 18) + village(1250, 520, .8, "#12132a", lit=False)
    b += vgrad(0, 540, W, 360, "#232a3c", "#0d0f18")
    b += path("M0 590 C300 560 500 610 900 585 C1200 566 1400 590 1600 575 L1600 610 C1300 630 1000 600 760 630 C500 660 200 620 0 640 Z", "#515a80", e=op(.75))  # the river
    b += glow(330, 572, 190, FIRE, .75) + fire(330, 585, .28, halo=False)
    b += path("M660 900 C760 780 560 720 640 660 C680 630 660 610 620 600 L636 598 C700 610 750 640 720 668 C660 720 960 770 1040 900 Z", "#4a4450", e=op(.85))
    b += tufts(23, 660, 890, 90, "#090a11")
    b += student(900, 830, 1.35, -1, "walk", rim="#8f93bf")
    r = R(24)   # the east wind
    for _ in range(26):
        x, y = r.uniform(0, 1500), r.uniform(80, 800)
        b += path(f"M{x:.0f} {y:.0f} q70 {-14:.0f} 150 0", "none", "#cdd6f0", 2.5, op(f"{r.uniform(.08, .3):.2f}"))
    return b


def gardens_base(seed=31):
    b = vgrad(0, 0, W, 560, "#090e26", "#1a2347", "#3a3450") + stars(seed, 90, 300)
    b += hill(520, "#141630", seed + 1, 20) + vgrad(0, 548, W, 352, "#241a20", "#0c090d")
    b += "".join(line(800 + (x - 800) * .16, 556, x, 900, "#3d2a26", 11, op(.75)) for x in range(-900, 2600, 190))   # ploughed rows
    return b


def widows_gardens():
    b = gardens_base() + tree(120, 640, 330, "#0b0a14", 33) + tree(1500, 620, 280, "#0b0a14", 34)
    b += fire(800, 740, 1.15)
    b += vasilisa(540, 790, 1.35) + lukerya(1060, 800, 1.35, -1) + cauldron(915, 805, 1.2)
    b += path("M0 590 C200 575 340 600 470 590", "none", "#4d557c", 12, op(.8))
    b += horse(1330, 610, .36, -1, False, "#59618a") + horse(1460, 615, .33, -1, False, "#59618a")
    return b


def greeting():
    b = gardens_base(41) + fire(830, 760, 1.35)
    b += student(560, 840, 1.6, 1, "warm") + vasilisa(1100, 830, 1.5, -1) + lukerya(1340, 850, 1.3, -1) + cauldron(1215, 860, 1.1)
    return b


def gethsemane():
    b = vgrad(0, 0, W, 900, "#060b22", "#132148", "#24375c") + stars(51, 140, 500)
    b += circ(1300, 160, 58, "#e8ecf6") + glow(1300, 160, 240, "#aebbe0", .5)
    b += hill(520, "#111d38", 52, 40)
    # a lamp-like light round the one who prays, far off
    b += glow(1060, 520, 190, "#f3e3b8", .55)
    b += path("M990 590 C1000 540 1030 500 1056 496 C1082 500 1090 530 1086 548 L1128 590 Z", "#0b1022") + circ(1068, 478, 18, "#0b1022")
    b += path("M1072 520 L1102 500 L1112 476", "none", "#0b1022", 10)
    b += hill(620, "#0c1428", 53, 30)
    b += olive(180, 720, 1.5, seed=54) + olive(640, 660, .95, seed=55) + olive(1450, 700, 1.35, seed=56)
    b += hill(780, "#070b16", 57, 18)
    # Peter asleep against a rock
    b += path("M300 840 C320 740 400 700 470 730 L520 840 Z", "#182136")
    p = lit("M-96 0 C-96 -60 -60 -128 -22 -130 C14 -128 28 -96 30 -62 C74 -58 128 -30 150 0 Z", INK, "#8ea0cc")
    p += circ(14, -146, 28, "#8ea0cc") + circ(9, -144, 28, INK) + path("M18 -130 Q44 -120 24 -92 Q6 -104 4 -122 Z", INK) + path("M-20 -100 L30 -56 L84 -62", "none", "#1a2138", 19)
    b += g(p, 480, 850, 1.35)
    b += tufts(58, 800, 895, 40, "#04060d")
    return b


def column(x, w=90, top=120, base=690, col="#2a2230"):
    return rect(x - w / 2, top, w, base - top, col) + rect(x - w * .75, top - 26, w * 1.5, 30, col, 4) + rect(x - w * .7, base - 8, w * 1.4, 26, col, 4) + rect(x + w * .28, top, 10, base - top, "#6a4030", 0, op(.6))


def courtyard():
    b = vgrad(0, 0, W, 700, "#0a0d22", "#1c1f3c", "#34283a") + stars(61, 60, 150)
    b += rect(0, 190, W, 500, "#1a1622")
    for x in (300, 800, 1300):
        b += path(f"M{x-170} 690 L{x-170} 380 Q{x} 170 {x+170} 380 L{x+170} 690 Z", "#0d0b14")
    b += glow(1300, 470, 190, "#e0a050", .55)
    b += robed(1270, 600, .62, -1, "#08060c", "#c08a50") + robed(1350, 600, .66, -1, "#08060c", "#c08a50", False)
    for x in (60, 550, 1050, 1560):
        b += column(x)
    b += vgrad(0, 690, W, 210, "#2a1d1c", "#0e0a0c") + "".join(line(0, y, 1600, y, "#000", 3, op(.3)) for y in (720, 760, 812, 878))
    b += fire(800, 790, 1.2)
    b += sitting_man(545, 840, 1.55)
    b += robed(1075, 840, 1.45, -1, arm="M4 -206 L56 -178 L118 -196") + robed(1260, 830, 1.4, -1, hood=False) + robed(240, 850, 1.35, 1)
    b += rooster(1500, 196, 1.15, "#05040a")
    return b


def tears():
    b = vgrad(0, 0, W, 900, "#0a0d22", "#1e1a34", "#2a1a20") + stars(71, 60, 260) + hill(640, "#15101c", 72, 20) + vgrad(0, 700, W, 200, "#26181a", "#0b0709")
    b += fire(790, 860, 1.25)
    b += vasilisa(430, 1010, 2.35, 1, True) + lukerya(1180, 880, 2.3, -1, False)
    b += cauldron(1500, 860, 1.2) + ell(1410, 872, 26, 7, "#b58a52") + line(1380, 880, 1340, 884, "#b58a52", 7)
    # tears
    b += path("M492 394 q-7 13 0 17 q7 -4 0 -17 Z", "#ffe7bd") + path("M474 428 q-6 11 0 15 q6 -4 0 -15 Z", "#ffe7bd")
    return b


def rider():
    b = gardens_base(81) + path("M0 585 C300 560 700 610 1600 570", "none", "#46507a", 16, op(.8))
    b += fire(1250, 720, .9) + vasilisa(1420, 750, .95, -1) + lukerya(1100, 760, .85)
    b += horse(720, 800, 1.35, 1, True)
    b += student(190, 800, 1.1, -1, "walk", rim="#8f93bf")
    return b


def lone_fire():
    b = vgrad(0, 0, W, 620, "#050918", "#0f1838", "#26284a") + stars(91, 130, 420)
    b += hill(560, "#0d1026", 92, 16) + vgrad(0, 590, W, 310, "#10121e", "#05060b")
    b += path("M0 640 C300 625 520 660 800 640 C1100 622 1350 650 1600 632", "none", "#2a3358", 20, op(.9))
    b += glow(470, 600, 260, FIRE, .75) + fire(470, 614, .34, halo=False) + line(470, 640, 470, 700, "#ff9a45", 6, op(.35))
    b += tree(1520, 900, 620, "#03040a", 93, 22) + hill(820, "#04050a", 94, 20) + tufts(95, 780, 890, 60, "#030408")
    b += student(1150, 850, 1.45, -1, "stand", rim="#7f86b4")
    return b


def chain():
    """Both ends of the chain: the fire of the courtyard at one end, the widows' fire at the other."""
    b = vgrad(0, 0, W, 900, "#070b22", "#1a1e44", "#3a2a44") + stars(101, 170, 880)
    b += glow(250, 640, 330, FIRE, .5) + glow(1350, 640, 330, FIRE, .5)
    n = 21
    for i in range(n):
        t = i / (n - 1)
        x = 250 + 1100 * t
        y = 420 + 190 * math.sin(math.pi * t) - 20
        a = math.degrees(math.atan(190 * math.pi * math.cos(math.pi * t) / 1100))
        rx, ry = (40, 22) if i % 2 == 0 else (38, 7)
        b += f'<ellipse cx="{x:.0f}" cy="{y:.0f}" rx="{rx}" ry="{ry}" fill="none" stroke="{GOLD}" stroke-width="11" transform="rotate({a:.1f} {x:.0f} {y:.0f})"/>'
    b += glow(800, 590, 150, "#ffdf9a", .35)
    # left: long ago
    b += column(60, 40, 556, 800, "#151222") + column(460, 40, 556, 800, "#151222") + rect(30, 520, 460, 26, "#151222")
    b += fire(250, 790, .7, halo=False) + sitting_man(120, 806, .8) + robed(390, 806, .8, -1)
    # right: this evening
    b += fire(1340, 790, .7, halo=False) + student(1200, 806, .82, 1, "warm") + vasilisa(1485, 806, .8, -1, True)
    b += rect(0, 800, 1600, 100, "#09070e")
    return b


def ferry():
    b = vgrad(0, 0, W, 560, "#0e1638", "#26315a", "#4a4264", "#6a3a50") + stars(111, 80, 250)
    b += rect(0, 484, W, 20, "#b02c34") + glow(380, 500, 420, "#d8424a", .6) + path("M0 496 C300 486 600 502 900 494 L900 514 L0 514 Z", "#e2574a")
    b += hill(520, "#161634", 112, 12)
    b += path("M780 600 C960 470 1160 370 1360 360 C1480 360 1560 400 1660 420 L1660 640 L780 640 Z", "#10112a")
    b += village(1270, 376, .95, "#090a18")
    b += vgrad(0, 580, W, 320, "#4a3454", "#171c3a", "#080b18")
    r = R(113)
    b += "".join(line(a := r.uniform(0, 1500), c := r.uniform(600, 880), a + r.uniform(30, 130), c, r.choice(["#c0505a", "#6a74a8", "#8a5a78"]), 3, op(.6)) for _ in range(90))
    b += line(0, 700, 1600, 632, "#08070e", 4)                       # the ferry rope
    b += path("M300 750 L900 730 L850 800 L360 815 Z", "#0a0810") + rect(310, 738, 590, 14, "#2a1c20")
    b += "".join(line(x, 744 - (x - 320) * .033, x, 680 - (x - 320) * .033, "#0a0810", 9) for x in (330, 460, 800, 880))
    b += line(330, 682, 880, 664, "#0a0810", 7)
    b += student(620, 742, .95, 1, "stand", rim="#e2736a")
    b += man_ferry(810, 736)
    return b


def man_ferry(x, y):
    b = lit("M-30 -190 C-10 -204 16 -204 30 -190 L40 -60 L-40 -60 Z", INK, "#7a5a78") + rect(-26, -64, 20, 64, INK) + rect(8, -64, 20, 64, INK) + circ(0, -226, 24, INK)
    b += path("M14 -170 L50 -120 L84 -100 M-8 -168 L34 -104 L80 -96", "none", INK, 15)
    return g(b, x, y, .9)


PICTURES = {"01_woodcock": woodcock, "02_meadow_path": meadow_path, "03_widows_gardens": widows_gardens, "04_greeting": greeting,
            "05_gethsemane": gethsemane, "06_courtyard": courtyard, "07_tears": tears, "08_rider": rider, "09_lone_fire": lone_fire,
            "10_chain": chain, "11_ferry": ferry}


def cover(title, author, sub):
    """3000x3000: the evening sky with its narrow crimson strip, the village on the hill, and below it the widows' fire."""
    b = vgrad(0, 0, 3000, 3000, "#0a1030", "#1d2750", "#4a3a60", "#171020")
    b += stars(201, 240, 1500, 3000, 1.6)
    b += rect(0, 1700, 3000, 34, "#c0343a") + glow(750, 1720, 700, "#d8424a", .6) + rect(0, 1712, 1900, 22, "#e8624c", 0, op(.9))
    b += g(hill(0, "#171634", 202, 16, 1600, 500), 0, 1750, 1.875)
    b += path("M1500 1900 C1900 1680 2200 1540 2500 1540 C2750 1540 2900 1640 3050 1680 L3050 2000 L1500 2000 Z", "#10112a") + village(2450, 1560, 1.5, "#090a18")
    b += vgrad(0, 1900, 3000, 1100, "#2a1c2a", "#0b080c")
    b += path("M0 1960 C600 1890 1300 2050 3000 1930", "none", "#59508a", 44, op(.7))
    b += "".join(line(1500 + (x - 1500) * .2, 2060, x, 3000, "#3d2a26", 20, op(.7)) for x in range(-1600, 4800, 330))
    b += fire(1500, 2660, 2.3)
    b += student(930, 2800, 2.55, 1, "warm") + vasilisa(2100, 2790, 2.4, -1) + lukerya(2520, 2830, 2.1, -1) + cauldron(2210, 2840, 1.8)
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
    for fn, a in (("cover", ("The Student", "ANTON CHEKHOV", "A STORY · 1894")), ("cover_ru", ("Студент", "АНТОН ЧЕХОВ", "РАССКАЗ · 1894"))):
        _ids[0] = 0
        open(f"art/{fn}.svg", "w", encoding="utf-8").write(cover(*a))
    print(len(PICTURES), "pictures + 2 covers")

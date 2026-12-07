"""Drawing helpers for the pictures of "The Blind Musician": flat shapes, a warm Ukrainian-country palette and one recurring idea,
gold light that the hero hears but does not see. People are built from the same few parts so they stay recognisable."""
import math, random

SKIN, SKIN2, INK = "#e6c3a2", "#c99f80", "#1a1620"
HAIR_P, HAIR_E, HAIR_A, GREY, BROWN = "#241a18", "#e2bd68", "#5a3826", "#b9b4ad", "#6a4630"
GOLD, PALE, PAPER, WHITE = "#f4d27a", "#fff1c4", "#f1e6cc", "#f4f2ec"
WOOD, DWOOD, STRAW = "#7a5236", "#4a3124", "#c2a45c"
_N = [0]


def R(s):
    return random.Random(s)


def uid():
    _N[0] += 1
    return f"u{_N[0]}"


def svg(body, w=1600, h=900):
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}">{body}</svg>'


def rect(x, y, w, h, c, o=1, rx=0, extra=""):
    return f'<rect x="{x:.0f}" y="{y:.0f}" width="{w:.0f}" height="{h:.0f}" rx="{rx}" fill="{c}" opacity="{o}" {extra}/>'


def circ(x, y, r, c, o=1):
    return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r:.1f}" fill="{c}" opacity="{o}"/>'


def ell(x, y, rx, ry, c, o=1, rot=0):
    t = f' transform="rotate({rot} {x} {y})"' if rot else ""
    return f'<ellipse cx="{x:.0f}" cy="{y:.0f}" rx="{rx:.0f}" ry="{ry:.0f}" fill="{c}" opacity="{o}"{t}/>'


def path(d, fill="none", stroke=None, sw=0, o=1, cap="round"):
    s = f' stroke="{stroke}" stroke-width="{sw}" stroke-linecap="{cap}" stroke-linejoin="round"' if stroke else ""
    return f'<path d="{d}" fill="{fill}" opacity="{o}"{s}/>'


def line(x1, y1, x2, y2, c, sw, o=1):
    return path(f"M{x1:.0f} {y1:.0f} L{x2:.0f} {y2:.0f}", stroke=c, sw=sw, o=o)


def sky(c1, c2, h=900, w=1600, mid=None):
    i = uid()
    m = f'<stop offset=".55" stop-color="{mid}"/>' if mid else ""
    return (f'<linearGradient id="{i}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{c1}"/>{m}<stop offset="1" stop-color="{c2}"/></linearGradient>'
            f'<rect width="{w}" height="{h}" fill="url(#{i})"/>')


def glow(x, y, r, a=.6, c=GOLD):
    i = uid()
    return (f'<radialGradient id="{i}"><stop offset="0" stop-color="{c}" stop-opacity="{a}"/><stop offset="1" stop-color="{c}" stop-opacity="0"/></radialGradient>'
            f'<circle cx="{x}" cy="{y}" r="{r}" fill="url(#{i})"/>')


def stars(seed, n, ymax=400, w=1600):
    r = R(seed)
    return "".join(circ(r.uniform(0, w), r.uniform(0, ymax), r.uniform(1.2, 2.8), PAPER, round(r.uniform(.4, .95), 2)) for _ in range(n))


def moon(x, y, r=60):
    return glow(x, y, r * 4, .3, "#fff4d8") + circ(x, y, r, "#fff4d8")


def sun(x, y, r=70, c="#ffe9a8"):
    return glow(x, y, r * 4.5, .55, c) + circ(x, y, r, c)


def snow(seed, n=120, o=.85):
    r = R(seed)
    return "".join(circ(r.uniform(0, 1600), r.uniform(0, 900), r.uniform(2, 5), "#fff", o) for _ in range(n))


def leaves(seed, n=30, c=("#c8722e", "#d8a038", "#a8482a")):
    r = R(seed)
    return "".join(ell(r.uniform(0, 1600), r.uniform(0, 860), 11, 5, r.choice(c), .95, r.randint(0, 180)) for _ in range(n))


def grass(seed, y0, y1, n=160, c="#6f8f3e"):
    r = R(seed)
    out = ""
    for _ in range(n):
        x, y = r.uniform(0, 1600), r.uniform(y0, y1)
        out += line(x, y, x + r.uniform(-8, 8), y - r.uniform(12, 30), c, 3)
    return out


def flowers(seed, y0, y1, n=60, cols=("#f4f0e8", "#e8b84a", "#c4607a", "#6a7ac8"), x0=0, x1=1600):
    r = R(seed)
    out = ""
    for _ in range(n):
        x, y, c = r.uniform(x0, x1), r.uniform(y0, y1), r.choice(cols)
        out += line(x, y, x, y - 18, "#4a7036", 3) + circ(x, y - 20, 6, c) + circ(x, y - 20, 2, GOLD)
    return out


def hills(y, c, amp=50, seed=1, h=900):
    r = R(seed)
    d = f"M0 {y}"
    for k in range(1, 9):
        d += f" Q{k*200-100} {y + r.randint(-amp, amp)} {k*200} {y + r.randint(-amp//3, amp//3)}"
    return path(d + f" L1600 {h} L0 {h} Z", c)


# ------------------------------------------------------------------ trees and plants
def crown(x, y, rx, ry, c, seed=3, n=9):
    r = R(seed + int(x))
    return ell(x, y, rx * .8, ry * .8, c) + "".join(ell(x + r.uniform(-rx, rx) * .65, y + r.uniform(-ry, ry) * .65, rx * .42, ry * .42, c) for _ in range(n))


def beech(x, base, h, c="#2f5a3a", trunk="#6a645a"):
    return path(f"M{x-h*.035:.0f} {base} L{x-h*.018:.0f} {base-h*.7:.0f} L{x+h*.018:.0f} {base-h*.7:.0f} L{x+h*.035:.0f} {base} Z", trunk) + crown(x, base - h * .75, h * .3, h * .27, c)


def birch(x, base, h, leaf="#8aaa4a"):
    s = rect(x - 8, base - h, 16, h, "#ece8dc") + "".join(rect(x - 8, base - h * k, 16, 6, "#333", .7) for k in (.15, .32, .5, .66, .8))
    return s + crown(x, base - h, h * .2, h * .2, leaf)


def pine(x, base, h, c="#1f3b2c"):
    s = rect(x - h * .02, base - h * .14, h * .04, h * .14, DWOOD)
    for i in range(4):
        y0 = base - h * .1 - i * h * .2
        w = h * .22 * (1 - i * .2)
        s += path(f"M{x-w:.0f} {y0:.0f} L{x+w:.0f} {y0:.0f} L{x} {y0-h*.3:.0f} Z", c)
    return s


def willow(x, base, h):
    r = R(int(x))
    s = path(f"M{x-22} {base} Q{x-4} {base-h*.4} {x-10} {base-h*.7} L{x+18} {base-h*.7} Q{x+10} {base-h*.4} {x+28} {base} Z", "#5a4632")
    s += crown(x, base - h * .74, h * .3, h * .2, "#7a9a56")
    for _ in range(34):
        xx = x + r.uniform(-h * .36, h * .36)
        yy = base - h * .74 + r.uniform(-h * .08, h * .06)
        s += path(f"M{xx:.0f} {yy:.0f} q{r.uniform(-14,14):.0f} {h*.18:.0f} {r.uniform(-8,8):.0f} {h*r.uniform(.25,.42):.0f}", stroke="#8aaa5a", sw=5, o=.9)
    return s


# ------------------------------------------------------------------ buildings and things
def window(x, y, w, h, view="#bfe0f4", frame=DWOOD, curtain=None):
    s = rect(x, y, w, h, view)
    s += rect(x, y, w, h, "none", extra=f'stroke="{frame}" stroke-width="12"')
    s += line(x + w / 2, y, x + w / 2, y + h, frame, 8) + line(x, y + h * .42, x + w, y + h * .42, frame, 8)
    s += rect(x - 16, y + h, w + 32, 18, frame)
    if curtain:
        s += path(f"M{x-24} {y-16} L{x+w*.28} {y-16} Q{x+w*.16} {y+h*.5} {x-4} {y+h} L{x-30} {y+h} Z", curtain)
        s += path(f"M{x+w+24} {y-16} L{x+w*.72} {y-16} Q{x+w*.84} {y+h*.5} {x+w+4} {y+h} L{x+w+30} {y+h} Z", curtain)
    return s


def room(wall="#6a5060", floor="#4a3228", fy=690, dado=True):
    s = rect(0, 0, 1600, 900, wall) + rect(0, fy, 1600, 900 - fy, floor)
    if dado:
        s += rect(0, fy - 14, 1600, 14, DWOOD, .8) + "".join(rect(x, 0, 3, fy - 14, "#fff", .05) for x in range(30, 1600, 90))
    s += "".join(line(x, fy, x - (800 - x) * .35, 900, "#000", 3, .18) for x in range(0, 1700, 160))
    return s


def table(x0, x1, y, c=WOOD, cloth=None, floor=880):
    s = rect(x0 + 24, y + 14, 20, floor - y - 14, DWOOD) + rect(x1 - 44, y + 14, 20, floor - y - 14, DWOOD) + rect(x0, y, x1 - x0, 24, c, rx=4)
    if cloth:
        s += path(f"M{x0-10} {y} L{x1+10} {y} L{x1+26} {y+110} L{x0-26} {y+110} Z", cloth)
    return s


def candle(x, y, h=90, r=260):
    return glow(x, y - h - 24, r, .5) + rect(x - 22, y - 8, 44, 8, "#b08a48") + rect(x - 8, y - h, 16, h - 8, PAPER) + path(f"M{x} {y-h-38} q16 24 0 36 q-16 -12 0 -36Z", GOLD)


def lamp(x, y, shade="#3f7a52", r=360):
    return (glow(x, y - 90, r, .5) + rect(x - 36, y - 10, 72, 10, "#b08a48") + rect(x - 6, y - 80, 12, 70, "#b08a48")
            + path(f"M{x-62} {y-70} L{x-30} {y-136} L{x+30} {y-136} L{x+62} {y-70} Z", shade) + ell(x, y - 70, 62, 7, GOLD))


def piano(x, y, s=1.0, open_=True, c="#2c1c18"):
    """upright piano seen from the front; x = centre, y = floor"""
    g = f'<g transform="translate({x} {y}) scale({s})">'
    g += rect(-230, -330, 460, 330, c, rx=8) + rect(-244, -344, 488, 22, "#3e2820") + rect(-196, -300, 392, 90, "#3a241e", rx=6)
    g += rect(-240, -184, 480, 20, "#3e2820")
    if open_:
        g += rect(-216, -166, 432, 40, WHITE) + "".join(rect(-216 + k * 18, -166, 2, 40, "#999") for k in range(25))
        g += "".join(rect(-208 + k * 18, -166, 10, 24, INK) for k in range(23) if k % 7 not in (2, 6))
    g += rect(-220, -124, 24, 124, "#3e2820") + rect(196, -124, 24, 124, "#3e2820")
    return g + "</g>"


def keys(y=560, h=260, tilt=0):
    s = rect(-20, y, 1640, h, WHITE) + "".join(rect(k * 110 - 20, y, 4, h, "#9a948c") for k in range(16))
    s += "".join(rect(k * 110 + 56, y, 66, h * .6, INK, rx=6) for k in range(15) if k % 7 not in (2, 6))
    return s + rect(-20, y - 40, 1640, 40, "#2c1c18") + rect(-20, y + h, 1640, 40, "#2c1c18")


def bed(x, y, w=620, cover="#7a4a52"):
    return (rect(x - 20, y - 170, 40, 250, DWOOD, rx=10) + rect(x + w - 20, y - 90, 40, 170, DWOOD, rx=10) + rect(x, y - 50, w, 90, "#d9d0c2")
            + rect(x + 20, y - 96, 170, 56, WHITE, rx=24) + path(f"M{x+200} {y-60} Q{x+w*.6} {y-100} {x+w} {y-54} L{x+w} {y+20} L{x+200} {y+20} Z", cover))


def thatch_house(x, y, s=1.0, wall="#f1ead8", lit=False):
    """a whitewashed Ukrainian cottage with a thatched roof; y = ground"""
    g = f'<g transform="translate({x} {y}) scale({s})">' + rect(-150, -130, 300, 130, wall)
    g += path("M-190 -122 L-120 -232 L120 -232 L190 -122 Z", STRAW) + "".join(line(k, -228, k * 1.5, -126, "#a08840", 3) for k in range(-100, 120, 24))
    g += rect(-110, -94, 56, 52, GOLD if lit else "#6a8098", extra=f'stroke="{DWOOD}" stroke-width="6"') + rect(34, -102, 54, 102, "#7a5236")
    return g + "</g>"


def manor(x, y, s=1.0, lit=(), wall="#e8dfc8", roof="#7a4a3a"):
    """the Popelsky house: long, low, white, with a columned porch; x = centre, y = ground"""
    g = f'<g transform="translate({x} {y}) scale({s})">' + rect(-420, -210, 840, 210, wall)
    g += path("M-460 -204 L-360 -310 L360 -310 L460 -204 Z", roof) + rect(-250, -350, 26, 50, "#c9bfa8") + rect(230, -350, 26, 50, "#c9bfa8")
    for i, xx in enumerate((-380, -290, -200, 150, 240, 330)):
        g += rect(xx, -150, 52, 90, GOLD if i in lit else "#5a7088", extra=f'stroke="{DWOOD}" stroke-width="6"') + line(xx + 26, -150, xx + 26, -60, DWOOD, 4)
    g += path("M-130 -214 L0 -290 L130 -214 Z", "#d8ceb4") + "".join(rect(xx, -216, 20, 216, WHITE) for xx in (-110, -45, 25, 90))
    g += rect(-28, -140, 56, 140, "#5a3a2a") + rect(-150, -4, 300, 18, "#b8ae98")
    return g + "</g>"


def stable(x, y, s=1.0, lit=True):
    g = f'<g transform="translate({x} {y}) scale({s})">' + rect(-200, -170, 400, 170, "#7a5a40")
    g += path("M-240 -160 L-160 -280 L160 -280 L240 -160 Z", "#9a8448") + "".join(rect(-200 + k * 40, -170, 4, 170, DWOOD) for k in range(11))
    g += rect(-50, -130, 100, 130, GOLD if lit else "#241814")
    return g + "</g>" + (glow(x, y - 60 * s, 200 * s, .45) if lit else "")


def church(x, y, s=1.0, wall="#e8e0cc", dome="#4a7a68"):
    g = f'<g transform="translate({x} {y}) scale({s})">' + rect(-130, -170, 260, 170, wall)
    g += path("M-90 -170 Q-96 -250 0 -272 Q96 -250 90 -170 Z", dome) + rect(-8, -300, 16, 30, wall) + line(0, -340, 0, -292, GOLD, 7) + line(-16, -324, 16, -324, GOLD, 6)
    g += "".join(path(f"M{xx} -60 L{xx} -112 Q{xx+18} -136 {xx+36} -112 L{xx+36} -60 Z", "#4a5a70") for xx in (-100, 64)) + path("M-30 0 L-30 -76 Q0 -110 30 -76 L30 0 Z", "#6a4630")
    return g + "</g>"


def belltower(x, y, s=1.0, wall="#d8cdb4"):
    g = f'<g transform="translate({x} {y}) scale({s})">' + rect(-80, -300, 160, 300, wall) + rect(-70, -440, 140, 140, wall) + rect(-94, -312, 188, 16, "#a89c84")
    g += "".join(path(f"M{xx} -320 L{xx} -396 Q{xx+22} -424 {xx+44} -396 L{xx+44} -320 Z", "#2a2630") for xx in (-56, 12))
    g += "".join(ell(xx, -356, 14, 18, "#8a6a30") for xx in (-34, 34))
    g += path("M-80 -440 Q-70 -520 0 -540 Q70 -520 80 -440 Z", "#5a6a5a") + line(0, -600, 0, -540, GOLD, 7) + line(-16, -582, 16, -582, GOLD, 6)
    g += path("M-24 0 L-24 -60 Q0 -90 24 -60 L24 0 Z", "#4a3428") + "".join(rect(-12, yy, 24, 36, "#4a4450") for yy in (-250, -170))
    return g + "</g>"


def mill(x, y, s=1.0, night=False):
    """the old water mill with its wheel; x = centre of the house, y = water line"""
    wall = "#3a3240" if night else "#8a7058"
    g = f'<g transform="translate({x} {y}) scale({s})">' + rect(-170, -250, 300, 250, wall) + path("M-200 -240 L-20 -380 L160 -240 Z", "#26202c" if night else "#6a5a40")
    g += "".join(rect(-170, -250 + k * 36, 300, 4, INK, .35) for k in range(1, 7)) + rect(-120, -180, 54, 60, "#1c1822")
    g += f'<circle cx="170" cy="-70" r="120" fill="none" stroke="{DWOOD}" stroke-width="22"/>' + circ(170, -70, 18, DWOOD)
    for a in range(0, 360, 30):
        ca, sa = math.cos(math.radians(a)), math.sin(math.radians(a))
        g += line(170, -70, 170 + 142 * ca, -70 + 142 * sa, DWOOD, 10)
    return g + "</g>"


def water(y, c="#4a7a92", glint="#cfe4ea", seed=4, h=900, n=60):
    r = R(seed)
    s = rect(0, y, 1600, h - y, c)
    for _ in range(n):
        x, yy = r.uniform(0, 1560), r.uniform(y + 10, h - 8)
        s += line(x, yy, x + r.uniform(20, 70), yy, glint, 3, .45)
    return s


def stork(x, y, s=1.0, stand=True):
    g = f'<g transform="translate({x} {y}) scale({s})">'
    if stand:
        g += line(-6, -50, -10, 0, "#c4432e", 6) + line(14, -50, 18, 0, "#c4432e", 6)
    g += ell(0, -80, 56, 34, WHITE) + path("M-20 -82 Q-70 -80 -86 -48 Q-40 -50 4 -62 Z", INK) + path("M34 -96 Q60 -120 50 -150", stroke=WHITE, sw=18)
    g += circ(52, -156, 17, WHITE) + path("M64 -160 L116 -146 L64 -148 Z", "#c4432e") + circ(56, -160, 3, INK)
    return g + "</g>"


def swan(x, y, s=1.0):
    return (f'<g transform="translate({x} {y}) scale({s})">' + ell(0, 0, 80, 34, WHITE) + path("M44 -12 Q96 -30 76 -76 Q64 -100 88 -112", stroke=WHITE, sw=20)
            + ell(96, -112, 20, 13, WHITE) + path("M112 -112 L134 -102 L108 -100 Z", "#d88030") + path("M-70 -8 Q-20 -60 30 -14 Z", "#e4e0d8") + "</g>")


def horse(x, y, s=1.0, c="#7a5236", mane=INK, flip=False):
    g = f'<g transform="translate({x} {y}) scale({-s if flip else s} {s})">' + "".join(rect(xx, -70, 15, 70, c) for xx in (-72, -44, 40, 68))
    g += ell(0, -96, 94, 42, c) + path("M62 -118 L104 -180 L134 -166 L100 -90 Z", c) + ell(130, -166, 32, 18, c, 1, 25)
    g += path("M64 -122 L102 -182 L112 -176 L82 -112 Z", mane) + path("M110 -182 L112 -204 L122 -182 Z", c) + circ(128, -172, 3.5, INK) + path("M-92 -108 Q-128 -80 -112 -30", stroke=mane, sw=12)
    return g + "</g>"


def ox_cart(x, y, s=1.0, c="#2a2024"):
    return (f'<g transform="translate({x} {y}) scale({s})">' + path("M-110 -50 L110 -50 L86 -116 L-86 -116 Z", c) + path("M-84 -116 Q0 -190 84 -116 Z", "#5a4a44")
            + "".join(f'<circle cx="{xx}" cy="-32" r="36" fill="none" stroke="{c}" stroke-width="10"/>' for xx in (-62, 62)) + line(110, -70, 200, -40, c, 9) + "</g>")


def carriage(x, y, s=1.0, c="#3a2a2a"):
    return (f'<g transform="translate({x} {y}) scale({s})">' + path("M-130 -60 Q-140 -150 -60 -140 L90 -120 Q140 -110 130 -60 Z", c) + path("M-132 -130 Q-80 -220 -10 -150 Z", "#2a2026")
            + "".join(f'<circle cx="{xx}" cy="-{rr}" r="{rr}" fill="none" stroke="{INK}" stroke-width="10"/>' + "".join(line(xx, -rr, xx + rr * math.cos(a), -rr + rr * math.sin(a), INK, 4) for a in (0, .79, 1.57, 2.36, 3.14, 3.93, 4.71, 5.5)) for xx, rr in ((-86, 46), (94, 38)))
            + line(130, -70, 240, -56, INK, 8) + "</g>")


def books(x, y, n=6, seed=2):
    r = R(seed)
    s = ""
    for i in range(n):
        w = r.randint(110, 170)
        s += rect(x + r.randint(-14, 14), y - (i + 1) * 30, w, 28, r.choice(("#7a2e2a", "#2e4a5a", "#5a6a3a", "#8a6a30", "#4a3a5a")), rx=3) + rect(x + 16, y - (i + 1) * 30 + 12, w - 50, 4, PAPER, .7)
    return s


def bookcase(x, y, w=300, h=520, seed=5):
    r = R(seed)
    s = rect(x, y, w, h, DWOOD)
    for k in range(4):
        yy = y + 20 + k * (h - 30) / 4
        xx = x + 14
        while xx < x + w - 40:
            bw, bh = r.randint(16, 30), r.randint(70, 100)
            s += rect(xx, yy + 104 - bh, bw, bh, r.choice(("#7a2e2a", "#2e4a5a", "#5a6a3a", "#8a6a30", "#4a3a5a", "#9a8a6a")))
            xx += bw + 4
        s += rect(x, yy + 104, w, 12, WOOD)
    return s


def icon(x, y, w=90, h=120):
    return rect(x, y, w, h, "#b08a38") + rect(x + 10, y + 10, w - 20, h - 20, "#5a2a22") + circ(x + w / 2, y + h * .38, w * .2, GOLD) + path(f"M{x+w*.28} {y+h-12} Q{x+w/2} {y+h*.4} {x+w*.72} {y+h-12} Z", "#2e4a5a")


def pipe_flute(x, y, s=1.0, rot=0):
    return (f'<g transform="translate({x} {y}) rotate({rot}) scale({s})">' + rect(-70, -8, 140, 16, "#c9a468", rx=7) + "".join(circ(k, 0, 4, DWOOD) for k in (-20, 0, 20, 40))
            + rect(-60, -8, 6, 16, "#7a5236") + rect(56, -8, 6, 16, "#7a5236") + "</g>")


def notes(seed, x, y, w, h, n=14, c=GOLD):
    """floating musical notes and rings of sound"""
    r = R(seed)
    s = ""
    for _ in range(n):
        xx, yy, k = x + r.uniform(0, w), y + r.uniform(0, h), r.uniform(.8, 1.5)
        s += f'<g transform="translate({xx:.0f} {yy:.0f}) scale({k:.2f})" opacity=".9">' + ell(0, 0, 11, 8, c, 1, -20) + line(10, -2, 10, -44, c, 4) + path("M10 -44 q18 6 14 24", stroke=c, sw=4) + "</g>"
    return s


def rings(x, y, n=5, step=70, c=GOLD, o=.5):
    return "".join(f'<circle cx="{x}" cy="{y}" r="{step*k}" fill="none" stroke="{c}" stroke-width="{max(2, 9-k)}" opacity="{o*(1-k/(n+1)):.2f}"/>' for k in range(1, n + 1))


def smoke(x, y, s=1.0, o=.45):
    return path(f"M{x} {y} q{-30*s} {-40*s} {6*s} {-80*s} q{40*s} {-44*s} {0} {-96*s} q{-30*s} {-36*s} {20*s} {-80*s}", stroke="#dfe4ee", sw=12 * s, o=o)


# ------------------------------------------------------------------ people. (x, y) is the point between the feet; standing height is about 200*s
def head(hair, eyes="open", skin=SKIN, hy=-176, style="short", beard=None, mous=None, eyec=INK):
    s = ""
    if style == "braid":
        s += path(f"M-22 {hy} Q-26 {hy+30} -16 {hy+34} L16 {hy+34} Q26 {hy+30} 22 {hy} Z", hair)
        s += "".join(ell(22 + k * 1.5, hy + 30 + k * 14, 9, 10, hair) for k in range(5)) + circ(30, hy + 100, 6, "#4a6a9a")
    if style == "bun":
        s += circ(0, hy - 22, 13, hair)
    if style == "long":
        s += path(f"M-23 {hy-4} Q-32 {hy+30} -22 {hy+40} L22 {hy+40} Q32 {hy+30} 23 {hy-4} Z", hair)
    s += rect(-7, hy + 14, 14, 14, skin) + circ(0, hy, 21, skin)
    s += path(f"M-22 {hy-1} Q-24 {hy-27} 0 {hy-26} Q24 {hy-27} 22 {hy-1} Q16 {hy-14} 2 {hy-13} Q-12 {hy-8} -22 {hy-1} Z", hair)
    if eyes == "open":
        s += circ(-7, hy - 1, 2.6, eyec) + circ(8, hy - 1, 2.6, eyec)
    elif eyes == "blind":      # wide, still eyes that look past things
        s += ell(-8, hy, 4.6, 3.6, WHITE) + ell(8, hy, 4.6, 3.6, WHITE) + circ(-8, hy - .6, 2.4, "#5a6a7a") + circ(8, hy - .6, 2.4, "#5a6a7a") + line(-13, hy - 8, -4, hy - 8, INK, 1.6) + line(4, hy - 8, 13, hy - 8, INK, 1.6)
    elif eyes == "closed":
        s += path(f"M-12 {hy} q5 4 10 0 M3 {hy} q5 4 10 0", stroke=INK, sw=2)
    s += path(f"M-5 {hy+10} q5 3 10 0", stroke="#9a5a4a", sw=2)
    if mous:
        s += path(f"M0 {hy+7} q-12 -2 -18 12 M0 {hy+7} q12 -2 18 12", stroke=mous, sw=5)
    if beard:
        s += path(f"M-19 {hy+5} Q-14 {hy+40} 0 {hy+42} Q14 {hy+40} 19 {hy+5} Q0 {hy+20} -19 {hy+5} Z", beard)
    return s


def man(x, y, s=1.0, coat="#2e3440", legs="#26222a", hair=BROWN, eyes="open", beard=None, mous=None, cap=None, arms="down", skin=SKIN, flip=False, extra=""):
    g = f'<g transform="translate({x} {y}) scale({-s if flip else s} {s})">'
    g += rect(-20, -76, 16, 72, legs) + rect(4, -76, 16, 72, legs) + ell(-13, -3, 15, 7, INK) + ell(13, -3, 15, 7, INK)
    g += path("M-31 -68 L-28 -140 Q-22 -156 0 -157 Q22 -156 28 -140 L31 -68 Z", coat)
    g += _arms(coat, arms, skin) + head(hair, eyes, skin, -176, "short", beard, mous)
    if cap == "lamb":
        g += path("M-23 -188 L-19 -230 Q0 -240 19 -230 L23 -188 Q0 -196 -23 -188 Z", "#3a322e")
    elif cap == "flat":
        g += path("M-24 -190 Q-20 -208 4 -208 Q26 -204 24 -190 Z", "#2a2630") + rect(-26, -192, 52, 7, INK)
    elif cap == "pointed":
        g += path("M-23 -187 Q-6 -236 4 -240 Q16 -220 23 -187 Q0 -198 -23 -187 Z", "#17141c")
    elif cap == "straw":
        g += ell(0, -192, 40, 10, STRAW) + path("M-20 -192 Q-18 -214 0 -214 Q18 -214 20 -192 Z", STRAW)
    return g + extra + "</g>"


def _arms(c, arms, skin, y=-138):
    P = {"down": ((-40, -78), (40, -78)), "forward": ((44, -108), (58, -118)), "out": ((-74, -112), (74, -112)), "up": ((-52, -190), (52, -190)),
         "face": ((-14, -150), (14, -150)), "lap": ((-6, -84), (22, -84)), "hold": ((-12, -102), (12, -102)), "reach": ((-40, -78), (70, -132)),
         "left": ((-70, -128), (30, -80))}
    (a, b), (cx, cy) = P[arms]
    out = ""
    for sx, (hx, hy) in ((-22, (a, b)), (22, (cx, cy))):
        mx, my = (sx + hx) / 2 + (-8 if sx < 0 else 8), (y + hy) / 2 + 12
        out += path(f"M{sx} {y} Q{mx} {my} {hx} {hy}", stroke=c, sw=15) + circ(hx, hy, 8, skin)
    return out


def woman(x, y, s=1.0, dress="#4a3a5a", hair=HAIR_A, style="bun", eyes="open", shawl=None, arms="hold", flip=False, apron=None, scarf=None, skin=SKIN, extra="", eyec=INK):
    g = f'<g transform="translate({x} {y}) scale({-s if flip else s} {s})">'
    g += ell(-12, -3, 12, 6, INK) + ell(12, -3, 12, 6, INK) + path("M-44 -6 Q-30 -60 -22 -112 L22 -112 Q30 -60 44 -6 Z", dress)
    g += path("M-23 -110 L-25 -142 Q-18 -157 0 -157 Q18 -157 25 -142 L23 -110 Z", dress)
    if apron:
        g += path("M-18 -108 L18 -108 L26 -30 L-26 -30 Z", apron)
    if shawl:
        g += path("M-30 -146 Q0 -166 30 -146 L8 -96 L0 -88 L-8 -96 Z", shawl)
    g += _arms(dress, arms, skin) + head(hair, eyes, skin, -176, style, eyec=eyec)
    if scarf:
        g += path("M-25 -170 Q-28 -206 0 -205 Q28 -206 25 -170 L18 -186 Q0 -194 -18 -186 Z", scarf)
    return g + extra + "</g>"


def sitter(x, y, s=1.0, top="#2e3440", low="#26222a", hair=BROWN, eyes="open", style="short", beard=None, mous=None, skirt=False, arms="lap", flip=False, extra="", skin=SKIN, eyec=INK, seat="stool"):
    """seated figure, facing a quarter to the right; (x, y) = floor under the seat; the seat is 70*s above the floor"""
    g = f'<g transform="translate({x} {y}) scale({-s if flip else s} {s})">' + _seat(seat)
    if skirt:
        g += path("M-26 -88 Q30 -100 54 -78 L66 -4 L-10 -4 L-30 -64 Z", low)
    else:
        g += path("M-10 -76 L38 -72 L40 -6", stroke=low, sw=22) + path("M6 -72 L52 -66 L58 -6", stroke=low, sw=22) + ell(48, -4, 15, 7, INK) + ell(66, -4, 15, 7, INK)
    g += path("M-28 -66 L-26 -136 Q-20 -152 0 -153 Q20 -152 26 -136 L24 -66 Z", top)
    g += _arms(top, arms, skin, -134) + head(hair, eyes, skin, -172, style, beard, mous, eyec)
    return g + extra + "</g>"


def _seat(kind):
    if kind == "rock":
        return path("M-48 0 Q-52 -56 -20 -68 Q16 -78 34 -56 Q44 -30 40 0 Z", "#8a8276") + path("M-30 -50 Q-8 -62 16 -54", stroke="#a8a094", sw=5)
    if kind == "stool":
        return rect(-36, -68, 62, 13, "#6a4630", rx=4) + rect(-30, -56, 9, 56, "#4a3124") + rect(12, -56, 9, 56, "#4a3124")
    return ""


# ------------------------------------------------------------------ the cast
def maxim(x, y, s=1.0, flip=False, pipe=True, sit=False, coat="#4a4438", hairc=GREY, young=False):
    """square-shouldered, grey, moustached, one leg, two crutches and a pipe"""
    hc = BROWN if young else hairc
    g = f'<g transform="translate({x} {y}) scale({-s if flip else s} {s})">'
    if sit:
        g += _seat("stool")
        for x1, x2 in ((-74, -40), (-52, -66)):
            g += line(x1, -4, x2, -150, "#a8784a", 8) + line(x2 - 15, -154, x2 + 15, -146, "#4a3124", 12)
        g += path("M-10 -76 L40 -72 L42 -6", stroke="#2a2630", sw=26) + ell(52, -4, 17, 8, INK) + path("M8 -66 L34 -60", stroke="#2a2630", sw=24)
        g += path("M-36 -66 L-36 -134 Q-26 -156 0 -157 Q26 -156 36 -134 L30 -66 Z", coat) + _arms(coat, "lap", SKIN, -134)
        g += head(hc, "open", SKIN, -176, "short", None, hc)
        hy = -176
    else:
        g += rect(-12, -78, 20, 74, "#2a2630") + ell(-2, -3, 18, 7, INK) + path("M10 -76 L24 -52", stroke="#2a2630", sw=20)
        g += path("M-38 -68 L-36 -140 Q-26 -158 0 -159 Q26 -158 36 -140 L38 -68 Z", coat)
        g += line(-50, -132, -66, -2, "#8a6038", 10) + line(50, -132, 66, -2, "#8a6038", 10) + line(-62, -134, -36, -130, DWOOD, 11) + line(36, -130, 62, -134, DWOOD, 11)
        g += path("M-28 -140 Q-52 -122 -58 -96", stroke=coat, sw=16) + path("M28 -140 Q52 -122 58 -96", stroke=coat, sw=16) + circ(-58, -94, 9, SKIN) + circ(58, -94, 9, SKIN)
        g += head(hc, "open", SKIN, -178, "short", None, hc)
        hy = -178
    if pipe:
        g += path(f"M8 {hy+12} q20 12 34 4", stroke=DWOOD, sw=5) + path(f"M38 {hy+4} l16 0 l-2 18 l-12 0 Z", DWOOD)
        g += path(f"M46 {hy} q-14 -20 4 -36 q18 -18 2 -40", stroke="#dfe4ee", sw=6, o=.55)
    return g + "</g>"


def anna(x, y, s=1.0, sit=False, **k):
    if sit:
        return sitter(x, y, s, top="#5a3a66", low="#4a2e56", hair=HAIR_A, style="bun", skirt=True, **k)
    return woman(x, y, s, dress="#5a3a66", hair=HAIR_A, style="bun", **k)


def boy(x, y, s=1.0, sit=False, arms="down", eyes="blind", flip=False, shirt="#f4f2ec", seat="stool"):
    """Petrus as a child (pass the size of a grown figure; he is drawn small with a large head)"""
    if sit:
        return sitter(x, y, s, top=shirt, low="#4a5a7a", hair=HAIR_P, eyes=eyes, arms=arms, flip=flip, seat=seat,
                      extra=path("M-5 -152 L-5 -110 M5 -152 L5 -110", stroke="#b0382e", sw=3))
    return man(x, y, s, coat=shirt, legs="#4a5a7a", hair=HAIR_P, eyes=eyes, arms=arms, flip=flip, extra=path("M-5 -154 L-5 -104 M5 -154 L5 -104", stroke="#b0382e", sw=3))


def girl(x, y, s=1.0, sit=False, arms="hold", flip=False, eyes="open", seat="stool"):
    """Evelina: small, fair plait, blue dress and blue eyes"""
    if sit:
        return sitter(x, y, s, top="#5a84b4", low="#44709e", hair=HAIR_E, style="braid", skirt=True, arms=arms, flip=flip, eyes=eyes, eyec="#2a5a9a", seat=seat)
    return woman(x, y, s, dress="#5a84b4", hair=HAIR_E, style="braid", arms=arms, flip=flip, apron="#f4f2ec", eyes=eyes, eyec="#2a5a9a")


def eve(x, y, s=1.0, sit=False, arms="hold", flip=False, eyes="open", dress="#6a94c4", seat="stool"):
    """Evelina grown"""
    if sit:
        return sitter(x, y, s, top=dress, low="#4a74a4", hair=HAIR_E, style="braid", skirt=True, arms=arms, flip=flip, eyes=eyes, eyec="#2a5a9a", seat=seat)
    return woman(x, y, s, dress=dress, hair=HAIR_E, style="braid", arms=arms, flip=flip, eyes=eyes, eyec="#2a5a9a")


def pyotr(x, y, s=1.0, sit=False, arms="down", flip=False, coat="#33405a", eyes="blind", seat="stool"):
    """Pyotr grown: pale, black wavy hair, dark blue coat"""
    waves = path("M-21 -186 q-5 8 -1 15 M21 -186 q5 8 1 15", stroke=HAIR_P, sw=6)
    if sit:
        return sitter(x, y, s, top=coat, low="#26222a", hair=HAIR_P, eyes=eyes, arms=arms, flip=flip, skin="#ecd2ba", extra=waves.replace("-180", "-176"), seat=seat)
    return man(x, y, s, coat=coat, hair=HAIR_P, eyes=eyes, arms=arms, flip=flip, skin="#ecd2ba", extra=waves)


def iokhim(x, y, s=1.0, sit=False, arms="down", flip=False, cap=True, seat="stool"):
    emb = path("M-6 -150 L-6 -100 M6 -150 L6 -100", stroke="#b0382e", sw=4) + path("M-30 -72 L30 -72", stroke="#b0382e", sw=9)
    if sit:
        return sitter(x, y, s, top="#efe8d8", low="#2e4a6a", hair=INK, mous=INK, arms=arms, flip=flip, extra=emb, seat=seat)
    return man(x, y, s, coat="#efe8d8", legs="#2e4a6a", hair=INK, mous=INK, cap="lamb" if cap else None, arms=arms, flip=flip, extra=emb)


def beggar(x, y, s=1.0, sit=False, c="#6a5c4a", old=False, arms="hold", flip=False, staff=True, seat="rock"):
    hc = GREY if old else "#5a4a3a"
    if sit:
        return sitter(x, y, s, top=c, low="#4a4036", hair=hc, eyes="closed", beard=GREY if old else None, arms=arms, flip=flip, seat=seat)
    ex = line(46, -150, 58, 0, DWOOD, 9) if staff else ""
    return man(x, y, s, coat=c, legs="#4a4036", hair=hc, eyes="closed", beard=GREY if old else None, arms=arms, flip=flip, extra=ex + path("M-26 -150 L24 -76", stroke="#3a2c22", sw=7))


def baby(x, y, s=1.0, eyes="closed"):
    e = path("M-9 -2 q4 3 8 0 M3 -2 q4 3 8 0", stroke=INK, sw=2) if eyes == "closed" else circ(-5, -2, 3, INK) + circ(7, -2, 3, INK)
    return f'<g transform="translate({x} {y}) scale({s})">' + path("M-10 6 Q40 -24 76 10 Q50 44 -2 28 Z", WHITE) + circ(0, 0, 22, "#f0cdb4") + e + path("M-3 10 q4 3 8 0", stroke="#9a5a4a", sw=2) + path("M-18 -12 Q0 -34 18 -14", stroke=WHITE, sw=9) + "</g>"


# ------------------------------------------------------------------ large faces and hands for the close pictures
def face(x, y, s, hair, eyes="blind", style="short", cloth="#33405a", skin="#ecd2ba", mous=None, eyec="#5a6a7a", tears=False, mouth="calm", turn=0):
    g = f'<g transform="translate({x} {y}) scale({s}) rotate({turn})">'
    if style == "braid":
        g += path("M-118 -20 Q-136 130 -90 170 L90 170 Q136 130 118 -20 Z", hair) + "".join(ell(108 + k * 6, 150 + k * 60, 36, 44, hair) for k in range(4))
    if style == "long":
        g += path("M-118 -30 Q-140 120 -100 180 L100 180 Q140 120 118 -30 Z", hair)
    if style == "bun":
        g += circ(0, -128, 58, hair)
    g += path("M-190 420 Q-170 190 -50 150 L50 150 Q170 190 190 420 Z", cloth) + rect(-40, 80, 80, 90, skin) + ell(0, 0, 104, 128, skin)
    g += path("M-108 0 Q-124 -138 0 -136 Q124 -138 108 0 Q92 -74 20 -78 Q-60 -56 -108 0 Z", hair)
    for sx in (-42, 42):
        g += path(f"M{sx-28} -34 q28 -14 56 0", stroke="#4a2e22", sw=7)
        if eyes == "closed":
            g += path(f"M{sx-24} -2 q24 18 48 0", stroke=INK, sw=6)
        else:
            big = 1.35 if eyes == "wide" else 1.0
            g += ell(sx, -2, 25, 15 * big, WHITE) + circ(sx, -4, 11, eyec) + circ(sx, -4, 5, INK) + circ(sx + 4, -8, 3, WHITE) + path(f"M{sx-26} -4 q26 {-22*big} 52 0", stroke=INK, sw=4)
        if tears:
            g += path(f"M{sx+8} 18 q10 22 0 28 q-10 -6 0 -28 Z", "#a8d4ee")
    g += path("M2 -2 q-6 38 -16 44 q10 8 24 2", stroke="#b8826a", sw=5)
    if mouth == "calm":
        g += path("M-30 72 q30 14 60 0", stroke="#a85a4e", sw=8)
    elif mouth == "smile":
        g += path("M-36 66 q36 36 72 0", stroke="#a85a4e", sw=9)
    elif mouth == "open":
        g += ell(0, 76, 22, 17, "#6a2e2a")
    else:
        g += path("M-30 82 q30 -18 60 0", stroke="#a85a4e", sw=8)
    if mous:
        g += path("M0 58 q-40 -6 -66 40 M0 58 q40 -6 66 40", stroke=mous, sw=16)
    return g + "</g>"


def hand(x, y, s=1.0, rot=0, skin="#ecd2ba", cuff="#33405a"):
    g = f'<g transform="translate({x} {y}) rotate({rot}) scale({s})">' + rect(-60, 60, 120, 400, cuff, rx=30) + rect(-52, 40, 104, 40, "#f4f2ec", rx=8)
    g += rect(-55, -40, 110, 100, skin, rx=36)
    for k, ln in enumerate((100, 130, 138, 112)):
        g += rect(-55 + k * 28, -40 - ln, 25, ln + 40, skin, rx=12)
    g += f'<g transform="rotate(-38 -50 40)">' + rect(-86, -40, 30, 100, skin, rx=14) + "</g>"
    return g + "</g>"

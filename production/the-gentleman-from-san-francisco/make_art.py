#!/usr/bin/env python3
"""The illustrations of The Gentleman from San Francisco: art/*.svg (1600x900) and the two covers (3000x3000). Flat poster-like pictures of 1915:
the black liner, the gold of the saloons, rain in Naples, the blue of Capri. The death is shown with restraint. Run in this folder."""
import math, os, random

W, H = 1600, 900
INK, CREAM, GOLD, SKIN, NAVY, RED, WHITE = "#12101a", "#efe6d2", "#c79a4a", "#dcb597", "#171c3a", "#a8342c", "#f4f1e8"


def R(s): return random.Random(s)
def op(o): return f'opacity="{o:.2f}"'
def rect(x, y, w, h, f, rx=0, e=""): return f'<rect x="{x:.0f}" y="{y:.0f}" width="{w:.0f}" height="{h:.0f}" rx="{rx}" fill="{f}" {e}/>'
def circ(x, y, r, f, e=""): return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r:.1f}" fill="{f}" {e}/>'
def ell(x, y, rx, ry, f, e=""): return f'<ellipse cx="{x:.1f}" cy="{y:.1f}" rx="{rx:.1f}" ry="{ry:.1f}" fill="{f}" {e}/>'
def path(d, f="none", s=None, w=0, e=""):
    st = f' stroke="{s}" stroke-width="{w:.1f}" stroke-linecap="round" stroke-linejoin="round"' if s else ""
    return f'<path d="{d}" fill="{f}"{st} {e}/>'
def poly(pts, f, e=""): return path("M" + " L".join(f"{x:.0f} {y:.0f}" for x, y in pts) + " Z", f, e=e)
def line(x1, y1, x2, y2, s, w, e=""): return path(f"M{x1:.0f} {y1:.0f} L{x2:.0f} {y2:.0f}", "none", s, w, e)
def g(inner, x=0, y=0, s=1.0, flip=1, e=""): return f'<g transform="translate({x:.0f} {y:.0f}) scale({s*flip:.3f} {s:.3f})" {e}>{inner}</g>'
def rot(inner, a, x, y): return f'<g transform="rotate({a} {x} {y})">{inner}</g>'

_ids = [0]
def _id():
    _ids[0] += 1
    return f"d{_ids[0]}"

def vgrad(x, y, w, h, *cols):
    i = _id()
    st = "".join(f'<stop offset="{k / (len(cols) - 1):.2f}" stop-color="{c}"/>' for k, c in enumerate(cols))
    return f'<defs><linearGradient id="{i}" x1="0" y1="0" x2="0" y2="1">{st}</linearGradient></defs>' + rect(x, y, w, h, f"url(#{i})")

def glow(x, y, r, col="#ffcf7a", o=0.8):
    i = _id()
    return (f'<defs><radialGradient id="{i}"><stop offset="0" stop-color="{col}" stop-opacity="{o}"/><stop offset=".45" stop-color="{col}" stop-opacity="{o*.35:.2f}"/>'
            f'<stop offset="1" stop-color="{col}" stop-opacity="0"/></radialGradient></defs>' + circ(x, y, r, f"url(#{i})"))

def svg(body, w=W, h=H, vignette=True):
    v = ""
    if vignette:
        v = ('<defs><radialGradient id="vig" cx=".5" cy=".48" r=".74"><stop offset=".58" stop-color="#000" stop-opacity="0"/>'
             f'<stop offset="1" stop-color="#05030a" stop-opacity=".5"/></radialGradient></defs><rect width="{w}" height="{h}" fill="url(#vig)"/>')
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}">{body}{v}</svg>'

def snow(seed, n=220, o=.8, w=W, h=H, k=1.0):
    r = R(seed)
    return "".join(circ(r.uniform(0, w), r.uniform(0, h), r.uniform(1.2, 4) * k, "#fff", op(r.uniform(.2, o))) for _ in range(n))

def rain(seed, n=320, col="#cfd9e4", o=.45, slant=-34):
    r = R(seed)
    return "".join(line(x, y, x + slant, y + 90, col, 2.4, op(r.uniform(.12, o))) for x, y in ((r.uniform(0, W + 100), r.uniform(-60, H)) for _ in range(n)))

def waves(y0, y1, cols, seed, amp=26, step=190, foam=None, w=W):
    """Rows of waves from y0 (far) to y1 (near)."""
    r = R(seed)
    out = ""
    for k, c in enumerate(cols):
        y = y0 + (y1 - y0) * k / max(1, len(cols) - 1)
        a, st = amp * (.5 + k / len(cols)), step * (.7 + .6 * k / len(cols))
        x = -r.uniform(0, st) - 100
        d, tops = f"M{x:.0f} {H+300} L{x:.0f} {y:.0f}", []
        while x < w + 100:
            d += f" Q{x+st*.55:.0f} {y-a*1.8:.0f} {x+st:.0f} {y:.0f}"
            tops.append((x + st * .55, y - a * .9))
            x += st
        out += path(d + f" L{x:.0f} {H+300} Z", c)
        if foam:
            out += "".join(path(f"M{tx-a*1.4:.0f} {ty+a*.35:.0f} Q{tx:.0f} {ty-a*.3:.0f} {tx+a*1.6:.0f} {ty+a*.3:.0f}", "none", foam, 3 + k * .8, op(r.uniform(.25, .75))) for tx, ty in tops if r.random() < .75)
    return out

def sea_glints(seed, y0, y1, col="#fff", n=120, o=.55, x0=0, x1=W):
    r = R(seed)
    return "".join(line(x, y, x + r.uniform(14, 80), y, col, r.uniform(2, 4), op(r.uniform(.12, o))) for x, y in ((r.uniform(x0, x1), r.uniform(y0, y1)) for _ in range(n)))

# ---------------------------------------------------------------- the liner
def liner(x, y, s=1.0, lit=True, funnels=4, hull="#0c0d18", up="#d9d4c4", win="#ffd377", smoke=True, flag=True):
    """Side view, bow to the right; (x, y) = waterline amidships; 900 wide at s=1."""
    b = ""
    for i in range(funnels):
        fx = -250 + i * 140
        if smoke:
            b += "".join(circ(fx - 20 - k * 52, -268 - k * 17 - (k % 2) * 12, 24 + k * 9, "#3b3a4c", op(.6 - k * .085)) for k in range(6))
        b += poly([(fx - 34, -150), (fx - 52, -258), (fx + 6, -258), (fx + 30, -150)], "#b8442e") + poly([(fx - 49, -244), (fx - 52, -258), (fx + 6, -258), (fx + 10, -240)], INK)
    b += rect(-330, -132, 640, 40, up, 4) + rect(-300, -168, 560, 38, up, 4)
    b += poly([(-450, -96), (470, -108), (415, 0), (-420, 0)], hull) + rect(-440, -98, 890, 8, GOLD)
    if lit:
        for row, (yy, a, z) in enumerate(((-157, -290, 245), (-119, -320, 300), (-70, -410, 420), (-40, -405, 400))):
            b += "".join(rect(i, yy, 11, 13, win, 3, op(.55 + .45 * ((i * 7 + row) % 5) / 5)) for i in range(a, z, 27))
    else:
        b += "".join(rect(i, -70, 10, 12, "#59607c", 3) for i in range(-410, 420, 34))
    for mx in (-380, 380):
        b += line(mx, -96, mx - 20, -330, "#2a2838", 7)
    b += path("M-400 -330 L360 -330", "none", "#2a2838", 2)
    if flag:
        b += poly([(-400, -330), (-452, -316), (-398, -304)], RED)
    return g(b, x, y, s)

# ---------------------------------------------------------------- people
def head(hy, r=28, hair="#4a3226", style="short", skin=SKIN):
    b = circ(0, hy, r, skin)
    if style == "bald":
        b += path(f"M{-r} {hy-2} Q{-r-3} {hy+16} {-r+9} {hy+18} L{-r+7} {hy-4} Z", "#d8d5cf") + path(f"M{r} {hy-2} Q{r+3} {hy+16} {r-9} {hy+18} L{r-7} {hy-4} Z", "#d8d5cf")
        b += ell(-r * .25, hy - r * .55, r * .3, r * .16, "#fff", op(.45))
    elif style == "up":
        b += path(f"M{-r-3} {hy+4} C{-r-8} {hy-r-14} {r+8} {hy-r-14} {r+3} {hy+4} C{r-8} {hy-r*.7} {-r+8} {hy-r*.7} {-r-3} {hy+4} Z", hair) + circ(0, hy - r - 6, r * .5, hair)
    elif style == "none":
        pass
    else:
        b += path(f"M{-r-1} {hy-2} C{-r} {hy-r-12} {r} {hy-r-12} {r+1} {hy-2} C{r-10} {hy-r*.62} {-r+10} {hy-r*.62} {-r-1} {hy-2} Z", hair)
    return b

def face(hy, moust=None, specs=None, eyes=True):
    b = circ(-10, hy - 3, 3, INK) + circ(10, hy - 3, 3, INK) if eyes else ""
    if moust:
        b += path(f"M-17 {hy+14} Q-8 {hy+5} 0 {hy+10} Q8 {hy+5} 17 {hy+14} Q8 {hy+15} 0 {hy+13} Q-8 {hy+15} -17 {hy+14} Z", moust)
    if specs:
        b += circ(-11, hy - 3, 9, "none", f'stroke="{specs}" stroke-width="3"') + circ(11, hy - 3, 9, "none", f'stroke="{specs}" stroke-width="3"') + line(-2, hy - 3, 2, hy - 3, specs, 3)
    return b

def man(x, y, s=1.0, coat="#1b1a24", trousers=None, flip=1, shirt=True, hair="#3a2a22", style="short", moust=None, specs=None, hat=None, arm=0, long=False, bow=INK):
    """Standing, about 300 high; arm: 0 down, 1 forward, 2 raised."""
    t = trousers or coat
    b = rect(-30, -120, 24, 116, t, 6) + rect(6, -120, 24, 116, t, 6) + ell(-20, -3, 22, 8, "#08070c") + ell(22, -3, 22, 8, "#08070c")
    low = -70 if long else -105
    b += path(f"M-34 -236 C-16 -250 16 -250 34 -236 L46 {low} L-46 {low} Z", coat)
    if shirt:
        b += poly([(-15, -243), (15, -243), (0, -170)], WHITE) + poly([(-12, -232), (0, -226), (12, -232), (12, -218), (0, -224), (-12, -218)], bow)
    b += path("M-32 -230 C-50 -196 -52 -160 -48 -124", "none", coat, 20) + circ(-48, -118, 11, SKIN)
    if arm == 1:
        b += path("M30 -228 L62 -178 L100 -186", "none", coat, 20) + circ(108, -188, 11, SKIN)
    elif arm == 2:
        b += path("M30 -228 L72 -216 L86 -268", "none", coat, 20) + circ(88, -278, 11, SKIN)
    else:
        b += path("M32 -230 C50 -196 52 -160 48 -124", "none", coat, 20) + circ(48, -118, 11, SKIN)
    b += rect(-10, -258, 20, 18, SKIN) + head(-278, 28, hair, style) + face(-278, moust, specs)
    if hat == "bowler":
        b += path("M-28 -296 C-28 -334 28 -334 28 -296 Z", INK) + ell(0, -296, 42, 7, INK)
    elif hat == "cap":
        b += path("M-32 -295 C-34 -326 30 -330 32 -298 L46 -292 L-32 -290 Z", "#4a4436")
    elif hat == "porter":
        b += rect(-28, -324, 56, 28, "#1d2d52", 8) + rect(-30, -300, 60, 7, GOLD) + ell(8, -294, 34, 6, INK)
    elif hat == "straw":
        b += rect(-24, -322, 48, 24, "#d8c07a", 6) + ell(0, -298, 46, 7, "#d8c07a")
    elif hat == "beret":
        b += path("M-34 -294 C-40 -330 30 -334 44 -306 C54 -286 40 -270 30 -276 L26 -296 Z", RED)
    return g(b, x, y, s, flip)

def gent(x, y, s=1.0, flip=1, coat="#14131d", arm=0, hat=None, long=False, **kw):
    """The gentleman from San Francisco: short, strong, bald, with a clipped silver moustache."""
    return man(x, y, s, coat, flip=flip, style="bald", moust="#d8d5cf", arm=arm, hat=hat, long=long, **kw)

def lady(x, y, s=1.0, dress="#5a2e4a", flip=1, hair="#6a4326", wide=1.0, hat=None, arm=0, low=True):
    """Standing, floor-length dress."""
    w = 62 * wide
    b = path(f"M{-24*wide} -228 C-8 -238 8 -238 {24*wide} -228 L{19*wide} -168 C{34*wide} -112 {w} -50 {w+8} 0 L{-w-8} 0 C{-w} -50 {-34*wide} -112 {-19*wide} -168 Z", dress)
    if low:
        b += path("M-17 -232 Q0 -196 17 -232 Z", SKIN)
    b += path(f"M{-22*wide} -222 C{-42*wide} -190 {-46*wide} -160 {-40*wide} -128", "none", SKIN if low else dress, 12)
    if arm:
        b += path(f"M{22*wide} -222 L{54*wide} -180 L{90*wide} -194", "none", SKIN if low else dress, 12)
    else:
        b += path(f"M{22*wide} -222 C{42*wide} -190 {46*wide} -160 {40*wide} -128", "none", SKIN if low else dress, 12)
    b += rect(-8, -246, 16, 18, SKIN) + head(-266, 26, hair, "up") + face(-266)
    if hat:
        b += ell(0, -294, 58, 13, hat) + path("M-30 -296 C-30 -328 30 -328 30 -296 Z", hat) + path("M16 -312 Q60 -350 44 -296", "none", CREAM, 8)
    return g(b, x, y, s, flip)

def waiter(x, y, s=1.0, flip=1, arm=1, chain=False):
    b = man(0, 0, 1.0, "#0f0e16", arm=arm, bow=INK)
    if chain:
        b += path("M-24 -238 Q0 -140 24 -238", "none", GOLD, 6) + circ(0, -188, 12, GOLD)
    return g(b, x, y, s, flip)

# ---------------------------------------------------------------- things and places
def palm(x, y, s=1.0, col="#12352c", trunk="#4a3524"):
    b = path("M0 0 C10 -110 -6 -220 8 -330", "none", trunk, 22)
    for dx, dy in ((-170, 20), (-130, -70), (-40, -110), (60, -110), (150, -60), (180, 30), (-90, 80), (100, 90)):
        b += path(f"M8 -330 Q{8+dx*.55:.0f} {-330+dy-70} {8+dx} {-330+dy} Q{8+dx*.5:.0f} {-330+dy-26} 8 -312 Z", col)
    return g(b, x, y, s)

def vesuvius(x, y, w, h, col, cone=True, smoke=True):
    out = path(f"M{x-w/2} {y} C{x-w*.28} {y-h*.15} {x-w*.12} {y-h*.8} {x-w*.07} {y-h} Q{x} {y-h*.9} {x+w*.07} {y-h*1.02} C{x+w*.14} {y-h*.75} {x+w*.28} {y-h*.2} {x+w/2} {y} Z", col)
    if smoke:
        out += "".join(circ(x + i * 40, y - h - 22 - i * 16, 22 + i * 8, "#eee6e2", op(.7 - i * .11)) for i in range(6))
    return out

def houses(x0, x1, base, seed, hmin=80, hmax=220, cols=("#c98a62", "#d9b07a", "#b96a52", "#e2c9a0"), win="#4a2e2a", lit=0.0, wmin=60, wmax=120):
    r = R(seed)
    out, x = "", x0
    while x < x1:
        w, h = r.uniform(wmin, wmax), r.uniform(hmin, hmax)
        out += rect(x, base - h, w + 1, h, r.choice(cols)) + rect(x - 3, base - h - 8, w + 6, 10, "#6a3c30")
        for wx in range(int(x) + 12, int(x + w) - 14, 30):
            for wy in range(int(base - h) + 18, int(base) - 24, 40):
                out += rect(wx, wy, 13, 22, "#ffcf6a" if r.random() < lit else win, 2)
        x += w
    return out

def pine(x, y, s=1.0, col="#1f4636"):
    return g(path("M0 0 C6 -80 -8 -140 4 -200", "none", "#3a2a22", 16) + ell(4, -222, 120, 42, col) + ell(-40, -240, 66, 30, col) + ell(54, -238, 70, 30, col), x, y, s)

def lamp(x, y, s=1.0, shade="#2f6a4a"):
    return glow(x, y - 90 * s, 230 * s, "#ffd890", .7) + g(rect(-34, -8, 68, 8, GOLD, 3) + rect(-5, -92, 10, 86, GOLD) + path("M-70 -88 C-60 -150 60 -150 70 -88 Z", shade) + rect(-72, -92, 144, 8, "#ffe9b0"), x, y, s)

def chandelier(x, y, s=1.0):
    b = line(0, -140, 0, 0, GOLD, 6) + path("M-120 20 Q0 90 120 20", "none", GOLD, 9) + path("M-70 -6 Q0 40 70 -6", "none", GOLD, 7) + circ(0, 62, 13, GOLD)
    for px, py in ((-120, 20), (-80, 46), (-40, 60), (0, 55), (40, 60), (80, 46), (120, 20), (-70, -6), (70, -6)):
        b += circ(px, py - 14, 8, "#fff3c4") + path(f"M{px} {py} l-5 18 l5 10 l5 -10 Z", "#e8f0ff", e=op(.8))
    return glow(x, y + 20 * s, 300 * s, "#ffe2a0", .65) + g(b, x, y, s)

def table(x, y, s=1.0, flowers=True):
    b = path("M-120 -110 L120 -110 L146 0 Q110 -20 72 0 Q36 -20 0 0 Q-36 -20 -72 0 Q-110 -20 -146 0 Z", WHITE) + ell(0, -110, 122, 18, "#fffdf6")
    b += rect(-78, -168, 14, 54, "#1f4a33", 4) + rect(-75, -184, 8, 20, "#1f4a33") + path("M-34 -150 Q-24 -128 -14 -150 Z", "#dfe8f4") + line(-24, -132, -24, -112, "#dfe8f4", 3)
    b += path("M48 -150 Q58 -128 68 -150 Z", "#c23a4a") + line(58, -132, 58, -112, "#dfe8f4", 3)
    if flowers:
        b += rect(2, -142, 26, 30, "#7a98c8", 6) + "".join(circ(15 + dx, -152 + dy, 10, c) for dx, dy, c in ((-14, 0, "#b9a0e0"), (0, -16, "#e6c0d8"), (14, -2, "#a888d0"), (2, 0, "#f0d8e8"), (-6, -28, "#b9a0e0")))
    return g(b, x, y, s)

def stripes(x, y, w, h, c1, c2, step=70):
    return rect(x, y, w, h, c1) + "".join(rect(i, y, step * .45, h, c2) for i in range(int(x), int(x + w), step))

def tall_window(x, y, w, h, sky=("#0b1030", "#25325a"), frame="#3a2430"):
    return (vgrad(x, y, w, h, *sky) + rect(x, y, w, h, "none", 0, f'stroke="{frame}" stroke-width="18"') + line(x + w / 2, y, x + w / 2, y + h, frame, 9)
            + line(x, y + h * .33, x + w, y + h * .33, frame, 9))

def floor(y, c1, c2):
    return vgrad(0, y, W, H - y, c1, c2) + "".join(line(800 + (x - 800), y, 800 + (x - 800) * 1.8, H, "#000", 3, op(.25)) for x in range(-100, 1800, 120))

def stars(seed, n, x0, x1, y0, y1, col="#cfe0ff"):
    r = R(seed)
    out = ""
    for _ in range(n):
        x, y, s = r.uniform(x0, x1), r.uniform(y0, y1), r.uniform(1.2, 3.4)
        out += circ(x, y, s, col, op(r.uniform(.4, 1)))
        if s > 3:
            out += line(x - 10, y, x + 10, y, col, 1.6, op(.6)) + line(x, y - 10, x, y + 10, col, 1.6, op(.6))
    return out

def donkey(x, y, s=1.0, col="#8a817c", flip=1, saddle=RED):
    b = "".join(line(a, -70, a + d, 0, col, 13) for a, d in ((-46, -6), (-24, 4), (34, -4), (56, 6)))
    b += ell(4, -86, 74, 36, col) + path("M56 -100 L92 -156 L128 -128 L120 -112 L96 -118 L78 -76 Z", col) + path("M90 -150 L82 -200 L100 -162 Z", col) + path("M102 -150 L110 -196 L116 -152 Z", col)
    b += path("M-68 -96 Q-92 -70 -84 -40", "none", col, 8) + circ(106, -138, 4, INK)
    if saddle:
        b += path("M-34 -122 Q4 -140 42 -118 L36 -76 L-30 -80 Z", saddle) + line(-32, -92, 40, -88, GOLD, 5)
    return g(b, x, y, s, flip)

def horse(x, y, s=1.0, col="#6a3f28", flip=1):
    """With the tall plume and bells of a Sicilian harness; head to the right."""
    b = "".join(path(f"M{a} -90 L{a+d} -46 L{a+e} 0", "none", col, 15) for a, d, e in ((-62, -16, -6), (-40, 12, -8), (44, -2, 20), (66, 30, 30)))
    b += ell(4, -112, 92, 42, col) + path("M62 -130 L108 -214 L158 -176 L148 -154 L116 -162 L94 -96 Z", col) + path("M-84 -128 Q-136 -110 -124 -40 Q-106 -80 -76 -104 Z", "#241410")
    b += path("M108 -214 Q80 -170 72 -132", "none", "#241410", 16) + path("M112 -214 L106 -240 L124 -216 Z", col) + circ(132, -190, 4, INK)
    b += path("M120 -214 C108 -280 138 -330 168 -322 C146 -300 136 -262 132 -212 Z", "#e8e0c8") + circ(124, -214, 9, RED)
    b += "".join(circ(a, b_, 9, c) for a, b_, c in ((112, -160, RED), (126, -150, "#2f8a5a"), (142, -152, GOLD), (96, -132, "#2a5fa8"), (-10, -154, RED), (12, -156, GOLD)))
    b += path("M-20 -150 L8 -178 L26 -150 Z", GOLD)
    return g(b, x, y, s, flip)

def luggage(x, y, s=1.0, col="#6a3a22"):
    return g(rect(-70, -86, 140, 86, col, 10) + rect(-70, -56, 140, 9, "#3a2014") + rect(-40, -86, 9, 86, "#3a2014") + rect(31, -86, 9, 86, "#3a2014")
             + path("M-24 -86 C-22 -110 22 -110 24 -86", "none", "#3a2014", 9) + rect(-18, -40, 36, 22, "#d8c9a0", 3), x, y, s)

def bed_iron(x, y, s=1.0, shape=True):
    """An iron bedstead from the side; under the blanket only a long still shape."""
    col = "#7d7a84"
    b = "".join(line(i, -230, i, -80, col, 8) for i in range(0, 91, 30)) + line(0, -240, 0, 0, col, 13) + line(90, -240, 90, 0, col, 13) + path("M0 -240 Q45 -270 90 -240", "none", col, 11)
    b += line(660, -180, 660, 0, col, 13) + rect(12, -100, 650, 40, "#5a5560", 8) + ell(150, -122, 82, 30, "#c9c4b8")
    if shape:
        b += path("M96 -100 C110 -160 160 -190 210 -168 C270 -196 360 -170 440 -156 C520 -150 590 -176 622 -150 C640 -130 650 -110 654 -98 Z", "#77706a")
        b += path("M150 -150 C260 -160 420 -120 610 -140", "none", "#5f5953", 7) + path("M110 -100 C200 -126 340 -108 480 -118", "none", "#5f5953", 6)
    return g(b, x, y, s)

def banana(x, y, s=1.0):
    b = path("M0 0 C-6 -90 8 -160 0 -230", "none", "#4a5a3a", 24)
    for a, l in ((-150, 200), (-110, 240), (-72, 220), (-30, 190), (-178, 160), (4, 150)):
        ex, ey = l * math.cos(math.radians(a)), l * math.sin(math.radians(a))
        b += path(f"M0 -228 Q{ex*.4-ey*.28:.0f} {-228+ey*.5+ex*.28:.0f} {ex:.0f} {-228+ey+40:.0f} Q{ex*.5+ey*.22:.0f} {-228+ey*.55-ex*.2:.0f} 0 -228 Z", "#2c5240")
        b += path(f"M0 -228 Q{ex*.45:.0f} {-228+ey*.6:.0f} {ex:.0f} {-228+ey+40:.0f}", "none", "#5a7a52", 3)
    return g(b, x, y, s)

def car(x, y, s=1.0, col="#1d3a34"):
    b = rect(-190, -130, 220, 92, col, 12) + poly([(30, -92), (150, -88), (182, -40), (30, -40)], col) + rect(-206, -150, 252, 18, INK, 8) + line(-180, -134, -184, -118, INK, 10) + line(22, -134, 22, -88, INK, 10)
    b += rect(-164, -122, 74, 50, "#cfe0ea", 6) + rect(-76, -122, 80, 50, "#cfe0ea", 6) + path("M-220 -50 Q-140 -110 -70 -40 L90 -40 Q140 -100 210 -34", "none", INK, 14) + circ(180, -78, 14, GOLD)
    for wx in (-142, 138):
        b += circ(wx, -34, 40, INK) + circ(wx, -34, 24, "none", f'stroke="{GOLD}" stroke-width="5"') + circ(wx, -34, 7, GOLD)
    return g(b, x, y, s)

def little_steamer(x, y, s=1.0, hull="#16151f", ang=0):
    b = (path("M-190 -52 L200 -66 L160 6 L-168 6 Z", hull) + rect(-180, -56, 372, 8, RED) + rect(-110, -104, 190, 52, CREAM, 6) + "".join(rect(i, -90, 20, 22, "#52607e", 4) for i in range(-94, 60, 38))
         + rect(-30, -190, 42, 88, INK, 4) + rect(-30, -170, 42, 18, RED) + "".join(circ(-40 - k * 40, -206 - k * 18, 18 + k * 7, "#b9bcc6", op(.7 - k * .12)) for k in range(5))
         + line(120, -64, 120, -200, "#2a2430", 6) + line(-150, -56, -150, -150, "#2a2430", 6))
    return g(f'<g transform="rotate({ang})">{b}</g>', x, y, s)

def mirror(x, y, w, h, inner="", frame=GOLD):
    i = _id()
    return (f'<clipPath id="{i}"><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{w*.45:.0f}"/></clipPath>' + rect(x - 14, y - 14, w + 28, h + 28, frame, int(w * .47))
            + f'<g clip-path="url(#{i})">' + vgrad(x, y, w, h, "#9fb2bd", "#5d6f80") + inner + poly([(x, y + h * .5), (x + w * .7, y), (x + w, y), (x, y + h * .8)], "#fff", op(.14)) + "</g>")


# ---------------------------------------------------------------- the pictures
def p01():
    """The family on the quay under the great ship."""
    b = vgrad(0, 0, W, H, "#4c586e", "#8b93a0", "#c9bfae") + circ(1330, 170, 56, "#f2ead2", op(.55))
    b += liner(900, 650, 1.42, True, 4, flag=True) + rect(0, 640, W, 70, "#3b4a60") + sea_glints(3, 650, 700, "#dfe6ee", 60)
    b += rect(0, 700, W, 200, "#4a4048") + rect(0, 696, W, 16, "#6a5c60") + "".join(line(x, 712, x - 90, H, "#2c262e", 4, op(.7)) for x in range(80, 1800, 170))
    b += poly([(1040, 560), (1110, 556), (900, 720), (810, 720)], "#7a5a3a") + line(1040, 520, 810, 680, "#2a2020", 6)
    b += luggage(170, 868, 1.2) + luggage(185, 766, .85, "#3a4a5a") + luggage(1300, 870, 1.3, "#4a2a30")
    b += gent(520, 866, 1.22, coat="#26232e", long=True, hat="bowler", arm=1) + lady(380, 864, 1.24, "#4a2c40", wide=1.4, hat="#2a1a26", low=False) + lady(700, 866, 1.2, "#2e5a66", hat="#1d3640", low=False)
    b += man(1120, 868, .98, "#1d2d52", hat="porter", shirt=False, flip=-1, arm=1) + luggage(1010, 690, .55)
    return b + snow(4, 90, .55)

def p03():
    """The itinerary: a map, postcards, tickets."""
    b = rect(0, 0, W, H, "#3a2318") + "".join(line(0, y, W, y + 14, "#2e1a12", 5, op(.8)) for y in range(40, 900, 78))
    b += rot(rect(170, 90, 1260, 720, "#e6d6ae", 6), -1.5, 800, 450)
    b += rect(240, 130, 1130, 640, "#b9d0c6", 4)
    b += path("M240 130 L1370 130 L1370 330 L1230 340 L1150 420 L1060 400 L1010 330 L930 300 L900 340 L960 420 L1050 500 L1100 560 L1170 575 L1190 620 L1140 610 L1120 660 L1085 640 L1080 590 L1000 560 L920 490 L850 410 L800 330 L720 300 L660 350 L560 330 L500 370 L470 450 L420 520 L330 540 L300 500 L240 520 Z", "#d6c08c", "#8a6a44", 5)
    b += path("M1040 668 L1130 662 L1085 712 Z", "#d6c08c", "#8a6a44", 5) + ell(790, 470, 24, 52, "#d6c08c", 'stroke="#8a6a44" stroke-width="5"') + ell(795, 560, 26, 34, "#d6c08c", 'stroke="#8a6a44" stroke-width="5"')
    b += path("M240 700 C420 660 560 720 760 700 C900 690 980 760 1100 740 C1200 726 1300 700 1370 710 L1370 770 L240 770 Z", "#d6c08c", "#8a6a44", 5)
    b += path("M300 570 Q520 680 760 640 Q940 620 1080 540 Q1190 520 1200 640 Q1230 690 1330 700", "none", RED, 8, 'stroke-dasharray="4 22"')
    for x, y in ((300, 570), (760, 640), (1080, 540), (990, 452), (900, 380), (620, 330), (1200, 640), (1330, 700)):
        b += circ(x, y, 14, RED) + circ(x, y, 5, CREAM)
    def card(x, y, a, inner, sky):
        return f'<g transform="translate({x} {y}) rotate({a})">' + rect(-150, -105, 300, 210, WHITE, 6) + vgrad(-136, -91, 272, 182, *sky) + inner + "</g>"
    b += card(1230, 270, 7, vesuvius(-20, 91, 270, 110, "#6a4a66") + rect(-136, 50, 272, 41, "#3f78a8"), ("#8ec6e0", "#f6d9b0"))
    b += card(360, 190, -9, ell(0, 10, 80, 80, "#7a2430") + ell(0, 10, 60, 60, "#d9b25a") + "".join(line(0, 10, 76 * math.cos(i * .524), 10 + 76 * math.sin(i * .524), CREAM, 4) for i in range(12)) + circ(0, 10, 18, "#7a2430"), ("#1f5a44", "#0f3a2c"))
    b += card(720, 160, 3, "".join(g(path("M0 0 Q24 -30 52 -18 Q30 -10 26 6 Q40 20 62 22 Q30 40 8 18 Z", WHITE), x, y, s) for x, y, s in ((-90, -30, 1.1), (20, -60, .8), (40, 10, 1.3), (-60, 30, .7))) + rect(-136, 66, 272, 25, "#3a8a5a"), ("#6ea8d8", "#bcdcec"))
    b += card(1210, 700, -6, poly([(-100, 91), (-100, -20), (-60, -70), (-20, -20), (-20, 91)], "#8a5a3a") + rect(20, 0, 100, 91, "#a8744a") + path("M20 0 Q70 -60 120 0 Z", "#b4563a"), ("#e8a26a", "#f6d9a0"))
    for x, y, a, c in ((390, 720, 8, "#b8442e"), (450, 770, -5, "#2f5a7a")):
        b += f'<g transform="translate({x} {y}) rotate({a})">' + rect(-150, -50, 300, 100, c, 8) + rect(-134, -36, 268, 72, "none", 4, f'stroke="{CREAM}" stroke-width="3"') + "".join(line(-110, i, 90, i, CREAM, 5) for i in (-14, 6, 22)) + "</g>"
    b += circ(960, 250, 92, "#8a6a30") + circ(960, 250, 76, CREAM) + poly([(960, 180), (976, 250), (944, 250)], RED) + poly([(960, 320), (976, 250), (944, 250)], NAVY) + circ(960, 250, 8, GOLD)
    b += path("M1340 400 L1460 760", "none", "#1a1214", 26) + path("M1340 400 L1322 346", "none", GOLD, 12) + rect(1440, 740, 34, 60, GOLD, 6)
    return b

def p04():
    """Morning on the promenade deck: cane chairs, rugs, the grey-green ocean."""
    b = vgrad(0, 0, W, 460, "#8d99a8", "#c4c9cb") + "".join(ell(x, y, rx, 34, "#aab2bc", op(.8)) for x, y, rx in ((260, 110, 260), (900, 180, 340), (1400, 90, 240)))
    b += rect(0, 420, W, 300, "#4a6a66") + waves(450, 640, ["#4f716c", "#446460", "#3b5a57"], 41, 24, 220, "#dfe8e4")
    b += rect(0, 0, W, 64, "#d9d4c4") + rect(0, 60, W, 12, "#8a7a5a") + "".join(rect(x, 60, 22, 640, "#e6e1d2") for x in (60, 780, 1520))
    b += floor(690, "#9a7650", "#6a4c34") + rect(0, 560, W, 14, "#6a4a30") + "".join(line(x, 570, x, 700, "#e6e1d2", 8) for x in range(30, 1600, 70))
    for i, (x, c, hair, st) in enumerate(((250, "#7a2e3a", "#6a4326", "up"), (700, "#2e4a6a", "#d8d5cf", "bald"), (1150, "#3a5a40", "#c99a50", "up"))):
        m = path("M-170 -60 L110 -60 L190 -220 L230 -206 L150 -40 L-170 -34 Z", "#c9a468") + "".join(line(a, -40, a - 20, 40, "#8a6a40", 11) for a in (-130, 90)) + line(130, -40, 175, 40, "#8a6a40", 11)
        m += g(head(0, 34, hair, st) + (face(0, "#d8d5cf") if st == "bald" else face(0)), 160, -204, 1)
        m += path("M-180 -66 C-140 -130 -60 -110 0 -120 C60 -170 110 -176 160 -166 L130 -70 L110 -52 L-180 -48 Z", c)
        m += "".join(line(a, -62, a + 40, -126, CREAM, 4, op(.45)) for a in range(-150, 70, 36))
        b += g(m, x, 790, 1.1)
    b += man(1440, 860, 1.12, "#14131d", arm=1, flip=-1) + ell(1305, 650, 62, 11, "#c9ced6") + "".join(rect(x, 622, 24, 24, WHITE, 6) for x in (1270, 1315))
    return b

def p05():
    """The Atlantis at night, all her tiers lit, in a winter storm."""
    b = vgrad(0, 0, W, H, "#05071a", "#141c40", "#2c3a5e") + "".join(ell(x, y, rx, 46, "#1b2448", op(.9)) for x, y, rx in ((200, 150, 340), (800, 80, 420), (1360, 200, 360)))
    b += waves(590, 660, ["#101a36", "#142040"], 51, 30, 260, "#8fa0c0")
    b += glow(830, 560, 620, "#ffbf60", .3) + liner(830, 660, 1.45)
    b += waves(690, 900, ["#0d1630", "#0a1228", "#070d20"], 52, 50, 330, "#c9d6ee")
    r = R(53)
    b += "".join(line(x, y, x + r.uniform(8, 60), y, "#ffcf70", 5, op(r.uniform(.25, .7))) for x, y in ((r.uniform(300, 1350), r.uniform(690, 850)) for _ in range(80)))
    return b + snow(54, 300, .85)

def p06():
    """The dining saloon."""
    b = vgrad(0, 0, W, H, "#4a1d2c", "#7a3a34", "#3a1820")
    for x in (60, 440, 1000, 1380):
        b += rect(x, 90, 160, 500, "#d9b878", 80) + tall_window(x + 24, 150, 112, 360, ("#080c24", "#1c2950"), "#c79a4a")
    b += rect(560, 330, 480, 260, "#2a1018", 12)
    for i, x in enumerate(range(620, 1010, 120)):
        b += man(x, 590, .66, RED, "#14131d", shirt=False, arm=1) + ell(x + 66, 470, 24, 34, "#a86a30") + line(x + 66, 440, x + 66, 380, "#6a3a1a", 9)
    b += rect(540, 560, 520, 34, GOLD, 6) + rect(0, 70, W, 26, GOLD) + rect(0, 590, W, 16, GOLD)
    b += chandelier(300, 130, .9) + chandelier(800, 120, 1.15) + chandelier(1300, 130, .9)
    b += floor(606, "#5a2430", "#2a0e16")
    b += lady(500, 760, .8, "#2f6a74") + man(250, 760, .82) + table(375, 770, .8) + waiter(1130, 760, .86, -1, 2) + ell(1055, 522, 52, 12, "#dfe3ea") + path("M1030 516 Q1056 478 1082 516 Z", "#c9ced6")
    b += lady(1220, 880, 1.2, "#5a2e55", wide=1.45) + gent(840, 878, 1.18, flip=-1, arm=1) + lady(640, 880, 1.18, "#c8b0d0", hair="#8a5a2a", arm=1) + table(1015, 890, 1.2)
    return b + table(160, 905, 1.1, False)

def p07():
    """Below the waterline: furnaces and stokers."""
    b = rect(0, 0, W, H, "#140a0c")
    b += "".join(path(f"M0 {y} L1600 {y+30}", "none", "#2a1a1c", 34) + "".join(circ(x, y + x * 30 / 1600, 7, "#4a3436") for x in range(40, 1600, 90)) for y in (50, 150))
    for x in (120, 590, 1060):
        b += rect(x, 200, 420, 520, "#2a1c20", 200) + rect(x + 36, 236, 348, 500, "#35252a", 170)
        b += "".join(circ(x + 210 + 160 * math.cos(a), 410 + 160 * math.sin(a), 9, "#6a4a48") for a in (i * math.pi / 8 for i in range(8, 17)))
        b += glow(x + 210, 560, 330, "#ff6a1a", .85) + path(f"M{x+90} 650 L{x+90} 540 Q{x+210} 430 {x+330} 540 L{x+330} 650 Z", "#ffb02a")
        b += path(f"M{x+110} 650 Q{x+130} 560 {x+160} 610 Q{x+185} 500 {x+215} 600 Q{x+255} 520 {x+270} 612 Q{x+300} 570 {x+310} 650 Z", "#fff0a0")
        b += rect(x + 70, 648, 280, 18, INK)
    b += floor(720, "#3a1a14", "#0e0606")
    def stoker(x, y, s, f):
        m = path("M-60 0 L-34 -110 L10 -112 L40 0", "none", "#1a0c0c", 36) + path("M-44 -100 C-40 -190 10 -240 60 -224 L26 -96 Z", "#b0502e") + circ(80, -246, 30, "#b0502e")
        m += path("M54 -270 C80 -296 110 -272 108 -256 Z", "#1a0c0c") + path("M40 -204 L96 -144 L160 -150", "none", "#b0502e", 24) + path("M10 -190 L40 -120 L100 -128", "none", "#9a4426", 24)
        m += line(40, -118, 240, -170, "#4a3020", 14) + path("M232 -190 L300 -196 L296 -156 L240 -148 Z", "#3a3a42") + circ(258, -202, 17, "#0e0a0a") + circ(284, -204, 14, "#0e0a0a")
        return g(m, x, y, s, f)
    b += stoker(330, 880, 1.2, 1) + stoker(1290, 875, 1.12, -1) + stoker(800, 830, .85, 1)
    r = R(71)
    b += path("M640 900 C700 790 780 840 820 900 Z", "#0e0a0a") + path("M1420 900 C1500 790 1580 840 1620 900 Z", "#0e0a0a")
    return b + "".join(circ(r.uniform(0, W), r.uniform(300, 760), r.uniform(2, 5), "#ffc040", op(r.uniform(.3, .9))) for _ in range(90))

def p08():
    """The ballroom; the hired pair in the middle, the captain alone knows."""
    b = vgrad(0, 0, W, H, "#1c1a40", "#4a2c58", "#6a3a50")
    b += "".join(rect(x, 100, 190, 480, "#d9b878", 95) + rect(x + 18, 120, 154, 460, "#7a4a6a", 77) for x in (80, 400, 1010, 1330))
    b += rect(0, 580, W, 14, GOLD) + chandelier(800, 130, 1.4) + chandelier(240, 140, .75) + chandelier(1360, 140, .75)
    b += floor(594, "#8a5a38", "#3a2018") + ell(800, 800, 430, 90, "#ffd890", op(.18))
    for x, y, s, c in ((250, 700, .78, "#2f6a74"), (1330, 700, .78, "#7a2e4a"), (520, 668, .66, "#8a7ab0"), (1090, 668, .66, "#c8a050")):
        b += man(x, y, s, arm=1) + lady(x + 112 * s, y, s, c, flip=-1, arm=1)
    b += man(730, 878, 1.5, "#0c0b14", arm=1, hair="#07060a") + lady(895, 880, 1.46, "#e8dcea", flip=-1, hair="#3a2418", arm=1)
    r = R(81)
    b += "".join(g(ell(0, 0, 10, 8, CREAM) + path("M9 0 L9 -38 q15 4 15 20", "none", CREAM, 4), r.uniform(80, 1520), r.uniform(200, 460), 1, e=op(r.uniform(.3, .7))) for _ in range(16))
    return b

def p09():
    """Off Naples: the daughter and the little prince at the rail; her father looks at the famous beauty."""
    b = vgrad(0, 0, W, 520, "#5aa0d8", "#a8d4ec", "#f4e2c4") + vesuvius(1130, 500, 700, 270, "#7a78a8")
    b += houses(780, 1560, 505, 91, 22, 66, ("#f4efe2", "#e8dcc8", "#f0d8c0"), "#a89a90", wmin=22, wmax=48) + path("M0 505 Q140 430 330 505 Z", "#8a86b4")
    b += vgrad(0, 500, W, 240, "#2a86a8", "#12586a") + waves(540, 640, ["#2480a0", "#1c6a8a"], 92, 16, 150, "#e8f6f8") + sea_glints(93, 512, 640)
    b += rect(0, 700, W, 200, "#a8825a") + "".join(line(x, 700, 800 + (x - 800) * 1.7, H, "#7a5a3c", 4) for x in range(-100, 1800, 110))
    b += rect(0, 590, W, 18, "#7a4a2a") + "".join(line(x, 600, x, 712, WHITE, 9) for x in range(40, 1600, 84)) + line(0, 656, W, 656, WHITE, 6)
    b += man(1010, 868, .96, "#3a3a44", hat="bowler", hair=INK, moust="#2a2220", specs=GOLD, arm=2, long=True, flip=-1)
    b += lady(830, 870, 1.18, "#e8e2d4", hair="#8a5a2a", hat="#c98a9a", low=False)
    b += gent(250, 874, 1.2, coat="#4a4650", hat="cap", arm=0, long=True) + rect(212, 856, 36, 18, "#9a948a", 5) + rect(254, 856, 36, 18, "#9a948a", 5)
    b += lady(480, 870, 1.32, "#8a2e4a", hair="#e8c060", hat="#3a1a30", arm=1, low=False)
    b += ell(600, 636, 28, 17, "#c9b4a0") + circ(626, 618, 15, "#c9b4a0") + poly([(618, 608), (620, 588), (632, 606)], "#c9b4a0") + line(588, 648, 586, 668, "#c9b4a0", 6) + line(614, 648, 616, 668, "#c9b4a0", 6) + path("M600 640 Q570 670 598 622", "none", "#d9dde4", 3)
    return b

def p10():
    """Landing at Naples: porters, boys with postcards, the hotel motor car."""
    b = vgrad(0, 0, W, 560, "#7ab2d8", "#e8d4b8") + vesuvius(380, 520, 640, 250, "#8a82ac")
    b += liner(1240, 610, 1.05, False, 3, smoke=False)
    b += houses(0, 800, 600, 101, 90, 240) + rect(0, 590, W, 40, "#2a7090")
    b += rect(0, 620, W, 280, "#b8a088") + "".join(line(0, y, W, y, "#9a8470", 3) for y in range(660, 900, 52)) + "".join(line(x, y, x - 14, y + 52, "#9a8470", 3) for y in range(660, 900, 52) for x in range(60 + (y % 104), 1700, 130))
    b += car(1270, 800, 1.5)
    b += gent(900, 868, 1.2, coat="#26232e", hat="bowler", long=True, arm=1)
    b += man(640, 840, 1.05, "#1d2d52", hat="porter", shirt=False, arm=2) + man(480, 880, 1.12, "#24344a", hat="porter", shirt=False, arm=1)
    for x, y, s, c in ((110, 880, .92, "#8a5a3a"), (280, 870, .72, "#6a7a4a"), (700, 892, .66, "#a8603a")):
        b += man(x, y, s, c, "#3a2c28", shirt=False, hat="cap", arm=2) + "".join(rot(rect(x + 62 * s + i * 16, y - 318 * s, 46 * s, 62 * s, cc, 3), -20 + i * 18, x + 80 * s, y - 280 * s) for i, cc in enumerate(("#5aa0d8", "#e8a24a", "#c8505a")))
    return b + luggage(1010, 700, .6) + luggage(1520, 892, 1.0, "#4a2a30")

def p11():
    """Naples in the morning from the high balcony."""
    b = vgrad(0, 0, W, 520, "#f0b8a8", "#f8dcb4", "#cfe4ec") + circ(250, 220, 60, "#fff2c8") + glow(250, 220, 300, "#fff0c0", .7)
    b += vesuvius(1000, 500, 780, 300, "#8a7aa8") + "".join(ell(x, 492, 220, 30, "#f4e8e4", op(.8)) for x in (720, 1000, 1280))
    b += vgrad(0, 500, W, 200, "#b8d0d8", "#4a8aa8") + sea_glints(111, 508, 690, "#fff", 180, .8) + path("M120 520 Q190 478 250 496 Q300 470 380 520 Z", "#8a86a8")
    b += rect(0, 668, W, 110, "#d9bc94") + rect(0, 662, W, 12, "#a8845c")
    b += "".join(donkey(x, 748, .34, saddle=None) + rect(x - 56, 718, 36, 18, "#a83c30") + circ(x - 38, 744, 12, "#3a2418") for x in (300, 520))
    for i, x in enumerate(range(900, 1180, 42)):
        b += rect(x, 700, 18, 28, "#2a3a6a") + circ(x + 9, 692, 9, SKIN) + rect(x - 1, 678, 20, 10, "#8a2e2a") + line(x + 5, 728, x - 2 + (i % 2) * 14, 750, INK, 6) + line(x + 13, 728, x + 18 - (i % 2) * 14, 750, INK, 6)
    b += rect(0, 770, W, 130, "#8a6a60")
    b += rect(0, 640, W, 22, "#2a2420", 6) + "".join(path(f"M{x} 662 C{x+30} 720 {x-30} 780 {x} 850", "none", "#2a2420", 9) for x in range(30, 1600, 66)) + rect(0, 846, W, 54, "#c9a888")
    b += poly([(0, 0), (150, 0), (120, 900), (0, 900)], "#c9876a") + stripes(1420, 0, 180, 130, CREAM, "#3a7a6a", 60) + poly([(1480, 130), (1600, 130), (1600, 900), (1470, 900)], "#e8dcc4", op(.95))
    b += lady(1230, 872, 1.35, "#e8d8e4", hair="#8a5a2a", low=False) + gent(300, 868, 1.2, coat="#5a2a30", arm=1)
    return b

def p12():
    """A cold church: the leather curtain, seven little flames, one old woman."""
    b = rect(0, 0, W, H, "#2a2830")
    for x, s in ((250, 1.0), (1350, 1.0), (520, .6), (1080, .6)):
        b += rect(x - 55 * s, 450 - 450 * s, 110 * s, 900 * s - (0 if s == 1 else 60), "#47424c") + rect(x - 80 * s, 450 - 400 * s, 160 * s, 24 * s, "#5a5460")
    b += path("M560 700 L560 300 C560 60 1040 60 1040 300 L1040 700 Z", "#1a1822")
    b += glow(800, 430, 330, "#ffb860", .6) + rect(650, 520, 300, 120, "#7a2a30") + path("M650 520 L950 520 L950 548 " + " ".join(f"q-15 26 -30 0" for _ in range(10)) + " Z", CREAM)
    b += rect(794, 420, 12, 100, GOLD) + "".join(path(f"M800 480 C{800-i*34} 480 {800-i*34} 440 {800-i*34} 420", "none", GOLD, 8) for i in (-3, -2, -1, 1, 2, 3))
    b += "".join(path(f"M{800+i*34} 418 q-8 -14 0 -34 q8 20 0 34 Z", "#ffe08a") + glow(800 + i * 34, 400, 28, "#ffe08a", .9) for i in range(-3, 4))
    b += rect(670, 130, 260, 190, GOLD, 8) + rect(686, 146, 228, 158, "#241a24") + line(800, 160, 800, 290, "#6a4a30", 12) + line(752, 186, 848, 186, "#6a4a30", 12) + path("M796 190 L784 258 L816 270 L806 192 Z", "#d9c4b0") + path("M730 290 Q752 220 786 262 L790 292 Z", "#2a4a7a") + path("M820 290 Q848 230 872 292 Z", "#7a2a30")
    b += floor(690, "#4a4450", "#201e28") + "".join(poly([(x, 760), (x + 150, 760), (x + 170, 830), (x - 10, 830)], "#3a343e") for x in (300, 1000))
    for y, s in ((760, .8), (880, 1.1)):
        for x in (60, 1040):
            b += rect(x, y - 90 * s, 520, 22 * s, "#3a241c", 4) + rect(x, y - 64 * s, 520, 64 * s, "#2a1812", 4)
    b += g(path("M-60 0 C-66 -90 -30 -150 10 -140 C40 -130 56 -90 50 0 Z", "#0e0c12") + circ(20, -158, 30, "#0e0c12"), 400, 700, 1.0)
    b += path("M1450 0 L1600 0 L1600 900 L1380 900 C1450 640 1400 300 1450 0 Z", "#4a2a1c") + "".join(path(f"M{x} 0 C{x-60} 320 {x+10} 600 {x-70} 900", "none", "#2e180e", 12) for x in (1490, 1545))
    b += lady(1240, 880, 1.15, "#14121a", hair="#07060a", low=False) + gent(1090, 878, 1.1, coat="#14121a", long=True, flip=-1)
    return b

def p13():
    """Rain in Naples: tin palms, a fat cabman in a flapping cape."""
    b = vgrad(0, 0, W, H, "#4a525e", "#7c8690") + houses(0, 1600, 600, 131, 200, 460, ("#6a6460", "#74685e", "#5e5a5c", "#7a7064"), "#33323a", .03, 90, 170)
    b += rect(0, 600, W, 300, "#3f444c") + "".join(line(x, y, x + 90, y, "#aab4c0", 5, op(.35)) for x, y in ((r, 640 + (r * 13) % 250) for r in range(20, 1520, 57)))
    b += palm(160, 720, 1.25, "#586a68", "#43403e") + palm(1470, 700, 1.05, "#586a68", "#43403e")
    b += horse(960, 790, 1.1, "#4a3a34")
    b += rect(440, 640, 300, 90, "#1a1a20", 20) + circ(500, 760, 70, "none", 'stroke="#101014" stroke-width="16"') + circ(690, 770, 56, "none", 'stroke="#101014" stroke-width="14"') + line(740, 690, 900, 690, "#101014", 12)
    b += path("M430 650 C400 520 470 480 540 520 L560 640 Z", "#14141a")
    b += path("M600 660 C580 560 610 480 660 480 C710 480 730 560 730 660 Z", "#22262e") + path("M610 520 C520 500 440 430 360 440 C440 480 480 560 620 620 Z", "#2c3038") + circ(662, 446, 38, "#b08a78") + rect(626, 388, 74, 34, INK, 8) + ell(664, 420, 58, 8, INK)
    b += path("M668 462 L720 468", "none", "#d9c9a0", 9) + circ(724, 468, 6, "#ff8a3a") + path("M700 560 Q840 360 1010 520", "none", "#2a1a14", 5)
    b += lady(1250, 868, 1.05, "#2a2630", hair="#0e0b10", low=False, wide=1.2)
    b += g(man(0, 0, 1.0, "#3a3630", shirt=False, arm=1) + line(100, -180, 170, 0, "#6a5030", 9) + path("M150 -6 L206 6 L196 24 L140 8 Z", "#8a7040"), 230, 878, 1.1)
    return b + rain(132, 430)

def p14():
    """The little steamer to Capri in the gale."""
    b = vgrad(0, 0, W, H, "#3a4250", "#6e7884", "#8d949a") + "".join(ell(x, y, rx, 60, "#48505e", op(.85)) for x, y, rx in ((240, 90, 380), (1000, 40, 480), (1450, 210, 320)))
    b += poly([(1150, 480), (1230, 370), (1310, 400), (1400, 330), (1600, 420), (1600, 500), (1150, 500)], "#56606a", op(.75))
    b += waves(450, 600, ["#4c6068", "#40545c", "#374a52"], 141, 46, 280, "#c4d2d4")
    b += little_steamer(760, 640, 1.8, ang=-13)
    b += waves(690, 880, ["#2c4048", "#223440", "#162630"], 142, 80, 420, "#e8f0f0")
    return b + rain(143, 360, o=.55, slant=-70)

def p15():
    """Capri at dusk, bored through with little red lights; golden serpents on the black water."""
    b = vgrad(0, 0, W, 640, "#101236", "#34305e", "#7a4a6a") + stars(151, 80, 0, 1600, 0, 300)
    isle = "M170 640 C230 560 300 540 360 430 C420 300 480 340 540 300 C600 260 640 380 720 400 C800 420 860 300 960 200 C1020 140 1090 170 1130 240 C1190 340 1300 330 1380 470 C1420 540 1480 590 1520 640 Z"
    b += path(isle, "#0b0a18")
    r = R(152)
    b += "".join(circ(x, y, 12, "#ff4a2a", op(.3)) + circ(x, y, 4.5, "#ffb060") for x, y in ((r.uniform(300, 1420), r.uniform(574, 634)) for _ in range(46)))
    b += "".join(circ(x, y, 3.5, "#ffcf80") for x, y in ((r.uniform(660, 880), r.uniform(430, 560)) for _ in range(34)))
    b += line(700, 626, 790, 440, "#4a4466", 5) + rect(738, 508, 34, 22, "#ffe3a0", 4)
    b += vgrad(0, 640, W, 260, "#1c1a3a", "#05050e")
    for x in (420, 610, 790, 960, 1180, 1340):
        y, d = 646.0, f"M{x} 646"
        for k in range(1, int(r.uniform(6, 11))):
            dy = r.uniform(16, 30)
            d += f" Q{x + (1 if k % 2 else -1) * r.uniform(12, 20 + k * 5):.0f} {y+dy/2:.0f} {x + r.uniform(-6, 6):.0f} {y+dy:.0f}"
            y += dy
        b += path(d, "none", "#e8b040", r.uniform(7, 12), op(.8)) + circ(x, 640, 8, "#fff0b0")
    b += little_steamer(240, 760, .8) + g(path("M-90 -20 L90 -24 L62 10 L-66 10 Z", INK) + man(-30, -6, .3, INK, shirt=False) + man(30, -8, .3, INK, shirt=False, arm=2), 1250, 840, 1.4)
    return b

def p16():
    """The little square like an opera set: the electric globe, porters with trunks on their heads, the arch."""
    b = vgrad(0, 0, W, H, "#080a24", "#1c2250") + stars(161, 90, 0, 1600, 0, 300)
    b += rect(0, 260, 560, 480, "#8a7a72") + rect(1040, 230, 560, 510, "#968478") + rect(540, 340, 520, 400, "#7a6a68")
    b += "".join(rect(x, y, 46, 72, "#ffcf70" if (x + y) % 3 == 0 else "#2a2438", 22) for x in (60, 200, 340, 1160, 1300, 1450) for y in (330, 460))
    b += path("M660 740 L660 540 C660 400 940 400 940 540 L940 740 Z", "#1a1228") + glow(800, 640, 220, "#ffd080", .9) + rect(750, 620, 100, 120, "#ffe4a8", 40) + line(800, 620, 800, 740, "#8a5a30", 6)
    b += palm(500, 380, .55, "#0e2a26") + rect(420, 372, 160, 12, "#5a4a4a")
    b += floor(740, "#6a5a60", "#2a2230")
    b += path("M300 0 Q420 140 800 170 Q1180 140 1300 0", "none", "#20202c", 4) + line(800, 168, 800, 220, "#20202c", 5) + glow(800, 250, 430, "#e8f0ff", .55) + circ(800, 250, 34, "#fdfdf2")
    for x, y, s, c in ((250, 872, 1.12, "#6a2e38"), (1330, 868, 1.1, "#2e4a5a"), (1120, 800, .8, "#5a4a2a")):
        b += lady(x, y, s, c, hair="#14100e", low=False, wide=1.1) + luggage(x, y - 288 * s, s * 1.15) + line(x + 26 * s, y - 220 * s, x + 56 * s, y - 296 * s, SKIN, 12 * s)
    b += gent(720, 862, 1.1, coat="#26232e", hat="bowler", long=True) + lady(590, 852, 1.06, "#3a2438", wide=1.4, hat="#1a1018", low=False) + lady(860, 850, 1.04, "#2e5a66", hat="#14282e", low=False)
    for x, y, s, a in ((470, 880, .6, 0), (990, 884, .56, 180)):
        b += rot(man(x, y, s, "#7a5a3a", "#2a2030", shirt=False, hat="cap", arm=2), a, x, y - 150 * s)
    return b

def p17():
    """The mirror-smooth proprietor bows; the guest stops short."""
    b = vgrad(0, 0, W, H, "#1f4a44", "#2c6258") + "".join(rect(x, 60, 8, 620, GOLD, 3, op(.55)) for x in range(80, 1600, 190)) + rect(0, 620, W, 80, "#143430")
    b += mirror(660, 110, 280, 480, man(820, 600, 1.15, "#14131d", hair="#07060a", arm=0))
    b += palm(170, 760, .95, "#2e7a52") + rect(110, 720, 120, 100, "#a8542e", 18) + palm(1440, 760, .95, "#2e7a52") + rect(1380, 720, 120, 100, "#a8542e", 18)
    b += floor(700, "#7a2a2a", "#3a1014") + chandelier(300, 110, .7) + chandelier(1300, 110, .7)
    m = rect(-28, -130, 24, 126, "#2a2a34", 6) + rect(8, -130, 24, 126, "#2a2a34", 6) + ell(-18, -3, 24, 8, INK) + ell(24, -3, 24, 8, INK)
    m += path("M-44 -130 C-20 -200 30 -240 78 -238 L96 -186 C60 -176 40 -150 34 -118 L-20 -90 Z", "#14131d") + poly([(70, -236), (96, -224), (60, -180)], WHITE) + path("M40 -200 Q40 -150 90 -132", "none", "#14131d", 20) + circ(98, -130, 11, SKIN)
    m += circ(116, -250, 30, SKIN) + path("M86 -258 C92 -292 140 -296 146 -258 C130 -272 104 -272 86 -258 Z", "#07060a") + path("M100 -276 Q118 -284 134 -270", "none", "#fff", 4, op(.7)) + circ(126, -248, 3, INK) + path("M120 -232 q10 6 20 -2", "none", "#5a3028", 3)
    b += g(m, 1060, 880, 1.4, -1)
    b += gent(560, 878, 1.4, coat="#26232e", long=True, arm=0) + lady(370, 872, 1.3, "#4a2c40", wide=1.4, hat="#2a1a26", low=False) + lady(210, 878, 1.28, "#2e5a66", hat="#1d3640", low=False)
    return b

def p18():
    """The royal apartments: the maitre d'hotel agrees with every word."""
    b = vgrad(0, 0, W, H, "#5a2a30", "#7a3e3a") + "".join(path(f"M{x} {y} q18 24 0 48 q-18 -24 0 -48 Z", GOLD, e=op(.28)) for x in range(40, 1600, 110) for y in range(50, 600, 120))
    b += tall_window(640, 100, 320, 500, ("#0a0e2c", "#2a3460"), "#d9b878") + stars(181, 30, 660, 940, 120, 380) + palm(880, 640, .6, "#0a1a18", "#0a1a18")
    b += path("M600 60 C660 200 630 420 570 640 L520 640 L520 60 Z", "#8a1e28") + path("M1000 60 C940 200 970 420 1030 640 L1080 640 L1080 60 Z", "#8a1e28") + rect(500, 44, 600, 40, GOLD, 8)
    b += floor(660, "#4a2c20", "#22120c") + ell(800, 830, 640, 100, "#8a2430") + ell(800, 830, 560, 80, "none", f'stroke="{GOLD}" stroke-width="7"')
    b += rect(60, 480, 360, 230, "#5a2e1c", 20) + rect(40, 590, 400, 130, "#e8dcc4", 24) + rect(60, 380, 40, 340, GOLD, 12) + rect(380, 460, 40, 260, GOLD, 12) + rect(120, 560, 140, 50, WHITE, 24)
    b += lamp(1420, 560, 1.2, "#8a2e3a") + rect(1300, 560, 240, 26, "#4a2416", 6) + line(1330, 586, 1320, 780, "#4a2416", 18) + line(1510, 586, 1520, 780, "#4a2416", 18)
    b += luggage(1210, 840, 1.45) + luggage(1220, 716, 1.0, "#3a4a5a")
    b += gent(560, 872, 1.34, coat="#3a3640", arm=1) + waiter(930, 874, 1.38, -1, 1, True)
    return b

def p19():
    """The corridor of bells: Luigi in his red apron flies; the maids laugh."""
    b = rect(0, 0, W, H, "#d9c9a4") + poly([(0, 0), (1600, 0), (1060, 260), (540, 260)], "#b8a884") + rect(540, 260, 520, 360, "#c9b890")
    b += poly([(0, 0), (540, 260), (540, 620), (0, 900)], "#cbb892") + poly([(1600, 0), (1060, 260), (1060, 620), (1600, 900)], "#bca882")
    b += poly([(0, 900), (540, 620), (1060, 620), (1600, 900)], "#6a3a28") + poly([(330, 900), (690, 620), (910, 620), (1270, 900)], "#a82a2a") + line(380, 900, 710, 620, GOLD, 7) + line(1220, 900, 890, 620, GOLD, 7)
    for x0, x1 in ((60, 200), (290, 380), (440, 495)):
        for f in (lambda v: v, lambda v: 1600 - v):
            t0, t1 = x0 * 260 / 540, x1 * 260 / 540
            b0, b1 = 900 - x0 * 280 / 540, 900 - x1 * 280 / 540
            b += poly([(f(x0), t0 + (b0 - t0) * .22), (f(x1), t1 + (b1 - t1) * .22), (f(x1), b1), (f(x0), b0)], "#6a3a24")
            b += circ(f(x1 - 14), t1 + (b1 - t1) * .62, 8, GOLD) + circ(f((x0 + x1) / 2), t0 + (b0 - t0) * .14, 13, "#fff6d0")
    b += rect(740, 340, 120, 280, "#6a3a24", 6) + glow(800, 130, 300, "#fff0c0", .8) + circ(800, 150, 22, "#fffbe8")
    m = path("M-30 -130 L-100 -70 L-130 -10", "none", INK, 30) + path("M20 -130 L70 -80 L50 -6", "none", INK, 30) + ell(0, -170, 64, 74, WHITE) + path("M-44 -170 L48 -168 L66 -70 L-30 -72 Z", RED)
    m += path("M-50 -200 L-120 -240 L-130 -300", "none", WHITE, 24) + circ(-132, -310, 14, SKIN) + path("M48 -200 L110 -170 L130 -220", "none", WHITE, 24) + circ(132, -228, 14, SKIN)
    m += circ(14, -270, 36, SKIN) + path("M-20 -286 C-8 -320 44 -320 52 -284 C32 -298 4 -298 -20 -286 Z", "#1a1210") + circ(6, -276, 6, WHITE) + circ(32, -276, 6, WHITE) + circ(6, -276, 3, INK) + circ(32, -276, 3, INK) + ell(20, -250, 11, 14, "#5a2018") + path("M4 -296 l-12 -12 M36 -296 l12 -12", "none", INK, 5)
    b += g(m, 800, 810, 1.2)
    for x, f in ((300, 1), (1290, -1)):
        b += lady(x, 860, 1.14, "#2a2a3a", f, "#5a3a20", arm=1, low=False) + g(path("M-34 -150 L34 -150 L48 -20 L-48 -20 Z", WHITE), x, 860, 1.14) + ell(x, 860 - 290 * 1.14, 28, 10, WHITE) + rect(x + f * 84, 650, 54, 66, "#8ab0c0", 8) + path(f"M{x+f*84} 656 q{27} -46 {54} 0", "none", "#5a7a8a", 6)
    for x, y in ((150, 250), (1450, 250), (480, 330)):
        b += path(f"M{x-16} {y} C{x-16} {y-40} {x+16} {y-40} {x+16} {y} Z", GOLD) + circ(x, y + 6, 6, GOLD) + path(f"M{x-34} {y-34} q-14 18 0 36 M{x+34} {y-34} q14 18 0 36", "none", "#8a5a20", 5)
    return b

def p20():
    """Dressing: the collar stud, the same man repeated in the mirrors."""
    b = vgrad(0, 0, W, H, "#3a3050", "#5a4462") + floor(720, "#5a3a28", "#241410")
    def me(x, y, s, f=1, o=1.0):
        m = path("M-76 0 C-80 -130 -60 -190 -26 -206 L26 -206 C60 -190 80 -130 76 0 Z", WHITE) + path("M-40 -200 L-30 0 M40 -200 L30 0", "none", "#14131d", 12)
        m += path("M-62 -168 C-128 -140 -110 -230 -22 -216", "none", WHITE, 32) + path("M62 -168 C128 -140 110 -230 22 -216", "none", WHITE, 32) + circ(-16, -216, 17, SKIN) + circ(16, -216, 17, SKIN)
        m += rect(-24, -232, 48, 24, "#e8e4da", 5) + circ(0, -280, 54, "#c8949a") + path("M-54 -284 Q-60 -250 -36 -246 L-38 -288 Z M54 -284 Q60 -250 36 -246 L38 -288 Z", "#d8d5cf") + ell(-14, -312, 16, 8, "#fff", op(.45))
        m += circ(-18, -284, 8, WHITE) + circ(18, -284, 8, WHITE) + circ(-18, -283, 4, INK) + circ(18, -283, 4, INK) + path("M-32 -258 Q-14 -274 0 -264 Q14 -274 32 -258 Q14 -254 0 -260 Q-14 -254 -32 -258 Z", "#d8d5cf") + path("M-34 -304 l28 8 M34 -304 l-28 8", "none", "#6a4440", 5)
        return g(m, x, y, s, f, op(o))
    b += mirror(110, 90, 300, 580, me(260, 640, .95, 1, .85)) + mirror(1190, 90, 300, 580, me(1340, 640, .95, -1, .85))
    b += mirror(560, 50, 480, 660, me(800, 640, 1.3) + me(940, 520, .6, 1, .5) + me(670, 460, .35, -1, .35))
    b += rect(80, 710, 1440, 34, "#6a3a20", 8) + rect(110, 744, 40, 156, "#4a2814") + rect(1450, 744, 40, 156, "#4a2814")
    for x in (260, 330):
        b += ell(x, 700, 54, 14, "#d9dde4") + "".join(line(x - 40 + i * 10, 700, x - 40 + i * 10, 676, "#c9bfa0", 5) for i in range(9))
    b += lamp(520, 712, .9, "#c8707a") + lamp(1080, 712, .9, "#c8707a") + rect(1230, 650, 44, 60, "#7ab0c8", 10, op(.9)) + rect(1244, 632, 16, 20, GOLD) + ell(1380, 700, 40, 13, GOLD) + circ(800, 696, 9, GOLD) + circ(830, 700, 5, GOLD)
    return b

def p21():
    """Down the red stairs to dinner, past the old lady in grey."""
    b = vgrad(0, 0, W, H, "#4a3a2c", "#6a5440") + tall_window(1180, 80, 260, 460, ("#0a0e2c", "#243060"), "#d9b878") + stars(211, 24, 1190, 1430, 100, 360) + palm(1330, 660, .72, "#081614", "#081614")
    b += chandelier(560, 130, 1.0)
    for i in range(9):
        x, y = i * 190 - 80, 330 + i * 70
        b += rect(x, y, 260, H - y, "#8a7258") + rect(x - 4, y, 268, 18, "#d9c9a8", 4) + rect(x + 14, y + 18, 224, H - y, "#9c2a2a") + line(x + 14, y + 22, x + 238, y + 22, GOLD, 5)
    b += path("M-60 90 L1500 665", "none", "#2a1a10", 26) + "".join(line(x, 130 + x * .37, x, 320 + x * .37, GOLD, 8) for x in range(60, 1500, 130))
    b += g(lady(0, 0, 1.0, "#b8bcc8", hair="#f4f2ea"), 985, 752, 1.12) + gent(520, 542, 1.08, arm=1)
    return b

def p22():
    """The reading room: the green lamp, the newspaper falling, the German who looks like Ibsen."""
    b = vgrad(0, 0, W, H, "#14100f", "#2a1c16")
    r = R(221)
    for y in (90, 230, 370):
        x = 60
        while x < 560:
            w = r.uniform(16, 34)
            b += rect(x, y + r.uniform(0, 18), w, 110, r.choice(["#5b2a2a", "#2e3b52", "#4a4026", "#27433a"]), 3)
            x += w + 3
        b += rect(50, y + 124, 520, 14, "#4a2c1c")
    b += floor(700, "#3a1e18", "#120807") + ell(1050, 840, 520, 80, "#5a1e20")
    b += man(380, 800, 1.2, "#2a2a34", hair="#e8e4da", style="up", specs="#dfe3ea", arm=1, long=True) + g(path("M-34 4 Q-52 48 -18 56 M34 4 Q52 48 18 56", "none", "#e8e4da", 20), 380, 800 - 278 * 1.2, 1.2)
    b += rot(rect(450, 520, 130, 170, "#e6dfc8", 3) + "".join(line(462, y, 566, y, "#6a645a", 4) for y in range(540, 680, 18)), 8, 515, 600)
    # the deep leather armchair, turned to the lamp; the pince-nez and the paper have fallen
    b += rect(940, 420, 320, 360, "#4a1c14", 90) + rect(900, 600, 90, 210, "#5a241a", 40) + rect(1210, 600, 90, 210, "#5a241a", 40) + rect(970, 660, 260, 110, "#6a2c20", 24) + rect(920, 770, 360, 60, "#4a1c14", 20)
    b += "".join(circ(x, y, 6, GOLD) for x in range(990, 1230, 60) for y in (480, 540))
    b += rect(1330, 640, 220, 20, "#4a2c1c", 6) + line(1440, 660, 1440, 830, "#4a2c1c", 20) + lamp(1440, 642, 1.5)
    for x, y, a in ((760, 800, -24), (880, 860, 12), (1010, 880, 70)):
        b += rot(rect(x - 80, y - 56, 160, 112, "#e6dfc8", 3) + "".join(line(x - 66, y + d, x + 62, y + d, "#6a645a", 4) for d in (-34, -16, 2, 20, 38)), a, x, y)
    b += circ(1130, 862, 15, "none", f'stroke="{GOLD}" stroke-width="5"') + circ(1168, 854, 15, "none", f'stroke="{GOLD}" stroke-width="5"') + path("M1144 860 q10 -12 14 -4", "none", GOLD, 4) + path("M1115 866 Q1070 900 1030 876", "none", "#14100f", 3)
    return b

def p23():
    """The uproar: the guests leave their dinner and crowd to the door."""
    b = vgrad(0, 0, W, H, "#6a2c30", "#4a1a22") + chandelier(330, 100, .9) + chandelier(1250, 100, .9)
    b += rect(600, 130, 400, 570, "#d9b878", 14) + rect(630, 160, 340, 540, "#14100f") + poly([(630, 160), (690, 200), (690, 700), (630, 700)], "#8ab0c0", op(.55)) + poly([(970, 160), (910, 200), (910, 700), (970, 700)], "#8ab0c0", op(.55))
    b += glow(800, 470, 190, "#8ad0a0", .35) + floor(700, "#5a2430", "#240c12")
    b += man(800, 700, .9, "#2a2a34", hair="#e8e4da", style="up", specs="#dfe3ea", arm=2, long=True)
    b += man(470, 790, .98, arm=1, hair="#6a4326") + lady(330, 810, 1.0, "#2f6a74", arm=1) + man(1130, 790, .98, flip=-1, arm=2, hair="#14100e", moust="#14100e") + lady(1280, 806, 1.02, "#c8a050", -1, "#14100e", arm=1)
    b += man(160, 880, 1.25, arm=1, style="bald") + lady(620, 884, 1.12, "#7a5a8a", arm=1, hair="#c99a50") + man(990, 886, 1.14, flip=-1, arm=1, hair="#8a5a2a") + lady(1450, 884, 1.22, "#8a2e3a", -1)
    b += rot(rect(250, 820, 90, 14, "#4a2416") + line(262, 834, 252, 900, "#4a2416", 12) + line(330, 834, 340, 900, "#4a2416", 12) + rect(250, 740, 16, 90, "#4a2416"), 68, 300, 860)
    b += g(path("M-60 -50 L60 -50 L73 0 L-73 0 Z", WHITE) + path("M-20 -50 Q10 -90 40 -50 Z", "#a83040") + circ(54, -52, 9, "#a83040"), 800, 886, 1.2)
    return b

def p24():
    """The empty vestibule, the clock and the parrot."""
    b = vgrad(0, 0, W, H, "#10121e", "#222438") + floor(680, "#2a2430", "#0e0c14")
    b += "".join(rect(x, 80, 44, 600, "#2e3048") + rect(x - 14, 70, 72, 26, "#3a3c58") for x in (110, 520, 1040, 1450))
    b += tall_window(220, 160, 240, 420, ("#070a1e", "#1c2448"), "#3a3c58") + stars(241, 16, 230, 450, 170, 330)
    b += circ(780, 250, 120, "#8a6a30") + circ(780, 250, 102, "#e9e0c8") + "".join(line(780 + 82 * math.cos(i * .5236), 250 + 82 * math.sin(i * .5236), 780 + 96 * math.cos(i * .5236), 250 + 96 * math.sin(i * .5236), INK, 5) for i in range(12)) + line(780, 250, 780, 178, INK, 8) + line(780, 250, 722, 276, INK, 10) + circ(780, 250, 9, INK)
    b += glow(1260, 380, 380, "#ffd890", .4) + path("M1140 540 L1140 300 C1140 160 1400 160 1400 300 L1400 540 Z", "none", GOLD, 9) + "".join(path(f"M{x} 540 L{x} 300 Q{x} {200 if abs(x-1270) < 60 else 230} 1270 190", "none", GOLD, 4) for x in range(1170, 1400, 33))
    b += rect(1120, 540, 300, 26, GOLD, 6) + line(1270, 566, 1270, 800, "#8a6a30", 18) + ell(1270, 806, 110, 20, "#8a6a30") + line(1190, 450, 1350, 450, "#6a4a2a", 11)
    b += path("M1250 330 C1200 340 1190 430 1220 470 L1200 540 L1252 500 C1300 480 1320 420 1304 380 Z", "#2f8a4a") + circ(1280, 340, 38, "#3aa05a") + path("M1312 326 q30 6 16 40 q-6 -20 -22 -20 Z", "#e8c040") + path("M1272 338 q10 8 20 0", "none", INK, 5) + path("M1236 380 C1230 420 1250 460 1240 490", "none", "#c8404a", 12) + line(1262, 462, 1300, 396, "#6a5a40", 11)
    for x in (260, 700):
        b += rect(x, 640, 200, 110, "#3a2030", 30) + rect(x + 10, 710, 180, 60, "#4a2a3c", 16) + line(x + 30, 770, x + 20, 820, "#1a0e14", 12) + line(x + 170, 770, x + 180, 820, "#1a0e14", 12)
    b += palm(80, 840, .75, "#142c28", "#14181c")
    b += rot(rect(900, 790, 80, 14, "#3a2416") + rect(904, 710, 12, 90, "#3a2416"), 0, 940, 800) + g(rect(-60, -30, 120, 60, "#7a5a2a", 6) + path("M-60 -30 L60 30 M-60 30 L60 -30", "none", "#3a2416", 5), 560, 840, 1)
    return b

def p25():
    """Number forty-three: an iron bed, a small lamp, those who stand by."""
    b = vgrad(0, 0, W, H, "#2c3434", "#434a46") + "".join(ell(x, y, rx, ry, "#222a2a", op(.5)) for x, y, rx, ry in ((140, 120, 170, 90), (1450, 560, 140, 190), (700, 80, 220, 50)))
    b += floor(690, "#3a342e", "#14120f") + tall_window(1250, 150, 190, 270, ("#0a0e24", "#202a4a"), "#2a2420")
    b += line(640, 0, 640, 150, "#14100e", 5) + glow(640, 190, 480, "#ffe6a8", .55) + path("M604 190 C610 150 670 150 676 190 Z", "#8a7a50") + circ(640, 200, 17, "#fff6cc")
    b += bed_iron(260, 810, 1.25)
    b += rect(80, 640, 130, 18, "#5a4430", 4) + line(96, 658, 92, 810, "#3a2c20", 12) + line(196, 658, 200, 810, "#3a2c20", 12) + rect(116, 590, 40, 50, "#8ab0b8", 8, op(.85)) + ell(180, 634, 22, 10, "#c9c4b8")
    b += lady(1170, 880, 1.38, "#3a2a3a", -1, "#3a2418", wide=1.4) + lady(1340, 882, 1.32, "#6a7a8a", -1, "#8a5a2a")
    b += man(1500, 884, 1.28, "#14131d", flip=-1, specs=GOLD, moust="#3a3030", long=True)
    return b

def p27():
    """The window of forty-three: the garden wall with broken glass, the banana tree, blue stars."""
    b = rect(0, 0, W, H, "#0c0a14")
    win = vgrad(250, 80, 1100, 700, "#07103a", "#1c3070", "#2c4684") + stars(271, 130, 260, 1340, 90, 470, "#9fc4ff") + glow(1120, 210, 90, "#8ab8ff", .9) + circ(1120, 210, 7, "#fff") + glow(560, 160, 60, "#8ab8ff", .9) + circ(560, 160, 5, "#fff")
    win += rect(250, 530, 1100, 260, "#283050") + "".join(rect(x + (y % 100) / 2, y, 94, 40, "#343c60", 5) for y in range(550, 790, 50) for x in range(220, 1360, 100))
    r = R(272)
    x = 250
    while x < 1350:
        w, h = r.uniform(16, 36), r.uniform(22, 62)
        win += poly([(x, 532), (x + w * r.uniform(.2, .8), 532 - h), (x + w, 532)], r.choice(["#6ac0b0", "#8ad0e8", "#4a9a7a", "#b8e0f0"]), op(.8))
        x += w
    win += banana(640, 800, 1.35)
    b += win
    b += rect(250, 80, 1100, 700, "none", 0, 'stroke="#2c2430" stroke-width="30"') + line(800, 80, 800, 250, "#2c2430", 16)
    b += poly([(250, 80), (90, 40), (90, 830), (250, 780)], "#3a3040") + poly([(220, 130), (120, 108), (120, 760), (220, 730)], "#1c2a5a") + poly([(1350, 80), (1510, 40), (1510, 830), (1350, 780)], "#3a3040") + poly([(1380, 130), (1480, 108), (1480, 760), (1380, 730)], "#1c2a5a")
    b += rect(200, 780, 1200, 44, "#4a3c50", 6) + poly([(250, 824), (1350, 824), (1500, 900), (100, 900)], "#3a5aa0", op(.16))
    b += g(ell(0, -12, 22, 11, "#05040a") + circ(22, -18, 9, "#05040a") + path("M-14 -14 L-34 -34 L-26 0 M0 -6 L-12 6 M14 -8 L24 6 M26 -24 Q56 -60 80 -48 M26 -24 Q40 -66 52 -72", "none", "#05040a", 4), 1180, 782, 1.5)
    return b

def p28():
    """At daybreak the one-horse cab takes the long soda-water case down the winding road."""
    b = vgrad(0, 0, W, 520, "#6a86c8", "#f0b8a0", "#ffe0a8") + glow(1290, 330, 330, "#fff0c0", .9)
    b += poly([(900, 420), (1040, 330), (1180, 390), (1330, 300), (1500, 380), (1600, 350), (1600, 520), (900, 520)], "#7a78b0")
    b += vgrad(0, 440, W, 200, "#5a90c0", "#2a6a9a") + sea_glints(281, 450, 600, "#ffe8c8", 90, .7, 600, 1600)
    b += path("M0 60 L120 110 L200 70 L330 230 L460 280 L640 460 L900 560 L1180 640 L1600 700 L1600 900 L0 900 Z", "#6a6a52")
    b += path("M0 330 C160 380 340 470 600 500 C820 528 900 560 780 610 C620 668 700 720 1000 740 C1300 760 1500 800 1600 840 L1600 900 L1100 900 C900 840 520 800 430 720 C360 640 520 610 620 586 C690 566 560 550 420 532 C220 506 100 440 0 420 Z", "#e9e2d0")
    r = R(282)
    for _ in range(60):
        x, y = r.uniform(20, 380), r.uniform(560, 880)
        b += circ(x, y, r.uniform(16, 34), r.choice(["#4a6a3a", "#3c5a34", "#5a7a40"]))
    b += "".join(line(x, y, x, y - 50, "#4a3424", 7) + ell(x, y - 54, 26, 18, "#4f7a3c") for x in range(1180, 1580, 62) for y in (700 + (x - 1180) * .14 - 20,))
    b += pine(420, 440, .8) + pine(250, 330, .6)
    cab = man(-120, -108, .66, "#1d2d52", hat="porter", shirt=False) + rect(-230, -160, 220, 70, "#2a2024", 16) + path("M-230 -160 C-250 -240 -190 -270 -150 -250 L-150 -160 Z", "#1a1418") + line(-10, -120, 150, -110, "#1a1418", 12)
    cab += circ(-170, -62, 66, "none", 'stroke="#8a2a20" stroke-width="13"') + circ(-30, -50, 52, "none", 'stroke="#8a2a20" stroke-width="12"')
    for cx, cy, rr in ((-170, -62, 66), (-30, -50, 52)):
        cab += "".join(line(cx, cy, cx + rr * math.cos(i * math.pi / 4), cy + rr * math.sin(i * math.pi / 4), "#c8643a", 5) for i in range(8)) + circ(cx, cy, 10, GOLD)
    cab += rot(rect(-330, -214, 260, 54, "#b8884a", 5) + "".join(line(x, -210, x, -164, "#7a5428", 5) for x in range(-300, -80, 56)) + rect(-280, -202, 120, 28, "#e8dcc0", 3), -5, -200, -190)
    cab += path("M-40 -170 C-60 -240 -30 -270 0 -262 C30 -250 30 -200 14 -166 Z", "#6a5a44") + circ(-4, -288, 26, "#c8967a") + path("M-34 -298 C-30 -326 20 -326 26 -300 L40 -296 L-34 -292 Z", "#3a3430") + circ(6, -290, 4, "#a8302a") + path("M10 -230 L60 -210", "none", "#6a5a44", 16) + path("M60 -214 Q150 -380 260 -250", "none", "#2a1a14", 4)
    b += g(cab, 760, 800, 1.15) + horse(1030, 806, 1.12, "#7a4a2a")
    return b

def p29():
    """The little steamer like a beetle on the bright blue bay."""
    b = vgrad(0, 0, W, 330, "#8ac8f0", "#e8f4f8") + vesuvius(1180, 330, 520, 180, "#9aa8d0")
    b += poly([(0, 330), (220, 290), (400, 320), (620, 300), (760, 330)], "#a8b0d4")
    b += vgrad(0, 325, W, 575, "#7ac4e4", "#1a78c0", "#0c4a9a") + sea_glints(291, 340, 860, "#fff", 190, .5)
    b += path("M860 560 Q1100 540 1600 480", "none", "#e8f8fc", 26, op(.55)) + little_steamer(780, 562, .6, ang=0)
    b += path("M0 900 L0 300 L90 330 L150 420 L250 460 L270 560 L420 640 L500 760 L680 820 L720 900 Z", "#8a7a5a") + path("M0 300 L90 330 L150 420 L250 460 L270 560 L180 590 L60 480 L0 470 Z", "#a89870")
    r = R(292)
    b += "".join(circ(r.uniform(10, 420), r.uniform(560, 880), r.uniform(14, 32), r.choice(["#4a6a3a", "#3c5a34", "#6a8a44"])) for _ in range(60))
    b += houses(250, 540, 800, 293, 40, 100, ("#f4efe2", "#e8c8a8", "#f0dcc8"), "#7a5a50", wmin=40, wmax=70) + pine(150, 560, .9) + pine(580, 850, .6)
    for x, y, s in ((1220, 200, 1.0), (1330, 250, .7), (980, 140, .6)):
        b += g(path("M-40 0 Q-20 -24 0 0 Q20 -24 40 0", "none", "#f8fcff", 6), x, y, s)
    return b

def p30():
    """The market: Lorenzo with his red beret and clay pipe, the cook with two lobsters."""
    b = vgrad(0, 0, W, 520, "#6ab0e8", "#d4ecf4") + houses(0, 520, 640, 301, 220, 380, ("#f4efe2", "#e8b89a", "#f0d8a8"), "#4a6a8a", wmin=110, wmax=190) + houses(1060, 1600, 640, 302, 240, 420, ("#f4efe2", "#f0c8a0", "#c8d8c8"), "#4a6a8a", wmin=110, wmax=190)
    b += rect(620, 280, 360, 360, "#f8f4e8") + path("M640 280 Q800 150 960 280 Z", "#d9c49a") + rect(770, 130, 60, 80, "#f8f4e8") + circ(800, 350, 40, "#e9e0c8", f'stroke="{INK}" stroke-width="6"') + line(800, 350, 800, 322, INK, 5) + line(800, 350, 820, 358, INK, 6) + path("M740 640 L740 500 Q800 440 860 500 L860 640 Z", "#6a4a34")
    b += rect(0, 640, W, 260, "#c9b490") + "".join(line(0, y, W, y, "#ac9672", 3) for y in range(690, 900, 50))
    for x, c in ((130, "#c8403a"), (1180, "#2f8a6a")):
        b += line(x, 760, x, 430, "#6a4a30", 11) + line(x + 340, 760, x + 340, 430, "#6a4a30", 11) + stripes(x - 30, 420, 400, 60, CREAM, c, 66) + "".join(path(f"M{x-30+i*66} 480 q16 30 30 0 Z", c) for i in range(6))
        b += lady(x + 170, 740, .8, "#3a3a52", hair="#14100e", low=False) + rect(x, 680, 340, 100, "#8a6440", 8) + "".join(circ(x + 30 + i * 36, 676 - (i % 3) * 8, 22, ("#4a8a3a", "#e8802a", "#c8302a", "#e8c83a")[(i // 2) % 4]) for i in range(9))
    lorenzo = man(640, 878, 1.52, "#8a6a48", "#4a5a6a", shirt=False, hat="beret", hair="#d8d5cf", moust="#e8e4da")
    b += lorenzo + path("M668 466 L726 486 L730 466", "none", "#e8e0d4", 9) + "".join(rect(x, y, 30, 26, c, 3) for x, y, c in ((612, 640, "#b85a3a"), (656, 730, "#5a7a5a"))) + "".join(circ(736 + i * 12, 440 - i * 28, 9 + i * 4, "#fff", op(.55 - i * .1)) for i in range(4))
    b += man(1000, 876, 1.3, WHITE, "#3a3a44", flip=-1, shirt=False, moust=INK, arm=1) + ell(1000, 876 - 318 * 1.3, 48, 30, WHITE) + rect(964, 876 - 316 * 1.3, 72, 34, WHITE) + path("M960 680 L1040 680 L1056 790 L944 790 Z", "#dfe6ea")
    def lobster(x, y, s, a):
        m = ell(0, 0, 44, 20, "#7a2a20") + "".join(ell(46 + i * 16, 0, 10, 16 - i * 3, "#7a2a20") for i in range(3)) + path("M-36 -8 L-70 -30 M-36 8 L-70 30", "none", "#7a2a20", 10) + ell(-82, -36, 22, 13, "#7a2a20") + ell(-82, 36, 22, 13, "#7a2a20") + path("M-40 0 Q-100 -4 -130 -40 M-40 4 Q-96 14 -128 50", "none", "#7a2a20", 3)
        return g(f'<g transform="rotate({a})">{m}</g>', x, y, s)
    return b + lobster(880, 700, .9, 24) + lobster(905, 748, .8, -12)

def p31():
    """The pipers from the Abruzzi bare their heads before the white Madonna in her grotto."""
    b = vgrad(0, 0, W, 560, "#4a98e0", "#a8d4f0", "#fbe8c0") + circ(260, 170, 58, "#fffbe0") + glow(260, 170, 380, "#fff6c8", .85)
    b += poly([(0, 470), (160, 400), (330, 450), (520, 380), (720, 470), (900, 440), (900, 520), (0, 520)], "#9ab0dc", op(.85))
    b += vgrad(0, 500, W, 400, "#6ac0e0", "#1668b0") + sea_glints(311, 510, 700, "#fff", 140, .8)
    b += path("M930 900 L900 560 L960 420 L920 300 L1020 200 L1010 90 L1140 0 L1600 0 L1600 900 Z", "#a89474") + path("M1010 90 L1140 0 L1600 0 L1600 200 L1420 150 L1300 220 L1180 120 Z", "#8a785c")
    b += "".join(path(f"M{x} {y} l60 40 l-20 60", "none", "#8a785c", 8) for x, y in ((980, 440), (1480, 400), (1460, 640), (990, 700)))
    b += path("M1080 600 L1080 320 C1080 120 1420 120 1420 320 L1420 600 Z", "#5a4a44") + glow(1250, 360, 260, "#fff4c0", .9)
    m = path("M-30 -230 C-50 -150 -66 -60 -72 0 L72 0 C66 -60 50 -150 30 -230 Z", WHITE) + path("M-42 -226 C-50 -300 50 -300 42 -226 L56 -110 L30 -190 L-30 -190 L-56 -110 Z", "#e8ecf4")
    m += circ(0, -252, 24, "#f4ead8") + path("M-26 -278 L-30 -312 L-13 -296 L0 -320 L13 -296 L30 -312 L26 -278 Z", "#c8882a") + path("M-9 -254 q9 -6 18 0", "none", "#8a7a6a", 3) + path("M-10 -170 L0 -216 L10 -170 Z", "#f4ead8") + path("M-30 -130 L-24 0 M0 -150 L0 0 M30 -130 L24 0", "none", "#c8ccd8", 5)
    b += g(m, 1250, 590, 1.0) + rect(1130, 586, 240, 30, "#d9cdb0", 8)
    b += "".join(circ(x, 590 + (x % 17), 15, c) + circ(x, 590 + (x % 17), 5, "#fff0a0") for x, c in zip(range(1140, 1370, 38), ["#c8404a", "#e8e0f0", "#e8a030", "#a858a0", "#c8404a", "#e8e0f0", "#e8a030"]))
    b += path("M0 900 L0 800 L260 760 L520 800 L760 720 L1100 700 L1600 760 L1600 900 Z", "#c4b490") + "".join(rect(x, 800 + (i % 3) * 22, 130, 18, "#a89874", 5) for i, x in enumerate(range(80, 900, 150))) + pine(120, 800, .8)
    for x, y, s, c, kind in ((560, 862, 1.28, "#5a3a28", 0), (820, 850, 1.22, "#3a4a3a", 1)):
        b += path(f"M{x-30*s} {y-236*s} L{x-96*s} {y-60*s} L{x} {y-90*s} Z", "#4a2a20") + man(x, y, s, c, "#6a5a40", shirt=False, hair="#2a1c14", moust="#2a1c14", style="short", arm=1)
        b += "".join(line(x + d * s, y - 80 * s, x + d * s + 6, y - 20 * s, CREAM, 5) for d in (-18, 18))
        if kind == 0:
            b += ell(x + 40 * s, y - 170 * s, 56 * s, 42 * s, "#d9c4a0") + line(x + 60 * s, y - 190 * s, x + 130 * s, y - 280 * s, "#5a3a20", 11) + line(x + 70 * s, y - 160 * s, x + 150 * s, y - 100 * s, "#5a3a20", 11)
        else:
            b += line(x + 6 * s, y - 262 * s, x + 130 * s, y - 130 * s, "#a8743a", 13)
        b += ell(x - 66 * s, y - 96 * s, 36 * s, 14 * s, "#241a14") + path(f"M{x-84*s} {y-100*s} Q{x-66*s} {y-134*s} {x-48*s} {y-100*s} Z", "#241a14")
    return b

def p33():
    """The tarred coffin deep in the black hold; far above, the light of the ball."""
    b = rect(0, 0, W, H, "#06060c")
    b += rect(0, 0, W, 250, "#3a2418") + glow(800, 100, 700, "#ffce70", .75) + chandelier(800, 20, .62) + chandelier(300, 30, .4) + chandelier(1300, 30, .4)
    for x, f in ((200, 1), (520, -1), (1060, 1), (1420, -1)):
        b += man(x, 238, .42, "#14100e", arm=1, flip=1, shirt=False) + lady(x + 44, 238, .42, "#2a1418", flip=-1, arm=1)
    b += rect(0, 236, W, 40, "#14131c") + "".join(circ(x, 256, 7, "#3a3848") for x in range(30, 1600, 70)) + rect(0, 276, W, 26, "#0e0d16")
    b += "".join(path(f"M{x} 300 C{x+(800-x)*.0} 520 {x+(800-x)*.06:.0f} 720 {x+(800-x)*.2:.0f} 900", "none", "#1a1c2c", 30) for x in (40, 230, 1370, 1560))
    for x, y, s in ((90, 740, 1.2), (150, 636, .85), (1330, 750, 1.1), (1420, 880, 1.4), (230, 880, 1.45), (1230, 870, .95)):
        b += g(rect(-80, -100, 160, 100, "#2a2430", 6) + path("M-80 -100 L80 0 M-80 0 L80 -100", "none", "#17141c", 8) + rect(-80, -100, 160, 100, "none", 6, 'stroke="#453c4a" stroke-width="5"'), x, y, s)
    b += glow(800, 660, 330, "#5a7ab0", .3) + poly([(500, 690), (600, 628), (1080, 640), (1120, 700), (1070, 772), (590, 764)], "#14121a") + poly([(500, 690), (590, 764), (1070, 772), (1120, 700), (1110, 730), (1068, 820), (590, 812), (505, 736)], "#0b0a10")
    b += path("M500 690 L600 628 L1080 640 L1120 700 L1070 772 L590 764 Z", "none", "#5a566a", 5) + line(560, 697, 1080, 704, "#4a465a", 7) + line(660, 668, 660, 728, "#4a465a", 7)
    b += path("M720 276 L720 640 M890 276 L890 644", "none", "#23202c", 7)
    return b

def p34():
    """The Devil on the rocks of Gibraltar watches the lighted ship go into the blizzard."""
    b = vgrad(0, 0, W, H, "#060818", "#161e44", "#34426a")
    devil = "M0 900 L0 330 L40 260 L90 300 C110 220 120 150 90 40 C170 90 220 160 230 240 C270 215 330 215 370 242 C380 165 430 95 510 50 C480 150 488 225 505 305 C560 360 590 440 560 520 C640 560 680 640 660 720 L760 790 L720 900 Z"
    b += path(devil, "#04040c") + path(devil, "none", "#2c3660", 5)
    for x in (230, 380):
        b += glow(x, 336, 66, "#ff5030", .85) + path(f"M{x-34} 326 Q{x} 344 {x+34} {316 if x > 300 else 338} Q{x} 366 {x-34} 326 Z", "#ffb050") if x > 300 else glow(x, 336, 66, "#ff5030", .85) + path(f"M{x-34} 316 Q{x} 344 {x+34} 326 Q{x} 366 {x-34} 316 Z", "#ffb050")
    b += poly([(1500, 900), (1480, 560), (1540, 470), (1600, 500), (1600, 900)], "#070a18")
    b += waves(610, 660, ["#101a38", "#0e1632"], 341, 26, 240, "#7a8cb4") + glow(1080, 590, 320, "#ffbf60", .35) + liner(1080, 650, .78)
    b += waves(690, 900, ["#0b1230", "#080e26", "#050a1c"], 342, 56, 340, "#c4d0ec")
    r = R(343)
    b += "".join(path(f"M{x:.0f} {y:.0f} q{r.uniform(70, 150):.0f} {r.uniform(-6, 26):.0f} {r.uniform(190, 320):.0f} {r.uniform(20, 60):.0f}", "none", "#eef3fb", r.uniform(2, 5), op(r.uniform(.08, .35))) for x, y in ((r.uniform(-100, 1500), r.uniform(0, 780)) for _ in range(60)))
    return b + snow(344, 520, .85)

def p35():
    """The captain dozes like an idol; beyond his wall the wireless crackles with blue fire."""
    b = vgrad(0, 0, W, H, "#1c1418", "#33221c") + floor(720, "#3a2418", "#160c08")
    for x in (110, 370):
        b += circ(x + 90, 230, 104, GOLD) + circ(x + 90, 230, 86, "#0b1230") + g(snow(351 + x, 44, .9, 150, 150, .9), x + 15, 155)
    b += lamp(560, 500, .8, "#8a5a2a") + rect(480, 500, 180, 20, "#4a2c18", 5)
    b += rect(150, 420, 280, 360, "#4a1c14", 40)
    m = path("M-190 0 C-200 -200 -150 -300 -60 -320 L60 -320 C150 -300 200 -200 190 0 Z", "#101834") + "".join(circ(x, y, 9, GOLD) for x in (-40, 40) for y in (-250, -190, -130, -70))
    m += "".join(rect(-176 if k == 0 else 108, -70 + j * 18, 68, 8, GOLD) for k in (0, 1) for j in range(3)) + rect(-120, -312, 70, 20, GOLD, 8) + rect(50, -312, 70, 20, GOLD, 8)
    m += circ(0, -372, 74, "#d8a080") + path("M-66 -352 C-66 -270 66 -270 66 -352 C40 -330 -40 -330 -66 -352 Z", "#b8501e") + path("M-40 -378 q16 9 32 0 M8 -378 q16 9 32 0", "none", "#5a2a14", 6) + path("M-30 -342 Q0 -356 30 -342", "none", "#8a3814", 11)
    m += path("M-78 -420 C-70 -478 70 -478 78 -420 Z", "#101834") + rect(-80, -426, 160, 18, GOLD) + ell(0, -406, 88, 11, INK)
    b += g(m, 300, 830, 1.05)
    b += rect(760, 0, 60, H, "#1a1214") + "".join(circ(790, y, 10, "#4a3a34") for y in range(40, 900, 80))
    b += rect(820, 0, 780, 720, "#121a30") + glow(1210, 330, 520, "#4a8aff", .5) + rect(900, 560, 620, 34, "#4a2c18", 6) + rect(930, 594, 34, 220, "#33200f") + rect(1460, 594, 34, 220, "#33200f")
    for x in (940, 1060):
        b += rect(x, 440, 92, 120, "#2a2c3c", 8) + circ(x + 46, 480, 26, "#e9e0c8") + line(x + 46, 480, x + 62, 464, INK, 4) + rect(x + 16, 524, 60, 12, GOLD, 4)
    r = R(352)
    for x0, y0 in ((986, 330), (1106, 340), (1470, 250), (1520, 470)):
        for _ in range(4):
            x, y, d = x0, y0, f"M{x0} {y0}"
            a = r.uniform(0, 6.28)
            for _ in range(5):
                x += 30 * math.cos(a) + r.uniform(-22, 22); y += 30 * math.sin(a) + r.uniform(-22, 22)
                d += f" L{x:.0f} {y:.0f}"
            b += path(d, "none", "#7ab8ff", 7, op(.45)) + path(d, "none", "#eaf6ff", 2.5)
    b += line(986, 440, 986, 336, GOLD, 8) + line(1106, 440, 1106, 346, GOLD, 8) + circ(986, 330, 15, GOLD) + circ(1106, 340, 15, GOLD)
    b += man(1330, 800, 1.22, "#2a3050", skin_dummy=None) if False else man(1340, 810, 1.24, "#2a3050", hair="#c99a50", arm=1, flip=-1, shirt=False)
    b += g(path("M-32 -278 C-34 -322 34 -322 32 -278", "none", "#c9ced6", 8) + circ(-32, -274, 13, "#c9ced6") + circ(32, -274, 13, "#c9ced6"), 1340, 810, 1.24)
    return b


PICTURES = {"01_atlantis": p01, "03_route": p03, "04_decks": p04, "05_ship_night": p05, "06_dining": p06, "07_stokehold": p07, "08_ballroom": p08, "09_prince": p09,
            "10_harbour": p10, "11_balcony": p11, "12_church": p12, "13_rain": p13, "14_steamer": p14, "15_capri": p15, "16_piazza": p16, "17_host": p17, "18_suite": p18,
            "19_luigi": p19, "20_mirrors": p20, "21_stairs": p21, "22_reading": p22, "23_uproar": p23, "24_lobby": p24, "25_room43": p25, "27_garden": p27,
            "28_dawn_road": p28, "29_leaving": p29, "30_market": p30, "31_pipers": p31, "33_hold": p33, "34_devil": p34, "35_wireless": p35}


def cover(lines, author, sub):
    """3000x3000: the black liner with all her lights under the Devil's rock, in the snow."""
    b = vgrad(0, 0, 3000, 3000, "#070a22", "#18204a", "#3a4670", "#0a1028")
    devil = "M0 1000 L0 520 L60 470 C90 420 90 360 70 300 C130 340 170 400 175 450 C210 430 260 430 295 452 C300 390 345 330 410 300 C385 380 390 440 405 500 C450 560 470 640 450 700 L560 800 L640 1000 Z"
    b += g(path(devil, "#05050f") + glow(195, 520, 40, "#ff5030", .9) + glow(315, 520, 40, "#ff5030", .9) + path("M172 510 Q195 528 218 520 Q195 542 172 510 Z M338 510 Q315 528 292 520 Q315 542 338 510 Z", "#ffb050"), 0, 590, 2.2)
    b += g(waves(560, 640, ["#101a38", "#0d1530"], 401, 22, 200, "#7a8cb4"), 0, 1080, 1.875)
    b += glow(1620, 2120, 1100, "#ffbf60", .35) + liner(1640, 2290, 2.5)
    b += g(waves(700, 880, ["#0b1230", "#080e26", "#050a1c"], 402, 40, 260, "#c4d0ec"), 0, 1080, 1.875)
    r = R(403)
    b += "".join(line(x, y, x + r.uniform(20, 130), y, "#ffcf70", 10, op(r.uniform(.2, .65))) for x, y in ((r.uniform(700, 2550), r.uniform(2360, 2640)) for _ in range(110)))
    b += snow(404, 520, .75, 3000, 3000, 1.7)
    txt = '<g font-family="Lora, Georgia, serif" text-anchor="middle">'
    txt += f'<text x="1500" y="290" font-size="100" letter-spacing="30" fill="{GOLD}">{author}</text>'
    for i, (t, size, y) in enumerate(lines):
        txt += f'<text x="1500" y="{y}" font-size="{size}" font-weight="700" fill="{CREAM}">{t}</text>'
    txt += rect(1270, 1010, 460, 7, GOLD) + rect(1370, 1042, 260, 3, GOLD) + f'<text x="1500" y="1170" font-size="80" letter-spacing="18" fill="{CREAM}" opacity=".85">{sub}</text></g>'
    return svg(b + txt, 3000, 3000, vignette=False)


if __name__ == "__main__":
    os.makedirs("art", exist_ok=True)
    for name, f in PICTURES.items():
        _ids[0] = 0
        open(f"art/{name}.svg", "w", encoding="utf-8").write(svg(f()))
    for fn, a in (("cover", ([("The Gentleman", 262, 610), ("from San Francisco", 215, 880)], "IVAN BUNIN", "A STORY · 1915")),
                  ("cover_ru", ([("Господин", 290, 610), ("из Сан-Франциско", 215, 880)], "ИВАН БУНИН", "РАССКАЗ · 1915"))):
        _ids[0] = 0
        open(f"art/{fn}.svg", "w", encoding="utf-8").write(cover(*a))
    print(len(PICTURES), "pictures + 2 covers")

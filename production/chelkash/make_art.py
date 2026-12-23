#!/usr/bin/env python3
"""The illustrations of Chelkash: art/*.svg (1600x900) and the two covers (3000x3000).
Flat pictures of the port, the night sea and the grey shore, with silhouette figures. The blow with the stone is never shown.
Run in this folder, then render.py."""
import math, os, random

W, H = 1600, 900
INK, GOLD, CREAM, LAMP, BLUEFIRE = "#12141c", "#c79a4a", "#efe3c8", "#ffcf7a", "#7fd6ff"


def R(s): return random.Random(s)
def rect(x, y, w, h, f, rx=0, e=""): return f'<rect x="{x:.0f}" y="{y:.0f}" width="{w:.0f}" height="{h:.0f}" rx="{rx}" fill="{f}" {e}/>'
def circ(x, y, r, f, e=""): return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r:.1f}" fill="{f}" {e}/>'
def ell(x, y, rx, ry, f, e=""): return f'<ellipse cx="{x:.1f}" cy="{y:.1f}" rx="{rx:.1f}" ry="{ry:.1f}" fill="{f}" {e}/>'
def path(d, f="none", s=None, w=0, e=""):
    st = f' stroke="{s}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"' if s else ""
    return f'<path d="{d}" fill="{f}"{st} {e}/>'
def poly(pts, f, e=""): return path("M" + " L".join(f"{x:.0f} {y:.0f}" for x, y in pts) + " Z", f, e=e)
def line(x1, y1, x2, y2, s, w, e=""): return path(f"M{x1:.0f} {y1:.0f} L{x2:.0f} {y2:.0f}", "none", s, w, e)
def pl(pts, s, w, e=""): return path("M" + " L".join(f"{x:.1f} {y:.1f}" for x, y in pts), "none", s, w, e)
def g(inner, x=0, y=0, s=1.0, flip=1, rot=0, e=""):
    return f'<g transform="translate({x:.0f} {y:.0f}) rotate({rot}) scale({s*flip:.3f} {s:.3f})" {e}>{inner}</g>'
def op(o): return f'opacity="{o}"'


_ids = [0]
def grad(stops, x1=0, y1=0, x2=0, y2=1):
    _ids[0] += 1
    i = f"g{_ids[0]}"
    st = "".join(f'<stop offset="{o}" stop-color="{c}" stop-opacity="{a}"/>' for o, c, a in stops)
    return f'<defs><linearGradient id="{i}" x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}">{st}</linearGradient></defs>', f"url(#{i})"


def vgrad(x, y, w, h, c1, c2, rx=0):
    d, u = grad([(0, c1, 1), (1, c2, 1)])
    return d + rect(x, y, w, h, u, rx)


def glow(x, y, r, col=LAMP, o=0.8):
    _ids[0] += 1
    i = f"r{_ids[0]}"
    return (f'<defs><radialGradient id="{i}"><stop offset="0" stop-color="{col}" stop-opacity="{o}"/><stop offset=".45" stop-color="{col}" stop-opacity="{o*.35:.2f}"/>'
            f'<stop offset="1" stop-color="{col}" stop-opacity="0"/></radialGradient></defs>' + circ(x, y, r, f"url(#{i})"))


def svg(body, w=W, h=H, vignette=True):
    v = ""
    if vignette:
        v = (f'<defs><radialGradient id="vig" cx=".5" cy=".48" r=".72"><stop offset=".6" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#05040a" stop-opacity=".48"/></radialGradient></defs>'
             f'<rect width="{w}" height="{h}" fill="url(#vig)"/>')
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}">{body}{v}</svg>'


# ------------------------------------------------------------------ sky, sea, land
def sky(c1, c2, h=H):
    return vgrad(0, 0, W, h, c1, c2)


def cloud(x, y, s, col, o=1.0, seed=1):
    r = R(seed)
    b = ell(0, 20, 190, 38, col)
    for i in range(9):
        cx = -150 + i * 38 + r.uniform(-12, 12)
        rr = 30 + 38 * math.sin((i + .6) / 9.6 * math.pi) + r.uniform(-8, 8)
        b += circ(cx, 10 - rr * .35, rr, col)
    return g(b, x, y, s, e=op(o))


def clouds(seed, n, y1, y2, cols, s1=.7, s2=1.8, o=1.0, w=W):
    r = R(seed)
    return "".join(cloud(r.uniform(0, w), r.uniform(y1, y2), r.uniform(s1, s2), r.choice(cols), o, seed + i) for i in range(n))


def waves(y1, y2, col, seed, n=130, o=.6, amp=1.0):
    r = R(seed)
    b = ""
    for _ in range(n):
        t = r.random() ** 1.2
        y = y1 + t * (y2 - y1); x = r.uniform(-50, W); l = (22 + 90 * t) * amp
        b += path(f"M{x:.0f} {y:.0f} q{l/2:.0f} {-l*.16:.0f} {l:.0f} 0", "none", col, round(2 + 4 * t, 1), op(f"{o * r.uniform(.5, 1):.2f}"))
    return b


def sea(y, c1, c2, wave, seed=5, o=.55, n=130):
    return vgrad(0, y, W, H - y, c1, c2) + waves(y + 10, H, wave, seed, n, o)


def swell(y, amp, col, seed, step=170, foam=None):
    """A band of waves with crests, filled down to the bottom."""
    r = R(seed)
    d = f"M-80 {H} L-80 {y}"
    crests = []
    x = -80
    while x < W + 100:
        st = step * r.uniform(.8, 1.3); a = amp * r.uniform(.7, 1.3)
        d += f" Q{x + st*.55:.0f} {y - a:.0f} {x + st*.68:.0f} {y - a*.9:.0f} Q{x + st*.72:.0f} {y - a*.1:.0f} {x + st:.0f} {y:.0f}"
        crests.append((x + st * .62, y - a * .82, a))
        x += st
    d += f" L{x:.0f} {H} Z"
    b = path(d, col)
    if foam:
        for cx, cy, a in crests:
            b += path(f"M{cx - a*1.1:.0f} {cy + a*.35:.0f} Q{cx - a*.2:.0f} {cy - a*.25:.0f} {cx + a*.35:.0f} {cy:.0f} q{a*.2:.0f} {a*.2:.0f} {a*.05:.0f} {a*.5:.0f}", "none", foam, max(3, a * .2), op(.85))
            b += "".join(circ(cx + r.uniform(-a, a*.8), cy + r.uniform(-a*.7, a*.3), r.uniform(2, 5), foam, op(.7)) for _ in range(5))
    return b


def stones(y, c1, c2, seed=2):
    """A paved quay from y down."""
    r = R(seed)
    b = vgrad(0, y, W, H - y, c1, c2)
    row, h = y + 6, 18
    while row < H:
        x = -r.uniform(0, 60)
        while x < W:
            w = h * r.uniform(1.7, 2.8)
            b += rect(x, row, w - 5, h - 5, "#000", 6, op(f"{r.uniform(.05, .17):.2f}"))
            x += w
        row += h; h = h * 1.17
    return b


def rain(seed, n=420, o=.45, col="#cfd8df", slant=16, length=60):
    r = R(seed)
    return "".join(line(x := r.uniform(-60, W + 60), y := r.uniform(-60, H), x - slant * r.uniform(.8, 1.2), y + length * r.uniform(.6, 1.4), col, r.choice((1.5, 2, 2.5)), op(f"{o * r.uniform(.4, 1):.2f}")) for _ in range(n))


def stars_water(seed, n, y1, y2, col, o=.8, x1=0, x2=W):
    r = R(seed)
    return "".join(ell(r.uniform(x1, x2), r.uniform(y1, y2), r.uniform(3, 16), r.uniform(1, 3), col, op(f"{r.uniform(.2, o):.2f}")) for _ in range(n))


# ------------------------------------------------------------------ ships and things
def mast(x, y, h, col, yards=2, w=7):
    b = line(x, y, x, y - h, col, w)
    for i in range(yards):
        yy = y - h * (.82 - i * .27); l = h * (.14 + .06 * i)
        b += line(x - l, yy, x + l, yy, col, w * .55)
    b += line(x, y - h, x - h * .3, y, col, 1.6, op(.8)) + line(x, y - h, x + h * .3, y, col, 1.6, op(.8))
    return b


def hull(x, y, l, h, col, masts=2, mh=260, rail=None):
    b = "".join(mast(x + l * (i + 1) / (masts + 1), y - h * .8, mh * (1 - .12 * (i % 2)), col) for i in range(masts))
    b += path(f"M{x} {y - h} Q{x + l*.5} {y - h*.72} {x + l} {y - h*1.12} L{x + l*.93} {y} L{x + l*.08} {y} Z", col)
    if rail:
        b += path(f"M{x + 6} {y - h*.78} Q{x + l*.5} {y - h*.52} {x + l - 8} {y - h*.86}", "none", rail, 4, op(.7))
    return b


def steamer(x, y, s=1.0, col="#232831", band="#8c3b2c", smoke=True):
    b = path("M0 -110 L620 -135 L585 0 L40 0 Z", col) + path("M14 -62 L605 -78", "none", band, 14)
    b += rect(170, -180, 250, 66, "#c9bfa6") + "".join(rect(188 + i * 34, -163, 16, 18, "#3a3f48") for i in range(7))
    for i, fx in enumerate((230, 330)):
        b += rect(fx, -295, 46, 118, col) + rect(fx, -280, 46, 28, band)
        if smoke:
            b += "".join(circ(fx + 24 + k * 34 + k * k * 3, -325 - k * 30, 24 + k * 13, "#6f675d", op(f"{.55 - k*.09:.2f}")) for k in range(5))
    b += mast(70, -112, 240, col, 1, 6) + mast(540, -130, 260, col, 1, 6)
    b += "".join(circ(70 + i * 48, -40 - i * .8, 7, "#c9bfa6", op(.55)) for i in range(11))
    return g(b, x, y, s)


def crane(x, y, s=1.0, col="#2a2c33"):
    return g(line(0, 0, 40, -330, col, 14) + line(90, 0, 40, -330, col, 14) + line(15, -120, 76, -120, col, 8) + line(40, -330, 330, -250, col, 11) + line(40, -400, 330, -250, col, 3)
             + line(40, -400, 40, -330, col, 8) + line(312, -255, 312, -120, col, 3) + rect(282, -120, 62, 48, col, 6), x, y, s)


def sacks(x, y, s=1.0, col="#7a6647", n=3):
    b = ""
    for row in range(n):
        for i in range(n - row):
            cx = i * 92 + row * 46; cy = -row * 46
            b += path(f"M{cx} {cy} q-8 -50 30 -52 l40 0 q36 4 26 52 Z", col) + path(f"M{cx + 20} {cy - 46} q26 10 52 0", "none", "#000", 3, op(.25))
    return g(b, x, y, s)


def barrel(x, y, s=1.0, col="#5a4330"):
    return g(path("M-36 0 C-52 -34 -52 -66 -36 -100 L36 -100 C52 -66 52 -34 36 0 Z", col) + line(-46, -74, 46, -74, INK, 6, op(.6)) + line(-46, -28, 46, -28, INK, 6, op(.6)) + ell(0, -100, 36, 9, "#7a5e43"), x, y, s)


def crates(x, y, s=1.0, col="#6b533a"):
    b = ""
    for cx, cy in ((0, 0), (104, 0), (52, -84)):
        b += rect(cx, cy - 82, 100, 82, col, 3) + rect(cx + 6, cy - 76, 88, 70, "none", 0, f'stroke="{INK}" stroke-opacity=".35" stroke-width="5"') + line(cx + 8, cy - 74, cx + 92, cy - 8, INK, 5, op(.3))
    return g(b, x, y, s)


def post(x, y, s=1.0, col="#4b4842"):
    return g(path("M-30 0 L-24 -74 Q0 -96 24 -74 L30 0 Z", col) + ell(0, -76, 25, 9, "#68645a"), x, y, s)


def bales(x, y, s=1.0, col="#8a7a5a"):
    b = ""
    for cx, cy in ((0, 0), (118, 6)):
        b += rect(cx - 55, cy - 80, 110, 80, col, 12) + line(cx - 20, cy - 80, cx - 20, cy, INK, 5, op(.45)) + line(cx + 22, cy - 80, cx + 22, cy, INK, 5, op(.45)) + line(cx - 55, cy - 40, cx + 55, cy - 40, INK, 5, op(.45))
    return g(b, x, y, s)


def boat(x, y, s=1.0, col="#241a14", rim="#6b4d33", rot=0, inner=True):
    """A rowing boat; (x, y) is the middle of the gunwale, stern on the left, 560 long."""
    b = ""
    if inner:
        b += path("M-285 -14 Q0 26 290 -34 Q0 -8 -285 -14 Z", "#100c0a")
    b += path("M-285 -14 Q0 34 290 -34 Q245 72 150 82 L-210 82 Q-268 66 -285 -14 Z", col)
    b += path("M-285 -14 Q0 34 290 -34", "none", rim, 10) + path("M-264 34 Q0 66 260 22", "none", rim, 4, op(.6))
    return g(b, x, y, s, rot=rot)


def oar(x1, y1, x2, y2, col="#7a5a3a", w=9):
    a = math.degrees(math.atan2(y2 - y1, x2 - x1))
    return line(x1, y1, x2, y2, col, w) + g(ell(0, 0, 44, 13, col), x2, y2, rot=round(a, 1))


def lantern(x, y, s=1.0, col=LAMP, halo=70):
    return glow(x, y, halo * s, col, .75) + circ(x, y, 8 * s, "#fff4d8")


def reflection(x, y, h, col, seed=1, w=26, o=.7):
    r = R(seed)
    return "".join(ell(x + r.uniform(-w * .4, w * .4), y + i, r.uniform(w * .3, w) * (1 - i / h * .5), 2.6, col, op(f"{o * (1 - i / h):.2f}")) for i in range(6, int(h), 11))


def house(x, y, s=1.0, wall="#7b5d3f", roof="#b08b4f", lit=False):
    b = rect(-90, -110, 180, 110, wall) + "".join(line(-90, -110 + i * 22, 90, -110 + i * 22, INK, 2.5, op(.3)) for i in range(1, 5))
    b += poly([(-118, -104), (0, -196), (118, -104)], roof) + poly([(-90, -110), (0, -178), (90, -110)], roof)
    for wx in (-58, 20):
        b += rect(wx, -78, 38, 40, LAMP if lit else "#2d3340") + line(wx + 19, -78, wx + 19, -38, wall, 5) + rect(wx - 5, -84, 48, 7, CREAM, 0, op(.7))
    return g(b, x, y, s)


def birch(x, y, s=1.0, seed=1, leaf="#6f8a3c"):
    r = R(seed)
    b = path("M-7 0 L-3 -230 L4 -230 L9 0 Z", "#e6e0cf") + "".join(line(-6, -i, -6 + r.uniform(5, 12), -i - 2, INK, 4, op(.6)) for i in range(18, 190, 26))
    b += "".join(ell(r.uniform(-55, 55), r.uniform(-300, -150), r.uniform(20, 40), r.uniform(26, 48), leaf, op(.88)) for _ in range(15))
    return g(b, x, y, s)


def note(x, y, s=1.0, rot=0, col="#d8c7a2", mark="#9c4a2e"):
    b = rect(-62, -34, 124, 68, col, 4) + rect(-52, -26, 104, 52, "none", 0, f'stroke="{mark}" stroke-width="3"')
    b += ell(0, 0, 20, 17, mark, op(.55)) + line(-42, -12, -26, -12, mark, 4) + line(-42, 12, -26, 12, mark, 4) + line(26, -12, 42, -12, mark, 4) + line(26, 12, 42, 12, mark, 4)
    return g(b, x, y, s, rot=rot)


RAINBOW = [("#d9c7b0", "#8c3b46"), ("#cbd3c0", "#4e6b58"), ("#d8c8c8", "#6b4a7a"), ("#e0cfa6", "#9c6a2e")]


# ------------------------------------------------------------------ people
# A figure is drawn from joints in units where a standing man is about 300 high, the feet at y = 0, facing right.
POSES = {
    "stand": dict(head=(4, -276), neck=(0, -250), hip=(0, -146), knee1=(-14, -74), foot1=(-24, -4), knee2=(16, -74), foot2=(24, -4), el1=(-26, -196), ha1=(-26, -140), el2=(28, -196), ha2=(34, -142)),
    "stalk": dict(head=(30, -266), neck=(18, -242), hip=(-4, -144), knee1=(-26, -74), foot1=(-58, -6), knee2=(34, -80), foot2=(44, -4), el1=(-30, -204), ha1=(-16, -162), el2=(-16, -194), ha2=(-24, -158)),
    "walk": dict(head=(16, -272), neck=(10, -247), hip=(0, -146), knee1=(-24, -76), foot1=(-54, -8), knee2=(30, -78), foot2=(48, -4), el1=(-22, -196), ha1=(-38, -148), el2=(34, -198), ha2=(56, -158)),
    "carry": dict(head=(62, -224), neck=(42, -214), hip=(-8, -138), knee1=(-26, -70), foot1=(-52, -4), knee2=(28, -74), foot2=(34, -4), el1=(0, -230), ha1=(24, -262), el2=(36, -222), ha2=(62, -258)),
    "sit": dict(head=(14, -200), neck=(6, -176), hip=(-14, -80), knee1=(52, -96), foot1=(66, -4), knee2=(60, -84), foot2=(92, -4), el1=(0, -120), ha1=(44, -100), el2=(30, -124), ha2=(62, -102)),
    "ground": dict(head=(10, -140), neck=(0, -117), hip=(-14, -20), knee1=(48, -80), foot1=(88, -8), knee2=(62, -54), foot2=(118, -6), el1=(-6, -66), ha1=(34, -62), el2=(24, -70), ha2=(60, -78)),
    "row": dict(head=(26, -194), neck=(14, -172), hip=(-18, -74), knee1=(34, -104), foot1=(74, -42), knee2=(46, -94), foot2=(88, -40), el1=(8, -108), ha1=(66, -112), el2=(32, -112), ha2=(80, -112)),
    "kneel": dict(head=(54, -178), neck=(36, -160), hip=(-14, -80), knee1=(18, -8), foot1=(-52, -6), knee2=(34, -8), foot2=(-30, -4), el1=(66, -118), ha1=(104, -140), el2=(78, -104), ha2=(116, -122)),
    "recoil": dict(head=(-62, -170), neck=(-46, -152), hip=(-6, -54), knee1=(46, -78), foot1=(86, -6), knee2=(56, -44), foot2=(118, -4), el1=(-84, -92), ha1=(-96, -10), el2=(-4, -174), ha2=(-34, -224)),
    "throw": dict(head=(22, -266), neck=(12, -242), hip=(-8, -142), knee1=(-40, -76), foot1=(-70, -4), knee2=(34, -80), foot2=(46, -4), el1=(52, -206), ha1=(90, -200), el2=(-40, -262), ha2=(-70, -302)),
    "run": dict(head=(62, -244), neck=(44, -224), hip=(0, -138), knee1=(-46, -92), foot1=(-104, -66), knee2=(56, -82), foot2=(40, -4), el1=(0, -184), ha1=(-40, -208), el2=(84, -178), ha2=(106, -224)),
    "reach": dict(head=(14, -270), neck=(8, -246), hip=(-2, -144), knee1=(-20, -74), foot1=(-34, -4), knee2=(20, -74), foot2=(32, -4), el1=(-20, -196), ha1=(-18, -146), el2=(52, -206), ha2=(96, -214)),
    "hold_head": dict(head=(-2, -268), neck=(-4, -243), hip=(0, -144), knee1=(-18, -74), foot1=(-40, -4), knee2=(24, -72), foot2=(34, -4), el1=(-38, -222), ha1=(-22, -272), el2=(26, -196), ha2=(18, -232)),
    "back": dict(head=(0, -278), neck=(0, -252), hip=(0, -148), knee1=(-18, -74), foot1=(-30, -4), knee2=(18, -74), foot2=(30, -4), el1=(-40, -194), ha1=(-40, -138), el2=(40, -194), ha2=(40, -138)),
}


def man(x, y, s=1.0, pose="stand", who="chelkash", flip=1, rot=0, col="#171419", rim=None):
    j = dict(POSES[pose])
    stocky = who in ("gavrila", "docker", "guard", "peasant")
    tw, lw, aw = (62, 34, 24) if stocky else (42, 24, 17)
    if who == "guard":
        tw = 70
    trouser = col
    if who in ("woman",):
        tw, lw, aw = 40, 20, 15
    limbs = lambda c, extra: (
        pl([j["hip"], j["knee1"], j["foot1"]], c, lw + extra) + pl([j["neck"], j["el1"], j["ha1"]], c, aw + extra)
        + pl([j["neck"], j["hip"]], c, tw + extra) + pl([j["hip"], j["knee2"], j["foot2"]], c, lw + extra)
        + pl([j["neck"], j["el2"], j["ha2"]], c, aw + extra))
    b = (limbs(rim, 7) if rim else "") + limbs(trouser, 0)
    hx, hy = j["head"]
    hr = 27 if stocky else 24
    front = pose != "back"
    head = circ(hx, hy, hr, col)
    if front:
        if who in ("chelkash", "boots"):
            head += path(f"M{hx + 18} {hy - 10} q26 8 16 22 l-14 0 Z", col)                      # hooked nose
            head += path(f"M{hx + 22} {hy + 11} q24 -2 28 24 q-18 -13 -34 -10 Z", col)           # long moustache
            head += path(f"M{hx - 22} {hy - 8} l-10 -10 l11 -1 l-5 -13 l15 5 l3 -13 l11 10 l12 -9 l2 12 l10 1 l-8 11 Z", col)
        elif who == "gavrila":
            head += path(f"M{hx - 30} {hy - 12} q4 -30 34 -28 q22 2 24 22 l20 6 q-4 8 -22 5 Z", col) + circ(hx + 24, hy + 3, 6, col)
        elif who in ("guard",):
            head += rect(hx - 28, hy - 38, 54, 20, col, 6) + path(f"M{hx + 20} {hy - 20} l24 6 l-26 3 Z", col) + path(f"M{hx + 12} {hy + 12} q22 -4 30 12 q-16 -4 -28 2 Z", col)
        elif who == "woman":
            head += path(f"M{hx - 28} {hy + 28} q-8 -66 34 -58 q30 6 20 42 q-14 -30 -34 -14 Z", col)
        elif who == "peasant":
            head += path(f"M{hx + 2} {hy + 14} q30 4 22 46 q-24 -4 -30 -30 Z", col)
    elif who == "gavrila":
        head += rect(hx - 29, hy - 34, 58, 22, col, 10)
    b += ((circ(hx, hy, hr + 3.5, rim)) if rim else "") + head
    if who == "woman":
        b += path(f"M{j['hip'][0] - 24} {j['hip'][1] - 20} L{j['hip'][0] + 24} {j['hip'][1] - 20} L{j['hip'][0] + 66} -6 L{j['hip'][0] - 66} -6 Z", col)
    if who == "gavrila":
        for f in ("foot1", "foot2"):
            b += ell(j[f][0] + 9, j[f][1] + 2, 22, 11, col)
    elif who == "guard" or who == "boots":
        for f in ("foot1", "foot2"):
            b += ell(j[f][0] + 10, j[f][1] + 1, 24, 12, col)
    else:
        for f in ("foot1", "foot2"):
            b += ell(j[f][0] + 8, j[f][1] + 3, 18, 8, col)
    for h_ in ("ha1", "ha2"):
        b += circ(j[h_][0], j[h_][1], aw * .55, col)
    return g(b, x, y, s, flip, rot)


def lying(x, y, s=1.0, who="gavrila", col="#171419", rim=None):
    """A man lying on his back, head to the left; (x, y) is the middle of the ground under him."""
    stocky = who == "gavrila"
    tw, lw, aw = (60, 34, 23) if stocky else (44, 25, 18)
    def part(c, e):
        return (pl([(-70, -34), (20, -26), (80, -44), (140, -10)], c, lw + e) + pl([(-80, -38), (24, -28)], c, tw + e) + pl([(20, -26), (96, -16), (158, -10)], c, lw + e)
                + pl([(-70, -40), (-40, -6), (10, -8)], c, aw + e) + circ(-122, -42, 27 + e / 2, c))
    b = (part(rim, 7) if rim else "") + part(col, 0)
    if who == "gavrila":
        b += ell(146, -14, 14, 22, col) + ell(164, -14, 12, 20, col)
    else:
        b += path("M-128 -64 q8 -28 20 -4 Z", col) + path("M-112 -62 q26 -14 38 6 q-22 -8 -32 4 Z", col)
    return g(b, x, y, s)


def pipe(x, y, s=1.0):
    return g(line(0, 0, 34, 10, "#3a2a1c", 7) + rect(28, -8, 18, 24, "#3a2a1c", 4) + "".join(circ(44 + i * 10 + i * i, -30 - i * 28, 9 + i * 5, "#d8d3c6", op(f"{.4 - i*.07:.2f}")) for i in range(5)), x, y, s)


# ------------------------------------------------------------------ the pictures
DAY1, DAY2 = "#8f9fa8", "#dcc899"


def day_port(seed, horizon=520):
    b = sky(DAY1, DAY2, horizon + 20) + glow(1270, 130, 330, "#fff1c4", .85) + circ(1270, 130, 46, "#fff3cf")
    r = R(seed)
    for _ in range(26):
        x = r.uniform(0, W)
        b += mast(x, horizon, r.uniform(110, 260), "#6d6a66", 2, 4)
    b += "".join(rect(i * 118 + r.uniform(-20, 20), horizon - r.uniform(30, 80), 100, 90, "#8b8274", 0, op(.75)) for i in range(14))
    return b


P = {}
def pic(f):
    P[f.__name__[1:]] = f
    return f


@pic
def _01_harbour():
    b = day_port(1) + sea(520, "#7c8d77", "#40584f", "#cfd9bf", 11, .5)
    b += steamer(60, 640, .92) + steamer(1000, 590, .66, "#2d333c", "#7c4a30")
    b += hull(640, 700, 380, 62, "#2b241f", 2, 330, "#a58a62") + hull(1120, 790, 500, 80, "#221c19", 2, 420, "#a58a62")
    b += boat(520, 790, .55) + reflection(300, 650, 200, "#232831", 3, 120, .4) + reflection(830, 710, 150, "#2b241f", 4, 90, .45)
    b += "".join(circ(120 + i * 190, 300 + 40 * math.sin(i), 120, "#d9c79c", op(.16)) for i in range(9))
    return b


@pic
def _02_porters():
    b = day_port(2, 470) + sea(470, "#728472", "#4a6055", "#c6d0b4", 12, .4, 60)
    b += steamer(760, 640, 1.42, "#242a34")
    b += stones(660, "#a38f6c", "#6e5d45")
    b += path("M300 760 L900 520 L940 545 L350 800 Z", "#5d462f") + "".join(line(330 + i * 55, 770 - i * 22, 370 + i * 55, 786 - i * 22, "#34281c", 6) for i in range(11))
    for i, (x, y, s) in enumerate([(150, 850, .95), (330, 780, .85), (480, 718, .76), (620, 660, .68), (752, 607, .6), (858, 562, .54)]):
        b += man(x, y, s, "carry", "docker", col="#211b18")
        b += g(path("M-62 0 q-10 -56 34 -66 q70 -14 96 18 q16 32 -14 52 Z", "#8d774f"), x + 20 * s, y - 232 * s, s * 1.05)
    b += sacks(1200, 860, 1.15) + sacks(40, 700, .7)
    return b


@pic
def _03_noon_bell():
    b = day_port(3) + sea(520, "#7d8e79", "#4d665a", "#d9e2c8", 13, .55, 70)
    b += steamer(880, 590, .7, smoke=False) + stones(650, "#ab9773", "#74634a")
    wood = "#3b2c20"
    b += rect(370, 190, 30, 560, wood) + rect(620, 190, 30, 560, wood) + rect(340, 170, 340, 34, wood) + poly([(320, 176), (510, 80), (700, 176)], "#5a3f2a")
    b += path("M440 420 C448 400 458 330 470 285 Q510 230 550 285 C562 330 572 400 580 420 Q510 440 440 420 Z", "#a87b34") + ell(510, 421, 72, 14, "#6f4f1e")
    b += rect(496, 204, 28, 44, wood) + circ(510, 448, 15, "#3a2a14") + line(510, 448, 600, 640, "#2a211a", 5) + circ(466, 300, 12, "#e5c276", op(.7))
    for k in (1, 2, 3):
        b += path(f"M{420 - k*55} {300 - k*20} q-38 {55 + k*12} 0 {110 + k*40}", "none", "#fff0c4", 6, op(f"{.7 - k*.17:.2f}")) + path(f"M{600 + k*55} {300 - k*20} q38 {55 + k*12} 0 {110 + k*40}", "none", "#fff0c4", 6, op(f"{.7 - k*.17:.2f}"))
    b += man(890, 770, .8, "ground", "docker") + man(1030, 780, .82, "ground", "docker", flip=-1) + man(1250, 800, .88, "ground", "docker") + man(1430, 790, .84, "ground", "docker", flip=-1)
    b += crates(1100, 740, .6) + ell(960, 800, 26, 10, "#a8762f") + ell(1340, 815, 30, 11, "#a8762f") + man(150, 780, .75, "walk", "docker")
    return b


@pic
def _04_chelkash():
    b = day_port(4, 480) + sea(480, "#7a8b76", "#51685c", "#d2dcc2", 14, .45, 60)
    b += steamer(20, 560, .55, smoke=False) + hull(1180, 575, 380, 50, "#4a4440", 2, 300)
    b += stones(600, "#b29c74", "#6d5c43")
    b += sacks(70, 760, 1.0) + crates(1300, 730, .9) + barrel(1240, 735, 1.0) + crane(1180, 640, .9, "#4c4742")
    b += ell(800, 852, 210, 24, "#3a2f22", op(.4))
    b += man(790, 850, 1.9, "stalk", "chelkash", col="#1b1517")
    b += line(760, 322, 786, 336, "#9fb25a", 5) + ell(754, 318, 16, 9, "#7f9a46")
    b += man(300, 745, .6, "ground", "docker", col="#3a302a") + man(420, 750, .62, "ground", "docker", flip=-1, col="#3a302a") + man(1090, 735, .6, "ground", "docker", col="#3a302a")
    return b


@pic
def _05_gates():
    b = sky("#9aa6a8", "#d8c496") + glow(220, 120, 300, "#fff1c4", .7)
    b += "".join(mast(80 + i * 130, 640, 300 + 40 * (i % 3), "#837c72", 2, 4) for i in range(12))
    stone = "#6a604f"
    b += rect(0, 330, 360, 400, stone) + rect(1240, 330, 360, 400, stone)
    for x0 in (0, 1240):
        b += "".join(rect(x0 + (i % 2) * 40 + k * 90, 345 + i * 48, 78, 38, "#000", 4, op(.1)) for i in range(8) for k in range(4))
    for x0 in (360, 1180):
        b += rect(x0, 250, 60, 480, "#4d453a") + circ(x0 + 30, 240, 34, "#4d453a")
    b += "".join(line(430 + i * 38, 330, 430 + i * 38, 690, "#2c2a28", 9) for i in range(6)) + line(420, 380, 640, 380, "#2c2a28", 12) + line(420, 650, 640, 650, "#2c2a28", 12)
    b += "".join(line(960 + i * 38, 330, 960 + i * 38, 690, "#2c2a28", 9) for i in range(6)) + line(950, 380, 1170, 380, "#2c2a28", 12) + line(950, 650, 1170, 650, "#2c2a28", 12)
    b += stones(700, "#a8936f", "#6b5a42")
    b += man(640, 840, 1.55, "reach", "chelkash")
    b += man(950, 840, 1.55, "reach", "guard", flip=-1, col="#223326")
    b += line(938, 650, 1010, 720, "#c0a35a", 9) + circ(932, 644, 9, GOLD)
    b += "".join(circ(946, 560 + i * 26, 6, GOLD) for i in range(4))
    return b


@pic
def _06_tavern_door():
    b = sky("#a4adaa", "#d6c18f")
    b += rect(0, 120, 760, 580, "#8a5f43") + "".join(rect((i % 2) * 38 + k * 84, 135 + i * 36, 74, 28, "#000", 3, op(.1)) for i in range(15) for k in range(9))
    b += rect(0, 96, 780, 34, "#54382a")
    for wx in (60, 560):
        b += rect(wx, 230, 130, 170, "#3a2a24") + rect(wx + 12, 242, 106, 146, "#5a4a3a") + line(wx + 65, 242, wx + 65, 388, "#3a2a24", 9) + line(wx + 12, 315, wx + 118, 315, "#3a2a24", 9)
    b += rect(280, 380, 190, 320, "#241813") + rect(300, 400, 150, 300, "#c4832f", 0, op(.55)) + rect(300, 400, 74, 300, "#4a2f22")
    b += rect(260, 300, 230, 60, "#33241c", 6) + g(path("M-22 -26 L22 -26 L14 12 L-14 12 Z", GOLD) + rect(-4, 12, 8, 14, GOLD), 375, 330)
    b += "".join(mast(860 + i * 105, 560, 240 + 50 * (i % 2), "#7d776c", 2, 4) for i in range(7))
    b += stones(690, "#aa9570", "#6e5d44")
    # loaded carts coming out of the harbour
    for cx, cy, s in ((1390, 700, .9), (1110, 660, .62)):
        cart = rect(-170, -110, 260, 40, "#4a3424") + sacks(-165, -105, .88, "#7e6a48", 3) + circ(-110, -50, 52, "none", 'stroke="#2a1d14" stroke-width="14"') + circ(60, -50, 52, "none", 'stroke="#2a1d14" stroke-width="14"')
        cart += path("M90 -90 L170 -110 M170 -110 q40 -70 70 -60 q30 8 24 36 l-30 4 q-14 40 -30 40 l-70 6 Z", "#2e221a", "#2e221a", 10)
        cart += "".join(line(lx, -45, lx + d, 8, "#2e221a", 14) for lx, d in ((150, -10), (176, 14), (214, -8), (236, 16)))
        b += g(cart, cx, cy, s)
    b += "".join(circ(1000 + i * 75, 690 - 22 * math.sin(i), 60, "#d9c496", op(.28)) for i in range(8))
    b += post(640, 830, 1.5) + man(634, 836, 1.35, "sit", "chelkash")
    return b


@pic
def _07_lad():
    b = sky("#9caab0", "#ddca9a")
    b += "".join(mast(120 + i * 150, 560, 260 + 60 * (i % 3), "#8a8478", 2, 4) for i in range(10)) + rect(0, 470, W, 130, "#8d8271")
    b += stones(600, "#b29d76", "#715f45") + rect(0, 735, W, 18, "#5d5040")
    b += post(470, 800, 1.5) + man(465, 806, 1.35, "sit", "chelkash")
    b += post(1030, 800, 1.5) + man(1070, 842, 1.7, "ground", "gavrila", flip=-1, col="#1f2f4a")
    b += g(path("M-60 0 q-26 -90 40 -100 q80 -8 76 50 q0 40 -30 50 Z", "#7a6244") + path("M-30 -92 q40 40 70 10", "none", "#3a2d1c", 7), 1250, 840)
    b += g(path("M-170 0 Q-30 -86 170 -34 L196 -2 Q20 -40 -150 22 Z", "#c9a653") + "".join(line(-140 + i * 36, -2 - 40 * math.sin((i + .6) / 9 * math.pi) + 14, -122 + i * 36, -28 - 34 * math.sin((i + .6) / 9 * math.pi), "#6f5424", 6) for i in range(9))
             + path("M-150 8 Q0 -52 180 -16", "none", "#4a3820", 4), 1400, 850)
    return b


@pic
def _08_harvest():
    r = R(8)
    b = sky("#7fa0bc", "#f0d9a0") + glow(800, 330, 420, "#ffe9a8", .9) + circ(800, 330, 70, "#fff0c0")
    b += path("M0 430 Q400 390 820 430 T1600 420 L1600 900 L0 900 Z", "#b9953f")
    b += vgrad(0, 470, W, 430, "#caa346", "#8a6a24")
    for _ in range(900):
        t = r.random(); y = 470 + t * 430; x = r.uniform(0, W); h = 10 + 52 * t
        b += line(x, y, x + r.uniform(-6, 6), y - h, r.choice(("#e0bd62", "#f0d27c", "#a8832f")), 1.5 + 2 * t, op(.85))
    b += path("M0 900 L420 900 L760 470 L700 470 Z", "#9a7a30")
    for x, y, s in ((420, 760, 1.15), (640, 640, .78), (760, 570, .52)):
        b += man(x, y, s, "walk", "peasant", col="#3a2a18")
        b += g(line(-10, -20, 90, -170, "#4a3418", 8) + path("M-10 -20 q60 34 130 6 q-70 8 -122 -22 Z", "#d9dde0"), x + 40 * s, y - 10 * s, s)
    for x, y, s in ((1080, 650, .8), (1260, 720, 1.1), (1450, 640, .75), (960, 560, .45)):
        b += g("".join(line(0, -10, dx, -150, "#e8c66c", 9) for dx in range(-60, 61, 12)) + path("M-46 0 L-12 -74 L12 -74 L46 0 Z", "#d6b155") + line(-18, -66, 18, -66, "#6f5420", 10), x, y, s)
    return b


@pic
def _09_village_yard():
    b = sky("#a9b6bd", "#e3c9a0") + path("M0 520 Q500 440 900 520 T1600 500 L1600 900 L0 900 Z", "#8c8a52") + vgrad(0, 600, W, 300, "#8f8450", "#5f5434")
    b += "".join(birch(x, 560, s, i) for i, (x, s) in enumerate(((120, 1.0), (210, .8), (1480, 1.1))))
    b += house(1060, 660, 2.1, "#7b5a3a", "#9a7b46") + house(520, 590, 1.0, "#6e5239", "#8d7045")
    b += rect(40, 700, 700, 16, "#4c3a28") + rect(40, 750, 700, 16, "#4c3a28") + "".join(rect(60 + i * 62, 660, 18, 150, "#4c3a28", 4) for i in range(12))
    b += man(420, 845, 1.15, "stand", "peasant", col="#2c2018") + man(610, 850, 1.05, "stand", "woman", flip=-1, col="#7a2f2a")
    b += man(860, 860, 1.12, "stand", "gavrila", col="#1f2f4a")
    return b


@pic
def _10_bargain():
    b = sky("#98a7ad", "#e0c591") + glow(1450, 200, 360, "#ffe2a0", .8)
    b += "".join(mast(90 + i * 170, 590, 280 + 60 * (i % 2), "#8b8376", 2, 4) for i in range(10)) + rect(0, 520, W, 110, "#90826c")
    b += stones(620, "#b59d73", "#6f5c42")
    b += post(300, 820, 1.4) + post(1300, 820, 1.4)
    b += man(640, 850, 1.75, "reach", "chelkash")
    b += man(1000, 850, 1.7, "stand", "gavrila", flip=-1, col="#1f2f4a")
    b += g(path("M-10 0 q-20 -66 30 -76 q60 -6 56 36 q0 30 -22 40 Z", "#7a6244"), 1160, 840)
    return b


def table(x, y, s=1.0, col="#4a2e1e"):
    return g(rect(-170, -130, 340, 24, col, 6) + rect(-140, -108, 22, 108, col) + rect(118, -108, 22, 108, col), x, y, s)


def bottle(x, y, s=1.0, col="#5f7a58"):
    return g(path("M-20 0 L-20 -66 Q-20 -84 -8 -92 L-8 -118 L8 -118 L8 -92 Q20 -84 20 -66 L20 0 Z", col) + rect(-15, -52, 30, 26, CREAM, 0, op(.6)) + line(-11, -70, -11, -8, "#fff", 4, op(.35)), x, y, s)


def glass(x, y, s=1.0):
    return g(path("M-14 -44 L14 -44 L10 0 L-10 0 Z", "#d8e4e0", e=op(.75)) + rect(-11, -26, 22, 24, "#e9f0ee", 0, op(.5)), x, y, s)


def bowl(x, y, s=1.0):
    return g(path("M-46 -26 Q-40 6 0 6 Q40 6 46 -26 Z", "#9c4a2e") + ell(0, -26, 46, 9, "#c98a4a") + "".join(path(f"M{i} -42 q-10 -16 0 -30 t0 -30", "none", "#e8dcc4", 5, op(.35)) for i in (-18, 10)), x, y, s)


@pic
def _11_cellar_tavern():
    b = vgrad(0, 0, W, H, "#2a1c18", "#150d0c")
    for i in range(5):
        b += path(f"M{i*400 - 200} 360 Q{i*400} -40 {i*400 + 200} 360", "none", "#4a2f24", 42)
    b += "".join(rect((k % 2) * 40 + i * 86, 60 + k * 40, 74, 30, "#000", 3, op(.16)) for k in range(14) for i in range(19))
    b += rect(690, 120, 220, 130, "#1c2430") + "".join(line(720 + i * 40, 120, 720 + i * 40, 250, "#0d0a09", 9) for i in range(5)) + rect(676, 108, 248, 16, "#3a2820")
    b += glow(800, 430, 520, "#ffb45a", .5) + line(800, 0, 800, 300, "#1a100c", 5) + rect(776, 300, 48, 60, "#c7913d", 8) + lantern(800, 330, 1.3, LAMP, 130)
    b += vgrad(0, 700, W, 200, "#2a1a12", "#120b08")
    # other drinkers in the dark
    b += man(180, 760, .95, "sit", "peasant", col="#120c0b") + table(300, 760, .7, "#1e130d") + man(1390, 740, .85, "sit", "woman", flip=-1, col="#120c0b") + man(1500, 750, .85, "sit", "woman", flip=-1, col="#150d0c")
    b += "".join(circ(200 + i * 160, 380 + 60 * math.sin(i * 1.7), 110, "#cdbfae", op(.045)) for i in range(9))
    b += table(800, 840, 1.55)
    b += man(560, 880, 1.6, "sit", "chelkash", col="#0f0b0c", rim="#8a5a2e")
    b += man(1060, 880, 1.6, "sit", "gavrila", flip=-1, col="#14161f", rim="#8a5a2e")
    b += bottle(790, 640, 1.2) + glass(710, 640, 1.2) + glass(890, 640, 1.2) + bowl(650, 640, .9) + bowl(950, 640, .9)
    return b


@pic
def _12_woodpile():
    b = sky("#7d8190", "#d29a66") + rect(0, 150, 420, 590, "#6d4a36") + "".join(rect((i % 2) * 38 + k * 84, 170 + i * 36, 74, 28, "#000", 3, op(.1)) for i in range(15) for k in range(5))
    b += rect(110, 340, 150, 180, "#2a1c16") + rect(124, 354, 122, 152, "#d29a52", 0, op(.7))
    b += vgrad(0, 720, W, 180, "#8a6d4a", "#4e3c29")
    r = R(12)
    for row in range(8):
        for i in range(14 - (row > 5) * 3):
            x = 640 + i * 68 + (row % 2) * 34 + r.uniform(-5, 5); y = 720 - row * 62 + r.uniform(-4, 4)
            b += circ(x, y, 34, "#5d4129") + circ(x, y, 24, "#b98d58") + circ(x, y, 12, "#a47a48") + circ(x, y, 4, "#6d4c2c")
    b += ell(900, 830, 300, 40, "#241a2a", op(.45)) + ell(1300, 845, 130, 26, "#241a2a", op(.45))
    b += lying(840, 830, 1.5, "gavrila", "#1f2b44") + g(rect(-60, -40, 120, 20, "#6d4a2c", 8), 650, 815)
    b += man(1300, 850, 1.35, "ground", "chelkash", flip=-1) + pipe(1232, 668, 1.0)
    return b


NIGHT1, NIGHT2 = "#0a1024", "#1d2b4a"


def night(seed, horizon=470, c1=NIGHT1, c2=NIGHT2, cl=True):
    b = sky(c1, c2, horizon + 10)
    if cl:
        b += clouds(seed, 14, 40, horizon - 150, ("#16203a", "#1a2542", "#121a31"), .8, 1.9, .95)
    return b


def far_ships(seed, y, n=7, lamps=True, col="#080c16"):
    r = R(seed)
    b = ""
    for i in range(n):
        x = i * (W / n) + r.uniform(0, 60); l = r.uniform(150, 260); mh = r.uniform(150, 290)
        b += hull(x, y + r.uniform(-8, 12), l, r.uniform(30, 52), col, 2, mh)
        if lamps:
            lx = x + l / 3; c = r.choice((LAMP, "#ff8a6a", "#9ae0a8", LAMP))
            ly = y - mh * r.uniform(.75, .95)
            b += lantern(lx, ly, .8, c, 46) + reflection(lx, y + 10, r.uniform(110, 300), c, seed + i, 20, .75)
    return b


def night_sea(y, seed=3, o=.3):
    return vgrad(0, y, W, H - y, "#132038", "#05080f") + waves(y + 12, H, "#52709a", seed, 110, o)


def pair_in_boat(x, y, s=1.0, rim="#5a77a8", oars=True, glowing=True, g_pose="row", c_pose="sit"):
    """Chelkash in the stern (left) with the steering oar, Gavrila amidships facing him, rowing."""
    b = man(-175, 56, .98, c_pose, "chelkash", col="#0a0c14", rim=rim)
    b += man(70, 58, 1.0, g_pose, "gavrila", flip=-1, col="#0d1020", rim=rim)
    b += boat(0, 0, 1.0, "#171210", "#5d4a3a")
    if oars:
        b += oar(-6, -54, 150, 118) + oar(-128, -4, -370, 108, w=8)
        if glowing:
            b += glow(150, 118, 100, BLUEFIRE, .8) + glow(-370, 110, 80, BLUEFIRE, .7)
    return g(b, x, y, s)


@pic
def _13_night_boat():
    b = night(13) + night_sea(470) + far_ships(131, 500, 6)
    for x, l in ((-60, 560), (1120, 560)):
        b += hull(x, 720, l, 190, "#0a0d17", 2, 520, "#33405e")
    b += lantern(480, 520, 1.1) + reflection(480, 726, 170, LAMP, 5, 34, .6) + lantern(1140, 505, .9) + reflection(1140, 726, 160, LAMP, 6, 28, .5)
    b += path("M505 545 Q580 700 610 738", "none", "#8a7a5a", 5)
    b += pair_in_boat(840, 750, 1.05, oars=False, c_pose="sit") + oar(860, 700, 1030, 800) + reflection(840, 860, 40, "#5a77a8", 2, 200, .35)
    return b


@pic
def _14_lamps():
    b = night(14, 500) + night_sea(500, 7) + far_ships(14, 520, 8) + far_ships(140, 610, 4, True, "#05070e")
    b += stars_water(141, 190, 540, 880, "#e8c26a", .75)
    b += boat(700, 800, .75, "#06070c", "#33405e")
    return b


def sea_clouds(seed, horizon):
    b = ""
    cols = (("#5b5578", "#8a7f99", 7, horizon - 70, .9), ("#3e4a66", "#59708a", 8, horizon - 190, 1.2), ("#2c3856", "#3d4c70", 8, horizon - 320, 1.5))
    r = R(seed)
    for i, (c, rim, n, y, s) in enumerate(cols[::-1]):
        for k in range(n):
            x = k * (W / (n - 1)) + r.uniform(-80, 80); yy = y + r.uniform(-30, 30); ss = s * r.uniform(.7, 1.25)
            b += cloud(x, yy - 7, ss, rim, .9, seed + i * 20 + k) + cloud(x, yy + 3, ss, c, 1, seed + i * 20 + k)
    b += "".join(cloud(120 + k * 280, horizon - 26, .8, "#1d2845", 1, seed + 90 + k) for k in range(6))
    b += glow(700, horizon - 40, 170, "#d3b36a", .45)
    return b


@pic
def _15_open_sea():
    b = sky("#0e1630", "#5e6a8e", 560) + sea_clouds(15, 560)
    b += night_sea(560, 9, .4) + stars_water(151, 60, 575, 700, "#d3b36a", .4, 400, 1000)
    b += pair_in_boat(660, 780, .74) + stars_water(152, 55, 790, 880, BLUEFIRE, .8, 300, 660)
    return b


@pic
def _16_cordon_hail():
    b = night(16, 420) + night_sea(420, 16) + far_ships(16, 440, 5)
    b += glow(1340, 390, 190, "#ffb45a", .55) + hull(1180, 470, 330, 44, "#060810", 1, 170)
    b += man(1330, 428, .34, "reach", "guard", flip=-1, col="#060810") + lantern(1296, 358, 1.0) + reflection(1296, 478, 200, LAMP, 16, 30, .6)
    for k in (1, 2, 3):
        b += path(f"M{1220 - k*70} {330 - k*18} q-30 {34 + k*8} 0 {68 + k*28}", "none", CREAM, 5, op(f"{.55 - k*.13:.2f}"))
    b += stars_water(161, 80, 790, 880, BLUEFIRE, .85, 640, 1100)
    b += pair_in_boat(520, 740, 1.15, rim="#6f8fc0")
    return b


def wall_stone(x, y, w, h, seed=3, base="#222834"):
    r = R(seed)
    b = rect(x, y, w, h, base)
    yy = y + 4
    while yy < y + h:
        xx = x - r.uniform(0, 80)
        while xx < x + w:
            ww = r.uniform(110, 210)
            b += rect(max(xx, x), yy, min(ww - 7, x + w - max(xx, x)), 66, "#8fa0bc", 8, op(f"{r.uniform(.05, .13):.2f}"))
            xx += ww
        yy += 74
    return b + rect(x, y - 22, w, 28, "#3a4356")


@pic
def _17_mole_wall():
    b = night(17, 300) + far_ships(171, 300, 6, True)
    b += glow(900, 250, 420, "#ffb45a", .22) + wall_stone(0, 250, W, 480, 17)
    b += night_sea(722, 18, .4) + "".join(ell(i * 75 + 30, 722, 55, 9, "#2f4a3c", op(.8)) for i in range(22))
    b += man(930, 506, 1.2, "run", "chelkash", col="#05070c", rim="#6f8fc0", rot=-22)
    b += boat(640, 790, 1.05, "#14100e", "#54443a") + man(640, 840, 1.05, "sit", "gavrila", col="#0d1020", rim="#5a77a8")
    b += boat(640, 790, 1.05, "#14100e", "#54443a", inner=False) + lantern(1420, 226, 1.0) + line(1420, 232, 1420, 250, INK, 8)
    return b


@pic
def _18_black_hulk():
    b = sky("#070a14", "#2a3552", 640) + clouds(18, 13, 30, 460, ("#141b30", "#1d2742", "#10172a"), 1.2, 2.4)
    b += night_sea(620, 181, .22)
    b += path("M-40 150 Q260 190 520 130 L600 150 L560 260 L520 750 L-40 780 Z", "#030408") + path("M-40 300 Q280 330 540 262 M-40 520 Q260 548 524 490", "none", "#1c2438", 7)
    b += "".join(circ(70 + i * 105, 420 - i * 8, 16, "#10162a") for i in range(4))
    b += path("M1600 280 L1320 360 L1170 520 L1000 640 L1010 690 L1600 800 Z", "#151b2a") + path("M1600 280 L1320 360 L1170 520 L1000 640", "none", "#4a587a", 14)
    b += "".join(line(1060 + i * 60, 620 - i * 36, 1070 + i * 60, 710, "#2b3450", 3) for i in range(9))
    b += boat(780, 785, .82, "#18120f", "#5b4a3c") + man(770, 822, .82, "ground", "gavrila", col="#0e1222", rim="#6f8fc0") + boat(780, 785, .82, "#18120f", "#5b4a3c", inner=False)
    return b


@pic
def _19_bales():
    b = night(19, 120) + wall_stone(0, 130, W, 600, 19)
    b += night_sea(720, 191, .4) + glow(1250, 90, 260, "#8aa0c8", .25)
    b += man(980, 170, 1.0, "kneel", "chelkash", flip=-1, col="#04060a", rim="#6f8fc0")
    b += line(872, 38, 820, 330, "#8a7a5a", 8) + bales(760, 410, 1.0)
    b += man(560, 800, 1.3, "back", "gavrila", col="#0e1222", rim="#6f8fc0")
    b += line(590, 560, 700, 440, "#0e1222", 30) + line(540, 560, 660, 450, "#0e1222", 30)
    b += boat(820, 780, 1.4, "#14100e", "#5d4a3a", inner=False) + bales(920, 760, .85, "#6f624a")
    return b


@pic
def _20_black_barges():
    b = sky("#0b0f1c", "#1a2236", 480) + vgrad(0, 460, W, 440, "#0f1829", "#04060b")
    b += clouds(20, 8, 20, 170, ("#121928",), 1.8, 2.6, .8)
    for pts, col in ((((-60, 640), (-60, 270), (330, 300), (420, 360), (380, 650)), "#030509"), (((1180, 620), (1150, 340), (1250, 285), (1660, 250), (1660, 640)), "#030509"), (((500, 500), (520, 420), (770, 430), (800, 505)), "#070a13"), (((890, 485), (915, 425), (1080, 415), (1100, 490)), "#070a13")):
        b += poly(pts, col)
    b += mast(180, 300, 270, "#030509", 1, 9) + mast(1420, 270, 250, "#030509", 1, 9) + mast(640, 424, 190, "#070a13", 1, 5)
    b += man(1255, 288, .5, "walk", "guard", col="#010204", rim="#c8a05a") + lantern(1292, 232, 1.3, LAMP, 90) + reflection(1292, 650, 240, LAMP, 20, 34, .7)
    b += waves(530, 880, "#33476a", 201, 55, .3) + stars_water(202, 40, 770, 860, BLUEFIRE, .8, 380, 820)
    b += pair_in_boat(740, 745, .86, rim="#46618c")
    return b


@pic
def _21_searchlight():
    b = night(21, 520, "#050914", "#142140", cl=True)
    b += poly([(1250, 505), (470, -80), (800, -80)], "#7fd6ff", op(.22)) + poly([(1250, 505), (570, -80), (690, -80)], "#c9f1ff", op(.5)) + line(1250, 505, 630, -60, "#eefbff", 10)
    b += glow(1250, 505, 280, BLUEFIRE, .9)
    b += night_sea(515, 22, .3) + poly([(1250, 515), (-50, 640), (-50, 730)], "#7fd6ff", op(.3)) + stars_water(211, 150, 520, 690, "#c9f1ff", .8, 300, 1250)
    b += hull(1170, 530, 210, 36, "#03050b", 2, 130) + lantern(1250, 500, 1.6, "#dff6ff", 90)
    b += hull(90, 575, 260, 52, "#050912", 2, 270) + hull(450, 545, 180, 36, "#070c18", 3, 200)
    b += "".join(path(f"M{90 + 260*(i+1)/3} {575 - 52*.8 - 270} L{90 + 260*(i+1)/3 + 80} 530", "none", "#9fdcff", 2, op(.6)) for i in range(2))
    b += man(960, 818, 1.0, "kneel", "chelkash", flip=-1, col="#04060c", rim="#bfeaff") + man(700, 850, .95, "ground", "gavrila", col="#070b16", rim="#bfeaff", rot=-34)
    b += boat(830, 800, 1.1, "#120f0e", "#7f9ab8", inner=False)
    return b


@pic
def _22_wind_chop():
    b = sky("#141d34", "#4a5878", 470) + clouds(22, 16, 30, 360, ("#232d48", "#2f3a58", "#1c253e"), .8, 1.7, .95) + clouds(221, 5, 200, 380, ("#6d7894",), .5, 1.0, .5)
    b += vgrad(0, 460, W, 440, "#1d2c48", "#070b14")
    for i, (y, a, c) in enumerate(((520, 20, "#22334f"), (600, 30, "#1a2941"), (690, 44, "#142034"))):
        b += swell(y, a, c, 22 + i, 150 + i * 40, "#a9c4e0")
    b += pair_in_boat(800, 690, 1.05, rim="#8aa8d4", oars=True, glowing=True)
    b += swell(830, 56, "#0b1322", 29, 300, "#8fb0d0")
    return b


@pic
def _23_two_in_boat():
    b = sky("#101830", "#38466a", 480) + clouds(23, 15, 30, 380, ("#1f2842", "#2a3552", "#181f36"), .9, 1.8, .97)
    r = R(231)
    for cx, cy in ((430, 120), (1150, 230)):
        b += path(f"M{cx - 150} {cy} l60 -22 l40 -30 l55 14 l70 -18 l30 34 l55 20 l-70 14 l-34 28 l-62 -10 l-70 14 l-24 -30 Z", "#24406e") + glow(cx, cy, 110, "#4a74b4", .55) + "".join(circ(cx + dx, cy + dy, rr, "#f8f4e0") + glow(cx + dx, cy + dy, 18, "#f8f4e0", .8) for dx, dy, rr in ((-48, -6, 4.5), (36, 12, 3.5)))
    b += night_sea(475, 23, .45) + stars_water(232, 70, 500, 700, "#cfe0ff", .55)
    b += man(560, 868, 1.45, "row", "chelkash", col="#080a12", rim="#7f9cca") + man(1120, 866, 1.45, "sit", "gavrila", flip=-1, col="#0d1020", rim="#7f9cca")
    b += bales(790, 800, .85, "#5f5648") + boat(830, 800, 1.7, "#141010", "#5d4a3a", inner=False)
    b += oar(640, 704, 420, 880) + glow(420, 880, 100, BLUEFIRE, .7) + waves(850, 900, "#6f90c0", 233, 40, .5)
    return b


@pic
def _24_village_on_hill():
    b = sky("#8fb6cf", "#f5dfae") + glow(260, 220, 380, "#fff0b8", .8) + clouds(24, 5, 90, 240, ("#fff6e0",), .6, 1.1, .85)
    b += path("M0 520 Q320 380 700 400 Q1100 430 1600 740 L1600 900 L0 900 Z", "#8fa04e")
    b += path("M0 640 Q420 520 800 590 Q1100 660 1380 900 L0 900 Z", "#76893f")
    for x, y, s in ((300, 470, .75), (520, 470, .85), (760, 505, .8), (980, 580, .85), (420, 600, 1.0), (170, 560, .9)):
        b += house(x, y, s)
    b += path("M600 440 Q640 560 760 640 Q900 720 1000 900", "none", "#c8a867", 22)
    b += path("M900 900 Q1130 790 1300 780 Q1480 760 1600 800 L1600 900 Z", "#5f8fa8") + waves(800, 900, "#e8f4f8", 241, 30, .7, .6)
    for i, (x, y, s) in enumerate(((1130, 720, .9), (1210, 750, 1.05), (1300, 700, .8), (1400, 770, 1.2), (1500, 730, .9), (1060, 790, .7), (120, 760, 1.2), (60, 700, 1.0))):
        b += birch(x, y, s, 30 + i, ("#5f7f34", "#7a9444", "#6a8a3a")[i % 3])
    b += g("".join(circ(dx, dy, 34, "#3f5f2c") for dx, dy in ((0, -40), (40, -20), (-36, -16))) + "".join(circ(dx, dy, 8, "#b8402c") for dx, dy in ((-10, -40), (24, -30), (-34, -8), (8, -12))), 900, 780, 1.3)
    return b


@pic
def _25_ploughed_land():
    b = sky("#a5c2cf", "#f2d39a") + glow(1200, 360, 420, "#ffe3a0", .85) + circ(1200, 370, 56, "#fff0c4")
    b += rect(0, 430, W, 30, "#5d6b40") + vgrad(0, 455, W, 445, "#6a4a30", "#2f2015")
    for i in range(-14, 15):
        b += line(800 + i * 24, 458, 800 + i * 190, 900, "#2a1b10", 5 + abs(i) * .2, op(.75))
    b += poly([(816, 458), (1600, 520), (1600, 900), (1180, 900)], "#4f8a52", op(.9))
    r = R(25)
    for _ in range(500):
        t = r.random(); y = 480 + t * 420; x = r.uniform(830 + (y - 458) * .8, 1600)
        b += line(x, y, x + r.uniform(-4, 4), y - 6 - 16 * t, "#8fd08a", 1.5 + 1.5 * t, op(.8))
    # the father behind the plough
    horse = path("M-130 -130 Q-60 -150 60 -130 Q80 -190 118 -214 L156 -184 L132 -164 L112 -176 Q100 -130 84 -100 Q-20 -70 -120 -90 Z", "#2a1b12") + "".join(line(a, -100, a + d, 0, "#2a1b12", 18) for a, d in ((-112, -12), (-80, 10), (48, -8), (72, 16))) + path("M-130 -128 q-40 20 -36 80", "none", "#2a1b12", 18)
    b += g(horse, 610, 660, 1.15) + line(500, 580, 380, 600, "#20140c", 6) + man(300, 668, 1.0, "walk", "peasant", col="#20140c") + g(line(0, -90, 70, 0, "#20140c", 11) + poly([(60, -12), (110, 6), (58, 8)], "#20140c"), 330, 664)
    b += "".join(path(f"M{x} {y} q14 -14 28 0 q14 -14 28 0", "none", "#2a211c", 5) for x, y in ((420, 220), (520, 170), (700, 260)))
    b += man(190, 890, .95, "stand", "woman", col="#6a2c26")
    b += birch(1450, 500, .9, 4) + birch(80, 470, .7, 5) + house(1000, 452, .55)
    return b


@pic
def _26_homecoming():
    b = sky("#c8a77c", "#f4d9a4") + glow(800, 360, 520, "#fff0c0", .8)
    b += path("M0 560 Q800 500 1600 560 L1600 900 L0 900 Z", "#8d7a48") + vgrad(0, 640, W, 260, "#8f7745", "#4e3f27")
    b += house(150, 620, 1.7, "#6e5037", "#8f7344") + house(1460, 620, 1.6, "#76573a", "#96794a") + birch(380, 640, 1.2, 6) + birch(1220, 640, 1.1, 7)
    # the soldier of the Guards home from the service
    b += man(780, 860, 1.65, "stand", "guard", col="#1f3a30")
    b += rect(752, 360, 62, 34, "#16281f", 6) + rect(770, 336, 26, 28, GOLD, 4) + "".join(circ(780, 484 + i * 40, 6, GOLD) for i in range(5)) + rect(728, 440, 36, 14, "#9c4a2e") + rect(802, 440, 36, 14, "#9c4a2e")
    b += man(1010, 860, 1.4, "reach", "woman", flip=-1, col="#7a2f2a") + path("M1030 505 q56 30 40 150", "none", "#241612", 19)
    b += man(520, 862, 1.45, "reach", "peasant", col="#3a271a") + man(390, 856, 1.2, "stand", "woman", col="#43342c")
    b += man(1190, 800, .75, "stand", "peasant", col="#5a4632") + man(1270, 806, .6, "stand", "woman", flip=-1, col="#5a4632")
    return b


def barque(y=700):
    b = path(f"M560 {y} L600 {y - 380} Q1050 {y - 330} 1660 {y - 430} L1660 {y} Z", "#0b0b10") + path(f"M600 {y - 380} Q1050 {y - 330} 1660 {y - 430}", "none", "#5a4a3c", 18)
    b += "".join(path(f"M{578 + i*3} {y - 250 + i*90} Q1100 {y - 230 + i*90} 1660 {y - 300 + i*90}", "none", "#26222a", 8) for i in range(3))
    b += mast(940, y - 360, 470, "#0b0b10", 2, 16) + mast(1360, y - 385, 430, "#0b0b10", 2, 14)
    return b


@pic
def _27_greek_barque():
    b = night(27, 560, "#0c1122", "#252e48") + night_sea(560, 27, .35)
    b += barque(740)
    for x, y, s in ((700, 372, .55), (800, 380, .6), (1150, 385, .55)):
        b += man(x, y + 90, s, "stand", "peasant", col="#050508", rim="#6a5a48")
    b += path("M600 362 Q1050 412 1660 312 L1660 420 Q1050 480 590 450 Z", "#0b0b10") + path("M600 362 Q1050 412 1660 312", "none", "#5a4a3c", 16)
    b += line(660, 372, 650, 720, "#9a845e", 6) + line(724, 380, 714, 724, "#9a845e", 6) + "".join(line(658, 400 + i * 40, 722, 405 + i * 40, "#9a845e", 7) for i in range(9))
    b += lantern(880, 300, 1.3, LAMP, 190) + reflection(880, 750, 140, LAMP, 27, 50, .5)
    b += pair_in_boat(420, 760, .85, oars=False) + oar(390, 712, 560, 800) + line(448, 684, 650, 420, "#8a6a44", 8)
    b += rain(271, 360, .35)
    return b


@pic
def _28_hold_sleep():
    b = vgrad(0, 0, W, H, "#1c1310", "#0d0908")
    b += "".join(path(f"M{x} 0 Q{x + (800 - x)*-.14} 450 {x + (800 - x)*.08} 900", "none", "#35231a", 34) for x in range(40, 1640, 220))
    b += rect(0, 150, W, 34, "#3a271c")
    b += rect(640, 0, 320, 150, "#2b3550")
    r = R(281)
    b += "".join(line(x := r.uniform(660, 950), y := r.uniform(0, 380), x - 6, y + 44, "#c4d0e0", 2, op(f"{r.uniform(.2, .6):.2f}")) for _ in range(70))
    b += poly([(640, 150), (960, 150), (1140, 900), (460, 900)], "#7f90b8", op(.1))
    b += glow(260, 420, 380, "#ffb45a", .45) + line(260, 184, 260, 380, INK, 5) + rect(238, 380, 44, 56, "#8a6230", 8) + lantern(260, 408, 1.1)
    b += vgrad(0, 740, W, 160, "#33231a", "#150e0a") + "".join(line(0, 760 + i * 34, W, 760 + i * 34, "#120b08", 4) for i in range(5))
    b += barrel(90, 760, 1.4) + barrel(1500, 760, 1.5) + crates(1230, 750, 1.1)
    b += g(rect(-250, -40, 500, 56, "#4a3a2c", 20), 640, 800) + g(rect(-250, -40, 500, 56, "#43342a", 20), 940, 860)
    b += lying(700, 780, 1.35, "chelkash", "#0b0809", "#8a6a48") + lying(940, 858, 1.5, "gavrila", "#141a2a", "#8a6a48")
    return b


@pic
def _29_morning_hatch():
    b = vgrad(0, 0, W, H, "#241a16", "#0f0b0a")
    b += "".join(rect(0, i * 90, W, 4, "#000", 0, op(.5)) for i in range(11))
    b += poly([(520, 40), (1080, 40), (1010, 330), (590, 330)], "#8a949c")
    b += cloud(700, 140, .6, "#a8b0b6", .8, 1) + cloud(900, 210, .5, "#6f7a84", .8, 2) + mast(985, 330, 260, "#2b2e33", 1, 8)
    b += path("M520 40 L1080 40 L1010 330 L590 330 Z", "none", "#4a3426", 34)
    b += poly([(590, 330), (1010, 330), (1220, 900), (380, 900)], "#b9c4cc", op(.16))
    b += line(742, 60, 712, 900, "#b29a6c", 9) + line(878, 60, 908, 900, "#b29a6c", 9) + "".join(line(741 - i * 2.6, 110 + i * 62, 879 + i * 2.6, 110 + i * 62, "#9a845a", 11) for i in range(13))
    b += man(815, 540, .95, "back", "chelkash", col="#0a0808", rim="#a8b4bc")
    b += g(rect(-280, -36, 560, 52, "#4a3a2c", 20), 420, 850) + lying(430, 842, 1.5, "gavrila", "#18203a", "#a8b4bc") + barrel(1420, 820, 1.6) + bales(1180, 840, 1.1, "#6f624a")
    return b


def grey_sky(seed, h, c1="#5f6a72", c2="#b4b6ae"):
    return sky(c1, c2, h) + clouds(seed, 13, 40, h - 160, ("#7a848a", "#8c9496", "#6c767e"), .9, 2.0, .85)


def sand(d, c1="#b99c6a", c2="#6f5a3a", seed=7):
    de, u = grad([(0, c1, 1), (1, c2, 1)])
    r = R(seed)
    return de + path(d, u) + "".join(ell(r.uniform(0, W), r.uniform(720, 890), r.uniform(2, 8), r.uniform(1, 3), "#4a3a22", op(.35)) for _ in range(160))


def town(y, x0=60, col="#d8d4c8"):
    r = R(301)
    b = "".join(mast(x0 + i * 26, y, r.uniform(70, 150), "#4f565c", 2, 3) for i in range(18))
    b += "".join(rect(x0 + i * 30, y - r.uniform(18, 58), 28, 58, col, 0, op(.85)) for i in range(15))
    return b


@pic
def _30_grey_sea():
    b = grey_sky(30, 450) + town(440, 60) + vgrad(0, 430, W, 470, "#7a8b74", "#384a3e")
    b += path("M1100 440 Q1320 425 1600 410 L1600 475 Q1320 465 1100 440 Z", "#c4a76e")
    b += hull(640, 452, 130, 20, "#454c52", 2, 110) + hull(870, 446, 90, 16, "#5a6066", 2, 80)
    b += swell(530, 18, "#6d8068", 31, 150, "#e8ece0") + swell(620, 28, "#566a56", 32, 190, "#e8ece0")
    b += pair_in_boat(800, 720, 1.1, rim="#c8cdc4", glowing=False)
    b += swell(840, 44, "#31443a", 33, 280, "#dfe6d8")
    return b


def hand(x, y, s=1.0, col="#9a6a48", flip=1, rot=0):
    b = path("M-420 90 L-90 20 Q-40 -10 20 -20 L150 -22 Q186 -12 150 4 L70 10 L168 18 Q196 36 160 42 L66 40 L140 56 Q160 74 126 76 L34 68 L84 88 Q96 106 66 106 L-20 94 L-110 104 L-420 210 Z", col)
    b += path("M-40 -2 Q0 -66 70 -78 Q100 -72 78 -56 Q40 -44 24 -14 Z", col)
    return g(b, x, y, s, flip, rot)


@pic
def _31_banknotes():
    b = grey_sky(31, 560) + vgrad(0, 540, W, 360, "#64776a", "#26372f") + waves(550, 900, "#dfe6d8", 311, 90, .45)
    b += boat(800, 900, 3.0, "#2a1d14", "#8a6844", inner=False)
    b += glow(840, 420, 380, "#ffe2a0", .55)
    for i, rot in enumerate((-34, -17, 0, 17, 34)):
        c, m = RAINBOW[i % 4]
        b += g(note(0, -150, 2.4, 90, c, m), 760, 640, 1.0, rot=rot)
    b += hand(690, 640, 1.35, "#7a4e34", rot=-4)
    b += hand(1330, 700, 1.2, "#b07e56", flip=-1, rot=8)
    return b


def shore(seed, storm=False):
    b = grey_sky(seed, 440, "#454f5a" if storm else "#646e74", "#98a0a0" if storm else "#bcbbae")
    b += vgrad(0, 420, W, 380, "#6a7b72", "#2f423c") + swell(500, 20, "#596d62", seed + 1, 160, "#dfe6dc") + swell(600, 32, "#425850", seed + 2, 220, "#e4eae0")
    return b


SHORE = "M0 700 Q300 640 640 690 Q1000 750 1600 600 L1600 900 L0 900 Z"


def foamline(y=0):
    return path("M0 700 Q300 640 640 690 Q1000 750 1600 600", "none", "#eef0e6", 16, op(.85)) + path("M0 724 Q320 668 650 716 Q1000 772 1600 628", "none", "#eef0e6", 5, op(.5))


def footprints(x1, y1, x2, y2, n, s=1.0):
    return "".join(ell(x1 + (x2 - x1) * i / n, y1 + (y2 - y1) * i / n + (14 if i % 2 else -2), 17 * s * (1 - .4 * i / n), 7 * s * (1 - .4 * i / n), "#3f3018", op(.6)) for i in range(n))


@pic
def _32_empty_shore():
    b = shore(32) + town(432, 60) + sand(SHORE) + foamline()
    b += boat(520, 745, .95, "#33241a", "#8a6844", rot=-6)
    b += man(930, 850, 1.3, "stand", "boots", col="#1a1512") + man(1120, 846, 1.25, "stand", "gavrila", flip=-1, col="#1f2f4a")
    b += g(path("M-10 0 q-16 -56 26 -66 q52 -6 48 32 q0 26 -20 34 Z", "#6a5238"), 1240, 850)
    return b


@pic
def _33_at_his_feet():
    b = shore(33, True) + sand(SHORE, "#a88e60", "#5c4a30") + foamline()
    b += man(690, 850, 1.85, "stand", "boots", col="#161110")
    b += man(980, 852, 1.8, "kneel", "gavrila", flip=-1, col="#1f2f4a")
    b += footprints(100, 880, 560, 840, 9)
    return b


@pic
def _34_scattered_notes():
    b = shore(34, True) + sand(SHORE, "#a88e60", "#5c4a30") + foamline()
    b += man(470, 852, 1.8, "reach", "boots", col="#161110")
    r = R(34)
    for i in range(22):
        t = r.random(); x = 650 + t * 640 + r.uniform(-40, 40); y = 360 + 440 * t * t - 140 * math.sin(t * 3.1) + r.uniform(-60, 80)
        c, m = RAINBOW[i % 4]
        b += note(x, min(y, 850), .75 + .2 * r.random(), r.uniform(-70, 70), c, m)
    b += man(1180, 862, 1.75, "kneel", "gavrila", flip=-1, col="#1f2f4a")
    return b


@pic
def _35_stone():
    b = shore(35, True) + clouds(351, 7, 60, 260, ("#39424c", "#2f3842"), 1.4, 2.4, .95) + sand(SHORE, "#9c845a", "#4f402a") + foamline()
    b += footprints(260, 880, 1500, 720, 15, 1.2)
    b += ell(740, 842, 150, 30, "#3a2c18", op(.5)) + path("M620 820 Q610 740 700 722 Q790 706 850 750 Q892 800 850 832 Q740 866 620 820 Z", "#5a5852")
    b += path("M640 776 Q700 726 790 740", "none", "#9a978c", 12, op(.7)) + circ(790, 800, 7, "#3c3a36") + circ(700, 810, 5, "#3c3a36")
    return b


@pic
def _36_rain_steppe():
    b = sky("#2c333c", "#79808a", 640) + clouds(36, 10, 20, 200, ("#1e242d", "#262d37"), 1.5, 2.6)
    b += path("M0 560 Q500 530 1000 565 T1600 548 L1600 900 L0 900 Z", "#6a6a50") + vgrad(0, 640, W, 260, "#6d6444", "#34301f")
    r = R(361)
    for _ in range(420):
        t = r.random(); y = 580 + 320 * t; x = r.uniform(0, W)
        b += line(x, y, x + 6 + 14 * t, y - 8 - 26 * t, r.choice(("#9a8f5c", "#7d7648", "#b0a470")), 1.5 + t, op(.7))
    b += man(900, 730, .85, "run", "gavrila", col="#161b2a")
    b += rain(362, 520, .55, "#cfd8df", 40, 90) + poly([(520, -40), (760, -40), (640, 700), (440, 700)], "#aeb8c2", op(.14)) + poly([(1100, -40), (1420, -40), (1300, 640), (1030, 640)], "#aeb8c2", op(.12))
    b += lying(330, 842, .95, "chelkash", "#141011", "#8c959c")
    return b


@pic
def _37_bandaged():
    b = shore(37, True) + sand(SHORE, "#94805a", "#4a3d28") + foamline()
    b += man(760, 862, 2.15, "ground", "chelkash", col="#171210", rim="#98a2a8")
    # the rag round his head
    b += path("M738 546 Q782 512 826 548 L822 574 Q782 546 740 572 Z", "#d9d2c0") + path("M760 536 q22 -4 34 12 l-6 14 q-14 -14 -30 -10 Z", "#9c2f2a") + path("M740 562 q-30 8 -46 40", "none", "#d9d2c0", 13)
    b += man(1150, 866, 1.65, "kneel", "gavrila", flip=-1, col="#1f2f4a")
    for i, (x, y, rt) in enumerate(((960, 846, 12), (1010, 872, -24), (916, 876, 40))):
        c, m = RAINBOW[i]
        b += note(x, y, .6, rt, c, m)
    b += rain(371, 420, .5, "#d4dce2", 26, 70)
    return b


@pic
def _38_parting():
    b = shore(38, True) + sand(SHORE, "#8f7c58", "#463a26") + foamline()
    b += footprints(760, 850, 380, 740, 8) + footprints(860, 856, 1360, 730, 9)
    b += man(340, 742, .86, "hold_head", "boots", flip=-1, col="#171210", rim="#98a2a8")
    b += path("M320 505 Q342 492 364 508 L362 520 Q342 508 322 518 Z", "#d9d2c0") + ell(336, 506, 8, 5, "#9c2f2a") + path("M362 514 q20 8 24 34", "none", "#d9d2c0", 7)
    b += man(1370, 746, .86, "walk", "gavrila", col="#1f2f4a", rim="#98a2a8")
    b += rain(381, 480, .55, "#d4dce2", 30, 78)
    return b


@pic
def _39_washed_shore():
    b = grey_sky(39, 430, "#38424e", "#8a949c") + vgrad(0, 410, W, 390, "#5c7068", "#263a36")
    b += swell(490, 40, "#51665c", 391, 190, "#e6ece4") + swell(600, 70, "#3b524a", 392, 300, "#eef2ea")
    b += sand("M0 770 Q300 730 640 760 Q1000 800 1600 700 L1600 900 L0 900 Z", "#7f6e50", "#40361f")
    b += path("M0 774 Q300 712 520 756 Q700 800 900 760 Q1200 716 1600 706", "none", "#eef0e6", 34, op(.9))
    r = R(393)
    b += "".join(circ(r.uniform(0, W), r.uniform(690, 790), r.uniform(2, 7), "#f2f4ec", op(f"{r.uniform(.3, .85):.2f}")) for _ in range(240))
    b += rain(394, 560, .5, "#d4dce2", 34, 86)
    return b


# ------------------------------------------------------------------ the covers
def cover(title, author, sub):
    """3000x3000: the boat with two men on the night sea, the blade of the cruiser's lamp rising behind them."""
    b = vgrad(0, 0, 3000, 3000, "#080d1f", "#0a0f1c") + vgrad(0, 500, 3000, 1500, "#080d1f", "#26385e")
    r = R(90)
    b += "".join(cloud(r.uniform(0, 3000), r.uniform(900, 1600), r.uniform(1.6, 3.2), r.choice(("#17213b", "#1c2845", "#121a31")), .9, 900 + i) for i in range(14))
    b += poly([(2360, 2000), (1750, 980), (2250, 900)], "#7fd6ff", op(.18)) + poly([(2360, 2000), (1900, 960), (2090, 930)], "#c9f1ff", op(.38)) + line(2360, 2000, 1990, 945, "#eefbff", 14, op(.85))
    b += glow(2360, 2000, 560, BLUEFIRE, .85)
    b += vgrad(0, 2000, 3000, 1000, "#142443", "#04070e")
    wv = R(91)
    for _ in range(260):
        t = wv.random() ** 1.2; y = 2020 + t * 960; x = wv.uniform(-80, 3000); l = 40 + 170 * t
        b += path(f"M{x:.0f} {y:.0f} q{l/2:.0f} {-l*.16:.0f} {l:.0f} 0", "none", "#5276a8", round(3 + 7 * t, 1), op(f"{.45 * wv.uniform(.4, 1):.2f}"))
    b += hull(2200, 2045, 340, 56, "#04070f", 2, 230) + lantern(2360, 2000, 3.0, "#dff6ff", 90)
    b += reflection(2360, 2060, 420, "#bfeaff", 92, 110, .8)
    b += pair_in_boat(1350, 2300, 2.3, rim="#8fc4ee")
    fs = 360
    txt = '<g font-family="Lora, Georgia, serif" text-anchor="middle">'
    txt += f'<text x="1500" y="330" font-size="100" letter-spacing="30" fill="{GOLD}">{author}</text>'
    txt += f'<text x="1500" y="750" font-size="{fs}" font-weight="700" fill="{CREAM}">{title}</text>'
    txt += rect(1270, 2740, 460, 6, GOLD) + rect(1370, 2770, 260, 3, GOLD) + f'<text x="1500" y="2900" font-size="84" letter-spacing="18" fill="{CREAM}" opacity=".85">{sub}</text></g>'
    return svg(b + txt, 3000, 3000, vignette=False)


if __name__ == "__main__":
    os.makedirs("art", exist_ok=True)
    for name, f in P.items():
        _ids[0] = 0
        open(f"art/{name}.svg", "w", encoding="utf-8").write(svg(f()))
    _ids[0] = 0
    open("art/cover.svg", "w", encoding="utf-8").write(cover("Chelkash", "MAXIM GORKY", "A STORY · 1895"))
    _ids[0] = 0
    open("art/cover_ru.svg", "w", encoding="utf-8").write(cover("Челкаш", "МАКСИМ ГОРЬКИЙ", "РАССКАЗ · 1895"))
    print(len(P), "pictures + 2 covers")

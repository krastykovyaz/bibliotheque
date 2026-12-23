#!/usr/bin/env python3
"""The illustrations of Old Izergil: art/*.svg (1600x900) and the two covers (3000x3000). A Bessarabian night by the sea (the frame), the two
legends of the steppe and the old woman's youth. People are silhouettes. Shown with restraint: no killing, no hanging, no wound; Danko holds up
a light, and his death is only a man alone before the open steppe. Run in this folder."""
import math, os, random

W, H = 1600, 900
INK, CREAM, GOLD, FIRE, SPARK, RED = "#0d0b14", "#efe6d2", "#c79a4a", "#ffa347", "#7fc4ff", "#a8352c"


def R(s): return random.Random(s)
def rect(x, y, w, h, f, rx=0, e=""): return f'<rect x="{x:.0f}" y="{y:.0f}" width="{w:.0f}" height="{h:.0f}" rx="{rx}" fill="{f}" {e}/>'
def circ(x, y, r, f, e=""): return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r:.1f}" fill="{f}" {e}/>'
def ell(x, y, rx, ry, f, e=""): return f'<ellipse cx="{x:.1f}" cy="{y:.1f}" rx="{rx:.1f}" ry="{ry:.1f}" fill="{f}" {e}/>'
def path(d, f="none", s=None, w=0, e=""):
    st = f' stroke="{s}" stroke-width="{w:.1f}" stroke-linecap="round" stroke-linejoin="round"' if s else ""
    return f'<path d="{d}" fill="{f}"{st} {e}/>'
def poly(pts, f, e=""): return path("M" + " L".join(f"{x:.0f} {y:.0f}" for x, y in pts) + " Z", f, e=e)
def line(x1, y1, x2, y2, s, w, e=""): return path(f"M{x1:.0f} {y1:.0f} L{x2:.0f} {y2:.0f}", "none", s, w, e)
def g(inner, x=0, y=0, s=1.0, flip=1, e=""): return f'<g transform="translate({x:.0f} {y:.0f}) scale({s*flip:.3f} {s:.3f})" {e}>{inner}</g>'
def rot(inner, x, y, a): return f'<g transform="translate({x:.0f} {y:.0f}) rotate({a:.1f})">{inner}</g>'
def op(o): return f'opacity="{o:.2f}"'


_ids = [0]
def _id():
    _ids[0] += 1
    return f"d{_ids[0]}"


def vgrad(x, y, w, h, *cols):
    if y == 0 and h < H:      # a sky runs on a little under the land, so that no gap shows at the horizon
        h += 50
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


# ---------------------------------------------------------------- sky, land, water
def stars(seed, n=90, h=420, w=W, k=1.0):
    r = R(seed)
    return "".join(circ(r.uniform(0, w), r.uniform(0, h), r.uniform(.9, 2.6) * k, "#f4e9c0", op(r.uniform(.25, .9))) for _ in range(n))


def moon(x, y, rr, col="#f4ecd0", halo="#cfe0ff", o=.45):
    return glow(x, y, rr * 4.2, halo, o) + circ(x, y, rr, col) + circ(x - rr * .3, y - rr * .2, rr * .17, "#000", op(.08)) + circ(x + rr * .25, y + rr * .3, rr * .24, "#000", op(.07))


def cloud(x, y, s, col, o=1.0):
    return g(path("M-190 20 C-200 -20 -130 -40 -100 -22 C-92 -70 -20 -82 14 -46 C48 -86 130 -66 128 -22 C186 -34 214 8 180 28 C80 44 -90 46 -190 20 Z", col), x, y, s, e=op(o))


def hill(y, col, seed, amp=30, w=W, h=H):
    r = R(seed)
    xs = list(range(-100, w + 500, 300))
    ys = [y + r.uniform(-amp, amp) for _ in xs]
    d = f"M{xs[0]} {h} L{xs[0]} {ys[0]:.0f} "
    d += " ".join(f"C{xs[i]+110} {ys[i]-16:.0f} {xs[i+1]-110} {ys[i+1]-16:.0f} {xs[i+1]} {ys[i+1]:.0f}" for i in range(len(xs) - 1))
    return path(d + f" L{xs[-1]} {h} Z", col)


def grass(seed, y0, y1, col, n=200, k=1.0, x0=0, x1=W):
    r = R(seed)
    out = ""
    for _ in range(n):
        x, y = r.uniform(x0, x1), r.uniform(y0, y1)
        a = r.uniform(18, 44) * k
        out += path(f"M{x:.0f} {y:.0f} q{r.uniform(-4, 10):.0f} {-a*.7:.0f} {r.uniform(-14, 18):.0f} {-a:.0f} M{x+6:.0f} {y:.0f} q{r.uniform(2, 8):.0f} {-a*.4:.0f} {r.uniform(10, 22):.0f} {-a*.6:.0f}", "none", col, 3 * k)
    return out


def water(y, h, cols, seed, glint="#dfe8ff", gx=None, n=110):
    r = R(seed)
    out = vgrad(0, y, W, h + 40, *cols)
    for _ in range(n):
        yy = r.uniform(y + 6, y + h - 8)
        xx = r.gauss(gx, 30 + (yy - y) * .45) if gx is not None and r.random() < .6 else r.uniform(0, W)
        ln = r.uniform(18, 70) * (.5 + (yy - y) / h)
        out += line(xx - ln / 2, yy, xx + ln / 2, yy, glint, r.uniform(2, 4), op(r.uniform(.18, .6)))
    return out


# ---------------------------------------------------------------- vines
def leaf(x, y, s, col, a=0):
    return rot(g(path("M0 -34 L10 -16 L32 -22 L24 -2 L36 14 L14 16 L8 32 L0 22 L-8 32 L-14 16 L-36 14 L-24 -2 L-32 -22 L-10 -16 Z", col), 0, 0, s), x, y, a)


def grapes(x, y, s=1.0, col="#4a2a5e"):
    out = ""
    for j, n in enumerate((3, 4, 3, 2, 1)):
        for i in range(n):
            out += circ((i - (n - 1) / 2) * 17, j * 15, 10, col) + circ((i - (n - 1) / 2) * 17 - 3, j * 15 - 3, 3, "#b595d0", op(.6))
    return g(out, x, y, s)


def vine(seed, x0, x1, y0, y1, n=90, cols=("#17342a", "#1f4433", "#122a22"), bunches=5, k=1.0):
    r = R(seed)
    out = ""
    for _ in range(max(2, int((x1 - x0) / 130))):
        x = r.uniform(x0, x1)
        out += path(f"M{x:.0f} {y1 + 60:.0f} C{x-50:.0f} {(y0+y1)/2+60:.0f} {x+60:.0f} {(y0+y1)/2-40:.0f} {x+r.uniform(-60, 60):.0f} {y0:.0f}", "none", "#2a1c17", 11 * k)
    for _ in range(n):
        out += leaf(r.uniform(x0, x1), r.uniform(y0, y1), r.uniform(.8, 1.7) * k, r.choice(cols), r.uniform(-60, 60))
    for _ in range(bunches):
        out += grapes(r.uniform(x0 + 30, x1 - 30), r.uniform(y0 + 30, y1 - 40), r.uniform(.9, 1.2) * k)
    return out


# ---------------------------------------------------------------- people
def man(x, y, s=1.0, col=INK, flip=1, l=(-50, -112), r=(50, -112), hat=None, cape=None, hair=True, belt=None, head=True):
    """Standing, wide trousers, short jacket; l and r are the hands. (x, y) is the ground between the feet."""
    b = ""
    if cape:
        b += path("M-34 -220 C-80 -160 -92 -90 -100 -30 L20 -50 L30 -210 Z", cape)
    b += path("M-30 -118 L-44 -50 L-30 -42 L-28 0 L-6 0 L0 -86 L6 0 L28 0 L30 -42 L44 -50 L30 -118 Z", col)
    b += path("M-34 -214 C-18 -234 18 -234 34 -214 L30 -112 L-30 -112 Z", col)
    b += path(f"M-28 -208 Q{(l[0]-30)/2 - 14:.0f} {(l[1]-208)/2:.0f} {l[0]} {l[1]}", "none", col, 18)
    b += path(f"M28 -208 Q{(r[0]+30)/2 + 14:.0f} {(r[1]-208)/2:.0f} {r[0]} {r[1]}", "none", col, 18)
    if belt:
        b += rect(-31, -128, 62, 14, belt, 4) + path("M22 -120 L44 -74 L30 -70 Z", belt)
    if head:
        b += circ(0, -254, 26, col)
        if hair:
            b += path("M-26 -262 C-30 -292 28 -296 28 -262 C34 -244 30 -226 24 -220 L20 -252 L-20 -252 L-24 -220 C-32 -230 -32 -250 -26 -262 Z", col)
        if hat == "hutsul":
            b += path("M-44 -268 Q0 -276 44 -268 L26 -276 C24 -306 -24 -306 -26 -276 Z", col) + line(-22, -277, 22, -277, GOLD, 4)
        elif hat == "turban":
            b += ell(0, -280, 36, 22, CREAM) + path("M-30 -282 Q0 -262 30 -290", "none", "#b8a98c", 4)
        elif hat == "cap":
            b += path("M-30 -268 L30 -268 L24 -304 L-24 -304 Z", col)
        elif hat == "square":
            b += path("M-34 -266 L28 -266 L36 -300 L-40 -296 Z", RED) + rect(-30, -270, 62, 10, col)
    return g(b, x, y, s, flip)


def woman(x, y, s=1.0, col=INK, flip=1, l=(-48, -120), r=(48, -120), hair=True, scarf=None, skirt=None, braid=False, coins=False):
    b = path("M-24 -214 C-8 -228 10 -228 24 -214 L18 -148 C34 -100 54 -40 62 0 L-62 0 C-54 -40 -34 -100 -18 -148 Z", skirt or col)
    b += path("M-24 -214 C-8 -228 10 -228 24 -214 L18 -148 L-18 -148 Z", col)
    b += path(f"M-18 -206 Q{(l[0]-24)/2 - 10:.0f} {(l[1]-206)/2:.0f} {l[0]} {l[1]}", "none", col, 13)
    b += path(f"M18 -206 Q{(r[0]+24)/2 + 10:.0f} {(r[1]-206)/2:.0f} {r[0]} {r[1]}", "none", col, 13)
    b += circ(0, -250, 25, col)
    if hair:
        b += path("M-26 -258 C-34 -294 32 -296 28 -256 C48 -220 34 -190 52 -166 C22 -176 14 -204 16 -236 L-18 -236 C-14 -200 -30 -182 -52 -178 C-30 -204 -40 -230 -26 -258 Z", col)
    if scarf:
        b += path("M-28 -250 C-34 -292 34 -292 28 -250 C14 -272 -14 -272 -28 -250 Z", scarf) + path("M24 -262 L52 -236 L34 -232 Z", scarf)
    if braid:
        b += "".join(circ(24 + i * 3, -228 + i * 18, 10 - i * .6, col) for i in range(7))
    if coins:
        b += "".join(circ(a, -214 + abs(a) * -.3 + 18, 4, GOLD) for a in range(-16, 17, 8))
    return g(b, x, y, s, flip)


def izergil(x, y, s=1.0, col=INK, flip=1, hand=None, face="#6d5348"):
    """The old woman sitting on the ground, bent double, a red rag about her head, a hooked nose; facing right. hand: where the arm points."""
    b = path("M-120 0 C-132 -60 -108 -150 -52 -180 C-14 -196 22 -176 30 -140 C34 -112 20 -86 8 -74 C50 -92 96 -66 108 -36 C118 -16 112 -4 106 0 Z", col)
    b += path("M-96 -40 C-70 -90 -40 -128 0 -150", "none", "#2b2236", 6)
    b += ell(30, -176, 28, 32, face) + path("M50 -190 C70 -184 76 -168 64 -160 C66 -168 58 -170 52 -168 Z", face) + path("M36 -146 L52 -146 L46 -136 Z", face)
    b += circ(44, -182, 3.5, INK) + path("M34 -162 Q44 -158 52 -162", "none", INK, 2.5)
    b += path("M0 -180 C2 -226 62 -226 62 -194 C44 -208 22 -204 14 -186 C10 -170 12 -158 8 -146 C-6 -154 -8 -168 0 -180 Z", RED) + path("M6 -184 L-26 -158 L-2 -158 Z", RED)
    b += path("M22 -150 q-4 20 4 36", "none", "#b9b4ae", 4)
    if hand:
        hx, hy = hand
        b += path(f"M-6 -140 Q{hx*.45:.0f} {min(hy, -120)+18:.0f} {hx} {hy}", "none", col, 20)
        b += "".join(path(f"M{hx} {hy} q{14} {d} {26} {d*1.6:.0f}", "none", face, 6) for d in (-7, 0, 7))
    else:
        b += path("M-16 -134 Q20 -84 80 -76", "none", col, 20) + ell(84, -74, 12, 9, face)
    return g(b, x, y, s, flip)


def lying(x, y, s=1.0, col=INK, flip=1):
    """A young man lying on the ground, propped on one elbow; head at the right."""
    b = path("M-250 0 L-240 -30 L-130 -52 L-60 -38 L20 -70 C50 -108 96 -128 124 -108 C140 -90 130 -60 112 -40 L112 0 L84 0 L82 -36 L20 -4 L-100 -2 Z", col)
    b += path("M-130 -50 L-78 -92 L-34 -36", "none", col, 26) + path("M96 -96 L50 -48 L-8 -56", "none", col, 17)
    b += circ(132, -146, 27, col) + path("M108 -156 C106 -186 160 -186 160 -152 C166 -136 160 -124 154 -120 L150 -146 Z", col)
    return g(b, x, y, s, flip)


def sitting(x, y, s=1.0, col=INK, flip=1, wom=False):
    b = path("M-46 0 C-56 -40 -40 -110 -12 -126 C12 -136 30 -116 28 -92 L22 -54 L70 -66 L96 0 L72 0 L58 -34 L10 -16 L30 0 Z", col)
    b += circ(6, -156, 25, col) + path("M2 -104 Q30 -70 66 -68", "none", col, 15)
    if wom:
        b += path("M-18 -166 C-20 -196 34 -196 32 -160 C36 -140 24 -128 18 -134 L14 -160 L-6 -158 C-6 -128 -26 -108 -40 -104 C-24 -128 -30 -150 -18 -166 Z", col)
    return g(b, x, y, s, flip)


def kneel(x, y, s=1.0, col=INK, flip=1, wom=False, arms="down"):
    b = path("M-70 0 L-46 -30 L-4 -40 C-20 -80 -14 -124 8 -136 C34 -144 46 -122 40 -96 L30 -48 C42 -36 44 -16 40 0 Z", col)
    b += circ(24, -164, 24, col)
    if wom:
        b += path("M0 -170 C-2 -204 54 -200 48 -166 C40 -182 22 -186 14 -170 C8 -140 -14 -118 -34 -110 C-12 -132 -8 -150 0 -170 Z", col)
    b += path({"down": "M22 -110 Q52 -80 56 -46", "up": "M22 -112 Q60 -110 88 -132", "give": "M22 -112 Q56 -96 92 -100"}[arms], "none", col, 14)
    return g(b, x, y, s, flip)


def eagle(x, y, s=1.0, col=INK, flap=0.0, e=""):
    b = path(f"M-8 0 C-60 {-40-flap*60:.0f} -130 {-62-flap*90:.0f} -230 {-34-flap*110:.0f} L-196 {-20-flap*90:.0f} L-214 {-6-flap*80:.0f} L-170 {-2-flap*60:.0f} L-178 {14-flap*46:.0f} "
             f"C-120 {6-flap*20:.0f} -60 26 -10 26 L-26 66 L0 52 L26 66 L10 26 C60 26 120 {6-flap*20:.0f} 178 {14-flap*46:.0f} L170 {-2-flap*60:.0f} L214 {-6-flap*80:.0f} L196 {-20-flap*90:.0f} L230 {-34-flap*110:.0f} "
             f"C130 {-62-flap*90:.0f} 60 {-40-flap*60:.0f} 8 0 Z", col)
    b += circ(0, -8, 14, col) + path("M8 -14 L28 -6 L8 0 Z", GOLD)
    return g(b, x, y, s, e=e)


def tent(x, y, s=1.0, col="#7a4a32", dark="#3a2018"):
    return g(path("M-120 0 L-10 -170 L10 -170 L120 0 Z", col) + path("M-34 0 L0 -96 L34 0 Z", dark) + line(-14, -166, -34, -204, dark, 7) + line(14, -166, 34, -204, dark, 7), x, y, s)


def fire(x, y, s=1.0, o=.8):
    b = line(-40, -4, 40, -18, "#2a160e", 14) + line(-40, -18, 40, -4, "#2a160e", 14)
    b += path("M-34 -14 Q-40 -60 -12 -74 Q-18 -44 2 -50 Q-8 -96 16 -122 Q18 -84 34 -70 Q50 -40 32 -14 Z", "#ff7a2a") + path("M-14 -16 Q-18 -46 2 -64 Q20 -42 16 -16 Z", "#ffd27a")
    return glow(x, y - 40 * s, 260 * s, FIRE, o) + g(b, x, y, s)


def cow(x, y, s=1.0, col="#2a1c1a", flip=1):
    b = ell(0, -62, 62, 34, col) + "".join(rect(a, -46, 13, 46, col, 4) for a in (-52, -28, 22, 42)) + path("M46 -82 L82 -96 L102 -70 L92 -56 L52 -46 Z", col)
    b += path("M76 -94 q-6 -22 10 -30 M90 -90 q10 -18 26 -18", "none", col, 6) + path("M-60 -74 q-20 14 -14 44", "none", col, 6)
    return g(b, x, y, s, flip)


# ---------------------------------------------------------------- forest
def trunk(x, base, w, h, col, seed, arms=3, aw=1.0):
    r = R(seed)
    out = path(f"M{x-w*1.1:.0f} {base} C{x-w*.4:.0f} {base-40} {x-w*.45:.0f} {base-h*.5:.0f} {x-w*.36:.0f} {base-h:.0f} L{x+w*.36:.0f} {base-h:.0f} "
               f"C{x+w*.5:.0f} {base-h*.45:.0f} {x+w*.35:.0f} {base-50} {x+w*1.2:.0f} {base} L{x+w*.4:.0f} {base-18} L{x:.0f} {base+14} L{x-w*.45:.0f} {base-16} Z", col)
    for i in range(arms):
        y = base - h * r.uniform(.45, .92)
        d = r.choice((-1, 1)) if i > 1 else (1 if i else -1)
        ln = r.uniform(110, 260) * aw
        out += path(f"M{x:.0f} {y:.0f} q{d*ln*.45:.0f} {-r.uniform(10, 70):.0f} {d*ln*.7:.0f} {-r.uniform(30, 90):.0f} q{d*ln*.25:.0f} {-r.uniform(0, 40):.0f} {d*ln*.35:.0f} {-r.uniform(60, 120):.0f}", "none", col, w * .22)
        out += path(f"M{x+d*ln*.5:.0f} {y-40:.0f} q{d*40:.0f} {r.uniform(10, 40):.0f} {d*90:.0f} {r.uniform(-10, 30):.0f}", "none", col, w * .09)
    return out


def canopy(seed, col, n=60, y=60, spread=90, w=W):
    r = R(seed)
    return "".join(ell(r.uniform(-60, w + 60), r.uniform(-50, y), r.uniform(60, 150), r.uniform(40, spread), col) for _ in range(n))


def crowd(seed, x0, x1, y, n, s=.8, col=INK, arms="mixed", flip=1):
    r = R(seed)
    out = ""
    for x in sorted((r.uniform(x0, x1) for _ in range(n)), key=lambda a: r.random()):
        k = s * r.uniform(.84, 1.08)
        yy = y + r.uniform(-14, 14)
        up = arms == "up" or (arms == "mixed" and r.random() < .2)
        hands = dict(l=(-50, -112), r=(r.choice((64, 90)), r.choice((-250, -200))) if up else (50, -112))
        if r.random() < .35:
            out += woman(x, yy, k, col, flip, **hands)
        else:
            out += man(x, yy, k, col, flip, hair=r.random() < .8, **hands)
    return out


def marsh(seed, y, h, col="#14221c"):
    r = R(seed)
    out = vgrad(0, y, W, h, "#24362a", col)
    out += "".join(ell(r.uniform(0, W), r.uniform(y + 20, y + h), r.uniform(60, 190), r.uniform(7, 16), "#3f5a3c", op(r.uniform(.25, .55))) for _ in range(34))
    out += "".join(circ(r.uniform(0, W), r.uniform(y + 20, y + h), r.uniform(3, 8), "none", 'stroke="#8fae74" stroke-width="2" opacity=".45"') for _ in range(50))
    return out


def mist(seed, y, n=18, col="#9fbf8c", o=.14):
    r = R(seed)
    return "".join(ell(r.uniform(0, W), y + r.uniform(-60, 60), r.uniform(120, 300), r.uniform(16, 44), col, op(r.uniform(o * .5, o * 1.5))) for _ in range(n))


def rain(seed, n=420, col="#cfe0f6", o=.5, w=W, h=H):
    r = R(seed)
    return "".join(line(x, y, x - 14, y + 46, col, 2, op(r.uniform(.1, o))) for x, y in ((r.uniform(-20, w + 40), r.uniform(-30, h)) for _ in range(n)))


def bolt(x, y, seed, ln=420, w=9):
    r = R(seed)
    pts, cx, cy = [(x, y)], x, y
    while cy < y + ln:
        cx += r.uniform(-60, 55); cy += r.uniform(40, 80)
        pts.append((cx, cy))
    d = "M" + " L".join(f"{a:.0f} {b:.0f}" for a, b in pts)
    return glow(pts[len(pts) // 2][0], pts[len(pts) // 2][1], 300, "#8fb4ff", .45) + path(d, "none", "#dce9ff", w) + path(d, "none", "#fff", w * .4)


def sparks(seed, n, x0, x1, y0, y1, k=1.0):
    r = R(seed)
    out = ""
    for _ in range(n):
        x, y, s = r.uniform(x0, x1), r.uniform(y0, y1), r.uniform(.5, 1.5) * k
        out += glow(x, y, 34 * s, SPARK, .75) + path(f"M{x:.0f} {y+8*s:.0f} C{x-9*s:.0f} {y:.0f} {x-1:.0f} {y-8*s:.0f} {x+r.uniform(-4, 6)*s:.0f} {y-22*s:.0f} C{x+3*s:.0f} {y-7*s:.0f} {x+10*s:.0f} {y:.0f} {x:.0f} {y+8*s:.0f} Z", "#d6efff")
    return out


def heart(x, y, s=1.0):
    h = path("M0 46 C-58 6 -76 -30 -50 -56 C-30 -74 -8 -62 0 -42 C8 -62 30 -74 50 -56 C76 -30 58 6 0 46 Z", "#ffb43c")
    h += path("M0 26 C-34 2 -42 -22 -26 -36 C-14 -46 -4 -36 0 -22 C4 -36 14 -46 26 -36 C42 -22 34 2 0 26 Z", "#ffe9a8")
    fl = path("M-46 -50 Q-60 -100 -26 -128 Q-34 -92 -8 -84 Q-22 -130 14 -176 Q10 -122 34 -108 Q40 -134 56 -142 Q70 -90 46 -52 Q22 -66 0 -42 Q-22 -66 -46 -50 Z", "#ff8c2a", e=op(.95))
    rays = "".join(line(math.cos(a) * 105, math.sin(a) * 105 - 30, math.cos(a) * (190 + 80 * (i % 2)), math.sin(a) * (190 + 80 * (i % 2)) - 30, "#ffe3a0", 6, op(.55))
                   for i, a in enumerate(k * math.pi / 9 for k in range(18)))
    return g(rays + fl + h, x, y, s)


# ---------------------------------------------------------------- houses and things
def hut(x, y, s=1.0, wall="#cdbf9c", roof="#4a3524", lit=True):
    b = rect(-140, -130, 280, 130, wall, 4) + path("M-175 -118 C-120 -200 -60 -230 0 -232 C60 -230 120 -200 175 -118 Z", roof)
    b += rect(-96, -96, 56, 56, "#ffc266" if lit else "#241c22", 4) + line(-68, -96, -68, -40, roof, 6) + line(-96, -68, -40, -68, roof, 6) + rect(40, -96, 52, 96, "#3a2518", 4)
    return g(b, x, y, s)


def boat(x, y, s=1.0, col="#150f16"):
    return g(path("M-210 -40 C-140 14 110 20 220 -52 C150 -34 -120 -30 -210 -40 Z", col) + path("M-190 -36 C-120 -18 110 -20 200 -46", "none", "#5a4a50", 5), x, y, s)


def ash_branch(x, y, seed, flip=1, s=1.0, col="#0c1418"):
    r = R(seed)
    out = path("M0 0 C90 20 200 80 330 90", "none", col, 12)
    for i in range(7):
        px, py = 26 + i * 46, 8 + i * 13 + r.uniform(-5, 5)
        out += line(px, py, px + 20, py + 66, col, 4)
        for j in range(4):
            out += ell(px + 3 + j * 5 - 10, py + 14 + j * 15, 14, 5, col, f'transform="rotate(35 {px+3+j*5-10:.0f} {py+14+j*15:.0f})"') + ell(px + 12 + j * 5, py + 14 + j * 15, 14, 5, col, f'transform="rotate(-35 {px+12+j*5:.0f} {py+14+j*15:.0f})"')
    return g(out, x, y, s, flip)


def dome(x, base, w, col):
    return rect(x - w / 2, base - w * .7, w, w * .7, col) + path(f"M{x-w/2:.0f} {base-w*.7:.0f} C{x-w*.55:.0f} {base-w*1.25:.0f} {x+w*.55:.0f} {base-w*1.25:.0f} {x+w/2:.0f} {base-w*.7:.0f} Z", col) + line(x, base - w * 1.1, x, base - w * 1.35, col, 5)


def minaret(x, base, h, col):
    return rect(x - 12, base - h, 24, h, col) + rect(x - 22, base - h * .72, 44, 12, col, 3) + poly([(x - 16, base - h), (x, base - h - 66), (x + 16, base - h)], col)


def cypress(x, base, h, col):
    return path(f"M{x} {base} C{x-h*.2:.0f} {base-h*.2:.0f} {x-h*.1:.0f} {base-h*.75:.0f} {x} {base-h} C{x+h*.1:.0f} {base-h*.75:.0f} {x+h*.2:.0f} {base-h*.2:.0f} {x} {base} Z", col)


def town(seed, y, col, win="#ffc266", n=12, x0=0, x1=W, k=1.0):
    r = R(seed)
    out = ""
    step = (x1 - x0) / n
    for i in range(n):
        x, w, h = x0 + i * step + r.uniform(-10, 10), step * r.uniform(.8, 1.1), r.uniform(90, 200) * k
        out += rect(x, y - h, w, h, col) + poly([(x - 8, y - h), (x + w / 2, y - h - r.uniform(50, 110) * k), (x + w + 8, y - h)], col)
        for _ in range(2):
            if r.random() < .6:
                out += rect(x + r.uniform(10, w - 30), y - r.uniform(40, h - 10), 16 * k, 22 * k, win, 2, op(.85))
    return out


def room(c1, c2, floor, fy=690):
    out = vgrad(0, 0, W, fy, c1, c2) + vgrad(0, fy, W, H - fy, floor, "#0c0808")
    return out + "".join(line(x, fy, 800 + (x - 800) * 1.6, H, "#000", 3, op(.3)) for x in range(-100, 1800, 140))


def window(x, y, w, h, view, frame="#2a1c22"):
    return view + rect(x - 8, y - 8, w + 16, h + 16, "none", 0, f'stroke="{frame}" stroke-width="18"') + line(x + w / 2, y, x + w / 2, y + h, frame, 10) + rect(x - 26, y + h + 10, w + 52, 18, frame, 4)


def carpet(x, y, w, h, seed):
    r = R(seed)
    out = rect(x, y, w, h, "#7d2a2a")
    out += rect(x + 22, y + 22, w - 44, h - 44, "none", 0, 'stroke="#d9a441" stroke-width="10"') + rect(x + 46, y + 46, w - 92, h - 92, "#1f3d5c")
    for j in range(4):
        for i in range(5):
            cx, cy = x + 100 + i * (w - 200) / 4, y + 100 + j * (h - 200) / 3
            c = ("#d9a441", "#c8503a", "#e8dcc0")[(i + j) % 3]
            out += poly([(cx, cy - 36), (cx + 32, cy), (cx, cy + 36), (cx - 32, cy)], c) + poly([(cx, cy - 14), (cx + 12, cy), (cx, cy + 14), (cx - 12, cy)], "#1f3d5c")
    return out


def gun(x, y, ang, s=1.0, col="#0a0a10"):
    return rot(g(rect(-8, -250, 14, 250, col, 3) + rect(-14, -60, 24, 74, col, 6) + path("M-2 -250 L-2 -320", "none", "#c9d6e6", 5), 0, 0, s), x, y, ang)


# ---------------------------------------------------------------- part I: the vineyard and the legend of Larra
def p01():
    b = vgrad(0, 0, W, 520, "#1b2150", "#4a4f86", "#c98a86", "#f0b47a") + stars(1, 50, 200)
    b += cloud(360, 170, 1.2, "#3b3a68", .9) + cloud(1180, 120, 1.5, "#2c2c55", .9) + cloud(820, 260, .8, "#8a6a86", .8)
    b += water(500, 210, ("#7a6a94", "#2a3566"), 2, "#ffd9b0", 760)
    b += hill(700, "#2e2432", 3, 20) + path("M900 700 C820 760 640 790 560 900 L900 900 C920 820 980 760 1040 706 Z", "#6a4e48", e=op(.7))
    for x, y, s, w in ((560, 700, .46, 0), (610, 706, .5, 1), (668, 698, .47, 1), (716, 702, .44, 0), (772, 694, .4, 1), (505, 712, .5, 0)):
        b += woman(x, y, s, "#150f22", braid=True, r=(60, -200)) if w else man(x, y, s, "#150f22", r=(70, -170))
    b += vine(4, -60, 380, 360, 900, 130, bunches=6, k=1.2) + vine(5, 1240, 1660, 300, 900, 130, bunches=6, k=1.2)
    b += izergil(1050, 862, .9, "#0f0a16", -1) + lying(780, 884, .8, "#0f0a16")
    return b


def p02():
    b = vgrad(0, 0, W, 640, "#0c1236", "#2a2a58", "#7a3a48") + stars(11, 130, 420)
    b += glow(790, 520, 640, "#ff6a3a", .5) + circ(790, 530, 190, "#c83a26") + circ(720, 480, 34, "#000", op(.1)) + circ(850, 570, 50, "#000", op(.09))
    b += cloud(420, 280, 1.1, "#241e44", .9) + cloud(1240, 220, 1.3, "#2e2450", .9)
    b += hill(660, "#2a1a2e", 12, 14) + hill(720, "#1c1222", 13, 22) + grass(14, 730, 900, "#2e1e32", 180)
    b += vine(15, -80, 460, -40, 190, 90, bunches=5) + vine(16, 1180, 1680, -40, 230, 100, bunches=5)
    for x in (150, 1440):
        b += line(x, 110, x - 10, 880, "#140c12", 18)
    b += izergil(1080, 842, 1.6, "#0d0912", -1, (150, -150)) + lying(520, 868, 1.2, "#0d0912")
    return b


def shadow_man(x, y, s, o):
    return g(path("M-50 0 C-30 -90 -48 -160 -26 -220 C-52 -224 -90 -190 -130 -150 C-100 -210 -60 -258 -18 -262 C-40 -300 -8 -340 22 -318 C46 -300 38 -270 28 -262 C70 -258 106 -230 136 -176 C100 -200 70 -224 40 -220 "
                  "C56 -150 30 -80 66 -8 C40 -20 30 -56 8 -80 C-8 -50 -26 -20 -50 0 Z", "#05060f"), x, y, s, e=op(o))


def p03():
    b = vgrad(0, 0, W, 460, "#0a1030", "#26396a", "#5b79a8") + stars(21, 120, 300) + moon(1260, 150, 62)
    b += cloud(420, 190, 1.5, "#33436f") + cloud(760, 300, .7, "#42557e", .9) + cloud(1000, 210, 1.0, "#2e3c66")
    b += hill(440, "#3d5578", 22, 10) + hill(520, "#2c4262", 23, 22) + hill(650, "#1e3050", 24, 30) + hill(800, "#13223a", 25, 26)
    b += ell(330, 640, 260, 34, "#0b1428", op(.55)) + ell(1180, 560, 190, 20, "#0b1428", op(.45)) + ell(760, 600, 240, 40, "#05060f", op(.7))
    b += glow(760, 480, 260, "#05060f", .65) + shadow_man(760, 620, .95, .88)
    b += grass(26, 600, 900, "#35567a", 200, .9)
    b += izergil(1330, 880, 1.15, "#090b16", -1, (170, -170)) + sitting(1490, 884, 1.0, "#090b16", -1)
    return b


def p04():
    b = vgrad(0, 0, W, 520, "#6fb0d8", "#bfdcd8", "#f6e2b0") + circ(1330, 380, 80, "#fff2c0") + glow(1330, 380, 480, "#fff0b0", .6)
    b += hill(430, "#8aa878", 31, 30) + water(470, 150, ("#a8d0e0", "#4a8ab0"), 32, "#fff", 1300)
    b += hill(610, "#6f9450", 33, 18) + hill(740, "#4f7a3c", 34, 26)
    for x, y, s in ((150, 640, 1.0), (330, 622, .8), (1180, 626, .7)):
        b += tent(x, y, s)
    for x, h in ((60, 480), (1520, 520)):
        b += trunk(x, 760, 60, h, "#4a3524", int(x), 3, .8)
        r = R(int(x) + 1)
        b += "".join(ell(x + r.uniform(-190, 190), 760 - h + r.uniform(-110, 70), r.uniform(60, 120), r.uniform(40, 70), r.choice(["#2f6a3a", "#3f7e42", "#27552f"])) for _ in range(34))
    b += cow(520, 690, .8) + cow(660, 676, .65, "#3a241c", -1) + cow(1040, 668, .55)
    b += eagle(830, 270, 1.5, "#2a1a18", .5) + woman(830, 440, .62, "#241420", l=(-70, -250), r=(60, -290))
    for i, (x, y) in enumerate(((640, 560), (1000, 590), (720, 640))):
        b += line(x, y, x + (60 if x < 830 else -60), y - 90, "#3a2418", 4) + circ(x + (60 if x < 830 else -60), y - 90, 4, "#222")
    b += man(560, 830, .95, "#2a1a1c", l=(-20, -170), r=(80, -240)) + man(1080, 844, 1.0, "#2a1a1c", -1, r=(90, -250)) + woman(1240, 850, .9, "#2a1a1c", -1, r=(60, -260))
    return b + grass(35, 700, 900, "#33542c", 160)


def p05():
    b = vgrad(0, 0, W, 560, "#35305c", "#b0607a", "#f4a060") + glow(800, 520, 520, "#ffc27a", .55)
    b += poly([(-100, 560), (180, 230), (330, 380), (470, 190), (700, 560)], "#4a3458") + poly([(180, 230), (230, 290), (150, 280)], "#cdb6cc", e=op(.8))
    b += poly([(1000, 560), (1230, 300), (1380, 420), (1520, 270), (1750, 560)], "#4a3458")
    b += hill(560, "#7a4a40", 41, 16) + hill(700, "#4e2f30", 42, 20)
    b += tent(110, 640, .9) + tent(1480, 636, .85)
    b += fire(790, 760, .8, .7)
    for x, y in ((1010, 790), (1130, 760), (1260, 800)):
        b += sitting(x, y, 1.25, "#1c1018", -1) + line(x - 80, y, x - 96, y - 210, "#2c1a14", 8)
    b += woman(360, 840, 1.15, "#1c1018", skirt="#30182a", r=(70, -150)) + man(520, 846, 1.25, "#140a14", cape="#3a2038", r=(46, -112))
    b += eagle(800, 150, .7, "#2a1830", .25)
    return b + grass(43, 720, 900, "#2e1a22", 120)


def ring(seed, mid=False):
    """The tribe seen round the young man by firelight."""
    b = vgrad(0, 0, W, 560, "#120c26", "#3a1e3e", "#8a3c34") + stars(seed, 80, 300)
    b += hill(540, "#3a1c28", seed + 1, 14) + tent(160, 580, 1.0, "#52281f") + tent(1440, 576, .9, "#52281f") + tent(1240, 556, .6, "#42201c")
    b += vgrad(0, 600, W, 300, "#4a241e", "#180c10")
    b += crowd(seed + 2, 180, 600, 650, 9, .78, "#2a1220") + crowd(seed + 3, 1000, 1420, 650, 9, .78, "#2a1220", flip=-1)
    return b


def p06():
    b = ring(51) + fire(470, 800, 1.0) + fire(1140, 800, 1.0)
    b += man(800, 810, 1.55, "#0d0710", l=(-18, -118), r=(18, -116))
    b += "".join(path(f"M762 {y} q38 14 76 -2", "none", "#b99a62", 8) for y in (556, 584, 612))
    b += crowd(54, -20, 300, 900, 4, 1.25, "#0f0812") + crowd(55, 1300, 1620, 900, 4, 1.25, "#0f0812", flip=-1)
    return b


def p33():
    b = ring(61) + fire(800, 720, 1.1)
    b += man(300, 840, 1.45, "#0d0710", l=(-18, -118), r=(18, -116)) + "".join(path(f"M274 {y} q28 12 54 -2", "none", "#b99a62", 7) for y in (622, 646))
    b += kneel(520, 866, 1.5, "#12080f", 1, True, "up")
    b += man(1160, 846, 1.5, "#12080f", -1, r=(86, -190), hair=True) + line(1030, 846, 1014, 440, "#3a2418", 14) + circ(1160, 500, 22, "#12080f")
    b += path("M1136 506 C1130 560 1160 590 1168 600 C1178 570 1196 540 1182 504 Z", "#c9c4c0")
    b += sitting(1340, 872, 1.35, "#12080f", -1) + sitting(1500, 884, 1.4, "#12080f", -1)
    return b


def p07():
    b = vgrad(0, 0, W, 560, "#0d1230", "#2c3560", "#6a6488")
    b += cloud(300, 110, 1.9, "#161a36") + cloud(900, 80, 2.3, "#12152e") + cloud(1450, 160, 1.7, "#161a36")
    b += bolt(1180, 120, 71, 400)
    b += hill(560, "#343456", 72, 16) + tent(1230, 590, .75, "#1c1a30", "#0c0a18") + tent(1380, 582, .6, "#1c1a30", "#0c0a18") + tent(1100, 574, .45, "#1c1a30", "#0c0a18")
    b += fire(1300, 612, .35, .8) + crowd(73, 1040, 1520, 632, 7, .4, "#0e0c1a")
    b += hill(700, "#1d1c34", 74, 30) + hill(830, "#0e0d1c", 75, 20)
    b += man(460, 800, 1.7, "#06050c", cape="#241a3a", l=(-64, -120), r=(46, -112))
    return b + grass(76, 700, 900, "#34345a", 190, 1.1)


def p34():
    b = vgrad(0, 0, W, 700, "#2a5a96", "#8ab4d0", "#e9dcc0")
    b += cloud(260, 520, 1.0, "#f4ead8", .7) + cloud(1380, 470, 1.2, "#f4ead8", .6)
    for x, y, s, f in ((720, 230, .62, .3), (990, 150, .4, 0), (500, 110, .3, .15), (1240, 300, .26, .3), (860, 380, .18, 0)):
        b += eagle(x, y, s, "#141020", f)
    b += hill(660, "#a89058", 81, 12) + hill(740, "#8a7040", 82, 18) + hill(840, "#5e4a2c", 83, 14)
    b += g(path("M-300 -20 C-260 -46 -150 -50 -90 -44 C-40 -70 50 -76 110 -56 L150 -44 L150 -10 L-290 0 Z", "#1a1216") + circ(186, -42, 34, "#1a1216")
           + path("M-60 -46 L-170 -14", "none", "#1a1216", 18), 800, 812, 1.35)
    b += rot(rect(-60, -4, 90, 8, "#c9d6e6") + rect(30, -7, 34, 14, "#4a3020"), 1180, 828, 12)
    return b + grass(84, 750, 900, "#40321e", 220, 1.2)


def p08():
    b = vgrad(0, 0, W, 520, "#0a1238", "#25407a", "#6e8cc0") + stars(91, 120, 360) + moon(1180, 190, 70)
    b += water(500, 220, ("#4a6aa0", "#142450"), 92, "#e6f0ff", 1180, 150)
    b += hill(710, "#2a2c4a", 93, 14) + hill(800, "#161830", 94, 18)
    for x, y, s, w in ((260, 780, 1.1, 1), (410, 808, 1.2, 1), (560, 776, 1.05, 0), (690, 812, 1.18, 1), (840, 786, 1.1, 0), (960, 806, 1.05, 1)):
        b += woman(x, y, s, "#0b0c1c", braid=True, coins=True) if w else man(x, y, s, "#0b0c1c", belt="#6a2a2a")
    r = R(95)
    for i, col in enumerate(("#ffd9a0", "#bfe0ff", "#f0b0c0", "#d8f0c0")):
        y = 360 + i * 44
        b += path(f"M300 {y+60} C500 {y-80} 640 {y+70} 820 {y-20} S1100 {y-120} {1280 + i*40} {y-200}", "none", col, 4, op(.55))
        for _ in range(3):
            x = r.uniform(420, 1200)
            b += g(ell(0, 0, 10, 8, col) + path("M9 0 L9 -36 q14 4 15 20", "none", col, 4), x, y + r.uniform(-70, 20), 1, e=op(.75))
    b += sitting(1320, 866, 1.1, "#070814", -1) + g(path("M-10 0 C-34 -10 -30 -44 -8 -48 C-18 -66 12 -76 18 -54 C36 -52 36 -16 14 -12 Z", "#5a2a1c") + line(8, -50, 40, -108, "#3a1a10", 8), 1262, 800, 1.2)
    return b + vine(96, 1430, 1660, 420, 900, 60, ("#0e2030", "#12283a"), 2)


# ---------------------------------------------------------------- part II: her youth
def p09():
    b = room("#a8643c", "#6a3826", "#4a2a1c")
    b += rect(1180, 120, 280, 330, "#f4b868") + circ(1330, 360, 56, "#fff0c0") + rect(1180, 390, 280, 60, "#8a7440") + window(1180, 120, 280, 330, "")
    b += rect(280, 90, 28, 700, "#2e180e") + rect(1010, 90, 28, 700, "#2e180e") + rect(250, 90, 820, 30, "#3a2012", 8)
    b += carpet(308, 330, 702, 450, 102) + "".join(line(x, 120, x, 330, "#e8dcc0", 3, op(.8)) for x in range(320, 1006, 18)) + rect(300, 318, 720, 16, "#3a2012", 4)
    b += glow(1000, 300, 600, "#ffd080", .25)
    b += sitting(1070, 832, 2.0, "#241016", -1, True) + circ(1056, 520, 7, GOLD) + rect(1060, 830, 110, 26, "#3a2012", 6)
    for x, c in ((130, "#c8503a"), (185, "#1f3d5c"), (232, "#d9a441")):
        b += circ(x, 830, 34, c) + path(f"M{x-26} 818 q26 -16 52 4 M{x-30} 836 q30 14 56 0", "none", "#e8dcc0", 3, op(.5))
    return b


def p10():
    b = vgrad(0, 0, W, 560, "#08123a", "#203a74", "#5c80b8") + stars(111, 110, 320) + moon(760, 150, 66)
    b += hill(470, "#1c2c52", 112, 24) + water(500, 400, ("#4c74ac", "#101e46"), 113, "#e8f2ff", 760, 180)
    b += path("M1020 900 C1060 700 1190 610 1380 560 L1600 540 L1600 900 Z", "#101828")
    b += hut(1360, 640, 1.45, "#7c88a4", "#222034") + woman(1221, 596, .34, "#1a1024", -1)
    b += boat(620, 724, 1.35) + man(610, 702, 1.4, "#0a0a16", r=(80, -220), hat=None)
    b += path("M574 404 C590 392 630 392 646 404 L646 500 L574 500 Z", "#e8eef8") + rect(574, 498, 72, 22, RED) + path("M636 510 L668 574 L648 578 Z", RED)
    b += line(690, 560, 840, 790, "#1a1018", 9)
    b += ash_branch(1640, 30, 114, -1, 1.5) + ash_branch(1620, 250, 115, -1, 1.0) + ash_branch(-40, 60, 116, 1, .9)
    return b


def p11():
    b = vgrad(0, 0, W, 600, "#2a1c3c", "#8a3a3a", "#e07838") + glow(1100, 560, 560, "#ff9a50", .5)
    b += poly([(-100, 600), (150, 290), (330, 450), (560, 230), (820, 600)], "#3a2236") + poly([(640, 600), (900, 380), (1060, 470), (1320, 260), (1700, 600)], "#4a2a3a")
    b += hill(590, "#2a1822", 121, 20) + hill(730, "#160d14", 122, 20)
    b += man(310, 760, 1.15, "#12080e", hat="hutsul", belt="#7a2a20", r=(60, -150)) + gun(375, 690, 14, .8)
    b += man(480, 740, 1.0, "#12080e", hat="hutsul", belt="#7a2a20") + man(180, 744, .95, "#12080e", hat="hutsul")
    # the red-haired one
    b += man(920, 872, 2.2, "#0e0710", hat=None, belt="#b0402a", cape="#2a1018", r=(76, -150), hair=False)
    r = R(123)
    b += "".join(circ(920 + r.uniform(-62, 62), 312 + r.uniform(-48, 36) - 0, r.uniform(15, 25), r.choice(["#d2561e", "#e4702a", "#b8431a"])) for _ in range(46))
    b += circ(920, 332, 44, "#a86a52") + path("M880 346 Q900 330 920 346 Q940 330 962 346 Q974 372 992 380 Q952 384 920 358 Q888 384 848 380 Q868 372 880 346 Z", "#d2561e")
    b += circ(903, 318, 5, INK) + circ(937, 318, 5, INK)
    b += woman(1150, 868, 1.7, "#160a12", -1, r=(76, -170), braid=True, coins=True)
    return b + fire(1420, 800, 1.1) + grass(124, 760, 900, "#241018", 100)


def p12():
    b = vgrad(0, 0, W, 600, "#6a7484", "#a8acb0", "#d8d0c0")
    b += cloud(300, 120, 2.0, "#5a6272", .85) + cloud(1100, 90, 2.4, "#525a6a", .85)
    b += hill(520, "#8c8a78", 131, 20) + hill(640, "#74705c", 132, 16) + vgrad(0, 700, W, 200, "#8a7a60", "#4a3e30")
    for x, y, s in ((220, 650, .8), (380, 672, .9), (1300, 652, .8), (1440, 676, .92)):
        b += man(x, y, s, "#3a3a44", hat="cap", l=(-30, -110), r=(30, -110)) + gun(x + 30 * s, y - 110 * s, 4, .8 * s)
    b += man(690, 838, 1.55, "#2a2230", l=(-34, -120), r=(34, -120), hair=False, head=True)
    b += path("M662 458 Q690 430 720 460", "none", "#2a2230", 26) + man(1000, 856, 1.9, "#140c12", belt="#7a2a20", l=(-30, -122), r=(30, -122), hair=False)
    r = R(133)
    b += "".join(circ(1000 + r.uniform(-48, 48), 360 + r.uniform(-30, 20), r.uniform(14, 22), r.choice(["#c2501c", "#d8662a"])) for _ in range(34))
    b += circ(1000, 380, 38, "#a86a52") + path("M998 396 Q960 396 940 450 Q930 480 914 492", "none", "#c2501c", 12) + path("M1004 396 Q1040 398 1050 430 Q1058 462 1052 500", "none", "#c2501c", 12)
    b += path("M1010 404 L1070 424", "none", "#4a2c1a", 9) + rect(1064, 400, 24, 32, "#4a2c1a", 5)
    b += "".join(circ(1080 + i * 18 + math.sin(i) * 14, 386 - i * 40, 11 + i * 4, "#eee9de", op(.6 - i * .08)) for i in range(6))
    b += woman(220, 892, 1.15, "#241a2a", r=(60, -170), scarf=RED) + crowd(134, -20, 150, 900, 3, 1.0, "#2e2832")
    return b


def p13():
    b = vgrad(0, 0, W, 560, "#2c2a6a", "#a8608a", "#f8b070") + circ(520, 480, 60, "#ffe0a0") + glow(520, 480, 420, "#ffc080", .55)
    far = dome(820, 520, 190, "#4a2e56") + minaret(690, 520, 260, "#4a2e56") + minaret(955, 520, 290, "#4a2e56") + dome(1180, 520, 100, "#563860") + minaret(1270, 520, 220, "#563860")
    b += far + town(141, 530, "#56385c", n=18, k=.5) + water(520, 190, ("#c88a90", "#3a3a70"), 142, "#ffe0c0", 520)
    b += path("M180 640 q60 24 130 0 l-12 22 q-50 16 -106 0 Z", "#2a1c38") + line(244, 640, 244, 560, "#2a1c38", 6) + path("M246 562 L246 628 L296 628 Z", "#f4dcc0", e=op(.85))
    b += rect(0, 700, W, 200, "#3a1c2c") + rect(0, 690, W, 22, "#7a4a50")
    b += "".join(path(f"M{x} 712 L{x} 800 M{x} 756 L{x+40} 728 L{x+80} 756 L{x+40} 784 Z", "none", "#6a3a44", 8) for x in range(20, 1600, 120))
    b += path("M1080 0 L1600 0 L1600 900 L1500 900 L1500 300 C1500 120 1180 120 1180 300 L1180 900 L1080 900 Z", "#241028") + "".join(poly([(x, y - 16), (x + 14, y), (x, y + 16), (x - 14, y)], GOLD, op(.5)) for x in (1130, 1550) for y in range(80, 880, 90))
    b += cypress(80, 710, 430, "#1c1830") + cypress(170, 712, 300, "#1c1830")
    b += man(1340, 880, 1.9, "#180a18", -1, hat="turban", cape="#40183a", belt=GOLD)
    b += woman(760, 886, 1.45, "#1a0c1c", skirt="#40183a", braid=True, coins=True) + man(640, 886, 1.05, "#12081a", belt="#7a2a20", hair=True, r=(70, -170))
    return b


def p14():
    b = room("#8d92a8", "#5a5e76", "#41404e")
    view = vgrad(640, 130, 320, 380, "#bcd8ea", "#f2e8cc")
    b += view + poly([(640, 430), (720, 380), (800, 440), (880, 400), (960, 430), (960, 510), (640, 510)], "#6f9466") + cypress(900, 480, 160, "#2f5240")
    b += path("M620 130 C620 -10 980 -10 980 130 Z", "#bcd8ea") + path("M632 130 C632 -2 968 -2 968 130", "none", "#2a2430", 20) + window(640, 130, 320, 380, "")
    b += glow(800, 320, 600, "#fff2d0", .35) + poly([(660, 520), (940, 520), (1180, 900), (440, 900)], "#fff2d0", op(.12))
    b += rect(160, 210, 22, 190, "#2a1c1c") + rect(112, 258, 118, 20, "#2a1c1c")
    # a bed, a young woman lying on it, a girl in a white veil, a young monk
    b += rect(90, 700, 560, 40, "#d8d4cc", 10) + line(100, 620, 100, 860, "#2a2430", 20) + line(640, 670, 640, 860, "#2a2430", 20)
    b += ell(190, 676, 80, 28, "#f0ece2") + circ(208, 648, 32, "#8a6458") + path("M176 640 C186 606 244 610 240 650 C220 632 200 630 190 652 C184 668 170 680 150 686 C166 668 170 656 176 640 Z", "#1a1014")
    b += path("M240 704 C260 640 360 640 420 660 C500 650 600 680 636 704 Z", "#7a4a56")
    b += woman(800, 866, 1.5, "#23202e", -1, r=(70, -150), hair=False) + path("M764 500 C764 440 842 440 838 504 L868 620 L826 590 L822 508 C806 478 786 478 780 508 L752 590 L740 600 Z", "#efeae0")
    b += rect(690, 640, 50, 36, "#8a5a40", 10)
    m = path("M-40 -200 C-20 -222 20 -222 40 -200 L62 0 L-62 0 Z", "#0c0a10") + circ(14, -240, 27, "#0c0a10") + path("M-24 -236 C-30 -292 44 -296 46 -246 C30 -266 8 -262 -4 -238 Z", "#14101a") + path("M20 -188 Q80 -150 110 -168", "none", "#0c0a10", 18)
    b += g(m, 1220, 872, 1.45, -1)
    return b


def p15():
    b = vgrad(0, 0, W, 430, "#8ec0dc", "#e6e4c8") + cloud(400, 130, 1.2, "#fff", .8) + cloud(1220, 190, .9, "#fff", .7)
    b += hill(380, "#7c9c6c", 161, 30) + hill(450, "#648856", 162, 20) + water(480, 420, ("#7ab0c8", "#2a5878"), 163, "#fff", None, 120)
    b += path("M0 330 C220 340 420 380 600 420 C640 520 590 700 640 900 L0 900 Z", "#4a6a38") + path("M600 420 C640 520 590 700 640 900", "none", "#7a5a3c", 40)
    b += grass(164, 430, 900, "#2f4a26", 130, 1.0, 20, 520)
    b += woman(380, 640, 1.65, "#2a1420", l=(60, -250), r=(112, -250), braid=True, skirt="#8a2a2a")
    b += rot(man(0, 125, .85, "#14101c", l=(-80, -230), r=(80, -230), hair=True), 900, 400, 62)
    b += "".join(path(f"M{x} {y} q30 -30 60 -10", "none", "#14101c", 5, op(.5)) for x, y in ((680, 300), (720, 262), (660, 346)))
    b += rot(g(path("M-30 0 L30 0 L24 -40 L-24 -40 Z", "#2a1c1c") + rect(-42, -6, 84, 10, "#2a1c1c"), 0, 0, 1.1), 1130, 330, 34)
    b += "".join(ell(1000, 790, 40 + i * 44, 9 + i * 9, "none", 'stroke="#e8f4fa" stroke-width="4" opacity=".6"') for i in range(4))
    return b


def ghost(inner, o):
    return g(inner, e=op(o))


def p16():
    b = vgrad(0, 0, W, H, "#070c26", "#1a2a56", "#3a4a76") + stars(171, 140, 420) + moon(800, 140, 50)
    b += hill(660, "#1c2848", 172, 16) + mist(173, 660, 20, "#aac4f0", .12)
    col = "#a8c4ee"
    b += ghost(man(210, 720, 1.35, col, hat="hutsul", belt=col, hair=False) + path("M232 372 L290 390", "none", col, 9) + rect(284, 366, 24, 32, col, 5), .5)
    b += ghost(man(450, 712, 1.2, col, l=(-30, -240), r=(36, -112)), .4)
    b += ghost(man(1120, 712, 1.3, col, hat="turban", cape=col), .42) + ghost(man(1260, 726, 1.0, col, -1), .32)
    b += ghost(man(1430, 720, 1.05, col, -1, hat="square", cape=col, r=(80, -190)), .46)
    b += hill(800, "#0d1430", 174, 14) + izergil(780, 868, 1.65, "#070a18", 1)
    return b


def coin(x, y, rr, a):
    return rot(ell(0, 0, rr, rr * .72, "#f0c04c") + ell(0, 0, rr * .6, rr * .4, "none", 'stroke="#a87818" stroke-width="3"') + ell(-rr * .3, -rr * .2, rr * .2, rr * .12, "#fff0b0"), x, y, a)


def p17():
    b = room("#5a2434", "#34141f", "#3a2216")
    b += "".join(path(f"M{x} 0 C{x+40} 220 {x-20} 480 {x+20} 690", "none", "#6a2c3c", 26, op(.6)) for x in range(60, 1600, 190))
    b += window(1240, 150, 230, 300, rect(1240, 150, 230, 300, "#16224a") + circ(1400, 220, 28, "#e8ecf8"))
    b += rect(150, 520, 300, 20, "#4a2a18", 6) + line(180, 540, 170, 700, "#2a160e", 16) + line(420, 540, 430, 700, "#2a160e", 16)
    for x in (210, 380):
        b += glow(x, 430, 260, FIRE, .45) + rect(x - 8, 450, 16, 70, CREAM) + path(f"M{x} 448 q-16 -22 0 -52 q16 30 0 52 Z", "#ffd27a")
    b += rect(280, 478, 40, 42, "#8a2a2a", 8)
    b += woman(790, 846, 1.75, "#14080e", skirt="#7a1f28", l=(-110, -190), r=(110, -190), coins=True)
    b += man(1040, 850, 1.7, "#1a0a10", -1, l=(-20, -150), r=(150, -330), belt=GOLD, cape="#2a1018")
    sack = path("M-40 -50 C-70 0 -60 60 0 64 C60 60 70 0 40 -50 Z", "#9a7a4a") + ell(0, -52, 36, 12, "#3a2a14")
    b += rot(sack, 820, 258, -128)
    r = R(175)
    for _ in range(80):
        t = r.random()
        b += coin(790 + r.gauss(0, 24 + t * 110), 300 + t * 540, r.uniform(9, 17), r.uniform(-60, 60))
    b += "".join(coin(790 + r.gauss(0, 190), r.uniform(844, 886), r.uniform(11, 18), r.uniform(-12, 12)) for _ in range(46))
    return b


def p18():
    b = vgrad(0, 0, W, 620, "#3a2a56", "#a85a5a", "#e8a060") + cloud(300, 150, 1.5, "#4a2e52") + cloud(1200, 110, 1.9, "#40284c")
    b += poly([(-100, 620), (200, 440), (420, 540), (700, 400), (1000, 620)], "#6a4258") + hill(600, "#4a2c34", 181, 22) + hill(760, "#241418", 182, 20)
    b += "".join(path(f"M{x} {y} q{d*50} -70 {d*120} -90", "none", "#e8ecf4", 9) + line(x - 18, y + 6, x + 18, y + 2, GOLD, 8) for x, y, d in ((230, 600, 1), (330, 640, -1)))
    b += man(250, 760, 1.0, "#1c0e14", hat="turban") + man(350, 770, .95, "#1c0e14", -1, hat="turban")
    # the gentleman with the slashed face, one eye, two fingers short
    b += g(path("M-260 0 C-250 -170 -170 -250 -70 -272 L70 -272 C170 -250 250 -170 260 0 Z", "#140a12") + path("M-70 -272 L0 -150 L70 -272", "none", GOLD, 8)
           + "".join(line(-34, -226 + i * 44, 34, -226 + i * 44, GOLD, 9) for i in range(1, 5))
           + rect(-44, -330, 88, 70, "#a87460") + ell(0, -400, 104, 122, "#b8806a")
           + path("M-108 -428 C-120 -560 120 -566 110 -424 C80 -480 20 -500 -30 -486 C-70 -476 -96 -456 -108 -428 Z", "#2a1a18")
           + path("M-78 -372 L40 -316 M60 -462 L-52 -330 M-84 -440 L-20 -402 M30 -392 L84 -346", "none", "#e6b6a4", 7)
           + path("M-100 -436 L100 -404", "none", "#120c10", 9) + ell(40, -414, 30, 22, "#120c10")
           + path("M-62 -428 Q-42 -442 -20 -428", "none", "#3a2018", 8) + circ(-40, -414, 8, INK)
           + path("M-52 -342 Q-20 -366 0 -344 Q20 -366 52 -342 Q20 -348 0 -330 Q-20 -348 -52 -342 Z", "#3a2018"), 960, 900, 1.35)
    return b


def p19():
    b = vgrad(0, 0, W, H, "#101838", "#2e3a68", "#7a80a8") + moon(1330, 150, 46) + stars(191, 70, 260)
    # the cloth hall and the two unequal towers of Krakow's great church
    t = "#232848"
    b += rect(170, 240, 130, 470, t) + poly([(164, 240), (235, 70), (306, 240)], t) + "".join(poly([(x, 250), (x + 12, 180), (x + 24, 250)], t) for x in (160, 286))
    b += rect(340, 330, 110, 380, t) + path("M334 330 C340 240 450 240 456 330 Z", t) + line(395, 270, 395, 200, t, 8) + rect(250, 440, 150, 270, t)
    b += "".join(rect(x, y, 18, 40, "#ffc266", 9, op(.8)) for x, y in ((226, 330), (226, 430), (386, 420), (300, 540)))
    b += town(192, 700, "#2c3256", n=7, x0=520, x1=1620, k=1.35)
    b += rect(0, 700, W, 200, "#b8c4dc") + hill(760, "#d0dae8", 193, 14) + hill(850, "#e6ecf4", 194, 12)
    # her window, and the nobleman riding away from it
    b += man(700, 840, 1.55, "#141020", -1, hat="square", cape="#5a1c28", l=(-70, -200), r=(40, -116))
    b += woman(1180, 856, 1.6, "#1c1228", -1, skirt="#3a1c40", r=(64, -150), coins=True)
    b += "".join(circ(x, y, 7, "#aab6d0") for x, y in ((590, 848), (540, 868), (484, 852)))
    r = R(195)
    return b + "".join(circ(r.uniform(0, W), r.uniform(0, H), r.uniform(1.5, 4.5), "#fff", op(r.uniform(.3, .85))) for _ in range(300))


def p20():
    b = vgrad(0, 0, W, 560, "#070a18", "#17213c", "#2e3a52") + cloud(300, 90, 2.2, "#0c1024") + cloud(1000, 60, 2.6, "#0a0e20") + cloud(1450, 140, 1.8, "#0c1024")
    b += hill(530, "#161e30", 201, 16)
    b += rect(1020, 360, 480, 300, "#201a20") + path("M980 370 C1080 250 1160 220 1260 216 C1360 220 1440 260 1540 370 Z", "#171218")
    b += "".join(line(x, 380, x, 660, "#0c0a10", 5) for x in range(1050, 1500, 44)) + "".join(line(x, 450, x, 560, "#ffb45a", 6, op(.9)) for x in (1138, 1270, 1358)) + glow(1260, 510, 340, FIRE, .35)
    b += vgrad(0, 620, W, 280, "#1c1c20", "#0a0a0c")
    for i in range(7):   # the beds of the kitchen garden
        y = 660 + i * 40
        b += path(f"M-50 {y+30} C400 {y-14} 900 {y+40} 1650 {y}", "none", "#2c2824", 12) + "".join(ell(x + i * 37, y + 6, 18 + i * 2, 8 + i, "#1f3426") for x in range(0, 1600, 190))
    b += man(900, 800, 1.55, "#07070c", -1, hat="cap", l=(-20, -150), r=(60, -150)) + gun(790, 600, -66, 1.15)
    crawl = path("M-170 0 C-140 -50 -60 -66 20 -62 C60 -86 100 -90 122 -70 L100 -30 C40 -20 -60 -6 -170 0 Z", "#050508") + circ(140, -92, 26, "#050508")
    crawl += path("M114 -100 C120 -134 172 -130 168 -88 L178 -50 L146 -68 Z", "#2a1c2c") + path("M96 -52 L130 -6 L170 -6", "none", "#050508", 15) + path("M-40 -30 L0 -2 L30 -2", "none", "#050508", 17)
    b += g(crawl, 360, 852, 1.4)
    return b + rain(202, 480)


def p21():
    b = vgrad(0, 0, W, H, "#060913", "#141d34", "#222c40") + bolt(1480, 0, 211, 330, 5)
    b += hill(560, "#111828", 212, 18)
    b += "".join(trunk(x, 640, 34, 380, "#0b0f1a", x, 3, .6) for x in (1230, 1330, 1450, 1560))
    b += rect(60, 300, 760, 420, "#2a2026") + path("M10 310 C150 160 300 130 440 126 C580 130 730 170 870 310 Z", "#1a141c")
    b += "".join(line(x, 320, x, 720, "#120e14", 7) for x in range(90, 820, 62))
    b += "".join(line(x, 420, x, 590, "#ffbc62", 9, op(.95)) for x in (276, 462, 524)) + glow(420, 510, 420, FIRE, .38)
    b += vgrad(0, 710, W, 190, "#1a1a20", "#08080b") + ell(360, 730, 130, 22, "#04040a")
    for x, y, s in ((1010, 830, 1.08), (1140, 806, .98), (1250, 786, .9), (1345, 768, .82)):
        b += rot(man(0, 0, s, "#05060c", r=(80, -140), l=(-36, -130)), x, y, 12)
    b += woman(872, 850, 1.2, "#0a0812", -1, l=(-80, -130), r=(-60, -150), scarf="#3a2030")
    return b + rain(213, 520)


def p22():
    b = vgrad(0, 0, W, 620, "#232b44", "#55627c", "#a8a8a0") + cloud(260, 130, 2.0, "#2c3248", .95) + cloud(1050, 100, 2.3, "#30364c", .9) + cloud(700, 270, 1.0, "#6a7084", .8)
    b += hill(520, "#2e3a40", 221, 14) + "".join(trunk(x, 560, 22, 220, "#1c262c", x, 3, .45) for x in range(30, 420, 76))
    b += hill(600, "#44564a", 222, 18) + hill(740, "#2c3c32", 223, 20) + grass(224, 620, 900, "#5a7058", 260)
    b += woman(480, 850, 1.9, "#150f1a", scarf="#4a2434", r=(50, -112), l=(-50, -112))
    # he starts up from his knee
    b += rot(man(0, 0, 1.55, "#0e0c16", -1, hat="square", cape="#4a1a24", l=(-90, -170), r=(84, -190)), 900, 850, 10)
    for x, y, s in ((1230, 830, 1.15), (1340, 812, 1.05), (1450, 836, 1.18)):
        b += man(x, y, s, "#14141e", -1, hat="cap")
    return b


def p23():
    b = vgrad(0, 0, W, 520, "#05060f", "#101430", "#252848")
    b += cloud(300, 130, 2.4, "#0a0c1c") + cloud(900, 90, 2.9, "#080a18") + cloud(1420, 190, 2.0, "#0b0d1e") + cloud(620, 270, 1.4, "#12152c")
    b += ell(1180, 250, 90, 60, "#cdd8f0", op(.2)) + glow(1180, 250, 220, "#cdd8f0", .3) + stars(231, 30, 200, 600)
    b += hill(500, "#171b34", 232, 14) + hill(590, "#10142a", 233, 22) + hill(720, "#0b0e20", 234, 24)
    b += sparks(235, 9, 180, 1450, 520, 640, .55) + sparks(236, 7, 100, 1500, 640, 740, .9) + sparks(237, 4, 350, 1250, 470, 560, .4)
    b += grass(238, 640, 900, "#1c2442", 180) + vine(239, -80, 300, 640, 900, 60, ("#0c1a1c", "#101f22"), 2)
    b += izergil(1180, 874, 1.45, "#04050b", -1, (160, -170), "#3c3038") + sitting(1440, 884, 1.3, "#04050b", -1)
    return b


# ---------------------------------------------------------------- part III: Danko
def forest_back(seed, sky=("#06100c", "#14281c", "#26402c")):
    b = vgrad(0, 0, W, H, *sky)
    for k, (col, w, n) in enumerate((("#1c3424", 28, 15), ("#122418", 46, 9))):
        r = R(seed + k)
        b += "".join(trunk(x + r.uniform(-40, 40), 640 + k * 60, w, 760, col, seed + 10 * k + i, 3, .7) for i, x in enumerate(range(0, 1700, int(1700 / n))))
    return b


def p24():
    b = forest_back(241) + mist(242, 600, 20)
    b += marsh(243, 680, 220)
    b += fire(560, 720, .9, .75) + fire(1090, 706, .7, .65)
    b += sitting(420, 760, 1.05, "#050a07") + sitting(700, 766, 1.0, "#050a07", -1, True) + sitting(960, 750, .9, "#050a07") + sitting(1220, 752, .95, "#050a07", -1)
    b += woman(1330, 770, .85, "#050a07", -1) + kneel(310, 790, .9, "#050a07", 1, True)
    b += trunk(50, 920, 190, 960, "#040806", 244, 4) + trunk(1550, 920, 200, 960, "#040806", 245, 4)
    return b + canopy(246, "#040806", 60, 90) + mist(247, 820, 12, "#9fbf8c", .1)


def p25():
    b = forest_back(251) + mist(252, 620, 14) + marsh(253, 720, 180)
    b += fire(820, 780, 1.3)
    b += crowd(254, 120, 560, 800, 9, .9, "#07100a") + crowd(255, 1090, 1500, 800, 9, .9, "#07100a", flip=-1)
    b += rect(930, 760, 200, 90, "#101810", 40)
    b += man(1020, 780, 1.55, "#04070a", l=(-130, -250), r=(96, -300), belt="#7a3a20")
    b += sitting(260, 884, 1.4, "#030604") + sitting(1420, 884, 1.4, "#030604", -1)
    return b + trunk(10, 920, 130, 960, "#040806", 256) + trunk(1600, 920, 150, 960, "#040806", 257) + canopy(258, "#040806", 50, 80)


def p26():
    b = forest_back(261, ("#050c0c", "#0f221c", "#1c3428")) + marsh(262, 660, 240)
    b += path("M1600 690 C1200 700 900 740 700 780 S300 880 220 900 L700 900 C760 840 900 800 1100 770 S1400 730 1600 730 Z", "#33432e")
    for i, x in enumerate((180, 300, 400, 500, 590, 690, 780)):
        s = .62 + i * .045
        b += rot(man(0, 0, s, "#060c0a", r=(60, -130)) if i % 3 else woman(0, 0, s, "#060c0a", r=(54, -140)), x, 800 + (i % 2) * 20 - i * 4, 9)
    b += glow(1060, 520, 300, "#d8e0a0", .22) + rot(man(0, 0, 1.2, "#030605", r=(90, -230), l=(-44, -130), belt="#7a3a20"), 1010, 770, 7)
    for k, (x, y) in enumerate(((-40, 900), (250, 900), (880, 930), (1360, 900), (1620, 880))):
        b += trunk(x, y, 90 if k != 2 else 40, 980, "#030706", 263 + k, 4 if k != 2 else 0)
    b += "".join(path(f"M{x} 900 C{x+80} 820 {x+170} 900 {x+250} 846 S{x+380} 880 {x+430} 900", "none", "#030706", 24) for x in (120, 1050))
    return b + canopy(268, "#030706", 60, 110) + mist(269, 760, 14)


def claws(x, y, s, flip, col):
    return g(path("M0 0 C80 -20 140 10 190 60 M190 60 L250 62 M190 60 L226 104 M190 60 L184 118 M90 -6 C130 -50 150 -80 196 -90", "none", col, 18), x, y, s, flip)


def p27():
    b = vgrad(0, 0, W, H, "#050816", "#142448", "#283c5c")
    r = R(271)
    b += "".join(trunk(x, 700, 38, 760, "#1c2c4a", 272 + x, 3, .8) for x in range(60, 1600, 170))
    b += bolt(560, -20, 273, 520, 10) + bolt(1190, -30, 274, 380, 7)
    b += vgrad(0, 690, W, 210, "#17232c", "#070b10")
    for x, w in ((60, 120), (330, 66), (1260, 72), (1540, 130)):
        b += trunk(x, 900, w, 960, "#060a14", 275 + x, 4)
    b += claws(60, 420, 1.3, 1, "#060a14") + claws(330, 250, 1.0, 1, "#060a14") + claws(1260, 330, 1.2, -1, "#060a14") + claws(1540, 540, 1.1, -1, "#060a14")
    b += ell(205, 190, 10, 5, "#d8ecc8", op(.8)) + ell(245, 190, 10, 5, "#d8ecc8", op(.8))
    for i, x in enumerate((560, 640, 720, 800, 880)):
        b += rot(man(0, 0, .62 + i * .03, "#03060e", r=(50, -170)), x, 800 + (i % 2) * 14, 10)
    b += rot(man(0, 0, .86, "#03060e", r=(80, -220), belt="#7a3a20"), 1030, 806, 9)
    return b + canopy(276, "#060a14", 56, 80) + rain(277, 520)


def p28():
    b = vgrad(0, 0, W, H, "#07080f", "#1a1c30", "#2e2430") + bolt(1330, -20, 281, 340, 6)
    b += "".join(trunk(x, 660, 40, 760, "#161624", 282 + x, 3, .7) for x in range(40, 1650, 190))
    b += vgrad(0, 660, W, 240, "#24181e", "#0a0709")
    b += glow(800, 520, 260, "#ffb868", .3)
    b += man(800, 806, 1.5, "#07050a", belt="#a84a22", l=(-54, -120), r=(54, -120))
    r = R(283)
    for x, y, s, f in ((250, 780, 1.15, 1), (390, 740, 1.0, 1), (520, 770, 1.05, 1), (1080, 770, 1.05, -1), (1220, 742, 1.0, -1), (1380, 782, 1.15, -1)):
        b += rot(man(0, 0, s, "#0b0810", f, r=(110, -200 - r.randint(0, 60)), l=(-40, -140)), x, y, 7 * f)
    b += crowd(284, -40, 240, 900, 4, 1.35, "#030206", "up") + crowd(285, 1340, 1640, 900, 4, 1.35, "#030206", "up", -1)
    b += "".join(circ(x, y, 6, "#ffd070") for x, y in ((415, 512), (441, 514), (1188, 515), (1214, 513), (260, 500), (284, 502)))
    return b + trunk(0, 920, 100, 960, "#030206", 286) + trunk(1610, 920, 110, 960, "#030206", 287) + canopy(288, "#030206", 50, 80) + rain(289, 300)


def p29():
    b = vgrad(0, 0, W, H, "#160d14", "#3a2018", "#4a2a18")
    b += "".join(trunk(x, 700, 40, 760, "#5a3420", 292 + x, 3, .7) for x in range(40, 1650, 180))
    b += glow(800, 210, 1050, "#ffd070", .92) + vgrad(0, 700, W, 200, "#5a3418", "#150a08")
    b += heart(800, 214, 1.05)
    b += man(800, 820, 1.55, "#12080a", l=(-26, -352), r=(26, -352), belt="#a84a22", head=True)
    b += crowd(293, 100, 540, 810, 9, .9, "#241008") + crowd(294, 1070, 1500, 810, 9, .9, "#241008", flip=-1)
    b += kneel(520, 886, 1.3, "#0c0506", 1, False, "up") + kneel(1100, 886, 1.3, "#0c0506", -1, True, "up")
    return b + trunk(10, 920, 150, 960, "#0a0506", 295) + trunk(1590, 920, 160, 960, "#0a0506", 296) + canopy(297, "#0a0506", 50, -20)


def p30():
    b = vgrad(0, 0, W, 520, "#4a86c0", "#f0c890", "#f89860") + circ(1090, 440, 84, "#fff0b8") + glow(1090, 440, 620, "#ffd080", .65)
    b += hill(470, "#b89858", 301, 10) + hill(520, "#9a8c44", 302, 16) + hill(620, "#7c7c34", 303, 20) + hill(770, "#586028", 304, 18)
    b += path("M1090 500 C1040 540 1250 560 1160 620 C1060 690 700 690 760 770 C800 830 1000 850 940 900 L1200 900 C1260 830 960 800 960 760 C960 720 1290 700 1370 620 C1430 560 1150 540 1130 500 Z", "#e8583c")
    b += path("M1100 520 C1090 560 1290 590 1200 640 M900 730 C860 760 920 800 1040 830", "none", "#ffd070", 8, op(.9))
    b += grass(305, 640, 900, "#c8c86a", 170, .9)
    r = R(306)
    b += "".join(circ(r.uniform(300, 1600), r.uniform(630, 890), r.uniform(2, 4.5), "#fff", op(r.uniform(.5, .95))) for _ in range(130))
    b += cloud(120, 120, 2.0, "#38405a", .95) + cloud(420, 90, 1.2, "#48506a", .85)
    b += "".join(trunk(x, 720 + i * 30, 70, 780, "#101a16", 307 + i, 3, .7) for i, x in enumerate((0, 130, 250))) + canopy(308, "#101a16", 24, 150, 90, 330)
    for x, y, s in ((380, 800, .8), (460, 840, .9), (550, 806, .8), (640, 856, .95)):
        b += man(x, y, s, "#1c1810", r=(70, -220)) if x % 100 else woman(x, y, s, "#1c1810", r=(70, -230))
    return b + heart(790, 500, .3) + man(790, 700, .72, "#14100a", r=(12, -270), l=(-12, -270))


def p31():
    b = vgrad(0, 0, W, 600, "#2c3468", "#a8507a", "#f87848", "#fcc468") + circ(800, 570, 110, "#fff0b8") + glow(800, 570, 700, "#ffb060", .7)
    b += cloud(350, 160, 1.4, "#4a3868", .9) + cloud(1280, 220, 1.2, "#6a4070", .85)
    b += hill(580, "#8a4a3a", 311, 10) + hill(660, "#6a3830", 312, 16) + hill(790, "#341c20", 313, 18)
    b += path("M800 590 C760 620 960 640 880 690 C800 740 560 740 600 800 L700 800 C700 760 900 750 960 696 C1020 640 840 620 830 590 Z", "#f06848", e=op(.9))
    b += man(800, 830, 1.9, "#12080c", l=(-130, -196), r=(130, -196), belt="#a84a22", head=True)
    b += glow(800, 520, 130, "#ffe0a0", .55)
    return b + grass(314, 700, 900, "#522a24", 220, 1.2) + eagle(1180, 330, .34, "#2a1a30", .2)


def p32():
    b = vgrad(0, 0, W, 520, "#070a1c", "#17204a", "#34406a") + cloud(300, 120, 1.9, "#10142c") + cloud(920, 190, 1.5, "#171c38") + cloud(1420, 90, 1.7, "#10142c")
    b += stars(321, 40, 120) + ell(1250, 230, 70, 44, "#cdd8f0", op(.28))
    b += water(480, 140, ("#2c3a66", "#141c3c"), 322, "#aab8e0", 1250, 70)
    b += hill(620, "#171a30", 323, 14) + hill(740, "#0e1022", 324, 18) + sparks(325, 6, 120, 1450, 640, 720, .45)
    b += vine(326, -80, 330, 330, 900, 100, ("#0c1a1e", "#112428"), 3, 1.1)
    old = path("M-260 0 C-250 -40 -180 -80 -80 -74 C0 -100 80 -96 130 -60 C170 -54 190 -30 186 0 Z", "#05060d") + ell(196, -52, 34, 30, "#5c463e")
    old += path("M160 -68 C176 -104 236 -96 232 -52 C216 -70 190 -74 168 -52 Z", RED) + path("M224 -50 q22 6 10 20 l-10 -6 Z", "#5c463e") + path("M200 -56 q8 6 18 0", "none", INK, 3)
    b += g(path("M-260 0 C-250 -40 -180 -80 -80 -74 C0 -100 80 -96 130 -60", "none", "#4a5688", 5) + old, 640, 842, 1.35)
    b += sitting(1110, 856, 1.55, "#05060d", -1) + path("M1050 770 Q980 748 872 786", "none", "#05060d", 18)
    b += path("M866 806 C820 722 720 716 620 728 C500 720 400 760 340 842 C500 820 700 836 866 806 Z", "#2c2f55") + path("M850 790 C780 748 660 752 560 776", "none", "#454a7a", 5)
    b += glow(900, 770, 150, "#8fa4d8", .22) + g(ell(196, -52, 34, 30, "#7a6258") + path("M160 -68 C176 -104 236 -96 232 -52 C216 -70 190 -74 168 -52 Z", RED) + path("M224 -50 q22 6 10 20 l-10 -6 Z", "#7a6258") + path("M200 -56 q8 6 18 0", "none", INK, 3), 640, 842, 1.35)
    return b + grass(327, 780, 900, "#1a2040", 130)


PICTURES = {"01_vineyard": p01, "02_red_moon": p02, "03_larra_shadow": p03, "04_great_river": p04, "05_return": p05, "06_judgment": p06, "33_council": p33,
            "07_alone": p07, "34_eagles": p34, "08_singers": p08, "09_loom": p09, "10_boat": p10, "11_hutsul": p11, "12_pipe": p12, "13_scutari": p13,
            "14_convent": p14, "15_polish_river": p15, "16_shadows": p16, "17_bochnia": p17, "18_scarred": p18, "19_krakow": p19, "20_sentry": p20,
            "21_barn": p21, "22_meadow": p22, "23_sparks": p23, "24_swamp_forest": p24, "25_danko_calls": p25, "26_march": p26, "27_storm": p27,
            "28_trial": p28, "29_heart": p29, "30_steppe_open": p30, "31_last_look": p31, "32_sleep": p32}


def cover(title, author, sub, size):
    """3000x3000: the night steppe by the sea; the old woman telling, the shadow, and far off a man holding up his burning heart."""
    b = vgrad(0, 0, 3000, 3000, "#080d2a", "#17204a", "#3a2c56", "#7a3a48", "#2a1a2c")
    b += stars(411, 260, 1900, 3000, 2.0)
    b += glow(2230, 1870, 800, "#ff6a3a", .5) + circ(2230, 1890, 270, "#c83a26") + circ(2140, 1820, 50, "#000", op(.1)) + circ(2320, 1950, 72, "#000", op(.09))
    b += cloud(560, 1420, 2.2, "#1c1a40", .9) + cloud(2500, 1500, 1.8, "#241c46", .9)
    b += g(hill(0, "#2c1c36", 402, 12, 1600, 400), 0, 2000, 1.875)
    b += g(hill(0, "#1e1428", 403, 20, 1600, 400), 0, 2220, 1.875)
    # Danko, far off
    b += glow(900, 1590, 520, "#ffd070", .85) + heart(900, 1590, 1.0) + man(900, 2150, 1.55, "#170c18", l=(-26, -344), r=(26, -344))
    b += sparks(404, 26, 200, 2800, 2080, 2420, 1.7)
    b += g(hill(0, "#110b1a", 405, 22, 1600, 400), 0, 2450, 1.875)
    b += izergil(2050, 2800, 3.3, "#07050c", -1, (150, -168)) + sitting(900, 2820, 2.9, "#07050c")
    b += g(vine(406, -40, 300, 0, 500, 90, bunches=5), 0, 1980, 1.9) + g(vine(407, -40, 300, 0, 500, 90, bunches=5), 2500, 1900, 1.9)
    txt = '<g font-family="Lora, Georgia, serif" text-anchor="middle">'
    txt += f'<text x="1500" y="300" font-size="100" letter-spacing="30" fill="{GOLD}">{author}</text>'
    txt += f'<text x="1500" y="700" font-size="{size}" font-weight="700" fill="{CREAM}">{title}</text>'
    txt += rect(1270, 840, 460, 7, GOLD) + rect(1370, 872, 260, 3, GOLD) + f'<text x="1500" y="1010" font-size="88" letter-spacing="18" fill="{CREAM}" opacity=".85">{sub}</text></g>'
    return svg(b + txt, 3000, 3000, vignette=False)


if __name__ == "__main__":
    os.makedirs("art", exist_ok=True)
    for name, f in PICTURES.items():
        _ids[0] = 0
        open(f"art/{name}.svg", "w", encoding="utf-8").write(svg(f()))
    for fn, a in (("cover", ("Old Izergil", "MAXIM GORKY", "A STORY · 1895", 360)), ("cover_ru", ("Старуха Изергиль", "МАКСИМ ГОРЬКИЙ", "РАССКАЗ · 1895", 270))):
        _ids[0] = 0
        open(f"art/{fn}.svg", "w", encoding="utf-8").write(cover(*a))
    print(len(PICTURES), "pictures + 2 covers")

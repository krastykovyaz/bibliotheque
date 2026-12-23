#!/usr/bin/env python3
"""The illustrations of About Love: art/*.svg (1600x900) and the two covers (3000x3000). A rainy day at Sofyino and the story told in it:
the fields, the court, the Luganoviches' lamplit rooms, the theatre, the train, and the sun after the rain. Flat colour figures.
The same few people look the same everywhere: Anna slender and fair, in blue; Alyokhin long-haired; Burkin small, stout, bald, with a long black
beard; Ivan Ivanych tall, thin, with long white moustaches. Run in this folder."""
import math, os, random

W, H = 1600, 900
INK, CREAM, GOLD = "#17121a", "#efe6d2", "#c79a4a"
SKIN, SKIN2 = "#e4b89a", "#d29c80"
FAIR, BROWN, DARK, GREY = "#e2b45c", "#5a3a24", "#1c141a", "#cfc9c0"
BLUE = "#4f6f9c"


def R(s): return random.Random(s)
def rect(x, y, w, h, f, rx=0, e=""): return f'<rect x="{x:.0f}" y="{y:.0f}" width="{w:.0f}" height="{h:.0f}" rx="{rx}" fill="{f}" {e}/>'
def circ(x, y, r, f, e=""): return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r:.1f}" fill="{f}" {e}/>'
def ell(x, y, rx, ry, f, e=""): return f'<ellipse cx="{x:.1f}" cy="{y:.1f}" rx="{rx:.1f}" ry="{ry:.1f}" fill="{f}" {e}/>'
def path(d, f="none", s=None, w=0, e=""):
    st = f' stroke="{s}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"' if s else ""
    return f'<path d="{d}" fill="{f}"{st} {e}/>'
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


def glow(x, y, r, col="#ffc873", o=0.7):
    i = _id()
    return (f'<defs><radialGradient id="{i}"><stop offset="0" stop-color="{col}" stop-opacity="{o}"/><stop offset=".45" stop-color="{col}" stop-opacity="{o*.35:.2f}"/>'
            f'<stop offset="1" stop-color="{col}" stop-opacity="0"/></radialGradient></defs>' + circ(x, y, r, f"url(#{i})"))


def svg(body, w=W, h=H, vignette=True):
    v = ""
    if vignette:
        v = (f'<defs><radialGradient id="vig" cx=".5" cy=".48" r=".74"><stop offset=".58" stop-color="#000" stop-opacity="0"/>'
             f'<stop offset="1" stop-color="#0a050c" stop-opacity=".5"/></radialGradient></defs><rect width="{w}" height="{h}" fill="url(#vig)"/>')
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}">{body}{v}</svg>'


# ---------------------------------------------------------------- people (feet at 0,0; facing right)
def limb(d, col, w): return path(d, "none", col, w)
def hand(x, y): return circ(x, y, 10, SKIN)


def head(x, y, hair, style="short", beard=None, moust=None, tilt=0):
    """style: short, long, bald, bun, scarf, cook."""
    b = ""
    if style == "long":
        b += path(f"M{x-30} {y-8} C{x-44} {y+30} {x-34} {y+54} {x-8} {y+48} L{x-2} {y} Z", hair)
    if style == "scarf":
        b += path(f"M{x-30} {y-10} C{x-46} {y+30} {x-44} {y+52} {x-40} {y+60} L{x} {y+24} Z", hair)
    b += rect(x - 9, y + 16, 18, 22, SKIN2) + ell(x, y, 24, 29, SKIN)
    b += path(f"M{x+21} {y-6} L{x+31} {y+8} L{x+20} {y+11} Z", SKIN)
    b += circ(x + 12, y - 4, 2.6, INK)
    if style in ("short", "long"):
        b += path(f"M{x-26} {y+4} C{x-34} {y-38} {x+14} {y-46} {x+26} {y-16} C{x+6} {y-22} {x-8} {y-18} {x-12} {y+10} Z", hair)
    elif style == "bald":
        b += path(f"M{x-24} {y-4} C{x-30} {y+14} {x-18} {y+22} {x-12} {y+16} L{x-14} {y-4} Z", hair) + ell(x - 2, y - 20, 9, 4, "#f6d8c2", op(.7))
    elif style == "bun":
        b += path(f"M{x-24} {y+14} C{x-40} {y-34} {x+16} {y-48} {x+28} {y-14} C{x+10} {y-20} {x-8} {y-14} {x-10} {y+6} Z", hair) + circ(x - 24, y - 20, 17, hair)
    elif style == "scarf":
        b += path(f"M{x-28} {y+12} C{x-40} {y-40} {x+20} {y-48} {x+30} {y-12} C{x+6} {y-22} {x-10} {y-12} {x-8} {y+26} Z", hair)
    elif style == "cook":
        b += path(f"M{x-24} {y-16} C{x-46} {y-62} {x+4} {y-70} {x+6} {y-52} C{x+34} {y-62} {x+42} {y-26} {x+24} {y-18} Z", "#f3f0e8") + rect(x - 25, y - 24, 50, 10, "#ddd8cc")
    if beard:
        col, ln = beard
        b += path(f"M{x-6} {y+10} C{x} {y+20} {x+16} {y+18} {x+26} {y+14} C{x+36} {y+ln*.7:.0f} {x+18} {y+ln} {x+8} {y+ln} C{x-6} {y+ln*.8:.0f} {x-10} {y+30} {x-6} {y+10} Z", col)
    if moust:
        b += path(f"M{x+24} {y+13} C{x+16} {y+13} {x+6} {y+22} {x+2} {y+40} C{x+12} {y+26} {x+22} {y+20} {x+30} {y+19} Z", moust)
    return f'<g transform="rotate({tilt} {x} {y+20})">{b}</g>' if tilt else b


def man(x, y, s=1.0, flip=1, coat="#2b2a3a", trousers="#201d28", hair=BROWN, style="short", beard=None, moust=None, sit=False,
        arm=None, arm2=None, wide=1.0, tall=1.0, shirt="#efe9dc", seat=None, tilt=0, chain=False, apron=False):
    """Hip at -140*tall standing (0 = feet), -100 sitting on a seat. Shoulders 125 above the hip. arm / arm2: [(dx, dy), (dx, dy)] elbow and hand, from the shoulder."""
    hip = -100 if sit else -140 * tall
    sh = hip - 122 * tall
    b = ""
    if sit:
        if seat:
            b += rect(-58, -100, 96, 18, seat, 6) + rect(-58, -90, 12, 90, seat) + rect(24, -90, 12, 90, seat) + rect(-62, -220, 14, 138, seat, 6)
        b += limb(f"M-6 {hip-6} L84 {hip-4} L88 -8", trousers, 34) + ell(104, -7, 28, 10, INK)
    else:
        b += limb(f"M-12 {hip} L-18 -10", trousers, 32) + limb(f"M14 {hip} L22 -10", trousers, 32) + ell(-8, -7, 26, 10, INK) + ell(32, -7, 26, 10, INK)
    a2 = arm2 or [(-8, 62), (4, 112)]
    pts = lambda a: f"M0 {sh+16:.0f} L{a[0][0]} {sh+a[0][1]:.0f} L{a[1][0]} {sh+a[1][1]:.0f}"
    b += limb(pts(a2), coat, 23) + hand(a2[1][0], sh + a2[1][1])
    ww = 40 * wide
    b += path(f"M{-ww*.8:.0f} {sh+6:.0f} C{-ww*.4:.0f} {sh-16:.0f} {ww*.4:.0f} {sh-16:.0f} {ww*.85:.0f} {sh+8:.0f} C{ww*1.15*wide:.0f} {sh+60:.0f} {ww*.9:.0f} {hip-30:.0f} {ww*.85:.0f} {hip+14:.0f} L{-ww*.95:.0f} {hip+14:.0f} C{-ww:.0f} {hip-40:.0f} {-ww:.0f} {sh+40:.0f} {-ww*.8:.0f} {sh+6:.0f} Z", coat)
    b += path(f"M-4 {sh-8:.0f} L22 {sh-6:.0f} L15 {sh+46:.0f} Z", shirt)
    if apron:
        b += path(f"M-2 {hip-62:.0f} L{ww*.9:.0f} {hip-62:.0f} L{ww*1.0:.0f} {hip+78:.0f} L-12 {hip+78:.0f} Z", "#e8e3d6")
    if chain:
        b += path(f"M-14 {sh+2:.0f} Q10 {sh+96:.0f} 30 {sh+4:.0f}", "none", GOLD, 6) + circ(9, sh + 54, 11, GOLD)
    b += head(6, sh - 40, hair, style, beard, moust, tilt)
    a = arm or [(14, 66), (22, 116)]
    b += limb(pts(a), coat, 24) + hand(a[1][0], sh + a[1][1])
    return g(b, x, y, s, flip)


def woman(x, y, s=1.0, flip=1, dress=BLUE, hair=FAIR, style="bun", sit=False, arm=None, arm2=None, tilt=0, seat=None, collar="#efe9dc", wide=1.0):
    hip = -108 if sit else -140
    sh = hip - 112
    b = ""
    a2 = arm2 or [(-6, 58), (14, 98)]
    pts = lambda a: f"M0 {sh+14:.0f} L{a[0][0]} {sh+a[0][1]:.0f} L{a[1][0]} {sh+a[1][1]:.0f}"
    if sit and seat:
        b += rect(-60, -108, 100, 18, seat, 6) + rect(-60, -98, 12, 98, seat) + rect(26, -98, 12, 98, seat) + rect(-64, -228, 14, 138, seat, 6)
    b += limb(pts(a2), dress, 18) + hand(a2[1][0], sh + a2[1][1])
    w = wide
    if sit:
        b += path(f"M-22 {hip-14} L22 {hip-14} C46 {hip-8} {66*w:.0f} {hip-4} {80*w:.0f} {hip+16} C{86*w:.0f} -62 {94*w:.0f} -30 {104*w:.0f} 0 L-34 0 C-28 -44 -46 {hip+8} -22 {hip-14} Z", dress)
    else:
        b += path(f"M-22 {hip-14} L22 {hip-14} C{34*w:.0f} -86 {44*w:.0f} -40 {70*w:.0f} 0 L{-74*w:.0f} 0 C{-40*w:.0f} -40 {-36*w:.0f} -90 -22 {hip-14} Z", dress)
    b += path(f"M-24 {sh+8} C-14 {sh-12} 18 {sh-12} 28 {sh+10} C46 {sh+46} 22 {hip-34} 22 {hip} L-22 {hip} C-22 {hip-40} -34 {sh+46} -24 {sh+8} Z", dress)
    b += path(f"M-22 {hip-12} L22 {hip-12}", "none", "#00000040", 9)
    b += path(f"M-9 {sh-7} Q6 {sh+14} 20 {sh-6}", "none", collar, 7)
    b += head(5, sh - 38, hair, style, tilt=tilt)
    a = arm or [(14, 60), (30, 100)]
    b += limb(pts(a), dress, 19) + hand(a[1][0], sh + a[1][1])
    return g(b, x, y, s, flip)


def child(x, y, s=1.0, flip=1, col="#a8484a", hair=FAIR, arm=None):
    return g(woman(0, 0, 1, 1, col, hair, "short", arm=arm), x, y, s * .52, flip)


def alyokhin(x, y, s=1.0, flip=1, young=True, **k):
    k.setdefault("coat", "#3d4a3a" if young else "#6a5a48")
    return man(x, y, s, flip, hair=BROWN, style="long", beard=(BROWN, 36), wide=1.0 if young else 1.25, **k)


def burkin(x, y, s=1.0, flip=1, **k):
    k.setdefault("coat", "#232233")
    return man(x, y, s, flip, hair=DARK, style="bald", beard=(DARK, 112), wide=1.3, tall=.82, **k)


def ivan(x, y, s=1.0, flip=1, **k):
    k.setdefault("coat", "#4a3c3c")
    return man(x, y, s, flip, hair=GREY, style="short", moust=GREY, wide=.88, tall=1.12, **k)


def luganovich(x, y, s=1.0, flip=1, **k):
    k.setdefault("coat", "#1f2a44")
    return man(x, y, s, flip, hair="#8a7a6c", style="bald", beard=("#8a7a6c", 38), wide=1.2, **k)


# ---------------------------------------------------------------- things and rooms
def wall(col, stripe, floor="#3a251c", fy=660, seed=3):
    b = rect(0, 0, W, fy, col) + "".join(rect(x, 0, 14, fy, stripe, 0, op(.5)) for x in range(30, W, 96))
    b += rect(0, fy - 70, W, 70, "#00000030") + rect(0, fy - 76, W, 8, "#00000040")
    b += vgrad(0, fy, W, H - fy, floor, "#180e0e") + "".join(line(800 + (x - 800) * .55, fy, x, H, "#000", 3, op(.28)) for x in range(-600, 2300, 130))
    return b


def rug(x, y, rx, col="#6e2a2c"):
    return ell(x, y, rx, rx * .16, col) + ell(x, y, rx * .86, rx * .13, "none", f'stroke="{GOLD}" stroke-width="4" opacity=".5"')


def window(x, y, w, h, sky=("#7d8794", "#a9b0b8"), rain=True, seed=5, curtain="#6e2a34", garden=True):
    b = rect(x - 14, y - 14, w + 28, h + 28, "#2a1a14", 4) + vgrad(x, y, w, h, *sky)
    if garden:
        r = R(seed)
        for _ in range(16):
            cx = r.uniform(x + 30, x + w - 30)
            ry = r.uniform(24, 52)
            b += ell(cx, y + h - r.uniform(10, h * .22), r.uniform(24, 52) if w > 240 else 28, ry, r.choice(["#4c5e50", "#3d5044", "#5a6a58"]))
        b += rect(x, y + h - 30, w, 30, "#3d5044")
    if rain:
        r = R(seed + 1)
        for _ in range(int(w * h / 1700)):
            a, c = r.uniform(x + 14, x + w), r.uniform(y, y + h - 40)
            b += line(a, c, a - 10, c + r.uniform(18, 38), "#e8eef6", 2, op(f"{r.uniform(.2, .6):.2f}"))
    b += line(x + w / 2, y, x + w / 2, y + h, "#2a1a14", 10) + line(x, y + h * .36, x + w, y + h * .36, "#2a1a14", 8) + rect(x - 24, y + h + 8, w + 48, 18, "#3a261c")
    if curtain:
        for fx, d in ((x - 16, 1), (x + w + 16, -1)):
            b += path(f"M{fx-d*30} {y-30} L{fx+d*w*.2:.0f} {y-30} C{fx+d*w*.16:.0f} {y+h*.4:.0f} {fx+d*8} {y+h*.5:.0f} {fx+d*w*.15:.0f} {y+h+50} L{fx-d*34} {y+h+50} Z", curtain)
        b += rect(x - 62, y - 44, w + 124, 18, GOLD, 6)
    return b


def table(x, y, w, h=170, cloth="#e9e2d0"):
    """y = table top."""
    return path(f"M{x-w/2} {y} L{x+w/2} {y} L{x+w/2+16} {y+h*.62:.0f} Q{x} {y+h*.8:.0f} {x-w/2-16} {y+h*.62:.0f} Z", cloth) + ell(x, y, w / 2, 20, "#f6f1e4") + \
        rect(x - w * .38, y + h * .66, 16, h * .34, "#2a1a14") + rect(x + w * .36, y + h * .66, 16, h * .34, "#2a1a14")


def cup(x, y, s=1.0):
    return g(ell(0, 4, 26, 7, "#cfd6e4") + path("M-17 -22 L17 -22 C15 0 8 4 0 4 C-8 4 -15 0 -17 -22 Z", "#f8f6ee") + path("M16 -18 q16 2 -2 14", "none", "#f8f6ee", 5) + ell(0, -22, 17, 4, "#5a3018"), x, y, s)


def plate(x, y, food="#b8602c", s=1.0):
    return g(ell(0, 0, 60, 14, "#dfe3ea") + ell(0, -2, 44, 9, "#f8f6ee") + ell(-8, -8, 20, 10, food) + ell(16, -6, 16, 8, "#c89048"), x, y, s)


def samovar(x, y, s=1.0):
    b = path("M-40 -20 C-56 -60 -48 -108 -30 -120 L30 -120 C48 -108 56 -60 40 -20 Z", "#c08a3a") + rect(-30, -20, 60, 20, "#9a6a28") + rect(-44, 0, 88, 10, "#9a6a28")
    b += rect(-36, -130, 72, 12, "#d9a850", 4) + rect(-10, -168, 20, 40, "#9a6a28") + circ(0, -174, 14, "#d9a850")
    b += path("M-48 -92 q-24 8 -4 28 M48 -92 q24 8 4 28 M40 -44 l34 6 l0 14", "none", "#9a6a28", 8) + path("M-20 -110 C-32 -80 -30 -50 -22 -30", "none", "#f0cc80", 8)
    return g(b, x, y, s)


def lamp(x, y, s=1.0, shade="#c8603c", halo=True):
    """y = the surface it stands on."""
    out = glow(x, y - 100 * s, 420 * s, "#ffc873", .55) if halo else ""
    b = ell(0, 0, 34, 8, "#8a6a30") + rect(-6, -80, 12, 80, "#b58a42") + ell(0, -40, 18, 14, "#b58a42")
    b += path("M-34 -140 L34 -140 L70 -76 L-70 -76 Z", shade) + rect(-70, -80, 140, 8, GOLD) + ell(0, -72, 48, 8, "#fff0c0")
    return out + g(b, x, y, s)


def frame(x, y, w, h, inner="#4a5a50"):
    return rect(x, y, w, h, GOLD, 4) + rect(x + 10, y + 10, w - 20, h - 20, inner) + path(f"M{x+10} {y+h-30} Q{x+w*.35} {y+h*.4} {x+w*.6} {y+h*.7} T{x+w-10} {y+h*.6} L{x+w-10} {y+h-10} L{x+10} {y+h-10} Z", "#2e3c34")


def piano(x, y, s=1.0):
    """Upright piano; keyboard on the left side; (x, y) = floor under its middle."""
    b = rect(-40, -300, 200, 300, "#160f12", 8) + rect(-52, -312, 224, 20, "#241a1e", 4) + rect(-120, -158, 92, 20, "#241a1e", 4) + rect(-116, -170, 80, 14, "#f4efe2")
    b += "".join(rect(-112 + i * 9, -170, 4, 8, INK) for i in range(8)) + line(-108, -138, -108, 0, "#160f12", 14) + rect(-6, -270, 130, 80, "#2c2024", 6)
    b += path("M-40 -230 L-72 -206 L-40 -190 Z", "#241a1e") + rect(-74, -246, 40, 50, "#f4efe2", 2) + "".join(line(-68, -236 + i * 10, -40, -236 + i * 10, "#6a5a52", 2) for i in range(4))
    return g(b, x, y, s)


def candle(x, y, s=1.0):
    return glow(x, y - 60 * s, 120 * s, "#ffd27a", .6) + g(rect(-6, -48, 12, 48, "#f4efe2") + ell(0, 0, 22, 6, "#b58a42") + path("M0 -82 C14 -62 8 -52 0 -50 C-8 -52 -12 -64 0 -82 Z", "#ffd04a"), x, y, s)


def tree(x, base, h, trunk="#2e2018", leaf=("#3f5a34", "#4e6a3a", "#33482c"), seed=1):
    r = R(seed)
    b = path(f"M{x-14} {base} L{x-6} {base-h*.55:.0f} L{x+8} {base-h*.55:.0f} L{x+16} {base} Z", trunk)
    for _ in range(26):
        b += ell(x + r.uniform(-.26, .26) * h, base - h * .68 + r.uniform(-.24, .24) * h, r.uniform(.09, .17) * h, r.uniform(.07, .12) * h, r.choice(leaf))
    return b


def hill(y, col, seed, amp=26, w=W, h=H):
    r = R(seed)
    xs = list(range(-100, w + 500, 300))
    ys = [y + r.uniform(-amp, amp) for _ in xs]
    d = f"M{xs[0]} {h} L{xs[0]} {ys[0]:.0f} " + " ".join(f"C{xs[i]+110} {ys[i]-14:.0f} {xs[i+1]-110} {ys[i+1]-14:.0f} {xs[i+1]} {ys[i+1]:.0f}" for i in range(len(xs) - 1))
    return path(d + f" L{xs[-1]} {h} Z", col)


def tufts(seed, y0, y1, n, col, w=W):
    r = R(seed)
    out = ""
    for _ in range(n):
        x, y = r.uniform(0, w), r.uniform(y0, y1)
        out += "".join(path(f"M{x:.0f} {y:.0f} q{d*.3:.0f} -18 {d:.0f} {-r.uniform(18, 36):.0f}", "none", col, 3) for d in (-14, -3, 9, 18))
    return out


def house(x, y, s=1.0, wall_="#d9cdb0", roof="#3f6a4a", lit=False):
    b = rect(-190, -130, 380, 130, wall_) + path("M-214 -128 L-140 -206 L140 -206 L214 -128 Z", roof) + rect(-60, -262, 120, 58, wall_) + path("M-80 -258 L0 -306 L80 -258 Z", roof)
    for i, dx in enumerate((-160, -104, -48, 28, 84, 140)):
        b += rect(dx, -102, 30, 54, "#ffc873" if lit and i % 2 == 0 else "#4a4450") + line(dx + 15, -102, dx + 15, -48, wall_, 3)
    b += rect(-12, -64, 28, 64, "#4a3024") + rect(-16, -242, 28, 28, "#4a4450")
    return g(b, x, y, s)


def horse(x, y, s=1.0, flip=1, col="#6a3c24"):
    b = ""
    for a, c in ((-92, -108), (-54, -50), (52, 44), (88, 104)):
        b += path(f"M{a} -130 L{(a+c)/2 + 4:.0f} -64 L{c} 0", "none", col, 20) + ell(c, -3, 14, 7, INK)
    b += path("M-118 -170 C-96 -212 -40 -196 6 -194 C46 -196 64 -214 92 -246 L120 -272 L132 -296 L142 -268 L196 -218 L184 -194 L134 -216 C126 -190 126 -150 94 -126 C40 -104 -60 -104 -106 -126 Z", col)
    b += path("M-114 -176 C-158 -160 -146 -100 -164 -62", "none", INK, 18) + path("M122 -276 C96 -258 80 -232 54 -204", "none", INK, 16) + circ(148, -250, 4, INK)
    return g(b, x, y, s, flip)


def rain(seed, n, o=.4, col="#e8eef6"):
    r = R(seed)
    out = ""
    for _ in range(n):
        a, c = r.uniform(0, W + 60), r.uniform(0, H)
        out += line(a, c, a - 14, c + r.uniform(24, 50), col, 2, op(f"{r.uniform(.12, o):.2f}"))
    return out


# ---------------------------------------------------------------- the pictures
def breakfast():
    b = wall("#8c7a5c", "#7c6a50")
    b += window(160, 130, 330, 360, seed=11) + window(1110, 130, 330, 360, seed=12) + frame(690, 150, 220, 160)
    b += rect(700, 360, 200, 300, "#4a3024") + rect(718, 378, 164, 282, "#2a1a14")
    b += man(800, 668, 1.12, 1, coat="#ded8c8", trousers="#3a3440", style="cook", apron=True, shirt="#ded8c8", wide=1.1, arm=[(20, 66), (-6, 92)])
    b += rug(800, 840, 640)
    b += burkin(330, 850, 1.3, 1, sit=True, seat="#3a2418", arm=[(40, 70), (100, 62)])
    b += ivan(1270, 850, 1.3, -1, sit=True, seat="#3a2418", arm=[(40, 60), (96, 54)])
    b += table(800, 690, 760, 200)
    b += samovar(800, 686, .95) + plate(510, 692) + plate(1090, 692) + plate(650, 706, "#c0342c", .9) + plate(950, 708, "#d9a050", .9) + cup(580, 678) + cup(1020, 678)
    return b


def pelageya():
    b = wall("#54606a", "#48545e", "#32221c")
    b += window(220, 130, 280, 330, ("#4a566a", "#76808e"), seed=21, curtain="#37323f")
    # upstairs: Pelageya by the window, hiding her face
    b += woman(560, 840, 1.55, -1, dress="#8e3438", hair="#c9a24a", style="scarf", sit=True, seat="#3a2418", tilt=14, arm=[(54, 44), (30, -26)], arm2=[(40, 52), (22, -18)], wide=1.1)
    # the door, and below the stair the drunken cook
    b += rect(930, 80, 560, 600, "#241812") + rect(956, 106, 508, 574, "#6a4426") + glow(1210, 330, 340, "#ffb860", .6)
    b += "".join(rect(956 + i * 74, 650 - i * 52, 508 - i * 74, 56, "#3e2a1c") + rect(956 + i * 74, 650 - i * 52, 508 - i * 74, 8, "#8a6440") for i in range(5))
    drunk = man(0, 0, 1.0, -1, coat="#d8d0bc", trousers="#3a3440", style="short", hair="#4a3426", wide=1.15, arm=[(50, 20), (86, -44)], arm2=[(-40, 40), (-60, 100)], tilt=12, apron=True)
    b += f'<g transform="translate(1250 650) rotate(-7)">{drunk}</g>'
    b += rect(956, 106, 508, 574, "none", 0, 'stroke="#241812" stroke-width="22"')
    b += path("M1108 650 l30 -62 l-6 -26 l14 -3 l8 28 l16 62 Z", "#5a8a6a")
    return b


def rain_talk():
    b = wall("#6d5a4e", "#604e44")
    b += window(540, 80, 520, 480, seed=31) + frame(130, 160, 220, 170) + frame(1250, 170, 210, 160, "#5a4a60")
    b += rug(800, 830, 700)
    b += ivan(280, 840, 1.42, 1, sit=True, seat="#5a1e24", arm=[(36, 66), (92, 58)])
    b += burkin(560, 850, 1.42, 1, sit=True, seat="#5a1e24", arm=[(40, 70), (80, 80)])
    b += alyokhin(1240, 845, 1.45, -1, young=False, sit=True, seat="#5a1e24", arm=[(48, 40), (92, 8)], arm2=[(30, 66), (80, 70)])
    b += table(850, 700, 300, 180, "#b8a47c") + samovar(850, 694, .9) + cup(760, 692) + cup(950, 692)
    return b


def fields():
    b = vgrad(0, 0, W, 560, "#7a9cc0", "#b8c8d0", "#ecd8ac") + circ(1330, 190, 56, "#fff2c8") + glow(1330, 190, 260, "#ffe2a0", .8)
    b += hill(500, "#7e9470", 41, 24) + house(310, 502, .8)
    b += "".join(tree(x, 508, 130, seed=50 + i) for i, x in enumerate((80, 140, 500, 560, 1380, 1450, 1520)))
    b += hill(560, "#a89048", 42, 12) + vgrad(0, 585, W, 315, "#6a4a2c", "#2e1e14")
    b += "".join(line(1050 + (x - 1050) * .14, 590, x, 900, "#48301e", 16, op(.85)) for x in range(-1500, 3300, 220))
    b += horse(1030, 790, 1.35)
    # the plough and its traces
    b += path("M680 640 L820 590 M640 650 L890 605", "none", "#2a1a10", 6)
    b += path("M600 690 L700 760 L720 800 L640 800 Z", "#3a3a44") + path("M470 640 L600 690 L690 760 M500 600 L610 690", "none", "#4a2e18", 16) + line(690, 720, 930, 620, "#4a2e18", 12)
    b += alyokhin(410, 820, 1.3, 1, coat="#d8d0bc", arm=[(52, 40), (86, 6)], arm2=[(40, 54), (78, 28)])
    b += tufts(43, 840, 895, 30, "#241810")
    for x, y in ((520, 180), (590, 220), (680, 160), (760, 230)):
        b += path(f"M{x} {y} q18 -16 30 0 q12 -16 30 0", "none", "#3a3a4a", 4)
    return b


def court():
    b = wall("#4e5a4c", "#455142", "#3a271c")
    b += window(110, 90, 240, 400, ("#a8b4c4", "#d8dce0"), rain=False, seed=51, garden=False) + window(1250, 90, 240, 400, ("#a8b4c4", "#d8dce0"), rain=False, seed=52, garden=False)
    b += frame(690, 70, 220, 270, "#3a2430") + ell(800, 160, 34, 42, SKIN2) + path("M740 330 C750 220 850 220 860 330 Z", "#1f2a44")
    # the bench of judges
    for x, f in ((540, 1), (1090, -1)):
        b += rect(x - 70, 300, 140, 330, "#3a2014", 30)
    b += rect(730, 330, 140, 330, "#3a2014", 30)
    b += luganovich(540, 700, 1.2, 1, sit=True, arm=[(40, 66), (90, 60)])
    b += alyokhin(800, 690, 1.28, 1, coat="#1a1822", sit=True, chain=True, arm=[(30, 70), (74, 70)])
    b += man(1095, 700, 1.2, -1, coat="#2a2432", hair=GREY, style="short", beard=(GREY, 56), sit=True, chain=True, arm=[(40, 66), (90, 60)])
    b += rect(300, 560, 1000, 40, "#5a3220", 6) + rect(330, 600, 940, 210, "#42241a") + "".join(rect(360 + i * 190, 628, 150, 150, "#52301f", 8) for i in range(5))
    b += rect(520, 548, 90, 14, "#e9e2d0") + rect(780, 544, 110, 16, "#e9e2d0") + rect(1040, 540, 60, 22, "#6e2a2c") + rect(700, 520, 20, 40, GOLD) + circ(710, 516, 12, GOLD)
    b += man(150, 900, 1.35, 1, coat="#1c1a24", hair=DARK) + man(1460, 900, 1.35, -1, coat="#23202c", hair=BROWN, moust=BROWN)
    return b


def dinner():
    b = wall("#7a3f3a", "#6c3632")
    b += window(120, 120, 250, 360, ("#26304e", "#6a6a86"), rain=False, seed=61, curtain="#2e3a30") + frame(1180, 150, 240, 180) + frame(660, 90, 280, 200, "#5a5040")
    b += glow(800, 420, 520, "#ffc873", .55) + rug(800, 850, 650, "#3a2c40")
    b += alyokhin(300, 862, 1.45, 1, coat="#1c1a24", sit=True, seat="#3a2014", arm=[(36, 66), (90, 56)])
    b += woman(830, 800, 1.45, -1, sit=True, seat="#3a2014", tilt=-8, arm=[(36, 56), (74, 58)])
    b += luganovich(1300, 862, 1.45, -1, sit=True, seat="#3a2014", arm=[(40, 58), (104, 40)])
    b += table(800, 670, 780, 220) + plate(520, 672) + plate(830, 690, "#a8743c") + plate(1090, 672)
    b += lamp(660, 668, 1.1, "#e0a04a") + cup(970, 660) + path("M1000 668 L1000 590 C990 575 996 560 1010 556 C1026 560 1030 576 1020 590 L1020 668 Z", "#8a2a34")
    return b


def coffee_piano():
    b = wall("#5c4a66", "#52415c")
    b += window(80, 110, 250, 370, ("#1a2040", "#3a3a66"), rain=False, seed=71, curtain="#7a4a2a") + frame(620, 130, 260, 190)
    b += rug(750, 840, 640)
    b += piano(1180, 790, 1.5)
    b += candle(1190, 322, 1.0) + candle(1330, 322, 1.0)
    # two at one keyboard
    b += luganovich(860, 835, 1.38, 1, sit=True, seat="#3a2014", arm=[(44, 56), (104, 70)], arm2=[(30, 62), (86, 74)])
    b += woman(960, 850, 1.4, 1, sit=True, seat="#3a2014", arm=[(34, 50), (66, 58)], arm2=[(24, 56), (50, 62)])
    b += table(380, 700, 220, 170, "#b8a47c") + lamp(330, 696, .9) + cup(430, 694)
    b += alyokhin(180, 850, 1.38, 1, coat="#1c1a24", sit=True, seat="#5a1e24", arm=[(30, 62), (66, 46)])
    for x, y in ((900, 270), (980, 200), (1060, 160), (760, 380)):
        b += ell(x, y, 13, 10, CREAM, op(.75)) + path(f"M{x+12} {y} L{x+12} {y-54} q20 6 22 24", "none", CREAM, 4, op(.75))
    return b


def theatre():
    b = rect(0, 0, W, H, "#3a0f18") + glow(800, 60, 700, "#ffd890", .45)
    # tiers of boxes
    for y, n in ((70, 9), (230, 9)):
        for i in range(n):
            x = 40 + i * 180
            b += path(f"M{x} {y+130} L{x} {y+50} Q{x+70} {y-20} {x+140} {y+50} L{x+140} {y+130} Z", "#1e080e")
            r = R(i + y)
            for k in range(r.randint(1, 2)):
                hx = x + 40 + k * 56
                b += circ(hx, y + 78, 16, "#7a4a44") + path(f"M{hx-30} {y+130} C{hx-24} {y+86} {hx+24} {y+86} {hx+30} {y+130} Z", r.choice(["#5a3a50", "#2a2438", "#6a4a3a"]))
        b += rect(0, y + 128, W, 22, "#8a5a28") + rect(0, y + 128, W, 6, GOLD)
    # the governor's box, near
    b += path("M330 900 L330 300 Q800 60 1270 300 L1270 900 Z", "#5a1622") + path("M390 900 L390 340 Q800 140 1210 340 L1210 900 Z", "#24090f") + glow(800, 520, 420, "#ffc873", .45)
    b += woman(560, 880, 1.5, 1, dress="#4a3a58", hair=GREY, wide=1.2, sit=True)
    b += woman(790, 870, 1.55, 1, dress="#6c8ab4", sit=True, tilt=6, arm=[(36, 54), (66, 62)])
    b += alyokhin(1070, 880, 1.55, -1, coat="#141219", sit=True, arm=[(24, 62), (60, 80)])
    b += rect(300, 735, 1000, 40, "#b8862e", 8) + rect(330, 775, 940, 125, "#6e1c28")
    b += "".join(circ(420 + i * 128, 836, 24, "none", f'stroke="{GOLD}" stroke-width="6"') for i in range(7))
    b += path("M330 900 L330 300 C400 380 440 520 370 640 C410 720 420 820 440 900 Z", "#8a2430") + path("M1270 900 L1270 300 C1200 380 1160 520 1230 640 C1190 720 1180 820 1160 900 Z", "#8a2430")
    return b


def fireplace(x, y, s=1.0):
    b = rect(-170, -330, 340, 330, "#cfc4b0") + rect(-196, -354, 392, 30, "#e4dac6", 4) + path("M-108 0 L-108 -180 Q0 -270 108 -180 L108 0 Z", "#140a0a")
    b += line(-70, -22, 60, -44, "#3a1c10", 18) + line(70, -22, -60, -44, "#3a1c10", 18)
    b += path("M-60 -24 C-72 -76 -30 -84 -30 -128 C-6 -98 -10 -82 2 -78 C-8 -128 24 -146 18 -184 C50 -142 34 -116 40 -96 C52 -102 54 -116 54 -126 C76 -92 80 -50 58 -24 Z", "#e8581f")
    b += path("M-34 -24 C-42 -58 -12 -66 -10 -100 C12 -76 6 -64 16 -60 C14 -86 28 -98 28 -112 C46 -80 40 -46 28 -24 Z", "#ffc04a")
    b += rect(-130, -400, 22, 48, "#b58a42") + rect(108, -400, 22, 48, "#b58a42") + circ(0, -400, 44, "#b58a42") + circ(0, -400, 34, "#f4efe2") + path("M0 -400 L0 -426 M0 -400 L18 -392", "none", INK, 5)
    return glow(x, y - 90 * s, 560 * s, "#ff9a45", .55) + g(b, x, y, s)


def fireside_tea():
    b = wall("#463a52", "#3d3248", "#2e1e18")
    b += frame(110, 150, 220, 170) + rect(1250, 90, 270, 580, "#2a1a14") + rect(1272, 112, 226, 558, "#6a4a30") + glow(1385, 420, 220, "#ffd090", .5)
    # through the door: the cradle bed of the little girl, and the mother looking in
    b += path("M1300 600 q85 60 170 0 l-14 -60 l-142 0 Z", "#8a5a38") + ell(1385, 540, 70, 18, "#f4efe2") + circ(1350, 530, 17, SKIN) + path("M1334 524 q16 -22 32 0 Z", FAIR)
    b += woman(1230, 790, 1.35, 1, tilt=6, arm=[(34, 40), (66, 18)])
    b += fireplace(640, 690, 1.2) + rug(660, 840, 560)
    b += alyokhin(230, 850, 1.45, 1, coat="#1c1a24", sit=True, seat="#5a1e24", arm=[(36, 56), (88, 38)])
    b += cup(366, 566, 1.3)
    b += luganovich(1000, 850, 1.38, -1, sit=True, seat="#5a1e24", arm=[(40, 62), (92, 52)])
    b += table(660, 790, 190, 100, "#b8a47c") + samovar(660, 786, .62) + cup(590, 786) + cup(730, 786)
    return b


def parcel(x, y, w, h, col):
    return rect(x, y, w, h, col, 4) + line(x + w / 2, y, x + w / 2, y + h, "#6a2a24", 4) + line(x, y + h / 2, x + w, y + h / 2, "#6a2a24", 4)


def hall_parcels():
    b = wall("#8a7656", "#7c6a4c")
    b += rect(1110, 70, 340, 600, "#3a2418") + rect(1136, 96, 288, 574, "#9fb0c0") + "".join(circ(R(i).uniform(1146, 1414), R(i + 99).uniform(106, 640), 3, "#fff") for i in range(70))
    b += path("M1424 96 L1330 130 L1330 690 L1424 670 Z", "#5a3a24") + circ(1348, 400, 9, GOLD)
    # coat rack and mirror
    b += rect(140, 180, 300, 18, "#3a2418") + path("M200 196 C170 300 150 400 170 470 L250 470 C240 380 230 280 210 196 Z", "#2a2432") + path("M340 196 C320 300 300 380 310 440 L390 440 C386 340 370 260 352 196 Z", "#6a3a30")
    b += ell(600, 300, 90, 140, GOLD) + ell(600, 300, 74, 124, "#9fb4bc") + path("M560 250 L610 200", "none", "#e8f0f4", 8)
    b += rug(800, 850, 640)
    b += woman(1010, 850, 1.6, -1, dress="#3f5a82", arm=[(40, 40), (66, 8)], arm2=[(20, 60), (50, 66)])
    b += ell(1004, 424, 62, 16, "#2a2438") + path("M968 420 C968 380 1040 380 1040 420 Z", "#2a2438") + path("M1030 396 q50 -40 40 -4 q-10 18 -40 14 Z", "#a8484a")
    b += alyokhin(560, 850, 1.6, 1, arm=[(34, 66), (104, 52)], arm2=[(20, 76), (90, 78)])
    b += parcel(660, 558, 120, 76, "#c8a878") + parcel(676, 502, 92, 56, "#a8b8a0") + parcel(692, 456, 60, 46, "#d8c0a0")
    b += child(270, 860, 1.9, 1, arm=[(40, 40), (74, 10)])
    return b


def window_whisper():
    b = wall("#4f6460", "#465a56")
    b += window(180, 90, 440, 470, ("#c8b890", "#e8d8b0"), rain=False, seed=111, curtain="#7a3030") + glow(400, 320, 420, "#ffe2a8", .4)
    b += frame(1230, 150, 220, 170)
    b += rug(850, 840, 640)
    b += luganovich(320, 800, 1.45, 1, tilt=10, arm=[(34, 50), (60, 30)])
    b += woman(525, 800, 1.45, -1, tilt=10, arm=[(34, 46), (56, 20)])
    # Alyokhin at the desk over his bills, trying not to see
    b += alyokhin(1250, 860, 1.5, -1, sit=True, seat="#3a2014", tilt=10, arm=[(46, 46), (62, -20)], arm2=[(36, 70), (90, 66)])
    b += rect(820, 668, 330, 26, "#5a3220", 4) + rect(840, 694, 26, 176, "#3a2014") + rect(1100, 694, 26, 176, "#3a2014") + rect(866, 694, 234, 60, "#4a2a1a")
    b += "".join(f'<g transform="rotate({a} {x} 662)">{rect(x - 40, 656, 80, 12, "#efe9dc")}</g>' for x, a in ((890, -5), (960, 6), (1040, -3))) + lamp(860, 668, .85, "#3f6a4a", False)
    return b


def barn_night():
    b = rect(0, 0, W, H, "#1c140f") + "".join(rect(x, 0, 92, 700, "#2a1e16" if (x // 96) % 2 else "#241a13") for x in range(0, W, 96))
    # the open barn door: night, moon, and the memory of her
    b += path("M860 700 L860 150 L1440 150 L1440 700 Z", "#0e1636") + vgrad(878, 170, 544, 480, "#101a40", "#34457a") + circ(1320, 260, 46, "#eef0fa") + glow(1320, 260, 220, "#aebbe8", .55)
    r = R(121)
    b += "".join(circ(r.uniform(890, 1410), r.uniform(180, 460), r.uniform(1, 2.6), "#e9eefc", op(f"{r.uniform(.3, .9):.2f}")) for _ in range(70))
    b += path("M878 560 C1000 520 1120 570 1220 540 C1320 515 1380 550 1422 540 L1422 690 L878 690 Z", "#0a0f24")
    b += glow(1090, 440, 200, "#cdd8ff", .35) + g(woman(0, 0, 1.15, -1, dress="#aebbe8", hair="#f0e0b0", collar="#fff"), 1090, 650, e=op(".55"))
    b += line(1150, 150, 1150, 700, "#1c140f", 0)
    b += rect(840, 130, 40, 590, "#3a2818") + rect(1420, 130, 40, 590, "#3a2818") + rect(840, 120, 620, 40, "#3a2818")
    b += vgrad(0, 700, W, 200, "#3a2a18", "#140e08")
    r = R(122)
    b += "".join(line(a := r.uniform(0, 1600), c := r.uniform(700, 890), a + r.uniform(-40, 40), c - r.uniform(2, 22), "#a8843c", 3, op(.6)) for _ in range(260))
    # the sledge, and the man in it with open eyes
    b += path("M140 790 C100 790 80 740 100 700 M140 790 L720 790", "none", "#6a3c20", 20) + line(220, 790, 220, 730, "#4a2a18", 16) + line(640, 790, 640, 730, "#4a2a18", 16)
    b += path("M170 640 L220 740 L700 740 L730 660 L690 650 L640 690 L260 690 L230 620 Z", "#5a3420")
    b += path("M300 690 C360 640 460 668 540 648 C610 636 660 652 690 690 Z", "#4a4660") + path("M600 662 L676 640 L700 662 L650 682 Z", "#3a2a1a")
    lying = head(0, 0, BROWN, "long", (BROWN, 36))
    b += f'<g transform="translate(300 646) rotate(-70) scale(1.35)">{lying}</g>'
    b += path("M300 690 C350 650 420 640 470 668 L460 692 Z", "#5a566e")
    b += glow(130, 520, 240, "#ffb860", .35) + rect(110, 500, 36, 56, "#ffcf7a", 6) + rect(104, 488, 48, 14, "#2a2020") + line(128, 440, 128, 488, "#2a2020", 4)
    return b


def silence():
    b = wall("#31445a", "#2b3c50", "#2e1e18")
    b += window(660, 100, 300, 380, ("#101838", "#2e3a66"), rain=False, seed=131, curtain="#5a2a34", garden=False) + circ(880, 190, 30, "#eef0fa")
    b += frame(130, 140, 220, 170) + rug(800, 840, 660, "#3a3050")
    b += table(800, 700, 200, 180, "#b8a47c") + lamp(800, 696, 1.35, "#d98a3c") + cup(870, 694)
    b += woman(520, 850, 1.55, 1, sit=True, seat="#5a1e24", tilt=12, arm=[(30, 58), (66, 78)], arm2=[(22, 62), (52, 82)])
    b += rect(485, 700, 70, 40, "#efe9dc") + path("M520 706 q30 10 60 -4", "none", "#a8484a", 4)
    b += alyokhin(1150, 850, 1.55, -1, sit=True, seat="#5a1e24", tilt=8, arm=[(36, 60), (70, 86)], arm2=[(28, 66), (60, 90)])
    b += piano(1480, 790, 1.0)
    return b


def lantern(x, y, s=1.0):
    return glow(x, y - 330 * s, 260 * s, "#ffcf7a", .8) + g(line(0, 0, 0, -300, "#14101a", 14) + path("M-28 -352 L28 -352 L18 -298 L-18 -298 Z", "#ffd98a") + path("M-34 -352 L0 -378 L34 -352 Z", "#14101a") + rect(-20, -300, 40, 10, "#14101a"), x, y, s)


def theatre_walk():
    b = vgrad(0, 0, W, 620, "#0d1230", "#28305a", "#5a4a6a")
    r = R(141)
    b += "".join(circ(r.uniform(0, 1600), r.uniform(0, 260), r.uniform(.8, 2.2), "#e9eefc", op(f"{r.uniform(.2, .8):.2f}")) for _ in range(80))
    # the theatre behind, and houses
    b += rect(60, 270, 460, 350, "#1c1a30") + path("M40 272 L290 160 L540 272 Z", "#242140") + "".join(rect(100 + i * 100, 300, 34, 320, "#38345a") for i in range(5))
    b += "".join(rect(150 + i * 100, 450, 40, 170, "#ffc873") for i in range(3))
    for x, w, h in ((640, 200, 230), (860, 160, 300), (1040, 240, 200), (1300, 300, 280)):
        b += rect(x, 620 - h, w, h, "#171528") + path(f"M{x-12} {622-h} L{x+w/2} {570-h} L{x+w+12} {622-h} Z", "#110f20")
        for i in range(int(w // 70)):
            for k in range(int(h // 100)):
                b += rect(x + 24 + i * 70, 646 - h + k * 94, 26, 44, "#ffc873" if R(x + i * 7 + k).random() < .3 else "#2e2a46")
    b += vgrad(0, 620, W, 280, "#4a4258", "#17141f")
    b += "".join(ell(R(i).uniform(0, 1600), R(i + 50).uniform(660, 890), R(i + 7).uniform(20, 60), 8, "#6a6080", op(.35)) for i in range(60))
    b += lantern(330, 760, 1.15) + lantern(1330, 700, .95)
    b += alyokhin(720, 850, 1.55, 1, coat="#141219", arm=[(34, 66), (66, 94)])
    b += woman(900, 850, 1.55, -1, dress="#42648c", tilt=8, arm=[(30, 66), (62, 96)])
    b += ell(893, 438, 52, 14, "#1e1a2c") + path("M862 434 C862 400 924 400 924 434 Z", "#1e1a2c")
    return b


def dacha():
    b = vgrad(0, 0, W, 560, "#8aa4bc", "#d0c8b8", "#ecc890") + glow(260, 400, 380, "#ffd890", .6)
    b += hill(520, "#8a8a54", 151, 18)
    b += "".join(tree(x, 560, 270, leaf=("#a87a2c", "#6a7a34", "#8a6a2a"), seed=160 + i) for i, x in enumerate((830, 940, 1380, 1490)))
    b += house(1150, 560, 1.0) + vgrad(0, 560, W, 340, "#9a7c48", "#4a3420")
    b += "".join(line(x, 556, x, 600, "#e9e2d0", 7) for x in range(780, 1620, 34)) + line(780, 570, 1600, 570, "#e9e2d0", 6)
    b += path("M1060 580 C900 650 700 760 560 900 L1060 900 C1060 760 1100 650 1160 580 Z", "#c8a870", e=op(.85))
    r = R(152)
    b += "".join(ell(r.uniform(0, 1600), r.uniform(620, 890), 9, 5, r.choice(["#d9a23a", "#b8602c", "#e0c050"])) for _ in range(150))
    # the carriage driving away, those in it looking back
    wheel = lambda x, y, rr: circ(x, y, rr, "none", 'stroke="#2a1a10" stroke-width="12"') + "".join(line(x, y, x + math.cos(i * math.pi / 4) * rr, y + math.sin(i * math.pi / 4) * rr, "#2a1a10", 6) for i in range(8))
    b += horse(230, 800, 1.1, -1) + line(300, 690, 480, 700, "#2a1a10", 10)
    b += luganovich(545, 790, 1.0, 1, sit=True) + woman(700, 790, 1.05, 1, sit=True, tilt=-6) + alyokhin(820, 795, 1.0, 1, coat="#1c1a24", sit=True)
    b += path("M440 640 L900 640 L860 740 L480 740 Z", "#3a2430") + path("M880 650 C940 580 930 510 880 490 C870 550 862 600 840 650 Z", "#241820")
    b += wheel(540, 750, 78) + wheel(830, 740, 88)
    return b


def compartment():
    b = rect(0, 0, W, H, "#5a3a24") + "".join(rect(x, 0, 8, H, "#4a2e1c") for x in range(70, W, 130))
    # window with the platform outside
    b += rect(500, 90, 600, 420, "#2a1a10", 26) + vgrad(524, 114, 552, 372, "#c8b8a0", "#8a8498")
    b += rect(524, 380, 552, 106, "#4a4450") + "".join(man(x, 486, .62, f, coat="#34303e") for x, f in ((590, 1), (990, -1))) + woman(1040, 486, .58, -1, dress="#4a3a50") + child(645, 486, 1.0)
    b += lantern(700, 486, .62) + line(800, 114, 800, 486, "#2a1a10", 14)
    # seats and the luggage rack with the basket
    for x in (30, 1240):
        b += rect(x, 330, 330, 420, "#6e2430", 30) + rect(x - 10, 660, 350, 90, "#842c3a", 20) + "".join(circ(x + 60 + i * 70, 420 + (i % 2) * 70, 9, "#4a141e") for i in range(4))
    b += rect(40, 200, 340, 12, GOLD) + path("M60 210 L60 250 M360 210 L360 250", "none", GOLD, 8)
    b += path("M130 200 L148 130 L270 130 L288 200 Z", "#b8863c") + path("M165 130 Q209 66 253 130", "none", "#8a5a24", 12) + "".join(line(150 + i * 3, 148 + i * 18, 270 - i * 3, 148 + i * 18, "#8a5a24", 4) for i in range(3))
    b += vgrad(0, 750, W, 150, "#2e1a12", "#140b08") + glow(800, 480, 520, "#ffc873", .3)
    b += alyokhin(690, 880, 2.05, 1, coat="#232030", tilt=14, arm=[(56, 40), (96, 52)], arm2=[(40, 70), (94, 94)])
    b += woman(912, 880, 2.0, -1, tilt=20, arm=[(46, 30), (90, 6)], arm2=[(34, 56), (80, 56)])
    return b


def train():
    b = vgrad(0, 0, W, 600, "#2a2c50", "#6a5470", "#d07a58", "#f0b468")
    b += hill(560, "#3c3450", 171, 20) + vgrad(0, 580, W, 320, "#4a3c34", "#171012")
    # the line, and the train going west
    b += line(0, 612, 1600, 612, "#17121a", 8)
    car = lambda x: rect(x, 530, 150, 66, "#1c1620", 6) + "".join(rect(x + 14 + i * 34, 542, 22, 24, "#ffcf7a") for i in range(4)) + circ(x + 30, 604, 11, INK) + circ(x + 120, 604, 11, INK)
    b += "".join(car(x) for x in (360, 520, 680)) + rect(220, 540, 128, 58, "#14101a", 14) + rect(310, 508, 46, 90, "#14101a", 4) + rect(240, 506, 24, 40, "#14101a") + circ(250, 604, 13, INK) + circ(325, 604, 13, INK)
    r = R(172)
    for i in range(20):
        b += ell(272 + i * 36 + r.uniform(-10, 10), 478 - i * 9 + r.uniform(-12, 12), 24 + i * 3.4, 18 + i * 2.2, "#e8d8d0", op(f"{max(.08, .62 - i * .028):.2f}"))
    # the road home on foot
    b += path("M760 900 C900 780 1220 720 1300 660 C1340 636 1380 622 1420 616 L1436 618 C1400 640 1380 670 1360 690 C1300 750 1180 800 1190 900 Z", "#7a6250", e=op(.85))
    for x in (60, 100, 1500):
        b += line(x, 660, x, 330, "#14101a", 10) + line(x - 30, 350, x + 30, 350, "#14101a", 7)
    b += tufts(173, 660, 890, 90, "#0e0a0c")
    walker = alyokhin(0, 0, 1.45, 1, coat="#141018", tilt=18, arm=[(10, 66), (14, 120)], shirt="#8a7a80")
    b += g(walker, 1030, 840)
    return b


def balcony():
    b = vgrad(0, 0, W, 520, "#5a94c8", "#a8cce0", "#e8ecd8") + circ(1270, 150, 54, "#fff6d0") + glow(1270, 150, 330, "#fff0b0", .85)
    for cx, cy, s in ((260, 150, 1.0), (640, 90, .7), (1500, 300, .8)):
        b += "".join(ell(cx + dx * s, cy + dy * s, rx * s, ry * s, "#f4f6f8") for dx, dy, rx, ry in ((0, 0, 100, 38), (-80, 16, 70, 26), (84, 14, 80, 28), (14, -24, 60, 36)))
    # rainbow after the rain
    for i, c in enumerate(("#d8584c", "#e8a040", "#e8d458", "#68a860", "#5888c0")):
        b += path(f"M{-40+i*13} 520 C{150+i*13} {40+i*13} {750-i*13} {40+i*13} {940-i*13} 520", "none", c, 13, op(.38))
    b += hill(440, "#6a906a", 181, 24) + hill(500, "#4e7848", 182, 16)
    # the broad reach of the river, shining like a mirror
    b += path("M0 540 C300 515 520 555 800 535 C1100 515 1380 545 1600 525 L1600 660 C1300 690 1000 650 760 680 C500 705 220 660 0 690 Z", "#b8d8e8")
    r = R(183)
    b += "".join(line(a := r.uniform(0, 1500), c := r.uniform(555, 665), a + r.uniform(20, 90), c, "#fff", 4, op(f"{r.uniform(.4, .95):.2f}")) for _ in range(90))
    b += glow(1200, 600, 220, "#fffbe0", .7) + hill(710, "#3c6438", 184, 14)
    b += "".join(tree(x, y, h, leaf=("#3f6a34", "#5a8a3c", "#2e5230"), seed=190 + i) for i, (x, y, h) in enumerate(((90, 760, 300), (260, 770, 220), (1360, 750, 240), (1520, 770, 330), (620, 760, 150), (980, 755, 170))))
    # the balcony
    b += rect(0, 800, W, 100, "#8a6a4a") + "".join(line(x, 800, x - 40, 900, "#5a4230", 3) for x in range(60, 1700, 110))
    b += ivan(640, 862, 1.55, 1, arm=[(36, 62), (80, 70)]) + burkin(930, 862, 1.55, -1, arm=[(34, 66), (76, 72)])
    b += "".join(path(f"M{x+8} 756 C{x+26} 778 {x+2} 796 {x+12} 840 L{x+28} 840 C{x+38} 796 {x+14} 778 {x+32} 756 Z", "#e9e2d0") for x in range(10, 1600, 86))
    b += rect(0, 736, W, 24, "#f4efe2") + rect(0, 836, W, 22, "#d8d0bc")
    return b


PICTURES = {"01_breakfast": breakfast, "02_pelageya": pelageya, "03_rain_talk": rain_talk, "04_fields": fields, "05_court": court, "06_dinner": dinner,
            "07_coffee_piano": coffee_piano, "08_theatre": theatre, "09_fireside_tea": fireside_tea, "10_hall_parcels": hall_parcels,
            "11_window_whisper": window_whisper, "12_barn_night": barn_night, "13_silence": silence, "14_theatre_walk": theatre_walk,
            "15_dacha": dacha, "16_compartment": compartment, "17_train": train, "18_balcony": balcony}


def cover(title, author, sub):
    """3000x3000: a rain-grey evening, the tall window of a railway carriage, and in it the two who are saying good-bye."""
    b = vgrad(0, 0, 3000, 3000, "#141a34", "#2b3354", "#54485e", "#1a1018")
    r = R(201)
    for _ in range(700):
        a, c = r.uniform(0, 3100), r.uniform(0, 3000)
        b += line(a, c, a - 30, c + r.uniform(50, 110), "#dfe6f6", 4, op(f"{r.uniform(.06, .24):.2f}"))
    # the carriage window
    b += rect(760, 1200, 1480, 1560, "#2a160e", 220) + rect(830, 1270, 1340, 1420, "#8a5a2c", 170)
    cid = _id()
    inside = vgrad(900, 1340, 1200, 1280, "#f0c47a", "#c07a50", "#6a3a40") + glow(1500, 1750, 640, "#ffe2a0", .85)
    pair = alyokhin(1290, 3060, 4.2, 1, coat="#1e1a2a", tilt=14, arm=[(50, 40), (92, 52)], arm2=[(40, 70), (90, 94)])
    pair += woman(1752, 3060, 4.1, -1, dress="#3f5f8e", tilt=18, arm=[(46, 30), (86, 8)], arm2=[(34, 56), (76, 58)])
    b += f'<defs><clipPath id="{cid}"><rect x="900" y="1340" width="1200" height="1280" rx="110"/></clipPath></defs><g clip-path="url(#{cid})">{inside}{pair}</g>'
    b += rect(900, 1340, 1200, 1280, "none", 110, 'stroke="#c79a4a" stroke-width="16"')
    b += rect(700, 2700, 1600, 90, "#c79a4a", 20) + rect(0, 2790, 3000, 210, "#120a10")
    r = R(202)
    for _ in range(200):
        a, c = r.uniform(920, 2090), r.uniform(1360, 2580)
        b += path(f"M{a:.0f} {c:.0f} q{-6} {r.uniform(20, 70):.0f} {-12} {r.uniform(60, 120):.0f}", "none", "#fff4e0", 5, op(f"{r.uniform(.08, .28):.2f}"))
    txt = '<g font-family="Lora, Georgia, serif" text-anchor="middle">'
    txt += f'<text x="1500" y="300" font-size="100" letter-spacing="30" fill="{GOLD}">{author}</text>'
    txt += f'<text x="1500" y="700" font-size="340" font-weight="700" fill="{CREAM}">{title}</text>'
    txt += rect(1270, 830, 460, 7, GOLD) + rect(1370, 862, 260, 3, GOLD) + f'<text x="1500" y="1010" font-size="88" letter-spacing="18" fill="{CREAM}" opacity=".85">{sub}</text></g>'
    return svg(b + txt, 3000, 3000, vignette=False)


if __name__ == "__main__":
    os.makedirs("art", exist_ok=True)
    for name, f in PICTURES.items():
        _ids[0] = 0
        open(f"art/{name}.svg", "w", encoding="utf-8").write(svg(f()))
    for fn, a in (("cover", ("About Love", "ANTON CHEKHOV", "A STORY · 1898")), ("cover_ru", ("О любви", "АНТОН ЧЕХОВ", "РАССКАЗ · 1898"))):
        _ids[0] = 0
        open(f"art/{fn}.svg", "w", encoding="utf-8").write(cover(*a))
    print(len(PICTURES), "pictures + 2 covers")

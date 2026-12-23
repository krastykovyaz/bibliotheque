#!/usr/bin/env python3
"""Drawing helpers for the illustrations of The Cossacks (copy of the Garnet Bracelet helpers + Caucasus helpers at the end, `hat` for men) (1600x900; flat-colour figures, rooms, trees, skies), after the helpers of The Diary of a Superfluous Man."""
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
        arm=None, arm2=None, wide=1.0, tall=1.0, shirt="#efe9dc", seat=None, tilt=0, chain=False, apron=False, hat=None, gaz=None, sword=None):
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
    if hat:
        b += hat(6, sh - 40)
    if gaz:
        b += "".join(rect(-4 + k * 9 - 8, sh + 30 + k * 0, 5, 30, gaz) for k in range(5)) + "".join(rect(-30 + k * 9, sh + 34, 5, 28, gaz) for k in range(0))
    if sword:
        b += path(f"M-30 {hip-8:.0f} L30 {hip+40:.0f}", "none", sword, 6)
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




# ================================================================ Caucasus helpers (The Cossacks)
def papakha(col="#2a2018", crown=None):
    """A tall fur Cossack hat, for man(hat=...)."""
    def f(x, y):
        o = path(f"M{x-27} {y-12} C{x-34} {y-62} {x+30} {y-66} {x+30} {y-12} C{x+14} {y-20} {x-12} {y-20} {x-27} {y-12} Z", col)
        if crown:
            o += path(f"M{x-10} {y-58} L{x+14} {y-58} L{x+10} {y-48} L{x-8} {y-48} Z", crown)
        return o
    return f


def cap(col="#3a4a3a", band="#c0392b", peak="#1c141a"):
    """An army forage cap with a band and a small peak."""
    def f(x, y):
        return (path(f"M{x-26} {y-14} C{x-26} {y-46} {x+24} {y-46} {x+26} {y-14} Z", col) + rect(x - 27, y - 22, 54, 8, band) + path(f"M{x+16} {y-14} L{x+42} {y-8} L{x+16} {y-8} Z", peak))
    return f


def kerchief_hat(col="#c0392b"):
    return lambda x, y: path(f"M{x-28} {y-6} C{x-34} {y-44} {x+26} {y-50} {x+30} {y-8} C{x+10} {y-18} {x-12} {y-16} {x-28} {y-6} Z", col)


def mountains(base=420, seed=11, far="#9fb2c8", mid="#6f89a6", snow="#f4f6fa", sky=("#9fc3e0", "#e9eef3"), cols=None, w=W):
    """Sky + a snow range along the horizon; base = y of the foot of the range. Returns SVG for the top part (draw the plain on top)."""
    r = R(seed)
    out = vgrad(0, 0, w, base + 40, *sky)
    for layer, (col, hmin, hmax) in enumerate(((far, 120, 260), (mid, 70, 170))):
        pts, x = [], -60
        while x < w + 120:
            pk = base - r.uniform(hmin, hmax)
            pts.append((x, pk)); x += r.uniform(110, 230)
            pts.append((x - 40, base - r.uniform(20, 60)))
        d = f"M-80 {base+40} " + " ".join(f"L{px:.0f} {py:.0f}" for px, py in pts) + f" L{w+120} {base+40} Z"
        out += path(d, col)
        if layer == 0:
            for (px, py), (qx, qy) in zip(pts[::2], pts[1::2]):
                out += path(f"M{px-46:.0f} {py+46:.0f} L{px:.0f} {py:.0f} L{px+46:.0f} {py+50:.0f} L{px+22:.0f} {py+40:.0f} L{px+4:.0f} {py+58:.0f} L{px-14:.0f} {py+38:.0f} Z", snow)
    return out


def river(y0, y1, col=("#6a7a6c", "#8d9a8a"), seed=4, w=W):
    r = R(seed)
    out = vgrad(0, y0, w, y1 - y0, *col)
    for _ in range(22):
        x, y = r.uniform(0, w), r.uniform(y0 + 8, y1 - 8)
        out += path(f"M{x:.0f} {y:.0f} q30 -7 60 0", "none", "#ffffff", 2, op(.25))
    return out


def reeds(seed, x0, x1, y, n=40, col="#7a8a4a", hmin=70, hmax=140):
    r = R(seed)
    out = ""
    for _ in range(n):
        x, h = r.uniform(x0, x1), r.uniform(hmin, hmax)
        out += path(f"M{x:.0f} {y:.0f} q{r.uniform(-14, 14):.0f} {-h*.5:.0f} {r.uniform(-24, 24):.0f} {-h:.0f}", "none", col, 4)
    return out


def hut(x, y, s=1.0, wall_="#cdbd96", roof="#a8923c", lit=False, stilts=True, door=True):
    """A Cossack hut (khata) on posts, thatched roof, small windows, steps. y = ground line."""
    b = ""
    lift = 56 if stilts else 0
    if stilts:
        for px in (-170, -90, 0, 90, 170):
            b += rect(px - 7, -lift, 14, lift, "#5a4028")
    b += rect(-190, -lift - 120, 380, 120, wall_) + path(f"M-176 {-lift-120} L-220 {-lift-124} L-120 {-lift-210} L120 {-lift-210} L220 {-lift-124} L176 {-lift-120} Z", roof)
    for k in range(7):
        b += line(-200 + k * 62, -lift - 122, -150 + k * 62, -lift - 200, "#8a762c", 3, op(.5))
    for dx in (-140, 70):
        b += rect(dx, -lift - 92, 48, 40, "#ffcf7a" if lit else "#3c3640") + line(dx + 24, -lift - 92, dx + 24, -lift - 52, wall_, 3) + line(dx, -lift - 72, dx + 48, -lift - 72, wall_, 3)
    if door:
        b += rect(-30, -lift - 100, 50, 100, "#4a3020") + (path(f"M-34 {-lift} L-34 0 M30 {-lift} L30 0", "none", "#6a4a2c", 8) + "".join(rect(-40, -lift + 18 * k, 62, 6, "#6a4a2c") for k in range(3)) if stilts else "")
    return g(b, x, y, s)


def fence(x0, x1, y, h=80, col="#7a6a46", seed=2):
    """A wattle fence."""
    r = R(seed)
    out = ""
    for x in range(int(x0), int(x1), 22):
        out += rect(x, y - h - r.uniform(0, 10), 8, h + 10, col)
    for k in range(3):
        yy = y - 18 - k * 24
        out += path(f"M{x0} {yy} " + " ".join(f"q11 {-6 if i % 2 else 6} 22 0" for i in range(int((x1 - x0) / 22))), "none", "#9a8860", 6)
    return out


def forest_wall(y, seed=3, col=("#2e4a2a", "#3a5a32", "#26402a"), h=230, w=W, n=22, trunk="#2a1c14"):
    """A dense forest band standing on line y (tree crowns over the whole width)."""
    r = R(seed)
    out = ""
    for i in range(n):
        x = i * (w / (n - 1)) + r.uniform(-30, 30)
        out += tree(x, y + r.uniform(-10, 20), h * r.uniform(.8, 1.2), trunk, col, seed + i)
    return out


def vines(seed, x0, x1, y, n=20, col="#5a6a30"):
    r = R(seed)
    out = ""
    for _ in range(n):
        x = r.uniform(x0, x1)
        out += path(f"M{x:.0f} {y:.0f} c{r.uniform(-30,30):.0f} -40 {r.uniform(-30,30):.0f} -70 {r.uniform(-40,40):.0f} -{r.uniform(80,130):.0f}", "none", col, 5) + circ(x, y - 30, 9, "#6a2c58")
    return out


def stars(seed, n=70, y1=420, w=W):
    r = R(seed)
    return "".join(circ(r.uniform(0, w), r.uniform(0, y1), r.uniform(1, 2.4), "#fffbe6", op(f"{r.uniform(.5, 1):.2f}")) for _ in range(n))


def moon(x, y, r=46, col="#f5f0d4"):
    return glow(x, y, r * 3, "#fff6cc", .45) + circ(x, y, r, col)


def snowfall(seed, n=90):
    r = R(seed)
    return "".join(circ(r.uniform(0, W), r.uniform(0, H), r.uniform(1.5, 3.5), "#ffffff", op(f"{r.uniform(.4, .9):.2f}")) for _ in range(n))


def campfire(x, y, s=1.0):
    b = glow(0, -30, 160, "#ff9a3c", .6) + path("M-50 0 L50 -14 M-50 -14 L50 0", "none", "#4a2e1c", 12) + path("M-18 -14 C-34 -52 -2 -64 0 -96 C14 -66 36 -54 18 -14 Z", "#ff8a2a") + path("M-8 -14 C-16 -36 0 -42 2 -62 C10 -44 18 -34 8 -14 Z", "#ffd24a")
    return g(b, x, y, s)


def dagger_belt(col="#c9c2b0"):
    return col

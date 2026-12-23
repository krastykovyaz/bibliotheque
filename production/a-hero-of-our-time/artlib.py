#!/usr/bin/env python3
"""Drawing helpers for the illustrations of A Hero of Our Time (copied from The Garnet Bracelet and extended: hats, cloaks) (1600x900; flat-colour figures, rooms, trees, skies), after the helpers of The Diary of a Superfluous Man."""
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
        arm=None, arm2=None, wide=1.0, tall=1.0, shirt="#efe9dc", seat=None, tilt=0, chain=False, apron=False, hat=None, cloak=None):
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
    if cloak:      # a felt burka / cloak hanging from the shoulders (colour), over the body and arms
        b += path(f"M{-ww*1.0:.0f} {sh+2:.0f} C{-ww*.2:.0f} {sh-14:.0f} {ww*.2:.0f} {sh-14:.0f} {ww*1.0:.0f} {sh+2:.0f} L{ww*1.55:.0f} {hip+96:.0f} Q0 {hip+120:.0f} {-ww*1.5:.0f} {hip+96:.0f} Z", cloak, e=op(.96))
        b += path(f"M{-ww*.9:.0f} {sh+8:.0f} L{-ww*1.4:.0f} {hip+90:.0f} M{ww*.9:.0f} {sh+8:.0f} L{ww*1.4:.0f} {hip+90:.0f}", "none", "#00000030", 5)
    if hat:
        b += hat_on(hat, 6, sh - 40, tilt)
    return g(b, x, y, s, flip)


def hat_on(kind, x, y, tilt=0):
    """A hat on a head whose centre is (x, y): papakha (tall shaggy Caucasian fur hat), cap (officer's forage cap), kepi, bashlyk (pointed hood), shako, straw (woman's straw hat), kerchief."""
    if kind == "papakha":
        b = path(f"M{x-27} {y-8} C{x-34} {y-50} {x-20} {y-70} {x+2} {y-70} C{x+26} {y-70} {x+34} {y-46} {x+27} {y-8} C{x+10} {y-18} {x-10} {y-18} {x-27} {y-8} Z", "#2a211c")
        b += "".join(path(f"M{x-22+i*8} {y-14} q2 -22 {(-1)**i*3} -38", "none", "#4a3a30", 3) for i in range(6))
    elif kind in ("cap", "kepi"):
        b = path(f"M{x-26} {y-12} C{x-28} {y-40} {x+16} {y-46} {x+27} {y-18} L{x+30} {y-12} Z", "#3a4254") + rect(x - 27, y - 16, 56, 8, "#232a38", 3) + path(f"M{x+22} {y-12} L{x+44} {y-8} L{x+24} {y-6} Z", "#232a38") + circ(x + 4, y - 30, 4, "#d9b45c")
    elif kind == "shako":
        b = rect(x - 22, y - 74, 44, 56, "#232a38", 4) + rect(x - 24, y - 24, 48, 8, "#c79a4a") + circ(x, y - 50, 7, "#d9b45c")
    elif kind == "bashlyk":
        b = path(f"M{x-30} {y+30} C{x-40} {y-20} {x-14} {y-50} {x+4} {y-80} C{x+30} {y-44} {x+38} {y-10} {x+26} {y+30} Z", "#b8a07a", e=op(.95)) + path(f"M{x-8} {y-16} C{x} {y-26} {x+16} {y-26} {x+22} {y-10} L{x+22} {y+22} L{x-8} {y+22} Z", SKIN)
    elif kind == "straw":
        b = ell(x + 2, y - 22, 52, 12, "#d8bd7e") + path(f"M{x-22} {y-22} C{x-22} {y-50} {x+26} {y-50} {x+26} {y-22} Z", "#e4cc92") + path(f"M{x-22} {y-26} L{x+26} {y-26}", "none", "#b7603c", 7)
    elif kind == "kerchief":
        b = path(f"M{x-27} {y-4} C{x-34} {y-46} {x+20} {y-52} {x+30} {y-14} C{x+6} {y-22} {x-8} {y-14} {x-8} {y+34} C{x-30} {y+34} {x-34} {y+10} {x-27} {y-4} Z", "#8a4a3a")
    else:
        b = ""
    return f'<g transform="rotate({tilt} {x} {y+20})">{b}</g>' if tilt else b


def woman(x, y, s=1.0, flip=1, dress=BLUE, hair=FAIR, style="bun", sit=False, arm=None, arm2=None, tilt=0, seat=None, collar="#efe9dc", wide=1.0, hat=None, shawl=None):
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
    if shawl:
        b += path(f"M-34 {sh+4} C-10 {sh-14} 20 {sh-14} 38 {sh+4} L52 {sh+110} Q4 {sh+136} -50 {sh+110} Z", shawl, e=op(.93))
    if hat:
        b += hat_on(hat, 5, sh - 38, tilt)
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



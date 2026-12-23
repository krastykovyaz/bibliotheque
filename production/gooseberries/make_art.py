#!/usr/bin/env python3
"""The illustrations of Gooseberries: art/*.svg (1600x900) and the two covers (3000x3000). A grey day of settled rain over the fields, a lamp-lit
drawing room with portraits in gilt frames, and the green of the gooseberries. Flat painted shapes; people are known by their outline: Ivan Ivanych
tall and lean with long moustaches, Burkin short, round, bald, with a black beard, Alyokhin big and long-haired. Run in this folder."""
import math, os, random

W, H = 1600, 900
INK, CREAM, GOLD = "#1c1a1e", "#efe6d2", "#c79a4a"
SKIN = "#d9a982"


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
def text(x, y, t, size, f, e=""): return f'<text x="{x:.0f}" y="{y:.0f}" font-family="Lora, Georgia, serif" font-size="{size}" fill="{f}" {e}>{t}</text>'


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
        v = (f'<defs><radialGradient id="vig" cx=".5" cy=".48" r=".74"><stop offset=".6" stop-color="#000" stop-opacity="0"/>'
             f'<stop offset="1" stop-color="#05060a" stop-opacity=".45"/></radialGradient></defs><rect width="{w}" height="{h}" fill="url(#vig)"/>')
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}">{body}{v}</svg>'


# ---------------------------------------------------------------- land, sky, weather
def clouds(seed, n=26, y0=0, y1=330, w=W, cols=("#6d7681", "#838b93", "#5c656f", "#98a0a6"), k=1.0):
    r = R(seed)
    return "".join(ell(r.uniform(-100, w + 100), r.uniform(y0, y1), r.uniform(150, 380) * k, r.uniform(28, 72) * k, r.choice(cols), op(f"{r.uniform(.45, .85):.2f}")) for _ in range(n))


def grey_sky(seed, h=560, w=W):
    return vgrad(0, 0, w, h, "#59626e", "#8b949b", "#bfc3c0") + clouds(seed, w=w)


def rain(seed, n=380, w=W, h=H, col="#e4edf2", slant=22, o=(.18, .55)):
    r = R(seed)
    out = ""
    for _ in range(n):
        x, y, ln = r.uniform(0, w + 100), r.uniform(-30, h), r.uniform(26, 64)
        out += line(x, y, x - ln * slant / 64, y + ln, col, 2, op(f"{r.uniform(*o):.2f}"))
    return out


def hill(y, col, seed, amp=26, w=W, h=H):
    r = R(seed)
    xs = list(range(-100, w + 500, 300))
    ys = [y + r.uniform(-amp, amp) for _ in xs]
    d = f"M{xs[0]} {h} L{xs[0]} {ys[0]:.0f} "
    d += " ".join(f"C{xs[i]+110} {ys[i]-14:.0f} {xs[i+1]-110} {ys[i+1]-14:.0f} {xs[i+1]} {ys[i+1]:.0f}" for i in range(len(xs) - 1))
    return path(d + f" L{xs[-1]} {h} Z", col)


def stubble(seed, y0, y1, n, col, w=W):
    r = R(seed)
    out = ""
    for _ in range(n):
        x, y = r.uniform(0, w), r.uniform(y0, y1)
        k = .4 + (y - y0) / (y1 - y0)
        out += "".join(line(x + d * k, y, x + d * k * 1.3, y - r.uniform(10, 24) * k, col, 2.4) for d in (-10, -3, 5, 12))
    return out


def crown(x, y, rx, ry, cols, seed, n=60):
    r = R(seed)
    out = ""
    for _ in range(n):
        a, d = r.uniform(0, 6.283), math.sqrt(r.random())
        out += ell(x + math.cos(a) * d * rx, y + math.sin(a) * d * ry, rx * r.uniform(.16, .3), ry * r.uniform(.12, .24), r.choice(cols))
    return out


def willow(x, y, s=1.0, seed=1):
    b = path("M-16 0 C-6 -50 -20 -90 -8 -130 L12 -128 C6 -80 12 -40 22 0 Z", "#3b3a30") + crown(0, -170, 90, 66, ("#6f8468", "#5d7359", "#829478"), seed)
    r = R(seed + 5)
    b += "".join(path(f"M{(a := r.uniform(-86, 86)):.0f} {r.uniform(-190, -140):.0f} q{a*.15:.0f} 30 {a*.1:.0f} {r.uniform(60, 100):.0f}", "none", "#71866a", 3) for _ in range(26))
    return g(b, x, y, s)


def poplar(x, y, s=1.0, seed=1, col=("#3f5848", "#4c6653", "#35493d")):
    return g(rect(-7, -70, 14, 70, "#38352d") + crown(0, -220, 46, 180, col, seed, 80), x, y, s)


def fir(x, y, s=1.0, col="#2f4a38"):
    return g(rect(-6, -30, 12, 30, "#3a2e22") + "".join(poly([(-46 + k * 8, -24 - k * 34), (0, -100 - k * 34), (46 - k * 8, -24 - k * 34)], col) for k in range(3)), x, y, s)


def windmill(x, y, s=1.0, col="#4a4c52", turn=18):
    b = poly([(-30, 0), (-18, -110), (18, -110), (30, 0)], col) + poly([(-24, -108), (0, -134), (24, -108)], col)
    for k in range(4):
        b += f'<g transform="translate(0 -108) rotate({turn + k * 90})">' + line(0, 0, 0, -100, col, 6) + poly([(2, -30), (24, -34), (24, -98), (2, -98)], col, op(.85)) + "</g>"
    return g(b, x, y, s)


def telegraph(x, y, s=1.0, col="#3c3e42"):
    b = line(0, 0, 0, -140, col, 7) + line(-22, -132, 22, -132, col, 5) + line(-18, -116, 18, -116, col, 4)
    return g(b, x, y, s)


def train(x, y, s=1.0, col="#33353b"):
    b = rect(0, -26, 46, 24, col) + rect(8, -40, 12, 16, col)
    for k in range(6):
        b += rect(54 + k * 40, -24, 34, 20, col)
    b += "".join(circ(x_, 0, 5, col) for x_ in range(8, 290, 22))
    b += "".join(ell(30 + k * 34, -52 - k * 7, 22 + k * 6, 9 + k * 2, "#e3e5e4", op(f"{.8 - k*.13:.2f}")) for k in range(5))
    return g(b, x, y, s)


def house(x, y, s=1.0, wall="#b9ab8e", roof="#8d4a3a", cols=False, lit=False, win=3, wdt=220):
    b = rect(-wdt / 2, -110, wdt, 110, wall) + poly([(-wdt / 2 - 18, -108), (-wdt / 2 + 40, -166), (wdt / 2 - 40, -166), (wdt / 2 + 18, -108)], roof)
    step = wdt / win
    for k in range(win):
        wx = -wdt / 2 + step * k + step / 2
        b += rect(wx - 14, -82, 28, 40, "#ffd07a" if lit else "#3d4750") + line(wx, -82, wx, -42, "#efe6d2", 2) + line(wx - 14, -66, wx + 14, -66, "#efe6d2", 2)
    if cols:
        b += "".join(rect(a, -108, 9, 108, "#e6ddc6") for a in (-38, -14, 10, 29)) + poly([(-48, -108), (0, -140), (48, -108)], "#e6ddc6")
    return g(b, x, y, s)


def dog(x, y, s=1.0, col="#6a4a34", flip=1, tail="down", fat=1.0):
    b = "".join(line(a, -40, a + c, 0, col, 12) for a, c in ((-36, -4), (-16, 3), (30, -3), (46, 4)))
    b += ell(4, -50, 54, 24 * fat, col) + path("M40 -58 L62 -92", "none", col, 26 * fat) + ell(70, -94, 24, 19, col) + ell(90, -88, 15, 10, col)
    b += path("M58 -108 C44 -110 42 -88 50 -76 C60 -84 66 -96 58 -108 Z", INK, e=op(.55)) + circ(76, -100, 3, INK) + circ(104, -90, 4, INK)
    b += path("M-46 -54 C-70 -40 -62 -14 -36 -10" if tail == "down" else "M-46 -58 C-76 -66 -80 -90 -66 -102", "none", col, 11)
    return g(b, x, y, s, flip)


def horse(x, y, s=1.0, flip=1, col="#4c3326", droop=True):
    b = "".join(path(f"M{a} -130 L{(a+c)/2 + 4:.0f} -64 L{c} 0", "none", col, 18) for a, c in ((-86, -96), (-52, -48), (46, 40), (80, 92)))
    b += ell(0, -146, 108, 46, col)
    if droop:
        b += path("M66 -166 C110 -168 132 -130 142 -98", "none", col, 40) + ell(150, -80, 20, 38, col, 'transform="rotate(-24 150 -80)"') + path("M70 -190 C108 -186 134 -150 146 -118", "none", INK, 9)
    else:
        b += path("M70 -156 L118 -230", "none", col, 40) + ell(134, -232, 36, 19, col, 'transform="rotate(26 134 -232)"') + path("M60 -178 L110 -248", "none", INK, 9)
    b += path("M-104 -156 C-140 -140 -132 -96 -144 -62", "none", INK, 16)
    return g(b, x, y, s, flip)


def cart(x, y, s=1.0):
    b = poly([(-90, -70), (90, -70), (74, -34), (-74, -34)], "#5a4332") + line(90, -56, 170, -40, "#4a3628", 8)
    for a in (-52, 52):
        b += circ(a, -30, 30, "none", 'stroke="#2e2118" stroke-width="8"') + "".join(line(a, -30, a + 30 * math.cos(k), -30 + 30 * math.sin(k), "#2e2118", 4) for k in (0, 1.05, 2.1, 3.14, 4.2, 5.25))
    return g(b, x, y, s)


# ---------------------------------------------------------------- people (feet at 0,0; facing right)
HEAD = {"ivan": 26, "burkin": 27, "alyokhin": 27, "nikolai": 26, "fat": 34, "peasant": 25, "boy": 25}


def head(who, x=0, y=0, hat=None, eyes="open"):
    r = HEAD.get(who, 26)
    b = ""
    if who == "alyokhin":
        b += path(f"M{x-r-4} {y-4} C{x-r-8} {y-r-16} {x+r} {y-r-18} {x+r+2} {y-8} L{x-r+6} {y+r+12} L{x-r-10} {y+r+8} Z", "#5b4030")
    b += circ(x, y, r, SKIN)
    b += circ(x + r * .96, y + 3, r * .17, SKIN)
    if eyes == "open":
        b += circ(x + r * .48, y - 5, 2.8, INK)
    else:
        b += path(f"M{x+r*.34} {y-4} q5 5 11 0", "none", INK, 2.6)
    if who == "ivan":
        b += path(f"M{x-r} {y-2} C{x-r} {y-r-10} {x+r*.7} {y-r-10} {x+r*.8} {y-r*.6} C{x} {y-r*.7} {x-r*.5} {y-r*.3} {x-r*.55} {y+r*.5} Z", "#b7b6b0")
        b += path(f"M{x+r*.9} {y+11} C{x+r*.2} {y+10} {x+2} {y+24} {x-2} {y+44} C{x+10} {y+28} {x+r*.6} {y+22} {x+r*.9} {y+17} C{x+r+8} {y+20} {x+r+12} {y+30} {x+r+10} {y+42} C{x+r+22} {y+24} {x+r+14} {y+12} {x+r*.9} {y+11} Z", "#d8d6cd")
    elif who == "burkin":
        b += path(f"M{x-r*.7} {y+4} C{x-r*.2} {y+14} {x+r*.5} {y+10} {x+r*.95} {y+8} C{x+r+12} {y+44} {x+r*.7} {y+84} {x+8} {y+96} C{x-14} {y+60} {x-r*.8} {y+36} {x-r*.7} {y+4} Z", "#1f1a18")
        b += path(f"M{x-r*.9} {y-8} q-4 16 6 26", "none", "#1f1a18", 7) + ell(x + 2, y - r * .62, r * .36, r * .18, "#f2cfa8", op(.8))
    elif who == "alyokhin":
        b += path(f"M{x-r} {y} C{x-r-2} {y-r-12} {x+r} {y-r-12} {x+r*.9} {y-r*.35} C{x+4} {y-r*.7} {x-8} {y-r*.35} {x-10} {y+6} Z", "#5b4030")
        b += path(f"M{x-4} {y+10} C{x+8} {y+r+8} {x+r+2} {y+r} {x+r*.95} {y+10} C{x+r*.6} {y+17} {x+r*.3} {y+15} {x-4} {y+10} Z", "#6a4a34")
    elif who in ("nikolai", "fat"):
        b += path(f"M{x-r} {y} C{x-r} {y-r-9} {x+r*.6} {y-r-9} {x+r*.7} {y-r*.65} C{x-2} {y-r*.7} {x-r*.45} {y-r*.35} {x-r*.55} {y+r*.4} Z", "#8a8278" if who == "fat" else "#6b4a32")
        if who == "fat":
            b += ell(x + r * .62, y + 8, r * .46, r * .34, "#d29a76") + ell(x + r * .98, y + 4, 9, 7, "#cc8f74") + path(f"M{x+r*.4} {y+r*.62} q{r*.3} 6 {r*.55} -2", "none", "#9a5a48", 3)
        else:
            b += path(f"M{x+r*.55} {y+14} q9 -4 17 1", "none", "#6b4a32", 5)
    elif who == "peasant":
        b += path(f"M{x-r} {y-4} C{x-r} {y-r-8} {x+r} {y-r-8} {x+r*.8} {y-r*.4} C{x} {y-r*.5} {x-r*.4} {y} {x-r*.7} {y+r*.7} Z", "#7a5632")
        b += path(f"M{x-r*.5} {y+8} C{x-4} {y+r+22} {x+r+6} {y+r+14} {x+r*.95} {y+9} C{x+r*.5} {y+19} {x} {y+17} {x-r*.5} {y+8} Z", "#9a6c3c")
    elif who == "boy":
        b += path(f"M{x-r-3} {y+4} C{x-r-4} {y-r-12} {x+r+4} {y-r-12} {x+r*.9} {y-r*.35} C{x+6} {y-r*.55} {x-8} {y-r*.2} {x-12} {y+r*.55} Z", "#c8a058")
    if hat == "cap":
        b += path(f"M{x-r-3} {y-r*.45} C{x-r} {y-r-22} {x+r*.8} {y-r-24} {x+r+1} {y-r*.55} L{x+r+18} {y-r*.38} L{x-r-3} {y-r*.45} Z", "#2f3138")
    elif hat == "hat":
        b += ell(x, y - r * .62, r + 18, 8, "#4a4238") + path(f"M{x-r+2} {y-r*.66} C{x-r+4} {y-r-30} {x+r-4} {y-r-30} {x+r-2} {y-r*.66} Z", "#4a4238")
    return b


BUILD = {"ivan": dict(sh=30, hip=26, leg=128, torso=112, belly=0), "burkin": dict(sh=40, hip=36, leg=104, torso=98, belly=22),
         "alyokhin": dict(sh=48, hip=40, leg=114, torso=118, belly=16), "nikolai": dict(sh=28, hip=24, leg=108, torso=104, belly=0),
         "fat": dict(sh=48, hip=50, leg=82, torso=110, belly=42), "peasant": dict(sh=36, hip=30, leg=100, torso=104, belly=4),
         "boy": dict(sh=24, hip=20, leg=72, torso=72, belly=0)}


def man(x, y, s=1.0, flip=1, who="ivan", coat="#4a4a52", legs="#2d2b30", boots="#1d1a1c", arm="down", hat=None, belt=None, long=True, walk=False, eyes="open", shirt=None):
    """arm: down, front, up, pipe, out (both hands forward)."""
    k = BUILD[who]
    sh, hip, leg, torso, belly = k["sh"], k["hip"], k["leg"], k["torso"], k["belly"]
    top = -(leg + torso)
    spread = 30 if walk else 8
    b = ""
    for d, c in ((-1, legs), (1, legs)):
        fx = d * (hip * .45 + spread)
        b += line(d * hip * .45, -leg, fx, -10, c, hip * .72) + path(f"M{fx-14} -22 L{fx+12} -22 L{fx+30} -4 L{fx+30} 2 L{fx-16} 2 Z", boots)
    hem = -leg + (min(38, leg * .3) if long else 4)
    b += path(f"M{-sh} {top+20} C{-sh+4} {top-8} {sh-4} {top-8} {sh} {top+20} C{sh+belly} {top+torso*.55} {sh+belly*.7} {-leg-8} {hip+(10 if long else 0)} {hem} L{-hip-(10 if long else 0)} {hem} C{-hip-4} {-leg-20} {-sh} {top+torso*.5} {-sh} {top+20} Z", coat)
    if shirt:
        b += poly([(sh * .1, top + 4), (sh * .75, top + 12), (sh * .5, top + 62)], shirt)
    if belt:
        b += path(f"M{-hip-2} {-leg-8} Q{hip*.3} {-leg+6} {hip+belly*.7} {-leg-14}", "none", belt, 7) + path(f"M{hip*.6} {-leg-6} l4 40 m-4 -40 l18 32", "none", belt, 4)
    hy = top - HEAD[who] + 4
    hx = 5 if who != "burkin" else 8
    sx, sy = -2, top + 30
    paths = {"down": [f"M{sx} {sy} C{sx+14} {sy+torso*.3:.0f} {sx+18} {sy+torso*.55:.0f} {sx+16} {sy+torso*(.62 if who == 'burkin' else .82):.0f}"],
             "front": [f"M{sx} {sy} L{sx+36} {sy+52} L{sx+84} {sy+40}"],
             "up": [f"M{sx} {sy} L{sx+48} {sy+14} L{sx+78} {sy-48}"],
             "pipe": [f"M{sx} {sy} L{sx+34} {sy+54} L{sx+50} {sy-6}"],
             "out": [f"M{sx-22} {sy} L{sx+30} {sy+44} L{sx+96} {sy+26}", f"M{sx} {sy} L{sx+46} {sy+58} L{sx+100} {sy+50}"]}[arm]
    face = head(who, hx, hy, hat, eyes)
    b += face
    for d in paths:
        end = d.split()[-2:]
        ex, ey = float(end[0].lstrip("LC")), float(end[1])
        b += path(d, "none", INK, 25, op(.28)) + path(d, "none", coat, 21) + circ(ex, ey + 2, 11, SKIN)
    if arm == "pipe":
        b += path(f"M{hx+30} {hy+22} L{sx+52} {sy-8}", "none", "#3a2418", 5) + rect(sx + 44, sy - 22, 18, 20, "#4a2c1a", 5)
        b += "".join(circ(sx + 60 + i * 9, sy - 42 - i * 22, 7 + i * 4, "#e8e6e0", op(f"{.6 - i*.12:.2f}")) for i in range(4))
    return g(b, x, y, s, flip)


def sack(x, y, s=1.0):
    """A sacking hood over head and shoulders."""
    return g(path("M-38 40 C-46 -18 -16 -46 6 -46 C30 -44 46 -16 36 6 L20 -14 C4 -22 -6 4 -4 52 Z", "#a8946a"), x, y, s)


def woman(x, y, s=1.0, flip=1, dress="#7a3b3b", apron="#ece6d8", scarf=None, hair="#5a351e", arm="tray", old=False):
    b = path("M-30 -152 L30 -152 C44 -100 56 -50 62 0 L-62 0 C-54 -60 -44 -112 -30 -152 Z", dress)
    if apron:
        b += path("M-4 -148 L30 -148 C40 -100 44 -60 46 -14 L-8 -14 Z", apron)
    b += path("M-26 -222 C-12 -236 16 -236 28 -220 L30 -148 L-28 -148 Z", dress)
    if not scarf:
        b += path("M-14 -272 C-38 -262 -40 -220 -34 -170", "none", hair, 15)
    b += circ(2, -256, 24, SKIN) + circ(25, -253, 4, SKIN) + circ(14, -261, 2.6, INK) + path("M13 -243 q6 3 11 -1", "none", "#a0503e", 3)
    if scarf:
        b += path("M-26 -252 C-30 -292 26 -296 28 -264 C6 -274 -8 -262 -6 -236 L-34 -214 Z", scarf)
    else:
        b += path("M-22 -254 C-26 -290 26 -292 27 -268 C8 -268 -8 -262 -8 -238 Z", hair) + (circ(-20, -262, 14, hair) if old else "")
    if old:
        b += path("M8 -254 l12 3", "none", "#8a5a46", 2)
    d = "M-2 -212 L22 -166 L78 -184" if arm == "tray" else "M0 -212 C14 -184 18 -156 16 -132"
    b += path(d, "none", INK, 21, op(.25)) + path(d, "none", dress, 17) + (circ(80, -186, 10, SKIN) if arm == "tray" else circ(16, -128, 10, SKIN))
    if arm == "tray":
        b += ell(96, -194, 62, 11, "#9aa0a8") + glass(76, -196) + glass(120, -196) + ell(99, -204, 14, 10, "#8a2c3a")
    return g(b, x, y, s, flip)


def glass(x, y, s=1.0):
    return g(rect(-9, -30, 18, 30, "#c98a3c", 3, op(.9)) + rect(-12, -16, 24, 17, "#b9bec4", 3) + ell(0, -30, 9, 3, "#e7c58a"), x, y, s)


def seated(x, y, s=1.0, flip=1, who="ivan", coat="#6a3b46", legs="#4a3a40", arm="down", eyes="open", hat=None, slippers="#7a2e2a"):
    """Sitting, facing right; (x, y) on the floor under the seat."""
    k = BUILD[who]
    sh, belly = k["sh"], k["belly"]
    torso = k["torso"]
    top = -92 - torso
    b = path(f"M-14 -96 L66 -96", "none", legs, 46) + path(f"M66 -96 L76 -16", "none", legs, 32) + path("M60 -22 L82 -22 L108 -4 L108 2 L58 2 Z", slippers)
    b += path(f"M{-sh} {top+20} C{-sh+4} {top-8} {sh-4} {top-8} {sh} {top+20} C{sh+belly} {top+torso*.6} {sh+belly} -100 {sh} -74 L{-sh-6} -74 Z", coat)
    b += head(who, 6, top - HEAD[who] + 6, hat, eyes)
    d = {"down": f"M-4 {top+32} L8 {top+80} L52 -104", "pipe": f"M-4 {top+32} L36 {top+78} L48 {top+20}", "up": f"M-4 {top+32} L46 {top+50} L86 {top+4}"}[arm]
    end = d.split()[-2:]
    ex, ey = float(end[0].lstrip("L")), float(end[1])
    b += path(d, "none", INK, 25, op(.28)) + path(d, "none", coat, 21) + circ(ex + 2, ey, 11, SKIN)
    if arm == "pipe":
        b += path(f"M36 {top-6} L{ex+4} {ey}", "none", "#3a2418", 5) + rect(ex - 4, ey - 14, 18, 18, "#4a2c1a", 5)
    return g(b, x, y, s, flip)


def armchair(x, y, s=1.0, flip=1, col="#7c5b2e"):
    b = path("M-86 -90 C-98 -220 -80 -262 -34 -262 C4 -260 6 -220 2 -96 Z", col) + rect(-80, -104, 164, 56, col, 18) + rect(-90, -144, 30, 100, col, 14)
    b += line(-70, -48, -78, 2, "#3a2414", 14) + line(70, -48, 80, 2, "#3a2414", 14) + path("M-76 -240 C-64 -256 -40 -258 -22 -250", "none", GOLD, 5)
    return g(b, x, y, s, flip)


def portrait(x, y, w, h, kind="general", seed=1, alive=0.0):
    """An oval likeness in a gilt frame; (x, y) top left."""
    b = rect(x, y, w, h, "#a9812f", 8) + rect(x + 7, y + 7, w - 14, h - 14, "#6a4d1c", 4) + rect(x + 14, y + 14, w - 28, h - 28, "#2e2a2c")
    cx, cy = x + w / 2, y + h * .42
    k = w / 140
    if kind == "general":
        p = path("M-44 60 C-40 14 40 14 44 60 Z", "#2c4a44") + circ(0, -8, 22, "#c99a78") + path("M-20 2 q20 12 40 0 q-6 18 -20 10 q-14 8 -20 -10 Z", "#b9b5aa")
        p += circ(-30, 34, 11, GOLD) + circ(30, 34, 11, GOLD) + circ(4, 38, 5, "#d8d2c0") + line(-26, 46, 18, 60, "#a03a34", 8)
        p += path("M-20 -16 C-16 -38 18 -38 21 -16 Z", "#8d8a84")
    else:
        p = path("M-48 60 C-36 8 36 8 48 60 Z", "#7a3a52" if seed % 2 else "#b9b2c4") + circ(0, -8, 21, "#dbb095") + path("M-24 -8 C-28 -46 26 -48 25 -10 C10 -28 -12 -28 -24 -8 Z", "#4a2c20")
        p += circ(0, -38, 13, "#4a2c20") + path("M-18 20 q18 14 36 0", "none", "#e8e0d0", 4)
    p += circ(-8, -10, 2.4, INK) + circ(8, -10, 2.4, INK)
    if alive:
        p += circ(-8, -10, 4, "#ffe6a8", op(alive)) + circ(8, -10, 4, "#ffe6a8", op(alive))
    return b + g(p, cx, cy, k)


def lamp(x, y, s=1.0, halo=True):
    out = glow(x, y - 90 * s, 520 * s, "#ffc06a", .62) if halo else ""
    b = ell(0, 0, 34, 8, "#7a5a26") + rect(-6, -58, 12, 58, "#8a6a2e") + ell(0, -58, 24, 18, "#a9812f")
    b += path("M-10 -74 C-18 -96 -8 -108 -8 -124 L8 -124 C8 -108 18 -96 10 -74 Z", "#ffe9b0", e=op(.9)) + path("M-52 -92 C-40 -140 40 -140 52 -92 Z", "#e8e0cc", e=op(.82))
    return out + g(b, x, y, s)


def table(x, y, s=1.0, cloth="#d9d2bf", w=240):
    b = line(0, -90, 0, 0, "#3a2414", 18) + line(-50, 0, 50, 0, "#3a2414", 14) + ell(0, -100, w / 2, 22, cloth) + path(f"M{-w/2} -100 L{-w/2+12} -60 Q0 -36 {w/2-12} -60 L{w/2} -100 Q0 -70 {-w/2} -100 Z", cloth, e=op(.92))
    return g(b, x, y, s)


def window(x, y, w, h, outside, frame="#d9cdb2", curtain=None):
    i = _id()
    b = f'<defs><clipPath id="{i}"><rect x="{x}" y="{y}" width="{w}" height="{h}"/></clipPath></defs><g clip-path="url(#{i})">{outside}</g>'
    b += rect(x, y, w, h, "none", 0, f'stroke="{frame}" stroke-width="16"') + line(x + w / 2, y, x + w / 2, y + h, frame, 9) + line(x, y + h * .36, x + w, y + h * .36, frame, 8)
    b += rect(x - 22, y + h + 6, w + 44, 18, frame)
    if curtain:
        for d, a in ((1, x - 34), (-1, x + w + 34)):
            b += path(f"M{a} {y-34} L{a+d*96} {y-34} C{a+d*80} {y+h*.4} {a+d*30} {y+h*.55} {a+d*44} {y+h+40} L{a} {y+h+40} Z", curtain)
        b += rect(x - 48, y - 48, w + 96, 20, "#5a3a1c", 8)
    return b


def floor(y, col="#4a3020", seam="#2e1d14"):
    return rect(0, y, W, H - y, col) + "".join(line(800 + (x - 800) * .45, y, x, H, seam, 4, op(.6)) for x in range(-700, 2400, 170))


def carpet(x, y, rx, ry):
    return ell(x, y, rx, ry, "#6a2630") + ell(x, y, rx * .84, ry * .8, "none", 'stroke="#c79a4a" stroke-width="7"') + ell(x, y, rx * .6, ry * .55, "#7d3440") + ell(x, y, rx * .3, ry * .28, "#2f3a52")


def berry(x, y, r, col="#a9bd52", seed=1, hairs=True):
    """A gooseberry: green, veined, a little bristly, with its dry tail."""
    i = _id()
    b = (f'<defs><radialGradient id="{i}" cx=".36" cy=".32" r=".8"><stop offset="0" stop-color="#e3ea9a"/><stop offset=".55" stop-color="{col}"/><stop offset="1" stop-color="#5d7228"/></radialGradient></defs>')
    b += ell(x, y, r, r * 1.06, f"url(#{i})")
    for k in (-.72, -.3, .14, .58):
        b += path(f"M{x} {y-r*1.02} C{x+r*k*1.35} {y-r*.6} {x+r*k*1.35} {y+r*.6} {x} {y+r*1.02}", "none", "#e9efb4", max(1, r * .045), op(.65))
    b += path(f"M{x} {y+r*1.02} l{-r*.1} {r*.26} m{r*.1} {-r*.26} l{r*.14} {r*.22}", "none", "#7a5a30", max(1.5, r * .1))
    b += ell(x - r * .38, y - r * .42, r * .16, r * .1, "#fbffe0", op(.85))
    if hairs and r > 24:
        rr = R(seed)
        for _ in range(int(r / 3)):
            a = rr.uniform(0, 6.283)
            b += line(x + math.cos(a) * r, y + math.sin(a) * r * 1.06, x + math.cos(a) * r * 1.1, y + math.sin(a) * r * 1.16, "#d7dc98", max(1, r * .02), op(.8))
    return b


def plate(x, y, s=1.0, n=42, seed=5):
    r = R(seed)
    b = ell(0, 6, 150, 40, "#c9c4b6") + ell(0, 0, 150, 40, "#efe9da") + ell(0, 0, 112, 28, "#ded6c2") + ell(0, 0, 150, 40, "none", 'stroke="#4a6a8a" stroke-width="5"')
    pts = []
    for _ in range(n):
        a, d = r.uniform(0, 6.283), math.sqrt(r.random())
        px, py = math.cos(a) * d * 94, math.sin(a) * d * 22
        pts.append((px, py - (1 - d) * 52 - 6))
    for i, (px, py) in enumerate(sorted(pts, key=lambda p: p[1])):
        b += berry(px, py, 21, r.choice(["#a9bd52", "#97b04a", "#bcc662"]), i, False)
    return g(b, x, y, s)


def bush(x, y, s=1.0, seed=3, berries=7):
    r = R(seed)
    b = "".join(path(f"M0 0 Q{a*.3:.0f} -50 {a:.0f} {-r.uniform(50, 100):.0f}", "none", "#4a3a24", 5) for a in (-60, -28, 4, 34, 62))
    b += crown(0, -62, 74, 46, ("#5f7a36", "#4c662c", "#728c40"), seed + 1, 44)
    b += "".join(berry(r.uniform(-54, 54), r.uniform(-88, -30), 8, "#b6c858", k, False) for k in range(berries))
    return g(b, x, y, s)


def samovar(x, y, s=1.0):
    b = rect(-34, -12, 68, 14, "#8a6a2e", 4) + path("M-24 -12 C-60 -30 -60 -110 -34 -124 L34 -124 C60 -110 60 -30 24 -12 Z", "#c0963e") + rect(-26, -140, 52, 18, "#a9812f", 5) + ell(0, -150, 14, 10, "#c0963e")
    b += path("M-46 -92 q-26 6 -14 26 M46 -92 q26 6 14 26", "none", "#a9812f", 8) + path("M0 -36 l0 18 l26 0", "none", "#a9812f", 9) + path("M-20 -112 C-34 -90 -34 -54 -18 -30", "none", "#f2d98a", 7, op(.75))
    return g(b, x, y, s)


# ---------------------------------------------------------------- the pictures
def wanderers(x, y, s=1.0, walk=True, flip=1, wet=False):
    return (man(x + 130 * s * flip, y + 6, s, flip, "burkin", "#3f4a5c", "#2a2c36", walk=walk, hat="hat") +
            man(x - 40 * s * flip, y, s * 1.04, flip, "ivan", "#5a5244", "#34302a", walk=walk, hat="cap"))


def grey_fields():
    b = grey_sky(11)
    b += hill(470, "#7d8b86", 12, 10)
    b += windmill(430, 478, .75, "#555a60") + windmill(560, 482, .55, "#5e646a", 50) + windmill(330, 486, .45, "#646a70", 8) + house(500, 492, .34, "#8f8a7c", "#5a4a44")
    b += path("M860 500 C1000 450 1100 430 1220 452 C1330 470 1450 430 1660 446 L1660 560 L860 560 Z", "#6c7c68")
    b += "".join(willow(x, 520, .34, i) for i, x in enumerate((900, 965, 1330, 1385, 1440)))
    b += path("M840 526 C1000 512 1200 540 1660 506 L1660 530 C1300 560 1000 540 840 540 Z", "#a9b6b8")
    b += "".join(telegraph(x, 500 - i * 3, .5 - i * .03) for i, x in enumerate(range(640, 880, 76)))
    b += train(1000, 462, .62)
    b += vgrad(0, 530, W, 370, "#93906a", "#6d6844", "#4d4a30") + stubble(13, 560, 895, 260, "#b0a878")
    b += path("M700 900 C620 760 470 640 360 540 L392 538 C560 640 800 760 940 900 Z", "#82785c")
    b += wanderers(780, 810, 1.1) + dog(1100, 820, .95, "#6a4a34", tail="up") + dog(1240, 780, .75, "#3a3430", tail="up")
    return b


def rain_begins():
    b = grey_sky(21, 600) + rect(0, 0, W, 600, "#39434f", 0, op(.3))
    b += hill(540, "#5f6c6a", 22, 14) + windmill(260, 548, .5, "#464b52", 30) + vgrad(0, 570, W, 330, "#77744f", "#43422c") + stubble(23, 600, 895, 200, "#98915f")
    b += man(640, 850, 1.65, 1, "ivan", "#5a5244", "#34302a", hat="cap", arm="pipe") + man(930, 855, 1.65, -1, "burkin", "#3f4a5c", "#2a2c36", hat="hat", arm="up")
    b += dog(330, 862, 1.35, "#6a4a34") + dog(1250, 866, 1.25, "#3a3430", -1)
    b += rain(24, 520)
    return b


def mill():
    b = grey_sky(31, 460) + hill(400, "#66766c", 32, 18)
    b += "".join(poplar(x, 440, .85, i) for i, x in enumerate((90, 160, 232))) + crown(380, 390, 150, 80, ("#4c6048", "#5d7256"), 33)
    b += house(560, 440, .8, "#a99c80", "#9c4536", win=3) + house(800, 442, .7, "#8f8068", "#a84c3a", win=2, wdt=180)
    b += vgrad(0, 440, W, 460, "#7f8f94", "#4e626c", "#33444e")
    r = R(34)
    b += "".join(ell(r.uniform(0, 1600), r.uniform(560, 890), r.uniform(8, 34), r.uniform(2, 6), "none", f'stroke="#c4d2d6" stroke-width="2" opacity="{r.uniform(.3,.7):.2f}"') for _ in range(110))
    # the mill and its wheel
    b += rect(1010, 280, 250, 250, "#6c5a46") + poly([(990, 286), (1135, 190), (1280, 286)], "#4c3a34") + rect(1060, 330, 40, 50, "#2e3238") + rect(1170, 330, 40, 50, "#2e3238") + rect(1110, 430, 56, 100, "#2a2420")
    wh = circ(0, 0, 82, "none", 'stroke="#3a2c20" stroke-width="14"') + "".join(f'<g transform="rotate({k*30})">' + line(0, 0, 0, -100, "#3a2c20", 9) + rect(-16, -104, 32, 12, "#4a3828") + "</g>" for k in range(12))
    b += g(wh, 1318, 478)
    b += "".join(path(f"M{1262+k*18} 548 q8 20 26 30", "none", "#dfe8ea", 5, op(.8)) for k in range(6))
    # bathing-house
    b += rect(1420, 470, 150, 92, "#e6e4da") + poly([(1406, 474), (1495, 420), (1584, 474)], "#8a9298") + rect(1470, 500, 36, 62, "#55606a") + "".join(line(x, 560, x, 604, "#4a4038", 8) for x in (1430, 1495, 1560))
    # the dam
    b += path("M-20 640 C250 600 560 560 1010 530 L1010 560 C620 600 300 660 -20 760 Z", "#6e5c40") + "".join(line(x, 640 - x * .11, x, 590 - x * .11, "#3c2e20", 8) for x in range(30, 990, 96))
    b += path("M-20 596 C300 560 600 520 1010 482", "none", "#3c2e20", 7)
    b += cart(330, 612, .8) + horse(540, 590, .62) + horse(180, 646, .66, -1, "#6b655c") + man(690, 566, .55, -1, "peasant", "#5c4a36", walk=True) + sack(690, 460, .62)
    b += wanderers(250, 750, .68) + rain(35, 460)
    return b


def barn():
    b = grey_sky(41, 720) + hill(640, "#5f6c60", 44, 14)
    b += rect(150, 190, 1300, 520, "#7a6248") + "".join(line(x, 196, x, 706, "#5e4a36", 5) for x in range(180, 1450, 52))
    b += poly([(96, 216), (320, 80), (1290, 80), (1504, 216)], "#99463a") + "".join(line(x, 90, x - 40, 210, "#7c362c", 4) for x in range(340, 1290, 60))
    b += rect(560, 300, 500, 410, "#1c1612")
    # the winnowing machine inside, and the dust
    b += path("M880 620 C860 480 960 440 1010 500 L1020 640 Z", "#4a3826") + circ(945, 540, 52, "none", 'stroke="#6a5238" stroke-width="12"') + rect(800, 590, 230, 40, "#5a442c") + line(820, 630, 820, 700, "#4a3826", 12) + line(1000, 630, 1000, 700, "#4a3826", 12)
    r = R(42)
    b += "".join(circ(r.gauss(690, 150), r.gauss(470, 100), r.uniform(10, 46), "#d9c48e", op(f"{r.uniform(.04, .16):.2f}")) for _ in range(130))
    b += "".join(circ(r.gauss(700, 190), r.gauss(520, 130), r.uniform(1.5, 3.5), "#f0dca0", op(f"{r.uniform(.4, .9):.2f}")) for _ in range(170))
    b += vgrad(0, 700, W, 200, "#6a553a", "#3a2e22") + "".join(line(a := r.uniform(0, 1600), c := r.uniform(720, 890), a + r.uniform(-30, 30), c + r.uniform(-8, 8), "#c8ac62", 3, op(.75)) for _ in range(190))
    b += man(700, 760, 1.6, 1, "alyokhin", "#d9d2c0", "#cfc8b6", "#2a1e16", belt="#8a6a40", long=False, arm="up")
    b += circ(742, 330, 8, INK, op(.4)) + "".join(ell(x, y, 16, 9, "#5a452c", op(.7)) for x, y in ((670, 748), (758, 750), (690, 560)))
    b += man(1190, 830, 1.35, -1, "ivan", "#5a5244", "#34302a", hat="cap") + man(1360, 840, 1.35, -1, "burkin", "#3f4a5c", "#2a2c36", hat="hat")
    b += dog(240, 840, .9, "#6a4a34") + rain(43, 220, o=(.12, .38))
    return b


def pelageya():
    b = rect(0, 0, W, 700, "#a8906a") + path("M0 0 L1600 0 L1600 250 C1300 90 1100 90 800 250 C500 90 300 90 0 250 Z", "#8a744f") + floor(690, "#5a4430")
    b += window(120, 330, 190, 220, grey_sky(51, 700) + rain(52, 90, 400, 600))
    # staircase to the state rooms
    b += "".join(rect(1150 + k * 56, 690 - (k + 1) * 52, 480, 52, "#6e5236" if k % 2 else "#765a3c") for k in range(8))
    b += path("M1160 560 L1600 160", "none", "#3a2414", 14) + "".join(line(1170 + k * 56, 650 - k * 52, 1170 + k * 56, 550 - k * 52, "#3a2414", 9) for k in range(8))
    # harness on the wall, and a loaf
    b += circ(470, 330, 62, "none", 'stroke="#3a2418" stroke-width="18"') + path("M470 392 q-30 80 10 130 q30 -50 -10 -130", "none", "#3a2418", 9) + circ(470, 268, 9, GOLD)
    b += rect(70, 640, 330, 22, "#4a3020") + line(100, 662, 100, 770, "#3a2414", 16) + line(370, 662, 370, 770, "#3a2414", 16) + ell(180, 622, 70, 30, "#6a4426") + rect(300, 560, 34, 80, "#9ab0a8", 8, op(.8))
    b += glow(960, 420, 420, "#ffe0a8", .45)
    b += woman(960, 850, 1.75, -1, "#2f5a62", "#efe8da", hair="#6a3a1c", arm="down")
    b += man(410, 860, 1.5, 1, "ivan", "#4e473b", "#34302a") + man(600, 866, 1.5, -1, "burkin", "#37414f", "#2a2c36")
    b += "".join(ell(x, 862, 70, 12, "#3a444c", op(.55)) for x in (420, 610))
    return b


def bathing():
    b = grey_sky(61, 360) + hill(330, "#66766c", 62, 14)
    # inside the bathing-house: plank walls, a wide opening on to the pool
    b += vgrad(0, 360, W, 540, "#8a9ca0", "#56707a") + rain(63, 260, W, 500)
    b += rect(0, 0, 330, 900, "#e0ddd0") + rect(1270, 0, 330, 900, "#e0ddd0") + rect(0, 0, W, 120, "#c9c6ba")
    b += "".join(line(x, 0, x, 900, "#bcb9ac", 4) for x in list(range(40, 330, 66)) + list(range(1300, 1600, 66)))
    b += rect(330, 120, 20, 600, "#9a9788") + rect(1250, 120, 20, 600, "#9a9788")
    b += rect(0, 770, W, 130, "#9a8a6c") + rect(330, 700, 940, 44, "#8a7a5e") + rect(330, 744, 940, 160, "#5d727a")
    b += ell(800, 800, 440, 70, "#7a5c3c", op(.92)) + ell(840, 812, 250, 44, "#23305a", op(.88))
    b += "".join(ell(800, 800, 120 + k * 110, 20 + k * 17, "none", 'stroke="#d8e2e4" stroke-width="3" opacity=".5"') for k in range(4))
    # Alyokhin sitting on the step, lathering his long hair
    a = path("M-90 6 C-90 -70 -60 -120 -6 -122 C56 -120 86 -70 88 6 Z", SKIN) + head("alyokhin", 4, -152)
    a += "".join(circ(x, y, rr, "#f4f6f4", op(.96)) for x, y, rr in ((-26, -176, 20), (2, -188, 24), (30, -176, 17), (-36, -150, 14), (-34, -124, 12), (-14, -110, 10)))
    a += path("M-62 -80 L-86 -130 L-34 -170 M64 -80 L84 -140 L34 -172", "none", SKIN, 30)
    b += g(a, 780, 790, 1.35)
    b += ell(780, 806, 200, 28, "#6a4c30", op(.85))
    b += man(190, 790, 1.7, 1, "ivan", "#e6e0d0", "#d9d2c2", "#c9946f", long=False) + man(1420, 800, 1.7, -1, "burkin", "#e6e0d0", "#d9d2c2", "#c9946f", long=False)
    b += path("M1330 560 q-20 90 10 150 l50 -10 q-30 -60 -10 -140 Z", "#f2efe6") + rect(1130, 676, 66, 26, "#d9b86a", 8)
    return b


def lily(x, y, s=1.0):
    b = ell(0, 8, 62, 16, "#4e7248") + path("M0 8 L62 4 L58 14 Z", "#6a8490")
    b += "".join(path(f"M0 0 Q{a-9} -18 {a} -30 Q{a+9} -16 0 0 Z", "#f2f3ea") for a in (-30, -16, 0, 16, 30)) + circ(0, -6, 6, "#e8c84a")
    return g(b, x, y, s)


def swimming():
    b = grey_sky(71, 330) + hill(300, "#5f7064", 72, 14) + "".join(willow(x, 340, .8, 70 + i) for i, x in enumerate((70, 190, 300)))
    b += rect(1240, 180, 190, 160, "#6c5a46") + poly([(1224, 186), (1335, 116), (1446, 186)], "#4c3a34") + circ(1448, 306, 52, "none", 'stroke="#3a2c20" stroke-width="10"')
    b += man(1130, 336, .32, 1, "peasant", "#4c3c2c") + man(1180, 338, .32, -1, "peasant", "#3c4450")
    b += vgrad(0, 332, W, 568, "#92a2a6", "#5a727c", "#2f4650")
    r = R(73)
    b += "".join(ell(r.uniform(0, 1600), (y := r.uniform(370, 890)), r.uniform(6, 30) * y / 600, r.uniform(2, 6), "none", f'stroke="#d4e0e2" stroke-width="2" opacity="{r.uniform(.3,.7):.2f}"') for _ in range(170))
    b += "".join(ell(760, 640, 120 + k * 130, 28 + k * 30, "none", f'stroke="#dce8ea" stroke-width="{7-k}" opacity="{.8-k*.14:.2f}"') for k in range(5))
    for x, y, s in ((330, 560, 1.1), (470, 780, 1.5), (1090, 560, 1.0), (1210, 760, 1.6), (180, 700, 1.2), (1440, 600, 1.1), (940, 450, .7), (590, 430, .6)):
        b += lily(x, y, s)
    # Ivan Ivanych floating on his back, face to the rain
    f = ell(40, 6, 180, 26, "#c9946f", op(.6)) + head("ivan", -100, -22, eyes="shut")
    f += path("M-84 0 C-30 -34 40 -24 74 2 Z", SKIN) + ell(150, -4, 30, 13, SKIN) + ell(210, 2, 20, 10, SKIN) + path("M-50 4 C-100 -10 -150 40 -214 34 M10 8 C30 50 100 56 150 42", "none", SKIN, 22)
    b += g(f, 760, 640, 1.45) + ell(780, 668, 350, 34, "#5c747c", op(.55))
    b += man(1520, 330, .42, -1, "burkin", "#37414f", arm="up") + man(1470, 332, .44, -1, "alyokhin", "#2e2a30") + rect(1440, 330, 140, 18, "#8a7a5e")
    b += rain(74, 520)
    return b


def drawing_room_base(seed=81, dusk=False, lit=True, alive=0.0):
    wall = "#3a3442" if dusk else "#5a3a40"
    b = rect(0, 0, W, 680, wall) + "".join(rect(x, 0, 36, 680, "#000", 0, op(.08)) for x in range(20, 1600, 96)) + rect(0, 560, W, 14, "#a9812f", 0, op(.6)) + rect(0, 574, W, 108, "#2e2026")
    for i, (x, y, w, h, k) in enumerate(((90, 90, 170, 220, "general"), (310, 130, 130, 170, "lady"), (1160, 120, 130, 170, "lady"), (1340, 80, 170, 224, "general"))):
        b += portrait(x, y, w, h, k, i + seed, alive)
    b += floor(682, "#4a2e1e")
    return b


def drawing_room():
    b = drawing_room_base() + window(640, 90, 320, 340, rect(0, 0, W, 900, "#242c3a") + rain(82, 120, 1100, 500), "#cbb98f", "#7a2630")
    b += carpet(800, 830, 640, 120) + table(800, 800, 1.1) + lamp(800, 690, 1.05)
    b += armchair(330, 840, 1.25) + seated(350, 836, 1.28, 1, "ivan", "#7a3a52", "#5a3446", "pipe")
    b += armchair(1270, 840, 1.25, -1) + seated(1255, 836, 1.28, -1, "burkin", "#33506a", "#2c4058")
    b += man(590, 790, 1.18, 1, "alyokhin", "#24242c", "#24242c", arm="down", shirt="#f0ece0")
    b += woman(1010, 800, 1.18, -1, "#2f5a62", "#efe8da", hair="#6a3a1c", arm="tray")
    return b


def boyhood():
    b = vgrad(0, 0, W, 560, "#7fb0cc", "#bcd6d8", "#f0e4c0") + circ(1330, 150, 56, "#fff2c0") + glow(1330, 150, 260, "#ffe9a8", .7)
    r = R(91)
    for _ in range(90):   # thrushes in flocks over the village
        x, y, k = r.gauss(620, 190), r.gauss(170, 60), r.uniform(.6, 1.3)
        b += path(f"M{x-12*k:.0f} {y:.0f} q{6*k:.0f} {-9*k:.0f} {12*k:.0f} 0 q{6*k:.0f} {-9*k:.0f} {12*k:.0f} 0", "none", "#33383c", 3)
    b += hill(470, "#9cae7a", 92, 20)
    b += "".join(house(x, 490, .38, "#a98c62", "#8a7a48", win=2, wdt=170) for x in (180, 290, 400, 520)) + "".join(willow(x, 500, .45, i) for i, x in enumerate((90, 240, 460, 590)))
    b += vgrad(0, 510, W, 390, "#c2b46a", "#8a9048", "#5c6c34")
    b += path("M1660 540 C1300 560 1180 640 1250 700 C1330 770 1140 820 980 900 L1420 900 C1500 800 1400 740 1480 690 C1540 650 1660 640 1660 640 Z", "#8fbac6")
    b += stubble(93, 540, 895, 240, "#d8c878", 980)
    b += horse(520, 690, .78, 1, "#7a4a2a", False) + horse(750, 668, .68, 1, "#d8d0c0") + horse(300, 650, .6, -1, "#3a2a22")
    b += man(950, 840, 1.25, 1, "boy", "#b0563c", "#4a4436", "#c9946f", long=False, arm="up")
    b += line(1045, 650, 1240, 520, "#6a4a2a", 7) + path("M1240 520 Q1280 640 1300 740", "none", "#e8e4d8", 2.4)
    b += man(790, 850, 1.1, 1, "boy", "#e0d8c0", "#5a5240", "#c9946f", long=False, arm="out") + path("M910 740 q26 -18 52 0 q-26 18 -52 0 l-18 -12 l0 24 Z", "#7c8a6a")
    return b


def whole_globe():
    b = vgrad(0, 0, W, 900, "#16284a", "#3f6a8e", "#a8c4bc")
    b += clouds(101, 12, 80, 380, cols=("#e8ecea", "#cfdcdc"), k=.8)
    # the round of the earth: fields, seas, mountains
    b += circ(800, 1300, 900, "#6f8c4c")
    i = _id()
    b += f'<defs><clipPath id="{i}"><circle cx="800" cy="1300" r="900"/></clipPath></defs><g clip-path="url(#{i})">'
    b += path("M-100 640 C200 560 420 640 380 760 C340 860 100 800 -100 900 Z", "#4f88a0") + path("M1060 470 C1300 520 1220 640 1380 680 C1500 706 1660 660 1700 640 L1700 900 L1200 900 C1260 760 960 600 1060 470 Z", "#4f88a0")
    b += "".join(poly([(x, y), (x + 70, y - h), (x + 140, y)], "#7d7a86") + poly([(x + 46, y - h * .66), (x + 70, y - h), (x + 94, y - h * .66)], "#eef0f2") for x, y, h in ((330, 548, 130), (420, 530, 170), (520, 520, 110)))
    b += "".join(ell(x, y, rx, ry, c, op(.85)) for x, y, rx, ry, c in ((700, 640, 190, 40, "#b9a850"), (980, 760, 220, 54, "#8ea455"), (540, 800, 170, 46, "#9c9040"), (820, 520, 130, 24, "#a8b45c"))) + "</g>"
    b += "".join(fir(x, y, .6) for x, y in ((640, 480), (690, 470), (742, 482)))
    b += man(860, 440, 1.0, 1, "ivan", "#4a4232", "#2e2a24", arm="up", walk=True)
    # and, in the corner, three arshins fenced in
    f = rect(0, 0, 300, 150, "#5a4630") + ell(150, 76, 108, 34, "#7a5e40") + "".join(line(x, 40, x, -26, "#cbb98f", 9) for x in range(0, 301, 33)) + line(0, 0, 300, 0, "#cbb98f", 7)
    f += "".join(line(x, 190, x, 124, "#cbb98f", 9) for x in range(0, 301, 33)) + line(0, 150, 300, 150, "#cbb98f", 7) + line(150, 76, 150, 20, "#3a2c1e", 10) + line(126, 38, 174, 38, "#3a2c1e", 10)
    b += g(f, 90, 680, 1.0)
    return b


def office():
    b = rect(0, 0, W, 900, "#6f7468") + rect(0, 0, W, 60, "#5c6056") + floor(740, "#4c3c2c")
    # shelves of files
    b += "".join(rect(40, y, 420, 16, "#3c2c1e") for y in (180, 320, 460, 600))
    r = R(111)
    for y in (180, 320, 460, 600):
        x = 56
        while x < 430:
            w = r.uniform(22, 48)
            h = r.uniform(76, 112)
            b += rect(x, y - h, w - 4, h, r.choice(["#b9a678", "#8a6a48", "#6a7a6a", "#c8bc96"]), 3)
            x += w
    # the dream: a cloud with house, pond with ducklings, gooseberries
    dream = rect(560, 0, 1040, 600, "#bcd8da") + hill(300, "#9cb868", 112, 20, 1600, 600) + vgrad(560, 340, 1040, 260, "#a4bc64", "#6e8a40")
    dream += house(940, 340, 1.05, "#f0e4c4", "#a8483a", True) + willow(740, 380, .9, 3) + poplar(1180, 340, .7, 4)
    dream += ell(1170, 430, 190, 44, "#7fb0c0") + "".join(ell(x, y, 20, 12, "#f4e48a") + circ(x + 18, y - 12, 9, "#f4e48a") + poly([(x + 25, y - 14), (x + 37, y - 10), (x + 25, y - 8)], "#e08a30") for x, y in ((1090, 420), (1150, 436), (1215, 418)))
    dream += bush(800, 480, 1.0, 113) + bush(930, 500, 1.1, 114) + bush(1070, 505, .9, 115)
    i = _id()
    blobs = [(800, 260, 170), (960, 190, 160), (1140, 220, 170), (1260, 320, 140), (1120, 400, 160), (930, 410, 170), (780, 370, 130), (1000, 300, 200)]
    b += "".join(circ(x, y, rr + 12, "#efe9da") for x, y, rr in blobs)
    b += f'<defs><clipPath id="{i}">' + "".join(f'<circle cx="{x}" cy="{y}" r="{rr}"/>' for x, y, rr in blobs) + f'</clipPath></defs><g clip-path="url(#{i})">{dream}</g>'
    b += circ(730, 540, 26, "#efe9da") + circ(690, 584, 17, "#efe9da") + circ(664, 616, 10, "#efe9da")
    # the clerk at his desk
    b += rect(500, 640, 22, 170, "#3a2a1c") + seated(560, 828, 1.5, 1, "nikolai", "#2f3a46", "#2a2e38", "up", eyes="shut", slippers="#1d1a1c")
    b += rect(660, 680, 520, 30, "#5a3c24") + line(690, 710, 690, 860, "#3a2414", 22) + line(1150, 710, 1150, 860, "#3a2414", 22) + rect(720, 710, 380, 70, "#4a2e1c")
    b += "".join(rect(940 + k % 2 * 8, 668 - k * 14, 170, 12, "#e6dcc0") for k in range(5)) + poly([(760, 672), (880, 666), (890, 680), (770, 684)], "#f0e8d0") + rect(900, 654, 26, 28, "#1d2340", 5) + path("M912 654 q20 -50 46 -66", "none", "#efe9da", 6)
    return b


def plan():
    """The plan of the estate, drawn over and over, by candle light."""
    b = rect(0, 0, W, 900, "#3a2a1e") + "".join(line(0, y, W, y + 14, "#2c1f16", 5, op(.7)) for y in range(40, 900, 90))
    b += glow(1380, 200, 760, "#ffb860", .5)
    p = rect(0, 0, 1040, 700, "#e8dcb8") + rect(26, 26, 988, 648, "none", 0, 'stroke="#6a5030" stroke-width="3"')
    ink = "#3a2a1c"
    p += text(520, 92, "ПЛАНЪ  ИМѢНІЯ", 46, ink, 'text-anchor="middle" letter-spacing="6"')
    # a) manor house
    p += rect(120, 160, 270, 150, "none", 0, f'stroke="{ink}" stroke-width="5"') + path("M120 160 L255 100 L390 160", "none", ink, 5) + "".join(rect(x, 200, 40, 56, "none", 0, f'stroke="{ink}" stroke-width="4"') for x in (150, 232, 314))
    p += text(255, 362, "a)", 52, ink, 'text-anchor="middle" font-style="italic"')
    p += rect(640, 170, 190, 100, "none", 0, f'stroke="{ink}" stroke-width="5"') + path("M640 170 L735 122 L830 170", "none", ink, 5) + rect(715, 210, 40, 60, "none", 0, f'stroke="{ink}" stroke-width="4"')
    p += text(735, 322, "b)", 52, ink, 'text-anchor="middle" font-style="italic"')
    p += rect(110, 420, 330, 180, "none", 0, f'stroke="{ink}" stroke-width="4" stroke-dasharray="14 9"') + "".join(path(f"M{x} {y} q10 -18 20 0 m-10 0 l0 -18", "none", ink, 3) for x in range(135, 420, 52) for y in (460, 510, 560))
    p += text(275, 652, "c)", 52, ink, 'text-anchor="middle" font-style="italic"')
    p += rect(610, 390, 320, 220, "#c9d690", 30, op(.6)) + "".join(circ(x, y, 25, "none", f'stroke="#4c662c" stroke-width="5"') + berry(x + 2, y + 2, 11, seed=x, hairs=False) for x in range(660, 920, 70) for y in (440, 500, 560))
    p += text(770, 660, "d)", 52, ink, 'text-anchor="middle" font-style="italic"')
    p += path("M255 380 C340 400 520 330 640 300 M440 340 C520 380 540 430 610 470", "none", ink, 3, 'stroke-dasharray="4 12"')
    b += g(p, 190, 120).replace('scale(1.000 1.000)', 'rotate(-3)')
    # candle, pencil, and a heel of black bread
    b += rect(1350, 330, 60, 230, "#e8dcc0", 8) + ell(1380, 566, 90, 24, "#8a6a2e") + path("M1380 330 C1350 300 1368 270 1382 240 C1398 272 1412 300 1380 330 Z", "#ffcf5a") + ell(1380, 304, 9, 18, "#fff2b8")
    b += path("M1060 806 L1330 720", "none", "#b8803a", 22) + poly([(1330, 708), (1372, 706), (1340, 734)], "#e8d0a0")
    b += path("M1290 840 C1290 770 1440 750 1500 810 L1490 850 Z", "#4a2c18") + ell(1440, 808, 40, 22, "#7a5030")
    b += "".join(ell(x, y, 30, 30, "#a8783a") + ell(x, y, 21, 21, "none", 'stroke="#7a5220" stroke-width="3"') for x, y in ((90, 780), (150, 806), (112, 842)))
    return b


def widow():
    b = rect(0, 0, W, 900, "#4a4438") + floor(700, "#3a2c20")
    b += window(660, 110, 280, 300, rect(0, 0, W, 900, "#6a7888") + hill(330, "#46544c", 131, 20), "#8a7a5a")
    # the late postmaster: his likeness with post horn
    b += portrait(180, 150, 140, 180, "general", 3)
    b += glow(1150, 450, 380, "#ffc470", .35) + rect(430, 640, 760, 28, "#6a4a2c") + line(480, 668, 480, 850, "#4a3220", 22) + line(1140, 668, 1140, 850, "#4a3220", 22)
    # her side: an empty plate and a thin crust
    b += ell(590, 636, 66, 14, "#d8d2c2") + path("M570 630 l34 -10 l6 12 Z", "#4a2c18")
    # his side: coins in stacks, the bank book
    for x, n in ((940, 9), (986, 13), (1032, 7), (1078, 11)):
        b += "".join(ell(x, 636 - k * 8, 20, 7, "#d9ac48") + ell(x, 634 - k * 8, 13, 4, "#f0cc70") for k in range(n))
    b += rect(840, 612, 66, 28, "#2c4a3a", 4) + text(873, 633, "БАНКЪ", 15, "#e8d8a8", 'text-anchor="middle"')
    b += rect(246, 600, 30, 220, "#3a2414") + seated(310, 840, 1.5, 1, "nikolai", "#4a4a42", "#3a3830", "down", slippers="#2a241e")
    b += "".join(rect(x, y, 26, 30, c) for x, y, c in ((296, 640, "#7a6a4a"), (345, 700, "#6a5a40")))
    w = path("M-14 -96 L60 -96 L76 0 L-10 0 Z", "#2e2a30") + path("M-40 -90 C-46 -170 -20 -212 8 -210 C36 -206 42 -150 36 -84 Z", "#3c343c")
    w += circ(10, -232, 27, "#c9a48a") + path("M-18 -230 C-24 -268 36 -272 38 -240 C14 -248 -2 -236 0 -210 Z", "#8a847c") + circ(-16, -246, 13, "#8a847c") + path("M18 -236 q6 5 12 0 M20 -214 q8 -5 14 0", "none", "#5a3a30", 3)
    w += path("M-8 -184 L22 -130 L58 -104", "none", "#4a414a", 18) + circ(60, -102, 9, "#c9a48a")
    b += rect(1330, 600, 30, 220, "#3a2414") + g(w, 1270, 840, 1.5, -1)
    return b


def chumbaroklov():
    b = vgrad(0, 0, W, 520, "#a8a49a", "#cfc4a8", "#e4d4ac") + circ(820, 150, 46, "#f6e8bc", op(.8))
    b += hill(450, "#8f9068", 141, 14)
    # brickworks on one side, bone-burning works on the other
    b += rect(40, 320, 260, 150, "#9a4c38") + rect(90, 150, 48, 180, "#7c3a2c") + rect(210, 200, 40, 130, "#7c3a2c") + "".join(rect(x, 370, 34, 50, "#3a2420") for x in (70, 150, 230))
    b += rect(1330, 340, 250, 130, "#5c544c") + rect(1480, 140, 46, 220, "#46403a") + "".join(rect(x, 384, 34, 46, "#22201e") for x in (1360, 1440, 1520))
    for x, y, c, d in ((114, 150, "#8a7a70", 1), (230, 200, "#8a7a70", 1), (1503, 140, "#3c3a3a", -1)):
        b += "".join(ell(x + d * k * 46, y - 26 - k * 12, 34 + k * 13, 22 + k * 6, c, op(f"{.82 - k*.11:.2f}")) for k in range(7))
    b += house(800, 470, 1.15, "#c4b490", "#7c5a48", False, False, 4, 290)
    b += "".join(fir(x, 500, .7) for x in (470, 522, 574, 1020, 1072, 1124, 1176))
    b += vgrad(0, 490, W, 410, "#a8944e", "#6c6434")
    b += path("M-20 540 C300 520 420 600 800 586 C1200 570 1300 520 1620 540 L1620 640 C1300 620 1180 690 800 680 C420 670 300 620 -20 650 Z", "#6b432a") + path("M60 590 C300 570 460 640 800 630 C1100 624 1300 580 1540 590", "none", "#a8774a", 8, op(.7))
    b += "".join(bush(x, y, s, 140 + i, 4) for i, (x, y, s) in enumerate(((250, 760, .8), (420, 748, .75), (590, 764, .8), (330, 860, 1.0), (540, 872, 1.05))))
    b += man(900, 860, 1.5, -1, "fat", "#d9cfb4", "#6a6250", arm="front", hat="hat", long=False)
    b += bush(740, 862, .9, 149, 2) + line(1110, 870, 1060, 670, "#6a4a2a", 9) + path("M1085 870 l56 0 l-10 28 l-34 0 Z", "#7a7e84")
    return b


def fence(y, x0, x1, col="#a8906a", h=90, step=40):
    return "".join(poly([(x, y), (x, y - h), (x + 12, y - h - 14), (x + 24, y - h), (x + 24, y)], col) for x in range(x0, x1, step)) + rect(x0 - 6, y - h * .7, x1 - x0, 10, col) + rect(x0 - 6, y - h * .28, x1 - x0, 10, col)


def red_dog():
    b = vgrad(0, 0, W, 520, "#6aa8d0", "#b8d4d8", "#f4e4b0") + circ(240, 140, 66, "#fff4c0") + glow(240, 140, 330, "#ffe08a", .75)
    b += hill(430, "#8ea460", 151, 14) + house(1130, 520, 1.55, "#d8c490", "#a04c38", False, False, 4, 300)
    b += rect(1360, 380, 150, 140, "#b8a070") + poly([(1346, 386), (1435, 320), (1524, 386)], "#7c4c38") + rect(1410, 430, 52, 90, "#3a2a1e")
    b += vgrad(0, 510, W, 390, "#c0a860", "#8a7440")
    b += "".join(fir(x, 530, .85) for x in range(60, 720, 74)) + fence(590, 20, 780) + "".join(fir(x, 660, 1.05) for x in range(40, 620, 96))
    b += path("M-20 690 C200 670 420 720 700 690 L700 726 C420 756 200 710 -20 730 Z", "#4a3a24") + fence(810, 0, 380, "#8a7050", 100, 46)
    b += woman(1430, 640, .95, -1, "#8a5a4a", "#cfc4a8", scarf="#b8402c", arm="down") + ell(1436, 540, 40, 52, "#8a5a4a")
    b += dog(1010, 790, 1.85, "#c0672a", -1, "up", 1.75) + ell(900, 662, 20, 12, "#d98a70")
    b += man(520, 850, 1.45, 1, "ivan", "#4e473b", "#34302a", hat="hat", walk=True)
    b += horse(200, 870, .85, 1, "#5a4030")
    return b


def embrace():
    b = rect(0, 0, W, 900, "#b89a6c") + "".join(rect(x, 0, 30, 700, "#000", 0, op(.05)) for x in range(30, 1600, 90)) + floor(700, "#6a4a2c")
    b += window(160, 120, 330, 320, vgrad(0, 0, W, 900, "#9cc4d8", "#e8dcae") + fir(240, 450, 1.0) + fir(330, 460, 1.2) + fence(470, 150, 520, "#a8906a", 70, 36), "#e8dcc0", "#8a3a2c")
    b += rect(1360, 120, 150, 190, "#a9812f", 8) + rect(1372, 132, 126, 166, "#d8e0c0") + bush(1435, 262, .62, 161)
    # the bed
    b += rect(1420, 440, 60, 380, "#5a381e", 14) + rect(760, 640, 720, 90, "#6a442a", 10) + line(800, 730, 800, 840, "#4a2c18", 26) + line(1440, 730, 1440, 840, "#4a2c18", 26)
    b += rect(780, 590, 650, 66, "#e8e0cc", 20) + ell(1350, 570, 90, 44, "#f0eadc")
    b += path("M760 700 C760 610 880 560 1030 590 C1130 600 1200 570 1230 610 L1250 690 C1100 730 900 720 760 700 Z", "#9a3c34") + "".join(line(x, 596, x - 40, 710, "#c79a4a", 4, op(.55)) for x in range(860, 1240, 70))
    nik = path("M-60 0 C-90 -80 -70 -170 0 -176 C76 -170 96 -80 72 0 Z", "#e8e2d2") + head("fat", 0, -206) + path("M-20 -110 C-90 -60 -150 -110 -190 -130", "none", "#ded8c8", 34) + circ(-194, -132, 17, SKIN)
    b += g(nik, 1090, 600, 1.4, -1)
    b += man(700, 850, 1.6, 1, "ivan", "#4e473b", "#34302a", arm="out")
    return b


def pail(x, y, s=1.0):
    b = path("M-40 -66 L40 -66 L32 0 L-32 0 Z", "#7a5a38") + rect(-40, -52, 80, 8, "#5a5e66") + rect(-35, -18, 70, 8, "#5a5e66") + ell(0, -66, 40, 11, "#dce8ec") + path("M-40 -66 C-30 -118 30 -118 40 -66", "none", "#4a4e56", 5)
    return g(b, x, y, s)


def name_day():
    b = vgrad(0, 0, W, 480, "#7fb4d4", "#d4e0d0", "#f4e0b0") + clouds(171, 8, 60, 200, cols=("#ffffff",), k=.6)
    b += hill(420, "#9aaa68", 172, 16)
    b += "".join(house(x, 480, s, "#a98c62", "#9a8448", win=2, wdt=180) for x, s in ((130, .9), (360, .75), (1250, .8), (1480, .95)))
    b += rect(640, 280, 120, 200, "#e8e0cc") + path("M634 282 Q700 190 766 282 Z", "#4a7a6a") + line(700, 232, 700, 150, GOLD, 8) + line(676, 172, 724, 172, GOLD, 7) + rect(684, 340, 32, 60, "#3d4750")
    b += vgrad(0, 478, W, 422, "#b89c60", "#80683c")
    # peasants, bowing and shouting hurrah
    for i, (x, y, s, c) in enumerate(((140, 690, 1.0, "#8a4a38"), (300, 660, .92, "#5a6a4a"), (440, 700, 1.02, "#4a5a72"), (230, 760, 1.1, "#7a6a48"))):
        b += man(x, y, s, 1, "peasant", c, "#4a4030", "#6a5430", arm="up", long=False, belt="#d8c890")
    bow = path("M-10 -96 L-14 -6 M24 -96 L28 -6", "none", "#4a4030", 28) + path("M-30 -100 C-20 -160 60 -170 110 -120 L92 -80 L20 -86 Z", "#8a6a40") + head("peasant", 130, -100) + path("M70 -128 L100 -44", "none", "#7a5c38", 20)
    b += g(bow, 490, 836, 1.25) + g(bow.replace("#8a6a40", "#6a4a52"), 680, 866, 1.05)
    b += table(870, 800, 1.0, "#e0d8c0", 220) + pail(870, 700, 1.5) + glass(940, 704, 1.2) + glass(800, 704, 1.2)
    # the master, in his own opinion a minister
    b += man(1180, 830, 1.75, -1, "fat", "#e4dac0", "#4a4640", arm="up", long=False, shirt="#a8483a") + ell(1168, 818, 130, 18, "#000", op(.18))
    b += path("M1128 612 q40 26 92 4", "none", GOLD, 5)
    return b


def tea_room(seed):
    b = rect(0, 0, W, 900, "#4a3c34") + floor(740, "#3c2a1c")
    b += window(620, 90, 360, 320, vgrad(0, 0, W, 500, "#1e2a50", "#8a5a62", "#e09a5a") + fir(700, 430, 1.1, "#1c2a24") + fir(800, 440, .8, "#1c2a24") + bush(900, 430, 1.1, seed, 3), "#cbb98f", "#6a4a2c")
    return b


def gooseberries():
    b = tea_room(181) + lamp(1090, 640, .8) + samovar(420, 664, 1.35)
    b += rect(90, 520, 36, 300, "#3a2414") + rect(1480, 520, 36, 300, "#3a2414")
    b += seated(180, 850, 1.75, 1, "ivan", "#4e473b", "#34302a", "down", slippers="#1d1a1c")
    b += seated(1370, 850, 1.75, -1, "fat", "#8a6a4a", "#5a4a3a", "up")
    b += rect(250, 660, 1110, 36, "#d9d2bf") + path("M250 694 L1360 694 L1330 800 Q800 840 280 800 Z", "#e4ddc8") + "".join(line(x, 700, x, 806, "#a8483a", 5, op(.45)) for x in range(330, 1320, 110))
    b += plate(820, 660, 1.35, 60, 182) + glass(620, 668, 1.4) + glass(1130, 668, 1.4)
    b += berry(1196, 506, 22, seed=7, hairs=True)
    b += path("M1292 470 q-8 15 0 20 q8 -5 0 -20 Z", "#cfeaf4")
    return b


def night():
    b = rect(0, 0, W, 900, "#151c30") + floor(720, "#1c1a24", "#0c0c14")
    b += window(130, 100, 320, 360, vgrad(0, 0, W, 520, "#0a1228", "#2a3a62") + circ(360, 190, 44, "#e8ecf6") + glow(360, 190, 170, "#aebbe0", .6) + fir(220, 480, 1.3, "#0a1018"), "#5a6074")
    b += poly([(150, 480), (460, 480), (900, 900), (360, 900)], "#9fb4e8", op(.09))
    # on the left Ivan lies awake behind the partition
    b += rect(80, 650, 520, 70, "#3a3244", 14) + rect(100, 612, 130, 52, "#c8ccd8", 22) + path("M150 664 C220 590 480 600 590 660 L590 700 L150 700 Z", "#4c4660") + head("ivan", 190, 596)
    b += line(110, 720, 110, 810, "#241c28", 20) + line(570, 720, 570, 810, "#241c28", 20)
    # the partition and the open door
    b += rect(660, 0, 60, 760, "#0b0e1a") + rect(720, 0, 880, 722, "#202234")
    b += glow(1180, 500, 420, "#ffcf8a", .42)
    nik = path("M-50 -230 C-20 -250 40 -246 60 -222 C100 -150 90 -80 76 -30 L-62 -30 C-70 -90 -70 -160 -50 -230 Z", "#d8d6d0")
    nik += line(-18, -30, -22, 0, SKIN, 24) + line(30, -30, 36, 0, SKIN, 24) + head("fat", 8, -262)
    nik += path("M30 -262 C26 -290 -10 -300 -36 -292 C-20 -276 -8 -268 -6 -256", "#b8402c") + path("M6 -200 L52 -150 L112 -176", "none", "#c8c6c0", 28) + circ(116, -178, 14, SKIN)
    b += g(nik, 960, 840, 1.55)
    b += table(1250, 820, 1.2, "#cfc8b8", 300) + plate(1250, 694, .95, 40, 191) + berry(1142, 560, 14, seed=2, hairs=False)
    b += rect(1440, 520, 18, 80, "#e8dcc0") + path("M1449 520 c-12 -16 -4 -28 1 -40 c8 14 12 26 -1 40 Z", "#ffcf5a") + glow(1449, 495, 120, "#ffc060", .7) + rect(1420, 598, 58, 14, "#8a6a2e")
    return b


def ditch():
    """Standing beside a ditch and waiting for it to fill up."""
    b = vgrad(0, 0, W, 520, "#2c3250", "#7a6072", "#e0a470") + clouds(201, 14, 60, 330, cols=("#3c3c5a", "#5a4a68"), k=.8)
    b += hill(470, "#4a4a50", 202, 18) + vgrad(0, 500, W, 400, "#6a5a3c", "#33291c")
    b += path("M1000 500 C960 600 780 700 560 900 L1100 900 C1120 720 1050 600 1030 500 Z", "#1c140e") + path("M1012 560 C990 660 900 770 800 900 L1000 900 C1050 760 1040 650 1018 560 Z", "#485468")
    b += path("M1004 520 C970 610 800 710 580 880 M1028 520 C1046 620 1110 720 1096 880", "none", "#8a7448", 9)
    # beyond the ditch: the open road and the sunrise; the bridge not yet built
    b += glow(1300, 470, 330, "#ffd08a", .7) + circ(1300, 474, 44, "#ffe4a8")
    b += path("M1240 900 C1270 720 1330 600 1300 500 L1322 500 C1380 620 1420 760 1500 900 Z", "#a89060")
    b += "".join(path(f"M{x} {y} l{w} {-h}", "none", "#b8905a", 24) for x, y, w, h in ((1150, 850, 210, 14), (1170, 890, 210, 6), (1180, 812, 190, 22)))
    b += stubble(203, 540, 895, 90, "#a89458", 560)
    b += man(600, 800, 1.75, 1, "ivan", "#38323a", "#26222a", arm="up")
    return b


def hammer_door():
    """A lit window with a happy family at tea; at the door a man with a little hammer."""
    b = vgrad(0, 0, W, 760, "#10182e", "#2a3252") + clouds(211, 8, 0, 180, cols=("#26304e",), k=.7)
    b += rect(120, 110, 1360, 660, "#454050") + poly([(80, 120), (800, 20), (1520, 120)], "#2a2634")
    inside = rect(0, 0, W, 900, "#e8b868") + glow(520, 300, 420, "#fff0c0", .9)
    inside += rect(515, 200, 10, 80, "#7a5a26") + path("M470 300 C480 260 560 260 570 300 Z", "#a8483a")
    inside += man(330, 640, .95, 1, "fat", "#4a4650", arm="front", shirt="#f0ece0") + woman(720, 640, .95, -1, "#6a3a52", None, hair="#4a2c1a", arm="down")
    inside += man(520, 620, .8, 1, "boy", "#4a6a8a")
    inside += rect(260, 520, 520, 30, "#f2ecdc") + rect(280, 550, 480, 100, "#e0d8c4") + samovar(620, 520, .7) + glass(390, 522) + glass(470, 522) + plate(520, 520, .45, 20, 212)
    b += window(250, 220, 540, 420, inside, "#cfc4a8", "#8a2c30")
    b += rect(1000, 270, 270, 500, "#cfc4a8") + rect(1016, 286, 238, 484, "#4a2e1e") + rect(1040, 320, 190, 170, "#3a2416", 4) + rect(1040, 520, 190, 210, "#3a2416", 4) + circ(1040, 512, 13, GOLD)
    b += rect(0, 762, W, 138, "#1c1c28") + rect(960, 758, 350, 26, "#5a5a66") + poly([(250, 780), (790, 780), (900, 900), (140, 900)], "#ffcf80", op(.18))
    b += man(1430, 800, 1.45, -1, "peasant", "#23222e", "#1a1a22", "#121218", arm="up", hat="hat")
    b += line(1318, 478, 1288, 400, "#a87a4a", 11) + rect(1256, 380, 66, 30, "#8a929c", 5, 'transform="rotate(-21 1289 395)"')
    b += "".join(path(f"M{1262-k*24} {420-k*14} q{-14} {30+k*10} 0 {60+k*20}", "none", "#f4e0a0", 5, op(f"{.85-k*.22:.2f}")) for k in range(3))
    return b


def appeal():
    b = drawing_room_base(221) + carpet(800, 840, 600, 110) + table(1370, 830, 1.0) + lamp(1370, 730, 1.0)
    b += window(640, 90, 320, 330, rect(0, 0, W, 900, "#1c2432") + rain(222, 120, 1100, 500), "#cbb98f", "#7a2630")
    b += man(640, 860, 1.75, 1, "ivan", "#7a3a52", "#5a3446", "#7a2e2a", arm="out") + man(960, 860, 1.7, -1, "alyokhin", "#24242c", "#24242c", arm="front", shirt="#f0ece0")
    b += armchair(210, 850, 1.15) + seated(228, 846, 1.18, 1, "burkin", "#33506a", "#2c4058")
    return b


def portraits_picture():
    b = rect(0, 0, W, 900, "#2c2a3c") + "".join(rect(x, 0, 36, 700, "#000", 0, op(.1)) for x in range(20, 1600, 96))
    for i, (x, y, w, h, k) in enumerate(((70, 70, 220, 290, "general"), (350, 130, 180, 230, "lady"), (600, 60, 190, 250, "general"), (840, 60, 190, 250, "lady"), (1090, 130, 180, 230, "lady"), (1330, 70, 220, 290, "general"))):
        b += glow(x + w / 2, y + h / 2, w, "#d8b070", .2) + portrait(x, y, w, h, k, i, .8)
    # the chandelier in its dust cover
    b += line(815, 0, 815, 56, "#8a7a5a", 4)
    b += floor(700, "#33242a") + carpet(800, 830, 660, 120)
    b += line(1180, 0, 1180, 40, "#8a7a5a", 5) + path("M1166 36 C1140 60 1120 90 1124 112 C1140 140 1222 140 1236 112 C1240 90 1220 60 1194 36 Z", "#cfcabc") + path("M1150 126 q30 30 60 0", "none", "#a9812f", 6)
    b += armchair(220, 850, 1.2) + seated(236, 846, 1.22, 1, "ivan", "#6a3448", "#4e2e40", "pipe", eyes="shut")
    b += armchair(1390, 850, 1.2, -1) + seated(1374, 846, 1.22, -1, "burkin", "#2c465e", "#26384e")
    b += armchair(660, 800, 1.0) + seated(676, 798, 1.02, 1, "alyokhin", "#201f28", "#201f28", eyes="shut", slippers="#16141a")
    b += woman(960, 806, 1.15, 1, "#2f5a62", "#e6e0d2", hair="#6a3a1c", arm="down") + glow(960, 520, 260, "#ffdca0", .28)
    return b


def bed(x, y, flip=1, sleeper=None, covered=False):
    b = rect(-250, -190, 40, 190, "#4a2c18", 12) + circ(-230, -202, 22, "#5a381e") + path("M-230 -150 q40 -44 40 20", "none", "#6a442a", 14) + rect(230, -120, 36, 120, "#4a2c18", 10) + circ(248, -130, 18, "#5a381e")
    b += rect(-220, -84, 460, 42, "#5a381e", 6) + rect(-214, -112, 448, 34, "#e8e6e0", 14) + ell(-160, -122, 62, 24, "#f4f4f0")
    if covered:
        b += path("M-196 -112 C-190 -170 -120 -168 -80 -138 C0 -170 150 -140 232 -108 L232 -62 C80 -40 -90 -46 -196 -72 Z", "#8a8ea4")
    elif sleeper:
        b += head(sleeper, -156, -142) + path("M-122 -112 C-60 -168 120 -150 232 -108 L232 -62 C80 -40 -90 -46 -122 -72 Z", "#8a8ea4")
    return g(b, x, y, 1.0, flip)


def crucifix(x, y, s=1.0):
    b = rect(-9, -130, 18, 170, "#3a2416") + rect(-52, -96, 104, 16, "#3a2416")
    b += line(-38, -88, 0, -74, "#efe6cc", 7) + line(38, -88, 0, -74, "#efe6cc", 7) + circ(0, -84, 9, "#efe6cc") + line(0, -76, 0, -34, "#efe6cc", 12) + line(0, -34, -6, 0, "#efe6cc", 7) + line(0, -34, 6, 0, "#efe6cc", 7)
    return g(b, x, y, s)


def two_beds():
    b = rect(0, 0, W, 900, "#363244") + floor(700, "#2c2026")
    b += window(640, 110, 320, 340, rect(0, 0, W, 900, "#131a2a") + rain(241, 160, 1100, 520), "#8a8478", "#4a2a3a")
    b += glow(1400, 300, 260, "#ffcf8a", .4) + crucifix(1400, 300, 1.4) + ell(1400, 372, 14, 8, "#a03a30") + ell(1400, 360, 5, 10, "#ffcf5a")
    b += bed(380, 840) + bed(1220, 840, -1)
    b += table(800, 810, .85, "#cfc8b8", 200) + lamp(800, 718, .72)
    b += man(540, 868, 1.4, 1, "ivan", "#e0dccf", "#d4d0c2", "#c9946f", long=True)
    b += seated(1060, 862, 1.35, -1, "burkin", "#d8d4c8", "#cbc7ba", slippers="#7a2e2a")
    return b


def pipe_rain():
    b = rect(0, 0, W, 900, "#20263a")
    out = rect(0, 0, W, 900, "#16223a") + hill(520, "#0c1420", 251, 20) + crown(1180, 470, 170, 150, ("#14202a", "#101a24"), 252) + rain(253, 460, W, 700, "#c4d6ee", 26, (.2, .75))
    b += window(430, 40, 740, 560, out, "#8a8478", "#3a2436")
    r = R(254)
    b += "".join(ell(r.uniform(450, 1150), r.uniform(60, 580), r.uniform(2, 5), r.uniform(4, 11), "#cfe0f4", op(f"{r.uniform(.3, .8):.2f}")) for _ in range(90))
    b += rect(0, 700, W, 200, "#4a2e1e") + rect(0, 700, W, 14, "#6a442a")
    # the pipe on the table
    b += ell(660, 814, 210, 22, "#000", op(.28))
    b += path("M480 800 C600 786 700 804 770 790", "none", "#2c1a10", 20) + path("M470 800 l26 -2", "none", "#c79a4a", 20)
    b += path("M756 726 L846 726 C852 790 826 820 790 816 C766 812 756 794 756 780 Z", "#6a3a1e") + ell(801, 726, 45, 11, "#2c1a10") + ell(801, 726, 30, 6, "#4a4440") + path("M772 744 C768 770 778 794 792 800", "none", "#a86a3a", 7, op(.8))
    b += "".join(path(f"M{800+dx} 712 c-40 -60 50 -90 6 -160 c-34 -54 30 -80 4 -140", "none", "#c9c4bc", w, op(o)) for dx, w, o in ((0, 12, .28), (16, 6, .2)))
    b += glow(1380, 640, 320, "#ffb860", .3) + rect(1350, 640, 40, 90, "#e8dcc0", 6) + ell(1370, 734, 60, 14, "#8a6a2e") + path("M1370 640 q-6 -14 4 -24", "none", "#3a3430", 5)
    return b


PICTURES = {"01_grey_fields": grey_fields, "02_rain_begins": rain_begins, "03_mill": mill, "04_barn": barn, "05_pelageya": pelageya, "06_bathing": bathing,
            "07_swimming": swimming, "08_drawing_room": drawing_room, "09_boyhood": boyhood, "10_whole_globe": whole_globe, "11_office": office,
            "12_plan": plan, "13_widow": widow, "14_chumbaroklov": chumbaroklov, "15_red_dog": red_dog, "16_embrace": embrace, "17_name_day": name_day,
            "18_gooseberries": gooseberries, "19_night": night, "20_ditch": ditch, "21_window": hammer_door, "22_appeal": appeal,
            "23_portraits": portraits_picture, "24_two_beds": two_beds, "25_pipe_rain": pipe_rain}


def cover(title, author, sub, size):
    """3000x3000: three great gooseberries on a leafy branch against a rainy dusk, with one lit window far below."""
    b = vgrad(0, 0, 3000, 3000, "#121c2c", "#2b3f48", "#3d5650", "#141c1a")
    b += clouds(301, 30, 100, 1500, 3000, ("#22323e", "#31464e"), 1.6)
    b += hill(2440, "#1b2a26", 302, 40, 3000, 3000)
    b += house(2350, 2490, 1.9, "#2c2a28", "#1c1a1c", False, True, 4, 300) + poplar(2020, 2500, 1.7, 5, ("#16241e", "#1c2c24")) + windmill(520, 2470, 2.0, "#18242a")
    b += glow(2350, 2380, 420, "#ffc470", .35) + hill(2620, "#121b18", 303, 50, 3000, 3000)
    # the branch
    top = b
    b = ""
    b += path("M-60 1240 C500 1330 900 1220 1450 1360 C2000 1500 2450 1380 3060 1180", "none", "#4a3a26", 42)
    b += path("M900 1290 C930 1400 900 1480 880 1560 M1520 1376 C1500 1500 1520 1600 1540 1700 M2200 1430 C2230 1500 2210 1560 2190 1620", "none", "#5a4a2c", 22)

    def leaf(x, y, s, a, col):
        d = "M0 0 C30 -40 20 -90 60 -96 C70 -150 130 -130 150 -118 C180 -160 240 -120 220 -80 C270 -60 250 0 200 0 C250 20 240 80 190 76 C190 130 130 130 110 96 C80 130 30 100 50 56 C10 50 -6 22 0 0 Z"
        return f'<g transform="translate({x} {y}) rotate({a}) scale({s})">' + path(d, col) + path("M6 0 L190 -6 M50 -2 L120 -90 M60 0 L150 66 M110 -4 L196 -70", "none", "#8ea460", 4, op(.7)) + "</g>"

    for x, y, s, a, c in ((420, 1270, 1.7, -150, "#4c662c"), (640, 1270, 1.5, -60, "#5f7a36"), (1120, 1280, 1.4, -110, "#556f30"), (1240, 1320, 1.1, 30, "#4c662c"),
                          (1830, 1450, 1.6, -75, "#5f7a36"), (2420, 1390, 1.9, -35, "#4c662c"), (2500, 1380, 1.2, 70, "#5f7a36"), (240, 1280, 1.3, 120, "#556f30")):
        b += leaf(x, y, s, a, c)
    b += glow(1540, 1960, 620, "#d8e070", .28)
    b += berry(880, 1790, 240, seed=11) + berry(2190, 1820, 215, "#bcc662", seed=13) + berry(1540, 1990, 305, "#a9bd52", seed=12)
    r = R(304)
    for _ in range(26):   # drops of rain on the fruit
        cx, cy, rr = r.choice(((880, 1790, 190), (2190, 1820, 170), (1540, 1990, 250)))
        a, d = r.uniform(0, 6.283), math.sqrt(r.random())
        x, y, k = cx + math.cos(a) * d * rr, cy + math.sin(a) * d * rr, r.uniform(8, 17)
        b += ell(x, y, k, k * 1.25, "#dff0f4", op(.5)) + circ(x - k * .3, y - k * .4, k * .28, "#ffffff", op(.9))
    b = top + g(b, 0, 110)
    b += rain(305, 700, 3000, 3000, "#dce8ee", 34, (.08, .32))
    txt = '<g font-family="Lora, Georgia, serif" text-anchor="middle">'
    txt += f'<text x="1500" y="300" font-size="100" letter-spacing="30" fill="#e3c27a">{author}</text>'
    txt += f'<text x="1500" y="720" font-size="{size}" font-weight="700" fill="{CREAM}">{title}</text>'
    txt += rect(1270, 860, 460, 7, GOLD) + rect(1370, 892, 260, 3, GOLD) + f'<text x="1500" y="1030" font-size="88" letter-spacing="18" fill="{CREAM}" opacity=".85">{sub}</text></g>'
    return svg(b + txt, 3000, 3000, vignette=False)


if __name__ == "__main__":
    os.makedirs("art", exist_ok=True)
    for name, f in PICTURES.items():
        _ids[0] = 0
        open(f"art/{name}.svg", "w", encoding="utf-8").write(svg(f()))
    for fn, a in (("cover", ("Gooseberries", "ANTON CHEKHOV", "A STORY · 1898", 330)), ("cover_ru", ("Крыжовник", "АНТОН ЧЕХОВ", "РАССКАЗ · 1898", 350))):
        _ids[0] = 0
        open(f"art/{fn}.svg", "w", encoding="utf-8").write(cover(*a))
    print(len(PICTURES), "pictures + 2 covers")

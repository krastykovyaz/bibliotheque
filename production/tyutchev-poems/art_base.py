"""Drawing helpers, copied from production/anna-snegina/art_base.py."""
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
HEAD = {"doctor": 26, "stout": 33, "turkin": 30, "ivan": 26, "burkin": 27, "alyokhin": 27, "nikolai": 26, "fat": 34, "peasant": 25, "boy": 25, "poet": 26, "miller": 30, "tyutchev": 26}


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
    if who == "tyutchev":
        b += path(f"M{x-r-2} {y+14} C{x-r-10} {y-r-12} {x+r*.6} {y-r-16} {x+r*.75} {y-r*.62} C{x+4} {y-r*.9} {x-r*.3} {y-r*.5} {x-r*.3} {y-2} C{x-r*.45} {y+8} {x-r*.6} {y+18} {x-r-2} {y+14} Z", "#cfccc4")
        b += circ(x + r * .5, y - 5, 8.5, "none", 'stroke="#2a2420" stroke-width="2.4"') + line(x + r * .18, y - 6, x - r * .5, y - 2, "#2a2420", 2.4)
        b += path(f"M{x+r*.55} {y+13} q8 3 13 -1", "none", "#8a4a40", 2.6)
    if who == "doctor":
        b += path(f"M{x-r} {y-2} C{x-r} {y-r-11} {x+r*.7} {y-r-11} {x+r*.85} {y-r*.5} C{x} {y-r*.8} {x-r*.5} {y-r*.3} {x-r*.6} {y+r*.45} Z", "#4a3222")
        b += path(f"M{x-4} {y+12} C{x+4} {y+r+10} {x+r} {y+r+6} {x+r*.95} {y+11} C{x+r*.55} {y+18} {x+r*.25} {y+17} {x-4} {y+12} Z", "#4a3222")
    elif who == "stout":
        b += ell(x - 2, y + r * .72, r * .9, r * .42, "#c98a70") + ell(x + r * .55, y + 8, r * .42, r * .32, "#d08a72")
        b += path(f"M{x-r} {y-4} C{x-r} {y-r-6} {x+r*.3} {y-r-8} {x+r*.55} {y-r*.75} C{x-4} {y-r*.75} {x-r*.5} {y-r*.35} {x-r*.62} {y+r*.35} Z", "#6e5a48")
        b += path(f"M{x+r*.35} {y+12} C{x+r*.55} {y+4} {x+r*.9} {y+6} {x+r+8} {y+14}", "none", "#5a4434", 6)
    elif who == "turkin":
        b += path(f"M{x-r} {y} C{x-r} {y-r-13} {x+r*.7} {y-r-13} {x+r*.85} {y-r*.55} C{x} {y-r*.75} {x-r*.45} {y-r*.3} {x-r*.55} {y+r*.4} Z", "#1f1814")
        b += path(f"M{x-r*.35} {y-4} C{x-r*.45} {y+r*.9} {x+r*.1} {y+r*1.05} {x+r*.3} {y+r*.55} C{x-r*.05} {y+r*.45} {x} {y+8} {x-r*.1} {y-4} Z", "#1f1814")
        b += path(f"M{x+r*.45} {y+13} q10 -6 22 2", "none", "#1f1814", 5)
    if who == "poet":      # fair curls
        for a, c, k in ((-.8, -.45, .42), (-.55, -.85, .46), (-.05, -1.02, .48), (.5, -.85, .42), (-1, .05, .38), (-.95, .55, .32), (.82, -.6, .28)):
            b += circ(x + a * r, y + c * r, k * r, "#dcb45e")
    elif who == "miller":
        b += path(f"M{x-r} {y-2} C{x-r} {y-r-9} {x+r*.6} {y-r-9} {x+r*.7} {y-r*.6} C{x-4} {y-r*.7} {x-r*.45} {y-r*.3} {x-r*.55} {y+r*.4} Z", "#d8d5cc")
        b += path(f"M{x-r*.45} {y+8} C{x-6} {y+r+30} {x+r+10} {y+r+24} {x+r*.95} {y+10} C{x+r*.5} {y+19} {x} {y+16} {x-r*.45} {y+8} Z", "#e4e1d8")
    if hat == "cap":
        b += path(f"M{x-r-3} {y-r*.45} C{x-r} {y-r-22} {x+r*.8} {y-r-24} {x+r+1} {y-r*.55} L{x+r+18} {y-r*.38} L{x-r-3} {y-r*.45} Z", "#2f3138")
    elif hat == "hat":
        b += ell(x, y - r * .62, r + 18, 8, "#4a4238") + path(f"M{x-r+2} {y-r*.66} C{x-r+4} {y-r-30} {x+r-4} {y-r-30} {x+r-2} {y-r*.66} Z", "#4a4238")
    return b


BUILD = {"doctor": dict(sh=36, hip=28, leg=124, torso=108, belly=0), "stout": dict(sh=52, hip=54, leg=100, torso=112, belly=48),
         "turkin": dict(sh=46, hip=40, leg=108, torso=110, belly=24),
         "ivan": dict(sh=30, hip=26, leg=128, torso=112, belly=0), "burkin": dict(sh=40, hip=36, leg=104, torso=98, belly=22),
         "alyokhin": dict(sh=48, hip=40, leg=114, torso=118, belly=16), "nikolai": dict(sh=28, hip=24, leg=108, torso=104, belly=0),
         "fat": dict(sh=48, hip=50, leg=82, torso=110, belly=42), "peasant": dict(sh=36, hip=30, leg=100, torso=104, belly=4),
         "poet": dict(sh=32, hip=26, leg=126, torso=110, belly=0), "miller": dict(sh=48, hip=44, leg=108, torso=112, belly=30),
         "boy": dict(sh=24, hip=20, leg=72, torso=72, belly=0), "tyutchev": dict(sh=28, hip=24, leg=108, torso=104, belly=0)}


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

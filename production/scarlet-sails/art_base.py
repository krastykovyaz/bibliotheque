"""Drawing helpers, copied from production/ionych/art_base.py (the parts needed here)."""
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



#!/usr/bin/env python3
"""Drawing helpers (the same family as the other books of the shelf: flat shapes, lamplight, 1600x900), used by make_art.py."""
import math, os, random

W, H = 1600, 900
INK, DARK, GOLD, LAMP, RED, CREAM = "#0f0d16", "#1b1724", "#c79a4a", "#ffcf7a", "#8c2f2a", "#efe3c8"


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
        v = (f'<defs><radialGradient id="vig" cx=".5" cy=".48" r=".72"><stop offset=".55" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#05030a" stop-opacity=".55"/></radialGradient></defs>'
             f'<rect width="{w}" height="{h}" fill="url(#vig)"/>')
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}">{body}{v}</svg>'


# ------------------------------------------------------------------ outdoors
def sky(c1, c2, c3=None, h=H):
    d, u = grad([(0, c1, 1), (.62, c2, 1), (1, c3 or c2, 1)])
    return d + rect(0, 0, W, h, u)


def stars(seed, n=90, y1=420, o=.8):
    r = R(seed)
    return "".join(circ(r.uniform(0, W), r.uniform(0, y1), r.uniform(.8, 2.6), CREAM, op(f"{r.uniform(.25, o):.2f}")) for _ in range(n))


def moon(x, y, r=52): return glow(x, y, r * 4.5, "#dfe6ff", .45) + circ(x, y, r, "#f3ecd6") + circ(x - r*.3, y - r*.15, r*.18, "#ddd3b8", op(.7)) + circ(x + r*.25, y + r*.3, r*.12, "#ddd3b8", op(.7))


def hills(y, amp, col, seed):
    r = R(seed)
    pts = [(0, H)] + [(x, y + r.uniform(-amp, amp)) for x in range(0, W + 201, 200)] + [(W, H)]
    d = f"M0 {H} L0 {pts[1][1]:.0f} " + " ".join(f"Q{pts[i][0]+100:.0f} {pts[i][1] + r.uniform(-amp, amp):.0f} {pts[i+1][0]:.0f} {pts[i+1][1]:.0f}" for i in range(1, len(pts) - 2)) + f" L{W} {H} Z"
    return path(d, col)


def ground(y, c1, c2): return vgrad(0, y, W, H - y, c1, c2)


def window(x, y, w, h, lit=True, frame="#2a2030", glass=None):
    gl = glass or (LAMP if lit else "#2b3352")
    return ((glow(x + w/2, y + h/2, w * 1.7, LAMP, .45) if lit else "") + rect(x - 8, y - 8, w + 16, h + 16, frame) + rect(x, y, w, h, gl)
            + line(x + w/2, y, x + w/2, y + h, frame, max(3, w*.07)) + line(x, y + h*.4, x + w, y + h*.4, frame, max(3, w*.06)))


def house(x, y, s=1.0, wall="#33283a", roof="#1c1522", lit=(), mezz=True):
    """A two-storey merchant house with a small mezzanine; (x, y) is the bottom left corner; lit = numbers of lit windows (0-9, mezzanine 10)."""
    b = rect(0, -330, 620, 330, wall) + poly([(-30, -325), (90, -430), (530, -430), (650, -325)], roof)
    if mezz:
        b += rect(220, -520, 180, 100, wall) + poly([(195, -515), (310, -590), (425, -515)], roof) + window(275, -500, 70, 70, 10 in lit)
    b += rect(0, -175, 620, 12, roof) + rect(0, -28, 620, 28, "#241c2a")
    for i in range(5):
        b += window(50 + i * 116, -285, 56, 80, i in lit)
    for i in range(4):
        b += window(50 + i * 116, -135, 56, 80, i + 5 in lit)
    b += rect(520, -135, 62, 135, "#120d16", 4)
    return g(b, x, y, s)


def fence(y, h, x0=0, x1=W, col="#16111c", step=34):
    r = R(int(y + h))
    b = "".join(poly([(x, y), (x, y - h + r.uniform(-4, 4)), (x + step*.45, y - h - 14), (x + step*.9, y - h + r.uniform(-4, 4)), (x + step*.9, y)], col) for x in range(int(x0), int(x1), step))
    return b + rect(x0, y - h*.7, x1 - x0, 10, col) + rect(x0, y - h*.25, x1 - x0, 10, col)


def gate(x, y, s=1.0, col="#120e18"):
    b = rect(-150, -300, 26, 300, col) + rect(124, -300, 26, 300, col) + poly([(-185, -295), (0, -360), (185, -295)], col)
    b += rect(-124, -262, 122, 262, "#241b26") + rect(2, -262, 122, 262, "#241b26")
    for i in range(-110, 120, 30):
        b += line(i, -258, i, -4, col, 3)
    b += circ(-18, -125, 8, GOLD) + circ(18, -125, 8, GOLD)
    return g(b, x, y, s)


def barn(x, y, w=420, h=200, col="#2a2030", roof="#17111d"):
    return (rect(x, y - h, w, h, col) + poly([(x - 30, y - h + 6), (x + w/2, y - h - 130), (x + w + 30, y - h + 6)], roof)
            + rect(x + w/2 - 45, y - 130, 90, 130, "#0f0b14") + "".join(line(x + i, y - h + 8, x + i, y, roof, 2, op(.6)) for i in range(30, w, 42)))


def church(x, y, s=1.0, col="#211a30", lit=False, dome=GOLD):
    b = rect(-110, -190, 220, 190, col) + rect(-60, -270, 120, 80, col)
    onion = lambda cx, cy, k: g(path("M-30 0 C-52 -30 -22 -48 0 -80 C22 -48 52 -30 30 0 Z", dome) + line(0, -80, 0, -112, dome, 4) + line(-12, -100, 12, -100, dome, 4), cx, cy, k)
    b += onion(0, -268, 1.1) + rect(-105, -230, 40, 40, col) + rect(65, -230, 40, 40, col) + onion(-85, -228, .62) + onion(85, -228, .62)
    b += rect(140, -330, 66, 330, col) + poly([(136, -328), (173, -420), (210, -328)], col) + onion(173, -412, .45)
    for i in (-72, -14, 44):
        b += (glow(i + 14, -90, 70) if lit else "") + path(f"M{i} -50 v-70 q14 -22 28 0 v70 Z", LAMP if lit else "#4a4566")
    return g(b, x, y, s)


def tree(x, y, s=1.0, trunk="#1d141c", leaf="#1f3330", blossom=None, seed=1):
    r = R(seed)
    b = path("M-18 0 C-8 -80 -26 -130 -6 -190 L10 -190 C4 -120 22 -70 22 0 Z", trunk) + path("M-4 -150 Q-70 -200 -110 -210 M2 -170 Q60 -220 100 -225", "none", trunk, 12)
    clumps = [(0, -270, 100), (-100, -235, 80), (100, -245, 85), (-50, -320, 70), (60, -325, 72), (-160, -200, 50), (165, -205, 52)]
    b += "".join(circ(cx, cy, cr, leaf) for cx, cy, cr in clumps)
    if blossom:
        for cx, cy, cr in clumps:
            for _ in range(int(cr * .55)):
                a, d = r.uniform(0, 6.28), cr * math.sqrt(r.random()) * 1.02
                b += circ(cx + d * math.cos(a), cy + d * math.sin(a), r.uniform(4, 9), blossom, op(f"{r.uniform(.55, .95):.2f}"))
    return g(b, x, y, s)


def willow(x, y, s=1.0, col="#17141b", seed=3):
    r = R(seed)
    b = path("M-26 0 L-14 -190 L16 -190 L24 0 Z", col)
    for _ in range(26):
        x1, y1 = r.uniform(-120, 120), r.uniform(-340, -230)
        b += path(f"M0 -185 Q{x1*.45:.0f} {y1 + 30:.0f} {x1:.0f} {y1:.0f}", "none", col, r.choice((3, 4, 6)))
    return g(b, x, y, s)


def crow(x, y, s=1.0, col="#07060a"):
    return g(ell(0, 0, 26, 18, col) + circ(22, -14, 12, col) + poly([(30, -18), (50, -12), (30, -9)], col) + poly([(-20, -4), (-52, 10), (-18, 10)], col) + line(-4, 14, -4, 28, col, 4) + line(10, 14, 10, 28, col, 4), x, y, s)


def snow(seed, n=240, o=.8):
    r = R(seed)
    return "".join(circ(r.uniform(0, W), r.uniform(0, H), r.uniform(1.5, 5), "#eef0f6", op(f"{r.uniform(.25, o):.2f}")) for _ in range(n))


def sleet(seed, n=260):
    r = R(seed)
    out = ""
    for _ in range(n):
        x, y, k = r.uniform(0, W + 100), r.uniform(0, H), r.uniform(14, 34)
        out += line(x, y, x - k*.35, y + k, "#c9d0dd", 1.6, op(f"{r.uniform(.2, .55):.2f}"))
    return out + snow(seed + 1, 80, .7)


def waves(y, seed, c1="#2c3a4a", c2="#0d121c", crest="#9fb0c0", n=9):
    r = R(seed)
    out = vgrad(0, y, W, H - y, c1, c2)
    for k in range(n):
        yy = y + 14 + (H - y) * (k / n) ** 1.25
        amp, step = 6 + k * 6, 120 + k * 36
        d = f"M{-step + r.uniform(0, step):.0f} {yy:.0f} "
        for _ in range(int(W / step) + 3):
            d += f"q{step*.5:.0f} {-amp*2:.0f} {step:.0f} 0 "
        out += path(d, "none", crest, 1.5 + k*.7, op(f"{.18 + .025*k:.2f}")) + path(d + f"L{W+400} {H} L-400 {H} Z", c2, e=op(.18))
    return out


# ------------------------------------------------------------------ people (silhouettes; (x, y) = feet; at s=1 a grown person is about 300 tall)
def woman(x, y, s=1.0, col=INK, flip=1, kerchief=None, shawl=None):
    b = path("M-70 0 C-62 -80 -40 -130 -24 -170 L-34 -222 Q-30 -244 -10 -248 L12 -248 Q32 -242 34 -220 L24 -170 C44 -125 64 -70 78 0 Z", col)
    b += rect(-8, -262, 16, 20, col) + circ(0, -278, 27, col) + circ(-22, -270, 16, col)
    if shawl:
        b += path("M-34 -228 Q0 -250 34 -228 L46 -170 Q0 -140 -46 -170 Z", shawl)
    if kerchief:
        b += path("M-31 -272 Q-30 -312 4 -310 Q32 -306 30 -276 Q0 -296 -31 -272 Z", kerchief) + poly([(-26, -276), (-46, -240), (-20, -258)], kerchief)
    return g(b, x, y, s, flip)


def man(x, y, s=1.0, col=INK, flip=1, shirt=None, hat=False, beard=False):
    sh = shirt or col
    b = path("M-34 0 L-30 -120 L30 -120 L38 0 L12 0 L2 -90 L-8 0 Z", col) + rect(-38, -12, 34, 12, col, 4) + rect(8, -12, 36, 12, col, 4)
    b += path("M-40 -105 L-34 -230 Q-26 -250 0 -252 Q28 -250 36 -230 L42 -105 Z", sh) + rect(-40, -150, 80, 9, col)
    b += path("M-34 -225 Q-62 -180 -52 -118 L-36 -118 Q-40 -170 -24 -200 Z", sh) + path("M34 -225 Q62 -180 52 -118 L36 -118 Q40 -170 24 -200 Z", sh)
    b += circ(0, -278, 27, col)
    for a in range(-150, -20, 26):
        b += circ(27*math.cos(math.radians(a)), -280 + 27*math.sin(math.radians(a)), 11, col)
    if beard:
        b += path("M-18 -268 Q0 -215 18 -268 Z", col)
    if hat:
        b += rect(-30, -322, 60, 24, col, 6) + rect(-38, -302, 76, 9, col)
    return g(b, x, y, s, flip)


def child(x, y, s=1.0, col=INK, coat=None):
    b = path("M-36 0 L-28 -100 Q-22 -128 0 -130 Q22 -128 28 -100 L38 0 Z", coat or col) + circ(0, -152, 25, col) + circ(-12, -166, 13, col) + circ(12, -168, 13, col)
    return g(b, x, y, s)


def convoy(y, x0, n, s=.5, col="#100e15", seed=5, gap=70):
    r = R(seed)
    out = ""
    for i in range(n):
        x, k = x0 + i * gap + r.uniform(-12, 12), s * r.uniform(.9, 1.08)
        f = man(x, y + r.uniform(-6, 6), k, col, hat=r.random() < .7) if r.random() < .6 else woman(x, y + r.uniform(-6, 6), k, col, kerchief=col)
        out += f + ell(x - 20*k*2, y - 190*k, 30*k, 42*k, col)
    return out


# ------------------------------------------------------------------ indoors
def room(wall1="#3a2a30", wall2="#241a24", floor="#2b1d19", fy=660, stripes=True):
    out = vgrad(0, 0, W, fy, wall1, wall2)
    if stripes:
        out += "".join(rect(x, 0, 26, fy, "#ffffff", e=op(.025)) for x in range(40, W, 110))
    out += vgrad(0, fy, W, H - fy, floor, "#120c0e") + rect(0, fy - 10, W, 14, "#170f12")
    for i in range(-12, 13):
        out += line(800 + i * 90, fy, 800 + i * 230, H, "#0e090b", 3, op(.7))
    return out


def nightwin(x, y, w, h, moonxy=None, frost=False, view="", curtain=None, sk=("#1a2348", "#3a4572")):
    _ids[0] += 1
    c = f"c{_ids[0]}"
    out = rect(x - 22, y - 22, w + 44, h + 44, "#140e14") + f'<defs><clipPath id="{c}"><rect x="{x}" y="{y}" width="{w}" height="{h}"/></clipPath></defs><g clip-path="url(#{c})">'
    out += vgrad(x, y, w, h, *sk)
    if moonxy:
        out += moon(moonxy[0], moonxy[1], 30)
    out += view
    if frost:
        r = R(x + y)
        for _ in range(260):
            ex = r.choice((x + abs(r.gauss(0, w*.13)), x + w - abs(r.gauss(0, w*.13))))
            ey = r.uniform(y, y + h) if r.random() < .6 else y + h - abs(r.gauss(0, h*.14))
            k = r.uniform(6, 24)
            out += "".join(line(ex, ey, ex + k*math.cos(a), ey + k*math.sin(a), "#dbe6f5", 1.4, op(.4)) for a in (0, 1.05, 2.1, 3.14, 4.2, 5.24))
    out += "</g>" + line(x + w/2, y, x + w/2, y + h, "#140e14", 12) + line(x, y + h*.36, x + w, y + h*.36, "#140e14", 10) + rect(x - 40, y + h + 18, w + 80, 24, "#1b1216")
    if curtain:
        out += path(f"M{x-60} {y-50} L{x+70} {y-50} Q{x+60} {y+h*.5} {x-10} {y+h*.62} Q{x+30} {y+h*.8} {x+10} {y+h+60} L{x-70} {y+h+60} Z", curtain)
        out += path(f"M{x+w+60} {y-50} L{x+w-70} {y-50} Q{x+w-60} {y+h*.5} {x+w+10} {y+h*.62} Q{x+w-30} {y+h*.8} {x+w-10} {y+h+60} L{x+w+70} {y+h+60} Z", curtain)
    return out


def candle(x, y, s=1.0, lit=True, holder=GOLD):
    b = (glow(0, -150, 330, LAMP, .6) if lit else "") + ell(0, 0, 54, 13, holder) + rect(-9, -42, 18, 42, holder) + ell(0, -42, 26, 8, holder) + rect(-11, -130, 22, 88, CREAM, 3)
    if lit:
        b += path("M0 -178 C-18 -152 -10 -134 0 -134 C10 -134 18 -152 0 -178 Z", "#ffd98a") + ell(0, -145, 5, 9, "#fff3d0")
    else:
        b += line(0, -130, 0, -142, INK, 3) + path("M0 -146 c-18 -24 22 -38 2 -66 c-16 -22 12 -34 4 -56", "none", "#b9b3c4", 4, op(.5))
    return g(b, x, y, s)


def lampada(x, y, s=1.0):
    """The red icon lamp hanging on three chains."""
    b = glow(0, 6, 170, "#ff9a5a", .6) + line(-26, 0, 0, -90, GOLD, 2.5) + line(26, 0, 0, -90, GOLD, 2.5) + line(0, 0, 0, -140, GOLD, 2.5)
    b += path("M-30 0 Q-24 34 0 36 Q24 34 30 0 Z", "#a8332c") + rect(-32, -5, 64, 8, GOLD, 3) + circ(0, 42, 6, GOLD)
    b += path("M0 -34 C-9 -20 -5 -9 0 -9 C5 -9 9 -20 0 -34 Z", "#ffdf99")
    return g(b, x, y, s)


def icons(x, y, s=1.0):
    b = rect(-110, 0, 220, 12, "#1a1014")
    for i, (w, h) in enumerate(((60, 86), (84, 112), (60, 86))):
        xx = (-104, -42, 48)[i]
        b += rect(xx, -h, w, h, GOLD) + rect(xx + 7, -h + 7, w - 14, h - 14, "#4a2a1e") + circ(xx + w/2, -h*.62, w*.17, "#d9a86a") + path(f"M{xx+w*.22} {-h*.14} Q{xx+w/2} {-h*.68} {xx+w*.78} {-h*.14} Z", "#7a2a28")
    return g(b + lampada(0, 90, .8), x, y, s)


def table(x, y, w=560, cloth="#5d2b2c"):
    return (ell(x, y, w/2, 34, "#3a251c") + path(f"M{x-w/2} {y} Q{x-w/2-14} {y+110} {x-w/2-6} {y+170} L{x+w/2+6} {y+170} Q{x+w/2+14} {y+110} {x+w/2} {y} Q{x} {y+50} {x-w/2} {y} Z", cloth)
            + path(f"M{x-w/2-6} {y+150} L{x+w/2+6} {y+150}", "none", GOLD, 4, op(.5)) + rect(x - w*.4, y + 170, 22, 90, "#1c1210") + rect(x + w*.4 - 22, y + 170, 22, 90, "#1c1210"))


def samovar(x, y, s=1.0, steam=True):
    d, u = grad([(0, "#6a4320", 1), (.35, "#f0c46a", 1), (.6, "#b57c34", 1), (1, "#4e3019", 1)], 0, 0, 1, 0)
    b = d + rect(-55, -22, 110, 22, u, 4) + rect(-28, -48, 56, 30, u)
    b += path("M-62 -48 C-100 -100 -92 -190 -68 -215 L68 -215 C92 -190 100 -100 62 -48 Z", u) + ell(0, -215, 70, 14, u)
    b += rect(-34, -252, 68, 38, u, 8) + ell(0, -252, 34, 9, "#f0c46a") + path("M-76 -180 q-46 0 -40 48 M76 -180 q46 0 40 48", "none", u if False else "#b57c34", 13)
    b += path("M0 -92 L0 -74 M-14 -92 L14 -92", "none", "#f0c46a", 10) + rect(-11, -76, 22, 20, "#b57c34", 4) + rect(-32, -285, 64, 22, "#8a5b2a", 6)
    if steam:
        b += path("M-4 -298 c-30 -34 30 -56 4 -96 c-24 -36 18 -52 10 -82", "none", "#efe9f2", 7, op(.28))
    return g(b, x, y, s)


def cup(x, y, s=1.0, col="#e9e0d0"):
    return g(ell(0, 0, 52, 12, col) + path("M-30 -4 Q-30 -52 -2 -52 L2 -52 Q30 -52 30 -4 Z", col) + path("M-30 -52 L30 -52", "none", col, 8) + path("M30 -42 q24 2 4 28", "none", col, 6) + ell(0, -52, 28, 6, "#7a3b1c"), x, y, s)


def bed(x, y, s=1.0, quilt="#6d2f33", sheet="#d9d0c0"):
    """(x, y) = floor at the left foot."""
    b = rect(0, -330, 34, 330, "#2c1b14", 8) + rect(606, -230, 34, 230, "#2c1b14", 8) + circ(17, -338, 20, GOLD) + circ(623, -238, 18, GOLD)
    b += rect(20, -140, 600, 80, "#2c1b14") + path("M30 -140 Q40 -205 140 -200 L600 -196 Q625 -170 610 -135 Z", sheet)
    b += path("M60 -200 Q40 -280 130 -272 Q215 -280 205 -205 Q130 -190 60 -200 Z", "#efe8da") + path("M80 -255 Q75 -312 142 -305 Q205 -308 196 -252 Q140 -238 80 -255 Z", "#e2d9c8")
    b += path("M215 -208 Q420 -232 612 -192 L622 -92 Q420 -72 220 -100 Q205 -150 215 -208 Z", quilt)
    for i in range(260, 600, 70):
        b += path(f"M{i} -205 L{i+34} -95 M{i+40} -204 L{i-4} -95", "none", GOLD, 2, op(.35))
    return g(b, x, y, s)


def door(x, y, w=230, h=520, col="#22161a", ajar=False):
    out = rect(x - 18, y - h - 18, w + 36, h + 18, "#140d10")
    if ajar:
        out += glow(x + w*.8, y - h*.5, w*1.4, LAMP, .55) + rect(x, y - h, w, h, "#e8b66a") + poly([(x, y - h), (x + w*.62, y - h + 40), (x + w*.62, y - 30), (x, y)], col)
        out += circ(x + w*.52, y - h*.46, 9, GOLD) + poly([(x + w*.62, y), (x + w, y), (x + w + 260, H), (x + w*.4, H)], "#ffcf7a", op(.18))
    else:
        out += rect(x, y - h, w, h, col) + "".join(rect(x + 28, y - h + 30 + i * (h/2 - 16), w - 56, h/2 - 66, "none", 4, 'stroke="#140d10" stroke-width="8"') for i in range(2))
        out += circ(x + w - 28, y - h*.48, 11, GOLD)
    return out


def chair(x, y, s=1.0, col="#2c1b14"):
    return g(rect(-60, -130, 120, 18, col) + rect(-58, -130, 14, 130, col) + rect(44, -130, 14, 130, col) + rect(-58, -300, 14, 170, col) + rect(44, -300, 14, 170, col)
             + path("M-52 -290 Q0 -325 52 -290 L52 -262 Q0 -295 -52 -262 Z", col) + rect(-8, -280, 16, 150, col), x, y, s)


def stove(x, y, s=1.0, fire=False):
    b = rect(0, -520, 250, 520, "#8f8a86") + rect(-14, -540, 278, 28, "#716c6a") + rect(-14, -30, 278, 30, "#5c5756")
    for i in range(5):
        for j in range(3):
            b += rect(14 + j * 78, -500 + i * 90, 66, 76, "#a6a19b", 6) + circ(47 + j * 78, -462 + i * 90, 14, "#4f6a80", op(.8))
    b += rect(75, -130, 100, 80, "#17100f", 30)
    if fire:
        b += glow(125, -88, 130, "#ff9a4a", .8) + path("M98 -52 q10 -60 26 -30 q10 -34 28 30 Z", "#ffb35a")
    return g(b, x, y, s)


def beamlight(x, y, w, h, spread=240, o=.14): return poly([(x, y), (x + w, y), (x + w + spread, H), (x + spread*.35, H)], "#cfd8ff", op(o))



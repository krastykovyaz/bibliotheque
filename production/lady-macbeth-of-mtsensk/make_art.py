#!/usr/bin/env python3
"""The illustrations of Lady Macbeth of the Mtsensk District: art/*.svg (1600x900) and the two covers (3000x3000).
Restrained night-and-lamplight pictures of places, things and silhouettes. The violence of the story is never shown.
Run in this folder, then render.py."""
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


# ------------------------------------------------------------------ the pictures
P = {}
def pic(name):
    def deco(f):
        P[name] = f
        return f
    return deco


@pic("01_house")
def _():
    return (sky("#171c3a", "#4b3f63", "#a96b53") + stars(1, 60, 300) + moon(1330, 150, 44) + hills(600, 26, "#241d35", 2) + church(240, 612, .55, "#2a2240")
            + ground(690, "#241a26", "#100c14") + house(470, 720, 1.0, lit=(10,)) + barn(1190, 720, 340, 190) + fence(790, 170, 0, 640) + fence(790, 170, 960, W) + gate(800, 800, .82)
            + path("M1090 800 l0 -50 l45 -35 l45 35 l0 50 Z", "#0b0810") + path("M1135 790 q60 30 120 4", "none", "#8a8090", 4))


@pic("02_window_day")
def _():
    view = fence(560, 170, 500, 1110, "#7a5a44", 40) + church(980, 420, .35, "#a08a8a") + tree(620, 470, .55, "#5a4434", "#7f9a6a")
    return (room("#8a6a55", "#6d4f46", "#5a3a2a") + nightwin(540, 120, 520, 430, view=view, curtain="#7a2e30", sk=("#aecbe0", "#efe0c0")) + beamlight(560, 560, 480, 100, 200, .16)
            + chair(1170, 790, 1.05) + woman(1150, 790, 1.1, "#1d1319", -1) + rect(170, 520, 220, 270, "#3a241c", 8) + rect(200, 560, 160, 12, GOLD, e=op(.7)) + lampada(280, 250, 1.1))


@pic("03_rooms")
def _():
    out = room("#4a3a3e", "#2e222a", "#33211c", 640, True)
    for k, (x, w, h) in enumerate(((560, 480, 560), (650, 300, 400), (715, 170, 270))):
        out += rect(x - 20, 640 - h - 20 + k*10, w + 40, h + 20, "#160f13") + vgrad(x, 640 - h + k*10, w, h - k*10, ["#2c2230", "#3e3040", "#caa06a"][k], ["#1a1420", "#2a1f2a", "#7a5636"][k])
    return out + window(775, 440, 50, 90, False, "#2a1a14", "#e9d9b0") + icons(250, 250, 1.1) + stove(1240, 700, 1.0) + poly([(715, 640), (885, 640), (1100, H), (520, H)], "#e8b66a", op(.12)) + chair(440, 780, .9)


@pic("04_dam")
def _():
    mill = (rect(1050, 330, 360, 290, "#2e2530") + poly([(1020, 335), (1230, 200), (1440, 335)], "#1a141e") + window(1120, 390, 60, 70, False) + window(1260, 390, 60, 70, False)
            + circ(1030, 560, 130, "none", 'stroke="#1c141a" stroke-width="22"') + "".join(line(1030, 560, 1030 + 150*math.cos(a/6*3.14159), 560 + 150*math.sin(a/6*3.14159), "#1c141a", 12) for a in range(12)))
    logs = "".join(g(rect(-110, -16, 220, 32, "#3a2a22", 14) + ell(110, 0, 10, 16, "#8a6a4a"), x, y, 1, 1, f'transform-origin="0 0"') for x, y in ((180, 520), (240, 555), (150, 590), (330, 590), (780, 540), (860, 590)))
    foam = "".join(ell(R(i).uniform(430, 720), R(i + 99).uniform(580, 820), R(i + 5).uniform(8, 46), R(i + 7).uniform(4, 14), "#e8eef2", op(.5)) for i in range(60))
    return (sky("#5b6a80", "#a9b0b4", "#c9bfa8") + hills(470, 34, "#4a5546", 4) + hills(520, 24, "#39422f", 5) + waves(570, 6, "#5a7080", "#222e3a", "#dfe8ee") + mill + logs
            + path("M450 520 C520 560 520 640 420 900 L760 900 C700 700 640 560 690 520 Z", "#a9bcc6", e=op(.55)) + foam + tree(90, 600, .9, leaf="#30402c") + willow(1520, 680, .9))


@pic("05_garden_lattice")
def _():
    out = sky("#9cc3d6", "#e6ecd6", "#f4e7b8") + hills(640, 30, "#6e8a4e", 7) + tree(360, 780, 1.35, leaf="#587a45", blossom="#fff4ee", seed=3) + tree(1180, 790, 1.5, leaf="#4e7040", blossom="#fbe3e6", seed=5) + tree(790, 740, .9, leaf="#6a8a50", seed=6)
    for x, y, s in ((690, 260, 1), (930, 190, .8), (560, 400, .7), (1010, 380, .65)):
        out += g(ell(0, 0, 24, 15, "#4a3a30") + circ(20, -10, 10, "#4a3a30") + path("M-4 -4 q-20 -40 -44 -20", "none", "#4a3a30", 9) + poly([(28, -12), (42, -9), (28, -6)], GOLD), x, y, s)
    out += ground(780, "#4f6a38", "#26361f")
    bars = "".join(line(x, 0, x + 560, H, "#1f4a38", 13) + line(x + 560, 0, x, H, "#1f4a38", 13) for x in range(-560, W + 200, 190))
    return out + g(bars, e=op(.88)) + rect(0, 0, W, 34, "#163428") + rect(0, 860, W, 40, "#163428") + rect(0, 0, 70, H, "#163428") + rect(1530, 0, 70, H, "#163428")


def yard_base(c=("#7fa6c4", "#e8d9b4"), g1="#a98a62", g2="#5a4430"):
    return sky(c[0], c[1], c[1]) + ground(640, g1, g2) + barn(40, 660, 470, 270, "#6d4f3a", "#3c2a24") + barn(1080, 660, 480, 250, "#755540", "#42302a") + fence(660, 190, 500, 1090, "#5e4636", 36)


def sacks(x, y, n=4, col="#b39a70"):
    r = R(x)
    return "".join(g(path("M-48 0 C-66 -50 -46 -100 -20 -112 L-28 -132 L28 -130 L18 -112 C48 -98 66 -48 48 0 Z", col) + path("M-22 -112 L20 -112", "none", "#5a4430", 6), x + i * 78 + r.uniform(-8, 8), y + r.uniform(-8, 14), r.uniform(.85, 1.05)) for i in range(n))


@pic("06_yard_scales")
def _():
    scales = (rect(760, 190, 30, 600, "#3a2618") + rect(700, 780, 150, 24, "#2a1a10") + line(520, 250, 1030, 210, "#2a1c14", 22) + circ(775, 230, 18, GOLD)
              + line(560, 248, 490, 560, "#4a3524", 5) + line(560, 248, 640, 560, "#4a3524", 5) + path("M470 545 L660 545 L632 680 L498 680 Z", "#6a4a30") + rect(468, 570, 195, 12, "#33241a") + rect(488, 640, 156, 12, "#33241a")
              + line(990, 215, 930, 640, "#4a3524", 5) + line(990, 215, 1050, 640, "#4a3524", 5) + rect(900, 640, 180, 20, "#33241a") + "".join(rect(920 + i*50, 600 - (i % 2)*0, 40, 40, "#2b2b30", 8) + rect(932 + i*50, 590, 16, 14, "#2b2b30") for i in range(3)))
    return yard_base() + scales + sacks(120, 790, 4) + sacks(1250, 780, 3) + man(390, 800, 1.1, "#2a1a14", 1, "#a1342c") + woman(1150, 800, 1.0, "#2a1a14", -1, shawl="#6a3a50")


@pic("06b_gallery")
def _():
    posts = "".join(rect(x, 280, 28, 400, "#3a2618") + path(f"M{x-40} 300 Q{x+14} 360 {x+68} 300", "none", "#3a2618", 12) for x in range(90, 1560, 280))
    rail = rect(0, 540, W, 16, "#33210f") + "".join(rect(x, 548, 10, 90, "#33210f") for x in range(0, W, 44))
    return (yard_base(("#8fb0c6", "#f0dcae")) + rect(0, 170, W, 120, "#5a3e2c") + poly([(-40, 190), (200, 70), (1400, 70), (1640, 190)], "#372722") + posts + rail + rect(0, 640, W, 30, "#4a3122")
            + woman(720, 800, 1.25, "#241620", 1, shawl="#35506a") + woman(930, 805, 1.15, "#2c1a18", 1, kerchief="#a1342c", shawl="#7a6040") + sacks(1330, 800, 3) + sacks(90, 810, 2))


def town(y=700, col="#2b2440", lit=True, seed=9):
    r = R(seed)
    out = ""
    for x in range(0, W, 130):
        h, w = r.uniform(70, 160), r.uniform(100, 140)
        out += rect(x, y - h, w, h, col) + poly([(x - 10, y - h), (x + w/2, y - h - r.uniform(40, 70)), (x + w + 10, y - h)], "#1b1630")
        if lit and r.random() < .55:
            out += window(x + w*.3, y - h*.7, 24, 30)
    return out


@pic("07_dusk_town")
def _():
    return (sky("#4a4a74", "#b8a0a8", "#e8c9a8") + stars(11, 30, 220, .6) + church(420, 590, .95) + church(1180, 570, .7) + town(660, "#4a3c5a", False, 3) + town(760, "#30263e", True, 9)
            + ground(760, "#251c2c", "#120e18") + fence(860, 110, 0, W) + path("M0 700 Q500 650 900 700 T1600 690", "none", "#f3e6e0", 60, op(.12)))


@pic("08_bedroom_evening")
def _():
    view = town(560, "#2f2a48", True, 21)
    return (room("#4a2f38", "#2c1c28") + nightwin(980, 130, 400, 420, view=view, curtain="#5d2228", sk=("#2a2c55", "#a57a78")) + bed(40, 770, .95) + candle(790, 545, .9) + rect(720, 545, 140, 18, "#2c1b14") + rect(735, 560, 16, 200, "#2c1b14") + rect(828, 560, 16, 200, "#2c1b14")
            + woman(1170, 800, 1.35, "#170e16", -1) + man(600, 815, 1.38, "#170e12", 1, "#7e2824"))


def pocketwatch(x, y, s=1.0):
    b = circ(0, 0, 104, "#c9ccd6") + circ(0, 0, 92, "#8e93a2") + circ(0, 0, 82, "#f1ecdd") + rect(-14, -128, 28, 28, "#c9ccd6", 6) + circ(0, -140, 18, "none", 'stroke="#c9ccd6" stroke-width="8"')
    b += "".join(line(70*math.sin(a*math.pi/6), -70*math.cos(a*math.pi/6), 80*math.sin(a*math.pi/6), -80*math.cos(a*math.pi/6), INK, 5) for a in range(12))
    b += line(0, 0, 36, -34, INK, 8) + line(0, 0, -8, -66, INK, 5) + circ(0, 0, 7, RED)
    return g(b, x, y, s)


def beadcord(x0, y0, x1, y1):
    return "".join(circ(x0 + (x1 - x0)*t + 40*math.sin(t*math.pi), y0 + (y1 - y0)*t, 8, ("#3a6a8a", "#c79a4a", "#8c2f2a")[i % 3]) for i, t in enumerate([k/26 for k in range(27)]))


@pic("09_watch")
def _():
    board = path("M280 900 L280 420 Q800 190 1320 420 L1320 900 Z", "#35201a") + path("M340 900 L340 450 Q800 260 1260 450 L1260 900 Z", "#43281f")
    pillows = path("M220 900 Q200 660 470 700 Q760 660 760 900 Z", "#d9d1c2") + path("M830 900 Q820 680 1120 706 Q1420 670 1390 900 Z", "#cfc6b6")
    return room("#38242e", "#211620", fy=900) + glow(500, 300, 640, LAMP, .4) + board + circ(800, 178, 12, GOLD) + beadcord(800, 178, 800, 400) + pocketwatch(800, 540, 1.25) + pillows


@pic("10_nights_cellar")
def _():
    bottle = g(path("M-46 0 L-46 -170 Q-44 -210 -16 -226 L-16 -300 L16 -300 L16 -226 Q44 -210 46 -170 L46 0 Z", "#2f4a38") + rect(-20, -318, 40, 22, "#7a5030") + rect(-34, -140, 68, 60, "#d9cfb8") , 600, 620)
    glass = lambda x: g(path("M-34 -130 Q-34 -70 0 -66 Q34 -70 34 -130 Z", "#8c2430", e=op(.9)) + path("M-38 -170 L-34 -130 Q-30 -68 0 -66 Q30 -68 34 -130 L38 -170", "none", "#d8d4e8", 4) + line(0, -66, 0, -8, "#d8d4e8", 7) + ell(0, -6, 34, 8, "#d8d4e8"), x, 640)
    plate = ell(1010, 625, 150, 36, "#d9cfc0") + "".join(g(rect(-22, -18, 44, 34, c, 12), x, y) for x, y, c in ((950, 610, "#c76a52"), (1000, 595, "#e0b060"), (1052, 612, "#a85a7a"), (1010, 628, "#e6d2a0"), (975, 585, "#b8503a")))
    return room("#3c2430", "#1e1420", fy=860) + nightwin(1180, 90, 280, 330, moonxy=(1250, 170), curtain="#4a1c24") + table(800, 660, 980) + candle(380, 640, 1.3) + bottle + glass(740) + glass(850) + plate


@pic("11_post_night")
def _():
    posts = rect(970, 330, 30, 500, "#3e2a20") + rect(560, 330, 30, 500, "#33221a")
    gallery = rect(440, 330, 900, 22, "#3a2418") + "".join(rect(x, 268, 9, 66, "#2c1b12") for x in range(450, 1340, 40)) + rect(440, 262, 900, 12, "#3a2418")
    climber = g(path("M-26 -70 Q-34 -150 6 -160 Q42 -150 34 -76 Z", "#a1342c") + circ(6, -186, 24, "#150d10") + circ(-12, -200, 11, "#150d10") + circ(14, -208, 11, "#150d10") + path("M-18 -76 Q-40 -20 6 -4 M26 -76 Q40 -30 0 24", "none", "#1a1016", 22) + path("M20 -140 L-16 -190", "none", "#a1342c", 18), 985, 600, 1.15)
    return (sky("#0f1431", "#2a2d55") + stars(13, 90) + moon(250, 170, 46) + rect(520, 0, 860, 330, "#2a2030") + window(870, 90, 130, 170, True) + gallery + posts + climber + ground(790, "#1d1622", "#0c0910")
            + barn(40, 800, 330, 190) + window(1230, 130, 70, 100, False))


@pic("12_storeroom")
def _():
    r = R(31)
    stones = "".join(rect(x + (y // 90 % 2)*70, y, 134, 80, "#4a4448", 14, op(f"{r.uniform(.4, .95):.2f}")) for y in range(0, 700, 90) for x in range(-140, W, 144))
    irondoor = (path("M590 750 L590 300 Q800 130 1010 300 L1010 750 Z", "#16121a") + path("M615 750 L615 315 Q800 175 985 315 L985 750 Z", "#2c2a34") + "".join(rect(615, y, 370, 24, "#1b1a22") for y in (380, 540, 690))
                + "".join(circ(x, y, 7, "#6a6874") for y in (392, 552, 702) for x in range(640, 980, 56)) + path("M868 470 q0 -44 32 -44 q32 0 32 44", "none", "#8a8894", 14) + rect(852, 468, 96, 82, "#6a5a40", 14) + circ(900, 500, 10, INK) + rect(896, 500, 8, 24, INK))
    jug = g(path("M-60 0 C-96 -50 -84 -130 -34 -150 L-30 -200 L34 -200 L32 -150 C84 -130 96 -50 60 0 Z", "#9a5a38") + path("M34 -190 q70 10 30 76", "none", "#9a5a38", 18), 1230, 800)
    return rect(0, 0, W, H, "#2a262c") + stones + ground(740, "#241d1e", "#0e0a0c") + irondoor + jug + glow(340, 330, 520, LAMP, .35) + candle(300, 760, 1.0) + rect(230, 760, 150, 140, "#1e1612")


def mushroom(x, y, s=1.0, cap="#8a5a30"):
    return g(path("M-18 0 Q-24 -46 -12 -60 L14 -60 Q26 -44 20 0 Z", "#e6d8bc") + path("M-52 -54 Q-46 -106 2 -108 Q50 -106 56 -54 Q0 -40 -52 -54 Z", cap), x, y, s)


@pic("13_mushrooms")
def _():
    bowl = (ell(780, 560, 250, 60, "#c9b89a") + "".join(mushroom(x, y, s, c) for x, y, s, c in ((660, 565, 1.1, "#8a5a30"), (760, 545, 1.35, "#a06a34"), (870, 560, 1.15, "#7a4a28"), (720, 590, .9, "#b07a3a"), (835, 592, 1.0, "#8e5c2e")))
            + path("M530 560 Q560 730 780 735 Q1000 730 1030 560 Q780 650 530 560 Z", "#a23c30") + path("M570 630 Q780 710 990 630", "none", GOLD, 10) )
    spoon = g(ell(0, 0, 46, 22, "#b98a50") + rect(36, -8, 190, 16, "#b98a50", 8), 1090, 690)
    return room("#33222a", "#18101a", fy=900) + nightwin(110, 90, 270, 320, moonxy=(300, 160)) + table(800, 700, 1200, "#d8cdb8") + bowl + spoon + candle(1280, 690, 1.25)


def grave(x, y, s=1.0, col="#1b1722"):
    return g(rect(-9, -190, 18, 190, col) + rect(-46, -150, 92, 16, col) + rect(-24, -178, 48, 11, col) + line(-34, -76, 34, -52, col, 13) + path("M-62 -178 L0 -226 L62 -178", "none", col, 10) + ell(0, 4, 86, 20, col), x, y, s)


@pic("14_graveyard")
def _():
    return (sky("#6a7ea0", "#c8c4c0", "#e6d3b0") + hills(590, 26, "#5f6e50", 15) + church(1190, 610, .95, "#3a3448") + hills(690, 24, "#45522f", 16) + ground(760, "#3a4628", "#1c2416")
            + tree(170, 760, 1.15, leaf="#4c6238", blossom="#f4efe6", seed=8) + grave(470, 790, 1.15) + grave(720, 740, .8) + grave(930, 800, .95) + grave(1450, 780, .85) + crow(468, 525, 1.0))


@pic("15_noon_shutters")
def _():
    shutters = rect(940, 110, 480, 470, "#140c0c") + "".join(rect(x, 130, 222, 430, "#4a2e1e") for x in (954, 1184)) + "".join(rect(x + 14, y, 194, 12, "#2c1a10") for x in (954, 1184) for y in (180, 330, 480))
    slits = glow(1180, 340, 420, "#ffd27a", .4) + rect(1174, 130, 12, 430, "#ffe6ac") + circ(1066, 255, 16, "#ffe6ac") + circ(1296, 255, 16, "#ffe6ac")
    beams = poly([(1174, 140), (1186, 140), (820, H), (650, H)], "#ffd98a", op(.22)) + poly([(1058, 250), (1076, 260), (420, 900), (340, 880)], "#ffd98a", op(.15))
    flies = "".join(ell(x, y, 8, 5, INK) + ell(x - 5, y - 6, 8, 3, "#cfc8d8", op(.7)) for x, y in ((820, 300), (700, 220), (900, 430)))
    return room("#6a3c2c", "#46281f") + shutters + slits + bed(90, 790, 1.2) + beams + flies


def carpet(x, y, rx=420, ry=80):
    return ell(x, y, rx, ry, "#7a2830") + ell(x, y, rx*.84, ry*.78, "none", f'stroke="{GOLD}" stroke-width="7" stroke-dasharray="26 18"') + ell(x, y, rx*.5, ry*.45, "#3a3450")


def petals(seed, n=110, x0=0, x1=W, y0=0, y1=H, col="#fdeef0"):
    r = R(seed)
    return "".join(f'<ellipse cx="{x:.0f}" cy="{y:.0f}" rx="{r.uniform(5, 11):.0f}" ry="{r.uniform(3, 6):.0f}" fill="{col}" opacity="{r.uniform(.4, .9):.2f}" transform="rotate({r.uniform(0, 180):.0f} {x:.0f} {y:.0f})"/>'
                   for x, y in [(r.uniform(x0, x1), r.uniform(y0, y1)) for _ in range(n)])


@pic("16_samovar")
def _():
    return (sky("#5a5486", "#d49a8a", "#f2cf94") + hills(620, 24, "#4c5a44", 17) + fence(650, 100, 0, W, "#3a3040") + ground(640, "#47552f", "#1d2616") + tree(1010, 700, 1.75, leaf="#2f4a34", blossom="#fdeef0", seed=12)
            + carpet(780, 780, 500, 92) + samovar(880, 765, 1.0) + cup(700, 785, 1.0) + cup(1060, 800, .9) + woman(520, 800, 1.0, "#2a1a24", 1, shawl="#8a5a60") + petals(18, 80, 500, 1500, 300, 840))


def night_garden(seed=19, mx=300, my=170):
    return sky("#0c1230", "#27305c", "#3a3f66") + stars(seed, 120) + moon(mx, my, 58) + hills(640, 20, "#151c33", seed + 1) + fence(668, 90, 0, W, "#0e1122") + ground(660, "#1a2a2e", "#081014")


@pic("17_appletree_night")
def _():
    return (night_garden() + tree(900, 740, 2.0, "#0e0a12", "#162c30", "#dfe3f4", 21) + carpet(850, 800, 430, 70)
            + g(path("M-90 0 Q-100 -60 -40 -90 L-26 -150 Q0 -170 26 -150 L30 -80 Q90 -50 130 0 Z", "#0b0910") + circ(2, -186, 28, "#0b0910") + circ(-18, -176, 17, "#0b0910"), 780, 805, 1.15)
            + g(path("M-70 0 L-20 -30 L-34 -140 Q-4 -165 30 -142 L44 -40 L110 -14 L100 0 Z", "#0b0910") + circ(-2, -184, 28, "#0b0910") + "".join(circ(x, y, 11, "#0b0910") for x, y in ((-24, -196), (-6, -212), (16, -208))) + path("M30 -40 Q60 -100 100 -20", "none", "#0b0910", 24), 940, 805, 1.15)
            + petals(22, 70, 450, 1350, 380, 860, "#e6e9fa"))


@pic("18_nightingale")
def _():
    salt = "".join(path(f"M{x} 660 L{x} 520 L{x+80} 450 L{x+150} 500 L{x+190} 470 L{x+260} 540 L{x+260} 660 Z", "#0a0b16") for x in (1060, 1300))
    bird = g(ell(0, 0, 52, 34, "#6a5648") + circ(42, -28, 24, "#6a5648") + poly([(60, -34), (96, -46), (62, -20)], GOLD) + poly([(-40, -6), (-120, 14), (-38, 20)], "#4c3c34") + circ(48, -32, 5, "#fff") + path("M-10 -8 Q20 -24 30 8 Q0 20 -10 -8 Z", "#8a7262") + line(-6, 30, -10, 52, GOLD, 5) + line(20, 30, 22, 52, GOLD, 5), 520, 520, 1.35)
    branch = path("M-20 640 Q300 600 700 586 Q820 580 900 540 M420 605 Q520 660 640 660", "none", "#0d0a12", 24)
    notes = "".join(path(f"M{x} {y} q30 -26 60 -4", "none", CREAM, 4, op(o)) for x, y, o in ((650, 430, .7), (700, 390, .5), (760, 355, .35)))
    return night_garden(23, 1000, 190) + salt + branch + bird + notes + petals(24, 60, 40, 760, 520, 720, "#e6e9fa") + "".join(circ(x, y, 24, "#162c30") for x, y in ((120, 610), (180, 640), (820, 560), (880, 530), (640, 668)))


def tuft(x, y, s, col):
    return g("".join(path(f"M{i*9} 0 Q{i*12} -60 {i*22} -{110 - abs(i)*12}", "none", col, 5) for i in range(-3, 4)), x, y, s)


@pic("18b_grass")
def _():
    r = R(25)
    out = night_garden(26, 800, 140)
    for k in range(260):
        x, y = r.uniform(0, W), r.uniform(670, 920)
        out += tuft(x, y, r.uniform(.6, 1.5) * (y - 500) / 300, r.choice(("#1e3a36", "#27463c", "#152a2c")))
    for _ in range(90):
        x, y = r.uniform(150, 1450), r.uniform(560, 860)
        out += glow(x, y, r.uniform(12, 34), "#ffe9a8", r.uniform(.4, .9))
    return out + tree(60, 700, 1.5, "#0e0a12", "#12242a", "#cfd4ee", 27) + tree(1540, 700, 1.4, "#0e0a12", "#12242a", "#cfd4ee", 28)


@pic("18c_blossom")
def _():
    r = R(29)
    def flower(x, y, s):
        return g("".join(ell(0, -22, 15, 23, "#f6edf2", f'transform="rotate({a})"') for a in range(0, 360, 72)) + circ(0, 0, 10, "#f0c46a"), x, y, s)
    out = sky("#0b1028", "#2a3260") + stars(30, 130, 900) + glow(820, 380, 620, "#dfe6ff", .35) + moon(820, 380, 150)
    out += path("M-30 120 Q300 180 620 150 Q700 140 780 90 M320 175 Q420 280 560 300 M1630 700 Q1300 640 1040 720 Q960 745 900 820 M1300 660 Q1220 540 1120 510 M1630 130 Q1420 170 1290 280", "none", "#120c14", 28)
    for cx, cy, n in ((620, 150, 12), (560, 300, 8), (240, 160, 9), (1040, 720, 12), (1120, 510, 10), (1300, 280, 9), (1450, 650, 9), (80, 140, 7)):
        for _ in range(n):
            out += flower(cx + r.uniform(-90, 90), cy + r.uniform(-60, 60), r.uniform(.8, 1.5))
    return out + petals(31, 90)


@pic("18d_yard_night")
def _():
    return (sky("#0d1230", "#2f3560") + stars(32, 100) + moon(1280, 150, 40) + barn(40, 720, 400, 260, "#1d1828", "#100c18") + house(520, 720, .9, "#241d30", "#15101e", lit=(10,)) + barn(1170, 720, 380, 220, "#1d1828", "#100c18")
            + ground(720, "#1b1524", "#0a080f") + tree(1120, 760, .8, leaf="#14252a", blossom="#cfd4ee", seed=33) + man(300, 830, .9, "#0a0710", 1, "#4a1a1c"))


@pic("19_barns_moon")
def _():
    def cat(x, y, s, flip=1):
        return g(path("M-60 0 Q-70 -46 -20 -52 Q10 -86 20 -90 L26 -112 L40 -90 L54 -110 L58 -78 Q64 -50 36 -42 L40 0 L24 0 L16 -22 L-30 -20 L-36 0 Z", "#05040a") + path("M-56 -20 Q-110 -40 -90 -100", "none", "#05040a", 12) + circ(34, -72, 3.5, LAMP) + circ(49, -71, 3.5, LAMP), x, y, s, flip)
    return (sky("#1a2250", "#59577e", "#b98a7a") + stars(34, 60, 300) + moon(870, 370, 80) + barn(-60, 820, 700, 330, "#241b2c", "#100b16") + barn(760, 840, 800, 300, "#2a2032", "#140e1a")
            + cat(290, 360, 1.3) + cat(450, 400, 1.1, -1) + "".join(rect(1480 - i*16, 520 + i*52, 110, 16, "#4a3426") for i in range(6)) + ground(830, "#171020", "#09060d"))


def greycat(x, y, s=1.0):
    col, d = "#8d8c98", "#6e6d7a"
    b = path("M-230 0 C-270 -130 -150 -210 -20 -190 C80 -180 130 -120 140 0 Z", col) + path("M-210 -20 C-330 -10 -330 -120 -270 -140", "none", d, 44)
    b += circ(110, -170, 104, col) + poly([(30, -230), (36, -330), (104, -268)], col) + poly([(130, -268), (200, -330), (192, -224)], col) + poly([(46, -250), (50, -302), (86, -266)], "#b98a92") + poly([(148, -266), (184, -300), (180, -244)], "#b98a92")
    for ex in (74, 150):
        b += glow(ex, -184, 46, "#ffcf5a", .7) + ell(ex, -184, 21, 18, "#ffcf5a") + ell(ex, -184, 5, 16, INK)
    b += ell(110, -128, 54, 34, "#a9a8b2") + poly([(99, -148), (121, -148), (110, -134)], "#7a4a52")
    b += "".join(path(f"M{110+sx*30} {-132+dy} Q{110+sx*110} {-150+dy*2} {110+sx*175} {-120+dy*3}", "none", "#e8e4ec", 3) for sx in (-1, 1) for dy in (-6, 6, 16))
    b += "".join(path(f"M{x} -190 q14 34 0 70", "none", d, 13) for x in (-150, -95, -40))
    return g(b, x, y, s)


@pic("20_cat")
def _():
    return (room("#232038", "#14122a", "#171420", 760) + nightwin(1150, 80, 300, 350, moonxy=(1300, 190)) + beamlight(1150, 430, 300, 100, -700, .1)
            + rect(130, 320, 60, 500, "#241712", 12) + path("M120 900 L130 690 Q500 600 900 660 Q1250 700 1480 650 L1500 900 Z", "#5a2a36") + path("M180 700 Q300 560 520 640 Q420 700 180 700 Z", "#cfc8ba")
            + greycat(860, 700, 1.15) + lampada(380, 200, 1.0))


@pic("21_gate_night")
def _():
    dog = g(path("M-60 0 L-52 -60 Q-20 -80 30 -70 L46 -110 L58 -96 L74 -112 L78 -80 Q100 -74 96 -62 L60 -56 L52 0 L38 0 L30 -36 L-28 -36 L-38 0 Z", "#07050b") + path("M-54 -56 q-36 -10 -26 -50", "none", "#07050b", 11), 1130, 800, 1.2)
    return (sky("#0b0f2a", "#252a50") + stars(35, 140) + moon(280, 150, 48) + house(990, 640, .55, "#191425", "#0e0a16") + fence(740, 330, 0, 560, "#14101c", 44) + fence(740, 330, 1040, W, "#14101c", 44) + gate(800, 745, 1.5)
            + ground(740, "#201a2a", "#09070e") + dog + path("M690 745 L520 900 L1080 900 L910 745 Z", "#cfd8ff", e=op(.07)))


def coat_on_peg(x, y, col="#1d2430"):
    return circ(x, y - 12, 10, GOLD) + path(f"M{x} {y} L{x-80} {y+50} L{x-106} {y+300} L{x-66} {y+306} L{x-62} {y+130} L{x-74} {y+390} L{x+74} {y+390} L{x+62} {y+130} L{x+66} {y+306} L{x+106} {y+300} L{x+80} {y+50} Z", col) + line(x, y + 40, x, y + 380, "#0e121a", 5) + "".join(circ(x + 16, y + 90 + i*60, 7, GOLD) for i in range(4))


@pic("22_candle_room")
def _():
    washstand = (rect(1080, 590, 240, 20, "#2c1b14") + rect(1095, 605, 18, 200, "#2c1b14") + rect(1287, 605, 18, 200, "#2c1b14") + path("M1100 545 Q1200 640 1300 545 Z", "#b9895a")
                 + g(path("M-36 0 C-56 -40 -50 -90 -22 -106 L-26 -150 L36 -150 L22 -106 C50 -90 56 -40 36 0 Z", "#d9d2c6"), 1370, 800) + rect(1130, 390, 150, 10, "#2c1b14") + path("M1140 395 L1270 395 L1262 520 L1148 520 Z", "#e6ddcc") + rect(1148, 490, 114, 14, RED))
    return room("#4a3030", "#291a22") + coat_on_peg(330, 190) + rect(620, 590, 270, 22, "#2c1b14") + rect(640, 610, 18, 195, "#2c1b14") + rect(852, 610, 18, 195, "#2c1b14") + candle(755, 590, 1.25) + washstand + nightwin(660, 90, 200, 240, moonxy=(720, 150))


@pic("23_silver_watch")
def _():
    return (room("#4a2c34", "#281a24", fy=860) + beadcord(1300, 90, 1300, 250) + circ(1300, 90, 11, GOLD) + pocketwatch(1300, 370, .85) + glow(560, 380, 560, LAMP, .35)
            + table(760, 690, 1000) + samovar(620, 680, 1.35) + cup(930, 700, 1.4) + cup(1150, 690, 1.2) + path("M1000 735 L1120 760", "none", "#c9ccd6", 9)
            + path("M300 730 q50 -30 110 0 q60 30 120 4", "none", "#35506a", 20) + candle(300, 680, .9))


def keyhole_key(x, y):
    return rect(x - 26, y - 44, 52, 88, GOLD, 10) + circ(x, y - 8, 9, INK) + rect(x - 4, y - 8, 8, 30, INK) + line(x, y, x + 62, y + 10, "#b9bcc8", 11) + circ(x + 82, y + 13, 22, "none", 'stroke="#b9bcc8" stroke-width="10"')


@pic("23b_door")
def _():
    shadow = g(woman(0, 0, 1.0, "#000"), 1190, 860, 2.0, 1, op(.38))
    return room("#4c3036", "#2a1a22") + door(560, 800, 380, 660, "#2c1c20") + keyhole_key(880, 500) + candle(300, 640, 1.1) + rect(220, 640, 170, 18, "#2c1b14") + rect(240, 655, 18, 150, "#2c1b14") + rect(352, 655, 18, 150, "#2c1b14") + shadow


@pic("24_open_window")
def _():
    sashes = poly([(520, 110), (370, 60), (370, 640), (520, 580)], "#241a20") + poly([(1080, 110), (1230, 60), (1230, 640), (1080, 580)], "#241a20") + "".join(poly([(a, b), (c, d), (c, d + 12), (a, b + 12)], "#140e14") for a, b, c, d in ((520, 290, 370, 275), (1080, 290, 1230, 275)))
    curtain = path("M520 90 C640 200 700 190 900 300 C1010 360 1150 330 1240 430 C1100 420 1040 470 900 430 C760 390 660 440 560 330 Z", "#e6ddd0", e=op(.82))
    view = town(580, "#141a36", True, 44) + tree(640, 640, .8, leaf="#12202c", blossom="#cfd4ee", seed=45)
    return room("#2b2238", "#171226", "#1c1418") + nightwin(520, 110, 560, 470, moonxy=(970, 200), view=view, sk=("#131a40", "#4a5488")) + sashes + curtain + beamlight(540, 600, 520, 100, 140, .14) + chair(1330, 830)


@pic("25_candlestick")
def _():
    return (room("#241c30", "#100c18", "#241818", 620) + nightwin(1120, 70, 300, 340, moonxy=(1200, 160)) + beamlight(1120, 400, 300, 100, -520, .15) + table(720, 690, 760, "#3a2a34")
            + candle(720, 690, 2.2, False, "#9a7a40"))


@pic("26_cellar_hatch")
def _():
    r = R(46)
    stones = "".join(rect(x + (y // 90 % 2)*70, y, 134, 80, "#37323a", 14, op(f"{r.uniform(.35, .85):.2f}")) for y in range(0, 560, 90) for x in range(-140, W, 144))
    hatch = (poly([(600, 640), (1000, 640), (1100, 830), (500, 830)], "#050306") + poly([(600, 640), (1000, 640), (970, 400), (630, 400)], "#4a3020") + "".join(line(630 + i*68, 402, 600 + i*80, 638, "#2c1c12", 5) for i in range(1, 5))
             + rect(650, 470, 300, 20, "#241a16") + circ(800, 440, 24, "none", 'stroke="#7a7884" stroke-width="9"') + "".join(line(640 + i*22, 690 + i*40, 960 - i*22, 690 + i*40, "#1b1214", 10) for i in range(3)))
    lantern = glow(1240, 660, 480, LAMP, .55) + rect(1195, 640, 90, 130, "#f4c870", 8) + rect(1183, 620, 114, 26, "#1c1418") + rect(1183, 766, 114, 24, "#1c1418") + line(1240, 640, 1240, 766, "#1c1418", 7) + path("M1205 620 q35 -60 70 0", "none", "#1c1418", 8)
    spade = line(300, 330, 380, 800, "#5a3e28", 18) + path("M352 780 L416 768 L430 860 Q395 900 365 870 Z", "#6a6874") + line(230, 380, 250, 800, "#4a4854", 14) + path("M230 380 q4 -30 34 -30", "none", "#4a4854", 14)
    return rect(0, 0, W, H, "#201c22") + stones + ground(560, "#2a2020", "#100b0c") + hatch + lantern + spade


@pic("27_dawn_lattice")
def _():
    view = glow(800, 600, 500, "#ffd9a0", .7) + hills(520, 12, "#6a5470", 47) + tree(520, 640, .85, "#3a2a34", "#5a6a5a", "#ffe6e0", 48) + tree(1060, 650, .8, "#3a2a34", "#5a6a5a", "#ffe0d8", 49) + "".join(line(x, 440, x, 640, "#2f5a44", 13) for x in range(520, 1100, 52)) + rect(480, 470, 640, 14, "#2f5a44")
    return room("#4a3450", "#2c1e34") + nightwin(520, 100, 560, 500, view=view, curtain="#5d2a3a", sk=("#8a82b4", "#f6bea0")) + beamlight(540, 620, 520, 100, 220, .12) + samovar(270, 700, .8, False) + rect(170, 700, 210, 18, "#2c1b14") + rect(190, 715, 16, 110, "#2c1b14") + rect(345, 715, 16, 110, "#2c1b14")


@pic("28_gate_bench")
def _():
    sit = lambda x, shirt: g(path("M-30 -80 L-34 -180 Q0 -204 34 -180 L30 -80 Z", shirt) + path("M-20 -84 L40 -80 L44 0 L62 0 M-26 -84 L10 -72 L8 0 L26 0", "none", INK, 24) + circ(0, -228, 27, INK) + rect(-30, -270, 60, 22, INK, 6) + rect(-36, -252, 74, 8, INK), x, 800, 1.1)
    return (sky("#4a4a78", "#c88a78", "#eab98a") + church(1300, 540, .6, "#4a3a54") + fence(740, 340, 0, 420, "#2a1e26", 42) + fence(740, 340, 740, W, "#2a1e26", 42) + gate(580, 745, 1.35) + ground(740, "#4a342e", "#1c1214")
            + rect(850, 700, 520, 26, "#3a2418") + rect(880, 720, 22, 80, "#2a1a10") + rect(1320, 720, 22, 80, "#2a1a10") + sit(940, "#6a3a2c") + sit(1100, "#a1342c") + sit(1270, "#35505a"))


def cart(x, y, s=1.0, col="#1c1418"):
    wheel = lambda cx: circ(cx, -60, 60, "none", f'stroke="{col}" stroke-width="12"') + "".join(line(cx, -60, cx + 58*math.cos(a*math.pi/5), -60 + 58*math.sin(a*math.pi/5), col, 6) for a in range(10))
    return g(path("M-170 -140 L150 -140 L120 -80 L-140 -80 Z", col) + wheel(-110) + wheel(95) + line(150, -120, 330, -70, col, 11), x, y, s)


@pic("29_cart_monastery")
def _():
    mon = (rect(980, 380, 460, 90, "#d8cfc0") + "".join(rect(x, 362, 26, 22, "#d8cfc0") for x in range(980, 1440, 52)) + church(1180, 385, .72, "#cfc4b8") )
    return (sky("#7890b0", "#d6cec2", "#e8d6b4") + hills(500, 20, "#6a7458", 50) + path("M880 600 Q1000 420 1220 440 Q1420 450 1600 520 L1600 620 Z", "#55603c") + mon + waves(600, 51, "#7e96a8", "#3a4e62", "#eef4f8", 6)
            + path("M0 900 L0 640 Q300 600 520 660 Q760 740 1000 900 Z", "#6a5238") + path("M80 900 Q300 720 420 660", "none", "#a88c60", 60, op(.6)) + cart(300, 790, 1.15) + man(720, 730, .55, "#1c1418", 1, hat=True) + ell(742, 650, 18, 22, "#1c1418") + willow(80, 700, .9, "#3a3024"))


@pic("30_samovar_night")
def _():
    w = path("M-70 -60 L-40 -210 Q0 -245 40 -210 L64 -60 Z", INK) + circ(6, -265, 36, INK) + circ(-24, -255, 22, INK) + path("M30 -170 Q90 -120 150 -110", "none", INK, 26)
    m = path("M-60 -60 L-48 -218 Q0 -248 48 -218 L60 -60 Z", "#4a1c1c") + circ(0, -270, 36, INK) + "".join(circ(x, y, 15, INK) for x, y in ((-28, -286), (-8, -304), (20, -300), (34, -280))) + path("M-30 -170 Q-90 -130 -130 -130", "none", "#4a1c1c", 28)
    return (room("#3a2234", "#1e1222", fy=860) + nightwin(660, 80, 280, 300, moonxy=(880, 150), curtain="#42182a") + g(chair(0, 0), 370, 860, 1.3) + g(chair(0, 0), 1230, 860, 1.3) + g(w, 390, 780, 1.35) + g(m, 1220, 780, 1.35)
            + table(800, 700, 760) + glow(800, 520, 520, LAMP, .35) + samovar(800, 690, 1.15) + cup(610, 710, 1.1) + cup(990, 710, 1.1))


@pic("31_frost_yard")
def _():
    ice = "".join(ell(x, y, rx, rx*.22, "#cfe0ee", op(.75)) + path(f"M{x-rx*.5} {y} L{x} {y-8} L{x+rx*.2} {y+9} L{x+rx*.6} {y-3}", "none", "#6a86a0", 3) for x, y, rx in ((820, 810, 120), (1060, 855, 90), (520, 862, 70)))
    return (sky("#8a96b0", "#d4d4dc", "#e8dcd4") + barn(30, 640, 420, 230, "#5a4a50", "#30262e") + house(930, 640, .8, "#4e4250", "#2c2430", lit=(2,)) + fence(660, 160, 450, 940, "#41343c")
            + ground(640, "#a8a6b0", "#5c5660") + willow(430, 700, .85, "#3a2e36") + ice + child(790, 800, 1.15, "#201620", "#6a5a58") + line(822, 710, 880, 808, "#3a2418", 7) + woman(1330, 790, .8, "#2a1e28", -1, kerchief="#6a2a30") + snow(52, 60, .8))


def boybed(x, y):
    return (rect(x - 330, y - 300, 30, 300, "#2c1b14", 8) + rect(x + 320, y - 200, 30, 200, "#2c1b14", 8) + rect(x - 310, y - 120, 640, 60, "#2c1b14")
            + path(f"M{x-300} {y-120} Q{x-280} {y-165} {x-180} {y-160} L{x+320} {y-155} L{x+320} {y-110} Z", "#dcd4c6") + path(f"M{x-300} {y-165} Q{x-330} {y-255} {x-230} {y-240} Q{x-160} {y-235} {x-175} {y-165} Z", "#efe8dc")
            + path(f"M{x-40} {y-170} Q{x+160} {y-195} {x+330} {y-150} L{x+335} {y-75} Q{x+150} {y-55} {x-50} {y-85} Z", "#3e5a74"))


@pic("32_boy_book")
def _():
    boy = child(620, 640, 1.25, "#22161a", "#8a7a70") + g(poly([(0, 0), (70, -22), (140, 0), (140, 14), (70, -6), (0, 14)], CREAM) + poly([(0, 14), (70, -6), (140, 14), (140, 22), (70, 4), (0, 22)], "#7a2a28"), 610, 575)
    return (room("#4a3a44", "#281e2c") + nightwin(1090, 110, 330, 390, moonxy=(1330, 190), frost=True) + icons(240, 220, 1.0) + boybed(640, 780) + boy + chair(1050, 810, 1.05) + candle(920, 560, .8) + rect(855, 560, 130, 16, "#2c1b14") + rect(912, 575, 16, 215, "#2c1b14"))


@pic("33_empty_rooms_night")
def _():
    return (room("#33283e", "#181224", "#22181c") + door(1000, 660, 220, 480, "#20161e") + nightwin(330, 150, 260, 350, frost=True) + rect(310, 130, 145, 392, "#2e1c16") + rect(466, 130, 145, 392, "#2e1c16") + rect(454, 150, 12, 350, "#7a86b0", e=op(.5))
            + lampada(790, 280, 1.35) + g(woman(0, 0, 1.0, "#000"), 1390, 830, 2.2, -1, op(.45)) + chair(180, 800, .95))


@pic("34_door_lamp")
def _():
    return room("#241c30", "#100c1a", "#1a1214") + door(620, 800, 360, 660, "#1c1218", True) + g(path("M-30 0 L-18 -420 Q0 -470 22 -420 L40 0 Z", "#000"), 905, 800, 1, 1, op(.28)) + lampada(300, 300, .9)


@pic("35_candle")
def _():
    book = g(rect(-130, -34, 260, 34, "#6a2420", 6) + rect(-122, -28, 250, 20, CREAM) + rect(-134, -44, 268, 14, "#6a2420", 6) + line(40, -30, 56, 30, RED, 8), 640, 650)
    return (room("#221c34", "#0e0b18", "#161014") + nightwin(980, 80, 420, 440, moonxy=(1300, 180), frost=True) + rect(390, 650, 660, 28, "#2c1b14") + rect(430, 675, 22, 160, "#2c1b14") + rect(990, 675, 22, 160, "#2c1b14")
            + book + candle(880, 650, 1.35, False) + lampada(270, 260, 1.2))


@pic("36_crowd_fence")
def _():
    r = R(53)
    heads = ""
    for i in range(30):
        x = r.uniform(0, W)
        heads += man(x, r.uniform(860, 980), r.uniform(.75, 1.05), "#08060c", r.choice((1, -1)), hat=r.random() < .7) if r.random() < .65 else woman(x, r.uniform(870, 970), r.uniform(.8, 1.0), "#0c0910", kerchief="#0c0910")
    climbers = "".join(circ(x, y, 24, "#08060c") + path(f"M{x-34} {y+80} Q{x} {y} {x+34} {y+80} Z", "#08060c") + line(x - 22, y + 44, x - 66, y + 66, "#08060c", 14) for x, y in ((240, 400), (400, 380), (1180, 390), (1350, 415)))
    lanterns = "".join(glow(x, y, 150, "#ffab4a", .75) + rect(x - 12, y - 16, 24, 32, "#ffd98a", 5) + line(x, y + 16, x, y + 150, "#08060c", 8) for x, y in ((330, 600), (900, 560), (1420, 610)))
    return sky("#10122c", "#34304e") + stars(54, 60) + house(490, 620, .95, "#241c2c", "#130e1a", lit=(0, 1, 2, 3, 4, 6, 10)) + climbers + fence(640, 190, 0, W, "#120d18", 40) + ground(640, "#2c2430", "#100c14") + lanterns + heads + snow(55, 120, .7)


@pic("37_church_vigil")
def _():
    r = R(56)
    people = "".join(man(x, r.uniform(800, 850), r.uniform(.45, .6), "#100c18", hat=True) if i % 2 else woman(x, r.uniform(800, 850), r.uniform(.45, .6), "#100c18", kerchief="#100c18") for i, x in enumerate(range(260, 1340, 58)))
    return sky("#0e1638", "#3a3e6e", "#5a5478") + stars(57, 100) + church(760, 760, 1.5, "#1e1a34", True) + town(780, "#17142a", True, 58) .replace("", "") if False else (
        sky("#0e1638", "#3a3e6e", "#5a5478") + stars(57, 100) + town(740, "#1b1830", True, 58) + church(760, 780, 1.55, "#262040", True) + ground(780, "#b4b6cc", "#5a5c78") + people + snow(59, 200, .9))


@pic("38_shutter_light")
def _():
    wall = rect(0, 0, W, H, "#1e1826") + "".join(rect(0, y, W, 6, "#120e18") for y in range(40, 900, 74))
    shutters = rect(540, 160, 520, 480, "#0d0910") + rect(560, 182, 230, 436, "#3c2a22") + rect(812, 182, 228, 436, "#3c2a22") + "".join(rect(x, y, 200, 14, "#251812") for x in (575, 826) for y in (230, 400, 560))
    slit = glow(801, 400, 480, LAMP, .6) + rect(790, 182, 22, 436, "#ffe0a0")
    men = man(620, 1000, 1.4, "#08060c", 1, hat=True) + man(985, 1000, 1.4, "#08060c", -1, hat=True) + man(760, 770, 1.25, "#0b0810", 1, hat=True) + man(240, 960, 1.15, "#0b0810", hat=True, beard=True) + man(1360, 950, 1.1, "#0b0810", -1, hat=True)
    return wall + shutters + slit + men + snow(60, 150, .7)


@pic("39_cold_house")
def _():
    out = room("#5a6076", "#3a3e54", "#3c3440") + stove(160, 740, 1.05) + door(650, 760, 300, 600, "#2a2230", True).replace("#e8b66a", "#c9d4e8").replace("#ffcf7a", "#dfe8ff")
    drift = path("M640 760 Q800 700 960 760 L1120 830 Q860 790 560 830 Z", "#e8ecf6", e=op(.85))
    c = candle(1180, 600, .85) + candle(1340, 600, .85) + rect(1100, 600, 320, 18, "#2c1b14") + rect(1125, 615, 18, 180, "#2c1b14") + rect(1375, 615, 18, 180, "#2c1b14")
    r = R(61)
    return out + drift + c + "".join(circ(r.uniform(600, 1100), r.uniform(200, 840), r.uniform(2, 5), "#fff", op(.8)) for _ in range(90))


def bars(x, y, w, h, lit=False):
    return ((glow(x + w/2, y + h/2, w*1.6) if lit else "") + path(f"M{x} {y+h} L{x} {y+30} Q{x+w/2} {y-30} {x+w} {y+30} L{x+w} {y+h} Z", LAMP if lit else "#0a0a12")
            + "".join(line(x + w*i/4, y, x + w*i/4, y + h, "#2a2a36", 8) for i in range(1, 4)) + line(x, y + h*.5, x + w, y + h*.5, "#2a2a36", 8))


@pic("40_prison")
def _():
    walls = rect(150, 260, 1300, 480, "#4a4854") + rect(130, 235, 1340, 34, "#34323e") + "".join(rect(x, 190, 120, 550, "#403e4a") + poly([(x - 14, 195), (x + 60, 100), (x + 134, 195)], "#24222c") for x in (90, 1390))
    wins = "".join(bars(x, 350, 80, 110, x == 970) for x in range(290, 1320, 170)) + "".join(bars(x, 540, 80, 100) for x in range(290, 1320, 170))
    box = rect(240, 600, 90, 200, "#2a2024") + "".join(rect(240, y, 90, 24, "#d9d4cc") for y in range(610, 800, 56)) + poly([(225, 602), (285, 550), (345, 602)], "#1c1418")
    return sky("#6a7490", "#b8bccc", "#d4ccd0") + walls + wins + ground(740, "#d4d8e4", "#7a7e96") + box + man(410, 805, .8, "#1c1a24", 1, hat=True) + line(445, 560, 445, 800, "#1c1a24", 8) + snow(62, 200, .9)


@pic("41_gates_road")
def _():
    gatehouse = (rect(0, 180, 430, 520, "#4e4a52") + rect(-20, 150, 470, 40, "#322e38") + path("M130 700 L130 430 Q230 330 330 430 L330 700 Z", "#121016") + bars(60, 250, 80, 90) + bars(300, 250, 80, 90)
                 + poly([(330, 430), (400, 400), (400, 730), (330, 700)], "#2c2026"))
    return (sky("#8a9ab8", "#d8d4cc", "#f0e2c0") + glow(1250, 240, 300, "#fff3cc", .8) + circ(1250, 240, 52, "#fff3cc") + hills(580, 20, "#7a7468", 63) + ground(610, "#8a7a64", "#40362c")
            + path("M180 700 Q700 700 1000 640 Q1150 610 1230 590 L1300 590 Q1180 660 1100 720 Q800 900 600 900 L100 900 Z", "#5a4a3a") + gatehouse + convoy(760, 480, 7, .72, seed=64, gap=95) + convoy(660, 1100, 5, .34, "#2c2630", 65, 48) + willow(1480, 720, .9, "#3c3430"))


@pic("42_corridor_lamp")
def _():
    out = rect(0, 0, W, H, "#171016")
    out += poly([(0, 0), (560, 250), (560, 620), (0, 900)], "#2c2024") + poly([(W, 0), (1040, 250), (1040, 620), (W, 900)], "#2c2024") + rect(560, 250, 480, 370, "#241a1e") + poly([(0, 900), (560, 620), (1040, 620), (W, 900)], "#2a1e1a") + poly([(0, 0), (560, 250), (1040, 250), (W, 0)], "#120c10")
    for t in range(1, 7):
        out += line(0, t*128, 560, 250 + t*53, "#170f12", 4) + line(W, t*128, 1040, 250 + t*53, "#170f12", 4)
    out += poly([(150, 230), (330, 306), (330, 750), (150, 838)], "#140c0e") + poly([(1450, 230), (1270, 306), (1270, 750), (1450, 838)], "#140c0e") + rect(220, 400, 60, 50, "#b9873f", e=op(.8))
    lamp = glow(800, 520, 430, "#ffb35a", .75) + rect(770, 545, 60, 18, "#6a4a30") + path("M800 495 c-16 22 -9 44 0 44 c9 0 16 -22 0 -44 Z", "#ffe0a0") + rect(792, 560, 16, 70, "#3a2a20")
    return out + lamp + man(930, 700, .95, "#0a0709", -1, hat=True) + line(972, 440, 962, 700, "#0a0709", 8)


def kerchief_cloth(x, y, col, stripe, rot):
    return g(path("M-170 30 Q-120 -70 -10 -60 Q90 -90 160 -20 Q200 30 150 60 Q60 40 0 80 Q-90 100 -170 30 Z", col) + path("M-140 36 Q-70 -30 20 -30 Q90 -50 140 0", "none", stripe, 9) + path("M-120 56 Q-50 0 40 8 Q100 -8 150 24", "none", stripe, 5)
             + path("M150 50 Q220 90 260 70 M140 62 Q180 130 230 140", "none", col, 20), x, y, 1, 1, f'transform="rotate({rot})"') if False else f'<g transform="translate({x} {y}) rotate({rot})">' + (
        path("M-170 30 Q-120 -70 -10 -60 Q90 -90 160 -20 Q200 30 150 60 Q60 40 0 80 Q-90 100 -170 30 Z", col) + path("M-140 36 Q-70 -30 20 -30 Q90 -50 140 0", "none", stripe, 9) + path("M-120 56 Q-50 0 40 8 Q100 -8 150 24", "none", stripe, 5)
        + path("M150 50 Q220 90 260 70 M140 62 Q180 130 230 140", "none", col, 20)) + "</g>"


def planks(y0=0):
    r = R(66)
    return "".join(vgrad(0, y, W, 112, r.choice(("#5a3e2a", "#533826", "#60432e")), "#3c281c") + line(0, y, W, y, "#1c120c", 7) + "".join(ell(r.uniform(0, W), y + r.uniform(30, 90), r.uniform(14, 30), 8, "#2e1e14", op(.8)) for _ in range(2)) for y in range(y0, H, 112))


@pic("43_two_scarves")
def _():
    return planks() + glow(500, 200, 800, LAMP, .35) + kerchief_cloth(540, 470, "#8c2f2a", GOLD, -14) + kerchief_cloth(1070, 500, "#c9d2d8", "#3a5a8a", 22)


def logstation(x, y):
    out = "".join(rect(x, y - 220 + i*44, 640, 40, "#3a2a22", 18) + circ(x, y - 200 + i*44, 20, "#5a4030") + circ(x + 640, y - 200 + i*44, 20, "#5a4030") for i in range(5))
    return out + poly([(x - 60, y - 215), (x + 120, y - 340), (x + 520, y - 340), (x + 700, y - 215)], "#1e161a") + "".join(window(x + 90 + i*170, y - 160, 60, 60, i != 1) for i in range(3)) + rect(x + 560, y - 150, 60, 150, "#140e10")


@pic("44_halting_station")
def _():
    return (sky("#1e2450", "#6a5a7a", "#c88a6a") + stars(67, 50, 260) + hills(600, 20, "#2c2638", 68) + ground(640, "#4a3c34", "#17120f") + logstation(480, 720) + fence(720, 200, 0, 420, "#1a1214", 38) + fence(720, 200, 1180, W, "#1a1214", 38)
            + path("M700 900 Q900 780 1080 725 L1140 725 Q1100 800 1100 900 Z", "#6a584a", e=op(.7)) + man(1240, 800, .8, "#0e0a0c", -1, hat=True) + line(1205, 560, 1215, 800, "#0e0a0c", 8) + willow(180, 840, 1.1))


@pic("45_road_willows")
def _():
    return (sky("#8a96a8", "#c4c4c0", "#d8ccb0") + hills(520, 18, "#7c7a66", 69) + ground(540, "#7a6c50", "#332a20") + path("M760 545 L830 545 Q900 700 1260 900 L330 900 Q700 700 760 545 Z", "#4e3e2e")
            + "".join(willow(x, y, s, "#2a2420", i) for i, (x, y, s) in enumerate(((700, 575, .22), (900, 580, .25), (600, 625, .42), (1010, 635, .45), (350, 740, .85), (1300, 760, .9), (30, 900, 1.5))))
            + convoy(640, 700, 6, .2, seed=70, gap=36) + convoy(745, 640, 4, .45, seed=71, gap=85) + crow(1330, 440, .9))


@pic("45b_corridor")
def _():
    boots = lambda x: g(path("M-40 -150 L0 -150 L6 -34 L56 -24 L58 0 L-40 0 Z", "#0e0a0a") + ell(56, -4, 6, 4, "#fff", op(.4)), x, 820)
    mouse = g(ell(0, 0, 44, 24, "#6a6068") + circ(38, -12, 15, "#6a6068") + circ(34, -28, 9, "#8a6a72") + path("M-42 6 q-60 20 -90 -6", "none", "#8a6a72", 5) + circ(46, -15, 3, INK), 1100, 830) + path("M1150 826 q60 -40 130 -50", "none", CREAM, 8) + path("M1190 806 l-4 -22 M1220 792 l-2 -24 M1250 782 l2 -22", "none", CREAM, 5)
    return room("#2c2028", "#150f16", "#2a1e18", 680) + stove(160, 720, 1.0, True) + door(660, 680, 220, 470, "#241812") + nightwin(1150, 150, 220, 220, moonxy=(1300, 210)) + bars(1150, 150, 220, 220).replace("#0a0a12", "none") + boots(520) + boots(600) + mouse


@pic("46_blue_stockings")
def _():
    def stocking(x, y, rot):
        shape = "M-60 -300 L60 -300 L50 -80 Q44 20 90 60 L170 110 Q200 160 150 180 Q90 196 20 150 Q-56 90 -52 -20 Z"
        knit = "".join(path(f"M{-56} {yy} Q0 {yy+14} 54 {yy}", "none", "#5a82b0", 4, op(.6)) for yy in range(-250, 30, 26))
        clock = path("M-16 -90 L-4 40 Q4 74 40 100 M-34 -40 L-16 -90 L2 -40", "none", "#e0473a", 11) + circ(-16, -108, 9, "#f0c46a")
        return f'<g transform="translate({x} {y}) rotate({rot})">' + path(shape, "#2c5488") + knit + rect(-62, -322, 124, 38, "#223f68", 8) + clock + "</g>"
    return planks() + glow(800, 380, 700, LAMP, .4) + stocking(650, 480, -12) + stocking(930, 500, 10)


@pic("47_sleet_gate")
def _():
    gatehouse = (rect(0, 220, 420, 470, "#3a3840") + rect(-20, 190, 460, 40, "#24222a") + path("M110 690 L110 440 Q220 330 330 440 L330 690 Z", "#0c0b10") + bars(60, 270, 80, 90) + bars(300, 270, 80, 90))
    return (sky("#4a5060", "#8a8e98", "#9a9896") + hills(590, 16, "#4c4c4c", 72) + ground(620, "#55504c", "#1c1a1a") + "".join(ell(x, y, rx, rx*.14, "#a0a8b4", op(.35)) for x, y, rx in ((500, 760, 130), (950, 850, 190), (1300, 720, 100)))
            + gatehouse + convoy(750, 470, 10, .66, "#111018", 73, 92) + woman(1420, 830, 1.0, "#0c0a10", -1, kerchief="#3a3a48") + sleet(74))


@pic("48_drum_column")
def _():
    drum = g(rect(-130, -200, 260, 190, "#7a2a28") + ell(0, -10, 130, 36, "#5a1e1e") + ell(0, -200, 130, 36, "#d9cdb4") + "".join(line(-130 + i*52, -196, -104 + i*52, -4, "#d9cdb4", 6) + line(-104 + i*52, -4, -78 + i*52, -196, "#d9cdb4", 6) for i in range(5))
             + rect(-134, -204, 268, 18, GOLD) + rect(-134, -22, 268, 18, GOLD) + line(-170, -330, 20, -214, "#4a3020", 14) + line(170, -330, -30, -214, "#4a3020", 14) + circ(24, -212, 14, "#4a3020") + circ(-34, -212, 14, "#4a3020"), 330, 840)
    return (sky("#555c6c", "#989aa0", "#a8a29c") + hills(540, 16, "#55534c", 75) + ground(570, "#4e4842", "#191716") + path("M760 575 L860 575 Q1200 700 1600 780 L1600 900 L700 900 Q820 700 760 575 Z", "#332c28")
            + convoy(620, 760, 9, .26, "#26242c", 76, 34) + convoy(720, 640, 8, .55, "#121016", 77, 105) + drum + sleet(78, 130))


@pic("49_black_mud")
def _():
    ruts = "".join(path(f"M{800+d*.1} 560 Q{800+d*.6} 700 {800+d} 900", "none", "#6a6a74", w, op(.45)) for d, w in ((-520, 22), (-240, 16), (180, 18), (520, 24)))
    return (sky("#454b5a", "#7c7f88", "#8c8884") + path("M0 150 Q400 90 800 170 T1600 130 L1600 0 L0 0 Z", "#343a48", e=op(.7)) + ground(560, "#2e2a2a", "#0b0a0c") + ruts + willow(330, 780, 1.75, "#0f0d12", 79) + willow(1380, 640, .7, "#1c1a20", 80)
            + crow(395, 315, 1.25) + convoy(590, 860, 7, .17, "#1a181e", 81, 30) + "".join(ell(x, y, rx, rx*.12, "#8a909c", op(.35)) for x, y, rx in ((700, 800, 100), (1100, 720, 70), (960, 870, 150))))


@pic("50_volga_ferry")
def _():
    ferry = (path("M430 600 L1180 600 L1100 690 L500 690 Z", "#141016") + rect(430, 586, 750, 22, "#241c20") + "".join(rect(x, 520, 10, 70, "#141016") for x in range(445, 1180, 70)) + rect(445, 522, 722, 10, "#141016")
             + convoy(590, 520, 9, .33, "#0b090e", 82, 66) + line(1180, 600, 1380, 500, "#241c20", 14) + line(100, 540, 430, 590, "#141016", 4))
    return sky("#3c4454", "#70767f", "#8a8886") + hills(440, 12, "#3e4048", 83) + church(1360, 440, .28, "#32343e") + waves(450, 84, "#4a5664", "#0e141e", "#c4ced8", 10) + ferry + path("M470 700 Q800 735 1140 700", "none", "#cfd8e0", 10, op(.45)) + snow(85, 230, .85)


@pic("51_waves")
def _():
    def big(y, col, crest, seed, amp):
        r = R(seed)
        d = f"M-100 {y} "
        for i in range(6):
            d += f"C{-100+i*340+90} {y-amp*r.uniform(.5, 1.3):.0f} {-100+i*340+230} {y-amp*r.uniform(.6, 1.4):.0f} {-100+(i+1)*340} {y + r.uniform(-30, 30):.0f} "
        return path(d + f"L1900 {H} L-100 {H} Z", col) + path(d, "none", crest, 5, op(.45))
    return sky("#262c3c", "#5a606c", "#6a6a70") + big(430, "#35404e", "#b4c0cc", 86, 90) + big(560, "#273240", "#aab8c6", 87, 130) + big(700, "#1a2432", "#9fb0c0", 88, 150) + big(850, "#0d141f", "#8a9cae", 89, 140) + snow(90, 260, .85)


def cover(title_lines, author, sub):
    """3000x3000: the mezzanine window of the merchant house at night, an apple branch and the moon."""
    art = (house(0, 0, 1.0, "#241b30", "#120d1c", lit=(10,)))
    b = vgrad(0, 0, 3000, 3000, "#10142e", "#171020")
    b += vgrad(0, 700, 3000, 1500, "#10142e", "#5a3a52")
    r = R(91)
    b += "".join(circ(r.uniform(0, 3000), r.uniform(0, 1300), r.uniform(1.5, 5), CREAM, op(f"{r.uniform(.25, .8):.2f}")) for _ in range(200))
    b += moon(2420, 1230, 130) + g(art, 787, 2335, 2.3)
    b += rect(0, 2325, 3000, 675, "#171020") + fence(2420, 300, 0, 900, "#0c0912", 70) + fence(2420, 300, 2150, 3000, "#0c0912", 70)
    b += tree(300, 2420, 2.9, "#0b0810", "#14222c", "#dfe3f4", 92) + petals(93, 120, 60, 1150, 1300, 2600, "#e6e9fa")
    fs = 215
    txt = f'<g font-family="Lora, Georgia, serif" text-anchor="middle">'
    txt += f'<text x="1500" y="250" font-size="96" letter-spacing="30" fill="{GOLD}">{author}</text>'
    for i, t in enumerate(title_lines):
        txt += f'<text x="1500" y="{520 + i*(fs+10)}" font-size="{fs}" font-weight="700" fill="{CREAM}">{t}</text>'
    txt += rect(1270, 2630, 460, 6, GOLD) + rect(1370, 2660, 260, 3, GOLD) + f'<text x="1500" y="2790" font-size="84" letter-spacing="18" fill="{CREAM}" opacity=".85">{sub}</text></g>'
    return svg(b + txt, 3000, 3000, vignette=False)


if __name__ == "__main__":
    os.makedirs("art", exist_ok=True)
    for name, f in P.items():
        _ids[0] = 0
        open(f"art/{name}.svg", "w", encoding="utf-8").write(svg(f()))
    open("art/cover.svg", "w", encoding="utf-8").write(cover(["Lady Macbeth", "of the Mtsensk", "District"], "NIKOLAI LESKOV", "A TALE · 1865"))
    open("art/cover_ru.svg", "w", encoding="utf-8").write(cover(["Леди Макбет", "Мценского", "уезда"], "НИКОЛАЙ ЛЕСКОВ", "ОЧЕРК · 1865"))
    print(len(P), "pictures + 2 covers")

#!/usr/bin/env python3
"""The illustrations of Bobok: art/*.svg (1600x900) and the two covers (3000x3000). An October cemetery in Petersburg and, below the turf, closed
coffins that glow and talk, each known by a thing left on it. No bodies are ever shown, nothing indecent. No words in the pictures: they serve
both languages. Run in this folder, then render.py."""
import math, os, random

W, H = 1600, 900
INK, GOLD, LAMP, RED, CREAM = "#14101c", "#c79a4a", "#ffcf7a", "#9c3b30", "#f1e6cc"
SKIN, WOOD, WOOD2, STONE, STONE2, LEAF = "#e2b793", "#6b3426", "#4a231c", "#9a98a0", "#6f6d78", "#c9782e"


def R(s): return random.Random(s)
def op(o): return f'opacity="{o}"'
def rect(x, y, w, h, f, rx=0, e=""): return f'<rect x="{x:.0f}" y="{y:.0f}" width="{w:.0f}" height="{h:.0f}" rx="{rx}" fill="{f}" {e}/>'
def circ(x, y, r, f, e=""): return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r:.1f}" fill="{f}" {e}/>'
def ell(x, y, rx, ry, f, e=""): return f'<ellipse cx="{x:.1f}" cy="{y:.1f}" rx="{rx:.1f}" ry="{ry:.1f}" fill="{f}" {e}/>'
def path(d, f="none", s=None, w=0, e=""):
    st = f' stroke="{s}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"' if s else ""
    return f'<path d="{d}" fill="{f}"{st} {e}/>'
def poly(pts, f, e=""): return path("M" + " L".join(f"{x:.0f} {y:.0f}" for x, y in pts) + " Z", f, e=e)
def line(x1, y1, x2, y2, s, w, e=""): return path(f"M{x1:.0f} {y1:.0f} L{x2:.0f} {y2:.0f}", "none", s, w, e)
def g(inner, x=0, y=0, s=1.0, flip=1, e="", rot=0):
    return f'<g transform="translate({x:.0f} {y:.0f}) rotate({rot}) scale({s*flip:.3f} {s:.3f})" {e}>{inner}</g>'


_ids = [0]
def sky(c1, c2, x=0, y=0, w=W, h=H):
    _ids[0] += 1
    i = f"g{_ids[0]}"
    return (f'<defs><linearGradient id="{i}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{c1}"/><stop offset="1" stop-color="{c2}"/></linearGradient></defs>'
            + rect(x, y, w, h, f"url(#{i})"))


def glow(x, y, r, col=LAMP, o=0.6):
    _ids[0] += 1
    i = f"r{_ids[0]}"
    return (f'<defs><radialGradient id="{i}"><stop offset="0" stop-color="{col}" stop-opacity="{o}"/><stop offset=".45" stop-color="{col}" stop-opacity="{o*.35:.2f}"/>'
            f'<stop offset="1" stop-color="{col}" stop-opacity="0"/></radialGradient></defs>' + circ(x, y, r, f"url(#{i})"))


def svg(body, w=W, h=H, vignette=True):
    v = ""
    if vignette:
        v = (f'<defs><radialGradient id="vig" cx=".5" cy=".48" r=".74"><stop offset=".55" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#08050a" stop-opacity=".55"/></radialGradient></defs>'
             f'<rect width="{w}" height="{h}" fill="url(#vig)"/>')
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}">{body}{v}</svg>'


# ---------------------------------------------------------------- people (feet at 0,0; about 400 high; facing right)
def head(x, y, hair="#6a5040", warts=True, mouth="flat"):
    b = circ(x, y, 40, SKIN) + path(f"M{x-42} {y-2} Q{x-44} {y-48} {x+2} {y-44} Q{x+44} {y-46} {x+40} {y-14} Q{x+16} {y-32} {x-6} {y-24} Q{x-28} {y-18} {x-42} {y+14} Z", hair)
    b += circ(x + 6, y - 2, 4, INK) + circ(x + 28, y - 2, 4, INK) + path(f"M{x+22} {y+2} L{x+34} {y+16} L{x+20} {y+19}", "none", "#b98a6a", 4)
    b += path(f"M{x+8} {y+28} Q{x+20} {y+(24 if mouth=='sad' else 30)} {x+32} {y+27}", "none", "#7a4a3a", 3)
    if warts:
        b += circ(x + 5, y - 18, 4.5, "#a8604a") + circ(x + 29, y - 18, 4.5, "#a8604a")
    return b


def man(coat="#38403a", hair="#6a5040", legs="#201c26", warts=False, hat=None, nohead=False):
    b = rect(-34, -150, 26, 150, legs) + rect(8, -150, 26, 150, legs) + ell(-14, -4, 34, 11, INK) + ell(30, -4, 34, 11, INK)
    b += path("M-52 -300 Q0 -325 52 -300 L66 -105 Q0 -90 -66 -105 Z", coat)
    b += path("M40 -292 Q76 -230 62 -172", "none", coat, 28) + circ(60, -165, 13, SKIN) + path("M-40 -292 Q-72 -230 -62 -172", "none", coat, 28) + circ(-61, -165, 13, SKIN)
    b += poly([(-20, -312), (0, -262), (20, -312)], CREAM) + "".join(circ(0, y, 4, GOLD) for y in (-250, -222, -194))
    if not nohead:
        b += head(2, -350, hair, warts)
    if hat:
        b += ell(2, -382, 56, 9, hat) + rect(-30, -450, 66, 68, hat, 8)
    return b


def ivan(**k):
    return man("#3a4438", "#6a5040", warts=True, **k)


def sitting(coat="#3a4438"):
    """Ivan Ivanych seated, hips at 0,0, facing right; feet about 150 below."""
    b = path("M-20 -10 L96 -2", "none", "#201c26", 40) + path("M96 -2 L104 136", "none", "#201c26", 36) + ell(126, 144, 40, 13, INK)
    b += path("M-58 6 Q-66 -150 -10 -170 Q52 -158 44 8 Z", coat) + poly([(-10, -166), (10, -124), (24, -162)], CREAM)
    b += path("M2 -130 Q30 -60 84 -48", "none", coat, 28) + circ(90, -46, 14, SKIN)
    return b + head(4, -206, warts=True)


def lady(dress="#2a2434", hair="#3d2418", bonnet="#17131f"):
    b = path("M-30 -250 Q0 -265 30 -250 L110 0 Q0 22 -110 0 Z", dress) + path("M-30 -248 Q-44 -310 0 -312 Q44 -310 30 -248 Z", dress)
    b += path("M-34 -290 Q-66 -240 -44 -205", "none", dress, 22) + path("M34 -290 Q66 -240 44 -205", "none", dress, 22) + circ(-44, -198, 10, SKIN) + circ(44, -198, 10, SKIN)
    b += circ(0, -345, 34, SKIN) + path("M-36 -340 Q-40 -390 2 -386 Q44 -384 34 -334 Q24 -368 0 -364 Q-24 -362 -36 -340 Z", hair) + circ(12, -346, 3.5, INK)
    return b + path("M-42 -338 Q-52 -405 8 -398 Q50 -392 44 -362 Q10 -386 -22 -366 Z", bonnet)


# ---------------------------------------------------------------- things
def cross(x, y, h=130, col=STONE2):
    w = h * .09
    return rect(x - w / 2, y - h, w, h, col) + rect(x - h * .24, y - h * .8, h * .48, w, col) + rect(x - h * .13, y - h * .94, h * .26, w * .8, col) + g(rect(-h * .17, -w / 2, h * .34, w * .8, col), x, y - h * .36, rot=20)


def stele(x, y, w=90, h=150, col=STONE):
    return path(f"M{x-w/2} {y} L{x-w/2} {y-h+w/2} Q{x} {y-h-w*.2} {x+w/2} {y-h+w/2} L{x+w/2} {y} Z", col) + rect(x - w / 2 - 10, y - 16, w + 20, 20, STONE2) + "".join(line(x - w * .3, y - h * .66 + i * 22, x + w * .3, y - h * .66 + i * 22, "#4f4d58", 4) for i in range(3))


def leaves(seed, n=90, x0=0, x1=W, y0=500, y1=900, o=.9):
    r = R(seed)
    return "".join(g(path("M0 0 Q9 -9 20 0 Q9 9 0 0 Z", r.choice((LEAF, "#a8501f", "#d9a63e", "#8a5a24"))), r.uniform(x0, x1), r.uniform(y0, y1), r.uniform(.6, 1.2), rot=r.uniform(0, 360), e=op(o)) for _ in range(n))


def tree(x, y, h=360, seed=1, col="#2b2430", leaf=True):
    r = R(seed)
    b = path(f"M{x} {y} Q{x-12} {y-h*.5} {x+6} {y-h}", "none", col, h * .05)
    for i in range(7):
        t = .35 + i * .09
        s = -1 if i % 2 else 1
        ex, ey = x + s * r.uniform(.15, .36) * h, y - h * t - r.uniform(.12, .26) * h
        b += path(f"M{x} {y-h*t} Q{(x+ex)/2} {y-h*t-20} {ex} {ey}", "none", col, h * .018)
        if leaf:
            b += "".join(circ(ex + r.uniform(-40, 40), ey + r.uniform(-30, 30), r.uniform(5, 11), r.choice((LEAF, "#d9a63e", "#a8501f"))) for _ in range(7))
    return b


def church(x, y, s=1.0, wall="#b8a888"):
    b = rect(-200, -220, 400, 220, wall) + rect(-90, -330, 180, 112, wall) + path("M-80 -330 Q-110 -420 0 -470 Q110 -420 80 -330 Z", "#3f6058") + line(0, -468, 0, -540, GOLD, 10) + line(-24, -516, 24, -516, GOLD, 9)
    b += rect(-290, -400, 90, 400, wall) + poly([(-300, -400), (-245, -520), (-190, -400)], "#3f6058") + line(-245, -515, -245, -560, GOLD, 7) + line(-260, -545, -230, -545, GOLD, 6)
    b += "".join(path(f"M{x_} -60 L{x_} -140 Q{x_+24} -180 {x_+48} -140 L{x_+48} -60 Z", "#e8b86a") for x_ in (-160, -90, 40, 110)) + path("M-26 0 L-26 -70 Q0 -110 26 -70 L26 0 Z", "#3a2418")
    return g(b, x, y, s)


def candle(x, y, s=1.0):
    return g(glow(0, -110, 280, LAMP, .6) + rect(-11, -78, 22, 78, CREAM) + path("M0 -130 Q22 -100 0 -80 Q-22 -100 0 -130 Z", "#ffd36a") + ell(0, -93, 5, 10, "#fff3c4")
             + ell(0, 2, 46, 11, GOLD), x, y, s)


def paper(x, y, w, h, rot=0, lines=6, col="#efe6cf"):
    r = R(int(x * 7 + y))
    b = rect(-w / 2, -h / 2, w, h, col, 3)
    for i in range(lines):
        yy = -h / 2 + (i + 1) * h / (lines + 1)
        b += line(-w / 2 + 12, yy, -w / 2 + 12 + r.uniform(.5, .9) * (w - 24), yy, "#6b5a4a", max(2, h / 60))
    return g(b, x, y, rot=rot)


def quill(x, y, rot=0, s=1.0):
    return g(path("M0 0 Q-8 -90 24 -190 Q44 -120 8 -30 Z", CREAM) + line(0, 14, 22, -176, "#8a7a62", 4), x, y, s, rot=rot)


def book_(x, y, w, h, col):
    return rect(x, y - h, w, h, col, 4) + rect(x + 6, y - h + 5, w - 8, h - 10, "#e8dcc0", 2) + rect(x, y - h, w, 7, col) + rect(x, y - 7, w, 7, col) + rect(x, y - h, 12, h, col)


def bottle(x, y, s=1.0, col="#2f5a44"):
    return g(rect(-30, -140, 60, 140, col, 14) + rect(-11, -200, 22, 66, col, 5) + rect(-13, -214, 26, 18, GOLD, 4) + rect(-30, -100, 60, 48, CREAM) + line(-18, -128, -18, -12, "#ffffff", 5, op(.35)), x, y, s)


def bean(x, y, s=1.0, rot=0, col="#cdb26a", face=False):
    b = path("M-52 0 C-52 -36 -22 -38 2 -30 C34 -38 56 -20 52 4 C48 34 14 40 -10 34 C-40 36 -52 22 -52 0 Z", col) + path("M-26 -22 Q-6 -32 18 -26", "none", "#fff3c4", 7, op(.75))
    b += path("M-20 20 Q4 30 28 18", "none", "#6a4a20", 9)
    return g(b, x, y, s, rot=rot)


def rings(x, y, col=LAMP, n=3, r0=40, step=30, o=.55, up=True):
    out = ""
    for i in range(n):
        r = r0 + i * step
        d = f"M{x-r*.8:.0f} {y-r*.5:.0f} Q{x} {y-r*1.35:.0f} {x+r*.8:.0f} {y-r*.5:.0f}" if up else f"M{x+r*.5:.0f} {y-r*.7:.0f} Q{x+r*1.25:.0f} {y} {x+r*.5:.0f} {y+r*.7:.0f}"
        out += path(d, "none", col, 6, op(f"{o*(1-i*.22):.2f}"))
    return out


def coffin(x, y, s=1.0, col=WOOD, light=LAMP, rot=0, lit=True):
    """A closed coffin seen from the side, centre bottom at x,y, about 420 long."""
    b = glow(0, -70, 290, light, .55) if lit else ""
    b += poly([(-205, -84), (-165, -104), (200, -80), (188, -6), (-180, 0)], col) + poly([(-205, -84), (-170, -140), (172, -116), (200, -80), (-165, -104)], col)
    b += path("M-205 -84 L-165 -104 L200 -80", "none", GOLD, 7) + path("M-170 -140 L172 -116", "none", "#ffffff", 4, op(.22)) + path("M-180 0 L188 -6", "none", INK, 7)
    b += "".join(circ(a, c, 9, "none", f'stroke="{GOLD}" stroke-width="5"') for a, c in ((-110, -44), (20, -44), (140, -44)))
    if lit:
        b += path("M-200 -82 L-164 -100 L196 -77", "none", light, 4, op(.9))
    return g(b, x, y, s, rot=rot)


def underground(ground=300, c1="#59606e", c2="#b09a86", soil1="#3a2a28", soil2="#140e14", seed=1, top=True):
    r = R(seed)
    b = sky(c1, c2, 0, 0, W, ground + 10)
    if top:
        for i in range(11):
            x = 40 + i * 150 + r.uniform(-30, 30)
            b += cross(x, ground, r.uniform(90, 150), "#3c3844") if i % 3 else stele(x, ground, r.uniform(56, 80), r.uniform(80, 130), "#6a6672")
    b += sky(soil1, soil2, 0, ground, W, H - ground) + path(f"M0 {ground} " + "".join(f"Q{i*100+50} {ground-14} {i*100+100} {ground} " for i in range(16)) + f"L1600 {ground+26} L0 {ground+26} Z", "#4f5a32")
    b += "".join(ell(r.uniform(0, W), r.uniform(ground + 50, H), r.uniform(6, 26), r.uniform(4, 14), r.choice(("#5a463e", "#6a5a52", "#2a1e20")), op(.7)) for _ in range(120))
    b += "".join(path(f"M{(x:=r.uniform(0,W))} {ground+20} q{r.uniform(-30,30)} 60 {r.uniform(-50,50)} {r.uniform(90,180)}", "none", "#5a4234", 4, op(.7)) for _ in range(14))
    return b


def epaulette(x, y, s=1.0):
    return g("".join(line(i, 8, i, 52, GOLD, 8) for i in range(-48, 56, 16)) + ell(0, 0, 62, 26, GOLD) + ell(0, -3, 40, 15, "#8a6a28") + circ(0, -3, 9, CREAM), x, y, s)


def card(x, y, suit, rot=0, s=1.0):
    col = RED if suit in "hd" else INK
    mark = {"h": path("M0 18 C-34 -4 -22 -32 0 -14 C22 -32 34 -4 0 18 Z", col), "d": poly([(0, -24), (20, 0), (0, 24), (-20, 0)], col),
            "s": path("M0 -24 C34 4 22 24 0 10 C-22 24 -34 4 0 -24 Z", col) + poly([(-8, 28), (0, 6), (8, 28)], col),
            "c": circ(0, -12, 11, col) + circ(-13, 8, 11, col) + circ(13, 8, 11, col) + poly([(-7, 28), (0, 4), (7, 28)], col)}[suit]
    return g(rect(-44, -64, 88, 128, "#f6f0dc", 9, f'stroke="{GOLD}" stroke-width="3"') + mark, x, y, s, rot=rot)


def fan(x, y, s=1.0, rot=0, col="#7a3f6a"):
    pts = [(120 * math.cos(math.radians(a)), -120 * math.sin(math.radians(a))) for a in range(25, 156, 13)]
    return g(poly([(0, 0)] + pts, col) + "".join(line(0, 0, a, c, GOLD, 4) for a, c in pts) + circ(0, 0, 10, GOLD), x, y, s, rot=rot)


def abacus(x, y, s=1.0, rot=0):
    b = rect(-80, -58, 160, 116, "none", 6, f'stroke="#a8743a" stroke-width="14"')
    for i in range(4):
        yy = -36 + i * 24
        b += line(-76, yy, 76, yy, GOLD, 4) + "".join(circ(-60 + j * 17 + (46 if j > i + 1 else 0), yy, 9, CREAM if j % 3 else RED) for j in range(5))
    return g(b, x, y, s, rot=rot)


def star_order(x, y, s=1.0):
    pts = [((60 if i % 2 == 0 else 26) * math.cos(i * math.pi / 8), (60 if i % 2 == 0 else 26) * math.sin(i * math.pi / 8)) for i in range(16)]
    return g(glow(0, 0, 90, "#fff0c0", .5) + poly(pts, "#e6d8a8") + circ(0, 0, 24, RED, f'stroke="{GOLD}" stroke-width="6"') + circ(0, 0, 8, CREAM), x, y, s)


def moneybag(x, y, s=1.0):
    return g(path("M-22 -96 Q-90 -40 -62 0 L62 0 Q90 -40 22 -96 Z", "#a8905c") + path("M-30 -128 L-18 -96 L18 -96 L30 -128 Q0 -110 -30 -128 Z", "#a8905c") + line(-24, -95, 24, -95, WOOD2, 9)
             + circ(0, -46, 22, GOLD) + circ(0, -46, 12, "none", f'stroke="{WOOD2}" stroke-width="4"'), x, y, s)


def tophat(x, y, s=1.0, rot=0):
    return g(ell(0, 0, 80, 18, INK) + rect(-46, -104, 92, 104, INK, 8) + rect(-46, -30, 92, 20, "#6a2f4a") + line(-30, -94, -30, -36, "#6a667a", 7), x, y, s, rot=rot)


def monocle(x, y, s=1.0):
    return g(circ(0, 0, 28, "#cfe0e8", f'fill-opacity=".3" stroke="{GOLD}" stroke-width="8"') + path("M24 16 Q60 60 20 92", "none", GOLD, 4), x, y, s)


def ribbon(x, y, s=1.0, col="#8fb6dc"):
    return g(path("M0 0 Q-60 -44 -66 -4 Q-60 32 0 0 Q60 -44 66 -4 Q60 32 0 0 Z", col) + path("M-4 6 L-34 74 L-12 66 L-6 82 L6 8 Z M4 6 L40 70 L18 66 L12 80 L-6 8 Z", col) + circ(0, 0, 12, "#b9d6f0"), x, y, s)


def medicine(x, y, s=1.0):
    return g(rect(-28, -80, 56, 80, "#5a8a9c", 10) + rect(-12, -104, 24, 26, "#5a8a9c") + rect(-15, -118, 30, 16, WOOD) + rect(-22, -58, 44, 34, CREAM) + line(40, -6, 104, -34, "#c9ccd2", 9) + ell(108, -36, 18, 11, "#c9ccd2"), x, y, s)


def spectacles(x, y, s=1.0):
    return g("".join(circ(a, 0, 34, "#cfe0e8", f'fill-opacity=".2" stroke="{GOLD}" stroke-width="8"') for a in (-44, 44)) + path("M-10 -4 Q0 -20 10 -4 M-78 0 L-116 -26 M78 0 L116 -26", "none", GOLD, 7), x, y, s)


def dividers(x, y, s=1.0):
    return g(line(0, -100, -44, 16, "#c9ccd2", 10) + line(0, -100, 44, 16, "#c9ccd2", 10) + circ(0, -102, 15, GOLD) + path("M-24 -36 Q0 -22 24 -36", "none", GOLD, 6), x, y, s)


def mask(x, y, s=1.0, rot=0, col=CREAM, smile=True):
    b = path("M-56 -50 Q0 -78 56 -50 Q58 40 0 72 Q-58 40 -56 -50 Z", col)
    b += path("M-38 -22 Q-22 -38 -6 -22 Q-22 -10 -38 -22 Z M6 -22 Q22 -38 38 -22 Q22 -10 6 -22 Z", INK)
    b += path("M-28 24 Q0 52 28 24" if smile else "M-28 42 Q0 16 28 42", "none", INK, 8)
    return g(b, x, y, s, rot=rot)


def mouse(x, y, s=1.0, flip=1):
    return g(ell(0, -18, 40, 22, "#8f8a94") + circ(34, -24, 18, "#8f8a94") + circ(30, -44, 11, "#c9a0a0") + circ(42, -28, 3.5, INK) + path("M-38 -14 Q-90 0 -104 -36", "none", "#c9a0a0", 5), x, y, s, flip)


def spire(x, y, s=1.0, col="#3a3450"):
    return g(rect(-120, -150, 240, 150, col) + rect(-60, -260, 120, 112, col) + path("M-44 -260 Q0 -330 44 -260 Z", col) + poly([(-12, -300), (0, -520), (12, -300)], GOLD), x, y, s)


def house(x, y, w, h, wall, floors, cols, seed=1, lit=.3, roof="#2c2633"):
    r = R(seed)
    b = rect(x, y - h, w, h, wall) + rect(x - 8, y - h - 18, w + 16, 22, roof)
    cw, fh = w / cols, h / floors
    for i in range(floors):
        for j in range(cols):
            wx, wy = x + j * cw + cw * .24, y - h + i * fh + fh * .22
            c = LAMP if r.random() < lit else "#2f3446"
            b += rect(wx, wy, cw * .52, fh * .56, c) + line(wx + cw * .26, wy, wx + cw * .26, wy + fh * .56, wall, 4)
    return b


def room(wall, floor, fy=640, stripe=None):
    b = sky(wall, "#1c1620", 0, 0, W, fy + 40)
    if stripe:
        b += "".join(rect(x, 0, 14, fy, stripe, 0, op(.2)) for x in range(30, W, 90))
    return b + rect(0, fy, W, H - fy, floor) + rect(0, fy - 14, W, 18, "#00000055") + "".join(line(x, fy, 800 + (x - 800) * 1.7, H, "#00000033", 3) for x in range(-200, 1800, 140))


def window(x, y, w, h, s1="#141a3a", s2="#3a4066", curtain=None, extra="", frame="#d8cbb0"):
    b = rect(x - 16, y - 16, w + 32, h + 32, frame) + sky(s1, s2, x, y, w, h) + extra
    b += line(x + w / 2, y, x + w / 2, y + h, frame, 10) + line(x, y + h * .36, x + w, y + h * .36, frame, 9) + rect(x - 34, y + h + 14, w + 68, 18, frame)
    if curtain:
        b += path(f"M{x-40} {y-30} L{x+w*.22} {y-30} Q{x+w*.12} {y+h*.5} {x-14} {y+h*.7} L{x-40} {y+h*.7} Z", curtain)
        b += path(f"M{x+w+40} {y-30} L{x+w*.78} {y-30} Q{x+w*.88} {y+h*.5} {x+w+14} {y+h*.7} L{x+w+40} {y+h*.7} Z", curtain)
    return b


def table(x, y, w, h=200, top=WOOD, leg=WOOD2):
    return rect(x + 20, y, 26, h, leg) + rect(x + w - 46, y, 26, h, leg) + rect(x + 14, y + 20, w - 28, 34, leg) + rect(x, y - 8, w, 30, top, 8)


def chair(x, y, col=WOOD2, s=1.0):
    return g(rect(-90, -150, 180, 26, col, 6) + rect(-82, -130, 18, 130, col) + rect(64, -130, 18, 130, col) + rect(-82, -340, 18, 200, col) + rect(-82, -340, 110, 24, col, 10), x, y, s)


def graveyard(c1="#5c6270", c2="#c2a88a", ground="#55503a", gy=560, seed=5, with_church=True):
    r = R(seed)
    b = sky(c1, c2, 0, 0, W, gy + 20)
    if with_church:
        b += church(1220, gy, .85)
    b += tree(90, gy, 420, seed) + tree(1520, gy + 10, 380, seed + 1) + tree(640, gy - 6, 260, seed + 2)
    b += rect(0, gy, W, H - gy, ground)
    for i in range(12):
        x = 60 + i * 135 + r.uniform(-30, 30)
        b += cross(x, gy + r.uniform(10, 50), r.uniform(80, 130), "#45404c") if i % 2 else stele(x, gy + r.uniform(10, 40), r.uniform(50, 76), r.uniform(80, 120), "#7c7884")
    return b


def slab(x, y, w=620):
    """The long marble stone shaped like a coffin; left end x, top surface y."""
    return (rect(x - 20, y + 90, w + 40, 40, STONE2, 6) + poly([(x, y), (x + w, y), (x + w - 30, y + 94), (x + 30, y + 94)], "#c9c6cc") + rect(x - 12, y - 18, w + 24, 26, "#dedbe0", 6)
            + path(f"M{x+80} {y+20} q60 20 90 60 M{x+w-190} {y+16} q40 40 110 50", "none", "#9a96a4", 4))


# ---------------------------------------------------------------- the pictures
def p01():
    b = room("#3f3a46", "#3a2820", 650, "#b9a67c") + window(1130, 100, 300, 350, "#1a2038", "#4a4a68", "#5a3030") + spire(1280, 450, .45, "#20243c")
    b += g(chair(0, 0), 500, 850, 1.2) + g(sitting(), 520, 650, 1.35) + table(600, 610, 640, 240)
    b += paper(760, 592, 220, 44, -3, 3) + paper(930, 588, 150, 38, 6, 2) + quill(790, 566, -28, .8) + candle(1060, 600, 1.1) + bottle(1180, 600, .9) + rect(1105, 548, 40, 54, "#cfe0e8", 6, op(.6))
    return b + "".join(paper(x, y, 100, 70, a, 4) for x, y, a in ((220, 800, 14), (360, 840, -22), (1340, 830, 8)))


def p02():
    b = room("#6a3438", "#4a3426", 700, "#d8b878") + glow(800, 260, 560, "#ffe9b0", .35)
    b += rect(560, 70, 480, 540, GOLD, 10) + rect(596, 106, 408, 468, "#6a4a1c") + sky("#3a4038", "#1c201c", 612, 122, 376, 436)
    bust = path("M-150 160 Q-130 40 -20 30 Q110 36 140 160 Z", "#3a4438") + poly([(-26, 34), (2, 100), (28, 34)], CREAM) + g(head(0, 0, warts=True, mouth="sad"), 0, -60, 2.2)
    b += g(bust, 790, 380) + line(800, 20, 580, 74, INK, 4) + line(800, 20, 1020, 74, INK, 4)
    for x in (130, 1250):
        b += rect(x, 150, 220, 280, GOLD, 6) + sky("#8a98a8", "#c9b890", x + 22, 172, 176, 236) + path(f"M{x+22} 340 Q{x+110} 280 {x+198} 350 L{x+198} 408 L{x+22} 408 Z", "#5a6a48")
    b += g(man("#25243a", "#2a1c14", hat=INK), 340, 880, 1.15) + g(lady("#5a3d54", bonnet="#c9a468"), 1230, 880, 1.1, -1) + g(man("#4a3a30", "#9a9aa0"), 1420, 890, 1.0, -1)
    return b + line(100, 690, 1500, 690, "#8c2f2a", 10, op(.9)) + "".join(rect(x, 680, 18, 130, GOLD, 6) + circ(x + 9, 676, 16, GOLD) for x in (480, 1100))


def p03():
    b = room("#4f5a50", "#3c2c24", 640) + window(90, 90, 250, 330, "#8b93a2", "#bfc0ba") + rect(1180, 80, 330, 560, WOOD2)
    b += "".join(paper(1250 + (i % 3) * 95, 150 + (i // 3) * 120, 80, 60, (i % 3 - 1) * 5, 3, "#d9cca8") for i in range(12))
    b += g(chair(0, 0), 1090, 830, 1.2, ) + g(man("#2c2c3a", "#b8b4ac"), 1010, 770, 1.15, -1) + table(640, 620, 520, 230)
    for i in range(7):
        b += paper(720 + (i % 2) * 14, 600 - i * 16, 170, 26, (i % 3 - 1) * 3, 1)
    b += g(path("M-40 0 L40 0 L30 -34 L-30 -34 Z", "#cfe0e8") + ell(0, -34, 30, 8, "#8f9aaa"), 960, 610, 1.3)
    b += g(ivan(), 420, 860, 1.25) + paper(540, 650, 110, 150, 12, 8) + circ(500, 676, 18, SKIN)
    return b


def p04():
    b = room("#46384a", "#3a2820", 600) + rect(0, 560, W, 340, WOOD) + rect(0, 560, W, 22, "#8a4a34")
    # little books
    x = 90
    for i, col in enumerate(("#8c2f2a", "#33556a", "#5a6b3c", "#7a4b6e", "#8a6a38", "#2f3a5e")):
        b += book_(x + i % 2 * 26, 700 - i * 38, 230, 38, col)
    # red tea
    b += rect(440, 520, 190, 230, "#a8362c", 14) + rect(426, 500, 218, 34, GOLD, 8) + rect(466, 580, 138, 110, CREAM, 8) + path("M535 664 Q490 640 535 600 Q580 640 535 664 Z", "#4f7a50") + "".join(ell(x, 770, 13, 6, "#6a2418") for x in range(440, 660, 30))
    # Voltaire's bust
    b += rect(1180, 560, 190, 90, STONE) + path("M1190 560 Q1200 440 1275 440 Q1350 440 1360 560 Z", "#dedbe0") + circ(1275, 380, 70, "#e8e5ea") + path("M1204 400 Q1190 300 1280 306 Q1370 310 1346 420 Q1330 350 1280 350 Q1220 350 1204 400 Z", "#c9c6d0")
    b += circ(1252, 376, 6, STONE2) + circ(1300, 376, 6, STONE2) + path("M1274 380 L1288 410 L1268 412", "none", STONE2, 5) + path("M1248 428 Q1276 446 1304 424", "none", STONE2, 5)
    # letters with stamps
    for x, y, a in ((800, 720, -9), (880, 760, 7), (840, 800, -2)):
        b += g(rect(-130, -70, 260, 140, "#e3d4b0", 6) + path("M-130 -68 L0 16 L130 -68", "none", "#a8946a", 5) + rect(70, 14, 44, 38, "#8c2f2a"), x, y, rot=a)
    b += fan(980, 600, 1.0, 8) + quill(740, 640, -35, 1.1) + candle(1480, 700, 1.1)
    return b + "".join(circ(x, y, 30, GOLD, f'stroke="#8a6a28" stroke-width="6"') for x, y in ((660, 800), (702, 826), (630, 840), (1080, 812)))


def p05():
    b = sky("#6a7488", "#c9bca0") + house(330, 620, 940, 430, "#cfa850", 3, 9, 51, .0, "#5a4a3c")
    b += "".join(line(x, y, x, y + 80, INK, 5) for i in range(3) for j in range(9) for x in [330 + j * 104.4 + 36, 330 + j * 104.4 + 64] for y in [620 - 430 + i * 143.3 + 31])
    b += poly([(700, 190), (800, 90), (900, 190)], "#cfa850") + circ(800, 150, 28, CREAM) + path("M760 620 L760 500 Q800 450 840 500 L840 620 Z", "#3a2c20")
    b += "".join(line(x, 640, x, 500, INK, 8) for x in range(20, 1600, 56) if not 720 < x < 880) + line(0, 520, 720, 520, INK, 10) + line(880, 520, W, 520, INK, 10)
    b += rect(0, 636, W, 264, "#6a6058") + g(man("#25243a", "#2a1c14", hat=INK), 260, 860, 1.15) + g(man("#4a3040", "#9a9aa0", hat="#3a2a30"), 480, 870, 1.05)
    b += g(man("#2c3a44", "#6a4a30", hat=INK), 1260, 865, 1.12, -1) + g(lady("#33556a", bonnet="#d9cfb8"), 1430, 870, 1.0, -1)
    return b + leaves(52, 50, y0=680)


def p06():
    b = room("#2c2a46", "#241a1e", 660, "#8a80b0") + window(1110, 90, 300, 360, "#10162e", "#2a3058", None, circ(1320, 180, 42, CREAM))
    b += glow(720, 430, 520, "#9a90d0", .35) + g(chair(0, 0), 660, 860, 1.3) + g(sitting(), 690, 640, 1.5)
    b += path("M700 520 Q640 400 690 342", "none", "#3a4438", 42) + circ(694, 336, 24, SKIN)
    for x, y, s, a in ((470, 250, 1.1, -20), (600, 130, .8, 12), (880, 170, 1.3, 18), (1010, 330, .9, -10), (920, 480, .7, 24), (390, 420, .75, 8), (760, 80, .55, -30)):
        b += glow(x, y, 90 * s, "#f0e0a0", .45) + bean(x, y, s, a)
    b += rings(1050, 330, "#f0e0a0", 3, 40, 28, .5, False) + table(1000, 640, 380, 200) + candle(1190, 632, .9) + bottle(1290, 632, .8)
    return b


def p07():
    b = graveyard("#5c6270", "#b8ac98", "#58503c", 560, 7)
    b += poly([(500, 900), (700, 560), (780, 560), (1100, 900)], "#7a6c58")
    for i, (x, s) in enumerate(((420, 1.0), (590, .98), (900, .98), (1070, 1.0))):
        b += g(man("#221e2c", ("#2a1c14", "#9a9aa0", "#6a4a30", "#2a1c14")[i], hat=INK if i % 2 else None), x, 840, s, -1 if i > 1 else 1)
    b += coffin(750, 560, 1.05, "#5a2a30", CREAM, lit=False)
    b += path("M470 540 L550 520 M600 545 L640 525 M900 545 L860 525 M1030 540 L950 520", "none", "#221e2c", 26)
    b += g(lady(), 200, 870, 1.05) + "".join(g(lady(), x, 880, s) for x, s in ((300, .72), (1280, .78), (1360, .64))) + g(ivan(), 1480, 880, .95, -1)
    return b + leaves(71, 80, y0=620)


def p08():
    b = sky("#646a74", "#a8a498", 0, 0, W, 470) + house(40, 450, 420, 230, "#8e7f70", 2, 5, 81, .2) + house(1120, 450, 440, 260, "#9a5a40", 2, 5, 82, .9)
    b += "".join(line(x, 470, x, 360, INK, 7) for x in range(480, 1100, 44)) + line(480, 380, 1100, 380, INK, 9) + rect(0, 450, W, 450, "#5a4c38")
    for x, y, s in ((380, 640, 1.0), (880, 700, 1.15)):
        b += g(poly([(-250, -70), (230, -70), (290, 110), (-300, 110)], "#2a1c16") + poly([(-228, -30), (214, -30), (268, 100), (-276, 100)], "#4f7a3a")
               + "".join(path(f"M{a} {c} q30 -12 60 0 q30 12 60 0", "none", "#a8d070", 6, op(.7)) for a, c in ((-180, 0), (20, 30), (-110, 68), (80, 76))), x, y, s)
        b += ell(x - 370 * s, y + 60 * s, 120, 55, "#7a6040") + ell(x - 350 * s, y + 40 * s, 70, 40, "#8a7048")
    digger = man("#6a5440", "#5a4030", legs="#3a2c24") + path("M44 -290 Q90 -250 100 -210", "none", "#6a5440", 28) + line(90, -230, 220, -120, WOOD, 14) + path("M196 -134 Q250 -150 276 -92 Q230 -62 196 -134 Z", "#8f93a0")
    b += g(digger, 1280, 800, 1.15, -1) + path("M950 700 q40 40 20 90 M990 690 q54 46 50 100", "none", "#8fbe60", 9, op(.8))
    return b + g(ivan(), 140, 880, 1.1) + stele(1480, 640, 90, 170) + cross(640, 470, 140) + leaves(83, 60, y0=520)


def p09():
    b = graveyard("#565c6c", "#b49a82", "#4c4834", 540, 9, False)
    b += slab(900, 690, 520) + g(path("M-70 0 Q-76 -40 0 -44 Q76 -40 70 0 Z", "#d9a458") + rect(-74, -4, 148, 14, "#c9564a", 6) + rect(-70, 10, 140, 18, "#e8c484", 8) + path("M40 -40 Q20 -10 56 6 Q60 -22 40 -40 Z", "#f2dca8"), 1120, 666)
    b += stele(520, 790, 210, 330) + rect(360, 664, 330, 60, STONE, 8) + g(sitting(), 560, 652, 1.35) + rect(340, 720, 380, 90, STONE2, 8)
    b += tree(180, 850, 640, 91, "#241e28") + cross(780, 770, 230, "#4a4654")
    return b + leaves(92, 150, y0=100, o=.85)


def p10():
    b = graveyard("#2c3050", "#b0745c", "#3a362c", 520, 10) + glow(800, 600, 700, "#e0a070", .18)
    b += slab(450, 680, 720)
    lying = path("M-10 0 L200 6", "none", "#201c26", 52) + path("M200 6 L330 8", "none", "#201c26", 42) + ell(352, 2, 14, 34, INK) + path("M-210 -6 Q-90 -62 10 -26 L20 26 Q-90 40 -210 28 Z", "#3a4438") + g(head(0, 0, warts=True), -240, -12, 1.0, rot=-80) + path("M-150 -30 Q-80 -70 -40 -34", "none", "#3a4438", 26) + circ(-38, -32, 13, SKIN)
    b += g(lying, 860, 630, 1.15)
    for x, y, col in ((280, 860, LAMP), (1360, 850, "#a8d0ff"), (820, 890, "#ffd0e0")):
        b += glow(x, y, 160, col, .5) + rings(x, y, col, 3, 40, 28, .7)
    return b + leaves(101, 60, y0=760)


def p11():
    b = underground(270, seed=11) + g(ivan(), 800, 272, .42)
    b += coffin(390, 720, 1.3, "#3f4a3a", LAMP, -3) + coffin(1210, 720, 1.2, "#4a3a54", "#ffe0a8", 3)
    b += epaulette(330, 550, 1.1) + epaulette(480, 560, 1.1) + quill(1250, 560, 38, .9) + paper(1150, 540, 100, 70, -8, 4)
    for x, y, s_, a in ((650, 520, "h", -24), (740, 470, "d", -8), (840, 465, "c", 8), (930, 515, "s", 24)):
        b += card(x, y, s_, a)
    b += card(780, 700, "d", 50, .8) + card(860, 790, "d", -35, .7)
    return b + rings(500, 520, LAMP, 3, 50, 30) + rings(1100, 520, "#ffe0a8", 3, 50, 30)


def p12():
    b = underground(250, "#4a5266", "#8d8a8c", seed=12)
    b += coffin(1180, 690, 1.3, "#5a2f48", "#ffb8d0", 2) + coffin(380, 700, 1.25, "#5c4026", "#ffc860", -2)
    b += fan(1130, 520, 1.1, -10) + g(path("M-70 10 Q-60 -70 10 -64 Q70 -56 66 4 Q20 -22 -70 10 Z", "#c9667a") + path("M-60 6 q-6 50 20 70", "none", "#c9667a", 8), 1320, 520, 1.1)
    b += abacus(350, 500, 1.1, -6) + paper(580, 480, 110, 190, 10, 11) + "".join(circ(x, y, 24, GOLD, 'stroke="#8a6a28" stroke-width="5"') for x, y in ((180, 800), (230, 822), (300, 806)))
    return b + rings(620, 640, "#ffc860", 3, 50, 30, .6, False) + g(rings(0, 0, "#ffb8d0", 3, 50, 30, .6, False), 940, 640, 1, -1)


def p13():
    b = underground(250, seed=13) + coffin(480, 790, 1.35, "#46506a", "#c8e8ff", -2)
    # the dream of one more bit of life: a spring day
    b += circ(660, 640, 18, CREAM, op(.7)) + circ(710, 596, 30, CREAM, op(.8))
    dream = f'<clipPath id="dream"><ellipse cx="1060" cy="520" rx="380" ry="215"/></clipPath>'
    inner = sky("#8fc4f0", "#f8e8c0", 660, 300, 800, 440) + circ(1330, 380, 54, "#fff0a0") + path("M660 620 Q860 540 1060 610 Q1260 540 1460 600 L1460 760 L660 760 Z", "#7aaa52")
    inner += table(880, 590, 320, 110, "#f4ecdc", "#a8845a")
    inner += g(path("M-44 0 Q-62 -60 -30 -92 L30 -92 Q62 -60 44 0 Z", GOLD) + rect(-26, -112, 52, 22, GOLD, 6) + rect(-8, -138, 16, 28, WOOD2) + path("M-50 -60 q-34 4 -26 30 M50 -60 q34 4 26 30", "none", GOLD, 9) + ell(0, 6, 56, 10, GOLD), 1040, 576, 1.0)
    inner += "".join(rect(x, 552, 32, 28, "#ffffff", 6) for x in (930, 1130)) + tree(780, 640, 260, 14, "#5a4030", False) + "".join(circ(780 + a, 400 + c, 36, "#f0c8d4") for a, c in ((-50, 0), (10, -30), (60, 10), (0, 30)))
    b += f"<defs>{dream}</defs>" + glow(1060, 520, 500, "#fff4d0", .35) + f'<g clip-path="url(#dream)">{inner}</g>' + ell(1060, 520, 380, 215, "none", f'stroke="{CREAM}" stroke-width="12" opacity=".8"')
    return b


def p13b():
    b = graveyard("#5a6478", "#d0b490", "#5a5238", 520, 131)
    b += cross(800, 760, 360, WOOD) + ell(800, 780, 230, 60, "#6a5236") + candle(660, 760, .9) + candle(950, 764, .7)
    b += g(path("M-90 -56 Q-80 14 0 14 Q80 14 90 -56 Z", "#33556a") + ell(0, -56, 90, 24, "#f2e4bc") + "".join(circ(a, c, 7, "#6a2f3a") for a, c in ((-40, -62), (-10, -50), (24, -66), (48, -54), (8, -70), (-56, -52))), 800, 820, 1.15)
    b += g(lady("#221c2c"), 470, 860, 1.15) + g(lady("#33283c", bonnet="#33283c"), 320, 870, .68) + g(man("#2c2430", "#8a6a40"), 1130, 865, .66, -1) + g(lady("#3a2c34", bonnet="#221c2c"), 1250, 860, .78, -1)
    return b + leaves(132, 70, y0=700)


def p14():
    b = underground(320, "#6a7080", "#c0b4a0", seed=14, top=False) + church(1330, 322, .45) + cross(160, 322, 130) + stele(300, 322, 70, 120)
    b += ell(800, 318, 270, 56, "#6a4a30") + "".join(circ(800 + a, 290 + c, 16, "#efe6dc") + circ(800 + a, 290 + c, 6, GOLD) for a, c in ((-130, 10), (-60, -8), (20, 4), (100, -4), (160, 14))) + cross(800, 284, 190, WOOD)
    b += coffin(800, 740, 1.45, "#7a5230", "#fff0b0", 0)
    b += medicine(640, 530, 1.3) + paper(960, 500, 130, 170, 12, 8) + rings(800, 530, "#fff0b0", 3, 60, 34, .7)
    b += g(coffin(0, 0, .6, "#3a3040", lit=False), 160, 820) + g(coffin(0, 0, .6, "#3a3040", lit=False), 1460, 810, 1, e="")
    return b


def many(seed, strong=.55, rows=((520, .72), (710, .8), (890, .9))):
    cols = ("#ffcf7a", "#ffb8d0", "#c8e8ff", "#c8f0a8", "#e0c0ff", "#ffa870", "#fff0b0")
    woods = ("#5c4026", "#3f4a3a", "#4a3a54", "#5a2f48", "#46506a", "#6b3426")
    r = R(seed)
    b = ""
    for i, (y, s) in enumerate(rows):
        for j in range(4):
            x = 190 + j * 400 + (i % 2) * 90 - 40 + r.uniform(-30, 30)
            col = cols[r.randrange(len(cols))]
            b += coffin(x, y, s * .86, woods[r.randrange(len(woods))], col, r.uniform(-5, 5))
            if r.random() < strong:
                b += rings(x + r.uniform(-60, 60), y - 110 * s, col, 3, 26, 22, .65)
    return b


def p15():
    b = underground(250, "#3a4260", "#8a7478", seed=15) + many(15, .8)
    return b + g(ivan(), 1480, 252, .4, -1)


def p16():
    b = underground(260, seed=16) + coffin(860, 740, 1.75, "#3a2030", "#ffe090")
    b += star_order(760, 470, 1.25) + star_order(920, 510, .8) + moneybag(1060, 540, 1.1) + paper(620, 520, 120, 90, -12, 5)
    b += coffin(250, 760, .8, "#4a3a54", LAMP, -22) + quill(300, 640, 52, .8) + rings(360, 600, LAMP, 3, 36, 24, .7, False)
    b += coffin(1420, 840, .7, "#3f4a3a", "#c8f0a8", 8) + epaulette(1400, 720, .8)
    return b


def p17():
    b = underground(250, "#30384c", "#6c6a70", "#2c2426", seed=17) + coffin(800, 730, 1.7, "#26303a", "#b8e890", -4)
    b += tophat(640, 480, 1.4, -14) + monocle(800, 440, 1.2) + g(line(-170, 30, 170, -30, INK, 14) + circ(172, -31, 18, GOLD), 1000, 500)
    for x in (360, 1230, 1330):
        b += path(f"M{x} 660 q-50 -60 0 -120 q50 -60 0 -120", "none", "#a8c870", 12, op(.5))
    b += "".join(card(x, y, s_, a, .6) for x, y, s_, a in ((250, 780, "s", -30), (1380, 800, "h", 22), (1300, 760, "c", -10)))
    return b + rings(540, 560, "#b8e890", 3, 50, 30, .7)


def p18():
    b = room("#3c2c3c", "#2c201c", 620) + window(560, 60, 640, 420, "#303a52", "#7a7f92", None, "".join(line(x, y, x - 10, y + 36, "#cfd8e8", 3, op(.5)) for x, y in [(R(i).uniform(580, 1190), R(i + 99).uniform(70, 440)) for i in range(70)]), "#a8946a")
    b += g(lady("#16121c"), 760, 480, .82) + g(lady("#201a28", bonnet="#201a28"), 900, 480, .5) + g(man("#241e2a", "#5a4030"), 990, 480, .45) + g(lady("#1c1622"), 1080, 480, .4)
    b += rect(0, 620, W, 280, WOOD) + rect(0, 620, W, 20, "#8a4a34")
    b += g(rect(-210, -66, 420, 132, "#6a2f2a", 8) + rect(-196, -56, 190, 112, CREAM) + rect(6, -56, 190, 112, CREAM) + "".join(line(a, c, a + 150, c, "#6b5a4a", 4) for a in (-178, 24) for c in range(-34, 50, 20)), 800, 740, rot=-2)
    b += moneybag(250, 780, 1.6) + moneybag(430, 820, 1.2) + moneybag(130, 840, 1.0) + candle(1300, 760, 1.3)
    return b + "".join(ell(x, y, 34, 11, GOLD, 'stroke="#8a6a28" stroke-width="4"') for x, y in ((1090, 800), (1090, 786), (1090, 772), (1160, 812), (1160, 798), (520, 850), (580, 836))) + star_order(1450, 800, .8)


def p19():
    b = sky("#161c3c", "#4a4a70") + circ(1230, 190, 74, "#f1ecd8") + glow(1230, 190, 380, "#f1ecd8", .35) + "".join(circ(R(i).uniform(0, W), R(i + 7).uniform(0, 420), 2, CREAM, op(.7)) for i in range(80))
    b += tree(150, 640, 520, 19, "#15121f", False) + tree(1500, 640, 420, 20, "#15121f", False) + rect(0, 620, W, 280, "#232234")
    b += "".join(cross(x, 640, h, "#17141f") for x, h in ((380, 110), (520, 80), (1120, 100), (1330, 130)))
    b += ell(800, 790, 280, 62, "#35303c") + stele(800, 770, 200, 330, "#a8a6b8") + glow(800, 620, 260, "#a8d0ff", .4) + ribbon(800, 520, 1.25)
    flower = path("M0 0 Q-20 -90 34 -130", "none", "#5a7a58", 7) + "".join(ell(34 + 20 * math.cos(a * 1.256), -130 + 20 * math.sin(a * 1.256), 19, 13, "#e8e6f0") for a in range(5)) + circ(34, -130, 10, "#d9c070") + ell(-18, -50, 22, 8, "#5a7a58")
    b += g(flower, 640, 800, 1.2) + ell(1000, 826, 20, 12, "#e8e6f0") + ell(1050, 840, 16, 10, "#e8e6f0")
    return b + glow(990, 480, 90, "#cfe4ff", .9) + circ(990, 480, 8, "#ffffff") + path("M990 480 q60 10 70 60 q8 40 60 44", "none", "#cfe4ff", 4, op(.5)) + leaves(21, 40, y0=720, o=.4)


def p20():
    b = underground(250, "#2c3248", "#6a6470", seed=20) + coffin(520, 730, 1.35, "#40362c", "#d8c8a0", -2)
    b += spectacles(520, 510, 1.15) + book_(250, 790, 180, 40, "#33556a") + book_(270, 750, 160, 36, "#8c2f2a") + book_(240, 714, 150, 34, "#5a6b3c")
    # one almost gone: only a faint spark and a bean
    b += g(coffin(0, 0, .85, "#2c2422", lit=False), 1230, 790, 1, e=op(.7)) + "".join(path(f"M{x} 790 q{R(x).uniform(-30,30)} -50 {R(x+1).uniform(-20,20)} -90", "none", "#5a4a30", 5) for x in (1080, 1160, 1330, 1400))
    b += glow(1240, 520, 190, "#f0e0a0", .6) + bean(1240, 520, 1.15, -8) + rings(1240, 470, "#f0e0a0", 3, 30, 24, .5)
    return b + "".join(circ(x, y, r, "#f0e0a0", op(o)) for x, y, r, o in ((830, 560, 12, .8), (920, 530, 9, .6), (1000, 520, 7, .45), (1070, 515, 5, .3)))


def p21():
    b = underground(240, "#4a3050", "#d0805c", seed=21) + many(21, 1.0, ((500, .75), (690, .85), (880, .95)))
    b += tophat(790, 410, .8, 18) + fan(330, 380, .6, -20) + card(1220, 390, "h", 25, .6) + epaulette(1450, 420, .6) + ribbon(1020, 420, .5)
    return b


def p22():
    b = underground(250, "#38283c", "#b06a50", seed=22)
    b += coffin(330, 800, .95, "#5a2f48", "#ffb8d0", -5) + coffin(800, 830, 1.05, "#26303a", "#b8e890") + coffin(1270, 800, .95, "#4a3a54", LAMP, 5)
    r = R(22)
    for x0, x1 in ((0, 560), (1040, 1600)):
        end = x1 if x0 == 0 else x0
        start = x0 if x0 == 0 else x1
        b += path(f"M{start} 350 Q{(start+end)/2} 460 {end} 420", "none", "#a8946a", 18) + "".join(line(end, 420, end + (40 if x0 == 0 else -40) + r.uniform(-10, 10), 420 + r.uniform(-40, 50), "#a8946a", 4) for _ in range(9))
    b += mask(660, 470, 1.2, -24) + mask(880, 540, 1.0, 20, "#e8c8a8", False) + mask(520, 620, .75, 40, "#c8c0d8") + mask(1060, 430, .8, -8, "#d8b878") + mask(1130, 620, .65, 34, "#e8e0d0", False)
    return b + "".join(rings(x, y, c, 3, 40, 28, .7) for x, y, c in ((330, 660, "#ffb8d0"), (800, 690, "#b8e890"), (1270, 660, LAMP)))


def p22b():
    b = underground(250, seed=221) + coffin(800, 700, 1.7, "#34402e", "#e8d8a0")
    sword = path("M-260 -9 L200 -9 L240 0 L200 9 L-260 9 Z", "#c9ccd8") + rect(-282, -44, 20, 88, GOLD, 6) + rect(-380, -14, 100, 28, WOOD2, 8) + circ(-388, 0, 18, GOLD) + path("M-380 -14 Q-330 -66 -270 -42", "none", GOLD, 8)
    b += g(sword, 850, 455, 1.0, rot=-5) + epaulette(560, 560, .9) + "".join(circ(x, y, 26, "#d9a63e", 'stroke="#8a6428" stroke-width="7"') + circ(x, y, 8, "#8a6428") for x, y in ((520, 790), (620, 830), (740, 800), (860, 840), (980, 805), (1090, 835)))
    b += mouse(240, 740, 1.6) + mouse(1360, 760, 1.4, -1) + mouse(1270, 540, .9, -1)
    return b


def p23():
    b = graveyard("#1c2040", "#6a5870", "#2c2a26", 520, 23)
    b += slab(540, 700, 560)
    man_ = sitting() + path("M-10 -120 Q60 -140 44 -190", "none", "#3a4438", 28) + circ(48, -194, 18, "#f1ecdc")
    b += g(man_, 720, 682, 1.4)
    b += "".join(line(x0, y0, x1, y1, CREAM, 7, op(.85)) for x0, y0, x1, y1 in ((860, 390, 960, 350), (870, 420, 990, 420), (856, 450, 950, 490)))
    b += "".join(circ(R(i).uniform(900, 1060), R(i + 3).uniform(340, 500), 5, CREAM, op(.6)) for i in range(24))
    return b + leaves(231, 50, y0=760, o=.6) + cross(250, 860, 280, "#17141f") + stele(1380, 850, 150, 260, "#4a4858")


def p24():
    b = sky("#252a48", "#c07858") + church(260, 620, .75, "#6a5a60") + tree(560, 640, 330, 24, "#1a1622", False) + rect(0, 610, W, 290, "#3c342c")
    b += "".join(cross(x, 640 + (i % 2) * 20, 90 + (i % 3) * 18, "#1f1b26") for i, x in enumerate((60, 160, 420, 520, 640, 740)))
    b += rect(860, 190, 70, 650, "#8a7a6c") + rect(1370, 190, 70, 650, "#8a7a6c") + rect(846, 160, 98, 36, "#a89888") + rect(1356, 160, 98, 36, "#a89888")
    b += path("M930 330 Q1150 150 1370 330", "none", INK, 14) + line(1150, 196, 1150, 130, INK, 9) + line(1128, 152, 1172, 152, INK, 9)
    b += "".join(line(x, 800, x, 340 - 40 * math.sin((x - 930) / 140 * math.pi / 2), INK, 8) for x in range(950, 1070, 28)) + line(940, 420, 1060, 420, INK, 9) + line(940, 740, 1060, 740, INK, 9)
    b += g(ivan(), 1230, 850, 1.15) + glow(1520, 480, 170, LAMP, .8) + line(1520, 830, 1520, 480, INK, 10) + circ(1520, 470, 20, LAMP)
    return b + leaves(241, 80, y0=660)


def p25():
    b = sky("#141a34", "#5a4a60") + spire(420, 560, .9, "#1f2038") + house(0, 640, 320, 470, "#3c3448", 4, 3, 251, .3) + house(600, 640, 340, 360, "#463a4c", 3, 3, 252, .25) + house(940, 760, 660, 700, "#6a5448", 4, 5, 253, .1)
    b += rect(0, 640, W, 260, "#3a3844") + rect(940, 740, 660, 40, "#2a2028")
    b += rect(1030, 470, 270, 240, WOOD2) + rect(1048, 488, 234, 204, LAMP) + glow(1165, 590, 360, LAMP, .5) + table(1070, 620, 190, 70, WOOD, WOOD2) + g(man("#2a2430", "#b8b4ac"), 1165, 690, .45) + paper(1110, 610, 60, 30, -6, 2) + line(1165, 488, 1165, 692, WOOD2, 9)
    b += rect(1360, 450, 150, 300, "#3a2418", 60) + circ(1385, 610, 10, GOLD)
    b += "".join(rect(x, 760 + i * 34, 220 - i * 20, 30, "#4c4854", 8) for i, x in enumerate((1300, 1310, 1320)))
    b += g(ivan(), 620, 850, 1.3) + paper(712, 640, 100, 140, 14, 8) + circ(694, 660, 18, SKIN)
    return b + glow(300, 380, 130) + line(300, 800, 300, 390, INK, 10) + circ(300, 380, 22, LAMP) + bean(840, 330, .5, 14) + glow(840, 330, 70, "#f0e0a0", .5) + leaves(254, 60, y0=660, o=.6)


PICTURES = {"01_diary_desk": p01, "02_portrait": p02, "03_editors": p03, "04_hack_work": p04, "05_madhouse": p05, "06_bobok_whisper": p06,
            "07_funeral": p07, "08_graves_water": p08, "09_tombstone_bench": p09, "10_lying_on_stone": p10, "11_cards_underground": p11,
            "12_shopkeeper_lady": p12, "13_would_live": p13, "13b_fortieth_day": p13b, "14_new_arrival": p14, "15_all_awake": p15, "16_tarasevich": p16,
            "17_klinevich": p17, "18_widows_orphans": p18, "19_giggle_spark": p19, "20_philosopher": p20, "21_ashamed_of_nothing": p21,
            "22_strip_the_truth": p22, "22b_general_sword": p22b, "23_sneeze_silence": p23, "24_leaving_gate": p24, "25_to_the_editor": p25}


def cover(title, author, sub):
    """3000x3000: an October dusk over the cemetery, Ivan Ivanych on a stone with his ear to the earth, and the coffins glowing below."""
    G = 1900
    b = sky("#141a38", "#a8645c", 0, 0, 3000, G + 20) + circ(2450, 1080, 130, "#f1e8c8") + glow(2450, 1080, 560, "#f1e8c8", .35)
    b += church(560, G, 1.35, "#4a3c50") + tree(150, G, 1000, 301, "#1a1626") + tree(2840, G, 900, 302, "#1a1626")
    r = R(303)
    for i in range(15):
        x = 80 + i * 205 + r.uniform(-40, 40)
        if 1150 < x < 1900:
            continue
        b += cross(x, G, r.uniform(170, 290), "#241f30") if i % 2 else stele(x, G, r.uniform(100, 140), r.uniform(170, 250), "#5a5468")
    b += sky("#33232a", "#171020", 0, G, 3000, 3000 - G) + path(f"M0 {G} " + "".join(f"Q{i*150+75} {G-26} {i*150+150} {G} " for i in range(20)) + f"L3000 {G+44} L0 {G+44} Z", "#454e2c")
    b += slab(1190, 1720, 640) + g(sitting(), 1450, 1700, 2.0)
    for x, y, s, col, wood, a in ((560, 2300, 1.45, "#ffb8d0", "#5a2f48", -5), (1500, 2380, 1.6, LAMP, "#5c4026", 2), (2430, 2290, 1.45, "#c8e8ff", "#46506a", 5)):
        b += coffin(x, y, s, wood, col, a) + rings(x, y - 230, col, 3, 70, 46, .7)
    b += epaulette(1500, 2290, .9) + fan(560, 2200, .8, -8) + tophat(2430, 2090, 1.0, 10)
    for x, y, s, a in ((960, 1260, 1.5, -18), (2050, 1370, 1.1, 20), (860, 1560, .8, 14), (2230, 1640, .7, -24)):
        b += glow(x, y, 130 * s, "#f0e0a0", .45) + bean(x, y, s, a)
    b += leaves(304, 170, 0, 3000, 1100, 1980)
    txt = '<g font-family="Lora, Georgia, serif" text-anchor="middle">'
    txt += f'<text x="1500" y="300" font-size="100" letter-spacing="26" fill="{GOLD}">{author}</text>'
    txt += f'<text x="1500" y="740" font-size="420" font-weight="700" letter-spacing="8" fill="{CREAM}">{title}</text>'
    txt += rect(1270, 2680, 460, 6, GOLD) + rect(1370, 2710, 260, 3, GOLD) + f'<text x="1500" y="2860" font-size="84" letter-spacing="18" fill="{CREAM}" opacity=".9">{sub}</text></g>'
    return svg(b + txt, 3000, 3000, vignette=False)


if __name__ == "__main__":
    os.makedirs("art", exist_ok=True)
    for name, fn in PICTURES.items():
        _ids[0] = 0
        open(f"art/{name}.svg", "w", encoding="utf-8").write(svg(fn()))
    _ids[0] = 0
    open("art/cover.svg", "w", encoding="utf-8").write(cover("Bobok", "FYODOR DOSTOEVSKY", "A STORY · 1873"))
    _ids[0] = 0
    open("art/cover_ru.svg", "w", encoding="utf-8").write(cover("Бобок", "ФЁДОР ДОСТОЕВСКИЙ", "РАССКАЗ · 1873"))
    print(len(PICTURES), "pictures + 2 covers")

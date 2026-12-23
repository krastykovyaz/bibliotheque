#!/usr/bin/env python3
"""The illustrations of The Queen of Spades: art/*.svg (1600x900) and the two covers (3000x3000). Card tables by candlelight, the old
Petersburg bedchamber, snow and lamps. The violence is not shown as such. No words in the pictures: they serve both languages. The drawing
helpers are those of the Diary of a Madman set. Run in this folder, then render.py."""
import math, os, random

W, H = 1600, 900
INK, DARK, GOLD, LAMP, RED, CREAM = "#14101c", "#231c2e", "#c79a4a", "#ffcf7a", "#9c3b30", "#f1e6cc"
SKIN, WOOD, WOOD2, GREEN, HAY = "#e2b793", "#6b3426", "#4a231c", "#27473f", "#d9b35a"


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
def man(coat="#2d2a38", hair="#7a5a38", hay=False, capes=False, head=True, legs="#1b1822", tail=True):
    b = rect(-34, -150, 26, 150, legs) + rect(8, -150, 26, 150, legs) + ell(-14, -4, 34, 11, INK) + ell(30, -4, 34, 11, INK)
    b += path("M-52 -300 Q0 -325 52 -300 L66 -110 Q0 -92 -66 -110 Z", coat) if tail else path("M-52 -300 Q0 -325 52 -300 L52 -145 L-52 -145 Z", coat)
    b += path("M40 -292 Q76 -230 62 -172", "none", coat, 28) + circ(60, -165, 13, SKIN) + path("M-40 -292 Q-72 -230 -62 -172", "none", coat, 28) + circ(-61, -165, 13, SKIN)
    if capes:
        b += path("M-74 -240 Q0 -330 74 -240 Q0 -222 -74 -240 Z", coat, "#4a4558", 4) + path("M-60 -272 Q0 -336 60 -272 Q0 -258 -60 -272 Z", coat, "#57516a", 4)
    b += poly([(-20, -312), (0, -262), (20, -312)], CREAM) + circ(0, -280, 4, GOLD)
    if head:
        b += circ(2, -350, 40, SKIN) + path("M-40 -352 Q-42 -398 4 -394 Q46 -396 42 -356 Q22 -378 -2 -372 Q-24 -368 -40 -352 Z", hair)
        if hay:                 # a straw-coloured mop that sticks out at the back and sides (kept low, so that it never reads as a crown)
            r = R(5)
            b += "".join(line(-26, -366 + i * 7, -50 - r.uniform(0, 12), -362 + i * 11 + r.uniform(-6, 6), "#b8934e", 5) for i in range(5))
            b += path("M-44 -340 Q-52 -402 4 -398 Q46 -398 44 -358 Q30 -372 20 -366 Q10 -380 -4 -370 Q-18 -376 -22 -358 Q-34 -362 -44 -340 Z", "#b8934e")
            b += "".join(line(x, -392, x - 10, -402 - r.uniform(0, 6), "#b8934e", 4) for x in (-22, -4, 14))
        b += circ(18, -352, 4, INK) + path("M30 -350 L46 -334 L30 -330", "none", "#b98a6a", 4) + path("M14 -320 Q24 -317 32 -321", "none", "#7a4a3a", 3)
    return b


def lady(dress="#efeaf4", hair="#3d2418", bonnet=None):
    b = path("M-30 -250 Q0 -265 30 -250 L110 0 Q0 22 -110 0 Z", dress) + path("M-92 -36 Q0 -14 92 -36", "none", "#00000022", 6)
    b += path("M-30 -248 Q-44 -310 0 -312 Q44 -310 30 -248 Z", dress) + path("M-34 -290 Q-66 -240 -44 -205", "none", dress, 22) + path("M34 -290 Q66 -240 44 -205", "none", dress, 22)
    b += circ(-44, -198, 10, SKIN) + circ(44, -198, 10, SKIN) + circ(0, -345, 34, SKIN) + path("M-36 -340 Q-40 -390 2 -386 Q44 -384 34 -334 Q24 -368 0 -364 Q-24 -362 -36 -340 Z", hair)
    b += circ(-30, -372, 16, hair) + circ(12, -346, 3.5, INK) + path("M8 -328 Q16 -324 22 -330", "none", RED, 3)
    if bonnet:
        b += path("M-42 -338 Q-52 -405 8 -398 Q50 -392 44 -362 Q10 -386 -22 -366 Z", bonnet)
    return b


def dog(col="#e9d7b0", ear="#a9763f", sit=False, collar=RED):
    """A little dog, paws at 0,0, about 150 long, facing right."""
    if sit:
        b = path("M-48 0 Q-70 -78 -6 -112 L40 -112 Q56 -60 40 0 Z", col) + ell(-34, -22, 38, 24, col) + rect(16, -70, 18, 70, col, 9) + ell(30, -3, 18, 8, col)
        b += path("M-66 -12 Q-110 -26 -96 -66", "none", col, 16) + line(2, -108, 44, -108, collar, 10)
        hx, hy = 34, -142
    else:
        b = ell(-6, -62, 64, 32, col) + "".join(rect(x, -50, 15, 50, col, 7) for x in (-58, -36, 24, 44)) + path("M-66 -74 Q-102 -100 -82 -128", "none", col, 15)
        b += line(34, -84, 58, -66, collar, 10)
        hx, hy = 62, -100
    b += circ(hx, hy, 36, col) + ell(hx + 30, hy + 10, 24, 17, col) + circ(hx + 52, hy + 6, 8, INK) + circ(hx + 12, hy - 10, 5.5, INK)
    b += path(f"M{hx-16} {hy-28} Q{hx-48} {hy-18} {hx-38} {hy+30} Q{hx-12} {hy+20} {hx-4} {hy-22} Z", ear)
    return b


def umbrella(x, y, r, col="#2a2438"):
    d = f"M{x-r} {y} Q{x} {y-r*1.05} {x+r} {y}"
    for i in range(4):
        x0 = x + r - i * r / 2
        d += f" Q{x0 - r/4} {y - r*.16} {x0 - r/2} {y}"
    return path(d + " Z", col) + line(x, y - r * .52, x, y - r * .6, col, 7) + path(f"M{x} {y-10} L{x} {y+r*1.05} q0 24 -22 18", "none", INK, 7)


def rain(seed, n=260, o=.35):
    r = R(seed)
    return "".join(line(x := r.uniform(-60, W), y := r.uniform(0, H), x + 14, y + 52, "#cfd8e8", 2.2, op(o)) for _ in range(n))


def stars(seed, n=120, y1=520, w=W):
    r = R(seed)
    return "".join(circ(r.uniform(0, w), r.uniform(0, y1), r.uniform(.8, 2.8), CREAM, op(f"{r.uniform(.25, .9):.2f}")) for _ in range(n))


def house(x, y, w, h, wall, floors, cols, seed=1, lit=.3, roof="#2c2633"):
    r = R(seed)
    b = rect(x, y - h, w, h, wall) + rect(x - 8, y - h - 18, w + 16, 22, roof) + "".join(rect(x + r.uniform(10, w - 40), y - h - 46, 18, 30, roof) for _ in range(3))
    cw, fh = w / cols, h / floors
    for i in range(floors):
        for j in range(cols):
            wx, wy = x + j * cw + cw * .24, y - h + i * fh + fh * .22
            c = LAMP if r.random() < lit else "#2f3446"
            b += rect(wx - 4, wy - 7, cw * .52 + 8, 7, "#00000044") + rect(wx, wy, cw * .52, fh * .56, c) + line(wx + cw * .26, wy, wx + cw * .26, wy + fh * .56, wall, 4)
    return b


def street_lamp(x, y, h=300):
    return glow(x, y - h, 130) + line(x, y, x, y - h + 20, INK, 9) + poly([(x - 20, y - h - 24), (x + 20, y - h - 24), (x + 14, y - h + 22), (x - 14, y - h + 22)], LAMP) + poly([(x - 26, y - h - 24), (x, y - h - 46), (x + 26, y - h - 24)], INK)


def room(wall, floor, fy=640, stripe=None):
    b = sky(wall, "#1c1620", 0, 0, W, fy + 40)
    if stripe:
        b += "".join(rect(x, 0, 14, fy, stripe, 0, op(.22)) for x in range(30, W, 90))
    b += rect(0, fy, W, H - fy, floor) + rect(0, fy - 14, W, 18, "#00000055")
    b += "".join(line(x, fy, 800 + (x - 800) * 1.7, H, "#00000033", 3) for x in range(-200, 1800, 140))
    return b


def window(x, y, w, h, s1="#7f8ca3", s2="#c0c4c8", curtain=None, extra="", frame="#d8cbb0"):
    b = rect(x - 16, y - 16, w + 32, h + 32, frame) + sky(s1, s2, x, y, w, h) + extra
    b += line(x + w / 2, y, x + w / 2, y + h, frame, 10) + line(x, y + h * .36, x + w, y + h * .36, frame, 9) + rect(x - 34, y + h + 14, w + 68, 18, frame)
    if curtain:
        b += path(f"M{x-40} {y-30} L{x+w*.22} {y-30} Q{x+w*.12} {y+h*.5} {x-14} {y+h*.7} L{x-40} {y+h*.7} Z", curtain)
        b += path(f"M{x+w+40} {y-30} L{x+w*.78} {y-30} Q{x+w*.88} {y+h*.5} {x+w+14} {y+h*.7} L{x+w+40} {y+h*.7} Z", curtain)
    return b


def table(x, y, w, h=200, top=WOOD, leg=WOOD2):
    return rect(x + 20, y, 26, h, leg) + rect(x + w - 46, y, 26, h, leg) + rect(x + 14, y + 20, w - 28, 34, leg) + rect(x, y - 8, w, 30, top, 8)


def candle(x, y, s=1.0):
    return g(glow(0, -110, 300, LAMP, .6) + rect(-11, -78, 22, 78, CREAM) + path("M0 -130 Q22 -100 0 -80 Q-22 -100 0 -130 Z", "#ffd36a") + ell(0, -93, 5, 10, "#fff3c4")
             + ell(0, 2, 46, 11, GOLD) + path("M40 -2 q34 -8 18 -28", "none", GOLD, 8), x, y, s)


def paper(x, y, w, h, rot=0, lines=6, col="#efe6cf"):
    r = R(int(x * 7 + y))
    b = rect(-w / 2, -h / 2, w, h, col, 3)
    for i in range(lines):
        yy = -h / 2 + (i + 1) * h / (lines + 1)
        b += line(-w / 2 + 12, yy, -w / 2 + 12 + r.uniform(.5, .9) * (w - 24), yy, "#6b5a4a", max(2, h / 60))
    return g(b, x, y, rot=rot)


def quill(x, y, rot=0, s=1.0, col=CREAM):
    return g(path("M0 0 Q-8 -90 24 -190 Q44 -120 8 -30 Z", col) + line(0, 14, 22, -176, "#8a7a62", 4), x, y, s, rot=rot)


def chair(x, y, col=WOOD2, s=1.0):
    return g(rect(-90, -150, 180, 26, col, 6) + rect(-82, -130, 18, 130, col) + rect(64, -130, 18, 130, col) + rect(-82, -340, 18, 200, col) + rect(-82, -340, 110, 24, col, 10)
             + rect(-82, -270, 100, 18, col), x, y, s)


def crown(x, y, s=1.0, col="#e8b94f"):
    b = poly([(-90, 0), (-104, -92), (-56, -48), (-30, -112), (0, -56), (30, -112), (56, -48), (104, -92), (90, 0)], col) + rect(-92, -2, 184, 26, col, 6)
    b += "".join(circ(a, c, 11, col) for a, c in ((-104, -96), (-30, -116), (30, -116), (104, -96))) + "".join(circ(a, 11, 8, RED) for a in (-54, 0, 54))
    return g(b, x, y, s)


def bed(x, y):
    return (rect(x, y - 130, 26, 190, WOOD2, 8) + rect(x + 480, y - 70, 24, 130, WOOD2, 8) + rect(x + 20, y - 30, 470, 54, "#7d6a58", 12)
            + path(f"M{x+150} {y-36} Q{x+300} {y-80} {x+488} {y-34} L{x+488} {y+8} L{x+150} {y+8} Z", "#5d6b55") + ell(x + 90, y - 46, 68, 28, CREAM))


def boots(x, y, s=1.0):
    def b(dx):
        return path(f"M{dx} -150 L{dx+52} -150 L{dx+54} -52 Q{dx+120} -46 {dx+118} 0 L{dx-2} 0 Z", INK) + line(dx + 14, -138, dx + 16, -50, "#8f93b0", 6) + ell(dx + 90, -24, 18, 6, "#8f93b0")
    return g(b(0) + b(120), x, y, s)


def jar(x, y, w, h, col):
    return rect(x, y - h, w, h, col, 10, op(.92)) + rect(x + w * .25, y - h - 22, w * .5, 24, GOLD, 4) + rect(x + 6, y - h + 8, 6, h - 18, "#ffffff", 3, op(.4))


def flowers(x, y, seed=3, cols=("#e8a0a8", "#f4d6d0", "#d46a7a")):
    r = R(seed)
    b = "".join(path(f"M{x} {y-70} Q{x+(dx:=r.uniform(-90,90))*.4} {y-160} {x+dx} {y-170-r.uniform(0,80)}", "none", "#4f7a50", 5) for _ in range(9))
    r = R(seed)
    for _ in range(9):
        dx = r.uniform(-90, 90); yy = y - 170 - r.uniform(0, 80)
        c = cols[r.randrange(len(cols))]
        b += "".join(circ(x + dx + 15 * math.cos(a * 1.256), yy + 15 * math.sin(a * 1.256), 14, c) for a in range(5)) + circ(x + dx, yy, 9, GOLD)
    return b + path(f"M{x-40} {y-90} L{x+40} {y-90} Q{x+54} {y-20} {x+22} {y} L{x-22} {y} Q{x-54} {y-20} {x-40} {y-90} Z", "#5a7f9c")


def bookcase(x, y, w, h, seed):
    r = R(seed)
    b = rect(x, y, w, h, WOOD2)
    for s in range(4):
        yy = y + 18 + s * (h - 24) / 4
        xx = x + 16
        while xx < x + w - 36:
            bw = r.uniform(14, 30); bh = r.uniform(.6, .9) * (h - 24) / 4
            b += rect(xx, yy + (h - 24) / 4 - 12 - bh, bw, bh, r.choice(("#6e2f2a", "#27473f", "#2f3a5e", "#8a6a38", "#4b2f4a"))) + line(xx + 3, yy + (h - 24) / 4 - bh, xx + bw - 3, yy + (h - 24) / 4 - bh, GOLD, 3)
            xx += bw + 4
        b += rect(x + 8, yy + (h - 24) / 4 - 12, w - 16, 12, WOOD)
    return b


def chandelier(x, y):
    b = line(x, 0, x, y, GOLD, 6) + path(f"M{x-170} {y+20} Q{x} {y+120} {x+170} {y+20}", "none", GOLD, 9) + ell(x, y + 90, 26, 36, GOLD)
    for dx in (-170, -110, -50, 50, 110, 170):
        yy = y + 20 + 50 * (1 - (dx / 170) ** 2)
        b += glow(x + dx, yy - 40, 60, LAMP, .8) + rect(x + dx - 5, yy - 34, 10, 36, CREAM) + ell(x + dx, yy - 44, 6, 11, "#ffd36a") + path(f"M{x+dx} {yy+8} l-9 24 l9 14 l9 -14 Z", "#cfe0f0", e=op(.8))
    return b


# ---------------------------------------------------------------- this book's own things
PALE, HCOAT, BAIZE, WIG = "#e8c6a8", "#1e2c38", "#1f5a44", "#e9e6ee"


def spade(x, y, s, col=INK):
    return g(path("M0 -50 C-10 -30 -46 -10 -46 16 C-46 44 -12 46 -3 24 L-14 50 L14 50 L3 24 C12 46 46 44 46 16 C46 -10 10 -30 0 -50 Z", col), x, y, s)


def heart(x, y, s, col="#a8242c"):
    return g(path("M0 46 C-12 26 -48 6 -48 -20 C-48 -50 -10 -52 0 -24 C10 -52 48 -50 48 -20 C48 6 12 26 0 46 Z", col), x, y, s)


def queen_face(wink=False):
    """The queen of spades: the old countess. Drawn in a 200x300 panel centred on 0,0."""
    b = rect(-100, -150, 200, 300, "#e9c86a", 8) + path("M-96 146 L-70 20 Q0 -4 70 20 L96 146 Z", "#2a2c4a") + path("M-40 24 L0 120 L40 24 Z", "#a8242c")
    b += "".join(circ(0, y, 7, GOLD) for y in (50, 74, 98))
    b += ell(0, -44, 44, 56, "#d9c2a4") + path("M-52 -40 Q-66 -118 0 -120 Q66 -118 52 -40 Q36 -90 0 -86 Q-36 -90 -52 -40 Z", WIG) + circ(-52, -26, 16, WIG) + circ(52, -26, 16, WIG)
    b += path("M-50 -112 L-58 -146 L-28 -126 L0 -150 L28 -126 L58 -146 L50 -112 Z", "#c0392b")
    b += line(-26, -56, -8, -52, "#6a4a40", 4) + line(8, -52, 26, -56, "#6a4a40", 4) + circ(-17, -42, 5, INK)
    b += (path("M8 -42 q9 7 18 0", "none", INK, 4.5) if wink else circ(17, -42, 5, INK))
    b += path("M0 -42 L-7 -16 L4 -14", "none", "#a87a60", 3.5) + (path("M-20 4 Q4 14 24 -8", "none", "#7a2f30", 5) if wink else path("M-18 4 Q0 -2 18 4", "none", "#7a2f30", 5))
    b += path("M30 40 L64 6", "none", GOLD, 6) + spade(70, -4, .34)
    return b


def card(x, y, w, kind="back", suit="spade", rot=0, wink=False):
    """kind: back, a number of pips (3, 7), "A" or "Q". w is the width; height 1.45 w."""
    s = w / 200
    b = rect(-100, -145, 200, 290, "#f6efe0", 16, 'stroke="#8a7762" stroke-width="3"')
    pip = spade if suit == "spade" else heart
    if kind == "back":
        b += rect(-84, -129, 168, 258, "#7a2634", 8) + "".join(path(f"M{-84+i*28} -129 L{min(84,-84+i*28+110)} {min(129,-129+(min(84,-84+i*28+110)-(-84+i*28))*2.3):.0f}", "none", "#c79a4a", 3) for i in range(6)) + ell(0, 0, 40, 58, "#7a2634", 'stroke="#c79a4a" stroke-width="6"')
    elif kind == "A":
        b += pip(0, 0, 1.35) + pip(-74, -112, .3) + pip(74, 112, .3)
    elif kind == "Q":
        b += g(queen_face(wink), 0, 0, .86) + pip(-80, -122, .3) + pip(80, 122, .3)
    else:
        pos = {3: [(0, -86), (0, 0), (0, 86)], 7: [(-48, -92), (48, -92), (0, -48), (-48, -6), (48, -6), (-48, 88), (48, 88)], 9: [(-48, -96), (48, -96), (-48, -34), (48, -34), (0, 0), (-48, 34), (48, 34), (-48, 96), (48, 96)]}[kind]
        b += "".join(pip(px, py, .52) for px, py in pos)
    return g(b, x, y, s, rot=rot)


def coin(x, y, r=18): return ell(x, y, r, r * .42, "#e8b94f", 'stroke="#9a7228" stroke-width="3"')
def pile(x, y, n=5, r=20): return "".join(coin(x, y - i * 7, r) for i in range(n))
def note(x, y, rot=0, col="#b9cdb0"): return g(rect(-52, -26, 104, 52, col, 4, 'stroke="#5d7a5a" stroke-width="3"') + ell(0, 0, 18, 14, "none", 'stroke="#5d7a5a" stroke-width="3"'), x, y, rot=rot)


def glass(x, y, s=1.0):
    return g(path("M-16 -90 L16 -90 L9 -44 L-9 -44 Z", "#f3df9a", e=op(.85)) + line(0, -44, 0, -8, "#e8eef2", 5) + ell(0, -4, 22, 6, "#e8eef2"), x, y, s)


def officer(coat="#25384f", hair="#3a2a22", trim=GOLD, whisk=False):
    b = man(coat, hair=hair, tail=False) + ell(-48, -296, 26, 12, trim) + ell(48, -296, 26, 12, trim) + line(-46, -170, 46, -170, trim, 10)
    b += "".join(circ(0, y, 5, trim) for y in (-245, -220, -195)) + line(-20, -312, 20, -312, "#a8242c", 10)
    if whisk:
        b += path("M8 -328 Q24 -338 42 -326", "none", hair, 8)
    return b


def hermann(coat=HCOAT, extra=""):
    return officer(coat, "#14101a", "#b9a67c") + path("M10 -366 L28 -364", "none", INK, 5) + extra


def liza(dress="#cfdbe8", hair="#1c1418", flowers_=False):
    b = lady(dress, hair)
    if flowers_:
        b += "".join(circ(x, y, 10, c) for x, y, c in ((-30, -378, "#e8a0a8"), (-10, -392, "#f4d6d0"), (14, -390, "#d46a7a"), (34, -374, "#f4d6d0")))
    return b


def countess(dress="#d8b04a", cap=True, wig=True, shut=False):
    """Sitting in a Voltaire armchair; feet at 0,0, facing right, about 400 high."""
    b = path("M-150 -420 Q-60 -470 20 -420 L30 -90 L-150 -90 Z", "#6e2634") + path("M-150 -420 Q-190 -300 -150 -200", "none", "#8a3040", 40)
    b += rect(-170, -150, 320, 80, "#6e2634", 30) + rect(-150, -80, 26, 80, WOOD2) + rect(110, -80, 26, 80, WOOD2)
    b += path("M-90 -300 Q-30 -320 20 -290 L40 -170 Q150 -180 150 -130 L160 -6 L-20 -6 Q-10 -110 -80 -140 Z", dress)
    b += path("M-60 -270 Q-10 -200 80 -190", "none", dress, 30) + circ(86, -188, 15, "#d9bfa8") + ell(150, -2, 36, 12, "#4a2c30")
    b += circ(-30, -338, 38, "#d9bfa8")
    if wig:
        b += path("M-68 -336 Q-86 -420 -30 -420 Q16 -420 10 -358 Q-8 -388 -34 -380 Q-58 -374 -68 -336 Z", WIG) + circ(-68, -322, 18, WIG)
    else:
        b += path("M-66 -344 Q-66 -384 -30 -378 Q4 -384 8 -352 Q-28 -372 -66 -344 Z", "#9a949c")
    if cap:
        b += path("M-80 -388 Q-70 -466 -12 -452 Q34 -440 24 -392 Q-26 -414 -80 -388 Z", CREAM) + "".join(circ(x, y, 12, "#e0582a") for x, y in ((-66, -404), (-38, -418), (-8, -416), (16, -400))) + path("M-76 -392 q-30 30 -16 70", "none", "#e0582a", 10)
    b += (path("M-22 -342 q9 6 18 0", "none", INK, 4) if shut else circ(-14, -342, 4.5, INK)) + path("M-6 -338 L8 -318 L-6 -314", "none", "#a87a60", 4) + path("M-22 -306 Q-10 -312 2 -304", "none", "#7a4a3a", 3.5)
    return b


def portrait(x, y, w, h, kind):
    b = ell(x, y, w / 2 + 16, h / 2 + 16, GOLD) + ell(x, y, w / 2, h / 2, "#3a3a48")
    if kind == "man":
        b += path(f"M{x-w*.34} {y+h*.42} Q{x-w*.3} {y+h*.02} {x} {y+h*.02} Q{x+w*.3} {y+h*.02} {x+w*.34} {y+h*.42} Z", "#8fb894") + circ(x, y - h * .12, w * .17, "#d9a088") + path(f"M{x-w*.2} {y-h*.14} Q{x} {y-h*.38} {x+w*.2} {y-h*.14} Q{x} {y-h*.24} {x-w*.2} {y-h*.14} Z", WIG)
        b += g(poly([(0, -16), (4, -4), (16, 0), (4, 4), (0, 16), (-4, 4), (-16, 0), (-4, -4)], "#f4f2fa"), x + w * .12, y + h * .22)
    else:
        b += path(f"M{x-w*.3} {y+h*.42} Q{x-w*.22} {y+h*.04} {x} {y+h*.04} Q{x+w*.22} {y+h*.04} {x+w*.3} {y+h*.42} Z", "#c97a9a") + circ(x, y - h * .09, w * .15, "#f0cdb4")
        b += path(f"M{x-w*.24} {y-h*.02} Q{x-w*.3} {y-h*.4} {x} {y-h*.38} Q{x+w*.3} {y-h*.4} {x+w*.24} {y-h*.02} Q{x+w*.14} {y-h*.22} {x} {y-h*.2} Q{x-w*.14} {y-h*.22} {x-w*.24} {y-h*.02} Z", WIG)
        b += circ(x + w * .16, y - h * .3, w * .07, "#c0394a") + path(f"M{x+w*.04} {y-h*.1} L{x+w*.1} {y-h*.05} L{x+w*.03} {y-h*.04}", "none", "#a87a60", 3) + circ(x - w * .05, y - h * .11, 3.5, INK) + circ(x + w * .06, y - h * .11, 3.5, INK)
    return b


def lampada(x, y):
    return line(x, y - 90, x, y, GOLD, 4) + glow(x, y - 4, 280, "#ffb85a", .6) + path(f"M{x-26} {y} L{x+26} {y} L{x+14} {y+34} L{x-14} {y+34} Z", GOLD) + path(f"M{x} {y-34} Q{x+14} {y-10} {x} {y} Q{x-14} {y-10} {x} {y-34} Z", "#ffd36a")


def icons(x, y):
    b = rect(x, y, 230, 290, WOOD2, 10) + rect(x + 12, y + 12, 206, 266, "#2a1812")
    for dx, dy, w, h in ((24, 24, 86, 120), (122, 24, 86, 120), (62, 156, 108, 112)):
        b += rect(x + dx, y + dy, w, h, GOLD, 4) + circ(x + dx + w / 2, y + dy + h * .38, w * .19, "#6b4028") + path(f"M{x+dx+12} {y+dy+h-8} Q{x+dx+w/2} {y+dy+h*.34} {x+dx+w-12} {y+dy+h-8} Z", "#7a2f30")
    return b


def screen(x, y, w=300, h=420, col="#7a8a68"):
    b = ""
    for i in range(3):
        px = x + i * w / 3
        b += rect(px, y - h + (i % 2) * 16, w / 3 - 5, h, col, 8, f'stroke="{WOOD2}" stroke-width="9"') + "".join(circ(px + w / 6 - 3 + (j % 2) * 18 - 9, y - h + 60 + j * 62, 12, "#d8c89a", op(.55)) for j in range(6))
    return b


def snow(seed, n=300, o=.8):
    r = R(seed)
    return "".join(circ(r.uniform(0, W), r.uniform(0, H), r.uniform(1.5, 6), "#f2f4fa", op(f"{r.uniform(.3, o):.2f}")) for _ in range(n))


def wheel(x, y, r=66):
    return circ(x, y, r, "none", f'stroke="{INK}" stroke-width="13"') + "".join(line(x, y, x + (r - 4) * math.cos(i * math.pi / 4), y + (r - 4) * math.sin(i * math.pi / 4), INK, 6) for i in range(8)) + circ(x, y, 11, GOLD)


def carriage(x, y, s=1.0, door_open=False):
    c = path("M-180 -270 Q-40 -300 130 -270 L150 -110 Q-30 -60 -190 -110 Z", "#1d2038") + rect(-130, -240, 90, 76, LAMP, 18) + rect(0, -240, 90, 76, LAMP, 18) + path("M130 -150 L190 -190 L190 -120", "none", INK, 12) + wheel(-120, -52) + wheel(90, -52)
    h = ell(300, -150, 100, 52, "#241a1c") + "".join(line(a, -120, a + 6, 0, "#241a1c", 18) for a in (230, 270, 350, 384)) + path("M360 -170 L420 -270 L478 -236 L420 -214 L396 -140 Z", "#241a1c") + path("M368 -186 L404 -262", "none", INK, 14) + line(160, -130, 260, -150, INK, 7)
    return g(c + h, x, y, s)


def baize(x, y, w, h=170):
    return (rect(x + 50, y + 40, 30, h, WOOD2) + rect(x + w - 80, y + 40, 30, h, WOOD2) + ell(x + w / 2, y + 22, w / 2 + 14, 80, WOOD2) + ell(x + w / 2, y, w / 2, 76, BAIZE)
            + ell(x + w / 2, y, w / 2 - 24, 60, "none", 'stroke="#c79a4a" stroke-width="3" opacity=".6"'))


def felt(): return sky("#1f6048", "#123a2c") + "".join(circ(R(i).uniform(0, W), R(i + 900).uniform(0, H), 2, "#2f7258", op(.6)) for i in range(500))


def hand(x, y, rot=0, s=1.0, sleeve="#25364a", cuff=CREAM):
    b = path("M-420 20 L-120 -4", "none", sleeve, 120) + rect(-150, -62, 46, 118, cuff, 12) + ell(-60, -4, 66, 46, SKIN)
    b += "".join(path(f"M-30 {yy} L{xx} {yy+4}", "none", SKIN, 25) for yy, xx in ((-32, 44), (-6, 62), (20, 52))) + path("M-80 24 Q-40 66 6 52", "none", SKIN, 28)
    return g(b, x, y, s, rot=rot)


def moon_window(x, y, w=300, h=380):
    return window(x, y, w, h, "#0f1838", "#33446e", None, circ(x + w * .7, y + h * .24, 38, "#f1ecd0") + glow(x + w * .7, y + h * .24, 150, "#f1ecd0", .45) + stars(7, 0), "#8a8478")


def column(x, h=640, col="#cdbf9e"):
    return rect(x, 0, 70, h, col) + "".join(line(x + 16 + i * 19, 0, x + 16 + i * 19, h, "#00000022", 5) for i in range(3)) + rect(x - 14, h - 30, 98, 34, col) + rect(x - 14, 40, 98, 30, col)


# ---------------------------------------------------------------- the pictures
def p01():
    b = room("#2f3c4a", "#3a2620", 660, "#6a7a8a") + window(1180, 90, 290, 340, "#2b3860", "#c99a8a", "#6a2c30") + window(120, 90, 290, 340, "#2b3860", "#a88a96", "#6a2c30")
    b += glow(800, 330, 600, LAMP, .45) + g(officer("#25384f", "#7a4a2a", whisk=True), 420, 760, .95) + g(officer("#5a2c34", "#2a1c18"), 1190, 760, .95, -1) + g(officer("#2c4a3c", "#c9a860"), 800, 650, .82)
    b += table(300, 620, 1000, 220, "#e9e2d0", WOOD2) + candle(560, 612, .9) + candle(1050, 612, .9)
    b += "".join(glass(x, 618) for x in (440, 680, 920, 1190)) + jar(770, 612, 54, 130, "#2f5a3a") + ell(660, 622, 60, 14, "#ffffff") + ell(900, 624, 60, 14, "#ffffff")
    b += card(1130, 622, 40, "back", rot=70) + card(1180, 630, 40, 7, "heart", 104) + pile(380, 622, 4)
    return b + g(hermann(), 1450, 850, 1.05, -1)


def p02():
    b = room("#4a2c34", "#3a2620", 660, "#a86a50") + glow(520, 420, 620, LAMP, .45) + portrait(1280, 260, 220, 290, "woman")
    b += g(chair(0, 0), 430, 800, 1.2) + g(officer("#25384f", "#b8934e", whisk=True), 470, 770, 1.1)
    b += path("M530 420 L640 430", "none", WOOD2, 11) + rect(634, 396, 36, 48, WOOD, 10) + "".join(circ(660 + i * 34 + 14 * math.sin(i), 380 - i * 38, 14 + i * 7, "#e8e4ea", op(.28)) for i in range(7))
    b += g(officer("#5a2c34", "#2a1c18"), 990, 780, .98, -1) + g(officer("#2c4a3c", "#c9a860"), 1170, 800, 1.02, -1) + g(hermann(), 1390, 820, 1.08, -1)
    return b + baize(660, 690, 360, 150) + card(780, 684, 56, "back", rot=82) + card(900, 694, 56, "A", rot=104) + candle(840, 670, .8)


def powdered(dress, s=1.0):
    b = lady(dress, WIG) + path("M-36 -360 Q-52 -470 0 -476 Q52 -470 36 -356 Q20 -388 0 -384 Q-24 -386 -36 -360 Z", WIG) + circ(-34, -352, 15, WIG) + circ(14, -470, 13, "#c0394a") + circ(-16, -460, 11, "#e8a0a8")
    b += circ(24, -336, 3.5, INK) + path("M-100 -60 Q0 -30 100 -60", "none", "#ffffff66", 10) + ell(0, -170, 108, 40, dress)
    return b


def p03():
    b = room("#c9b890", "#8a5a38", 660, "#f4e8c8") + column(110) + column(1420) + window(380, 80, 260, 440, "#8ab0d8", "#f2e0c0", "#a83a48") + window(960, 80, 260, 440, "#8ab0d8", "#f2e0c0", "#a83a48") + chandelier(800, 90)
    b += g(powdered("#e8b0c0"), 780, 830, 1.35) + g(man("#2f4a7a", hair=WIG, legs="#d9d2c0"), 500, 800, 1.1, rot=10) + path("M560 520 L660 500", "none", "#2f4a7a", 28) + circ(668, 498, 15, SKIN) + flowers(668, 590, 5)
    b += g(man("#7a3040", hair=WIG, legs="#d9d2c0"), 1130, 790, 1.0, -1) + g(man("#3a6a52", hair=WIG, legs="#d9d2c0"), 1290, 780, .9, -1) + g(powdered("#a8c0e0"), 250, 780, .85)
    return b + glow(800, 300, 520, "#fff0d0", .3)


def p04():
    b = room("#7a5a68", "#6a4428", 660, "#e8c8b0") + window(1230, 90, 250, 380, "#9ab0d0", "#e8dcc8", "#8a2f3c") + portrait(240, 250, 190, 250, "man")
    b += table(560, 600, 480, 210, WOOD, WOOD2)
    ab = rect(-130, -110, 260, 200, "none", 0, f'stroke="{WOOD2}" stroke-width="18"')
    r = R(44)
    for i in range(6):
        y = -84 + i * 31
        ab += line(-122, y, 122, y, "#c9ccd2", 4) + "".join(circ(-104 + j * 20 + (90 if j > r.randrange(2, 7) else 0), y, 11, GOLD if j % 5 else "#7a2f30") for j in range(7))
    b += g(ab, 840, 490) + paper(660, 586, 130, 34, -5, 2) + paper(990, 590, 100, 30, 8, 2)
    b += g(man("#4a5a3c", hair=WIG, legs="#d9d2c0"), 470, 800, 1.1) + path("M540 480 Q640 500 700 470", "none", "#4a5a3c", 30) + circ(704, 468, 17, SKIN)
    b += g(powdered("#c0586a"), 1240, 830, 1.2, -1) + path("M1190 520 Q1110 450 1080 410", "none", "#c0586a", 26) + circ(1076, 406, 15, SKIN)
    return b + "".join(circ(x, y, 7, INK) for x, y in ((1222, 424), (1240, 446)))


def p05():
    b = sky("#171230", "#3a2440") + glow(800, 520, 760, LAMP, .4) + bookcase(60, 90, 300, 600, 51) + bookcase(1240, 90, 300, 600, 52) + rect(0, 690, W, 210, "#2a1c20")
    sg = man("#2a1f4a", hair=WIG) + path("M-70 -300 Q-120 -150 -96 0 L-56 -20 L-40 -250 Z", "#3a2a66") + circ(2, -262, 12, "#7ad0c0") + path("M22 -368 L40 -372", "none", INK, 5) + path("M14 -318 Q28 -312 40 -324", "none", "#7a3a3a", 4)
    b += g(sg, 700, 800, 1.35) + table(840, 640, 420, 190) + candle(1180, 630, 1.1)
    b += glow(930, 520, 150, "#7affd8", .55) + path("M910 540 L950 540 L950 580 Q996 610 982 636 L878 636 Q864 610 910 580 Z", "#7ad0c0", e=op(.85)) + rect(912, 524, 36, 20, GOLD, 4)
    b += circ(1080, 604, 26, "#b8402c") + circ(1072, 596, 8, "#ffd0a0") + path("M800 470 Q880 500 902 556", "none", "#2a1f4a", 30) + circ(904, 560, 15, SKIN)
    return b + "".join(g(poly([(0, -12), (3, -3), (12, 0), (3, 3), (0, 12), (-3, 3), (-12, 0), (-3, -3)], "#fff0c0"), x, y) for x, y in ((520, 190), (640, 120), (960, 220), (1060, 140), (460, 330), (1000, 360)))


def p06():
    b = room("#8a2f3c", "#6a4428", 640, "#e8c878") + column(60, 640) + column(1470, 640) + chandelier(800, 40)
    b += g(powdered("#d8d0e8"), 320, 700, .75) + g(man("#2f4a7a", hair=WIG, legs="#d9d2c0"), 1300, 700, .78, -1) + g(man("#3a6a52", hair=WIG, legs="#d9d2c0"), 1180, 690, .72, -1)
    b += g(man("#7a5a2a", hair=WIG, legs="#d9d2c0"), 1010, 760, 1.0, -1) + g(powdered("#e8b0c0"), 560, 790, 1.02)
    b += baize(520, 620, 600, 210) + "".join(card(x, 618, 84, k, s, r) for x, k, s, r in ((690, 3, "heart", -84), (820, 7, "spade", -90), (950, "A", "spade", -96)))
    return b + pile(590, 640, 8, 24) + pile(640, 668, 6, 24) + pile(1040, 630, 3) + candle(540, 600, .75) + candle(1100, 600, .75)


def p08():
    b = room("#7a4a56", "#5a3428", 670, "#e8c0b0") + window(1260, 80, 250, 400, "#b0b8c8", "#e8e4dc", "#7a2f3c")
    b += ell(780, 300, 175, 225, GOLD) + ell(780, 300, 150, 200, "#b8ccd4") + path("M680 220 Q740 130 830 130", "none", "#ffffff", 14, op(.6))
    b += circ(790, 300, 40, "#c9b0a0", op(.6)) + path("M744 282 Q750 232 806 238 Q846 250 830 290 Q800 262 744 282 Z", WIG, e=op(.7))
    b += table(570, 560, 430, 220, "#d9b98a", "#a8845a") + jar(600, 552, 50, 66, "#c0394a") + jar(668, 552, 40, 100, "#7aa8b8") + jar(920, 552, 60, 48, "#e8d8a0") + candle(540, 552, .8)
    b += g(countess(), 450, 830, 1.12)
    b += g(lady("#4f6a5a", "#7a4a2a"), 1110, 800, .95, -1) + circ(1040, 540, 30, "#c0394a") + ell(1040, 532, 28, 10, "#e8a0a8")
    b += g(lady("#5a6a8a", "#3d2418"), 1250, 810, .92, -1) + rect(1160, 530, 66, 44, "#d9cfb0", 8) + "".join(line(1172 + i * 13, 530, 1170 + i * 15, 505, "#555", 3) for i in range(4))
    b += g(lady("#8a5a4a", "#c9a860"), 190, 780, .9)
    return b + path("M170 470 Q220 380 270 470 Z", CREAM) + "".join(path(f"M{200+i*24} 465 q{-10+i*8} 50 {-4+i*6} 90", "none", "#e0582a", 9) for i in range(3))


def p09():
    b = room("#5c6a70", "#5a3428", 670, "#d8d8c8") + window(220, 80, 400, 500, "#9aa6b8", "#e0e0dc", "#6a4050", house(240, 580, 360, 220, "#8a7a6a", 3, 4, 95, .1)) + screen(1180, 760, 330, 520)
    b += g(chair(0, 0), 420, 800, 1.1) + g(liza(), 440, 800, 1.1)
    frame = ell(0, 0, 130, 64, WOOD) + ell(0, -4, 108, 48, CREAM) + "".join(circ(x, y, 13, c) for x, y, c in ((-40, -10, "#c0394a"), (-10, 6, "#5a8a58"), (24, -14, "#c0394a"), (48, 8, "#33556a"))) + line(-70, 44, -86, 220, WOOD2, 16) + line(70, 44, 86, 220, WOOD2, 16)
    b += g(frame, 600, 590) + g(officer("#25384f", "#b8934e", whisk=True), 920, 820, 1.15, -1)
    return b + path("M860 520 Q790 520 760 480", "none", "#25384f", 30) + circ(756, 476, 16, SKIN)


def p10():
    b = room("#6a5a48", "#4a2c28", 670, "#e8d8a8") + window(1100, 90, 300, 400, "#7a8494", "#b8bcc0", "#6a3a40", "".join(path(f"M1120 {160+i*70} q80 -30 160 0 t120 0", "none", "#e8ecf0", 5, op(.7)) for i in range(4))) + portrait(240, 260, 200, 260, "man")
    b += g(countess(), 480, 840, 1.15) + table(660, 640, 200, 180) + jar(690, 630, 60, 40, GOLD) + candle(820, 630, .75)
    b += g(chair(0, 0, "#8a6a40"), 970, 820, 1.0, -1) + g(liza("#a8b8c8"), 950, 810, 1.05, -1)
    b += path("M890 500 L860 560 L900 590 L940 540 Z", "#efe6cf") + path("M900 590 L860 560 L810 585 L850 620 Z", "#e3d8bc")
    return b + g(dog("#d9c8a8", "#8a6a48", sit=True), 240, 860, .9)


def p11():
    b = sky("#2a2832", "#14101a") + rect(0, 680, W, 220, "#33241e") + glow(620, 420, 520, "#ffb860", .5) + window(1130, 150, 230, 280, "#141a30", "#2c3350", None, snow(111, 0), "#6a5a48")
    b += screen(60, 790, 380, 560, "#6a6a5a") + rect(520, 520, 330, 200, WOOD, 10) + "".join(rect(536, 536 + i * 60, 298, 50, WOOD2, 6) + circ(685, 561 + i * 60, 8, GOLD) for i in range(3))
    b += rect(640, 430, 90, 90, WOOD2, 8) + rect(650, 440, 70, 70, "#8fa0b0", 4) + candle(580, 520, .9)
    b += rect(1020, 640, 520, 70, "#5a6b55", 14) + rect(1010, 560, 28, 220, "#8a3a2c") + rect(1520, 600, 28, 180, "#8a3a2c") + ell(1100, 636, 70, 30, CREAM)
    b += g(liza("#7a8a9a"), 920, 820, 1.1) + path("M886 500 Q920 478 938 452", "none", "#7a8a9a", 24) + circ(936, 462, 14, SKIN) + path("M952 480 q8 14 0 24 q-8 -10 0 -24", "#a8d0f0")
    return b


def p12():
    b = sky("#6a7486", "#b8bcc4") + house(0, 900, 430, 640, "#8a7a70", 4, 3, 121, .12) + house(1180, 900, 430, 600, "#7a746c", 4, 3, 122, .12) + house(450, 640, 700, 390, "#948470", 3, 5, 123, .1)
    b += rect(430, 640, 750, 260, "#6a6874") + snow(12, 130, .6)
    b += g(hermann("#1c2430"), 800, 820, .78) + path("M772 530 L826 530 L816 504 L782 504 Z", INK) + path("M768 576 Q800 596 834 576 L826 550 Q800 566 776 550 Z", "#6a4a30")
    # the window above, seen from inside
    b += rect(0, 0, 90, H, "#3c2c34") + rect(1510, 0, 90, H, "#3c2c34") + rect(0, 0, W, 60, "#3c2c34") + rect(0, 780, W, 120, "#d8cbb0") + rect(505, 0, 22, 780, "#d8cbb0")
    b += path("M60 40 L330 40 Q230 420 90 640 L60 640 Z", "#7a3a48") + path("M1540 40 L1290 40 Q1380 420 1510 640 L1540 640 Z", "#7a3a48")
    b += g(liza("#d8dce8"), 320, 1080, 1.9) + ell(520, 780, 140, 46, WOOD) + ell(520, 772, 116, 34, CREAM) + "".join(circ(x, 772, 12, c) for x, c in ((480, "#c0394a"), (520, "#5a8a58"), (556, "#33556a")))
    return b


def p13():
    b = sky("#232a3a", "#141620") + rect(0, 660, W, 240, "#3a2a22") + glow(760, 520, 520, LAMP, .5) + window(1200, 120, 240, 300, "#0f1830", "#26335a", None, snow(131, 0), "#6a5a48")
    b += g(chair(0, 0), 470, 820, 1.15) + g(hermann(), 490, 810, 1.12) + table(560, 620, 640, 220) + candle(660, 612, 1.0)
    b += "".join(pile(x, 612, n, 28) for x, n in ((880, 11), (945, 8), (1010, 5))) + note(800, 616, -6) + note(808, 600, 5) + paper(1110, 600, 130, 50, 4, 4)
    b += path("M530 500 Q640 560 780 590", "none", HCOAT, 34) + circ(786, 592, 18, PALE)
    return b + rect(90, 160, 280, 14, WOOD) + "".join(rect(110 + i * 38, 70 + (i % 3) * 12, 30, 90 - (i % 3) * 12, c) for i, c in enumerate(("#6e2f2a", "#27473f", "#2f3a5e", "#8a6a38", "#4b2f4a", "#27473f")))


def p14():
    b = sky("#12183a", "#4a3a5a") + stars(141, 90, 250) + house(250, 640, 1100, 480, "#8a7a68", 3, 9, 142, .97) + poly([(240, 160), (800, 60), (1360, 160)], "#8a7a68") + "".join(rect(x, 220, 34, 420, "#c9bc9e") for x in (520, 650, 930, 1060))
    b += rect(720, 460, 160, 180, "#ffe0a0", 60) + glow(800, 540, 330, LAMP, .6) + rect(0, 640, W, 260, "#c8ccd8") + "".join(path(f"M0 {720+i*60} Q800 {690+i*70} 1600 {730+i*55}", "none", "#9aa0b4", 5) for i in range(3))
    b += carriage(420, 790, .8) + carriage(1180, 760, .65) + street_lamp(180, 760, 360) + street_lamp(1500, 760, 360)
    b += g(man("#3a2a22", hair=INK) + path("M-60 -300 Q0 -330 60 -300 L74 -90 L-74 -90 Z", "#4a3626"), 760, 660, .45) + g(lady("#c97a9a"), 860, 660, .45, -1)
    b += g(hermann("#161c28", path("M-34 -386 L40 -386 L30 -420 L-24 -420 Z", INK)), 800, 880, .9)
    return b + snow(14, 240)


def p15():
    b = sky("#1a1440", "#0c0a20") + stars(151, 160, 900) + glow(800, 560, 640, "#e8b94f", .35)
    b += baize(220, 660, 1160, 220)
    r = R(152)
    b += "".join(pile(r.uniform(420, 620), r.uniform(650, 700), r.randrange(4, 12), 26) for _ in range(9)) + "".join(note(r.uniform(960, 1180), r.uniform(630, 690), r.uniform(-30, 30)) for _ in range(14))
    for i, (x, y, rot) in enumerate(((240, 220, -24), (440, 380, 12), (620, 160, -8), (990, 190, 18), (1180, 370, -14), (1370, 210, 22), (800, 330, 4))):
        b += card(x, y, 130, ["back", 7, "back", 3, "back", "A", "back"][i], "heart" if i % 3 == 0 else "spade", rot)
    return b + "".join(coin(r.uniform(200, 1400), r.uniform(60, 560), r.uniform(12, 24)) for _ in range(26))


def p16():
    b = sky("#5a6076", "#a8a8b4") + house(0, 660, 640, 560, "#8a7462", 4, 5, 161, .2) + rect(180, 380, 220, 280, "#3a2418", 16) + rect(200, 400, 180, 260, "#ffd890", 10)
    b += rect(0, 660, W, 240, "#d0d2de") + carriage(960, 830, 1.35)
    b += g(countess("#7a5a8a"), 600, 800, .62) + g(man("#2f4a3a", hair=WIG), 460, 810, .9) + g(man("#2f4a3a", hair=WIG), 720, 810, .9, -1)
    b += g(liza("#8a9ab0"), 1330, 860, 1.02, -1) + g(hermann("#161c28", path("M-34 -386 L40 -386 L30 -420 L-24 -420 Z", INK)), 1500, 870, 1.05, -1)
    b += path("M1450 600 L1390 640", "none", "#161c28", 26) + g(rect(-34, -22, 68, 44, "#f6efe0") + path("M-34 -22 L0 6 L34 -22", "none", "#b9a98f", 3) + circ(0, 8, 8, "#a8242c"), 1368, 652, rot=-14)
    return b + snow(16, 170, .7)


def writing_room():
    b = sky("#2c2a40", "#171220") + rect(0, 680, W, 220, "#3a281e") + glow(920, 420, 520, LAMP, .5) + window(1190, 110, 260, 340, "#0f1830", "#2c3860", "#6a3a48", snow(171, 0))
    return b + screen(70, 780, 330, 500, "#5a6a68")


def p17():
    b = writing_room() + g(chair(0, 0), 560, 830, 1.15) + g(liza("#b8c4dc"), 600, 820, 1.15) + table(650, 620, 480, 220) + candle(1060, 612, 1.0)
    b += paper(830, 604, 220, 54, -4, 4) + quill(800, 584, -34, .8) + jar(950, 612, 46, 50, "#2f3a5e") + path("M630 500 Q720 560 800 588", "none", "#b8c4dc", 24) + circ(804, 590, 15, SKIN)
    return b + "".join(g(path("M-24 -10 L0 -26 L28 -6 L12 22 L-18 16 Z", "#e8dfc6"), x, y, rot=a) for x, y, a in ((500, 860, 20), (880, 860, -30), (990, 876, 70), (1140, 850, 10), (760, 878, 140)))


def p17b():
    b = room("#7a6a78", "#5a3428", 670, "#e8d0d0") + window(160, 90, 300, 380, "#a8b4c8", "#e8e4dc", "#8a4a5a") + screen(1230, 770, 300, 500)
    b += g(liza("#b8c4dc"), 620, 840, 1.3) + g(lady("#7a8a4a", "#8a4a22", bonnet="#d96a7a"), 1000, 840, 1.25, -1)
    b += ell(1160, 720, 100, 90, "#e8a0b0") + ell(1160, 650, 104, 26, "#c97a8a") + line(1060, 700, 1100, 560, "#c97a8a", 8) + path("M1070 700 Q1100 560 1160 640", "none", "#c97a8a", 8)
    b += path("M940 540 Q870 560 810 548", "none", "#7a8a4a", 26) + path("M670 530 Q730 570 770 550", "none", "#b8c4dc", 26) + g(rect(-38, -24, 76, 48, "#f6efe0") + circ(0, 4, 9, "#a8242c"), 792, 548, rot=8)
    return b + circ(772, 550, 15, SKIN) + circ(814, 546, 15, SKIN)


def p18():
    b = sky("#0e1530", "#3a3c5c") + house(380, 700, 880, 600, "#3c3850", 4, 7, 181, .04) + rect(760, 520, 130, 180, "#15101a", 50) + rect(0, 700, W, 200, "#b8bed0")
    b += house(0, 700, 300, 380, "#2c2a40", 3, 3, 182, 0) + house(1340, 700, 300, 420, "#2c2a40", 3, 3, 183, 0)
    b += street_lamp(430, 830, 480) + g(hermann("#10141e", path("M-34 -386 L40 -386 L30 -420 L-24 -420 Z", INK)), 560, 850, 1.1)
    b += path("M520 580 Q440 600 480 540", "none", "#10141e", 28) + circ(486, 530, 38, GOLD) + circ(486, 530, 30, CREAM) + line(486, 530, 486, 508, INK, 4) + line(486, 530, 468, 520, INK, 5)
    b += "".join(path(f"M{x} {y} q160 -30 320 10", "none", "#e8ecf8", 3, op(.4)) for x, y in ((80, 260), (700, 160), (1000, 420), (300, 640)))
    return b + snow(18, 520, .9)


def bedroom(light=True):
    b = room("#4a3a30", "#2c1c16", 660)
    r = R(190)
    for x in range(60, 1600, 150):
        b += path(f"M{x} 40 q40 80 0 160 q-40 80 0 160 q40 80 0 160", "none", "#8a8a6a", 4, op(.35)) + "".join(circ(x + 40, 90 + i * 130, 11, "#b8845a", op(.3)) for i in range(4))
    return b


def p19():
    b = bedroom() + icons(120, 90) + lampada(450, 200) + portrait(700, 250, 200, 270, "man") + portrait(990, 250, 200, 270, "woman")
    b += "".join(rect(x, 480, 160, 18, WOOD) for x in (620,)) + rect(640, 498, 16, 160, WOOD2) + rect(744, 498, 16, 160, WOOD2)
    b += rect(660, 410, 80, 70, GOLD, 8) + circ(700, 440, 24, CREAM) + line(700, 440, 700, 424, INK, 4) + line(700, 440, 712, 446, INK, 4) + ell(630, 466, 14, 18, "#e8eef2") + ell(780, 466, 14, 18, "#e8eef2")
    b += g(countess("#d8b04a", shut=True), 1080, 840, 1.1) + screen(1330, 780, 260, 520, "#4a5a44")
    return b + g(hermann(), 1480, 780, .8, -1) + rect(1495, 260, 105, 520, "#241812")


def p20():
    b = bedroom() + icons(120, 90) + lampada(450, 200)
    b += ell(960, 300, 185, 240, GOLD) + ell(960, 300, 160, 212, "#6a7a80") + circ(975, 300, 46, "#c9b0a0", op(.65)) + path("M925 290 Q928 238 984 244 Q1022 256 1012 292 Q970 270 925 290 Z", "#9a949c", e=op(.7))
    b += table(760, 580, 420, 210, "#8a5a3c", WOOD2) + candle(1130, 572, .85) + jar(800, 572, 46, 70, "#7a4a6a")
    b += g(ell(0, 0, 56, 46, WIG) + circ(-40, 20, 20, WIG) + circ(40, 20, 20, WIG) + rect(-8, 36, 16, 50, WOOD) + ell(0, 88, 36, 8, WOOD), 900, 484)
    b += g(countess(cap=False, wig=False), 620, 840, 1.2)
    b += g(lady("#6a6058", "#8a8480", bonnet=CREAM), 300, 800, .95) + g(lady("#58606a", "#7a7470", bonnet=CREAM), 1340, 800, .95, -1)
    return b + path("M200 860 q60 -80 150 -20 q90 -60 150 20 Z", "#d8b04a") + "".join(line(R(i).uniform(480, 800), 860 + R(i + 5).uniform(-14, 14), R(i).uniform(480, 800) + 22, 856, "#c9ccd2", 3) for i in range(16))


def p21():
    b = bedroom() + moon_window(150, 100, 280, 360) + lampada(760, 190)
    b += g(countess("#e8e0d0", wig=False), 560, 840, 1.2) + g(hermann(), 1060, 850, 1.2, -1)
    return b + path("M1180 850 L1560 870 L1420 900 L1120 880 Z", "#00000066") + g(hermann("#000000"), 1330, 800, 1.55, -1, e=op(.28))


def p22():
    b = bedroom() + lampada(820, 170) + portrait(1280, 260, 190, 250, "woman")
    b += g(countess("#e8e0d0", wig=False), 520, 840, 1.25)
    kneel = (path("M-30 -220 Q20 -236 50 -210 L70 -90 L-40 -80 Z", HCOAT) + path("M-30 -90 L60 -60 L40 -6", "none", "#14101a", 34) + path("M-30 -90 L-90 -6 L-170 -6", "none", "#14101a", 34)
             + circ(20, -268, 40, PALE) + path("M-22 -270 Q-24 -318 22 -312 Q64 -314 60 -274 Q40 -296 16 -290 Q-6 -286 -22 -270 Z", INK) + circ(40, -270, 4, INK) + ell(-20, -222, 26, 12, "#b9a67c")
             + path("M30 -200 Q110 -190 120 -250", "none", HCOAT, 28) + circ(122, -258, 14, PALE) + path("M10 -190 Q100 -160 128 -232", "none", HCOAT, 28) + circ(130, -240, 14, PALE))
    return b + g(kneel, 960, 840, 1.25, -1)


def p23():
    b = sky("#2c2c44", "#171224") + rect(0, 680, W, 220, "#33241e") + glow(700, 440, 520, LAMP, .45) + window(1170, 110, 260, 340, "#0f1830", "#2c3860", "#6a3a48", snow(231, 40, .7))
    b += screen(80, 780, 330, 500, "#5a6a68") + g(chair(0, 0), 700, 830, 1.2) + g(liza("#f2eef8", flowers_=True), 740, 820, 1.2)
    b += path("M706 500 L784 540", "none", SKIN, 22) + path("M774 500 L696 540", "none", SKIN, 22) + table(900, 640, 220, 190) + candle(1010, 632, 1.0)
    return b + ell(470, 780, 80, 24, "#8a9ab0") + path("M410 776 Q470 700 530 776 Z", "#8a9ab0")


def dancer(x, y, s, coat, dress):
    return g(officer(coat, "#2a1c18"), x - 66, y, s) + g(liza(dress, flowers_=True), x + 58, y + 6, s, -1) + path(f"M{x-44} {y-245*s} L{x+30} {y-228*s}", "none", coat, 22)


def p24():
    b = room("#6a4a68", "#9a6a38", 640, "#f0d8a0")
    for x in (80, 420, 1000, 1340):
        b += path(f"M{x} 640 L{x} 220 Q{x+90} 110 {x+180} 220 L{x+180} 640 Z", "#202448") + line(x + 90, 160, x + 90, 640, CREAM, 8) + rect(x - 24, 200, 22, 440, CREAM)
    b += chandelier(800, 90) + dancer(340, 740, .8, "#5a2c34", "#e8a0b0") + dancer(1280, 750, .82, "#2c4a3c", "#a8c0e0")
    b += g(officer("#25384f", "#b8934e", whisk=True), 690, 840, 1.15) + g(liza("#f6f2fa", flowers_=True), 920, 846, 1.15, -1)
    return b + path("M740 560 Q800 590 880 550", "none", "#25384f", 30) + circ(882, 548, 16, SKIN)


def p25():
    b = writing_room() + rect(560, 90, 330, 610, WOOD2) + rect(580, 110, 290, 590, "#0c0a12") + poly([(580, 700), (870, 700), (1010, 800), (500, 800)], "#00000055")
    b += poly([(870, 110), (940, 150), (940, 760), (870, 700)], WOOD) + g(hermann(), 720, 710, 1.12)
    b += g(chair(0, 0), 1130, 840, 1.15, -1) + g(liza("#f2eef8", flowers_=True), 1110, 830, 1.18, -1) + table(1300, 650, 220, 190) + candle(1410, 642, 1.0)
    return b


def p26():
    b = sky("#3a3c54", "#1c1826") + rect(0, 700, W, 200, "#3a2a24") + window(520, 80, 560, 520, "#6a7aa0", "#f0c8b0", None, house(540, 600, 520, 190, "#5a5068", 3, 6, 261, .05))
    sit = (rect(-50, -140, 150, 38, "#14101a", 14) + rect(70, -130, 36, 140, "#14101a", 12) + ell(102, 10, 36, 13, INK) + path("M-60 -310 Q0 -335 52 -300 L44 -118 L-66 -118 Z", HCOAT) + ell(-50, -300, 26, 12, "#b9a67c") + ell(46, -296, 26, 12, "#b9a67c")
           + path("M-52 -262 L50 -218", "none", HCOAT, 34) + path("M50 -264 L-44 -214", "none", "#263848", 34) + circ(0, -362, 42, PALE) + path("M-42 -362 Q-46 -414 4 -408 Q46 -410 42 -372 Q24 -390 8 -380 Q18 -368 6 -362 Q-14 -386 -42 -362 Z", INK)
           + line(8, -374, 34, -366, INK, 6) + circ(22, -358, 4.5, INK) + path("M30 -354 L48 -334 L32 -332", "none", "#b98a6a", 4) + line(14, -318, 36, -320, "#7a4a3a", 4))
    b += g(sit, 800, 720, 1.18) + g(liza("#f2eef8"), 300, 850, 1.2) + table(1180, 660, 230, 190)
    b += rect(1285, 624, 22, 36, CREAM) + ell(1296, 664, 40, 10, GOLD) + path("M1296 622 q-20 -30 4 -60 q-14 -30 10 -66", "none", "#e8e4ea", 6, op(.45))
    return b + glow(800, 260, 620, "#ffd8c0", .3)


def p27():
    b = sky("#171018", "#2c2028")
    for i in range(13):
        a = i * .62
        x = 800 + 210 * math.cos(a)
        y = 860 - i * 60
        b += poly([(800, y), (x, y - 22 + 26 * math.sin(a)), (x + 130 * math.cos(a + .6), y - 40 + 26 * math.sin(a + .6)), (800, y - 30)], "#6a4a34" if math.sin(a) > -.2 else "#4a3226", 'stroke="#2a1a14" stroke-width="4"')
    b += rect(778, 60, 44, 820, "#3a2418") + glow(1010, 430, 430, LAMP, .6) + g(hermann(), 990, 720, 1.1, -1) + candle(902, 520, .7) + path("M958 470 L910 520", "none", HCOAT, 26)
    ghost = man("#9a86b8", hair=WIG, legs="#b8a8d0") + path("M-30 -392 L34 -398 L10 -424 Z", "#6a5a8a")
    return b + g(ghost, 470, 560, .95, e=op(.3)) + "".join(rect(x, 0, 90, H, "#241810") for x in (0, 1510)) + "".join(line(x, 0, x, H, "#4a3426", 6) for x in (60, 1540))


def p28():
    b = sky("#241c22", "#3a2a24")
    for x in (80, 460, 1050, 1430):
        b += path(f"M{x} 900 L{x} 220 Q{x+55} 60 {x+110} 220 L{x+110} 900 Z", "#4a3a34") + "".join(line(x + 30 + i * 25, 180, x + 30 + i * 25, 900, "#00000033", 5) for i in range(3))
    b += rect(600, 80, 400, 330, GOLD, 120) + rect(624, 104, 352, 282, "#5c2a30", 104) + line(800, 130, 800, 360, GOLD, 12) + line(710, 200, 890, 200, GOLD, 12) + glow(800, 260, 420, LAMP, .35)
    # the bier
    b += poly([(430, 620), (1170, 620), (1230, 900), (370, 900)], "#2a0f18") + poly([(470, 560), (1130, 560), (1170, 640), (430, 640)], "#4a1a28") + line(430, 640, 1170, 640, GOLD, 10)
    b += poly([(520, 470), (1100, 470), (1070, 570), (550, 570)], "#5a3220") + poly([(540, 470), (1080, 470), (1060, 500), (560, 500)], "#e8e4ea") + path("M640 480 Q820 430 1050 480 Z", "#f4f2fa")
    b += circ(620, 460, 30, "#d9c4b0") + path("M586 462 Q584 420 626 424 Q660 428 652 454 Q624 438 586 462 Z", CREAM) + path("M612 458 q8 5 16 0", "none", INK, 3) + ell(760, 462, 26, 12, "#d9c4b0")
    for x in (350, 480, 1120, 1250):
        b += line(x, 900, x, 420, GOLD, 12) + candle(x, 420, .75)
    b += g(man("#14121a", hair="#8a8480"), 150, 880, 1.0) + g(lady("#14121a", bonnet="#14121a"), 270, 890, .95) + g(man("#14121a", hair="#c9a860"), 1460, 880, 1.0, -1) + g(lady("#1c1822", bonnet="#14121a"), 1360, 890, .95, -1)
    return b


def p30():
    b = room("#22304c", "#1c1a26", 660) + moon_window(180, 90, 330, 420) + poly([(180, 520), (510, 520), (900, 900), (420, 900)], "#7a90c0", op(.22))
    b += bed(960, 680) + g(man("#d8d4c8", hair=INK, tail=False), 1240, 700, .85, -1)
    b += rect(620, 80, 250, 570, "#14162a") + glow(780, 420, 480, "#dfe8ff", .5)
    gh = path("M-40 -310 Q0 -336 40 -310 L110 0 Q60 -26 30 4 Q0 -26 -34 4 Q-66 -26 -110 0 Z", "#eef0fa") + circ(6, -360, 36, "#d8dcec") + path("M-36 -364 Q-44 -430 12 -426 Q56 -418 42 -362 Q20 -396 -36 -364 Z", "#f6f6ff")
    gh += circ(-4, -364, 4, INK) + circ(22, -364, 4, INK) + path("M0 -338 Q10 -342 22 -338", "none", "#6a6a8a", 3) + path("M-30 -290 Q10 -220 60 -236", "none", "#eef0fa", 24) + ell(-26, 6, 30, 10, "#b8bcd0") + ell(40, 6, 30, 10, "#b8bcd0")
    return b + g(gh, 740, 780, 1.28, e=op(.9))


def p31():
    b = sky("#141030", "#3a1c44") + stars(311, 120, 900)
    # the three as a flower, the seven as a Gothic gateway, the ace as a spider
    b += path("M330 900 Q300 700 350 520", "none", "#3a6a48", 22) + ell(260, 700, 80, 30, "#3a6a48", 'transform="rotate(-30 260 700)"') + ell(420, 640, 80, 30, "#3a6a48", 'transform="rotate(34 420 640)"')
    b += "".join(ell(350 + 120 * math.cos(i * math.pi / 4), 400 + 120 * math.sin(i * math.pi / 4), 78, 46, "#c0486a" if i % 2 else "#e8809a", f'transform="rotate({i*45} {350+120*math.cos(i*math.pi/4):.0f} {400+120*math.sin(i*math.pi/4):.0f})"') for i in range(8)) + card(350, 400, 120, 3, "heart")
    b += path("M640 900 L640 400 Q660 180 800 100 Q940 180 960 400 L960 900 L900 900 L900 410 Q890 260 800 180 Q710 260 700 410 L700 900 Z", "#8a8aa8") + "".join(poly([(x - 20, y), (x, y - 80), (x + 20, y)], "#a8a8c8") for x, y in ((670, 390), (800, 130), (930, 390))) + circ(800, 270, 46, "#2c2450", 'stroke="#a8a8c8" stroke-width="10"') + card(800, 560, 130, 7)
    b += line(1250, 0, 1250, 330, "#c9ccd2", 3) + "".join(path(f"M1250 450 Q{1250+d*150} {450+k*70-90} {1250+d*(230+abs(k-1.5)*20)} {450+k*110}", "none", INK, 18) + path(f"M1250 450 Q{1250+d*150} {450+k*70-90} {1250+d*(230+abs(k-1.5)*20)} {450+k*110}", "none", "#7a6a9a", 6) for d in (-1, 1) for k in range(4))
    b += ell(1250, 500, 130, 150, "#171226", 'stroke="#7a6a9a" stroke-width="6"') + circ(1250, 350, 56, "#171226", 'stroke="#7a6a9a" stroke-width="6"') + spade(1250, 500, 1.5, "#f6efe0") + circ(1230, 342, 10, "#ffcf7a") + circ(1270, 342, 10, "#ffcf7a")
    return b


def salon(wall="#2f4a44"):
    b = room(wall, "#5a3428", 640, "#c79a4a") + column(50) + column(1480) + chandelier(800, 50)
    return b + rect(240, 140, 230, 320, GOLD) + rect(260, 160, 190, 280, "#3a2c34") + rect(1130, 140, 230, 320, GOLD) + rect(1150, 160, 190, 280, "#3a2c34")


def cheka(smile=True):
    b = man("#3a2a30", hair="#e8e8ee") + circ(2, -352, 42, SKIN) + path("M-44 -346 Q-50 -404 4 -398 Q48 -400 44 -358 Q22 -388 -2 -380 Q-30 -374 -44 -346 Z", "#e8e8ee") + path("M6 -362 q9 -7 18 0", "none", INK, 4) + path("M30 -350 L46 -334 L30 -330", "none", "#b98a6a", 4)
    return b + (path("M4 -326 Q22 -306 40 -328", "none", "#8a3a3a", 5) if smile else path("M8 -320 L36 -320", "none", "#8a3a3a", 5))


def p32():
    b = salon() + g(cheka(), 800, 740, 1.15) + g(officer("#5a2c34", "#c9a860"), 360, 760, 1.0) + g(man("#2a3050", hair="#8a8480"), 500, 740, .95) + g(man("#1c2a22", hair=INK), 1130, 750, .98, -1) + g(officer("#2c4a3c", "#2a1c18"), 1290, 770, 1.02, -1)
    b += baize(380, 640, 840, 200) + "".join(card(x, y, 50, "back", rot=a) for x, y, a in ((540, 630, 80), (610, 660, 96), (990, 628, 100), (1060, 658, 84), (700, 610, 90), (900, 612, 88))) + card(800, 636, 70, "back", rot=4) + pile(760, 690, 7, 24) + pile(850, 694, 5, 24)
    return b + candle(470, 620, .8) + candle(1130, 620, .8) + g(hermann(), 120, 880, 1.15)


def p33():
    b = felt() + glow(800, 260, 800, LAMP, .35)
    b += card(520, 440, 260, 9, "heart", -5) + card(1060, 440, 260, 3, "spade", 5) + card(800, 740, 200, 3, "heart", 0)
    b += note(990, 770, -12) + note(1020, 745, 8) + note(1050, 790, 2) + hand(600, 770, 4, 1.0, HCOAT) + candle(190, 330, 1.2) + candle(1430, 330, 1.2)
    return b + "".join(line(R(i).uniform(520, 700), 860 + i * 4, R(i).uniform(780, 900), 858 + i * 4, "#e8f0e8", 4, op(.4)) for i in range(4))


def p34():
    b = felt() + glow(800, 300, 800, LAMP, .35)
    face = rect(-76, -110, 152, 220, "#e9c86a", 8) + path("M-70 108 L-50 20 Q0 0 50 20 L70 108 Z", "#8a2f3c") + circ(0, -34, 36, SKIN) + path("M-40 -36 Q-46 -88 0 -86 Q46 -88 40 -36 Q20 -64 0 -60 Q-20 -64 -40 -36 Z", "#8a5a28") + path("M-44 -74 Q0 -116 44 -74 Z", "#2f5a7a") + path("M26 -92 q40 -30 44 8", "none", "#c0394a", 9) + circ(-12, -36, 4, INK) + circ(14, -36, 4, INK) + line(48, 100, 62, -20, GOLD, 8)
    b += g(rect(-100, -145, 200, 290, "#f6efe0", 16, 'stroke="#8a7762" stroke-width="3"') + face + heart(-80, -122, .3) + heart(80, 122, .3), 520, 420, 1.3, rot=-4)
    b += card(1060, 420, 260, 7, "spade", 5) + card(800, 740, 200, 7, "heart")
    b += note(1000, 760, -12) + note(1030, 735, 8) + note(1060, 780, 2) + note(1110, 745, -6) + note(1140, 800, 14) + pile(1220, 790, 9, 28) + pile(1280, 810, 6, 28) + hand(600, 770, 4, 1.0, HCOAT)
    return b + candle(190, 330, 1.2) + candle(1430, 330, 1.2)


def p35():
    b = salon("#3a2438")
    r = R(351)
    for row, (y, s) in enumerate(((640, .72), (700, .85))):
        for i in range(11 - row):
            x = 110 + i * 140 + row * 60 + r.uniform(-20, 20)
            if 640 < x < 960 and row:
                continue
            c = r.choice(("#2a3050", "#5a2c34", "#2c4a3c", "#34303f", "#4a3a28"))
            b += g(officer(c, r.choice(("#2a1c18", "#c9a860", "#8a8480"))) if r.random() < .6 else man(c, hair=r.choice(("#8a8480", "#e8e8ee", "#3a2a22"))), x, y + r.uniform(-12, 12), s, 1 if x < 800 else -1)
    b += g(hermann(), 440, 840, 1.25) + g(cheka(), 1160, 840, 1.25, -1)
    b += baize(460, 660, 680, 200) + card(640, 660, 74, "back", rot=-14) + "".join(note(660 + (i % 3) * 30, 668 - i * 12, (i * 23) % 40 - 20) for i in range(8)) + card(940, 650, 66, "back", rot=78) + candle(520, 630, .8) + candle(1080, 630, .8)
    return b


def p36():
    b = felt() + glow(800, 430, 760, LAMP, .4) + ell(800, 470, 330, 430, "#00000055") + card(800, 450, 520, "Q", "spade", -3, wink=True)
    b += card(250, 640, 190, "A", "spade", -28) + card(1370, 300, 170, 3, "heart", 22) + card(1330, 690, 170, 7, "spade", -16)
    return b + note(220, 250, -20) + note(300, 300, 14) + note(1180, 830, 8) + pile(180, 820, 6, 28)


def p37():
    b = sky("#8a928a", "#5a625c") + rect(0, 650, W, 250, "#6a5a48") + rect(0, 636, W, 18, "#00000044") + "".join(line(x, 650, 800 + (x - 800) * 1.7, H, "#00000033", 3) for x in range(-200, 1800, 140))
    b += rect(1030, 90, 300, 330, "#d8d8cc") + sky("#c8d4e0", "#f0ead8", 1048, 108, 264, 294) + "".join(line(x, 108, x, 402, "#3a3a3a", 12) for x in (1100, 1180, 1260)) + line(1048, 250, 1312, 250, "#3a3a3a", 10)
    b += poly([(1048, 420), (1312, 420), (900, 900), (430, 900)], "#fff6dc", op(.2)) + rect(120, 100, 210, 560, "#4a4a44") + rect(190, 190, 70, 50, "#c9ccd2", 6)
    b += bed(560, 700) + g(man("#c9bfa8", hair="#14101a", legs="#a89e88", tail=False), 800, 760, 1.05) + path("M838 450 Q890 480 850 410", "none", "#c9bfa8", 26) + circ(848, 404, 14, PALE)
    return b + card(1180, 790, 86, 3, "heart", -18) + card(1290, 812, 86, 7, "spade", 6) + card(1400, 788, 86, "Q", "spade", 22)


PICTURES = {"01_card_night": p01, "02_tomsky_tells": p02, "03_paris_court": p03, "04_husband_abacus": p04, "05_saint_germain": p05, "06_versailles_faro": p06,
            "08_dressing_room": p08, "09_embroidery_frame": p09, "10_reading_aloud": p10, "11_liza_room": p11, "12_officer_window": p12, "13_hermann_savings": p13,
            "14_lit_house": p14, "15_hermann_dream": p15, "16_note_carriage": p16, "17_liza_writing": p17, "17b_shop_girl": p17b, "18_waiting_snow": p18,
            "19_bedchamber": p19, "20_countess_mirror": p20, "21_stranger": p21, "22_kneeling": p22, "23_liza_ball_dress": p23, "24_mazurka": p24,
            "25_hermann_enters": p25, "26_window_napoleon": p26, "27_secret_stair": p27, "28_funeral": p28, "30_apparition": p30, "31_three_seven_ace": p31,
            "32_salon": p32, "33_first_stake": p33, "34_second_night": p34, "35_third_night": p35, "36_queen_card": p36, "37_hospital": p37}


def cover(title_lines, author, sub):
    """3000x3000: a snowy Petersburg night; the great card with the winking queen of spades, Hermann below it, the three and the seven falling."""
    b = sky("#0e1230", "#4a2038", 0, 0, 3000, 2600) + stars(401, 200, 1300, 3000)
    b += g(house(0, 0, 520, 760, "#1c1a36", 5, 4, 402, .22), 0, 2560) + g(house(0, 0, 420, 620, "#241e3c", 4, 3, 403, .18), 520, 2560) + g(house(0, 0, 420, 660, "#241e3c", 4, 3, 404, .18), 2060, 2560) + g(house(0, 0, 520, 740, "#1c1a36", 5, 4, 405, .22), 2480, 2560)
    b += rect(0, 2550, 3000, 450, "#171024") + glow(1500, 1700, 1100, LAMP, .38)
    b += card(1500, 1790, 760, "Q", "spade", -3, wink=True) + card(620, 1700, 330, 3, "heart", -20) + card(2390, 1620, 330, 7, "spade", 18) + card(2260, 2270, 250, "A", "spade", -14)
    b += g(hermann("#0c1018"), 660, 2640, 1.65) + street_lamp(2700, 2640, 640)
    r = R(406)
    b += "".join(circ(r.uniform(0, 3000), r.uniform(0, 2640), r.uniform(3, 9), "#eef0fa", op(f"{r.uniform(.2, .7):.2f}")) for _ in range(380))
    txt = '<g font-family="Lora, Georgia, serif" text-anchor="middle">'
    txt += f'<text x="1500" y="260" font-size="100" letter-spacing="30" fill="{GOLD}">{author}</text>'
    for i, (t, fs) in enumerate(title_lines):
        txt += f'<text x="1500" y="{560 + i*280}" font-size="{fs}" font-weight="700" fill="{CREAM}">{t}</text>'
    txt += rect(1270, 2740, 460, 6, GOLD) + rect(1370, 2770, 260, 3, GOLD) + f'<text x="1500" y="2890" font-size="84" letter-spacing="18" fill="{CREAM}" opacity=".9">{sub}</text></g>'
    return svg(b + txt, 3000, 3000, vignette=False)


if __name__ == "__main__":
    os.makedirs("art", exist_ok=True)
    for name, f in PICTURES.items():
        _ids[0] = 0
        open(f"art/{name}.svg", "w", encoding="utf-8").write(svg(f()))
    _ids[0] = 0
    open("art/cover.svg", "w", encoding="utf-8").write(cover([("The Queen", 280), ("of Spades", 280)], "ALEXANDER PUSHKIN", "A TALE · 1834"))
    _ids[0] = 0
    open("art/cover_ru.svg", "w", encoding="utf-8").write(cover([("Пиковая", 300), ("дама", 300)], "АЛЕКСАНДР ПУШКИН", "ПОВЕСТЬ · 1834"))
    print(len(PICTURES), "pictures + 2 covers")

#!/usr/bin/env python3
"""The illustrations of Old World Landowners: art/*.svg (1600x900) and the two covers (3000x3000). A Little Russian farmstead in warm light: the
thatched house with its gallery, stoves, storeroom, orchard and the two old people with the little grey cat. No words in the pictures: they serve both
languages. Run in this folder, then render.py. The drawing helpers are those of production/diary-of-a-madman."""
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


# ---------------------------------------------------------------- this book
STRAW, THATCH, WHITE, LEAF, LEAF2, GRASS = "#d9b35a", "#a8813f", "#efe7d2", "#4f6b3a", "#6d8a45", "#728a44"


def old_man(coat="#8a6a48", trim="#d8c8a8", legs="#3a3036", smile=True, sit=False, robe=False, napkin=False, arm=None):
    """Afanasy Ivanovich: tall, stooped, in a sheepskin jacket; feet at 0,0, about 400 high, facing right. sit: on a chair seat at y=-150."""
    if robe:
        coat, trim = "#5f6f68", "#8fa098"
    b = ""
    if sit:
        b += path("M-40 -150 L66 -150 L70 -112 L-40 -112 Z", legs) + rect(46, -150, 28, 150, legs) + ell(72, -4, 36, 11, INK)
        b += path("M-60 -150 Q-80 -270 -20 -306 Q40 -318 58 -272 L52 -140 Z", coat)
    else:
        b += rect(-30, -150, 26, 150, legs) + rect(14, -150, 26, 150, legs) + ell(-10, -4, 34, 11, INK) + ell(36, -4, 34, 11, INK)
        b += path("M-54 -120 Q-74 -278 -14 -308 Q46 -320 62 -276 L68 -118 Q4 -100 -54 -120 Z", coat)
        if robe:
            b += path("M-54 -120 L-62 -40 L74 -40 L68 -118 Z", coat)
    b += path("M12 -300 Q28 -220 22 -128", "none", trim, 11)
    if arm is None:
        arm = "M-6 -268 Q-34 -200 28 -184"
    b += path(arm, "none", coat, 30)
    end = arm.split()
    b += circ(float(end[-2]) + 8, float(end[-1]), 14, SKIN)
    hx, hy = 30, -338
    b += circ(hx, hy, 40, SKIN) + path(f"M{hx-6} {hy-39} Q{hx-48} {hy-34} {hx-42} {hy+20} Q{hx-30} {hy+30} {hx-26} {hy+6} Q{hx-30} {hy-22} {hx-6} {hy-39} Z", "#e8e2d8")
    b += path(f"M{hx-14} {hy-38} q22 -12 40 4", "none", "#e8e2d8", 8)
    b += circ(hx + 17, hy - 6, 4, INK) + path(f"M{hx+8} {hy-18} q10 -6 20 0", "none", "#cfc6ba", 5) + path(f"M{hx+34} {hy-6} q18 16 -2 20", "none", "#b98a6a", 5)
    b += path(f"M{hx+8} {hy+18} q14 {10 if smile else -6} 28 -2", "none", "#7a4a3a", 4)
    if napkin:
        b += path(f"M{hx-4} {hy+36} L{hx+44} {hy+36} L{hx+52} {hy+130} L{hx+6} {hy+140} Z", "#f4efe2") + path(f"M{hx-6} {hy+36} l-22 -12 M{hx-6} {hy+38} l-22 8", "none", "#f4efe2", 8)
    return b


def old_woman(dress="#8f8a88", cap="#f4efe2", apron="#d9d0bc", sit=False, sad=False, arm=None):
    """Pulkheria Ivanovna: a plump old woman in a grey gown and a white cap; feet at 0,0, about 350 high, facing right."""
    if sit:
        b = path("M-56 -230 Q0 -252 40 -230 L56 -150 L110 -130 L112 0 L-70 0 Z", dress)
        b += path("M0 -190 L50 -150 L104 -128 L100 -12 L40 -12 Z", apron)
        top = -230
    else:
        b = path("M-52 -230 Q0 -252 48 -230 L98 0 Q0 22 -98 0 Z", dress) + path("M-10 -176 L42 -176 L66 -8 Q30 0 -14 -6 Z", apron)
        top = -230
    b += path("M-48 -228 Q-52 -292 -4 -296 Q46 -294 44 -228 Z", dress)
    b += path("M-52 -226 Q-4 -186 48 -226 Q-4 -250 -52 -226 Z", "#7a5a6a")
    arm = arm or "M-18 -262 Q-46 -190 30 -184"
    end = arm.split()
    b += path(arm, "none", dress, 28) + circ(float(end[-2]) + 8, float(end[-1]), 13, SKIN)
    hx, hy = 0, -324
    b += circ(hx, hy, 37, SKIN)
    b += path(f"M{hx-46} {hy+14} Q{hx-56} {hy-52} {hx+4} {hy-52} Q{hx+48} {hy-48} {hx+38} {hy-18} Q{hx+4} {hy-34} {hx-14} {hy-14} Q{hx-26} {hy+8} {hx-46} {hy+14} Z", cap)
    b += path(f"M{hx-14} {hy-14} Q{hx+6} {hy-30} {hx+34} {hy-20}", "none", "#b8b2aa", 7) + circ(hx - 44, hy + 20, 11, cap)
    b += circ(hx + 15, hy - 3, 4, INK) + path(f"M{hx+32} {hy-2} q13 10 -1 14", "none", "#b98a6a", 4)
    b += path(f"M{hx+8} {hy+19} q10 {-6 if sad else 4} 20 {2 if sad else -2}", "none", "#7a4a3a", 3.5) + circ(hx + 8, hy + 10, 6, "#d99a86", op(.6))
    return b


def girl(dress="#7a4b46", skirt="#a65a48", hair="#3d2418", stripes=True, arm=None):
    b = path("M-30 -220 L30 -220 L76 -20 L-76 -20 Z", skirt)
    if stripes:
        b += "".join(line(x * .4, -214, x, -22, "#e8d6b8", 5, op(.7)) for x in (-56, -28, 0, 28, 56))
    b += rect(-30, -20, 16, 20, SKIN) + rect(14, -20, 16, 20, SKIN)
    b += path("M-34 -216 Q-38 -284 0 -286 Q38 -284 34 -216 Z", "#efe7d2") + path("M-24 -276 Q0 -246 24 -276", "none", RED, 5)
    arm = arm or "M-30 -262 Q-62 -210 -44 -176"
    end = arm.split()
    b += path(arm, "none", "#efe7d2", 20) + circ(float(end[-2]), float(end[-1]), 10, SKIN)
    b += path("M28 -262 Q58 -216 44 -180", "none", "#efe7d2", 20) + circ(44, -178, 10, SKIN)
    b += circ(0, -316, 32, SKIN) + path("M-34 -310 Q-38 -358 2 -354 Q40 -352 32 -306 Q22 -338 0 -334 Q-22 -334 -34 -310 Z", hair)
    b += path("M-28 -306 Q-46 -260 -34 -222", "none", hair, 13) + circ(-34, -222, 9, RED) + circ(11, -316, 3.5, INK) + path("M6 -300 q8 4 14 -2", "none", RED, 3)
    return b


def cat(col="#9a9aa2", belly="#c6c6cc", pose="sit", thin=False):
    """paws at 0,0, about 130 long, facing right. pose: sit, curl, walk."""
    if pose == "curl":
        b = ell(0, -34, 78, 38, col) + circ(52, -48, 32, col) + poly([(30, -68), (34, -102), (54, -76)], col) + poly([(60, -78), (80, -100), (80, -66)], col)
        b += path("M-72 -22 Q-30 14 52 -6", "none", col, 18) + path("M44 -48 q8 6 16 0 M66 -48 q8 6 14 0", "none", INK, 3) + circ(64, -37, 4, "#c8807a")
        return b + "".join(path(f"M{x} -68 q8 14 2 30", "none", "#6f6f78", 6) for x in (-34, -10, 14))
    bw = 20 if thin else 34
    if pose == "walk":
        b = ell(-6, -62, 60, bw * .8, col) + "".join(rect(x, -60, 12, 60, col, 6) for x in (-52, -30, 22, 40)) + path("M-62 -68 Q-100 -90 -88 -136", "none", col, 13)
        hx, hy = 56, -92
    else:
        b = path(f"M{-bw-8} 0 Q{-bw-14} -70 -8 -92 L26 -92 Q{bw+4} -50 26 0 Z", col) + ell(4, -34, bw * .5, 30, belly) + rect(10, -50, 13, 50, col, 6)
        b += path("M-34 -8 Q-80 4 -70 -50", "none", col, 13)
        hx, hy = 16, -112
    b += circ(hx, hy, 30, col) + poly([(hx - 28, hy - 10), (hx - 26, hy - 46), (hx - 6, hy - 26)], col) + poly([(hx + 6, hy - 27), (hx + 28, hy - 46), (hx + 28, hy - 8)], col)
    b += circ(hx - 9, hy - 4, 5, "#d8c34a") + circ(hx + 13, hy - 4, 5, "#d8c34a") + line(hx - 9, hy - 8, hx - 9, hy, INK, 3) + line(hx + 13, hy - 8, hx + 13, hy, INK, 3)
    b += circ(hx + 2, hy + 8, 4, "#c8807a") + "".join(line(hx + a, hy + 10, hx + a * 4.6, hy + 10 + d, "#eeeeee", 1.6) for a, d in ((-8, -4), (-8, 6), (12, -4), (12, 6)))
    return b


def tree(x, y, r, seed=1, fruit=None, c1=LEAF, c2=LEAF2, n=26):
    rd = R(seed)
    b = path(f"M{x-r*.12} {y} Q{x-r*.04} {y-r*.8} {x-r*.2} {y-r*1.3} L{x+r*.2} {y-r*1.3} Q{x+r*.04} {y-r*.8} {x+r*.12} {y} Z", "#5a3b28")
    cy = y - r * 1.55
    b += circ(x, cy, r * .78, c1) + "".join(circ(x + rd.uniform(-.7, .7) * r, cy + rd.uniform(-.55, .5) * r, rd.uniform(.28, .46) * r, c1 if i % 3 else c2) for i in range(n))
    if fruit:
        b += "".join(circ(x + rd.uniform(-.85, .85) * r, cy + rd.uniform(-.65, .75) * r, max(5, r * .055), fruit) for _ in range(34))
    return b


def wattle(x1, x2, y, h=90, col="#7a5a38"):
    b = "".join(path("M" + f"{x1} {y-k*h/5-8} " + " ".join(f"Q{x+23} {y-k*h/5-8+(14 if (i+k)%2 else -14)} {x+46} {y-k*h/5-8}" for i, x in enumerate(range(int(x1), int(x2), 46))), "none", col, 10) for k in range(5))
    return b + "".join(rect(x, y - h - 14, 12, h + 14, "#4f3620", 4) for x in range(int(x1) + 18, int(x2), 92))


def palisade(x1, x2, y, h=130, col="#8a6a48", seed=3):
    rd = R(seed)
    b = rect(x1, y - h * .7, x2 - x1, 14, "#5a3f28") + rect(x1, y - h * .28, x2 - x1, 14, "#5a3f28")
    for x in range(int(x1), int(x2), 38):
        hh = h + rd.uniform(-10, 10)
        b += poly([(x, y), (x, y - hh), (x + 13, y - hh - 20), (x + 26, y - hh), (x + 26, y)], col)
    return b


def hut(x, y, w, h, tilt=0, gallery=True, lit=False, seed=1, roof=THATCH):
    """A low white house under a thatched roof; x = left, y = ground."""
    rd = R(seed)
    b = rect(0, -h, w, h, WHITE) + rect(0, -26, w, 26, "#b9a88a")
    n = max(3, int(w / 150))
    for i in range(n):
        wx = w * (i + .5) / n - 30
        if i == n // 2:
            b += rect(wx, -h * .8, 66, h * .8, "#6b4226", 4) + circ(wx + 52, -h * .4, 5, GOLD)
        else:
            b += rect(wx - 8, -h * .74 - 8, 76, h * .42 + 16, "#5a7f6a") + rect(wx, -h * .74, 60, h * .42, LAMP if lit else "#3d4a58") + line(wx + 30, -h * .74, wx + 30, -h * .32, WHITE, 5) + line(wx, -h * .55, wx + 60, -h * .55, WHITE, 5)
    if gallery:
        b += rect(-30, -h - 6, w + 60, 14, "#33251c") + "".join(rect(gx, -h, 13, h, "#3d2c20") for gx in range(-24, int(w) + 30, 92))
    rh = h * .95
    b += path(f"M-60 {-h} Q{w*.06} {-h-rh*.7} {w*.18} {-h-rh} L{w*.82} {-h-rh} Q{w*.94} {-h-rh*.7} {w+60} {-h} Z", roof)
    b += "".join(line(px := rd.uniform(0, w), -h - rd.uniform(8, rh * .9), px + rd.uniform(-14, 14), -h - 2, "#7d5d2c", 3, op(.6)) for _ in range(int(w / 6)))
    b += "".join(line(sx, -h + 2, sx + rd.uniform(-6, 6), -h + 20, "#c29a50", 4) for sx in range(-52, int(w) + 56, 14))
    b += rect(w * .16, -h - rh - 8, w * .68, 14, "#7d5d2c", 6) + rect(w * .62, -h - rh - 56, 46, 60, WHITE) + rect(w * .62 - 6, -h - rh - 66, 58, 14, "#8a5a40")
    return g(b, x, y, rot=tilt)


def goose(x, y, s=1.0, flip=1, young=False):
    col = "#e9d58a" if young else "#f2eee2"
    b = ell(0, -48, 56, 32, col) + path("M-50 -58 L-88 -74 L-52 -36 Z", col) + line(-8, -18, -10, 0, "#d9893a", 8) + line(18, -18, 20, 0, "#d9893a", 8)
    if young:
        b += circ(44, -82, 24, col) + poly([(64, -88), (88, -80), (64, -74)], "#d9893a") + circ(50, -88, 4, INK)
    else:
        b += path("M34 -56 Q78 -86 62 -146", "none", col, 20) + circ(66, -152, 18, col) + poly([(80, -160), (112, -146), (80, -142)], "#d9893a") + circ(70, -156, 3.5, INK)
    return g(b, x, y, s, flip)


def pig(x, y, s=1.0, flip=1):
    p = "#d99a8a"
    b = "".join(rect(a, -40, 20, 40, "#b97a6c", 6) for a in (-70, -40, 24, 52)) + ell(0, -68, 94, 56, p) + circ(86, -86, 40, p) + ell(122, -78, 18, 22, "#c8857a")
    b += circ(118, -80, 4, INK) + circ(128, -80, 4, INK) + circ(96, -100, 5, INK) + poly([(66, -112), (62, -146), (90, -122)], "#c8857a") + path("M-92 -80 q-34 -4 -22 -28 q16 -8 14 12", "none", p, 8)
    return g(b, x, y, s, flip)


def sunflower(x, y, h=190, s=1.0):
    b = path(f"M0 0 Q-10 {-h/2} 0 {-h}", "none", "#5a7a3a", 10) + ell(-24, -h * .45, 30, 13, "#5a7a3a") + ell(22, -h * .62, 28, 12, "#5a7a3a")
    b += "".join(ell(30 * math.cos(a * .5236), -h + 30 * math.sin(a * .5236), 15, 15, "#e8b83a") for a in range(12)) + circ(0, -h, 24, "#6b4226")
    return g(b, x, y, s)


def melon(x, y, r, col="#5f7f3a"):
    return ell(x, y - r * .8, r * 1.15, r * .85, col) + "".join(path(f"M{x+d*r} {y-r*1.6} Q{x+d*r*1.7} {y-r*.8} {x+d*r} {y}", "none", "#93a85a", 5) for d in (-.5, 0, .5)) + rect(x - 4, y - r * 1.75, 8, 16, "#4a5a2a")


def pot(x, y, w, h, col="#9a5a38", lid=True):
    b = path(f"M{x-w*.3} {y-h} Q{x-w*.66} {y-h*.55} {x-w*.32} {y} L{x+w*.32} {y} Q{x+w*.66} {y-h*.55} {x+w*.3} {y-h} Z", col) + rect(x - w * .38, y - h - 8, w * .76, 14, "#7a432a", 5)
    b += path(f"M{x-w*.28} {y-h*.7} Q{x-w*.42} {y-h*.45} {x-w*.28} {y-h*.22}", "none", "#ffffff", 5, op(.25))
    if lid:
        b += ell(x, y - h - 12, w * .34, 12, "#c9a878") + circ(x, y - h - 24, 8, "#c9a878")
    return b


def plate(x, y, rx=90, food=None):
    base = ell(x, y + rx * .03, rx * 1.02, rx * .27, "#00000022") + ell(x, y, rx, rx * .26, "#f1ede2") + ell(x, y - 3, rx * .72, rx * .18, "#c8d6dc")
    f = ""
    if food == "mush":
        f = "".join(path(f"M{d-20} -12 q20 -34 40 0 Z", "#b86a2a") + rect(d - 6, -13, 12, 14, "#e8d0a8") for d in (-38, -2, 34))
    elif food == "pie":
        f = "".join(ell(d, -14 - u, 28, 17, "#d29a4a") + path(f"M{d-20} {-18-u} q20 -12 40 0", "none", "#f0c878", 5) for d, u in ((-40, 0), (6, 0), (46, 0), (-16, 18), (24, 18)))
    elif food == "dump":
        f = "".join(path(f"M{d-24} {-8-u} q24 -36 48 0 Z", "#ecd59a", "#b8904a", 3) for d, u in ((-36, 0), (4, 0), (40, 0), (-14, 15), (22, 15)))
    elif food == "fish":
        f = "".join(ell(d, -8, 11, 28, "#8a7a58", f'transform="rotate(64 {d} -8)"') for d in (-36, -12, 12, 36))
    return base + g(f, x, y, rx / 90)


def decanter(x, y, liquid, h=190):
    b = path(f"M{x-14} {y-h} L{x+14} {y-h} L{x+14} {y-h*.66} Q{x+54} {y-h*.5} {x+50} {y-h*.2} Q{x+48} {y} {x} {y} Q{x-48} {y} {x-50} {y-h*.2} Q{x-54} {y-h*.5} {x-14} {y-h*.66} Z", "#dfe8ec", e=op(.55))
    b += path(f"M{x-46} {y-h*.36} L{x+46} {y-h*.36} Q{x+52} {y-8} {x} {y-8} Q{x-52} {y-8} {x-46} {y-h*.36} Z", liquid, e=op(.9))
    return b + circ(x, y - h - 18, 18, "#cfe0e8", op(.8)) + line(x - 30, y - h * .45, x - 32, y - 30, "#ffffff", 6, op(.5))


def stove(x, y, w=380, h=560, fire=True):
    """The big whitewashed stove with painted tiles and a bench."""
    b = rect(x, y - h, w, h, "#e9e0cc", 10) + rect(x - 18, y - h - 20, w + 36, 34, "#cfc2a6", 6) + rect(x - 30, y - 150, w + 60, 40, "#d8ccb0", 8)
    for i in range(3):
        for j in range(int(w / 100)):
            cx, cy = x + 60 + j * 100, y - h + 70 + i * 100
            b += circ(cx, cy, 11, "#3f6a8a") + "".join(ell(cx + 22 * math.cos(a * 1.5708), cy + 22 * math.sin(a * 1.5708), 9, 9, "#5a8aa0") for a in range(4))
    if fire:
        fx = x + w / 2
        b += path(f"M{fx-80} {y} L{fx-80} {y-70} Q{fx} {y-135} {fx+80} {y-70} L{fx+80} {y} Z", "#2a1812") + glow(fx, y - 40, 260, "#ff9a3a", .75)
        b += path(f"M{fx-60} {y} Q{fx-40} {y-90} {fx-16} {y-40} Q{fx} {y-120} {fx+18} {y-44} Q{fx+42} {y-86} {fx+60} {y} Z", "#ff9a3a") + path(f"M{fx-30} {y} Q{fx-4} {y-70} {fx+30} {y} Z", "#ffd76a")
    return b


def frame_pic(x, y, w, h, kind=0):
    b = rect(x - 10, y - 10, w + 20, h + 20, "#a8823f") + rect(x, y, w, h, "#4a3a30")
    cx = x + w / 2
    if kind == 0:      # a bishop
        b += path(f"M{cx-w*.36} {y+h} Q{cx} {y+h*.4} {cx+w*.36} {y+h} Z", "#5a2a3a") + circ(cx, y + h * .4, w * .17, SKIN) + path(f"M{cx-w*.14} {y+h*.3} Q{cx} {y} {cx+w*.14} {y+h*.3} Z", GOLD) + path(f"M{cx-w*.13} {y+h*.46} Q{cx} {y+h*.74} {cx+w*.13} {y+h*.46} Z", "#cfc8bc")
    elif kind == 1:    # a man in a powdered wig
        b += path(f"M{cx-w*.38} {y+h} Q{cx} {y+h*.36} {cx+w*.38} {y+h} Z", "#33556a") + circ(cx, y + h * .38, w * .17, SKIN) + path(f"M{cx-w*.22} {y+h*.46} Q{cx-w*.24} {y+h*.16} {cx} {y+h*.18} Q{cx+w*.24} {y+h*.16} {cx+w*.22} {y+h*.46} Q{cx} {y+h*.22} {cx-w*.22} {y+h*.46} Z", "#e8e4dc") + line(cx - w * .2, y + h * .62, cx + w * .24, y + h * .96, RED, w * .09)
    else:              # a lady
        b += path(f"M{cx-w*.34} {y+h} Q{cx} {y+h*.44} {cx+w*.34} {y+h} Z", "#7a8a9a") + circ(cx, y + h * .42, w * .16, SKIN) + path(f"M{cx-w*.2} {y+h*.52} Q{cx-w*.24} {y+h*.2} {cx} {y+h*.22} Q{cx+w*.24} {y+h*.2} {cx+w*.2} {y+h*.52} Q{cx} {y+h*.26} {cx-w*.2} {y+h*.52} Z", "#8a6238")
        b += "".join(circ(x + w * a, y + h * c, 3, INK) for a, c in ((.2, .2), (.7, .35), (.6, .8), (.32, .66)))
    return b


def door(x, y, w=200, h=470, col="#8a5a38", open_=False, wall_dark="#1c1420"):
    b = rect(x - 18, y - h - 18, w + 36, h + 18, "#4a2f20")
    if open_:
        b += rect(x, y - h, w, h, wall_dark) + poly([(x + w, y - h), (x + w + 90, y - h + 40), (x + w + 90, y + 30), (x + w, y)], col)
    else:
        b += rect(x, y - h, w, h, col) + rect(x + 24, y - h + 30, w - 48, h * .36, "#6f4529", 6) + rect(x + 24, y - h * .46, w - 48, h * .38, "#6f4529", 6) + circ(x + w - 30, y - h * .5, 11, GOLD)
    return b + rect(x - 4, y - h + 60, 60, 14, "#33333a") + rect(x - 4, y - 90, 60, 14, "#33333a")


def notes(x, y, seed=1, col=GOLD, n=6):
    rd = R(seed)
    b = ""
    for i in range(n):
        nx, ny = x + i * 38 + rd.uniform(-12, 12), y - i * 30 + rd.uniform(-26, 26)
        b += ell(nx, ny, 13, 10, col, f'transform="rotate(-20 {nx:.0f} {ny:.0f})"') + line(nx + 11, ny - 3, nx + 11, ny - 56, col, 4.5) + path(f"M{nx+11} {ny-56} q22 10 18 30", "none", col, 4.5)
    return b


def horse(x, y, s=1.0, col="#6b4a30", flip=1):
    b = "".join(rect(a, -110, 20, 110, col, 6) + rect(a - 2, -14, 24, 14, INK, 3) for a in (-80, -48, 40, 72)) + ell(0, -128, 104, 54, col)
    b += path("M62 -150 Q100 -230 132 -238 L158 -196 Q120 -176 100 -108 Z", col) + path("M126 -240 Q168 -250 206 -190 Q200 -170 174 -178 L140 -200 Z", col)
    b += poly([(130, -238), (132, -268), (150, -240)], col) + circ(158, -216, 5, INK) + path("M66 -156 Q98 -226 130 -240", "none", "#33241a", 16) + path("M-98 -148 Q-140 -110 -126 -50", "none", "#33241a", 20)
    return g(b, x, y, s, flip)


def wheel(x, y, r, col="#33241a"):
    return circ(x, y, r, "none", f'stroke="{col}" stroke-width="13"') + "".join(line(x, y, x + r * math.cos(a * math.pi / 4), y + r * math.sin(a * math.pi / 4), col, 7) for a in range(8)) + circ(x, y, 14, col)


def britzka(x, y, s=1.0, flip=1, people=True):
    b = path("M-130 -170 L130 -170 L104 -80 L-104 -80 Z", "#4a3a30") + path("M-130 -170 Q-120 -290 -10 -270 L-30 -170 Z", "#33281f")
    if people:
        b += rect(0, -250, 50, 86, "#33556a", 18) + circ(26, -272, 28, SKIN) + path("M-6 -286 Q26 -328 58 -286 Z", "#3a3036")
        b += rect(84, -232, 48, 72, "#7a4b30", 16) + circ(110, -252, 26, SKIN) + rect(84, -282, 52, 16, INK, 6)
    b += wheel(-78, -62, 62) + wheel(86, -62, 62) + line(124, -120, 250, -110, "#4a3a30", 12)
    return g(b, x, y, s, flip)


def church(x, y, s=1.0, col=WHITE, dome="#4f7a6a"):
    b = rect(-110, -150, 220, 150, col) + rect(-60, -250, 120, 100, col) + path("M-64 -250 Q-92 -330 0 -372 Q92 -330 64 -250 Z", dome) + line(0, -372, 0, -430, GOLD, 8) + line(-20, -408, 20, -408, GOLD, 8)
    b += path("M-120 -150 L0 -200 L120 -150 Z", dome) + rect(-22, -80, 44, 80, "#4a3a30", 20) + rect(-86, -108, 30, 54, "#3d4a58", 14) + rect(56, -108, 30, 54, "#3d4a58", 14) + rect(-16, -228, 32, 50, "#3d4a58", 14)
    return g(b, x, y, s)


def cross(x, y, s=1.0, col="#5a3b28"):
    return g(rect(-8, -180, 16, 180, col) + rect(-48, -142, 96, 15, col) + rect(-26, -170, 52, 11, col) + line(-30, -64, 30, -92, col, 11) + ell(0, 0, 90, 26, "#6b5138"), x, y, s)


def outdoors(c1="#7fa6c8", c2="#f0dcae", gy=640, ground=GRASS, sun=None):
    b = sky(c1, c2, 0, 0, W, gy + 20)
    if sun:
        b += glow(sun[0], sun[1], 420, "#fff0c0", .7) + circ(sun[0], sun[1], 60, "#fff4d0")
    b += path(f"M0 {gy-70} Q300 {gy-150} 640 {gy-60} Q1000 {gy-140} 1600 {gy-70} L1600 {gy+30} L0 {gy+30} Z", "#8a9a5c") + rect(0, gy, W, H - gy, ground)
    rd = R(int(gy))
    return b + "".join(line(x := rd.uniform(0, W), y := rd.uniform(gy + 14, H), x + rd.uniform(-5, 5), y - 14, "#93a85a", 3, op(.7)) for _ in range(150))


def parlour(wall="#7a6a4a", floor="#8a6040", fy=650, night=False):
    """The low warm room: beams, whitewash, a clean clay floor."""
    b = sky("#3a2c34" if night else wall, "#241a24" if night else "#5a4632", 0, 0, W, fy + 20) + rect(0, fy, W, H - fy, floor) + rect(0, fy - 12, W, 18, "#00000055")
    b += rect(0, 0, W, 56, "#4a2f20") + "".join(rect(x, 56, 44, 22, "#3a241a") for x in range(80, W, 260))
    return b


def sofa_rug(x, y, w=560):
    b = ell(x, y, w / 2, 70, "#7a2f2a") + ell(x, y, w / 2 - 34, 52, "#a8523a")
    for i, d in enumerate((-.62, -.3, .02, .34, .62)):
        cx = x + d * w / 2
        b += "".join(ell(cx + 18 * math.cos(a * 1.256), y + 11 * math.sin(a * 1.256), 12, 8, "#e8c878" if i % 2 else "#4f7a6a") for a in range(5)) + circ(cx, y, 8, CREAM)
    return b


def chest(x, y, w, h, col="#6b3426"):
    return rect(x, y - h, w, h, col, 6) + path(f"M{x} {y-h} Q{x+w/2} {y-h-34} {x+w} {y-h} Z", col) + rect(x + w * .18, y - h - 8, 12, h + 8, "#33333a") + rect(x + w * .76, y - h - 8, 12, h + 8, "#33333a") + rect(x + w / 2 - 12, y - h * .66, 24, 30, GOLD, 4)


def sack(x, y, col="#c9b48a", s=1.0):
    return g(line(0, -120, 0, -88, "#5a4632", 4) + path("M-14 -90 L14 -90 L20 -76 Q58 -40 34 0 Q0 14 -34 0 Q-58 -40 -20 -76 Z", col) + line(-20, -76, 20, -76, "#7a3a2a", 7), x, y, s)


def table_cloth(x, y, w, h=190, cloth="#f1ead8"):
    return rect(x + 40, y + 40, 30, h - 40, WOOD2) + rect(x + w - 70, y + 40, 30, h - 40, WOOD2) + path(f"M{x} {y} L{x+w} {y} L{x+w+14} {y+84} Q{x+w/2} {y+106} {x-14} {y+84} Z", cloth) + path(f"M{x-8} {y+62} Q{x+w/2} {y+84} {x+w+8} {y+62}", "none", RED, 8) + rect(x - 4, y - 10, w + 8, 16, "#fbf6ea", 6)


# ---------------------------------------------------------------- the pictures
def p01():
    b = outdoors("#6f9ac0", "#f6ddA8", 620, sun=(1340, 200)) + tree(180, 640, 170, 3, "#a8303a") + tree(1420, 650, 200, 4, "#c8602a", "#6a5a2a", "#8a7a30") + tree(420, 600, 120, 5, "#5a3a7a")
    b += hut(520, 660, 620, 190, seed=2) + wattle(0, 470, 760, 90) + palisade(1230, 1600, 760, 120)
    b += path("M780 660 Q700 760 760 900 L900 900 Q820 760 860 660 Z", "#b9955e")
    b += goose(560, 790, 1.1) + goose(660, 812, .7, young=True) + goose(716, 826, .62, young=True) + britzka(1100, 840, .8, -1) + horse(800, 846, .72, flip=-1)
    return b + sunflower(70, 860, 220) + sunflower(150, 880, 160) + melon(300, 870, 34) + melon(370, 884, 30, "#c9a23a") + melon(1540, 880, 40)


def p01b():
    b = sky("#5a6070", "#b0a090", 0, 0, W, 640) + path("M0 560 Q500 500 900 570 Q1300 520 1600 560 L1600 660 L0 660 Z", "#6a6a52") + rect(0, 630, W, 270, "#65603e")
    b += ell(1130, 760, 360, 90, "#4a5a54") + ell(1130, 760, 300, 66, "#5f7268") + "".join(ell(x, y, 36, 9, "#7a8a48") for x, y in ((980, 750), (1080, 790), (1240, 740), (1300, 775), (1160, 735)))
    b += "".join(line(x, 740 + (x % 5) * 12, x + (x % 7) * 3, 660 + (x % 11) * 6, "#7a7a44", 6) for x in range(800, 960, 14))
    # the fallen huts
    for x, y, s in ((150, 660, 1.0), (520, 640, .7)):
        b += g(poly([(0, 0), (0, -90), (60, -70), (110, -110), (150, -40), (240, -70), (250, 0)], "#cfc4ac") + poly([(-30, -60), (120, -190), (140, -90), (30, -30)], "#7a6438") + line(150, -40, 290, -150, "#4a3626", 16) + line(60, -70, 40, -200, "#4a3626", 14) + rect(180, -50, 36, 34, "#33281f"), x, y, s)
    b += rect(780, 520, 40, 120, "#a08a70") + wattle(0, 220, 800, 70, "#6a5638") + g(wattle(0, 300, 0, 80, "#6a5638"), 420, 830, rot=-9)
    rd = R(8)
    return b + "".join(line(x := rd.uniform(0, 780), y := rd.uniform(660, 900), x + rd.uniform(-20, 20), y - rd.uniform(20, 70), "#8a8a4a", 4) for _ in range(220)) + tree(1480, 640, 150, 9, c1="#5a5a3a", c2="#6a6a42", n=12)


def p02():
    b = parlour() + window(660, 150, 280, 300, "#8fb0c8", "#f0dcae", "#a8523a", tree(750, 520, 70, 2, "#a8303a", n=10)) + frame_pic(200, 180, 130, 170, 0) + frame_pic(1270, 180, 130, 170, 2)
    b += sofa_rug(800, 820, 900) + chair(470, 780, WOOD2, 1.15) + g(old_man(sit=True), 480, 780, 1.35) + g(chair(0, 0, WOOD2, 1.15), 1140, 780, flip=-1) + g(old_woman(sit=True), 1140, 780, 1.35, -1)
    b += table(700, 640, 220, 170) + pot(760, 632, 80, 90, "#7a8a9a") + plate(860, 636, 56, "pie") + g(cat(pose="curl"), 1240, 850, .9)
    return b + glow(800, 300, 600, "#ffd890", .25)


def p03():
    b = sky("#7a8a9c", "#c8ccc0", 0, 0, W, 640)
    for i, c in enumerate(("#c0504a", "#d9893a", "#e0c050", "#6a9a58", "#4f8aa8", "#4a5aa0", "#7a5a9a")):
        b += path(f"M{560+i*20} 600 A{500-i*20} {480-i*20} 0 0 1 {1560-i*20} 600", "none", c, 20, op(.55))
    b += tree(200, 660, 180, 11, "#a8303a") + tree(520, 650, 120, 12) + tree(950, 660, 140, 13, "#c8a03a") + tree(1320, 660, 190, 14) + rect(0, 650, W, 250, "#5a7040")
    b += rect(0, 700, W, 200, "#6b4a34") + rect(0, 700, W, 18, "#4a3020") + "".join(rect(x, 540, 22, 170, "#4a3020") for x in range(40, W, 150)) + rect(0, 532, W, 24, "#5a3b28")
    b += rect(0, 0, W, 60, "#4a3020") + rect(1180, 0, 40, 720, "#4a3020")
    b += g(chair(0, 0), 330, 840, 1.1) + g(old_man(sit=True), 340, 840, 1.25) + table(560, 700, 240, 160) + pot(640, 692, 90, 80, "#9a5a38", False) + plate(730, 696, 60, "pie") + g(old_woman(sit=True), 1010, 840, 1.25, -1)
    return b + rain(7, 300, .4)


def p04():
    b = parlour("#8a7650") + stove(90, 760, 470, 640) + frame_pic(720, 170, 170, 230, 0) + frame_pic(950, 170, 170, 230, 1) + frame_pic(1190, 230, 110, 140, 2) + frame_pic(1370, 130, 70, 90, 2) + frame_pic(1470, 260, 60, 70, 0)
    b += "".join(rect(x, y, 34, 26, "#a8823f") + rect(x + 4, y + 4, 26, 18, "#5a4a38") for x, y in ((650, 120), (1150, 140), (1330, 300), (1420, 340)))
    for i, (x, s) in enumerate(((650, 1.0), (730, .8), (700, .65))):
        b += g("".join(line(0, 0, -60 + k * 15, -150 - (k % 3) * 20, STRAW, 6) for k in range(9)) + line(-26, -50, 26, -50, "#8a6a30", 10), x, 790 + i * 20, s)
    rd = R(21)
    b += "".join(line(x := rd.uniform(560, 900), y := rd.uniform(780, 880), x + rd.uniform(-60, 60), y + rd.uniform(-14, 14), STRAW, 4) for _ in range(130))
    return b + g(girl(arm="M-30 -262 Q-80 -230 -96 -196"), 870, 820, 1.2) + candle(1360, 640, .9) + table(1250, 648, 240, 170) + g(cat(pose="curl"), 190, 610, .9)


def p05():
    b = parlour("#7a6648") + door(150, 760, 230, 520, "#8a5a38", True, "#e8c078") + door(690, 760, 230, 520) + door(1180, 760, 230, 520, "#7a4a30")
    b += glow(260, 480, 330, "#ffdc90", .5)
    b += notes(300, 300, 1, "#ffe0a0", 7) + notes(900, 330, 2, "#ffd070", 5) + notes(1390, 300, 3, "#f1e6cc", 4)
    b += g(cat(pose="walk"), 520, 840, 1.1) + g(candle(0, 0, 1.0), 1060, 640) + table(990, 648, 150, 120)
    return b


def p06():
    b = parlour("#7a7050") + window(120, 140, 280, 300, "#8fb0c8", "#e8dcae") + window(1180, 140, 280, 300, "#8fb0c8", "#e8dcae")
    b += "".join(circ(x, y, 5, INK) + ell(x - 4, y - 3, 6, 3, "#cfd8e8", op(.7)) for x, y in [(R(i).uniform(130, 400), R(i + 99).uniform(150, 420)) for i in range(26)])
    b += "".join(circ(x, y, 5, INK) for x, y in [(R(i + 7).uniform(300, 1300), R(i + 70).uniform(80, 130)) for i in range(60)])
    b += rect(560, 220, 480, 30, WOOD) + "".join(pot(x, 220, 80, 80, c, False) for x, c in ((630, "#9a5a38"), (760, "#7a8a5a"), (890, "#a8823f"), (990, "#9a5a38")))
    b += rect(540, 620, 420, 26, WOOD) + rect(560, 640, 22, 130, WOOD2) + rect(918, 640, 22, 130, WOOD2)
    b += g(girl(skirt="#a65a48"), 520, 800, 1.15) + g(girl(skirt="#4f6a7a", hair="#7a5230"), 1000, 800, 1.15, -1) + g(girl(skirt="#6a7a48", hair="#2a1a14"), 760, 850, 1.1)
    b += path("M680 620 Q740 560 830 618 Z", "#f4efe2") + plate(880, 618, 60, "mush")
    return b + "".join(circ(750 + (i % 5) * 20, 600 - (i // 5) * 3, 9, "#a8303a") for i in range(10)) + g(girl(skirt="#8a5a7a"), 1340, 840, 1.0) + sack(220, 790, "#c9b48a", 1.4)


def p07():
    b = outdoors("#6f9ac0", "#f6dda8", 640) + hut(40, 650, 420, 170, seed=4) + tree(780, 700, 260, 15, "#c8303a", n=34) + tree(1400, 700, 220, 16, "#c8a03a")
    # the cauldron on the iron tripod
    b += line(680, 860, 760, 660, "#33333a", 14) + line(900, 860, 820, 660, "#33333a", 14) + line(790, 870, 790, 700, "#33333a", 12)
    b += glow(790, 810, 260, "#ff9a3a", .65) + path("M730 870 Q740 790 770 830 Q790 760 812 830 Q840 786 852 870 Z", "#ff9a3a") + path("M762 870 Q790 800 818 870 Z", "#ffd76a")
    b += path("M660 660 Q680 770 790 774 Q900 770 920 660 Z", "#b8703a") + ell(790, 660, 132, 22, "#7a2438")
    b += "".join(path(f"M{x} 620 q-36 -50 0 -100 q36 -50 0 -100", "none", "#f4efe2", 16, op(.4)) for x in (740, 800, 856))
    b += g(old_woman(arm="M-18 -262 Q50 -230 122 -190"), 520, 850, 1.3) + line(682, 600, 790, 660, "#8a6a48", 14)
    # the coachman at the still
    b += pot(1230, 780, 170, 150, "#b8703a") + path("M1230 610 Q1240 540 1330 560 Q1400 580 1390 700", "none", "#b8703a", 22) + jar(1360, 800, 66, 96, "#8aa8a0") + glow(1230, 790, 170, "#ff9a3a", .5)
    b += g(man("#6a4a30", hair="#3d2418", tail=False), 1480, 840, 1.05, -1, rot=0)
    return b + "".join(jar(x, 860, 56, 70, c) for x, c in ((120, "#a8303a"), (190, "#c8803a"), (260, "#5a3a7a"), (330, "#6a8a3a")))


def stump(x, y, w):
    return path(f"M{x-w/2} {y-w*.5} L{x+w/2} {y-w*.5} L{x+w*.62} {y} L{x-w*.62} {y} Z", "#6b4a30") + ell(x, y - w * .5, w / 2, w * .17, "#c9a878") + ell(x, y - w * .5, w * .28, w * .09, "none", 'stroke="#8a6a48" stroke-width="4"') + ell(x, y - w * .5, w * .1, w * .03, "#8a6a48")


def p08():
    b = sky("#8aa8b8", "#e8dcb0", 0, 0, W, 620) + rect(0, 560, W, 340, "#6a7a40") + tree(120, 620, 170, 31, c1="#3f5a34") + tree(1480, 640, 220, 32, c1="#3f5a34") + tree(360, 580, 100, 33)
    b += stump(560, 700, 120) + stump(900, 650, 90) + stump(1160, 720, 150) + stump(300, 780, 140) + stump(1000, 820, 110)
    b += line(620, 850, 940, 780, "#7a5638", 60) + ell(940, 780, 20, 30, "#c9a878")
    b += britzka(560, 860, 1.05, 1, False) + g(old_woman(sit=True), 540, 700, .9) + path("M410 690 L690 690 L670 780 L430 780 Z", "#3a2a20") + wheel(478, 795, 62) + wheel(650, 795, 62)
    b += horse(920, 872, 1.0) + g(man("#6a4a30", hair="#3d2418", tail=False), 1350, 850, 1.05, -1)
    return b + notes(720, 460, 5, "#4a3a30", 4) + notes(300, 480, 6, "#4a3a30", 3)


def p08b():
    b = sky("#7a9ab0", "#e8dcb0", 0, 0, W, 620) + rect(0, 590, W, 310, "#6a7a40") + tree(180, 640, 190, 35, c1="#3f5a34") + stump(480, 650, 120) + stump(760, 630, 80) + stump(1060, 660, 100) + stump(1420, 700, 160) + stump(900, 870, 150)
    b += g(old_woman(arm="M-18 -262 Q40 -300 90 -330"), 540, 860, 1.6) + line(695, 330, 712, 296, SKIN, 14)
    m = man("#5a4030", hair="#2a1a14", tail=False, legs="#33404a") + path("M24 -322 q24 12 46 -6", "none", "#2a1a14", 9) + rect(-62, -190, 124, 20, RED)
    b += g(m, 1130, 860, 1.5, -1) + g(path("M-44 -8 Q0 -60 44 -8 Z", INK) + rect(-56, -10, 112, 14, INK, 6), 1215, 600)
    return b


def interior_table(night=False):
    b = parlour("#8a7048", night=night) + window(640, 120, 320, 300, "#233058" if night else "#e8a878", "#40507a" if night else "#f8e0a8", "#a8523a", (circ(880, 190, 36, "#f4ecc8") if night else circ(720, 330, 60, "#ffe6a0")))
    return b + frame_pic(190, 170, 140, 180, 1) + frame_pic(1280, 170, 140, 180, 2)


def p09():
    b = interior_table() + door(1370, 660, 150, 380) + notes(1360, 250, 9, "#ffe0a0", 4)
    b += g(chair(0, 0), 430, 810, 1.15) + g(old_man(sit=True, arm="M-6 -268 Q10 -190 96 -226"), 440, 810, 1.35) + g(old_woman(sit=True, arm="M-18 -262 Q0 -190 80 -212"), 1170, 810, 1.35, -1)
    b += table_cloth(560, 600, 480, 210) + pot(800, 598, 110, 130, "#7a8a9a") + path("M848 520 Q900 500 906 470", "none", "#7a8a9a", 16)
    b += "".join(rect(x, 560, 46, 40, "#f4efe2", 8) + path(f"M{x+22} 545 q-14 -24 0 -46 q14 -22 0 -44", "none", "#f4efe2", 7, op(.55)) for x in (660, 900)) + plate(990, 596, 52, "pie")
    return b


def p10():
    b = parlour("#7a5a38") + glow(800, 150, 700, "#ffd890", .35)
    b += g(old_man(sit=True, arm="M-6 -268 Q30 -200 110 -250"), 300, 760, 1.55) + g(old_woman(sit=True, arm="M-18 -262 Q30 -200 100 -240"), 1310, 760, 1.55, -1)
    b += table_cloth(330, 590, 940, 240)
    b += pot(520, 590, 120, 130) + pot(660, 586, 90, 90, "#6a7a5a") + plate(800, 590, 110, "mush") + pot(930, 586, 100, 110, "#a8823f") + plate(1070, 590, 90, "pie") + plate(600, 640, 80, "fish") + plate(960, 650, 100, "dump")
    return b + decanter(470, 650, "#d8a03a", 130) + path("M770 500 q-30 -40 0 -80 q30 -40 0 -80", "none", "#f4efe2", 14, op(.45)) + path("M850 500 q-30 -40 0 -80 q30 -40 0 -80", "none", "#f4efe2", 14, op(.4))


def melon_slice(x, y, s=1.0, rot=0):
    b = path("M-90 -40 Q0 80 90 -40 Z", "#4f7a3a") + path("M-76 -40 Q0 60 76 -40 Z", "#e8f0c8") + path("M-66 -40 Q0 44 66 -40 Z", "#c8404a")
    return g(b + "".join(ell(a, c, 5, 8, INK) for a, c in ((-30, -26), (0, -12), (30, -26), (-8, -32), (18, -2))), x, y, s, rot=rot)


def p11():
    b = outdoors("#6f9ac0", "#f6dda8", 620, sun=(1380, 160)) + tree(1350, 640, 200, 41, "#c8a03a") + tree(1070, 600, 120, 42, "#a8303a") + wattle(800, 1600, 700, 80)
    b += rect(0, 60, 760, 44, "#4a3020") + poly([(0, 0), (820, 0), (760, 70), (0, 70)], THATCH) + rect(60, 100, 26, 700, "#4a3020") + rect(690, 100, 26, 560, "#4a3020")
    b += g(chair(0, 0), 220, 830, 1.2) + g(old_man(sit=True, arm="M-6 -268 Q30 -200 110 -240"), 230, 830, 1.45) + melon_slice(440, 478, .85, -8)
    b += g(old_woman(arm="M-18 -262 Q40 -200 100 -220"), 900, 840, 1.4, -1) + table(520, 660, 240, 170) + plate(640, 656, 110) + melon_slice(600, 610, .9) + melon_slice(700, 614, .8, 14)
    return b + melon(1200, 860, 60) + melon(1330, 840, 46) + melon(1420, 880, 54, "#c9a23a") + sunflower(1540, 800, 240)


def p12():
    b = parlour(night=True) + stove(820, 780, 560, 600, False) + window(180, 140, 260, 280, "#16203c", "#34426a", "#5a3440", circ(370, 200, 34, "#f4ecc8") + stars(3, 20, 200, 300).replace('cx="', 'cx="2'))
    # asleep on the stove bench
    b += rect(780, 590, 640, 44, "#8a5a38", 8) + path("M880 592 Q1080 480 1360 592 Z", "#7a4a56") + ell(870, 566, 72, 34, "#f1ead8") + circ(900, 538, 40, SKIN) + path("M862 534 q10 -46 56 -36", "none", "#e8e2d8", 12) + path("M906 536 q8 6 18 0", "none", INK, 4) + path("M902 556 q10 4 18 -2", "none", "#7a4a3a", 4)
    b += g(bed(0, 0), 90, 760) + circ(190, 692, 34, SKIN) + path("M146 706 Q132 636 200 640 Q244 646 232 674 Q202 654 186 672 Q176 706 146 706 Z", "#f4efe2") + path("M194 690 q8 5 16 0", "none", INK, 4) + path("M238 712 Q360 660 520 718 L520 768 L238 768 Z", "#5d6b55") + candle(640, 640, 1.0) + table(560, 648, 160, 160)
    b += pot(690, 640, 56, 60, "#9a5a38", False) + g(cat(pose="curl"), 1450, 850, .9) + sofa_rug(560, 840, 520)
    return b + glow(640, 520, 520, "#ffb860", .28)


def p13():
    b = interior_table(True) + stove(1300, 780, 270, 500)
    b += g(chair(0, 0), 480, 820, 1.2) + g(old_man(sit=True, arm="M-6 -268 Q20 -190 92 -270"), 490, 820, 1.4) + g(old_woman(sit=True, sad=True, arm="M-18 -262 Q10 -240 34 -286"), 1010, 820, 1.4, -1)
    b += candle(750, 600, 1.0) + table(640, 608, 230, 200)
    # what he imagines: the little house on fire, seen as a thought
    b += circ(640, 330, 12, "#f1e6cc", op(.8)) + circ(600, 285, 20, "#f1e6cc", op(.85)) + ell(380, 190, 220, 130, "#f1e6cc", op(.92))
    b += hut(310, 270, 140, 56, gallery=False, seed=9) + path("M320 190 Q330 110 362 150 Q380 70 406 146 Q440 100 448 190 Z", "#e8702a") + path("M352 190 Q374 120 400 190 Z", "#ffc84a")
    return b


def p14():
    b = outdoors("#3a4a78", "#e8a068", 630, "#5a6038") + tree(120, 640, 180, 51, c1="#3a4a34", c2="#4a5a3a") + hut(300, 660, 600, 190, lit=True, seed=6, roof="#8a6a38") + tree(1500, 650, 190, 52, c1="#3a4a34", c2="#4a5a3a")
    b += britzka(1220, 840, 1.05, -1) + horse(900, 852, .95, flip=-1)
    b += g(old_woman(arm="M-18 -262 Q30 -250 86 -276"), 400, 850, 1.25) + g(old_man(arm="M-6 -268 Q40 -240 90 -290"), 250, 840, 1.25)
    return b + glow(600, 580, 420, "#ffc060", .35) + wattle(0, 130, 870, 80)


def p15():
    b = interior_table(True)
    b += g(chair(0, 0), 320, 830, 1.2) + g(old_man(sit=True, arm="M-6 -268 Q40 -210 100 -280"), 330, 830, 1.4)
    guest = man("#33556a", hair="#3d2418", tail=False) + path("M18 -322 q16 -8 36 0", "none", "#3d2418", 8)
    b += g(guest, 1250, 850, 1.4, -1) + g(old_woman(arm="M-18 -262 Q30 -290 76 -300", sad=True), 990, 840, 1.4, -1)
    b += table_cloth(520, 660, 380, 190) + candle(710, 650, 1.0) + pot(600, 656, 90, 90, "#7a8a9a") + plate(820, 656, 70, "pie")
    # his talk of war: a sabre and a lance, only dreamed of
    b += ell(480, 220, 190, 120, "#f1e6cc", op(.9)) + circ(500, 380, 16, "#f1e6cc", op(.8)) + path("M370 270 Q470 250 590 160", "none", "#8a929c", 14) + path("M390 250 L410 292", "none", GOLD, 14) + line(390, 150, 590, 290, "#6b4a30", 10) + poly([(376, 140), (408, 144), (394, 170)], "#8a929c")
    return b


def p16():
    b = parlour("#8a6a40") + window(1180, 110, 300, 320, "#e8a878", "#f8e0a8", "#a8523a") + glow(700, 250, 600, "#ffd890", .3)
    b += g(old_woman(arm="M-18 -262 Q50 -270 120 -250"), 330, 820, 1.7) + g(man("#33556a", hair="#7a4a28", tail=False), 1330, 850, 1.45, -1)
    b += table_cloth(470, 610, 690, 230) + "".join(decanter(x, 612, c, h) for x, c, h in ((600, "#b8c84a", 220), (730, "#c86a3a", 180), (860, "#e8c050", 240), (990, "#a8303a", 190)))
    b += decanter(1090, 618, "#6a9a58", 150) + "".join(path(f"M{x-20} 590 L{x+20} 590 L{x+5} 622 L{x+5} 648 L{x+18} 656 L{x-18} 656 L{x-5} 648 L{x-5} 622 Z", "#dfe8ec", e=op(.8)) for x in (665, 925))
    return b + "".join(sack(x, 190, c, .9) for x, c in ((150, "#c9b48a"), (240, "#a8b078"), (1020, "#c9b48a")))


def p17():
    b = sky("#6a4a30", "#3a2a20") + glow(800, 250, 800, "#ffd890", .35) + rect(0, 250, W, 650, "#f1ead8") + "".join(path(f"M0 {y} L1600 {y}", "none", "#d8ccb0", 3) for y in (330, 500, 700))
    b += rect(0, 262, W, 18, RED) + rect(0, 292, W, 8, RED)
    b += plate(300, 420, 180, "mush") + plate(760, 400, 170, "pie") + plate(1260, 430, 190, "dump") + plate(480, 640, 200, "pie") + plate(1060, 660, 210, "mush") + plate(1470, 700, 140, "fish") + plate(180, 780, 150, "fish")
    b += pot(1490, 400, 140, 170, "#9a5a38") + pot(90, 420, 120, 150, "#6a7a5a") + pot(780, 810, 160, 170, "#a8823f", False) + "".join(ell(720 + i * 30, 640 - (i % 2) * 8, 22, 14, "#6a8a3a") for i in range(5))
    return b + "".join(ell(x, y, 34, 17, "#6a8a3a", f'transform="rotate({r} {x} {y})"') for x, y, r in ((620, 530, 20), (900, 540, -30), (260, 560, 40), (1330, 560, -15)))


def p18():
    b = parlour("#8a7050") + window(990, 120, 340, 340, "#8fb0c8", "#e8dcae", "#a8523a", tree(1100, 540, 80, 61, n=10)) + frame_pic(220, 160, 150, 190, 2) + sofa_rug(760, 800, 900)
    b += g(chair(0, 0), 520, 810, 1.35) + g(old_woman(sit=True, arm="M-18 -262 Q20 -180 66 -150"), 530, 810, 1.5) + g(cat(pose="curl"), 740, 830, 1.35)
    b += g(old_man(arm="M-6 -268 Q30 -240 70 -300"), 1190, 850, 1.4, -1)
    return b + chest(120, 790, 220, 150)


def p19():
    b = sky("#141c30", "#2e3c40") + glow(1280, 150, 400, "#c8d8e8", .3) + circ(1280, 150, 56, "#e8ecd8")
    rd = R(63)
    for i in range(15):
        x = i * 116 + rd.uniform(-30, 30)
        b += path(f"M{x-30} 900 Q{x} 500 {x+rd.uniform(-40,40)} 0 L{x+rd.uniform(20,70)} 0 Q{x+30} 500 {x+36} 900 Z", "#1c2220" if i % 2 else "#252c26")
    b += "".join(circ(rd.uniform(0, W), rd.uniform(-40, 260), rd.uniform(60, 130), "#1d2f26", op(.9)) for _ in range(34))
    b += rect(0, 700, W, 200, "#1c261c") + "".join(circ(rd.uniform(0, W), rd.uniform(740, 880), rd.uniform(30, 80), "#243322") for _ in range(40))
    # eyes in the dark and the wild toms
    for x, y, s in ((380, 760, 1.5), (640, 700, 1.1), (1330, 780, 1.4)):
        b += g(cat("#4a4038", "#6a5a48", "walk", True), x, y, s, -1 if x > 1000 else 1)
    for x, y in ((180, 560), (900, 480), (1130, 600), (760, 590)):
        b += ell(x, y, 9, 6, "#e8d04a") + ell(x + 34, y, 9, 6, "#e8d04a") + line(x, y - 5, x, y + 5, INK, 3) + line(x + 34, y - 5, x + 34, y + 5, INK, 3)
    b += g(cat(pose="walk"), 990, 810, 1.35, -1) + path("M1440 900 L1440 610 L1600 590 L1600 900 Z", "#4a3424") + "".join(line(x, 600, x, 900, "#33241a", 6) for x in (1480, 1530, 1580))
    return b


def p19b():
    b = parlour("#7a6648") + window(1080, 130, 340, 380, "#8fb0c8", "#d8d0a8", "#a8523a", tree(1190, 600, 90, 65, n=10))
    b += g(chair(0, 0), 380, 820, 1.3) + g(old_woman(sit=True, arm="M-18 -262 Q40 -180 110 -170"), 390, 820, 1.5)
    b += ell(820, 842, 84, 22, "#e9e4d8") + ell(820, 836, 60, 13, "#fbf8f0") + g(cat(pose="walk", thin=True), 960, 850, 1.6, -1) + plate(670, 856, 70, "fish")
    return b


def p20():
    b = parlour(night=True) + window(900, 100, 460, 460, "#1c2444", "#8a6a80", "#4a2a38", tree(1000, 640, 110, 66, c1="#1c2a24", c2="#243428") + circ(1260, 200, 44, "#f4ecc8") + g(cat("#14101c", "#14101c", "sit"), 1180, 556, .9))
    b += g(chair(0, 0), 520, 830, 1.35) + g(old_woman(sit=True, sad=True, arm="M-18 -262 Q10 -200 30 -270"), 530, 830, 1.55)
    return b + candle(250, 620, 1.1) + table(140, 628, 230, 200) + glow(250, 450, 420, "#ffb860", .25)


def p21():
    b = parlour("#6a5a48") + window(640, 110, 320, 320, "#b8a898", "#e8d0a0", "#7a4a40") + chest(1180, 790, 330, 220) + frame_pic(180, 170, 130, 170, 0)
    # the two gowns on the open chest
    b += path("M1250 560 L1330 560 L1390 780 L1190 780 Z", "#8f8a88") + "".join(circ(1230 + (i % 5) * 32 + (i // 5) * 10, 620 + (i // 5) * 48, 8, "#e8d0b8") for i in range(15))
    b += g(chair(0, 0), 480, 820, 1.3) + g(old_woman(sit=True, arm="M-18 -262 Q40 -220 96 -232"), 490, 820, 1.45)
    b += g(chair(0, 0), 860, 820, 1.3) + g(old_man(sit=True, smile=False, arm="M-6 -268 Q20 -230 66 -300"), 860, 820, 1.4, -1)
    return b + candle(110, 650, .9) + table(30, 658, 170, 160)


def p22():
    b = parlour("#6a5640") + door(1230, 760, 220, 520) + sofa_rug(700, 820, 760)
    b += g(bed(0, 0), 90, 720, 1.15) + g(old_woman(sit=True, arm="M-18 -262 Q40 -250 110 -270"), 440, 800, 1.35)
    b += g(girl(dress="#efe7d2", skirt="#5a4a68", hair="#8a8078", stripes=False, arm="M-30 -262 Q-30 -200 20 -210"), 1010, 820, 1.4, -1)
    b += path("M975 438 Q1010 392 1056 440 Q1020 424 975 438 Z", "#a8523a") + "".join(circ(1034 + i * 13, 640 + (i % 2) * 12, 9, "none", f'stroke="{GOLD}" stroke-width="5"') for i in range(3))
    return b + candle(720, 640, .9) + table(640, 648, 170, 160)


def p23():
    b = parlour(night=True) + window(680, 120, 240, 260, "#10182e", "#243050", "#3a2432")
    b += rect(190, 520, 40, 300, WOOD2, 8) + rect(250, 700, 760, 60, "#7d6a58", 14) + rect(960, 640, 34, 180, WOOD2, 8) + ell(340, 650, 110, 50, "#f1ead8")
    b += circ(370, 610, 46, SKIN) + path("M318 628 Q300 548 380 548 Q432 556 420 590 Q384 564 360 586 Q348 628 318 628 Z", "#f4efe2") + path("M376 606 q10 6 20 0", "none", INK, 4) + path("M372 634 q12 2 22 -2", "none", "#7a4a3a", 4)
    b += path("M420 668 Q660 590 990 688 L990 730 L420 730 Z", "#6a5a78") + ell(560, 664, 24, 14, SKIN)
    b += g(chair(0, 0), 760, 850, 1.3) + g(old_man(sit=True, smile=False, arm="M-6 -268 Q40 -210 122 -196"), 760, 850, 1.45, -1)
    return b + candle(1220, 600, 1.2) + table(1110, 608, 230, 200) + glow(500, 500, 400, "#ffd890", .18)


def mourner(col, kerchief=None, hair="#3d2418"):
    b = path("M-40 -230 Q0 -250 40 -230 L58 0 L-58 0 Z", col) + circ(0, -274, 32, SKIN)
    if kerchief:
        return b + path("M-36 -262 Q-42 -318 4 -314 Q44 -312 34 -266 Q10 -300 -36 -262 Z", kerchief) + path("M-34 -266 L-50 -214 L-18 -238 Z", kerchief)
    return b + path("M-34 -274 Q-38 -316 2 -312 Q36 -310 32 -274 Q10 -296 -34 -274 Z", hair)


def p24():
    b = outdoors("#6fa0cc", "#e8ecd8", 600, sun=(240, 150)) + church(1280, 620, 1.1) + tree(110, 640, 150, 71) + tree(1540, 660, 130, 72) + wattle(900, 1160, 640, 60)
    b += "".join(path(f"M{x} {y} q20 -22 40 0 q20 -22 40 0", "none", "#4a4a58", 6) for x, y in ((520, 150), (700, 90), (900, 190)))
    for i, (x, c, k) in enumerate(((140, "#5a4a58", "#f1ead8"), (260, "#4a5a48", None), (380, "#6a3a3a", "#a8303a"), (1080, "#3a4a5a", None), (1200, "#5a4a30", "#e8d0a0"), (1330, "#4a3a4a", "#f1ead8"))):
        b += g(mourner(c, k), x, 780 + (i % 2) * 20, 1.0, 1 if x < 700 else -1)
    b += ell(740, 830, 230, 46, "#4a3424") + ell(940, 800, 130, 40, "#7a5a38") + cross(540, 800, 1.2) + g(old_man("#3d3238", smile=False), 900, 850, 1.2, -1) + flowers(420, 880, 4, ("#f4efe2", "#e8c050", "#8ab0d8"))
    return b


def p25():
    b = parlour("#4a4450", "#5a4436") + window(1000, 120, 320, 330, "#4a5470", "#c09080", None, line(1010, 400, 1300, 380, "#2a2438", 3))
    b += glow(1160, 600, 380, "#e8c0a0", .22) + poly([(1000, 650), (1320, 650), (1500, 880), (900, 880)], "#e8c8a0", op(.12))
    # the doorway where her chair was: only four marks in the clay floor
    b += "".join(ell(x, y, 26, 9, "#3a281e") for x, y in ((960, 740), (1140, 740), (930, 820), (1170, 820)))
    b += g(chair(0, 0), 400, 820, 1.3) + g(old_man(sit=True, smile=False, arm="M-6 -268 Q40 -230 40 -316"), 410, 820, 1.45) + "".join(ell(x, y, 5, 9, "#bcd8f0") for x, y in ((496, 366), (490, 402), (500, 440)))
    return b


def p26():
    b = sky("#2a2038", "#4a2c34") + rect(0, 660, W, 240, "#6b3a26") + "".join(rect(x, 140, 90, 520, "#3a2438", 40, op(.7)) for x in (80, 1430))
    b += glow(800, 150, 500, LAMP, .6) + line(800, 0, 800, 90, GOLD, 8) + ell(800, 130, 150, 24, GOLD) + "".join(g(rect(-8, -50, 16, 50, CREAM) + ell(0, -66, 8, 18, "#ffd36a"), x, 124) for x in (670, 735, 800, 865, 930))
    b += "".join(g(man(c, hair=h), x, 650, .62, f, e=op(.55)) for x, c, h, f in ((300, "#1c1a28", "#2a1a14", 1), (400, "#22202e", "#7a5a38", -1), (1180, "#1c1a28", "#3d2418", 1))) + g(lady("#5a3a58", "#2a1a14"), 1300, 660, .64, e=op(.6))
    sit = path("M-40 -150 L66 -150 L70 -112 L-40 -112 Z", "#1b1822") + rect(46, -150, 28, 150, "#1b1822") + path("M-50 -150 Q-60 -280 0 -300 Q50 -300 50 -150 Z", "#2a3350") + poly([(-8, -296), (8, -250), (26, -292)], CREAM)
    sit += circ(6, -338, 38, SKIN) + path("M-32 -340 Q-34 -386 10 -382 Q48 -382 44 -346 Q20 -372 -32 -340 Z", "#2a1a14") + circ(22, -340, 4, INK) + path("M16 -316 q12 8 24 -2", "none", "#7a4a3a", 4) + path("M0 -260 Q40 -200 100 -222", "none", "#2a3350", 28) + circ(108, -222, 13, SKIN)
    b += g(chair(0, 0), 560, 830, 1.3) + g(sit, 570, 830, 1.35) + g(lady("#a8c0b0", "#c89a58"), 440, 830, 1.15)
    b += ell(900, 650, 280, 50, "#2f5a44") + rect(870, 660, 60, 200, WOOD2) + "".join(g(rect(-30, -44, 60, 88, CREAM, 6) + circ(0, 0, 12, RED), x, y, 1, rot=r) for x, y, r in ((720, 528, -20), (762, 518, 0), (806, 524, 18))) + rect(900, 628, 92, 40, "#7a2438", 6)
    return b + "".join(circ(x, y, 17, GOLD) for x, y in ((1030, 650), (1060, 665), (1090, 648)))


def p27():
    b = sky("#6a6a80", "#c8a888", 0, 0, W, 640) + path("M0 580 Q500 520 900 590 Q1300 540 1600 580 L1600 660 L0 660 Z", "#7a7a52") + rect(0, 640, W, 260, "#6a6a40")
    b += tree(150, 660, 170, 81, c1="#5a5a34", c2="#6a6038", n=16) + hut(420, 690, 600, 190, tilt=3, seed=12, roof="#7d6a48") + hut(1250, 640, 190, 80, tilt=-14, gallery=False, seed=13, roof="#7d6a48")
    b += g(palisade(0, 130, 0, 100), 20, 800, rot=-12) + g(palisade(0, 90, 0, 100, seed=8), 270, 800, rot=16) + line(150, 820, 280, 860, "#8a6a48", 22)
    b += g(old_man("#7a5e44", arm="M-6 -268 Q40 -230 70 -230"), 860, 840, 1.1, rot=9) + g(dog("#a89878", "#6a5238"), 580, 850, 1.1) + g(dog("#8a7a68", "#4a3a2c", True), 1180, 850, 1.0, -1) + britzka(1420, 840, .8, -1)
    rd = R(82)
    return b + "".join(line(x := rd.uniform(0, W), y := rd.uniform(700, 900), x + rd.uniform(-16, 16), y - rd.uniform(16, 50), "#8a8a4a", 4) for _ in range(90))


def p28():
    b = parlour("#5a5048") + window(660, 130, 280, 300, "#8a8a9a", "#d0bc9a", None) + frame_pic(230, 200, 130, 170, 2) + door(1300, 660, 150, 380, "#7a4a30", True)
    b += g(chair(0, 0), 470, 820, 1.3) + g(old_man(sit=True, robe=True, napkin=True, arm="M-6 -268 Q20 -190 90 -260"), 480, 820, 1.45) + line(630, 440, 668, 404, "#c8c8cc", 9) + ell(674, 398, 18, 11, "#c8c8cc")
    b += g(girl(skirt="#6a6a78", arm="M-30 -262 Q-90 -230 -130 -228"), 920, 840, 1.35)
    b += table_cloth(620, 640, 440, 200) + decanter(960, 640, "#c8803a", 150) + plate(760, 636, 110, "pie")
    return b + g(girl(skirt="#4a4a58", stripes=False), 1390, 650, .55)


def p29():
    b = parlour("#4a4450", "#5a4436") + glow(620, 300, 560, "#e8c090", .2) + window(1130, 130, 280, 300, "#5a6480", "#c8a890", None)
    b += g(chair(0, 0), 480, 830, 1.5) + g(old_man(sit=True, robe=True, napkin=True, smile=False, arm="M-6 -268 Q50 -230 60 -306"), 490, 830, 1.65)
    b += "".join(ell(x, y, 7, 13, "#bcd8f0") for x, y in ((610, 292), (600, 340), (618, 392), (606, 448)))
    b += table_cloth(720, 640, 560, 210) + plate(880, 640, 110, "dump") + ell(930, 612, 40, 14, "#fbf8f0")
    # the plate that fell
    b += path("M1320 800 L1390 772 L1404 820 Z", "#f1ede2") + path("M1420 840 L1470 800 L1500 858 Z", "#f1ede2") + path("M1290 860 L1350 838 L1372 876 Z", "#f1ede2") + ell(1390, 868, 120, 16, "#fbf8f0", op(.6))
    return b + candle(1180, 630, .8)


def p30():
    b = sky("#4f8ac8", "#e8f0d8", 0, 0, W, 640) + glow(800, 90, 520, "#fff4c8", .7) + circ(800, 90, 60, "#fff8dc") + rect(0, 600, W, 300, "#7a9a48")
    b += tree(120, 700, 260, 91, "#c8303a", n=34) + tree(420, 640, 150, 92, "#c8a03a") + tree(1210, 640, 160, 93, "#5a3a7a") + tree(1510, 710, 270, 94, "#c8303a", n=34)
    b += path("M760 610 Q860 700 640 900 L1020 900 Q1010 720 800 610 Z", "#c9a870")
    b += "".join(sunflower(x, y, 170) for x, y in ((350, 760), (270, 800), (1300, 770), (1380, 810)))
    b += g(old_man(robe=True, smile=False, arm="M-6 -268 Q-20 -200 20 -170"), 830, 830, 1.3, -1)
    b += "".join(path(f"M{1000+i*44} {420-i*14} q30 {40+i*10} 0 {90+i*20}", "none", "#fff8dc", 8, op(.7 - i * .15)) for i in range(4))
    return b


def p31():
    b = sky("#8a8a98", "#d8c8a8", 0, 0, W, 620) + path("M0 560 Q500 500 900 570 Q1300 520 1600 560 L1600 660 L0 660 Z", "#8a8458") + rect(0, 620, W, 280, "#8a7a48") + church(1420, 560, .45)
    b += hut(130, 700, 520, 180, tilt=2, seed=14, roof="#77684a") + rect(212, 592, 90, 76, "#2a2018") + hut(760, 640, 220, 90, tilt=-16, gallery=False, seed=15, roof="#77684a") + hut(1060, 650, 190, 76, tilt=13, gallery=False, seed=16, roof="#77684a")
    b += "".join(rect(x, y, 60, 46, "#f4efe2", 4) + "".join(line(x + a, y + 10, x + a, y + 36, INK, 6) for a in d) for x, y, d in ((500, 560, (30,)), (840, 586, (22, 40)), (1130, 598, (16, 30, 44))))
    heir = man("#3a5a48", hair="#3d2418", tail=False) + path("M16 -322 q20 -8 40 4", "none", "#3d2418", 8) + "".join(circ(0, y, 6, GOLD) for y in (-240, -210, -180)) + rect(-50, -300, 34, 12, GOLD)
    b += g(heir, 860, 860, 1.25) + path("M936 658 Q1030 600 1000 540 Q980 610 920 642 Z", "#c8ccd4") + line(922, 652, 940, 640, "#6b4a30", 16)
    b += "".join(path(f"M{1130+i*40} 860 L{1150+i*40} 780 Q{1220+i*40} 740 {1196+i*40} 700 Q{1190+i*40} 750 {1136+i*40} 772 Z", "#c8ccd4") + line(1150 + i * 40, 782, 1130 + i * 40, 860, "#6b4a30", 14) for i in range(5))
    return b + chest(420, 860, 160, 90) + sack(620, 862, "#c9b48a", 1.2) + sack(360, 866, "#a8b078", 1.0)


PICTURES = {
    "01_homestead": p01, "01b_deserted_pond": p01b, "02_old_couple": p02, "03_rain_balcony": p03, "04_stoves": p04, "05_singing_doors": p05, "06_maids_room": p06,
    "07_jam_cauldron": p07, "08_oak_forest": p08, "08b_steward": p08b, "09_morning_coffee": p09, "10_dinner": p10, "11_watermelon": p11, "12_night_stove": p12,
    "13_what_if_fire": p13, "14_guests_arrive": p14, "15_war_talk": p15, "16_decanters": p16, "17_appetisers": p17, "18_grey_cat": p18, "19_wild_cats": p19,
    "19b_cat_returns": p19b, "20_pensive": p20, "21_last_wishes": p21, "22_yavdokha": p22, "23_deathbed": p23, "24_funeral": p24, "25_empty_chair": p25,
    "26_card_table": p26, "27_return": p27, "28_napkin": p28, "29_mnishki": p29, "30_voice_in_garden": p30, "31_deserted_estate": p31}


def cover(title_lines, author, sub):
    """3000x3000: evening at the little house; the two old people on the bench side by side with the grey cat."""
    b = sky("#1f2a50", "#e89a5a", 0, 0, 3000, 2350) + stars(401, 130, 900, 3000) + glow(2450, 1560, 700, "#ffd890", .6) + circ(2450, 1560, 110, "#ffe6b0")
    b += g(tree(0, 0, 330, 101, "#c8303a", "#35503a", "#4a6240", 36), 380, 2380) + g(tree(0, 0, 360, 102, "#c8a03a", "#35503a", "#4a6240", 36), 2660, 2400)
    b += g(hut(0, 0, 620, 190, lit=True, seed=7), 780, 2340, 2.3)
    b += rect(0, 2330, 3000, 670, "#3d4a2c") + path("M1340 2340 Q1180 2650 1000 3000 L1900 3000 Q1740 2650 1640 2340 Z", "#8a6a44")
    b += rect(900, 2330, 1200, 56, "#6b4226", 12) + rect(950, 2370, 56, 200, "#4a2f20") + rect(1994, 2370, 56, 200, "#4a2f20")
    b += g(old_man(sit=True), 1120, 2640, 1.95) + g(old_woman(sit=True), 1890, 2640, 1.95, -1) + g(cat(pose="sit"), 1500, 2336, 1.7)
    b += "".join(g(sunflower(0, 0, 220), x, y, s) for x, y, s in ((300, 2700, 1.9), (520, 2760, 1.4), (2480, 2720, 1.7), (2710, 2660, 2.0))) + g(goose(0, 0), 760, 2700, 1.6)
    txt = '<g font-family="Lora, Georgia, serif" text-anchor="middle">'
    txt += f'<text x="1500" y="260" font-size="100" letter-spacing="30" fill="#f0c878">{author}</text>'
    for i, (t, fs) in enumerate(title_lines):
        txt += f'<text x="1500" y="{570 + i*260}" font-size="{fs}" font-weight="700" fill="{CREAM}">{t}</text>'
    txt += rect(1270, 2800, 460, 6, GOLD) + rect(1370, 2830, 260, 3, GOLD) + f'<text x="1500" y="2945" font-size="84" letter-spacing="18" fill="{CREAM}">{sub}</text></g>'
    return svg(b + txt, 3000, 3000, vignette=False)


if __name__ == "__main__":
    os.makedirs("art", exist_ok=True)
    for name, f in PICTURES.items():
        _ids[0] = 0
        open(f"art/{name}.svg", "w", encoding="utf-8").write(svg(f()))
    _ids[0] = 0
    open("art/cover.svg", "w", encoding="utf-8").write(cover([("Old World", 270), ("Landowners", 270)], "NIKOLAI GOGOL", "A TALE · 1835"))
    _ids[0] = 0
    open("art/cover_ru.svg", "w", encoding="utf-8").write(cover([("Старосветские", 240), ("помещики", 270)], "НИКОЛАЙ ГОГОЛЬ", "ПОВЕСТЬ · 1835"))
    print(len(PICTURES), "pictures + 2 covers")

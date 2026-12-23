#!/usr/bin/env python3
"""The illustrations of Diary of a Madman: art/*.svg (1600x900) and the two covers (3000x3000). Petersburg rain, offices and lamplight, the little
dogs, and the madman's own pictures (the moon with the noses, the troika). Nothing violent is shown. No words in the pictures: they serve both
languages. Run in this folder, then render.py."""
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


# ---------------------------------------------------------------- the pictures
def p01():
    b = room("#566063", "#3d2c27", 640, "#b9b08e") + window(1100, 120, 300, 340, "#6e7a8c", "#a9afb4", "#6a4040")
    b += "".join(line(1110 + i * 27, 140 + (i % 3) * 60, 1118 + i * 27, 200 + (i % 3) * 60, "#dfe6ee", 3, op(.6)) for i in range(11))
    # the clock: past ten
    b += circ(760, 220, 92, WOOD) + circ(760, 220, 74, CREAM) + "".join(circ(760 + 62 * math.sin(a * math.pi / 6), 220 - 62 * math.cos(a * math.pi / 6), 4, INK) for a in range(12))
    b += line(760, 220, 760 - 36, 220 - 21, INK, 9) + line(760, 220, 760 + 52, 220 - 30, INK, 6) + circ(760, 220, 8, INK) + line(760, 312, 760, 420, GOLD, 5) + circ(760, 430, 24, GOLD)
    b += bed(90, 660) + g(man("#d9d2c0", hair="#7a5a38", hay=True, tail=False), 430, 760, 1.05)
    b += g(lady("#7a4b46", "#4a3426", bonnet="#d9cfb8"), 1370, 790, 1.1, -1) + g(boots(0, 0, 1.0), 1080, 790, .95)
    return b + glow(1250, 280, 420, "#cfd8e8", .22)


def p02():
    b = sky("#4a5466", "#8d939c") + house(0, 610, 420, 460, "#756d66", 3, 4, 11, .25) + house(1250, 610, 360, 420, "#857463", 3, 3, 12, .25)
    b += house(420, 610, 830, 400, "#8e7f70", 2, 5, 13, 0)
    b += rect(520, 420, 400, 190, "#3a2c24") + rect(540, 436, 360, 160, LAMP) + "".join(rect(560 + i * 70, 500, 44, 90, c, 12) for i, c in enumerate(("#8c2f2a", "#33556a", "#efeaf4", "#5a6b3c", "#7a4b6e")))
    b += rect(510, 404, 420, 24, "#5c3028") + rect(0, 610, W, 290, "#4b4d57") + "".join(ell(x, y, 90, 9, "#8f96a6", op(.35)) for x, y in ((200, 760), (690, 830), (1190, 720), (1420, 850), (520, 680)))
    # the director's carriage
    c = rect(-170, -260, 300, 170, "#1d2038", 50) + rect(-120, -232, 90, 76, "#b9c6d6", 18) + rect(-6, -232, 90, 76, "#b9c6d6", 18) + path("M130 -150 L190 -190 L190 -120", "none", INK, 12)
    c += "".join(circ(x, -52, 66, "none", f'stroke="{INK}" stroke-width="13"') + "".join(line(x, -52, x + 62 * math.cos(a), -52 + 62 * math.sin(a), INK, 6) for a in [i * math.pi / 4 for i in range(8)]) for x in (-120, 90))
    h = ell(300, -150, 100, 52, "#3a2a24") + "".join(line(x, -120, x + 6, 0, "#3a2a24", 18) for x in (230, 270, 350, 384)) + path("M360 -170 L420 -270 L478 -236 L420 -214 L396 -140 Z", "#3a2a24") + path("M368 -186 L404 -262", "none", INK, 14)
    b += g(c + h + line(160, -130, 260, -150, INK, 7), 980, 780)
    b += g(lady("#efe7f0", bonnet="#c9667a"), 720, 760, .82, -1) + g(man("#33303f", capes=True, hay=True), 240, 790, 1.05) + umbrella(300, 360, 130) + g(dog(), 560, 780, .8)
    return b + rain(2, 330, .4)


def p02b():
    b = sky("#59606e", "#7e848c", 0, 0, W, 430) + house(0, 430, W, 330, "#6f6560", 2, 11, 21, .3) + rect(0, 430, W, 470, "#52545e")
    b += "".join(rect(x + (i % 2) * 70, 460 + i * 90, 130, 74, "#5d606b", 18) for i in range(5) for x in range(-60, 1700, 150))
    for x, col in ((1080, "#5a3d54"), (1330, "#33556a")):
        b += path(f"M{x-100} 0 L{x+100} 0 L{x+160} 600 Q{x} 640 {x-160} 600 Z", col) + ell(x - 40, 636, 46, 18, INK) + ell(x + 70, 640, 46, 18, INK)
    b += umbrella(1210, 100, 280, "#2d2740")
    b += g(dog("#efe0bc", "#a9763f"), 470, 770, 2.1) + g(dog("#a98a70", "#5a3d2e", collar="#33806a"), 900, 770, 1.9, -1)
    b += "".join(path(f"M{x} {y} q18 -24 0 -48", "none", CREAM, 6, op(.8)) for x, y in ((660, 520), (690, 510), (720, 520)))
    return b + rain(3, 260, .35)


def p03():
    b = sky("#2f3a56", "#9a8590") + stars(31, 40, 200) + house(0, 640, 260, 300, "#4c4754", 4, 3, 32, .35) + house(1330, 640, 300, 340, "#55464c", 4, 3, 33, .35)
    b += house(330, 640, 960, 560, "#8a7462", 5, 11, 34, .38)
    b += rect(760, 520, 100, 120, "#2a1c18", 40) + rect(0, 640, W, 60, "#6a6570") + sky("#2b3350", "#151a2c", 0, 700, W, 200)
    b += "".join(line(x, y, x + 60, y, LAMP, 4, op(.4)) for x, y in [(R(i).uniform(350, 1200), 730 + i * 7) for i in range(22)])
    b += path("M60 760 Q330 590 600 760 L600 710 Q330 540 60 710 Z", "#4a3c38") + "".join(line(x, 700 - 120 * math.sin((x - 60) / 540 * math.pi), x, 640 - 120 * math.sin((x - 60) / 540 * math.pi), INK, 6) for x in range(80, 600, 44))
    b += path("M80 638 Q330 480 580 638", "none", INK, 9) + street_lamp(1210, 700) + g(man("#26232f", capes=True, hay=True), 1090, 690, .62, -1) + umbrella(1060, 400, 75)
    b += g(lady("#4f3a54", bonnet="#8a6a7a"), 740, 660, .36) + g(lady("#33556a", bonnet="#cfc0a0"), 800, 662, .36) + g(dog(), 860, 668, .36)
    return b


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


def p04():
    b = room("#3c5a4c", "#4a2c20") + bookcase(60, 60, 390, 590, 41) + bookcase(1150, 60, 390, 590, 42) + window(640, 90, 300, 330, "#8895aa", "#d2cbb8", "#7a2f30")
    b += g(chair(0, 0), 470, 800, 1.15) + g(man("#25364a", hay=True, tail=False), 500, 760, 1.05) + table(520, 600, 640, 230)
    b += jar(900, 590, 90, 100, "#33556a") + "".join(quill(920 + i * 9, 500, -42 + i * 12, .95, CREAM if i % 3 else "#d9d2c0") for i in range(8))
    b += paper(710, 575, 190, 40, -3, 2) + paper(1060, 578, 120, 34, 5, 2) + quill(640, 575, 50, .6) + line(668, 552, 700, 566, "#8c2f2a", 5)
    return b + candle(1100, 585, .8)


def p04b():
    b = sky("#4a5e52", "#2a2a2c", 0, 0, W, 430) + rect(560, 0, 330, 430, "#e9d9a8") + glow(725, 200, 560, "#ffe9b0", .6) + rect(546, 0, 20, 430, CREAM) + rect(884, 0, 20, 430, CREAM)
    b += rect(0, 420, W, 480, "#8a5328")
    r = R(43)
    for row in range(8):
        for col in range(16):
            x, y = col * 120 - 60 + row % 2 * 60, 420 + row * 62
            b += poly([(x, y), (x + 60, y - 4), (x + 120, y + 58), (x + 60, y + 62)], r.choice(("#9a6030", "#7f4a22", "#a86c38")), op(.85))
    b += path("M590 0 L840 0 Q870 330 1010 560 Q720 620 440 560 Q570 330 590 0 Z", "#f2eef6") + "".join(path(f"M{700+i*36} 120 Q{690+i*90} 380 {650+i*150} 575", "none", "#c9c3d6", 6) for i in range(-1, 3))
    b += ell(700, 590, 46, 18, "#efe0cc") + ell(820, 592, 46, 18, "#efe0cc")
    b += poly([(1020, 700), (1140, 640), (1230, 726), (1110, 790)], "#ffffff", f'stroke="{GOLD}" stroke-width="4"') + path("M1080 710 L1140 690 M1100 740 L1180 718", "none", "#d8d4e0", 5)
    b += path("M1600 640 Q1440 650 1300 700", "none", "#25364a", 90) + ell(1280, 712, 40, 28, SKIN) + path("M1260 704 L1214 712 M1262 720 L1222 736", "none", SKIN, 15)
    return b + glow(1120, 710, 200, "#fff4d0", .45)


def p05():
    b = room("#6a6450", "#43312a") + window(80, 90, 240, 320, "#8b93a2", "#bfc0ba") + window(1270, 90, 240, 320, "#8b93a2", "#bfc0ba")
    b += rect(640, 90, 320, 230, WOOD2) + "".join(rect(656 + (i % 4) * 74, 104 + (i // 4) * 70, 66, 62, "#b9a67c", 4) for i in range(12))
    for x in (120, 1180):
        b += g(man("#2c2c3a", hair="#3a2a22", tail=False), x + 150, 700, .7) + table(x, 560, 300, 110) + paper(x + 90, 548, 110, 30, -4, 2) + paper(x + 220, 540, 70, 50, 3, 3)
    chief = man("#1f3a30", hair="#c9a860", head=True)
    chief += path("M-6 -386 Q-14 -452 30 -440 Q58 -428 36 -410 Q30 -430 12 -420 Q24 -398 -6 -386 Z", "#c9a860") + path("M-26 -240 Q0 -200 34 -246", "none", GOLD, 6) + circ(34, -246, 8, GOLD)
    b += g(chief, 780, 860, 1.35, -1) + g(man("#34303f", hay=True, tail=False), 450, 850, 1.15) + table(330, 700, 330, 170) + paper(480, 686, 150, 38, -3, 3)
    b += path("M680 480 L590 520", "none", "#1f3a30", 34) + circ(580, 525, 17, SKIN)
    return b


def p06():
    b = rect(0, 0, W, H, "#241018") + sky("#e7a860", "#8a4a38", 240, 100, 1120, 480)
    b += poly([(240, 580), (1360, 580), (1480, 660), (120, 660)], "#7a4a28") + "".join(line(800 + i * 90, 580, 800 + i * 112, 660, "#5a3018", 4) for i in range(-6, 7))
    b += "".join(house(x, 580, 150, h, "#a86a48", 2, 2, x, .5) for x, h in ((300, 200), (1130, 240)))
    fool = man("#b8362c", hair="#e0b050", legs="#2f3a5e", tail=False) + line(-56, -180, 58, -180, GOLD, 12)
    b += g(fool + path("M-40 -292 Q-110 -330 -130 -380", "none", "#b8362c", 28) + circ(-132, -384, 14, SKIN), 720, 620, .95, rot=-6) + g(lady("#33806a", bonnet=GOLD), 950, 620, .9, -1)
    for sx, s in ((0, 1), (W, -1)):
        b += g(path("M0 0 L300 0 Q200 300 270 700 L0 700 Z", "#8a1f28") + "".join(path(f"M{40+i*60} 0 Q{20+i*46} 340 {50+i*54} 700", "none", "#5c101a", 16) for i in range(4)), sx, 0, 1, s)
    b += path("M0 0 H1600 V90 " + "".join(f"Q{1600-i*200-100} 180 {1600-(i+1)*200} 90 " for i in range(8)) + "Z", "#8a1f28") + path("M0 92 " + "".join(f"Q{i*200+100} 182 {(i+1)*200} 92 " for i in range(8)), "none", GOLD, 8)
    r = R(61)
    for row, y in enumerate((760, 850)):
        for i in range(11):
            x = i * 155 + row * 70 + r.uniform(-20, 20)
            b += path(f"M{x-80} 900 Q{x-70} {y} {x} {y} Q{x+70} {y} {x+80} 900 Z", "#120a10") + circ(x, y - 26, 38, "#1c1016")
    return b + "".join(glow(x, 665, 90, LAMP, .8) for x in range(260, 1400, 140))


def p07():
    b = room("#a8808c", "#5a3a34", 660, "#f0d8d8") + window(1210, 80, 270, 400, "#b9c6e0", "#f2dcc8", "#d8a8b4")
    b += ell(640, 300, 170, 220, GOLD) + ell(640, 300, 146, 196, "#cfdcE4") + path("M540 220 Q600 130 690 130", "none", "#ffffff", 14, op(.7))
    b += table(380, 560, 520, 220, "#d9b98a", "#a8845a") + path("M380 582 Q510 660 640 590 Q770 660 900 582", "none", "#f6e6ee", 24)
    b += jar(420, 552, 52, 70, "#7aa8b8") + jar(488, 552, 40, 110, "#c97a9a") + jar(544, 552, 66, 52, "#e8d8a0") + jar(740, 552, 40, 96, "#9a8ac0") + jar(798, 552, 56, 62, "#e89a8a")
    b += flowers(900, 556, 7) + g(chair(0, 0, "#c9a468"), 1060, 800, 1.1, -1)
    b += path("M960 440 Q1030 420 1080 450 L1130 560 Q1260 700 1240 800 Q1120 830 990 800 Q1040 700 1010 590 L930 520 Q920 470 960 440 Z", "#f6f2fa", e=op(.88))
    b += "".join(path(f"M{1050+i*36} 580 Q{1060+i*60} 700 {1040+i*70} 805", "none", "#cfc6dc", 6) for i in range(4))
    b += rect(220, 790, 190, 36, "#c97a9a", 16) + rect(240, 822, 18, 40, GOLD) + rect(372, 822, 18, 40, GOLD) + ell(470, 862, 52, 16, "#f6e6ee")
    return b + glow(1340, 260, 430, "#fff0d8", .35)


def spire(x, y, s=1.0, col="#3a3450"):
    return g(rect(-120, -150, 240, 150, col) + rect(-60, -260, 120, 112, col) + path("M-44 -260 Q0 -330 44 -260 Z", col) + poly([(-12, -300), (0, -520), (12, -300)], GOLD) + circ(0, -522, 9, GOLD), x, y, s)


def prospect(c1, c2, wall="#4a4054", lit=.4):
    b = sky(c1, c2) + spire(800, 560, 1.0)
    b += house(0, 640, 280, 480, wall, 4, 3, 81, lit) + house(290, 610, 200, 360, "#5a4a56", 3, 2, 82, lit) + house(500, 580, 150, 220, "#4a4256", 3, 2, 83, lit)
    b += house(950, 580, 150, 230, "#554656", 3, 2, 84, lit) + house(1110, 610, 200, 370, "#4a4054", 3, 2, 85, lit) + house(1320, 640, 300, 490, "#5c4a52", 4, 3, 86, lit)
    b += rect(0, 640, W, 260, "#4a4652") + poly([(640, 580), (960, 580), (1300, 900), (300, 900)], "#57525e")
    return b


def p08():
    b = prospect("#2c3050", "#d88a68") + street_lamp(420, 720, 330) + street_lamp(1180, 720, 330) + street_lamp(640, 620, 170) + street_lamp(960, 620, 170)
    b += g(man("#2a2632", capes=True, hay=True), 330, 860, 1.1) + g(dog("#efe0bc"), 800, 810, 1.1) + g(dog("#a98a70", "#5a3d2e", collar="#33806a"), 1080, 770, .85, -1)
    return b + line(400, 600, 520, 640, "#2a2632", 30) + circ(524, 642, 15, SKIN)


def p09():
    b = sky("#8a8678", "#a89c80") + house(0, 800, 520, 720, "#6a6250", 5, 4, 91, .15) + house(1100, 800, 500, 760, "#5c5648", 5, 4, 92, .15)
    b += house(520, 660, 580, 460, "#7a6a56", 4, 5, 93, .2) + rect(0, 660, W, 240, "#4c463e")
    b += path("M130 800 L130 560 Q240 450 350 560 L350 800 Z", "#1c1812")
    b += rect(1160, 520, 340, 280, "#3a2c1c") + rect(1180, 540, 300, 130, "#d9b060") + rect(1140, 500, 380, 30, "#5c3028") + rect(1140, 700, 380, 100, "#6b4a2c")
    for i, (x, y) in enumerate([(1190, 690), (1270, 694), (1350, 688), (1430, 694), (1230, 640), (1310, 636), (1390, 642)]):
        b += circ(x, y, 42, "#8fae66") + path(f"M{x-34} {y-8} Q{x} {y+34} {x+34} {y-14} M{x-4} {y-40} Q{x+18} {y} {x-6} {y+40}", "none", "#c6d89a", 5)
    r = R(94)
    for cx, cy in ((240, 520), (700, 240), (960, 200)):
        b += "".join(circ(cx + r.uniform(-90, 90) + i * 6, cy - i * 20, 26 + i * 5, "#d6d0c0", op(.22)) for i in range(11))
    man_ = man("#2a2632", capes=True, hay=True) + path("M40 -292 Q92 -300 44 -346", "none", "#2a2632", 28) + circ(44, -346, 15, SKIN)
    b += g(man_, 720, 850, 1.15, rot=12)
    return b + "".join(line(x, y, x - 90, y, CREAM, 6, op(.5)) for x, y in ((570, 560), (550, 650), (580, 740)))


def desk_close(wall="#2c2436"):
    return sky(wall, "#171220") + rect(0, 560, W, 340, WOOD) + rect(0, 560, W, 22, "#8a4a34") + "".join(path(f"M0 {600+i*60} Q500 {580+i*62} 1600 {612+i*58}", "none", WOOD2, 5, op(.6)) for i in range(5))


def p10():
    b = desk_close() + candle(330, 640, 2.0)
    for x, y, rot in ((760, 720, -14), (880, 690, 6), (800, 650, 18), (930, 750, -4)):
        b += paper(x, y, 230, 150, rot, 7)
    b += rect(1120, 640, 250, 160, "#e3d4b0", 6, 'transform="rotate(8 1245 720)"') + path("M1110 700 L1390 736 M1260 636 L1226 812", "none", RED, 14) + path("M1243 718 q-70 -60 -50 4 q10 30 50 -4 q70 -50 44 14 q-18 24 -44 -14", "none", RED, 10)
    b += "".join(circ(x, 820, 56, "#cfe0e8", f'stroke="{GOLD}" stroke-width="12" fill-opacity=".25"') for x in (560, 710)) + path("M616 812 Q636 790 654 812 M504 812 L440 770 M766 812 L840 790", "none", GOLD, 10)
    return b + g(ell(0, 0, 30, 22, "#e9d7b0") + "".join(circ(x, y, 13, "#e9d7b0") for x, y in ((-26, -24), (0, -34), (26, -24))), 1450, 640, 1.0, e=op(.55))


def p11():
    b = room("#4a3550", "#4a2c28", 660, "#d8b878") + window(1120, 100, 300, 340, "#141a3a", "#3a4066", "#7a2f40", circ(1330, 190, 40, CREAM) + stars(111, 0))
    b += rect(300, 690, 340, 90, "#8c2f2a", 40) + g(dog("#efe0bc", sit=True), 470, 710, 2.3) + table(600, 560, 560, 240)
    b += paper(790, 542, 280, 54, -3, 3) + jar(990, 552, 60, 64, "#2f3a5e") + quill(740, 516, -30, 1.1) + candle(1090, 552, 1.05)
    b += path("M530 560 Q640 540 716 522", "none", "#e9d7b0", 34) + ell(722, 520, 26, 18, "#e9d7b0")
    return b


def p12():
    b = sky("#5a3a3c", "#241820") + rect(0, 500, W, 400, "#ece4d4") + "".join(path(f"M{x} 500 L{x-40} 900", "none", "#d6ccb8", 6) for x in range(120, 1700, 200))
    b += glow(800, 120, 700, LAMP, .35)
    def plate(x, y, r): return ell(x, y, r, r * .32, "#ffffff") + ell(x, y - 4, r * .72, r * .22, "#e8eef2", f'stroke="#33556a" stroke-width="6"')
    b += plate(520, 640, 270) + ell(500, 616, 120, 64, "#a9682c") + ell(596, 590, 44, 36, "#a9682c") + path("M420 596 Q360 540 330 566 M440 646 Q380 690 336 668", "none", "#8a4f1e", 22) + circ(330, 566, 16, CREAM) + circ(336, 668, 16, CREAM)
    b += path("M640 640 Q700 622 700 660 Q640 690 560 662 Z", "#c98a3a")
    b += plate(1060, 590, 200) + "".join(ell(x, y, 17, 13, "#e8d0a0") for x, y in ((990, 580), (1034, 592), (1080, 574), (1122, 590), (1056, 566)))
    bone = line(-110, 0, 110, 0, "#f2ead6", 46) + "".join(circ(x, y, 36, "#f2ead6") for x in (-120, 120) for y in (-24, 24))
    b += g(ell(0, 20, 170, 40, "#8a7a62", op(.28)) + g(line(-110, 0, 110, 0, "#a8905c", 58) + "".join(circ(x, y, 42, "#a8905c") for x in (-120, 120) for y in (-24, 24))) + bone, 1050, 790, 1.15, rot=-9) + jar(1330, 560, 90, 180, "#7a2f40") + jar(250, 540, 120, 90, "#c9ccd2")
    b += g(dog("#efe0bc", sit=True), 1430, 960, 2.3, -1)
    return b


def p13():
    b = room("#50304a", "#3c2420", 640, "#c79a4a") + window(70, 100, 260, 360, "#c9a878", "#f0d8a8", "#7a2f30")
    b += rect(1120, 130, 300, 380, GOLD) + rect(1142, 152, 256, 336, "#2c2230") + circ(1270, 270, 56, "#b99a86") + path("M1180 488 Q1270 300 1360 488 Z", "#1c1620")
    d = rect(-70, -170, 140, 170, "#1b1822") + ell(-40, -6, 50, 14, INK) + ell(50, -6, 50, 14, INK) + path("M-96 -340 Q0 -390 96 -340 Q150 -220 104 -140 Q0 -110 -104 -140 Q-150 -220 -96 -340 Z", "#1f3a30")
    d += circ(0, -420, 62, SKIN) + path("M-62 -420 Q-70 -480 -20 -476 Q-52 -456 -48 -410 Z", "#cfc8bc") + path("M62 -420 Q70 -480 20 -476 Q52 -456 48 -410 Z", "#cfc8bc") + circ(-22, -424, 6, INK) + circ(22, -424, 6, INK) + path("M-24 -388 Q0 -372 24 -388", "none", "#7a4a3a", 6)
    d += path("M-60 -358 L36 -140 L70 -158 L-26 -370 Z", RED) + "".join(circ(-6, y, 8, GOLD) for y in (-300, -258, -216)) + "".join(circ(52, -268, 6, GOLD) for _ in range(1))
    d += g(poly([(0, -34), (9, -9), (34, 0), (9, 9), (0, 34), (-9, 9), (-34, 0), (-9, -9)], "#e8e4f0") + circ(0, 0, 10, GOLD), 62, -280)
    d += path("M-92 -310 Q-150 -250 -60 -250", "none", "#1f3a30", 44) + path("M92 -310 Q170 -300 200 -250", "none", "#1f3a30", 44) + circ(204, -246, 22, SKIN)
    b += g(d, 650, 800, 1.2) + g(dog("#efe0bc"), 960, 640, 1.5, -1) + path("M800 520 Q860 540 894 510", "none", RED, 18)
    b += table(820, 650, 330, 160)
    return b


def chandelier(x, y):
    b = line(x, 0, x, y, GOLD, 6) + path(f"M{x-170} {y+20} Q{x} {y+120} {x+170} {y+20}", "none", GOLD, 9) + ell(x, y + 90, 26, 36, GOLD)
    for dx in (-170, -110, -50, 50, 110, 170):
        yy = y + 20 + 50 * (1 - (dx / 170) ** 2)
        b += glow(x + dx, yy - 40, 60, LAMP, .8) + rect(x + dx - 5, yy - 34, 10, 36, CREAM) + ell(x + dx, yy - 44, 6, 11, "#ffd36a") + path(f"M{x+dx} {yy+8} l-9 24 l9 14 l9 -14 Z", "#cfe0f0", e=op(.8))
    return b


def p14():
    b = room("#8a5a58", "#9a6a38", 640, "#f0d8a0")
    for x in (80, 420, 1000, 1340):
        b += path(f"M{x} 640 L{x} 220 Q{x+90} 110 {x+180} 220 L{x+180} 640 Z", "#2c2c50") + line(x + 90, 160, x + 90, 640, CREAM, 8) + rect(x - 24, 200, 22, 440, CREAM)
    b += chandelier(800, 110)
    for x, y, s, dc in ((330, 790, 1.0, "#e8a0b0"), (800, 730, .82, "#f6f2fa"), (1220, 820, 1.1, "#a8c0e0")):
        b += g(man("#1b1c2c", hair="#241a14"), x - 62, y, s) + g(lady(dc), x + 56, y + 6, s, -1) + path(f"M{x-40} {y-240*s} L{x+30} {y-224*s}", "none", "#1b1c2c", 20)
    return b


def p15():
    b = room("#a89470", "#5a3a2a", 700, "#f0e0b8")
    view = rect(330, 470, 940, 130, "#7f9a58")
    view += "".join(rect(x, 420, 36, 180, "#8a6a48") for x in range(330, 1270, 52)) + line(330, 460, 1270, 460, "#6a4a30", 14)
    r = R(151)
    view += path("M340 80 Q520 190 680 170 M460 160 Q520 230 520 290", "none", "#5a3a2a", 14) + "".join(circ(r.uniform(330, 720), r.uniform(70, 300), r.uniform(9, 20), r.choice(("#ffffff", "#f6d0d8", "#fbe8ec"))) for _ in range(110))
    view += g(dog("#b98a50", "#5a3418", collar=INK), 1080, 590, 2.0, -1) + g(dog("#f2ece0", "#3a2c24"), 640, 440, .75)
    b += window(330, 60, 940, 540, "#8ab4e0", "#e8ecd8", "#b8525a", view)
    b += rect(250, 628, 1100, 70, "#e8dcc0", 8) + rect(660, 600, 260, 44, "#8c2f2a", 20) + g(dog("#efe0bc", sit=True), 790, 622, 1.7)
    b += path("M900 530 Q930 500 924 460", "none", "#efe0bc", 26)
    return b


def p16():
    b = room("#4a6670", "#4a2c28", 650, "#d8c89a") + window(1230, 90, 260, 370, "#c0c8d8", "#f0e0c8", "#b8525a")
    b += rect(360, 90, 280, 500, GOLD) + rect(384, 114, 232, 452, "#b8ccd4") + path("M400 260 Q470 140 590 140", "none", "#ffffff", 14, op(.6))
    teplov = man("#202850", hair=INK) + path("M-26 -366 Q-42 -318 8 -312 Q-20 -330 -10 -366 Z", INK) + path("M-30 -294 Q-18 -220 -40 -140 M30 -294 Q18 -220 40 -140", "none", GOLD, 9) + path("M40 -292 Q104 -330 36 -388", "none", "#202850", 28) + circ(36, -388, 14, SKIN)
    b += g(teplov, 500, 590, .85, e=op(.45)) + g(teplov, 560, 820, 1.2, -1)
    b += g(chair(0, 0), 1150, 800, 1.1, -1) + g(lady("#f0dce4"), 1090, 800, 1.1, -1) + table(840, 640, 240, 170) + paper(940, 626, 140, 30, 4, 0, "#f6e0c0") + line(900, 622, 1000, 610, "#b8525a", 8)
    b += rect(150, 770, 220, 60, "#8c2f2a", 28) + g(dog("#efe0bc", sit=True), 250, 790, 1.2)
    return b


def p17():
    b = room("#6a5a48", "#3d2a22", 660, "#d8c89a")
    sh = ell(0, 0, 260, 170, "#1c1418") + ell(290, -30, 82, 60, "#1c1418") + path("M240 -20 L300 -40", "none", "#1c1418", 70) + "".join(ell(x, 150, 56, 40, "#1c1418") for x in (-150, 140)) + path("M-250 40 L-320 90 L-230 90 Z", "#1c1418")
    sh += "".join(path(d, "none", "#6a5a48", 10) for d in ("M-190 -30 Q0 -170 190 -30", "M-90 -118 L-120 70", "M80 -122 L110 70", "M-200 40 Q0 90 200 40"))
    b += g(sh, 950, 300, 1.15, e=op(.5)) + glow(240, 400, 600, LAMP, .4)
    b += g(chair(0, 0), 500, 800, 1.2) + g(man("#34303f", hay=True, tail=False), 560, 800, 1.35) + table(520, 640, 720, 210)
    b += paper(820, 626, 200, 36, -3, 2) + jar(1010, 630, 70, 80, "#2f3a5e") + "".join(quill(1024 + i * 12, 556, -30 + i * 16, .75) for i in range(5)) + quill(660, 600, -50, .8)
    return b + candle(340, 660, 1.2) + table(240, 660, 200, 190)


def wedding_crown(x, y):
    return g(path("M-80 0 Q-110 -90 -40 -110 Q0 -190 40 -110 Q110 -90 80 0 Z", "none", "#e8b94f", 14) + rect(-84, -8, 168, 30, "#e8b94f", 8) + path("M0 -164 L0 -214 M-20 -194 L20 -194", "none", "#e8b94f", 10) + "".join(circ(a, 7, 9, c) for a, c in ((-50, RED), (0, "#4a7ab0"), (50, RED))), x, y)


def p18():
    b = sky("#3a2c4c", "#1c1424") + glow(800, 330, 800, LAMP, .4)
    for x in (180, 1420):
        b += rect(x - 120, 120, 240, 420, GOLD, 100) + rect(x - 96, 144, 192, 372, "#5a2830", 80) + circ(x, 270, 52, "#c99a70") + path(f"M{x-80} 510 Q{x} 250 {x+80} 510 Z", "#33406a") + circ(x, 270, 78, "none", f'stroke="{GOLD}" stroke-width="10"')
    b += rect(260, 640, 1080, 260, "#7a2230") + rect(260, 640, 1080, 26, GOLD) + "".join(path(f"M{x} 666 l24 40 l24 -40", "none", GOLD, 6) for x in range(270, 1320, 70))
    b += wedding_crown(590, 612) + wedding_crown(1010, 612)
    b += "".join(circ(x, 606, 34, "none", f'stroke="#f4d070" stroke-width="11"') for x in (776, 824))
    return b + candle(410, 640, 1.2) + candle(1190, 640, 1.2)


def p19():
    b = sky("#2c2436", "#1c1620", 0, 0, W, 360) + rect(0, 340, W, 560, "#4a2c20") + "".join(line(0, y, W, y, "#33190f", 5) for y in range(400, 900, 74))
    b += candle(1370, 460, 1.2)
    r = R(191)
    for _ in range(120):
        x, y = r.uniform(150, 1450), r.triangular(380, 890, 680)
        pts = [(x + r.uniform(-46, 46), y + r.uniform(-28, 28)) for _ in range(r.choice((3, 4)))]
        b += poly(pts, r.choice(("#efe6cf", "#e0d0a8", "#f6f0e0"))) + line(x - 16, y, x + 14, y + r.uniform(-6, 6), "#6b5a4a", 3)
    for x, h in ((330, 380), (560, 420)):
        b += path(f"M{x-60} 0 L{x+60} 0 L{x+50} {h-60} L{x-40} {h-60} Z", "#1b1822") + path(f"M{x-48} {h-70} L{x+48} {h-70} Q{x+130} {h-40} {x+122} {h} L{x-50} {h} Z", INK)
    return b


def p20():
    b = room("#51485a", "#3d2a22", 700, "#c9b890") + window(80, 120, 260, 340, "#9aa2b4", "#d0ccc0")
    b += rect(850, 50, 480, 720, GOLD, 24) + rect(880, 80, 420, 660, "#c0d0da", 10) + path("M900 330 Q990 120 1180 110", "none", "#ffffff", 18, op(.55))
    gen = man("#1c2c50", hair="#7a5a38", hay=True) + path("M-52 -294 L66 -150 L48 -128 L-66 -270 Z", "#4a8ad0") + "".join(ell(x, -302, 30, 12, "#f4d070") + "".join(line(x + d, -298, x + d, -274, "#f4d070", 5) for d in range(-22, 24, 9)) for x in (-56, 56))
    gen += "".join(circ(x, y, 7, "#f4d070") for x in (-20, 20) for y in (-240, -205, -170)) + path("M-46 -318 L46 -318", "none", "#f4d070", 10)
    b += g(gen, 1090, 720, 1.4, -1) + g(man("#34303f", hay=True), 560, 840, 1.45)
    return b + glow(1090, 300, 360, "#fff0c0", .3)


def spain(x, y, s, fill, stroke):
    d = "M-200 -110 L-120 -128 L-30 -112 L60 -116 L150 -92 L212 -78 L190 -40 L140 -4 L118 40 L90 96 L20 108 L-60 118 L-104 134 L-136 100 L-160 96 L-150 20 L-168 -40 L-212 -62 Z"
    return g(path(d, fill, stroke, 7) + path("M-158 94 L-148 18 L-166 -42", "none", stroke, 4) + circ(-6, -6, 14, RED), x, y, s)


def p21():
    b = room("#5a4a3a", "#3d2a22", 620, "#c9b890") + rect(990, 80, 520, 380, "#e8d8ac", 6) + spain(1250, 260, 1.15, "#c9a468", "#7a4a30") + "".join(circ(x, y, 9, GOLD) for x, y in ((1004, 94), (1496, 94), (1004, 446), (1496, 446)))
    b += window(80, 100, 250, 320, "#9aa2b4", "#cfc8b8")
    b += g(chair(0, 0), 560, 820, 1.25) + g(man("#34303f", hay=True, tail=False), 620, 820, 1.4)
    news = path("M-240 -170 L0 -140 L240 -170 L240 150 L0 180 L-240 150 Z", "#e9e2d0") + line(0, -140, 0, 180, "#a89c84", 6) + rect(-216, -136, 190, 30, "#3a3040") + rect(30, -132, 180, 20, "#3a3040")
    news += "".join(line(x, y, x + 180, y + (14 if x < 0 else -14), "#8a8072", 6) for x in (-212, 32) for y in range(-76, 140, 28)) + crown(120, 0, .55, "#3a3040")
    b += g(news, 700, 520, 1.0, rot=-3) + circ(462, 540, 22, SKIN) + circ(940, 528, 22, SKIN)
    return b + table(900, 660, 420, 180) + paper(1060, 640, 220, 40, 5, 3) + paper(1150, 622, 200, 36, -6, 3) + candle(960, 650, .9)


def p22():
    b = room("#4c5560", "#4a3226", 620, "#c9b890") + bed(60, 640) + window(1180, 110, 260, 320, "#5a6478", "#9aa0a8")
    b += g(lady("#7a4b46", "#4a3426", bonnet="#d9cfb8"), 1260, 780, 1.15, -1) + path("M1208 510 Q1150 470 1170 420", "none", "#7a4b46", 26) + circ(1170, 416, 14, SKIN)
    b += table(560, 580, 440, 210) + paper(640, 562, 130, 40, -6, 3) + jar(880, 572, 80, 100, "#c9ccd2") + spain(790, 300, .7, "none", "#c9b890")
    def shard(pts, x, y, rot, s_=1.0):
        return g(path(pts, "#f4f2ee", "#9aa6b4", 3), x, y, s_, rot=rot)
    for x, y in ((650, 805), (990, 815)):
        b += g(path("M-110 0 Q-96 -44 -20 -46 L-34 -22 L-2 -12 L-30 8 L-22 40 Q-100 38 -110 0 Z", "#f4f2ee", "#9aa6b4", 3) + path("M-86 0 Q-76 -28 -36 -30 M-86 0 Q-70 24 -42 26", "none", "#33556a", 7), x - 20, y, 1.1)
        b += g(path("M10 -40 Q100 -42 110 -4 Q108 30 30 40 L18 14 L40 0 L8 -16 Z", "#f4f2ee", "#9aa6b4", 3) + path("M34 -26 Q82 -22 86 -2 Q80 18 42 25", "none", "#33556a", 7), x + 26, y + 6, 1.1, rot=8)
        b += shard("M0 -20 L34 10 L-12 18 Z", x - 150, y + 14, 12) + shard("M0 -16 L28 4 L-18 20 Z", x + 170, y - 18, -20) + shard("M-14 -8 L20 -14 L6 16 Z", x + 20, y - 62, 30)
    return b


def rays(x, y, col=GOLD, o=.2, n=18, r=1400):
    return "".join(poly([(x, y), (x + r * math.cos(a - .06), y + r * math.sin(a - .06)), (x + r * math.cos(a + .06), y + r * math.sin(a + .06))], col, op(o)) for a in [i * 2 * math.pi / n for i in range(n)])


def calendar_leaf(x, y, num, rot=0, s=1.0):
    return g(rect(-95, -115, 190, 230, CREAM, 8) + rect(-95, -115, 190, 52, RED, 8) + circ(-50, -90, 9, CREAM) + circ(50, -90, 9, CREAM)
             + f'<text x="0" y="62" font-family="Lora, Georgia, serif" font-size="104" font-weight="700" text-anchor="middle" fill="{INK}">{num}</text>', x, y, s, rot=rot)


def p23():
    b = room("#8a3a3a", "#4a2c20", 660) + rays(740, 330, "#ffd98a", .2) + glow(740, 300, 520, "#ffe3a0", .75)
    m = man("#34303f", hay=True) + path("M-52 -298 Q-130 -150 -116 -40 L-60 -60 Q-70 -180 -30 -290 Z", RED) + path("M52 -298 Q130 -150 116 -40 L60 -60 Q70 -180 30 -290 Z", RED)
    b += g(m, 740, 820, 1.4) + crown(745, 268, .75) + calendar_leaf(1230, 280, "43", 5, 1.2) + window(110, 130, 250, 330, "#f0a860", "#ffe0a8")
    b += g(lady("#7a4b46", "#4a3426", bonnet="#d9cfb8"), 1240, 810, 1.05, -1) + path("M1200 540 Q1130 480 1170 430 M1285 540 Q1340 470 1310 420", "none", "#7a4b46", 24) + circ(1170, 426, 13, SKIN) + circ(1310, 416, 13, SKIN)
    return b


def p24():
    b = sky("#2f4036", "#1b2420") + rect(0, 0, W, H, "#3f5a4a", 0, op(.35)) + glow(760, 260, 760, LAMP, .35)
    b += g(rect(-420, -350, 840, 700, "#f1e8d0", 6) + "".join(line(-340, y, 340 - (y % 130), y, "#8a7a62", 8) for y in range(-270, 70, 44)) + line(-340, -300, 120, -300, INK, 14), 720, 470, 1.0, rot=-4)
    b += g(f'<text x="0" y="0" font-family="Snell Roundhand, Zapfino, Lora, serif" font-size="230" font-weight="700" font-style="italic" fill="{INK}">F. VIII</text>', 450, 710, 1.0, rot=-6)
    b += path("M430 764 C640 830 900 700 1080 706 C1160 712 1070 800 900 762 C760 730 620 810 520 800", "none", INK, 10) + "".join(circ(x, y, r, INK) for x, y, r in ((1130, 690, 13), (1168, 672, 7), (398, 790, 9)))
    b += quill(1190, 622, 46, 2.1) + path("M1500 470 Q1370 520 1230 614", "none", "#34303f", 110) + ell(1200, 636, 52, 40, SKIN, 'transform="rotate(-35 1200 636)"')
    return b + jar(1330, 830, 150, 130, "#222a4a") + g(ell(0, 0, 80, 30, "#8a2c28") + rect(-26, -130, 52, 130, WOOD, 14) + circ(0, -140, 36, WOOD), 130, 780)


def p25():
    b = prospect("#8aa0c0", "#e8d8c0", "#a8988a", .12)
    c = rect(-190, -280, 330, 180, "#7a1f28", 60) + rect(-130, -250, 100, 84, "#cfe0e8", 20) + rect(0, -250, 100, 84, "#cfe0e8", 20) + path("M-190 -190 L140 -190", "none", GOLD, 10) + crown(-20, -290, .45)
    c += "".join(circ(x, -58, 70, "none", f'stroke="{GOLD}" stroke-width="13"') + "".join(line(x, -58, x + 66 * math.cos(a), -58 + 66 * math.sin(a), GOLD, 6) for a in [i * math.pi / 4 for i in range(8)]) for x in (-130, 100))
    def horse(dx, col): return ell(dx, -165, 105, 55, col) + "".join(path(f"M{dx+x} -135 L{dx+x+k} -70 L{dx+x+k-6} 0", "none", col, 18) for x, k in ((-64, -16), (-30, 18), (40, -6), (74, 30))) + path(f"M{dx+56} -190 L{dx+126} -300 L{dx+192} -258 L{dx+126} -236 L{dx+98} -150 Z", col) + path(f"M{dx-100} -180 q-56 20 -46 90", "none", col, 24)
    b += g(horse(340, "#1c1822") + horse(300, "#3a3440") + c + line(130, -150, 260, -170, INK, 8), 600, 740, .85)
    b += "".join(g(man(col, hair=h) + path("M40 -292 Q92 -240 80 -200", "none", col, 28) + rect(50, -226, 62, 46, INK, 6) + ell(80, -180, 46, 10, INK), x, 905, .8, f) for x, col, h, f in ((100, "#2a2a3a", "#5a3a22", 1), (330, "#4a3a30", "#2a1c14", 1), (1290, "#2f3a52", "#8a8a8a", -1), (1500, "#3a2c36", "#4a2c1c", -1)))
    return b + g(man("#34303f", hay=True), 1100, 910, .95, -1) + crown(1096, 535, .22)


def p26():
    b = room("#2c2840", "#33201c", 660) + window(110, 100, 250, 320, "#0e1230", "#2c3060", extra=circ(290, 180, 34, CREAM))
    m = man("#34303f", hay=True) + path("M-56 -300 Q-160 -160 -140 -10 L-96 -40 L-80 -6 L-40 -36 L0 -2 L44 -38 L88 -4 L98 -44 L144 -12 Q160 -160 56 -300 Q0 -270 -56 -300 Z", "#1f4a3c")
    m += "".join(path(f"M{x} {y} l16 12 M{x+16} {y} l-16 12", "none", CREAM, 4) for x, y in ((-90, -190), (-70, -140), (60, -210), (90, -130), (-20, -90), (30, -60))) + "".join(circ(x, -262, 9, GOLD) for x in (-30, 30))
    b += g(m, 640, 830, 1.35) + table(920, 620, 460, 200) + candle(1300, 610, 1.15)
    b += path("M960 600 L1070 570 L1100 604 L1180 584 L1190 612 Z", "#1f4a3c") + path("M890 780 q60 -40 130 0 l-30 40 l-40 -16 Z", "#1f4a3c")
    sc = circ(-60, 40, 28, "none", 'stroke="#c9ccd2" stroke-width="11"') + circ(-60, -40, 28, "none", 'stroke="#c9ccd2" stroke-width="11"') + path("M-36 28 L110 -40 M-36 -28 L110 40", "none", "#e8eaee", 14)
    return b + g(sc, 1120, 548, .9) + jar(970, 600, 56, 54, RED) + path("M998 530 Q900 560 880 640 T760 700", "none", CREAM, 3)


def p27():
    b = room("#6a6a58", "#43312a", 680) + rect(980, 80, 520, 380, WOOD2) + "".join(rect(996 + i * 100, 96 + j * 94, 92, 82, "#2a1814") + paper(1042 + i * 100, 150 + j * 94, 66, 40, (i * 7 + j * 5) % 11 - 5, 2) for i in range(5) for j in range(4))
    b += window(100, 100, 240, 300, "#9aa2b4", "#cfc8b8")
    b += g(man("#2c3a56", hair="#9a9a9a", tail=False), 1000, 700, 1.15, -1) + rect(600, 570, 900, 320, WOOD) + rect(580, 548, 940, 40, "#8a4a34", 8) + "".join(rect(630 + i * 218, 620, 180, 220, WOOD2, 10) for i in range(4))
    b += line(1300, 548, 1300, 430, GOLD, 10) + line(1210, 440, 1390, 424, GOLD, 8) + "".join(path(f"M{x} {y} l-40 70 l80 0 Z", "none", GOLD, 4) + path(f"M{x-48} {y+70} q48 36 96 0 Z", GOLD) for x, y in ((1210, 440), (1390, 424)))
    b += paper(760, 540, 130, 28, -4, 2) + paper(870, 536, 100, 30, 6, 2)
    return b + g(man("#34303f", hay=True, capes=True), 440, 860, 1.4) + line(520, 560, 620, 556, "#34303f", 36) + circ(626, 555, 18, SKIN)


def p28():
    b = sky("#1a2044", "#8a6a80") + stars(281, 90, 420) + circ(1380, 150, 62, CREAM)
    b += path("M0 640 Q500 560 1000 640 T1600 620 L1600 900 L0 900 Z", "#2c2838") + house(1090, 640, 470, 240, "#8c8474", 2, 8, 282, .12, "#4a3a34")
    b += "".join(line(1090 + 470 / 8 * i + 20 + k * 11, 640 - 240 + f * 120 + 24, 1090 + 470 / 8 * i + 20 + k * 11, 640 - 240 + f * 120 + 96, "#14101c", 3) for i in range(8) for f in range(2) for k in range(3))
    b += poly([(0, 900), (620, 900), (1260, 640), (1210, 640)], "#6a5a5a")
    c = rect(-170, -250, 300, 170, "#15131f", 40) + rect(-110, -222, 90, 70, LAMP, 14) + circ(-66, -178, 22, INK) + "".join(circ(x, -54, 66, "none", f'stroke="{INK}" stroke-width="13"') + "".join(line(x, -54, x + 62 * math.cos(a + .3), -54 + 62 * math.sin(a + .3), INK, 6) for a in [i * math.pi / 4 for i in range(8)]) for x in (-120, 90))
    h = ell(300, -160, 105, 50, INK) + "".join(path(f"M{300+x} -135 L{300+x+k} -76 L{300+x+k*2} -30", "none", INK, 18) for x, k in ((-70, -34), (-36, -20), (40, 28), (72, 40))) + path("M356 -190 L440 -260 L496 -222 L434 -212 L396 -150 Z", INK) + path("M200 -180 q-70 -10 -100 30", "none", INK, 22)
    b += g(c + h + line(130, -140, 240, -160, INK, 8), 520, 800, 1.05, rot=-4)
    return b + "".join(line(x, y, x + w_, y - 6, CREAM, 6, op(.45)) for x, y, w_ in ((80, 540, 220), (40, 620, 260), (100, 700, 180), (30, 770, 230)))


def nose(x, y, s, rot=0, col="#c98a6a"):
    return g(path("M-8 -46 Q4 -20 24 10 Q36 34 10 34 Q0 46 -14 34 Q-34 36 -30 16 Q-16 -4 -8 -46 Z", col) + circ(-14, 24, 6, "#7a4030") + circ(12, 24, 6, "#7a4030"), x, y, s, rot=rot)


def p28b():
    b = rect(0, 0, W, H, "#3a3640") + "".join(rect(x + (y // 80 % 2) * 80, y, 154, 74, "#443f4a", 4) for y in range(0, 640, 80) for x in range(-100, 1700, 160))
    view = sky("#0c1030", "#2c2c5c", 440, 60, 720, 480) + g(stars(283, 70, 480, 720), 440, 60) + glow(730, 360, 320, "#f4ecd0", .45)
    view += circ(730, 380, 135, "#f1e8c8") + "".join(circ(x, y, r, "#d8cca4") for x, y, r in ((680, 330, 24), (790, 420, 30), (700, 450, 16)))
    r = R(284)
    view += "".join(nose(730 + 108 * math.cos(a), 380 + 108 * math.sin(a) - 6, .85, math.degrees(a) + 90) for a in [-2.6, -1.9, -1.2, -.5]) + nose(740, 370, 1.0, -8) + nose(660, 410, .8, 12)
    view += circ(960, 190, 112, "#3a6a9c") + path("M880 140 q60 -40 90 0 q-10 40 -50 30 q-10 50 -40 10 Z M990 200 q50 -10 60 30 q-20 50 -60 40 q-20 -40 0 -70 Z", "#5a8a58")
    view += "".join(line(x, y, x - 38, y + 36, CREAM, 6, op(.6)) for x, y in ((882, 266), (920, 296), (852, 232)))
    b += rect(420, 40, 760, 520, "#201c28") + view + "".join(rect(x, 56, 16, 488, "#14101c") for x in range(560, 1100, 150)) + rect(440, 290, 720, 16, "#14101c")
    b += rect(0, 640, W, 260, "#2a2428") + poly([(440, 640), (1160, 640), (1380, 900), (220, 900)], "#f1e8c8", op(.1))
    m = man("#d8d2c4", head=False, tail=False, legs="#b8b0a0") + circ(2, -350, 40, SKIN) + circ(-12, -356, 5, INK) + path("M40 -292 Q130 -330 150 -420", "none", "#d8d2c4", 28) + circ(152, -426, 14, SKIN)
    return b + g(m, 280, 850, 1.15) + bed(1050, 800)


def p29():
    b = sky("#8a98a0", "#4a525c", 0, 0, W, 660) + rect(0, 660, W, 240, "#3a3c44") + "".join(line(x, 660, 800 + (x - 800) * 1.8, 900, "#2c2e36", 3) for x in range(0, 1700, 160))
    b += window(1160, 110, 240, 300, "#c0ccd4", "#e8ecec") + "".join(rect(x, 94, 14, 332, "#2a2c34") for x in (1220, 1330))
    b += chair(800, 800, "#5a4438", 1.2)
    jug = path("M-90 -70 L80 -90 Q130 10 70 100 L-60 110 Q-130 30 -90 -70 Z", "#cfd8dc") + path("M-90 -70 L-140 -104 L-70 -90 Z", "#cfd8dc") + path("M80 -60 Q180 -50 90 60", "none", "#cfd8dc", 22) + path("M-76 -20 L108 -36", "none", "#33556a", 12)
    b += g(jug, 900, 180, 1.1, rot=-52) + path("M1100 0 Q1040 90 960 150", "none", "#d8d2c4", 60) + ell(955, 156, 36, 28, SKIN)
    r = R(291)
    b += "".join(path(f"M{(x := 790 + r.uniform(-24, 24))} {(y := 250 + i * 36)} q14 24 0 30 q-14 -6 0 -30 Z", "#bfe4f4") for i in range(11))
    b += "".join(ell(790, 668, w_, w_ * .2, "none", f'stroke="#bfe4f4" stroke-width="5" opacity="{o}"') for w_, o in ((60, .9), (120, .6), (190, .35)))
    b += path("M250 680 L430 680 L410 840 L270 840 Z", WOOD) + ell(340, 680, 90, 24, "#6a8a9c") + "".join(line(262, y, 418, y, "#2a2c34", 10) for y in (710, 805))
    return b + glow(800, 400, 360, "#dff4ff", .28)


def p30():
    b = room("#4a4038", "#33261f", 640) + rect(1040, 60, 360, 590, "#e8c88a") + glow(1220, 340, 620, LAMP, .5)
    fig = man("#161018", hair="#161018", legs="#161018", head=False) + circ(0, -350, 42, "#161018") + path("M60 -170 L130 20", "none", "#161018", 14)
    b += g(fig, 1220, 650, 1.35, -1) + poly([(1040, 650), (1400, 650), (1180, 900), (560, 900)], "#e8c88a", op(.22))
    b += g(rect(-200, -250, 400, 32, WOOD, 8) + rect(-188, -226, 30, 226, WOOD) + rect(158, -226, 30, 226, WOOD) + rect(-188, -520, 30, 280, WOOD) + rect(-188, -520, 240, 30, WOOD, 12) + rect(-188, -420, 220, 22, WOOD), 480, 800, 1.1)
    hid = path("M-150 0 Q-170 -120 -20 -130 Q90 -130 100 -50 L110 0 Z", "#d8d2c4") + circ(110, -80, 54, SKIN) + circ(134, -92, 8, INK) + circ(100, -94, 8, INK) + path("M104 -56 Q120 -64 136 -56", "none", "#7a4a3a", 5) + ell(70, -6, 26, 14, SKIN) + ell(160, -6, 26, 14, SKIN)
    return b + g(hid, 460, 795, 1.05)


def izba(x, y, s=1.0, lit=True):
    b = rect(-110, -130, 220, 130, "#4a3028") + "".join(line(-110, yy, 110, yy, "#2c1c18", 5) for yy in range(-108, 0, 24)) + poly([(-140, -126), (0, -220), (140, -126)], "#2c2430") + poly([(-140, -126), (0, -220), (140, -126), (120, -126), (0, -204), (-120, -126)], "#dfe4f0")
    if lit:
        b += rect(-40, -98, 80, 64, LAMP) + line(0, -98, 0, -34, "#4a3028", 6) + line(-40, -66, 40, -66, "#4a3028", 6)
    return g(b, x, y, s)


def horse_fly(x, y, s, col, rot):
    b = ell(0, 0, 115, 48, col) + path("M-60 20 L-130 60 L-175 44 M-20 34 L-70 92 L-120 100 M70 26 L140 56 L196 30 M96 12 L176 14 L214 -14", "none", col, 19)
    b += path("M60 -30 L140 -126 L214 -86 L142 -72 L106 6 Z", col) + path("M70 -40 Q30 -130 -50 -120 Q20 -96 36 -36 Z", "#14101c") + path("M-108 -16 Q-200 -90 -280 -40 Q-190 -48 -112 14 Z", "#14101c") + circ(160, -92, 6, CREAM)
    return g(b, x, y, s, rot=rot)


def troika(x, y, s):
    b = path("M-360 20 Q-390 -60 -330 -80 L-170 -60 Q-150 20 -190 40 L-330 40 Q-420 70 -420 10", "#7a1f28", GOLD, 9) + path("M-420 76 Q-260 92 -130 60", "none", GOLD, 11)
    b += g(man("#2c3a56", head=False, tail=False, legs="none") + circ(0, -345, 36, SKIN) + rect(-36, -410, 72, 36, RED, 14), -200, 90, .55) + circ(-300, -96, 30, SKIN) + path("M-336 -40 Q-300 -86 -260 -50 Z", "#d8d2c4")
    b += horse_fly(80, -40, .95, "#241a28", -14) + horse_fly(130, 10, 1.0, "#3a2c3c", -8) + horse_fly(60, 76, .95, "#52404c", -3)
    b += path("M150 -120 Q240 -250 300 -80", "none", GOLD, 10) + circ(222, -178, 20, "#f4d070") + path("M-200 -50 Q0 -30 190 -90 M-200 -40 Q40 50 230 -10", "none", INK, 5)
    return g(b, x, y, s)


def forest(y, seed, col, x0=0, x1=W):
    r = R(seed)
    b = ""
    x = x0
    while x < x1:
        h = r.uniform(90, 220)
        b += poly([(x - 36, y), (x, y - h), (x + 36, y)], col) + poly([(x - 28, y - h * .35), (x, y - h * 1.05), (x + 28, y - h * .35)], col)
        x += r.uniform(30, 62)
    return b + rect(x0, y - 4, x1 - x0, 900 - y + 4, col)


def clouds(seed, n, y0, y1, col, o, w=W):
    r = R(seed)
    return "".join(ell(r.uniform(0, w), r.uniform(y0, y1), r.uniform(110, 320), r.uniform(18, 56), col, op(f"{r.uniform(o*.5, o):.2f}")) for _ in range(n))


def p31():
    b = sky("#0b1034", "#4a4a7c") + stars(311, 170, 560) + circ(1330, 150, 70, "#f1e8c8") + glow(1330, 150, 280, "#f1e8c8", .35) + clouds(312, 16, 200, 560, "#8a8ab8", .4)
    b += glow(310, 180, 60, CREAM, 1) + circ(310, 180, 6, "#ffffff")
    b += forest(760, 313, "#161a30", 0, 760) + forest(840, 314, "#0e1022", 0, 520) + sky("#2c3c68", "#141c38", 1180, 720, 420, 180) + clouds(315, 10, 690, 800, "#a8b4d0", .5)
    b += izba(880, 820, .9) + izba(1100, 860, 1.25) + circ(1100, 776, 11, INK) + path("M1086 818 Q1100 780 1114 818 Z", INK)
    return b + troika(800, 430, 1.05) + clouds(316, 8, 540, 620, "#c0c4e0", .35)


PICTURES = {"01_morning_boots": p01, "02_rain_street": p02, "02b_two_dogs": p02b, "03_zverkov_house": p03, "04_study_quills": p04, "04b_handkerchief": p04b,
            "05_section_chief": p05, "06_theatre": p06, "07_boudoir": p07, "08_nevsky_dogs": p08, "09_meshchanskaya": p09, "10_letters_candle": p10,
            "11_medji_writing": p11, "12_bones_table": p12, "13_director_ribbon": p13, "14_sophie_ball": p14, "15_dog_window_spring": p15, "16_teplov": p16,
            "17_turtle_clerk": p17, "18_wedding_news": p18, "19_torn_letters": p19, "20_mirror_general": p20, "21_newspapers_spain": p21, "22_broken_plates": p22,
            "23_year_2000": p23, "24_office_signature": p24, "25_nevsky_tsar": p25, "26_mantle": p26, "27_post_office": p27, "28_carriage_to_spain": p28,
            "28b_moon_window": p28b, "29_cold_water": p29, "30_under_chair": p30, "31_troika": p31}


def cover(title_lines, author, sub):
    """3000x3000: a Petersburg night; the little clerk in his cut-up mantle and crown, his huge shadow of a king, the dog, the moon."""
    b = sky("#12163a", "#5a3a5c", 0, 0, 3000, 2400) + stars(401, 230, 1500, 3000) + circ(2420, 1200, 150, "#f1e8c8") + glow(2420, 1200, 620, "#f1e8c8", .35) + nose(2430, 1190, 1.5, -6, "#d8b890")
    b += g(house(0, 0, 520, 760, "#2a2240", 5, 4, 402, .25) , 0, 2360) + g(house(0, 0, 460, 640, "#322648", 4, 4, 403, .2), 520, 2360) + g(house(0, 0, 500, 700, "#2a2240", 5, 4, 404, .25), 2020, 2360) + g(house(0, 0, 480, 620, "#322648", 4, 4, 405, .2), 2520, 2360)
    b += rect(0, 2350, 3000, 650, "#171020")
    shadow = path("M-250 0 L-130 -620 Q0 -690 130 -620 L250 0 Z", "#0c0918") + circ(0, -730, 130, "#0c0918") + crown(0, -850, 1.7, "#0c0918")
    b += g(shadow, 1500, 2420, 1.13, e=op(.78)) + glow(1500, 2050, 800, LAMP, .4)
    m = man("#34303f", hay=True)
    m += path("M-56 -300 Q-170 -160 -150 -6 L-102 -38 L-84 -2 L-42 -34 L0 2 L46 -36 L92 0 L102 -42 L154 -8 Q170 -160 56 -300 Q0 -268 -56 -300 Z", "#9c3b30")
    m += "".join(path(f"M{x} {y} l16 12 M{x+16} {y} l-16 12", "none", CREAM, 4) for x, y in ((-96, -196), (-72, -130), (62, -214), (96, -128), (-22, -80), (34, -50))) + "".join(circ(x, -266, 10, GOLD) for x in (-30, 30))
    b += g(m, 1500, 2480, 2.05) + crown(1504, 1678, 1.05) + g(dog("#efe0bc"), 2060, 2480, 2.0, -1) + g(street_lamp(0, 0, 380), 620, 2480, 1.9)
    b += paper(960, 2470, 190, 130, -16, 6) + paper(1080, 2540, 160, 110, 12, 5)
    txt = '<g font-family="Lora, Georgia, serif" text-anchor="middle">'
    txt += f'<text x="1500" y="260" font-size="100" letter-spacing="30" fill="{GOLD}">{author}</text>'
    for i, (t, fs) in enumerate(title_lines):
        txt += f'<text x="1500" y="{570 + i*270}" font-size="{fs}" font-weight="700" fill="{CREAM}">{t}</text>'
    txt += rect(1270, 2700, 460, 6, GOLD) + rect(1370, 2730, 260, 3, GOLD) + f'<text x="1500" y="2870" font-size="84" letter-spacing="18" fill="{CREAM}" opacity=".9">{sub}</text></g>'
    return svg(b + txt, 3000, 3000, vignette=False)


if __name__ == "__main__":
    os.makedirs("art", exist_ok=True)
    for name, f in PICTURES.items():
        _ids[0] = 0
        open(f"art/{name}.svg", "w", encoding="utf-8").write(svg(f()))
    _ids[0] = 0
    open("art/cover.svg", "w", encoding="utf-8").write(cover([("Diary of", 250), ("a Madman", 250)], "NIKOLAI GOGOL", "A TALE · 1835"))
    _ids[0] = 0
    open("art/cover_ru.svg", "w", encoding="utf-8").write(cover([("Записки", 260), ("сумасшедшего", 220)], "НИКОЛАЙ ГОГОЛЬ", "ПОВЕСТЬ · 1835"))
    print(len(PICTURES), "pictures + 2 covers")

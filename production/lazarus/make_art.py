#!/usr/bin/env python3
"""The illustrations of Lazarus: art/*.svg (1600x900) and the two covers (3000x3000). A hot, still Judaea and a marble Rome. Lazarus is always the
same heavy, tall figure in the bright wedding robe, with a grey-blue face in shadow; nothing of the grave or of the punishment is shown close.
Run in this folder."""
import math, os, random

W, H = 1600, 900
INK, CREAM, GOLD, PURPLE, BLUEF = "#120d12", "#f1e7d0", "#d3a23f", "#7a1f3d", "#66718c"
SAND, SAND2, STONE, MARBLE = "#c9965a", "#a9733f", "#8d7a66", "#e4ddd0"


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
def _id():
    _ids[0] += 1
    return f"d{_ids[0]}"


def vgrad(x, y, w, h, *cols):
    i = _id()
    st = "".join(f'<stop offset="{k / (len(cols) - 1):.2f}" stop-color="{c}"/>' for k, c in enumerate(cols))
    return f'<defs><linearGradient id="{i}" x1="0" y1="0" x2="0" y2="1">{st}</linearGradient></defs>' + rect(x, y, w, h, f"url(#{i})")


def glow(x, y, r, col="#ffc86a", o=0.8):
    i = _id()
    return (f'<defs><radialGradient id="{i}"><stop offset="0" stop-color="{col}" stop-opacity="{o}"/><stop offset=".45" stop-color="{col}" stop-opacity="{o*.35:.2f}"/>'
            f'<stop offset="1" stop-color="{col}" stop-opacity="0"/></radialGradient></defs>' + circ(x, y, r, f"url(#{i})"))


def svg(body, w=W, h=H, vignette=True):
    v = ""
    if vignette:
        v = (f'<defs><radialGradient id="vig" cx=".5" cy=".48" r=".74"><stop offset=".56" stop-color="#000" stop-opacity="0"/>'
             f'<stop offset="1" stop-color="#0a0408" stop-opacity=".52"/></radialGradient></defs><rect width="{w}" height="{h}" fill="url(#vig)"/>')
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}">{body}{v}</svg>'


# ---------------------------------------------------------------- land and sky
def stars(seed, n=140, w=W, h=520, o=.9, k=1.0):
    r = R(seed)
    return "".join(circ(r.uniform(0, w), r.uniform(0, h), r.uniform(.8, 2.6) * k, "#fff", op(f"{r.uniform(.2, o):.2f}")) for _ in range(n))


def dune(y, col, seed, amp=40, w=W, h=H):
    r = R(seed)
    xs = list(range(-100, w + 500, 340))
    ys = [y + r.uniform(-amp, amp) for _ in xs]
    d = f"M{xs[0]} {h} L{xs[0]} {ys[0]:.0f} "
    d += " ".join(f"C{xs[i]+130} {ys[i]-22:.0f} {xs[i+1]-130} {ys[i+1]-22:.0f} {xs[i+1]} {ys[i+1]:.0f}" for i in range(len(xs) - 1))
    return path(d + f" L{xs[-1]} {h} Z", col)


def pebbles(seed, y0, y1, n=60, col="#6f4a30"):
    r = R(seed)
    return "".join(ell(r.uniform(0, W), r.uniform(y0, y1), r.uniform(4, 16), r.uniform(3, 8), col, op(f"{r.uniform(.3, .7):.2f}")) for _ in range(n))


def cypress(x, base, h, col="#17251f", lean=0):
    w = h * .13
    return (rect(x - 5, base - h * .1, 10, h * .1, "#241a14") +
            path(f"M{x} {base-h*.06} C{x-w*1.5} {base-h*.25} {x-w+lean*.4} {base-h*.7} {x+lean} {base-h} C{x+w+lean*.6} {base-h*.68} {x+w*1.5} {base-h*.25} {x} {base-h*.06} Z", col))


def house(x, base, w, h, col="#c8a67a", door=False, lit=False):
    out = rect(x, base - h, w, h, col, 4) + rect(x - 10, base - h - 14, w + 20, 18, "#a8855c", 4)
    for i in range(int(w // 120)):
        a = x + 40 + i * 120
        out += rect(a, base - h + 40, 34, 48, "#ffd27a" if lit else "#3a281c", 16)
    if door:
        out += path(f"M{x+w/2-40} {base} L{x+w/2-40} {base-110} Q{x+w/2} {base-160} {x+w/2+40} {base-110} L{x+w/2+40} {base} Z", "#2a1a12")
    return out


def city(x, base, s=1.0, col="#b89a78", seed=3):
    r = R(seed)
    out = ""
    for i in range(14):
        w, h = r.uniform(40, 80), r.uniform(36, 100)
        out += rect(i * 44, -h, w, h, col) + rect(i * 44 + w * .4, -h + 16, 9, 14, "#5a4030", 4)
        if i % 5 == 2:
            out += path(f"M{i*44} {-h} A{w/2} {w/2} 0 0 1 {i*44+w} {-h} Z", col)
    return g(out, x, base, s)


# ---------------------------------------------------------------- people
def lazarus(x, y, s=1.0, flip=1, arms="down", eyes=True, robe="#c98f2c", sash=PURPLE, face=BLUEF, old=False, rag=False):
    """Standing, tall and heavy; (x, y) is the ground between the feet. Height about 430*s."""
    if rag:
        robe, sash = "#8d7446", "#5a2a3a"
    b = rect(-52, -36, 34, 36, "#3a3040", 10) + rect(18, -36, 34, 36, "#3a3040", 10)
    hem = "L82 -22 L60 -46 L40 -18 L16 -48 L-8 -20 L-34 -46 L-58 -20 L-86 -40" if rag else "L92 -26 Q0 -6 -92 -26"
    b += path(f"M-66 -322 C-40 -344 40 -344 66 -322 C116 -230 100 -110 92 -26 {hem} C-100 -110 -116 -230 -66 -322 Z", robe)
    b += path("M-60 -318 C-10 -250 30 -170 44 -24 L8 -20 C-4 -160 -40 -250 -78 -296 Z", sash)
    b += path("M-98 -168 Q0 -140 98 -168", "none", "#8a5a1c", 14)
    if not rag:
        b += "".join(circ(a, -34 - (8 if abs(a) < 40 else 2), 6, "#ffe08a") for a in range(-76, 80, 22))
    if arms == "wide":
        b += path("M-62 -300 L-196 -292", "none", robe, 40) + path("M62 -300 L196 -292", "none", robe, 40) + circ(-214, -292, 18, face) + circ(214, -292, 18, face)
    else:
        b += path("M-64 -304 C-100 -250 -104 -190 -96 -140", "none", robe, 36) + path("M64 -304 C100 -250 104 -190 96 -140", "none", robe, 36)
        b += ell(-96, -122, 14, 22, face) + ell(96, -122, 14, 22, face)
    b += circ(0, -378, 46, face)
    hair = "#bfb7a8" if old else "#1a1418"
    b += path("M-46 -392 C-44 -440 44 -440 46 -392 C28 -412 -28 -412 -46 -392 Z", hair)
    b += path("M-38 -366 C-40 -318 -16 -300 0 -300 C16 -300 40 -318 38 -366 C18 -346 -18 -346 -38 -366 Z", hair)
    if eyes:
        b += ell(-17, -386, 9, 7, "#08060a") + ell(17, -386, 9, 7, "#08060a")
    return g(b, x, y, s, flip)


def seated(x, y, s=1.0, flip=1, eyes=True, face=BLUEF, rag=False, up=False, old=False, stone=True):
    """Lazarus sitting, seen from the front; (x, y) is the ground."""
    robe, sash = ("#8d7446", "#5a2a3a") if rag else ("#c98f2c", PURPLE)
    b = path("M-150 0 L-136 -70 Q0 -100 136 -70 L150 0 Z", STONE) + ell(0, -76, 138, 26, "#a2907a") if stone else ""
    hem = "L96 -6 L70 -34 L44 -2 L14 -32 L-16 -4 L-48 -34 L-78 -4 L-112 -14" if rag else "L112 -12 Q0 6 -112 -12"
    b += path(f"M-64 -290 C-36 -314 36 -314 64 -290 C100 -220 96 -150 90 -110 C130 -90 130 -50 112 -12 {hem} C-130 -50 -130 -90 -90 -110 C-96 -150 -100 -220 -64 -290 Z", robe)
    b += path("M-56 -288 C-10 -220 30 -170 50 -92 L14 -84 C-4 -160 -40 -220 -72 -262 Z", sash)
    b += path("M-62 -270 C-100 -220 -90 -150 -48 -118", "none", robe, 34) + path("M62 -270 C100 -220 90 -150 48 -118", "none", robe, 34)
    b += ell(-42, -112, 20, 14, face) + ell(42, -112, 20, 14, face)
    hy = -346 if not up else -352
    hair = "#bfb7a8" if old else "#1a1418"
    b += circ(0, hy, 48, face) + path(f"M-48 {hy-14} C-46 {hy-66} 46 {hy-66} 48 {hy-14} C28 {hy-36} -28 {hy-36} -48 {hy-14} Z", hair)
    beard = 30 if up else 78
    b += path(f"M-40 {hy+10} C-46 {hy+beard} -18 {hy+beard+14} 0 {hy+beard} C18 {hy+beard+14} 46 {hy+beard} 40 {hy+10} C18 {hy+30} -18 {hy+30} -40 {hy+10} Z", hair)
    if eyes:
        ey = hy - 14 if up else hy - 4
        b += ell(-18, ey, 10, 8, "#08060a") + ell(18, ey, 10, 8, "#08060a")
    return g(b, x, y, s, flip)


def man(x, y, s=1.0, col="#2b2233", flip=1, arm=0, head="#8a6048", hair="#221612"):
    """Standing in a long tunic; arm: 0 down, 1 held out to the right, 2 raised."""
    b = rect(-24, -30, 16, 30, "#4a3426") + rect(8, -30, 16, 30, "#4a3426")
    b += path("M-40 -222 C-20 -240 20 -240 40 -222 L52 -28 Q0 -14 -52 -28 Z", col)
    d = {0: "M30 -214 C48 -180 50 -140 46 -112", 1: "M24 -212 L72 -166 L120 -186", 2: "M28 -214 L78 -250 L92 -310"}[arm]
    b += path(d, "none", col, 20) + path("M-30 -214 C-48 -180 -50 -140 -46 -112", "none", col, 20)
    b += circ(0, -262, 28, head) + path("M-28 -268 C-26 -300 26 -300 28 -268 C14 -282 -14 -282 -28 -268 Z", hair)
    b += path("M-34 -222 C0 -190 24 -150 30 -30", "none", "#000", 7, op(.22))
    return g(b, x, y, s, flip)


def woman(x, y, s=1.0, col="#5a2b45", flip=1, veil="#d8c3a0", arm=0):
    b = path("M-26 -214 C-8 -228 10 -228 26 -214 L24 -150 C38 -100 56 -40 62 0 L-62 0 C-56 -40 -38 -100 -24 -150 Z", col)
    b += path("M22 -206 L66 -178 L104 -206" if arm else "M22 -206 C42 -176 50 -150 48 -122", "none", col, 15)
    b += circ(0, -250, 26, "#a87454") + path("M-32 -246 C-36 -296 36 -296 32 -246 L44 -176 L22 -196 C30 -240 24 -268 0 -268 C-24 -268 -30 -240 -22 -196 L-44 -176 Z", veil)
    return g(b, x, y, s, flip)


def emperor(x, y, s=1.0, flip=1, arm=0):
    b = man(0, 0, 1.0, MARBLE, 1, arm)
    b += path("M-38 -222 C0 -180 36 -120 50 -30 L12 -24 C4 -110 -24 -170 -48 -196 Z", "#8f1f2c")
    b += "".join(f'<g transform="translate({a} {c}) rotate({r})">' + ell(0, 0, 11, 5, GOLD) + "</g>" for a, c, r in ((-30, -276, -60), (-20, -291, -35), (-5, -298, -8), (11, -296, 18), (24, -286, 45), (31, -272, 70)))
    return g(b, x, y, s, flip)


# ---------------------------------------------------------------- things
def column(x, base, h, w=60, col=MARBLE):
    out = rect(x - w / 2, base - h, w, h, col) + rect(x - w * .75, base - h - 22, w * 1.5, 24, col, 4) + rect(x - w * .75, base - 16, w * 1.5, 18, col, 4)
    return out + "".join(line(x - w / 2 + w * i / 5, base - h + 4, x - w / 2 + w * i / 5, base - 20, "#000", 3, op(.14)) for i in range(1, 5))


def temple(x, base, s=1.0, col=MARBLE):
    b = poly([(-200, -250), (0, -340), (200, -250)], col) + rect(-206, -254, 412, 26, col) + "".join(column(a, -22, 208, 36, col) for a in range(-170, 180, 68))
    return g(b + rect(-216, -24, 432, 24, col), x, base, s)


def butterfly(x, y, s=1.0, c="#c8402c", rot=0):
    b = (path("M0 0 C-10 -46 -70 -60 -66 -20 C-64 4 -30 8 0 0 Z", c) + path("M0 0 C10 -46 70 -60 66 -20 C64 4 30 8 0 0 Z", c)
         + path("M0 0 C-34 2 -52 34 -28 44 C-8 50 -2 22 0 0 Z", c) + path("M0 0 C34 2 52 34 28 44 C8 50 2 22 0 0 Z", c)
         + line(0, -22, 0, 30, INK, 7) + path("M0 -22 Q-8 -46 -18 -52 M0 -22 Q8 -46 18 -52", "none", INK, 3))
    return f'<g transform="translate({x:.0f} {y:.0f}) rotate({rot}) scale({s:.2f})">{b}</g>'


def table(x, y, w, col="#6a3d22"):
    return rect(x, y, w, 30, col, 8) + rect(x + 30, y + 30, 26, 150, "#4a2916") + rect(x + w - 56, y + 30, 26, 150, "#4a2916")


def dishes(x, y, w, seed):
    r = R(seed)
    out = ""
    for a in range(int(x) + 30, int(x + w) - 30, 74):
        k = r.randrange(4)
        if k == 0:
            out += path(f"M{a-18} {y} C{a-30} {y-30} {a-14} {y-52} {a-8} {y-52} L{a-8} {y-72} L{a+8} {y-72} L{a+8} {y-52} C{a+14} {y-52} {a+30} {y-30} {a+18} {y} Z", "#a8542c")
        elif k == 1:
            out += path(f"M{a-30} {y-20} Q{a} {y+14} {a+30} {y-20} Z", "#8a6a3a") + "".join(circ(a - 18 + i * 12, y - 24 - (i % 2) * 8, 9, "#6b2a52") for i in range(4))
        elif k == 2:
            out += path(f"M{a-12} {y-30} Q{a} {y-4} {a+12} {y-30} Z", GOLD) + rect(a - 3, y - 18, 6, 18, GOLD)
        else:
            out += ell(a, y - 10, 28, 11, "#d9a45c") + path(f"M{a-18} {y-14} q18 -14 36 0", "none", "#a9733f", 4)
    return out


def lamp(x, y, s=1.0):
    b = glow(0, -34, 190, "#ffbf5a", .6) + path("M-34 0 C-30 22 30 22 34 0 L52 -8 L-34 -6 Z", "#a8542c") + path("M44 -8 Q30 -36 46 -62 Q62 -36 44 -8 Z", "#ffd98a")
    return g(b, x, y, s)


def lyre(x, y, s=1.0):
    b = path("M-40 0 C-80 -30 -50 -80 -46 -130", "none", GOLD, 12) + path("M40 0 C80 -30 50 -80 46 -130", "none", GOLD, 12) + line(-52, -116, 52, -116, GOLD, 9)
    b += "".join(line(a, -114, a * .7, 0, CREAM, 3) for a in (-24, -8, 8, 24)) + ell(0, 6, 46, 20, "#8a5a1c")
    return g(b, x, y, s)


def tambourine(x, y, s=1.0):
    return g(circ(0, 0, 44, "#e9d6a8", 'stroke="#8a5a1c" stroke-width="12"') + "".join(circ(44 * math.cos(a), 44 * math.sin(a), 8, GOLD) for a in (0, 1.57, 3.14, 4.71)), x, y, s)


def rose_petals(seed, x0, y0, x1, y1, n=60):
    r = R(seed)
    return "".join(f'<g transform="translate({r.uniform(x0, x1):.0f} {r.uniform(y0, y1):.0f}) rotate({r.uniform(-90, 90):.0f})">' + ell(0, 0, r.uniform(7, 13), r.uniform(4, 8), r.choice(["#d0445a", "#e8788a", "#b8293f"])) + "</g>" for _ in range(n))


def interior(c1="#6b3a28", c2="#2c1712", floor="#4a2a1c", fy=700):
    out = vgrad(0, 0, W, fy, c2, c1) + vgrad(0, fy, W, H - fy, floor, "#180c08")
    return out + "".join(line(x, fy, 800 + (x - 800) * 1.6, H, "#000", 3, op(.25)) for x in range(-100, 1800, 160))


def arch_window(x, y, w, h, sky=("#2b6fb4", "#bfe0ee"), view=""):
    i = _id()
    d = f"M{x} {y+h} L{x} {y+w/2} A{w/2} {w/2} 0 0 1 {x+w} {y+w/2} L{x+w} {y+h} Z"
    return (f'<defs><linearGradient id="{i}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{sky[0]}"/><stop offset="1" stop-color="{sky[1]}"/></linearGradient></defs>'
            + path(d, f"url(#{i})") + view + path(d, "none", "#c8a67a", 22) + rect(x - 24, y + h, w + 48, 20, "#c8a67a", 4))


def desert(sky, far="#b07a48", near="#7a4a2c", sun=None, horizon=600):
    out = vgrad(0, 0, W, horizon + 80, *sky)
    if sun:
        x, y, rx, ry, col = sun
        out += glow(x, y, rx * 2.6, col, .65) + ell(x, y, rx, ry, col)
    return out + dune(horizon, far, 5, 30) + dune(horizon + 110, near, 6, 36)


# ---------------------------------------------------------------- the pictures
def p01():   # the feast in the house of Mary and Martha
    b = interior("#8a4a2c", "#3a1c14", "#5a3220")
    b += arch_window(110, 130, 250, 360, view=cypress(190, 490, 250) + city(130, 490, .6)) + arch_window(1240, 130, 250, 360, view=cypress(1400, 490, 290))
    b += glow(800, 330, 620, "#ffc86a", .45)
    b += man(430, 760, 1.2, "#2f6b5a", 1, 2) + woman(1180, 760, 1.2, "#8a2f45", -1, arm=1) + man(1320, 780, 1.25, "#35507a", -1, 1) + woman(280, 790, 1.2, "#b0662a", arm=1)
    b += seated(800, 760, 1.05, stone=False) + woman(615, 755, 1.05, "#3f4f7a") + man(990, 755, 1.1, "#7a5a2a", -1, 1)
    b += table(300, 660, 1000) + dishes(300, 660, 1000, 1)
    b += rose_petals(2, 320, 640, 1280, 662, 24) + tambourine(150, 760, 1.1) + lyre(1480, 840, 1.2)
    return b


def p02():   # the face in the bright wedding clothes
    b = interior("#5a2c24", "#1f0f12", "#2c1814", 760)
    b += glow(800, 360, 560, "#ffb45a", .4)
    b += "".join(path(f"M{x} 0 C{x+60} 260 {x-50} 520 {x+20} 780 L{x+110} 780 C{x+50} 500 {x+150} 250 {x+90} 0 Z", "#6b1f34", e=op(.8)) for x in (40, 250, 1250, 1450))
    b += lazarus(800, 1130, 2.05)
    b += lamp(330, 640, 1.3) + lamp(1270, 640, 1.3) + rect(270, 650, 130, 250, "#4a2916") + rect(1200, 650, 130, 250, "#4a2916")
    return b


def p03():   # the question: the table falls silent
    b = interior("#5a3a38", "#1c1318", "#33221c")
    b += arch_window(120, 130, 240, 340, ("#3a4a78", "#c88a6a"), cypress(250, 470, 260)) + glow(800, 300, 480, "#e0a870", .3)
    b += seated(800, 770, 1.15, stone=False)
    b += man(460, 780, 1.25, "#35507a", 1, 1) + woman(300, 790, 1.15, "#5a2b45") + man(1140, 770, 1.15, "#4a5a3a", -1) + woman(1320, 790, 1.15, "#8a4a2c", -1)
    b += table(260, 665, 1080) + dishes(260, 665, 1080, 3) + ell(752, 662, 46, 15, BLUEF) + path("M720 640 L745 662", "none", "#c98f2c", 30)
    b += g(lyre(0, 0), 1470, 860, 1.1) + line(1450, 740, 1510, 800, CREAM, 3) + tambourine(130, 840, .9) + line(180, 860, 330, 875, "#c8a05a", 14)
    return b


def p30():   # the man who withers like a tree while the fountain plays
    b = desert(("#2b6fc0", "#8cc4e8", "#f3e3bc"), "#c99a62", "#a9783f", (1300, 170, 64, 64, "#fff0b0"))
    t = path("M0 0 C-6 -90 10 -160 -10 -250 M-8 -170 L-96 -260 L-110 -330 M-96 -260 L-160 -280 M-6 -210 L70 -290 L74 -370 M70 -290 L140 -312 M-10 -250 L-30 -340", "none", "#4a3426", 20)
    b += g(t, 430, 780, 1.45) + pebbles(31, 720, 890, 90)
    b += path("M300 790 C330 740 540 740 580 790 Z", "#8d7a66")
    b += man(590, 800, .95, "#7d7a78", -1, 0, "#9a8a80", "#6a625c")
    b += ell(1150, 780, 220, 48, "#8d7a66") + ell(1150, 766, 190, 34, "#4f9ac8") + rect(1126, 600, 48, 160, MARBLE) + ell(1150, 600, 90, 20, MARBLE)
    b += "".join(path(f"M1150 580 Q{1150+d} {480} {1150+2*d} 760", "none", "#e8f6ff", 7, op(.8)) for d in (-70, -38, 38, 70)) + line(1150, 580, 1150, 500, "#e8f6ff", 9)
    return b


def p31():   # grey tedium: each one cut off from the others
    b = vgrad(0, 0, W, H, "#25242a", "#4a4844", "#25211e")
    r = R(41)
    for x, y, s, c, f in ((250, 640, .8, "#55535a", 1), (560, 800, 1.05, "#625c58", -1), (860, 600, .7, "#4c4a54", 1), (1110, 820, 1.1, "#58524e", 1), (1390, 650, .85, "#63605e", -1)):
        b += glow(x, y - 140 * s, 190 * s, "#d8cfa8", .22) + ell(x, y, 110 * s, 20 * s, "#000", op(.35))
        b += man(x, y, s * 1.1, c, f, 0, "#8d8580", "#4a4444") + circ(x + 78 * f * s, y - 40, 8, "#f0dca0") + glow(x + 78 * f * s, y - 40, 50, "#f0dca0", .7)
    return b + "".join(circ(r.uniform(0, W), r.uniform(0, H), r.uniform(1, 3), "#c8c2b4", op(f"{r.uniform(.1, .45):.2f}")) for _ in range(500))


def p04():   # at night the image of the bridegroom rises before each of the guests
    b = vgrad(0, 0, W, H, "#050716", "#101638", "#252048") + stars(51, 150)
    b += city(900, 720, 1.25, "#141430") + dune(730, "#161022", 52) + dune(810, "#0d0912", 53)
    b += glow(820, 330, 520, "#8a9ae0", .35) + g(lazarus(0, 0, 1.0), 820, 800, 1.65, 1, op(.55))
    b += man(300, 850, 1.05, "#07060c", 1, 2, "#07060c", "#07060c") + woman(470, 870, .9, "#07060c", veil="#07060c").replace("#a87454", "#07060c") + man(1250, 860, 1.1, "#07060c", -1, 2, "#07060c", "#07060c")
    return b


def p05():   # the abandoned house, the knocking door and the desert coming in
    b = vgrad(0, 0, W, 700, "#090d24", "#26305a", "#5a5478") + stars(61, 110) + circ(1270, 160, 46, "#eef0f8") + glow(1270, 160, 230, "#dfe6ff", .35)
    for x, h, l in ((130, 620, 110), (290, 480, 90), (1180, 540, 120), (1420, 660, 130)):
        b += cypress(x, 720, h, "#0c1618", l)
    b += house(470, 730, 640, 390, "#6a5a5c")
    b += rect(700, 470, 190, 260, "#0b0708") + poly([(890, 470), (1000, 505), (1000, 760), (890, 730)], "#4a2c20") + circ(975, 635, 8, GOLD)
    b += dune(716, "#8a6a58", 62, 20) + poly([(700, 730), (890, 730), (840, 800), (640, 820)], "#a5846a") + dune(810, "#6a4c40", 63, 26)
    r = R(64)
    b += "".join(path(f"M{x:.0f} {y:.0f} q{r.uniform(60, 150):.0f} {-r.uniform(6, 30):.0f} {r.uniform(190, 330):.0f} {r.uniform(-12, 8):.0f}", "none", "#e8d6c0", r.uniform(2, 5), op(f"{r.uniform(.15, .45):.2f}"))
                 for x, y in ((r.uniform(-150, 900), r.uniform(520, 860)) for _ in range(40)))
    return b


def p06():   # noon: he sits motionless under the sun
    b = desert(("#d9a83c", "#f0cc70", "#fbe9b0"), "#d1994f", "#b5763a", (800, 150, 96, 96, "#fffbe0"))
    b += "".join(line(800 + 140 * math.cos(a), 150 + 140 * math.sin(a), 800 + 240 * math.cos(a), 150 + 240 * math.sin(a), "#fff4c0", 10, op(.7)) for a in [i * math.pi / 8 for i in range(16)])
    b += city(60, 590, .8, "#c8965c") + pebbles(71, 700, 890, 110)
    b += ell(860, 840, 270, 34, "#6a3a1c", op(.5)) + seated(800, 840, 1.15, rag=True, up=True)
    b += g(path("M0 0 C20 -14 60 -14 76 0 C60 12 20 12 0 0 Z M76 0 C110 -4 116 -44 90 -48 M6 -6 L-16 -26 M14 8 L-4 30 M34 -10 L30 -32 M36 10 L34 34 M58 8 L70 30 M58 -10 L68 -30", "#3a2014", "#3a2014", 5), 1180, 820)
    b += path("M1120 840 C1140 770 1290 770 1330 840 Z", "#8d6a4a")
    return b


def p07():   # the black figure against the enormous flattened disc
    b = vgrad(0, 0, W, H, "#3a0f26", "#a3271f", "#e8602a", "#f09a3c")
    b += glow(800, 520, 800, "#ff6a30", .5) + ell(800, 520, 520, 360, "#e82f1c") + ell(800, 520, 440, 300, "#f2461f")
    b += dune(690, "#4a1a14", 81, 20) + dune(790, "#240c0e", 82, 30)
    b += g(lazarus(0, 0, 1.0, eyes=False, robe="#10080a", sash="#10080a", face="#10080a").replace("#8a5a1c", "#10080a").replace("#ffe08a", "#10080a").replace("#3a3040", "#10080a").replace("#1a1418", "#10080a"), 800, 712, .98)
    return b


def p08():   # all things become empty and transparent
    b = vgrad(0, 0, W, H, "#04040a", "#0d0e1e", "#1a1a30") + stars(91, 90, W, H, .5)
    ghost = temple(420, 700, 1.15, "#aab6d8") + temple(1250, 660, .75, "#aab6d8") + city(660, 720, 1.1, "#8d9ac0") + cypress(120, 760, 430, "#8d9ac0") + cypress(1500, 780, 360, "#8d9ac0")
    b += g(ghost, 0, 0, 1, 1, op(.3)) + g(man(930, 840, 1.1, "#c8d2f0", 1, 0, "#c8d2f0", "#c8d2f0"), 0, 0, 1, 1, op(.42))
    for x, y in ((850, 520), (895, 505), (975, 505), (1020, 520)):
        b += rect(x - 7, y, 14, 60, "#d8d2c0", 3) + glow(x, y - 16, 60, "#ffdc90", .6) + path(f"M{x} {y} Q{x-10} {y-18} {x} {y-34} Q{x+10} {y-18} {x} {y} Z", "#ffdc90")
    r = R(92)
    b += "".join(rect(r.uniform(150, 1450), r.uniform(250, 860), s, s, "#aab6d8", 1, op(f"{r.uniform(.12, .5):.2f}")) for s in (r.uniform(3, 13) for _ in range(240)))
    return b


def p09():   # the sculptor on the moonlit road
    b = vgrad(0, 0, W, 700, "#0b1236", "#26407a", "#7d96c0") + stars(101, 90) + circ(1180, 170, 80, "#f6f2da") + glow(1180, 170, 380, "#e6ecff", .45)
    b += temple(380, 610, .8, "#4a5a8a") + city(640, 610, 1.0, "#3a4872") + dune(610, "#33406a", 102, 20)
    b += poly([(640, 620), (760, 620), (1280, 900), (300, 900)], "#8c98b8")
    for x, h in ((150, 640), (330, 440), (520, 280), (980, 320), (1230, 470), (1470, 660)):
        b += cypress(x, 600 + h * .42, h, "#0c1a28")
        b += poly([(x - 20, 600 + h * .42), (x + 20, 600 + h * .42), (x - h * .7, 640 + h * .6), (x - h * .85, 640 + h * .56)], "#10182c", op(.45))
    b += man(770, 830, 1.25, "#eef0f4", 1, 0, "#b98a6a")
    return b


def p10():   # the Roman comes to Lazarus at sunset
    b = desert(("#4a3a78", "#c8607a", "#f2a45c"), "#a8603c", "#6a3624", (260, 560, 100, 92, "#ffb050"))
    b += city(1150, 600, .85, "#7a4a48") + pebbles(111, 730, 890, 80, "#3a1c14")
    b += seated(1060, 840, 1.15, rag=True, eyes=True)
    b += man(520, 850, 1.45, "#f2ead8", 1, 1, "#b98a6a") + path("M470 540 C430 640 420 760 430 830 L482 830 C480 720 490 620 520 540 Z", "#8f1f2c")
    b += path("M495 520 Q520 580 548 522", "none", GOLD, 8) + circ(522, 556, 9, "#4ac0a0")
    b += man(250, 830, 1.15, "#4a3a30", 1, 0, "#8a6048") + line(310, 540, 310, 830, "#3a2a20", 10) + poly([(298, 548), (310, 505), (322, 548)], "#c8c8d0")
    return b


def p11():   # night: two seated figures and the gigantic shadow
    b = vgrad(0, 0, W, H, "#03040c", "#0d1026", "#1c1c38") + stars(121, 130)
    b += g(path("M-420 0 C-440 -420 -260 -560 -130 -590 C-200 -700 -100 -800 0 -800 C100 -800 200 -700 130 -590 C260 -560 440 -420 420 0 Z", "#010104"), 980, 800, 1.0, 1, op(.88))
    b += ell(920, 440, 18, 12, "#7a86b0") + ell(1040, 440, 18, 12, "#7a86b0")
    b += dune(740, "#1c1830", 122, 22) + house(60, 760, 340, 300, "#1a1626", True) + dune(820, "#100c1c", 123, 24)
    b += seated(1010, 850, .95, rag=True)
    b += g(path("M-60 0 C-70 -80 -50 -170 -10 -186 L30 -186 C70 -170 80 -90 70 -50 L130 -30 L120 0 Z", "#b9b4c0") + circ(10, -220, 32, "#a8826a"), 560, 850, 1.15)
    return b


def p12():   # the storm at sea on the way home
    b = vgrad(0, 0, W, H, "#10162a", "#2c3a55", "#566a80")
    r = R(131)
    b += "".join(ell(r.uniform(0, W), r.uniform(0, 240), r.uniform(150, 330), r.uniform(40, 90), r.choice(["#1c2238", "#252c46", "#141a2c"]), op(.85)) for _ in range(18))
    b += path("M1180 120 L1120 260 L1170 262 L1100 420", "none", "#eef2ff", 9)

    def wave(y, col, seed, a):
        q = R(seed)
        d = f"M-200 {H} L-200 {y}"
        x = -200
        while x < W + 200:
            h = q.uniform(a * .6, a)
            d += f" C{x+110} {y-10} {x+150} {y-h} {x+250} {y-h} C{x+210} {y-h*.5} {x+270} {y+10} {x+360} {y}"
            x += 360
        return path(d + f" L{x} {H} Z", col)
    b += wave(600, "#2a5468", 132, 160)
    ship = path("M-330 -120 C-250 20 220 30 330 -150 L280 -90 L-270 -80 Z", "#3a2016") + line(0, -90, 0, -520, "#2a160e", 18) + line(-150, -450, 150, -450, "#2a160e", 12)
    ship += path("M-140 -445 C-60 -380 -60 -260 -130 -180 C-10 -220 90 -210 160 -190 C90 -280 100 -380 140 -445 Z", "#9a2c22")
    ship += man(180, -90, .55, "#f2ead8", 1, 1, "#b98a6a")
    b += f'<g transform="translate(760 720) rotate(-9)">{ship}</g>'
    b += wave(720, "#1c4054", 133, 150) + wave(820, "#102a3c", 134, 110)
    return b + "".join(line(x, y, x - 24, y + 56, "#cfe0f0", 2.4, op(.45)) for x, y in ((r.uniform(0, W + 100), r.uniform(0, H)) for _ in range(260)))


def p13():   # the monstrous shapeless work, and the butterfly
    b = interior("#a8907a", "#5a4638", "#7a6250")
    b += arch_window(110, 100, 270, 420, ("#3a7ac0", "#e8e4d0"), cypress(250, 520, 330))
    b += rect(620, 700, 360, 190, "#c8c0b0", 8) + rect(590, 680, 420, 34, MARBLE, 6)
    b += path("M800 684 C770 600 850 560 790 490", "none", "#b8b0a2", 26)
    r = R(141)
    for i in range(34):
        x, y = 800 + r.gauss(0, 100), 350 + r.gauss(0, 75)
        pts = [(x + r.uniform(30, 100) * math.cos(a), y + r.uniform(30, 100) * math.sin(a)) for a in [k * 2 * math.pi / 7 for k in range(7)]]
        b += poly(pts, r.choice(["#e4ddd0", "#cfc7b8", "#b8b0a2", "#a39a8c", "#d8d0c0"]))
    b += "".join(path(f"M{800 + r.gauss(0, 90):.0f} {350 + r.gauss(0, 60):.0f} q{r.uniform(-90, 90):.0f} {r.uniform(-90, 90):.0f} {r.uniform(-60, 60):.0f} {r.uniform(-30, 30):.0f}", "none", "#6a6258", 6) for _ in range(26))
    b += glow(900, 520, 150, "#fff0c0", .8) + butterfly(900, 520, 1.15, "#f6f1e4", -12)
    b += man(1290, 870, 1.5, "#c98f2c", -1, 1, "#b98a6a") + man(440, 880, 1.35, "#4a5a7a", 1, 0, "#a87454")
    return b


def p14():   # the garden, the satyr fountain, the sculptor in the sun
    b = vgrad(0, 0, W, 600, "#2a78c8", "#a8d4ee") + circ(800, 100, 60, "#fff6c0") + glow(800, 100, 330, "#fff0a0", .55)
    for x in (90, 220, 1330, 1480):
        b += cypress(x, 640, 480, "#1f4a30")
    b += rect(0, 520, W, 130, "#3c6a3a", 40) + "".join(circ(x, 524, 44, "#4a7c42") for x in range(0, 1660, 90)) + vgrad(0, 640, W, 260, "#d8c49a", "#a8926a")
    b += rect(190, 420, 190, 330, "#b8b0a2", 20) + circ(285, 480, 62, MARBLE) + path("M236 440 Q222 390 252 414 M334 440 Q348 390 318 414", "none", MARBLE, 16)
    b += circ(264, 472, 7, "#8a8278") + circ(306, 472, 7, "#8a8278") + path("M254 508 Q290 540 322 496", "none", "#8a8278", 8)
    b += path("M240 518 C244 590 270 624 286 640 C304 618 330 590 330 516 C300 548 270 548 240 518 Z", "#bdb5a6")
    b += path("M322 500 Q440 520 470 730", "none", "#dff2ff", 13, op(.9))
    b += ell(420, 780, 270, 62, MARBLE) + ell(420, 764, 236, 44, "#5aa6cc") + ell(470, 760, 60, 12, "#dff2ff", op(.8))
    b += rect(980, 700, 300, 40, MARBLE, 10) + rect(1010, 740, 40, 110, MARBLE) + rect(1210, 740, 40, 110, MARBLE)
    b += g(path("M-70 0 C-84 -90 -60 -200 -14 -214 L22 -214 C70 -200 80 -120 76 -60 L100 -20 L90 130 L50 130 L40 10 Z", "#ded8cc") + circ(4, -250, 36, "#c8a890") + path("M-32 -258 C-30 -298 38 -298 40 -258 C16 -276 -8 -276 -32 -258 Z", "#8a8078") + circ(-6, -252, 4, INK) + circ(18, -252, 4, INK), 1120, 710, 1.1)
    for x, y, s, c, a in ((650, 360, .7, "#c8402c", -15), (900, 250, .55, "#f6f1e4", 20), (1380, 400, .6, "#c8402c", 10), (760, 560, .5, "#f6f1e4", -30), (520, 230, .45, "#c8402c", 25)):
        b += butterfly(x, y, s, c, a)
    return b


def p15():   # the procession with trumpets, the people fled
    b = desert(("#3a78b8", "#a8cce0", "#f2dca8"), "#c8945a", "#a8743c", (1360, 160, 60, 60, "#fff0b0"))
    b += house(60, 640, 250, 200, "#c8a67a", True) + house(1300, 660, 250, 180, "#c8a67a", True) + pebbles(151, 750, 890, 70)
    for x, s in ((430, 1.0), (610, 1.04)):
        b += man(x, 800, s, "#8f1f2c", -1, 1) + line(x - 120 * s, 800 - 186 * s, x - 270 * s, 800 - 250 * s, GOLD, 16) + circ(x - 286 * s, 800 - 258 * s, 26, GOLD)
    b += rect(800, 640, 470, 40, "#6a3d22", 8) + circ(880, 730, 78, "none", 'stroke="#4a2916" stroke-width="22"') + circ(1190, 730, 78, "none", 'stroke="#4a2916" stroke-width="22"')
    b += "".join(line(a, 730, a + 70 * math.cos(t), 730 + 70 * math.sin(t), "#4a2916", 8) for a in (880, 1190) for t in [i * math.pi / 4 for i in range(8)])
    b += line(820, 640, 820, 250, GOLD, 12) + line(1250, 640, 1250, 250, GOLD, 12) + path("M800 262 Q1035 190 1270 262 L1270 300 Q1035 232 800 300 Z", PURPLE)
    b += "".join(line(a, 296 - 44 * math.sin((a - 800) / 470 * math.pi), a, 345 - 44 * math.sin((a - 800) / 470 * math.pi), GOLD, 7) for a in range(850, 1240, 60))
    b += seated(1035, 660, .82, stone=False)
    return b


def p16():   # the ship on the Midland Sea
    b = vgrad(0, 0, W, 560, "#1f66b4", "#7ab6e0", "#e8e8d0") + circ(330, 150, 56, "#fff6c8") + glow(330, 150, 260, "#fff0b0", .5)
    b += vgrad(0, 540, W, 360, "#2a8ab4", "#12507a", "#0a2c4c")
    r = R(161)
    b += "".join(line(x, y, x + r.uniform(30, 110), y, "#cdeaf6", r.uniform(2, 4), op(f"{r.uniform(.2, .55):.2f}")) for x, y in ((r.uniform(0, 1550), r.uniform(560, 890)) for _ in range(130)))
    ship = line(40, -150, 40, -560, "#4a2916", 18) + path("M-180 -500 C-60 -520 160 -520 270 -500 C310 -390 300 -300 260 -220 C120 -250 -40 -250 -170 -220 C-130 -310 -130 -410 -180 -500 Z", "#b8321f")
    ship += line(-190, -502, 280, -502, "#4a2916", 14)
    ship += path("M-430 -170 C-380 10 280 40 420 -110 C470 -170 460 -250 400 -270 C420 -220 380 -190 340 -180 L-330 -150 C-360 -200 -400 -200 -430 -170 Z", "#7a3c1c")
    ship += path("M-390 -130 C-200 -100 200 -100 400 -150", "none", GOLD, 14)
    ship += "".join(line(a, -80, a - 70, 60, "#4a2916", 9) for a in range(-240, 300, 80))
    ship += man(-280, -150, .55, "#4a5060", 1, 0, "#8a7060") + man(-180, -150, .5, "#505a68", -1, 0, "#8a7060") + seated(250, -150, .55, eyes=False, stone=False)
    return b + g(ship, 800, 700, 1.0)


def p17():   # the heavy silent figure in the bright streets of Rome
    b = vgrad(0, 0, W, 640, "#2c74c0", "#cfe6f2") + temple(420, 560, 1.15) + temple(1260, 520, .85, "#d6ccb8")
    b += rect(600, 250, 400, 310, "#cdbb9c") + path("M700 560 L700 410 A100 100 0 0 1 900 410 L900 560 Z", "#8cc0e0") + rect(580, 220, 440, 40, MARBLE) + rect(640, 170, 320, 52, "#cdbb9c")
    b += vgrad(0, 560, W, 340, "#c8b08c", "#8a7458")
    b += "".join(line(0, y, W, y, "#6a5844", 3, op(.4)) for y in (600, 650, 715, 800)) + "".join(line(800 + k * 60, 560, 800 + k * 210, 900, "#6a5844", 3, op(.3)) for k in range(-9, 10))
    b += glow(800, 700, 300, "#4a5a80", .55)
    b += man(160, 760, 1.05, "#c8402c", 1, 2) + woman(300, 790, 1.05, "#d89a2c") + man(450, 720, .85, "#f2ead8", -1, 1) + woman(1170, 730, .9, "#2f8a74", -1) + man(1320, 790, 1.1, "#f2ead8", -1) + woman(1480, 820, 1.1, "#a8458a", -1, arm=1)
    b += lazarus(800, 870, 1.05)
    return b


def p18():   # the drunkard's feast with roses
    b = interior("#8a2c2c", "#3a1018", "#5a241c")
    b += column(150, 700, 600) + column(1450, 700, 600) + glow(520, 300, 440, "#ffb45a", .45) + lamp(420, 330, 1.2) + lamp(1120, 300, 1.0)
    b += lazarus(1130, 850, 1.1)
    b += rect(240, 640, 600, 110, "#7a1f3d", 40) + ell(280, 620, 70, 50, GOLD)
    b += g(path("M-200 0 C-180 -70 -100 -90 -40 -100 L-20 -190 C10 -214 60 -210 76 -180 L90 -90 C180 -80 230 -40 240 0 Z", "#f2ead8") + circ(30, -240, 38, "#c8845c") + path("M-8 -252 C-6 -292 66 -292 68 -252 C44 -270 18 -270 -8 -252 Z", "#2a1410") + path("M8 -228 Q30 -204 54 -228 Z", "#8f1f2c") + path("M70 -170 L160 -190 L190 -250", "none", "#f2ead8", 24) + path("M168 -300 Q190 -250 212 -300 Z", GOLD) + rect(186, -278, 8, 30, GOLD), 470, 660)
    b += table(260, 750, 620) + dishes(260, 750, 620, 181)
    return b + rose_petals(182, 100, 60, 1500, 880, 110)


def p19():   # the lovers, like graveyard cypresses
    b = vgrad(0, 0, W, 700, "#1c1c48", "#6a4a78", "#e08a6a") + stars(191, 50, W, 240, .6)
    b += dune(650, "#4a3450", 192, 24)
    for x, h in ((200, 600), (360, 470), (1180, 520), (1340, 640), (1490, 420)):
        b += cypress(x, 740, h, "#141c22")
        b += path(f"M{x-34} 742 L{x-34} 700 A34 34 0 0 1 {x+34} 700 L{x+34} 742 Z", "#8d8090")
    b += dune(750, "#241a28", 193, 20)
    b += man(750, 850, 1.45, "#35507a", 1, 0) + woman(855, 850, 1.4, "#a83a50", -1) + path("M785 545 C820 580 860 580 890 552", "none", "#35507a", 26)
    r = R(194)
    b += "".join(glow(x, y, 26, "#ffd080", .9) + circ(x, y, 4, "#fff0c0") for x, y in ((800 + r.gauss(0, 160), 380 + r.gauss(0, 90)) for _ in range(22)))
    return b


def p20():   # the sage whose thought hangs in the void
    b = vgrad(0, 0, W, H, "#070812", "#151832", "#262a48")
    b += rect(0, 640, 760, 260, "#4a3424") + "".join(rect(40 + i * 86, 130 + (i % 2) * 40, 60, 510, "#3a281c") for i in range(4))
    r = R(201)
    b += "".join(rect(46 + (i % 4) * 86, y, 48, 24, r.choice(["#c8b080", "#a8845a", "#8a6040"]), 10) for i, y in ((i, 190 + (i // 4) * 62 + (i % 2) * 40) for i in range(24)))
    b += lamp(210, 600, 1.2)
    b += man(560, 840, 1.5, "#c8c0b0", 1, 2, "#b98a6a", "#e8e4dc") + path("M540 470 C530 520 560 548 580 470 Z", "#e8e4dc")
    for _ in range(60):
        x, y, a = r.uniform(740, 1560), r.uniform(40, 840), r.uniform(-90, 90)
        s = max(.25, 1.1 - (x - 700) / 900)
        b += f'<g transform="translate({x:.0f} {y:.0f}) rotate({a:.0f}) scale({s:.2f})" opacity="{s:.2f}">' + rect(-46, -30, 92, 60, "#e8dcc0", 3) + "".join(line(-34, -14 + k * 13, 30, -14 + k * 13, "#5a4a3a", 3) for k in range(3)) + "</g>"
    return b


def p21():   # all night the painters and barbers work over his head
    b = interior("#5a3420", "#1c0e0c", "#3a2014")
    b += arch_window(110, 130, 220, 320, ("#0c1230", "#33406a"), circ(220, 230, 28, "#eef0f8")) + glow(800, 360, 620, "#ffb45a", .45)
    b += seated(800, 850, 1.45, stone=False, face="#b88a80", old=True)
    b += man(460, 860, 1.4, "#2f6b5a", 1, 1) + line(622, 598, 710, 530, "#6a3d22", 9) + path("M705 535 l22 -18", "none", "#e8788a", 14)
    b += man(1150, 860, 1.35, "#8a5a2c", -1, 1) + path("M985 612 L900 450 M985 612 L930 430", "none", "#c8c8d0", 8) + circ(990, 622, 14, "none", 'stroke="#c8c8d0" stroke-width="6"')
    b += lamp(300, 600, 1.2) + lamp(1330, 560, 1.4) + rect(250, 610, 110, 290, "#4a2916") + rect(1290, 570, 110, 330, "#4a2916")
    b += table(180, 780, 340) + "".join(ell(220 + i * 70, 772, 28, 12, c) for i, c in enumerate(("#f2ead8", "#e8788a", "#b8293f", "#8a5a2c")))
    return b


def p22():   # the imperial halls; people bow their heads
    b = vgrad(0, 0, W, H, "#4a3040", "#8a6a5a")
    b += rect(620, 150, 360, 440, "#e8d8b0") + glow(800, 370, 420, "#fff0c0", .55) + path("M690 590 L690 380 A110 110 0 0 1 910 380 L910 590 Z", "#7a1f3d")
    for k, (x, h) in enumerate(((560, 470), (400, 570), (210, 690), (0, 840))):
        b += column(x, 580 + k * 72, h, 44 + k * 20) + column(1600 - x, 580 + k * 72, h, 44 + k * 20)
    b += poly([(620, 590), (980, 590), (1600, 900), (0, 900)], "#c8b8a8")
    b += "".join(line(800 + k * 40, 590, 800 + k * 190, 900, "#7a6a5c", 3, op(.4)) for k in range(-6, 7)) + "".join(line(0, y, W, y, "#7a6a5c", 3, op(.3)) for y in (630, 690, 780))
    b += poly([(750, 590), (850, 590), (1040, 900), (560, 900)], "#8f1f2c", op(.9))
    b += man(520, 730, .9, "#f2ead8", 1) + man(380, 800, 1.1, "#35507a", 1) + man(1080, 730, .9, "#2f6b5a", -1) + man(1220, 800, 1.1, "#f2ead8", -1) + woman(180, 890, 1.35, "#7a4a8a")
    b += lazarus(800, 760, .82)
    return b


def p23():   # face to face
    b = interior("#7a2430", "#2c0c16", "#8a7466")
    b += column(150, 700, 590, 80) + column(1450, 700, 590, 80) + "".join(path(f"M{x} 0 C{x+50} 200 {x-40} 420 {x+30} 640 L{x+150} 640 C{x+100} 400 {x+180} 200 {x+120} 0 Z", "#8f1f2c") for x in (300, 1170))
    b += glow(800, 330, 430, "#ffc86a", .4)
    b += rect(180, 770, 460, 90, MARBLE, 8) + rect(230, 710, 360, 64, MARBLE, 8) + path("M300 712 L300 400 Q420 280 540 400 L540 712 Z", GOLD) + path("M330 712 L330 415 Q420 330 510 415 L510 712 Z", "#8f1f2c") + rect(268, 560, 70, 152, GOLD, 10) + rect(502, 560, 70, 152, GOLD, 10)
    b += emperor(420, 712, 1.35, 1, 1) + lazarus(1100, 860, 1.25, -1)
    return b


def p32():   # "Blessed be thou, great, divine life": Rome at morning and the eagles
    b = vgrad(0, 0, W, 700, "#3a6ac0", "#f0b87a", "#ffe0a0") + circ(1150, 470, 90, "#fff2c0") + glow(1150, 470, 560, "#ffd880", .65)
    b += temple(900, 640, .6, "#e8d8c0") + temple(1330, 660, .9, "#d8c4a8") + city(480, 660, 1.6, "#b08a70") + temple(180, 690, 1.0, "#c8b096") + city(0, 740, 1.25, "#8a6454")
    for x, y, s in ((520, 190, 1.2), (900, 120, .8), (1320, 230, .65)):
        b += g(path("M0 0 C-50 -40 -130 -50 -200 -10 C-150 -16 -140 6 -120 10 C-90 -2 -40 4 -14 24 L0 54 L14 24 C40 4 90 -2 120 10 C140 6 150 -16 200 -10 C130 -50 50 -40 0 0 Z", "#2a1a1c") + circ(0, -4, 14, "#2a1a1c"), x, y, s)
    b += rect(0, 740, W, 160, MARBLE) + "".join(rect(x, 770, 44, 130, "#c8c0b0", 12) for x in range(40, 1600, 130)) + rect(0, 730, W, 34, "#d8d0c0")
    b += emperor(560, 900, 1.75, 1, 2)
    return b


def p24():   # the soft gaze; the gates of the Infinite begin to open
    b = rect(0, 0, W, H, "#1c1018")
    for r_, c in ((820, "#2c1a2a"), (640, "#3a2848"), (480, "#4a4474"), (340, "#6a78ac"), (220, "#9ab0d8")):
        b += ell(800, 400, r_ * 1.25, r_ * .8, c, op(.85))
    for x in (545, 1055):
        b += ell(x, 400, 190, 96, "#aebcd8") + circ(x, 400, 84, "#2a3050") + circ(x, 400, 56, "#03030a") + glow(x, 400, 170, "#8a9ae0", .35) + circ(x - 24, 376, 11, "#fff", op(.75))
        b += path(f"M{x-196} 396 Q{x} 250 {x+196} 396", "none", "#3a3448", 30) + path(f"M{x-196} 406 Q{x} 540 {x+196} 406", "none", "#4a4460", 14)
        b += path(f"M{x-200} 300 Q{x} 190 {x+200} 300", "none", "#241a28", 40)
    b += stars(241, 130, W, H, .5)
    return b


def p25():   # cities and kingdoms fall into the emptiness
    b = vgrad(0, 0, W, H, "#0a0a1a", "#14122a", "#05040a") + stars(251, 70, W, H, .4)
    for r_, o in ((520, .25), (380, .35), (260, .55), (160, .9)):
        b += ell(800, 470, r_, r_ * .62, "#000", op(o))
    for x, y, s, a, what, o in ((270, 220, .9, -28, "t", .95), (1290, 240, .7, 34, "c", .85), (1210, 690, .75, 62, "t", .7), (400, 700, .6, -64, "c", .65), (620, 360, .32, -100, "t", .45), (990, 500, .22, 130, "c", .35)):
        inner = temple(0, 120, 1.0, "#cfc4b0") if what == "t" else city(-310, 50, 1.0, "#b0a088")
        b += f'<g transform="translate({x} {y}) rotate({a}) scale({s})" opacity="{o}">{inner}</g>'
    thr = rect(-90, -20, 180, 40, GOLD, 8) + rect(-90, -220, 34, 210, GOLD) + path("M-96 -214 Q-30 -290 40 -214", "none", GOLD, 20) + rect(60, 10, 28, 130, GOLD) + rect(-88, 10, 28, 130, GOLD)
    b += f'<g transform="translate(800 440) rotate(18) scale(.8)">{thr}</g>'
    r = R(252)
    b += "".join(rect(800 + r.gauss(0, 320), 470 + r.gauss(0, 200), s, s, "#d8ccb0", 1, op(f"{r.uniform(.2, .7):.2f}")) for s in (r.uniform(3, 14) for _ in range(180)))
    return b


def p26():   # he remembers the people whose shield he is
    b = vgrad(0, 0, W, H, "#0a1030", "#1c2a58", "#4a4468") + stars(261, 80)
    b += temple(1150, 540, .55, "#3a3c68") + city(0, 580, 1.3, "#2a2c52") + city(760, 600, 1.4, "#33305a")
    r = R(262)
    b += "".join(glow(x, y, 26, "#ffcc70", .9) + rect(x - 5, y - 7, 10, 14, "#ffe0a0", 2) for x, y in ((r.uniform(20, 1580), r.uniform(530, 760)) for _ in range(110)))
    b += rect(0, 760, W, 140, "#8a8290") + rect(0, 745, W, 30, "#a8a0ac") + "".join(rect(x, 780, 44, 120, "#6a6274", 12) for x in range(40, 1600, 130))
    b += g(emperor(0, 0, 1.0), 1120, 930, 1.85, -1)
    return b


def p27():   # return to the desert; he sits, blind, wind and sand (the eyes closed in shadow)
    b = desert(("#8a6a5a", "#c89a6a", "#e8c48a"), "#b07a4a", "#8a5830", (330, 190, 66, 66, "#fff0c0"))
    b += city(1180, 600, .75, "#a87c62") + house(80, 660, 240, 170, "#8a6a52", True) + pebbles(271, 720, 890, 90)
    b += seated(800, 840, 1.1, rag=True, up=True, eyes=False)
    b += rect(762, 840 - 416, 76, 17, "#33303c", 8)
    r = R(272)
    b += "".join(path(f"M{x:.0f} {y:.0f} q{r.uniform(60, 150):.0f} {-r.uniform(6, 30):.0f} {r.uniform(190, 330):.0f} {r.uniform(-10, 10):.0f}", "none", "#f6e4bc", r.uniform(2, 5), op(f"{r.uniform(.2, .6):.2f}"))
                 for x, y in ((r.uniform(-150, 1500), r.uniform(430, 880)) for _ in range(46)))
    return b


def p28():   # against the red curtain of the sunset, the likeness of a cross
    b = vgrad(0, 0, W, H, "#2c0a24", "#8a161c", "#d8381c", "#f08030")
    b += "".join(path(f"M{x} 0 C{x+40} 220 {x-50} 430 {x+20} 660", "none", "#5a0a18", 60, op(.25)) for x in range(60, 1600, 190))
    b += glow(800, 650, 700, "#ff8a30", .55) + ell(800, 660, 250, 170, "#ffae40")
    b += dune(680, "#4a1612", 281, 16) + dune(790, "#1c0a0c", 282, 28) + pebbles(283, 720, 890, 50, "#0a0406")
    fig = lazarus(0, 0, 1.0, arms="wide", eyes=False, robe="#12070a", sash="#12070a", face="#12070a", rag=True)
    for c in ("#8d7446", "#5a2a3a", "#8a5a1c", "#3a3040", "#1a1418"):
        fig = fig.replace(c, "#12070a")
    b += g(fig, 800, 748, 1.05)
    return b


def p29():   # the empty stone under the evening sky
    b = vgrad(0, 0, W, 700, "#141a48", "#4a3a6a", "#b86a6a", "#e8a070") + stars(291, 70, W, 260, .7)
    b += dune(640, "#7a4a4c", 292, 24) + city(1220, 640, .6, "#5a3a4c") + dune(740, "#4a2c34", 293, 30) + pebbles(294, 760, 890, 70, "#241018")
    b += path("M640 840 L660 760 Q800 720 940 760 L960 840 Z", "#8d7a76") + ell(800, 756, 142, 30, "#b09c92")
    r = R(295)
    for i in range(16):   # footprints going away towards the west
        x, y, s = 640 - i * 30 + (i % 2) * 16, 850 - i * 13, 1 - i * .045
        b += ell(x, y, 17 * s, 8 * s, "#1c0c12", op(.7))
    return b


PICTURES = {"01_feast": p01, "02_wedding_garment": p02, "03_question": p03, "30_withered_tree": p30, "31_tedium": p31, "04_night_vision": p04,
            "05_open_door": p05, "06_noon_stone": p06, "07_red_disc": p07, "08_hollow_world": p08, "09_sculptor_moon": p09, "10_sunset_meeting": p10,
            "11_night_shadow": p11, "12_storm": p12, "13_butterfly": p13, "14_garden": p14, "15_cortege": p15, "16_ship": p16, "17_rome": p17,
            "18_revel": p18, "19_lovers": p19, "20_sage": p20, "21_painters": p21, "22_palace": p22, "23_augustus": p23, "32_eagle": p32,
            "24_gaze": p24, "25_falling_cities": p25, "26_lights": p26, "27_return": p27, "28_cross": p28, "29_empty_stone": p29}


def cover(title, author, sub):
    """3000x3000: the open mouth of the tomb seen from inside the light: a tall figure in the bridegroom's robe before the desert sunset."""
    b = vgrad(0, 0, 3000, 3000, "#150a20", "#2c1030", "#5a1c2c", "#2a1014")
    b += stars(301, 220, 3000, 1500, .6, 1.6)
    sky = vgrad(0, 1100, 3000, 1400, "#3a1438", "#a82a24", "#ee6a28", "#ffb84c")
    b += f'<defs><clipPath id="door"><path d="M700 2480 L700 1960 A800 800 0 0 1 2300 1960 L2300 2480 Z"/></clipPath></defs>'
    inside = sky + glow(1500, 2260, 900, "#ffb040", .7) + ell(1500, 2300, 520, 370, "#ffc050") + g(dune(0, "#7a2c1c", 302, 20, 1600, 300), 0, 2290, 1.875) + g(dune(0, "#4a1814", 303, 30, 1600, 300), 0, 2400, 1.875)
    b += f'<g clip-path="url(#door)">{inside}</g>'
    b += path("M700 2480 L700 1960 A800 800 0 0 1 2300 1960 L2300 2480", "none", "#8d6a5a", 76) + path("M652 2480 L652 1960 A848 848 0 0 1 2348 1960 L2348 2480", "none", "#4a3038", 40)
    b += rect(0, 2470, 3000, 530, "#241016") + rect(560, 2470, 1880, 50, "#8d6a5a", 8) + rect(470, 2520, 2060, 46, "#5a3c3c", 8)
    b += ell(1500, 2500, 300, 40, "#000", op(.4)) + lazarus(1500, 2490, 2.25)
    b += g(cypress(0, 0, 900, "#0c0810"), 330, 2520, 1.0) + g(cypress(0, 0, 720, "#0c0810"), 2670, 2520, 1.0) + g(cypress(0, 0, 520, "#0c0810"), 520, 2520, 1.0)
    txt = '<g font-family="Lora, Georgia, serif" text-anchor="middle">'
    txt += f'<text x="1500" y="300" font-size="100" letter-spacing="30" fill="{GOLD}">{author}</text>'
    txt += f'<text x="1500" y="720" font-size="330" font-weight="700" fill="{CREAM}">{title}</text>'
    txt += rect(1270, 830, 460, 7, GOLD) + rect(1370, 862, 260, 3, GOLD) + f'<text x="1500" y="1000" font-size="88" letter-spacing="18" fill="{CREAM}" opacity=".85">{sub}</text></g>'
    return svg(b + txt, 3000, 3000, vignette=False)


if __name__ == "__main__":
    os.makedirs("art", exist_ok=True)
    for name, f in PICTURES.items():
        _ids[0] = 0
        open(f"art/{name}.svg", "w", encoding="utf-8").write(svg(f()))
    for fn, a in (("cover", ("Lazarus", "LEONID ANDREYEV", "A STORY · 1906")), ("cover_ru", ("Елеазар", "ЛЕОНИД АНДРЕЕВ", "РАССКАЗ · 1906"))):
        _ids[0] = 0
        open(f"art/{fn}.svg", "w", encoding="utf-8").write(cover(*a))
    print(len(PICTURES), "pictures + 2 covers")

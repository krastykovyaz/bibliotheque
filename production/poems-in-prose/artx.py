"""Extra drawing helpers for the illustrations of Poems in Prose (on top of artlib.py): skies, mountains, trees, cottages, animals, panels."""
import math
from artlib import *


def sky(*cols, h=H): return vgrad(0, 0, W, h, *cols)
def ground(y, *cols): return vgrad(0, y, W, H - y, *cols)


def starfield(seed, n, y1=420, col="#f4efe0"):
    r = R(seed)
    return "".join(circ(r.uniform(0, W), r.uniform(0, y1), r.uniform(1.2, 3.4), col, op(f"{r.uniform(.3, .95):.2f}")) for _ in range(n))


def moon(x, y, r=60, col="#f4ecd2", halo=.35): return glow(x, y, r * 6, col, halo) + circ(x, y, r, col)
def sunc(x, y, r=70, col="#ffe9a8", halo=.6): return glow(x, y, r * 5, col, halo) + circ(x, y, r, col)


def cloud(x, y, s=1.0, col="#ffffff", o=.85):
    b = ell(0, 0, 90, 28, col) + ell(-50, -14, 50, 30, col) + ell(20, -26, 60, 36, col) + ell(70, -6, 50, 26, col)
    return g(b, x, y, s, 1, op(o))


def peaks(seed, base, hmin, hmax, col, snow=None, n=6, x0=-100, x1=W + 100, shade=None):
    r = R(seed)
    xs = [x0 + (x1 - x0) * i / n for i in range(n + 1)]
    top = [base - r.uniform(hmin, hmax) for _ in range(n)]
    d = f"M{x0} {H} L{x0} {base} "
    out = ""
    for i in range(n):
        px = xs[i] + (xs[i + 1] - xs[i]) * r.uniform(.35, .65)
        d += f"L{px:.0f} {top[i]:.0f} L{xs[i+1]:.0f} {base} "
        if snow:
            hh = base - top[i]
            out += path(f"M{px:.0f} {top[i]:.0f} L{px-hh*.2:.0f} {top[i]+hh*.28:.0f} L{px-hh*.07:.0f} {top[i]+hh*.22:.0f} L{px+hh*.02:.0f} {top[i]+hh*.34:.0f} L{px+hh*.1:.0f} {top[i]+hh*.2:.0f} L{px+hh*.22:.0f} {top[i]+hh*.3:.0f} Z", snow)
        if shade:
            out += path(f"M{px:.0f} {top[i]:.0f} L{xs[i+1]:.0f} {base} L{px:.0f} {base} Z", shade, e='opacity=".35"')
    return path(d + f"L{x1} {H} Z", col) + (out if not shade else out)


def birch(x, base, h, leaf="#8aa85a", seed=1):
    r = R(seed)
    b = path(f"M{x-9} {base} L{x-6} {base-h*.8:.0f} L{x+6} {base-h*.8:.0f} L{x+10} {base} Z", "#ece8dc")
    for k in range(7):
        yy = base - h * (.1 + .11 * k)
        b += rect(x - 8, yy, r.uniform(8, 16), 5, "#2a2622")
    for _ in range(9):
        b += ell(x + r.uniform(-.2, .2) * h, base - h * .82 + r.uniform(-.16, .1) * h, r.uniform(.07, .12) * h, r.uniform(.05, .08) * h, leaf, op(.9))
    return b


def fir(x, base, h, col="#1d3a2c"):
    b = rect(x - 6, base - 20, 12, 20, "#2a1c14")
    for k in range(4):
        w = h * (.34 - .06 * k)
        yy = base - 14 - k * h * .22
        b += path(f"M{x-w:.0f} {yy:.0f} L{x:.0f} {yy-h*.34:.0f} L{x+w:.0f} {yy:.0f} Z", col)
    return b


def cottage(x, y, s=1.0, wall="#a9744a", roof="#6a5a3c", lit=False, pole=True):
    b = rect(-120, -110, 240, 110, wall) + "".join(rect(-120, -108 + i * 22, 240, 3, "#00000028") for i in range(5))
    b += path("M-146 -108 L0 -190 L146 -108 Z", roof) + path("M-146 -108 L0 -190 L146 -108", "none", "#00000040", 4)
    b += rect(-66, -84, 44, 40, "#ffd98a" if lit else "#7c8a96") + rect(-70, -88, 8, 48, "#d9e4ec") + rect(-26, -88, 8, 48, "#d9e4ec") + line(-44, -84, -44, -44, "#4a3a2a", 3)
    b += rect(30, -80, 40, 80, "#4a3022") + rect(80, -70, 24, 34, "#b0b8c0")
    if pole:
        b += rect(100, -250, 6, 150, "#4a3a2a") + rect(88, -270, 30, 24, "#7a5232") + circ(103, -258, 5, "#2a1a10")
    return g(b, x, y, s)


def haystack(x, y, s=1.0, col="#d9b45a"):
    return g(path("M-80 0 C-80 -70 -40 -120 0 -124 C40 -120 80 -70 80 0 Z", col) + path("M-40 -30 q40 -26 80 0", "none", "#a88438", 4) + path("M-60 -60 q60 -30 120 0", "none", "#a88438", 3), x, y, s)


def bird(x, y, s=1.0, col="#2a2a30", flip=1, wings=0):
    b = ell(0, 0, 30, 18, col) + circ(26, -10, 12, col) + path("M36 -10 L52 -6 L36 -2 Z", "#e8b030") + path("M-26 -2 L-60 8 L-26 8 Z", col) + circ(30, -13, 2.4, "#fff")
    if wings == 1:
        b += path("M-8 -6 C-20 -50 10 -62 30 -40 C14 -34 4 -22 -8 -6 Z", col)
    elif wings == 2:
        b += path("M-8 4 C-30 40 -4 54 22 32 C8 24 0 14 -8 4 Z", col)
    b += line(-4, 16, -6, 34, "#b07a30", 3) + line(8, 16, 8, 34, "#b07a30", 3)
    return g(b, x, y, s, flip)


def dog(x, y, s=1.0, flip=1, col="#8a5a34", sit=False, creep=False):
    if sit:
        b = path("M-40 0 C-50 -60 -30 -110 10 -118 C30 -150 60 -150 70 -128 L96 -116 L72 -108 C66 -80 60 -30 70 0 Z", col) + circ(60, -134, 4, "#111") + path("M44 -148 L30 -120 L52 -128 Z", "#5a3a20")
        b += path("M-40 -2 C-80 0 -92 -20 -80 -40", "none", col, 14)
    elif creep:
        b = path("M-80 -50 C-60 -80 20 -80 60 -66 C80 -70 100 -66 120 -50 L140 -46 L118 -34 C60 -26 -20 -20 -80 -30 Z", col) + path("M-70 -36 L-76 0 M-30 -26 L-34 0 M70 -30 L76 0 M104 -34 L112 0", "none", col, 14) + path("M-80 -50 C-110 -60 -118 -76 -108 -90", "none", col, 11) + circ(124, -52, 3.4, "#111")
    else:
        b = path("M-70 -60 C-50 -90 20 -90 60 -76 L100 -92 L116 -82 L100 -60 L76 -50 L72 -4 L56 -4 L50 -44 L-40 -44 L-44 -4 L-60 -4 L-62 -50 Z", col) + circ(104, -84, 3, "#111")
    return g(b, x, y, s, flip)


def snowflakes(seed, n, col="#ffffff"):
    r = R(seed)
    return "".join(circ(r.uniform(0, W), r.uniform(0, H), r.uniform(2, 5), col, op(f"{r.uniform(.4, .9):.2f}")) for _ in range(n))


def column(x, y, h, w=46, col="#e6dcc4"):
    return rect(x - w / 2, y - h, w, h, col) + rect(x - w / 2 - 8, y - h - 14, w + 16, 14, col) + rect(x - w / 2 - 8, y - 12, w + 16, 12, col) + "".join(line(x - w / 2 + 10 + i * 12, y - h, x - w / 2 + 10 + i * 12, y, "#00000018", 3) for i in range(3))


def stone(x, y, rx, ry, col="#8a8478"):
    return ell(x, y, rx, ry, col) + ell(x - rx * .2, y - ry * .35, rx * .5, ry * .35, "#ffffff22")


def wave(y, col, amp=14, seed=1, o=1):
    r = R(seed)
    d = f"M-50 {H} L-50 {y} "
    xs = list(range(-50, W + 200, 200))
    for i in range(len(xs) - 1):
        d += f"Q{xs[i]+100} {y + r.uniform(-amp, amp):.0f} {xs[i+1]} {y:.0f} "
    return path(d + f"L{W+150} {H} Z", col, e=f'opacity="{o}"')


def book(x, y, w=140, h=30, col="#7a2a2c", open_=False):
    if open_:
        return path(f"M{x-w} {y} L{x} {y-18} L{x+w} {y} L{x+w} {y+h} L{x} {y+h-14} L{x-w} {y+h} Z", "#f4eee0") + line(x, y - 18, x, y + h - 14, "#8a7a62", 3) + "".join(line(x - w + 18, y + 4 + i * 6, x - 14, y - 6 + i * 6 + 6, "#9a8a72", 2) for i in range(4)) + "".join(line(x + 14, y - 6 + i * 6 + 6, x + w - 18, y + 4 + i * 6, "#9a8a72", 2) for i in range(4))
    return rect(x - w / 2, y, w, h, col, 4) + rect(x - w / 2 + 6, y + 6, w - 12, h - 12, "#f0e8d4")


def hat(x, y, s=1.0, col="#2a2630"):
    return g(ell(0, 0, 44, 8, col) + rect(-24, -30, 48, 30, col, 6), x, y, s)


def panels(kind, items, bg="#12101a"):
    """Several vignettes (each a body for 1600x900 with its subject in the middle) put side by side in one picture.
    kind: 'D' two panels, 'T' three, 'Q' four (2x2). Each panel is cropped to the middle of its vignette and framed."""
    out = rect(0, 0, W, H, bg)
    if kind == "D":
        cells = [(0, 0, 796, H, 402, 0, 796, H), (804, 0, 796, H, 402, 0, 796, H)]
    elif kind == "T":
        cells = [(0, 0, 528, H, 536, 0, 528, H), (536, 0, 528, H, 536, 0, 528, H), (1072, 0, 528, H, 536, 0, 528, H)]
    else:
        cells = [(0, 0, 796, 446, 402, 227, 796, 446), (804, 0, 796, 446, 402, 227, 796, 446), (0, 454, 796, 446, 402, 227, 796, 446), (804, 454, 796, 446, 402, 227, 796, 446)]
    for body, (x, y, w, h, vx, vy, vw, vh) in zip(items, cells):
        out += f'<svg x="{x}" y="{y}" width="{w}" height="{h}" viewBox="{vx} {vy} {vw} {vh}" preserveAspectRatio="xMidYMid slice">{body}</svg>'
        out += rect(x + 2, y + 2, w - 4, h - 4, "none", 0, f'stroke="{GOLD}" stroke-width="5" opacity=".85"')
    return out

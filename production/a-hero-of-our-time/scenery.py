#!/usr/bin/env python3
"""Landscape and set pieces for A Hero of Our Time (on top of artlib.py; 1600x900, flat colours). Every function returns an SVG fragment (a string); y is the ground / base line
unless said otherwise. Combine them in order, far to near: sky, stars/moon, mountains, mist, ground, buildings, trees, people, fx (rain/snow), then artlib.svg(...)."""
import math
from artlib import *

SKIES = {"day": ("#8fb7d8", "#d8e6ee"), "morning": ("#f1b98e", "#f6e3c4"), "dusk": ("#33406a", "#e0925a"), "night": ("#0c1228", "#2a3560"), "storm": ("#4a5260", "#8a929c"),
         "snow": ("#8e98a6", "#cfd6dc"), "dawn": ("#5a5f8a", "#f0b890"), "evening": ("#5a5a88", "#f2b27a"), "pale": ("#b6c8d4", "#eee6d0")}


def sky(kind="day", h=H):
    a, b = SKIES[kind]
    return vgrad(0, 0, W, h, a, b)


def stars(seed=1, n=70, h=420):
    r = R(seed)
    return "".join(circ(r.uniform(0, W), r.uniform(0, h), r.uniform(.8, 2.4), "#f4f0e0", op(f"{r.uniform(.4, 1):.2f}")) for _ in range(n))


def moon(x, y, r=46, col="#f3ecd2"):
    return glow(x, y, r * 4, "#dfe6f4", .45) + circ(x, y, r, col)


def sun(x, y, r=60, col="#ffe4a0"):
    return glow(x, y, r * 5, "#ffd890", .55) + circ(x, y, r, col)


def clouds(seed=2, n=5, y0=60, y1=300, col="#ffffff", o=.55):
    r = R(seed)
    out = ""
    for _ in range(n):
        x, y = r.uniform(-50, W), r.uniform(y0, y1)
        out += "".join(ell(x + r.uniform(-90, 90), y + r.uniform(-14, 14), r.uniform(70, 150), r.uniform(18, 34), col, op(f"{o:.2f}")) for _ in range(4))
    return out


def mountains(y, cols=("#6d7a96", "#4e5a78", "#39445e"), seed=4, snow=True, amp=170, layers=3):
    """Layers of ranges; y = the lowest base of the highest range (peaks reach up to y - amp). Snow caps on the far layers."""
    out = ""
    for k in range(layers):
        r = R(seed + k)
        base = y + k * 70
        pts = [(-60, base + 200)]
        x = -60
        while x < W + 120:
            x += r.uniform(110, 260)
            pts.append((x, base - r.uniform(.25, 1) * amp * (1 - k * .22)))
        pts.append((W + 140, base + 200))
        d = "M" + " L".join(f"{a:.0f} {b:.0f}" for a, b in pts) + " Z"
        out += path(d, cols[min(k, len(cols) - 1)])
        if snow and k < 2:
            for (a, b), (c, e) in zip(pts[1:-2], pts[2:-1]):
                if b < base - amp * .55 * (1 - k * .22):
                    out += path(f"M{a-34:.0f} {b+46:.0f} L{a:.0f} {b:.0f} L{a+38:.0f} {b+54:.0f} L{a+14:.0f} {b+40:.0f} L{a-8:.0f} {b+58:.0f} Z", "#f4f6fa", e=op(.92 - k * .2))
    return out


def mist(y, h=120, col="#dfe6ee", o=.45, seed=3):
    r = R(seed)
    return "".join(ell(r.uniform(0, W), y + r.uniform(-h / 2, h / 2), r.uniform(200, 420), r.uniform(20, 46), col, op(f"{o:.2f}")) for _ in range(7))


def ground(y, top="#6a7a48", bottom="#3a4a30", seed=5, tuft="#4a6034"):
    return hill(y, top, seed, 20) + vgrad(0, y + 60, W, H - y - 60, top, bottom) + tufts(seed, y + 70, H - 20, 26, tuft)


def road(y0=900, y1=620, col="#b09a76", x0=800, w0=900, w1=120):
    return path(f"M{x0-w0/2} {y0} L{x0-w1/2} {y1} L{x0+w1/2} {y1} L{x0+w0/2} {y0} Z", col) + path(f"M{x0-w0*.12} {y0} L{x0-w1*.1} {y1} M{x0+w0*.14} {y0} L{x0+w1*.1} {y1}", "none", "#8a7656", 5, op(.55))


def conifer(x, base, h, col=("#27422f", "#33563a"), seed=1):
    out = rect(x - 7, base - h * .18, 14, h * .18, "#3a2a1c")
    for i in range(5):
        w = h * (.34 - i * .05)
        yy = base - h * .12 - i * h * .17
        out += path(f"M{x-w:.0f} {yy:.0f} L{x:.0f} {yy-h*.3:.0f} L{x+w:.0f} {yy:.0f} Z", col[i % 2])
    return out


def chinar(x, base, h, seed=1):
    """The oriental plane (chinar): thick pale trunk, wide dark-green crown."""
    r = R(seed)
    out = path(f"M{x-h*.07:.0f} {base} L{x-h*.045:.0f} {base-h*.5:.0f} L{x+h*.05:.0f} {base-h*.5:.0f} L{x+h*.08:.0f} {base} Z", "#5a4a3a")
    for _ in range(30):
        out += ell(x + r.uniform(-.42, .42) * h, base - h * .66 + r.uniform(-.2, .2) * h, r.uniform(.1, .2) * h, r.uniform(.07, .12) * h, r.choice(["#3d5a34", "#4b6a3a", "#2f4a2c"]))
    return out


def cliff(x, y, w, h, col="#6a625a", seed=2):
    r = R(seed)
    pts = [(x, y + h)]
    k = 7
    for i in range(k + 1):
        pts.append((x + w * i / k, y + r.uniform(0, .25) * h * (1 if i not in (0, k) else 2)))
    pts.append((x + w, y + h))
    out = path("M" + " L".join(f"{a:.0f} {b:.0f}" for a, b in pts) + " Z", col)
    out += "".join(path(f"M{x+r.uniform(0,w):.0f} {y+r.uniform(.1,.5)*h:.0f} l{r.uniform(-30,30):.0f} {r.uniform(30,90):.0f}", "none", "#00000040", 5) for _ in range(8))
    return out


def boulders(seed, n, y0, y1, col=("#6f6a64", "#5a5650", "#837c72")):
    r = R(seed)
    return "".join(ell(r.uniform(0, W), r.uniform(y0, y1), r.uniform(18, 52), r.uniform(12, 30), r.choice(col)) for _ in range(n))


def saklya(x, y, s=1.0, wall_="#b8a888", roof="#6a5a48", lit=False, flat=True):
    """A mountain hut of stone and clay with a flat roof and a small door; lit = a glowing window."""
    b = rect(-120, -120, 240, 120, wall_) + rect(-130, -134, 260, 18, roof) + rect(-22, -76, 44, 76, "#3a2a20") + rect(54, -92, 38, 30, "#ffc873" if lit else "#4a4038")
    b += "".join(line(-110 + i * 40, -118, -110 + i * 40, -4, "#00000018", 3) for i in range(6)) + rect(-60, -150, 24, 18, "#8a7a62")
    return g(b, x, y, s)


def aul(y=640, seed=3, lit=False):
    r = R(seed)
    return "".join(saklya(150 + i * 230 + r.uniform(-40, 40), y + (i % 3) * 36, .7 + (i % 3) * .12, r.choice(["#b8a888", "#a89878", "#c4b494"]), lit=lit) for i in range(7))


def wallhouse(x, y, s=1.0, wall_="#ece4cc", roof="#8a4a3a", lit=False):
    """A small whitewashed Russian house with a red or green roof and shuttered windows (spa town, Cossack village, fortress quarters)."""
    b = rect(-150, -110, 300, 110, wall_) + path("M-170 -108 L-110 -170 L110 -170 L170 -108 Z", roof)
    for i, dx in enumerate((-110, -40, 40)):
        b += rect(dx, -86, 38, 48, "#ffc873" if lit else "#59627a") + rect(dx - 9, -86, 9, 48, "#4a3a2a") + rect(dx + 38, -86, 9, 48, "#4a3a2a")
    b += rect(110, -70, 30, 70, "#4a3a2a")
    return g(b, x, y, s)


def fortress(y=620, w=1000, x=800, lit=False):
    """A frontier fortress: an earth rampart with a palisade, a sentry-box and a gate; y = the foot of the rampart."""
    b = path(f"M{x-w/2} {y} L{x-w/2+60} {y-90} L{x+w/2-60} {y-90} L{x+w/2} {y} Z", "#8a7a5a") + rect(x - w / 2 + 50, y - 150, w - 100, 64, "#6a4e34")
    for i in range(int((w - 100) / 22)):
        b += path(f"M{x-w/2+50+i*22} {y-150} l10 -16 l10 16 Z", "#6a4e34")
    b += rect(x - 50, y - 120, 100, 120, "#4a3626") + path(f"M{x-50} {y-120} q50 -56 100 0", "#4a3626") + rect(x + w / 2 - 170, y - 230, 70, 90, "#5a4430") + path(f"M{x+w/2-180} {y-230} L{x+w/2-135} {y-270} L{x+w/2-90} {y-230} Z", "#3a2a1e")
    if lit:
        b += rect(x + w / 2 - 150, y - 210, 28, 30, "#ffc873")
    return b


def gate_post(x, y, s=1.0):
    return g(rect(-8, -190, 16, 190, "#6a5a48") + rect(-44, -196, 88, 10, "#5a4a3a"), x, y, s)


def carriage(x, y, s=1.0, flip=1, body="#2f4a4a", wheels="#c9a24a", hood=True, open_=False):
    """A travelling carriage (kolyaska/britzka) seen from the side, facing right; without the horses (add horse() in front)."""
    b = path("M-140 -70 L-120 -150 Q-60 -170 40 -150 L150 -130 L170 -70 Z", body)
    if hood and not open_:
        b += path("M-140 -150 C-140 -230 40 -240 60 -150 Z", "#201a18")
    b += rect(-100, -98, 200, 10, "#e5c06a", 0, op(.8))
    for cx in (-90, 100):
        b += circ(cx, -34, 40, wheels) + circ(cx, -34, 31, "#2a2018") + circ(cx, -34, 9, wheels) + "".join(line(cx, -34, cx + 31 * math.cos(a), -34 + 31 * math.sin(a), wheels, 3) for a in [i * math.pi / 4 for i in range(8)])
    b += rect(150, -120, 50, 12, "#3a2a20") + rect(-40, -26, 20, 4, "#201a18")
    return g(b, x, y, s, flip)


def cart(x, y, s=1.0, flip=1, col="#8a6a42"):
    """A light two-wheeled cart / telega with a load of luggage."""
    b = rect(-100, -88, 200, 36, col) + rect(-80, -140, 100, 54, "#5a4a3a") + rect(-60, -150, 56, 20, "#7a5a3a") + circ(-60, -30, 34, "#3a2a20") + circ(-60, -30, 24, col) + circ(60, -30, 34, "#3a2a20") + circ(60, -30, 24, col)
    b += line(100, -70, 190, -54, "#3a2a20", 8)
    return g(b, x, y, s, flip)


def ox(x, y, s=1.0, flip=1, col="#6a5848"):
    b = ""
    for a in (-60, -36, 40, 64):
        b += path(f"M{a} -80 L{a+3} 0", "none", col, 14) + ell(a + 3, -2, 10, 5, INK)
    b += path("M-80 -104 C-70 -150 40 -150 80 -130 C100 -128 120 -134 126 -118 L146 -110 L140 -92 L120 -92 C100 -80 70 -70 20 -70 C-30 -66 -70 -66 -80 -104 Z", col) + path("M130 -128 L150 -150 M122 -128 L110 -150", "none", "#d8cfbe", 5) + path("M-80 -100 C-100 -90 -100 -60 -96 -40", "none", INK, 7)
    return g(b, x, y, s, flip)


def boat(x, y, s=1.0, flip=1, hull="#4a3a2c", sail=None):
    b = path("M-120 -30 L120 -30 L90 20 L-90 20 Z", hull) + path("M-120 -30 L120 -30", "none", "#d9b05a", 6)
    if sail:
        b += rect(-3, -230, 6, 200, "#3a2a1c") + path("M6 -226 L100 -50 L6 -50 Z", sail)
    return g(b, x, y, s, flip)


def waves(y0, y1, seed=2, cols=("#2e4a68", "#3a5a7a", "#4a6c8c"), foam="#e6eef4"):
    r = R(seed)
    out = vgrad(0, y0, W, y1 - y0, cols[0], cols[-1])
    for _ in range(int((y1 - y0) / 8)):
        x, y = r.uniform(0, W), r.uniform(y0 + 10, y1)
        out += path(f"M{x:.0f} {y:.0f} q18 -10 36 0 q18 10 36 0", "none", foam, 3, op(f"{r.uniform(.2, .6):.2f}"))
    return out


def fire(x, y, s=1.0):
    b = glow(0, -40, 220, "#ffb050", .55) + path("M-40 0 L40 0 L10 -20 L-10 -20 Z", "#3a2418") + path("M0 -100 C30 -66 28 -34 0 -10 C-28 -34 -30 -66 0 -100 Z", "#ff9a30") + path("M0 -70 C14 -50 12 -30 0 -14 C-12 -30 -14 -50 0 -70 Z", "#ffe070")
    return g(b, x, y, s)


def fence(y, x0=0, x1=W, col="#7a6446", h=64):
    out = line(x0, y - h * .6, x1, y - h * .6, col, 6) + line(x0, y - h * .2, x1, y - h * .2, col, 6)
    for x in range(int(x0), int(x1), 46):
        out += rect(x, y - h, 8, h, col)
    return out


def snow(seed, n=160, o=.8):
    r = R(seed)
    return "".join(circ(r.uniform(0, W), r.uniform(0, H), r.uniform(1.5, 4.2), "#ffffff", op(f"{r.uniform(.3, o):.2f}")) for _ in range(n))


def gallery(x, y, w=700, h=240, col="#d9cfb2", roof="#8a5a44", n=7):
    """A colonnade (the covered gallery at the spring): columns, a roof, a floor line; y = the floor line."""
    b = rect(x, y - h, w, 28, roof) + rect(x - 14, y - h - 10, w + 28, 14, "#5a3a2e")
    for i in range(n):
        b += rect(x + 14 + i * (w - 40) / (n - 1), y - h + 28, 22, h - 28, col)
    b += rect(x, y - 14, w, 14, "#9a8a6a")
    return b


def arch_gate(x, y, w=220, h=300, col="#c8bba0"):
    return path(f"M{x-w/2} {y} L{x-w/2} {y-h*.6} Q{x} {y-h*1.15} {x+w/2} {y-h*.6} L{x+w/2} {y} L{x+w/2-34} {y} L{x+w/2-34} {y-h*.55} Q{x} {y-h*.9} {x-w/2+34} {y-h*.55} L{x-w/2+34} {y} Z", col)


def light_pool(x, y, rx=300, ry=60, col="#ffd890", o=.35):
    return ell(x, y, rx, ry, col, op(f"{o:.2f}"))


def candle_table(x, y, w=260):
    """A small table with a candle (night interiors)."""
    return table(x, y, w, 150, "#4a3a2a") + candle(x, y - 20, 1.1)

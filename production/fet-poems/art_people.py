#!/usr/bin/env python3
"""Trees, weather and people helpers, copied from production/anna-snegina/make_art.py."""
from art_base import *
from art_base import _ids

WHITE_D = "#f1ede4"
BIRCH = ("#7f9a52", "#95ad62", "#6b8646")
GOLDEN = ("#c9982f", "#d9b04a", "#b07a28")
LILAC = ("#9a7ab4", "#b294c8", "#7f629c", "#c4aad6")


def sky(*c): return vgrad(0, 0, W, H, *c)


def moon(x, y, r=46):
    return glow(x, y, r * 7, "#f0dca0", .5) + circ(x, y, r, "#f6e6a8") + circ(x - 12, y - 8, r * .2, "#e4d290") + circ(x + 14, y + 12, r * .14, "#e4d290")


def stars(seed, n=90, h=420, w=W):
    r = R(seed)
    return "".join(circ(r.uniform(0, w), r.uniform(0, h), r.uniform(1, 2.6), "#f3ecd0", op(f"{r.uniform(.3, .9):.2f}")) for _ in range(n))


def birch(x, y, s=1.0, seed=1, cols=BIRCH):
    b = path("M-11 0 L-5 -300 L6 -300 L13 0 Z", "#e8e4d8")
    r = R(seed)
    b += "".join(line(-8, (a := -r.uniform(14, 280)), r.uniform(-1, 7), a - 2, "#3a3630", 3) for _ in range(16))
    b += crown(0, -330, 88, 120, cols, seed, 80) + crown(-40, -240, 40, 50, cols, seed + 3, 18)
    return g(b, x, y, s)


def meadow(seed, y0, y1, n=260, w=W, k=1.0, x0=0):
    r = R(seed)
    out = ""
    for _ in range(n):
        x, y = r.uniform(x0, w), r.uniform(y0, y1)
        out += line(x, y, x + r.uniform(-5, 5), y - r.uniform(8, 18) * k, "#4f6c3a", 2 * k) + circ(x, y - 16 * k, r.uniform(2, 4) * k, r.choice(("#f4efdc", "#f0d060", "#c8647a", "#8aa0d8")))
    return out


def lilac(x, y, s=1.0, seed=1):
    r = R(seed)
    b = path("M0 0 C-10 -60 -50 -90 -70 -150 M0 0 C10 -80 40 -110 60 -170 M0 0 C0 -80 -5 -140 0 -200", "none", "#4a3628", 9)
    b += crown(0, -130, 120, 90, ("#3f6038", "#4f7244", "#35522f"), seed, 70)
    for _ in range(15):
        cx, cy = r.uniform(-110, 110), r.uniform(-220, -80)
        col = r.choice(LILAC)
        b += "".join(circ(cx + r.uniform(-16, 16) * (1 - k / 26), cy + k * 2.2 - 22 + r.uniform(-4, 4), r.uniform(4, 7), col) for k in range(24))
    return g(b, x, y, s)


def hut(x, y, s=1.0, lit=False, wall="#8a6440", roof="#a8894c"):
    b = rect(-200, -190, 400, 190, wall) + "".join(line(-200, a, 200, a, "#5a3e26", 5) for a in range(-168, 0, 28))
    b += poly([(-240, -184), (0, -340), (240, -184)], roof) + "".join(line(a, -200 - (240 - abs(a)) * .5, a * 1.12, -188, "#5e4a28", 4) for a in range(-180, 200, 36))
    for wx in (-130, 30):
        b += rect(wx, -130, 90, 74, "#ffd58a" if lit else "#2e3440", e='stroke="#d8e4e0" stroke-width="10"') + line(wx + 45, -130, wx + 45, -56, "#d8e4e0", 6)
    return g(b, x, y, s)


def fence(x0, x1, y, h=70, col="#6a5034", gap=26):
    b = "".join(rect(x, y - h, 11, h, col) + poly([(x, y - h), (x + 5.5, y - h - 14), (x + 11, y - h)], col) for x in range(x0, x1, gap))
    return b + rect(x0, y - h * .78, x1 - x0, 7, col) + rect(x0, y - h * .3, x1 - x0, 7, col)


def wattle(x0, x1, y, h=90, seed=2):
    r = R(seed)
    b = "".join(rect(x, y - h - r.uniform(4, 18), 9, h + 14, "#4a3624") for x in range(x0, x1, 40))
    for j in range(6):
        yy = y - h + j * h / 6 + 6
        b += path(f"M{x0} {yy:.0f} " + " ".join(f"q20 {(-1) ** (j + k) * 9} 40 0" for k in range((x1 - x0) // 40)), "none", "#7a5c3a" if j % 2 else "#8e6e46", 8)
    return b


def gate(x, y, s=1.0):
    b = rect(-78, -170, 18, 170, "#5a422c") + rect(60, -170, 18, 170, "#5a422c")
    b += "".join(rect(a, -128, 14, 122, "#8a6a46") for a in range(-56, 52, 22)) + rect(-60, -104, 120, 9, "#6a5034") + rect(-60, -42, 120, 9, "#6a5034")
    return g(b, x, y, s)


def girl(x, y, s=1.0, flip=1, arm="down"):
    """The girl in the little white cape."""
    b = woman(0, 0, 1.0, 1, "#8a6a9c", None, None, "#6a4226", arm)
    b += path("M-30 -224 C-12 -240 18 -240 32 -222 L44 -168 C14 -156 -14 -156 -42 -170 Z", WHITE_D)
    return g(b, x, y, s, flip)


def anna(x, y, s=1.0, flip=1, arm="down", dress=WHITE_D, shawl="#c8b8c8"):
    b = woman(0, 0, 1.0, 1, dress, None, None, "#5a351e", arm)
    b += circ(-20, -262, 15, "#5a351e") + path("M-28 -220 C-12 -200 16 -198 32 -218 L38 -188 C10 -168 -14 -174 -34 -190 Z", shawl)
    return g(b, x, y, s, flip)


def poet(x, y, s=1.0, flip=1, arm="down", coat="#3c4a66", walk=False, hat=None):
    return man(x, y, s, flip, "poet", coat, "#2d2b30", "#1d1a1c", arm, hat, None, True, walk, shirt="#f4efe2")


def miller(x, y, s=1.0, flip=1, arm="down"):
    return man(x, y, s, flip, "miller", "#d8d0bc", "#5a5248", "#2e2420", arm, None, "#8a3a30", False)


def muzhik(x, y, s=1.0, flip=1, coat="#6a5a44", arm="down", hat="cap", who="peasant"):
    return man(x, y, s, flip, who, coat, "#3e3a36", "#2e2420", arm, hat, "#8a3a30", False)


def fireflies(seed, x0, x1, y0, y1, n=45):
    r = R(seed)
    out = ""
    for _ in range(n):
        a, c = r.uniform(x0, x1), r.uniform(y0, y1)
        out += glow(a, c, 16, "#d8f08a", .8) + circ(a, c, 2.6, "#f4ffc0")
    return out


def water(y, h, col="#4a6488", seed=9, n=50, shine="#e8eef0"):
    r = R(seed)
    out = rect(0, y, W, h, col)
    for _ in range(n):
        a, c = r.uniform(0, W), r.uniform(y + 8, y + h - 6)
        out += line(a, c, a + r.uniform(30, 110), c, shine, 3, op(f"{r.uniform(.2, .55):.2f}"))
    return out



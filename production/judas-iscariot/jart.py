"""Drawing helpers for Judas Iscariot: robed figures, skies, the red city on its hill, stone, fire, rooms. Flat-colour style after the helpers in artlib.py."""
import math
from artlib import *

RED = "#b4501e"          # Judas's hair
STONE = ["#8d7f6f", "#7a6d5f", "#a39482", "#6d6256"]


def robe(x, y, s=1.0, flip=1, col="#c9b79a", mantle=None, hair="#3a2a1c", beard=None, style="long", arm=None, arm2=None, sit=False, wide=1.0, tall=1.0,
         hat=None, tilt=0, blind=False, bare=False, seat=None):
    """A person in a long robe, facing right, feet at (0,0). arm/arm2: [(dx, dy), (dx, dy)] elbow and hand from the shoulder; hat: 'cap', 'helm', 'turban'."""
    hip = -100 if sit else -140 * tall
    sh = hip - 122 * tall
    ww = 38 * wide
    b = ""
    a2 = arm2 or [(-10, 64), (6, 118)]
    pts = lambda a: f"M0 {sh+16:.0f} L{a[0][0]} {sh+a[0][1]:.0f} L{a[1][0]} {sh+a[1][1]:.0f}"
    sleeve = SKIN2 if bare else col
    b += limb(pts(a2), sleeve, 22) + hand(a2[1][0], sh + a2[1][1])
    if sit:
        if seat:
            b += rect(-70, -62, 150, 62, seat, 6)
        b += path(f"M{-ww:.0f} {sh+8:.0f} C{-ww*1.3:.0f} {hip} {-ww*1.7:.0f} {hip+30:.0f} {-ww*1.4:.0f} -6 L{ww*3.1:.0f} -6 C{ww*3.0:.0f} {hip+30:.0f} {ww*1.5:.0f} {hip-20:.0f} {ww:.0f} {sh+8:.0f} Z", col)
        b += ell(ww * 2.9, -8, 24, 9, "#2a1c14")
    else:
        b += path(f"M{-ww:.0f} {sh+8:.0f} C{-ww*1.2:.0f} {hip} {-ww*1.7:.0f} -40 {-ww*1.8:.0f} 0 L{ww*1.9:.0f} 0 C{ww*1.7:.0f} -40 {ww*1.2:.0f} {hip} {ww:.0f} {sh+8:.0f} Z", col)
        b += ell(-8, -3, 24, 8, "#2a1c14") + ell(30, -3, 24, 8, "#2a1c14")
    b += path(f"M{-ww:.0f} {sh+8:.0f} C{-ww*.4:.0f} {sh-14:.0f} {ww*.4:.0f} {sh-14:.0f} {ww:.0f} {sh+8:.0f} L{ww*.9:.0f} {sh+40:.0f} L{-ww*.9:.0f} {sh+40:.0f} Z", col)
    if mantle:
        b += path(f"M{-ww*1.1:.0f} {sh+4:.0f} C{-ww*.3:.0f} {sh-16:.0f} {ww*.5:.0f} {sh-12:.0f} {ww*1.1:.0f} {sh+6:.0f} L{ww*.5:.0f} {hip+30:.0f} L{-ww*1.6:.0f} {hip+80:.0f} Z", mantle, e=op(.92))
        b += path(f"M{-ww*1.6:.0f} {hip+80:.0f} L{ww*.5:.0f} {hip+30:.0f}", "none", "#00000030", 6)
    b += path(f"M-6 {sh+4:.0f} L12 {sh+4:.0f} L8 {sh+34:.0f} Z", "#00000028")
    b += head(6, sh - 40, hair, style if style in ("short", "long", "bald") else "short", beard, None, tilt)
    if blind:
        b += circ(19, sh - 45, 7.5, "#ece8dc") + circ(19, sh - 45, 3, "#b9b4a8") + path(f"M-14 {sh-52:.0f} L26 {sh-60:.0f}", "none", "#00000040", 2)
    if hat == "cap":
        b += path(f"M-22 {sh-58:.0f} C-22 {sh-92:.0f} 32 {sh-92:.0f} 32 {sh-58:.0f} Z", "#2a2a44") + rect(-24, sh - 62, 58, 8, GOLD)
    elif hat == "helm":
        b += path(f"M-24 {sh-52:.0f} C-26 {sh-100:.0f} 34 {sh-100:.0f} 30 {sh-50:.0f} L34 {sh-34:.0f} L-14 {sh-34:.0f} Z", "#b7873f") + path(f"M-2 {sh-90:.0f} C6 {sh-122:.0f} 20 {sh-114:.0f} 18 {sh-88:.0f} Z", "#9a2a22")
    elif hat == "turban":
        b += ell(4, sh - 62, 32, 18, "#e9e2d0") + ell(4, sh - 58, 30, 12, "#d8d0bc")
    a = arm or [(16, 64), (34, 112)]
    b += limb(pts(a), sleeve, 23) + hand(a[1][0], sh + a[1][1])
    return g(b, x, y, s, flip)


# ---- the people (the same everywhere)
def jesus(x, y, s=1.0, flip=1, **k):
    k.setdefault("col", "#ece4d2"); k.setdefault("mantle", "#6b4a3a")
    return robe(x, y, s, flip, hair="#4a2f20", beard=("#4a2f20", 36), style="long", tall=1.04, wide=.9, **k)


def judas(x, y, s=1.0, flip=1, **k):
    k.setdefault("col", "#8c7448"); k.setdefault("blind", True); hr = k.pop("hair", RED)
    return robe(x, y, s, flip, hair=hr, beard=(hr, 22), style="short", tall=1.0, wide=.8, **k)


def peter(x, y, s=1.0, flip=1, **k):
    k.setdefault("col", "#a0794c")
    return robe(x, y, s, flip, hair="#2a2420", beard=("#2a2420", 44), style="short", wide=1.38, tall=1.0, bare=True, **k)


def john(x, y, s=1.0, flip=1, **k):
    k.setdefault("col", "#c4ccd4")
    return robe(x, y, s, flip, hair="#8a5a30", style="long", tall=1.02, wide=.8, **k)


def thomas(x, y, s=1.0, flip=1, **k):
    k.setdefault("col", "#7c8288")
    return robe(x, y, s, flip, hair="#7e7a70", beard=("#7e7a70", 30), style="short", tall=1.08, wide=.85, **k)


def matthew(x, y, s=1.0, flip=1, **k):
    k.setdefault("col", "#5f6e48")
    return robe(x, y, s, flip, hair="#4a3a28", beard=("#4a3a28", 28), style="bald", wide=1.3, tall=.95, **k)


def apostle(x, y, s=1.0, flip=1, col="#9a8a6a", hair="#3a2a1c", **k):
    return robe(x, y, s, flip, col=col, hair=hair, beard=(hair, 26), style="short", **k)


def mary(x, y, s=1.0, flip=1, **k):
    k.setdefault("dress", "#8a3a4a")
    return woman(x, y, s, flip, hair="#d8a040", style="long", **k)


def annas(x, y, s=1.0, flip=1, **k):
    k.setdefault("col", "#e6e0d0"); k.setdefault("mantle", "#2c3c64")
    return robe(x, y, s, flip, hair="#d8d8d0", beard=("#d8d8d0", 40), style="bald", hat="cap", wide=.8, **k)


def caiaphas(x, y, s=1.0, flip=1, **k):
    k.setdefault("col", "#5a2a5a"); k.setdefault("mantle", "#c8a850")
    return robe(x, y, s, flip, hair="#2a2020", beard=("#2a2020", 34), style="short", hat="cap", wide=1.1, **k)


def pilate(x, y, s=1.0, flip=1, **k):
    k.setdefault("col", "#f0ece0"); k.setdefault("mantle", "#8a1c26")
    return robe(x, y, s, flip, hair="#3a2a20", style="short", tall=1.04, **k)


def soldier(x, y, s=1.0, flip=1, **k):
    k.setdefault("col", "#9a2a22")
    return robe(x, y, s, flip, hair="#2a2018", style="short", hat="helm", wide=.95, bare=True, **k)


# ---- skies and places
def sky(top, mid, bot=None):
    return vgrad(0, 0, W, H, top, mid, bot) if bot else vgrad(0, 0, W, H, top, mid)


def sun(x, y, r=60, col="#ffb85a"):
    return glow(x, y, r * 3.4, col, .55) + circ(x, y, r, col)


def moon(x, y, r=46):
    return glow(x, y, r * 4, "#dfe8ff", .32) + circ(x, y, r, "#f3f0e0")


def stars(seed, n, ymax=420):
    r = R(seed)
    return "".join(circ(r.uniform(0, W), r.uniform(0, ymax), r.uniform(1.4, 3.2), "#f4ecd8", op(f"{r.uniform(.4, .95):.2f}")) for _ in range(n))


def jerusalem(x, y, s=1.0, col="#7a3c30", lit=None):
    """The red city on its red hill: walls, flat roofs, a tower, a dome."""
    r = R(11)
    b = rect(-420, -60, 840, 60, col) + rect(-420, -64, 840, 8, "#00000022")
    xx = -400
    while xx < 380:
        w, h = r.uniform(46, 94), r.uniform(46, 130)
        b += rect(xx, -60 - h, w, h, col, 0, op(f".{r.randint(86, 99)}")) + rect(xx + 6, -60 - h - 7, w - 12, 8, col)
        if lit and r.random() < .35:
            b += rect(xx + w * .3, -60 - h * .6, 10, 16, lit)
        xx += w + r.uniform(-6, 8)
    b += rect(-60, -300, 70, 240, col) + "".join(rect(-60 + k * 18, -312, 12, 14, col) for k in range(4))
    b += path("M150 -150 C150 -230 290 -230 290 -150 Z", "#90503e") + rect(216, -250, 6, 22, "#90503e")
    return g(b, x, y, s)


def hills_far(y, cols=("#6a4a46", "#7e5a4c")):
    return hill(y, cols[0], 3, 30) + hill(y + 60, cols[1], 8, 24)


def rock(x, y, w, h, col="#8d7f6f", seed=1):
    r = R(seed)
    p = [(x, y), (x + w * .1, y - h * r.uniform(.5, .8)), (x + w * .35, y - h), (x + w * .7, y - h * r.uniform(.8, 1)), (x + w * .95, y - h * .4), (x + w, y)]
    return path("M" + " L".join(f"{a:.0f} {c:.0f}" for a, c in p) + " Z", col) + path(f"M{x+w*.35:.0f} {y-h:.0f} L{x+w*.45:.0f} {y-h*.2:.0f} L{x+w*.7:.0f} {y-h*.8:.0f}", "none", "#00000028", 3)


def boulders(seed, n, y0, y1, smin=40, smax=120, cols=STONE):
    r = R(seed)
    return "".join(rock(r.uniform(0, W), r.uniform(y0, y1), r.uniform(smin, smax), r.uniform(smin * .6, smax * .7), r.choice(cols), r.randint(1, 99)) for _ in range(n))


def pebbles(seed, n, y0, y1, col="#a99a86"):
    r = R(seed)
    return "".join(ell(r.uniform(0, W), r.uniform(y0, y1), r.uniform(5, 16), r.uniform(3, 7), col, op(.7)) for _ in range(n))


def olive(x, base, h, seed=2):
    r = R(seed)
    b = path(f"M{x-18} {base} C{x-30} {base-h*.3:.0f} {x+10} {base-h*.4:.0f} {x-8} {base-h*.6:.0f} C{x-20} {base-h*.75:.0f} {x+16} {base-h*.7:.0f} {x+20} {base-h*.62:.0f} L{x+8} {base-h*.6:.0f} C{x+20} {base-h*.4:.0f} {x+30} {base-h*.2:.0f} {x+22} {base} Z", "#3a2c22")
    for _ in range(22):
        b += ell(x + r.uniform(-.3, .3) * h, base - h * .74 + r.uniform(-.2, .2) * h, r.uniform(.08, .15) * h, r.uniform(.05, .09) * h, r.choice(("#6c7a58", "#7a8864", "#5a6848")), op(.95))
    return b


def hut(x, y, s=1.0, wall_="#c9b08a", dark="#2a1c14", lit=False, roof="#b89a74"):
    b = rect(-150, -150, 300, 150, wall_) + rect(-160, -164, 320, 18, roof) + path("M-40 0 L-40 -78 C-40 -112 40 -112 40 -78 L40 0 Z", "#ffc873" if lit else dark)
    b += rect(70, -118, 40, 40, dark) + line(-150, -150, -150, 0, "#00000022", 6)
    return g(b, x, y, s)


def flame(x, y, s=1.0):
    return glow(x, y - 30 * s, 140 * s, "#ffb040", .55) + g(path("M0 0 C-26 -20 -22 -56 -2 -96 C8 -64 30 -50 26 -20 C22 -4 10 2 0 0 Z", "#ff9a2a") + path("M0 0 C-12 -12 -10 -32 0 -50 C6 -34 16 -26 12 -12 Z", "#ffe27a"), x, y, s)


def fire(x, y, s=1.0):
    return ell(x, y + 4, 62 * s, 14 * s, "#00000050") + line(x - 50 * s, y, x + 40 * s, y - 14 * s, "#4a2c18", 14 * s) + line(x + 50 * s, y, x - 40 * s, y - 14 * s, "#5a3820", 14 * s) + flame(x, y - 6, s)


def torch(x, y, s=1.0):
    return line(x, y, x - 10 * s, y + 130 * s, "#4a2c18", 9 * s) + flame(x, y + 6 * s, .9 * s)


def lampx(x, y, s=1.0):
    """A small hanging oil lamp; y is where it hangs."""
    return line(x, y - 90 * s, x, y, "#3a2a1c", 3) + glow(x, y + 14 * s, 150 * s, "#ffc873", .55) + g(path("M-20 0 C-20 18 20 18 20 0 Z", "#b58a42") + path("M20 4 L34 0", "none", "#b58a42", 4) + path("M0 0 C-6 -8 -4 -18 0 -22 C6 -16 6 -8 0 0 Z", "#ffe27a"), x, y, s)


def interior(wall_="#6a5440", floor="#3a2a20", fy=640, arch=True, sky_=("#141a3a", "#2a3a6a"), night=True):
    b = rect(0, 0, W, H, wall_) + rect(0, fy, W, H - fy, floor) + rect(0, fy - 8, W, 10, "#00000030")
    if arch:
        b += path("M1180 640 L1180 300 C1180 150 1420 150 1420 300 L1420 640 Z", "#0e1224") + vgrad(1190, 200, 220, 440, *sky_) + path("M1180 300 C1180 150 1420 150 1420 300", "none", "#00000050", 14)
        if night:
            b += moon(1330, 300, 28) + stars(5, 8, 400)
    return b


def table_low(x, y, w=420, col="#5a3c28"):
    return rect(x - w / 2, y, w, 22, col, 4) + rect(x - w / 2 + 20, y + 22, 18, 120, col) + rect(x + w / 2 - 38, y + 22, 18, 120, col)


def cross(x, y, h=300, col="#1c1218"):
    return rect(x - 9, y - h, 18, h, col) + rect(x - h * .28, y - h * .78, h * .56, 16, col)


def coin(x, y, r=14, col="#e0b64a"):
    return circ(x, y, r, col) + circ(x, y, r * .65, "none", f'stroke="#8a6a20" stroke-width="2"') + ell(x - r * .3, y - r * .3, r * .25, r * .15, "#fff3b0", op(.8))


def coins(x, y, n, seed=4, spread=60):
    r = R(seed)
    return "".join(coin(x + r.uniform(-spread, spread), y + r.uniform(-spread * .4, spread * .4), 13) for _ in range(n))


def chest(x, y, s=1.0):
    b = rect(-60, -70, 120, 70, "#6a4426", 6) + path("M-60 -70 C-60 -104 60 -104 60 -70 Z", "#7a5030") + rect(-64, -50, 128, 10, "#3a2a1c") + rect(-8, -62, 16, 22, GOLD, 3)
    return g(b, x, y, s)


def sword(x, y, ang=-30, ln=130, s=1.0):
    return f'<g transform="translate({x} {y}) rotate({ang}) scale({s})">' + rect(-4, -ln, 8, ln, "#c8ccd4") + rect(-18, -12, 36, 8, "#7a5a2a") + rect(-4, 0, 8, 26, "#4a2c18") + "</g>"


def mist(y, h=110, col="#ffffff", o=.12):
    return rect(0, y, W, h, col, 0, op(o))


def shade(o=.35, col="#08040a"):
    return rect(0, 0, W, H, col, 0, op(o))


def road(y0, y1, col="#a89478"):
    return path(f"M-50 {y1} L{W+50} {y1} L{W*.62:.0f} {y0} L{W*.38:.0f} {y0} Z", col)


def bird(x, y, s=1.0, col="#2a2018"):
    return path(f"M{x-14*s:.0f} {y} Q{x-6*s:.0f} {y-10*s:.0f} {x} {y} Q{x+6*s:.0f} {y-10*s:.0f} {x+14*s:.0f} {y}", "none", col, 3)


def dust(seed, n, y0, y1, col="#d8c8a8", o=.35):
    r = R(seed)
    return "".join(circ(r.uniform(0, W), r.uniform(y0, y1), r.uniform(2, 6), col, op(f"{r.uniform(.1, o):.2f}")) for _ in range(n))


def octopus(x, y, s=1.0, col="#b8606a"):
    b = ell(0, -60, 54, 64, col) + circ(-18, -62, 14, "#f3eee0") + circ(-14, -62, 6, INK) + circ(18, -62, 14, "#f3eee0") + circ(22, -62, 6, INK)
    for k in range(8):
        a = -70 + k * 20
        b += path(f"M{a*.7:.0f} -14 C{a*1.4:.0f} 20 {a*.4:.0f} 44 {a*1.3:.0f} 70 C{a*1.8:.0f} 86 {a*1.2:.0f} 96 {a*1.6:.0f} 104", "none", col, 15)
    return g(b, x, y, s)


def donkey(x, y, s=1.0, flip=1, col="#8a7a6a"):
    b = ""
    for a in (-70, -46, 46, 70):
        b += path(f"M{a} -96 L{a+4} -46 L{a} 0", "none", col, 15) + ell(a, -3, 12, 6, INK)
    b += path("M-86 -128 C-80 -170 -20 -168 30 -160 C60 -160 72 -176 86 -206 L96 -246 L112 -240 L110 -204 L150 -170 L140 -146 L100 -160 C92 -130 70 -108 40 -102 C-20 -88 -80 -92 -86 -128 Z", col)
    b += path("M104 -204 L112 -266 L126 -262 L122 -204 Z", col) + path("M-84 -130 C-110 -120 -108 -84 -118 -60", "none", "#4a3e32", 9) + circ(126, -180, 3.5, INK)
    return g(b, x, y, s, flip)


def goat(x, y, s=1.0, flip=1, col="#f1ede2"):
    b = ""
    for a in (-30, -14, 22, 36):
        b += path(f"M{a} -34 L{a} 0", "none", col, 8)
    b += ell(0, -44, 40, 20, col) + ell(42, -66, 14, 12, col) + path("M50 -78 L58 -96 L62 -76 Z", col) + circ(48, -68, 2.4, INK) + path("M-40 -50 L-52 -62", "none", col, 6)
    return g(b, x, y, s, flip)


def scorpion(x, y, s=1.0, col="#6a4a2a"):
    b = ell(0, -8, 22, 10, col) + path("M-20 -8 C-44 -10 -50 -36 -34 -46 C-26 -50 -20 -44 -26 -38", "none", col, 6) + circ(-28, -42, 5, col)
    for k in (-10, 0, 10):
        b += path(f"M{k} -2 L{k-8} 8", "none", col, 3) + path(f"M{k} -2 L{k+8} 8", "none", col, 3)
    b += path("M20 -10 C34 -14 36 -2 30 -2", "none", col, 5)
    return g(b, x, y, s)


def bread(x, y, s=1.0):
    return g(ell(0, -12, 34, 14, "#c89a58") + path("M-18 -16 L-6 -22 M4 -22 L16 -14", "none", "#8a5a28", 3), x, y, s)


def cup_(x, y, s=1.0):
    return g(path("M-14 -34 L14 -34 L10 0 L-10 0 Z", "#8a8f98") + ell(0, -34, 14, 4, "#5a5e66"), x, y, s)


def palm(x, base, h):
    b = path(f"M{x-6} {base} C{x-14} {base-h*.5:.0f} {x+8} {base-h*.8:.0f} {x} {base-h:.0f} L{x+10} {base-h:.0f} C{x+16} {base-h*.8:.0f} {x-4} {base-h*.5:.0f} {x+8} {base} Z", "#6a4a2a")
    for a in range(-80, 100, 32):
        b += path(f"M{x+4} {base-h:.0f} C{x+4+a*1.2:.0f} {base-h-60:.0f} {x+4+a*2.2:.0f} {base-h-20:.0f} {x+4+a*2.6:.0f} {base-h+50:.0f}", "none", "#4a7a3a", 9)
    return b

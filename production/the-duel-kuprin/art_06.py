"""Illustrations of The Duel, chapters XIV-XV (module art_06): the picnic in the oak grove, the regimental review."""
from cast import *
import random, math

# ------------------------------------------------------------------ shared pieces
PAL = {  # trunk, leaves(3), sky(3), grass(2), tint overlay
    "gold": ("#4a3626", ("#6a8a3e", "#7a9a46", "#587a34"), ("#9fc0d8", "#e8dca8", "#f6cf88"), ("#7f9a48", "#5a7a38")),
    "eve": ("#3e2f2a", ("#4a6240", "#586c46", "#3c5238"), ("#7a8cc0", "#d8a890", "#f0b878"), ("#5f7a46", "#3e5a3a")),
    "dusk": ("#2a2428", ("#2c3c3e", "#364a48", "#243234"), ("#3a3c78", "#8a5a84", "#d88a68"), ("#3e5a3e", "#26402e")),
    "night": ("#10141a", ("#121c22", "#18242a", "#0e161c"), ("#0c1030", "#1c2250", "#3a2a58"), ("#1c2c2a", "#101c1e")),
}


def oak(x, base, h, seed=1, pal="gold", crown=True):
    tr, lv, _, _ = PAL[pal]
    r = R(seed)
    w = h * .085
    b = path(f"M{x-w*1.5:.0f} {base} C{x-w*.9:.0f} {base-h*.15:.0f} {x-w*.7:.0f} {base-h*.4:.0f} {x-w*.55:.0f} {base-h*.6:.0f} L{x+w*.55:.0f} {base-h*.6:.0f} C{x+w*.8:.0f} {base-h*.4:.0f} {x+w*.9:.0f} {base-h*.15:.0f} {x+w*1.6:.0f} {base} Z", tr)
    for sgn in (-1, 1):
        b += path(f"M{x+sgn*w*.3:.0f} {base-h*.5:.0f} C{x+sgn*h*.14:.0f} {base-h*.6:.0f} {x+sgn*h*.2:.0f} {base-h*.7:.0f} {x+sgn*h*.3:.0f} {base-h*.82:.0f}", "none", tr, w * .7)
    b += path(f"M{x:.0f} {base-h*.5:.0f} L{x+r.uniform(-20,20):.0f} {base-h*.85:.0f}", "none", tr, w * .8)
    if crown:
        cy = base - h * .8
        for _ in range(22):
            b += ell(x + r.uniform(-.34, .34) * h, cy + r.uniform(-.17, .12) * h, r.uniform(.1, .19) * h, r.uniform(.07, .12) * h, r.choice(lv))
    return b


def trunk(x, base, top, w, pal="night", seed=1):
    """A bare column of a trunk running off the top of the picture, gnarled."""
    tr = PAL[pal][0]
    r = R(seed)
    d = f"M{x-w*1.4:.0f} {base} C{x-w:.0f} {base-100} {x-w*.7+r.uniform(-8,8):.0f} {base*.5:.0f} {x-w*.6:.0f} {top} L{x+w*.6:.0f} {top} C{x+w*.8+r.uniform(-8,8):.0f} {base*.5:.0f} {x+w:.0f} {base-100} {x+w*1.5:.0f} {base} Z"
    b = path(d, tr)
    for k in range(2):
        yy = r.uniform(top + 80, base * .6)
        sg = r.choice((-1, 1))
        b += path(f"M{x:.0f} {yy:.0f} Q{x+sg*60:.0f} {yy-20:.0f} {x+sg*110:.0f} {yy-90:.0f}", "none", tr, w * .5)
    return b


def canopy(pal, seed, y=40, n=34, depth=150, gaps=()):
    """Overhanging crowns across the top of the picture; gaps = x-ranges left open."""
    lv = PAL[pal][1]
    r = R(seed)
    b = ""
    for _ in range(n):
        x = r.uniform(-60, W + 60)
        if any(a < x < c for a, c in gaps):
            continue
        b += ell(x, y + r.uniform(-50, depth), r.uniform(90, 190), r.uniform(50, 100), r.choice(lv))
    return b


def sky_pal(pal, h=520):
    s = PAL[pal][2]
    return vgrad(0, 0, W, h, *s)


def meadow(y0, pal, seed=2, flowers=False):
    c0, c1 = PAL[pal][3]
    r = R(seed)
    b = vgrad(0, y0, W, H - y0, c0, c1)
    for _ in range(40):
        b += ell(r.uniform(0, W), r.uniform(y0 + 10, H), r.uniform(40, 150), r.uniform(4, 10), r.choice(["#00000018", "#ffffff10"]))
    b += tufts(seed, y0 + 20, H - 20, 30, "#4a6a30" if pal in ("gold", "eve") else "#16241e")
    if flowers:
        for _ in range(30):
            b += circ(r.uniform(0, W), r.uniform(y0 + 30, H - 30), r.uniform(2, 4), r.choice(["#f4efe0", "#f0d060"]), op(.7))
    return b


def river(y, pal="gold", x0=0, x1=W):
    c = {"gold": ("#a8d0e0", "#f6ecc0"), "eve": ("#7a98b8", "#e8b890"), "dusk": ("#3a4a78", "#9a6a84"), "night": ("#101838", "#2a2a58")}[pal]
    return path(f"M{x0} {y} C{x0+400} {y-24} {x0+900} {y+20} {x1} {y-10} L{x1} {y+34} C{x0+900} {y+56} {x0+400} {y+10} {x0} {y+40} Z", c[0]) + \
        path(f"M{x0+60} {y+18} C{x0+400} {y+2} {x0+900} {y+34} {x1-60} {y+14}", "none", c[1], 5, op(.7))


def far_oaks(y, pal, seed=3, n=8, h=(150, 230), x0=0, x1=W):
    r = R(seed)
    xs = sorted(r.uniform(x0, x1) for _ in range(n))
    return "".join(oak(x, y + r.uniform(-8, 8), r.uniform(*h), seed + i, pal) for i, x in enumerate(xs))


def tint(col, o):
    return rect(0, 0, W, H, col, 0, op(o))


def sit(fn, x, y, s=1.0, flip=1, hat=False, off=76, **k):
    """A figure sitting on the ground: legs cut off at the ground line (x, y)."""
    i = artlib._id()
    ys = y + off * s
    women = fn in (shurochka, lady, raisa)
    inner = fn(x, ys, s, flip, sit=True, **({} if women else {"hat": False}), **k)
    if hat:
        inner += cap(x, ys + 40 * s, s, flip)
    clip = f'<defs><clipPath id="{i}"><rect x="-200" y="-200" width="2000" height="{y+200:.0f}"/></clipPath></defs>'
    return clip + f'<g clip-path="url(#{i})">{inner}</g>'


def lie(inner, x, y, ang):
    return f'<g transform="translate({x:.0f} {y:.0f}) rotate({ang})">{inner}</g>'


def flame(x, y, s=1.0, tall=1.0):
    b = glow(x, y - 90 * s, 330 * s, "#ff8a3a", .55)
    b += path("M-46 0 C-60 -50 -30 -90 -20 -140 C0 -110 6 -90 10 -60 C26 -90 40 -110 36 -150 C70 -110 62 -50 46 0 Z".replace("-140", str(int(-140 * tall))).replace("-150", str(int(-150 * tall))), "#e8501e")
    b += path("M-28 0 C-34 -34 -14 -64 -6 -96 C8 -70 16 -50 20 -22 C26 -44 32 -52 30 -70 C44 -50 40 -20 30 0 Z", "#ffb030")
    b += path("M-12 0 C-14 -20 -4 -36 2 -54 C10 -34 14 -20 12 0 Z", "#ffe890")
    return g(b, x, y, s)


def logs(x, y, s=1.0):
    return g(line(-50, 0, 50, -8, "#2a1a14", 16) + line(-40, -10, 44, 4, "#3a2418", 14) + ell(0, 6, 70, 8, "#00000040"), x, y, s)


def cloth(x, y, rx, ry, col="#efe9da", shade="#c8c0ae"):
    return ell(x, y + 12, rx + 8, ry, "#00000030") + ell(x, y, rx, ry, shade) + ell(x, y - 5, rx - 10, ry - 8, col)


def bottle(x, y, s=1.0, col="#2c4a30", lab="#e8e0c8"):
    return g(path("M-9 0 L-9 -46 C-9 -58 -4 -60 -4 -76 L-4 -90 L4 -90 L4 -76 C4 -60 9 -58 9 -46 L9 0 Z", col) + rect(-9, -40, 18, 18, lab) + rect(-4, -94, 8, 6, "#c0a050"), x, y, s)


def glass(x, y, s=1.0, wine="#f0e090"):
    return g(path("M-10 -34 L10 -34 L6 -12 L-6 -12 Z", "#ffffff50") + path("M-8 -30 L8 -30 L5 -16 L-5 -16 Z", wine, e=op(.8)) + line(0, -12, 0, -2, "#ffffff90", 2) + ell(0, -1, 8, 2.5, "#ffffff70"), x, y, s)


def hamper(x, y, s=1.0, col="#a8804a"):
    return g(rect(-50, -50, 100, 50, col, 6) + path("M-50 -50 Q0 -90 50 -50", "none", "#8a6030", 8) + rect(-46, -34, 92, 6, "#c8a068", 0, op(.7)) + rect(-30, -50, 60, 10, "#f2eede"), x, y, s)


def platter(x, y, s=1.0, food="#b8602c"):
    return plate(x, y, food, s)


def picnic_items(items, pal_glow=None):
    out = ""
    for it in items:
        k = it[0]
        if k == "b":
            out += bottle(it[1], it[2], it[3] if len(it) > 3 else .8, it[4] if len(it) > 4 else "#2c4a30")
        elif k == "g":
            out += glass(it[1], it[2], it[3] if len(it) > 3 else 1.0)
        elif k == "h":
            out += hamper(it[1], it[2], it[3] if len(it) > 3 else .8)
        elif k == "p":
            out += platter(it[1], it[2], it[3] if len(it) > 3 else .5, it[4] if len(it) > 4 else "#b8602c")
        elif k == "s":
            out += samovar(it[1], it[2], it[3] if len(it) > 3 else .5)
        elif k == "c":
            out += candle(it[1], it[2], it[3] if len(it) > 3 else .5)
    return out


def lamp_glass(x, y, s=1.0):
    """A candle in a glass shade standing on the cloth."""
    return glow(x, y - 40 * s, 110 * s, "#ffd27a", .55) + g(path("M-14 0 L-12 -46 Q0 -64 12 -46 L14 0 Z", "#ffffff40") + rect(-4, -34, 8, 34, "#f4efe2") + path("M0 -50 C8 -40 5 -36 0 -35 C-5 -36 -6 -42 0 -50 Z", "#ffd04a"), x, y, s)


def red_flowers(x, y, s=1.0):
    """Small red flowers on a white dress, near the chest (x, y = figure feet)."""
    r = R(int(x))
    return "".join(circ(x + r.uniform(-14, 22) * s, y - r.uniform(150, 200) * s, 3.4 * s, "#c8283a") for _ in range(8))


# ------------------------------------------------------------------ chapter XIV: the clearing
def clearing(pal="gold", seed=3, hy=470, trunks=True):
    b = sky_pal(pal, 520)
    if pal == "gold":
        b += glow(1250, 250, 520, "#fff0b0", .6)
    elif pal == "eve":
        b += glow(1300, 300, 560, "#ffc080", .55)
    b += hill(hy - 30, PAL[pal][1][2], seed, 20)
    b += far_oaks(hy - 8, pal, seed + 1, 9, (130, 210))
    b += river(hy + 8, pal, 0, 1000)
    b += meadow(hy + 30, pal, seed, flowers=(pal in ("gold", "eve")))
    b += far_oaks(hy + 40, pal, seed + 5, 3, (240, 300), 0, 260)
    return b


def p14a():
    b = clearing("gold", 3)
    b += oak(120, 560, 520, 11, "gold") + oak(1500, 580, 560, 12, "gold")
    b += canopy("gold", 5, 20, 22, 70, gaps=((450, 1150),))
    b += cloth(800, 770, 560, 100)
    b += cloth(1100, 640, 260, 36, "#e8e0cc") + cloth(430, 640, 240, 34, "#e8e0cc")
    b += picnic_items([("s", 380, 646, .5), ("s", 1180, 644, .5), ("h", 470, 650, .5), ("h", 1060, 650, .5), ("b", 520, 640, .5), ("b", 1010, 640, .5), ("p", 1130, 646, .4)])
    b += picnic_items([("b", 560, 760, .8), ("p", 690, 770, .55), ("b", 880, 770, .8, "#e8d890"), ("g", 960, 780, 1.1), ("p", 1040, 780, .5, "#8a3a2a"), ("h", 330, 790, .8), ("g", 610, 786, 1.0)])
    for x, y, s, fl in ((300, 585, .46, 1), (1320, 580, .46, -1), (680, 600, .4, 1)):
        b += soldier(x, y, s, fl, summer=True)
    # sitters, back to front
    b += sit(lady, 360, 724, .74, 1, dress="#c8a0a8", hair="#3a2a20")
    b += sit(officer, 470, 722, .74, 1, hat=True, hair="#3a2a1c", moust="#3a2a1c", arm=[(20, 60), (40, 100)])
    b += sit(lady, 1260, 724, .74, -1, dress="#8aa8c0", hair="#6a4a30")
    b += sit(officer, 1360, 730, .74, -1, hat=True, hair="#7a5a3a", moust="#7a5a3a")
    b += officer(1130, 700, .8, -1, hair="#8a6a3a", style="cook", hat=False, apron=True, arm=[(-30, 40), (-60, 20)], arm2=[(-14, 62), (-6, 110)])
    b += sit(officer, 660, 790, .82, 1, hat=True, hair="#14100e", moust="#14100e", coat=GREEN, tall=1.04)   # Talman, dark
    b += sit(romashov, 930, 792, .82, -1, hat=True)
    b += sit(shurochka, 800, 800, .84, 1, dress="#f4f0ea") + red_flowers(800, 800 - 10, .8) if False else ""
    b += sit(shurochka, 800, 800, .84, 1, dress="#f4f0ea")
    b += red_flowers(806, 745, .84)
    b += tint("#ffd890", .07)
    return svg(b)


def p14b():
    b = clearing("gold", 7)
    b += oak(100, 560, 540, 13, "gold") + oak(1520, 570, 560, 14, "gold") + oak(1000, 520, 420, 15, "gold")
    b += canopy("gold", 9, 10, 24, 60, gaps=((500, 1000),))
    b += glow(800, 700, 700, "#ffd070", .25)
    b += cloth(800, 760, 640, 120)
    b += picnic_items([("s", 1080, 700, .6), ("h", 1180, 730, .7), ("b", 500, 740, .85), ("b", 560, 750, .85, "#e8d890"), ("p", 640, 770, .6), ("p", 980, 786, .6, "#8a3a2a"), ("g", 700, 790, 1.2), ("g", 900, 800, 1.2), ("b", 1110, 770, .85)])
    # Osadchy kneeling at the head of the table, glass raised
    b += g(osadchy(0, 0, 1, 1, hat=True, arm=[(24, -30), (30, -90)], arm2=[(-8, 62), (4, 112)]), 380, 790, .82) if False else ""
    b += g(rect(-40, -60, 90, 40, "#00000000"), 0, 0)
    ko = osadchy(0, 0, 1, 1, hat=True, arm=[(40, -20), (50, -92)], arm2=[(-8, 62), (4, 112)])
    b += sitk(ko, 450, 760, .86)
    b += sit(romashov, 1020, 790, .86, -1, hat=True, arm=[(-26, 60), (-50, 30)])
    b += sit(shurochka, 830, 800, .88, -1, dress="#f4f0ea", arm=[(-30, 50), (-70, 36)])
    b += red_flowers(836, 748, .88)
    b += sit(officer, 280, 780, .8, 1, hat=True, hair="#3a2a1c", moust="#3a2a1c")
    b += sit(lady, 1260, 760, .8, -1, dress="#a8b8c8", hair="#4a3224")
    b += sit(officer, 1400, 776, .8, -1, hat=True, hair="#7a5a3a", moust="#7a5a3a")
    b += glass(560, 560, 1.0) if False else ""
    b += tint("#ffc060", .09)
    return svg(b)


def sitk(inner, x, y, s):
    """A figure kneeling: the standing figure with its lower legs bent (we just lower it and cut at the ground)."""
    i = artlib._id()
    clip = f'<defs><clipPath id="{i}"><rect x="-200" y="-200" width="2000" height="{y+200:.0f}"/></clipPath></defs>'
    return clip + f'<g clip-path="url(#{i})">' + g(inner, x, y + 54 * s, s) + "</g>"


def dim(inner, k=.4, blue=.15):
    """Tint figures for dusk or night: multiply the colours down, a little towards blue."""
    i = artlib._id()
    return (f'<defs><filter id="{i}" color-interpolation-filters="sRGB"><feColorMatrix type="matrix" values="{k} 0 0 0 0  0 {k*1.02:.2f} 0 0 0  0 0 {k+blue:.2f} 0 .02  0 0 0 1 0"/></filter></defs>'
            f'<g filter="url(#{i})">{inner}</g>')


def p14d():
    b = clearing("eve", 21)
    b += oak(90, 570, 540, 31, "eve") + oak(1530, 580, 560, 32, "eve")
    b += canopy("eve", 25, 10, 24, 60, gaps=((500, 1100),))
    b += cloth(800, 790, 700, 110, "#e2dccc", "#b0a898")
    b += picnic_items([("b", 380, 760, .9), ("b", 440, 770, .9, "#e8d890"), ("p", 520, 790, .6), ("b", 1030, 770, .9), ("g", 600, 800, 1.2), ("h", 1220, 780, .8), ("g", 1090, 800, 1.2), ("b", 330, 790, .9, "#e8d890")])
    b += dim(sit(officer, 240, 790, .86, 1, hat=True, hair="#3a2a1c", moust="#3a2a1c", arm=[(24, 30), (40, 0)]) +
             sit(officer, 380, 810, .86, 1, hat=True, hair="#7a5a3a", moust="#7a5a3a", arm=[(30, 40), (50, 0)]) +
             sit(lady, 1100, 790, .86, -1, dress="#a8b0c8", hair="#4a3224") +
             sit(lady, 1250, 800, .86, -1, dress="#c8a0a8", hair="#6a4a30") +
             sit(officer, 1420, 800, .86, -1, hat=True, hair="#14100e", moust="#14100e"), .8, .08)
    b += dim(osadchy(790, 790, .98, 1, arm=[(24, 20), (34, -20)], arm2=[(-8, 62), (4, 112)]), .8, .06) + glass(870, 440, 1.2, "#f0e090") * 0
    b += dim(sit(lady, 640, 800, .86, 1, dress="#9ab0b8"), .8, .08) + dim(sit(officer, 940, 812, .86, -1, hat=True, hair="#a08a5a", moust="#a08a5a"), .8, .08)
    b += tint("#4a2a6a", .22) + tint("#ff9a60", .05)
    return svg(b)


def bonfire_clearing():
    b = vgrad(0, 0, W, 560, "#262a58", "#5a3a68", "#a05a58") + glow(1300, 460, 460, "#e08a58", .35)
    b += hill(440, "#1c2a2c", 41, 18) + far_oaks(470, "dusk", 43, 8, (140, 220))
    b += meadow(500, "dusk", 44)
    return b


def card_party(x, y, s=1.0):
    b = cloth(x, y, 300 * s, 60 * s, "#c8c0b0", "#8a8478")
    return b


def p14f():
    b = bonfire_clearing()
    b += oak(80, 580, 560, 51, "dusk") + oak(1540, 590, 580, 52, "dusk") + oak(380, 520, 420, 53, "dusk") + oak(1220, 520, 430, 54, "dusk")
    b += canopy("dusk", 55, 0, 26, 60, gaps=((560, 1040),))
    # fire light on the crowns
    b += glow(800, 120, 460, "#ff7a3a", .4) + glow(420, 200, 300, "#ff7a3a", .25) + glow(1200, 200, 300, "#ff7a3a", .25)
    b += glow(800, 640, 620, "#ff8a3a", .35)
    b += logs(800, 640, 1.2) + flame(800, 640, 1.5, 1.1)
    # jumping over the fire
    jump = romashov(0, 0, 1, 1, hat=False, arm=[(20, -30), (40, -70)], arm2=[(-30, -20), (-50, -60)])
    b += dim(g(jump, 0, 0, 1), .85, .0) * 0
    b += f'<g transform="translate(640 560) rotate(-35)">{dim(officer(0, 0, .6, 1, hair="#7a5a3a", hat=False, arm=[(20, -30), (40, -70)], arm2=[(-24, -20), (-40, -60)]), .85, .02)}</g>'
    b += dim(officer(430, 720, .76, 1, hair="#3a2a1c", moust="#3a2a1c", hat=False, arm=[(40, -10), (70, 20)]) +
             officer(530, 722, .76, -1, hair="#8a6a3a", hat=False, arm=[(40, -10), (60, 20)]), .85, .02)
    b += dim(officer(260, 790, .84, 1, hair="#14100e", moust="#14100e", tall=1.04, arm=[(30, 40), (60, 20)], arm2=[(-8, 62), (4, 112)]), .85, .02)
    b += glass(340, 620, 0.01) * 0
    # card players at the right by candle light
    b += cloth(1190, 790, 280, 52, "#cfc7b4", "#8a8478")
    b += lamp_glass(1130, 780, 1.0) + lamp_glass(1260, 784, .9)
    b += dim(sit(osadchy, 1050, 800, .8, 1, hat=True), .85, .02) + dim(sit(nikolaev, 1330, 800, .8, -1, hat=True), .85, .02) + dim(sit(officer, 1190, 830, .8, 1, hat=True, hair="#9a7a4a", moust="#9a7a4a"), .85, .02)
    b += dim(officer(1240, 590, .64, 1, hair="#5a3a28", moust="#5a3a28", arm=[(14, 50), (24, 90)]), .85, .02)
    b += lamp_glass(500, 800, .9) + lamp_glass(940, 830, .8)
    b += tint("#2a1a4a", .12)
    return svg(b)


def night_sky(top="#0a0e2c", bot="#2a2658", n=60, seed=5, h=620):
    return starsky(seed, n, h, top, bot)


def red_rim(x, base, w, h=620):
    """Faint red light of the far bonfire along one side of a trunk."""
    return path(f"M{x+w*.2:.0f} {base} C{x+w*.3:.0f} {base-200} {x+w*.5:.0f} {base-380} {x+w*.5:.0f} {base-h}", "none", "#e0502a", 5, op(.45))


def p14g():
    b = vgrad(0, 0, W, 620, "#1a1a48", "#6a4a78", "#c8805e") + glow(800, 330, 700, "#f0a070", .25)
    b += hill(430, "#141c24", 61, 20) + far_oaks(470, "night", 62, 10, (200, 300))
    b += vgrad(0, 470, W, H - 470, "#1a2a26", "#0c1614")
    # path winding down the grove
    b += path("M640 470 C700 540 520 600 560 680 C610 780 300 820 200 900 L1000 900 C900 800 880 700 820 620 C770 560 800 520 760 470 Z", "#4a4a44", e=op(.55))
    b += tufts(63, 480, 880, 26, "#0a1210")
    for x, w, sd in ((110, 52, 1), (420, 38, 2), (1100, 44, 3), (1420, 58, 4), (1000, 24, 5), (300, 22, 6)):
        b += trunk(x, 900 if w > 30 else 560, 0, w, "night", sd)
    b += canopy("night", 66, -10, 22, 90, gaps=((420, 1180),))
    b += dim(romashov(900, 700, .72, -1, arm=[(10, 60), (20, 100)]), .38, .2)
    b += glow(560, 640, 220, "#ffffff", .18)
    b += dim(shurochka(600, 760, .8, 1, dress="#f6f2ea", arm=[(-20, 40), (-30, 70)], arm2=[(30, 50), (50, 60)]), .75, .15)
    b += tint("#0a0a30", .14)
    return svg(b)


def hillside(sky_h=380):
    b = vgrad(0, 0, W, 520, "#0a0e34", "#1c1c58", "#3a2a60")
    b += path("M0 392 C400 380 900 350 1600 330 L1600 350 C900 372 400 404 0 420 Z", "#7a3a7a", e=op(.9))
    b += glow(1100, 345, 380, "#a04a80", .35)
    return b


def p14i():
    b = hillside()
    b += circ(1350, 150, 2, "#fff", op(.5))
    b += path("M0 900 L0 480 C300 450 800 400 1600 350 L1600 900 Z", "#101c1c")
    b += path("M0 900 L0 640 C300 600 900 520 1600 470 L1600 900 Z", "#152422")
    b += tufts(71, 520, 880, 40, "#08100e")
    for x, y, h, sd in ((1180, 360, 170, 1), (1450, 380, 140, 2), (300, 460, 120, 3), (900, 410, 90, 4)):
        b += oak(x, y, h, sd, "night")
    b += trunk(80, 900, 0, 56, "night", 7) + trunk(1530, 900, 0, 62, "night", 8)
    b += canopy("night", 72, -10, 12, 50, gaps=((260, 1300),))
    # the white-dressed woman lying in the grass, Romashov close by
    b += dim(lie(shurochka(0, 0, 1, 1, dress="#f6f2ea"), 560, 745, -84), .9, .05)
    b += dim(sit(romashov, 840, 800, .9, -1, hat=False), .42, .2)
    b += glow(560, 740, 300, "#f0e8ff", .12)
    b += tint("#0a0830", .1)
    return svg(b)


def p14k():
    b = night_sky("#0a0e30", "#2a2458", 50, 9, 640) + hill(470, "#10181c", 81, 14)
    b += glow(300, 480, 400, "#c8402a", .3) + vgrad(0, 520, W, H - 520, "#1a2a26", "#0a1412") + tufts(82, 540, 880, 30, "#08100e")
    for x, w, sd in ((60, 60, 1), (400, 44, 2), (1180, 50, 3), (1500, 66, 4), (820, 20, 5)):
        b += trunk(x, 900 if w > 30 else 540, 0, w, "night", sd) + red_rim(x - w * .7, 900 if w > 30 else 540, w, 600)
    b += canopy("night", 83, -10, 20, 90, gaps=((400, 1200),))
    b += glow(800, 520, 520, "#a04a6a", .15)
    rm = dim(romashov(720, 800, 1.0, 1, hat=True, arm=[(14, 60), (22, 100)]), .4, .22)
    sh = dim(shurochka(850, 800, 1.0, -1, dress="#f6f2ea", arm=[(-20, 0), (-34, -34)], arm2=[(-4, 20), (-20, -20)]), .78, .12)
    b += rm + sh
    b += tint("#0a0830", .08)
    return svg(b)


def p14l():
    b = night_sky("#0a0e2c", "#2a2050", 40, 11, 620) + glow(840, 520, 620, "#d8502a", .35)
    b += hill(500, "#0e161a", 91, 12) + vgrad(0, 540, W, H - 540, "#1a2420", "#0a1210") + tufts(92, 560, 880, 24, "#08100e")
    b += glow(840, 590, 300, "#ff8a3a", .5) + logs(840, 620, .6) + flame(840, 620, .7, 1.0)
    r = R(93)
    for dx in (-110, -70, -30, 50, 90, 130, 160, -140):
        b += dim(officer(840 + dx, 632 + r.uniform(-8, 10), .2, r.choice((1, -1)), hair="#3a2a1c", hat=r.random() > .5), .2, .05)
    b += ell(840, 636, 180, 14, "#ff8a3a", op(.18))
    # black gnarled trunks in front, lit red from the fire
    for x, w, sd in ((600, 46, 1), (1080, 52, 2), (1280, 38, 3)):
        b += trunk(x, 760, 0, w, "night", sd) + red_rim(x + (w if x < 840 else -w) * .5, 760, w, 700)
        b += path(f"M{x} 520 Q{x+(70 if x<840 else -70)} 470 {x+(130 if x<840 else -130)} 400", "none", "#10141a", w * .45)
    b += trunk(120, 900, 0, 70, "night", 5) + trunk(1520, 900, 0, 74, "night", 6)
    b += canopy("night", 94, -10, 16, 80, gaps=((300, 1350),))
    b += dim(romashov(300, 840, .96, 1, hat=False, arm=[(18, 60), (30, 96)]), .45, .2) + dim(shurochka(430, 850, .98, 1, dress="#f6f2ea", arm2=[(26, 56), (44, 90)]), .8, .1)
    b += glow(400, 700, 400, "#ff7a3a", .1)
    b += tint("#0a0830", .07)
    return svg(b)


def carriage(x, y, s=1.0, body="#2a2430"):
    b = rect(-30, -150, 440, 60, body, 14) + path("M-30 -150 C-40 -210 60 -250 120 -230 L120 -150 Z", body)
    b += rect(40, -100, 330, 32, "#4a2a30", 6) + rect(0, -96, 400, 8, "#14101a")
    for wx, r_ in ((60, 52), (350, 62)):
        b += circ(wx, -34, r_, "none", 'stroke="#14101a" stroke-width="9"') + circ(wx, -34, 10, "#14101a")
        for k in range(8):
            a = k * math.pi / 4
            b += line(wx, -34, wx + r_ * math.cos(a), -34 + r_ * math.sin(a), "#14101a", 3)
    return g(b, x, y, s)


def p14m():
    b = night_sky("#080c28", "#242456", 60, 13, 560) + hill(520, "#0c1418", 101, 14)
    b += glow(150, 540, 420, "#c8402a", .45) + glow(150, 560, 160, "#ff7a3a", .4)
    b += far_oaks(540, "night", 102, 9, (160, 240), 0, 520)
    b += vgrad(0, 560, W, H - 560, "#2a2824", "#0c0c0e") + path("M0 700 L1600 640 L1600 720 L0 780 Z", "#3a362e", e=op(.6))
    b += tufts(103, 580, 880, 24, "#08100e")
    for x, h_, sd in ((900, 380, 1), (1500, 420, 2)):
        b += oak(x, 640, h_, sd, "night")
    b += g(horse(0, 0, 1, 1, "#14100e"), 1170, 700, .72) + g(horse(0, 0, 1, 1, "#1c1612"), 1110, 716, .72)
    b += carriage(560, 740, 1.2)
    # driver on the box, passengers
    b += dim(soldier(500, 560, .64, 1, hat=True, summer=False, sit=True), .42, .2) if False else ""
    b += dim(g(soldier(0, 0, 1, 1, sit=True, hat=False) + cap(0, 40, 1, 1, soldier=True), 640, 636, .6), .38, .2)
    b += dim(g(romashov(0, 0, 1, 1, sit=True, hat=False) + cap(0, 40, 1, 1), 570, 664, .72), .42, .2)
    b += dim(g(lady(0, 0, 1, -1, sit=True, dress="#8a9ab8"), 830, 664, .7) + g(lady(0, 0, 1, -1, sit=True, dress="#b890a0", hair="#6a4a30"), 920, 664, .7), .5, .15)
    b += glow(760, 560, 280, "#ffd890", .12)
    b += tint("#0a0830", .1)
    return svg(b)


# ------------------------------------------------------------------ chapter XV: camp and review
from art_01 import poplar_row, dust_ground, town_band, lowbuild


def long_shadow(x, y, s, dx=170, o=.22):
    return path(f"M{x-14*s:.0f} {y} L{x+14*s:.0f} {y} L{x+dx*s+30:.0f} {y+26*s:.0f} L{x+dx*s-10:.0f} {y+30*s:.0f} Z", "#2a1c10", e=op(o))


def sky_review(kind="bright"):
    cols = {"bright": ("#8fb0d0", "#d8e0e0", "#f4ecd0"), "rose": ("#8a90c0", "#f0b8a0", "#fbe0b0"), "hot": ("#b8c8d8", "#ecece0", "#f8f0d8"),
            "dull": ("#8e98a4", "#b4b8b8", "#cfcac0"), "eve": ("#7a8cb8", "#e8b08a", "#f6c880"), "white": ("#c8d4dc", "#f0f0e8", "#faf6e8")}[kind]
    return vgrad(0, 0, W, 520, *cols)


def field(hy=430, sky="bright", seed=3, station=False, town=True, ground=("#a8996a", "#8a7a52"), green=True):
    b = sky_review(sky)
    b += rect(0, hy - 30, W, 40, "#8a9470" if green else "#9a9a7a")
    if town:
        b += town_band(hy - 6, seed, "#cfc3a8", "#8a5a44", x0=-40, x1=1700)
    b += poplar_row(hy + 10, 30, 1700, 150, 240, seed, ("#5a6a3a", "#6a7a40", "#4a5a30"))
    b += vgrad(0, hy + 10, W, H - hy - 10, *ground)
    r = R(seed)
    for _ in range(40):
        b += ell(r.uniform(0, W), r.uniform(hy + 30, H), r.uniform(40, 140), r.uniform(3, 8), "#d8c898", op(f"{r.uniform(.06, .16):.2f}"))
    b += tufts(seed, hy + 14, hy + 160, 20, "#7a8a4a")
    if station:
        b += rect(1180, hy - 30, 160, 26, "#c8b898") + path(f"M1170 {hy-30} L1260 {hy-62} L1350 {hy-30} Z", "#7a4a3a")
        b += rect(1360, hy - 14, 200, 14, "#3a3430") + rect(1380, hy - 34, 60, 22, "#2a2624") + rect(1440, hy - 44, 22, 32, "#2a2624") + circ(1451, hy - 60, 14, "#e8e8e8", op(.7)) + circ(1470, hy - 86, 20, "#e8e8e8", op(.5))
    return b


def company(x, y, cols, rows, s, sx, sy, seed=1, flip=1, summer=True, dimk=None, dx=0):
    """A block of soldiers in rows (back row first); (x, y) = feet of the front-left soldier."""
    r = R(seed)
    out = ""
    for j in range(rows - 1, -1, -1):
        for i in range(cols):
            xx = x + i * sx + j * dx + r.uniform(-2, 2)
            out += soldier(xx, y - j * sy + r.uniform(-1, 1), s * (1 - .03 * j), flip, summer=summer, hair=r.choice(["#7a5a3a", "#3a2a1c", "#b89a68", "#1c1410"]))
    return out


def rider(person, x, y, s=1.0, flip=1, hcol="#6a3c24", hat=True, cap_col=GREEN2, raise_arm=None, socks=False, extra="", **k):
    """A mounted person: horse at (x, y), the person sitting on it."""
    out = horse(x, y, s, flip, hcol)
    if socks:
        out += g("".join(line((a + c) / 2 + 4 + (c - (a + c) / 2 - 4) * .5, -34, c, 0, "#f0ece0", 21) for a, c in ((-92, -108), (-54, -50), (52, 44), (88, 104))), x, y, s, flip)
    kk = dict(k)
    if raise_arm:
        kk["arm"] = raise_arm
    inner = person(0, 0, 1, flip, sit=True, **({"hat": False} if person not in (lady,) else {}), **kk)
    if hat:
        inner += cap(0, 40, 1, flip, col=cap_col)
    inner += extra
    return out + g(inner, x + 16 * s * flip, y - 118 * s, .82 * s)


def tent(x, y, w, h, lit="#e4dfcc", dark="#a8a490", door=True):
    b = path(f"M{x-w/2:.0f} {y} L{x:.0f} {y-h} L{x+w/2:.0f} {y} Z", lit) + path(f"M{x:.0f} {y-h} L{x+w/2:.0f} {y} L{x+w*.1:.0f} {y} Z", dark)
    if door:
        b += path(f"M{x-w*.08:.0f} {y} L{x:.0f} {y-h*.45:.0f} L{x+w*.1:.0f} {y} Z", "#4a463c")
    return b + line(x, y - h, x, y - h - h * .1, "#4a3424", 3)


def tent_row(x0, x1, y, w, h, seed=1, lit="#e4dfcc", dark="#a8a490"):
    r = R(seed)
    out = ""
    x = x0
    while x < x1:
        out += tent(x, y + r.uniform(-3, 3), w, h, lit, dark)
        x += w * r.uniform(.9, 1.1)
    return out


def flag_pole(x, y, h=90, col="#c8c0a0"):
    return line(x, y, x, y - h, "#3a2a1c", 3) + path(f"M{x} {y-h} l26 8 l-26 12 Z", col)


def banner(x, y, s=1.0, col="#a82a34"):
    return g(line(0, 0, 0, -330, "#4a3424", 7) + rect(2, -326, 110, 86, col, 3) + rect(10, -318, 94, 70, "none", 0, f'stroke="{GOLD}" stroke-width="4"') + circ(0, -336, 9, GOLD), x, y, s)


def brass(x, y, s=1.0, flip=1):
    """A bandsman with a brass instrument (soldier figure plus a gold horn)."""
    b = soldier(x, y, s, flip, summer=False, hat=True)
    k = s * flip
    b += circ(x + 26 * k, y - 190 * s, 22 * s, "#d8a838", 'stroke="#a8781e" stroke-width="4"') + circ(x + 26 * k, y - 190 * s, 8 * s, "#7a5a18") + line(x + 8 * k, y - 172 * s, x + 26 * k, y - 190 * s, "#a8781e", 5)
    return b


def parasols(x, y, n=7, s=.2, seed=1):
    r = R(seed)
    out = ""
    for i in range(n):
        xx = x + i * 38 * s * 3.2 + r.uniform(-6, 6)
        yy = y + r.uniform(-8, 8)
        col = r.choice(["#f4e8e0", "#e8c8c8", "#c8d8e8", "#f0e0a8", "#e8e8f0"])
        out += lady(xx, yy, s, 1, dress=col, hair=r.choice(["#4a3224", "#6a4a30", "#2a1c18"]))
        out += path(f"M{xx-26*s:.0f} {yy-300*s:.0f} Q{xx+8*s:.0f} {yy-350*s:.0f} {xx+42*s:.0f} {yy-300*s:.0f} Z", r.choice(["#f4f0e8", "#e8b8b8", "#b8c8e0"])) + line(xx + 8 * s, yy - 320 * s, xx + 8 * s, yy - 240 * s, "#6a5a4a", 2)
    return out


def p15a():
    b = sky_review("hot") + glow(300, 380, 600, "#ffd890", .35)
    b += rect(0, 400, W, 30, "#a09a7a")
    b += path("M0 440 L0 400 L1600 380 L1600 440 Z", "#8a7a5a") + line(0, 442, W, 424, "#3a3028", 5) + line(0, 452, W, 434, "#3a3028", 3)
    b += vgrad(0, 440, W, H - 440, "#b8a478", "#8a7550")
    r = R(2)
    for _ in range(50):
        b += ell(r.uniform(0, W), r.uniform(460, H), r.uniform(40, 140), r.uniform(3, 8), "#dcc898", op(f"{r.uniform(.06, .18):.2f}"))
    b += tent_row(60, 1640, 520, 120, 80, 4) + tent_row(30, 1640, 580, 150, 100, 5, "#ece6d2", "#b0aa94")
    for x, w in ((1300, 260), (1500, 240)):
        b += lowbuild(x, 560, w, 56, "#b8a888", "#6a4a3a")
    b += tent_row(0, 1640, 660, 190, 130, 6, "#f0eadc", "#b8b29c")
    # soldiers in a circle with a concertina, evening light
    b += glow(560, 790, 480, "#ffc070", .25)
    xs = [(330, 800, 1), (440, 840, 1), (560, 862, 1), (690, 846, -1), (800, 812, -1), (500, 780, 1), (650, 780, -1)]
    for x, y, fl in xs:
        b += long_shadow(x, y, .8, 150)
    for x, y, fl in sorted(xs, key=lambda t: t[1]):
        if (x, y) == (560, 862):
            b += sit(soldier, x, y, .84, fl, summer=True, hat=False, hair="#b89a68", arm=[(20, 70), (50, 80)])
            b += g(rect(-30, -22, 60, 40, "#5a3a24", 4) + "".join(rect(-24 + i * 9, -18, 4, 32, "#d8c8a0") for i in range(6)), x + 62, y - 68, .8)
        else:
            b += sit(soldier, x, y, .8, fl, summer=True, hat=(x % 2 == 0), hair=["#7a5a3a", "#3a2a1c", "#b89a68", "#1c1410"][x % 4])
    b += long_shadow(1200, 640, .56) + romashov(1200, 640, .56, -1, arm=[(10, 70), (4, 118)], arm2=[(-10, 68), (0, 120)])
    b += tint("#ffb060", .08)
    return svg(b)


def stelkovsky(x, y, s=1.0, flip=1, hat=True, **k):
    out = officer(x, y, s * .92, flip, hair="#6a5a48", moust="#6a5a48", wide=.8, hat=hat, tilt=6, **k)
    out += g(path("M-26 -96 L26 -96 L58 -4 L-58 -4 Z", "#2c3a34") + ell(-26, -4, 30, 8, INK) + ell(26, -4, 30, 8, INK), x, y, s * .92)
    return out


def p15c():
    b = field(430, "rose", 7, station=False) + glow(300, 430, 700, "#ffb890", .5)
    # line of marker flags across the field
    for i in range(28):
        xx = 60 + i * 56
        yy = 520 + 10 * math.sin(i * .5)
        b += flag_pole(xx, yy, 70 + (i % 3) * 4, "#e8e0c8") + soldier(xx - 12, yy + 24, .22, 1, summer=True, hat=True)
    # rope on pegs
    b += path("M0 700 L1600 690", "none", "#e8e0c8", 3, op(.7))
    for xx in range(60, 1600, 200):
        b += line(xx, 684, xx, 712, "#4a3424", 5)
    b += glow(300, 560, 500, "#ffd0a0", .2)
    b += company(170, 640, 8, 2, .3, 40, 18, 2) + company(1120, 640, 9, 2, .3, 40, 18, 3)
    b += long_shadow(560, 840, 1.0, 230) + rider(lekh, 560, 840, 1.0, 1, "#6a3c24", arm=[(30, -20), (50, -70)], arm2=[(-30, -30), (-50, -80)])
    b += long_shadow(1000, 700, .58, 130) + rider(officer, 1000, 700, .6, -1, "#ece8e0", hair="#3a2a1c", moust="#3a2a1c")
    b += "".join(ell(1090 + i * 30, 704, 18 - i * 3, 5, "#d8bf90", op(.35)) for i in range(5))
    b += long_shadow(1250, 790, .86, 200) + stelkovsky(1250, 790, .86, -1, arm=[(18, 40), (22, 14)])
    b += glow(1250, 580, 60, "#ffffff", .3) * 0
    b += tint("#ff9a70", .07)
    return svg(b)


def p15d():
    b = field(400, "hot", 9, station=False)
    # ladies far right
    b += glow(1380, 430, 300, "#ffffff", .3) + parasols(1230, 450, 7, .26, 3)
    # regiment ranks (back to front)
    for k, (y, s) in enumerate(((520, .3), (580, .34), (650, .4))):
        b += company(140, y, 22, 2, s, 62 * s / .3 * .46, 14, 20 + k, dx=0)
    b += banner(780, 610, .75) + banner(900, 612, .75, "#2a4a8a")
    # band at the left flank
    for i in range(7):
        b += brass(170 + (i % 4) * 60 + (i // 4) * 30, 780 + (i // 4) * 40, .62, 1)
    b += long_shadow(1040, 840, 1.0, 240) + rider(shulgovich, 1040, 840, 1.0, 1, "#7a3a24", socks=True, arm=[(24, 50), (30, 96)])
    b += ell(1150, 836, 8, 14, "#f0ece0") * 0
    b += romashov(520, 860, .84, 1, arm=[(10, 70), (4, 118)], arm2=[(-10, 68), (0, 120)]) + long_shadow(520, 860, .84, 200)
    b += tint("#fff0c0", .1)
    return svg(b)


def dust_cloud(x, y, w, o=.45, seed=1, col="#e0c890"):
    r = R(seed)
    return "".join(ell(x + r.uniform(-w, w), y + r.uniform(-w * .25, w * .2), r.uniform(.2, .45) * w, r.uniform(.1, .22) * w, col, op(f"{o*r.uniform(.5, 1):.2f}")) for _ in range(14))


def sabre(x, y, ang, ln=150, col="#dfe4ea"):
    """A sabre drawn from the hand (x, y) at an angle (degrees from straight up, positive = to the right)."""
    a = math.radians(ang)
    return line(x, y, x + ln * math.sin(a), y - ln * math.cos(a), col, 5) + circ(x, y, 6, GOLD)


def specs_gold(x, y, s=1.0, flip=1):
    k = s * flip
    return circ(x + 22 * k, y, 9 * s, "none", 'stroke="#e8c050" stroke-width="3"') + line(x + 13 * k, y, x - 2 * k, y - 2 * s, "#e8c050", 2)


def p15e():
    b = field(420, "white", 11, station=True, green=True)
    b += rect(0, 430, W, H - 430, "#9ab06a", 0, op(.35))
    b += glow(1350, 430, 500, "#fff0c0", .4)
    # black motionless ranks across the field
    for k, (y, s) in enumerate(((560, .3), (620, .34), (690, .4))):
        b += dim(company(60, y, 26, 2, s, 62 * s / .3 * .46, 14, 40 + k), .5, .06)
    b += banner(700, 640, .7) + banner(790, 642, .7, "#2a4a8a")
    # riders in a cloud of dust far on the right
    b += dust_cloud(1160, 520, 150, .55, 2)
    for i, (x, y) in enumerate(((1060, 520), (1110, 530), (1160, 516), (1210, 528), (1250, 520))):
        b += rider(officer, x, y, .3, -1, ["#6a3c24", "#4a3424", "#8a5a34", "#6a3c24", "#3a2a1c"][i], hair="#3a2a1c", moust="#3a2a1c")
    b += dust_cloud(1260, 540, 120, .4, 5)
    # the colonel rides out with his sabre raised
    b += long_shadow(1000, 800, .95, 240) + rider(shulgovich, 1000, 800, .95, 1, "#7a3a24", socks=True, arm=[(44, -20), (74, -64)], extra=line(76, -286, 116, -400, "#e8ecf0", 6))
    b += sabre(1070, 480, 14, 130) if False else ""
    # Romashov in the ranks, sabre lowered, face lifted
    b += long_shadow(300, 880, 1.0, 200) + romashov(300, 880, 1.0, 1, tilt=-8, arm=[(14, 70), (20, 118)], arm2=[(-10, 68), (0, 120)])
    b += line(330, 780, 350, 880, "#dfe4ea", 5) * 0 + g(line(0, 0, 4, 120, "#dfe4ea", 5), 330, 770, 1)
    b += tint("#ffe8a0", .1)
    return svg(b)


def grey_horse(x, y, s, flip=1):
    return horse(x, y, s, flip, "#9a9ea6") + g(rect(-60, -168, 100, 60, "#8a1f2a", 6) + rect(-52, -160, 84, 44, "none", 0, f'stroke="{GOLD}" stroke-width="3"') + circ(-10, -138, 11, GOLD), x, y, s, flip)


def p15f():
    b = field(420, "bright", 13, station=False)
    b += glow(1000, 300, 600, "#fff4d0", .45)
    # regiment at the left rear and the front rank near
    for k, (y, s) in enumerate(((560, .32), (620, .36))):
        b += company(0, y, 30, 2, s, 62 * s / .3 * .46, 14, 60 + k)
    b += company(60, 800, 22, 1, .62, 70, 0, 66)
    # the general on a grey horse, suite behind
    for i, (x, y, col) in enumerate(((450, 700, "#6a3c24"), (580, 720, "#3a2a1c"), (700, 704, "#8a5a34"), (820, 724, "#6a3c24"))):
        b += long_shadow(x, y, .5, 120) + rider(officer, x, y, .52, 1, col, hair=["#3a2a1c", "#8a6a3a", "#1c1410", "#a08a5a"][i], moust=["#3a2a1c", "#8a6a3a", "#1c1410", "#a08a5a"][i], coat="#3e5a48")
        b += "".join(circ(x + 16 * .52 + j * 8 - 8, y - 118 * .52 - 200 * .82 * .52 + 30, 2.5, GOLD) for j in range(3))
    b += glow(1120, 640, 420, "#fff0c0", .25)
    b += long_shadow(1120, 820, 1.0, 260) + grey_horse(1120, 820, 1.0, 1)
    gen = g(general(0, 0, 1, 1, sit=True, hat=False, arm=[(26, 50), (40, 90)]) + cap(0, 40, 1, 1, col="#3a4a44", band="#b0262c") + specs_gold(6, -262, 1, 1), 1120 + 16, 820 - 118, .82)
    b += gen
    b += dim(romashov(1470, 850, .92, -1, arm=[(10, 70), (4, 118)], arm2=[(-10, 68), (0, 120)]), .95, .0)
    b += tint("#fff4d0", .08)
    return svg(b)


def p15i():
    b = field(420, "bright", 17, station=False)
    b += glow(900, 380, 600, "#fff4d0", .4)
    # the fifth company: smart straight lines
    for k, (y, s) in enumerate(((540, .34), (600, .38), (670, .44))):
        b += company(80, y, 17, 2 if k < 2 else 1, s, 62 * s / .3 * .46, 16, 80 + k)
    # a broad-faced smiling soldier at attention, front rank, left
    b += long_shadow(260, 880, 1.0, 220) + soldier(260, 880, 1.0, 1, summer=True, hair="#b89a68", wide=1.1) if False else ""
    b += long_shadow(260, 880, 1.0, 220) + soldier(260, 880, 1.0, 1, summer=True, hair="#b89a68")
    b += g(path("M0 0 Q9 9 18 0", "none", "#8a3a2a", 3), 262 + 12, 880 - 270, 1)
    # the general leaning down to Stelkovsky
    b += long_shadow(1060, 820, 1.0, 260) + grey_horse(1060, 820, 1.0, 1)
    b += g(general(0, 0, 1, 1, sit=True, hat=False, arm=[(40, 50), (66, 84)], tilt=14) + cap(0, 40, 1, 1, col="#3a4a44") + specs_gold(6, -262, 1, 1), 1076, 702, .82)
    b += long_shadow(1290, 850, .95, 200) + stelkovsky(1290, 850, .95, -1, arm=[(-30, 20), (-36, -30)], arm2=[(-4, 70), (4, 116)])
    b += tint("#fff4d0", .08)
    return svg(b)


def hand_glove(x, y):
    return circ(x, y, 12, "#f6f4ee")


def p15l():
    b = field(400, "white", 19, station=False) + glow(800, 380, 800, "#fff4c0", .55)
    # the band at the left, brass glittering
    for i in range(10):
        b += brass(110 + (i % 5) * 52 + (i // 5) * 26, 640 + (i // 5) * 36, .46, 1)
    b += glow(260, 560, 200, "#ffe090", .35)
    # general and staff on the right, the ladies beyond
    b += glow(1400, 440, 260, "#ffffff", .3) + parasols(1260, 450, 8, .2, 5)
    b += long_shadow(1280, 640, .55, 140) + grey_horse(1280, 640, .55, -1)
    b += g(general(0, 0, 1, -1, sit=True, hat=False) + cap(0, 40, 1, -1, col="#3a4a44"), 1280 - 16 * .55, 640 - 118 * .55, .82 * .55)
    for i, (x, y, col) in enumerate(((1420, 660, "#6a3c24"), (1500, 680, "#3a2a1c"), (1130, 662, "#8a5a34"))):
        b += rider(officer, x, y, .42, -1, col, hair="#3a2a1c", moust="#3a2a1c", coat="#3e5a48")
    # Romashov marching alone, sabre at the salute, head thrown back
    b += glow(760, 600, 420, "#fff0b0", .3)
    b += long_shadow(760, 880, 1.1, 230) + romashov(760, 880, 1.1, 1, tilt=-12, arm=[(30, 24), (36, -22)], arm2=[(-26, 56), (-34, 100)])
    b += sabre(796 + 2, 880 - 1.1 * 262 + 24 - 22 + 0, 4, 190)
    b += tint("#fff4c0", .12)
    return svg(b)


def huddle(x, y, n, s, seed=1, spread=260):
    r = R(seed)
    out = ""
    pts = sorted(((x + r.uniform(0, spread), y + r.uniform(-34, 34), r.choice((1, -1))) for _ in range(n)), key=lambda t: t[1])
    for xx, yy, fl in pts:
        out += soldier(xx, yy, s * r.uniform(.94, 1.04), fl, summer=True, hair=r.choice(["#7a5a3a", "#3a2a1c", "#b89a68", "#1c1410"]), tilt=r.uniform(-8, 8), hat=r.random() > .15)
    return out


def p15m():
    b = field(420, "dull", 23, station=False)
    b += glow(800, 400, 700, "#e0dcd0", .3)
    # Khlebnikov far behind, hobbling in dust
    b += dust_cloud(290, 560, 70, .35, 4, "#c8b88c") + khlebnikov(300, 560, .34, 1, hat=True, tilt=8)
    b += huddle(420, 640, 14, .5, 5, 360)
    b += huddle(500, 700, 6, .62, 8, 260)
    # the adjutant gallops up
    b += dust_cloud(1380, 700, 120, .5, 7) + long_shadow(1330, 700, .6, 150) + rider(officer, 1330, 700, .62, -1, "#6a3c24", hair="#3a2a1c", moust="#3a2a1c")
    # Romashov turned round, small and pale
    b += long_shadow(1050, 850, .92, 200) + romashov(1050, 850, .92, -1, arm=[(10, 70), (4, 118)], arm2=[(-10, 68), (0, 120)], tilt=3)
    b += tint("#6a7480", .12)
    return svg(b)


def p15n():
    b = field(400, "hot", 29, station=False) + glow(1300, 300, 600, "#fff0c0", .4)
    # other officers in small groups apart, smoking
    for gx, gy, sd in ((850, 600, 1), (1180, 580, 2), (1400, 640, 3)):
        for i in range(3):
            x = gx + i * 46 + (10 if i == 1 else 0)
            b += long_shadow(x, gy + (i % 2) * 14, .34, 100) + officer(x, gy + (i % 2) * 14, .34, -1 if i % 2 else 1, hair=["#3a2a1c", "#8a6a3a", "#1c1410"][i], moust=["#3a2a1c", "#8a6a3a", "#1c1410"][i])
        b += ell(gx + 60, gy - 100, 20, 8, "#e8e4dc", op(.3))
    b += company(120, 560, 10, 1, .28, 22, 0, 4)
    # Vetkin steps aside, Sliva walks past without looking
    b += long_shadow(780, 780, .74, 200) + vetkin(780, 780, .74, -1, arm=[(10, 60), (18, 110)])
    b += long_shadow(1080, 830, .86, 220) + sliva(1080, 830, .86, 1, arm=[(10, 66), (4, 118)])
    # Romashov alone, tracing the ground with his sabre
    b += long_shadow(400, 880, 1.05, 220) + romashov(400, 880, 1.05, 1, tilt=10, arm=[(24, 70), (50, 120)], arm2=[(-10, 68), (0, 120)])
    b += line(450, 880 - 1.05 * 262 + 120, 520, 880, "#dfe4ea", 5)
    b += tint("#ffe8a8", .08)
    return svg(b)


def p15o():
    b = field(400, "eve", 31, station=False) + glow(1300, 380, 700, "#ffb860", .5)
    # the regiment at ease far behind
    b += company(60, 540, 26, 1, .24, 22, 0, 2) + company(80, 580, 24, 1, .27, 24, 0, 3)
    # soldiers running toward the tents (dusty rush) at the right
    b += dust_cloud(1340, 640, 180, .45, 5)
    r = R(7)
    for i in range(10):
        b += soldier(1150 + i * 38, 600 + r.uniform(-20, 40), .26, 1, summer=True, tilt=-6)
    b += tent_row(1120, 1640, 500, 90, 60, 6, "#efe0c8", "#bca888")
    # the ring of officers around the general
    b += glow(760, 640, 520, "#ffd890", .25)
    gx, gy = 780, 770
    b += long_shadow(gx, gy, 1.0, 260) + grey_horse(gx, gy, 1.0, 1)
    b += g(general(0, 0, 1, 1, sit=True, hat=False, arm=[(40, -26), (50, -110)], tilt=12) + cap(0, 40, 1, 1, col="#3a4a44") * 0 + specs_gold(6, -262, 1, 1) + circ(76, -332, 13, "#3a4a44"), gx + 16, gy - 118, .82)
    ring = ((560, 830, 1, 1), (450, 750, 1, 1), (1030, 770, -1, 1), (1090, 850, -1, 1), (1180, 700, -1, -1))
    for x, y, fl, back in sorted(ring, key=lambda t: t[1]):
        b += long_shadow(x, y, .74, 190) + officer(x, y, .74, fl, hair=["#3a2a1c", "#8a6a3a", "#1c1410", "#a08a5a"][int(x) % 4], moust="#3a2a1c", arm=[(10, 70), (4, 118)])
    b += long_shadow(1240, 860, .96, 220) + shulgovich(1240, 860, .96, -1, arm=[(10, 56), (4, 108)])
    b += long_shadow(300, 860, .94, 200) + stelkovsky(300, 860, .94, 1, arm=[(10, 56), (4, 108)])
    b += tint("#ffb060", .09)
    return svg(b)


def p15p():
    b = vgrad(0, 0, W, 520, "#c8d0d8", "#f0dcb0", "#f8c888") + glow(800, 440, 700, "#ffc880", .5)
    b += vgrad(0, 420, W, H - 420, "#c8aa78", "#8a7048")
    # tent walls on both sides, converging to the far end of the gap
    b += path("M0 0 L0 900 L560 900 L720 470 L720 120 Z", "#d6cfb8") + path("M0 0 L720 120 L720 470 L560 900 L0 900 Z", "#d6cfb8")
    b += path("M1600 0 L1600 900 L1040 900 L880 470 L880 120 Z", "#a89f88")
    b += path("M720 120 L720 470 L560 900 L560 880 Z", "#b0a890") 
    for k in range(6):  # guy ropes and pegs
        t = k / 6
        b += line(0 + 520 * t, 900 - 430 * t, 0 + 540 * t - 100, 900 - 430 * t + 30, "#6a5a40", 3, op(.5))
    b += path("M0 300 L720 250 L720 300 L0 360 Z", "#e6dfca", e=op(.5))
    b += path("M1600 260 L880 250 L880 300 L1600 350 Z", "#c4bca4", e=op(.5))
    b += vgrad(720, 120, 160, 350, "#f4ddb0", "#e8c890")
    b += rect(720, 460, 160, 20, "#b49a68")
    b += dust_cloud(800, 520, 260, .5, 3, "#f0d8a0")
    # two small figures at the far end
    b += soldier(808, 500, .18, 1, summer=True, hair="#7a5a3a") + g(man(0, 0, 1, -1, coat="#7a5a3a", trousers="#2a2a2a", wide=1.35, hair="#3a2a1c", moust="#3a2a1c"), 840, 500, .15) if False else ""
    b += soldier(790, 502, .17, 1, summer=True, hair="#7a5a3a")
    b += man(836, 502, .15, -1, coat=BLOUSE, trousers="#2a3a4a", wide=1.4, hair="#7a3a2a", moust="#7a3a2a") + cap(836, 502, .15, -1, soldier=True)
    # Romashov hurries past in the foreground, head down
    b += long_shadow(840, 880, 1.1, 230) + romashov(840, 880, 1.1, -1, tilt=-14, arm=[(-10, 70), (-4, 118)], arm2=[(10, 68), (0, 120)])
    b += tint("#ffb870", .1)
    return svg(b)


PIC = {
    "14a_oak_grove_clearing": p14a, "14b_toasts": p14b, "14d_osadchy_speech": p14d, "14f_dusk_bonfire": p14f, "14g_forest_path": p14g,
    "14i_hillside_afterglow": p14i, "14k_farewell_kiss": p14k, "14l_way_back_to_fire": p14l, "14m_night_ride_home": p14m,
    "15a_camp_life": p15a, "15c_review_morning": p15c, "15d_waiting_colonel": p15d, "15e_general_arrives": p15e, "15f_general_inspects": p15f,
    "15i_fifth_company_shines": p15i, "15l_romashov_marching": p15l, "15m_march_past_general": p15m, "15n_humiliation_after": p15n,
    "15o_generals_farewell": p15o, "15p_behind_the_tents": p15p,
}
ALIAS = {
    "14c_talman_anthem": "14b_toasts", "14e_war_toast": "14d_osadchy_speech", "14h_fairy_tale_grove": "14i_hillside_afterglow", "14j_half_of_one_soul": "14i_hillside_afterglow",
    "15b_stelkovsky_company": "15i_fifth_company_shines", "15g_osadchy_company_stopped": "15f_general_inspects", "15h_review_failure": "15d_waiting_colonel",
    "15j_other_companies_fail": "15i_fifth_company_shines", "15k_ceremonial_march_ready": "15d_waiting_colonel",
}

if __name__ == "__main__":
    import os, sys
    out = sys.argv[1] if len(sys.argv) > 1 else "art"
    os.makedirs(out, exist_ok=True)
    for k, f in PIC.items():
        open(f"{out}/{k}.svg", "w", encoding="utf-8").write(f())

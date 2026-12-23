#!/usr/bin/env python3
"""The Frigate Pallada, block 13 (IV.222-262: the prison and the Hottentot boy, Worcester, the hot springs, the doctor's house, the convicts' road, back through Wellington, Paarl, Stellenbosch).
People scenes here; the no-people scenes (Haiku) are in art_13h.py."""
from fp_common import *

try:
    import art_13h as H13
except ImportError:
    H13 = None


def _h(name):
    f = getattr(H13, name, None)
    if f is None:
        def f():
            raise NotImplementedError(name)
    return f


# ------------------------------------------------------------------ helpers (prefix b13_)
BLK = ("#5a3a2a", "#4a2e20")      # a dark-skinned convict
BLK2 = ("#6a4430", "#55361f")
MUL = ("#b98560", "#a07048")      # mulatto


def b13_black(x, y, s=1.0, flip=1, skin=BLK, **k):
    kw = dict(coat="#8b8570", trousers="#6a604c", hair="#0e0a08", style="short", shirt="#d8d0b8", wide=.97)
    kw.update(k)
    return g(tint(man(0, 0, 1.0, 1, **kw), *skin), x, y, s, flip)


def b13_missionary(x, y, s=1.0, flip=1, **k):
    return man(x, y, s, flip, **{**dict(coat="#2a2a30", trousers="#26262c", hair="#9a9a96", style="short", shirt="#f1ece0", wide=1.0), **k})


def b13_doctor(x, y, s=1.0, flip=1, **k):
    """the ship's doctor: grey-brown hair, plain grey coat, no beard."""
    return man(x, y, s, flip, **{**dict(coat="#5a5a60", trousers="#34343c", hair="#7a6a58", style="short", shirt="#efe9dc", wide=1.0), **k})


def b13_gosh(x, y, s=1.0, flip=1, **k):
    """Goshkevich, the near-sighted interpreter and photographer: dark hair, moustache, grey frock coat."""
    return man(x, y, s * .98, flip, **{**dict(coat="#55555e", trousers="#2c2c34", hair="#2a1c14", style="short", moust="#2a1c14", shirt="#efe9dc", wide=.95), **k})


def b13_soldier(x, y, s=1.0, flip=1, **k):
    kw = dict(coat="#a8342c", trousers="#3a3a44", hair="#5a3a24", style="short", shirt="#efe9dc", arm=[(18, 60), (30, 110)])
    kw.update(k)
    b = man(0, 0, 1.0, 1, **kw)
    b += line(28, -40, 44, -330, "#3a2a1c", 7) + line(30, -190, 40, -250, "#8a8a92", 5) + ell(6, -326, 26, 12, "#e8e0cc") + rect(-20, -334, 52, 8, "#c0b8a4")
    return g(b, x, y, s, flip)


def b13_dog(x, y, s=1.0, flip=1, col="#f0e8d8", ear="#8a6a48"):
    b = ell(0, -26, 34, 20, col) + ell(34, -42, 18, 15, col) + path("M44 -38 L62 -34 L48 -30 Z", ear) + ell(28, -52, 7, 12, ear) + circ(40, -46, 2.4, INK)
    b += rect(-24, -14, 8, 14, col) + rect(20, -14, 8, 14, col) + path("M-32 -34 Q-52 -52 -44 -66", "none", col, 8)
    return g(b, x, y, s, flip)


def b13_cat(x, y, s=1.0, flip=1, col="#6a6a70"):
    b = ell(0, -22, 30, 17, col) + circ(30, -34, 14, col) + path("M22 -44 L26 -58 L32 -46 Z M34 -46 L40 -58 L42 -42 Z", col) + path("M-28 -24 Q-52 -30 -50 -52", "none", col, 8)
    return g(b, x, y, s, flip)


def b13_ben_in(x, y, s=1.0, flip=1, **k):
    """Mr Ben indoors (no hat): tall, grey whiskers, green frock coat."""
    return man(x, y, s, flip, **{**dict(coat="#4d6b3c", trousers="#5a4a38", hair="#9a9488", style="short", beard=("#9a9488", 30), wide=1.1, tall=1.06), **k})


def b13_bed(x, w=380, floor=650):
    """A big bed with a dark canopy and wool hangings; the mattress top is at y 520."""
    b = rect(x, 170, w, 480, "#3a2e34", 8) + path(f"M{x} 170 Q{x+w/2} 120 {x+w} 170 L{x+w} 250 L{x} 250 Z", "#4a3a42") + path(f"M{x} 250 Q{x+60} 400 {x+30} {floor} L{x} {floor} Z M{x+w} 250 Q{x+w-60} 400 {x+w-30} {floor} L{x+w} {floor} Z", "#2c2228")
    b += "".join(path(f"M{x+k} 170 L{x+k} 200", "none", GOLD, 6) for k in range(30, w, 40)) + rect(x + 10, 580, w - 20, 70, "#5a3a28") + rect(x + 20, 520, w - 40, 70, "#e8dec6", 10)
    return b


def b13_run(fig, deg=-9, cx=0, cy=0):
    return f'<g transform="rotate({deg} {cx} {cy})">{fig}</g>'


def b13_ridge(base, top, col, seed, n=11, flat=False):
    r = R(seed)
    xs = [-80 + i * (W + 160) / n for i in range(n + 1)]
    pts = [(x, top + r.uniform(0, (base - top) * .55)) for x in xs]
    if flat:
        pts[n // 2 - 1] = (pts[n // 2 - 1][0], top); pts[n // 2] = (pts[n // 2][0], top)
    d = f"M{xs[0]:.0f} {H} " + " ".join(f"L{x:.0f} {y:.0f}" for x, y in pts) + f" L{xs[-1]:.0f} {H} Z"
    return path(d, col)


def b13_mtns(y, seed, cols=("#8d93a6", "#7b7a94", "#6a6784")):
    b = ""
    for i, c in enumerate(cols):
        b += b13_ridge(y + 90 + i * 70, y - 70 + i * 40, c, seed + i, n=8 + 2 * i)
    return b


def b13_veld(y0, seed, c1="#bd8f5c", c2="#7e5636"):
    b = vgrad(0, y0, W, H - y0, c1, c2)
    b += tufts(seed, y0 + 10, H - 10, 36, "#b4a560") + tufts(seed + 1, y0 + 40, H - 10, 16, "#6a7a40")
    return b


def b13_aloe(x, y, s=1.0, bloom=True):
    b = ""
    for a in range(-80, 90, 20):
        r = math.radians(a)
        b += path(f"M0 0 Q{math.sin(r)*30:.0f} {-math.cos(r)*40:.0f} {math.sin(r)*70:.0f} {-math.cos(r)*88:.0f} Q{math.sin(r)*20+8:.0f} {-math.cos(r)*40:.0f} 8 0 Z", "#6a8a62")
    if bloom:
        b += line(0, 0, 4, -190, "#7a5a3a", 6) + "".join(circ(4 + (i % 2) * 5, -150 - i * 11, 7, "#d65a34") for i in range(6))
    return g(b, x, y, s)


def b13_wheel(x, y, r, col="#4a3424"):
    b = circ(x, y, r, "none", f'stroke="{col}" stroke-width="9"') + circ(x, y, 9, col)
    for a in range(0, 180, 30):
        t = math.radians(a)
        b += line(x - math.cos(t) * r, y - math.sin(t) * r, x + math.cos(t) * r, y + math.sin(t) * r, col, 4)
    return b


def b13_cart(x, y, s=1.0, flip=1, people="", col="#7a5a3a", hood="#e6dcc0"):
    """Cape cart (karretje), facing right: canvas hood, two wheels, the shaft to the right. People are drawn in cart coordinates (feet at about y -24)."""
    b = ell(0, 6, 210, 16, "#000", op(.25))
    b += path("M-150 -110 C-150 -380 40 -420 140 -112 Z", hood) + path("M-150 -110 C-150 -380 40 -420 140 -112", "none", "#b8ac8c", 5)
    for k in (-80, -20, 40, 100):
        b += path(f"M{k} -112 C{k} -260 {k+10} -330 {k+6} -392", "none", "#b8ac8c", 3, op(.5))
    b += people
    b += path("M-176 -122 L170 -122 L190 -90 L140 -62 L-150 -62 Z", col) + path("M-176 -122 L170 -122", "none", "#3a2818", 8) + path("M-150 -92 L180 -92", "none", "#caa874", 4, op(.6))
    b += b13_wheel(-96, -62, 62) + b13_wheel(110, -62, 58)
    b += line(150, -86, 340, -100, "#3a2818", 9)
    return g(b, x, y, s, flip)


def b13_rider(hx, hy, hs, who, flip=1):
    """A horseman: the horse (s hs, at hx, hy) and a figure sitting on it, drawn by function `who` (legs hang down the flank)."""
    h = horse(hx, hy, hs, flip)
    fx = hx + flip * 10 * hs
    return h + who(fx, hy - 190 * hs + 140 * hs * .9, hs * .9, flip, arm=[(30, 50), (60, 70)])


def b13_poplar(x, y, h, seed=1):
    r = R(seed)
    b = rect(x - 4, y - 30, 8, 30, "#4a3220")
    for i in range(7):
        b += ell(x + r.uniform(-4, 4), y - 30 - i * h / 8, 22 - i * 1.5 + r.uniform(-2, 2), h / 9, r.choice(["#3f6a3a", "#4a7a40", "#356030"]))
    return b


def b13_oak(x, y, h, seed=1):
    return tree(x, y, h, leaf=("#2f5a30", "#3e6e38", "#264a28", "#4f7a3c"), seed=seed)


def b13_lie(x, y, s, who, **k):
    """A figure lying on the ground, head to the left, face up to the sun (the figure `who` is turned over)."""
    inner = who(0, 0, 1.0, 1, **k)
    return f'<g transform="translate({x:.0f} {y - 36 * s:.0f}) scale({s:.3f}) rotate(-84)">{inner}</g>'


def b13_beam(x0, x1, y0, y1, o=.14, col="#fff0c0"):
    return path(f"M{x0} {y0} L{x1} {y1} L{x1+190} {y1} L{x0+110} {y0} Z", col, e=op(o))


# ------------------------------------------------------------------ the scenes
def b13_prison_yard():
    b = vgrad(0, 0, W, 330, "#6d93bf", "#dcd2b0")
    b += b13_ridge(420, 40, "#8a6a52", 31, n=9) + b13_ridge(470, 130, "#a07852", 32, n=7)
    b += rect(60, 250, 640, 210, "#efe7d2") + path("M40 252 L700 252 L670 214 L70 214 Z", "#7a5238") + rect(120, 310, 80, 110, "#2c2420") + "".join(line(130 + i * 17, 312, 130 + i * 17, 418, "#7a7a80", 3) for i in range(5))
    b += rect(260, 310, 80, 110, "#2c2420") + "".join(line(270 + i * 17, 312, 270 + i * 17, 418, "#7a7a80", 3) for i in range(5)) + rect(540, 330, 90, 130, "#3a2a22")
    b += rect(0, 455, W, 30, "#c9b890") + rect(0, 462, W, 8, "#00000030")
    b += vgrad(0, 485, W, H - 485, "#dcc698", "#b99a6c") + tufts(5, 520, 880, 14, "#a08850")
    # a stone bench along the wall with three convicts, a Hottentot on the right
    b += rect(60, 548, 470, 22, "#a89878") + rect(60, 570, 470, 70, "#8a7a5c") + rect(60, 570, 470, 10, "#00000030")
    for fx, kk in ((150, dict(coat="#8a7a5c")), (270, dict(coat="#6a6a60")), (380, dict(coat="#9a8a68"))):
        b += b13_black(fx, 648, .85, 1, sit=True, **kk)
    b += ell(740, 810, 330, 36, "#8a6a40", op(.35))
    # the old Negro lying on his elbow, face to the sun, bald head shining
    b += b13_lie(1010, 805, 1.0, b13_black, style="bald", coat="#7a7058", trousers="#5a5040", skin=BLK2)
    b += glow(760, 770, 110, "#fff2c0", .5)
    b += b13_black(1220, 700, .75, -1, skin=("#b88a5a", "#9a7048"), coat="#8a7e5e", trousers="#6a5a44")
    b += goncharov(1260, 860, 1.15, -1, arm=[(-30, 70), (-60, 90)]) + b13_missionary(1420, 860, 1.12, -1)
    b += b13_black(430, 850, 1.0, 1, coat="#9a8f70", arm=[(8, 50), (6, 100)]) + b13_black(540, 860, .95, 1, skin=BLK2, coat="#6a604c")
    b += b13_black(640, 700, .8, 1, skin=("#b88a5a", "#9a7048"), coat="#8a8268")
    b += b13_beam(1050, 760, 0, 800, .07)
    return b


def b13_young_convict_table():
    b = wall("#d7cbb0", "#e3d9c0", floor="#7a5a3a", fy=640)
    b += rect(1020, 130, 330, 300, "#5a3a22", 6) + rect(1036, 146, 298, 268, "#cfe2f0") + path("M1036 380 L1334 330 L1334 414 L1036 414 Z", "#9a8a62") + rect(1180, 146, 10, 268, "#5a3a22") + rect(1036, 260, 298, 8, "#5a3a22")
    b += b13_beam(1060, 560, 300, 900, .1)
    b += rect(150, 260, 210, 280, "#a67c52", 4) + rect(162, 272, 186, 254, "#5a3a22") + rect(172, 290, 166, 32, "#c8b078") + rect(172, 340, 166, 32, "#a8905a") + rect(172, 390, 166, 32, "#c8b078")
    b += table(780, 590, 640, 230, cloth="#f2ecdc")
    b += plate(620, 612) + plate(780, 620, "#9a5a2a") + plate(940, 610) + g(ell(0, 0, 70, 16, "#d9c8a0") + ell(0, -12, 50, 20, "#b86a30") + ell(-14, -28, 22, 12, "#c97a3c"), 780, 566) 
    b += rect(540, 570, 14, 40, "#5a8a50", 3) + rect(850, 566, 14, 44, "#8a3a40", 3) + cup(1000, 592, .9)
    # the handsome young black convict laying the table
    b += b13_black(1180, 840, 1.2, -1, skin=("#3a2418", "#2c1a12"), coat="#e8e0cc", trousers="#8a8070", wide=.9, arm=[(-34, 70), (-70, 78)], arm2=[(-20, 66), (-50, 98)])
    b += goncharov(330, 840, 1.1, 1, arm=[(26, 60), (56, 92)]) + mr_ben(520, 840, 1.1, 1, hair="#6a4a30", beard=None, arm=[(24, 70), (52, 84)])
    return b


def b13_carriage_gorge():
    b = sky_day("#5c8dc4", "#efe2c4", 520)
    b += cloud(1200, 150, 1.4) + cloud(300, 100, 1.0, o=.7)
    b += b13_ridge(560, 90, "#7a7a8e", 41, n=8) + b13_ridge(600, 330, "#9a9ab0", 42, n=10)
    b += path("M520 620 L700 470 Q950 430 1200 465 Q1450 440 1600 450 L1600 760 L520 760 Z", "#b9b898", e=op(.9)) + ell(1100, 470, 520, 30, "#f2e8cc", op(.5))
    b += path("M-80 900 L-80 130 L120 260 L300 190 L520 400 L700 560 L520 900 Z", "#6a5e68") + path("M-80 900 L-80 380 L200 470 L420 520 L560 720 L400 900 Z", "#7e6850")
    b += path("M520 900 L760 640 L1100 560 L1700 590 L1700 900 Z", "#b98a58") + path("M300 900 L700 720 L1100 640 L1700 700 L1700 900 Z", "#a87646")
    b += tufts(9, 640, 880, 24, "#c8b070") + b13_aloe(1450, 650, .9) + b13_aloe(120, 860, 1.3, False)
    for bx, by in ((560, 200), (640, 170), (720, 230), (1020, 260), (1110, 230)):
        b += path(f"M{bx} {by} q12 -14 24 0 q12 -14 24 0", "none", "#2a2430", 3)
    b += b13_cart(1000, 700, .6, 1, people=baron(-40, -24, 1, 1, sit=True) + posyet(40, -24, 1, 1, sit=True)) + horse(1230, 700, .5, 1) + horse(1290, 706, .5, 1, col="#4a3020")
    pe = zelyony(-30, -24, 1, 1, sit=True, arm=[(20, 20), (60, -30)]) + goncharov(50, -24, 1, 1, sit=True)
    b += b13_cart(520, 840, 1.0, 1, people=pe + b13_missionary(-110, -24, .9, 1, sit=True)) + horse(920, 840, .78, 1) + horse(1010, 848, .78, 1, col="#4a3020")
    return b


def b13_night_arrival():
    b = sky_night(520, seed=13, n=90)
    b += rect(0, 520, W, 380, "#0a0c14") + path("M0 560 Q400 520 800 546 T1600 530 L1600 900 L0 900 Z", "#10131c")
    for tx, th, sd in ((1180, 250, 3), (1330, 320, 4), (1480, 230, 5), (1060, 190, 6)):
        b += tree(tx, 600, th, trunk="#0c0a0a", leaf=("#0e1a18", "#141f1c", "#0a1412"), seed=sd)
    b += glow(560, 640, 520, "#ffc060", .5)
    b += path("M0 900 L400 640 L1000 640 L1600 900 Z", "#2a2418", e=op(.55))
    # the cart with the lantern; the passengers peering into the dark
    pe = baron(-50, -24, 1, 1, sit=True, arm=[(30, 40), (70, 14)]) + goncharov(40, -24, 1, 1, sit=True) + zelyony(-140, -24, 1, 1, sit=True, tilt=4)
    b += b13_cart(520, 800, 1.05, 1, people=pe, col="#4a3424", hood="#b8ae94")
    b += horse(960, 800, .78, 1, col="#3a2418") + horse(1055, 806, .78, 1, col="#2a1a12")
    b += vandyk(780, 770, 1.0, 1, arm=[(20, 50), (60, 30)], arm2=[(20, 50), (70, 40)]) + line(860, 700, 1110, 560, "#6a4a30", 4)
    b += line(830, 560, 830, 640, "#2a2018", 6) + glow(830, 640, 150, "#ffd88a", .8) + rect(818, 620, 24, 36, "#ffe3a0", 4)
    # a few windows far off, as small yellow points
    b += "".join(circ(x, y, 3.4, "#ffd27a") for x, y in ((1450, 590), (1520, 580)))
    return b


def b13_balcony_night():
    b = sky_night(560, seed=14, n=120)
    b += b13_ridge(560, 330, "#10162c", 51, n=7) + b13_ridge(600, 410, "#0a0e22", 52, n=9) + rect(0, 580, W, 320, "#0a0e1a")
    r = R(8)
    b += "".join(circ(r.uniform(40, 1500), r.uniform(620, 860), r.uniform(2, 3.6), "#d8e870", op(f"{r.uniform(.4, 1):.2f}")) for _ in range(34))
    b += rect(0, 760, 1120, 140, "#3a2818") + "".join(line(0, 760 + k * 28, 1120, 760 + k * 28, "#1e130b", 3, op(.7)) for k in range(5))
    b += rect(1120, 760, 480, 140, "#06070d") + "".join(path(f"M1120 {790 + k * 34} L1600 {790 + k * 34}", "none", "#1a1410", 5) for k in range(3))
    b += rect(0, 470, W, 18, "#5a3c24") + "".join(rect(60 + k * 90, 488, 14, 170, "#4a3020") for k in range(18)) + rect(0, 650, W, 20, "#5a3c24")
    for px in (30, 1560): b += rect(px - 18, 120, 36, 650, "#4a3020")
    b += glow(380, 640, 480, "#ffc873", .45) + table(380, 700, 220, 100, cloth="#6a4a30") + lamp(380, 700, .9, halo=False) + cup(310, 700, .8)
    b += goncharov(560, 820, 1.2, -1, sit=True, seat="#6a4a30", arm=[(20, 60), (50, 70)]) + posyet(180, 820, 1.2, 1, sit=True, seat="#6a4a30")
    b += b13_run(b13_gosh(1240, 805, 1.05, 1, coat="#1c1e2c", trousers="#12141e", shirt="#2a2c3a", hair="#0a0a10", arm=[(30, 40), (60, 20)]), 10, 1240, 805)
    return b


def b13_english_supper():
    b = wall("#8a6a44", "#7a5a38", floor="#3a2416", fy=620) + rect(0, 560, W, 60, "#00000030")
    b += glow(800, 300, 760, "#ffc873", .35)
    b += frame(110, 150, 190, 250) + frame(1320, 160, 170, 230, "#5a4a38")
    b += path("M560 70 L1040 70 L1080 130 L520 130 Z", "#3a2a20") + "".join(candle(600 + k * 100, 130, .5) for k in range(5))
    who = [(250, b13_ben_in, dict(arm=[(30, 40), (66, 14)])), (470, b13_doctor, {}), (690, posyet, {}), (910, goncharov, {}), (1130, baron, dict(arm=[(20, 70), (40, 100)])), (1340, zelyony, dict(tilt=14))]
    for x, fn, kk in who:
        b += fn(x, 705, 1.12, -1 if x > 800 else 1, sit=True, **kk)
    b += table(800, 585, 1400, 250, cloth="#f0ead8")
    b += g(ell(0, 0, 130, 24, "#e8e2d2") + ell(0, -12, 96, 30, "#8a3a26") + ell(-10, -26, 60, 14, "#a64a30"), 700, 578) + g(ell(0, 0, 110, 22, "#e8e2d2") + ell(0, -12, 82, 26, "#d78a8a") + ell(-14, -24, 40, 10, "#e8a0a0"), 1010, 584)
    b += g(ell(0, 0, 96, 18, "#e8e2d2") + ell(-24, -14, 34, 20, "#b8742c") + ell(26, -12, 32, 20, "#c4833a"), 400, 590) + g(ell(0, 0, 100, 18, "#e8e2d2") + ell(-24, -14, 34, 20, "#b8742c") + ell(30, -12, 32, 20, "#c4833a"), 1220, 592)
    for k, c in enumerate(("#6a2a20", "#3a5a30", "#c8a050", "#7a3a50", "#8a6a20", "#4a4a5a")):
        b += rect(560 + k * 46, 536, 14, 44, c, 3) + rect(564 + k * 46, 524, 6, 14, c)
    b += rect(1480, 420, 120, 250, "#5a3a22") + g(ell(0, 0, 50, 10, "#e8e2d2") + "".join(circ(-24 + i * 12, -10, 12, c) for i, c in enumerate(("#6a2a58", "#5a8a30", "#8a3a58", "#b8a030", "#6a2a58"))), 1540, 420)
    return b


def b13_morning_wake():
    b = rect(0, 0, W, 620, "#d9cdb0") + rect(0, 600, W, 20, "#00000020") + vgrad(0, 620, W, 280, "#8a6a44", "#5a4028") + "".join(line(0, 620 + k * 40, W, 620 + k * 40, "#3a2818", 3, op(.4)) for k in range(7))
    b += rect(1040, 110, 400, 360, "#5a3a22", 6) + vgrad(1056, 126, 368, 328, "#6ea0d4", "#f2e6c4")
    b += path("M1056 330 L1130 270 L1210 310 L1290 250 L1424 320 L1424 454 L1056 454 Z", "#7e8c6a") + rect(1056, 400, 368, 54, "#c8a870") + rect(1236, 126, 10, 328, "#5a3a22") + rect(1056, 280, 368, 8, "#5a3a22")
    b += horse(1330, 440, .17, -1) + horse(1280, 442, .15, -1, col="#4a3020") + hottentot(1370, 444, .17, -1)
    b += b13_beam(1060, 560, 130, 900, .13)
    # bed 1: Goncharov sitting up, sleepy; bed 2: Zelyony fast asleep
    b += b13_bed(40) + ell(130, 480, 70, 38, "#f6efe0") + goncharov(240, 575, 1.0, 1, sit=True, arm=[(24, 24), (50, -4)], tilt=-5)
    b += path("M60 540 C150 500 290 440 400 480 L400 596 L60 596 Z", "#c9c0aa") + path("M60 540 C150 500 290 440 400 480", "none", "#e8dec6", 8)
    b += b13_bed(450) + ell(540, 500, 70, 34, "#f6efe0") + circ(548, 478, 27, SKIN) + path("M522 474 C528 440 572 440 578 474 Z", "#8a6a40") + path("M456 536 C560 480 700 500 810 540 L810 596 L456 596 Z", "#8aa070") + path("M456 536 C560 480 700 500 810 540", "none", "#a8c090", 8)
    b += posyet(960, 860, 1.2, -1, arm=[(-30, 50), (-70, 28)], arm2=[(-12, 60), (-26, 100)]) + baron(1220, 860, 1.12, -1, arm=[(-24, 70), (-50, 100)])
    return b


def b13_capehouse(x, y, s=1.0, lit=False, wall_="#f1e8d2", roof="#c8b078"):
    """A white Cape-Dutch house with a curved gable and thatch; (x, y) = ground at its middle."""
    b = rect(-180, -150, 360, 150, wall_) + rect(-180, -150, 60, 150, "#000", 0, op(.07))
    b += path("M-200 -146 L-160 -206 L-70 -206 L-70 -146 Z M70 -146 L70 -206 L160 -206 L200 -146 Z", roof) + path("M-200 -146 L-160 -206 L160 -206 L200 -146", "none", "#9a8450", 5)
    b += path("M-72 -150 C-72 -200 -44 -204 -44 -236 C-44 -256 -20 -256 0 -274 C20 -256 44 -256 44 -236 C44 -204 72 -200 72 -150 Z", wall_) + rect(-14, -232, 28, 36, "#c8b890")
    for dx in (-150, -112, 82, 120):
        b += rect(dx, -112, 24, 56, "#ffc873" if lit else "#5a6a70") + rect(dx - 10, -112, 10, 56, "#4f7a4a") + rect(dx + 24, -112, 10, 56, "#4f7a4a")
    b += rect(-22, -88, 44, 88, "#4a3020") + rect(-34, -100, 68, 12, "#e8dfc8") + rect(-40, 0, 80, 10, "#cfc3a4")
    return g(b, x, y, s)


def b13_face(x, y, s=1.0, flip=-1, skin=BLK):
    return g(tint(head(0, 0, "#120e0c", "short"), *skin), x, y, s, flip)


def b13_river_bed_ride():
    b = sky_day("#6aa0d2", "#f0e6cc", 460) + cloud(300, 130, 1.3, o=.8) + cloud(1300, 190, 1.0, o=.7)
    b += b13_mtns(340, 71) + vgrad(0, 440, W, 460, "#9aa468", "#b3a05c")
    b += tufts(3, 470, 880, 44, "#c8bc70") + tufts(4, 470, 700, 24, "#6a7a40")
    b += path("M-100 920 L420 720 Q800 560 1500 500 L1700 500 L1700 566 Q1180 610 900 720 L500 920 Z", "#e6d2a8") + path("M-100 920 L420 720 Q800 560 1500 500", "none", "#c8b080", 6)
    b += "".join(ell(x, y, r, r * .5, "#b9a888") for x, y, r in ((300, 840, 14), (560, 780, 10), (760, 700, 8), (1000, 640, 9), (240, 800, 9), (900, 680, 7)))
    b += ell(1260, 480, 46, 14, "#ffffff", op(.5)) + ell(1274, 440, 34, 40, "#ffffff", op(.4)) + ell(1300, 380, 50, 52, "#ffffff", op(.28))
    b += b13_poplar(1380, 520, 150, 2) + b13_poplar(1430, 522, 120, 3) + b13_oak(1560, 530, 110, 5)
    # horsemen riding ahead along the dry bed, two carts following
    b += b13_rider(1040, 650, .36, posyet, 1) + b13_rider(1130, 640, .34, baron, 1) + b13_rider(960, 668, .38, b13_gosh, 1)
    pe = goncharov(30, -24, 1, 1, sit=True) + zelyony(-60, -24, 1, 1, sit=True, arm=[(20, 20), (60, -30)])
    b += b13_cart(430, 840, .78, 1, people=pe) + horse(760, 836, .6, 1) + horse(830, 842, .6, 1, col="#4a3020")
    b += b13_cart(620, 740, .46, 1, people=b13_doctor(-10, -24, 1, 1, sit=True) + b13_missionary(70, -24, 1, 1, sit=True)) + horse(840, 738, .34, 1) + horse(880, 742, .34, 1, col="#4a3020")
    return b


def b13_hot_spring():
    b = sky_day("#6aa0d2", "#f2e8cc", 440) + cloud(1200, 120, 1.1, o=.7)
    b += b13_mtns(300, 81) + vgrad(0, 430, W, 470, "#7a9a50", "#8f9a58")
    b += tufts(6, 470, 880, 50, "#b4b868")
    for k, (x, h) in enumerate(((120, 260), (190, 220), (1380, 280), (1460, 240), (1540, 220))):
        b += b13_poplar(x, 560 + (k % 2) * 6, h, k + 1)
    b += b13_oak(300, 560, 180, 8) + b13_oak(1250, 556, 170, 9)
    b += rect(560, 450, 160, 90, "#d8c8a0") + path("M540 452 L640 400 L740 452 Z", "#a8884c") + rect(620, 490, 34, 50, "#3a2a1c") + horse(900, 560, .18, -1) + horse(940, 562, .16, -1, col="#4a3020")
    # the steam trail along the valley
    b += path("M960 560 Q820 520 640 540 T300 500", "none", "#ffffff", 14, op(.28)) + "".join(ell(300 + k * 90, 500 - (k % 3) * 8, 60, 16, "#ffffff", op(.28)) for k in range(7))
    # the round basin in the foreground, steam rising
    b += ell(780, 790, 290, 70, "#8a8a84") + ell(780, 780, 262, 56, "#b9bdb4") + ell(780, 782, 240, 46, "#6aa0a0") + ell(760, 778, 170, 28, "#8fc0bc", op(.6))
    b += "".join(ell(700 + k * 50, 700 - k * 40, 60 + k * 14, 26 + k * 4, "#ffffff", op(.4 - k * .04)) for k in range(7))
    b += "".join(ell(860 - k * 30, 690 - k * 34, 50 + k * 12, 22 + k * 3, "#ffffff", op(.34 - k * .04)) for k in range(6))
    b += b13_run(goncharov(420, 800, 1.2, 1, arm=[(20, 90), (50, 168)]), 12, 420, 800)
    b += zelyony(1180, 740, 1.0, -1, arm=[(-30, 60), (-56, 30)]) + circ(1124, 740 - 262 + 30 - 6, 11, "#e8c84a") + b13_doctor(1380, 740, 1.0, -1, arm=[(-30, 66), (-30, 120)])
    b += baron(150, 700, .9, 1)[:0]
    return b


def b13_doctors_house():
    b = wall("#d9c9a4", "#e4d8b8", floor="#6a4a2e", fy=650)
    b += glow(1000, 330, 700, "#ffc873", .3)
    # shelves with the natural-history collection: boxed insects, shells, a stuffed bird
    b += rect(60, 150, 360, 380, "#5a3a22", 4) + rect(72, 162, 336, 356, "#8a6a42")
    for yy in (162, 270, 380):
        b += rect(72, yy + 98, 336, 8, "#5a3a22")
    for k in range(4):
        b += rect(86 + k * 80, 176, 66, 80, "#e8dfc8") + "".join(circ(96 + k * 80 + (j % 3) * 20, 196 + (j // 3) * 22, 5, c) for j, c in enumerate(("#c8402c", "#2a4a8a", "#e8b030", "#3a6a3a", "#8a3a8a", "#d8d8d0")))
    b += "".join(ell(110 + k * 70, 360, 26, 18, c) for k, c in enumerate(("#e8c8b0", "#d8a890", "#f0dcc8", "#c89878"))) + ell(120, 470, 34, 22, "#6a5a48") + circ(150, 436, 14, "#6a5a48") + path("M152 430 L172 436 L152 440 Z", "#c88a2c")
    b += rect(260, 400, 120, 94, "#a07850") + ell(320, 420, 40, 24, "#c8a878") + ell(320, 456, 40, 24, "#b89868")
    # the twining aloe root round the wall, two years' growth
    b += path("M520 120 C600 170 700 130 800 190 C900 250 1020 150 1150 230 C1260 300 1320 220 1480 280 C1540 304 1560 350 1500 400 C1400 450 1300 400 1200 470 C1100 530 1000 470 900 520", "none", "#5f8a50", 14)
    b += "".join(path(f"M{x} {y} q18 -26 44 -22 M{x} {y} q-6 -30 16 -46", "none", "#7aa860", 7) for x, y in ((640, 150), (820, 200), (1010, 210), (1210, 262), (1370, 276), (1470, 360), (1300, 420), (1090, 506))) + circ(516, 120, 8, "#2a2a2a")
    b += table(900, 660, 760, 180, cloth="#7a2a30")
    b += g(rect(-10, -80, 20, 80, "#6a2030", 4) + rect(-16, -110, 32, 34, "#6a2030", 6), 700, 660) + "".join(g(path("M-12 -40 L12 -40 L8 0 L-8 0 Z", "#f0eee8", e=op(.85)) + ell(0, -26, 8, 5, "#8a2030"), 780 + k * 54, 660) for k in range(3))
    b += rect(940, 614, 90, 36, "#8a5a32", 4) + "".join(line(954 + k * 14, 620, 954 + k * 14, 640, "#c88a3a", 5) for k in range(5)) + lamp(1170, 660, .8, shade="#c8603c")
    b += b13_doctor(1260, 770, 1.15, -1, coat="#6a4a34", hair="#8a8a86", arm=[(-30, 60), (-70, 70)]) + b13_doctor(740, 790, 1.15, 1, arm=[(26, 60), (68, 72)])
    b += path("M796 520 q22 -10 24 12 q-16 10 -28 -4 Z", "#6f9a58") + g(path("M0 0 q18 -10 40 -6 q-14 12 -34 14 Z", "#6f9a58") + path("M6 -2 q-12 14 -4 30", "none", "#8a7a5a", 5), 788, 520)[:0]
    b += goncharov(420, 800, 1.15, 1, arm=[(26, 60), (56, 70)]) + zelyony(1000, 840, 1.15, -1)[:0]
    return b


def b13_banquet_room(window=True):
    b = wall("#7e5c3c", "#6e4e30", floor="#3a2416", fy=620)
    b += glow(800, 260, 800, "#ffc873", .4)
    b += path("M440 60 L1160 60 L1200 120 L400 120 Z", "#3a2a20") + "".join(candle(470 + k * 90, 122, .5) for k in range(9))
    if window:
        b += rect(1180, 150, 330, 400, "#2a1a14", 6) + rect(1196, 166, 298, 368, "#0b0f1c")
        b += "".join(rect(1196, 170 + k * 22, 298, 9, "#5a4a30", 0, op(.95)) for k in range(16))
    return b


def b13_dinner_songs():
    b = b13_banquet_room()
    # faces peeping through the jalousie from the street
    for fx, fy, sk in ((1260, 330, BLK), (1340, 300, BLK2), (1420, 336, MUL), (1310, 420, BLK2), (1400, 430, BLK)):
        b += b13_face(fx, fy, .7, -1, sk)
    b += "".join(rect(1196, 170 + k * 22, 298, 5, "#5a4a30", 0, op(.9)) for k in range(16)) + rect(1180, 150, 330, 14, "#2a1a14") + rect(1180, 540, 330, 14, "#2a1a14")
    b += piano(250, 620, 1.0)[:0] + piano(150, 640, 1.05) + posyet(300, 640, 1.1, -1, sit=True, seat="#3a2418", arm=[(40, 50), (70, 20)])
    for x, fn, kk in ((560, b13_doctor, {}), (1090, baron, dict(arm=[(20, 70), (40, 100)])), (920, goncharov, {}), (1020, b13_gosh, {})):
        b += fn(x, 720, 1.1, -1 if x > 800 else 1, sit=True, **kk)
    b += b13_ben_in(730, 650, 1.18, 1, arm=[(30, 20), (56, -40)], arm2=[(-8, 60), (4, 110)])
    b += table(800, 600, 1200, 230, cloth="#f0ead8")
    b += g(ell(0, 0, 90, 16, "#e8e2d2") + ell(-16, -12, 34, 20, "#b8742c") + ell(24, -10, 30, 18, "#c4833a"), 480, 612) + g(ell(0, 0, 90, 16, "#e8e2d2") + ell(0, -14, 48, 20, "#d08a50"), 1010, 616)
    b += "".join(rect(600 + k * 52, 566, 14, 46, c, 3) for k, c in enumerate(("#6a2a20", "#3a5a30", "#c8a050", "#6a2a20"))) + "".join(cup(1130 + k * 36, 606, .6) for k in range(2))
    return b


def b13_weinert():
    b = b13_banquet_room(window=False)
    b += frame(160, 150, 200, 260) + frame(1240, 170, 190, 240, "#5a4a38")
    # Weinert, the old lame half-Russian, in the middle: tearful, handkerchief at his cheek
    wein = man(0, 0, 1.0, 1, coat="#7a6a54", trousers="#4a4036", hair="#b8b0a0", style="bald", wide=1.0, shirt="#e0d8c0", sit=True, tilt=6, arm=[(26, 40), (22, -26)])
    wein += ell(36, -208, 4, 8, "#9cc8e8") + rect(18, -250, 14, 12, "#f4f0e4", 3)
    b += g(wein, 760, 740, 1.35, 1)
    for x, fn, kk in ((330, goncharov, dict(arm=[(14, 70), (30, 110)])), (1170, baron, dict(arm=[(-10, 70), (-30, 110)])), (1440, zelyony, dict(tilt=-6))):
        b += fn(x, 760, 1.3, -1 if x > 760 else 1, sit=True, **kk)
    b += table(800, 640, 1500, 240, cloth="#f0ead8")
    b += g(ell(0, 0, 100, 16, "#e8e2d2") + ell(-14, -12, 38, 20, "#b8742c"), 520, 652) + "".join(cup(980 + k * 40, 646, .7) for k in range(3))
    b += "".join(g(path("M-10 -50 L10 -50 L7 -4 L-7 -4 Z", "#f0eee8", e=op(.85)) + ell(0, -26, 7, 14, "#8a2030"), 660 + k * 50, 650) for k in range(4))
    b += line(1080, 640, 1030, 850, "#3a2418", 9) + path("M1030 850 q-10 12 14 12", "none", "#3a2418", 9)
    b += glow(820, 640, 340, "#ffd890", .35)
    return b


def b13_ben_bushes():
    b = sky_day("#5f98cc", "#f2e6c8", 480) + cloud(420, 110, 1.2, o=.8) + cloud(1230, 200, .9, o=.7)
    b += b13_mtns(330, 91) + b13_veld(470, 5, "#c2a060", "#8a6a3a")
    b += g(path("M-260 0 Q-240 -250 -60 -290 Q60 -310 130 -250 Q260 -190 270 0 Z", "#8a7a68") + "".join(ell(x, y, r, r * .7, "#556a3a") for x, y, r in ((-120, -190, 52), (-10, -250, 60), (110, -200, 54), (190, -100, 44), (-190, -90, 46))), 1230, 540, .5)
    b += tufts(8, 560, 880, 40, "#d4c070")
    # the stopped cart with Vandyk on the left, the Hottentot boy behind
    b += b13_cart(300, 800, .9, 1, people=zelyony(-10, -24, 1, 1, sit=True, arm=[(20, 40), (50, 10)]) + b13_missionary(-110, -24, .9, 1, sit=True)) + horse(620, 796, .66, 1) + horse(690, 802, .66, 1, col="#4a3020")
    b += vandyk(560, 790, .9, 1)
    b += b13_rider(90, 800, .5, hottentot, 1)[:0]
    # Ben dashing into the bushes, the others racing after him
    b += b13_run(mr_ben(980, 800, 1.05, 1, arm=[(40, 60), (60, 120)], arm2=[(-30, 40), (-40, 100)]), 14, 980, 800)
    b += b13_run(posyet(850, 780, .98, 1, arm=[(30, 60), (60, 70)]), 12, 850, 780) + b13_run(baron(760, 770, .95, 1), 10, 760, 770) + b13_run(goncharov(640, 770, .95, 1, arm=[(20, 70), (40, 40)]), 8, 640, 770)
    # the dense bushes at the right and the grass in front
    b += "".join(ell(x, y, r, r * .8, c) for x, y, r, c in ((1280, 760, 120, "#3f5a2c"), (1420, 780, 140, "#4a6a34"), (1530, 740, 110, "#35502a"), (1350, 700, 100, "#4a6a34"), (1180, 800, 100, "#3f5a2c")))
    b += tufts(12, 780, 890, 40, "#d4c070") + b13_aloe(90, 860, 1.0, False)
    return b


def b13_convict_road():
    b = sky_day("#5f98cc", "#f4e8cc", 440) + cloud(1200, 140, 1.2, o=.8)
    b += b13_ridge(540, 100, "#8a6a56", 101, n=8) + b13_ridge(600, 220, "#a8805a", 102, n=6)
    # a ravine with a marsh at the bottom, tiny men searching it in the distance
    b += path("M0 560 L500 520 L700 600 L0 640 Z", "#4a5a3a") + path("M0 600 L620 580 L700 600 L0 660 Z", "#6a7a4a") + "".join(line(40 + k * 60, 600, 30 + k * 60, 570, "#8a9a58", 4) for k in range(9))
    b += "".join(b13_black(150 + k * 130, 640 - (k % 2) * 8, .26, 1, coat="#8a7a5c") for k in range(4))
    b += vgrad(0, 640, W, 260, "#caa870", "#a07a48") + path("M0 900 L760 650 L900 650 L1600 900 Z", "#dcc79a") + tufts(11, 680, 890, 24, "#b49a58")
    b += path("M0 900 L760 650 L820 650 L400 900 Z", "#b88c58", e=op(.4))
    # the convict gang: bare-headed, picks and barrows, soldiers with loaded rifles
    for x, y, s, fl in ((1000, 760, .74, 1), (1170, 770, .8, -1), (1300, 800, .86, 1), (1450, 770, .8, -1)):
        b += b13_run(b13_black(x, y, s, fl, arm=[(30, 70), (46, 130)], arm2=[(10, 70), (16, 120)]), 10 * fl, x, y)
        b += line(x + 40 * fl * s, y - 90 * s, x + 90 * fl * s, y + 6, "#4a3020", 7) + line(x + 80 * fl * s, y - 18, x + 100 * fl * s, y + 8, "#7a7a82", 8)
    b += b13_soldier(880, 700, .72, 1) + b13_soldier(1560, 700, .66, -1)
    b += b13_cart(250, 860, .8, 1, people=goncharov(10, -24, 1, 1, sit=True, arm=[(24, 40), (50, 20)]) + baron(-80, -24, 1, 1, sit=True)) + horse(570, 856, .62, 1) + horse(630, 862, .62, 1, col="#4a3020")
    return b


def b13_bridge_blast():
    b = sky_day("#5f98cc", "#efe2c4", 720) + b13_ridge(720, 470, "#9a9ab0", 131, n=7)
    b += path("M-50 900 L-50 80 L260 60 L420 180 L520 460 L600 900 Z", "#7a6a60") + path("M1650 900 L1650 90 L1380 120 L1160 300 L1060 520 L1000 900 Z", "#6a5a52")
    b += path("M-50 380 L420 480 L400 900 L-50 900 Z", "#8a7466", e=op(.8)) + path("M1650 400 L1150 500 L1160 900 L1650 900 Z", "#7a665a", e=op(.8))
    b += rect(480, 700, 640, 200, "#8aa8b0") + path("M480 700 Q800 680 1120 700 L1120 760 Q800 740 480 760 Z", "#a8c4c8", e=op(.6))
    # timber bridge scaffolding half built
    for k in range(7):
        b += line(540 + k * 90, 480, 540 + k * 90, 760, "#6a4a2c", 12)
    b += rect(500, 460, 620, 24, "#8a6a40") + rect(500, 560, 620, 16, "#7a5a36") + "".join(line(540 + k * 90, 480, 630 + k * 90, 570, "#6a4a2c", 8) for k in range(6))
    b += rect(520, 440, 300, 22, "#a8825a")
    # the blast at the right: dust plume and flying stones
    b += glow(1200, 600, 220, "#fff0c0", .6) + path("M1100 640 C1080 560 1160 500 1180 420 C1200 330 1280 300 1300 400 C1330 480 1360 540 1330 640 Z", "#c8b8a0", e=op(.8)) + path("M1130 640 C1130 580 1190 540 1210 470 C1230 420 1270 430 1280 480 C1300 540 1310 590 1290 640 Z", "#e8dcc4", e=op(.8))
    b += "".join(ell(x, y, r, r * .8, "#5a4a3c") for x, y, r in ((1120, 400, 14), (1260, 330, 12), (1340, 420, 16), (1060, 480, 11), (1380, 520, 12), (1200, 280, 10)))
    # convicts crouching behind stones and stumps, watching
    for x, y, fl in ((700, 830, 1), (780, 835, -1), (870, 830, 1), (950, 826, -1), (1030, 830, 1)):
        b += ell(x + 40 * fl, y - 20, 56, 38, "#7a6c60") + b13_black(x, y, .5, fl, sit=True, coat="#8a7e66")
    b += mr_ben(250, 870, 1.0, 1, arm=[(30, 60), (60, 40)]) + goncharov(420, 880, 1.1, 1, arm=[(26, 60), (40, 40)]) + b13_missionary(130, 880, 1.0, 1)
    return b


def b13_photo_group():
    b = vgrad(0, 0, W, 640, "#6ea0d4", "#e8dcc0")
    b += path("M-50 420 L-50 60 Q200 20 460 90 Q620 150 600 420 Z", "#7a6a5c") + path("M-50 420 L-50 200 Q200 160 400 220 L560 420 Z", "#8e7a68", e=op(.8)) + b13_ridge(470, 160, "#9a7a5a", 111, n=7)[:0]
    b += path("M640 420 L760 220 L1000 140 L1300 200 L1650 120 L1650 420 Z", "#8a6a50") + b13_oak(1400, 500, 220, 7)
    b += rect(60, 380, 620, 220, "#efe7d2") + rect(40, 360, 660, 28, "#8a5a3a") + rect(380, 440, 70, 160, "#3a2a22") + rect(150, 440, 60, 56, "#3a3a44")
    b += rect(0, 600, W, 300, "#d8c49a") + vgrad(0, 600, W, 300, "#dcc698", "#b99a6c") + tufts(14, 640, 880, 20, "#a08850")
    # the two idlers smoking on the rock above the lodge
    b += goncharov(200, 365, .46, 1, arm=[(20, 40), (36, 10)]) + baron(300, 372, .44, 1, arm=[(20, 40), (36, 10)])
    b += path("M230 150 Q214 120 236 100 Q250 80 232 58", "none", "#ffffff", 5, op(.6)) + path("M320 154 Q304 126 326 104 Q340 84 322 62", "none", "#ffffff", 5, op(.6))
    # the posed group of convicts, three rows
    xs_back = (780, 880, 980, 1080, 1180)
    for k, x in enumerate(xs_back):
        b += b13_black(x, 660, .8, 1 if k % 2 else -1, coat=("#8a7a5c", "#7a7a68", "#9a8a68")[k % 3], skin=(BLK, BLK2)[k % 2])
    for k, x in enumerate((730, 840, 950, 1060, 1170, 1270)):
        b += b13_black(x, 740, .9, -1 if k < 3 else 1, coat=("#9a8a68", "#6a6a60", "#8a7a5c")[k % 3], skin=(BLK2, BLK)[k % 2], sit=False)
    b += hottentot(790, 840, 1.0, 1, sit=False) + b13_black(920, 850, 1.0, -1, coat="#9a8f70") + b13_black(1050, 848, 1.0, 1, skin=BLK2, coat="#7a6e56") + hottentot(1180, 846, 1.0, -1, coat="#7a7a68")
    b += mr_ben(1380, 860, 1.1, -1) + b13_missionary(1500, 860, 1.08, -1) + mr_ben(1290, 790, .85, -1, hair="#6a4a30", beard=None)[:0]
    # the camera on a tripod and Goshkevich under the black cloth
    cam = g(rect(-40, -40, 80, 60, "#6a4a2c", 4) + rect(-20, -34, 40, 40, "#c8a850") + circ(0, -10, 16, "#1a1a20") + circ(0, -10, 8, "#7a9ab0") + path("M-44 -44 L-70 -150 L60 -150 L44 -44 Z", "#1a1a1f"), 0, 0)
    cam = line(-50, 0, -30, -200, "#4a3220", 8) + line(50, 0, 30, -200, "#4a3220", 8) + line(0, 0, 0, -200, "#4a3220", 8) + g(cam, 0, -230)
    b += g(cam, 400, 860, 1.0) + b13_gosh(560, 860, 1.0, -1, arm=[(-30, 60), (-60, 90)])
    return b


def b13_daughters_dogs():
    b = wall("#9a7a54", "#8a6a44", floor="#4a3220", fy=650)
    b += glow(800, 300, 760, "#ffc873", .3)
    # the glass case with the small fossil skeletons of reptiles
    b += rect(1260, 160, 280, 380, "#4a2e1c", 4) + rect(1274, 174, 252, 352, "#cfe0e4", 2, op(.5)) + rect(1274, 350, 252, 8, "#4a2e1c")
    b += "".join(path(f"M{1290 + k*8} {260 + k*3} q50 -30 90 6 q40 20 100 -16 M{1310 + k*10} {280} l0 18 M{1340 + k*10} {290} l0 18 M{1370 + k*10} {288} l0 18", "none", "#e8dcc0", 4) for k in range(2))
    b += path("M1290 450 q40 -30 90 6 q30 18 80 -8", "none", "#e8dcc0", 5) + circ(1500, 440, 12, "#e8dcc0")
    b += frame(110, 160, 170, 220) + frame(330, 180, 120, 160, "#5a4a38")
    # the sofa and the four mature "Africans" with lapdogs on their knees and at their feet
    b += rect(430, 360, 640, 250, "#5a2a34", 20) + rect(400, 480, 700, 130, "#6e3440", 20)
    wom = [(520, "#3a3a4a", "#c8c0b0", dict(wide=1.0)), (680, "#b8708a", "#6a4a30", dict(wide=1.1)), (850, "#4f6f9c", "#5a3a24", {}), (1000, "#5f8a5a", "#8a6a40", {})]
    for x, col, hr, kk in wom:
        b += woman(x, 640, 1.18, 1, dress=col, hair=hr, style="bun", sit=True, **kk)
    b += b13_dog(570, 590, .7, 1) + b13_dog(790, 600, .6, -1, col="#d8b890") + b13_dog(1060, 770, 1.0, -1, col="#f0e8d8") + b13_dog(440, 770, .9, 1, col="#8a6a48") + b13_dog(700, 800, .8, 1, col="#2a2a30") + b13_cat(960, 600, .7, -1) + b13_cat(300, 790, .9, 1, col="#d8c8a8")
    b += rug(760, 820, 420, "#6e2a2c")
    b += b13_ben_in(1180, 860, 1.12, -1, arm=[(-30, 60), (-66, 36)])
    b += goncharov(250, 860, 1.12, 1, tilt=8, arm=[(24, 60), (46, 70)])
    return b


def b13_paarl_horse():
    b = sky_day("#6aa0d2", "#f6dfae", 560) + glow(1250, 220, 420, "#ffe0a0", .5)
    b += path("M300 520 Q420 330 640 350 Q820 330 900 470 L1000 520 Z", "#9a8a8a") + path("M900 520 Q1060 300 1260 340 Q1420 330 1500 520 Z", "#8a7a7c") + path("M0 540 Q200 400 420 460 L520 540 Z", "#6a7a58")
    b += vgrad(0, 500, W, 400, "#9aa868", "#9a8a50") + tufts(21, 520, 880, 44, "#c8bc70")
    b += b13_oak(220, 620, 230, 3) + b13_oak(1460, 600, 260, 4) + b13_oak(1230, 590, 190, 6)
    b += b13_capehouse(760, 640, 1.3, wall_="#f4e6c6")
    # the English host in the door, arms folded, silent; the 'ma' and the second daughter on the stoop
    b += englishman(700, 640, 1.0, 1, hat=False, coat="#3a3a42", hair="#8a8a86", wide=.85, arm=[(10, 60), (28, 80)], arm2=[(0, 60), (24, 76)]) + woman(900, 640, 1.0, -1, dress="#6a5a8a", hair="#8a7a6a", wide=1.2) + woman(1010, 640, .96, -1, dress="#c0708a", hair="#5a3a24")
    # the fence and the meadow horse; Vandyk leaning on the fence looking at it
    b += rect(0, 700, 520, 12, "#6a4a2c") + "".join(rect(20 + k * 90, 670, 12, 120, "#5a3a22") for k in range(6)) + rect(0, 740, 520, 10, "#6a4a2c")
    b += horse(300, 690, .5, 1, col="#d8d4c8")[:0] + horse(400, 560, .36, -1, col="#e0dccf")
    b += vandyk(560, 830, 1.15, -1, arm=[(-20, 80), (-50, 100)], arm2=[(-22, 74), (-46, 96)])
    b += b13_cart(1160, 850, .9, 1, people=goncharov(20, -24, 1, 1, sit=True) + zelyony(-80, -24, 1, 1, sit=True, tilt=8)) 
    return b


def b13_stellenbosch_evening():
    b = vgrad(0, 0, W, 560, "#303a68", "#c0657a", "#f4b06a") + glow(300, 520, 520, "#ffb870", .5)
    b += b13_ridge(560, 280, "#4a4468", 121, n=8) + rect(0, 560, W, 340, "#3a3240") + vgrad(0, 590, W, 310, "#6a5042", "#2a2028")
    b += b13_oak(80, 620, 300, 11) + b13_oak(1520, 610, 320, 12)
    # our inn at the left, lit; across the street a house with a balcony and a family sitting out
    b += b13_capehouse(360, 640, 1.2, lit=True) + glow(360, 540, 320, "#ffc873", .45)
    b += b13_capehouse(1230, 640, 1.15, lit=True, wall_="#e8dcc0") + rect(1060, 450, 340, 14, "#4a3020") + rect(1060, 460, 340, 120, "#00000000") + "".join(rect(1070 + k * 40, 464, 8, 86, "#4a3020") for k in range(8)) + rect(1060, 548, 340, 12, "#4a3020")
    b += glow(1230, 510, 240, "#ffc873", .5) + woman(1120, 560, .46, -1, dress="#5a4a8a", hair="#5a3a24", sit=True) + b13_ben_in(1230, 560, .44, -1, sit=True, coat="#2a2a30", beard=None) + child(1310, 560, 1.0, -1, col="#a8484a") + woman(1370, 560, .44, -1, dress="#8a3a4a", hair="#8a6a40", sit=True)
    b += rect(0, 640, W, 8, "#00000030")
    # the mulatto servant with a candle on the inn steps; the party arrives noisily
    b += g(tint(woman(0, 0, 1.0, 1, dress="#c0402c", hair="#120e0c", style="bun", wide=1.35, arm=[(20, 60), (50, 40)]), *MUL), 430, 700, 1.15)
    b += glow(500, 480, 140, "#ffd88a", .8) + rect(492, 470, 10, 34, "#f4efe2", 2) + path("M497 450 C506 462 502 468 497 470 C492 468 490 460 497 450 Z", "#ffd04a")
    b += b13_cart(880, 860, .95, 1, people=zelyony(30, -24, 1, 1, sit=True, arm=[(20, 20), (60, -30)]) + goncharov(-60, -24, 1, 1, sit=True)) + horse(1240, 856, .7, 1) + horse(1330, 862, .7, 1, col="#4a3020")
    b += b13_run(baron(660, 840, 1.05, 1, arm=[(30, 60), (60, 50)]), 4, 660, 840) + b13_black(1000, 800, 0.1, 1)[:0]
    return b


SCENES_13 = [
    ("IV", 222, "1301_prison_yard_old_negro_in_sun", b13_prison_yard),
    ("IV", 223, "1302_young_convict_lays_table", b13_young_convict_table),
    ("IV", 224, "1303_carriage_out_of_the_gorge", b13_carriage_gorge),
    ("IV", 225, "1304_snake_hill_slangenhoek", _h("b13_snake_hill")),
    ("IV", 226, "1305_night_arrival_oester", b13_night_arrival),
    ("IV", 227, "1306_balcony_in_the_warm_night", b13_balcony_night),
    ("IV", 228, "1307_english_supper", b13_english_supper),
    ("IV", 230, "1308_morning_visits_wake", b13_morning_wake),
    ("IV", 232, "1309_worcester_clean_street", _h("b13_worcester_street")),
    ("IV", 236, "1310_judges_old_garden", _h("b13_judges_garden")),
    ("IV", 238, "1311_riding_the_river_bed", b13_river_bed_ride),
    ("IV", 239, "1312_hot_spring_steam", b13_hot_spring),
    ("IV", 242, "1313_doctors_little_house_aloe", b13_doctors_house),
    ("IV", 245, "1314_dinner_with_songs", b13_dinner_songs),
    ("IV", 247, "1315_weinert_weeps", b13_weinert),
    ("IV", 248, "1316_secretary_bird_in_the_veld", _h("b13_secretary_bird")),
    ("IV", 250, "1317_ben_runs_into_the_bushes", b13_ben_bushes),
    ("IV", 252, "1318_convict_gangs_along_the_road", b13_convict_road),
    ("IV", 253, "1319_bridge_blast", b13_bridge_blast),
    ("IV", 254, "1320_the_photograph_group", b13_photo_group),
    ("IV", 256, "1321_night_snake_on_the_door", _h("b13_snake_on_door")),
    ("IV", 258, "1322_bens_daughters_and_lapdogs", b13_daughters_dogs),
    ("IV", 260, "1323_paarl_vandyk_checks_the_horse", b13_paarl_horse),
    ("IV", 262, "1324_stellenbosch_evening", b13_stellenbosch_evening),
]

PART_ART_13 = {}

FIGURES_13 = [
    {"part": "IV", "after": 223, "art": "1301_prison_yard_old_negro_in_sun", "caption": "The old man in the prison yard, face to the sun", "caption_ru": "Старик негр во дворе тюрьмы, лицом к солнцу"},
    {"part": "IV", "after": 239, "art": "1312_hot_spring_steam", "caption": "The hot spring: steam from the grass, and an egg that will not cook", "caption_ru": "Горячий источник: пар из травы, и яйцо, которое не варится"},
    {"part": "IV", "after": 253, "art": "1319_bridge_blast", "caption": "A blast at the bridge in Ben's gorge", "caption_ru": "Взрыв у моста в ущелье Бена"},
    {"part": "IV", "after": 258, "art": "1322_bens_daughters_and_lapdogs", "caption": "Mr Ben's daughters and their lapdogs", "caption_ru": "Дочери мистера Бена и их собачонки"},
]

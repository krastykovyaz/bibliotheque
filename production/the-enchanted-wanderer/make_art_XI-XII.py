#!/usr/bin/env python3
"""Pictures for chapters XI and XII of The Enchanted Wanderer: Dido, the tavern, the magnetiser, the 'cure', the night at the fair, the vision of the goblins.
Run from the book folder:  ../pipeline/.venv/bin/python make_art_XI-XII.py"""
import os, re
from art_common import *
import artlib

os.makedirs("art", exist_ok=True)


# ---------------------------------------------------------------- own helpers
def hp(x, y, s, flip, a, tall=1.0, sit=False):
    """Absolute position of a man()'s hand for an arm point a = (dx, dy)."""
    hip = -100 if sit else -140 * tall
    sh = hip - 122 * tall
    return x + flip * s * a[0], y + s * (sh + a[1])


def logwall(fy=640, col="#7a5634", seam="#4a321e", seed=1, floor="#4a3222"):
    r = R(seed)
    b = rect(0, 0, W, fy, col)
    for i, yy in enumerate(range(0, fy, 46)):
        b += rect(0, yy, W, 46, r.choice(["#00000000", "#0000000c", "#ffffff08", "#0000001a"]))
        b += line(0, yy + 44, W, yy + 44, seam, 5, op(.8)) + line(0, yy + 6, W, yy + 6, "#ffffff", 2, op(.07))
        for _ in range(3):
            xx = r.uniform(0, W)
            b += ell(xx, yy + 22, 9, 6, seam, op(.35))
    b += rect(0, fy - 8, W, 10, "#2a1a10")
    b += vgrad(0, fy, W, H - fy, floor, "#1a0f0a") + "".join(line(800 + (x - 800) * .5, fy, x, H, "#000", 3, op(.25)) for x in range(-700, 2400, 140))
    return b


def icon(x, y, w=150, h=190, lampada=True):
    """An icon of the Mother of God in the corner (no lettering), with a red icon-lamp under it."""
    b = rect(x - 8, y - 8, w + 16, h + 16, "#3a2414", 4) + rect(x, y, w, h, "#c89a46") + rect(x + 10, y + 10, w - 20, h - 20, "#d8aa52")
    cx = x + w / 2
    b += circ(cx, y + h * .36, w * .24, "#f2cf6a") + path(f"M{cx - w*.32:.0f} {y + h - 10:.0f} C{cx - w*.3:.0f} {y + h*.4:.0f} {cx - w*.2:.0f} {y + h*.18:.0f} {cx:.0f} {y + h*.18:.0f} "
                                                        f"C{cx + w*.2:.0f} {y + h*.18:.0f} {cx + w*.3:.0f} {y + h*.4:.0f} {cx + w*.32:.0f} {y + h - 10:.0f} Z", "#7a2230")
    b += ell(cx, y + h * .38, w * .1, w * .13, "#c89470") + path(f"M{cx - w*.13:.0f} {y + h*.3:.0f} Q{cx:.0f} {y + h*.2:.0f} {cx + w*.13:.0f} {y + h*.3:.0f}", "none", "#5a1822", 6)
    b += ell(cx + w * .08, y + h * .7, w * .09, w * .11, "#c89470") + circ(cx + w * .08, y + h * .7, w * .14, "#f2cf6a", op(.5))
    b += path(f"M{x + 12} {y - 10} L{x + w - 12} {y - 10}", "none", "#e8e0d0", 6) + path(f"M{x + 6} {y - 10} q-14 60 4 120 M{x + w - 6} {y - 10} q14 60 -4 120", "none", "#e8e0d0", 5, op(.9))
    if lampada:
        ly = y + h + 60
        b += line(cx, y + h + 6, cx, ly - 30, "#a88a40", 2) + glow(cx, ly - 20, 110, "#ff9a5a", .55) + path(f"M{cx-18} {ly-30} L{cx+18} {ly-30} L{cx+10} {ly} L{cx-10} {ly} Z", "#b8202a")
        b += path(f"M{cx} {ly-52} C{cx+7} {ly-42} {cx+5} {ly-36} {cx} {ly-34} C{cx-5} {ly-36} {cx-7} {ly-42} {cx} {ly-52} Z", "#ffd04a")
    return b


def bottle(x, y, s=1.0, col="#3a5a3a"):
    return g(path("M-12 0 L12 0 L12 -46 C12 -56 5 -58 5 -66 L5 -84 L-5 -84 L-5 -66 C-5 -58 -12 -56 -12 -46 Z", col) + rect(-6, -90, 12, 8, "#6a4a2a") + line(-6, -40, -6, -8, "#ffffff", 3, op(.35)), x, y, s)


def decanter(x, y, s=1.0, level=.55):
    b = ell(0, 0, 24, 5, "#00000030")
    body = "M-8 -104 L8 -104 L8 -74 C30 -64 36 -40 30 -16 C26 -4 18 0 0 0 C-18 0 -26 -4 -30 -16 C-36 -40 -30 -64 -8 -74 Z"
    b += path(body, "#a8c8bc", "#ffffff", 2, op(.55))
    if level > 0:
        top = -4 - 56 * level
        b += path(f"M-30 {top:.0f} L30 {top:.0f} C32 -10 22 -1 0 -1 C-22 -1 -32 -10 -30 {top:.0f} Z", "#e8f4ee", e=op(.7))
    b += line(-18, -58, -22, -20, "#ffffff", 4, op(.6)) + circ(0, -112, 10, "#b8d4cc", op(.8)) + rect(-10, -108, 20, 6, "#ffffff", 2, op(.4))
    return g(b, x, y, s)


def shot(x, y, s=1.0, full=True):
    b = path("M-11 -30 L11 -30 L8 0 L-8 0 Z", "#d8ece6", "#ffffff", 2, op(.7))
    if full:
        b += path("M-10 -20 L10 -20 L8 -2 L-8 -2 Z", "#f4fbf8", e=op(.8))
    return g(b, x, y, s)


def teapot(x, y, s=1.0):
    b = ell(0, -34, 38, 32, "#f2ece0") + path("M34 -40 C56 -46 60 -66 70 -70 L66 -62 C58 -50 54 -30 30 -24 Z", "#f2ece0") + path("M-34 -50 C-60 -52 -60 -16 -32 -18", "none", "#e4dccc", 7)
    b += ell(0, -64, 20, 6, "#e4dccc") + circ(0, -72, 6, "#e4dccc") + circ(-10, -32, 7, "#3a5aa0") + circ(12, -26, 5, "#3a5aa0") + circ(4, -44, 4, "#3a5aa0") + rect(-24, -4, 48, 6, "#d8d0c0", 3)
    return g(b, x, y, s)


def booth(x, y, s=1.0, col="#a83a30", col2="#e8d8b0", dark=False):
    """A fair booth: posts, a counter, a striped awning and a pennant (no lettering)."""
    if dark:
        col, col2 = "#1c1824", "#262230"
    b = rect(-110, -200, 12, 200, "#3a2a1c" if not dark else "#14121a") + rect(98, -200, 12, 200, "#3a2a1c" if not dark else "#14121a")
    b += rect(-104, -90, 208, 90, "#6a4a2c" if not dark else "#18161e")
    b += path("M-130 -200 L130 -200 L150 -150 L-150 -150 Z", col)
    for i in range(6):
        b += path(f"M{-150 + i*50} -150 q25 22 50 0", col if i % 2 else col2)
        if i % 2 == 0:
            b += path(f"M{-130 + i*43:.0f} -200 L{-130 + i*43 + 22:.0f} -200 L{-150 + i*50 + 25:.0f} -150 L{-150 + i*50:.0f} -150 Z", col2)
    b += line(0, -200, 0, -270, "#3a2a1c" if not dark else "#14121a", 5) + path("M0 -270 L40 -258 L0 -246 Z", col2 if not dark else "#201c28")
    return g(b, x, y, s)


def cart(x, y, s=1.0, col="#18161e", flip=1):
    """A peasant cart at rest, shafts up (silhouette at night)."""
    b = rect(-120, -70, 220, 36, col) + circ(-70, -30, 34, "none", f'stroke="{col}" stroke-width="8"') + circ(60, -30, 34, "none", f'stroke="{col}" stroke-width="8"')
    b += line(90, -60, 210, -190, col, 9) + line(70, -64, 190, -200, col, 9) + path("M-110 -70 Q-10 -150 90 -70 Z", col)
    return g(b, x, y, s, flip)


def church(x, y, s=1.0, col="#e8e0cc", dome="#d8a840", roof="#4a6a5a"):
    b = rect(-60, -120, 120, 120, col) + path("M-70 -118 L0 -160 L70 -118 Z", roof) + rect(-22, -210, 44, 60, col)
    b += path("M-26 -208 C-34 -240 -6 -250 0 -270 C6 -250 34 -240 26 -208 Z", dome) + line(0, -270, 0, -296, dome, 4) + line(-9, -286, 9, -286, dome, 4)
    b += rect(80, -180, 40, 180, col) + path("M76 -178 L100 -230 L124 -178 Z", roof) + line(100, -230, 100, -250, dome, 3)
    b += rect(-12, -50, 24, 50, "#5a4a3a") + rect(-40, -90, 14, 26, "#5a6a7a") + rect(26, -90, 14, 26, "#5a6a7a")
    return g(b, x, y, s)


def night_stars(seed, n=90, h=620, top="#06060e", bot="#141428", warm=True):
    """The dark warm Kursk night: the stars hang like icon-lamps."""
    r = R(seed)
    b = rect(0, 0, W, H, bot) + vgrad(0, 0, W, h, top, bot)
    for _ in range(n):
        x, y, rr = r.uniform(0, W), r.uniform(0, h - 80), r.uniform(1.2, 3.2)
        c = r.choice(["#fff4d0", "#ffe0a0", "#f4efe0"]) if warm else "#f4efe0"
        b += circ(x, y, rr, c, op(f"{r.uniform(.5, 1):.2f}"))
        if rr > 2.7:
            b += glow(x, y, 16, "#ffd890", .45)
    return b


def goblin(x, y, s=1.0, flip=1, col="#4a4262", seed=1):
    """One of the 'foul mugs on little legs': a small dark imp with glowing eyes (storybook, not gruesome)."""
    r = R(seed)
    b = line(-10, -40, -16, 0, col, 6) + line(10, -40, 16, 0, col, 6) + ell(-20, 0, 10, 4, col) + ell(20, 0, 10, 4, col)
    b += ell(0, -58, 26, 26, col) + circ(6, -100, 28, col)
    b += path("M-14 -122 L-22 -150 L-4 -126 Z", col) + path("M20 -122 L30 -150 L14 -126 Z", col)
    b += path("M-24 -60 C-50 -60 -56 -40 -42 -30", "none", col, 5) + path(f"M24 -64 L{44 + r.uniform(-6, 6):.0f} -84", "none", col, 5)
    b += path("M-20 -40 C-46 -24 -40 4 -60 -6", "none", col, 4)
    b += glow(4, -102, 40, "#ffd860", .35) + circ(-4, -102, 5, "#ffe26a") + circ(14, -102, 5, "#ffe26a") + circ(-3, -102, 2, "#000") + circ(15, -102, 2, "#000")
    b += path("M-4 -86 Q6 -80 16 -86", "none", "#6a5a3a", 3)
    return g(b, x, y, s, flip)


def swirl(cx, cy, r0, col="#ffe8a0", o=.5, turns=3):
    pts = []
    for i in range(60):
        t = i / 59 * turns * 2 * math.pi
        rr = r0 * (.15 + .85 * i / 59)
        pts.append(f"{cx + rr * math.cos(t):.0f} {cy + rr * math.sin(t) * .7:.0f}")
    return path("M" + " L".join(pts), "none", col, 3, op(o))


def dido(x, y, s=1.0, flip=1):
    """Dido: a young golden-bay mare, light mane, white stockings."""
    col = "#c8862e"
    b = horse(0, 0, 1.0, 1, col)
    for a, c in ((-92, -108), (-54, -50), (52, 44), (88, 104)):
        mx, my = (a + c) / 2 + 4, -64
        b += path(f"M{mx + (c - mx) * .45:.0f} {my * .55:.0f} L{c} -4", "none", "#f4f0e4", 19)
    b += path("M122 -276 C96 -258 80 -232 54 -204", "none", "#f0d08a", 16) + path("M-114 -176 C-158 -160 -146 -100 -164 -62", "none", "#e8c47a", 18)
    b += path("M126 -268 q8 4 14 -2", "none", "#f0d08a", 6) + circ(152, -252, 3, "#fff", op(.7))
    b += path("M-80 -188 C-20 -200 40 -196 80 -226", "none", "#e8a84a", 10, op(.5))
    return g(b, x, y, s, flip)


def tavern(seed=1, evening=False, windows=((180, 150),), icon_at=None, counter=None):
    """The fair tavern: log walls, windows, an icon in the corner, the counter with bottles."""
    b = logwall(640, "#7a5634" if not evening else "#5a3c26", seed=seed)
    for wx, wy in windows:
        sky = ("#a8c4d8", "#e8dcc0") if not evening else ("#3a2a4a", "#a86a5a")
        b += rect(wx - 14, wy - 14, 268, 228, "#2a1a10", 4) + vgrad(wx, wy, 240, 200, *sky)
        r = R(seed + wx)
        for i in range(3):
            bx = wx + 20 + i * 76
            c = r.choice(["#b84a3a", "#d8b860", "#5a7a9a"]) if not evening else "#2a1e2a"
            b += path(f"M{bx} {wy + 200} L{bx + 30} {wy + 140} L{bx + 60} {wy + 200} Z", c) + line(bx + 30, wy + 140, bx + 30, wy + 124, "#3a2a1c", 3)
        b += rect(wx, wy + 186, 240, 14, "#6a7a5a" if not evening else "#2a2228")
        b += line(wx + 120, wy, wx + 120, wy + 200, "#2a1a10", 9) + line(wx, wy + 80, wx + 240, wy + 80, "#2a1a10", 7) + rect(wx - 22, wy + 206, 284, 14, "#3a2414")
    if icon_at:
        b += icon(*icon_at)
    if counter:
        cx0, cx1 = counter
        b += rect(cx0, 300, cx1 - cx0, 10, "#3a2414") + rect(cx0, 400, cx1 - cx0, 10, "#3a2414")
        r = R(seed + 7)
        for shelf in (300, 400):
            xx = cx0 + 20
            while xx < cx1 - 20:
                b += bottle(xx, shelf, r.uniform(.7, .95), r.choice(["#3a5a3a", "#5a3a2a", "#2a3a4a", "#6a5a2a"]))
                xx += r.uniform(34, 56)
        b += rect(cx0 - 20, 520, cx1 - cx0 + 40, 140, "#5a3820") + rect(cx0 - 30, 510, cx1 - cx0 + 60, 16, "#3a2414") + "".join(line(xx, 530, xx, 655, "#3a2414", 4, op(.5)) for xx in range(cx0, cx1, 60))
    if evening:
        b += rect(0, 0, W, H, "#140a1e", 0, op(.28))
    return b


def save(name, body):
    artlib._ids[0] = 0
    open(f"art/{name}.svg", "w").write(svg(body))


# ---------------------------------------------------------------- chapter XI
def dido_stable():
    """11a: Flyagin grooming Dido in the stable; through the door, the church where he will drive the devil off."""
    b = rect(0, 0, W, H, "#5a3c24")
    r = R(11)
    for xx in range(0, W, 70):
        b += rect(xx, 0, 66, 660, r.choice(["#6a4a2c", "#624428", "#70502e"])) + line(xx + 66, 0, xx + 66, 660, "#2e1e12", 4)
    b += rect(0, 0, W, 60, "#3a2616") + "".join(rect(xx, 0, 30, 90, "#2e1e12") for xx in range(140, W, 380))
    # the open door, bright morning outside
    b += rect(70, 150, 330, 510, "#2e1e12") + vgrad(90, 170, 290, 490, "#9cc4e0", "#f0e4c0")
    b += rect(90, 560, 290, 100, "#8aa060") + church(250, 580, .9) + tree(140, 600, 120, seed=3) + tree(360, 610, 90, seed=4)
    b += path("M90 660 L380 660 L900 900 L-200 900 Z", "#fff0c0", e=op(.16))
    # floor and straw
    b += vgrad(0, 660, W, 240, "#8a6a3a", "#4a3420")
    for _ in range(160):
        xx, yy = r.uniform(0, W), r.uniform(670, 890)
        b += line(xx, yy, xx + r.uniform(-24, 24), yy - r.uniform(2, 10), "#d8b060", 3, op(f"{r.uniform(.3, .8):.2f}"))
    # hay rack, harness, bucket
    b += rect(1360, 280, 220, 14, "#3a2616") + "".join(line(1370 + i * 26, 294, 1380 + i * 26, 420, "#3a2616", 5) for i in range(8)) + path("M1360 420 L1580 420 L1560 470 L1380 470 Z", "#c8a050")
    b += path("M560 160 C520 260 640 260 600 160", "none", "#2a1a10", 8) + circ(580, 220, 18, "none", 'stroke="#b8902a" stroke-width="5"')
    b += path("M450 820 L520 820 L512 880 L458 880 Z", "#6a5a4a") + ell(485, 820, 35, 8, "#3a4a5a")
    b += glow(900, 420, 600, "#ffe0a0", .25)
    b += dido(700, 850, 1.55)
    a = [(70, 30), (124, 46)]
    b += flyagin_young(1250, 870, 1.75, -1, arm=a, arm2=[(-20, 70), (-10, 110)])
    hx, hy = hp(1250, 870, 1.75, -1, a[1], 1.05)
    b += ell(hx - 6, hy + 4, 22, 16, "#f8f6ee") + path(f"M{hx - 20:.0f} {hy + 10:.0f} l-10 24 l18 -6 Z", "#f8f6ee")
    return b


def glass_eater():
    """11b: the ruined gentleman crunches the vodka glass in the tavern; the customers laugh; Flyagin, over his tea, pities him."""
    b = tavern(21, False, windows=((960, 120),), icon_at=(1380, 70, 130, 165), counter=(120, 700))
    b += man(430, 640, 1.05, 1, coat="#e8e2d4", hair="#8a6a40", apron=True, arm=[(30, 50), (40, 90)])
    b += rect(100, 520, 640, 140, "#5a3820") + rect(90, 510, 660, 16, "#3a2414") + "".join(line(xx, 530, xx, 655, "#3a2414", 4, op(.5)) for xx in range(120, 740, 60))
    b += decanter(300, 512, .8) + shot(360, 512, .9)
    # laughing customers on the left
    b += man(130, 880, 1.45, 1, coat="#6a4a2c", hair="#5a3a24", beard=("#5a3a24", 46), sit=True, seat="#3a2414", tilt=-12, arm=[(40, 60), (90, 40)])
    b += table(270, 720, 280, 150, "#d8ccb0") + decanter(230, 720, 1.0, .3) + shot(310, 720, 1.1)
    b += man(520, 880, 1.42, -1, coat="#a83a30", hair="#c89a5a", beard=("#b8864a", 40), trousers="#3a3040", tilt=-14, arm=[(30, 40), (10, -10)], arm2=[(-10, 60), (10, 100)])
    # the magnetiser eats the glass
    a = [(42, 50), (26, -20)]
    b += magnetiser(800, 880, 1.55, 1, arm=a, tilt=-6, arm2=[(-14, 60), (-4, 110)])
    gx, gy = hp(800, 880, 1.55, 1, a[1], 1.04)
    b += shot(gx + 8, gy - 2, 1.1, False)
    b += "".join(line(gx + 36 + i * 6, gy - 30 + i * 16, gx + 50 + i * 8, gy - 36 + i * 16, "#ffffff", 3, op(.6)) for i in range(3))
    # Flyagin at his tea
    b += flyagin_young(1390, 880, 1.6, -1, sit=True, seat="#3a2414", arm=[(60, 80), (110, 112)], tilt=4)
    b += table(1180, 700, 320, 160, "#e8e0cc") + teapot(1120, 700, 1.0) + cup(1220, 698, 1.1)
    return b


def decanters():
    """11c: tea on Flyagin's side, decanter after decanter on the gentleman's."""
    b = tavern(31, False, windows=((680, 110),), icon_at=None)
    b += glow(800, 220, 500, "#fff4d0", .3)
    b += flyagin_young(420, 880, 1.85, 1, sit=True, seat="#3a2414", arm=[(60, 80), (110, 116)])
    b += magnetiser(1190, 880, 1.75, -1, sit=True, seat="#3a2414", arm=[(50, 30), (96, -14)], tilt=-4)
    b += table(800, 660, 780, 210, "#e8e0cc")
    b += samovar(560, 660, .95) + cup(660, 656, 1.2)
    b += decanter(950, 660, 1.2, .6) + decanter(1060, 662, 1.0, 0) + shot(880, 660, 1.2) + shot(1000, 664, 1.1, False)
    b += plate(760, 668, "#c89048", .9)
    return b


def confession():
    """11d: 'I am now just like Job on the dunghill': the gentleman preaches over the empty decanters at dusk; Flyagin listens."""
    b = tavern(41, True, windows=((120, 120),), icon_at=(1380, 70, 130, 165))
    b += glow(1000, 600, 520, "#ffc873", .45)
    b += flyagin_young(1260, 880, 1.8, -1, sit=True, seat="#2a1a10", arm=[(52, 120), (26, -12)], tilt=6)
    b += table(980, 700, 560, 180, "#d8ccb0")
    b += "".join(decanter(xx, 700 + k, 1.0, lv) for xx, k, lv in ((820, 0, 0), (900, 2, 0), (980, 0, .15)))
    b += shot(1060, 702, 1.1) + candle(1130, 702, 1.2) + cup(760, 704, 1.0)
    b += magnetiser(560, 880, 1.75, 1, arm=[(34, -14), (48, -86)], arm2=[(-10, 60), (6, 104)], tilt=-8)
    return b


def icon_trick():
    """11e: 'Turn away to the icon and say Our Father': Flyagin before the icon; behind him the gentleman stands as sober as a judge, smiling."""
    b = tavern(51, True, windows=((80, 140),), icon_at=(1250, 60, 170, 215), counter=None)
    b += glow(1335, 240, 380, "#ffb870", .35)
    b += table(560, 700, 420, 170, "#d8ccb0") + decanter(500, 700, 1.0, .1) + shot(580, 700, 1.0) + shot(640, 702, 1.0, False) + candle(420, 700, 1.0)
    b += magnetiser(760, 880, 1.65, 1, arm=[(10, 64), (24, 110)], arm2=[(-26, 50), (-22, 96)])
    b += path("M786 438 Q796 446 806 438", "none", INK, 3)
    b += flyagin_young(1150, 890, 1.9, 1, tilt=10, arm=[(30, 60), (40, 34)], arm2=[(-6, 64), (10, 96)])
    return b


def the_cure():
    """11f: the 'cure': the magnetiser waves his hands over the glass like a choirmaster before Flyagin may drink it."""
    b = tavern(61, True, windows=((1260, 120),), icon_at=(80, 60, 130, 165))
    b += glow(820, 560, 560, "#ffc873", .5)
    b += flyagin_young(400, 880, 1.85, 1, sit=True, seat="#2a1a10", arm=[(60, 90), (108, 118)])
    a, a2 = [(80, 40), (151, 84)], [(60, 20), (106, 56)]
    b += magnetiser(1080, 880, 1.65, -1, arm=a, arm2=a2, tilt=-10)
    b += table(800, 680, 620, 200, "#d8ccb0")
    b += shot(800, 680, 1.8) + decanter(960, 682, 1.1, .45) + candle(620, 680, 1.1) + shot(700, 684, 1.2, False)
    for aa in (a[1], a2[1]):
        hx, hy = hp(1080, 880, 1.65, -1, aa, 1.04)
        b += "".join(path(f"M{hx - 30:.0f} {hy + d:.0f} q30 -16 60 0", "none", "#ffe8a0", 3, op(.55)) for d in (-26, -40))
    b += swirl(800, 600, 46, o=.4)
    return b


def thrown_out():
    """11g: late at night the tavern lads set the two of them outside and bolt the door."""
    b = night_stars(71, 110, 640, "#0a0a1a", "#1c1c34", True)
    b += hill(600, "#14141e", 7, 18) + booth(1240, 640, .8, dark=True) + booth(1480, 650, .7, dark=True) + church(1380, 560, .5, "#2a2a38", "#3a3446", "#22222e")
    b += vgrad(0, 640, W, 260, "#2a2430", "#100c14")
    # the tavern
    r = R(72)
    b += rect(120, 260, 900, 440, "#4a3424")
    for yy in range(260, 700, 40):
        b += line(120, yy, 1020, yy, "#2a1a10", 4)
    b += path("M90 270 L570 120 L1050 270 Z", "#3a2a22") + rect(470, 150, 30, 60, "#2a1a10")
    for wx in (190, 330, 760, 890):
        b += glow(wx + 40, 400, 140, "#ffc873", .45) + rect(wx, 340, 80, 110, "#ffcf7e") + line(wx + 40, 340, wx + 40, 450, "#3a2414", 6) + line(wx, 390, wx + 80, 390, "#3a2414", 5) + rect(wx - 8, 450, 96, 10, "#2a1a10")
        b += path(f"M{wx - 40} 700 L{wx + 120} 700 L{wx + 200} 900 L{wx - 120} 900 Z", "#ffc873", e=op(.07))
    b += rect(500, 420, 140, 280, "#2a1a12") + rect(508, 430, 124, 270, "#4a3020") + rect(498, 540, 144, 14, "#1a100a") + line(570, 430, 570, 700, "#ffc873", 3, op(.7))
    b += rect(470, 700, 200, 20, "#3a2a1c")
    b += magnetiser(420, 880, 1.35, 1, tilt=-12, arm=[(40, 10), (70, -50)], arm2=[(-30, 50), (-50, 90)])
    b += flyagin_young(820, 890, 1.65, -1, tilt=8, arm=[(30, 70), (16, 52)], arm2=[(-30, 60), (-60, 96)])
    return b


# ---------------------------------------------------------------- chapter XII
def dark_fair():
    """12a: the dark, warm summer night at the fair; Flyagin alone, his hand on the pocket-book under his coat."""
    b = night_stars(81, 160, 700, "#04040c", "#161630", True)
    b += hill(560, "#0e0e18", 9, 20) + church(200, 560, .55, "#1e1e2a", "#2a2634", "#18181f")
    for xx, yy, s in ((420, 640, .9), (700, 630, .75), (1300, 650, .95), (1560, 640, .8)):
        b += booth(xx, yy, s, dark=True)
    b += cart(1080, 690, .9) + cart(130, 720, 1.0, flip=-1)
    b += vgrad(0, 640, W, 260, "#1a1824", "#07060c")
    # a far lantern
    b += line(1380, 420, 1380, 660, "#14121a", 6) + glow(1380, 410, 160, "#ffc873", .5) + rect(1368, 392, 24, 32, "#ffcf7e", 3)
    # shapes lurking in the dark
    b += "".join(g(re.sub(r'(fill|stroke)="#[0-9a-fA-F]{6}"', r'\1="#0a0910"', man(0, 0, 1, 1, beard=("#000000", 40), arm=[(20, 60), (30, 100)])), xx, 700, .9, fl, op(.8)) for xx, fl in ((300, 1), (1500, -1)))
    b += glow(860, 520, 420, "#6a6ab0", .18)
    b += flyagin_young(860, 870, 1.85, 1, arm=[(30, 74), (14, 54)], arm2=[(-20, 70), (-10, 112)], tilt=-6, coat="#3e4e66")
    return b


def two_noses():
    """12b: the magnetiser springs up out of the dark; Flyagin holds him by the shoulders and cannot make him out: he seems to have two noses."""
    b = night_stars(91, 120, 620, "#05050e", "#1a1a36", True)
    b += booth(240, 650, 1.0, dark=True) + booth(1420, 660, 1.0, dark=True) + hill(620, "#0e0e18", 11, 10)
    b += vgrad(0, 650, W, 250, "#1c1a26", "#07060c")
    b += line(700, 0, 700, 140, "#14121a", 4) + glow(700, 170, 380, "#ffc873", .5) + path("M680 150 L720 150 L726 200 L674 200 Z", "#ffcf7e") + rect(672, 140, 56, 12, "#2a2018")
    m = dict(arm=[(30, 60), (40, 100)], arm2=[(-10, 60), (0, 104)], tilt=-8)
    b += magnetiser(900, 900, 1.75, -1, **m)
    b += g(magnetiser(0, 0, 1.0, -1, **m), 874, 896, 1.75, 1, op(.38))
    b += flyagin_young(500, 900, 2.1, 1, arm=[(80, 30), (157, 65)], arm2=[(80, 44), (170, 72)], tilt=8)
    return b


def back_of_head():
    """12c: staggering on through the dark lanes, the magnetiser fingers the back of Flyagin's head, 'letting his power over'."""
    b = night_stars(101, 120, 620, "#06060f", "#1c1a38", True)
    b += hill(560, "#10101a", 13, 14)
    for xx, yy, s in ((150, 700, 1.1), (380, 640, .7), (1240, 640, .72), (1480, 700, 1.1)):
        b += booth(xx, yy, s, dark=True)
    b += vgrad(0, 640, W, 260, "#201c2a", "#08070e") + path("M560 900 L760 640 L860 640 L1100 900 Z", "#2a2634", e=op(.6))
    b += glow(820, 330, 320, "#c8c0ff", .2)
    a, a2 = [(70, -20), (137, -90)], [(60, -10), (128, -78)]
    b += magnetiser(640, 880, 1.6, 1, arm=a, arm2=a2, tilt=4)
    b += flyagin_young(920, 880, 1.9, 1, tilt=8, arm=[(24, 64), (40, 110)], arm2=[(-24, 64), (-40, 104)])
    b += swirl(870, 300, 70, "#e8e0ff", .45) + swirl(870, 300, 40, "#ffe8a0", .35, 2)
    return b


def goblins():
    """12d: the vision: foul mugs on little legs at the crossroads; behind Flyagin a lit house with music; the magnetiser, his face shining, waves his palms over him."""
    b = night_stars(111, 100, 560, "#04040c", "#18162e", True)
    b += hill(560, "#0e0c16", 15, 12)
    b += vgrad(0, 600, W, 300, "#1e1a28", "#06050a") + path("M900 900 L1180 600 L1300 600 L1600 760 L1600 900 Z", "#2a2634", e=op(.5)) + path("M1180 620 L1600 620 L1600 660 L1240 660 Z", "#2a2634", e=op(.5))
    # the house behind him
    b += rect(0, 90, 840, 610, "#3a2a20") + "".join(line(0, yy, 840, yy, "#20160e", 4) for yy in range(100, 700, 38)) + path("M-30 100 L420 -20 L880 100 Z", "#241a16")
    r = R(112)
    for wx in (60, 560):
        b += glow(wx + 90, 300, 260, "#ffc873", .55) + rect(wx, 180, 180, 240, "#ffd890") + rect(wx - 10, 420, 200, 14, "#20160e")
        b += path(f"M{wx} 180 L{wx - 50} 160 L{wx - 50} 440 L{wx} 420 Z", "#5a3a24") + path(f"M{wx + 180} 180 L{wx + 230} 160 L{wx + 230} 440 L{wx + 180} 420 Z", "#5a3a24")
        b += path(f"M{wx - 60} 700 L{wx + 240} 700 L{wx + 360} 900 L{wx - 140} 900 Z", "#ffc873", e=op(.08))
    b += g(woman(0, 0, 1, 1, "#7a2a34", "#1a1418", "long", arm=[(30, -40), (50, -100)], arm2=[(-30, -20), (-60, -80)]), 120, 420, .55, 1, op(.75))
    b += g(man(0, 0, 1, -1, coat="#3a2a3a", hair="#1a1418", arm=[(30, 60), (60, 50)]), 200, 420, .55, 1, op(.75)) + g(ell(0, 0, 26, 34, "#6a3a1a") + line(0, -30, 50, -90, "#3a2014", 6), 172, 320, .55, 1, op(.8))
    b += "".join(goblin(xx, yy, s, fl, seed=i) for i, (xx, yy, s, fl) in enumerate(((1240, 640, .55, -1), (1340, 650, .5, -1), (1180, 600, .45, 1), (1470, 820, 1.0, -1), (1560, 860, .85, -1), (60, 890, .95, 1), (1050, 860, .8, -1))))
    b += flyagin_young(560, 870, 1.85, 1, arm=[(10, 70), (20, 116)], arm2=[(-20, 70), (-20, 116)], tilt=-4)
    a, a2 = [(80, -10), (150, -65)], [(70, 20), (140, -2)]
    b += glow(965, 330, 160, "#fff2c0", .8)
    b += magnetiser(960, 870, 1.6, -1, arm=a, arm2=a2, tilt=6)
    for aa in (a[1], a2[1]):
        hx, hy = hp(960, 870, 1.6, -1, aa, 1.04)
        b += "".join(path(f"M{hx + 20:.0f} {hy + d:.0f} q-24 -10 -48 0", "none", "#ffe8a0", 3, op(.55)) for d in (-24, 24))
    return b


def alone_at_the_house():
    """12e: the magnetiser has vanished into the dark; Flyagin, alone and sober, stands before the lit house and wonders whether it is real."""
    b = night_stars(121, 140, 640, "#04040c", "#18162e", True)
    b += hill(600, "#0e0c16", 17, 10) + booth(1460, 660, .8, dark=True) + cart(1250, 690, .8)
    b += vgrad(0, 640, W, 260, "#1e1a28", "#06050a")
    b += rect(80, 160, 760, 540, "#3a2a20") + "".join(line(80, yy, 840, yy, "#20160e", 4) for yy in range(170, 700, 38)) + path("M50 170 L460 40 L870 170 Z", "#241a16")
    for wx in (140, 620):
        b += glow(wx + 70, 360, 220, "#ffc873", .5) + rect(wx, 270, 140, 180, "#ffd890") + line(wx + 70, 270, wx + 70, 450, "#3a2414", 6) + rect(wx - 8, 450, 156, 12, "#20160e")
    b += glow(460, 560, 260, "#ffc873", .4) + rect(390, 420, 140, 280, "#ffd890") + path("M390 420 L450 436 L450 716 L390 700 Z", "#5a3a24") + rect(370, 700, 180, 22, "#2a1e16") + rect(350, 722, 220, 20, "#241a12")
    b += path("M300 742 L620 742 L820 900 L160 900 Z", "#ffc873", e=op(.08))
    b += g(magnetiser(0, 0, 1, 1, arm=[(20, 60), (40, 100)]), 1420, 760, .9, 1, op(.22))
    b += flyagin_young(820, 880, 1.85, -1, arm=[(50, 80), (24, -10)], arm2=[(-20, 70), (-10, 112)], tilt=-4)
    return b


PICS = {
    "11a_dido_in_the_stable": dido_stable,
    "11b_the_glass_eater": glass_eater,
    "11c_tea_and_decanters": decanters,
    "11d_job_on_the_dunghill": confession,
    "11e_before_the_icon": icon_trick,
    "11f_the_cure": the_cure,
    "11g_put_out_at_night": thrown_out,
    "12a_the_dark_fair": dark_fair,
    "12b_two_noses": two_noses,
    "12c_magnetism": back_of_head,
    "12d_the_goblins": goblins,
    "12e_the_lit_house": alone_at_the_house,
}

if __name__ == "__main__":
    for n, f in PICS.items():
        save(n, f())
    print(len(PICS), "pictures")

#!/usr/bin/env python3
"""The Frigate Pallada, block 11 (IV.148-176: Somerset, Stellenbosch, the Dutch farm Elsenburg, the terrace village): the illustrations with people (the no-people ones are in art_11h.py)."""
from fp_common import *

try:
    import art_11h as H11
except ImportError:
    H11 = None


def _h(name):
    f = getattr(H11, name, None)
    if f is None:
        def f():
            raise NotImplementedError(name)
    return f


EARTH, SAND = "#b2603c", "#d6b480"
LEAF = ("#4f7a3a", "#5f8a40", "#3f6a30", "#6f9a48")


# ---------------------------------------------------------------- helpers
def b11_hp(x, y, s, flip, dx, dy):
    """absolute position of a standing person's hand: arm dx, dy are from the shoulder (shoulder at -262)."""
    return x + dx * s * flip, y + (-262 + dy) * s


def b11_wheel(x, y, r=80, col="#5a3a22"):
    b = circ(x, y, r, "none", f'stroke="{col}" stroke-width="10"') + circ(x, y, r - 9, "none", 'stroke="#2e2018" stroke-width="3"')
    for k in range(8):
        a = math.radians(k * 22.5)
        b += line(x - math.cos(a) * r, y - math.sin(a) * r, x + math.cos(a) * r, y + math.sin(a) * r, col, 5)
    return b + circ(x, y, 13, "#2e2018")


def b11_vandyk_sit(x, y, s=1.0, flip=1, **k):
    b = tint(man(0, 0, 1.0, 1, **{**dict(coat="#8a7a5a", trousers="#4a4036", hair="#1c1410", style="short", wide=1.0, shirt="#d8d0b8", sit=True), **k}))
    sh = -222
    b += ell(8, sh - 60, 56, 9, "#5a4a38") + ell(8, sh - 74, 26, 14, "#4a3c2c")
    return g(b, x, y, s * .96, flip)


def b11_cart(x, y, s=1.0, flip=1, people="", horses=True, tilt=0):
    """Cape cart, front to the right; local: wheels on y=0; people are drawn in local coordinates, seated at origin y -52 (hip at the seat -152); the near side panel covers their shins."""
    b = ell(60, 4, 520, 14, "#000", op(.18))
    if horses:
        trace = line(300, -140, 210, -120, "#2e2018", 4)
        for hx, hy, col in ((520, -6, "#3a2a22"), (440, 0, "#7a4a2c")):
            b += g(horse(0, 0, .85, 1, col=col), hx, hy)
        b += trace + line(210, -100, 400, -120, "#6a4a2a", 9)
        b += path("M360 -230 L396 -190 M330 -226 L420 -206", "none", "#2e2018", 4)
    b += rect(-250, -158, 470, 12, "#7a5a38") + rect(-262, -230, 14, 84, "#6a4a2c") + rect(150, -170, 70, 14, "#7a5a38")
    b += people
    b += path("M-262 -132 L224 -132 L206 -60 L-252 -60 Z", "#6a4a30") + rect(-262, -138, 486, 10, "#4a3220") + rect(-240, -118, 440, 6, "#8a6a44", 0, op(.6))
    b += b11_wheel(-140, -80) + b11_wheel(120, -80)
    if tilt:
        b = f'<g transform="rotate({tilt} 0 0)">{b}</g>'
    return g(b, x, y, s, flip)


def b11_oak(x, base, h, seed=1, leaf=("#3f6a30", "#4f7a3a", "#2f5a2a")):
    r = R(seed)
    b = path(f"M{x-h*.07:.0f} {base} Q{x-h*.05:.0f} {base-h*.4:.0f} {x-h*.03:.0f} {base-h*.6:.0f} L{x+h*.05:.0f} {base-h*.6:.0f} Q{x+h*.06:.0f} {base-h*.35:.0f} {x+h*.09:.0f} {base} Z", "#3a2a1c")
    for _ in range(34):
        b += ell(x + r.uniform(-.42, .42) * h, base - h * .74 + r.uniform(-.22, .16) * h, r.uniform(.12, .22) * h, r.uniform(.08, .13) * h, r.choice(leaf))
    return b


def b11_pumpkin(x, y, r=26):
    return ell(x, y, r * 1.25, r, "#e0832a") + path(f"M{x-r*.5:.0f} {y-r*.9:.0f} Q{x-r*.9:.0f} {y:.0f} {x-r*.5:.0f} {y+r*.9:.0f}", "none", "#b8601c", 3) + path(f"M{x+r*.5:.0f} {y-r*.9:.0f} Q{x+r*.9:.0f} {y:.0f} {x+r*.5:.0f} {y+r*.9:.0f}", "none", "#b8601c", 3) + rect(x - 3, y - r - 6, 6, 9, "#5a6a28")


def b11_gable(cx, base, w=140, h=160, wall="#f4efe2"):
    """a curved Cape-Dutch gable with a scroll shape, (cx, base) = the bottom centre."""
    hw = w / 2
    d = (f"M{cx-hw} {base} L{cx-hw} {base-h*.5:.0f} Q{cx-hw-12} {base-h*.62:.0f} {cx-hw*.7:.0f} {base-h*.66:.0f} Q{cx-hw*.5:.0f} {base-h*.7:.0f} {cx-hw*.55:.0f} {base-h*.82:.0f} "
         f"Q{cx-hw*.3:.0f} {base-h*.8:.0f} {cx-hw*.22:.0f} {base-h*.92:.0f} Q{cx:.0f} {base-h*1.02:.0f} {cx+hw*.22:.0f} {base-h*.92:.0f} Q{cx+hw*.3:.0f} {base-h*.8:.0f} {cx+hw*.55:.0f} {base-h*.82:.0f} "
         f"Q{cx+hw*.5:.0f} {base-h*.7:.0f} {cx+hw*.7:.0f} {base-h*.66:.0f} Q{cx+hw+12} {base-h*.62:.0f} {cx+hw} {base-h*.5:.0f} L{cx+hw} {base} Z")
    return path(d, wall) + rect(cx - 14, base - h * .62, 28, 34, "#3a4a38") + rect(cx - 17, base - h * .64, 34, 6, wall)


def b11_shutter_window(x, y, w=44, h=70, shut="#4a6a3c", open_=True, glass="#394a5a"):
    b = rect(x, y, w, h, glass) + line(x + w / 2, y, x + w / 2, y + h, "#e8e0cc", 3) + line(x, y + h / 2, x + w, y + h / 2, "#e8e0cc", 3)
    if open_:
        b += rect(x - w * .45, y, w * .42, h, shut) + rect(x + w * 1.03, y, w * .42, h, shut)
    else:
        b += rect(x, y, w / 2, h, shut) + rect(x + w / 2, y, w / 2, h, shut) + "".join(line(x + 3, y + 10 + k * 10, x + w - 3, y + 10 + k * 10, "#33502a", 2) for k in range(int(h / 10) - 1))
    return b


def b11_farm_front(cx, base, w=900, h=250, wall="#f4efe2", thatch="#a08650", windows=4, door_h=150):
    """long white farmhouse front, a thatched roof with a central gable, a door in the middle, shutters; (cx, base) = the bottom of the wall."""
    x0 = cx - w / 2
    b = rect(x0, base - h, w, h, wall) + path(f"M{x0-30} {base-h+4:.0f} L{x0+60} {base-h-90:.0f} L{x0+w-60} {base-h-90:.0f} L{x0+w+30} {base-h+4:.0f} Z", thatch)
    b += "".join(line(x0 - 20 + k * 40, base - h - 4, x0 + 60 + k * 36, base - h - 88, "#7a6638", 2, op(.5)) for k in range(int(w / 40)))
    b += b11_gable(cx, base - h + 10, 220, 200, wall)
    b += rect(cx - 50 if door_h > 150 else cx - 36, base - door_h, 100 if door_h > 150 else 72, door_h, "#4a3220") + rect(cx - 56 if door_h > 150 else cx - 40, base - door_h - 8, 112 if door_h > 150 else 80, 10, "#e8dfc8")
    for k in range(windows // 2):
        for sgn in (-1, 1):
            xx = cx + sgn * (190 + k * 150) - 22
            b += b11_shutter_window(xx, base - h * .72, 44, 90)
    return b


def b11_stoep(cx, base, w=1000, rows=2):
    b = rect(cx - w / 2, base, w, 36, "#d8cdb4") + rect(cx - w / 2, base + 36, w, 10, "#a89c80")
    return b


def b11_vine_rows(y0, y1, seed, cols=("#a0a040", "#c8a030", "#b87030", "#8a9a38"), ground="#a8603c", x0=0, x1=W):
    r = R(seed)
    b = rect(x0, y0, x1 - x0, y1 - y0, ground)
    n = 9
    for i in range(n):
        yy = y0 + (y1 - y0) * (i + .4) / n
        sc = .5 + .9 * (i + 1) / n
        for x in range(int(x0), int(x1), int(34 * sc) + 6):
            b += ell(x + r.uniform(-4, 4), yy + r.uniform(-3, 3), 22 * sc, 12 * sc, r.choice(cols))
    return b


def b11_boer_sit(x, y, s=1.0, flip=1, **k):
    b = man(0, 0, 1.0, 1, **{**dict(coat="#5a4a3a", trousers="#6a5c48", hair="#8a6a44", style="short", beard=("#8a6a44", 28), wide=1.3, shirt="#e8dfc8", sit=True), **k})
    b += ell(8, -222 - 60, 58, 10, "#6a5a44") + ell(8, -222 - 76, 26, 16, "#5a4a38")
    return g(b, x, y, s, flip)


def b11_weirich(x, y, s=1.0, flip=1, **k):
    """Dr Weirich (Вейрих), the ship's doctor: stocky, fair, a light summer coat."""
    return man(x, y, s, flip, **{**dict(coat="#c8c0a8", trousers="#8a8070", hair="#7a6a4a", style="short", moust="#7a6a4a", beard=("#7a6a4a", 22), wide=1.1, shirt="#f1ece0"), **k})


def b11_doctor(x, y, s=1.0, flip=1, **k):
    """the Dutch doctor of Stellenbosch (Ferstfeld): small, round spectacles, high forehead, a black coat, the face of a curious scholar."""
    b = man(0, 0, 1.0, 1, **{**dict(coat="#2a2a30", trousers="#33333a", hair="#8a8478", style="bald", moust=None, wide=1.0, shirt="#f1ece0"), **k})
    sh = -262
    b += circ(18, sh - 44, 12, "none", 'stroke="#2a2a30" stroke-width="3"') + line(30, sh - 44, 40, sh - 42, "#2a2a30", 2)
    return g(b, x, y, s * .94, flip)


def b11_son(x, y, s=1.0, flip=1, **k):
    """the farmer's son: healthy, red-cheeked, grey jacket, grey trousers and waistcoat, about 25."""
    b = man(0, 0, 1.0, 1, **{**dict(coat="#8a8a88", trousers="#8a8a88", hair="#b88a4c", style="short", wide=1.15, shirt="#e8e2d0"), **k})
    b += circ(20, -262 - 32, 7, "#e0806a", op(.5))
    return g(b, x, y, s, flip)


def b11_old_boer(x, y, s=1.0, flip=1, hat=False, **k):
    """the old farmer of Elsenburg: tall, grey, thick brows, a long cloth jacket and waistcoat, wide nankeen trousers; a gentle face."""
    b = man(0, 0, 1.0, 1, **{**dict(coat="#5a4a3a", trousers="#c8b890", hair="#cfcac0", style="short", beard=None, wide=1.15, tall=1.06, shirt="#e8dfc8"), **k})
    sh = -262 * 1.06
    b += path(f"M8 {sh-44:.0f} L32 {sh-48:.0f}", "none", "#d8d4cc", 8) + path(f"M-20 {-140*1.06+14:.0f} L{-24} {-140*1.06+46:.0f}", "none", "#5a4a3a", 2)
    if hat:
        b += ell(8, sh - 60, 58, 10, "#6a5a44") + ell(8, sh - 76, 26, 16, "#5a4a38")
    return g(b, x, y, s, flip)


def b11_hostess(x, y, s=1.0, flip=1, **k):
    """a Dutch housewife in a white cap with a narrow frill and a brown dress."""
    b = woman(0, 0, 1.0, 1, **{**dict(dress="#6a4a38", hair="#d8d0c0", style="bun", collar="#f4f0e4"), **k})
    hy = -258 if k.get("sit") else -290
    b += ell(-14, hy - 14, 30, 32, "#f6f2e8") + path(f"M6 {hy-38} Q18 {hy-18} 10 {hy+2}", "none", "#e0dacb", 5)
    return g(b, x, y, s, flip)


def b11_girl(x, y, s=1.0, flip=1, **k):
    return b11_hostess(x, y, s * .86, flip, **{**dict(dress="#7a5a44", hair="#c8a060"), **k})


def b11_quince_bush(x, y, s=1.0, seed=1):
    r = R(seed)
    b = ""
    for _ in range(14):
        b += ell(x + r.uniform(-90, 90) * s, y - r.uniform(30, 150) * s, r.uniform(30, 52) * s, r.uniform(22, 36) * s, r.choice(("#587a38", "#4a6a30", "#6a8a40")))
    for _ in range(14):
        b += circ(x + r.uniform(-100, 100) * s, y - r.uniform(30, 160) * s, 10 * s, "#e8c83a") + circ(x + r.uniform(-60, 60) * s, y - r.uniform(40, 130) * s, 9 * s, "#d8b830")
    return b


def b11_cape_sky_hills(hor=420, seed=3, far="#8aa0b0", mid="#7a9a68"):
    b = sky_day("#6aa0d4", "#e8f0f0", hor + 60) + cloud(300, 130, 1.2, o=.7) + cloud(1200, 90, .9, o=.6)
    return b + hill(hor - 40, far, seed, 40) + hill(hor + 20, mid, seed + 2, 30)


# ================================================================ 1102
def b11_quinces():
    b = b11_cape_sky_hills(400)
    b += rect(0, 470, W, 430, "#c98a58") + path("M0 640 Q800 560 1600 620 L1600 900 L0 900 Z", "#d6a874") + path("M0 760 Q800 690 1600 740 L1600 900 L0 900 Z", "#c89864")
    for x in (80, 260, 480):
        b += b11_oak(x, 520, 260, int(x), leaf=("#4a7438", "#5a8440", "#3a6430"))
    b += b11_cart(300, 790, .78, 1, people=(
        b11_vandyk_sit(150, -52, 1, 1, arm=[(40, 30), (80, 40)]) + zelyony(30, -52, 1, 1, sit=True, arm=[(20, 50), (50, 50)]) +
        baron(-80, -52, 1, 1, sit=True, arm=[(30, 40), (60, 50)]) + goncharov(-190, -52, 1, 1, kind="blue", sit=True, arm=[(30, 40), (60, 50)])))
    # Vandyk has stepped down in front of the horses and gives them quinces
    b += vandyk(900, 840, 1.0, -1, arm=[(30, 40), (66, 14)], arm2=[(0, 60), (20, 100)])
    b += circ(b11_hp(900, 840, 1.0, -1, 66, 14)[0] - 6, b11_hp(900, 840, 1.0, -1, 66, 14)[1] - 6, 12, "#e8c83a")
    # Zelyony ran to the bush, a hat full of quinces, biting one
    b += b11_quince_bush(1380, 640, 1.3, 8) + b11_quince_bush(1100, 600, .8, 3)
    b += zelyony(1180, 880, 1.15, -1, arm=[(26, 56), (50, 6)], arm2=[(22, 60), (60, 92)])
    hx, hy = b11_hp(1180, 880, 1.15, -1, 60, 92)
    b += ell(hx - 4, hy - 4, 44, 11, "#c8b890") + "".join(circ(hx + 24 - k * 16, hy - 18 - (k % 2) * 8, 13, "#e8c83a") for k in range(5))
    return b


# ================================================================ 1103
def b11_hot_road():
    b = sky_day("#8ab4dc", "#f4ecd4", 520) + glow(1250, 160, 360, "#fff0b0", .55) + circ(1250, 160, 60, "#fff6d0")
    b += hill(320, "#6a7f86", 2, 60) + hill(400, "#7a8a70", 5, 50) + hill(470, "#8a8a58", 7, 30)
    b += rect(0, 500, W, 400, "#d8b57a") + path("M0 560 Q700 520 1600 600 L1600 900 L0 900 Z", "#e0c28a") + path("M0 700 Q800 640 1600 700 L1600 900 L0 900 Z", "#d2ae74")
    b += tufts(3, 560, 880, 24, "#8a8a48")
    for x, y in ((300, 760), (460, 800), (1120, 745)):
        b += path(f"M{x} {y} q18 -8 36 0 l16 -4 l-14 8 l-38 4 Z", "#4a4a30") + line(x + 36, y, x + 52, y - 4, "#4a4a30", 3)
    # a mirage band over the road
    b += rect(0, 520, W, 14, "#fff4d0", 0, op(.35))
    # the cart heads left; Zelyony sings with open mouth, the others wilt
    b += b11_cart(1180, 820, 1.0, -1, people=(
        b11_vandyk_sit(150, -52, 1, 1, arm=[(40, 30), (84, 22)]) + zelyony(30, -52, 1, 1, sit=True, arm=[(20, 50), (46, 70)], tilt=-6) +
        baron(-80, -52, 1, 1, sit=True, tilt=8) + goncharov(-190, -52, 1, 1, sit=True, tilt=6, arm=[(20, 40), (40, 20)])))
    # the whip lashing at a lizard
    b += path("M850 560 Q760 440 560 650", "none", "#2e2018", 4)
    # the roe-buck, white with dark patches, frozen, half turned, a little herd hides in bushes behind
    rb = ell(0, -78, 46, 22, "#f4efe4") + "".join(path(f"M{x} -66 L{x+dx} -4", "none", "#f4efe4", 8) for x, dx in ((-32, -4), (-20, 4), (26, -2), (38, 4)))
    rb += path("M30 -84 Q56 -112 58 -132", "none", "#f4efe4", 18) + ell(62, -138, 15, 10, "#f4efe4") + circ(68, -140, 3, INK) + ell(-10, -84, 10, 7, "#2e2e30") + ell(18, -90, 12, 8, "#2e2e30") + ell(-30, -72, 7, 6, "#2e2e30")
    rb += path("M56 -146 Q50 -172 62 -182 M64 -146 Q72 -172 66 -184", "none", "#6a5a44", 4)
    b += g(rb, 330, 640, 1.2, 1)
    b += ell(120, 640, 90, 34, "#5a7a38") + ell(40, 620, 70, 34, "#4a6a30") + ell(200, 630, 50, 24, "#6a8a40")
    return b


# ================================================================ 1106
def b11_laid_table():
    b = rect(0, 0, W, 640, "#ece4d0") + rect(0, 0, W, 90, "#6a4a30") + "".join(rect(x, 0, 18, 90, "#3a2418") for x in range(120, W, 340)) + rect(0, 640, W, 260, "#9a7448") + "".join(line(0, 660 + k * 36, W, 660 + k * 36, "#6a4a2a", 2, op(.4)) for k in range(7))
    b += b11_shutter_window(1150, 150, 150, 220, open_=True, glass="#a8d0e8") + rect(1150, 360, 150, 14, "#e8dfc8")
    b += b11_shutter_window(150, 160, 130, 200, open_=True, glass="#a8d0e8")
    b += rect(560, 110, 300, 200, "#7a5a38", 4) + rect(572, 122, 276, 176, "#c8b896") + ell(710, 200, 34, 44, "#c8a888") + path("M650 296 Q710 230 770 296 Z", "#3a2a20") + path("M676 200 Q710 140 744 200 Q710 176 676 200 Z", "#6a5a50") + rect(696, 236, 28, 14, "#f4f0e4")  # a dark old portrait
    b += rect(560, 110, 300, 200, "none", 0, 'stroke="#3a2418" stroke-width="8"')
    # standing hostesses behind the table
    b += b11_hostess(700, 760, 1.12, 1, arm=[(10, 70), (-2, 126)]) + b11_hostess(1060, 760, 1.12, -1, dress="#4a4048", arm=[(20, 60), (60, 100)])
    # guests at the ends
    b += baron(190, 860, 1.05, 1, sit=True, seat="#6a4a2c", arm=[(40, 50), (84, 80)]) + goncharov(410, 860, 1.05, 1, sit=True, seat="#6a4a2c", arm=[(30, 50), (80, 82)])
    b += zelyony(1400, 860, 1.1, -1, sit=True, seat="#6a4a2c", arm=[(40, 50), (86, 70)])
    # table with its odd dishes
    b += table(900, 650, 700, 220, "#f4f0e2")
    r = R(4)
    for x in range(620, 1200, 120):
        b += plate(x, 660 + r.uniform(-4, 6), r.choice(["#b8602c", "#e8c85a", "#7a2a3a", "#8aa04a"]), .9)
    b += ell(840, 616, 70, 36, "#d8c25a") + path("M790 616 q50 -34 100 0", "none", "#7a9a3a", 8)   # long watermelon
    b += ell(1010, 618, 56, 28, "#3a7a3a") + path("M960 618 q50 -26 100 0", "none", "#9ac86a", 6)
    for x, c in ((660, "#f4f0e0"), (760, "#c8c0a8"), (1120, "#e8e0c8")):
        b += rect(x - 12, 560, 24, 62, c, 4) + rect(x - 8, 548, 16, 14, r.choice(["#8a3a2a", "#2a5a8a", "#4a4a4a"]), 3)
    b += rect(930, 570, 14, 44, "#a8a49a") + ell(937, 568, 12, 6, "#2e2e30")  # pepper pot with a broken head
    b += path("M440 800 L1260 800", "none", "none", 0)
    return b


# ================================================================ 1107
def b11_evening_balconies():
    b = sky_day("#78a0d0", "#f6d8a0", 520) + glow(280, 330, 400, "#ffd890", .5)
    b += hill(300, "#8a9a88", 4, 30)
    # a row of Cape-Dutch houses, shutters open, the porches in front
    for k, (cx, w) in enumerate(((200, 380), (680, 420), (1160, 400), (1560, 300))):
        wall = ("#f4efe2", "#f0e6cc", "#f6f2e6", "#ece0c4")[k]
        b += rect(cx - w / 2, 380, w, 230, wall) + path(f"M{cx-w/2-24:.0f} 384 L{cx-w/2+40:.0f} 296 L{cx+w/2-40:.0f} 296 L{cx+w/2+24:.0f} 384 Z", "#a8905a")
        b += b11_gable(cx, 394, 130, 150, wall)
        for sx in (-1, 1):
            b += b11_shutter_window(cx + sx * 110 - 22, 440, 44, 84)
        b += rect(cx - 30, 500, 60, 110, "#4a3220")
        b += rect(cx - w / 2 - 10, 610, w + 20, 18, "#d8cdb4") + rect(cx - w / 2 - 10, 628, w + 20, 8, "#a89c80")
    for x, sc in ((430, 1.0), (900, 1.1), (1380, 1.0)):
        b += b11_oak(x, 640, 400 * sc, int(x), leaf=("#3f6a30", "#4f7a3a", "#2f5a2a"))
    b += rect(0, 636, W, 264, "#d6b480") + path("M0 760 Q800 700 1600 760 L1600 900 L0 900 Z", "#c8a068")
    # the people on the porches
    b += man(150, 616, .9, 1, sit=True, seat="#6a4a2c", coat="#3a3a40", hair="#8a8478", style="bald") + woman(280, 616, .9, -1, sit=True, seat="#6a4a2c", dress="#5a4a50", hair="#cfc8b8", arm=[(20, 70), (50, 90)])
    b += b11_boer_sit(660, 616, .95, 1, seat="#6a4a2c", coat="#4a4038") + b11_hostess(800, 616, .95, -1, sit=True, seat="#6a4a2c")
    b += b11_hostess(1180, 616, .95, 1, sit=True, seat="#6a4a2c", dress="#3a4a58") + b11_girl(1330, 616, .9, -1, sit=True, seat="#6a4a2c")
    # Goncharov, Weirich and the two Danish brothers stroll right along the road
    b += goncharov(540, 880, 1.15, 1, arm=[(20, 60), (36, 98)])
    b += b11_weirich(760, 860, 1.05, 1, arm=[(20, 50), (60, 70)])
    b += man(960, 850, 1.0, -1, coat="#3a3a48", trousers="#2e2e3a", hair="#b89a5a", style="short", beard=("#b89a5a", 22), arm=[(26, 56), (60, 70)])
    b += man(1100, 880, 1.1, -1, coat="#4a4a58", trousers="#2e2e3a", hair="#a8884a", style="short", moust="#a8884a", arm=[(20, 50), (40, 90)])
    return b




# ================================================================ 1109
def b11_doctor_visits():
    b = wall("#8a6a44", "#7a5a38", "#4a3220", 660, 3) + rect(0, 0, W, 90, "#4a3220", 0, op(.4))
    b += window(980, 120, 300, 280, sky=("#10182e", "#222e52"), rain=False, curtain="#7a3a34", garden=False)
    b += ell(1130, 200, 5, 5, "#f4efe0") + ell(1180, 160, 4, 4, "#f4efe0")
    b += rug(800, 800, 560, "#5a2a2c")
    # round table with the lamp and Danish wine
    b += table(330, 640, 420, 170, "#e8dcc0") + lamp(330, 640, .9, "#c8603c", True)
    for k, x in enumerate((220, 260, 420)):
        b += rect(x - 10, 560, 20, 82, "#3a5a3a", 4) + rect(x - 4, 540, 8, 24, "#3a5a3a")
    b += ell(380, 640, 18, 6, "#b8c8d8")
    b += goncharov(150, 880, 1.0, 1, sit=True, seat="#6a4a2c", arm=[(30, 40), (40, 6)], tilt=-6)
    b += zelyony(480, 880, 1.0, -1, sit=True, seat="#6a4a2c", arm=[(30, 30), (24, -16)], tilt=8)
    # the doctor peers at the three "Russians"
    b += b11_doctor(760, 880, 1.12, 1, tilt=0, arm=[(30, 80), (44, 56)], arm2=[(8, 80), (12, 130)])
    b += baron(1040, 880, 1.12, -1, arm=[(10, 70), (4, 130)]) + b11_weirich(1230, 880, 1.1, -1, arm=[(10, 70), (4, 130)]) + posyet(1400, 880, 1.1, -1, arm=[(10, 70), (4, 130)])
    return b


# ================================================================ 1110
def b11_camphor_morning():
    b = sky_day("#a8c8e4", "#fbe4c0", 480) + glow(1300, 220, 460, "#fff0c0", .5) + sun(1300, 230, 46)
    b += hill(300, "#9ab0b8", 3, 40) + hill(380, "#86a468", 5, 40) + hill(450, "#6f9a48", 8, 30)
    # farms like dachas dotted on green hills
    for x, y, s in ((200, 400, .3), (520, 440, .26), (860, 420, .22)):
        b += house(x, y, s, "#f4efe2", "#a08650")
    b += rect(0, 520, W, 380, "#c98a58") + path("M0 700 Q800 640 1600 700 L1600 900 L0 900 Z", "#d6a874") + b11_cape_sky_hills(0).replace("<", "<", 0)[:0]
    b += path("M0 540 Q500 520 1000 560 Q1400 580 1600 600 L1600 640 Q1200 610 800 600 Q300 590 0 600 Z", "#6f9a48")
    # the camphor tree (like an aspen): slim trunk, oblong leaves
    r = R(9)
    tx = 1100
    b += path(f"M{tx-12} 780 Q{tx-8} 560 {tx-4} 380 L{tx+8} 380 Q{tx+14} 560 {tx+20} 780 Z", "#6a5a48")
    for dx, dy in ((-130, -60), (-60, -130), (90, -90), (150, -20), (20, -40), (-110, 10)):
        b += path(f"M{tx+4} 420 Q{tx+dx*.4:.0f} {420+dy*.4:.0f} {tx+dx} {380+dy}", "none", "#6a5a48", 10)
    for _ in range(150):
        b += ell(tx + r.uniform(-190, 190), 330 + r.uniform(-130, 90) * (1 - abs(r.uniform(-1, 1)) * .3), r.uniform(16, 26), r.uniform(8, 13), r.choice(["#6a8a3c", "#7a9a48", "#5a7a34", "#86a650"]))
    # the two carriages stopped further back
    b += b11_cart(130, 640, .46, 1, people=b11_vandyk_sit(150, -52) + zelyony(30, -52, 1, 1, sit=True), horses=True)
    # Goncharov plucks a branch, Posyet sniffs a leaf, the doctor Ferstfeld points at the view, Weirich holds a sprig to his nose
    b += goncharov(960, 860, 1.2, 1, arm=[(30, 40), (70, 10)], arm2=[(26, 60), (60, 80)]) + posyet(740, 850, 1.15, 1, arm=[(30, 50), (60, 18)])
    b += b11_doctor(520, 870, 1.2, 1, arm=[(30, 40), (110, 20)]) + b11_weirich(1280, 870, 1.15, -1, arm=[(30, 50), (50, 14)])
    b += path("M1030 640 q40 -20 70 -10 M1060 650 q36 -10 56 0", "none", "#6a8a3c", 6)
    return b


# ================================================================ 1111
def b11_rutted_road():
    b = sky_day("#8ab4dc", "#f2e8d0", 440) + cloud(400, 120, 1.2, o=.8) + hill(300, "#7a8fa0", 3, 50) + hill(380, "#7a9a68", 6, 40)
    b += path("M0 440 Q600 380 1600 300 L1600 900 L0 900 Z", "#b8683e")
    # three ruts like three branches and a hump between
    b += path("M0 800 Q500 650 1000 520 Q1300 440 1600 400", "none", "#6a3220", 40) + path("M0 880 Q600 760 1100 640 Q1400 560 1600 500", "none", "#6a3220", 34) + path("M200 900 Q700 800 1200 720 Q1450 660 1600 620", "none", "#6a3220", 28)
    b += ell(820, 700, 200, 56, "#c8784a") + ell(820, 692, 130, 30, "#d89060")
    b += tufts(4, 440, 880, 30, "#6a7a3a")
    b += b11_quince_bush(1400, 460, .6, 3).replace("#e8c83a", "#587a38").replace("#d8b830", "#587a38")
    # the doctor's cabriolet far below-left
    b += b11_cart(420, 830, .55, 1, people=b11_doctor(120, -52, 1.0, 1, sit=True) , horses=True)
    # our cart leaps over the hump, tilted
    cart = b11_cart(0, 0, 1.0, 1, people=(
        b11_vandyk_sit(150, -52, 1, 1, arm=[(40, 30), (84, 14)]) + zelyony(30, -52, 1, 1, sit=True, arm=[(30, 40), (40, -10)], tilt=10) +
        baron(-80, -52, 1, 1, sit=True, arm=[(30, 40), (70, 40)]) + goncharov(-190, -52, 1, 1, sit=True, arm=[(30, 40), (60, 20)], tilt=-8)))
    b += f'<g transform="rotate(-9 1000 700)">{g(cart, 1000, 760, .92)}</g>'
    b += path("M1040 360 Q1100 280 1160 300", "none", "#2e2018", 3)
    b += ell(830, 770, 140, 14, "#000", op(.16))
    return b


# ================================================================ 1113
def b11_old_farmer_door():
    b = sky_day("#8ab4dc", "#f2ecd8", 400) + hill(260, "#8aa0b0", 3, 40) + hill(330, "#8a9a68", 6, 30)
    b += rect(0, 440, W, 460, "#c8a070")
    b += b11_farm_front(800, 640, 1200, 340, door_h=260)
    b += b11_oak(110, 660, 420, 4) + b11_oak(1500, 660, 380, 6)
    b += b11_stoep(800, 640, 1300)
    # open doorway with a dark interior: the housewife, the daughter and a relative in the shadow; the old man on the threshold, hand stretched out
    b += rect(752, 380, 96, 260, "#1c1410") + b11_hostess(770, 640, .66, 1) + b11_girl(838, 640, .64, -1)
    b += b11_old_boer(800, 668, .82, 1, arm=[(30, 40), (92, 40)])
    r = R(6)
    for k in range(34):
        x = r.uniform(240, 1360)
        if 730 < x < 870:
            continue
        b += b11_pumpkin(x, r.uniform(656, 690), r.uniform(18, 30))
    b += rect(0, 720, W, 180, "#c49868") + path("M0 760 Q800 720 1600 780 L1600 900 L0 900 Z", "#b88a58")
    b += "".join(b11_pumpkin(x, y, r_) for x, y, r_ in ((330, 712, 26), (380, 727, 22), (1200, 716, 24), (1290, 732, 28)))
    # steps up to the door; the party walks between the pumpkins; the doctor beams
    b += b11_doctor(250, 860, 1.15, 1, arm=[(30, 60), (60, 40)])
    b += posyet(500, 880, 1.25, 1, arm=[(26, 60), (60, 90)]) + goncharov(1000, 880, 1.2, -1, arm=[(26, 60), (40, 100)]) + baron(1170, 870, 1.15, -1) + zelyony(1350, 880, 1.15, -1)
    return b


# ================================================================ 1114
def b11_trellis_talk():
    b = rect(0, 0, W, 900, "#f1ead8") + rect(0, 700, W, 200, "#c49868") + rect(0, 660, W, 44, "#d8cdb4")
    b += b11_shutter_window(120, 330, 90, 160) + b11_shutter_window(1330, 330, 90, 160)
    b += rect(700, 300, 200, 360, "#4a3220") + rect(700, 300, 200, 12, "#e8dfc8")
    # the trellis over the porch: beams and the vine with yellow bunches hanging
    b += rect(0, 40, W, 28, "#5a3a22") + "".join(rect(x, 40, 14, 640, "#5a3a22") for x in (40, 520, 1080, 1540))
    r = R(11)
    for _ in range(90):
        x, y = r.uniform(0, W), r.uniform(10, 150)
        b += ell(x, y, r.uniform(28, 56), r.uniform(16, 28), r.choice(["#6a9a3a", "#7aaa44", "#d0b840", "#5a8a30", "#c8a838"]), op(.95))
    for _ in range(46):
        x, y = r.uniform(30, W - 30), r.uniform(120, 200)
        b += path(f"M{x:.0f} {y-30:.0f} L{x:.0f} {y:.0f}", "none", "#5a6a28", 3) + "".join(circ(x + r.uniform(-11, 11), y + k * 12 + r.uniform(0, 6), 8, "#e8d058") for k in range(6))
    b += b11_pumpkin(160, 730, 30) + b11_pumpkin(1450, 740, 30) + b11_pumpkin(1380, 700, 22)
    # the old farmer and his son show the vine; Posyet speaks Dutch; Goncharov, baron, Zelyony
    b += b11_old_boer(400, 880, 1.15, 1, arm=[(40, 40), (110, -20)])
    b += b11_son(640, 870, 1.1, 1, arm=[(30, 40), (70, 60)])
    b += posyet(960, 890, 1.2, -1, arm=[(30, 50), (80, 30)]) + goncharov(1160, 880, 1.2, -1, arm=[(20, 60), (30, 100)]) + baron(1330, 880, 1.15, -1)
    b += zelyony(1500, 890, 1.15, -1, arm=[(40, 20), (70, -90)])
    return b


# ================================================================ 1116
def b11_farm_breakfast():
    b = rect(0, 0, W, 640, "#f3ecd8") + rect(0, 0, W, 60, "#8a6a44") + rect(0, 640, W, 260, "#a07a4c") + "".join(line(0, 660 + k * 40, W, 660 + k * 40, "#6a4a2a", 2, op(.35)) for k in range(7))
    b += b11_shutter_window(120, 130, 180, 240, open_=True, glass="#a8d0e8") + b11_shutter_window(1300, 130, 180, 240, open_=True, glass="#a8d0e8")
    # the carved wooden Dutch coat of arms on the wall
    b += path("M700 120 L900 120 L900 250 Q800 330 700 250 Z", "#6a4428") + path("M716 136 L884 136 L884 246 Q800 312 716 246 Z", "#8a5c36") + path("M745 150 l30 0 l-15 60 Z M805 150 l50 0 l-25 90 Z", "#c89a54") + path("M720 120 Q800 70 880 120", "none", "#5a3a22", 10)
    b += circ(800, 82, 12, "#c89a54") + path("M690 270 Q760 350 800 330 Q840 350 910 270", "none", "#5a3a22", 8)
    # seated company behind the long table
    b += b11_old_boer(190, 800, 1.0, 1, sit=True, seat="#6a4a2c", arm=[(30, 50), (80, 80)]) if False else ""
    b += baron(300, 800, 1.1, 1, sit=True, seat="#6a4a2c", arm=[(30, 40), (60, 90)], tilt=-4)
    b += goncharov(560, 800, 1.1, 1, sit=True, seat="#6a4a2c", arm=[(30, 50), (80, 82)])
    b += zelyony(1000, 800, 1.1, -1, sit=True, seat="#6a4a2c", arm=[(30, 50), (82, 70)])
    b += b11_old_boer(1240, 800, 1.1, -1, sit=True, seat="#6a4a2c", arm=[(30, 50), (80, 80)])
    b += b11_hostess(800, 760, 1.12, 1, arm=[(30, 50), (80, 90)])
    b += table(800, 640, 1300, 220, "#f6f2e6") + rect(150, 770, 1300, 70, "#ebe4d2")
    r = R(8)
    # dishes of fruit: grapes of several kinds, figs, pomegranates, pears, melons, little rolls
    for x in range(260, 1360, 120):
        b += ell(x, 650, 54, 12, "#dfe3ea") + ell(x, 645, 44, 9, "#f4f0e4")
        kind = r.choice("gfpmr")
        col = {"g": "#a8d060", "f": "#6a3a5a", "p": "#d8402a", "m": "#e8d870", "r": "#c8a050"}[kind]
        for k in range(5):
            b += circ(x - 24 + k * 12, 636 - (k % 2) * 8, 11, col)
    for x in (430, 1130):
        b += g(path("M-22 0 L-28 -80 L28 -80 L22 0 Z", "#9aa4b0") + rect(-8, -100, 16, 22, "#9aa4b0") + path("M28 -60 q30 -6 22 -30", "none", "#9aa4b0", 8) + path("M-6 -110 q-8 -26 6 -34 q8 -12 -6 -30", "none", "#ffffff", 5, op(.6)), x, 616, 1.1)
    return b


# ================================================================ 1118
def b11_cosy_house():
    b = rect(0, 0, W, 660, "#e8dcc0") + rect(0, 0, W, 70, "#5a3a22") + rect(0, 660, W, 240, "#8a6a44") + "".join(line(0, 680 + k * 40, W, 680 + k * 40, "#5a3a22", 2, op(.35)) for k in range(6))
    # a bright open door into the garden at the back with a vine-covered terrace
    b += rect(560, 120, 480, 540, "#bfe0f0") + rect(560, 120, 480, 200, "#8ec4e8") + rect(560, 330, 480, 330, "#7aa850") + path("M560 420 Q800 360 1040 420 L1040 660 L560 660 Z", "#5a8a3c")
    b += "".join(circ(640 + k * 70, 380 + (k % 3) * 14, 26, "#4f7a3a") for k in range(6)) + "".join(circ(650 + k * 80, 440 + (k % 2) * 16, 7, "#e8d058") for k in range(5))
    b += rect(540, 100, 20, 560, "#5a3a22") + rect(1040, 100, 20, 560, "#5a3a22") + rect(540, 100, 520, 24, "#5a3a22")
    b += path("M560 660 L460 900 L1140 900 L1040 660 Z", "#fff0c0", e=op(.4))
    # the cupboard on the right and the shy girl
    b += rect(1180, 180, 300, 480, "#6a4428") + rect(1196, 196, 128, 220, "#7a5232") + rect(1336, 196, 128, 220, "#7a5232") + rect(1196, 428, 268, 220, "#7a5232") + circ(1316, 300, 6, "#c89a54") + circ(1344, 300, 6, "#c89a54")
    b += woman(1130, 880, 1.2, -1, dress="#6a6a74", hair="#8a6a44", style="bun", arm=[(10, 60), (-40, 40)], tilt=-8, collar="#e8e0cc")
    # the baron and Goncharov have run in, hot, and ask for breakfast and dinner
    b += baron(330, 880, 1.2, 1, arm=[(30, 40), (86, 6)]) + goncharov(620, 890, 1.2, 1, arm=[(20, 60), (36, 98)], arm2=[(-20, 40), (-30, 96)]) + zelyony(120, 890, 1.15, 1, arm=[(20, 50), (60, 80)])
    # table with a cloth and a bowl of grapes
    b += table(870, 700, 340, 190, "#f0e8d4") + ell(870, 690, 60, 14, "#dfe3ea") + "".join(circ(850 + k * 14, 676 - (k % 2) * 8, 11, "#a8d060") for k in range(4))
    return b


SCENES_11 = [
    ("IV", 148, "1101_somerset_green_street", _h("b11_somerset_street")),
    ("IV", 149, "1102_quinces_in_the_cart", b11_quinces),
    ("IV", 150, "1103_hot_road_roebuck", b11_hot_road),
    ("IV", 151, "1104_river_ravine", _h("b11_river_ravine")),
    ("IV", 152, "1105_stellenbosch_oak_avenue", _h("b11_oak_avenue")),
    ("IV", 155, "1106_the_laid_table", b11_laid_table),
    ("IV", 157, "1107_evening_balconies", b11_evening_balconies),
    ("IV", 158, "1108_starry_night_town", _h("b11_starry_night")),
    ("IV", 159, "1109_doctor_visits_the_russians", b11_doctor_visits),
    ("IV", 162, "1110_camphor_tree_morning", b11_camphor_morning),
    ("IV", 163, "1111_the_rutted_road", b11_rutted_road),
    ("IV", 164, "1112_farm_elsenburg_on_the_hill", _h("b11_farm_on_hill")),
    ("IV", 165, "1113_the_old_farmer_at_the_door", b11_old_farmer_door),
    ("IV", 168, "1114_in_the_vineyard_trellis", b11_trellis_talk),
    ("IV", 170, "1115_vineyard_and_almond_garden", _h("b11_vineyard_garden")),
    ("IV", 171, "1116_the_farm_breakfast", b11_farm_breakfast),
    ("IV", 174, "1117_terrace_village_panorama", _h("b11_terrace_panorama")),
    ("IV", 176, "1118_the_cosy_little_house", b11_cosy_house),
]

PART_ART_11 = {}

FIGURES_11 = [
    {"part": "IV", "after": 150, "art": "1103_hot_road_roebuck", "caption": "The hot road to Stellenbosch: a roe-buck freezes at the sound of the shouting", "caption_ru": "Жаркая дорога к Стелленбошу: козел замер на дороге"},
    {"part": "IV", "after": 155, "art": "1106_the_laid_table", "caption": "A table of odd dishes, poverty and warm welcome", "caption_ru": "Стол с разнокалиберной посудой: бедность и радушие"},
    {"part": "IV", "after": 167, "art": "1113_the_old_farmer_at_the_door", "caption": "The old Dutch farmer on his threshold among the pumpkins", "caption_ru": "Старик-голландец на пороге среди тыкв"},
    {"part": "IV", "after": 175, "art": "1117_terrace_village_panorama", "caption": "The green terrace village under the mountain", "caption_ru": "Зелёное местечко на склоне горы"},
]

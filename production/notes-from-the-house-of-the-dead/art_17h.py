from dead_common import *
import math

# Block 17h: the four pictures of part II.9-II.10 that have no people (plan_17.json, people false).
# Each function returns the svg body only; the caller wraps it with artlib.svg().


def b17h_pfill(d, stops, e=""):
    """a path filled with a vertical gradient; stops = [(offset, colour, opacity), ...]"""
    i = artlib._id()
    st = "".join(f'<stop offset="{off}" stop-color="{c}" stop-opacity="{o}"/>' for off, c, o in stops)
    return f'<defs><linearGradient id="{i}" x1="0" y1="0" x2="0" y2="1">{st}</linearGradient></defs>' + path(d, f"url(#{i})", None, 0, e)


def b17h_grad(x, y, w, h, stops):
    return b17h_pfill(f"M{x} {y} H{x + w} V{y + h} H{x} Z", stops)


def b17h_clouds(seed, n, x0, x1, y0, y1, cols, rx=(120, 320), ry=(14, 40), o=(.25, .6)):
    """flat soft cloud banks: ellipses of random size and tint"""
    r = R(seed)
    return "".join(ell(r.uniform(x0, x1), r.uniform(y0, y1), r.uniform(*rx), r.uniform(*ry), r.choice(cols), op(f"{r.uniform(*o):.2f}")) for _ in range(n))


def b17h_dust(seed, n, x0, x1, y0, y1, col, o=(.2, .5), rx=(10, 40), ry=(2, 6)):
    """thin patches of snow or dust on the ground"""
    r = R(seed)
    return "".join(ell(r.uniform(x0, x1), r.uniform(y0, y1), r.uniform(*rx), r.uniform(*ry), col, op(f"{r.uniform(*o):.2f}")) for _ in range(n))


def b17h_bez(p0, p1, p2, p3, n=24):
    """points of a cubic bezier curve"""
    out = []
    for k in range(n + 1):
        t = k / n
        u = 1 - t
        out.append((u ** 3 * p0[0] + 3 * u * u * t * p1[0] + 3 * u * t * t * p2[0] + t ** 3 * p3[0],
                    u ** 3 * p0[1] + 3 * u * u * t * p1[1] + 3 * u * t * t * p2[1] + t ** 3 * p3[1]))
    return out


def b17h_widths(n, a, b):
    return [a + (b - a) * k / (n - 1) for k in range(n)]


def b17h_side(pts, d):
    """the polyline pts moved sideways by d (a number, or a list per point)"""
    n = len(pts)
    out = []
    for k, (x, y) in enumerate(pts):
        x0, y0 = pts[max(k - 1, 0)]
        x1, y1 = pts[min(k + 1, n - 1)]
        ln = math.hypot(x1 - x0, y1 - y0) or 1.0
        dd = d[k] if isinstance(d, list) else d
        out.append((x - (y1 - y0) / ln * dd, y + (x1 - x0) / ln * dd))
    return out


def b17h_ribbon(pts, widths, col, e=""):
    """a flat band (road, river, track) along pts, half-width widths[k] at point k"""
    seq = b17h_side(pts, widths) + b17h_side(pts, [-v for v in widths])[::-1]
    return path("M" + " L".join(f"{p:.1f} {q:.1f}" for p, q in seq) + " Z", col, None, 0, e)


def b17h_poly(pts, col, w, e=""):
    return path("M" + " L".join(f"{p:.1f} {q:.1f}" for p, q in pts), "none", col, w, e)


def b17h_soft(inner, d=2.0):
    """a group blurred a little (soft flakes, smoke)"""
    i = artlib._id()
    return f'<defs><filter id="{i}" x="-40%" y="-40%" width="180%" height="180%"><feGaussianBlur stdDeviation="{d}"/></filter></defs><g filter="url(#{i})">{inner}</g>'


def b17h_flakes(seed, n, rmin, rmax, o=(.4, .9), cols=("#ffffff", "#e8eefa")):
    r = R(seed)
    return "".join(circ(r.uniform(0, W), r.uniform(0, H), r.uniform(rmin, rmax), r.choice(cols), op(f"{r.uniform(*o):.2f}")) for _ in range(n))


def b17h_blades(seed, n, x0, x1, base, hmin, hmax, cols, bend=(-30, 30), w=3):
    """grass blades rising from y = base, bending by a random amount"""
    r = R(seed)
    out = ""
    for _ in range(n):
        x = r.uniform(x0, x1)
        b0 = base + r.uniform(-8, 8)
        hh = r.uniform(hmin, hmax)
        bd = r.uniform(*bend)
        out += path(f"M{x:.0f} {b0:.0f} Q{x + bd * .3:.0f} {b0 - hh * .6:.0f} {x + bd:.0f} {b0 - hh:.0f}", "none", r.choice(cols), w * r.uniform(.7, 1.2))
    return out


def b17h_stake_list(x0, x1, h, seed, step=24, hv=(-14, 14)):
    """(x, height) of each stake of a palisade from x0 to x1; shared by the drawing and the tips"""
    r = R(seed)
    out = []
    x = x0
    while x < x1:
        out.append((x, h + r.uniform(*hv)))
        x += step - 1
    return out


def b17h_stakes(x0, x1, base, h, seed, col, lit, step=24, hv=(-14, 14), shine=False):
    """a palisade of pointed timber stakes standing on y = base, lit on the left edge, shaded on the right"""
    out = ""
    for x, hh in b17h_stake_list(x0, x1, h, seed, step, hv):
        top = base - hh
        tip = top - step * .9
        out += path(f"M{x:.0f} {base} L{x:.0f} {top:.0f} L{x + step / 2:.0f} {tip:.0f} L{x + step:.0f} {top:.0f} L{x + step:.0f} {base} Z", col)
        out += line(x + step * .22, top + 8, x + step * .22, base, lit, 3, op(.5))
        out += line(x + step * .8, top + 6, x + step * .8, base, "#00000040", 3)
        if shine:
            out += ell(x + step * .3, top + hh * .42, 2.2, 15, "#d4dce6", op(.35))
    return out


def b17h_crow(x, y, s=1.0):
    """a crow perched with its feet at (x, y)"""
    b = ell(0, -12, 13, 7, "#16141c") + circ(11, -20, 6, "#16141c") + path("M16 -22 L27 -18 L16 -15 Z", "#2a2420")
    b += path("M-10 -12 L-30 -8 L-12 -6 Z", "#16141c") + line(-2, -4, -2, 0, "#2a2420", 2) + line(3, -4, 3, 0, "#2a2420", 2)
    return g(b, x, y, s)


def b17h_dark_stripes(x, y, w, h, n, c1, c2):
    return "".join(rect(x + k * w / n, y, w / n, h, c1 if k % 2 == 0 else c2) for k in range(n))


def b17h_window(x, y, w, h):
    """a small barred window with warm tallow light"""
    b = rect(x - 4, y - 4, w + 8, h + 8, "#2a1e18") + b17h_grad(x, y, w, h, [(0, "#ffd27a", 1), (1, "#e0903a", 1)])
    b += rect(x + w / 2 - 2, y, 4, h, "#2a1e18") + rect(x, y + h / 2 - 2, w, 4, "#2a1e18")
    return b + glow(x + w / 2, y + h / 2, 44, "#ffc060", .4)


def b17h_birch(x, base, h, seed, lean=0.0, leaves=("#a8a860", "#8a9a58", "#c8b860", "#d4b850")):
    """a slim birch: white trunk with dark bark marks, a loose canopy of leaves"""
    r = R(seed)
    top = base - h
    tx = x + lean
    b = path(f"M{x:.0f} {base} C{x + lean * .3:.0f} {base - h * .5:.0f} {x + lean * .7:.0f} {base - h * .8:.0f} {tx:.0f} {top:.0f}", "none", "#ece6da", 11)
    for _ in range(int(h / 20)):
        t = r.uniform(.08, .95)
        b += rect(x + lean * t * .6 - 3, base - h * t, 6, 3, "#3a3028")
    b += line(tx, top + h * .25, tx + 60, top + h * .12, "#ece6da", 5) + line(tx, top + h * .35, tx - 50, top + h * .22, "#ece6da", 5)
    for _ in range(12):
        b += ell(tx + r.uniform(-70, 70), top + r.uniform(-10, 50), r.uniform(26, 44), r.uniform(16, 26), r.choice(leaves), op(".9"))
    return b


# ---------------------------------------------------------------- II.9: the gate of the new company, raw grey morning
def gate_new_company():
    b = b17h_grad(0, 0, W, 640, [(0, "#686e74", 1), (.5, "#9a9ea2", 1), (.85, "#c4c4be", 1), (1, "#d8d2ac", 1)])
    b += glow(800, 360, 720, "#f2e7a6", .5)
    b += b17h_clouds(11, 18, -120, 1720, 30, 220, ["#5a6068", "#70777e"], rx=(220, 440), ry=(22, 46), o=(.35, .6))
    b += b17h_clouds(12, 14, -80, 1680, 170, 330, ["#9aa0a6", "#b2b6ba", "#c4c6c4"], rx=(180, 360), ry=(14, 30), o=(.4, .7))
    b += rect(0, 318, W, 16, "#ece4b4", 0, op(.35))
    b += hill(346, "#7e8286", 91, amp=6)
    # the wet ground, puddles reflecting the sky, the first snow in the ruts
    b += vgrad(0, 630, W, 270, "#5c544c", "#28221e")
    b += b17h_dust(21, 90, 0, W, 640, 900, "#e4eaf0", (.2, .45), (18, 70), (3, 8))
    for x, y, rx in ((180, 716, 70), (430, 780, 54), (1000, 752, 80), (1420, 800, 60), (1300, 700, 36)):
        b += ell(x, y, rx, rx * .12, "#8e9aa8", op(.55)) + ell(x - rx * .2, y - 2, rx * .5, rx * .05, "#d4dce6", op(.6))
    for pts in (b17h_bez((500, 900), (640, 790), (745, 700), (792, 640), 24), b17h_bez((1120, 900), (1000, 790), (860, 700), (812, 640), 24)):
        b += b17h_ribbon(pts, b17h_widths(25, 24, 4), "#3e3530")
        b += b17h_poly(pts, "#e6ecf2", 2, op(.7))
    # the palisade: dark brown stakes, wet and shining
    b += b17h_stakes(0, W, 630, 270, 7, "#4a3626", "#8a6a4c", shine=True)
    b += rect(0, 430, W, 12, "#2e2218") + rect(0, 560, W, 12, "#2e2218")
    # the gate: two heavy leaves, plain board above, nothing written
    b += rect(720, 430, 160, 200, "#1c1612")
    b += rect(724, 430, 74, 200, "#4a3626") + rect(802, 430, 74, 200, "#4a3626") + rect(800, 430, 3, 200, "#1a1410")
    b += "".join(line(x, 430, x, 630, "#2a1e16", 2, op(.6)) for x in range(732, 880, 13))
    b += rect(724, 468, 152, 10, "#2a2622") + rect(724, 560, 152, 10, "#2a2622")
    b += circ(758, 500, 5, "#8a8a92") + circ(842, 500, 5, "#8a8a92") + circ(758, 592, 5, "#8a8a92") + circ(842, 592, 5, "#8a8a92")
    b += rect(712, 384, 176, 40, "#6e5840", 2) + rect(712, 384, 176, 6, "#86704e") + rect(712, 418, 176, 6, "#4e3e2c")
    b += circ(730, 402, 3, "#2a2018") + circ(870, 402, 3, "#2a2018")
    # the striped black-and-white sentry box on the left
    b += b17h_dark_stripes(500, 480, 72, 150, 6, "#1c1a18", "#f0ece0")
    b += path("M488 486 L536 446 L584 486 Z", "#2e2a28") + path("M492 484 L536 450 L580 484 L574 484 L536 456 L498 484 Z", "#f2f4f8", None, 0, op(.9))
    b += rect(520, 508, 32, 30, "#e8e4d8") + rect(524, 512, 24, 22, "#1c1c22") + rect(520, 600, 30, 30, "#2a2420")
    # the small whitewashed guard-house on the right, snow on its roof
    gx = 950
    b += rect(gx, 520, 170, 110, "#e8e4d8") + rect(gx + 130, 520, 40, 110, "#c8c2b2")
    b += rect(gx + 120, 478, 16, 34, "#5a5048")
    b += path(f"M{gx - 16} 528 L{gx + 85} 462 L{gx + 186} 528 Z", "#4a4440")
    b += path(f"M{gx - 16} 528 L{gx + 85} 462 L{gx + 186} 528 L{gx + 180} 520 L{gx + 85} 458 L{gx - 10} 520 Z", "#f2f4f8", None, 0, op(.9))
    b += rect(gx + 28, 556, 34, 32, "#e8e4d8") + rect(gx + 32, 560, 26, 24, "#2a2c34") + rect(gx + 104, 560, 40, 70, "#4a3424")
    # a few straw bundles and a wooden barrel by the guard-house
    b += ell(1190, 636, 34, 13, "#c8b070") + ell(1196, 622, 30, 11, "#d8c080")
    b += "".join(line(1162 + k * 9, 634, 1170 + k * 9, 644, "#9a8450", 2) for k in range(6))
    b += rect(1270, 570, 48, 80, "#7a5a3a", 8) + ell(1294, 570, 24, 7, "#9a7a52") + rect(1268, 584, 52, 5, "#3a3030") + rect(1268, 630, 52, 5, "#3a3030")
    # crows perched on the stake tips
    stakes = b17h_stake_list(0, W, 270, 7)
    for k in (9, 24, 41, 55):
        x, hh = stakes[k]
        b += b17h_crow(x + 12, 630 - hh - 21.6 + 2, 1.1)
    b += tufts(33, 680, 880, 26, "#6e6050")
    b += rect(0, 0, W, H, "#8aa0b8", 0, op(".1"))
    return b


# ---------------------------------------------------------------- II.9: the steppe seen beyond the palisade, hot June morning
def steppe_beyond_palisade():
    b = b17h_grad(0, 0, W, 560, [(0, "#78aad6", 1), (.42, "#b2d2e8", 1), (.78, "#e4ecd8", 1), (1, "#f8ecd0", 1)])
    b += glow(1180, 500, 560, "#fff4cc", .6)
    b += b17h_clouds(31, 9, -100, 1700, 90, 240, ["#ffffff"], rx=(180, 340), ry=(4, 9), o=(.35, .7))
    b += b17h_clouds(32, 5, 0, 1600, 260, 330, ["#fbf6ea"], rx=(90, 200), ry=(6, 12), o=(.3, .5))
    b += b17h_grad(0, 440, W, 90, [(0, "#fff6e0", 0), (.5, "#fff8e6", .55), (1, "#fff6e0", 0)])
    # far blue hills and the open steppe, pale gold and dry green
    b += hill(462, "#8ea8c4", 41, amp=12)
    b += hill(492, "#a8bed2", 42, amp=8)
    b += b17h_grad(0, 500, W, 400, [(0, "#d8c68c", 1), (1, "#b49a5e", 1)])
    b += hill(522, "#cdb676", 43, amp=10)
    b += b17h_clouds(44, 26, 0, 1600, 530, 720, ["#a8a266", "#b8ab6e", "#9c9a62"], rx=(40, 120), ry=(6, 14), o=(.25, .45))
    b += hill(580, "#c4a86a", 45, amp=14)
    # the Irtysh: a thin silver stripe far away
    rv = b17h_bez((0, 498), (420, 486), (940, 512), (1600, 496), 40)
    b += b17h_ribbon(rv, b17h_widths(41, 1.2, 7), "#b4ccdc")
    b += b17h_ribbon(rv, b17h_widths(41, .5, 2.6), "#f4fbff", op(".85"))
    # the pale dust road winding from the river towards the foot of the picture
    rd = b17h_bez((1012, 508), (990, 600), (1130, 700), (1090, 900), 40)
    b += b17h_ribbon(rd, b17h_widths(41, 2, 44), "#a88e58", op(".45"))
    b += b17h_ribbon(rd, b17h_widths(41, 1.5, 40), "#efe4c4")
    b += b17h_ribbon(rd, b17h_widths(41, .8, 16), "#fbf4de", op(".85"))
    # the watch platform on the right, its ladder leaning down to the ground inside
    b += rect(1400, 560, 14, 260, "#5a4228") + rect(1520, 560, 14, 260, "#5a4228")
    b += rect(1370, 546, 210, 14, "#7a5a38") + rect(1370, 500, 210, 6, "#6a4c30") + "".join(rect(x, 506, 6, 40, "#6a4c30") for x in range(1374, 1580, 26))
    b += line(1392, 556, 1340, 880, "#7a5a36", 8) + line(1420, 556, 1372, 880, "#7a5a36", 8)
    for k in range(1, 10):
        t = k / 10
        yy = 556 + (880 - 556) * t
        b += line(1392 + (1340 - 1392) * t, yy, 1420 + (1372 - 1420) * t, yy, "#7a5a36", 5)
    # dry grass in the foreground, then the tall palisade stakes filling the bottom and the left edge
    b += tufts(46, 640, 720, 40, "#b8a060")
    b += b17h_blades(47, 90, 0, W, 760, 30, 90, ["#c8b070", "#b09858", "#d8c48a"], bend=(-30, 30))
    b += b17h_stakes(0, 210, 900, 700, 52, "#2c2118", "#6a5238", step=26, hv=(-20, 20))
    b += b17h_stakes(0, W, 900, 190, 53, "#352a1f", "#7a6048", hv=(-12, 12))
    return b


# ---------------------------------------------------------------- II.9: the search in the ravine, hot June evening
def search_ravine():
    b = b17h_grad(0, 0, W, 470, [(0, "#7596bc", 1), (.36, "#aabcd0", 1), (.7, "#f0d49c", 1), (1, "#f8b470", 1)])
    b += glow(1200, 400, 560, "#ffd98a", .7) + circ(1200, 380, 34, "#fff2b8")
    b += b17h_clouds(61, 8, -100, 1700, 40, 200, ["#ffffff"], rx=(160, 320), ry=(5, 10), o=(.25, .45))
    b += b17h_clouds(62, 8, -60, 1660, 300, 400, ["#f8e6c0", "#f2d4a4"], rx=(160, 300), ry=(10, 20), o=(.35, .6))
    # far: the pale town on its hill, a thin smoke from a distant village
    b += hill(418, "#c4b08a", 63, amp=6)
    b += path("M340 430 C400 392 480 384 540 396 C600 406 680 414 760 430 Z", "#cdbb98")
    for x, top in ((390, 402), (420, 398), (452, 404), (600, 404), (632, 398), (664, 406), (700, 410)):
        b += rect(x, top, 24, 430 - top, "#efe4cc") + path(f"M{x - 3} {top} L{x + 12} {top - 14} L{x + 27} {top} Z", "#9a7a58")
    b += rect(540, 322, 14, 80, "#efe6d0") + path("M536 324 L547 300 L558 324 Z", "#8a9ab0") + line(547, 300, 547, 288, "#8a7a5a", 2)
    b += b17h_soft(path("M1040 428 C1020 396 1058 368 1036 332 C1016 300 1046 278 1030 240", "none", "#fff6e4", 3, op(".55")), 1.2)
    # mid: the steppe, a birch grove on the right with long blue shadows
    b += hill(446, "#b59c6c", 64, amp=6)
    birches = ((1000, 250, 14, 71), (1080, 290, -10, 72), (1160, 230, 12, 73), (1240, 270, -8, 74), (1320, 210, 10, 75), (1390, 260, -12, 76))
    for x, h, lean, sd in birches:
        b += line(x, 560, x - 240, 630, "#2a3660", 12, op(".22"))
    for x, h, lean, sd in birches:
        b += b17h_birch(x, 560, h, sd, lean)
    b += b17h_blades(65, 120, 0, W, 560, 20, 60, ["#8a8a4a", "#a8a058", "#9a8a4c"], bend=(-16, 16), w=2.5)
    # the wooden crossroads sign with no writing, and the rutted cart track
    b += rect(752, 470, 14, 150, "#5a4228")
    b += path("M766 480 L840 472 L858 486 L836 502 L766 500 Z", "#9a7850") + line(766, 480, 836, 502, "#6a4c30", 2)
    b += path("M752 508 L676 500 L660 518 L682 532 L752 530 Z", "#9a7850") + line(752, 508, 682, 532, "#6a4c30", 2)
    track = b17h_bez((790, 440), (760, 520), (640, 640), (500, 900), 40)
    tw = b17h_widths(41, 2, 40)
    b += b17h_ribbon(track, tw, "#b8a078")
    b += b17h_poly(b17h_side(track, [w * .45 for w in tw]), "#7a6040", 3)
    b += b17h_poly(b17h_side(track, [-w * .45 for w in tw]), "#7a6040", 3)
    # the thicket of willows on the left, with broken branches and the trampled path through it
    trail = b17h_bez((400, 630), (440, 700), (520, 780), (560, 900), 30)
    b += b17h_ribbon(trail, b17h_widths(31, 6, 26), "#b49464", op(".85"))
    r = R(81)
    for x in (140, 260, 380, 520):
        b += ell(x, 640, 70, 24, "#4a5a34")
        for _ in range(14):
            bx = x + r.uniform(-30, 30)
            hh = r.uniform(60, 130)
            dx = r.uniform(-30, 30)
            b += line(bx, 650, bx + dx, 650 - hh, "#5a6a40", 3)
            b += ell(bx + dx, 650 - hh, 14, 8, r.choice(["#7a8a50", "#8a9858"]))
    b += line(300, 610, 350, 580, "#8a7a50", 4) + circ(350, 580, 3, "#e8d8b0") + line(120, 600, 150, 570, "#8a7a50", 4) + circ(150, 570, 3, "#e8d8b0")
    # the thorny bush with the forgotten grey cap, and the cold campfire ring on the far bank
    b += ell(460, 632, 40, 16, "#4a5a30")
    for k in range(12):
        a = 2 * math.pi * k / 12
        b += line(460, 632, 460 + 36 * math.cos(a), 632 + 14 * math.sin(a), "#2e3a1e", 2)
    b += path("M424 606 Q440 592 458 600 Q472 606 466 618 Q452 626 438 618 Q426 614 424 606 Z", "#8a8c8e") + line(430, 612, 462, 612, "#5a5c5e", 2)
    b += path("M440 620 L434 642", "none", "#8a8c8e", 4)
    for k in range(9):
        a = 2 * math.pi * k / 9
        b += ell(1100 + 40 * math.cos(a), 650 + 14 * math.sin(a), 9, 7, "#2a2624")
    b += ell(1100, 650, 30, 10, "#8a8680") + line(1080, 646, 1120, 656, "#1e1a18", 4) + line(1094, 640, 1110, 660, "#1e1a18", 3)
    # the dry ravine: far lip, dark floor, the near bank of crumbling sand
    b += path("M0 650 C300 632 700 688 1000 664 C1250 646 1450 640 1600 652 L1600 780 C1350 770 1100 790 850 776 C600 762 300 790 0 766 Z", "#3a2a1a")
    b += path("M0 650 C300 632 700 688 1000 664 C1250 646 1450 640 1600 652 L1600 672 C1450 660 1250 664 1000 684 C700 706 300 652 0 668 Z", "#1a120c", None, 0, op(".6"))
    b += b17h_pfill("M0 766 C300 790 600 762 850 776 C1100 790 1350 770 1600 780 L1600 900 L0 900 Z", [(0, "#d6b480", 1), (1, "#8a6a40", 1)])
    for y0 in (800, 834, 866):
        b += path(f"M0 {y0} Q400 {y0 - 10} 800 {y0 + 4} T1600 {y0 - 6}", "none", "#6a4c2a", 3, op(".5"))
    for x, y in ((120, 820), (340, 856), (640, 800), (900, 880), (1200, 830), (1480, 862), (520, 884)):
        b += ell(x, y, 12, 7, "#a88a5a") + ell(x + 4, y + 3, 7, 4, "#6a5030")
    b += path("M180 770 L210 760 L236 774 L214 786 Z", "#b89868") + path("M1010 772 L1040 764 L1062 778 L1036 788 Z", "#b89868")
    b += b17h_blades(82, 80, 0, W, 770, 30, 90, ["#8a8a4a", "#a8a058", "#6a6a38"], bend=(-30, 30))
    for x, y in ((160, 742), (420, 760), (760, 748), (1280, 744), (1500, 752)):
        b += ell(x, y, 16, 9, "#9eaa8e", op(".9")) + ell(x + 8, y - 6, 9, 6, "#b4c0a0", op(".8"))
    return b


# ---------------------------------------------------------------- II.10: the prison at dusk, the first snow
def prison_first_snow():
    b = b17h_grad(0, 0, W, 600, [(0, "#222844", 1), (.4, "#3a4168", 1), (.72, "#6c6294", 1), (.9, "#c88aa0", 1), (1, "#eea08a", 1)])
    b += glow(800, 560, 900, "#ffb090", .4)
    b += b17h_clouds(71, 14, -100, 1700, 30, 320, ["#363a5c", "#4a4e72", "#5c5a84"], rx=(160, 360), ry=(12, 30), o=(.3, .6))
    b += b17h_clouds(72, 8, 0, 1600, 420, 520, ["#c08aa6", "#b47c9a"], rx=(160, 300), ry=(8, 16), o=(.25, .5))
    b += hill(470, "#2c2a46", 81, amp=16)
    # the barracks: long dark timber roofs, snow on the ridges, tallow light in the barred windows
    for x0, w, top in ((110, 360, 248), (520, 230, 262), (1080, 320, 236), (1440, 130, 270)):
        b += rect(x0, top + 40, w, 200, "#3a2e2a")
        b += path(f"M{x0 - 12} {top + 44} L{x0 + w / 2} {top} L{x0 + w + 12} {top + 44} Z", "#2a2222")
        b += path(f"M{x0 - 12} {top + 44} L{x0 + w / 2} {top} L{x0 + w + 12} {top + 44} L{x0 + w + 4} {top + 36} L{x0 + w / 2} {top - 6} L{x0 - 4} {top + 36} Z", "#c8d0dc", None, 0, op(".6"))
        for wx in range(x0 + 24, x0 + w - 30, 64):
            b += b17h_window(wx, top + 80, 26, 26)
    b += rect(372, 252, 18, 40, "#2a2224")
    b += b17h_soft(path("M381 250 C362 220 402 190 380 160 C364 136 392 112 376 84", "none", "#8a86a8", 6, op(".5")), 3)
    # the high palisade of pointed stakes, snow on their tips
    b += b17h_stakes(0, W, 600, 230, 83, "#241e20", "#4a3c3a", hv=(-16, 16))
    for k, (x, hh) in enumerate(b17h_stake_list(0, W, 230, 83)):
        if k % 3 == 0:
            tipy = 600 - hh - 21.6
            b += path(f"M{x + 6:.0f} {tipy + 14:.0f} L{x + 12:.0f} {tipy:.0f} L{x + 18:.0f} {tipy + 14:.0f} Z", "#e8eef6", None, 0, op(".85"))
    # the closed gate with the amber lantern over it
    b += rect(760, 396, 80, 204, "#2e2018") + rect(840, 396, 80, 204, "#2e2018") + rect(798, 396, 4, 204, "#1a120c")
    b += "".join(line(x, 396, x, 600, "#1a120c", 2, op(".6")) for x in range(766, 836, 12))
    b += rect(758, 440, 164, 9, "#4a4038") + rect(758, 520, 164, 9, "#4a4038")
    b += line(800, 392, 800, 376, "#1e1814", 4)
    b += glow(800, 364, 240, "#ffb040", .6) + rect(792, 352, 16, 24, "#ffb040", 3) + rect(788, 348, 24, 5, "#2a2018") + path("M788 348 L800 336 L812 348 Z", "#2a2018")
    # the pale whitewashed stone guard-house beside the gate
    b += rect(900, 470, 150, 130, "#d8d2c4") + rect(1030, 470, 20, 130, "#b8b2a4")
    b += path("M890 474 L975 428 L1060 474 Z", "#3a3434") + path("M890 474 L975 428 L1060 474 L1054 478 L975 434 L896 478 Z", "#dfe4ec", None, 0, op(".8"))
    b += rect(930, 510, 22, 26, "#ffc060") + glow(941, 523, 60, "#ffc060", .35) + rect(966, 540, 30, 60, "#3a2c24")
    # the ground: frozen violet-dark earth, the rutted road from the gate, a first dusting of snow
    b += vgrad(0, 600, W, 300, "#4e4658", "#1e1a24")
    b += glow(800, 620, 300, "#ffb040", .25)
    road = b17h_bez((800, 600), (798, 680), (760, 780), (700, 900), 30)
    rw = b17h_widths(31, 6, 170)
    b += b17h_ribbon(road, rw, "#5a5264")
    b += b17h_poly(b17h_side(road, [w * .5 for w in rw]), "#3a3446", 4)
    b += b17h_poly(b17h_side(road, [-w * .5 for w in rw]), "#3a3446", 4)
    b += b17h_dust(91, 200, 0, W, 600, 900, "#dfe4f0", (.15, .4), (6, 30), (2, 5))
    # the single bare black birch at the left, with its last yellow leaves
    bt = b17h_bez((230, 900), (250, 700), (300, 520), (340, 300), 30)
    b += b17h_ribbon(bt, b17h_widths(31, 9, 3), "#1a1418")
    for k in (8, 14, 20):
        px, py = bt[k]
        b += line(px, py, px - 70, py - 60, "#1a1418", 4) + line(px, py, px + 50, py - 80, "#1a1418", 4)
    r = R(95)
    for cx, cy in ((360, 300), (290, 250), (400, 230), (330, 190), (250, 330)):
        for _ in range(12):
            b += ell(cx + r.uniform(-50, 50), cy + r.uniform(-30, 30), 11, 6, r.choice(["#d8a840", "#e8c060", "#c88a30", "#b07828"]), op(".9"))
    # withered steppe grass bending in the wind at the right
    b += b17h_blades(111, 110, 1180, 1620, 900, 90, 230, ["#8a7a60", "#6a5a48", "#a09070", "#7a6a52"], bend=(-90, 10), w=3)
    # the snow: small far flakes, big soft near ones
    b += b17h_flakes(101, 160, 1.2, 2.6, o=(.35, .7))
    b += b17h_soft(b17h_flakes(102, 46, 4, 9, o=(.55, .9)), 2.2)
    return b

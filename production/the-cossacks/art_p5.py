from chars import *
import math


# ---------------------------------------------------------------- small helpers
def p5_shadow(x, y, rx, o=.3): return ell(x, y, rx, rx * .13, "#000", op(o))
def p5_clip(inner, x, y, w, h):
    i = "p5c%d" % (abs(hash((x, y, w, h))) % 100000)
    return f'<defs><clipPath id="{i}"><rect x="{x}" y="{y}" width="{w}" height="{h}"/></clipPath></defs><g clip-path="url(#{i})">{inner}</g>'


def p5_dog(x, y, s=1.0, flip=1, col="#8a6a44", pose="stand"):
    ear = path("M50 -98 q-8 -22 6 -22 q12 8 6 22 Z", "#4a3020")
    if pose == "lie":
        b = ell(0, -26, 52, 22, col) + ell(30, -8, 26, 8, col) + ell(58, -34, 19, 16, col) + ell(76, -28, 13, 8, col) + circ(86, -30, 3.5, INK) + circ(62, -38, 2.5, INK)
        b += path("M44 -46 q-4 -20 10 -14 q6 8 2 18 Z", "#4a3020") + path("M-48 -22 q-30 4 -38 -4", "none", col, 9)
    elif pose == "sit":
        b = ell(0, -52, 30, 46, col) + line(14, -40, 18, 0, col, 10) + line(-16, -10, 6, -2, col, 10) + ell(22, -106, 18, 15, col) + ell(40, -100, 12, 8, col) + circ(49, -102, 3.5, INK) + circ(27, -110, 2.5, INK)
        b += path("M14 -116 q-8 -22 6 -22 q12 8 6 22 Z", "#4a3020") + path("M-24 -12 q-30 2 -34 -10", "none", col, 9)
    else:
        b = ""
        for a in (-34, -18, 22, 38): b += line(a, -44, a + (4 if a < 0 else -2), 0, col, 9)
        b += ell(0, -56, 50, 23, col) + path("M30 -66 L50 -92 L62 -70 Z", col) + ell(58, -88, 19, 15, col) + ell(76, -82, 13, 8, col) + circ(86, -84, 3.5, INK) + circ(63, -92, 2.5, INK) + ear
        b += path("M-48 -62 q-26 -10 -30 -38", "none", col, 9)
    return g(b, x, y, s, flip)


def p5_stump(x, y, s=1.0, flip=1):
    cx = x + 20 * s * flip
    return rect(cx - 50 * s, y - 92 * s, 100 * s, 92 * s, "#6a4a30", 6) + ell(cx, y - 92 * s, 50 * s, 10 * s, "#a08058")


def p5_hen(x, y, s=1.0, flip=1, col="#b8683a"):
    b = line(-4, -14, -4, 0, "#c89030", 3) + line(8, -14, 8, 0, "#c89030", 3) + path("M-22 -26 q-14 -22 -20 -30 q18 -2 26 14 Z", "#6a3a1c") + ell(0, -26, 24, 17, col) + circ(22, -46, 9, col)
    b += path("M30 -46 l11 3 l-11 3 Z", "#e0a030") + circ(25, -49, 2, INK) + path("M18 -54 q4 -10 8 0 Z", "#c0392b")
    return g(b, x, y, s, flip)


def p5_bucket(x, y, s=1.0):
    return g(path("M-14 -34 L14 -34 L11 0 L-11 0 Z", "#7a5a3a") + rect(-13, -22, 26, 4, "#3a2a1c") + path("M-14 -34 Q0 -62 14 -34", "none", "#3a2a1c", 3), x, y, s)


def p5_pot(x, y, s=1.0):
    b = path("M-16 -30 L16 -30 L11 0 L-11 0 Z", "#b8603a") + "".join(circ(dx, dy, 11, "#d03a3a") for dx, dy in ((-12, -48), (6, -56), (16, -42), (-2, -42))) + "".join(circ(dx, -40, 12, "#4a7a3a") for dx in (-18, 18))
    return g(b, x, y, s)


def p5_glass(x, y, s=1.0):
    return g(path("M-9 -30 L9 -30 L7 0 L-7 0 Z", "#e8c070", e='opacity=".9"') + rect(-10, -34, 20, 4, "#f4efe2"), x, y, s)


def p5_bird(x, y, s=1.0, flip=1, col="#1a1a1e"):
    return g(path("M-34 4 Q-16 -26 0 -4 Q16 -26 34 4 Q16 -8 0 8 Q-16 -8 -34 4 Z", col), x, y, s, flip)


def p5_cow(x, y, s=1.0, flip=1):
    b = "".join(rect(a, -66, 14, 66, "#e8e0d0") for a in (-78, -52, 46, 70)) + ell(0, -110, 100, 50, "#e8e0d0") + ell(-30, -118, 34, 26, "#6a3c24") + ell(40, -100, 26, 20, "#6a3c24")
    b += path("M80 -130 C100 -150 110 -156 130 -150 L156 -116 L140 -90 L108 -92 Z", "#e8e0d0") + ell(142, -100, 18, 14, "#d8a090") + circ(116, -132, 3.5, INK) + path("M96 -146 l-12 -16 l16 6 Z", "#3a2a1c")
    b += path("M-96 -130 q-30 20 -24 70", "none", "#e8e0d0", 6) + ell(20, -62, 14, 10, "#e0a8a0")
    return g(b, x, y, s, flip)


def p5_ground(y, c1, c2): return vgrad(0, y, W, H - y, c1, c2)
def p5_yard(base=440, sky=("#8fc0e8", "#e8f0f4"), g1="#cbb987", g2="#a89460", far="#a9bfd6", mid="#7f9bbd", seed=11, green="#6f8a4a"):
    return mountains(base, seed, far, mid, "#f6f8fb", sky) + rect(0, base - 4, W, 50, green) + p5_ground(base + 24, g1, g2)


def p5_porch(xl, xr, fy, gy, wall_="#cdbd96", roof="#a8923c", top=170, shut="#6a4a2c"):
    b = rect(xl, top, xr - xl, fy - top, wall_) + "".join(rect(x, top, 6, fy - top, "#00000012") for x in range(int(xl) + 40, int(xr), 70))
    b += path(f"M{xl-40} {top+14} L{xl+10} {top-110} L{xr-40} {top-110} L{xr+70} {top+14} Z", roof)
    b += "".join(line(xl + 10 + k * 60, top + 8, xl + 40 + k * 60, top - 100, "#8a762c", 3, op(.5)) for k in range(int((xr - xl) / 60)))
    b += rect(xl, top + 12, xr - xl, 26, "#00000030")
    wx = xr - 300
    b += rect(wx - 16, top + 70, 16, 130, shut) + rect(wx + 130, top + 70, 16, 130, shut) + rect(wx, top + 76, 130, 118, "#5a6a7a") + line(wx + 65, top + 76, wx + 65, top + 194, wall_, 5) + line(wx, top + 135, wx + 130, top + 135, wall_, 5)
    b += rect(xl + 90, fy - 250, 120, 250, "#4a3020") + rect(xl + 100, fy - 238, 100, 100, "#5a3c28") + circ(xl + 190, fy - 120, 6, GOLD)
    b += rect(xl - 10, fy, xr - xl + 70, 30, "#8a6a44") + rect(xl - 10, fy + 30, xr - xl + 50, gy - fy - 30, "#3a281c") + rect(xr + 24, top, 16, fy - top + 30, "#6a4a2c")
    b += rect(xr - 340, fy + 96, 380, gy - fy - 96, "#7a5a3a") + rect(xr - 340, fy + 96, 380, 12, "#a08058")
    return b


def p5_leafwall(seed, cols, hole=None, n=700, ymax=.82):
    r = R(seed)
    out = ""
    for _ in range(n):
        x, y = r.uniform(-40, W + 40), r.uniform(-30, H * ymax)
        if hole and ((x - hole[0]) / (hole[2] * 1.3)) ** 2 + ((y - hole[1]) / (hole[3] * 1.4)) ** 2 < 1: continue
        out += ell(x, y, r.uniform(30, 80), r.uniform(18, 40), r.choice(cols), f'transform="rotate({r.uniform(-40, 40):.0f} {x:.0f} {y:.0f})"')
    return out


def p5_btree(x, base, h, w=26, lean=0, trunk="#2a2018", leaf=("#34503a", "#3e5c3c", "#2a4430"), broken=False, seed=1):
    r = R(seed)
    b = path(f"M{x-w} {base} C{x-w*.8} {base-h*.5} {x+lean*.3-w*.6} {base-h*.7} {x+lean-w*.5} {base-h} L{x+lean+w*.5} {base-h} C{x+lean*.3+w*.6} {base-h*.7} {x+w*.8} {base-h*.5} {x+w} {base} Z", trunk)
    tx, ty = x + lean, base - h
    if broken:
        b += path(f"M{tx-w*.5:.0f} {ty} L{tx-w*.3:.0f} {ty-50} L{tx} {ty-14} L{tx+w*.3:.0f} {ty-70} L{tx+w*.5:.0f} {ty} Z", trunk) + path(f"M{tx} {ty+120} L{tx-90} {ty+60}", "none", trunk, 12)
        b += "".join(ell(tx - 90 + r.uniform(-30, 20), ty + 60 + r.uniform(-20, 20), r.uniform(20, 34), 14, r.choice(leaf)) for _ in range(5))
    else:
        for _ in range(20):
            b += ell(tx + r.uniform(-.3, .3) * h + lean * .5, ty + r.uniform(-.2, .12) * h, r.uniform(.08, .15) * h, r.uniform(.05, .1) * h, r.choice(leaf))
    return b


def p5_beam(x0, x1, y0, x2, x3, y1, o=.16, col="#fffbd0"):
    return path(f"M{x0} {y0} L{x1} {y0} L{x3} {y1} L{x2} {y1} Z", col, e=op(o))


def p5_ride(horse_fn, who, x, y, s=1.0, flip=1, col="#6a3c24", **k):
    """a rider (who = CHAR fn) on a horse; feet of the horse at (x, y)."""
    return g(horse(0, 0, 1, 1, col) + who(0, -90, 1, 1, sit=True, **k), x, y, s, flip)


def p5_rifle(x, y, s=1.0, flip=1, col="#3a2a1c"):
    return g(line(-26, -280, -44, -80, col, 7) + line(-26, -280, -22, -318, "#8a8a90", 5), x, y, s, flip)


def p5_cart(x, y, s=1.0):
    b = ""
    for wx in (-70, 70):
        b += circ(wx, -52, 52, "#3a2a1c") + circ(wx, -52, 40, "#8a6a44") + circ(wx, -52, 8, "#3a2a1c") + "".join(line(wx, -52, wx + 40 * math.cos(a), -52 + 40 * math.sin(a), "#3a2a1c", 4) for a in (0, 1, 2, 3, 4, 5))
    b += rect(-130, -120, 260, 36, "#6a4a2c", 4) + rect(-110, -190, 110, 72, "#4a3628", 4) + rect(-100, -180, 90, 8, "#c79a4a") + rect(10, -170, 90, 52, "#7a5a3a", 4) + rect(20, -160, 70, 6, "#c79a4a")
    b += line(130, -100, 290, -60, "#4a3020", 9)
    return g(b, x, y, s)


# ================================================================ 81
def p81():
    h = (640, 150, 160, 95)
    b = vgrad(0, 0, W, H, "#2a4a2a", "#1c3020") + ell(640, 150, 160, 95, "#e6f4e4")
    b += p5_leafwall(81, ["#2c4c2a", "#38602e", "#254022", "#44702f", "#1f3820"], h, 760)
    for a in range(0, 360, 20):
        b += ell(640 + 160 * math.cos(math.radians(a)), 150 + 95 * math.sin(math.radians(a)), 44, 26, "#4a7a36" if a % 40 else "#5a8a3c")
    b += glow(640, 170, 330, "#f4ffd0", .5) + p5_beam(560, 740, 200, 760, 1250, 790, .17) + p5_beam(620, 680, 210, 560, 700, 780, .12)
    b += ell(800, 830, 1000, 130, "#2e3e1c") + ell(1050, 770, 420, 60, "#9a8a50") + "".join(path(f"M{x} 790 q10 -30 {d} -50", "none", "#c8b66c", 3) for x, d in ((820, 14), (900, -8), (1000, 18), (1120, -12), (1250, 10), (1330, -6)))
    b += f'<g transform="translate(1330 712) rotate(-90) scale(1.05)">' + OLEN(0, 0, 1, 1, mode="home", arm=[(-30, -6), (-22, -54)], arm2=[(-26, -2), (-16, -50)]) + "</g>"
    b += p5_shadow(1130, 760, 250, .25) + p5_dog(700, 800, 1.2, 1, "#8a6a44", "lie")
    b += ell(180, 800, 260, 90, "#25381a") + ell(1500, 830, 260, 90, "#25381a") + tufts(5, 790, 880, 22, "#4a6a2a")
    b += p5_leafwall(7, ["#1c3820", "#25401e"], h, 26, .22) + ell(60, 40, 200, 90, "#1c3820") + ell(1540, 30, 220, 90, "#1c3820")
    return svg(b)


# ================================================================ 82
def p82():
    b = vgrad(0, 0, W, 560, "#46564e", "#7a8a7c") + forest_wall(540, 8, ("#26382e", "#2e4234", "#1e3026"), 260, n=24, trunk="#1c1812")
    b += p5_ground(520, "#2e3a2a", "#1a2418") + path("M600 900 C650 740 760 620 900 560 L1000 560 C900 640 900 780 1000 900 Z", "#6a6048")
    for x, bs, h, l, br, sd in ((90, 760, 640, 70, 0, 1), (300, 700, 560, 90, 1, 2), (1040, 690, 600, 110, 0, 3), (1240, 760, 700, 130, 1, 4), (1470, 720, 660, 120, 0, 5)):
        b += p5_btree(x, bs, h, 32, l, "#241c14", ("#2e4838", "#3a5440", "#24382c"), br, sd)
    b += p5_btree(520, 560, 330, 14, 60, "#201810", seed=9)
    b += ell(110 + 70, 130, 70, 24, "#6a4a2c") + ell(180, 118, 50, 14, "#8a6a40") + ell(1130, 190, 70, 22, "#6a4a2c") + ell(1130, 178, 48, 12, "#8a6a40")
    for x, y, s_, f in ((300, 220, 1.5, 1), (420, 110, 1.2, -1), (540, 280, 1.0, 1), (900, 100, 1.6, 1), (1000, 250, 1.1, -1), (1300, 90, 1.3, 1), (700, 170, 0.9, -1), (1350, 330, 1.0, -1)):
        b += p5_bird(x, y, s_, f)
    b += "".join(line(x, y, x + 60, y + 14, "#c8d8c0", 2, op(.35)) for x, y in ((200, 400), (480, 330), (880, 420), (1180, 360), (700, 480), (1400, 470), (350, 520)))
    b += p5_shadow(560, 810, 90) + OLEN(560, 810, 1.0, 1, mode="cossack", tilt=-8, arm=[(40, 50), (80, 70)]) + p5_rifle(560, 810, 1.0)
    b += line(640, 628, 780, 725, "#3a2a1c", 3) + p5_shadow(820, 850, 70) + p5_dog(820, 850, .95, 1)
    return svg(b)


# ================================================================ 83
def p83():
    b = mountains(330, 83, "#a9c0d8", "#7f9cc0", "#f6f8fb", ("#86bde8", "#e6f0f4"))
    b += rect(0, 330, W, 90, "#6f8a4a") + "".join(rect(300 + i * 150, 350 + (i % 3) * 5, 50, 26, "#d8cdb0") + path(f"M{294+i*150} 352 L{325+i*150} 332 L{356+i*150} 352 Z", "#8a7a40") for i in range(7)) + "".join(circ(280 + i * 130, 342, 14, "#46623a") for i in range(10))
    b += river(410, 620, ("#8a6a46", "#a88a60"), 83) + ell(520, 480, 200, 16, "#d8c492") + ell(1000, 540, 260, 20, "#d8c492") + ell(260, 560, 160, 14, "#d8c492") + ell(1300, 450, 150, 12, "#d8c492")
    b += p5_ground(600, "#d8c492", "#b49864") + tufts(83, 650, 890, 40, "#7a8a4a") + reeds(83, 0, 1600, 640, 18, "#7a8a4a", 40, 90)
    # tower
    tx, ty = 690, 690
    b += p5_shadow(tx, ty + 8, 110, .3) + "".join(line(tx + dx, ty, tx + dx * .55, ty - 250, "#5a4028", 11) for dx in (-80, 80)) + line(tx - 80, ty, tx + 44, ty - 160, "#5a4028", 6) + line(tx + 80, ty, tx - 44, ty - 160, "#5a4028", 6) + line(tx - 62, ty - 100, tx + 62, ty - 100, "#5a4028", 6)
    b += rect(tx - 64, ty - 262, 128, 18, "#7a5a38") + rect(tx - 60, ty - 332, 6, 72, "#5a4028") + rect(tx + 54, ty - 332, 6, 72, "#5a4028") + path(f"M{tx-84} {ty-326} L{tx} {ty-384} L{tx+84} {ty-326} Z", "#a8923c") + rect(tx - 60, ty - 296, 120, 8, "#7a5a38")
    b += circ(tx + 20, ty - 288, 12, "#4a3020") + rect(tx + 16, ty - 280, 8, 20, "#4a3020")
    # huts
    b += hut(1290, 710, .95, "#cdbd96", "#a8923c", False) + fence(1030, 1160, 715, 70) + p5_shadow(1290, 716, 220)
    b += HORSE(900, 735, .62, -1, "#8a4a28")
    b += g(rect(-40, -214, 90, 26, "#a62a2a", 6) + path("M-34 -214 q40 -30 80 0 Z", "#6a3a1c"), 900, 735, .62, -1) + line(852, 712, 862, 732, "#2a1a10", 4)
    b += p5_shadow(1090, 740, 36) + COS(1090, 740, .72, -1, "#6a5a48") + p5_shadow(1440, 760, 40) + COS(1440, 770, .78, -1, "#4a3a2c", hair="#7a6a5a")
    b += p5_shadow(470, 830, 90) + p5_dog(560, 835, .8, 1) + OLEN(400, 830, 1.1, 1, mode="cossack", arm=[(30, 60), (46, 112)]) + p5_rifle(400, 830, 1.1)
    b += ell(0, 780, 300, 160, "#2e4a2a") + "".join(tree(x, 760 + dy, 560, "#2a1c14", ("#2e4a2a", "#3a5a32", "#26402a"), 83 + x) for x, dy in ((20, 20), (170, -10)))
    return svg(b)


# ================================================================ 84
def p84():
    b = mountains(380, 84, "#b0c6e0", "#7f9cc8", "#f6f8fb", ("#9ccaec", "#eef0e8"))
    b += rect(0, 380, W, 20, "#6f8a4a") + river(398, 440, ("#8a8a70", "#a09a78"), 84) + p5_ground(430, "#d8c492", "#b49864") + tufts(84, 480, 890, 30, "#8a9a52")
    b += hut(230, 520, .6, "#cdbd96", "#a8923c") + hut(1180, 505, .55, "#c4b48e", "#9a8434")
    b += path("M420 640 L560 640 L1500 790 L1340 800 Z", "#3a2a1c", e=op(.2))
    tx, ty = 420, 640
    b += "".join(line(tx + dx, ty, tx + dx * .55, ty - 250, "#5a4028", 11) for dx in (-80, 80)) + line(tx - 80, ty, tx + 44, ty - 160, "#5a4028", 6) + line(tx + 80, ty, tx - 44, ty - 160, "#5a4028", 6)
    b += rect(tx - 64, ty - 262, 128, 18, "#7a5a38") + rect(tx - 60, ty - 332, 6, 72, "#5a4028") + rect(tx + 54, ty - 332, 6, 72, "#5a4028") + path(f"M{tx-84} {ty-326} L{tx} {ty-384} L{tx+84} {ty-326} Z", "#a8923c")
    # circle
    for x, y, fl, c, hc in ((580, 670, 1, "#5a4a3a", "#2a2018"), (1060, 670, -1, "#4a4a3a", "#3a2a1c"), (1230, 720, -1, "#6a5a48", "#2a2018")):
        b += p5_stump(x, y, .85, fl) + p5_shadow(x + 40 * fl, y, 70) + COS(x, y, .85, fl, c, hc, sit=True)
    b += p5_stump(630, 770, 1, 1) + COS(630, 770, 1, 1, "#4a3a2c", sit=True)
    b += p5_stump(1000, 785, 1.05, -1) + LUK(1000, 785, 1.05, -1, sit=True, arm=[(40, 50), (70, 80)])
    b += p5_shadow(790, 760, 90) + man(790, 760, 1.0, 1, coat="#7a6a50", trousers="#3a3228", hair="#2a2018", style="short", moust="#2a2018", wide=1.1, hat=papakha("#5a4a3a"), arm=[(60, 10), (120, -40)], arm2=[(30, 40), (60, 70)])
    b += p5_shadow(220, 840, 80) + OLEN(220, 840, 1.0, 1, mode="cossack")
    return svg(b)


# ================================================================ 85
def p85():
    b = vgrad(0, 0, W, 460, "#7a8aa8", "#f0b878", "#ffd89a") + glow(1400, 440, 500, "#ffcf7a", .6) + mountains(440, 85, "#9a8aa0", "#6f6a8a", "#f0d8c8", ("#7a8aa8", "#f0b878"))
    b += rect(0, 436, W, 40, "#5a6a3a") + p5_ground(470, "#c8a470", "#9a7a50") + hut(1300, 560, .7, "#c4b48e", "#9a8434") + hut(150, 540, .6, "#c4b48e", "#9a8434")
    b += "".join(ell(x, y, r_, r_ * .22, "#d8b888", op(.35)) for x, y, r_ in ((300, 800, 230), (620, 830, 260), (460, 760, 200), (900, 860, 200)))
    for x, y, who, col, kw in ():
        pass
    b += p5_shadow(170, 740, 150) + p5_ride(None, COS, 170, 740, .6, 1, "#7a4a2a", coat="#4a4a3a", hair="#8a8a80")
    b += p5_shadow(360, 800, 150) + p5_ride(None, COS, 360, 800, .64, 1, "#4a3020", coat="#4a3a2c")
    b += p5_shadow(300, 700, 150) + p5_ride(None, COS, 300, 700, .56, 1, "#3a3a3e", coat="#5a4a3a", hair="#6a5a4a")
    b += p5_shadow(610, 850, 170) + p5_ride(None, man, 610, 850, .8, 1, "#9a9aa0", coat="#6a6a58", trousers="#3a3a40", hair="#4a3a2c", style="short", moust="#4a3a2c", hat=cap("#5a5a48", "#7a7a5a"))
    b += p5_shadow(830, 790, 70) + LUK(830, 790, 1.08, -1, hat=None, arm=[(40, 60), (70, 100)])
    b += g(path("M-27 -12 C-34 -62 30 -66 30 -12 C14 -20 -12 -20 -27 -12 Z", "#241a14") + path("M-10 -58 L14 -58 L10 -48 L-8 -48 Z", "#a62a2a"), 830 - 70 * 1.08, 790 - 148 * 1.08, 1.0, -1)
    for i, (x, y) in enumerate(((1060, 770), (1190, 800), (1320, 770), (1450, 800))):
        b += p5_shadow(x, y, 56) + COS(x, y, .95, -1, ("#4a3a2c", "#5a4a3a", "#3a3a32", "#4a4a3a")[i], tilt=10, arm=[(14, 66), (22, 116)])
    return svg(b)


# ================================================================ 86
def p86():
    b = vgrad(0, 0, W, 470, "#6a6a98", "#e8a068", "#ffcc88") + glow(1500, 470, 600, "#ffb860", .65) + mountains(470, 86, "#8a7aa0", "#5f5a80", "#f0c8b0", ("#6a6a98", "#e8a068"))
    b += rect(0, 466, W, 40, "#5a5a34") + p5_ground(500, "#c89a62", "#8a6a44") + hut(1260, 590, .8, "#c4a47a", "#8a7430") + hut(560, 570, .55, "#c4a47a", "#8a7430")
    tx, ty = 900, 590
    b += "".join(line(tx + dx, ty, tx + dx * .5, ty - 250, "#4a3420", 10) for dx in (-70, 70)) + rect(tx - 56, ty - 262, 112, 16, "#5a4028") + path(f"M{tx-70} {ty-266} L{tx} {ty-330} L{tx+70} {ty-266} Z", "#7a6830")
    for x, y, rx in ((330, 800, 330), (170, 700, 200)):
        b += path(f"M{x-40} {y} L{x-200} {y+30} L{x-60} {y+34} Z", "#2a1a10", e=op(.4)) if False else ""
    b += ell(580, 810, 380, 26, "#2a1810", op(.3)) + ell(250, 710, 200, 18, "#2a1810", op(.3))
    b += p5_ride(None, COS, 250, 710, .7, 1, "#5a3a24", coat="#4a4a3a", hair="#8a8a80")
    b += p5_ride(None, man, 380, 820, 1.0, 1, "#3a3a40", coat="#6a6a58", trousers="#3a3a40", hair="#5a4a3a", style="short", moust="#5a4a3a", hat=cap("#5a5a48", "#7a7a5a"), tilt=-6, arm=[(30, 50), (80, 30)])
    for i, (x, y) in enumerate(((820, 790), (980, 820), (1130, 790))):
        b += p5_shadow(x, y, 60) + COS(x, y, .98, -1 if i != 0 else -1, ("#4a3a2c", "#5a4a3a", "#3a3a32")[i], tilt=-4)
    b += ell(1350, 835, 300, 20, "#2a1810", op(.3)) + OLEN(1350, 830, 1.05, -1, mode="cossack", arm=[(30, 50), (64, 20)]) + line(1288, 674, 1272, 668, "#f4efe2", 4) + circ(1268, 667, 3, "#ff9a3c")
    return svg(b)


# ================================================================ 87
def p87():
    b = vgrad(0, 0, W, H, "#5a7a68", "#e8c070", "#f6d48a") + glow(800, 470, 520, "#ffe29a", .8)
    b += forest_wall(520, 87, ("#3a5a30", "#486a36", "#2e4a2a"), 180, n=20, trunk="#2e2418")
    b += p5_ground(480, "#6a7a3a", "#3a4a24") + path("M770 478 L830 478 L1500 900 L100 900 Z", "#d8bc84") + path("M790 478 L810 478 L1000 900 L600 900 Z", "#e6cc96", e=op(.4))
    for x, w in ((360, 24), (1240, 24), (500, 18), (1120, 18)):
        b += rect(x - w / 2, 150, w, 520, "#2e2418")
    b += "".join(rect(x - 30, 560, 60, 14, "#3a4a24") for x in ())
    b += "".join(ell(x, y, r.uniform(60, 120), r.uniform(40, 60), c) for r in [R(3)] for x, y, c in [(r.uniform(-20, 1620), r.uniform(-20, 250), r.choice(["#2e4a2a", "#3a5a32", "#26402a", "#4a6a38"])) for _ in range(46)])
    b += vines(7, 200, 1400, 190, 16)
    for x, w in ((60, 120), (1540, 130), (230, 70), (1370, 70)):
        b += rect(x - w / 2, 0, w, 900, "#241a12") + rect(x - w / 2, 0, w * .25, 900, "#3a2c1c", 0, op(.7))
    b += vines(8, 20, 300, 230, 6) + vines(9, 1300, 1580, 230, 6)
    b += p5_ground(790, "#00000000", "#00000050")
    b += p5_shadow(700, 830, 90) + OLEN(700, 830, 1.0, 1, mode="cossack") + p5_rifle(700, 830, 1.0) + p5_shadow(900, 834, 90) + LUK(900, 834, 1.0, 1, arm=[(14, 66), (22, 116)])
    b += g(line(-26, -280, -44, -80, "#2a1c10", 7) + line(-26, -280, -22, -320, "#8a8a90", 5), 900, 834, 1.0)
    return svg(b)


# ================================================================ 88
def p88():
    b = vgrad(0, 0, W, 620, "#4a5a82", "#c8a0a0", "#f0b878") + glow(560, 560, 500, "#ffcf7a", .7)
    b += forest_wall(600, 88, ("#2e4430", "#3a5438", "#26382a"), 170, n=18, trunk="#241c14")
    b += p5_ground(590, "#5a6a38", "#2e3c20") + ell(240, 690, 330, 70, "#7a8a86") + ell(240, 690, 290, 50, "#a0a89c", op(.5)) + reeds(88, 0, 540, 720, 60, "#7a8a4a", 90, 190) + reeds(89, 0, 400, 640, 34, "#6a7a40", 50, 110)
    b += tufts(88, 700, 890, 40, "#4a6a2a")
    r = R(5)
    b += path("M1140 900 C1100 740 1130 520 1090 330 L1260 330 C1230 520 1280 740 1250 900 Z", "#b8b09a") + "".join(ell(1170 + r.uniform(-50, 50), r.uniform(360, 860), r.uniform(14, 30), r.uniform(20, 50), "#8a8470", op(.7)) for _ in range(12)) + path("M1260 330 C1370 380 1400 300 1500 280", "none", "#b8b09a", 40) + path("M1090 330 C980 380 960 300 880 270", "none", "#b8b09a", 36)
    b += "".join(ell(1180 + r.uniform(-420, 420), 190 + r.uniform(-150, 130), r.uniform(70, 140), r.uniform(40, 70), r.choice(["#3a5a30", "#4a6a38", "#2e4a2a", "#56763c"])) for _ in range(30))
    b += ell(1180, 700, 200, 20, "#000", op(.2)) + p5_shadow(640, 850, 120) + p5_shadow(880, 850, 120)
    b += OLEN(640, 850, 1.3, 1, mode="cossack", arm=[(40, 40), (90, 60)]) + p5_rifle(640, 850, 1.3) + LUK(880, 850, 1.3, -1, arm=[(30, 50), (80, 70)])
    return svg(b)


# ================================================================ 89
def p89():
    b = vgrad(0, 0, W, 740, "#0a1030", "#1e2c4c") + stars(89, 90, 480) + moon(260, 150, 40) + p5_ground(730, "#2a3a2c", "#141c18")
    b += rect(880, 340, 760, 310, "#3a3a52") + path("M840 346 L940 220 L1600 220 L1640 346 Z", "#4a4430") + "".join(line(920 + k * 70, 340, 950 + k * 70, 230, "#6a6040", 3, op(.5)) for k in range(10))
    b += glow(1010, 470, 200, "#ffc873", .6) + rect(960, 420, 100, 90, "#ffcf7a") + line(1010, 420, 1010, 510, "#3a3a52", 6) + line(960, 465, 1060, 465, "#3a3a52", 6)
    b += rect(1200, 400, 130, 250, "#2a1a14") + rect(1130, 650, 470, 30, "#6a4a2c") + rect(1130, 680, 470, 60, "#2a1c14") + rect(1180, 700, 380, 50, "#5a4028") + rect(1180, 700, 380, 8, "#8a6a44")
    b += fence(0, 880, 740, 100, "#4a4a3a", 2) + p5_ground(738, "#2a3a2c", "#141c18")
    b += rect(738, 380, 14, 360, "#3a2a1c") + glow(745, 380, 260, "#ffc873", .7) + rect(728, 350, 34, 44, "#ffd890") + path("M722 350 L745 330 L768 350 Z", "#2a2a2a")
    b += p5_shadow(500, 740, 150, .4) + HORSE(500, 745, .8, 1, "#aaaab4")
    b += p5_shadow(260, 745, 40, .4) + VAN(260, 745, .95, 1, arm=[(50, 50), (110, 90)])
    b += line(672, 586, 730, 568, "#3a2a1c", 3) + p5_shadow(800, 745, 50, .4) + LUK(800, 745, 1.0, -1, arm=[(30, 40), (70, 50)])
    b += p5_shadow(1360, 705, 50, .4) + OLEN(1360, 700, 1.0, -1, mode="cossack", arm=[(24, 50), (70, 80)], arm2=[(20, 40), (62, 60)])
    return svg(b)


# ================================================================ 90
def p90():
    b = wall("#5a3e34", "#4a3228", "#3a251c", 660)
    b += window(660, 140, 220, 250, ("#0a1030", "#1c2848"), False, 5, "#4a2a2e", False) + stars(90, 14, 250).replace('cx="', 'cx="0') if False else ""
    b += window(660, 140, 220, 250, ("#0a1030", "#1c2848"), False, 5, "#4a2a2e", False)
    b += "".join(circ(690 + i * 37, 180 + (i * 53) % 120, 2, "#fffbe6") for i in range(5))
    b += rect(1340, 240, 190, 420, "#120c10") + rect(1330, 230, 210, 14, "#2a1a14") + rect(1330, 230, 14, 430, "#2a1a14") + rect(1526, 230, 14, 430, "#2a1a14")
    b += VAN(1435, 660, .8, -1) + rect(1344, 244, 182, 416, "#0a0608", 0, op(.62))
    b += line(120, 190, 300, 120, "#2a1a14", 8) + line(130, 196, 290, 130, "#b0b0b8", 4) + rect(100, 200, 220, 8, "#2a1a14")
    b += glow(800, 520, 520, "#ffb860", .45) + table(800, 590, 380, 160) + cup(740, 596, .8) + cup(880, 596, .8) + candle(805, 592, 1.0)
    b += p5_shadow(520, 745, 120, .4) + LUK(520, 745, 1.0, 1, hat=None, sit=True, seat="#5a3a24", arm=[(40, 20), (72, 2)]) + g(ell(0, 0, 24, 18, "#a8743c") + rect(-24, -3, 48, 6, "#5a3a1c") + circ(0, 0, 6, "#5a3a1c"), 596, 528, .9)
    b += p5_shadow(1080, 745, 120, .4) + OLEN(1080, 745, 1.0, -1, mode="home", sit=True, seat="#5a3a24", arm=[(40, 50), (90, 30)]) + rect(996, 482, 22, 66, "#2a5a3a", 6) + rect(1002, 456, 10, 30, "#2a5a3a")
    b += glow(800, 560, 360, "#ffb860", .25)
    return svg(b)


# ================================================================ 91
def p91():
    b = vgrad(0, 0, W, 640, "#0a1030", "#2a3a62", "#4a5a86") + stars(91, 110, 480) + moon(1250, 140, 52)
    b += p5_ground(620, "#5a6a8a", "#2c3656") + hill(600, "#1e2848", 91, 14)
    b += hut(1000, 600, .8, "#34426a", "#242c4a", True) + hut(530, 590, .6, "#34426a", "#242c4a", True)
    b += hut(260, 650, 1.3, "#3a4a72", "#242c4a", True)
    wx, wy, ww, wh = 88, 447, 62, 52
    b += rect(wx, wy, ww, wh, "#ffd98a") + p5_clip(OLEN(wx + 24, wy + 100, .7, 1, mode="home"), wx, wy, ww, wh) + line(wx + 31, wy, wx + 31, wy + wh, "#3a4a72", 3)
    b += glow(120, 480, 180, "#ffc873", .35)
    b += p5_shadow(790, 780, 190, .5) + p5_ride(None, LUK, 790, 780, .88, 1, "#aaaab4") + "".join(ell(560 + i * 22, 720 + (i % 3) * 18, 40, 16, "#8a9ab8", op(.3)) for i in range(5))
    b += fence(1330, 1600, 680, 80, "#3a4262", 4) + rect(1360, 540, 14, 150, "#2a3050") + rect(1540, 540, 14, 150, "#2a3050")
    b += p5_shadow(1450, 700, 50, .4) + ULI(1450, 700, .78, -1, arm=[(30, 30), (50, -10)]) + rect(1404, 488, 16, 24, "#ffd890") + glow(1412, 500, 90, "#ffc873", .8)
    b += "".join(ell(x, y, 24, 7, "#1a2040", op(.5)) for x, y in ((180, 700), (500, 800), (1150, 740)))
    return svg(b)


# ================================================================ 92
def p92():
    b = p5_yard(470, ("#c0d6ee", "#f6e8d0"), "#cdbd90", "#b09c6c", "#c0d0e4", "#9ab0cc")
    b += hut(1000, 590, .5, "#d4c49c", "#a8923c") + hut(1400, 585, .46, "#d4c49c", "#a8923c") + fence(700, 1600, 610, 60) + tufts(92, 650, 890, 30, "#8a9a52")
    b += "".join(ell(1000 + k * 14, 380 - k * 36, 20 + k * 6, 14 + k * 3, "#e8e8ec", op(.5 - k * .1)) for k in range(4))
    b += p5_porch(-20, 760, 612, 800, "#cdbd96", "#a8923c", 160)
    b += g(ell(0, -26, 24, 20, "#2a2a30") + path("M18 -30 l22 -20 l4 8 l-22 20 Z", "#2a2a30") + path("M-20 -40 Q0 -64 20 -40", "none", "#1a1a1e", 4), 330, 612, 1.1)
    b += p5_shadow(500, 712, 120, .25) + OLEN(500, 712, 1.0, 1, mode="home", sit=True, arm=[(60, 50), (96, 92)]) + line(430, 604, 650, 572, "#3a2a1c", 8) + line(560, 586, 650, 572, "#8a8a90", 5) + line(500, 596, 520, 590, "#8a8a90", 3)
    b += p5_dog(960, 800, 1.2, 1, "#8a6a44", "lie")
    for x, y, fl in ((1150, 740, 1), (1340, 760, -1)):
        b += p5_shadow(x, y, 40, .25) + GIRL(x, y, .62, fl, "#7a4a8a" if fl == 1 else "#3a6a8a", arm=[(8, 60), (14, 112)]) + p5_bucket(x - 8 * .62 * fl, y - 95 * .62 + 40 * .62, .62)
    b += p5_shadow(1480, 600, 30) + GIRL(1480, 610, .5, -1, "#b8506c")
    return svg(b)


# ================================================================ 93
def p93():
    b = vgrad(0, 0, W, H, "#7aa090", "#f2d0b0", "#ffe6b8") + glow(1180, 330, 520, "#fff0c0", .8)
    b += forest_wall(540, 93, ("#4a7a4a", "#5a8a52", "#3a6642"), 190, n=20, trunk="#3a2c20")
    b += p5_ground(500, "#7aa060", "#3e5a30") + ell(1250, 560, 420, 60, "#9ac07a") + path("M690 480 L730 480 L1250 900 L100 900 Z", "#d4b888")
    b += "".join(ell(1180 + i * 70 - (i % 2) * 80, 540 + (i % 3) * 22, 140, 24, "#f4f6f4", op(.55)) for i in range(7)) + "".join(ell(600 + i * 100, 500 + (i % 2) * 15, 160, 14, "#f4f6f4", op(.4)) for i in range(4))
    for x, w, c in ((200, 100, "#34281c"), (480, 56, "#3a2c20"), (1010, 52, "#3a2c20"), (1450, 110, "#34281c")):
        b += rect(x - w / 2, 0, w, 700 if w > 60 else 560, c) + rect(x - w / 2, 0, w * .22, 700 if w > 60 else 560, "#5a4a34", 0, op(.6))
    b += "".join(ell(x, y, r_, r_ * .55, c) for x, y, r_, c in ((0, 40, 300, "#2e5232"), (300, 0, 260, "#3a6038"), (700, -20, 240, "#2e5232"), (1100, 0, 280, "#3a6038"), (1500, 30, 300, "#2e5232"), (560, 150, 140, "#4a7a44"), (1250, 170, 150, "#4a7a44")))
    b += p5_beam(1100, 1230, 0, 560, 760, 870, .2) + p5_beam(1220, 1300, 20, 920, 1050, 860, .16) + p5_beam(900, 960, 0, 150, 250, 800, .14)
    b += "".join(circ(x, y, 2.5, "#e8f6ff", op(.8)) for x, y in ((300, 180), (330, 200), (900, 250), (1100, 220), (610, 170), (1040, 200)))
    b += g(ell(0, 0, 22, 10, "#a85a2a") + path("M-18 0 L-90 18 L-86 26 L-14 8 Z", "#7a3a1a") + path("M-4 -4 Q-30 -40 -10 -50 Q10 -30 8 -4 Z", "#c8783a") + circ(22, -4, 6, "#2a5a3a") + path("M28 -4 l10 2 l-10 3 Z", "#e0b040"), 960, 360, 1.5, 1) if False else ""
    b += g(ell(0, 0, 24, 10, "#a85a2a") + path("M-20 2 L-96 24 L-90 32 L-16 10 Z", "#7a3a1a") + path("M-6 -2 Q-30 -48 -6 -52 Q12 -30 10 -2 Z", "#c8783a") + path("M-4 4 Q24 -34 36 -26 Q20 -4 6 8 Z", "#8a4a22") + circ(26, -6, 7, "#2a5a3a") + path("M32 -6 l11 2 l-11 4 Z", "#e0b040"), 960, 300, 1.6, 1)
    b += p5_shadow(660, 830, 90) + OLEN(660, 830, 1.0, 1, mode="cossack", arm=[(40, 50), (90, 40)]) + line(748, 646, 700, 560, "#3a2a1c", 6)
    b += p5_shadow(880, 850, 70) + p5_dog(880, 850, .9, 1)
    b += rect(0, 0, 0, 0, "#000")
    return svg(b)


# ================================================================ 94
def p94():
    b = p5_yard(430, ("#6aaee6", "#e2eef6"), "#d6c690", "#b09c64") + hut(1050, 560, .5, "#d4c49c", "#a8923c") + fence(700, 1250, 600, 70) + fence(1500, 1620, 600, 70) + rect(1246, 520, 16, 90, "#5a4028") + rect(1500, 520, 16, 90, "#5a4028")
    b += tufts(94, 640, 890, 30, "#8a9a52") + p5_porch(-20, 700, 640, 800, "#c4d0b4", "#8a7a3c", 190)
    b += p5_shadow(1380, 725, 180, .3) + p5_cart(1380, 720, 1.1) + p5_shadow(820, 800, 60) + VAN(820, 800, .95, -1) + p5_shadow(1060, 810, 60) + BEL(1060, 810, 1.0, -1, arm=[(40, 20), (90, -30)])
    b += p5_shadow(330, 640, 60, .3) + OLEN(330, 640, 1.0, 1, mode="home", arm=[(40, 20), (84, -10)], arm2=[(30, 30), (70, 10)])
    return svg(b)


# ================================================================ 95
def p95():
    b = wall("#4a4a5a", "#3a3a4a", "#3a2a24", 680)
    b += window(1180, 130, 200, 250, ("#0a1030", "#1c2848"), False, 5, "#3a3a52", False) + "".join(circ(1210 + i * 40, 170 + (i * 47) % 120, 2, "#fffbe6") for i in range(4))
    b += line(130, 200, 320, 130, "#2a1a14", 9) + line(140, 206, 310, 140, "#b0b0b8", 5) + rect(560, 150, 160, 90, "#6a3a2c", 3) + rect(570, 160, 140, 70, "#8a5a3c")
    b += rect(60, 560, 480, 28, "#4a2a2c") + rect(60, 590, 480, 90, "#2a1a1a") + rect(70, 540, 470, 26, "#d8d2c2", 8) + rect(60, 590, 30, 120, "#2a1a14") + rect(510, 590, 30, 120, "#2a1a14") + path("M300 560 L540 560 L540 590 L300 590 Z", "#6a3a4a")
    b += glow(900, 520, 520, "#ffb860", .45)
    b += table(1080, 590, 340, 160) + candle(1090, 594, 1.0) + "".join(rect(960 + i * 4, 560 - i * 16, 70 - i * 8, 16, c) for i, c in enumerate(("#6a2a2a", "#2a4a6a", "#8a6a2a"))) + cup(1180, 596, .7)
    b += p5_shadow(380, 700, 130) + BEL(380, 700, 1.0, 1, sit=True, hat=None, coat="#3e4a5c", shirt="#efe9dc", arm=[(60, -40), (110, -80)], arm2=[(30, 50), (60, 90)])
    b += line(480, 488, 520, 470, "#7a4a2a", 7) + glow(524, 468, 40, "#ff9a3c", .8)
    b += p5_shadow(1300, 745, 110) + OLEN(1300, 745, 1.0, -1, mode="home", sit=True, seat="#5a3a24", tilt=6, arm=[(40, 60), (80, 80)])
    b += glow(1090, 560, 360, "#ffb860", .25)
    return svg(b)


# ================================================================ 96
def p96():
    b = p5_yard(460, ("#e8c88a", "#fbe8c0"), "#d8b878", "#a88858", "#d8c0a0", "#b0a090", 96, "#7a8a46") + glow(150, 80, 700, "#ffd27a", .6)
    b += rect(0, 470, W, 36, "#6a8aa0") + "".join(path(f"M{x} 470 q12 -80 40 -100 q-8 60 -10 100 Z", "#5a7a3a") for x in (540, 700, 1250, 1480))
    b += hut(1160, 600, .6, "#d4c49c", "#a8923c") + "".join(ell(1200 + k * 30 + (k % 2) * 14, 320 - k * 40, 18 + k * 7, 12 + k * 4, "#d8d8d8", op(.5 - k * .08)) for k in range(5)) + rect(1210, 330, 18, 60, "#5a4028")
    b += fence(560, 760, 640, 60) + tufts(96, 650, 890, 30, "#8a9a52")
    b += p5_porch(-20, 650, 690, 800, "#d8c9a0", "#a8923c", 230)
    b += p5_shadow(880, 650, 130, .25) + p5_cow(900, 650, .62, -1) + p5_shadow(870, 650, 40) + rect(850, 610, 36, 34, "#6a4a2c") + MAR(870, 640, .56, 1, sit=True) + p5_bucket(960, 650, .6)
    b += g(samovar(0, 0, .9), 400, 690) + line(330, 560, 380, 540, "#2a1a14", 8)
    b += f'<g transform="rotate(12 250 690)">' + VAN(250, 690, .95, 1, arm=[(60, 50), (100, 90)]) + "</g>"
    b += p5_shadow(1060, 810, 90) + OLEN(1060, 810, 1.05, 1, mode="home", arm=[(70, 40), (125, 62)]) + p5_shadow(1340, 815, 150) + HORSE(1340, 815, .95, -1, "#4a2c1c")
    b += "".join(circ(1240 + i * 40, 812 + (i % 2) * 20, 3.5, "#9ac0e0") for i in range(6)) + line(1160, 605, 1060 + 125 * 1.05, 606, "#3a2a1c", 3)
    b += "".join(path(f"M{x} 800 l0 40", "none", "#9ac0e0", 3, op(.6)) for x in (1260, 1330, 1380))
    return svg(b)


# ================================================================ 97
def p97():
    b = p5_yard(430, ("#6aaee6", "#f0f4f8"), "#e6d29c", "#bca470", seed=97)
    b += hut(1150, 570, .55, "#e9e2d0", "#a8923c") + fence(760, 1060, 600, 70) + fence(1260, 1620, 600, 70) + tufts(97, 640, 890, 36, "#8a9a52")
    b += p5_porch(-20, 700, 640, 800, "#e9e2d0", "#a8923c", 190, "#3a6a9a") + rect(-20, 200, 700, 440, "#10182a", 0, op(.18))
    b += p5_shadow(420, 740, 130, .22) + OLEN(420, 740, 1.1, 1, mode="home", sit=True, tilt=-10, arm=[(60, 60), (104, 86)]) + rect(440, 626, 70, 10, "#8a2a2a", 2) + rect(446, 620, 58, 8, "#f0e8d0", 2)
    b += line(396, 568, 410, 560, "#3a2a1c", 4) + p5_glass(560, 740, 1.1)
    b += p5_shadow(1240, 800, 60, .25) + MAR(1240, 800, 1.05, -1, arm=[(8, 60), (14, 112)]) + p5_bucket(1226, 668, 1.0)
    b += "".join(ell(x, y, 10, 7, "#8a6a44") + circ(x + 8, y - 6, 5, "#8a6a44") for x, y in ((900, 790), (980, 820), (1450, 840)))
    b += "".join(p5_pot(x, 640, .9) for x in (130, 330))
    return svg(b)


# ================================================================ 98
def p98():
    b = p5_yard(430, ("#a0c0e8", "#f6e6d0"), "#d8c28c", "#b09a64", seed=98) + glow(1400, 60, 700, "#ffe2a0", .5)
    b += hut(1250, 580, .5, "#d4c49c", "#a8923c") + fence(900, 1160, 610, 70) + fence(1340, 1620, 610, 70) + tufts(98, 640, 890, 30, "#8a9a52")
    b += p5_porch(-20, 780, 640, 800, "#d4c49c", "#a8923c", 190)
    b += "".join(p5_pot(x, 640, .9) for x in (90, 560)) + "".join(p5_pot(x, 640, .8) for x in (700,))
    b += table(520, 570, 200, 90) + p5_glass(470, 576, .9) + p5_glass(560, 576, .9) + samovar(520, 570, .4)
    b += p5_shadow(330, 640, 70, .3) + OLEN(330, 640, 1.0, 1, mode="home", sit=True, seat="#5a3a24", tilt=-4, arm=[(50, 40), (100, 70)])
    b += p5_shadow(690, 640, 50, .3) + VAN(690, 640, .9, -1, arm=[(30, 50), (50, 60)]) + rect(640, 540, 50, 8, "#c79a4a") + ell(666, 530, 14, 8, "#f4efe2")
    b += p5_shadow(960, 810, 60) + BEL(960, 810, 1.05, -1, coat="#2a3a3a", hat=cap("#2a3a3a", "#c9c2b0"), arm=[(40, 20), (90, -30)])
    b += p5_dog(1380, 830, 1.3, -1, "#9a7a4a", "lie")
    return svg(b)


# ================================================================ 99
def p99():
    b = p5_yard(420, ("#4a9ae8", "#e6f0f8"), "#ead59c", "#c0a870", "#b4c8e0", "#80a0c8", 99) + hut(330, 560, .85, "#e9e2d0", "#a8923c") + fence(980, 1600, 600, 80) + fence(0, 120, 600, 80)
    b += tufts(99, 640, 890, 36, "#8a9a52") + p5_shadow(330, 566, 270, .2)
    wx, wy = 1250, 690
    b += p5_shadow(wx, wy + 4, 100, .3) + rect(wx - 70, wy - 70, 140, 70, "#9a9a92", 8) + rect(wx - 70, wy - 70, 140, 14, "#b8b8ae", 4) + ell(wx, wy - 70, 50, 10, "#2a3a4a") + rect(wx + 96, wy - 330, 14, 330, "#5a4028") + line(wx + 103, wy - 330, wx - 150, wy - 380, "#5a4028", 10) + line(wx - 150, wy - 380, wx - 150, wy - 280, "#3a2a1c", 3) + rect(wx - 168, wy - 280, 36, 30, "#7a5a3a")
    b += p5_shadow(650, 800, 70, .3) + BEL(650, 800, 1.05, 1, tilt=-14, arm=[(30, -40), (44, -120)], arm2=[(10, 50), (30, 80)])
    b += p5_shadow(900, 800, 70, .3) + OLEN(900, 800, 1.05, -1, mode="cossack", tilt=4, arm=[(30, 30), (60, 0)])
    b += p5_hen(1020, 850, 1.0, -1) + p5_hen(500, 860, .9, 1, "#d8c8a0") + p5_hen(1120, 780, .6, 1, "#8a4a2a") + p5_hen(1450, 800, .8, -1)
    return svg(b)


# ================================================================ 100
def p100():
    b = p5_yard(400, ("#4a9ae8", "#e6f0f8"), "#e6cf94", "#c0a066", "#a8c0dc", "#7899c4", 100)
    b += path("M600 440 L1000 440 L1500 900 L100 900 Z", "#efdaa0") + "".join(p5_hen(0, 0, 0) for _ in range(0))
    b += hut(250, 560, .75, "#d8c8a0", "#a8923c") + hut(1330, 570, .8, "#cdbd96", "#9a8434") + hut(1000, 470, .4, "#d8c8a0", "#a8923c") + hut(560, 470, .4, "#d8c8a0", "#a8923c")
    b += fence(0, 420, 640, 80) + fence(1100, 1600, 660, 80) + vines(100, 40, 400, 620, 7) + vines(101, 1150, 1560, 640, 7) + tufts(100, 690, 890, 30, "#8a9a52")
    b += p5_shadow(1250, 700, 90, .25) + p5_ride(None, COS, 1250, 720, .55, -1, "#6a3c24", coat="#4a3a2c")
    b += p5_shadow(380, 700, 40, .25) + GIRL(380, 690, .6, 1, "#7a4a8a") + p5_bucket(366, 690 - 60, .55)
    b += p5_shadow(640, 810, 70, .3) + OLEN(640, 810, .9, 1, mode="cossack", arm=[(30, 50), (60, 70)]) + p5_shadow(800, 810, 70, .3) + BEL(800, 810, .9, -1, arm=[(30, 40), (70, 20)])
    return svg(b)


PICS = {"81_olenin_in_deer_lair": p81, "82_forest_darkens_wind": p82, "83_terek_bank_cordon_gate": p83, "84_scout_tells_brothers": p84,
        "85_sotnik_lukashka_cap_off": p85, "86_sotnik_rides_away": p86, "87_olenin_lukashka_forest_road_dusk": p87, "88_olenin_lukashka_dark_forest_edge": p88,
        "89_olenin_gives_grey_horse_yard": p89, "90_olenin_lukashka_wine_room": p90, "91_lukashka_gallops_home": p91, "92_olenin_daily_life_porch": p92,
        "93_hunting_dawn_forest_olenin_dog": p93, "94_beletsky_arrives_porch": p94, "95_beletsky_olenin_room_talk": p95, "96_olenin_porch_samovar_morning": p96,
        "97_olenin_reads_porch_tea": p97, "98_beletsky_olenin_porch_talk": p98, "99_olenin_beletsky_laughing_yard": p99, "100_street_noon_olenin_beletsky": p100}

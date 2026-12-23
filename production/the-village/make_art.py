#!/usr/bin/env python3
"""The illustrations of The Village: art/*.svg (1600x900) and the two covers (3000x3000). Restrained pictures of the Russian countryside, village,
inn, town and the seasons; people are small silhouettes; no violence is shown. Run in this folder, then render.py."""
import math, os, random

W, H = 1600, 900
GOLD, LAMP, CREAM, INK = "#c79a4a", "#ffcf7a", "#efe3c8", "#17131a"


def R(s): return random.Random(s)
def rect(x, y, w, h, f, rx=0, e=""): return f'<rect x="{x:.0f}" y="{y:.0f}" width="{w:.0f}" height="{h:.0f}" rx="{rx}" fill="{f}" {e}/>'
def circ(x, y, r, f, e=""): return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r:.1f}" fill="{f}" {e}/>'
def ell(x, y, rx, ry, f, e=""): return f'<ellipse cx="{x:.1f}" cy="{y:.1f}" rx="{rx:.1f}" ry="{ry:.1f}" fill="{f}" {e}/>'
def path(d, f="none", s=None, w=0, e=""):
    st = f' stroke="{s}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"' if s else ""
    return f'<path d="{d}" fill="{f}"{st} {e}/>'
def poly(pts, f, e=""): return path("M" + " L".join(f"{x:.0f} {y:.0f}" for x, y in pts) + " Z", f, e=e)
def line(x1, y1, x2, y2, s, w, e=""): return path(f"M{x1:.0f} {y1:.0f} L{x2:.0f} {y2:.0f}", "none", s, w, e)
def g(inner, x=0, y=0, s=1.0, flip=1): return f'<g transform="translate({x:.0f} {y:.0f}) scale({s*flip:.3f} {s:.3f})">{inner}</g>'
def op(o): return f'opacity="{o}"'


_ids = [0]
def lin(x, y, w, h, stops):
    _ids[0] += 1
    i = f"g{_ids[0]}"
    st = "".join(f'<stop offset="{o}" stop-color="{c}"/>' for o, c in stops)
    return f'<defs><linearGradient id="{i}" x1="0" y1="0" x2="0" y2="1">{st}</linearGradient></defs>' + rect(x, y, w, h, f"url(#{i})")


def glow(x, y, r, col=LAMP, o=0.7):
    _ids[0] += 1
    i = f"r{_ids[0]}"
    return (f'<defs><radialGradient id="{i}"><stop offset="0" stop-color="{col}" stop-opacity="{o}"/><stop offset=".45" stop-color="{col}" stop-opacity="{o*.35:.2f}"/>'
            f'<stop offset="1" stop-color="{col}" stop-opacity="0"/></radialGradient></defs>' + circ(x, y, r, f"url(#{i})"))


def svg(body, w=W, h=H, vignette=True):
    v = ""
    if vignette:
        v = (f'<defs><radialGradient id="vig" cx=".5" cy=".48" r=".74"><stop offset=".55" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#08050a" stop-opacity=".5"/></radialGradient></defs>'
             f'<rect width="{w}" height="{h}" fill="url(#vig)"/>')
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}">{body}{v}</svg>'


# ---------------------------------------------------------------- sky and weather
SKY = {"summer": ("#6f93b8", "#b9cbd4", "#e9ddbc"), "hot": ("#a9b3b8", "#d8cfb0", "#e6cf95"), "dusk": ("#3d3a5e", "#a9687a", "#e8a766"),
       "night": ("#0d1230", "#1d2547", "#38395a"), "grey": ("#6c737e", "#959aa0", "#b4b2ab"), "winter": ("#8e9cb4", "#c3cbd8", "#e4e2e0"),
       "dawn": ("#53618a", "#b69aa8", "#efc9a0"), "wdusk": ("#2f3a60", "#6e7298", "#c79a98"), "storm": ("#3c4050", "#646774", "#8a857c"),
       "autumn": ("#7b8a9b", "#b8b6ac", "#d9c9a0"), "blizzard": ("#7d879c", "#a6aebf", "#cdd2dc"), "glow": ("#0c0f24", "#262343", "#7a3a35")}


def sky(k, h=H):
    a, b, c = SKY[k]
    return lin(0, 0, W, h, [(0, a), (.45, b), (.72, c), (1, c)])


def stars(seed, n=110, y1=470):
    r = R(seed)
    return "".join(circ(r.uniform(0, W), r.uniform(0, y1), r.uniform(.8, 2.6), CREAM, op(f"{r.uniform(.25, .9):.2f}")) for _ in range(n))


def sun(x, y, r=60, col="#fbe9b4"): return glow(x, y, r * 5, col, .55) + circ(x, y, r, col)
def moon(x, y, r=46): return glow(x, y, r * 4.5, "#dfe6ff", .4) + circ(x, y, r, "#f3ecd6")


def clouds(seed, n=7, y=(60, 320), col="#ffffff", o=.28):
    r = R(seed)
    out = ""
    for _ in range(n):
        x, yy, s = r.uniform(-100, W), r.uniform(*y), r.uniform(.6, 1.5)
        out += g("".join(ell(dx, dy, rx, ry, col) for dx, dy, rx, ry in ((0, 0, 190, 34), (-80, -18, 90, 34), (50, -28, 110, 44), (140, -6, 90, 26))), x, yy, s)
    return f'<g opacity="{o}">{out}</g>'


def rain(seed, n=420, col="#dfe6ee", o=.35):
    r = R(seed)
    return "".join(line(x, y, x - 9, y + 42, col, 2, op(o)) for x, y in ((r.uniform(0, W + 20), r.uniform(0, H)) for _ in range(n)))


def snow(seed, n=300, o=.85, slant=0):
    r = R(seed)
    out = ""
    for _ in range(n):
        x, y, s = r.uniform(0, W), r.uniform(0, H), r.uniform(1.5, 5)
        out += (line(x, y, x - slant * s * 4, y + slant * s * 1.5, "#fff", s, op(f"{r.uniform(.3, o):.2f}")) if slant else circ(x, y, s, "#fff", op(f"{r.uniform(.3, o):.2f}")))
    return out


def crows(seed, n=12, box=(200, 80, 1400, 360), col=INK):
    r = R(seed)
    return "".join(g(path("M-16 -5 Q-7 -9 0 0 Q7 -9 16 -5", "none", col, 4), r.uniform(box[0], box[2]), r.uniform(box[1], box[3]), r.uniform(.6, 1.4)) for _ in range(n))


# ---------------------------------------------------------------- land
def hills(y, amp, col, seed):
    r = R(seed)
    xs = list(range(-100, W + 401, 320))
    ys = [y + r.uniform(-amp, amp) for _ in xs]
    d = f"M{xs[0]} {H} L{xs[0]} {ys[0]:.0f} "
    d += " ".join(f"C{xs[i]+120} {ys[i]:.0f} {xs[i+1]-120} {ys[i+1]:.0f} {xs[i+1]} {ys[i+1]:.0f}" for i in range(len(xs) - 1))
    return path(d + f" L{xs[-1]} {H} Z", col)


def land(y, c1, c2): return lin(0, y, W, H - y, [(0, c1), (1, c2)])


def furrows(y, col, o=.35, vx=800):
    return "".join(line(vx + (x - vx) * .06, y, x, H, col, 5, op(o)) for x in range(-1200, 2900, 150))


def road(y, x_top, col, x_bot=800, w=620, ruts="#4a3a30"):
    d = f"M{x_top-8} {y} C{x_top+60} {y+90} {x_bot-w*.35-120} {y+(H-y)*.55} {x_bot-w/2} {H} L{x_bot+w/2} {H} C{x_bot+w*.15} {y+(H-y)*.55} {x_top+110} {y+90} {x_top+8} {y} Z"
    out = path(d, col)
    for k in (-.2, .2):
        out += path(f"M{x_top+k*10} {y} C{x_top+80} {y+90} {x_bot+k*w-130} {y+(H-y)*.55} {x_bot+k*w} {H}", "none", ruts, 7, op(.5))
    return out


def grass(seed, y0, y1, col, n=260, h=(10, 40), w=3, x=(0, W)):
    r = R(seed)
    out = ""
    for _ in range(n):
        a, b = r.uniform(*x), r.uniform(y0, y1)
        k = (b - y0) / max(1, y1 - y0) * .8 + .5
        out += path(f"M{a:.0f} {b:.0f} q{r.uniform(-8, 8):.0f} {-r.uniform(*h)*k:.0f} {r.uniform(-18, 18):.0f} {-r.uniform(*h)*k*1.3:.0f}", "none", col, w)
    return out


def rye(seed, y0, y1, n=420, col="#c9a355", x=(0, W)):
    r = R(seed)
    out = ""
    for _ in range(n):
        a, b = r.uniform(*x), r.uniform(y0, y1)
        hh = 30 + (b - y0) / max(1, y1 - y0) * 90
        dx = r.uniform(-14, 22)
        out += path(f"M{a:.0f} {b:.0f} q{dx*.2:.0f} {-hh*.7:.0f} {dx:.0f} {-hh:.0f}", "none", col, 3) + ell(a + dx, b - hh - 6, 4, 11, col)
    return out


def puddles(seed, y0, n=8, col="#b9c0c6", x=(0, W)):
    r = R(seed)
    return "".join(ell(r.uniform(*x), r.uniform(y0, H - 30), r.uniform(40, 120), r.uniform(6, 16), col, op(.55)) for _ in range(n))


def river(y, col="#8fa6bc"):
    return path(f"M0 {y} C400 {y-30} 700 {y+60} 1100 {y+20} S1500 {y-20} 1600 {y+10} L1600 {y+90} C1400 {y+60} 1200 {y+120} 900 {y+110} S300 {y+40} 0 {y+80} Z", col)


# ---------------------------------------------------------------- buildings and things
def izba(x, y, s=1.0, wall="#5a4332", roof="#8a7346", lit=False, snowy=False, chimney=True, smoke=False):
    """A one-room hut with a thatched roof; (x, y) = bottom centre."""
    b = rect(-110, -110, 220, 110, wall) + "".join(line(-110, -i, 110, -i, "#2d2019", 3, op(.6)) for i in range(18, 110, 22))
    if chimney:
        b += rect(40, -218, 24, 50, "#3b2c25")
    if smoke:
        b += "".join(circ(52 + i * i * 5 + i * 10, -235 - i * 34, 14 + i * 9, "#d8d4d0", op(f"{.45 - i*.08:.2f}")) for i in range(5))
    rc = "#e9ecf2" if snowy else roof
    b += path("M-142 -100 Q-80 -150 -40 -196 Q0 -214 40 -196 Q80 -150 142 -100 Q0 -122 -142 -100 Z", rc)
    if not snowy:
        b += "".join(line(i * .35, -196 + abs(i) * .12, i, -110, "#5d4c2c", 2, op(.5)) for i in range(-125, 130, 14))
    for wx in (-70, 28):
        b += (glow(wx + 21, -56, 80) if lit else "") + rect(wx - 6, -82, 54, 52, "#2a1c16") + rect(wx, -76, 42, 40, LAMP if lit else "#2c3448") + line(wx + 21, -76, wx + 21, -36, "#2a1c16", 4)
    return g(b, x, y, s)


def village(y, seed, n=9, x0=60, x1=1540, s=.55, **kw):
    r = R(seed)
    step = (x1 - x0) / max(1, n - 1)
    return "".join(izba(x0 + i * step + r.uniform(-40, 40), y + r.uniform(-14, 18), s * r.uniform(.8, 1.15), **kw) for i in range(n))


def barn(x, y, w=420, h=150, wall="#4d3b2f", roof="#6f5c39", snowy=False):
    return (rect(x, y - h, w, h, wall) + "".join(line(x + i, y - h, x + i, y, "#2c211a", 3, op(.6)) for i in range(25, w, 36))
            + poly([(x - 30, y - h + 8), (x + 40, y - h - 90), (x + w - 40, y - h - 90), (x + w + 30, y - h + 8)], "#e6e9f0" if snowy else roof)
            + rect(x + w * .4, y - h * .7, w * .2, h * .7, "#1c1410"))


def windmill(x, y, s=1.0, col="#33271f"):
    b = poly([(-55, 0), (-34, -170), (34, -170), (55, 0)], col) + poly([(-44, -168), (0, -215), (44, -168)], col)
    for a in (18, 108, 198, 288):
        c, sn = math.cos(math.radians(a)), math.sin(math.radians(a))
        b += line(0, -165, 150 * c, -165 + 150 * sn, col, 8)
        b += poly([(40 * c, -165 + 40 * sn), (145 * c, -165 + 145 * sn), (145 * c - 28 * sn, -165 + 145 * sn + 28 * c), (40 * c - 28 * sn, -165 + 40 * sn + 28 * c)], col, op(.65))
    return g(b, x, y, s)


def church(x, y, s=1.0, wall="#d9d3c6", dome="#4f6b62", lit=False):
    b = rect(-90, -160, 180, 160, wall) + rect(-45, -230, 90, 70, wall)
    onion = lambda cx, cy, k: g(path("M-28 0 C-50 -28 -22 -46 0 -76 C22 -46 50 -28 28 0 Z", dome) + line(0, -76, 0, -108, GOLD, 4) + line(-11, -97, 11, -97, GOLD, 4), cx, cy, k)
    b += onion(0, -228, 1.05) + rect(110, -270, 58, 270, wall) + poly([(104, -268), (139, -350), (174, -268)], dome) + onion(139, -344, .42)
    for i in (-62, -12, 38):
        b += (glow(i + 12, -75, 60) if lit else "") + path(f"M{i} -40 v-55 q12 -20 24 0 v55 Z", LAMP if lit else "#4a4a5c")
    return g(b, x, y, s)


def manor(x, y, s=1.0, wall="#b9ad98", roof="#5d4b44", ruined=True):
    b = rect(-260, -170, 520, 170, wall) + poly([(-285, -165), (-200, -240), (200, -240), (285, -165)], roof) + poly([(-110, -170), (0, -265), (110, -170)], wall)
    for i in range(-85, 100, 56):
        b += rect(i - 9, -168, 18, 168, "#d8cfbd")
    for i in (-230, -170, 150, 210):
        b += rect(i, -125, 34, 62, "#26222a")
    if ruined:
        b += line(-232, -115, -196, -70, "#7a6a55", 7) + line(212, -70, 244, -120, "#7a6a55", 7) + poly([(120, -240), (160, -205), (200, -240)], "#2a211e")
    return g(b, x, y, s)


def fence(y, x0=0, x1=W, h=60, col="#3a2b20", seed=2):
    r = R(seed)
    out = "".join(line(x, y + r.uniform(-4, 4), x + r.uniform(-8, 8), y - h + r.uniform(-9, 9), col, 8) for x in range(int(x0), int(x1), 44))
    return out + "".join(path(f"M{x0} {y-h*k} " + " ".join(f"q22 {r.choice((-9, 9))} 44 0" for _ in range(int((x1 - x0) / 44))), "none", col, 5) for k in (.3, .55, .78))


def willow(x, y, s=1.0, trunk="#35271f", leaf="#52663e", seed=3):
    r = R(seed)
    b = path("M-20 0 C-6 -60 -24 -110 -8 -150 L12 -150 C6 -90 20 -50 24 0 Z", trunk)
    for cx, cy, cr in ((0, -215, 82), (-70, -185, 62), (72, -190, 64), (-30, -255, 55), (42, -255, 52)):
        b += circ(cx, cy, cr, leaf)
    for _ in range(46):
        a = r.uniform(-130, 130)
        t = r.uniform(-230, -160)
        b += path(f"M{a*.7:.0f} {t:.0f} q{a*.2:.0f} {r.uniform(20, 50):.0f} {a*.28:.0f} {r.uniform(70, 120):.0f}", "none", leaf, 6, op(.9))
    return g(b, x, y, s)


def bare(x, y, s=1.0, col="#241b18", seed=4):
    r = R(seed)
    out = [path("M-13 0 L-5 -140 L5 -140 L13 0 Z", col)]

    def br(px, py, ang, ln, wd, depth):
        qx, qy = px + ln * math.cos(ang), py + ln * math.sin(ang)
        out.append(line(px, py, qx, qy, col, wd))
        if depth:
            for d in (-.55, .1, .6):
                br(qx, qy, ang + d + r.uniform(-.2, .2), ln * r.uniform(.62, .76), max(1.5, wd * .6), depth - 1)

    br(0, -130, -math.pi / 2, 80, 10, 3)
    br(0, -90, -math.pi / 2 - .9, 62, 7, 2)
    br(0, -105, -math.pi / 2 + .9, 62, 7, 2)
    return g("".join(out), x, y, s)


def birch(x, y, s=1.0, leaf="#b9a14e", seed=5):
    r = R(seed)
    b = rect(-8, -260, 16, 260, "#e4ded2") + "".join(rect(-8, -r.uniform(10, 250), r.uniform(6, 13), 4, "#35302c") for _ in range(16))
    if not leaf:
        b += "".join(path(f"M0 {t} q{d*30} -14 {d*52} -58 M{d*26} {t-20} q{d*20} -2 {d*40} -22", "none", "#4a403a", 4) for t, d in ((-130, 1), (-165, -1), (-205, 1), (-232, -1), (-250, 1), (-255, -1)))
    if leaf:
        b += "".join(circ(r.gauss(0, 34), -250 + r.gauss(0, 48), r.uniform(7, 15), leaf, op(.85)) for _ in range(80))
    return g(b, x, y, s)


def apple(x, y, s=1.0, leaf="#3f5a37", fruit=True, seed=6):
    r = R(seed)
    b = path("M-12 0 L-6 -80 L8 -80 L14 0 Z", "#35261d") + "".join(circ(cx, cy, cr, leaf) for cx, cy, cr in ((0, -135, 70), (-62, -112, 50), (62, -115, 52), (-20, -180, 48), (36, -172, 46)))
    if fruit:
        b += "".join(circ(r.uniform(-90, 90), r.uniform(-180, -90), 7, r.choice(("#b8523a", "#c9a445"))) for _ in range(16))
    return g(b, x, y, s)


def fir(x, y, s=1.0, col="#22352f", snowy=False):
    b = rect(-6, -30, 12, 30, "#2c201a")
    for i, (w, t) in enumerate(((95, -30), (76, -85), (58, -140), (38, -190))):
        b += poly([(-w, t), (0, t - 90), (w, t)], col)
        if snowy:
            b += poly([(-w * .45, t - 49), (0, t - 90), (w * .45, t - 49), (0, t - 60)], "#e8ecf3")
    return g(b, x, y, s)


def haystack(x, y, s=1.0, col="#b58f48"):
    return g(path("M-110 0 C-115 -90 -50 -170 0 -185 C50 -170 115 -90 110 0 Z", col) + "".join(line(i * .2, -170 + abs(i) * .5, i, -4, "#8a6a31", 3, op(.6)) for i in range(-95, 100, 18)), x, y, s)


def wellsweep(x, y, s=1.0, col="#2e221b"):
    return g(line(0, 0, 0, -200, col, 12) + line(-130, -150, 120, -260, col, 9) + line(120, -260, 120, -90, col, 3) + rect(104, -92, 32, 34, col) + rect(70, -50, 100, 50, "#4a382b") + circ(-125, -152, 17, col), x, y, s)


def poles(y, col="#2a221e", x0=100, x1=1500, n=6):
    xs = [x0 + (x1 - x0) * (i / (n - 1)) ** 1.3 for i in range(n)]
    out = ""
    for i, x in enumerate(xs):
        k = 1.3 - i / n
        out += line(x, y, x, y - 220 * k, col, 8 * k) + line(x - 26 * k, y - 200 * k, x + 26 * k, y - 200 * k, col, 5 * k)
        if i:
            out += path(f"M{xs[i-1]:.0f} {y-200*(1.3-(i-1)/n):.0f} Q{(x+xs[i-1])/2:.0f} {y-160*k:.0f} {x:.0f} {y-200*k:.0f}", "none", col, 2, op(.7))
    return out


def mound(x, y, s=1.0, col="#6d6a3c"):
    return g(path("M-260 0 C-150 -20 -100 -150 0 -158 C100 -150 150 -20 260 0 Z", col) + grass(9, -140, -10, "#8b8650", 90, (10, 26), 3, (-130, 130)), x, y, s)


# ---------------------------------------------------------------- people and beasts (quiet silhouettes)
def man(x, y, s=1.0, col=INK, cap=True, staff=False, sack=False, beard=False, sit=False, flip=1):
    if sit:
        b = path("M-30 0 L-34 -20 C-36 -80 -22 -108 0 -108 C24 -108 30 -70 28 -42 L66 -40 L70 0 L50 0 L46 -22 L10 -18 L8 0 Z", col)
        hy = -126
    else:
        b = path("M-26 -40 C-30 -100 -22 -140 0 -142 C22 -140 30 -100 26 -40 Z", col) + path("M-18 -44 L-20 0 L-4 0 L0 -40 L4 0 L20 0 L18 -44 Z", col)
        hy = -160
    b += circ(0, hy, 19, col)
    if cap:
        b += path(f"M-21 {hy-8} C-18 {hy-30} 18 {hy-30} 22 {hy-8} L32 {hy-6} L-21 {hy-6} Z", col)
    if beard:
        b += path(f"M-13 {hy+8} Q0 {hy+46} 15 {hy+6} Z", col)
    if staff:
        b += line(34, -112, 44, 0, col, 6) + line(18, -116, 36, -108, col, 9)
    if sack:
        b += ell(-30, -108, 22, 30, col)
    return g(b, x, y, s, flip)


def woman(x, y, s=1.0, col=INK, kerchief=None, sit=False, flip=1, bundle=False):
    k = kerchief or col
    if sit:
        b = path("M-48 0 C-40 -40 -24 -50 -20 -70 C-18 -104 -8 -108 4 -108 C22 -104 22 -80 22 -66 L60 -40 L64 0 Z", col)
        hy = -124
    else:
        b = path("M-48 0 C-34 -50 -22 -70 -20 -96 C-22 -136 -10 -142 0 -142 C10 -142 22 -136 20 -96 C22 -70 34 -50 48 0 Z", col)
        hy = -158
    b += circ(0, hy, 17, col) + path(f"M-22 {hy+16} C-30 {hy-24} 30 {hy-30} 22 {hy+10} L10 {hy-4} C0 {hy-14} -8 {hy-6} -10 {hy+8} Z", k)
    if bundle:
        b += ell(26, -92, 18, 22, col)
    return g(b, x, y, s, flip)


def child(x, y, s=1.0, col=INK): return man(x, y, s * .6, col, cap=False)


def crowd(seed, y, n, x0, x1, s=1.0, cols=("#221a1f", "#2f242a", "#3a2c28")):
    r = R(seed)
    people = []
    for i in range(n):
        x, yy = x0 + (x1 - x0) * (i + r.uniform(0, 1)) / n, y + r.uniform(-26, 26)
        c, k = r.choice(cols), s * r.uniform(.85, 1.1)
        people.append((yy, woman(x, yy, k, c, r.choice(("#8c3b32", "#c7a24c", "#d8d2c4", c))) if r.random() < .35 else man(x, yy, k, c, beard=r.random() < .5)))
    return "".join(p for _, p in sorted(people, key=lambda t: t[0]))


def horse(x, y, s=1.0, col="#2a1c15", flip=1, head=0):
    """Standing horse facing left; head > 0 lowers the head."""
    b = ell(0, -118, 96, 52, col)
    b += path(f"M-70 -140 L{-118} {-196+head} L{-152} {-176+head*1.3} L{-146} {-156+head*1.3} L-112 {-164+head} L-82 -96 Z", col)
    b += path(f"M-124 {-194+head} l6 -24 l12 22 Z", col)
    for lx, d in ((-70, -6), (-44, 6), (50, -4), (76, 8)):
        b += line(lx, -100, lx + d, -50, col, 17) + line(lx + d, -50, lx + d * .6, 0, col, 12)
    b += path("M92 -140 C130 -130 130 -80 118 -40 C108 -80 106 -100 86 -112 Z", col)
    return g(b, x, y, s, flip)


def wheel(x, y, r, col):
    return circ(x, y, r, "none", f'stroke="{col}" stroke-width="10"') + "".join(line(x, y, x + r * math.cos(a * math.pi / 5), y + r * math.sin(a * math.pi / 5), col, 4) for a in range(10)) + circ(x, y, 9, col)


def cart(x, y, s=1.0, col="#2e2018", load=None, driver=True, flip=1, with_horse=True):
    b = poly([(-90, -120), (130, -120), (112, -70), (-70, -70)], col)
    if load == "sacks":
        b += "".join(ell(i, -136 - (j % 2) * 8, 34, 24, "#a8976f") for j, i in enumerate((-50, 0, 50, 95)))
    if driver:
        b += man(-45, -112, .75, "#1d1512", sit=True, flip=-1, beard=True)
    b += wheel(-48, -55, 52, col) + wheel(98, -55, 52, col)
    if with_horse:
        b += horse(-290, 0, 1.0, "#2a1c15") + line(-215, -110, -80, -92, col, 8) + path("M-380 -190 Q-350 -262 -318 -188", "none", "#6b3b25", 11)
    return g(b, x, y, s, flip)


def sledge(x, y, s=1.0, pair=False, riders=2, flip=1):
    b = path("M-100 -8 L130 -8 Q160 -10 160 -40", "none", "#2b1d16", 10) + poly([(-90, -88), (120, -80), (140, -22), (-76, -22)], "#40261c")
    b += path("M-80 -70 q30 18 60 0 t60 0 t60 0", "none", "#15100e", 5)
    for i in range(riders):
        b += (woman if i % 2 else man)(-30 + i * 56, -62, .7, "#1c1416", sit=True, flip=-1)
    if pair:
        b += horse(-330, 0, .98, "#4a3428")
    b += horse(-270, 6, 1.0, "#241812") + line(-190, -104, -80, -50, "#2b1d16", 7) + path("M-360 -182 Q-330 -256 -296 -180", "none", "#7a3a2a", 10) + circ(-330, -224, 9, GOLD)
    return g(b, x, y, s, flip)


def dog(x, y, s=1.0, col="#2c2220"):
    return g(ell(0, -34, 34, 22, col) + circ(-34, -66, 17, col) + poly([(-52, -64), (-70, -54), (-44, -52)], col) + poly([(-34, -80), (-24, -98), (-18, -76)], col)
             + line(-22, -34, -24, 0, col, 10) + line(20, -30, 22, 0, col, 10) + path("M30 -40 Q60 -50 56 -80", "none", col, 8), x, y, s)


# ---------------------------------------------------------------- interiors
def room(wall="#5b4636", floor="#33261e", yf=680, logs=True):
    out = rect(0, 0, W, yf, wall)
    if logs:
        out += "".join(line(0, y, W, y, "#1e150f", 5, op(.35)) for y in range(70, yf, 82))
    return out + lin(0, yf, W, H - yf, [(0, floor), (1, "#181210")]) + "".join(line(800 + (x - 800) * .55, yf, x, H, "#120c09", 3, op(.5)) for x in range(-300, 1900, 190))


def window(x, y, w, h, view="day"):
    """view: day, night, rain, snow, dusk, sun, blizzard, orchard"""
    cols = {"day": ("#a9c0d4", "#d9d9c4"), "night": ("#101738", "#27305a"), "rain": ("#737b86", "#9a9d9e"), "snow": ("#a9b6ca", "#e6e9ee"),
            "dusk": ("#48466c", "#d29068"), "sun": ("#bcd8ee", "#fbeec2"), "blizzard": ("#8d97ab", "#c3c9d6"), "orchard": ("#8fb0c8", "#6a8452")}[view]
    out = rect(x - 22, y - 22, w + 44, h + 44, "#2b1d15") + lin(x, y, w, h, [(0, cols[0]), (1, cols[1])])
    r = R(x + y)
    if view == "night":
        out += "".join(circ(x + r.uniform(8, w - 8), y + r.uniform(8, h * .7), 2, CREAM) for _ in range(14))
    if view == "rain":
        out += "".join(line(a, b, a - 5, b + 24, "#e4e8ee", 2, op(.6)) for a, b in ((x + r.uniform(8, w), y + r.uniform(0, h - 26)) for _ in range(46)))
    if view in ("snow", "blizzard"):
        out += rect(x, y + h * .78, w, h * .22, "#eef0f4") + "".join(circ(x + r.uniform(4, w - 4), y + r.uniform(4, h - 4), r.uniform(1.5, 4), "#fff") for _ in range(70 if view == "blizzard" else 30))
    if view == "orchard":
        out += "".join(circ(x + r.uniform(30, w - 30), y + h * .7 + r.uniform(-20, 40), r.uniform(18, 34), "#4f6a3d") for _ in range(12))
    if view == "sun":
        out += circ(x + w * .7, y + h * .3, 26, "#fff3c0")
    out += line(x + w / 2, y, x + w / 2, y + h, "#2b1d15", 14) + line(x, y + h * .42, x + w, y + h * .42, "#2b1d15", 11) + rect(x - 44, y + h + 18, w + 88, 22, "#3a2a1f")
    return out


def table(x, y, w=520, col="#6a4a30", cloth=None):
    out = rect(x - w / 2 + 30, y, 26, 190, "#35241a") + rect(x + w / 2 - 56, y, 26, 190, "#35241a") + rect(x - w / 2, y - 24, w, 30, col, 6)
    if cloth:
        out += poly([(x - w / 2 - 6, y - 26), (x + w / 2 + 6, y - 26), (x + w / 2 - 20, y + 60), (x - w / 2 + 20, y + 60)], cloth)
    return out


def samovar(x, y, s=1.0, col="#b8863c"):
    return g(path("M-46 -30 C-70 -70 -66 -130 -40 -148 L40 -148 C66 -130 70 -70 46 -30 Z", col) + rect(-34, -34, 68, 22, "#8a6128") + rect(-50, -14, 100, 14, "#8a6128", 4)
             + rect(-16, -178, 32, 30, "#8a6128") + path("M-62 -116 q-30 6 -20 34 M62 -116 q30 6 20 34", "none", "#8a6128", 9) + path("M0 -52 l0 22 M-10 -50 h20", "none", "#5d4019", 7)
             + path("M-34 -130 C-52 -100 -50 -70 -36 -48", "none", "#f1d592", 6, op(.7)) + path("M0 -190 q-20 -22 0 -44 t0 -44", "none", "#fff", 6, op(.3)), x, y, s)


def cup(x, y, s=1.0): return g(path("M-20 -34 L-16 0 L16 0 L20 -34 Z", "#e9e2d0") + path("M20 -28 q16 6 -2 18", "none", "#e9e2d0", 5), x, y, s)


def lamp(x, y, s=1.0, lit=True):
    out = glow(x, y - 100 * s, 360 * s, LAMP, .55) if lit else ""
    return out + g(ell(0, -8, 34, 10, "#5b4326") + rect(-7, -46, 14, 38, "#7b5a2e") + ell(0, -52, 28, 18, "#8d6a33") + path("M-16 -66 C-30 -100 -14 -120 -12 -150 L12 -150 C14 -120 30 -100 16 -66 Z", "#fff2c8" if lit else "#8a93a0", e=op(.75))
                   + (path("M0 -76 q-10 -16 0 -34 q10 18 0 34 Z", "#ff9d2e") if lit else ""), x, y, s)


def candle(x, y, s=1.0):
    return glow(x, y - 130 * s, 330 * s, LAMP, .6) + g(ell(0, -4, 36, 10, "#6a4d28") + rect(-9, -104, 18, 100, "#e8dcb8") + path("M0 -108 q-14 -20 0 -46 q14 26 0 46 Z", "#ffc14d"), x, y, s)


def icons(x, y, s=1.0):
    b = "".join(rect(dx, dy, w, h, GOLD) + rect(dx + 9, dy + 9, w - 18, h - 18, "#4a2a1c") + ell(dx + w / 2, dy + h * .38, w * .13, h * .13, "#c9925c") + path(f"M{dx+w*.22} {dy+h-9} Q{dx+w/2} {dy+h*.3} {dx+w*.78} {dy+h-9} Z", "#7a2f26")
                for dx, dy, w, h in ((-60, -150, 120, 150), (-150, -110, 74, 100), (76, -112, 74, 100)))
    b += path("M-190 -160 Q0 -230 190 -160 L170 20 Q150 -90 120 -130 L-120 -130 Q-150 -90 -170 20 Z", "#d9cdb4", e=op(.85)) + line(0, 12, 0, 40, GOLD, 3) + ell(0, 52, 17, 13, "#8c2f2a") + path("M0 40 q-8 -10 0 -22 q8 12 0 22 Z", "#ffc14d")
    return glow(x, y + 30 * s, 190 * s, "#ff9a55", .4) + g(b, x, y, s)


def stove(x, y, s=1.0, col="#cfc4ae"):
    b = rect(0, -330, 360, 330, col) + rect(40, -520, 90, 190, col) + rect(-18, -340, 396, 24, "#b7ab94") + path("M60 -90 v-110 q80 -80 160 0 v110 Z", "#1c1310") + rect(36, -90, 300, 16, "#a89b83")
    return g(b, x, y, s)


def bench(x, y, w=420, col="#4e3626"): return rect(x, y - 90, w, 20, col, 4) + rect(x + 20, y - 72, 22, 72, "#2e2017") + rect(x + w - 42, y - 72, 22, 72, "#2e2017")


def bed(x, y, s=1.0, who=False):
    b = rect(-250, -90, 500, 40, "#4a3223") + rect(-250, -50, 22, 50, "#2e2017") + rect(228, -50, 22, 50, "#2e2017") + rect(-262, -220, 24, 170, "#4a3223") + rect(-230, -130, 460, 44, "#a9a08c", 10) + ell(-170, -142, 66, 28, "#ded7c4")
    if who:
        b += circ(-168, -166, 24, "#5a3d30") + path("M-130 -130 C-80 -200 80 -170 220 -120 L220 -96 L-130 -96 Z", "#5d5348")
    return g(b, x, y, s)


def shelf(x, y, w=420, rows=3, seed=8):
    r = R(seed)
    out = ""
    for j in range(rows):
        yy = y + j * 130
        cx = x
        while cx < x + w - 20:
            bw, bh = r.uniform(18, 36), r.uniform(70, 108)
            out += rect(cx, yy - bh, bw, bh, r.choice(("#7a3a2e", "#3f5348", "#8a7340", "#4a4560", "#a08a68")))
            cx += bw + 3
        out += rect(x - 14, yy, w + 28, 14, "#2e1f16")
    return out


def paper(x, y, s=1.0, rot=0):
    b = rect(-120, -80, 240, 160, "#e6dec8") + rect(-100, -66, 200, 18, "#4a4238") + "".join(line(-104, yy, -12, yy, "#6e665a", 4) + line(12, yy, 104, yy, "#6e665a", 4) for yy in range(-32, 70, 14))
    return f'<g transform="translate({x} {y}) rotate({rot}) scale({s})">{b}</g>'


def openbook(x, y, s=1.0):
    b = poly([(-260, 20), (260, 20), (250, 44), (-250, 44)], "#4a2a1c") + path("M0 20 C-60 -20 -160 -30 -248 0 L-236 -130 C-150 -160 -60 -150 0 -110 Z", "#eadfc2") + path("M0 20 C60 -20 160 -30 248 0 L236 -130 C150 -160 60 -150 0 -110 Z", "#e4d8b8")
    for i, yy in enumerate(range(-104, -8, 16)):
        c = "#8c2f2a" if i % 3 == 0 else "#4a3c30"
        b += path(f"M-210 {yy-10} Q-110 {yy-32} -30 {yy+4}", "none", c, 4) + path(f"M210 {yy-10} Q110 {yy-32} 30 {yy+4}", "none", "#4a3c30", 4)
    return g(b + line(0, -110, 0, 20, "#a89870", 3), x, y, s)


def frames(x, y, seed=11, n=8):
    r = R(seed)
    out = ""
    for i in range(n):
        fx, fy = x + (i % 4) * 130 + r.uniform(-12, 12), y + (i // 4) * 150 + r.uniform(-12, 12)
        out += rect(fx, fy, 96, 118, "#2b1b12") + rect(fx + 9, fy + 9, 78, 100, "#c9b48c") + circ(fx + 48, fy + 46, 17, "#6d553c") + path(f"M{fx+18} {fy+108} Q{fx+48} {fy+48} {fx+78} {fy+108} Z", "#5a4430")
    return out


def cradle(x, y, s=1.0):
    return g(path("M-110 -110 L110 -110 L86 -40 L-86 -40 Z", "#6a4a30") + path("M-120 -22 Q0 20 120 -22", "none", "#4a3223", 14) + line(-86, -40, -96, -16, "#4a3223", 10) + line(86, -40, 96, -16, "#4a3223", 10)
             + path("M-110 -110 C-100 -200 -20 -200 0 -110 Z", "#d9d2c0") + rect(-100, -122, 200, 16, "#cfc6ae", 6), x, y, s)


# ---------------------------------------------------------------- town and railway
def townhouse(x, y, w, h, wall, roof="#4b3832", lit=0, seed=1):
    r = R(seed)
    out = rect(x, y - h, w, h, wall) + poly([(x - 14, y - h + 4), (x + 20, y - h - 50), (x + w - 20, y - h - 50), (x + w + 14, y - h + 4)], roof)
    for i in range(int((w - 30) // 70)):
        for j in range(int((h - 30) // 100)):
            on = r.random() < lit
            out += rect(x + 28 + i * 70, y - h + 28 + j * 100, 34, 50, LAMP if on else "#2f3040")
    return out


def street(y, seed, lit=0.0, walls=("#8d7a68", "#6f6a62", "#97866a", "#7a5f55")):
    r = R(seed)
    out, x = "", -40
    while x < W:
        w, h = r.uniform(190, 310), r.choice((130, 150, 240))
        out += townhouse(x, y, w, h, r.choice(walls), lit=lit, seed=int(x) + seed)
        x += w + r.uniform(8, 50)
    return out


def streetlamp(x, y, s=1.0, lit=True):
    return (glow(x, y - 230 * s, 150 * s) if lit else "") + g(rect(-6, -220, 12, 220, "#1d1a1e") + poly([(-24, -262), (24, -262), (15, -214), (-15, -214)], LAMP if lit else "#59606c") + rect(-28, -272, 56, 10, "#1d1a1e"), x, y, s)


def train(x, y, s=1.0, cars=3, lit=True):
    b = rect(0, -150, 210, 100, "#1c1b22") + rect(150, -230, 90, 180, "#23212a") + rect(165, -212, 56, 46, LAMP) + rect(34, -226, 40, 78, "#1c1b22") + rect(22, -240, 64, 18, "#1c1b22")
    b += "".join(circ(54 + i * 30 - i * i * 0, -268 - i * 26, 20 + i * 13, "#c9c7c4", op(f"{.5-i*.07:.2f}")) for i in range(6))
    b += "".join(wheel(cx, -34, 34, "#100f14") for cx in (46, 128, 205))
    for c in range(cars):
        cx = 262 + c * 330
        b += rect(cx, -190, 310, 140, "#3c4a3e" if c % 2 else "#5a3a32", 10) + rect(cx - 8, -204, 326, 18, "#26252c", 8)
        b += "".join((glow(cx + 44 + i * 56, -140, 44, LAMP, .35) if lit else "") + rect(cx + 26 + i * 56, -164, 36, 48, LAMP if lit else "#9fb0c0") for i in range(5))
        b += wheel(cx + 55, -34, 30, "#100f14") + wheel(cx + 255, -34, 30, "#100f14") + rect(cx - 22, -70, 24, 12, "#15141a")
    return g(b, x, y, s)


def rails(y, col="#3a332e"):
    return "".join(rect(x, y - 2, 34, 22, "#4a3626") for x in range(0, W, 70)) + rect(0, y - 4, W, 7, col) + rect(0, y + 16, W, 8, col)


def station(x, y, s=1.0, lit=True):
    b = rect(-320, -190, 640, 190, "#93503c") + poly([(-355, -185), (-260, -270), (260, -270), (355, -185)], "#4a4a50") + rect(-70, -300, 140, 50, "#93503c") + poly([(-90, -296), (0, -350), (90, -296)], "#4a4a50") + circ(0, -276, 24, "#e9e2cc") + line(0, -276, 0, -294, INK, 4) + line(0, -276, 13, -270, INK, 4)
    for i in range(-280, 280, 100):
        b += (glow(i + 26, -92, 70, LAMP, .35) if lit else "") + path(f"M{i} -45 v-80 q26 -30 52 0 v80 Z", LAMP if lit else "#34384a") + line(i + 26, -138, i + 26, -45, "#6a382a", 5)
    return g(b, x, y, s)


def kiev(y, s=1.0):
    """The lavra on the high bank: white walls and gold domes among green."""
    out = hills(y, 30, "#566a45", 31)
    dome = lambda cx, cy, k: g(rect(-26, 0, 52, 60, "#ece6d8") + path("M-34 2 C-58 -34 -26 -56 0 -92 C26 -56 58 -34 34 2 Z", "#d9ad4a") + line(0, -92, 0, -124, "#d9ad4a", 5) + line(-13, -112, 13, -112, "#d9ad4a", 5), cx, cy, k)
    out += rect(520, y - 120, 520, 150, "#ece6d8") + "".join(rect(550 + i * 62, y - 92, 24, 56, "#6a6a80") for i in range(8))
    out += dome(780, y - 180, 1.5) + dome(620, y - 170, .95) + dome(940, y - 170, .95) + rect(1150, y - 330, 90, 340, "#ece6d8") + dome(1195, y - 385, 1.0) + dome(330, y - 90, .75) + dome(1390, y - 70, .65)
    return out + "".join(circ(x, y + 20 + (x * 7 % 40), 48 + x % 23, "#47603c") for x in range(60, 1600, 95))


# ---------------------------------------------------------------- the pictures
def P_durnovka():
    return (sky("autumn") + clouds(1) + hills(520, 28, "#8d8a5e", 2) + windmill(1330, 520, .9) + land(560, "#7d7446", "#4a3f28")
            + willow(250, 600, .8) + village(600, 3, 8, 380, 1240, .62) + river(640, "#8c9ba4") + willow(1420, 660, 1.0, leaf="#6a6a38", seed=9)
            + road(740, 780, "#8a6e4c", 900, 520) + grass(4, 720, 900, "#9a8a50", 220) + wellsweep(180, 780, .9) + crows(5, 8))


def P_mound():
    return (sky("summer") + clouds(2) + hills(500, 18, "#9aa06a", 6) + land(540, "#a89a55", "#6d5f32") + mound(1080, 600, 1.25) + road(560, 700, "#b0916a", 520, 640)
            + rye(7, 640, 900, 260, x=(1000, 1600)) + rye(8, 620, 800, 140, x=(0, 300)) + man(640, 690, .8, staff=True, sack=True) + crows(9, 6, (900, 120, 1400, 300)))


def P_peddlers():
    return (sky("hot") + sun(1250, 150, 44) + hills(560, 16, "#b19c62", 10) + land(590, "#b6954f", "#6b5430") + road(600, 1000, "#c0a173", 700, 700)
            + cart(860, 790, 1.15, load="sacks") + man(360, 800, 1.1, sack=True, staff=True) + village(580, 11, 5, 100, 560, .3) + grass(12, 700, 900, "#8f7a3d", 200))


def P_inn():
    return (sky("dusk") + clouds(13, col="#f0c59a", o=.3) + hills(540, 14, "#5d4c46", 14) + land(580, "#6a5440", "#33271e") + road(590, 1180, "#8a7054", 420, 900)
            + barn(80, 640, 380, 130) + izba(720, 700, 1.9, "#5f4330", "#7a6038", lit=True, smoke=True) + rect(560, 458, 60, 64, "#2f5a44") + rect(567, 466, 46, 48, "#d9c690")
            + cart(1330, 800, .9, driver=False, load="sacks") + willow(1160, 640, .9, leaf="#3c4430") + fence(720, 0, 440) + man(960, 712, .8) + poles(640, x0=1250, x1=1580, n=3))


def P_room():
    return (room() + window(150, 170, 300, 330, "dusk") + icons(1380, 300, 1.0) + frames(620, 140) + table(860, 640, 620, cloth="#c9bfa6") + samovar(780, 614, 1.15)
            + cup(940, 614, 1.2) + cup(1060, 614, 1.2) + lamp(660, 614, .9) + man(1200, 800, 1.7, "#1d1411", cap=False, beard=True, sit=True, flip=-1) + woman(420, 800, 1.6, "#241a1e", "#4a3038", sit=True))


def P_cradle():
    return (room("#463a3c", "#2a201e") + window(1100, 160, 300, 320, "night") + moon(1330, 240, 26) + icons(260, 290, .9) + cradle(760, 800, 1.8) + woman(1020, 810, 1.9, "#1e171c", "#3a2c34", sit=True, flip=-1) + lamp(420, 700, .8) + table(420, 722, 220))


def P_monastery():
    return (sky("dawn") + clouds(15) + hills(520, 22, "#7c8266", 16) + church(760, 520, 1.4, "#ece4d4", "#556d68") + church(1080, 540, .75, "#ece4d4") + rect(420, 480, 920, 62, "#d9d0be")
            + "".join(rect(x, 462, 30, 20, "#d9d0be") for x in range(420, 1330, 62)) + land(542, "#6f7048", "#41402a") + road(545, 760, "#9a825e", 560, 600) + willow(180, 640, 1.2) + birch(1460, 700, 1.4)
            + man(560, 780, 1.0, staff=True, sack=True) + woman(690, 800, 1.0, bundle=True))


def P_fair():
    r = R(17)
    tents = "".join(poly([(x - 110, 520), (x, 420 + r.uniform(-20, 20)), (x + 110, 520)], c) + rect(x - 96, 520, 8, 90, "#3a2a1e") + rect(x + 88, 520, 8, 90, "#3a2a1e")
                    for x, c in ((190, "#c9b68a"), (470, "#a8503c"), (1130, "#ded2b4"), (1420, "#8a6a3c")))
    return (sky("hot") + clouds(18) + church(800, 470, .8) + land(500, "#a98f5c", "#5d4a2e") + tents + crowd(19, 640, 26, 60, 1540, .75)
            + horse(330, 770, .95, "#4a2f1e") + horse(620, 790, .95, "#1f1612", flip=-1) + cart(1300, 800, .85, driver=False) + crowd(20, 880, 6, 720, 1000, 1.2))


def P_road():
    return (sky("autumn") + clouds(21, 9) + hills(480, 14, "#948c5e", 22) + land(520, "#a28c52", "#5f4e30") + furrows(522, "#6a5530", .3, 900) + road(525, 900, "#8f7352", 760, 760)
            + poles(600, x0=150, x1=820, n=6) + cart(1010, 760, .9) + birch(1430, 640, 1.0) + grass(23, 640, 900, "#8a7a40", 180) + crows(24, 9))


def P_drought():
    r = R(25)
    cracks = "".join(path(f"M{x:.0f} {y:.0f} l{r.uniform(-40, 40):.0f} {r.uniform(6, 30):.0f} l{r.uniform(-40, 40):.0f} {r.uniform(6, 26):.0f}", "none", "#5a4026", 4, op(.7))
                     for x, y in ((r.uniform(0, W), r.uniform(600, 860)) for _ in range(90)))
    return (sky("hot") + sun(800, 190, 70, "#fff1c8") + hills(540, 10, "#bd9f62", 26) + land(570, "#c09a5c", "#7c5a34") + cracks + bare(1350, 700, 1.2) + village(570, 27, 4, 120, 520, .38) + rye(28, 640, 800, 90, "#b99a58", (0, 600)))


def P_cemetery():
    cross = lambda x, y, s, c="#3a2b20": g(line(0, 0, 0, -140, c, 12) + line(-36, -102, 36, -102, c, 10) + line(-20, -128, 20, -128, c, 7) + line(-22, -50, 22, -66, c, 7), x, y, s)
    r = R(29)
    return (sky("dusk") + clouds(30, col="#f1c4a0") + hills(520, 20, "#6a6048", 31) + church(1250, 520, .8) + land(560, "#5e5a38", "#332f20") + birch(210, 700, 1.6) + birch(380, 640, 1.1, seed=12)
            + "".join(ell(x, y + 8, 60 * s, 18 * s, "#46422a") + cross(x, y, s) for x, y, s in ((560, 660, .8), (720, 640, .6), (880, 700, 1.0), (1090, 650, .65), (1330, 760, 1.15), (500, 810, 1.2)))
            + man(1060, 800, 1.2, cap=False) + grass(32, 640, 900, "#7a7440", 320, (14, 46)))


def P_dry_village():
    return (sky("hot") + sun(260, 170, 48) + hills(540, 12, "#b69a66", 33) + land(570, "#b7955c", "#74562f") + village(640, 34, 6, 160, 1460, .85, wall="#6a5038", roof="#a08850")
            + wellsweep(820, 800, 1.3) + bare(90, 720, 1.1) + fence(720, 1000, 1600) + woman(960, 820, 1.0, bundle=True) + dog(520, 810, 1.0))


def P_obozy():
    return (sky("dusk") + hills(520, 14, "#6a5650", 35) + land(560, "#715842", "#33261c") + izba(1360, 620, 1.35, lit=True) + barn(40, 620, 360, 120)
            + cart(620, 660, .6, load="sacks") + cart(930, 700, .75, load="sacks") + cart(1330, 790, .95, load="sacks") + road(580, 700, "#8a6e50", 500, 600) + cart(520, 850, 1.1, load="sacks") + man(900, 860, 1.1, beard=True))


def P_thin_rye():
    return (sky("grey") + clouds(36, 8, col="#e8e6e0") + hills(520, 14, "#968c62", 37) + land(555, "#a8905a", "#6b5232") + road(560, 1100, "#96785a", 1300, 500)
            + rye(38, 600, 880, 230, "#cfae64", (0, 950)) + man(1140, 760, 1.2, beard=True) + windmill(220, 540, .55) + crows(39, 7))


def P_night_carts():
    return (sky("night") + stars(40) + moon(1290, 160) + hills(540, 14, "#161a30", 41) + land(580, "#1c1d2e", "#0d0c14") + road(590, 900, "#34303e", 700, 700)
            + izba(240, 640, 1.2, "#2b2430", "#332c38", lit=True) + cart(700, 750, .9, col="#15111a", load="sacks", driver=False, with_horse=False) + cart(1120, 790, 1.0, col="#15111a", load="sacks", driver=False, with_horse=False)
            + horse(1380, 800, 1.0, "#0e0b10", head=70) + glow(900, 800, 220, "#ff9a4a", .55) + path("M880 820 q20 -70 40 0 q-20 10 -40 0 Z", "#ffb347") + man(790, 830, .9, sit=True) + man(1000, 830, .9, sit=True, flip=-1))


def P_barns():
    return (sky("wdusk") + hills(540, 14, "#4a4660", 42) + land(580, "#5d5040", "#2c241c") + barn(70, 660, 470, 170) + barn(640, 640, 380, 140) + barn(1120, 670, 440, 180)
            + man(900, 800, 1.2, beard=True) + dog(1060, 810, 1.1) + bare(590, 700, .9) + puddles(43, 740, 6, "#7a7c98") + crows(44, 10))


def P_gathering():
    return (sky("grey") + clouds(45, 8) + church(1330, 480, .7) + land(520, "#827452", "#4a3c28") + village(560, 46, 7, 100, 1500, .55) + willow(150, 640, 1.1)
            + crowd(47, 700, 22, 240, 1360, .95) + crowd(48, 780, 12, 330, 1280, 1.1) + man(800, 880, 1.45, "#15100f", beard=True))


def P_dance():
    return (sky("dusk") + moon(300, 170, 34) + hills(540, 14, "#5a4650", 49) + land(580, "#664e3c", "#2e221a") + village(600, 50, 6, 120, 1480, .6, lit=True)
            + crowd(51, 720, 9, 80, 540, 1.0) + crowd(52, 720, 9, 1060, 1530, 1.0) + woman(720, 790, 1.35, "#7a3a30", "#d9b45a") + woman(900, 770, 1.25, "#3a4a60", "#d8d2c4", flip=-1)
            + man(560, 820, 1.2, sit=True) + rect(590, 700, 66, 40, "#8c2f2a", 6) + "".join(line(600 + i * 12, 700, 600 + i * 12, 740, CREAM, 3) for i in range(5)))


def P_manor():
    return (sky("autumn") + clouds(53, 7) + hills(500, 20, "#8a845a", 54) + manor(820, 600, 1.35) + land(600, "#77683e", "#43361f") + bare(200, 700, 1.7) + bare(1420, 690, 1.4, seed=14) + birch(1250, 640, 1.2)
            + road(610, 820, "#8d7050", 700, 480) + grass(55, 640, 900, "#8d8040", 260, (16, 52)) + crows(56, 14, (500, 80, 1200, 320)))


def P_glow():
    return (sky("glow") + stars(57, 80, 360) + glow(1180, 600, 560, "#e0643a", .75) + hills(590, 10, "#1b1220", 58) + church(420, 600, .45, "#141018", "#141018") + village(600, 59, 5, 180, 760, .3, wall="#120e16", roof="#120e16")
            + land(620, "#17121a", "#09070c") + fence(760, 0, 1600, 80, "#050407") + man(560, 830, 1.5, "#050407", beard=True) + woman(400, 850, 1.35, "#050407"))


def P_orchard():
    r = R(60)
    return (sky("dusk") + hills(500, 16, "#56604a", 61) + land(540, "#51603a", "#26301e") + "".join(apple(x, y, s, leaf=c, seed=int(x)) for x, y, s, c in
            ((140, 620, .8, "#435a38"), (430, 600, .7, "#4a6040"), (760, 610, .75, "#3c5434"), (1100, 600, .7, "#4a6040"), (1420, 630, .85, "#435a38"), (260, 780, 1.5, "#34502f"), (1330, 800, 1.6, "#34502f")))
            + izba(800, 700, .9, lit=True) + grass(62, 680, 900, "#6d7a40", 420, (16, 50)) + "".join(circ(r.uniform(200, 1400), r.uniform(790, 880), 8, "#b8523a") for _ in range(18)))


def P_candle_talk():
    return (room("#46342a", "#241a15") + window(1120, 170, 300, 300, "night") + table(740, 640, 640) + candle(740, 616, 1.2) + man(380, 810, 1.9, "#171010", cap=False, beard=True, sit=True)
            + woman(1100, 810, 1.9, "#1c1418", "#2c2028", sit=True, flip=-1) + cup(620, 616) + shelf(120, 260, 260, 1))


def P_kitchen_tale():
    return (room("#4e3b2c", "#2a1e16") + stove(1100, 700, 1.15) + window(120, 190, 240, 240, "night") + table(620, 640, 560) + lamp(600, 616, 1.1)
            + woman(300, 800, 1.7, "#201619", "#6a3a32", sit=True) + man(900, 800, 1.7, "#171010", sit=True, flip=-1) + man(1040, 830, 1.4, "#221814", beard=True, sit=True, flip=-1) + cup(760, 616) + bench(160, 800, 300))


def P_tavern():
    return (room("#6a4c34", "#2c1f17", logs=False) + "".join(rect(x, 0, 12, 680, "#4a3222", e=op(.5)) for x in range(80, 1600, 190)) + window(640, 150, 320, 300, "day")
            + shelf(100, 240, 330, 2) + rect(1190, 200, 300, 230, "#2c1d14") + rect(1210, 218, 260, 190, "#8a7a52") + hills(0, 0, "none", 1)[:0]
            + table(420, 650, 420, cloth="#a8503c") + table(1180, 650, 420, cloth="#d9cfb4") + samovar(1120, 624, .9) + cup(1240, 624) + cup(1300, 624) + cup(480, 624)
            + man(200, 820, 1.8, "#191110", sit=True, beard=True, cap=False) + man(620, 820, 1.8, "#22150f", sit=True, flip=-1) + man(1440, 820, 1.8, "#191110", sit=True, flip=-1, beard=True)
            + man(900, 790, 1.35, "#cfc6ae", cap=False))


def P_town():
    return (sky("summer") + clouds(63) + church(520, 480, .95) + street(600, 64) + land(600, "#9a8668", "#5a4a38") + "".join(ell(x, y, 22, 9, "#7a6650") for x in range(40, 1600, 90) for y in (660, 730, 810, 870))
            + cart(1150, 770, .9, load="sacks") + man(360, 780, 1.1) + woman(480, 800, 1.1, bundle=True) + man(560, 760, .9, beard=True) + streetlamp(180, 740, 1.1, False))


def P_town_rain():
    return (sky("storm") + street(580, 65, .25) + land(580, "#5d5348", "#2c2620") + puddles(66, 640, 18, "#9aa2aa") + streetlamp(1300, 760, 1.2) + cart(900, 790, .95) + man(280, 800, 1.2, sack=True) + rain(67, 520))


def P_rain_night():
    return (sky("night") + clouds(68, 10, (40, 360), "#4a5070", .55) + land(600, "#17161f", "#08080c") + izba(520, 700, 1.7, "#241c22", "#2a2430", lit=True) + bare(1180, 720, 1.5, "#0c0a10")
            + fence(740, 800, 1600, 66, "#0c0a10") + puddles(69, 730, 10, "#3a4466") + ell(560, 790, 130, 15, "#8a6a40", op(.5)) + rain(70, 600, "#aab6d8", .35))


def P_express():
    return (sky("night") + stars(71) + hills(560, 12, "#151a2e", 72) + land(600, "#1b1c2a", "#0a0a10") + poles(640, "#0c0b12", 80, 700, 5) + rails(700) + train(260, 704, 1.15, 3) + man(1520, 880, 1.4, "#050407"))


def P_wet_morning():
    return (sky("grey") + clouds(73, 12, (30, 380), "#5d636d", .45) + hills(540, 12, "#6f6d54", 74) + land(580, "#5e5238", "#33291b") + izba(380, 660, 1.5, "#4a382a", "#6a5a38", smoke=True) + barn(900, 650, 420, 130)
            + bare(1450, 700, 1.3) + puddles(75, 700, 20, "#a9b0b4") + fence(720, 0, 160) + man(800, 790, 1.2, sack=True) + crows(76, 9) + rain(77, 300))


def P_farmyard():
    return (sky("grey") + clouds(78) + barn(-40, 600, 520, 170) + barn(560, 580, 460, 150) + barn(1120, 600, 520, 170) + land(600, "#5c4a30", "#2e2417") + puddles(79, 660, 12, "#8f969a")
            + haystack(1330, 720, 1.2) + cart(520, 780, 1.0, driver=False, with_horse=False) + horse(300, 800, 1.1, "#3a2518", head=75) + man(860, 800, 1.25, beard=True)
            + "".join(g(ell(0, -16, 18, 13, c) + circ(-17, -30, 8, c) + line(-4, -6, -4, 0, GOLD, 3) + line(8, -6, 8, 0, GOLD, 3), x, y) for x, y, c in ((1000, 830, "#ded6c4"), (1060, 856, "#8a4a2a"), (1120, 824, "#ded6c4"))))


def P_photos():
    return (room("#5a4a44", "#2c211d", logs=False) + "".join(line(x, 0, x, 680, "#6e5a50", 8, op(.35)) for x in range(40, 1600, 90)) + frames(540, 120, 80, 8)
            + rect(180, 200, 150, 300, "#2b1b12") + ell(255, 330, 56, 110, "#9aa6ae") + rect(1240, 190, 130, 130, "#2b1b12") + circ(1305, 255, 48, "#e9e2cc") + line(1305, 255, 1305, 222, INK, 5) + line(1305, 255, 1330, 266, INK, 5) + line(1305, 320, 1305, 430, "#5b4326", 4) + circ(1305, 436, 14, GOLD)
            + table(800, 640, 600, cloth="#8c3b32") + samovar(800, 614, 1.1) + lamp(1000, 614, 1.0) + bench(1200, 800, 340))


def P_wanderers():
    return (sky("dawn") + clouds(81) + hills(500, 18, "#8c8a68", 82) + land(540, "#8a7c4e", "#4c4028") + road(545, 1050, "#a2865e", 640, 700) + church(1230, 525, .45)
            + man(540, 790, 1.5, staff=True, sack=True, beard=True) + man(760, 750, 1.2, staff=True, sack=True, cap=False, beard=True) + woman(900, 710, .95, bundle=True) + birch(190, 700, 1.4) + grass(83, 640, 900, "#8f8446", 220) + crows(84, 6))


def P_station():
    return (sky("grey") + clouds(85, 8) + hills(540, 10, "#7c7a62", 86) + station(760, 620, 1.25, False) + land(620, "#6f6252", "#3a322a") + rect(0, 650, W, 36, "#8a7a66") + rails(740)
            + poles(640, x0=1260, x1=1580, n=3) + man(320, 690, 1.0, sack=True) + woman(430, 692, 1.0, bundle=True) + man(1090, 690, 1.0) + bare(90, 640, 1.1))


def P_station_hall():
    return (room("#6d5a44", "#33281e", logs=False) + rect(0, 520, W, 160, "#4e3a2a") + window(180, 120, 220, 330, "rain") + window(1190, 120, 220, 330, "rain")
            + circ(800, 190, 74, "#2b1b12") + circ(800, 190, 60, "#e9e2cc") + line(800, 190, 800, 148, INK, 6) + line(800, 190, 834, 200, INK, 6) + lamp(800, 520, 1.1)
            + table(800, 640, 520, cloth="#d9cfb4") + samovar(720, 614, 1.0) + cup(880, 614) + cup(940, 614) + bench(60, 800, 430) + bench(1110, 800, 430)
            + man(210, 790, 1.4, sit=True, beard=True) + woman(360, 790, 1.35, sit=True) + man(1300, 790, 1.4, sit=True, flip=-1) + man(1030, 790, 1.3, sack=True))


def P_lamp_letter():
    return (room("#3c3038", "#1f181c") + window(1130, 160, 300, 310, "night") + lamp(620, 600, 1.35) + table(780, 630, 700) + paper(840, 590, .75, -4)
            + line(900, 590, 990, 530, "#e9e2cc", 5) + rect(990, 570, 44, 36, "#1c1a22") + man(1180, 800, 2.0, "#141014", cap=False, beard=True, sit=True, flip=-1) + shelf(110, 270, 250, 2))


def P_books():
    return (room("#58432f", "#2a1f17", logs=False) + shelf(90, 190, 470, 4, 87) + shelf(1060, 190, 450, 4, 88) + window(660, 130, 280, 290, "day") + table(800, 650, 520)
            + openbook(720, 606, .55) + "".join(rect(930, 606 - i * 22, 130 - i * 12, 20, c) for i, c in enumerate(("#7a3a2e", "#3f5348", "#8a7340"))) + lamp(580, 626, .75, False)
            + man(460, 820, 1.85, "#1a1210", cap=False, beard=True, sit=True) + man(1130, 820, 1.75, "#221814", cap=False, sit=True, flip=-1))


def P_suburb():
    return (sky("autumn") + clouds(89) + church(1260, 430, .65) + hills(450, 20, "#7e7456", 90) + townhouse(120, 560, 260, 130, "#8d7a68") + izba(560, 620, 1.1) + townhouse(760, 610, 240, 130, "#6f6a62", seed=3)
            + izba(1200, 640, 1.2, "#4a382a") + land(640, "#77664a", "#3c3022") + fence(660, 0, 1600) + road(660, 800, "#8f7454", 700, 700) + bare(380, 680, 1.0) + man(950, 790, 1.1, beard=True, staff=True) + dog(520, 820, 1.1) + crows(91, 8))


def P_suburb_old():
    return (sky("wdusk") + land(560, "#5c5048", "#2a221e") + townhouse(60, 640, 300, 140, "#6a5a52", lit=.4, seed=5) + izba(640, 660, 1.4, "#4a382a", lit=True) + townhouse(920, 650, 300, 150, "#5c5650", lit=.2, seed=7)
            + izba(1420, 680, 1.3) + fence(700, 0, 520) + streetlamp(540, 760, 1.2) + man(380, 810, 1.3, staff=True, beard=True) + bare(1250, 710, 1.1) + puddles(92, 740, 9, "#7c80a0"))


def P_station_halt():
    return (sky("dawn") + hills(520, 8, "#8f8468", 93) + land(560, "#94805a", "#55442e") + station(1180, 640, .75, True) + rails(720) + poles(650, x0=80, x1=760, n=6)
            + man(620, 700, 1.1, sack=True) + wellsweep(300, 640, .8) + grass(94, 760, 900, "#8f8048", 180))


def P_steppe():
    return (sky("summer") + clouds(95, 11, (80, 420), "#fff", .45) + hills(600, 8, "#b0a05e", 96) + land(620, "#b8a05a", "#7a6636") + road(622, 900, "#b79a6e", 760, 460)
            + grass(97, 640, 900, "#d2c08a", 620, (20, 70), 3) + mound(260, 640, .7, "#938448") + man(880, 730, .75, staff=True, sack=True) + crows(98, 3, (1000, 150, 1300, 280)))


def P_kiev():
    return sky("summer") + clouds(99) + sun(1420, 140, 40) + kiev(520) + land(640, "#6a7a46", "#46542f") + river(660) + hills(800, 24, "#5a6a3a", 100) + birch(120, 880, 1.5, "#7a9244") + man(300, 870, 1.2, staff=True, sack=True)


def P_carriage():
    return (room("#6a4a34", "#2c1f17", logs=False) + "".join(rect(x, 0, 14, 680, "#4e3524") for x in range(60, 1600, 150)) + window(250, 150, 340, 300, "dusk") + window(1010, 150, 340, 300, "dusk")
            + poles(450, "#241c1a", 270, 580, 3) + rect(0, 80, W, 34, "#3a271b") + ell(300, 70, 90, 34, "#8a7a56") + rect(1100, 36, 190, 56, "#5a4a3a", 8) + bench(80, 800, 620) + bench(900, 800, 620)
            + man(240, 790, 1.5, sit=True, beard=True) + woman(480, 790, 1.45, kerchief="#7a4a3a", sit=True) + man(1130, 790, 1.5, sit=True, flip=-1) + man(1370, 790, 1.45, sit=True, flip=-1, beard=True) + lamp(800, 400, .8))


def P_city_park():
    return (sky("dusk") + street(480, 101, .5) + land(480, "#54603c", "#2a3020") + "".join(willow(x, 640, s, leaf=c, seed=x) for x, s, c in ((140, 1.3, "#3e5232"), (430, .9, "#4a5c36"), (1190, 1.0, "#4a5c36"), (1460, 1.35, "#3e5232")))
            + road(560, 800, "#a89070", 800, 620) + streetlamp(620, 700, .9) + streetlamp(1000, 700, .9) + bench(320, 800, 300) + man(430, 790, 1.4, sit=True, beard=True) + woman(850, 730, .95) + man(910, 730, .95))


def P_cart_steppe():
    return (sky("hot") + clouds(102, 9) + hills(540, 14, "#b49a60", 103) + land(570, "#b99c58", "#73592f") + rye(104, 610, 760, 220, "#d0ad5c", (0, 620)) + rye(105, 610, 760, 180, "#d0ad5c", (1050, 1600))
            + road(575, 760, "#a8875e", 820, 700) + cart(1020, 800, 1.25) + windmill(1360, 560, .6) + crows(106, 5))


def P_lodging_window():
    return (room("#4a3e44", "#231c20", logs=False) + window(520, 110, 560, 470, "dusk") + townhouse(540, 560, 220, 150, "#2c2434", "#201a28", .5, 9) + townhouse(790, 562, 270, 110, "#332a38", "#201a28", .5, 11)
            + line(800, 110, 800, 580, "#2b1d15", 14) + table(320, 660, 380) + candle(260, 636, .75) + cup(380, 636) + man(1250, 810, 2.0, "#161014", cap=False, beard=True, sit=True, flip=-1) + bed(260, 880, .8))


def P_kazakovo():
    return (sky("summer") + clouds(107) + hills(500, 26, "#8a9462", 108) + church(420, 495, .55) + land(545, "#7f8c4c", "#46502c") + village(600, 109, 7, 150, 1450, .55) + river(660, "#92a8b8")
            + "".join(willow(x, 660, .7, seed=x) for x in (180, 330, 1180, 1330)) + road(755, 700, "#a68c64", 600, 500) + cart(1080, 850, .9) + grass(110, 750, 900, "#8e9a50", 200))


def P_shanty():
    hut = path("M-200 0 L-20 -260 L40 -250 L210 0 Z", "#8a7240") + path("M-40 0 L10 -150 L70 0 Z", "#1b130d") + "".join(line(10, -255, x, -2, "#5f4c28", 4, op(.7)) for x in range(-190, 200, 26))
    return (sky("dusk") + land(560, "#4c5a36", "#232a1a") + "".join(apple(x, y, s, seed=x) for x, y, s in ((130, 640, 1.0), (380, 600, .7), (1120, 590, .7), (1460, 660, 1.1))) + g(hut, 760, 740, 1.15)
            + glow(1080, 790, 240, "#ff9a4a", .6) + path("M1056 800 q24 -90 48 0 q-24 14 -48 0 Z", "#ffb347") + line(1030, 700, 1130, 800, "#241a12", 6) + line(1130, 700, 1030, 800, "#241a12", 6) + ell(1080, 720, 30, 22, "#17100c")
            + man(1240, 840, 1.3, sit=True, flip=-1, beard=True) + man(900, 850, 1.3, sit=True) + dog(540, 830, 1.2) + grass(111, 720, 900, "#6b7a40", 300))


def P_stars_yard():
    return (sky("night") + stars(112, 300, 600) + path("M-60 330 Q500 90 1660 60", "none", "#8a90c8", 90, op(.12)) + land(660, "#16151f", "#08080c") + izba(330, 720, 1.3, "#241c22", "#2a2430") + barn(1050, 720, 480, 150, "#1d1720", "#241e2a")
            + wellsweep(860, 760, 1.2, "#0b0a10") + fence(780, 0, 1600, 60, "#0b0a10") + man(640, 860, 1.4, "#050408", beard=True))


def P_stars_orchard():
    return (sky("night") + stars(113, 280, 620) + moon(1300, 170, 36) + land(620, "#141c20", "#070a0c") + "".join(apple(x, y, s, "#101c1e", False, x) for x, y, s in ((140, 700, 1.5), (440, 660, .9), (700, 640, .7), (1000, 650, .8), (1450, 720, 1.6)))
            + path("M660 790 L790 620 L930 790 Z", "#251e1c") + glow(1020, 790, 130, "#ff9a4a", .4) + circ(1020, 796, 12, "#ffb347") + man(620, 840, 1.3, "#050608", sit=True))


def P_hemp_night():
    return (sky("night") + stars(114, 120, 400) + moon(300, 200, 40) + hills(560, 12, "#141a2c", 115) + village(580, 116, 5, 700, 1480, .4, wall="#17141e", roof="#1d1a26", lit=False) + land(600, "#131c1c", "#070c0c")
            + rye(117, 660, 900, 260, "#23362f", (0, 700)) + rye(118, 660, 900, 200, "#23362f", (900, 1600)) + road(610, 900, "#2c2a34", 800, 300) + man(815, 800, 1.1, "#050408"))


def P_autumn_fields():
    return (sky("autumn") + clouds(119, 10) + hills(500, 22, "#a08c56", 120) + hills(580, 18, "#8a6c3e", 121) + land(630, "#5c4330", "#33241a") + furrows(632, "#2a1c12", .6, 600)
            + birch(1330, 690, 1.5, "#c99b3e") + birch(1440, 720, 1.2, "#b7762f", 13) + crows(122, 24, (200, 120, 1100, 420)) + man(420, 800, 1.1, staff=True))


def P_school():
    return (sky("autumn") + clouds(123) + hills(520, 14, "#8d845a", 124) + land(560, "#7f7048", "#443621") + izba(800, 700, 2.1, "#6a5038", "#8a7448") + rect(890, 560, 90, 140, "#33231a")
            + child(1080, 760, 1.4) + child(1160, 780, 1.3) + woman(1240, 770, .85) + child(560, 790, 1.4) + birch(240, 720, 1.5, "#c99b3e") + fence(740, 0, 200) + road(720, 950, "#957a55", 900, 300) + man(380, 800, 1.2, beard=True))


def P_odnodvorka():
    return (sky("dusk") + hills(540, 14, "#5c5046", 125) + land(580, "#66533a", "#2f2419") + izba(560, 690, 1.8, "#5a4332", "#7a6038", lit=True, smoke=True) + haystack(1180, 700, 1.1) + fence(740, 900, 1600)
            + woman(920, 780, 1.4, "#2a1c20", "#a8503c", bundle=True) + willow(150, 700, 1.1, leaf="#4a5232") + dog(1100, 810, 1.0))


def P_koshel_night():
    return (sky("night") + stars(126) + moon(1250, 190, 38) + land(600, "#171824", "#08080e") + barn(120, 660, 500, 160, "#1c1822", "#252030") + izba(1180, 700, 1.4, "#241c22", "#2a2430", lit=True)
            + fence(750, 0, 1600, 66, "#0b0a10") + man(720, 830, 1.5, "#050408", staff=True) + dog(860, 840, 1.1, "#050408"))


def P_birds():
    r = R(127)
    flock = "".join(g(path("M-16 -5 Q-7 -9 0 0 Q7 -9 16 -5", "none", INK, 4), 300 + i * 24 + r.uniform(-40, 40), 300 - i * 3 + math.sin(i / 7) * 70 + r.uniform(-30, 30), r.uniform(.6, 1.2)) for i in range(46))
    return sky("wdusk") + clouds(128, 8, col="#e9b8a4", o=.3) + flock + hills(620, 14, "#4c4a52", 129) + land(660, "#5a4a34", "#2c2318") + bare(260, 760, 1.6) + bare(380, 740, 1.0, seed=15) + village(690, 130, 4, 900, 1500, .55) + man(720, 830, 1.2, beard=True)


def P_grey_hut():
    return (sky("grey") + clouds(131) + hills(540, 14, "#75705a", 132) + land(580, "#665638", "#37291a") + izba(760, 730, 2.2, "#4c3a2c", "#6d5c3c", chimney=False)
            + poly([(790, 380), (900, 450), (820, 470), (760, 420)], "#251a14") + "".join(line(760 + i * 22, 385 + i * 12, 740 + i * 26, 470, "#3a2a1c", 8) for i in range(5)) + line(520, 600, 470, 735, "#3a2a1c", 14)
            + man(1170, 790, 1.35, beard=True, sit=True, flip=-1) + child(420, 800, 1.5) + child(330, 790, 1.2) + puddles(133, 760, 6, "#98a0a4") + bare(1450, 720, 1.2))


def P_winter_room():
    return (room("#5a4a40", "#2e241f") + window(180, 160, 340, 330, "snow") + stove(1120, 700, 1.15) + icons(780, 260, .8) + table(660, 640, 520) + samovar(600, 614, .95) + cup(740, 614)
            + man(380, 810, 1.8, "#191110", cap=False, beard=True, sit=True) + woman(940, 810, 1.75, "#241a20", "#3a2a34", sit=True, flip=-1))


def P_blank_fields():
    return (sky("winter") + hills(560, 14, "#dfe3ea", 134) + land(600, "#e9ebf0", "#b9c0d0") + windmill(1260, 590, .55) + "".join(line(x, 640 + i * 6, x, 600 + i * 6, "#6a5a4a", 6) for i, x in enumerate((300, 420, 540)))
            + path("M820 900 C760 760 900 700 860 610", "none", "#aab2c6", 26, op(.7)) + crows(135, 4, (400, 200, 900, 330)) + grass(136, 680, 900, "#9a8a6a", 70, (14, 34)) + snow(137, 130, .8))


def P_winter_dawn():
    return (sky("dawn") + sun(1180, 520, 56, "#ffd9a0") + hills(560, 14, "#c3bed4", 138) + land(590, "#e0dce8", "#9aa0bc") + village(660, 139, 6, 150, 1450, .75, snowy=True, smoke=True)
            + bare(60, 780, 1.3) + path("M700 900 C740 780 640 740 700 670", "none", "#a8a8c4", 30, op(.7)) + fence(780, 900, 1600, 54) + woman(640, 800, 1.1, bundle=True))


def P_ivanushka():
    return (room("#43332a", "#231a14") + stove(80, 720, 1.4) + window(1150, 190, 260, 260, "snow") + man(380, 330, 1.35, "#2a1c16", cap=False, beard=True, sit=True)
            + bench(800, 800, 500) + woman(900, 800, 1.7, "#1e161a", "#5a5058", sit=True) + lamp(1240, 660, .9) + table(1240, 682, 260) + bench(120, 880, 300))


def P_frost_road():
    return (sky("winter") + sun(300, 250, 40, "#fff0d0") + hills(540, 18, "#d5dae6", 140) + land(580, "#e8ebf2", "#aeb6ca") + road(590, 900, "#c2c8d8", 700, 640, "#8a92aa")
            + sledge(1030, 780, 1.15, riders=1) + birch(160, 720, 1.5, None) + birch(260, 680, 1.1, None, 13) + fir(1450, 700, 1.2, snowy=True) + village(570, 141, 4, 520, 780, .26, snowy=True) + snow(142, 150, .8))


def P_dusk_snow():
    return (sky("wdusk") + hills(560, 14, "#6a6e98", 143) + land(600, "#a2a8c8", "#565e84") + village(660, 144, 5, 300, 1300, .8, snowy=True, lit=True) + bare(90, 760, 1.5) + bare(1500, 730, 1.2, seed=16)
            + man(760, 820, 1.2, staff=True) + snow(145, 190, .8))


def P_sick_night():
    return (room("#342c3a", "#1c161e") + window(1130, 160, 300, 310, "blizzard") + bed(520, 800, 1.5, who=True) + candle(1000, 640, .9) + table(1000, 662, 240) + woman(1260, 820, 1.7, "#141016", "#2c2434", sit=True, flip=-1) + icons(200, 270, .75))


def P_sickroom_sun():
    return (room("#8a735a", "#453425") + window(900, 130, 460, 400, "sun") + poly([(920, 520), (1350, 520), (1000, 900), (380, 900)], "#ffe9b0", op(.18)) + bed(420, 800, 1.35, who=True)
            + table(1330, 660, 280, cloth="#d9cfb4") + cup(1300, 634, 1.2) + samovar(1390, 634, .65) + icons(220, 270, .75))


def P_winter_carcass():
    return (sky("grey") + clouds(146, 8) + hills(560, 12, "#cfd3de", 147) + land(590, "#e4e7ee", "#a9b1c4") + "".join(bare(x, y, s, seed=x) for x, y, s in ((150, 700, 1.6), (430, 650, 1.0), (720, 630, .8), (1080, 650, 1.1), (1420, 720, 1.8)))
            + fence(780, 0, 1600, 70) + crows(148, 18, (200, 150, 1300, 520)) + "".join(g(ell(0, -14, 20, 13, INK) + circ(-18, -26, 9, INK) + poly([(-26, -28), (-40, -24), (-25, -21)], INK) + line(-4, -6, -6, 4, INK, 3) + line(8, -6, 8, 4, INK, 3), x, y) for x, y in ((600, 840), (690, 862), (900, 830))))


def P_thaw():
    return (sky("summer") + sun(1300, 170, 50) + clouds(149) + hills(540, 16, "#b9b8a0", 150) + land(580, "#8a7a52", "#4c3c26") + "".join(ell(x, y, rx, 20, "#e6e9ee") for x, y, rx in ((220, 640, 190), (1150, 620, 240), (700, 690, 130), (1480, 780, 200), (120, 830, 160)))
            + village(600, 151, 5, 420, 1200, .5) + river(720, "#8fb0c8") + puddles(152, 780, 10, "#a9c4dc") + birch(140, 780, 1.7, None) + birch(300, 740, 1.2, None, 13) + crows(153, 10))


def P_newspaper():
    return (room("#574436", "#2b2019") + window(1130, 160, 300, 310, "snow") + table(720, 640, 760) + samovar(430, 614, 1.15) + paper(760, 590, 1.0, -3) + cup(950, 614, 1.2) + lamp(1050, 614, .9)
            + man(180, 820, 2.0, "#1a1210", cap=False, beard=True, sit=True) + man(1290, 820, 2.0, "#161010", cap=False, beard=True, sit=True, flip=-1))


def P_missal():
    return room("#33262a", "#1a1214", logs=False) + icons(800, 280, 1.2) + table(800, 700, 900, cloth="#5a2a26") + openbook(800, 662, 1.3) + candle(280, 676, 1.1) + candle(1320, 676, 1.1)


def P_entry_dusk():
    return (room("#37303c", "#1c1820") + rect(1120, 140, 260, 540, "#241a16") + line(1250, 140, 1250, 680, "#120d0b", 6) + circ(1160, 430, 12, GOLD) + window(250, 200, 220, 220, "dusk") + stove(540, 700, .85)
            + woman(900, 810, 2.1, "#18121a", "#c9a23c") + man(1380, 810, 2.0, "#120e14", cap=False, flip=-1) + samovar(150, 840, 1.0) + glow(150, 800, 150, "#ff7a3a", .45) + bench(260, 800, 300))


def P_pig_fire():
    return (sky("wdusk") + hills(560, 14, "#585e88", 154) + land(600, "#8d94b8", "#434a70") + barn(80, 660, 400, 150, "#2c2634", snowy=True) + barn(1200, 660, 340, 130, "#2c2634", snowy=True) + glow(820, 720, 440, "#ff9a45", .75)
            + ell(820, 790, 190, 34, "#5a3a24") + "".join(path(f"M{x} 790 q{22 + x % 13} -{h} {52} 0 Z", c) for x, h, c in ((660, 120, "#e8742c"), (720, 210, "#f0902e"), (800, 260, "#ffb347"), (860, 180, "#f0902e"), (920, 110, "#e8742c"), (770, 120, "#ffd27a")))
            + man(1090, 820, 1.5, "#161018", beard=True, flip=-1) + dog(480, 840, 1.3, "#c8a6a0") + dog(590, 862, 1.2, "#c8a6a0") + snow(155, 110, .7))


def P_maiden_eve():
    return (room("#4a3830", "#251b17") + window(150, 190, 220, 230, "blizzard") + window(1230, 190, 220, 230, "blizzard") + table(800, 640, 520, cloth="#d9cfb4") + lamp(800, 614, 1.0)
            + fir(800, 560, .95) + "".join(rect(x, y, 14, 30, "#c0392b") for x, y in ((750, 400), (840, 420), (780, 470), (860, 500), (720, 505), (800, 360)))
            + "".join(woman(x, 800, 1.55, c, k, sit=True, flip=f) for x, c, k, f in ((170, "#6a2f36", "#d9b45a", 1), (360, "#2f4a5c", "#c0504a", 1), (1240, "#4a5a34", "#d8d2c4", -1), (1430, "#6a3a5c", "#d9a441", -1)))
            + woman(520, 830, 1.5, "#1a1418", "#241c24", sit=True))


def P_blessing():
    return (room("#4c382c", "#261b15") + icons(800, 250, 1.1) + window(130, 200, 220, 230, "night") + window(1250, 200, 220, 230, "night") + ell(800, 830, 330, 40, "#7a6232")
            + man(800 - 110, 840, 1.6, "#1c1416", cap=False, sit=True) + woman(910, 840, 1.6, "#9fbfd8", "#ece6da", sit=True, flip=-1) + man(1140, 820, 2.0, "#151011", cap=False, beard=True, flip=-1)
            + rect(1030, 540, 60, 76, GOLD) + rect(1038, 548, 44, 60, "#4a2a1c") + crowd(156, 780, 4, 60, 420, 1.3) + lamp(1480, 660, .8))


def P_blizzard():
    return (sky("blizzard") + hills(560, 20, "#c3c9d8", 157) + land(600, "#d5d9e4", "#97a0b8") + windmill(1340, 580, .7, "#8a8fa4") + bare(160, 700, 1.2, "#6a6c80")
            + sledge(1190, 700, .8, riders=2) + sledge(760, 800, 1.2, pair=True, riders=2) + snow(158, 700, .9, slant=2) + hills(870, 20, "#eef0f5", 159) + snow(160, 90, 1.0))


def P_church():
    crown = lambda x, y: g(path("M-34 0 L-42 -40 L-20 -24 L0 -56 L20 -24 L42 -40 L34 0 Z", GOLD) + line(0, -56, 0, -76, GOLD, 5) + line(-9, -68, 9, -68, GOLD, 5), x, y)
    arch = lambda x: path(f"M{x} 680 L{x} 300 Q{x+150} 80 {x+300} 300 L{x+300} 680", "none", "#2a2430", 26)
    return (room("#4a4250", "#201a22", logs=False) + arch(100) + arch(650) + arch(1200) + icons(800, 360, 1.0) + icons(250, 380, .7) + icons(1350, 380, .7)
            + man(660, 830, 1.8, "#161014", cap=False) + crown(660, 500) + woman(860, 830, 1.8, "#8fb0cc", "#e9e4da") + crown(860, 506) + candle(750, 720, .55) + candle(955, 720, .55)
            + man(1130, 830, 2.0, "#2a1c20", cap=False, beard=True, flip=-1) + rect(1030, 610, 76, 54, "#6a2a22") + crowd(161, 860, 3, 60, 380, 1.4))


PICTURES = {
    "01_durnovka": P_durnovka, "02_mound": P_mound, "03_peddlers": P_peddlers, "04_inn": P_inn, "05_room": P_room, "06_cradle": P_cradle,
    "07_monastery": P_monastery, "08_fair": P_fair, "09_road": P_road, "09_drought": P_drought, "10_cemetery": P_cemetery, "11_dry_village": P_dry_village,
    "12_obozy": P_obozy, "12_thin_rye": P_thin_rye, "13_night_carts": P_night_carts, "13_barns": P_barns, "14_gathering": P_gathering, "14_dance": P_dance,
    "15_manor": P_manor, "16_glow": P_glow, "17_orchard": P_orchard, "18_candle_talk": P_candle_talk, "18_kitchen_tale": P_kitchen_tale, "19_tavern": P_tavern,
    "20_town": P_town, "20_town_rain": P_town_rain, "21_rain_night": P_rain_night, "22_express": P_express, "23_wet_morning": P_wet_morning,
    "24_farmyard": P_farmyard, "25_photos": P_photos, "26_wanderers": P_wanderers, "27_station": P_station, "28_station_hall": P_station_hall,
    "29_lamp_letter": P_lamp_letter, "30_books": P_books, "31_suburb": P_suburb, "31_suburb_old": P_suburb_old, "32_station_halt": P_station_halt,
    "33_steppe": P_steppe, "34_kiev": P_kiev, "35_carriage": P_carriage, "36_city_park": P_city_park, "36_cart_steppe": P_cart_steppe,
    "37_lodging_window": P_lodging_window, "38_kazakovo": P_kazakovo, "39_shanty": P_shanty, "40_stars_yard": P_stars_yard, "40_stars_orchard": P_stars_orchard,
    "41_hemp_night": P_hemp_night, "43_autumn_fields": P_autumn_fields, "44_school": P_school, "45_odnodvorka": P_odnodvorka, "46_koshel_night": P_koshel_night,
    "47_birds": P_birds, "48_grey_hut": P_grey_hut, "49_winter_room": P_winter_room, "50_blank_fields": P_blank_fields, "51_winter_dawn": P_winter_dawn,
    "52_ivanushka": P_ivanushka, "53_frost_road": P_frost_road, "54_dusk_snow": P_dusk_snow, "55_sick_night": P_sick_night, "56_sickroom_sun": P_sickroom_sun,
    "57_winter_carcass": P_winter_carcass, "58_thaw": P_thaw, "59_newspaper": P_newspaper, "60_missal": P_missal, "61_entry_dusk": P_entry_dusk,
    "62_pig_fire": P_pig_fire, "63_maiden_eve": P_maiden_eve, "64_blessing": P_blessing, "65_blizzard": P_blizzard, "66_church": P_church,
}


def cover(title, author, sub):
    """3000x3000: a village under a wide autumn evening sky, the road and the windmill."""
    art = (hills(560, 26, "#4a3b3a", 201) + windmill(1280, 550, 1.0, "#241a1c") + land(590, "#5a4228", "#241a12") + church(330, 580, .5, "#2a2026", "#2a2026")
           + village(640, 202, 7, 200, 1420, .66, wall="#3a2a22", roof="#5a4428") + izba(640, 650, .75, "#3a2a22", "#5a4428", lit=True) + willow(110, 700, 1.1, leaf="#34321f")
           + grass(203, 700, 900, "#7a6232", 260) + road(660, 900, "#8a6a48", 700, 640) + cart(930, 800, .7) + bare(1500, 720, 1.2))
    b = lin(0, 0, 3000, 3000, [(0, "#23223f"), (.35, "#4c3f5e"), (.55, "#a8646a"), (.66, "#e3a266"), (1, "#e3a266")])
    r = R(204)
    b += "".join(ell(r.uniform(0, 3000), r.uniform(900, 1650), r.uniform(200, 520), r.uniform(16, 44), "#f0b98a", op(f"{r.uniform(.12, .3):.2f}")) for _ in range(22))
    b += g(art, 0, 900, 1.875) + rect(0, 2580, 3000, 420, "#241a12")
    fs = 330
    txt = '<g font-family="Lora, Georgia, serif" text-anchor="middle">'
    txt += f'<text x="1500" y="330" font-size="110" letter-spacing="34" fill="#e2b968">{author}</text>'
    txt += f'<text x="1500" y="760" font-size="{fs}" font-weight="700" fill="{CREAM}">{title}</text>'
    txt += rect(1270, 2700, 460, 6, GOLD) + rect(1370, 2730, 260, 3, GOLD) + f'<text x="1500" y="2870" font-size="84" letter-spacing="18" fill="{CREAM}" opacity=".85">{sub}</text></g>'
    return svg(b + txt, 3000, 3000, vignette=False)


if __name__ == "__main__":
    os.makedirs("art", exist_ok=True)
    for name, f in PICTURES.items():
        _ids[0] = 0
        open(f"art/{name}.svg", "w", encoding="utf-8").write(svg(f()))
    _ids[0] = 0
    open("art/cover.svg", "w", encoding="utf-8").write(cover("The Village", "IVAN BUNIN", "A NOVEL · 1910"))
    _ids[0] = 0
    open("art/cover_ru.svg", "w", encoding="utf-8").write(cover("Деревня", "ИВАН БУНИН", "ПОВЕСТЬ · 1910"))
    print(len(PICTURES), "pictures + 2 covers")

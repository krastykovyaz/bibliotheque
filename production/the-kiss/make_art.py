#!/usr/bin/env python3
"""The illustrations of The Kiss: art/*.svg (1600x900) and the two covers (3000x3000). A May evening, a lighted manor house, lilac; then the dusty
road of the artillery brigade and the dark river of August. Flat shapes, soft light. Run in this folder."""
import math, os, random

W, H = 1600, 900
INK, CREAM, GOLD, LILAC, SKIN, UNI, RED = "#120f1c", "#f1e8d6", "#d3a652", "#b79ad6", "#e8bf9c", "#233b3a", "#a8332f"


def R(s): return random.Random(s)
def rect(x, y, w, h, f, rx=0, e=""): return f'<rect x="{x:.0f}" y="{y:.0f}" width="{w:.0f}" height="{h:.0f}" rx="{rx}" fill="{f}" {e}/>'
def circ(x, y, r, f, e=""): return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r:.1f}" fill="{f}" {e}/>'
def ell(x, y, rx, ry, f, e=""): return f'<ellipse cx="{x:.1f}" cy="{y:.1f}" rx="{rx:.1f}" ry="{ry:.1f}" fill="{f}" {e}/>'
def path(d, f="none", s=None, w=0, e=""):
    st = f' stroke="{s}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"' if s else ""
    return f'<path d="{d}" fill="{f}"{st} {e}/>'
def poly(pts, f, e=""): return path("M" + " L".join(f"{x:.0f} {y:.0f}" for x, y in pts) + " Z", f, e=e)
def line(x1, y1, x2, y2, s, w, e=""): return path(f"M{x1:.0f} {y1:.0f} L{x2:.0f} {y2:.0f}", "none", s, w, e)
def g(inner, x=0, y=0, s=1.0, flip=1, e=""): return f'<g transform="translate({x:.0f} {y:.0f}) scale({s*flip:.3f} {s:.3f})" {e}>{inner}</g>'
def op(o): return f'opacity="{o}"'


_ids = [0]
def _id():
    _ids[0] += 1
    return f"k{_ids[0]}"


def vgrad(x, y, w, h, *cols):
    i = _id()
    st = "".join(f'<stop offset="{k / (len(cols) - 1):.2f}" stop-color="{c}"/>' for k, c in enumerate(cols))
    return f'<defs><linearGradient id="{i}" x1="0" y1="0" x2="0" y2="1">{st}</linearGradient></defs>' + rect(x, y, w, h, f"url(#{i})")


def glow(x, y, r, col="#ffcf7a", o=0.8):
    i = _id()
    return (f'<defs><radialGradient id="{i}"><stop offset="0" stop-color="{col}" stop-opacity="{o}"/><stop offset=".45" stop-color="{col}" stop-opacity="{o*.35:.2f}"/>'
            f'<stop offset="1" stop-color="{col}" stop-opacity="0"/></radialGradient></defs>' + circ(x, y, r, f"url(#{i})"))


def svg(body, w=W, h=H, vignette=True):
    v = ""
    if vignette:
        v = (f'<defs><radialGradient id="vig" cx=".5" cy=".48" r=".74"><stop offset=".55" stop-color="#000" stop-opacity="0"/>'
             f'<stop offset="1" stop-color="#0a0614" stop-opacity=".5"/></radialGradient></defs><rect width="{w}" height="{h}" fill="url(#vig)"/>')
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}">{body}{v}</svg>'


# ---------------------------------------------------------------- nature
def stars(seed, n=120, h=380, w=W):
    r = R(seed)
    return "".join(circ(r.uniform(0, w), r.uniform(0, h), r.uniform(.8, 2.6), "#fff8e0", op(f"{r.uniform(.25, .95):.2f}")) for _ in range(n))


def hill(y, col, seed, amp=40, h=H):
    r = R(seed)
    xs = list(range(-100, 2100, 320))
    ys = [y + r.uniform(-amp, amp) for _ in xs]
    d = f"M{xs[0]} {h} L{xs[0]} {ys[0]:.0f} "
    d += " ".join(f"C{xs[i]+120} {ys[i]-18:.0f} {xs[i+1]-120} {ys[i+1]-18:.0f} {xs[i+1]} {ys[i+1]:.0f}" for i in range(len(xs) - 1))
    return path(d + f" L{xs[-1]} {h} Z", col)


def foliage(x, y, rx, ry, col, seed, n=60):
    r = R(seed)
    out = ell(x, y, rx * .8, ry * .8, col)
    for _ in range(n):
        a, d = r.uniform(0, math.tau), r.uniform(.55, 1)
        out += circ(x + math.cos(a) * rx * d, y + math.sin(a) * ry * d, r.uniform(.12, .24) * min(rx, ry), col)
    return out


def poplar(x, y, h, col, seed):
    return line(x, y, x, y - h * .3, "#1a1418", 12) + foliage(x, y - h * .58, h * .13, h * .44, col, seed, 70)


def lilac(x, y, s=1.0, seed=3, n=16, leaf="#2f4a3a"):
    r = R(seed)
    out = foliage(0, 0, 150, 100, leaf, seed, 50)
    for _ in range(n):
        a, b = r.uniform(-135, 135), r.uniform(-100, 50)
        col = r.choice(["#b79ad6", "#9d7cc4", "#d0b8ea", "#e9dcf5"])
        for _ in range(34):
            t = r.random()
            out += circ(a + r.uniform(-24, 24) * (1 - t * .7), b - 40 + t * 80 - 20, r.uniform(4, 7), col)
    return g(out, x, y, s)


def roses(x, y, s=1.0, seed=7, n=14):
    r = R(seed)
    out = foliage(0, 0, 130, 60, "#27402f", seed, 40)
    for _ in range(n):
        a, b = r.uniform(-115, 115), r.uniform(-52, 40)
        col = r.choice(["#d8607a", "#e98a9a", "#b83e58"])
        out += circ(a, b, 15, col) + path(f"M{a-8:.0f} {b:.0f} q8 -12 16 0 q-6 9 -10 2", "none", "#fbd5d8", 2.5)
    return g(out, x, y, s)


def birch(x, y, h, seed, leaf="#6f9a4a", w=26, leaves=True):
    r = R(seed)
    out = line(x, y, x + r.uniform(-14, 14), y - h, "#e9e6da", w)
    out += "".join(line(x - w * .45, y - k, x - w * .45 + r.uniform(8, w * .8), y - k, "#33302e", 4) for k in range(20, int(h), 34))
    if leaves:
        out += "".join(foliage(x + r.uniform(-60, 60), y - h + r.uniform(-30, h * .3), 52, 38, leaf, seed + k, 22) for k in range(5))
    return out


def willow(x, y, s=1.0, col="#17302e", seed=5):
    r = R(seed)
    out = line(0, 0, 18, -170, "#171116", 28) + foliage(20, -210, 120, 70, col, seed, 40)
    for _ in range(90):
        a = r.uniform(-110, 150)
        b = r.uniform(-230, -180) + abs(a - 20) * .25
        out += path(f"M{a:.0f} {b:.0f} q{r.uniform(6, 30):.0f} {r.uniform(40, 90):.0f} {r.uniform(-6, 26):.0f} {r.uniform(110, 200):.0f}", "none", col, r.uniform(3, 7))
    return g(out, x, y, s)


def water(y, h, c1, c2, seed, glint="#cfd8ff", n=70):
    r = R(seed)
    out = vgrad(0, y, W, h, c1, c2)
    for _ in range(n):
        a, b = r.uniform(0, 1550), r.uniform(y + 12, y + h - 8)
        out += line(a, b, a + r.uniform(30, 130), b, glint, r.uniform(1.5, 3.5), op(f"{r.uniform(.1, .4):.2f}"))
    return out


def moon_path(x, y, col, h, seed=8, w=90):
    r = R(seed)
    return "".join(rect(x - (ww := r.uniform(.3, 1) * w * (1 + k / 12)) / 2 + r.uniform(-18, 18), y + k * h / 18, ww, r.uniform(4, 10), col, 4, op(f"{max(.15, .9 - k / 22):.2f}")) for k in range(18))


# ---------------------------------------------------------------- buildings
def church(x, y, s=1.0, wall="#d9b45e", roof="#3d6a63"):
    b = rect(-120, -180, 240, 180, wall) + poly([(-136, -180), (0, -250), (136, -180)], roof)
    b += path("M-56 -222 C-92 -280 -40 -320 0 -352 C40 -320 92 -280 56 -222 Z", roof) + line(0, -352, 0, -402, GOLD, 6) + line(-16, -386, 16, -386, GOLD, 5)
    b += rect(130, -300, 86, 300, wall) + poly([(122, -300), (173, -440), (224, -300)], roof) + line(173, -440, 173, -480, GOLD, 5) + line(160, -466, 186, -466, GOLD, 4)
    b += "".join(path(f"M{a} -60 L{a} -120 Q{a+17} -145 {a+34} -120 L{a+34} -60 Z", "#3a2a30") for a in (-95, -17, 61)) + rect(156, -270, 34, 54, "#3a2a30", 16)
    return g(b, x, y, s)


def fence(y, x0, x1, col="#d8cbb8", h=70, step=52):
    return rect(x0, y - h, x1 - x0, 10, col) + rect(x0, y - 18, x1 - x0, 10, col) + "".join(rect(a, y - h - 8, 14, h + 8, col, 4) for a in range(x0, x1, step))


def barn(x, y, w, h):
    b = rect(x, y - h, w, h, "#8d8478") + poly([(x - 18, y - h), (x + w * .12, y - h - 70), (x + w * .88, y - h - 70), (x + w + 18, y - h)], "#8f3d31")
    b += "".join(rect(a, y - h + 34, 22, 36, "#2b2329", 4) for a in range(int(x) + 36, int(x + w) - 30, 74))
    return b + rect(x + w / 2 - 30, y - 78, 60, 78, "#3b2a26", 28)


def manor(x, y, s=1.0, lit=True, wall="#cbbfa8", blinds=False):
    b = rect(-300, -230, 600, 230, wall) + poly([(-322, -230), (-250, -306), (250, -306), (322, -230)], "#4a4450")
    b += poly([(-110, -250), (0, -332), (110, -250)], "#e6dcc6") + "".join(rect(a, -250, 18, 250, "#eee6d2") for a in (-100, -42, 24, 82))
    for k, a in enumerate((-270, -204, -138, 114, 180, 246)):
        for j, b_ in enumerate((-200, -98)):
            f = "#d9d3c2" if blinds else ("#ffd37a" if lit else "#39313c")
            if lit and not blinds:
                b += glow(a + 20, b_ + 30, 60, "#ffcf6a", .5)
            b += rect(a, b_, 40, 60, f, 4) + line(a + 20, b_, a + 20, b_ + 60, "#6a5040", 4) + line(a, b_ + 22, a + 40, b_ + 22, "#6a5040", 4)
            if blinds:
                b += "".join(line(a, b_ + t, a + 40, b_ + t, "#9a927e", 3) for t in range(8, 60, 9))
    b += rect(-24, -92, 48, 92, "#ffdf9a" if lit else "#4a3a3a", 18)
    return g(b, x, y, s)


# ---------------------------------------------------------------- people
def head(hair="#4a3526", glasses=False, whisk=False, mo=True, beard=None, bald=False, skin=SKIN):
    """Head centred on (0,0), radius about 30, looking at the viewer."""
    out = ell(0, 0, 27, 32, skin) + ("" if bald else path("M-29 -4 C-34 -42 34 -42 29 -4 C20 -24 -6 -24 -29 -4 Z", hair))
    if whisk:   # whiskers like a lynx's
        for k in (-1, 1):
            out += path(f"M{26*k} 0 C{33*k} 8 {33*k} 16 {41*k} 20 L{31*k} 21 L{35*k} 30 L{23*k} 27 C{17*k} 22 {19*k} 10 {26*k} 0 Z", hair)
    out += circ(-10, -2, 2.8, INK) + circ(10, -2, 2.8, INK) + path("M0 0 L-3 11 L3 12", "none", "#b98a6c", 2.5)
    if mo:
        out += path("M-15 19 Q-6 12 0 17 Q6 12 15 19 Q6 20 0 20 Q-6 20 -15 19 Z", hair)
    else:
        out += path("M-8 20 Q0 24 8 20", "none", "#9a5a4a", 2.5)
    if beard:
        out += path("M-25 10 C-26 44 -8 58 0 60 C8 58 26 44 25 10 C14 26 -14 26 -25 10 Z", beard) + path("M-8 24 Q0 29 8 24", "none", "#7a3a2a", 3)
    if glasses:
        out += "".join(circ(a, -2, 9.5, "#dfeaf2", 'opacity=".28"') + circ(a, -2, 9.5, "none", 'stroke="#2a2430" stroke-width="2.6"') for a in (-11, 11)) + line(-2, -3, 2, -3, "#2a2430", 2.6)
    return out


def officer(x, y, s=1.0, coat=UNI, flip=1, stoop=0, arm="down", legs="stand", cap=False, epaul=GOLD, **face):
    """(x, y) is the floor between the feet; about 300 high at s=1. stoop bends the head forward."""
    b = ""
    if legs == "stand":
        b += path("M-34 -120 L-30 -6 L-8 -6 L-4 -110 L4 -110 L8 -6 L30 -6 L34 -120 Z", "#16202a") + ell(-23, -6, 18, 8, "#0c0a10") + ell(23, -6, 18, 8, "#0c0a10")
    elif legs == "walk":
        b += path("M-30 -120 L-52 -8 L-30 -6 L-2 -100 L34 -10 L56 -14 L30 -120 Z", "#16202a") + ell(-44, -7, 20, 8, "#0c0a10") + ell(48, -11, 20, 8, "#0c0a10")
    b += path("M-46 -226 C-30 -244 30 -244 46 -226 L40 -150 L48 -96 L-48 -96 L-40 -150 Z", coat)
    b += rect(-42, -152, 84, 11, "#d8d0c0" if epaul == GOLD else "#4a3526", 3) + rect(-14, -238, 28, 14, "#101418", 5) + line(-12, -228, 12, -228, RED, 4)
    b += "".join(circ(0, a, 4, GOLD) for a in (-214, -192, -170, -130, -112)) + (rect(-52, -228, 24, 10, epaul, 4) + rect(28, -228, 24, 10, epaul, 4) if epaul else "")
    arms = {"down": ("M-40 -220 C-60 -190 -62 -150 -56 -118", "M40 -220 C60 -190 62 -150 56 -118", (-56, -112), (56, -112)),
            "back": ("M-40 -220 C-64 -184 -48 -150 -18 -134", "M40 -220 C64 -184 48 -150 18 -134", None, None),
            "reach": ("M-40 -220 C-60 -190 -62 -150 -56 -118", "M40 -220 L82 -176 L126 -190", (-56, -112), (130, -191)),
            "salute": ("M-40 -220 C-60 -190 -62 -150 -56 -118", "M40 -220 L84 -214 L36 -262", (-56, -112), (32, -266)),
            "glasses": ("M-40 -220 C-60 -190 -62 -150 -56 -118", "M40 -220 L70 -188 L30 -258", (-56, -112), (27, -262)),
            "up": ("M-40 -220 L-84 -240 L-96 -300", "M40 -220 L84 -240 L96 -300", (-97, -306), (97, -306))}[arm]
    b += path(arms[0], "none", coat, 22) + path(arms[1], "none", coat, 22) + "".join(circ(*p, 10, SKIN) for p in arms[2:] if p)
    h = head(**face)
    if cap:
        h += path("M-30 -22 C-34 -52 34 -52 30 -22 Z", coat) + rect(-31, -27, 62, 10, RED, 3) + path("M-28 -18 Q0 -8 28 -18 L26 -15 Q0 -2 -26 -15 Z", "#0c0a10")
    b += g(h, stoop, -266 + abs(stoop) * .5, 1.0)
    return g(b, x, y, s, flip)


def lady(x, y, s=1.0, dress=LILAC, hair="#3a2420", flip=1, arm="down", trim="#ffffff", face=True):
    b = path("M-30 -204 C-12 -218 12 -218 30 -204 L18 -148 C46 -110 62 -50 84 0 L-84 0 C-62 -50 -46 -110 -18 -148 Z", dress)
    b += path("M-18 -148 Q0 -138 18 -148", "none", trim, 5, op(.7)) + path("M-62 -30 Q0 -8 62 -30", "none", trim, 4, op(.45))
    b += path("M-12 -224 L12 -224 L10 -206 Q0 -196 -10 -206 Z", SKIN)
    a = {"down": "M24 -200 C48 -174 46 -140 34 -116", "out": "M24 -200 L66 -178 L102 -206", "cup": "M24 -200 L54 -166 L20 -186"}[arm]
    b += path("M-24 -200 C-48 -174 -46 -140 -34 -116", "none", SKIN, 11) + path(a, "none", SKIN, 11) + circ(-26, -200, 15, dress) + circ(26, -200, 15, dress)
    h = circ(0, -280, 20, hair) + ell(0, -248, 31, 34, hair) + ell(0, -243, 23, 29, SKIN)
    h += path("M-26 -248 C-22 -284 22 -284 26 -248 C10 -268 -6 -262 -26 -248 Z", hair)
    if face:
        h += circ(-9, -244, 2.6, INK) + circ(9, -244, 2.6, INK) + path("M-6 -229 Q0 -226 6 -229", "none", "#b0485a", 3)
    return g(b + h, x, y, s, flip)


def gent(x, y, s=1.0, coat="#2a2430", flip=1, arm="down", **face):
    """A civilian in a black coat with a white shirt front."""
    face.setdefault("hair", "#d8d4cc")
    b = officer(0, 0, 1.0, coat=coat, arm=arm, epaul=None, **face)
    b += poly([(-18, -230), (0, -150), (18, -230)], CREAM) + poly([(-12, -224), (0, -218), (12, -224), (0, -212)], INK) + rect(-42, -153, 84, 13, coat)
    return g(b, x, y, s, flip)


def sil(x, y, s=1.0, col=INK, flip=1, legs="walk", cap=True):
    """An officer as a dark shape."""
    b = path("M-40 -226 C-24 -240 24 -240 40 -226 L36 -150 L46 -96 L-46 -96 L-36 -150 Z", col) + circ(0, -262, 27, col)
    b += path("M-28 -100 L-48 -2 L-28 0 L0 -90 L30 -2 L50 -6 L28 -100 Z" if legs == "walk" else "M-28 -100 L-24 0 L-6 0 L0 -90 L6 0 L24 0 L28 -100 Z", col)
    b += path("M-36 -220 C-54 -190 -56 -150 -50 -118", "none", col, 20) + path("M36 -220 C54 -190 56 -150 50 -118", "none", col, 20)
    if cap:
        b += path("M-30 -276 C-32 -300 32 -300 30 -276 Z", col) + path("M12 -276 L42 -270 L28 -280 Z", col)
    return g(b, x, y, s, flip)


# ---------------------------------------------------------------- horses, guns
def horse(x, y, s=1.0, col="#c9a15c", mane="#3a2518", flip=1, dance=False, tail=1.0):
    """Facing left; (x, y) is the ground under the body."""
    def leg(a, lift=0):
        if lift:
            return path(f"M{a} -150 L{a-34} -92 L{a-14} -48", "none", col, 20) + ell(a - 12, -40, 13, 11, mane)
        return path(f"M{a} -150 L{a+4} -76 L{a} -12", "none", col, 20) + ell(a - 2, -8, 15, 10, mane)
    b = leg(-52, dance) + leg(-84) + leg(70) + leg(100, dance)
    b += ell(10, -162, 118, 56, col)
    b += path("M-62 -196 C-104 -238 -112 -286 -134 -300 L-166 -288 L-212 -240 C-216 -222 -200 -214 -186 -222 L-150 -248 C-134 -212 -118 -160 -80 -132 Z", col)
    b += path("M-136 -298 L-134 -330 L-118 -300 Z", col) + path("M-132 -300 C-92 -286 -84 -236 -50 -208", "none", mane, 18) + circ(-160, -266, 5, INK)
    b += path(f"M120 -190 C{150+20*tail} -196 {150+40*tail} -150 {138+40*tail} {-96}", "none", mane, 30 * min(1, tail + .2))
    return g(b, x, y, s, flip)


def wheel(x, y, r, col="#2a1c18", rim="#6b4a30"):
    return (circ(x, y, r, "none", f'stroke="{col}" stroke-width="{r*.17:.0f}"') + "".join(line(x, y, x + math.cos(a) * r * .94, y + math.sin(a) * r * .94, rim, r * .09)
            for a in [k * math.tau / 12 for k in range(12)]) + circ(x, y, r * .17, col))


def cannon(x, y, s=1.0, col="#26332e"):
    """A field gun at rest, muzzle to the left."""
    b = path("M0 -66 L150 -4", "none", "#31412f", 20) + path("M-120 -118 L50 -92 L46 -62 L-122 -96 Z", col) + ell(-122, -107, 9, 15, "#0c0a10") + wheel(0, -66, 66)
    return g(b, x, y, s)


# ---------------------------------------------------------------- interiors
def room(wall1, wall2, floor="#6b4128", fy=660, boards=True):
    out = vgrad(0, 0, W, fy, wall1, wall2) + vgrad(0, fy, W, H - fy, floor, "#24140e")
    if boards:
        out += "".join(line(x, fy, 800 + (x - 800) * 1.9, H, "#000", 3, op(.25)) for x in range(-100, 1800, 120))
    return out + rect(0, fy - 14, W, 14, "#3a2420")


def window(x, y, w, h, sky=("#27386a", "#7a6a9a"), view="", curtain="#7a2f3c", open_=True):
    out = vgrad(x, y, w, h, *sky) + view + line(x + w / 2, y, x + w / 2, y + h, "#e9dfc8", 0 if open_ else 12)
    if open_:
        out += poly([(x, y), (x - w * .16, y + 22), (x - w * .16, y + h + 20), (x, y + h)], "#e9dfc8", op(.85)) + poly([(x + w, y), (x + w + w * .16, y + 22), (x + w + w * .16, y + h + 20), (x + w, y + h)], "#e9dfc8", op(.85))
    else:
        out += line(x, y + h * .36, x + w, y + h * .36, "#e9dfc8", 10)
    out += rect(x - 6, y - 6, w + 12, h + 12, "none", 0, 'stroke="#e9dfc8" stroke-width="14"')
    if curtain:
        out += path(f"M{x-70} {y-40} L{x+40} {y-40} C{x+20} {y+h*.4} {x-30} {y+h*.6} {x-30} {y+h+50} L{x-70} {y+h+50} Z", curtain)
        out += path(f"M{x+w+70} {y-40} L{x+w-40} {y-40} C{x+w-20} {y+h*.4} {x+w+30} {y+h*.6} {x+w+30} {y+h+50} L{x+w+70} {y+h+50} Z", curtain)
    return out


def chandelier(x, y, s=1.0):
    b = line(0, -220, 0, 0, GOLD, 5) + path("M-110 0 Q0 66 110 0", "none", GOLD, 9) + "".join(rect(a - 5, -40 + abs(a) * -.1 + 30, 10, 34, CREAM) + ell(a, -20 + abs(a) * -.1, 7, 13, "#ffd36a") for a in (-110, -55, 0, 55, 110))
    b += "".join(path(f"M{a} {42 - a*a/330:.0f} l5 14 l-5 9 l-5 -9 Z", "#dfeaf6") for a in range(-80, 90, 32))
    return glow(x, y, 330 * s, "#ffdf9a", .55) + g(b, x, y, s)


def candle(x, y, s=1.0, r=420):
    return (glow(x, y - 80 * s, r * s, "#ffbf62", .6) + g(rect(-24, -12, 48, 12, "#8a6a30", 4) + rect(-7, -64, 14, 54, CREAM, 3)
            + path("M0 -66 Q-13 -82 0 -108 Q13 -82 0 -66 Z", "#ffd36a"), x, y, s))


def table(x, y, w, h=130, cloth=CREAM):
    return rect(x, y, w, 26, cloth, 8) + path(f"M{x+6} {y+22} L{x-14} {y+h} " + " ".join(f"Q{x + (k+.5)*(w/8):.0f} {y+h-24} {x + (k+1)*(w/8):.0f} {y+h}" for k in range(8)) + f" L{x+w-6} {y+22} Z", cloth) + rect(x, y + 24, w, 5, "#000", 0, op(.08))


def glass(x, y, s=1.0, tea=True):
    b = path("M-14 -40 L-11 0 L11 0 L14 -40 Z", "#e8f2f8", e=op(.65))
    if tea:
        b += path("M-13 -30 L-11 -3 L11 -3 L13 -30 Z", "#b4582a") + path("M-2 -48 q-12 -18 2 -34 q12 -16 -2 -34", "none", "#fff", 3, op(.4))
    return g(b + rect(-17, -18, 34, 18, GOLD, 3, op(.85)), x, y, s)


def decanter(x, y, s=1.0):
    return g(path("M-26 0 C-36 -40 -12 -48 -8 -62 L-8 -88 L8 -88 L8 -62 C12 -48 36 -40 26 0 Z", "#dce8f0", e=op(.6)) + path("M-26 -4 C-30 -28 -20 -34 -18 -36 L18 -36 C20 -34 30 -28 26 -4 Z", "#b86a24") + circ(0, -96, 10, "#dce8f0"), x, y, s)


# ---------------------------------------------------------------- the pictures
def p01():
    b = vgrad(0, 0, W, 640, "#3d4f86", "#c98a86", "#f6c27a") + glow(300, 560, 420, "#ffd08a", .7)
    b += hill(600, "#59506a", 11, 30) + church(1130, 660, 1.02) + fence(676, 860, 1600) + poplar(860, 668, 330, "#34483a", 4) + poplar(1480, 660, 380, "#2c4034", 5)
    b += vgrad(0, 650, W, 250, "#8a6a4e", "#4a3428")
    b += cannon(210, 760, 1.15) + cannon(40, 846, 1.35)
    b += officer(470, 790, .82, cap=True, mo=True) + officer(560, 806, .86, cap=True, flip=-1, arm="reach", hair="#7a5430")
    b += horse(960, 872, 1.12, "#c9a15c", flip=1, dance=True, tail=.25)
    rider = path("M-30 -330 C-16 -344 20 -344 34 -330 L38 -236 L-30 -236 Z", "#5a4a3a") + path("M0 -240 L-46 -190 L-40 -136", "none", "#2e2620", 24)
    rider += path("M-20 -318 L-80 -300 L-128 -262", "none", "#5a4a3a", 17) + path("M24 -318 L66 -352 L58 -410", "none", "#5a4a3a", 17)
    rider += g(head(hair="#3a2a1c"), 2, -372, .9) + g(ell(0, 0, 46, 11, "#2e2620") + path("M-24 0 C-24 -40 24 -40 24 0 Z", "#2e2620"), 62, -428, 1.0)
    b += g(rider, 980, 872, 1.12)
    b += officer(1330, 862, 1.12, flip=-1, cap=True) + officer(1450, 880, 1.18, flip=-1, cap=True, arm="back", whisk=True, glasses=True, hair="#6b4a2e")
    return b


def p02():
    b = vgrad(0, 0, W, 600, "#1f2a58", "#5a5086", "#c88a7a") + stars(2, 60, 220) + hill(520, "#2e2e4a", 21, 30)
    b += manor(800, 560, .78)
    b += poplar(520, 600, 330, "#1f3430", 6) + poplar(1090, 600, 360, "#1f3430", 7)
    b += vgrad(0, 560, W, 340, "#4a4a42", "#262420")
    b += poly([(740, 560), (860, 560), (1220, 900), (380, 900)], "#9a8468")
    b += barn(-60, 680, 440, 190) + barn(300, 620, 220, 110) + barn(1230, 680, 440, 190) + barn(1090, 620, 220, 110)
    for x, y, s, k in ((690, 740, .55, 1), (790, 726, .5, 2), (870, 752, .6, 3), (610, 806, .82, 4), (760, 830, .9, 5), (940, 820, .86, 6), (520, 890, 1.15, 7), (1070, 894, 1.18, 8)):
        b += sil(x, y, s, "#15121f", 1 if k % 2 else -1)
    return b


def p03():
    b = room("#6a3a3c", "#8a5448", "#4a2a1c", 690, False)
    b += "".join(rect(x, 0, 26, 676, "#7a4440", 0, op(.5)) for x in range(40, 1600, 120))
    for i in range(9):
        x, y = 520 + i * 72, 830 - i * 52
        b += rect(x, y, 1600 - x, 52, "#b9a184" if i % 2 else "#ac9478") + rect(x, y, 1600 - x, 10, "#d8c6a6")
        b += poly([(x + 120, y), (x + 330, y), (x + 270, y + 52), (x + 60, y + 52)], "#8a2c34")
    b += path("M560 690 L1160 258 L1600 258", "none", "#2e1a12", 18) + "".join(line(590 + i * 72, 668 - i * 52, 590 + i * 72, 780 - i * 52, "#2e1a12", 9) for i in range(9))
    b += rect(1190, 70, 300, 200, "#ffdf9a", 130) + rect(1210, 100, 260, 170, "#fff0c4", 120) + chandelier(380, 210, .9)
    b += lady(1340, 366, .66, "#2b2440", "#181014", -1) + gent(1220, 400, .64)
    b += gent(560, 872, 1.32, arm="reach", beard="#d8d4cc") + officer(790, 876, 1.3, flip=-1, arm="reach", hair="#7a5430", mo=False)
    b += officer(190, 890, 1.28) + officer(1010, 892, 1.2, whisk=True, glasses=True, hair="#6b4a2e", stoop=8, arm="back")
    b += rect(40, 480, 20, 300, GOLD) + candle(50, 484, .9, 200)
    return b


def p04():
    b = room("#58493a", "#80674a", "#4a2a1c", 640, False)
    b += rect(1130, 90, 330, 520, "#5f86b8", 150) + rect(1190, 360, 90, 200, "#2f5488", 30) + rect(1310, 420, 120, 140, "#3a649c", 20) + rect(1115, 90, 16, 540, CREAM) + rect(1459, 90, 16, 540, CREAM)
    b += chandelier(700, 170, 1.0)
    b += "".join(sil(x, y, s, "#3a2a2c", 1, "stand", False) for x, y, s in ((140, 560, .92), (250, 540, .88), (1040, 540, .9)))
    b += gent(360, 600, 1.1, arm="reach", hair="#b8582a", whisk=True, mo=False)
    b += "".join(circ(300 + k * 70, 220 + (k % 3) * 40, 60 + (k % 2) * 26, "#e9e2d4", op(.07)) for k in range(12))
    b += officer(150, 800, 1.0, hair="#2a1a14") + lady(430, 790, 1.12, LILAC, "#5a3420", arm="out") + officer(640, 800, 1.0, hair="#a8743c")
    b += lady(860, 790, 1.08, "#5a4a5a", "#c8c4bc") + officer(1060, 800, 1.0, flip=-1, hair="#3a2418") + gent(1260, 796, 1.02, beard="#d8d4cc") + officer(1470, 800, 1.0, whisk=True, glasses=True, hair="#6b4a2e", stoop=-10)
    b += table(40, 640, 1520, 220)
    b += "".join(glass(x, 642, 1.1) for x in (180, 380, 570, 790, 960, 1170, 1380)) + decanter(290, 642, 1.1) + decanter(1060, 642, 1.1)
    b += "".join(ell(x, 640, 56, 12, "#c8d4dc") + "".join(rect(x - 36 + k * 24, 622, 22, 16, "#d9a454", 4) for k in range(3)) for x in (480, 870, 1270))
    # the samovar
    b += g(path("M-52 -20 C-84 -90 -70 -150 -36 -160 L36 -160 C70 -150 84 -90 52 -20 Z", GOLD) + rect(-30, -190, 60, 30, "#b8862e", 6) + rect(-18, -224, 36, 34, GOLD, 10) + rect(-60, -20, 120, 22, "#b8862e", 6) + path("M-66 -130 q-34 20 0 52 M66 -130 q34 20 0 52", "none", "#8a6420", 10) + path("M-6 -66 L-6 -40 M-20 -66 L8 -66", "none", "#8a6420", 9), 690, 642, 1.05)
    return b


def p05():
    b = vgrad(0, 0, W, H, "#4a3a34", "#7a5c3e")
    r = R(51)
    for _ in range(46):
        b += circ(r.uniform(0, W), r.uniform(0, 640), r.uniform(26, 90), r.choice(["#ffd78a", "#c79ad0", "#e9b0a0", "#9ab8d8", "#fff0c8"]), op(f"{r.uniform(.07, .26):.2f}"))
    # faces and dresses blurred into one
    b += g(lady(0, 0, 1.0, LILAC, "#5a3420"), 250, 850, 1.7, e=op(.4)) + g(gent(0, 0, 1.0, beard="#d8d4cc"), 1350, 860, 1.6, e=op(.35)) + g(lady(0, 0, 1.0, "#c8a0a0", "#caa060"), 1120, 800, 1.35, e=op(.3))
    m = path("M-230 400 C-230 120 -160 40 -70 14 L70 14 C170 40 240 120 240 400 Z", UNI) + rect(-56, -30, 112, 66, "#101418", 20) + line(-46, 12, 46, 12, RED, 12)
    m += rect(-236, 70, 120, 38, GOLD, 16) + rect(120, 70, 120, 38, GOLD, 16) + "".join(circ(0, k, 15, GOLD) for k in (90, 170, 250, 330))
    m += g(head(hair="#7a5230", glasses=True, whisk=True), 6, -150, 4.4)
    b += g(m, 760, 560, 1.05)
    b += table(-40, 800, 420, 140) + glass(150, 804, 2.6) + decanter(310, 806, 1.9) + table(1240, 810, 420, 140) + glass(1400, 814, 2.4)
    return b


def p06():
    b = room("#8a6a5a", "#c49a72", "#a8682e", 610)
    b += window(200, 110, 250, 440, ("#2a3a6e", "#8a74a8"), lilac(300, 520, .9, 61)) + window(1150, 110, 250, 440, ("#2a3a6e", "#8a74a8"), roses(1280, 510, 1.0, 62) + poplar(1200, 550, 380, "#26403a", 9))
    b += chandelier(800, 170, 1.15)
    b += g(rect(-110, -150, 220, 90, INK, 14) + path("M-110 -150 L60 -150 L-60 -230 Z", INK) + line(-80, -60, -90, 0, INK, 16) + line(80, -60, 90, 0, INK, 16) + rect(-100, -78, 200, 14, CREAM), 800, 640, 1.0)
    # the waltz
    b += officer(560, 780, 1.1, arm="reach", hair="#c8a468", mo=False) + lady(680, 786, 1.1, LILAC, "#4a2a1e", -1, "out")
    b += lady(1010, 740, .92, "#e8e0d4", "#8a5a30", 1, "out") + gent(920, 736, .92, hair="#b8582a", arm="reach", whisk=True, mo=False)
    b += lady(1290, 850, 1.28, "#1c1826", "#e2c078") + officer(1440, 862, 1.28, flip=-1, hair="#5a3a22", mo=False, stoop=-14, arm="reach")
    # Ryabovich by the door
    b += rect(0, 40, 130, 860, "#4a2c22") + rect(14, 70, 92, 380, "#5c382a", 8) + rect(130, 40, 24, 860, "#d8c6a6")
    b += officer(250, 880, 1.34, whisk=True, glasses=True, hair="#6b4a2e", stoop=10, arm="back")
    return b


def p07():
    b = room("#1f3a30", "#2e5040", "#3a2418", 650)
    b += window(1180, 150, 240, 300, ("#16224a", "#3a4a76"), stars(71, 20, 400) , "#4a2028", False)
    b += rect(150, 140, 150, 430, "#3a2418", 8) + "".join(line(175 + k * 26, 170, 175 + k * 26, 540, "#d0a060", 8) for k in range(5))
    b += glow(750, 220, 520, "#fff0b8", .5) + line(750, 0, 750, 130, INK, 5) + path("M640 200 C650 120 850 120 860 200 Z", "#2e6a4a") + ell(750, 200, 110, 16, "#fff3c0")
    b += officer(950, 700, 1.15, flip=-1, arm="reach", hair="#2a1a14") + officer(460, 690, 1.08, hair="#a8743c")
    b += rect(380, 560, 780, 40, "#5a2c1c", 10) + poly([(400, 570), (1140, 570), (1160, 600), (380, 600)], "#23774e")
    b += rect(380, 598, 780, 56, "#4a2418") + "".join(rect(x, 650, 44, 190, "#3a1c12", 12) for x in (420, 745, 1080))
    b += "".join(circ(x, y, 14, c) + circ(x - 4, y - 4, 4, "#fff", op(.7)) for x, y, c in ((620, 560, CREAM), (800, 556, "#b8342c"), (835, 562, CREAM)))
    b += line(480, 470, 790, 556, "#d0a060", 9)
    b += gent(1140, 860, 1.22, hair="#b8582a", whisk=True, mo=False, arm="reach", coat="#3a2c38")
    b += officer(1420, 876, 1.3, whisk=True, glasses=True, hair="#6b4a2e", stoop=-8, arm="back", flip=-1)
    return b


def p08():
    b = vgrad(0, 0, W, 700, "#0b0e22", "#1a1c36") + vgrad(0, 700, W, 200, "#1c1420", "#0a070c")
    view = stars(81, 40, 520) + lilac(250, 580, 1.2, 82, 18, "#16281f") + poplar(420, 640, 480, "#142420", 83)
    b += window(190, 170, 300, 420, ("#1c2c5e", "#4a4a80"), view, "#241a30")
    b += poly([(190, 590), (490, 590), (760, 900), (260, 900)], "#7a86c0", op(.13))
    # the crack of light
    b += rect(1130, 120, 270, 600, "#241a22") + poly([(1392, 124), (1426, 124), (1426, 720), (1392, 720)], "#ffd47a") + glow(1410, 430, 380, "#ffc060", .5)
    b += poly([(1392, 720), (1426, 720), (1250, 900), (980, 900)], "#ffcf74", op(.3)) + circ(1368, 430, 11, GOLD)
    b += rect(620, 560, 270, 80, "#171022", 26) + rect(640, 620, 230, 70, "#171022", 12) + rect(630, 470, 60, 150, "#171022", 22)
    b += sil(960, 850, 1.55, "#07060e", 1, "stand", False) + circ(946, 442, 12, "none", 'stroke="#ffd47a" stroke-width="3"') + circ(978, 442, 12, "none", 'stroke="#ffd47a" stroke-width="3"') + line(958, 442, 966, 442, "#ffd47a", 3)
    return b


def p09():
    b = vgrad(0, 0, W, H, "#0c0e26", "#241c40")
    b += glow(800, 400, 560, "#b99ae0", .5)
    view = circ(930, 190, 52, "#fdf3d6") + glow(930, 190, 220, "#fdf3d6", .45) + stars(91, 70, 700)
    b += window(560, 80, 480, 640, ("#1e2e66", "#5a4e8c"), view, "#1a1230")
    b += lilac(600, 760, 1.35, 92, 20, "#14241e") + lilac(1040, 780, 1.2, 93, 18, "#14241e")
    # two shapes: he stands, she rises to him with her arms round his neck
    he = path("M-52 -300 C-34 -320 30 -320 48 -300 L40 -180 L52 -110 L30 -110 L22 0 L-4 0 L-6 -100 L-14 0 L-40 0 L-44 -110 L-60 -110 L-44 -190 Z", "#07060e") + circ(2, -348, 34, "#07060e") + path("M-42 -290 C-66 -240 -70 -190 -62 -150", "none", "#07060e", 24)
    she = path("M-24 -292 C-2 -306 26 -296 30 -278 L20 -200 C50 -150 84 -70 130 0 L-50 0 C-34 -80 -26 -140 -22 -200 Z", "#07060e") + circ(-14, -336, 29, "#07060e") + circ(10, -356, 20, "#07060e")
    she += path("M-4 -280 C-40 -300 -80 -308 -112 -300", "none", "#07060e", 17) + path("M14 -270 C-30 -250 -76 -262 -110 -286", "none", "#07060e", 15)
    b += g(he, 746, 872, 1.45) + g(she, 884, 872, 1.45)
    r = R(94)
    b += "".join(circ(r.uniform(420, 1180), r.uniform(150, 640), r.uniform(3, 8), r.choice(["#d0b8ea", "#e9dcf5", "#e98a9a"]), op(f"{r.uniform(.4, .9):.2f}")) for _ in range(60))
    return b


def p10():
    b = vgrad(0, 0, W, H, "#2a1e30", "#5a3a34")
    b += glow(800, 120, 700, "#ffd690", .4)
    # in his mind's eye: shoulders of one, temples of another, eyes of a third
    for x, y, col, hr in ((330, 270, LILAC, "#5a3420"), (800, 200, "#1c1826", "#e2c078"), (1270, 270, "#c86a70", "#2a1812")):
        b += circ(x, y, 175, "#f6e6d0", op(.13)) + circ(x, y, 175, "none", f'stroke="{GOLD}" stroke-width="5" stroke-dasharray="2 16" stroke-linecap="round"')
        cid = _id()
        b += f'<defs><clipPath id="{cid}"><circle cx="{x}" cy="{y}" r="168"/></clipPath></defs><g clip-path="url(#{cid})">' + lady(x, y + 390, 1.62, col, hr, face=True) + "</g>"
    b += lady(380, 790, .95, LILAC, "#5a3420", 1, "cup") + lady(1180, 790, .95, "#1c1826", "#e2c078", -1, "cup") + officer(610, 800, .92, hair="#c8a468", mo=False) + lady(990, 790, .9, "#c86a70", "#2a1812")
    b += table(60, 660, 1480, 200) + "".join(glass(x, 662, 1.0, False) for x in (200, 330, 520, 700, 1060, 1330, 1450)) + decanter(870, 662, 1.1)
    b += candle(130, 662, 1.0, 260) + candle(1480, 662, 1.0, 260) + candle(760, 662, .9, 220)
    b += g(officer(0, 0, 1.0, whisk=True, glasses=True, hair="#6b4a2e", arm="down"), 800, 1010, 1.45)
    return b


def p11():
    b = vgrad(0, 0, W, 520, "#0a1030", "#243060", "#4a5488") + stars(111, 190, 440)
    b += hill(440, "#141c36", 112, 36) + hill(500, "#10162c", 113, 18)
    b += water(500, 260, "#26356a", "#0e1430", 114)
    r = R(115)
    b += "".join(ell(x := r.uniform(100, 1500), y := r.uniform(540, 720), 5, 2, "#fff4cc") + line(x - 3, y + 7, x + 3, y + 8, "#fff4cc", 2, op(.5)) for _ in range(34))
    b += glow(1240, 466, 90, "#ff6a40", .9) + circ(1240, 466, 7, "#ffb070") + line(1240, 506, 1240, 580, "#e8603a", 6, op(.6))
    b += willow(70, 760, 1.4) + willow(1530, 720, 1.1, "#132826", 116)
    b += path("M0 780 C300 730 560 770 820 742 C1100 716 1350 760 1600 740 L1600 900 L0 900 Z", "#171420")
    b += path("M0 860 C360 790 800 830 1600 790", "none", "#4a3e48", 30)
    for x, y, s, f in ((300, 872, .8, 1), (430, 860, .76, 1), (560, 866, .8, -1), (800, 852, .74, 1), (910, 856, .78, -1)):
        b += sil(x, y, s, "#07070f", f)
    b += sil(690, 872, .72, "#07070f")
    b += foliage(1210, 790, 150, 100, "#0f241e", 117, 70)
    bird = ell(0, 0, 26, 17, "#a8845c") + circ(22, -14, 12, "#a8845c") + path("M32 -17 L52 -25 L36 -11 Z", GOLD) + path("M32 -13 L48 -8 L32 -9 Z", GOLD) + path("M-22 -2 L-56 -16 L-20 10 Z", "#7a5a3c") + circ(26, -17, 2.5, INK)
    b += glow(1225, 700, 90, "#cfd8ff", .35) + g(bird, 1205, 706, 1.25)
    b += "".join(g(ell(0, 0, 8, 6, CREAM) + path("M7 0 L7 -28 q12 4 12 16", "none", CREAM, 3.5), x, y, 1, e=op(.8)) for x, y in ((1300, 660), (1350, 610), (1290, 570)))
    return b


def hut(light="#3a2a1c"):
    b = rect(0, 0, W, 700, "#4a3222") + "".join(rect(0, y, W, 58, "#5a3e28", 26) for y in range(10, 640, 70))
    b += vgrad(0, 640, W, 260, "#3a281c", "#150d08") + rect(0, 0, W, 90, "#1c130e") + "".join(rect(x, 0, 50, 110, "#2c1d13") for x in (180, 760, 1340))
    return b


def bunk(x, y, s=1.0, who="", blanket="#6a6a52"):
    b = rect(0, -90, 520, 34, "#2e1d12", 6) + line(20, -60, 20, 0, "#2e1d12", 22) + line(500, -60, 500, 0, "#2e1d12", 22) + ell(78, -112, 66, 30, "#d8d0c0")
    if who:
        b += g(head(**who), 96, -150, 1.2) + path("M120 -90 L124 -140 C200 -170 300 -130 380 -146 C450 -156 500 -126 510 -90 Z", blanket)
    return g(b, x, y, s)


def p12():
    b = hut()
    b += window(690, 210, 220, 240, ("#101a3c", "#2e3a66"), stars(121, 14, 430), None, False)
    b += bunk(30, 790, 1.0, dict(whisk=True, hair="#6b4a2e", glasses=False, mo=True), "#5a6250")
    b += bunk(1040, 780, .98, None)
    b += officer(1200, 740, .96, coat="#e0d8c8", epaul=None, legs="none", hair="#3a2a20", stoop=-6) + rect(1130, 662, 150, 36, "#2a2a38", 10)
    b += g(path("M0 0 L96 -20 L96 -108 L0 -90 Z", "#b87a3a") + path("M0 0 L-96 -20 L-96 -108 L0 -90 Z", "#c8944a") + line(0, -90, 0, 0, "#5a3418", 5), 1196, 690, 1.0)
    b += rect(960, 600, 90, 20, "#2e1d12") + line(1005, 620, 1005, 790, "#2e1d12", 22) + candle(1005, 600, 1.25)
    b += officer(620, 880, 1.45, coat="#ded4c0", epaul=None, hair="#c8a468", mo=False, arm="up")
    b += g(path("M-34 0 L34 0 L30 -130 L-30 -130 Z", "#171014"), 380, 890, .9) + g(path("M-34 0 L34 0 L30 -130 L-30 -130 Z", "#171014"), 460, 894, .9)
    return b


def p13():
    b = hut()
    out = vgrad(430, 120, 740, 520, "#ffd9a0", "#bfe0f0") + circ(520, 470, 70, "#fff2c0") + glow(520, 470, 520, "#ffe0a0", .8)
    out += church(1060, 560, .5, "#e8c46a") + poplar(960, 570, 200, "#5a7a4a", 131) + rect(430, 540, 740, 100, "#a88a5c")
    out += horse(640, 640, .55, "#7a4a2c") + cannon(1010, 640, .6)
    b += out
    m = path("M-200 200 C-196 40 -130 -20 -60 -34 L60 -34 C130 -20 196 40 200 200 Z", UNI) + rect(-190, 6, 90, 28, GOLD, 12) + rect(100, 6, 90, 28, GOLD, 12) + "".join(circ(0, k, 11, GOLD) for k in (24, 80, 136))
    m += g(head(hair="#c0602a", beard="#c0602a"), 0, -128, 3.2) + g(path("M-34 -22 C-38 -56 38 -56 34 -22 Z", UNI) + rect(-35, -28, 70, 11, RED, 3) + path("M-32 -18 Q0 -6 32 -18 L30 -14 Q0 2 -30 -14 Z", INK), 0, -128, 3.2)
    b += g(m, 800, 440, 1.0)
    b += rect(420, 110, 760, 540, "none", 0, 'stroke="#e9dfc8" stroke-width="30"') + rect(390, 650, 820, 36, "#e9dfc8", 6)
    b += poly([(430, 640), (1170, 640), (1600, 900), (0, 900)], "#ffd890", op(.22))
    b += poly([(1170, 120), (1300, 90), (1300, 690), (1170, 640)], "#c8b898")
    b += bunk(20, 880, 1.05, dict(whisk=True, hair="#6b4a2e")) + bunk(1090, 890, 1.0, dict(hair="#c8a468", mo=False), "#7a5a4a")
    return b


def p14():
    b = vgrad(0, 0, W, 560, "#5f9ad8", "#a8d0ee", "#fdeac0") + circ(190, 170, 60, "#fff6cc") + glow(190, 170, 420, "#fff2b8", .7)
    b += "".join(ell(x, y, rx, 26, "#fff", op(.75)) + ell(x + 50, y - 20, rx * .6, 30, "#fff", op(.75)) for x, y, rx in ((500, 130, 110), (1250, 200, 140), (860, 90, 70)))
    b += hill(430, "#8fb48a", 141, 40) + hill(500, "#6f9c5c", 142, 30)
    b += church(420, 520, .66, "#e8c050") + manor(1000, 520, .56, False, "#efe6d2", True)
    b += "".join(foliage(x, y, 74, 62, c, 143 + x, 36) for x, y, c in ((760, 500, "#4f8a42"), (840, 520, "#68a04e"), (1190, 500, "#4f8a42"), (1270, 520, "#7aae58"), (250, 530, "#5a9448")))
    b += path("M0 560 C300 540 500 640 900 610 C1200 590 1400 650 1600 620 L1600 720 C1300 760 1100 690 800 720 C500 750 300 650 0 680 Z", "#6aa8dc")
    r = R(144)
    b += "".join(line(x := r.uniform(0, 1500), y := 600 + r.uniform(0, 90), x + r.uniform(20, 80), y, "#fff", 3, op(.7)) for _ in range(40))
    b += path("M0 680 C300 650 500 750 800 720 C1100 690 1300 760 1600 720 L1600 900 L0 900 Z", "#7a9a48")
    b += path("M0 846 C400 800 1000 830 1600 780", "none", "#c8a878", 90)
    b += horse(780, 884, 1.1, "#8a4a2a") + g(officer(0, 0, .96, legs="none", whisk=True, glasses=True, hair="#6b4a2e", cap=True) + path("M-24 -100 L-50 -40 L-40 20", "none", "#16202a", 24), 800, 786, 1.0)
    return b


def p15():
    b = vgrad(0, 0, W, 470, "#7fa8d0", "#d8dccc", "#e8d8a8") + hill(420, "#a8b078", 151, 18)
    b += rect(0, 430, W, 470, "#a8aa58") + "".join(line(x := R(k).uniform(0, 1600), y := 450 + R(k + 7).uniform(0, 430), x + 4, y - 22, "#7f8a3c", 3, op(.7)) for k in range(600))
    b += poly([(1050, 430), (1100, 430), (900, 900), (-200, 900), (-200, 780)], "#c8a874")
    # the column goes away into the dust
    for k, (x, y, s) in enumerate(((1062, 446, .13), (1030, 462, .18), (990, 486, .26), (930, 522, .36), (840, 576, .52))):
        b += cannon(x - 150 * s, y + 8, s * .9) + horse(x + 20 * s, y, s, "#5a3a2a", flip=-1 if False else 1) + sil(x + 120 * s, y + 6, s, "#3a3428")
    r = R(152)
    b += "".join(circ(r.uniform(700, 1160), r.uniform(430, 560), r.uniform(24, 60), "#e8d4a8", op(f"{r.uniform(.12, .3):.2f}")) for _ in range(34))
    b += cannon(430, 800, 1.35) + rect(380, 646, 110, 40, "#8a7a58", 12) + ell(300, 706, 22, 26, "#3a3a42") + rect(500, 680, 40, 52, "#5a4a32", 8)
    for x, c, dx in ((690, "#6a3a22", 0), (830, "#3a2a22", 20)):
        b += horse(x, 780 + dx, .86, c)
        b += g(officer(0, 0, .8, legs="none", epaul=None, cap=True, coat="#4a5440") + path("M-20 -90 L-44 -40 L-36 10", "none", "#2a2a22", 20), x + 14, 700 + dx, .9)
    b += horse(1240, 880, 1.22, "#8a4a2a") + g(officer(0, 0, .98, legs="none", whisk=True, glasses=True, hair="#6b4a2e", cap=True, stoop=6) + path("M-24 -100 L-50 -40 L-40 20", "none", "#16202a", 24), 1260, 772, 1.1)
    b += g(path("M-14 0 L0 -14 L14 0", "none", INK, 5), 300, 200) + g(path("M-14 0 L0 -14 L14 0", "none", INK, 5), 420, 250) + g(path("M-12 0 L0 -12 L12 0", "none", INK, 4), 360, 160)
    b += "".join(circ(r.uniform(0, 600), r.uniform(800, 900), r.uniform(20, 55), "#e8d4a8", op(.3)) for _ in range(30))
    return b


def p16():
    b = vgrad(0, 0, W, 470, "#a8cce8", "#f4ecd0") + rect(0, 440, W, 460, "#8aaa5a")
    b += poly([(770, 440), (830, 440), (1300, 900), (300, 900)], "#e9c86a")
    r = R(161)
    b += "".join(circ(r.uniform(450, 1150), r.uniform(560, 900), r.uniform(1.5, 4), "#c8a040", op(.6)) for _ in range(220))
    for i, (dx, y, h, w) in enumerate(((70, 460, 190, 8), (130, 500, 270, 12), (230, 570, 400, 18), (370, 680, 560, 26), (590, 850, 780, 38))):
        b += birch(800 - dx, y, h, 162 + i, "#7aa84e", w) + birch(800 + dx, y, h, 172 + i, "#8ab858", w)
    b += glow(800, 420, 260, "#fff4cc", .8)
    # she, as he imagines her: light, and her face not quite there
    b += g(lady(0, 0, 1.0, "#efe4f6", "#6a4428", face=False, trim=LILAC), 800, 810, 1.35, e=op(.8))
    b += "".join(circ(r.uniform(600, 1000), r.uniform(360, 700), r.uniform(3, 7), "#fff", op(f"{r.uniform(.4, .9):.2f}")) for _ in range(40))
    b += fence(900, 0, 520, "#f1e8d6", 130, 62) + fence(900, 1090, 1600, "#f1e8d6", 130, 62)
    return b


def p17():
    b = vgrad(0, 0, W, 520, "#6f9ccc", "#e8e0c0") + circ(1300, 130, 56, "#fff8d8") + glow(1300, 130, 360, "#fff2b8", .6) + hill(480, "#a0a870", 171, 20)
    b += rect(0, 510, W, 390, "#a89a58") + poly([(0, 640), (1600, 600), (1600, 900), (0, 900)], "#c8a874")
    r = R(172)
    b += "".join(circ(r.uniform(900, 1600), r.uniform(460, 800), r.uniform(40, 100), "#ecd8ac", op(f"{r.uniform(.15, .4):.2f}")) for _ in range(40))
    b += horse(420, 800, 1.0, "#e8e4dc", "#c8c0b0", dance=True) + horse(500, 840, 1.06, "#f6f4ee", "#d8d0c0", dance=True)
    gen = officer(0, 0, .86, coat="#1c2430", legs="none", hair="#a8a49c", cap=True, arm="reach") + circ(-10, -268, 3.5, RED) + circ(10, -268, 3.5, RED)
    b += g(gen, 1010, 780, 1.0, -1)
    b += path("M780 700 C800 770 860 790 960 790 L1100 780 C1150 760 1150 690 1170 660 L1110 660 C1090 700 1060 710 1010 710 Z", "#2a1c1c") + path("M1100 660 C1110 580 1180 560 1210 600 L1170 660 Z", "#3a2828")
    b += rect(716, 612, 80, 24, "#2a1c1c", 6) + line(756, 636, 800, 740, "#2a1c1c", 16)
    b += officer(750, 700, .72, coat="#3a2c24", legs="none", epaul=None, beard="#5a4030", cap=True) + line(640, 640, 720, 560, "#3a2418", 6)
    b += wheel(840, 790, 72) + wheel(1100, 782, 90)
    b += horse(210, 884, .86, "#4a3020", flip=-1) + g(officer(0, 0, .9, legs="none", hair="#c8a468", mo=False, cap=True, arm="salute"), 195, 805, .95)
    b += horse(1420, 890, .98, "#8a4a2a") + g(officer(0, 0, .94, legs="none", whisk=True, glasses=True, hair="#6b4a2e", cap=True, arm="salute"), 1436, 794, 1.0)
    return b


def tent(x, y, w, h, col="#d8ccae", lit=False):
    b = poly([(x - w / 2, y), (x, y - h), (x + w / 2, y)], col) + line(x, y - h, x, y - h - 30, "#4a3a2a", 8)
    b += poly([(x - w * .14, y), (x, y - h * .62), (x + w * .14, y)], "#ffc86a" if lit else "#3a3028")
    return b + line(x - w / 2, y, x - w * .66, y + 10, "#6a5a42", 4) + line(x + w / 2, y, x + w * .66, y + 10, "#6a5a42", 4)


def p18():
    b = vgrad(0, 0, W, 560, "#1c2454", "#5a4a80", "#d88a6a") + stars(181, 70, 240) + hill(520, "#2a2c40", 182, 24)
    b += rect(0, 550, W, 350, "#2e3024")
    b += "".join(tent(x, 590, 150, 110, "#a89c84", x % 3 == 0) for x in (180, 390, 600, 1020, 1230, 1450))
    b += tent(800, 760, 760, 590, "#c8b896") + poly([(560, 760), (800, 260), (1040, 760)], "#7a5234") + glow(800, 600, 420, "#ffbf62", .65)
    b += officer(500, 790, 1.06, hair="#3a2a20", legs="none") + officer(800, 750, 1.12, hair="#c8a468", mo=False, arm="reach", legs="none") + officer(1110, 790, 1.06, flip=-1, whisk=True, glasses=True, hair="#6b4a2e", legs="none", stoop=-8)
    b += g(path("M0 0 L70 -14 L70 -76 L0 -62 Z", "#b87a3a") + path("M0 0 L-70 -14 L-70 -76 L0 -62 Z", "#c8944a"), 505, 686, 1.0)
    b += rect(560, 700, 480, 170, "#5a3820", 12) + rect(560, 700, 480, 26, "#7a5030", 8) + rect(590, 760, 420, 10, GOLD) + rect(780, 750, 40, 36, GOLD, 5)
    b += candle(700, 700, .9, 220) + "".join(g(rect(-18, -50, 36, 50, "#e8a838", 6) + rect(-20, -62, 40, 16, "#fff8e8", 8), x, 700, 1.0) for x in (850, 960))
    b += g(rect(-18, -90, 36, 90, "#3a5a2c", 8) + rect(-7, -120, 14, 34, "#3a5a2c", 4), 905, 700, 1.0)
    return b


def p19():
    b = vgrad(0, 0, W, 520, "#8ab4d8", "#f6dcb0") + circ(1330, 330, 66, "#fff4c4") + glow(1330, 330, 460, "#ffe8a8", .7) + hill(470, "#8aa478", 191, 22)
    b += rect(0, 500, W, 400, "#8a9a50")
    b += "".join(tent(x, 560, 130, 100) for x in range(90, 1600, 200))
    b += "".join(tent(x, 650, 220, 170) for x in (190, 520, 1340))
    b += cannon(1180, 660, .75) + cannon(980, 650, .7)
    b += officer(770, 872, 1.45, coat="#e8e0d0", epaul=None, whisk=True, hair="#6b4a2e", mo=True, stoop=30, arm="reach")
    orderly = officer(0, 0, 1.38, coat="#7a7450", epaul=None, cap=True, arm="reach", mo=False, hair="#8a6a3a")
    b += g(orderly, 1170, 876, 1.0, -1)
    b += path("M946 566 C1006 536 1042 578 1022 640 C1000 688 942 678 934 650 Z", "#8a8e96") + path("M944 590 C890 620 862 670 862 730", "none", "#dff0fa", 22, op(.85))
    r = R(192)
    b += "".join(ell(r.uniform(780, 920), r.uniform(560, 760), 4, 9, "#dff0fa", op(.9)) for _ in range(40))
    b += ell(860, 790, 100, 26, "#b8bec6") + path("M760 790 Q860 880 960 790 Z", "#7a828c") + line(800, 850, 780, 890, "#4a3020", 12) + line(920, 850, 940, 890, "#4a3020", 12)
    b += officer(300, 860, 1.12, coat=UNI, hair="#3a2a20", legs="stand")
    return b


def p20():
    b = vgrad(0, 0, W, 600, "#4a4a88", "#d88a6a", "#fbd088") + circ(240, 500, 80, "#ffd890") + glow(240, 500, 560, "#ffb060", .6) + hill(520, "#6a5270", 201, 30)
    b += church(430, 590, .62, "#e0a850") + manor(1050, 586, .5, False, "#d8b898")
    b += rect(1280, 380, 20, 210, "#4a2c24") + rect(1236, 310, 108, 80, "#a85a40") + poly([(1224, 312), (1290, 260), (1356, 312)], "#4a2c38") + "".join(path(f"M{a} 374 L{a} 340 Q{a+11} 322 {a+22} 340 L{a+22} 374 Z", INK) for a in (1248, 1279, 1310)) + rect(1228, 374, 124, 10, "#f0d0a0", 3)
    r = R(202)
    b += "".join(path(f"M{(x := r.uniform(1130, 1450)):.0f} {(y := r.uniform(170, 300)):.0f} q12 -16 24 0 q12 -16 24 0", "none", "#fff4e0", 6) for _ in range(11))
    b += "".join(foliage(x, y, 80, 66, "#4a5a3a", 203 + x, 36) for x, y in ((830, 570, ), (900, 590), (1200, 586), (640, 600), (1480, 570)))
    b += water(610, 90, "#f0a870", "#8a5a80", 204, "#fff0c8", 50)
    b += path("M0 690 C400 660 900 730 1600 680 L1600 900 L0 900 Z", "#6a5a3c") + path("M900 900 C860 800 700 730 560 690", "none", "#c89a68", 60)
    b += cannon(190, 876, 1.1) + horse(420, 880, .9, "#5a3420", flip=-1)
    b += horse(1030, 896, 1.28, "#8a4a2a") + g(officer(0, 0, .98, legs="none", whisk=True, glasses=True, hair="#6b4a2e", cap=True) + path("M-24 -100 L-50 -40 L-40 20", "none", "#16202a", 24), 1054, 782, 1.18)
    return b


def p21():
    b = vgrad(0, 0, W, 620, "#080c24", "#1c2650") + stars(211, 120, 420) + hill(560, "#141a30", 212, 20)
    b += church(520, 690, 1.3, "#5a5a72", "#242c40")
    b += rect(0, 660, W, 240, "#242230") + fence(700, 0, 1100, "#8a8aa0", 96, 48)
    b += path("M1180 660 C1260 720 1400 780 1600 880 L1600 900 L1180 900 C1220 820 1150 740 1090 690 Z", "#4a4250")
    b += "".join(sil(x, 720, .7, "#0a0a14", 1, "stand") for x in (1150, 1225, 1300))
    b += sil(780, 880, 1.35, "#07070f") + circ(765, 526, 11, "none", 'stroke="#cfd8ff" stroke-width="3"') + circ(797, 526, 11, "none", 'stroke="#cfd8ff" stroke-width="3"')
    b += glow(1480, 520, 260, "#e0553a", .45) + poplar(80, 720, 460, "#0d1a1c", 213)
    return b


def p22():
    b = vgrad(0, 0, W, 520, "#10142e", "#4a2a4e", "#a8404a") + stars(221, 60, 200)
    b += circ(310, 420, 84, "#e8603c") + glow(310, 420, 320, "#ff6a48", .6)
    b += hill(480, "#1a1426", 222, 30) + water(520, 380, "#4a2c48", "#0c0e22", 223, "#e8a0a0", 80) + moon_path(310, 540, "#ff7a50", 340, 224, 100)
    # the General's bathing shed and the little bridge
    b += rect(1090, 330, 380, 270, "#8a8a9a") + poly([(1060, 336), (1280, 220), (1500, 336)], "#33303e") + rect(1180, 420, 90, 180, "#2a2634") + rect(1320, 410, 90, 80, "#2a2634")
    b += "".join(line(x, 330, x, 600, "#6f6f80", 4) for x in range(1100, 1470, 34))
    b += "".join(line(x, 600, x, 790, "#241c22", 24) for x in (640, 840, 1040, 1180, 1440))
    b += rect(560, 610, 950, 34, "#5a4a48") + "".join(line(x, 610, x, 470, "#6a5a58", 14) for x in (600, 780, 960, 1100)) + line(590, 472, 1100, 472, "#6a5a58", 16)
    for x, w in ((630, 110), (820, 96), (970, 90)):
        b += path(f"M{x} 466 L{x+w} 466 L{x+w+8} 590 Q{x+w*.66:.0f} 570 {x+w*.5:.0f} 596 Q{x+w*.3:.0f} 574 {x-8} 586 Z", "#e6e4ee") + line(x + w * .4, 480, x + w * .36, 566, "#b8b6c8", 5)
    b += sil(880, 612, .98, "#07060f", -1, "stand") + path("M850 400 L790 470", "none", "#07060f", 18)
    b += willow(60, 700, 1.2, "#0e1a1e", 225)
    return b


def p23():
    b = vgrad(0, 0, W, H, "#1a1e44", "#3a2850", "#0a0c20")
    r = R(231)
    for k in range(150):
        y = r.uniform(40, 890)
        x = r.uniform(-100, 1600)
        b += path(f"M{x:.0f} {y:.0f} q{r.uniform(40, 120):.0f} {r.uniform(-22, 22):.0f} {r.uniform(160, 340):.0f} {r.uniform(-8, 8):.0f}", "none", r.choice(["#6a74b0", "#8a6a98", "#2c346a", "#c87a8a"]), r.uniform(2, 9), op(f"{r.uniform(.15, .6):.2f}"))
    b += glow(800, 450, 420, "#ff6a48", .5)
    for k in range(26):   # the red moon, pulled to pieces
        y = 290 + k * 13
        w = math.sqrt(max(0, 1 - ((k - 12.5) / 13.5) ** 2)) * 320
        b += rect(800 - w / 2 + math.sin(k * 1.9) * 54, y, w, 8, "#f2724a" if k % 3 else "#ffb078", 4, op(.92))
    b += "".join(ell(x, y, 5, 2.5, "#fff4cc", op(.85)) for x, y in ((220, 150), (1340, 210), (1180, 760), (300, 660), (1460, 560), (560, 110)))
    b += foliage(40, 880, 300, 150, "#07101a", 232, 50) + "".join(path(f"M{x} 900 q{(x % 7) * 6 - 18} -90 {(x % 11) * 5 - 20} {-150 - x % 90}", "none", "#07101a", 9) for x in range(1280, 1610, 26))
    return b


def p24():
    b = hut()
    b = rect(0, 0, W, 700, "#262030") + "".join(rect(0, y, W, 58, "#30283a", 26) for y in range(10, 640, 70)) + vgrad(0, 640, W, 260, "#241c24", "#0c080e") + rect(0, 0, W, 90, "#120e18")
    view = circ(1230, 230, 36, "#f2724a") + glow(1230, 230, 200, "#ff7a50", .5) + stars(241, 16, 300) + manor(1180, 440, .2) + rect(1050, 440, 340, 40, "#0e1020")
    b += window(1070, 160, 300, 300, ("#141c40", "#3a3460"), view, None, False)
    b += poly([(1070, 466), (1370, 466), (1100, 900), (620, 900)], "#8a7ab8", op(.13))
    b += candle(330, 600, 1.0, 230) + rect(260, 600, 150, 20, "#2e1d12") + line(335, 620, 335, 800, "#2e1d12", 22)
    bed = rect(0, -110, 720, 44, "#2e1d12", 6) + line(24, -70, 24, 0, "#2e1d12", 28) + line(696, -70, 696, 0, "#2e1d12", 28) + ell(110, -140, 94, 42, "#c8c0b4")
    bed += g(head(whisk=True, hair="#6b4a2e", skin="#c89a80"), 150, -190, 1.7) + path("M184 -110 L190 -196 C300 -250 420 -180 520 -204 C620 -220 690 -170 708 -110 Z", "#454c5e") + path("M240 -180 C380 -150 480 -190 660 -140", "none", "#5a6278", 8)
    b += g(bed, 520, 830, 1.1) + rect(430, 660, 100, 18, "#2e1d12") + line(480, 678, 480, 830, "#2e1d12", 18)
    b += g("".join(circ(a, 0, 18, "none", 'stroke="#d8cfc0" stroke-width="5"') for a in (-22, 22)) + line(-4, -2, 4, -2, "#d8cfc0", 5), 480, 640, 1.1)
    return b


PICTURES = {"01_rider": p01, "02_barns": p02, "03_stairs": p03, "04_tea": p04, "05_ryabovich": p05, "06_dance": p06, "07_billiards": p07, "08_dark_room": p08,
            "09_kiss": p09, "10_supper": p10, "11_river_night": p11, "12_billet": p12, "13_morning": p13, "14_leaving": p14, "15_march": p15, "16_daydream": p16,
            "17_general": p17, "18_tent": p18, "19_camp": p19, "20_return": p20, "21_square": p21, "22_bathhouse": p22, "23_water": p23, "24_alone": p24}


# ---------------------------------------------------------------- covers
def cover(title, author, kicker, tsize):
    b = vgrad(0, 0, 3000, 3000, "#141a3c", "#2e2860", "#6a4a7a", "#2a1e3a")
    r = R(301)
    b += "".join(circ(r.uniform(0, 3000), r.uniform(0, 1900), r.uniform(2, 6), "#fff4d8", op(f"{r.uniform(.2, .8):.2f}")) for _ in range(260))
    # the window of the dark room, and the two shapes in it
    b += glow(1500, 1760, 1300, "#b99ae0", .5)
    wx, wy, ww, wh = 920, 1160, 1160, 1380
    b += path(f"M{wx} {wy+wh} L{wx} {wy+420} Q{wx} {wy} {wx+ww/2} {wy} Q{wx+ww} {wy} {wx+ww} {wy+420} L{wx+ww} {wy+wh} Z", "#3a4488", e='stroke="#e9dfc8" stroke-width="34"')
    b += circ(1800, 1530, 120, "#fdf3d6") + glow(1800, 1530, 460, "#fdf3d6", .5)
    he = path("M-52 -300 C-34 -320 30 -320 48 -300 L40 -180 L52 -110 L30 -110 L22 0 L-4 0 L-6 -100 L-14 0 L-40 0 L-44 -110 L-60 -110 L-44 -190 Z", "#0b0816") + circ(2, -348, 34, "#0b0816") + path("M-42 -290 C-66 -240 -70 -190 -62 -150", "none", "#0b0816", 24)
    she = path("M-24 -292 C-2 -306 26 -296 30 -278 L20 -200 C50 -150 84 -70 130 0 L-50 0 C-34 -80 -26 -140 -22 -200 Z", "#0b0816") + circ(-14, -336, 29, "#0b0816") + circ(10, -356, 20, "#0b0816")
    she += path("M-4 -280 C-40 -300 -80 -308 -112 -300", "none", "#0b0816", 17) + path("M14 -270 C-30 -250 -76 -262 -110 -286", "none", "#0b0816", 15)
    b += g(he, 1390, 2530, 2.9) + g(she, 1668, 2530, 2.9)
    b += rect(840, 2520, 1320, 70, "#e9dfc8", 14)
    b += lilac(640, 2560, 3.0, 302, 22, "#18281f") + lilac(2360, 2600, 2.9, 303, 22, "#18281f") + lilac(250, 2900, 2.6, 304, 18, "#101e18") + lilac(2800, 2900, 2.6, 305, 18, "#101e18")
    b += roses(1100, 2800, 2.6, 306) + roses(1900, 2830, 2.8, 307) + roses(1500, 2920, 2.4, 308)
    b += rect(90, 90, 2820, 2820, "none", 0, f'stroke="{GOLD}" stroke-width="10"') + rect(124, 124, 2752, 2752, "none", 0, f'stroke="{GOLD}" stroke-width="3"')
    font = "font-family=\"Lora, 'PT Serif', Georgia, serif\" text-anchor=\"middle\""
    b += f'<text x="1500" y="400" {font} font-size="112" letter-spacing="30" fill="{GOLD}">{author}</text>'
    b += f'<text x="1500" y="760" {font} font-size="{tsize}" font-weight="700" fill="{CREAM}">{title}</text>'
    b += line(1250, 890, 1750, 890, GOLD, 8) + f'<text x="1500" y="1030" {font} font-size="82" letter-spacing="20" fill="#cdbfe6">{kicker}</text>'
    return svg(b, 3000, 3000)


os.makedirs("art", exist_ok=True)
for name, fn in PICTURES.items():
    open(f"art/{name}.svg", "w", encoding="utf-8").write(svg(fn()))
open("art/cover.svg", "w", encoding="utf-8").write(cover("The Kiss", "ANTON CHEKHOV", "A STORY · 1887", 340))
open("art/cover_ru.svg", "w", encoding="utf-8").write(cover("Поцелуй", "АНТОН ЧЕХОВ", "РАССКАЗ · 1887", 340))
print(len(PICTURES), "pictures + 2 covers")

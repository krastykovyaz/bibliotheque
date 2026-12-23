#!/usr/bin/env python3
"""Drawing helpers for The Red Laugh: the shared flat-shape family of the shelf (artlib.py) plus silhouettes, the red sun, the red laugh
(a thin red crescent, the book's one recurring sign), barbed wire, trains, tents, theatre rows. Nothing graphic: no bodies, no wounds."""
import math
from artlib import *
import artlib

BLK, NIGHT, CRIM, RED, ORG, PALE = "#0c0810", "#17101f", "#8d1d1a", "#d6402a", "#f08a3c", "#f6dcb4"
WALL_BLUE, WALL_BLUE2, GREEN_LAMP = "#5b78ad", "#34497a", "#2e6b4a"
P = {}
_path = artlib.path


def path(d, f="none", s=None, w=0, e=""):
    """artlib.path, but an opacity attribute passed in the stroke slot (path(d, fill, op(.5))) is taken as the extra attributes."""
    if isinstance(s, str) and s.startswith("opacity"):
        e, s = s, None
    return _path(d, f, s, w, e)


def pic(name):
    def deco(f):
        P[name] = f
        return f
    return deco


def place(inner, x=0, y=0, s=1.0, rot=0, flip=1, e=""):
    return f'<g transform="translate({x:.0f} {y:.0f}) rotate({rot}) scale({s*flip:.3f} {s:.3f})" {e}>{inner}</g>'


_rect = artlib.rect


def rect(x, y, w, h, f, rx=0, e=""):
    if isinstance(rx, str):          # rect(..., fill, op(.5)): the opacity goes to the attributes
        e, rx = rx, 0
    return _rect(x, y, w, h, f, rx, e)


def sky_red(top="#220a16", mid="#8c1f1e", bot="#ee7c3a", h=H):
    d, u = grad([(0, top, 1), (.55, mid, 1), (1, bot, 1)])
    return d + rect(0, 0, W, h, u)


def sky_night(top="#0a0818", bot="#2a1530", h=H):
    return vgrad(0, 0, W, h, top, bot)


def sun(x, y, r, col="#f45a2f", core="#ffb25a", rays=False):
    b = glow(x, y, r * 3.4, "#ff5a2a", .55) + circ(x, y, r * 1.35, col, op(.25)) + circ(x, y, r, col) + circ(x, y, r * .72, core, op(.6))
    if rays:
        b += "".join(line(x + r * 1.1 * math.cos(a / 24 * 6.283), y + r * 1.1 * math.sin(a / 24 * 6.283),
                          x + r * 1.5 * math.cos(a / 24 * 6.283), y + r * 1.5 * math.sin(a / 24 * 6.283), col, 7, op(.5)) for a in range(24))
    return b


def laugh(x, y, w, h=None, col="#c8281f", o=1.0, rot=0, glowing=True):
    """The red laugh: a wide thin crescent smile, centre (x, y), width w, depth h."""
    h = h or w * .32
    d = f"M{-w/2:.0f} 0 Q0 {h*1.9:.0f} {w/2:.0f} 0 Q0 {h*.62:.0f} {-w/2:.0f} 0 Z"
    b = (glow(0, h * .6, w * .72, "#ff3a2a", .35 * o) if glowing else "") + path(d, col, e=op(o))
    return place(b, x, y, 1, rot)


def heat(y0, y1, n=14, col="#ffd9a0", o=.12, seed=3):
    r = R(seed)
    return "".join(path(f"M0 {y:.0f} " + " ".join(f"Q{x + 60:.0f} {y + r.uniform(-9, 9):.0f} {x + 120:.0f} {y:.0f}" for x in range(0, W, 120)), "none", col, r.uniform(1.5, 3.5), op(o))
                   for y in [y0 + (y1 - y0) * i / n for i in range(n)])


def soldier(x, y, s=1.0, col=BLK, rifle=True, head_down=False, rot=0, flip=1, shoulder=False):
    """A soldier silhouette; (x, y) = feet; about 190 tall at s=1."""
    hy = -176 if not head_down else -166
    b = path("M-16 0 L-12 -84 L12 -84 L16 0 L5 0 L0 -62 L-5 0 Z", col) + path("M-22 -84 L-19 -154 Q0 -166 19 -154 L22 -84 Z", col)
    b += circ(1 if head_down else 0, hy, 15, col) + rect(-16, hy - 20, 32, 11, col, 3) + poly([(10, hy - 12), (30, hy - 9), (10, hy - 5)], col)
    if rifle:
        if shoulder:
            b += line(-4, -140, 34, -236, col, 5) + path("M-4 -140 L14 -150", "none", col, 9)
        else:
            b += line(20, -154, 30, 0, col, 5) + line(30, -2, 31, 30, col, 2.5, op(.8)) + path("M-18 -152 Q4 -140 22 -150", "none", col, 9)
    return place(b, x, y, s, rot, flip)


def marchers(y, x0, x1, n, s, col=BLK, seed=5, lean=0, rows=1, shoulder=True):
    r = R(seed)
    out = ""
    for k in range(rows):
        for i in range(n):
            x = x0 + (x1 - x0) * (i + r.uniform(-.25, .25)) / max(1, n - 1)
            yy = y + k * 26 * s + r.uniform(-4, 4)
            out += soldier(x, yy, s * r.uniform(.92, 1.06), col, head_down=r.random() < .6, rot=lean + r.uniform(-3, 3), shoulder=shoulder and r.random() < .5)
    return out


def cannon(x, y, s=1.0, col=BLK, flip=1, ang=-18):
    wheel = circ(0, -46, 46, "none", f'stroke="{col}" stroke-width="9"') + "".join(line(0, -46, 46 * math.cos(a / 6 * 3.14159), -46 + 46 * math.sin(a / 6 * 3.14159), col, 4) for a in range(6)) + circ(0, -46, 9, col)
    b = wheel + path("M-4 -50 L-190 -30 L-196 -14 L-6 -34 Z", col) + place(path("M-10 -12 L190 -22 L206 -10 L206 8 L190 14 L-10 14 Z", col) + rect(188, -26, 32, 44, col, 4), 0, -52, 1, ang)
    return place(b, x, y, s, 0, flip)


def tent(x, y, s=1.0, col="#1e1722", lit=False, rim="#7a2a22"):
    b = poly([(-170, 0), (0, -170), (170, 0)], col) + line(-170, 0, 0, -170, rim, 3, op(.8)) + poly([(-34, 0), (0, -92), (34, 0)], "#ffcf7a" if lit else "#07050a")
    if lit:
        b = glow(0, -40, 240, LAMP, .55) + b
    b += line(-170, 0, -210, 12, col, 4) + line(170, 0, 210, 12, col, 4)
    return place(b, x, y, s)


def train(x, y, s=1.0, n=3, col=BLK, ash=True, flip=1):
    """A locomotive and n carriages, (x, y) = rail level at the left end."""
    b = rect(0, -150, 330, 110, col) + rect(210, -230, 120, 90, col) + rect(40, -210, 44, 66, col) + path("M24 -210 L100 -210 L88 -240 L36 -240 Z", col) + rect(240, -258, 60, 28, col)
    b += poly([(-40, -20), (0, -20), (0, -60)], col) + ell(150, -150, 140, 10, "#2a1822", op(.6))
    b += "".join(circ(52 + i * 76, -34, 34, col) + circ(52 + i * 76, -34, 10, "#2a1822") for i in range(3)) + circ(300, -34, 22, col) + rect(10, -26, 322, 10, col)
    if ash:
        b += glow(190, -24, 100, "#ff4a2a", .65) + rect(160, -24, 60, 12, "#ff6a3a", op(.8))
    for k in range(n):
        ox = 370 + k * 300
        b += rect(ox, -200, 280, 170, col) + rect(ox - 4, -208, 288, 12, "#1d1220") + "".join(rect(ox + 28 + j * 64, -168, 34, 44, "#2a1822") for j in range(4))
        b += "".join(circ(ox + off, -22, 24, col) for off in (50, 90, 190, 230)) + rect(ox - 20, -26, 40, 8, col)
    return place(b, x, y, s, 0, flip)


def rails(y, vy=None, x0=-300, x1=1900, vx=800, col="#14090e", gleam="#a85a3a"):
    """Rails running to the vanishing point (vx, vy) from below."""
    vy = vy if vy is not None else y - 160
    b = poly([(vx - 20, vy), (vx + 20, vy), (x1, H), (x0, H)], "#1b0f14")
    for dx in (-70, 70):
        b += line(vx + dx * .05, vy, vx + dx * 12, H, gleam, 5, op(.55))
    for k in range(1, 14):
        t = (k / 14) ** 1.7
        yy = vy + (H - vy) * t
        b += line(vx - 40 - 700 * t, yy, vx + 40 + 700 * t, yy, col, 3 + 9 * t, op(.85))
    return b


def lantern(x, y, s=1.0, col="#ffcf7a", glo=1.0):
    return place(glow(0, -16, 90, col, .6 * glo) + rect(-6, -34, 12, 4, "#222") + rect(-9, -30, 18, 26, col) + rect(-10, -32, 20, 3, "#222") + rect(-10, -6, 20, 3, "#222") + path("M-6 -34 Q0 -50 6 -34", "none", "#222", 2.5), x, y, s)


def wire(x0, y0, x1, y1, col="#120a10", loops=14, amp=60, seed=2, barbs=True):
    """A coil of barbed wire drawn as overlapping loops along a line."""
    r = R(seed)
    out = ""
    for i in range(loops):
        t = i / (loops - 1)
        cx, cy = x0 + (x1 - x0) * t, y0 + (y1 - y0) * t
        rx, ry = amp * r.uniform(.5, .8), amp * r.uniform(.9, 1.15)
        out += ell(cx, cy, rx, ry, "none", f'stroke="{col}" stroke-width="4" transform="rotate({r.uniform(-12, 12):.0f} {cx:.0f} {cy:.0f})"')
        if barbs:
            for a in (0.9, 2.6, 4.2, 5.5):
                px, py = cx + rx * math.cos(a), cy + ry * math.sin(a)
                out += line(px - 9, py - 9, px + 9, py + 9, col, 3) + line(px - 9, py + 9, px + 9, py - 9, col, 3)
    return out


def windowframe(x, y, w, h, frame="#150e12", panes=(2, 2), t=14):
    b = ""
    for i in range(1, panes[0]):
        b += rect(x + w * i / panes[0] - t / 2, y, t, h, frame)
    for j in range(1, panes[1]):
        b += rect(x, y + h * j / panes[1] - t / 2, w, t, frame)
    return b + rect(x - t, y - t, w + 2 * t, t, frame) + rect(x - t, y + h, w + 2 * t, t, frame) + rect(x - t, y, t, h, frame) + rect(x + w, y, t, h, frame)


def decanter(x, y, s=1.0, glass="#a9c4e0", water="#7fa5cf", glint=True):
    b = path("M-22 0 Q-40 -50 -20 -100 L-10 -150 L-10 -170 L10 -170 L10 -150 L20 -100 Q40 -50 22 0 Z", glass, op(.85)) + path("M-30 -22 Q-40 -50 -20 -100 L20 -100 Q40 -50 30 -22 Z", water, op(.9)) + ell(0, -176, 15, 5, glass)
    b += ell(0, -176, 8, 11, glass) + rect(-4, -202, 8, 28, glass)
    if glint:
        b += path("M-14 -110 Q-20 -60 -12 -34", "none", "#ffffff", 4, op(.6))
    return place(b, x, y, s)


def lamp_green(x, y, s=1.0, lit=True):
    b = (glow(0, -130, 260, "#ffe9a8", .55) if lit else "") + ell(0, 0, 44, 10, "#1b1410") + rect(-6, -140, 12, 140, "#2a2018") + path("M-62 -134 Q-52 -214 0 -218 Q52 -214 62 -134 Z", GREEN_LAMP) + ell(0, -134, 62, 10, "#1d4a34")
    if lit:
        b += ell(0, -130, 46, 6, "#fff3c4", op(.9))
    return place(b, x, y, s)


def paper_sheet(x, y, w, h, rot=0, col="#f3ecdb"):
    return place(rect(-w / 2, -h / 2, w, h, col, 2, 'stroke="#d8cdb4" stroke-width="2"'), x, y, 1, rot)


def head_row(y, x0, x1, n, s, col, seed, rows=1, dy=40):
    """Rows of heads and shoulders seen from behind (a theatre or a crowd)."""
    r = R(seed)
    out = ""
    for k in range(rows):
        for i in range(n):
            x = x0 + (x1 - x0) * (i + r.uniform(-.2, .2)) / max(1, n - 1) + (k % 2) * 20 * s
            yy = y + k * dy * s + r.uniform(-4, 4)
            sh = path(f"M{x - 34 * s:.0f} {yy + 80 * s:.0f} Q{x - 30 * s:.0f} {yy + 18 * s:.0f} {x:.0f} {yy + 14 * s:.0f} Q{x + 30 * s:.0f} {yy + 18 * s:.0f} {x + 34 * s:.0f} {yy + 80 * s:.0f} Z", col)
            out += sh + circ(x, yy - 6 * s, 20 * s * r.uniform(.92, 1.06), col)
    return out


def crows(seed, n, x0=0, x1=W, y0=0, y1=420, s0=.5, s1=1.0, col="#07060a"):
    r = R(seed)
    out = ""
    for _ in range(n):
        s = r.uniform(s0, s1)
        # a flying crow: two curved wings
        x, y = r.uniform(x0, x1), r.uniform(y0, y1)
        out += place(path("M-34 4 Q-18 -22 0 0 Q18 -22 34 4 Q18 -6 0 8 Q-18 -6 -34 4 Z", col), x, y, s * 1.4, r.uniform(-12, 12), r.choice((1, -1)))
    return out


def sparks(seed, n=40, x0=0, x1=W, y0=0, y1=H, col="#ff8a3a"):
    r = R(seed)
    return "".join(circ(r.uniform(x0, x1), r.uniform(y0, y1), r.uniform(1.2, 3.6), col, op(f"{r.uniform(.3, .9):.2f}")) for _ in range(n))


def dust_vignette(col="#6a0f10", o=.5):
    d = f'<defs><radialGradient id="rv"><stop offset=".5" stop-color="{col}" stop-opacity="0"/><stop offset="1" stop-color="{col}" stop-opacity="{o}"/></radialGradient></defs>'
    return d + f'<rect width="{W}" height="{H}" fill="url(#rv)"/>'

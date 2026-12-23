#!/usr/bin/env python3
"""Shared parts for the illustrations of The Seven Who Were Hanged: the people (always the same), cells, halls, lamps, snow and night skies.
Flat-colour, dark, quiet; the execution itself is never drawn: only shadows, lanterns, a dawn and, far away, a bare silhouette."""
import math
import artlib
from artlib import *

GOWN, GOWN2 = "#74747c", "#5c5c66"
STONE = "#46444c"
LAMPCOL = "#ffc873"


# ---------------------------------------------------------------- people
def _cap(col, flaps=False, peak=False):
    b = path("M-24 -320 C-22 -356 32 -356 34 -320 Z", col) + rect(-26, -324, 64, 11, col, 4)
    if flaps:
        b += rect(-30, -318, 12, 40, col, 4) + rect(26, -318, 12, 40, col, 4)
    if peak:
        b += path("M30 -324 L58 -320 L32 -314 Z", "#1c1a1e")
    return b


def sergei(x, y, s=1.0, flip=1, **k):
    k.setdefault("coat", GOWN); k.setdefault("trousers", GOWN2); k.setdefault("hair", "#d8c27a"); k.setdefault("beard", ("#d0b86a", 22))
    return man(x, y, s, flip, style="short", wide=1.12, tall=1.02, **k)


def werner(x, y, s=1.0, flip=1, **k):
    k.setdefault("coat", GOWN); k.setdefault("trousers", GOWN2)
    return man(x, y, s * .94, flip, hair="#2a2420", style="short", wide=.82, **k)


def vasily(x, y, s=1.0, flip=1, **k):
    k.setdefault("coat", GOWN); k.setdefault("trousers", GOWN2)
    return man(x, y, s, flip, hair="#4a3020", style="short", wide=.9, **k)


def tsiganok(x, y, s=1.0, flip=1, **k):
    k.setdefault("coat", "#5e4a46"); k.setdefault("trousers", GOWN2); k.setdefault("beard", ("#14101a", 36)); k.setdefault("moust", "#14101a")
    return man(x, y, s, flip, hair="#14101a", style="short", wide=.85, tall=1.04, **k)


def yanson(x, y, s=1.0, flip=1, cap=True, scarf=True, **k):
    k.setdefault("coat", "#6a5a4a"); k.setdefault("trousers", "#4a4036")
    b = man(0, 0, 1, 1, hair="#d8d0a0", style="short", wide=.8, **k)
    if scarf:
        b += path("M-26 -258 C-10 -236 24 -236 36 -262 L34 -240 C14 -214 -12 -214 -28 -236 Z", "#a43a34")
    if cap:
        b += _cap("#6a5444", flaps=True)
    return g(b, x, y, s * .84, flip)


def tanya(x, y, s=1.0, flip=1, **k):
    k.setdefault("dress", GOWN)
    return woman(x, y, s, flip, hair="#8a5a30", style="bun", wide=1.35, **k)


def musya(x, y, s=1.0, flip=1, **k):
    k.setdefault("dress", GOWN)
    return woman(x, y, s * .96, flip, hair="#1c1418", style="short", wide=.85, **k)


def minister(x, y, s=1.0, flip=1, **k):
    k.setdefault("coat", "#e6e1d6"); k.setdefault("trousers", "#d6d1c6"); k.setdefault("shirt", "#f2eee4")
    return man(x, y, s, flip, hair="#cfcfc8", style="bald", beard=("#c0c0b8", 34), wide=1.7, tall=.98, **k)


def colonel(x, y, s=1.0, flip=1, **k):
    k.setdefault("coat", "#3c3c48"); k.setdefault("trousers", "#2e2e38")
    return man(x, y, s, flip, hair="#ecece8", style="short", beard=("#ecece8", 30), moust="#ecece8", wide=.92, **k)


def old_woman(x, y, s=1.0, flip=1, dress="#242028", **k):
    b = woman(0, 0, 1, 1, dress=dress, hair="#b8b4ac", style="scarf", wide=1.2, **k)
    b += path("M-34 -300 C-48 -270 -42 -240 -10 -220 C20 -230 34 -270 20 -308 C0 -330 -26 -322 -34 -300 Z", "#1a171e")
    b += ell(8, -296, 22, 26, SKIN)
    b += path("M-26 -300 C-24 -332 26 -332 30 -296 C20 -312 0 -312 -26 -300 Z", "#1a171e")
    return g(b, x, y, s, flip)


def official(x, y, s=1.0, flip=1, coat="#3a4452", **k):
    b = man(0, 0, 1, 1, coat=coat, trousers="#2a3040", hair="#3a2a20", style="short", moust="#3a2a20", **k)
    b += _cap("#2a3040", peak=True)
    return g(b, x, y, s, flip)


def warder(x, y, s=1.0, flip=1, **k):
    b = man(0, 0, 1, 1, coat="#4a4a42", trousers="#34342e", hair="#b8b4a8", style="short", beard=("#b8b4a8", 20), wide=1.05, **k)
    b += _cap("#34342e", peak=True) + g(circ(0, 0, 12, "none", 'stroke="#c8a850" stroke-width="5"') + rect(-3, 10, 6, 24, "#c8a850"), 26, -170)
    return g(b, x, y, s, flip)


def soldier(x, y, s=1.0, flip=1, rifle=True, **k):
    b = man(0, 0, 1, 1, coat="#4c5444", trousers="#3a4034", hair="#5a4a3a", style="short", arm=[(16, 60), (22, 110)], arm2=[(-8, 62), (4, 112)], **k)
    b += _cap("#3a4034", peak=True)
    if rifle:
        b += line(34, -48, 40, -380, "#1c1a1c", 7) + path("M30 -46 L46 -46 L42 -20 L30 -20 Z", "#3a2a1c") + line(40, -380, 42, -400, "#9a9aa4", 4)
    return g(b, x, y, s, flip)


def gendarme(x, y, s=1.0, flip=1, **k):
    b = man(0, 0, 1, 1, coat="#2c3448", trousers="#222838", hair="#4a3a2a", style="short", moust="#4a3a2a", **k)
    b += _cap("#222838", peak=True) + line(-30, -150, 40, -60, "#d8d4c8", 4)
    return g(b, x, y, s, flip)


def priest(x, y, s=1.0, flip=1, **k):
    b = man(0, 0, 1, 1, coat="#14121a", trousers="#14121a", hair="#3a2a20", style="long", beard=("#3a2a20", 50), wide=1.1, **k)
    b += rect(-26, -330, 60, 14, "#14121a", 4)
    return g(b, x, y, s, flip)


def shadow_fig(x, y, s=1.0, flip=1, col="#05040a", o=.9):
    """A plain dark standing shape (a coat, a head, no face)."""
    b = ell(8, -302, 24, 30, col) + path("M-40 -262 C-20 -280 40 -280 56 -262 C66 -180 56 -110 54 -10 L-36 -10 C-44 -110 -50 -180 -40 -262 Z", col)
    return g(b, x, y, s, flip, op(o))


# ---------------------------------------------------------------- rooms
def stone(col=STONE, fy=640, seed=1, floor=("#2c2a2e", "#141218")):
    r = R(seed)
    b = rect(0, 0, W, fy, col)
    for yy in range(40, fy, 64):
        b += line(0, yy, W, yy, "#00000030", 2)
        for xx in range(int(r.uniform(0, 100)), W, 170):
            b += line(xx, yy, xx, yy + 64, "#00000022", 2)
    b += rect(0, fy - 8, W, 10, "#00000040") + vgrad(0, fy, W, H - fy, *floor)
    b += "".join(line(800 + (x - 800) * .5, fy, x, H, "#000", 3, op(.25)) for x in range(-600, 2300, 150))
    return b


def bars_window(x, y, w, h, sky=("#10183a", "#2c3a66"), moon=None, nbars=4, beam=True, spring=False):
    b = rect(x - 12, y - 12, w + 24, h + 24, "#2a282e", 4) + vgrad(x, y, w, h, *sky)
    if moon:
        b += circ(x + w * moon[0], y + h * moon[1], moon[2], "#f4ecd0") + glow(x + w * moon[0], y + h * moon[1], moon[2] * 4, "#f4ecd0", .25)
    for k in range(1, nbars):
        b += rect(x + k * w / nbars - 4, y, 8, h, "#14121a")
    b += rect(x, y + h * .5, w, 7, "#14121a")
    if beam:
        b += path(f"M{x} {y+h} L{x+w} {y+h} L{x+w+300} {y+h+560} L{x-260} {y+h+560} Z", "#c8d4f0", e=op(.07 if not spring else .12))
    return b


def cot(x, y, s=1.0, blanket="#5a5a64", frame_="#2c2a2e"):
    return g(rect(-150, -70, 300, 24, frame_, 4) + rect(-150, -46, 12, 46, frame_) + rect(138, -46, 12, 46, frame_) + path("M-146 -72 C-100 -100 100 -100 146 -72 Z", "#8a8a92") +
             path("M-110 -74 C-60 -112 90 -112 146 -72 L146 -52 L-110 -52 Z", blanket) + ell(-120, -88, 38, 14, "#b8b8c0"), x, y, s)


def stool(x, y, s=1.0, col="#3a2e24"):
    return g(rect(-34, -78, 68, 12, col, 4) + rect(-28, -66, 8, 66, col) + rect(20, -66, 8, 66, col), x, y, s)


def door(x, y, w, h, col="#3a3030", peep=True, light=False):
    b = rect(x - 10, y - 10, w + 20, h + 10, "#1c1a1e") + rect(x, y, w, h, col) + "".join(circ(x + 14 + (i % 2) * (w - 28), y + 24 + (i // 2) * (h / 4), 4, "#1a1618") for i in range(8))
    b += rect(x + w * .1, y + h * .1, w * .8, 6, "#00000040") + rect(x + w - 40, y + h * .52, 24, 10, "#8a7a52")
    if peep:
        b += rect(x + w / 2 - 14, y + h * .18, 28, 18, "#0a090c") + (circ(x + w / 2, y + h * .18 + 9, 6, "#e8e0c8") + circ(x + w / 2, y + h * .18 + 9, 3, "#14101a") if light else "")
    return b


def hang_lamp(x, y, s=1.0, o=.6, r=420):
    return glow(x, y + 30 * s, r * s, LAMPCOL, o) + g(line(0, -400, 0, 0, "#1a181c", 4) + path("M-26 0 L26 0 L16 -26 L-16 -26 Z", "#2a2630") + ell(0, 4, 18, 8, "#ffe9b0"), x, y, s)


def wall_lamp(x, y, s=1.0, o=.5):
    return glow(x, y, 360 * s, LAMPCOL, o) + g(rect(-6, -10, 12, 30, "#1a181c") + path("M-18 -10 L18 -10 L10 -40 L-10 -40 Z", "#2a2630") + ell(0, -16, 12, 6, "#ffe9b0"), x, y, s)


def dim(o=.35, col="#06050c"):
    return rect(0, 0, W, H, col, 0, op(o))


def lines_of_light(x1, y1, x2, y2, col="#ffe9b0", o=.14, w=90):
    return path(f"M{x1-w} {y1} L{x1+w} {y1} L{x2+w*3} {y2} L{x2-w*3} {y2} Z", col, e=op(o))


def snow_ground(y, col=("#e8eef4", "#b8c4d4"), seed=3):
    r = R(seed)
    b = vgrad(0, y, W, H - y, *col)
    for _ in range(26):
        xx, yy = r.uniform(0, W), r.uniform(y + 10, H - 10)
        b += ell(xx, yy, r.uniform(40, 150), r.uniform(4, 10), "#9aa8bc", op(.35))
    return b


def bare_tree(x, base, h, col="#1c1620", seed=1):
    r = R(seed)
    b = line(x, base, x, base - h, col, max(6, h * .035))
    def br(px, py, ang, L, d):
        if d == 0 or L < 14:
            return ""
        a = math.radians(ang)
        nx, ny = px + L * math.cos(a), py - L * math.sin(a)
        return line(px, py, nx, ny, col, max(2, L * .09)) + br(nx, ny, ang + r.uniform(18, 40), L * .7, d - 1) + br(nx, ny, ang - r.uniform(18, 40), L * .7, d - 1)
    for k in (.45, .6, .75, .9):
        b += br(x, base - h * k, 90 + r.uniform(30, 55), h * .34, 4) + br(x, base - h * k, 90 - r.uniform(30, 55), h * .34, 4)
    return b + br(x, base - h, 90, h * .22, 4)


def drips(seed, n, y0=0, y1=H, col="#cfe0f0"):
    r = R(seed)
    return "".join(ell(r.uniform(0, W), r.uniform(y0, y1), 2.2, 6, col, op(f"{r.uniform(.25, .7):.2f}")) for _ in range(n))


def star_field(seed, n=60, h=500):
    r = R(seed)
    return "".join(circ(r.uniform(0, W), r.uniform(0, h), r.uniform(1.0, 2.6), "#f4efe0", op(f"{r.uniform(.3, .9):.2f}")) for _ in range(n))


def sleigh(x, y, s=1.0, flip=1):
    b = path("M-120 -20 C-130 -30 -126 -50 -110 -52 L110 -52 L120 -80 L130 -80 L116 -30 C60 -14 -60 -14 -120 -20 Z", "#5a3a24") + path("M-130 -12 L140 -12", "none", "#2a1c14", 8)
    b += path("M-140 -12 C-160 -14 -160 -36 -140 -40", "none", "#2a1c14", 6) + rect(-100, -78, 200, 30, "#6a4a30", 6)
    return g(b, x, y, s, flip)

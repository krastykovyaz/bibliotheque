#!/usr/bin/env python3
"""Illustrations and covers for Fathers and Sons (run from the book folder). Helpers come from a-gentle-creature/artlib.py."""
import os, sys, json, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "a-gentle-creature"))
from artlib import *
from artlib import _id
import artlib
_path, _rect = artlib.path, artlib.rect
def path(d, f="none", s=None, w=0, e=""):
    if isinstance(s, str) and s.startswith(("opacity", "transform")): s, e = None, s
    return _path(d, f, s, w, e)
def rect(x, y, w, h, f, rx=0, e=""):
    if isinstance(rx, str): rx, e = 0, rx
    return _rect(x, y, w, h, f, rx, e)
os.makedirs("art", exist_ok=True)

GREEN, LGREEN, DGREEN = "#6b8a4a", "#8fae5c", "#4a6a3a"
OCHRE, CREAMW, TIMBER = "#d6a85a", "#efe3c4", "#6a4a34"
GREY_COAT, BLUEC = "#4a5260", "#3d4a7a"
POUT = {}


def sky(h, *cols): return vgrad(0, 0, W, h, *cols)
def raw(s, o=None): return s


def rot(inner, a, x, y): return f'<g transform="rotate({a} {x} {y})">{inner}</g>'


def bumps(y, col, seed, n=14, r0=40, r1=90, w=W):
    r = R(seed); b = rect(0, y, w, H - y + 5, col)
    for i in range(n):
        b += ell(i * w / (n - 1) + r.uniform(-30, 30), y + 6, r.uniform(r0, r1), r.uniform(r0, r1) * .6, col)
    return b


def birch(x, base, h, seed=1, leaf=("#7a9a50", "#8fae5c", "#678546"), lean=0, fol=1.0):
    r = R(seed); w = max(6, h * .035)
    b = path(f"M{x-w} {base} L{x-w*.6+lean} {base-h*.7} L{x+w*.6+lean} {base-h*.7} L{x+w} {base} Z", "#ece6d6")
    for _ in range(int(h / 22)):
        yy = base - r.uniform(.05, .65) * h
        b += rect(x - w + lean * (base - yy) / (h * .7) * .9, yy, w * r.uniform(.7, 1.4), max(3, w * .35), "#3a3430")
    for k in range(3):
        yy = base - h * (.5 + k * .1)
        b += path(f"M{x+lean*.8:.0f} {yy:.0f} Q{x+lean+r.uniform(-60,60)*h/300:.0f} {yy-h*.12:.0f} {x+lean+r.uniform(-90,90)*h/300:.0f} {yy-h*.22:.0f}", "none", "#d8d0bc", w * .35)
    for _ in range(int(20 * fol)):
        b += ell(x + lean + r.uniform(-.2, .2) * h, base - h * .8 + r.uniform(-.17, .17) * h, r.uniform(.06, .11) * h, r.uniform(.04, .08) * h, r.choice(leaf), op(.93))
    return b


def wheel(x, y, r, col="#4a3020"):
    b = circ(x, y, r, "none", f'stroke="{col}" stroke-width="{max(4,r*.12):.0f}"') + circ(x, y, r * .14, col)
    for k in range(8):
        a = k * math.pi / 4
        b += line(x, y, x + math.cos(a) * r, y + math.sin(a) * r, col, max(2, r * .06))
    return b


def tarantass(x, y, s=1.0, flip=1, pax=(("#3a3f55", "#d8c9a8"), ("#5a6a4a", "#d8c9a8")), driver=True, horsecol="#6a3c24"):
    """Horse at 0, carriage behind (to the left). Feet of the horse at y."""
    b = horse(0, 0, 1, 1, horsecol)
    b += path("M-40 -150 Q60 -330 150 -150", "none", "#c08a3a", 9) + circ(55, -250, 9, GOLD)
    b += line(-70, -100, -260, -78, "#3a2518", 9)
    # carriage
    b += wheel(-300, -58, 58) + wheel(-560, -64, 64)
    b += path("M-640 -136 L-250 -136 L-236 -86 L-630 -86 Z", "#2e3a52") + rect(-640, -150, 400, 16, "#c9a24c", 4)
    b += path("M-640 -150 C-660 -240 -650 -270 -636 -290 L-600 -290 L-600 -150 Z", "#2e3a52")
    for i, (coat, cap) in enumerate(pax):
        b += man(-470 - i * 110, -138, .55, 1, coat=coat, hair=BROWN, style="short", sit=True, trousers="#2a2a34", arm=[(10, 50), (30, 70)])
    if driver:
        b += man(-175, -136, .5, 1, coat="#7a3a30", hair="#2a2018", style="short", beard=("#5a3a24", 40), sit=True, trousers="#2a2a34", arm=[(24, 50), (50, 20)])
        b += line(-150, -150, -60, -160, "#3a2518", 5)
    return g(b, x, y, s, flip)


def hen(x, y, s=1.0, flip=1, col="#a8603a"):
    b = ell(0, -26, 24, 17, col) + path("M-22 -30 L-40 -50 L-18 -42 Z", "#6a3a22") + circ(22, -46, 9, col) + path("M31 -46 l10 4 l-10 3 Z", OCHRE) + path("M18 -56 l4 -8 l4 8 l4 -8 l2 8 Z", "#c4432e")
    b += line(-4, -12, -6, 0, OCHRE, 3) + line(8, -12, 10, 0, OCHRE, 3)
    return g(b, x, y, s, flip)


def cow(x, y, s=1.0, flip=1, col="#a08060"):
    b = ell(0, -62, 62, 30, col) + ell(60, -80, 20, 16, col) + path("M-60 -70 q-26 20 -22 44", "none", col, 5)
    for lx in (-44, -22, 30, 50): b += line(lx, -40, lx, 0, col, 7)
    b += path("M70 -94 l-6 -16 M78 -94 l6 -14", "none", "#ece6d6", 4) + ell(-6, -78, 36, 12, "#00000020")
    return g(b, x, y, s, flip)


def hut(x, y, s=1.0, lean=0, wall_="#b8a27c", roof="#c8a85a"):
    b = rect(-90, -90, 180, 90, wall_) + path("M-120 -86 L-60 -150 L60 -150 L120 -86 Z", roof) + rect(-20, -74, 36, 34, "#3a3430") + rect(40, -64, 26, 26, "#3a3430") + rect(-70, 0, 140, 8, "#00000030")
    b += path("M-120 -86 L-90 -96 M120 -86 L90 -96", "none", "#a08848", 6)
    return rot(g(b, x, y, s), lean, x, y)


def manor(x, y, s=1.0, lit=False, wall_="#e8d9ae", roof="#5a7a4a", verandah=True):
    b = rect(-300, -190, 600, 190, wall_) + path("M-330 -186 L-230 -290 L230 -290 L330 -186 Z", roof)
    for dx in (-250, -170, 110, 190):
        b += rect(dx, -140, 44, 70, "#ffd27a" if lit else "#56627a") + line(dx + 22, -140, dx + 22, -70, wall_, 4) + line(dx, -105, dx + 44, -105, wall_, 4)
    if verandah:
        b += rect(-130, -190, 260, 190, "#d6c490") + path("M-160 -190 L0 -250 L160 -190 Z", "#f4ead0") + rect(-160, -196, 320, 12, "#f4ead0")
        b += rect(-120, -150, 240, 150, "#4a3a34" if not lit else "#a8803a")
        for dx in (-150, -75, 0, 75, 150): b += rect(dx - 8, -190, 16, 190, "#f4ead0")
        b += rect(-170, -8, 340, 14, "#c8b888") + rect(-190, 6, 380, 10, "#b8a878")
    return g(b, x, y, s)


def figure_tiny(x, y, s, col, hat=None):
    return g(path("M-10 -80 Q0 -96 10 -80 L14 -30 L-14 -30 Z", col) + circ(0, -92, 9, SKIN) + rect(-9, -30, 7, 30, col) + rect(2, -30, 7, 30, col), x, y, s)


def kneel(x, y, s=1.0, flip=1, col="#4a4a50", scarf="#d8d0bc", hair="#d8d4cc", man_=False, lean=1.0):
    b = ell(0, -10, 72, 22, col) + path(f"M-50 -20 C-56 -90 -30 -120 {-6*lean:.0f} -140 L{26*lean:.0f} -140 C{44*lean:.0f} -100 {40*lean:.0f} -50 30 -20 Z", col)
    b += path(f"M{10*lean:.0f} -140 Q{50*lean:.0f} -120 {70*lean:.0f} -90", "none", col, 20) + circ(72 * lean, -86, 10, SKIN)
    b += circ(14 * lean, -170, 24, SKIN) + (path(f"M{-12*lean:.0f} -166 C{-14*lean:.0f} -206 {44*lean:.0f} -206 {40*lean:.0f} -164 C{30*lean:.0f} -182 {0} -184 {-12*lean:.0f} -166 Z", hair) if man_ else path(f"M{-12*lean:.0f} -160 C{-20*lean:.0f} -212 {48*lean:.0f} -212 {42*lean:.0f} -160 L{36*lean:.0f} -140 L{-6*lean:.0f} -140 Z", scarf))
    return g(b, x, y, s, flip)


def greyhound(x, y, s=1.0, flip=1, col="#9a9a98"):
    b = ell(0, -26, 52, 22, col) + path("M40 -40 C70 -40 78 -22 62 -14 C50 -8 36 -10 30 -20 Z", col) + path("M60 -34 l22 8 l-6 8 Z", "#7a7a78") + path("M-44 -24 C-80 -20 -80 -2 -60 -4", "none", col, 8) + circ(66, -30, 3, INK)
    b += path("M52 -48 l-6 -10 l14 4 Z", "#7a7a78")
    return g(b, x, y, s, flip)


def books_shelf(x, y, w, h, seed=2, rows=5):
    r = R(seed); b = rect(x, y, w, h, "#3a2418", 4)
    rh = (h - 20) / rows
    for k in range(rows):
        yy = y + 10 + k * rh; cx = x + 10
        b += rect(x + 6, yy + rh - 6, w - 12, 6, "#26160e")
        while cx < x + w - 26:
            bw = r.uniform(12, 24); bh = rh - 10 - r.uniform(0, 18)
            b += rect(cx, yy + rh - 6 - bh, bw, bh, r.choice(["#7a3a2a", "#3a4a5a", "#8a6a3a", "#4a5a3a", "#a08a5a", "#5a3a4a"]))
            cx += bw + 1
    return b


def mist(y, seed, n=6, col="#f0e8e0", o=.35):
    r = R(seed); b = ""
    for _ in range(n):
        b += ell(r.uniform(0, W), y + r.uniform(-30, 40), r.uniform(240, 520), r.uniform(20, 46), col, op(f"{r.uniform(o*.5,o):.2f}"))
    return b


def road(pts, col="#c8aa78"): return path(pts, col)


def save(name, body, w=W, h=H, vig=True):
    open(f"art/{name}.svg", "w", encoding="utf-8").write(svg(body, w, h, vig)); print("wrote", name)



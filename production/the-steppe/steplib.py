#!/usr/bin/env python3
"""Drawing helpers for the illustrations of The Steppe (1600x900): skies, the steppe, roads, carts, huts, fires and the people of the story.
Built on artlib.py (flat-colour figures). The people look the same everywhere: Yegorushka a small boy in a red shirt and a hat with a peacock feather;
Father Christopher a small old man with long hair in a grey caftan and a top hat; Kuzmichov clean-shaven with spectacles and a straw hat; Deniska young, fair, in a cap;
Panteley a thin old man with a white beard and a brown felt hat, barefoot; Dymov fair and curly in a white shirt; Vasya with a rag round his jaw; Kiryukha black-bearded;
Emelyan in a rust coat with a lump under his eye; Stepka a young Ukrainian in a long shirt; Moisei thin in a black frock coat with a black beard; Solomon short, red-haired."""
import math
import artlib
from artlib import *
import artlib as _al

def _m(*a, **k):
    return _al.man(*a, **k)


HY = 520          # horizon

SKY = {"day": ("#86b4da", "#f4e8c2"), "noon": ("#a6c2d8", "#f7f0d6"), "dawn": ("#5c6ea4", "#f8b676"), "sunrise": ("#7a8cb8", "#fbc884"), "dusk": ("#3e4474", "#ef8f5a"),
       "evening": ("#6a7cac", "#f2c68a"), "night": ("#080b28", "#2a3566"), "storm": ("#23252f", "#6e6272"), "grey": ("#80848e", "#bab4a6"), "dark": ("#1a1c2c", "#40425a")}


def sky(kind="day", h=HY + 60):
    return vgrad(0, 0, W, h, *SKY[kind])


def stars(seed, n=90, h=HY - 20):
    r = R(seed)
    return "".join(circ(r.uniform(0, W), r.uniform(0, h), r.uniform(1.2, 3.2), "#f4efe0", op(f"{r.uniform(.4, 1):.2f}")) for _ in range(n))


def sun(x, y, r=60, col="#fff2b8", halo=.5):
    return glow(x, y, r * 6, "#ffd890", halo) + circ(x, y, r, col)


def moon(x, y, r=60, col="#f4ecd0", red=False):
    c = "#d8503c" if red else col
    return glow(x, y, r * 5, c, .35) + circ(x, y, r, c)


def cloud(x, y, s=1.0, col="#ffffff", o=.75):
    b = ell(0, 0, 150, 34, col) + ell(-70, -22, 70, 34, col) + ell(40, -34, 84, 42, col) + ell(110, -8, 60, 26, col)
    return g(b, x, y, s, 1, op(o))


def clouds(seed, n=5, y0=60, y1=300, col="#ffffff", o=.7):
    r = R(seed)
    return "".join(cloud(r.uniform(0, W), r.uniform(y0, y1), r.uniform(.5, 1.1), col, o) for _ in range(n))


def dark_clouds(seed, n=6, y0=20, y1=330, col="#1c1c28"):
    r = R(seed)
    b = ""
    for _ in range(n):
        x, y, s = r.uniform(-100, W + 100), r.uniform(y0, y1), r.uniform(1.4, 2.6)
        b += g(ell(0, 0, 220, 70, col) + ell(-110, -40, 120, 60, col) + ell(80, -60, 150, 70, col), x, y, s, 1, op(".92"))
    return b


def steppe(hy=HY, c1="#c4a860", c2="#8a7840", far="#a99cba", seed=1, tuft="#7a6a34", hills=True, n=60):
    """Distant lilac hills, the steppe ground and some tufts of grass."""
    b = ""
    if hills:
        b += hill(hy - 10, far, seed, 18) + hill(hy + 4, shade(far, .9), seed + 7, 12)
    b += vgrad(0, hy + 6, W, H - hy - 6, c1, c2) + tufts(seed + 3, hy + 40, H - 20, n, tuft)
    return b


def shade(col, k):
    c = col.lstrip("#")
    v = [int(c[i:i + 2], 16) for i in (0, 2, 4)]
    return "#" + "".join(f"{max(0, min(255, int(x * k))):02x}" for x in v)


def road(hy=HY, vx=800, w=560, col="#cdb682", rut="#a68e5c"):
    b = path(f"M{vx - 18} {hy + 6} L{vx + 18} {hy + 6} L{vx + w} {H} L{vx - w} {H} Z", col)
    b += path(f"M{vx - 6} {hy + 6} L{vx + w * .12:.0f} {H} L{vx + w * .04:.0f} {H} L{vx - 10} {hy + 6} Z", rut, e=op(.5))
    b += path(f"M{vx + 6} {hy + 6} L{vx - w * .12:.0f} {H} L{vx - w * .04:.0f} {H} L{vx + 10} {hy + 6} Z", rut, e=op(.5))
    return b


def kurgan(x, y, s=1.0, col="#9a8a54"):
    return g(path("M-190 0 C-120 -80 -60 -96 0 -98 C60 -96 120 -80 190 0 Z", col), x, y, s)


def stone_baba(x, y, s=1.0):
    return g(rect(-18, -110, 36, 110, "#8a867c", 6) + circ(0, -122, 18, "#8a867c") + path("M-18 -70 L18 -70", "none", "#6a665c", 3), x, y, s)


def poplar(x, y, s=1.0, col="#3f6a3a"):
    return g(path("M-4 0 L4 0 L5 -60 L-5 -60 Z", "#4a3424") + ell(0, -200, 36, 150, col) + ell(-8, -230, 20, 110, "#4c7a44"), x, y, s)


def willow(x, y, s=1.0):
    b = path("M-10 0 L-4 -150 L10 -150 L16 0 Z", "#4a3a28")
    for k in range(9):
        a = -80 + k * 20
        b += path(f"M{a * .2:.0f} -150 Q{a:.0f} -260 {a * 1.5:.0f} -60", "none", "#5a8a4a", 12, op(.85))
    b += ell(0, -190, 120, 56, "#5a8a4a")
    return g(b, x, y, s)


def mill(x, y, s=1.0, flip=1, rot=20):
    b = path("M-40 0 L-26 -130 L26 -130 L40 0 Z", "#cdbf9a") + path("M-34 -130 L0 -170 L34 -130 Z", "#6a4a34")
    w = ""
    for k in range(4):
        a = rot + 90 * k
        w += f'<g transform="rotate({a} 0 -140)">' + rect(-4, -140, 8, 118, "#5a4a34") + rect(6, -246, 30, 100, "#efe6d0", 2) + '</g>'
    return g(b + w, x, y, s, flip)


def pole(x, y, s=1.0):
    return g(rect(-4, -230, 8, 230, "#4a3a2c") + rect(-26, -226, 52, 6, "#4a3a2c") + circ(-22, -230, 4, "#d0d8e0") + circ(22, -230, 4, "#d0d8e0"), x, y, s)


def telegraph(x0, y0, x1, y1, n=8):
    b = ""
    for i in range(n):
        t = i / (n - 1)
        px, py = x0 + (x1 - x0) * t, y0 + (y1 - y0) * t
        b += pole(px, py, .35 + (1 - t) * 1.1) if False else ""
    return b


def wheel(x, y, r=60, col="#5a4028"):
    b = circ(x, y, r, "none", f'stroke="{col}" stroke-width="10"') + circ(x, y, 10, col)
    b += "".join(line(x, y, x + r * math.cos(math.radians(a)), y + r * math.sin(math.radians(a)), col, 5) for a in range(0, 360, 45))
    return b


def bale(x, y, w=150, h=120, col="#e8e0cc"):
    b = rect(x, y, w, h, col, 22) + line(x + w * .3, y, x + w * .3, y + h, "#8a7a5a", 4) + line(x + w * .7, y, x + w * .7, y + h, "#8a7a5a", 4)
    b += path(f"M{x + 14} {y + 26} q{w * .2:.0f} -14 {w * .4:.0f} 0 M{x + w * .5:.0f} {y + 22} q{w * .2:.0f} 12 {w * .4:.0f} -2", "none", "#c8bea4", 4)
    return b


def wagon(x, y, s=1.0, flip=1, bales=3, boy=False):
    """A cart loaded with bales of wool; (x, y) = ground under the middle."""
    b = rect(-150, -150, 300, 26, "#6a4a30", 4)
    b += bale(-140, -270, 140, 120) + bale(0, -270, 140, 120)
    if bales > 2:
        b += bale(-70, -378, 150, 110, "#efe8d4")
    b += wheel(-90, -56, 56) + wheel(96, -56, 56) + path("M150 -138 L250 -110", "none", "#5a4028", 9)
    return g(b, x, y, s, flip)


def britchka(x, y, s=1.0, flip=1, box=True):
    b = path("M-150 -120 L150 -120 L130 -60 L-130 -60 Z", "#4a3a2e") + rect(-150, -150, 300, 30, "#5a4636", 4)
    b += rect(-60, -214, 120, 70, "#6a5240", 6) + rect(-70, -222, 140, 12, "#3a2c22", 4)
    b += wheel(-90, -52, 52) + wheel(98, -52, 52, "#4a3424") + path("M150 -100 L290 -84", "none", "#4a3424", 9) + path("M150 -90 L290 -74", "none", "#4a3424", 9)
    b += rect(-170, -130, 24, 40, "#8a8a90", 4)
    return g(b, x, y, s, flip)


def bay_pair(x, y, s=1.0, flip=1, col="#7a4224"):
    return g(horse(0, 0, 1, 1, col) + horse(64, -26, .92, 1, shade(col, .85)), x, y, s, flip)


def fire(x, y, s=1.0, o=1.0):
    b = glow(0, -50, 300, "#ffb04a", .55 * o)
    b += path("M-34 0 C-44 -40 -10 -52 -16 -92 C10 -64 38 -40 34 0 Z", "#e8602a") + path("M-20 0 C-26 -26 -4 -34 0 -62 C16 -40 26 -22 20 0 Z", "#ffb23a") + path("M-8 0 C-10 -14 0 -18 2 -32 C10 -18 10 -8 8 0 Z", "#fff0a0")
    b += line(-44, 4, 40, -6, "#3a2418", 8) + line(-40, -6, 44, 4, "#3a2418", 8)
    return g(b, x, y, s)


def kettle(x, y, s=1.0):
    return g(path("M-40 0 C-50 -40 -36 -70 -26 -74 L26 -74 C36 -70 50 -40 40 0 Z", "#2a2a30") + line(-30, -74, 0, -110, "#2a2a30", 5) + line(30, -74, 0, -110, "#2a2a30", 5) + ell(0, -74, 28, 7, "#5a5a60"), x, y, s)


def cross(x, y, s=1.0, lean=8):
    return g(f'<g transform="rotate({lean} 0 0)">' + rect(-7, -170, 14, 170, "#4a3622") + rect(-46, -140, 92, 12, "#4a3622") + '</g>', x, y, s)


def hut(x, y, s=1.0, roof="#c8b27a", wall_="#e8dfc8", lit=False, door=True):
    b = rect(-120, -110, 240, 110, wall_) + path("M-146 -108 L-100 -190 L100 -190 L146 -108 Z", roof)
    b += rect(-84, -84, 40, 36, "#ffcf7e" if lit else "#5a6a82") + rect(44, -84, 40, 36, "#ffcf7e" if lit else "#5a6a82")
    if door:
        b += rect(-16, -76, 32, 76, "#4a3024")
    b += rect(-120, -14, 240, 14, "#c0b496")
    return g(b, x, y, s)


def church(x, y, s=1.0):
    b = rect(-90, -120, 180, 120, "#f1ecde") + path("M-100 -118 L0 -170 L100 -118 Z", "#4a6a8a") + rect(-26, -300, 52, 190, "#f1ecde") + path("M-34 -298 L0 -380 L34 -298 Z", "#3a5a7a")
    b += rect(-12, -270, 24, 40, "#3a3a44") + line(0, -380, 0, -410, "#d9b050", 5) + line(-12, -396, 12, -396, "#d9b050", 5) + rect(-14, -64, 28, 64, "#5a3a2a") + circ(0, -140, 14, "#5a6a82")
    return g(b, x, y, s)


def well(x, y, s=1.0):
    b = rect(-50, -60, 100, 60, "#8a7a62") + rect(-56, -70, 112, 14, "#6a5a46") + rect(-4, -230, 8, 170, "#4a3a2c") + line(-4, -226, 150, -300, "#4a3a2c", 9) + line(150, -300, 150, -170, "#3a2a1c", 3) + rect(138, -170, 24, 28, "#6a5a46", 4)
    b += line(-4, -226, -120, -190, "#4a3a2c", 9) + rect(-136, -190, 26, 20, "#7a7a80", 3)
    return g(b, x, y, s)


def grass_snake(x, y, s=1.0):
    return g(path("M0 0 q20 -20 40 0 t40 0 t40 0 t40 0", "none", "#5a6a3a", 10) + circ(160, -2, 8, "#5a6a3a") + circ(164, -4, 2, INK), x, y, s)


def lightning(x, y, s=1.0, col="#f6f4ff"):
    return glow(x, y + 120 * s, 260 * s, "#d8e4ff", .45) + g(path("M0 0 L-24 90 L8 96 L-30 200 L40 80 L8 74 L26 0 Z", col), x, y, s)


def tumbleweed(x, y, s=1.0):
    return g("".join(f'<ellipse cx="0" cy="0" rx="26" ry="26" fill="none" stroke="#8a7440" stroke-width="3" transform="rotate({a})"/>' for a in range(0, 180, 30)), x, y, s)


def bird(x, y, s=1.0, col="#2a2a30"):
    return g(path("M-24 4 Q-10 -14 0 0 Q10 -14 24 4", "none", col, 4), x, y, s)


def bustard(x, y, s=1.0, flip=1):
    b = ell(0, -50, 56, 28, "#b8a680") + path("M40 -60 L70 -110 L84 -108 L66 -52 Z", "#cbb890") + circ(80, -112, 12, "#e0d0a8") + path("M90 -112 L110 -108 L90 -104 Z", "#d9b050") + ell(-20, -52, 36, 18, "#6a5a3c")
    b += line(-6, -26, -6, 0, "#d9b050", 6) + line(14, -26, 14, 0, "#d9b050", 6) + path("M-56 -56 L-90 -44 L-52 -40 Z", "#8a7a56")
    return g(b, x, y, s, flip)


def gun(x, y, s=1.0, flip=1):
    return g(line(0, 0, 180, -30, "#2a2418", 8) + path("M-40 12 L10 -4 L14 8 L-34 22 Z", "#6a4a2a"), x, y, s, flip)


def lamp_icon(x, y, s=1.0):
    return glow(x, y, 160 * s, "#ff9a4a", .5) + g(rect(-18, -22, 36, 8, "#9a6a28") + path("M-12 -14 L12 -14 L8 8 L-8 8 Z", "#c82a2a") + path("M0 -40 C8 -30 4 -26 0 -22 C-4 -26 -8 -32 0 -40 Z", "#ffd04a"), x, y, s)


def window2(x, y, w, h, sky_=("#8aa8c8", "#e8dcc0"), frame="#4a3424"):
    b = rect(x - 10, y - 10, w + 20, h + 20, frame, 4) + vgrad(x, y, w, h, *sky_)
    b += line(x + w / 2, y, x + w / 2, y + h, frame, 8) + line(x, y + h / 2, x + w, y + h / 2, frame, 8)
    return b


def room(col="#a89870", floor=("#6a4a34", "#2a1a12"), fy=640, stripe=None, lit=False, dark=False):
    b = rect(0, 0, W, fy, col)
    if stripe:
        b += "".join(rect(x, 0, 10, fy, stripe, 0, op(.4)) for x in range(20, W, 80))
    b += rect(0, fy - 60, W, 60, "#00000026") + rect(0, fy - 66, W, 8, "#00000038")
    b += vgrad(0, fy, W, H - fy, *floor) + "".join(line(800 + (x - 800) * .5, fy, x, H, "#000", 3, op(.25)) for x in range(-600, 2300, 140))
    if dark:
        b += rect(0, 0, W, H, "#0a0610", 0, op(.35))
    return b


def table2(x, y, w=500, h=150, col="#5a3e2a", cloth=None):
    b = rect(x - w / 2, y, w, 22, col, 5) + rect(x - w / 2 + 20, y + 22, 18, h, shade(col, .8)) + rect(x + w / 2 - 38, y + 22, 18, h, shade(col, .8))
    if cloth:
        b += path(f"M{x - w / 2 - 6} {y} L{x + w / 2 + 6} {y} L{x + w / 2 - 10} {y + 60} L{x - w / 2 + 10} {y + 60} Z", cloth)
    return b


def bed(x, y, s=1.0, col="#7a5a3a", cover="#9a4a3a"):
    return g(rect(-170, -80, 340, 20, col, 6) + rect(-170, -150, 22, 150, col) + rect(150, -110, 22, 110, col) + rect(-150, -118, 300, 52, cover, 14) + ell(-110, -128, 54, 20, "#efe8d6"), x, y, s)


def sofa(x, y, s=1.0, col="#6a4a3a", flip=1):
    return g(rect(-170, -90, 340, 60, col, 12) + rect(-170, -180, 340, 100, shade(col, 1.1), 16) + rect(-190, -120, 36, 100, col, 12) + rect(154, -120, 36, 100, col, 12) + rect(-160, -30, 20, 30, "#2a1a12") + rect(140, -30, 20, 30, "#2a1a12"), x, y, s, flip)


def stool(x, y, s=1.0, col="#5a3e2a"):
    return g(rect(-40, -80, 80, 14, col, 4) + rect(-34, -66, 10, 66, col) + rect(24, -66, 10, 66, col), x, y, s)


# ------------------------------------------------------------------ the people
def _hat_top(sh):
    hy = sh - 40
    return rect(-12, hy - 62, 36, 40, "#17141c", 3) + rect(-24, hy - 26, 60, 8, "#17141c", 3)


def _hat_felt(sh):
    hy = sh - 40
    return path(f"M-10 {hy-24} L0 {hy-70} L26 {hy-70} L34 {hy-24} Z", "#6e4c34") + rect(-18, hy - 28, 60, 8, "#5a3c28", 3)


def _hat_straw(sh):
    hy = sh - 40
    return ell(6, hy - 24, 44, 9, "#d8c07a") + path(f"M-14 {hy-24} Q6 {hy-62} 30 {hy-24} Z", "#e4cc86")


def _cap(sh):
    hy = sh - 40
    return path(f"M-16 {hy-18} Q8 {hy-54} 30 {hy-18} Z", "#44505c") + rect(24, hy - 20, 24, 6, "#2e3640", 2)


def _hat_boy(sh):
    hy = sh - 40
    return ell(6, hy - 20, 38, 8, "#33383e") + path(f"M-12 {hy-20} Q6 {hy-52} 26 {hy-20} Z", "#3a4048") + path(f"M12 {hy-44} Q40 {hy-90} 60 {hy-66}", "none", "#2f8a8a", 4) + circ(60, hy - 66, 7, "#2a6ac0")


def _specs(sh):
    hy = sh - 40
    return circ(18, hy - 4, 11, "none", 'stroke="#c8c8d0" stroke-width="3"') + circ(40, hy - 6, 11, "none", 'stroke="#c8c8d0" stroke-width="3"')


def _rag(sh):
    hy = sh - 40
    return path(f"M-16 {hy-22} L20 {hy-40} L26 {hy+30} L-8 {hy+34} Z", "#e4e0d4", e=op(.9)) + path(f"M-10 {hy-22} L6 {hy-44}", "none", "#e4e0d4", 6)


def _lump(sh):
    hy = sh - 40
    return circ(20, hy + 14, 7, "#c88a74")


def _two(*fs):
    return lambda sh: "".join(f(sh) for f in fs)


def yegor(x, y, s=1.0, flip=1, **k):
    k.setdefault("coat", "#c8342c")
    k.setdefault("trousers", "#4a4a5a")
    return g(man(0, 0, 1, 1, hair="#5a3a24", style="short", wide=.95, extra=_hat_boy, **k), x, y, s * .54, flip)


def christopher(x, y, s=1.0, flip=1, hat=True, **k):
    k.setdefault("coat", "#8a8a88")
    return man(x, y, s * .9, flip, **{**dict(hair="#d8d8d0", style="long", beard=("#ecece4", 46), wide=.82, tall=.96, trousers="#4a4a4e", extra=_hat_top if hat else None), **k})


def kuzmichov(x, y, s=1.0, flip=1, **k):
    k.setdefault("coat", "#4a4a52")
    return man(x, y, s, flip, **{**dict(hair="#5a4a3a", style="short", wide=.85, tall=1.05, extra=_two(_hat_straw, _specs)), **k})


def deniska(x, y, s=1.0, flip=1, **k):
    k.setdefault("coat", "#5a6a8a")
    return man(x, y, s * .98, flip, **{**dict(hair="#d8b068", style="short", wide=.95, extra=_cap), **k})


def panteley(x, y, s=1.0, flip=1, **k):
    k.setdefault("coat", "#a08a68")
    return man(x, y, s * .88, flip, **{**dict(hair="#e8e8e0", style="short", beard=("#f0f0e8", 66), wide=.72, tall=1.0, trousers="#7a6a54", extra=_hat_felt), **k})


def dymov(x, y, s=1.0, flip=1, **k):
    k.setdefault("coat", "#ece4d2")
    return man(x, y, s * 1.04, flip, **{**dict(hair="#d8b062", style="short", wide=1.15, tall=1.04, trousers="#3a3a4a"), **k})


def vasya(x, y, s=1.0, flip=1, **k):
    k.setdefault("coat", "#8a8272")
    return man(x, y, s * .98, flip, **{**dict(hair="#6a5a48", style="short", wide=.7, tall=1.08, extra=_rag), **k})


def kiryukha(x, y, s=1.0, flip=1, **k):
    k.setdefault("coat", "#6a5238")
    return man(x, y, s * .88, flip, **{**dict(hair="#18141a", style="short", beard=("#18141a", 60), wide=1.12, tall=.9, trousers="#4a4440"), **k})


def emelyan(x, y, s=1.0, flip=1, **k):
    k.setdefault("coat", "#a2582c")
    return man(x, y, s * .96, flip, **{**dict(hair="#9a6a44", style="short", beard=("#9a6a44", 28), wide=.9, extra=_lump), **k})


def stepka(x, y, s=1.0, flip=1, **k):
    k.setdefault("coat", "#d8d0bc")
    return man(x, y, s * .86, flip, **{**dict(hair="#7a5a38", style="short", wide=.8, trousers="#3a4a7a"), **k})


def moisei(x, y, s=1.0, flip=1, **k):
    k.setdefault("coat", "#1c1c20")
    return man(x, y, s * 1.04, flip, **{**dict(hair="#101014", style="short", beard=("#101014", 64), wide=.7, tall=1.08, trousers="#e8e4d8"), **k})


def solomon(x, y, s=1.0, flip=1, **k):
    k.setdefault("coat", "#6a5a46")
    return man(x, y, s * .86, flip, **{**dict(hair="#b8582a", style="bald", wide=.7, tall=.92, trousers="#5a5a64"), **k})


def rosa(x, y, s=1.0, flip=1, **k):
    k.setdefault("dress", "#a83a3a")
    return woman(x, y, s, flip, hair="#1c1418", style="long", wide=1.6, **k)


def countess(x, y, s=1.0, flip=1, **k):
    k.setdefault("dress", "#17141c")
    def hatc(sh):
        return ell(8, sh - 66, 52, 10, "#d8c07a") + path(f"M-12 {sh-66} Q8 {sh-100} 34 {sh-66} Z", "#e4cc86")
    return g(woman(0, 0, 1, 1, hair="#17120e", style="bun", **k) + hatc(-252), x, y, s * 1.04, flip)


def granny(x, y, s=1.0, flip=1, **k):
    k.setdefault("dress", "#6a5a4a")
    return woman(x, y, s * .86, flip, hair="#cfcfc8", style="scarf", tilt=6, wide=.95, **k)


def konstantin(x, y, s=1.0, flip=1, **k):
    k.setdefault("coat", "#f0ece0")
    return man(x, y, s * 1.04, flip, **{**dict(hair="#6a4a2c", style="short", wide=.76, tall=1.12, trousers="#e8e4d6"), **k})


def varlamov(x, y, s=1.0, flip=1, **k):
    k.setdefault("coat", "#8a8a88")
    def capv(sh):
        hy = sh - 40
        return path(f"M-14 {hy-18} Q8 {hy-50} 30 {hy-18} Z", "#f4f2ea") + rect(22, hy - 20, 22, 6, "#d8d6cc", 2)
    return man(x, y, s * .86, flip, **{**dict(hair="#d0d0cc", style="short", beard=("#d0d0cc", 26), wide=.85, tall=.9, extra=capv), **k})


def nastasya(x, y, s=1.0, flip=1, **k):
    k.setdefault("dress", "#5a4a6a")
    return woman(x, y, s * .95, flip, hair="#a8a29a", style="scarf", wide=1.4, **k)


def katya(x, y, s=1.0, flip=1, **k):
    return g(woman(0, 0, 1, 1, "#d8d0a8", "#6a4a2c", "short"), x, y, s * .52, flip)


def tit(x, y, s=1.0, flip=1):
    b = ell(0, -76, 34, 38, "#e8e0cc") + circ(4, -134, 26, "#d4a584") + path("M-20 -146 C-10 -168 22 -166 28 -144 C14 -154 -8 -152 -20 -140 Z", "#8a6a44")
    b += line(-14, -40, -14, 0, "#d4a584", 11) + line(14, -40, 14, 0, "#d4a584", 11)
    b += circ(12, -138, 2.6, INK) + path("M14 -122 q8 4 14 0", "none", "#8a5a44", 3)
    return g(b, x, y, s * 1.2, flip)


def dog(x, y, s=1.0, flip=1, col="#ece6d8"):
    b = ell(0, -52, 52, 26, col) + circ(56, -76, 22, col) + path("M66 -88 L84 -70 L66 -66 Z", shade(col, .8)) + circ(64, -82, 3, INK) + "".join(rect(a, -40, 12, 40, col, 4) for a in (-40, -20, 24, 40))
    b += path("M-52 -62 q-24 -18 -14 -40", "none", col, 9)
    return g(b, x, y, s, flip)


def hen(x, y, s=1.0, flip=1, col="#c8683a"):
    return g(ell(0, -26, 22, 16, col) + circ(18, -44, 9, col) + path("M26 -46 L38 -42 L26 -40 Z", "#e8b030") + path("M18 -54 q4 -10 8 0", "none", "#c82a2a", 4) + path("M-22 -30 L-36 -42 L-26 -22 Z", shade(col, .7)) + line(0, -12, 0, 0, "#d8a030", 3), x, y, s, flip)


def sheep(x, y, s=1.0, flip=1):
    b = ell(0, -46, 44, 30, "#efe8d6") + circ(46, -56, 15, "#3a3028") + "".join(line(a, -22, a, 0, "#3a3028", 6) for a in (-26, -10, 14, 28))
    return g(b, x, y, s, flip)


def shepherd(x, y, s=1.0, flip=1):
    return man(x, y, s * .96, flip, hair="#9a9a92", style="short", beard=("#bcbcb4", 36), coat="#6a5a42", trousers="#4a4036", wide=.9, extra=lambda sh: path(f"M-14 {sh-56} Q8 {sh-96} 32 {sh-56} Z", "#4a3a2e"))


def horse_rider(x, y, s=1.0, flip=1, col="#7a4a2a", rider=None):
    b = horse(0, 0, 1, 1, col)
    if rider:
        b += g(rider(0, 0, 1, 1, sit=True), 0, -140, .8)
    return g(b, x, y, s, flip)

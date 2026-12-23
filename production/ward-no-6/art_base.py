#!/usr/bin/env python3
"""Ward No. 6: the people, the rooms and the small things used by make_art.py. Flat colour figures; the same people look the same everywhere:
Dr Ragin huge, heavy, bearded, red-nosed, a brown frock-coat and a soft shirt; Gromov thin and pale, dark hair, the blue hospital dressing-gown;
Nikita short, square and scowling, a dark soldier's coat, a pipe; Mikhail Averyanich stout, grey side-whiskers, a green military coat;
Khobotov tall, dark, high boots and a peaked cap; Sergei Sergeich small, stout, clean-shaven, black suit and white tie; Dariushka a woman in a headscarf;
Moiseika small, curly black hair, a nightcap, bare feet. Violence is never drawn: the beating and the death are shown only as shadows, doors and light."""
import math
import artlib
from artlib import *

GOWN, GOWN2 = "#4a6a96", "#3c5882"


def ragin(x, y, s=1.0, flip=1, **k):
    k.setdefault("coat", "#5a4a3c")
    return man(x, y, s, flip, hair="#6a5a4a", style="short", beard=("#6a5a4a", 70), wide=1.3, tall=1.08, shirt="#e0d8c8", **k)


def gromov(x, y, s=1.0, flip=1, **k):
    k.setdefault("coat", GOWN)
    return man(x, y, s, flip, hair="#2a2018", style="short", wide=.8, tall=1.02, shirt="#e8e4d8", **k)


def nikita(x, y, s=1.0, flip=1, **k):
    k.setdefault("coat", "#4a4a3a")
    return man(x, y, s, flip, hair="#2a2a2a", style="short", moust="#7a4a3a", wide=1.25, tall=.9, trousers="#2a2a26", **k)


def mikhail(x, y, s=1.0, flip=1, **k):
    k.setdefault("coat", "#3c4c3c")
    return man(x, y, s, flip, hair="#cfcfc8", style="short", beard=("#cfcfc8", 44), wide=1.25, tall=1.0, **k)


def khobotov(x, y, s=1.0, flip=1, **k):
    k.setdefault("coat", "#2e3a48")
    return man(x, y, s, flip, hair="#161616", style="short", tall=1.12, wide=.95, trousers="#1c1c20", **k)


def sergei(x, y, s=1.0, flip=1, **k):
    k.setdefault("coat", "#1e1e26")
    return man(x, y, s, flip, hair="#cfcfcf", style="bald", wide=1.2, tall=.88, shirt="#fafafa", **k)


def dariushka(x, y, s=1.0, flip=1, **k):
    k.setdefault("dress", "#7a5a4a")
    return woman(x, y, s, flip, hair="#6a4a2a", style="scarf", wide=1.1, **k)


def moiseika(x, y, s=1.0, flip=1, **k):
    k.setdefault("coat", "#a2a2aa")
    return man(x, y, s, flip, hair="#141414", style="short", beard=("#141414", 36), tall=.8, wide=.85, **k)


def sorter(x, y, s=1.0, flip=1, **k):
    k.setdefault("coat", GOWN2)
    return man(x, y, s, flip, hair="#e2c47a", style="short", tall=.86, wide=.78, **k)


def peasant(x, y, s=1.0, flip=1, **k):
    k.setdefault("coat", GOWN2)
    return man(x, y, s, flip, hair="#7a6a5a", style="bald", wide=1.75, tall=.92, **k)


def official(x, y, s=1.0, flip=1, coat="#2c2c38", hair="#8a7a6a", **k):
    return man(x, y, s, flip, coat=coat, hair=hair, style="short", **k)


def pipe(x, y, s=1.0):
    return g(rect(0, 0, 38, 7, "#3a2418", 3) + circ(40, -4, 9, "#3a2418") + glow(44, -22, 24, "#d8d0c0", .4), x, y, s)


def cot(x, y, s=1.0, blanket="#7a7a82", flip=1):
    return g(rect(-150, -80, 300, 20, "#2e2824", 4) + rect(-150, -130, 10, 130, "#2e2824") + rect(140, -100, 10, 100, "#2e2824") + rect(-140, -110, 280, 36, "#cfc8b8", 10)
             + path("M-30 -104 C10 -128 100 -128 140 -104 L140 -74 L-30 -74 Z", blanket) + ell(-100, -118, 36, 14, "#e4dfd0"), x, y, s, flip)


def bars(x, y, w, h, sky=("#9ab0c4", "#d8dcd0"), n=5, night=False, moon=None):
    b = rect(x - 16, y - 16, w + 32, h + 32, "#241c18", 4) + vgrad(x, y, w, h, *sky)
    if moon:
        b += glow(x + moon[0], y + moon[1], 150, "#fff0c0", .5) + circ(x + moon[0], y + moon[1], 34, "#f6ecc8")
    b += "".join(rect(x + (i + 1) * w / (n + 1) - 5, y - 6, 10, h + 12, "#16110f") for i in range(n)) + rect(x - 6, y + h * .45, w + 12, 10, "#16110f") + rect(x - 24, y + h + 16, w + 48, 16, "#3a2c24")
    return b


def ward(night=False, moonwin=False, beds=True, win=True, seed=2):
    """The long ward: dirty blue walls, a sooty ceiling, a grey splintery floor."""
    b = rect(0, 0, W, 90, "#2a2420") + wall("#4e6376", "#44586a", "#4a4036", 640)
    b += "".join(circ(70 + i * 190, 40 + (i % 3) * 10, 70, "#1e1a18", op(.5)) for i in range(9))
    if win:
        sky = ("#0c1230", "#2a3260") if night else ("#a8bccc", "#dcdcd0")
        b += bars(1130, 130, 280, 330, sky, 4, moon=(190, 90) if moonwin else None)
    b += rect(0, 590, W, 60, "#00000028")
    if beds:
        b += cot(280, 800, 1.1, "#7a7a84") + cot(640, 790, 1.0, "#6a6a74") + cot(940, 790, 1.0, "#7a7a84")
    if night:
        b += rect(0, 0, W, H, "#0a0a1c", e=op(.35))
    return b


def fence_nails(x0, x1, y, h=170):
    b = rect(x0, y, x1 - x0, h, "#7a7a76") + "".join(rect(x, y, 3, h, "#5a5a56") for x in range(int(x0), int(x1), 44))
    b += "".join(path(f"M{x} {y} l-9 -22 l18 0 Z", "#3a3a3a") for x in range(int(x0) + 20, int(x1), 44))
    return b


def burdock(seed, x0, x1, y0, y1, n=40):
    r = R(seed)
    b = ""
    for _ in range(n):
        x, y = r.uniform(x0, x1), r.uniform(y0, y1)
        b += ell(x, y, r.uniform(34, 70), r.uniform(22, 40), r.choice(["#4a6a3a", "#3a5a30", "#5a7a40", "#2e4a2c"]), f'transform="rotate({r.uniform(-30, 30):.0f} {x:.0f} {y:.0f})"')
    return b


def annex(x, y, s=1.0, night=False):
    """The small one-storey annex in the hospital yard: rusty roof, broken chimney, rotten porch, barred windows."""
    wc = "#a89c84" if not night else "#5a5448"
    b = rect(-330, -170, 660, 170, wc) + path("M-370 -166 L-290 -250 L290 -250 L370 -166 Z", "#8a4a32") + rect(150, -330, 50, 100, "#7a6a5a") + path("M150 -330 L172 -350 L200 -334 L190 -326 L160 -322 Z", "#7a6a5a")
    for dx in (-260, -150, 100, 210):
        b += rect(dx, -130, 62, 76, "#2a2a30" if not night else "#ffc873") + "".join(rect(dx + 10 + i * 14, -130, 4, 76, "#16110f") for i in range(4))
    b += rect(-40, -120, 70, 120, "#4a3428") + rect(-60, -10, 110, 12, "#5a4a3a") + rect(-40, 4, 80, 10, "#4a3c30")
    b += "".join(path(f"M{x} -170 l8 18 l-14 6 Z", "#6a5a4a") for x in (-250, -170, 60, 190))
    return g(b, x, y, s)


def lamp_post(x, y, s=1.0):
    return g(rect(-5, -200, 10, 200, "#2a2422") + path("M-22 -200 L22 -200 L14 -240 L-14 -240 Z", "#3a3430") + glow(0, -220, 160, "#ffc873", .5), x, y, s)


def snowfall(seed, n=90, col="#ffffff"):
    r = R(seed)
    return "".join(circ(r.uniform(0, W), r.uniform(0, H), r.uniform(1.5, 4), col, op(f"{r.uniform(.4, .9):.2f}")) for _ in range(n))


def snowground(y, h=H):
    return vgrad(0, y, W, h - y, "#e6ecf6", "#aab6cc") + "".join(ell(x, y + 14, 200, 22, "#f6f9fd", op(.8)) for x in range(0, W, 260))


def town_house(x, y, s=1.0, wall_="#cdbd9c", roof="#7a4a3a", lit=False, floors=2):
    b = rect(-170, -150 * floors, 340, 150 * floors, wall_) + path(f"M-190 {-150 * floors + 2} L-120 {-150 * floors - 70} L120 {-150 * floors - 70} L190 {-150 * floors + 2} Z", roof)
    for f in range(floors):
        for dx in (-120, -30, 60):
            b += rect(dx, -125 - 150 * f, 56, 78, "#ffc873" if lit else "#4a5266") + line(dx + 28, -125 - 150 * f, dx + 28, -47 - 150 * f, wall_, 4)
    b += rect(-26, -88, 52, 88, "#4a3024")
    return g(b, x, y, s)


def picture_frame(x, y, w, h, col="#c79a4a"):
    return rect(x, y, w, h, col, 4)


def paperlet(x, y, w=70, h=50, rot=0):
    return f'<g transform="translate({x} {y}) rotate({rot})">' + rect(0, 0, w, h, "#efe6d2", 3, 'stroke="#c8bc9c" stroke-width="2"') + "".join(line(8, 12 + i * 11, w - 8, 12 + i * 11, "#5a4a3a", 2, op(.5)) for i in range(int((h - 14) / 11))) + "</g>"


def books(x, y, n=8, seed=3, w=900):
    r = R(seed)
    b = ""
    cx = x
    for _ in range(n * 3):
        bw, bh = r.uniform(18, 34), r.uniform(60, 120)
        if cx + bw > x + w:
            break
        b += rect(cx, y - bh, bw, bh, r.choice(["#6a2a2a", "#2a4a6a", "#3a5a3a", "#7a5a2a", "#4a3a5a", "#8a7a5a"]), 2)
        cx += bw + 2
    return b


def study(night=True, seed=7):
    """Ragin's study: warm panelled wall, shelves of books, a desk with a green-shaded lamp."""
    b = wall("#5a4a3a", "#4e3e30", "#2e2018", 650) + rect(0, 80, W, 8, "#2a1c14")
    for k, yy in enumerate((200, 340, 480)):
        b += rect(60, yy, 920, 12, "#2a1a10") + books(80, yy, seed=seed + k, w=880)
    b += rect(1050, 120, 300, 360, "#0c1230", 4) + rect(1050, 120, 300, 360, "none", e='stroke="#2a1a10" stroke-width="14"') + "".join(circ(1100 + (i * 83) % 240, 160 + (i * 61) % 280, 2.2, "#f0ecd8") for i in range(14))
    return b


def desk(x, y, w=760):
    return rect(x - w / 2, y, w, 22, "#3a2616", 4) + rect(x - w / 2 + 20, y + 22, 30, 160, "#2a1a10") + rect(x + w / 2 - 50, y + 22, 30, 160, "#2a1a10") + rect(x - w / 2 + 40, y + 22, w - 80, 70, "#3a2616")


def green_lamp(x, y, s=1.0):
    return glow(x, y - 90 * s, 380 * s, "#d8f0a0", .35) + g(ell(0, 0, 30, 7, "#8a6a30") + rect(-5, -70, 10, 70, "#b58a42") + path("M-42 -118 L42 -118 L26 -66 L-26 -66 Z", "#2e7a4a") + ell(0, -66, 26, 6, "#fff0b0"), x, y, s)


def decanter(x, y, s=1.0):
    return g(path("M-12 0 L12 0 L10 -50 L5 -64 L5 -86 L-5 -86 L-5 -64 L-10 -50 Z", "#cfe0e8", e=op(.85)) + rect(-6, -90, 12, 8, "#6a3a1a"), x, y, s)


def mug(x, y, s=1.0):
    return g(rect(-14, -26, 28, 26, "#b8bcc4", 3) + path("M14 -20 q14 2 -2 14", "none", "#b8bcc4", 4), x, y, s)


def icon_corner(x, y, s=1.0):
    return g(rect(-70, -250, 140, 200, "#4a3220", 4) + rect(-56, -236, 112, 172, "#8a6a2a") + circ(0, -170, 36, "#d8b878") + rect(-22, -134, 44, 66, "#a83a3a") + glow(0, -30, 120, "#ffc873", .5) + path("M-14 -40 l14 24 l14 -24 Z", "#c79a4a") + rect(-3, -50, 6, 24, "#ffd04a"), x, y, s)


def tray_bottle(x, y, s=1.0):
    return g(rect(-12, -70, 24, 70, "#2a4a30", 4) + rect(-6, -86, 12, 18, "#2a4a30") + rect(-14, -50, 28, 22, "#e8dcb8"), x, y, s)


def silhouette(fn, *a, **k):
    """A person as a flat dark shape (for shadow and suggestion)."""
    return f'<g opacity=".92" style="filter:brightness(0.18)">' + fn(*a, **k) + "</g>"


def sofa(x, y, w=380, col="#5a2e34", flip=1):
    return g(rect(-w / 2, -150, w, 120, col, 22) + rect(-w / 2 - 22, -118, 52, 118, col, 18) + rect(w / 2 - 30, -118, 52, 118, col, 18) + rect(-w / 2 + 20, -60, w - 40, 56, "#6e3a40", 14), x, y, 1, flip)


def room(col="#8a8460", stripe="#7c7656", lit=False, night=False, win=True, seed=1, rugcol="#5a2a3c", curtain="#6a3040"):
    b = wall(col, stripe, "#3a251c", 640)
    if win:
        b += window(1090, 100, 300, 360, ("#0e1230", "#2a2c58") if night else ("#aebcc8", "#dce0dc"), rain=False, seed=seed, curtain=curtain, garden=not night)
    b += frame(160, 150, 210, 160, "#5a4a60") + frame(430, 170, 150, 120, "#4a5a50") + rug(760, 830, 700, rugcol)
    if lit:
        b += glow(800, 420, 620, "#ffc873", .35)
    return b


def pug(x, y, s=1.0, flip=1):
    """A town dog (barking, running)."""
    b = ell(0, -34, 44, 20, "#9a8458") + circ(46, -52, 17, "#8a7448") + path("M54 -66 L66 -52 L54 -48 Z", "#4a3a24") + circ(52, -56, 2.5, INK) + "".join(rect(a, -26, 8, 28, "#8a7448", 3) for a in (-34, -18, 16, 30))
    b += path("M-44 -44 q-22 -14 -10 -30", "none", "#8a7448", 6) + path("M60 -46 l22 -6", "none", "#c04a4a", 3)
    return g(b, x, y, s, flip)


def lying(fn, x, y, s=1.0, flip=1, **k):
    """A figure lying on its back/side: head to the left (flip=-1: to the right), feet at (x, y) on the right. y = the top of the sofa or bed."""
    return f'<g transform="translate({x} {y}) scale({-flip} 1) rotate(-90) scale({s})">' + fn(0, 0, 1, 1, **k) + "</g>"

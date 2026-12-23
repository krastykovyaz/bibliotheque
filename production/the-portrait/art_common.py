#!/usr/bin/env python3
"""Shared drawing pieces for the illustrations of The Portrait (1600x900, flat-colour figures; shadow and glow carry the uncanny).
People are kept the same everywhere: Chartkov (young: worn grey-brown coat, brown hair; later stout, fashionable blue-black tail-coat, gold chain),
Nikita (blue shirt), the dealer (small, grey frieze coat, grey beard), the professor (white beard, dark coat), the landlord (stout, moustache, worn coat),
the quarter-officer (green uniform, three-cornered hat), the lady (plum gown) and Lise (pale, lilac), the moneylender (very tall, wide red-brown Asiatic robe,
bronze face, heavy brows, eyes that glow), the painter B (black curls), the father (young: brown coat; later a monk: black cassock, white beard), the friend, the abbot."""
import math
import artlib
from artlib import *

BRONZE, BRONZE2 = "#b4824f", "#9a6c3e"
GLOWY = "#ffcf5a"


def tinted(fn, skin=BRONZE, skin2=BRONZE2):
    """Calls a figure function with another skin colour."""
    def w(*a, **k):
        old = artlib.SKIN, artlib.SKIN2
        artlib.SKIN, artlib.SKIN2 = skin, skin2
        try:
            return fn(*a, **k)
        finally:
            artlib.SKIN, artlib.SKIN2 = old
    return w


# ---------------------------------------------------------------- people
def chartkov(x, y, s=1.0, flip=1, rich=False, **k):
    if rich:
        k.setdefault("coat", "#1e2748")
        return man(x, y, s, flip, hair="#5a3a22", style="short", wide=1.22, moust=None, chain=True, **k)
    k.setdefault("coat", "#5a4e42")
    return man(x, y, s, flip, hair="#4a3220", style="short", wide=.9, tall=1.03, **k)


def nikita(x, y, s=1.0, flip=1, **k):
    k.setdefault("coat", "#3a58a0")
    return man(x, y, s, flip, hair="#8a6a38", style="short", wide=1.05, trousers="#2a2630", **k)


def professor(x, y, s=1.0, flip=1, **k):
    k.setdefault("coat", "#2c2a34")
    return man(x, y, s, flip, hair="#d4d4cf", style="short", beard=("#d8d8d2", 52), wide=1.05, **k)


def dealer(x, y, s=1.0, flip=1, **k):
    k.setdefault("coat", "#7e7a6c")
    return man(x, y, s, flip, hair="#6a6458", style="short", beard=("#8a8678", 34), wide=.95, tall=.88, **k)


def landlord(x, y, s=1.0, flip=1, **k):
    k.setdefault("coat", "#5c4a3a")
    return man(x, y, s, flip, hair="#6a5a4a", style="bald", moust="#6a5a4a", wide=1.4, tall=.96, **k)


def officer(x, y, s=1.0, flip=1, **k):
    k.setdefault("coat", "#2f4a3a")
    b = man(x, y, s, flip, hair="#4a3a2a", style="short", moust="#4a3a2a", wide=1.12, **k)
    hat = g(path("M-30 -318 Q12 -352 56 -316 L48 -306 Q10 -334 -22 -304 Z", "#1a1618") + path("M-28 -312 Q10 -338 52 -312", "none", "#c8a040", 4), x, y, s, flip)
    return b + hat


def lady(x, y, s=1.0, flip=1, **k):
    k.setdefault("dress", "#6a2c5a")
    return woman(x, y, s, flip, hair="#2a1c18", style="bun", wide=1.35, **k)


def lise(x, y, s=1.0, flip=1, **k):
    k.setdefault("dress", "#d8d0e4")
    return woman(x, y, s * .96, flip, hair="#d8b070", style="long", wide=.85, **k)


def moneylender(x, y, s=1.0, flip=1, eyes=True, **k):
    k.setdefault("coat", "#6a2a22")
    b = tinted(man)(x, y, s, flip, hair="#1c1416", style="bald", moust="#1c1416", wide=1.28, tall=1.2, trousers="#3a1a18", **k)
    tall = 1.2
    sh = -262 * tall
    extra = g(ell(8, sh - 66, 34, 12, "#8a7a5a") + path(f"M-24 {sh-64} Q8 {sh-96} 40 {sh-64} Z", "#8a7a5a") + path(f"M-8 {sh-50} L36 {sh-46}", "none", "#1c1416", 11), x, y, s, flip)
    if eyes:
        extra += g(glow(20, sh - 44, 70, GLOWY, .9) + circ(18, sh - 44, 6, "#fff3b0"), x, y, s, flip)
    return b + extra


def painter_b(x, y, s=1.0, flip=1, **k):
    k.setdefault("coat", "#4a3a54")
    return man(x, y, s, flip, hair="#161214", style="short", moust="#161214", wide=.95, tall=1.05, **k)


def father(x, y, s=1.0, flip=1, monk=False, **k):
    if monk:
        k.setdefault("coat", "#1a181c")
        k.setdefault("trousers", "#1a181c")
        return man(x, y, s, flip, hair="#ececea", style="long", beard=("#ececea", 76), wide=1.12, **k)
    k.setdefault("coat", "#6a4a34")
    return man(x, y, s, flip, hair="#3a2a1e", style="short", moust="#3a2a1e", wide=1.15, tall=1.02, **k)


def friend(x, y, s=1.0, flip=1, **k):
    k.setdefault("coat", "#8a4a38")
    return man(x, y, s, flip, hair="#3a2a1c", style="short", wide=1.15, tall=.97, **k)


def abbot(x, y, s=1.0, flip=1, **k):
    k.setdefault("coat", "#26262c")
    k.setdefault("trousers", "#26262c")
    b = man(x, y, s, flip, hair="#bcbcb8", style="long", beard=("#bcbcb8", 60), wide=1.1, **k)
    return b + g(rect(-24, -352, 62, 36, "#16161a", 6), x, y, s, flip)


def footman(x, y, s=1.0, flip=1, **k):
    k.setdefault("coat", "#7a2a30")
    return man(x, y, s, flip, hair="#4a3a2a", style="short", wide=1.0, tall=1.04, **k)


def grey_man(x, y, s=1.0, flip=1, col="#5a5a5e", **k):
    return man(x, y, s, flip, coat=col, trousers="#3a3a3e", hair="#6a6a6a", style="short", wide=.95, **k)


def grey_woman(x, y, s=1.0, flip=1, col="#6a6666", **k):
    return woman(x, y, s, flip, dress=col, hair="#8a8680", style="scarf", wide=1.1, **k)


def back_crowd(seed, x0, x1, y, n, s=1.0, cols=("#2a2630", "#3a2a2a", "#2a3038", "#4a3a30", "#262a2a", "#5a4a3a")):
    """Heads and shoulders seen from behind (a crowd), feet at y."""
    r = R(seed)
    b = ""
    for _ in range(n):
        cx = r.uniform(x0, x1)
        k = r.uniform(.85, 1.15) * s
        col = r.choice(cols)
        b += g(path("M-46 0 C-46 -80 -34 -110 0 -112 C34 -110 46 -80 46 0 Z", col) + rect(-10, -128, 20, 22, SKIN2) + ell(0, -150, 24, 28, r.choice(["#3a2a1c", "#6a4a2a", "#aaa8a0", "#1c1416", "#8a6a3a"])), cx, y, k)
    return b


# ---------------------------------------------------------------- things
def easel(x, y, s=1.0, canvas="#d9ccaa", flip=1, w=200, h=250):
    b = line(-w * .6, 0, -w * .15, -h - 60, "#4a2e1c", 12) + line(w * .6, 0, w * .15, -h - 60, "#4a2e1c", 12) + line(0, 0, 0, -h * .8, "#4a2e1c", 10)
    b += rect(-w / 2, -h - 40, w, h, canvas, 3) + rect(-w / 2 - 6, -h - 50, w + 12, 12, "#4a2e1c") + rect(-w / 2 - 6, -60, w + 12, 12, "#4a2e1c")
    return g(b, x, y, s, flip)


def canvas_lean(x, y, w, h, col, rot=0, e=""):
    return f'<g transform="rotate({rot} {x} {y})">' + rect(x, y - h, w, h, "#4a2e1c", 2) + rect(x + 8, y - h + 8, w - 16, h - 16, col, 1) + "</g>"


def plaster_hand(x, y, s=1.0):
    return g(path("M0 0 L-6 -56 L-4 -92 L6 -92 L10 -62 L16 -96 L26 -94 L22 -58 L34 -84 L42 -78 L30 -44 L40 -46 L36 -8 L20 0 Z", "#e8e2d4") + rect(-8, 0, 52, 10, "#cfc8b8"), x, y, s)


def bust(x, y, s=1.0, col="#ece6d8"):
    return g(rect(-36, -40, 72, 40, "#d8d0bc", 4) + path("M-40 -40 C-40 -80 -22 -96 0 -96 C22 -96 40 -80 40 -40 Z", col) + rect(-12, -112, 24, 24, col) + ell(2, -140, 28, 34, col) + circ(12, -144, 3, "#a09a8c"), x, y, s)


def candlestick(x, y, s=1.0, halo=True):
    return candle(x, y, s)


def gold_roll(x, y, s=1.0, rot=0):
    inner = rect(-70, -22, 140, 44, "#2f4a9a", 8) + ell(-70, 0, 12, 22, "#e8b838") + ell(70, 0, 12, 22, "#d8a428") + rect(-40, -12, 80, 24, "#f0e8d0", 3) + glow(-70, 0, 60, "#ffd870", .6)
    return f'<g transform="rotate({rot} {x} {y})">' + g(inner, x, y, s) + "</g>"


def coin_heap(x, y, s=1.0, w=360):
    r = R(int(x + y))
    b = path(f"M{-w/2} 0 C{-w*.4} -110 {-w*.15} -160 0 -160 C{w*.15} -160 {w*.4} -110 {w/2} 0 Z", "#c8962a") + glow(0, -90, w * .75, "#ffd870", .5)
    for _ in range(90):
        cx = r.uniform(-w * .42, w * .42)
        cy = -r.uniform(4, 150 * (1 - abs(cx) / (w * .5)) ** .8)
        b += ell(cx, cy, 18, 8, r.choice(["#f2c648", "#e0a834", "#ffe07a"]), op(.95)) + ell(cx, cy - 2, 12, 4, "#fff0a8", op(.5))
    return g(b, x, y, s)


def portrait_old(x, y, w=240, h=320, eyes=True, halo=True, frame_col="#7a5a2a"):
    """The portrait of the old man (top left corner at x, y): bronze face, wide Asiatic robe, eyes that look out."""
    cx, cy = x + w / 2, y + h * .38
    b = rect(x - 16, y - 16, w + 32, h + 32, frame_col, 6) + rect(x - 8, y - 8, w + 16, h + 16, "#caa04a", 4) + rect(x, y, w, h, "#1c1210")
    b += path(f"M{x} {y+h} L{x} {y+h*.78} C{x+w*.2} {y+h*.62} {x+w*.8} {y+h*.62} {x+w} {y+h*.78} L{x+w} {y+h} Z", "#5a2a1e")
    b += path(f"M{cx-w*.1} {y+h*.62} L{cx} {y+h*.78} L{cx+w*.1} {y+h*.62} Z", "#2a1612")
    b += ell(cx, cy, w * .26, h * .27, "#a97848") + path(f"M{cx-w*.26} {cy-h*.06} C{cx-w*.24} {cy-h*.3} {cx+w*.24} {cy-h*.3} {cx+w*.26} {cy-h*.06} C{cx+w*.2} {cy-h*.18} {cx-w*.2} {cy-h*.18} {cx-w*.26} {cy-h*.06} Z", "#241410")
    b += path(f"M{cx-w*.2} {cy-h*.1} L{cx-w*.04} {cy-h*.07}", "none", "#1a0e0a", 9) + path(f"M{cx+w*.04} {cy-h*.07} L{cx+w*.2} {cy-h*.1}", "none", "#1a0e0a", 9)
    b += path(f"M{cx-w*.04} {cy-h*.03} L{cx-w*.06} {cy+h*.08} L{cx+w*.02} {cy+h*.08}", "none", "#7a4e2e", 5) + path(f"M{cx-w*.1} {cy+h*.15} Q{cx} {cy+h*.18} {cx+w*.1} {cy+h*.15}", "none", "#3a1c14", 5)
    if eyes:
        for dx in (-.11, .11):
            ex = cx + w * dx
            if halo:
                b += glow(ex, cy - h * .015, w * .3, GLOWY, .85)
            b += ell(ex, cy - h * .015, w * .065, h * .035, "#f4ecd0") + circ(ex, cy - h * .015, w * .028, "#ffb830") + circ(ex, cy - h * .015, w * .012, "#201008")
    return b


def eyes_pair(x, y, s=1.0, col=GLOWY):
    return g(glow(-26, 0, 80, col, .9) + glow(26, 0, 80, col, .9) + ell(-26, 0, 17, 8, "#f6eed4") + ell(26, 0, 17, 8, "#f6eed4") + circ(-26, 0, 7, "#ffb830") + circ(26, 0, 7, "#ffb830") + circ(-26, 0, 3, "#201008") + circ(26, 0, 3, "#201008"), x, y, s)


def screen(x, y, s=1.0, col="#6a4a3a"):
    return g("".join(rect(i * 74 - 112, -280, 70, 280, col, 4) + rect(i * 74 - 104, -270, 54, 250, "#7a5a48", 3) for i in range(3)), x, y, s)


def sofa_poor(x, y, s=1.0, flip=1):
    return g(rect(-120, -60, 240, 44, "#4a3a2a", 6) + rect(-124, -110, 28, 94, "#3a2c20", 6) + rect(-110, -16, 14, 18, "#2a1e16") + rect(96, -16, 14, 18, "#2a1e16"), x, y, s, flip)


def bed_poor(x, y, s=1.0, flip=1):
    return g(rect(-150, -70, 300, 30, "#3a2a1e", 4) + rect(-150, -110, 14, 110, "#3a2a1e") + rect(136, -90, 14, 90, "#3a2a1e") + rect(-140, -100, 280, 36, "#cfc8b8", 10) + path("M-60 -96 C-20 -118 100 -118 136 -96 L136 -60 L-60 -60 Z", "#6a4a40") + ell(-100, -108, 36, 14, "#ece6d8"), x, y, s, flip)


def lantern_post(x, y, s=1.0, lit=True):
    b = rect(-5, -300, 10, 300, "#1e1a1e") + rect(-24, -340, 48, 44, "#2a2428", 4) + (rect(-16, -332, 32, 30, "#ffd27a", 3) + glow(0, -316, 150, "#ffc873", .6) if lit else rect(-16, -332, 32, 30, "#4a4a50", 3))
    return g(b, x, y, s)


def pane(x, y, w, h, col="#b8c4d0", cross=True, glow_col=None):
    b = rect(x - 8, y - 8, w + 16, h + 16, "#2a1a14", 3) + rect(x, y, w, h, col)
    if cross:
        b += line(x + w / 2, y, x + w / 2, y + h, "#2a1a14", 7) + line(x, y + h / 2, x + w, y + h / 2, "#2a1a14", 7)
    if glow_col:
        b += glow(x + w / 2, y + h / 2, max(w, h) * 1.2, glow_col, .45)
    return b


def starfield(seed, n=60, h=520, top="#0b0e26", bot="#2a2c58"):
    r = R(seed)
    return vgrad(0, 0, W, h, top, bot) + "".join(circ(r.uniform(0, W), r.uniform(0, h - 60), r.uniform(1.2, 2.8), "#f4efe0", op(f"{r.uniform(.4, 1):.2f}")) for _ in range(n))


def moon(x, y, r_=70, col="#f2e8cc"):
    return glow(x, y, r_ * 5, "#cfd8f0", .3) + circ(x, y, r_, col)


def facade(x, w, h, col, floors=4, lit=0, seed=1, roof=None, base=900):
    """A town house front, from the ground up (its top edge is at base-h)."""
    r = R(seed)
    top = base - h
    b = rect(x, top, w, h, col) + rect(x, top, w, 14, "#00000030") + (path(f"M{x-6} {top} L{x+w+6} {top} L{x+w} {top-16} L{x} {top-16} Z", roof) if roof else "")
    cols = max(2, int(w // 80))
    fh = h / floors
    for fl in range(floors):
        for c in range(cols):
            wx = x + 18 + c * (w - 36) / cols
            wy = top + 22 + fl * fh
            on = r.random() < lit
            b += rect(wx, wy, (w - 36) / cols - 18, fh - 40, "#ffcf7a" if on else "#2a2e44", 2) + (glow(wx + 20, wy + 20, 70, "#ffc873", .35) if on else "")
    return b


def street_row(seed, base=700, h0=420, cols=("#d8c8a0", "#c8a890", "#a8b0a0", "#d8b8a0", "#b8b4a8", "#c8c0a0"), lit=0.0, x0=-40, x1=1700):
    r = R(seed)
    b = ""
    x = x0
    while x < x1:
        w = r.choice([240, 280, 320, 360])
        b += facade(x, w, r.uniform(h0 * .8, h0 * 1.3), r.choice(cols), floors=r.choice([3, 4]), lit=lit, seed=int(x) + seed, roof="#3a3036", base=base)
        x += w
    return b


def cobbles(y, col1="#4a4a50", col2="#2a2a30"):
    return vgrad(0, y, W, H - y, col1, col2) + "".join(line(800 + (x - 800) * .5, y, x, H, "#00000040", 3) for x in range(-500, 2200, 150))


def hall(col="#d8cfae", floor="#7a6a52", seed=2, pillars=True, fy=640):
    """A tall formal hall: pale wall, pillars, a polished floor."""
    b = rect(0, 0, W, fy, col) + rect(0, fy - 40, W, 40, "#00000022") + vgrad(0, fy, W, H - fy, floor, "#3a2e22")
    if pillars:
        for px in (110, 520, 1080, 1490):
            b += rect(px - 38, 0, 76, fy, "#e8e2ca") + rect(px - 38, 0, 12, fy, "#ffffff40") + rect(px + 22, 0, 16, fy, "#00000022") + rect(px - 52, fy - 26, 104, 26, "#cfc7a8") + rect(px - 52, 0, 104, 30, "#cfc7a8")
    return b


def chandelier(x, y, s=1.0):
    b = line(0, -200, 0, 0, "#3a3030", 5) + ell(0, 0, 90, 14, "#c8a040") + ell(0, 24, 60, 10, "#c8a040") + "".join(rect(dx - 4, -26, 8, 26, "#f4efe2") + path(f"M{dx} -50 C{dx+10} -36 {dx+5} -28 {dx} -26 C{dx-6} -28 {dx-9} -36 {dx} -50 Z", "#ffd04a") for dx in (-80, -40, 0, 40, 80))
    return glow(x, y, 360 * s, "#ffd890", .38) + g(b, x, y, s)


def dust(seed, n=40, y0=0, y1=H, col="#f0e0b0", o=.25):
    r = R(seed)
    return "".join(circ(r.uniform(0, W), r.uniform(y0, y1), r.uniform(1.5, 3.5), col, op(f"{r.uniform(.08, o):.2f}")) for _ in range(n))


def shadow_figure(x, y, s=1.0, o=.55):
    """A huge dark shape of the moneylender thrown on a wall: cloak, hat and two faint eyes."""
    b = path("M-120 0 C-110 -200 -80 -420 -40 -520 C-20 -580 40 -580 60 -520 C100 -420 130 -200 150 0 Z", "#05030a", e=op(o)) + glow(-6, -470, 90, GLOWY, .35) + glow(34, -470, 90, GLOWY, .35)
    return g(b, x, y, s)


def vignette_dark(o=.55):
    return f'<rect width="{W}" height="{H}" fill="url(#vig)" opacity="{o}"/>'


def daub(x, y, w, h, kind, seed=1):
    """A picture-shop picture: gilt frame, a naive scene."""
    r = R(seed)
    b = rect(x, y, w, h, "#c8a040", 3) + rect(x + 8, y + 8, w - 16, h - 16, "#1e3a2a")
    if kind == "winter":
        b += rect(x + 8, y + 8, w - 16, h - 16, "#dfe8ee") + "".join(line(x + 20 + i * w / 5, y + h - 12, x + 24 + i * w / 5, y + h * .4, "#2a2a30", 4) for i in range(4))
    elif kind == "red":
        b += vgrad(x + 8, y + 8, w - 16, h - 16, "#7a1a14", "#e85a24") + rect(x + 8, y + h * .7, w - 16, h * .3 - 8, "#2a1a1a")
    elif kind == "peasant":
        b += rect(x + 8, y + 8, w - 16, h - 16, "#3a5a3a") + circ(x + w / 2, y + h * .4, w * .12, "#d8a888") + rect(x + w * .38, y + h * .5, w * .24, h * .4, "#8a4a38", 3)
    else:
        b += rect(x + 8, y + 8, w - 16, h - 16, "#c8a868") + "".join(rect(x + 14 + i * w / 5, y + h * .4, 22, h * .4, "#8a5a3a") for i in range(4)) + path(f"M{x+10} {y+h*.7} L{x+w-10} {y+h*.5} L{x+w-10} {y+h*.8} L{x+10} {y+h*.9} Z", "#b81c1c")
    return b


def cypress(x, base, h, col="#2f4a34"):
    return path(f"M{x} {base} C{x-h*.16:.0f} {base-h*.4:.0f} {x-h*.1:.0f} {base-h*.8:.0f} {x} {base-h} C{x+h*.1:.0f} {base-h*.8:.0f} {x+h*.16:.0f} {base-h*.4:.0f} {x} {base} Z", col)

#!/usr/bin/env python3
"""Shared drawing kit for The Enchanted Wanderer (1600x900 pictures). Import with:  from art_common import *
Everything of artlib.py (rect, circ, ell, path, line, g, op, vgrad, glow, svg, man, woman, child, horse, tree, hill, tufts, house, rain, table, lamp, candle, ...) plus the helpers
of the Garnet Bracelet (starsky, sea, sail, boat, cypress, pug, vine, paper, flowers) and THE CAST OF THIS BOOK (the same person looks the same everywhere):
 flyagin_young  tall, huge, broad (wide 1.3), thick dark wavy hair, hussar moustache; coachman's caftan (dark blue-grey, belt) or a postilion's jacket
 flyagin_old    the monk: the same giant, hair and moustache lead-grey, black cassock, a high black kolpak (cap) on the head  (use kolpak(...) with the same x,y,s,flip,tall)
 count          Count K.: elderly, stout, white whiskers, green-grey frock coat
 prince         the remount officer prince: slim, fair-brown hair, dark neat moustache, officer's grey-blue coat, ironic
 grusha         young gypsy singer: black hair (long style), red dress, yellow-gold shawl
 gypsy          a gypsy man: black hair, moustache, red shirt under a black waistcoat
 tatar          a steppe Tatar: bald/shaved head with a small dark skullcap (use tatar_cap), striped long robe (beshmet) in red/green/yellow, thin moustache; khan: richer robe, grey beard
 evgenia        Evgenia Semyonovna: gentle, brown hair bun, grey-blue dress
 magnetiser     the ruined nobleman, thin, black dress coat gone shiny, dark long hair
 priest/monk    priest: black or grey cassock, grey beard; the monastery monks: black cassock + kolpak
Build a picture as a function returning the SVG body string; write art/NAME.svg with  open(path,'w').write(svg(body))  (set artlib._ids[0] = 0 before each picture).
The people are drawn FACING RIGHT with their feet at (x, y); flip=-1 faces left. s = scale (1.0 is about 300 px tall). The picture is 1600 x 900: faces about 25-60 px wide give a good size."""
import math, os, random
import artlib
from artlib import *

def pug(x, y, s=1.0, flip=1):
    b = ell(0, -30, 30, 20, "#c8b080") + circ(30, -46, 17, "#9a8458") + path("M40 -52 L52 -44 L42 -40 Z", "#5a4a30") + circ(36, -50, 2.5, INK) + "".join(rect(a, -20, 8, 22, "#c8b080", 3) for a in (-18, -4, 14, 24))
    b += path("M-30 -36 q-14 -8 -8 -20", "none", "#9a8458", 5)
    return g(b, x, y, s, flip)


def specs(x, y, s=1.0, flip=1, hy=-294, hx=17):
    return g(circ(hx, hy, 11, "none", f'stroke="#c8c8d0" stroke-width="3"') + circ(hx + 24, hy - 2, 11, "none", f'stroke="#c8c8d0" stroke-width="3"'), x, y, s, flip)


def chair(x, y, s=1.0, col="#4a2e1c", flip=1):
    return g(rect(-40, -90, 80, 14, col, 5) + rect(-38, -76, 10, 76, col) + rect(28, -76, 10, 76, col) + rect(-42, -200, 12, 118, col, 5), x, y, s, flip)


def stick(x, y, s=1.0, flip=1):
    return g(line(0, 0, 8, -260, "#3a2a1c", 9) + rect(-8, -270, 26, 14, "#c8a050", 4), x, y, s, flip)


def trumpet(x, y, s=1.0, flip=1):
    return g(path("M0 0 L40 -14 L86 -34 L86 4 L40 8 Z", "#c89a46") + ell(88, -15, 8, 20, "#9a7230"), x, y, s, flip)


def starsky(seed, n=70, h=520, top="#0d1030", bot="#2a2c58"):
    r = R(seed)
    return vgrad(0, 0, W, h, top, bot) + "".join(circ(r.uniform(0, W), r.uniform(0, h - 60), r.uniform(1.2, 3), "#f4efe0", op(f"{r.uniform(.4, 1):.2f}")) for _ in range(n))


def sea(y, h=H, cols=("#2f78a8", "#1a4a78"), seed=3, foam=.5, calm=True):
    r = R(seed)
    b = vgrad(0, y, W, h - y, *cols)
    for i in range(26):
        yy = r.uniform(y + 8, h - 6)
        x = r.uniform(-40, W)
        L = r.uniform(40, 140) * (1 + (yy - y) / 200)
        b += path(f"M{x:.0f} {yy:.0f} q{L/4:.0f} {-6 if calm else -16} {L/2:.0f} 0 t{L/2:.0f} 0", "none", "#e8f2f8", 3, op(f"{foam * r.uniform(.4, 1):.2f}"))
    return b


def sail(x, y, s=1.0, col="#f2eee0"):
    return g(path("M0 0 L0 -150 L70 -10 Z", col) + path("M-6 0 L-6 -120 L-56 -6 Z", "#e2dccb") + path("M-50 0 L74 0 L56 16 L-34 16 Z", "#3a2a24") + line(0, 0, 0, -170, "#3a2a24", 4), x, y, s)


def boat(x, y, s=1.0, flip=1):
    return g(path("M-60 0 L60 0 L44 20 L-44 20 Z", "#6a3a2a") + line(0, 0, 0, -70, "#3a2a24", 4) + path("M0 -66 L34 -8 L0 -8 Z", "#e9e2d0"), x, y, s, flip)


def lighthouse(x, y, s=1.0, beam=False):
    b = path("M-30 0 L-18 -190 L18 -190 L30 0 Z", "#ece4d4") + rect(-26, -130, 52, 18, "#b8343a") + rect(-22, -60, 44, 18, "#b8343a") + rect(-24, -214, 48, 24, "#2a2430") + path("M-30 -214 L0 -250 L30 -214 Z", "#b8343a") + rect(-16, -208, 32, 14, "#ffd890")
    if beam:
        b += glow(0, -200, 200, "#ffe8a0", .6) + path("M0 -200 L1200 -300 L1200 -100 Z", "#ffe8a0", e=op(.18))
    return g(b, x, y, s)


def cypress(x, base, h, col="#2f4a34"):
    return path(f"M{x} {base} C{x-h*.16:.0f} {base-h*.4:.0f} {x-h*.1:.0f} {base-h*.8:.0f} {x} {base-h} C{x+h*.1:.0f} {base-h*.8:.0f} {x+h*.16:.0f} {base-h*.4:.0f} {x} {base} Z", col)


def dacha(x, y, s=1.0, lit=False, wall_="#e4d8b8", roof="#7a4a3a", veranda=True):
    b = rect(-250, -190, 500, 190, wall_) + path("M-280 -186 L-180 -290 L180 -290 L280 -186 Z", roof) + rect(-60, -330, 120, 46, wall_) + path("M-80 -326 L0 -372 L80 -326 Z", roof)
    for dx in (-200, -120, 60, 140, 200):
        b += rect(dx - 18, -160, 36, 76, "#ffcf7e" if lit else "#5a6a82") + line(dx, -160, dx, -84, wall_, 4)
    if veranda:
        b += rect(-96, -150, 150, 150, "#6a8a5a") + "".join(rect(-96 + i * 30, -150, 6, 150, "#3a5a3a") for i in range(6))
    b += rect(-80, -90, 40, 90, "#4a3024")
    return g(b, x, y, s)


def vine(seed, x0=0, x1=W, y0=0, y1=600):
    r = R(seed)
    b = ""
    for _ in range(90):
        b += ell(r.uniform(x0, x1), r.uniform(y0, y1), r.uniform(40, 80), r.uniform(26, 48), r.choice(["#3f5e34", "#56743c", "#34502c", "#6a8a44"]))
    for _ in range(14):
        x, y = r.uniform(x0 + 60, x1 - 60), r.uniform(y0 + 160, y1 - 40)
        b += line(x, y - 30, x, y, "#3a2a1c", 4) + "".join(circ(x + dx * 9 + (j % 2) * 4, y + j * 11, 11, "#2c1e3c") + circ(x + dx * 9 + (j % 2) * 4 - 3, y + j * 11 - 3, 3, "#6a5a88", op(.7)) for j, dx in enumerate((-1, 1, -1, 1, 0)))
    return b


def table_set(x, y, w=700):
    return table(x, y, w, 170, "#f2ede0")


def garnet_bracelet(x, y, s=1.0, rot=0):
    """The garnet bracelet seen from above: a thick gold band set with small old garnets, five big cabochons round a small green stone in the middle."""
    b = ell(0, 0, 150, 66, "none", f'stroke="#b8862e" stroke-width="30"') + ell(0, 0, 150, 66, "none", f'stroke="#e6b856" stroke-width="12" opacity=".8"')
    r = R(11)
    for i in range(34):
        a = i * 2 * math.pi / 34
        b += circ(150 * math.cos(a), 66 * math.sin(a), 8, "#7a1020") + circ(150 * math.cos(a) - 2, 66 * math.sin(a) - 2, 2.5, "#e86a7a", op(.8))
    for i in range(5):
        a = -math.pi / 2 + (i - 2) * .27
        cx, cy = 150 * math.cos(a), 66 * math.sin(a) - 4
        b += glow(cx, cy, 46, "#ff3a4a", .6) + circ(cx, cy, 17, "#8a0c20") + circ(cx - 4, cy - 5, 6, "#ff8a96", op(.85))
    b += circ(0, -66, 9, "#2e8a4a") + circ(-2, -68, 3, "#9af0b0", op(.8))
    return g(b, x, y, s, 1, f'transform="rotate({rot})"' if False else "")


def paper(x, y, w, h, rot=0, text=True, col="#f1ead6"):
    b = rect(0, 0, w, h, col, 3, 'stroke="#c8bc9c" stroke-width="2"')
    if text:
        b += "".join(line(12, 16 + i * 12, w - 12 - (i % 3) * 14, 16 + i * 12, "#5a4a3a", 2, op(.6)) for i in range(int((h - 20) / 12)))
    return f'<g transform="translate({x} {y}) rotate({rot})">{b}</g>'


def flowers(seed, x0, x1, y0, y1, n=60, cols=("#c8404c", "#e8a0c0", "#f4d870", "#a050a0", "#f0f0e8")):
    r = R(seed)
    return "".join(circ(r.uniform(x0, x1), r.uniform(y0, y1), r.uniform(7, 14), r.choice(cols)) for _ in range(n))


# ---------------------------------------------------------------- the pictures


# ---------------------------------------------------------------- the cast of The Enchanted Wanderer
def kolpak(x, y, s=1.0, flip=1, tall=1.0, col="#17141a"):
    """A monk's high black cap (kolpak), drawn at the head of a man() placed at the same x, y, s, flip, tall."""
    top = -140 * tall - 122 * tall - 40 - 36
    return g(path(f"M-22 {top+10:.0f} L-20 {top-34:.0f} Q6 {top-44:.0f} 32 {top-34:.0f} L30 {top+10:.0f} Z", col) + rect(-24, top + 4, 56, 8, "#2a2630"), x, y, s, flip)


def tatar_cap(x, y, s=1.0, flip=1, tall=1.0, col="#2a1c16"):
    top = -140 * tall - 122 * tall - 40 - 34
    return g(path(f"M-24 {top+16:.0f} Q4 {top-14:.0f} 34 {top+16:.0f} Z", col) + rect(-24, top + 12, 58, 7, "#c8a040"), x, y, s, flip)


def flyagin_young(x, y, s=1.0, flip=1, **k):
    k.setdefault("coat", "#38465a")
    return man(x, y, s, flip, hair="#2c2018", style="short", moust="#2c2018", wide=1.3, tall=1.05, **k)


def flyagin_old(x, y, s=1.0, flip=1, **k):
    k.setdefault("coat", "#16131a"); k.setdefault("trousers", "#16131a"); k.setdefault("shirt", "#16131a")
    return man(x, y, s, flip, hair="#8f939a", style="short", moust="#8f939a", wide=1.3, tall=1.05, **k) + kolpak(x, y, s, flip, 1.05)


def count(x, y, s=1.0, flip=1, **k):
    k.setdefault("coat", "#4a5a48")
    return man(x, y, s, flip, hair="#e6e2d8", style="short", beard=("#e6e2d8", 34), wide=1.25, tall=.97, **k)


def prince(x, y, s=1.0, flip=1, **k):
    k.setdefault("coat", "#4a5870")
    return man(x, y, s, flip, hair="#a07a50", style="short", moust="#2a1c14", wide=.92, tall=1.03, **k)


def grusha(x, y, s=1.0, flip=1, **k):
    k.setdefault("dress", "#b02a3a")
    return woman(x, y, s * .98, flip, hair="#14101a", style="long", **k)


def gypsy(x, y, s=1.0, flip=1, **k):
    k.setdefault("coat", "#7a2430")
    return man(x, y, s, flip, hair="#14101a", style="short", moust="#14101a", trousers="#1c1a22", **k)


def tatar(x, y, s=1.0, flip=1, **k):
    k.setdefault("coat", "#a8442c")
    return man(x, y, s, flip, hair="#2a1c16", style="bald", moust="#2a1c16", trousers="#3a4a3a", wide=1.1, **k) + tatar_cap(x, y, s, flip)


def khan(x, y, s=1.0, flip=1, **k):
    k.setdefault("coat", "#2c6a4c")
    return man(x, y, s, flip, hair="#d8d4c8", style="bald", beard=("#d8d4c8", 40), trousers="#5a2a2c", wide=1.15, **k) + tatar_cap(x, y, s, flip, col="#6a2a30")


def evgenia(x, y, s=1.0, flip=1, **k):
    k.setdefault("dress", "#7a8aa0")
    return woman(x, y, s, flip, hair="#6a4a30", style="bun", **k)


def magnetiser(x, y, s=1.0, flip=1, **k):
    k.setdefault("coat", "#1a1a20")
    return man(x, y, s, flip, hair="#2a2220", style="long", wide=.8, tall=1.04, **k)


def priest(x, y, s=1.0, flip=1, **k):
    k.setdefault("coat", "#2a2a30"); k.setdefault("trousers", "#2a2a30")
    return man(x, y, s, flip, hair="#b0aca4", style="long", beard=("#b0aca4", 50), wide=1.05, **k)


def monk(x, y, s=1.0, flip=1, **k):
    k.setdefault("coat", "#16131a"); k.setdefault("trousers", "#16131a")
    return man(x, y, s, flip, hair="#6a5a4a", style="short", beard=("#6a5a4a", 44), wide=.95, **k) + kolpak(x, y, s, flip)

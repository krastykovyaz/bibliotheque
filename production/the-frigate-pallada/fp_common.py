#!/usr/bin/env python3
"""Shared drawing code for the illustrations of The Frigate Pallada (1600x900, flat-colour figures after artlib): the cast, the frigate, the sea and sky, the common places.
Every picture module (art_1.py ... art_5.py) does  from fp_common import *.  The same person looks the same everywhere:
 goncharov(): the narrator, about 40, plump, receding dark-brown hair, side-whiskers, no beard; dark-blue frock coat (default) or, in the tropics, a white linen jacket (kind="white").
 unkovsky(): Captain Ivan Semyonovich Unkovsky, lean, grey side-whiskers, dark-green naval frock coat with gold epaulettes (the captain of the frigate).
 officer(): a naval officer (dark-green coat, brass buttons, peaked cap in hand optional); baron(): Baron Schlippenbach / young officer, fair; ded(): "the Grandfather", the old senior watch officer, grey beard.
 sailor(): a seaman (blue-and-white striped shirt, white trousers, round cap); faddeev(): Goncharov's servant Faddeev, round, sleepy, grey jacket and apron.
 englishman(): a gentleman of London in a black frock coat and top hat; englishwoman(); the consul / merchant: englishman(coat=...).  portuguese(): a Madeiran in white shirt and wide hat.
Places: sky_day/sky_dusk/sky_night, sea(), frigate() (a three-masted sailing frigate in profile; sails=True/False), deck(), cabin(), harbour_town(), lighthouse(), moon, stars."""
import math
import artlib
from artlib import *

NAVY = "#24402f"          # naval green coat
BRASS = "#d9b24c"


def goncharov(x, y, s=1.0, flip=1, kind="blue", **k):
    c = dict(coat="#27304a", trousers="#2a2a34", shirt="#efe9dc") if kind == "blue" else dict(coat="#f1ece0", trousers="#e8e2d2", shirt="#fbf8ef")
    if kind == "grey": c = dict(coat="#5a5a60", trousers="#3a3a42", shirt="#efe9dc")
    return man(x, y, s * 1.0, flip, **{**dict(hair="#4a3322", style="short", moust=None, wide=1.12, tall=1.0), **c, **k})


def unkovsky(x, y, s=1.0, flip=1, **k):
    return man(x, y, s * 1.03, flip, **{**dict(coat=NAVY, trousers="#1c1f2a", hair="#8d8a86", style="short", beard=None, wide=1.0, tall=1.03, chain=False), **k})


def officer(x, y, s=1.0, flip=1, **k):
    return man(x, y, s, flip, **{**dict(coat=NAVY, trousers="#1c1f2a", hair="#5a3c26", style="short", moust="#5a3c26", wide=.95), **k})


def baron(x, y, s=1.0, flip=1, **k):
    return man(x, y, s * .99, flip, **{**dict(coat=NAVY, trousers="#1c1f2a", hair="#d8b868", style="short", wide=.9, tall=1.03), **k})


def ded(x, y, s=1.0, flip=1, **k):
    return man(x, y, s * .97, flip, **{**dict(coat="#1f3a2a", trousers="#1c1f2a", hair="#b8b4ac", style="short", beard=("#b8b4ac", 46), wide=1.05), **k})


def sailor(x, y, s=1.0, flip=1, **k):
    return man(x, y, s * .98, flip, **{**dict(coat="#e8e8ec", trousers="#ece7d8", hair="#6a4a30", style="short", shirt="#3f5f9a", wide=.95), **k})


def faddeev(x, y, s=1.0, flip=1, **k):
    return man(x, y, s * .96, flip, **{**dict(coat="#7a7468", trousers="#3a3630", hair="#6a4c34", style="short", moust="#6a4c34", wide=1.2, apron=True), **k})


def englishman(x, y, s=1.0, flip=1, hat=True, **k):
    b = man(0, 0, 1.0, 1, **{**dict(coat="#1c1c22", trousers="#2a2a30", hair="#9a8870", style="short", beard=("#9a8870", 24), wide=1.0), **k})
    if hat:
        sh = -140 - 122
        b += rect(-14, sh - 100, 38, 38, "#15151a", 3) + rect(-22, sh - 66, 54, 8, "#15151a", 3)
    return g(b, x, y, s, flip)


def englishwoman(x, y, s=1.0, flip=1, **k):
    return woman(x, y, s, flip, **{**dict(dress="#5a4a6a", hair="#7a5a3a", style="bun", wide=1.25), **k})


def portuguese(x, y, s=1.0, flip=1, **k):
    b = man(0, 0, 1.0, 1, **{**dict(coat="#f0ebe0", trousers="#d8d2c0", hair="#2a1c14", style="short", moust="#2a1c14", shirt="#ffffff", wide=.95), **k})
    sh = -140 - 122
    b += ell(8, sh - 66, 56, 10, "#d8c07a") + ell(8, sh - 80, 26, 16, "#c9ad62")
    return g(b, x, y, s, flip)


# ---- cast of the Cape trip (blocks 6-14): one function per recurring person so that every artist draws the same face ----
def tint(b, skin="#8a5a3c", skin2="#744a30"):
    """Re-colours the skin of a figure (SKIN/SKIN2 of artlib) for dark-skinned people."""
    return b.replace(SKIN, skin).replace(SKIN2, skin2)


def posyet(x, y, s=1.0, flip=1, **k):
    """Lieutenant Konstantin Posyet: slim, dark hair, thin moustache, naval coat (a young officer with a brisk manner)."""
    return man(x, y, s * 1.0, flip, **{**dict(coat=NAVY, trousers="#1c1f2a", hair="#2a1c14", style="short", moust="#2a1c14", wide=.88, tall=1.02), **k})


def avvakum(x, y, s=1.0, flip=1, **k):
    """Father Avvakum, the ship's priest: black cassock, long brown hair, soft brown beard, a pectoral cross."""
    b = man(0, 0, 1.0, 1, **{**dict(coat="#1a1a20", trousers="#1a1a20", shirt="#1a1a20", hair="#5a4030", style="long", beard=("#6a4c34", 52), wide=1.12, chain=True), **k})
    return g(b, x, y, s * .98, flip)


def zelyony(x, y, s=1.0, flip=1, **k):
    """'Zelyony' (Зеленый), a stout cheerful travelling companion in a light-green summer coat who sleeps and sings."""
    return man(x, y, s * .97, flip, **{**dict(coat="#6f8f58", trousers="#c8c0a8", hair="#8a6a40", style="short", moust="#8a6a40", wide=1.25, shirt="#f1ece0"), **k})


def mr_ben(x, y, s=1.0, flip=1, **k):
    """Mr Ben, the English colonist: tall, strong, grey whiskers, a green frock coat, a broad straw hat."""
    b = man(0, 0, 1.0, 1, **{**dict(coat="#4d6b3c", trousers="#5a4a38", hair="#9a9488", style="short", beard=("#9a9488", 30), wide=1.1, tall=1.06), **k})
    sh = -140 * 1.06 - 122 * 1.06
    b += ell(8, sh - 62, 62, 10, "#d6c488") + ell(8, sh - 78, 28, 16, "#c8b274")
    return g(b, x, y, s, flip)


def vandyk(x, y, s=1.0, flip=1, **k):
    """Vandyk (Вандик), the Cape-coloured coachman: brown skin, a floppy felt hat, a patched coat (draw the long whip yourself)."""
    b = tint(man(0, 0, 1.0, 1, **{**dict(coat="#8a7a5a", trousers="#4a4036", hair="#1c1410", style="short", wide=1.0, shirt="#d8d0b8"), **k}))
    sh = -140 - 122
    b += ell(8, sh - 60, 56, 9, "#5a4a38") + ell(8, sh - 74, 26, 14, "#4a3c2c")
    return g(b, x, y, s * .96, flip)


def hottentot(x, y, s=1.0, flip=1, **k):
    """A Hottentot (Khoikhoi) labourer or servant: yellow-brown skin, a worn jacket and a battered hat."""
    b = tint(man(0, 0, 1.0, 1, **{**dict(coat="#9a8f6c", trousers="#6a5a44", hair="#14100c", style="short", wide=.95, shirt="#cfc7a8"), **k}), "#b88a5a", "#9a7048")
    sh = -140 - 122
    b += ell(8, sh - 58, 44, 8, "#6a5a44") + ell(8, sh - 70, 22, 12, "#5a4a38")
    return g(b, x, y, s * .94, flip)


def malay(x, y, s=1.0, flip=1, **k):
    """A Cape Malay: brown skin, a wide conical straw hat, a bright shirt."""
    b = tint(man(0, 0, 1.0, 1, **{**dict(coat="#c85a48", trousers="#efe6d0", hair="#14100c", style="short", wide=.92, shirt="#f4ecd8"), **k}), "#a8704a", "#8a5a3c")
    sh = -140 - 122
    b += path(f"M-48 {sh-48} L8 {sh-98} L64 {sh-48} Z", "#d9c07a")
    return g(b, x, y, s * .94, flip)


def dutch_farmer(x, y, s=1.0, flip=1, **k):
    """A Boer (Dutch) farmer of the Cape: broad, sunburnt, a dark jacket, a wide-brimmed felt hat."""
    b = man(0, 0, 1.0, 1, **{**dict(coat="#5a4a3a", trousers="#6a5c48", hair="#8a6a44", style="short", beard=("#8a6a44", 28), wide=1.3, shirt="#e8dfc8"), **k})
    sh = -140 - 122
    b += ell(8, sh - 60, 58, 10, "#6a5a44") + ell(8, sh - 76, 26, 16, "#5a4a38")
    return g(b, x, y, s, flip)


# ------------------------------------------------------------------ sky and sea
def sky_day(top="#7aa6d4", bot="#dcebf4", h=560):
    return vgrad(0, 0, W, h, top, bot)


def sky_dusk(h=560):
    return vgrad(0, 0, W, h, "#33375e", "#c0657a", "#f4b06a")


def sky_night(h=560, seed=4, n=70):
    r = R(seed)
    b = vgrad(0, 0, W, h, "#0b1030", "#1d2a58", "#3a4a7a")
    return b + "".join(circ(r.uniform(0, W), r.uniform(0, h * .8), r.uniform(1.2, 3), "#f4efe0", op(f"{r.uniform(.4, 1):.2f}")) for _ in range(n))


def cloud(x, y, s=1.0, col="#ffffff", o=.85):
    return g(ell(0, 0, 90, 26, col, op(o)) + ell(-50, -12, 50, 24, col, op(o)) + ell(30, -22, 56, 30, col, op(o)) + ell(80, -4, 50, 20, col, op(o)), x, y, s)


def sun(x, y, r=70, col="#fff2c0"):
    return glow(x, y, r * 3.2, "#ffe3a0", .5) + circ(x, y, r, col)


def moon(x, y, r=52):
    return glow(x, y, r * 3.5, "#dfe8ff", .5) + circ(x, y, r, "#f4f0e0") + circ(x + r * .3, y - r * .1, r * .85, "#ece8d8", op(.0))


def sea(y=560, c1="#2f5f8f", c2="#16345a", seed=7, waves=28, foam="#e8f0f8", h=None):
    r = R(seed)
    h = h or (H - y)
    b = vgrad(0, y, W, h, c1, c2)
    for _ in range(waves):
        x, yy = r.uniform(-40, W), r.uniform(y + 8, H - 10)
        l = 30 + (yy - y) * .22
        b += path(f"M{x:.0f} {yy:.0f} q{l/2:.0f} -{l*.28:.0f} {l:.0f} 0", "none", foam, 3, op(f"{r.uniform(.18, .55):.2f}"))
    return b


def swell(y, col, seed, amp=18):
    return hill(y, col, seed, amp)


# ------------------------------------------------------------------ the frigate
def frigate(x, y, s=1.0, flip=1, sails=True, sail_col="#efe6d0", hull="#1c1c22", stripe="#e6d9a0", flag=True, heel=0):
    """Three-masted frigate in profile, bow to the right; (x, y) = the waterline at the middle of the ship."""
    b = ""
    if sails:
        for mx, mh, sw in ((-150, 270, 96), (10, 330, 112), (170, 250, 90)):
            for k in range(3):
                top = -(mh - k * 80)
                b += path(f"M{mx-sw/2+k*4} {top} Q{mx} {top+10} {mx+sw/2-k*4} {top} L{mx+sw/2-k*8} {top+66} Q{mx} {top+78} {mx-sw/2+k*8} {top+66} Z", sail_col)
                b += path(f"M{mx-sw/2+k*4} {top} Q{mx} {top+10} {mx+sw/2-k*4} {top}", "none", "#9a8f78", 2)
        b += path("M210 -70 L330 -10 L214 -20 Z", sail_col) + path("M200 -150 L330 -22 L206 -60 Z", sail_col, e=op(.9))
    for mx, mh in ((-150, 290), (10, 350), (170, 270)):
        b += rect(mx - 3, -mh, 6, mh, "#3a2a1c")
        for k in range(3):
            b += rect(mx - 50 + k * 6, -mh + 4 + k * 80, 100 - k * 12, 4, "#3a2a1c")
    b += line(-150, -250, 280, -40, "#3a2a1c", 2) + line(10, -330, -250, -30, "#3a2a1c", 2) + line(10, -330, 280, -40, "#3a2a1c", 2)
    b += path("M-260 -40 L-240 18 L250 18 L300 -26 L330 -34 L300 -50 L-260 -56 Z", hull)
    b += path("M-256 -36 L300 -46 L296 -38 L-254 -26 Z", stripe)
    for px in range(-200, 220, 44):
        b += rect(px, -30, 14, 8, "#0a0a0e")
    b += rect(-262, -76, 70, 22, "#3a2a1c")
    if flag:
        b += path("M-150 -290 l0 -26 l40 8 l-40 18 Z", "#f4f4f6") + path("M-150 -286 l40 -8", "none", "#2a4aa0", 5)
    return g(b, x, y, s, flip, e=(f'transform-origin="{x} {y}"' if False else ""))


def distant_ship(x, y, s=.3, col="#efe6d0"):
    return g(path("M-40 0 L-30 10 L40 10 L52 -2 Z", "#2a2a30") + rect(-2, -60, 4, 60, "#4a3a2c") + path("M-34 -52 L30 -52 L26 -14 L-30 -14 Z", col) + path("M-24 -86 L22 -86 L20 -56 L-22 -56 Z", col), x, y, s)


# ------------------------------------------------------------------ places
def deck(horizon=470, wood="#9a7448", sea_col=("#2f5f8f", "#16345a")):
    """The deck of the frigate seen from the quarterdeck: planks in perspective, the rail, the sea beyond (no people)."""
    b = sea(horizon - 60, sea_col[0], sea_col[1], h=120) + rect(0, horizon - 10, W, H - horizon + 10, wood)
    for i in range(-8, 18):
        b += line(800 + (i - 5) * 30, horizon, 800 + (i - 5) * 150, H, "#6a4a2a", 3, op(.5))
    for k in range(7):
        yy = horizon + 30 + k * k * 11
        b += line(0, yy, W, yy, "#6a4a2a", 2, op(.25))
    b += rect(0, horizon - 40, W, 12, "#4a3320") + "".join(rect(x, horizon - 40, 8, 40, "#4a3320") for x in range(40, W, 110))
    return b


def cabin(wall_col="#8a6a44", floor="#4a3220", window_sea=True):
    b = rect(0, 0, W, 640, wall_col) + "".join(rect(0, y, W, 6, "#6a4a2c", 0, op(.7)) for y in range(60, 640, 80)) + rect(0, 640, W, 260, floor)
    b += rect(0, 636, W, 10, "#2e1e12")
    if window_sea:
        b += rect(1010, 130, 330, 250, "#5a3a22", 6) + rect(1030, 150, 290, 210, "#9fc2e0") + rect(1030, 255, 290, 105, "#2f5f8f") + rect(1170, 150, 10, 210, "#5a3a22") + rect(1030, 250, 290, 8, "#5a3a22")
    return b


def lantern(x, y, s=1.0):
    return g(glow(0, 0, 150, "#ffcf70", .55) + rect(-14, -26, 28, 44, "#2e2418") + rect(-10, -22, 20, 36, "#ffd978") + path("M-18 -26 L0 -42 L18 -26 Z", "#2e2418") + line(0, -42, 0, -70, "#2e2418", 4), x, y, s)


def lighthouse(x, y, s=1.0, lit=True):
    b = path("M-34 0 L-22 -230 L22 -230 L34 0 Z", "#e4dcc8") + rect(-30, -160, 60, 28, "#b0463a", 0) + rect(-24, -80, 48, 24, "#b0463a") + rect(-28, -250, 56, 20, "#2e2e36") + rect(-18, -300, 36, 50, "#ffe9a0" if lit else "#8a8a90") + path("M-26 -300 L0 -330 L26 -300 Z", "#2e2e36")
    if lit:
        b = glow(0, -275, 220, "#ffe9a0", .55) + b
    return g(b, x, y, s)


def rocks(seed, y, n=6, col="#4a4a50"):
    r = R(seed)
    return "".join(path(f"M{x:.0f} {y+30} L{x+r.uniform(10, 30):.0f} {y-r.uniform(20, 60):.0f} L{x+r.uniform(50, 90):.0f} {y-r.uniform(10, 40):.0f} L{x+r.uniform(100, 140):.0f} {y+30} Z", col) for x in (r.uniform(0, W - 150) for _ in range(n)))


def quay_houses(x0, x1, base, seed, cols=("#e8d8b8", "#d8c0a0", "#c8b090", "#e0cca8", "#b8a888"), roofs=("#8a4a38", "#6a4a3a", "#7a5a48")):
    r = R(seed)
    b, x = "", x0
    while x < x1:
        w, h = r.uniform(70, 130), r.uniform(70, 170)
        b += rect(x, base - h, w, h, r.choice(cols)) + path(f"M{x-6:.0f} {base-h:.0f} L{x+w/2:.0f} {base-h-r.uniform(24, 44):.0f} L{x+w+6:.0f} {base-h:.0f} Z", r.choice(roofs))
        for wx in range(int(x + 12), int(x + w - 18), 30):
            for wy in range(int(base - h + 16), int(base - 24), 36):
                b += rect(wx, wy, 14, 20, "#3a3a48")
        x += w + r.uniform(-4, 8)
    return b

#!/usr/bin/env python3
"""Pictures for chapters XIX-XX of The Enchanted Wanderer: the willow road, the Koisu river in the Caucasus, the colonel's tent, the address bureau,
the show-booth on Admiralty Square, the monastery (stable, church, cellar pit) and the last evening on the Ladoga steamer.
Run from the book folder:  ../pipeline/.venv/bin/python make_art_XIX-XX.py"""
import math
import artlib
from art_common import *


# ---------------------------------------------------------------- own helpers
def head_y(tall=1.0, sit=False):
    return (-100 if sit else -140 * tall) - 122 * tall - 40


def kolpak_at(x, y, s=1.0, flip=1, tall=1.0, sit=False, col="#17141a"):
    top = head_y(tall, sit) - 36
    return g(path(f"M-22 {top+10:.0f} L-20 {top-34:.0f} Q6 {top-44:.0f} 32 {top-34:.0f} L30 {top+10:.0f} Z", col) + rect(-24, top + 4, 56, 8, "#2a2630"), x, y, s, flip)


def cap_at(x, y, s=1.0, flip=1, tall=1.0, sit=False, col="#eeeae0", band="#3a4a34"):
    """A forage cap with a white cover and a black peak (Caucasus army)."""
    t = head_y(tall, sit) - 30
    return g(path(f"M-26 {t+14:.0f} L-22 {t-12:.0f} Q4 {t-22:.0f} 30 {t-12:.0f} L32 {t+14:.0f} Z", col) + rect(-26, t + 8, 58, 9, band) + path(f"M26 {t+16:.0f} L50 {t+22:.0f} L28 {t+24:.0f} Z", INK), x, y, s, flip)


def tophat_at(x, y, s=1.0, flip=1, tall=1.0, sit=False, col="#1a1820"):
    t = head_y(tall, sit) - 24
    return g(rect(-22, t - 62, 52, 66, col, 3) + rect(-32, t, 72, 9, col, 4) + rect(-22, t - 14, 52, 7, "#5a4a3a"), x, y, s, flip)


def fyoung(x, y, s=1.0, flip=1, **k):
    return flyagin_young(x, y, s, flip, **k)


def fold(x, y, s=1.0, flip=1, sit=False, **k):
    """Flyagin the monk; works sitting too (the kit's kolpak is for standing only)."""
    k.setdefault("coat", "#16131a"); k.setdefault("trousers", "#16131a"); k.setdefault("shirt", "#16131a")
    return man(x, y, s, flip, hair="#8f939a", style="short", moust="#8f939a", wide=1.3, tall=1.05, sit=sit, **k) + kolpak_at(x, y, s, flip, 1.05, sit)


def amonk(x, y, s=1.0, flip=1, sit=False, beard=("#6a5a4a", 44), hair="#6a5a4a", **k):
    k.setdefault("coat", "#16131a"); k.setdefault("trousers", "#16131a"); k.setdefault("shirt", "#16131a")
    return man(x, y, s, flip, hair=hair, style="short", beard=beard, wide=.95, sit=sit, **k) + kolpak_at(x, y, s, flip, 1.0, sit)


def soldier(x, y, s=1.0, flip=1, gun=True, **k):
    k.setdefault("coat", "#56604a")
    b = man(x, y, s, flip, trousers="#2e3428", hair=k.pop("hair", "#4a3424"), moust=k.pop("moust", "#4a3424"), **k) + cap_at(x, y, s, flip)
    if gun:
        b += g(line(-30, -40, 2, -420, "#3a2a1c", 9) + line(2, -420, 6, -470, "#8a8a90", 4), x, y, s, flip)
    return b


def wings(cx, cy, span, col="#fff6dc", edge="#e8c878", o=.9):
    b = ""
    for d in (-1, 1):
        b += path(f"M{cx} {cy} C{cx+d*span*.25:.0f} {cy-span*.55:.0f} {cx+d*span*.75:.0f} {cy-span*.62:.0f} {cx+d*span:.0f} {cy-span*.5:.0f} "
                  f"C{cx+d*span*.86:.0f} {cy-span*.3:.0f} {cx+d*span*.72:.0f} {cy-span*.08:.0f} {cx+d*span*.5:.0f} {cy+span*.02:.0f} "
                  f"C{cx+d*span*.34:.0f} {cy+span*.1:.0f} {cx+d*span*.14:.0f} {cy+span*.1:.0f} {cx} {cy+span*.06:.0f} Z", col, e=op(o))
        for i in range(1, 6):
            f = i / 6
            b += path(f"M{cx+d*span*.05:.0f} {cy:.0f} Q{cx+d*span*f*.7:.0f} {cy-span*.36*f:.0f} {cx+d*span*(.25+f*.7):.0f} {cy-span*(.5-.4*f*f):.0f}", "none", edge, 3, op(o * .7))
    return b


def leaves(seed, x0, x1, y0, y1, n, cols=("#e0a830", "#c8782c", "#e8c450", "#b8582a")):
    r = R(seed)
    out = ""
    for _ in range(n):
        x, y, a, sz = r.uniform(x0, x1), r.uniform(y0, y1), r.uniform(0, 180), r.uniform(.6, 1.3)
        out += f'<g transform="translate({x:.0f} {y:.0f}) rotate({a:.0f}) scale({sz:.2f})">' + path("M-12 0 Q0 -9 12 0 Q0 9 -12 0 Z", r.choice(cols)) + "</g>"
    return out


def mountains(y, cols, seed, peaks=7, amp=160, snow=True, w=W):
    r = R(seed)
    out = ""
    xs = [-150 + i * (w + 300) / peaks + r.uniform(-60, 60) for i in range(peaks + 1)]
    for i, x in enumerate(xs):
        h = r.uniform(amp * .55, amp)
        wd = r.uniform(220, 360)
        col = r.choice(cols)
        out += path(f"M{x-wd:.0f} {y+40} L{x-wd*.35:.0f} {y-h*.55:.0f} L{x:.0f} {y-h:.0f} L{x+wd*.3:.0f} {y-h*.6:.0f} L{x+wd:.0f} {y+40} Z", col)
        if snow:
            out += path(f"M{x-wd*.22:.0f} {y-h*.66:.0f} L{x:.0f} {y-h:.0f} L{x+wd*.2:.0f} {y-h*.72:.0f} L{x+wd*.08:.0f} {y-h*.64:.0f} L{x-wd*.05:.0f} {y-h*.74:.0f} Z", "#f2f2ee", e=op(.9))
    return out + rect(0, y + 30, w, 20, cols[0])


def onion(x, y, s=1.0, col="#2f6a8a", gilt=False):
    """A church drum with an onion dome; (x, y) = the base of the drum."""
    c = GOLD if gilt else col
    b = rect(-26, -70, 52, 70, "#eeeae0") + "".join(rect(-14 + i * 12, -58, 6, 26, "#4a4a58", 2) for i in range(3))
    b += path("M-34 -70 C-46 -100 -20 -120 0 -150 C20 -120 46 -100 34 -70 Z", c) + line(0, -150, 0, -196, GOLD, 5) + line(-14, -178, 14, -178, GOLD, 5) + line(-10, -165, 10, -170, GOLD, 4)
    return g(b, x, y, s)


def church(x, y, s=1.0, dome="#2f6a8a", wall_="#f0ece2"):
    b = rect(-150, -200, 300, 200, wall_) + path("M-160 -198 L0 -250 L160 -198 Z", "#5a6a74") + rect(-40, -90, 80, 90, "#3a2e2a", 30)
    b += "".join(rect(dx, -170, 26, 60, "#4a4a58", 12) for dx in (-120, -66, 40, 94))
    out = g(b, x, y, s) + onion(x, y - 250 * s, 1.4 * s, dome, gilt=True)
    for dx in (-110, 110):
        out += onion(x + dx * s, y - 205 * s, .85 * s, dome)
    return out


def belfry(x, y, s=1.0, dome="#2f6a8a"):
    b = rect(-50, -300, 100, 300, "#f0ece2") + rect(-40, -400, 80, 100, "#f0ece2") + rect(-26, -390, 52, 70, "#3a3440", 24) + path("M-30 -350 Q0 -330 30 -350 L22 -330 L-22 -330 Z", GOLD)
    b += path("M-50 -400 L0 -470 L50 -400 Z", "#5a6a74")
    return g(b, x, y, s) + onion(x, y - 470 * s, .8 * s, dome, gilt=True)


def monastery(x, y, s=1.0, dome="#2f6a8a"):
    b = g(rect(-520, -120, 1040, 120, "#e8e2d4") + "".join(rect(-520 + i * 52, -138, 30, 22, "#e8e2d4") for i in range(21)) + rect(-60, -100, 120, 100, "#4a3a30", 50), x, y, s)
    b += church(x - 120 * s, y - 60 * s, .9 * s, dome) + belfry(x + 230 * s, y - 60 * s, .8 * s, dome) + church(x + 420 * s, y - 70 * s, .5 * s, "#3f7a5a")
    return b


def water(y0, y1, cols, seed, n=40, foam="#eef4f4", o=.6, wave=10):
    r = R(seed)
    b = vgrad(0, y0, W, y1 - y0, *cols)
    for _ in range(n):
        yy = r.uniform(y0 + 6, y1 - 4)
        x = r.uniform(-60, W)
        L = r.uniform(50, 160) * (1 + (yy - y0) / 300)
        b += path(f"M{x:.0f} {yy:.0f} q{L/4:.0f} {-wave} {L/2:.0f} 0 t{L/2:.0f} 0", "none", foam, 3, op(f"{o * r.uniform(.3, 1):.2f}"))
    return b


def steamer_far(x, y, s=1.0):
    b = path("M-200 0 L200 0 L170 30 L-180 30 Z", "#2a2428") + rect(-150, -40, 280, 40, "#f0ece0") + rect(-20, -120, 34, 84, "#1c1a20") + rect(-20, -104, 34, 12, "#b8343a")
    b += path("M-60 0 A60 60 0 0 1 60 0 Z", "#4a3a30") + line(150, 0, 150, -130, "#3a2a24", 4)
    return g(b, x, y, s)


def deck(y0=700, col="#a07a4e"):
    b = vgrad(0, y0, W, H - y0, col, "#5a3a24") + "".join(line(800 + (x - 800) * .2, y0, x, H, "#3a2416", 3, op(.4)) for x in range(-1400, 3000, 150))
    return b


def rail(y, x0=0, x1=W, col="#2a1e1a"):
    return rect(x0, y - 10, x1 - x0, 12, col) + "".join(rect(x, y, 8, 110, col) for x in range(int(x0) + 20, int(x1), 70)) + rect(x0, y + 50, x1 - x0, 6, col)


def bench(x, y, w=360, col="#6a4428"):
    return rect(x - w / 2, y - 96, w, 16, col, 4) + rect(x - w / 2 + 14, y - 84, 14, 84, col) + rect(x + w / 2 - 28, y - 84, 14, 84, col) + rect(x - w / 2, y - 200, w, 14, col, 4) + rect(x - w / 2, y - 160, w, 12, col, 4)


def devil_suit(x, y, s=1.0, flip=1, **k):
    """Flyagin in the show-booth devil's costume: grey billy-goat hide, horns, a long tail on a wire."""
    hide = "#8e877a"
    b = man(0, 0, 1, 1, coat=hide, trousers=hide, shirt="#7a7468", hair="#2c2018", style="short", moust="#2c2018", wide=1.3, tall=1.05, **k)
    hy = head_y(1.05)
    b += path(f"M-6 {hy-24:.0f} C-20 {hy-70:.0f} -44 {hy-74:.0f} -52 {hy-60:.0f} C-34 {hy-60:.0f} -20 {hy-46:.0f} -14 {hy-20:.0f} Z", "#e8dcc0")
    b += path(f"M14 {hy-26:.0f} C14 {hy-74:.0f} 36 {hy-84:.0f} 48 {hy-74:.0f} C32 {hy-66:.0f} 26 {hy-50:.0f} 26 {hy-22:.0f} Z", "#e8dcc0")
    b += path("M-40 -150 C-110 -150 -120 -60 -170 -40 C-150 -30 -140 -38 -132 -46", "none", hide, 9) + path("M-170 -40 L-190 -58 L-182 -30 Z", "#5a5248")
    r = R(77)
    b += "".join(path(f"M{r.uniform(-48, 52):.0f} {r.uniform(-260, -20):.0f} l{r.uniform(-6, 6):.0f} 14", "none", "#6a6458", 3, op(.7)) for _ in range(70))
    return g(b, x, y, s, flip)


def kneel(x, y, s=1.0, flip=1, bow=0, coat="#16131a", hair="#8f939a", moust="#8f939a", beard=None, kol=True, hands="pray"):
    """A man kneeling, facing right, knees at about x+30; bow = degrees the upper body leans forward."""
    lo = path("M-110 0 C-112 -40 -80 -60 -50 -70 L-10 -150 L48 -150 C70 -100 74 -40 70 0 Z", coat) + ell(-104, -6, 22, 9, INK)
    hip = (14, -140)
    up = path("M-30 -146 C-34 -200 -26 -250 -6 -268 C14 -276 40 -272 46 -258 C56 -220 52 -180 52 -146 Z", coat)
    up += head(16, -300, hair, "short", beard, moust)
    if kol:
        up += path("M-6 -326 L-4 -370 Q22 -380 48 -370 L46 -326 Z", "#17141a") + rect(-8, -332, 56, 8, "#2a2630")
    if hands == "pray":
        up += limb("M30 -250 L56 -200 L60 -236", coat, 22) + hand(62, -238) + hand(54, -232)
    elif hands == "rope":
        up += limb("M30 -250 L58 -196 L74 -170", coat, 22) + hand(76, -168) + path("M70 -160 q14 30 -6 44 q-18 -14 6 -44", "none", "#3a2a1c", 4)
    else:
        up += limb("M30 -250 L70 -210 L110 -190", coat, 22) + hand(112, -190)
    return g(lo + f'<g transform="rotate({bow} {hip[0]} {hip[1]})">{up}</g>', x, y, s, flip)


def imp(x, y, s=1.0, flip=1, col="#2a2026"):
    """A little imp: a small dark child-like goblin with stub horns, seen as a silhouette with bright eyes (comic, not frightening)."""
    b = ell(0, -30, 22, 30, col) + circ(4, -74, 20, col) + path("M-8 -90 L-12 -108 L0 -94 Z M12 -92 L18 -110 L20 -90 Z", col)
    b += circ(10, -78, 3.4, "#ffd66a") + circ(-2, -78, 3.4, "#ffd66a") + path("M-20 -40 l-20 -20 M20 -40 l22 -24 M-10 -4 l-6 10 M10 -4 l6 10", "none", col, 8)
    b += path("M-18 -10 C-40 0 -44 -24 -56 -20", "none", col, 4)
    return g(b, x, y, s, flip)


def cow_head(x, y, s=1.0, flip=1):
    b = path("M-80 30 C-70 -30 -40 -50 0 -50 C40 -46 70 -20 90 10 C100 40 80 60 50 60 L-60 70 Z", "#5a3a2a") + ell(82, 30, 30, 24, "#c8a08a") + circ(84, 26, 4, INK) + circ(76, 36, 4, INK)
    b += circ(20, -12, 6, INK) + circ(18, -14, 2, "#f0e0d0")
    b += path("M-6 -46 C-20 -80 -10 -100 10 -104 C0 -84 0 -64 6 -48 Z", "#e8dcc0") + path("M-40 -40 C-70 -60 -80 -36 -96 -40 C-80 -20 -60 -24 -40 -26 Z", "#4a2e22")
    return g(b, x, y, s, flip)


def sheepskin_sleeper(x, y, s=1.0, flip=1, hair="#8f939a", moust="#8f939a", up=0):
    """Flyagin lying on straw under a sheepskin, head to the right; up = how far he raises his head."""
    b = ell(200, -22, 80, 26, "#c8a850") + head(196, -76 - up, hair, "short", None, moust, tilt=-10 - up * .3)
    b += path(f"M-260 0 C-270 -60 -220 -92 -120 -96 C-20 -100 80 -86 130 -{56 + up * .5:.0f} C160 -{50 + up * .5:.0f} 178 -{46 + up * .4:.0f} 186 -{40 + up * .3:.0f} C194 -20 186 -6 176 0 Z", "#b08a5a")
    b += "".join(path(f"M{xx} -{60 + (xx % 3) * 10} q8 -10 16 0", "none", "#d8bc8a", 4) for xx in range(-230, 110, 34))
    return g(b, x, y, s, flip)


def straw(seed, x0, x1, y0, y1, n=120):
    r = R(seed)
    return "".join(line(a, c, a + r.uniform(-30, 30), c - r.uniform(4, 16), r.choice(["#d8b860", "#c8a048", "#e8cc78"]), 3) for a, c in ((r.uniform(x0, x1), r.uniform(y0, y1)) for _ in range(n)))


def stable_room(seed=3, night=True):
    b = rect(0, 0, W, H, "#2a1c16")
    b += "".join(rect(x, 0, 90, 700, "#3a2a20" if i % 2 else "#33241c") + line(x, 0, x, 700, "#1c120e", 3) for i, x in enumerate(range(0, W, 90)))
    b += rect(0, 120, W, 26, "#1c120e") + "".join(line(x, 146, x + 60, 0, "#1c120e", 18) for x in (200, 700, 1200))
    b += vgrad(0, 700, W, 200, "#4a3420", "#2a1c12") + straw(seed, 0, W, 700, 900, 220)
    return b


def peter_door(x, y, w=230, h=420, ajar=0):
    """The old church door from the belfry with the Apostle Peter painted on it holding the keys (no lettering)."""
    b = rect(0, 0, w, h, "#6a3a24", 6) + rect(14, 14, w - 28, h - 28, "#c8963e", 4) + rect(24, 24, w - 48, h - 48, "#d8b060", 3)
    cx = w / 2
    b += path(f"M{cx-60} {h-40} C{cx-50} {h-180} {cx-56} {h-250} {cx-30} {h-270} L{cx+30} {h-270} C{cx+56} {h-250} {cx+50} {h-180} {cx+60} {h-40} Z", "#8a2e2a")
    b += path(f"M{cx-40} {h-260} C{cx-60} {h-170} {cx-20} {h-110} {cx+40} {h-60} L{cx+58} {h-90} C{cx+20} {h-140} {cx} {h-200} {cx+30} {h-262} Z", "#3a5a7a")
    b += circ(cx, h - 304, 46, "#f0d070", op(.9)) + ell(cx, h - 300, 22, 27, SKIN) + path(f"M{cx-22} {h-296} C{cx-20} {h-262} {cx+20} {h-262} {cx+22} {h-296} C{cx+12} {h-278} {cx-12} {h-278} {cx-22} {h-296} Z", "#d8d4c8")
    b += path(f"M{cx-22} {h-312} C{cx-20} {h-334} {cx+20} {h-334} {cx+22} {h-312} C{cx+8} {h-322} {cx-8} {h-322} {cx-22} {h-312} Z", "#d8d4c8")
    b += line(cx + 20, h - 200, cx + 52, h - 160, "#e8c440", 6) + circ(cx + 18, h - 204, 9, "none", f'stroke="#e8c440" stroke-width="5"') + line(cx + 26, h - 196, cx + 58, h - 172, "#e8c440", 5)
    b += hand(cx + 20, h - 206)
    return f'<g transform="translate({x} {y}) skewY({-ajar}) scale({1 - ajar / 90:.3f} 1)">{b}</g>'


def iconostasis(y0=80, y1=640, x0=180, x1=1420):
    b = rect(x0, y0, x1 - x0, y1 - y0, "#b8862e") + rect(x0 + 10, y0 + 10, x1 - x0 - 20, y1 - y0 - 20, "#d8a848")
    rows = 3
    rh = (y1 - y0 - 40) / rows
    for r_ in range(rows):
        n = 9 - r_ * 2
        cw = (x1 - x0 - 40) / n
        for i in range(n):
            cx, cy = x0 + 20 + cw * i + 8, y0 + 20 + rh * r_ + 8
            b += rect(cx, cy, cw - 16, rh - 16, "#7a2a24", 3) + rect(cx + 6, cy + 6, cw - 28, rh - 28, "#c89040")
            b += ell(cx + (cw - 16) / 2, cy + rh * .3, 14, 18, "#e4b89a") + circ(cx + (cw - 16) / 2, cy + rh * .28, 26, "#f4d878", op(.55))
            b += path(f"M{cx+(cw-16)/2-24:.0f} {cy+rh-24:.0f} L{cx+(cw-16)/2-16:.0f} {cy+rh*.42:.0f} L{cx+(cw-16)/2+16:.0f} {cy+rh*.42:.0f} L{cx+(cw-16)/2+24:.0f} {cy+rh-24:.0f} Z", "#8a2e2a" if (i + r_) % 2 else "#2e4a6a")
    return b


def candlestand(x, y, s=1.0, n=7, lit=True):
    b = rect(-6, -260, 12, 260, "#b8862e") + ell(0, 0, 50, 12, "#9a6a28") + ell(0, -262, 90, 18, "#c8963e") + ell(0, -268, 80, 12, "#e0b860")
    out = g(b, x, y, s)
    for i in range(n):
        dx = (i - (n - 1) / 2) * 22
        cy = y - 270 * s - (i % 2) * 6 * s
        out += rect(x + dx * s - 3 * s, cy - 40 * s, 6 * s, 40 * s, "#f4efe2") + path(f"M{x+dx*s:.0f} {cy-58*s:.0f} c{8*s:.1f} {10*s:.1f} {4*s:.1f} {16*s:.1f} 0 {16*s:.1f} c{-4*s:.1f} 0 {-8*s:.1f} {-6*s:.1f} 0 {-16*s:.1f} Z", "#ffd04a") if lit else ""
    if lit:
        out = glow(x, y - 290 * s, 220 * s, "#ffd27a", .55) + out
    return out


def pit(x0, x1, top, bot, night=False):
    earth = ("#5a4030", "#3a281c") if not night else ("#2e2230", "#1a1420")
    b = vgrad(0, top, W, H - top, *earth) + "".join(ell(xx, yy, 40, 14, "#00000022") for xx, yy in ((160, 600), (300, 760), (1300, 560), (1450, 720), (1250, 840), (90, 860)))
    b += rect(x0, top, x1 - x0, bot - top, "#2a1c14" if not night else "#140e16")
    b += "".join(rect(x0, yy, x1 - x0, 6, "#00000040") for yy in range(int(top) + 40, int(bot), 60))
    b += "".join(rect(xx, top, 14, bot - top, "#4a3424" if not night else "#2a2028") for xx in (x0, x1 - 14))
    b += rect(x0 - 40, top - 14, x1 - x0 + 80, 22, "#5a4028" if not night else "#2e2430", 4)
    return b


def quern(x, y, s=1.0):
    b = ell(0, 0, 90, 22, "#7a7670") + rect(-90, -40, 180, 40, "#8a8680") + ell(0, -40, 90, 22, "#a8a49c") + ell(0, -40, 14, 6, "#4a4640") + line(60, -44, 60, -110, "#5a3a24", 10)
    return g(b, x, y, s)


# ---------------------------------------------------------------- XIX
def willow_road():
    b = vgrad(0, 0, W, 560, "#9fb4c4", "#d6d6c8", "#ecdcb8") + glow(1180, 140, 300, "#fff0c0", .45)
    b += hill(470, "#a8a078", 11, 18) + hill(520, "#b8a468", 12, 24) + vgrad(0, 560, W, 340, "#c8a460", "#8a6a38")
    b += path("M1010 540 C980 600 860 700 620 900 L1180 900 C1100 760 1050 620 1030 540 Z", "#d8c08c") + path("M1012 540 C1000 600 930 700 840 900 L900 900 C960 720 1010 620 1022 540 Z", "#c8ac78", e=op(.6))
    b += "".join(tree(x, y, h, leaf=("#c8902c", "#b8702a", "#d8b040"), seed=10 + i) for i, (x, y, h) in enumerate(((1280, 560, 150), (1400, 570, 180), (760, 560, 110))))
    b += tufts(3, 600, 880, 50, "#9a7a3a")
    # dust and leaves going up the road behind the little winged soul
    r = R(5)
    b += "".join(ell(r.uniform(960, 1160), r.uniform(470, 580), r.uniform(40, 110), r.uniform(18, 40), "#e8d8b0", op(f"{r.uniform(.25, .55):.2f}")) for _ in range(18))
    gx, gy, gs = 1060, 500, .9
    b += glow(gx, gy - 90, 180, "#fff4d0", .55) + wings(gx + 3 * gs * .52, gy - 240 * gs * .52, 80, o=.95) + child(gx, gy, gs, 1, "#b02a3a", "#14101a", arm=[(30, 20), (60, -10)])
    b += leaves(7, 900, 1250, 380, 640, 40)
    # the willow and the man under it
    b += path("M300 780 C290 600 300 420 300 300 L340 300 C340 460 350 640 380 780 Z", "#4a3a2a") + path("M318 420 C260 360 220 320 180 300 M330 380 C380 320 430 300 480 290", "none", "#4a3a2a", 16)
    r = R(8)
    b += "".join(ell(330 + r.uniform(-190, 190), 250 + r.uniform(-90, 60), r.uniform(60, 100), r.uniform(40, 60), r.choice(["#b0983c", "#c0a848", "#9a8838", "#a89038"])) for _ in range(16))
    for i in range(44):
        sx = 330 + r.uniform(-230, 230)
        sy = 260 + r.uniform(0, 70)
        L = r.uniform(180, 380) * (1 - abs(sx - 330) / 500)
        b += path(f"M{sx:.0f} {sy:.0f} q{(sx - 330) * .12:.0f} {L*.5:.0f} {(sx - 330) * .18:.0f} {L:.0f}", "none", r.choice(["#b8a040", "#a89034", "#c8b050", "#d0b858"]), 5)
    b += ell(300, 790, 110, 40, "#7a7060") + ell(290, 772, 90, 22, "#8e8474")
    b += fyoung(310, 800, 1.35, 1, sit=True, arm=[(40, 50), (80, 90)], arm2=[(30, 60), (70, 96)], tilt=-6)
    b += leaves(9, 0, W, 120, 860, 45)
    b += "".join(path(f"M{x} {y} q60 -14 120 0 t120 0", "none", "#f4ecd8", 3, op(.4)) for x, y in ((520, 300), (700, 420), (1200, 260), (300, 200)))
    return b


def koisu_colonel():
    b = vgrad(0, 0, W, 520, "#6f98c0", "#c8d8e0", "#e8e4d4") + mountains(300, ("#8a9ab0", "#7a8aa4", "#9aa8bc"), 21, 7, 200)
    b += mountains(420, ("#6a7a5c", "#5e6e52", "#76866a"), 22, 6, 150, snow=False)
    b += water(480, 900, ("#7aa4b8", "#4a7a90", "#3a6a80", "#2e5a70"), 23, 80, o=.8, wave=8)
    # the far bank: grey rocks with a cleft and two barrels in it
    b += path("M860 560 L900 380 L980 330 L1080 360 L1160 300 L1300 340 L1400 290 L1600 320 L1600 600 C1400 590 1100 600 860 560 Z", "#6a6460")
    b += path("M900 520 L960 400 L1040 390 L1120 350 L1260 380 L1380 340 L1500 360 L1600 350 L1600 420 L1420 400 L1240 440 L1080 430 Z", "#7c7670")
    b += path("M1180 360 L1204 470 L1196 560 L1212 560 L1222 470 L1200 360 Z", "#2a2624") + line(1190, 446, 1140, 450, "#1a1818", 6) + line(1204, 470, 1150, 478, "#1a1818", 6)
    b += "".join(ell(x, 568, 80, 12, "#dfeaf0", op(.5)) for x in (900, 1100, 1300, 1500))
    # near bank
    b += path("M0 690 C250 680 500 690 640 760 C690 800 700 850 700 900 L0 900 Z", "#7a7050") + path("M0 760 C200 750 400 770 560 820 L600 900 L0 900 Z", "#5e5840")
    b += "".join(ell(x, y, rx, rx * .5, "#8e8a80") for x, y, rx in ((620, 790, 40), (700, 850, 50), (120, 870, 60), (470, 880, 44)))
    for i, (x, s_) in enumerate(((60, .9), (150, .95), (240, 1.0))):
        b += soldier(x, 760, s_, 1)
    b += fyoung(380, 860, 1.4, 1, coat="#56604a", trousers="#2e3428", arm=[(26, 60), (44, 110)]) + cap_at(380, 860, 1.4, 1, 1.05)
    # the colonel on the bank, boots off, feet in the cold water
    b += path("M470 800 C460 720 500 660 580 650 C650 646 690 700 680 800 Z", "#8a8476") + path("M500 700 C530 668 600 660 650 680", "none", "#a49e90", 8)
    b += g(path("M-20 0 L-20 -60 L4 -60 L6 -20 L30 -16 L30 0 Z", "#1a1618") + g(path("M-20 0 L-20 -60 L4 -60 L6 -20 L30 -16 L30 0 Z", "#1a1618"), 46, 4), 500, 830, 1.0)
    b += man(590, 790, 1.3, 1, coat="#4a5a44", trousers="#2a3026", hair="#c8c4b8", moust="#d8d4c8", beard=None, sit=True, wide=1.15, arm=[(40, 40), (90, 10)]) + cap_at(590, 790, 1.3, 1, 1.0, True)
    b += g(rect(-34, -224, 28, 10, GOLD, 3), 590, 790, 1.3)
    b += "".join(ell(x, 784, 40, 9, "#eef4f4", op(.7)) for x in (740, 770))
    return b


def koisu_swim():
    b = vgrad(0, 0, W, 420, "#86a8c8", "#d8e2e4") + mountains(250, ("#8a9ab0", "#96a4b8"), 31, 6, 170)
    b += path("M900 420 L960 240 L1080 200 L1200 230 L1340 170 L1600 200 L1600 460 Z", "#6a6460") + path("M1210 230 L1228 330 L1216 420 L1236 420 L1246 330 Z", "#2a2624")
    b += path("M0 400 L200 380 L360 420 L0 470 Z", "#6a6a52")
    b += water(400, 900, ("#5a8ca4", "#3a6a84", "#244a60"), 32, 90, o=.85, wave=12)
    # Grusha's soul with huge bright wings across the river
    gx, gy = 800, 340
    b += glow(gx, 230, 620, "#fff4d0", .55) + wings(gx + 4, gy - 240, 700, "#fffaf0", "#e8c878", .82)
    b += grusha(gx, gy, .82, 1, dress="#d8eef4", arm=[(40, 20), (90, -20)], arm2=[(-40, 20), (-90, -20)], collar="#f0f0e8")
    # the swimmer, a cord in his teeth, the rope trailing back to our bank
    sx, sy = 760, 700
    b += path(f"M0 420 C240 520 520 640 {sx-10} {sy-8}", "none", "#c8b080", 4)
    b += ell(sx, sy + 10, 120, 22, "#e8f2f4", op(.6)) + ell(sx - 20, sy + 4, 70, 26, SKIN2)
    b += limb(f"M{sx+30} {sy} L{sx+90} {sy-30} L{sx+150} {sy-10}", SKIN2, 26) + hand(sx + 152, sy - 10)
    b += head(sx + 10, sy - 30, "#2c2018", "short", None, "#2c2018") + line(sx + 36, sy - 18, sx + 10, sy - 12, "#c8b080", 3)
    r = R(33)
    b += "".join(ell(x, y, 22, 6, "none", 'stroke="#eef6f8" stroke-width="3" opacity=".7"') + ell(x, y, 8, 3, "#eef6f8", op(.8)) for x, y in ((r.uniform(500, 1100), r.uniform(620, 860)) for _ in range(6)))
    return b


def colonel_tent():
    b = rect(0, 0, W, H, "#3a2c24")
    b += path("M0 0 L800 -40 L1600 0 L1600 900 L0 900 Z", "#6a5440") + path("M800 -40 L620 900 L980 900 Z", "#5a4636")
    # the tent opening: night, stars, the mountains
    b += path("M640 760 L760 160 L840 160 L960 760 Z", "#141a34")
    r = R(41)
    b += "".join(circ(r.uniform(700, 900), r.uniform(180, 520), r.uniform(1, 2.4), "#f4efe0", op(.8)) for _ in range(30))
    b += path("M660 680 L720 560 L780 600 L840 520 L900 640 L940 680 Z", "#283050") + path("M640 760 L760 160 L700 160 L560 760 Z", "#7a624a") + path("M960 760 L840 160 L900 160 L1040 760 Z", "#7a624a")
    b += vgrad(0, 740, W, 160, "#4a3a2a", "#2a1e16")
    # a drum for a table, a candle on it
    b += ell(800, 760, 90, 26, "#7a2a24") + rect(710, 700, 180, 60, "#c8a060") + ell(800, 700, 90, 26, "#e8dcc0") + "".join(line(710 + i * 30, 700, 725 + i * 30, 760, "#8a2a24", 3) for i in range(6))
    b += candle(800, 694, 1.2) + glow(800, 600, 700, "#ffb860", .35)
    b += man(520, 860, 1.4, 1, coat="#4a5a44", trousers="#2a3026", hair="#c8c4b8", moust="#d8d4c8", sit=True, seat="#3a2a1c", wide=1.15, arm=[(40, 50), (60, 96)], tilt=6)
    b += g(rect(-40, -222, 28, 10, GOLD, 3), 520, 860, 1.4)
    b += fyoung(1110, 870, 1.55, -1, coat="#56604a", trousers="#2e3428", sit=True, seat="#3a2a1c", arm=[(30, 60), (80, 60)], arm2=[(20, 60), (60, 100)])
    b += glow(800, 690, 260, "#ffe0a0", .5)
    return b


def fita_bureau():
    b = wall("#b8c0aa", "#a8b09a", "#5a4030", 640)
    b += window(140, 100, 260, 380, ("#b8c4d0", "#e4e8ec"), rain=False, garden=False, curtain=None) + "".join(circ(x, y, 3, "#ffffff", op(.8)) for x, y in ((180, 160), (240, 260), (330, 200), (210, 400), (360, 350), (280, 130)))
    # the wall of pigeon-holes
    b += rect(520, 90, 620, 440, "#5a3a24", 4) + "".join(rect(536 + i * 60, 104 + j * 52, 52, 44, "#7a5234", 2) + rect(552 + i * 60, 116 + j * 52, 20, 14, "#efe6d2", 1, op(.8)) for i in range(10) for j in range(8))
    # the busy desks behind, with callers
    for x in (700, 980):
        b += rect(x - 90, 520, 180, 20, "#4a2e1c", 3) + rect(x - 80, 540, 160, 110, "#3a2416")
        b += man(x - 10, 650, .8, 1, coat="#2a2a3a", hair="#5a4a3a", sit=True, seat="#3a2416", arm=[(30, 40), (70, 40)])
    b += man(840, 700, .85, -1, coat="#4a3a3a", hair="#8a7a6a", beard=("#8a7a6a", 30)) + woman(890, 710, .85, -1, dress="#6a4a6a", hair="#4a3424", style="scarf")
    b += man(1110, 700, .85, -1, coat="#3a4a5a", hair="#3a2a20", moust="#3a2a20") + tophat_at(1110, 700, .85, -1)
    # Flyagin's empty desk in front, under fita
    b += man(1470, 880, 1.5, -1, coat="#1e1e28", trousers="#1a1a22", hair="#2c2018", style="short", moust="#2c2018", wide=1.3, tall=1.05, sit=True, seat="#3a2416",
             arm=[(60, 50), (36, -6)], arm2=[(50, 40), (100, 50)], tilt=10)
    b += g(rect(10, -196, 14, 16, "#e88a2a") + rect(14, -196, 6, 16, INK) + path("M8 -172 L26 -172 M17 -182 L17 -162", "none", "#f4f0e8", 6), 1470, 880, 1.5, -1)
    b += rect(1150, 610, 230, 22, "#5a3a24", 4) + rect(1160, 632, 210, 250, "#4a2e1c") + paper(1190, 590, 130, 24, -3, True) + g(rect(-20, -40, 40, 40, "#2a2a30", 4), 1340, 610)
    return b


def show_booth():
    b = vgrad(0, 0, W, 520, "#9aa4b4", "#d8cdc8", "#e8d8cc")
    # the Admiralty far off: long yellow front, white columns, a golden spire
    b += rect(80, 330, 1440, 120, "#d8b868") + "".join(rect(120 + i * 48, 350, 14, 90, "#f0ece0") for i in range(30)) + rect(80, 320, 1440, 14, "#f0ece0")
    b += rect(100, 220, 120, 230, "#d8b868") + rect(120, 160, 80, 60, "#d8b868") + path("M140 160 L160 20 L180 160 Z", GOLD) + rect(120, 200, 80, 14, "#f0ece0")
    b += vgrad(0, 440, W, 460, "#eef0f2", "#c8ccd4")
    # the show-booth with its gallery
    b += rect(300, 300, 1000, 300, "#8a5a34") + "".join(rect(300 + i * 50, 300, 24, 300, "#7a4a2c") for i in range(20))
    b += path("M280 300 L800 180 L1320 300 Z", "#a83a34") + "".join(path(f"M{280+i*104} 300 L800 180 L{332+i*104} 300 Z", "#f0e8d8") for i in range(5))
    b += line(800, 180, 800, 90, "#3a2a1c", 6) + path("M800 92 L880 110 L800 128 Z", "#c8343a")
    b += rect(260, 560, 1080, 30, "#5a3a24") + "".join(rect(280 + i * 70, 590, 12, 90, "#5a3a24") for i in range(16)) + "".join(rect(260 + i * 54, 520, 8, 40, "#5a3a24") for i in range(21)) + rect(260, 516, 1080, 10, "#5a3a24")
    b += "".join(path(f"M{300+i*200} 300 q100 50 200 0", "none", c, 12) for i, c in enumerate(("#e8c040", "#3a6aa8", "#e8c040", "#3a6aa8", "#e8c040")))
    # on the gallery: the devil and two Senate clerks with canvas cudgels
    b += devil_suit(800, 560, .95, 1, arm=[(40, -10), (60, -60)], arm2=[(-30, -10), (-50, -60)])
    b += man(560, 560, .85, 1, coat="#c84a3a", trousers="#2a2a3a", hair="#6a4a30", moust="#6a4a30", arm=[(40, -20), (70, -60)]) + g(path("M60 -300 L150 -400 L170 -384 L80 -284 Z", "#e0d0a8"), 560, 560, .85)
    b += man(1060, 560, .85, -1, coat="#3a6a5a", trousers="#2a2a3a", hair="#3a2a20", arm=[(40, -20), (70, -60)]) + g(path("M60 -300 L150 -400 L170 -384 L80 -284 Z", "#e0d0a8"), 1060, 560, .85, -1)
    # the crowd from behind
    r = R(55)
    for i in range(16):
        x = 60 + i * 100 + r.uniform(-20, 20)
        y = 900 + r.uniform(0, 50)
        if i % 3 == 1:
            b += woman(x, y, .9, -1 if i % 2 else 1, dress=r.choice(["#7a2a30", "#4a3a5a", "#5a4a2a"]), hair="#c8402c", style="scarf")
        else:
            b += man(x, y, .9, -1 if i % 2 else 1, coat=r.choice(["#2a2a34", "#4a3a2a", "#3a4a5a"]), hair="#4a3424", moust="#4a3424")
            b += tophat_at(x, y, .9, -1 if i % 2 else 1) if i % 4 == 0 else cap_at(x, y, .9, -1 if i % 2 else 1, col="#3a3436", band="#2a2426")
    r = R(56)
    b += "".join(circ(r.uniform(0, W), r.uniform(0, H), r.uniform(2, 5), "#ffffff", op(f"{r.uniform(.4, .9):.2f}")) for _ in range(160))
    return b


def fairy_fortune():
    b = rect(0, 0, W, H, "#2a1c16") + "".join(rect(x, 0, 80, 700, "#3a2a1e" if i % 2 else "#34261c") for i, x in enumerate(range(0, W, 80)))
    b += vgrad(0, 700, W, 200, "#3a2a1c", "#1a120c")
    b += rect(80, 150, 300, 200, "#4a3a2a") + "".join(path(f"M{100+i*60} 170 l20 160", "none", "#6a4a30", 10) for i in range(5))
    # a brazier of red coals with a kettle
    b += glow(760, 620, 600, "#ff8a40", .45) + path("M660 640 L860 640 L830 740 L690 740 Z", "#2a2226") + line(700, 740, 680, 820, "#2a2226", 10) + line(820, 740, 840, 820, "#2a2226", 10)
    r = R(61)
    b += "".join(circ(r.uniform(680, 840), r.uniform(626, 646), r.uniform(10, 18), r.choice(["#ff6a2a", "#e83a20", "#ffb040"])) for _ in range(18))
    b += path("M720 620 C710 570 810 570 800 620 Z", "#4a4a50") + path("M800 600 l36 -20", "none", "#4a4a50", 8) + path("M740 572 q20 -20 40 0", "none", "#4a4a50", 6)
    # the fairy (Fortune) in tulle and wings, warming her blue hands
    fx_, fy_ = 600, 860
    b += wings(fx_ + 5 * 1.25, fy_ - 240 * 1.25, 210, "#e8f0fa", "#b8c8e0", .75)
    b += woman(fx_, fy_, 1.25, 1, dress="#dfe6f2", hair="#c89a5a", style="bun", arm=[(40, 50), (90, 70)], arm2=[(30, 56), (80, 80)], collar="#ffffff")
    b += circ(fx_ + 90 * 1.25, fy_ + (-252 + 70) * 1.25, 10 * 1.25, "#8aa8d4") + circ(fx_ + 80 * 1.25, fy_ + (-252 + 80) * 1.25, 10 * 1.25, "#8aa8d4")
    b += "".join(path(f"M{fx_-80+i*24} {fy_} C{fx_-60+i*20} {fy_-120} {fx_-30+i*12} {fy_-200} {fx_-10+i*6} {fy_-300}", "none", "#ffffff", 2, op(.4)) for i in range(7))
    # the theatrical "prince" in a paper crown, sneaking up behind her
    b += man(300, 860, 1.15, 1, coat="#6a2a5a", trousers="#2a1e2a", hair="#6a4a2a", moust="#3a2418", arm=[(50, 40), (100, 30)], tilt=8)
    b += g(path("M-20 -340 L-14 -368 L-2 -350 L8 -374 L18 -350 L30 -370 L32 -340 Z", GOLD), 300, 860, 1.15) + g(path("M-40 -260 C-90 -180 -80 -80 -70 0 L-30 0 C-40 -100 -30 -200 -10 -264 Z", "#8a1e2a"), 300, 860, 1.15)
    # Flyagin the devil, looming, with his eye on the prince
    b += devil_suit(1180, 880, 1.45, -1, arm=[(30, 60), (40, 110)], arm2=[(-20, 60), (-10, 110)])
    return b


def monastery_coachman():
    b = vgrad(0, 0, W, 460, "#8ab4d8", "#d8e6ec") + water(380, 470, ("#5a8ab0", "#7aa0bc"), 71, 20, o=.5, wave=4)
    b += hill(360, "#6a7a8a", 72, 10)
    b += vgrad(0, 440, W, 460, "#8aa460", "#5a7038") + monastery(820, 520, .9)
    b += "".join(tree(x, y, h, seed=80 + i) for i, (x, y, h) in enumerate(((120, 560, 260), (1480, 580, 280), (1340, 560, 200))))
    b += path("M0 900 C300 760 700 700 1600 720 L1600 900 Z", "#b8a478")
    # a cart and a horse, the monk-coachman harnessing it
    b += g(rect(-180, -120, 300, 50, "#6a4428", 4) + circ(-130, -40, 44, "none", 'stroke="#3a2a1c" stroke-width="10"') + circ(80, -40, 44, "none", 'stroke="#3a2a1c" stroke-width="10"') + line(120, -100, 300, -140, "#5a3a24", 10), 620, 840, 1.0)
    b += horse(1000, 840, 1.15, 1, "#8a5a34") + path("M1110 590 C1130 560 1170 560 1180 600", "none", "#4a2e1c", 14) + line(1040, 640, 1180, 600, "#4a2e1c", 5)
    b += fold(1340, 880, 1.45, -1, arm=[(40, 40), (80, 70)], arm2=[(20, 60), (30, 110)])
    b += amonk(260, 860, 1.05, 1, arm=[(30, 40), (60, -6)])
    return b


# ---------------------------------------------------------------- XX
def steamer_deck():
    b = vgrad(0, 0, W, 520, "#7a8cb0", "#e8c8a8", "#f4dcb0") + glow(300, 420, 360, "#ffe0a0", .6)
    b += water(440, 700, ("#8a9cb8", "#5a6e90"), 91, 40, o=.5, wave=4) + path("M900 450 C1100 430 1300 440 1600 432 L1600 452 L900 452 Z", "#4a5a6a")
    b += rect(1300, 60, 110, 520, "#1c1a20") + rect(1300, 120, 110, 40, "#b8343a") + "".join(ell(1360 + i * 30, 40 - i * 20, 70 + i * 16, 40 + i * 6, "#6a6470", op(f"{.5 - i * .08:.2f}")) for i in range(5))
    b += deck(640) + rail(560, 0, 1290)
    b += bench(460, 820, 520) + bench(1180, 830, 420)
    b += man(330, 820, 1.25, 1, coat="#2a2a34", hair="#5a4a3a", moust="#5a4a3a", sit=True, arm=[(40, 50), (60, 96)]) + tophat_at(330, 820, 1.25, 1, 1.0, True)
    b += man(520, 820, 1.25, 1, coat="#5a3a2a", hair="#8a6a4a", beard=("#8a6a4a", 46), sit=True, arm=[(40, 50), (70, 90)])
    b += man(690, 860, 1.3, 1, coat="#3a4a5a", hair="#3a2a20", moust="#3a2a20", arm=[(20, 60), (10, 110)]) + cap_at(690, 860, 1.3, 1, col="#2a3040", band="#1a2030")
    b += fold(1120, 830, 1.55, -1, sit=True, arm=[(-10, 60), (-60, 40)], arm2=[(10, 60), (40, 96)])
    return b


def elder_prostrations():
    b = wall("#8a8a98", "#7a7a88", "#3a2c24", 660) + window(110, 150, 200, 260, ("#1a2240", "#2a3260"), rain=False, garden=False, curtain=None)
    b += g(path("M0 0 C-4 -30 40 -30 40 0 Z", "#6a5a4a") + ell(20, -2, 26, 6, "#4a3a2a"), 240, 432, 1.2)
    # the icon corner with its red lamp
    b += rect(1180, 120, 260, 300, "#b8862e", 4) + rect(1196, 136, 228, 268, "#c89040") + circ(1310, 230, 64, "#f4d878", op(.6)) + ell(1310, 236, 34, 42, SKIN) + path("M1240 404 L1260 300 L1360 300 L1380 404 Z", "#8a2e2a")
    b += glow(1310, 470, 300, "#ff9a5a", .55) + line(1310, 420, 1310, 446, "#8a6a30", 3) + path("M1290 446 L1330 446 L1324 480 L1296 480 Z", "#c8343a") + circ(1310, 450, 7, "#ffd04a")
    b += kneel(1040, 830, 1.35, 1, bow=26, hands="rope")
    b += amonk(520, 860, 1.25, 1, beard=("#e8e4dc", 70), hair="#e8e4dc", arm=[(30, 40), (60, -10)], arm2=[(-6, 62), (6, 110)])
    # the little "messenger" slinking off in the corner like a pitiful piglet
    b += g(ell(0, -24, 44, 24, "#5a4450") + circ(40, -34, 16, "#5a4450") + path("M50 -46 L60 -60 L58 -40 Z", "#5a4450") + circ(46, -38, 2.5, "#ffd66a") + path("M-40 -30 q-16 -10 -10 -20", "none", "#5a4450", 4), 1480, 850, 1.15, -1)
    return b


def stable_sighs():
    b = stable_room(101)
    # stalls with horses
    b += rect(60, 380, 520, 30, "#4a3424") + "".join(rect(60 + i * 130, 410, 14, 300, "#4a3424") for i in range(5))
    b += g(path("M0 0 C10 -60 40 -100 90 -110 L120 -96 C140 -70 130 -50 110 -46 L80 -50 C60 -30 40 10 40 40 Z", "#6a3c24") + circ(96, -88, 4, INK), 140, 400, 1.0) + g(path("M0 0 C10 -60 40 -100 90 -110 L120 -96 C140 -70 130 -50 110 -46 L80 -50 C60 -30 40 10 40 40 Z", "#3a2a24") + circ(96, -88, 4, INK), 400, 400, 1.0)
    # the door: the top half open over the crossbar, moonlight, a dark snout and its breath
    b += rect(1080, 200, 300, 500, "#1c120e") + vgrad(1100, 220, 260, 220, "#2a3a6a", "#4a5a8a") + circ(1300, 270, 24, "#f4efd8")
    b += rect(1100, 440, 260, 260, "#5a3a24") + rect(1090, 430, 280, 18, "#3a2416")
    b += g(path("M-90 60 C-80 0 -40 -30 0 -30 C40 -28 60 0 70 30 L60 80 L-90 80 Z", "#140e10"), 1220, 380, 1.0) + "".join(ell(1170 - i * 40, 390 + i * 6, 30 + i * 10, 12 + i * 3, "#dfe6f4", op(f"{.4 - i * .1:.2f}")) for i in range(3))
    b += path("M1100 440 L700 900 L1260 900 L1360 440 Z", "#8ab0e0", e=op(.08))
    b += sheepskin_sleeper(640, 840, 1.5, 1, up=8)
    b += imp(1500, 120, 1.1, -1, "#4a3040") + imp(1400, 120, .9, -1, "#4a3040") + imp(70, 120, .9, 1, "#4a3040")
    return b


def peter_door_scene():
    b = stable_room(102)
    b += rect(60, 380, 520, 30, "#4a3424") + "".join(rect(60 + i * 130, 410, 14, 300, "#4a3424") for i in range(5))
    # the door frame, the holy door hung on hinges, a rope over a pulley to a cobblestone weight
    b += rect(1050, 180, 330, 530, "#140c0a") + vgrad(1070, 200, 290, 490, "#2a3a6a", "#3a4a74")
    b += peter_door(1150, 200, 220, 490, ajar=14)
    b += cow_head(1110, 470, 1.1, -1)
    b += "".join(rect(1140, y, 30, 18, "#2a2a30", 3) for y in (240, 620))
    b += circ(1450, 170, 22, "#5a5a60") + path("M1450 170 L1300 250", "none", "#b8a070", 4) + line(1468, 172, 1468, 420, "#b8a070", 4) + ell(1468, 440, 34, 26, "#8a8680")
    b += sheepskin_sleeper(560, 850, 1.5, 1, up=30)
    b += g(line(0, 0, 70, -10, "#5a3a24", 10) + path("M70 -24 L100 -26 L102 6 L72 4 Z", "#8a8a90"), 760, 880, 1.0)
    b += imp(1520, 120, 1.0, -1, "#4a3040") + imp(80, 120, .9, 1, "#4a3040") + imp(960, 712, .8, 1, "#4a3040")
    return b


def candles_vigil():
    b = rect(0, 0, W, H, "#2a1c18") + iconostasis(60, 600, 200, 1400) + rect(700, 330, 200, 270, "#2a1c18", 100) + rect(716, 346, 168, 254, "#4a2e22", 86)
    b += glow(800, 140, 500, "#ffd890", .35) + vgrad(0, 600, W, 300, "#4a3424", "#1c120c")
    # the abbot and a priest-monk at the table with the loaves
    b += table(800, 650, 260, 140, "#c8a040")
    b += "".join(ell(760 + i * 40, 642, 22, 14, "#d8a860") for i in range(3))
    b += amonk(640, 760, 1.05, 1, coat="#c89a3a", trousers="#16131a", beard=("#b0aca4", 50), hair="#b0aca4", arm=[(30, 40), (60, 20)])
    b += amonk(960, 760, 1.05, -1, coat="#7a2a2a", trousers="#16131a", arm=[(30, 40), (60, 20)])
    # the pilgrim woman with her candle
    b += woman(250, 880, 1.05, 1, dress="#4a4a52", hair="#6a6a70", style="scarf", arm=[(40, 40), (90, 30)]) + candle(250 + 90 * 1.05, 880 + (-252 + 30) * 1.05, .9)
    # the lectern and the candlestand, Flyagin come up under it, candles showering down
    b += candlestand(1260, 860, 1.25, 7)
    b += path("M1040 860 L1060 660 L1150 660 L1170 860 Z", "#5a3a24") + path("M1030 670 L1180 650 L1170 620 L1040 640 Z", "#c89040") + rect(1070, 628, 70, 24, "#8a2e2a")
    b += '<g transform="rotate(-9 1440 880)">' + fold(1440, 880, 1.5, -1, arm=[(50, 50), (110, 70)], arm2=[(30, 60), (70, 100)], tilt=14) + "</g>"
    r = R(111)
    for _ in range(9):
        x, y, a = r.uniform(1120, 1400), r.uniform(480, 840), r.uniform(-80, 80)
        b += f'<g transform="translate({x:.0f} {y:.0f}) rotate({a:.0f})">' + rect(-3, -22, 7, 44, "#f4efe2") + "</g>"
    b += "".join(candle(x, 600, .6) for x in (320, 420, 1480))
    return b


def cellar_pit():
    b = vgrad(0, 0, W, 420, "#8ab8e0", "#dceaf0") + church(1230, 380, .85) + belfry(260, 380, .55) + tree(1500, 400, 220, seed=121) + tree(120, 400, 200, seed=122)
    b += rect(0, 380, W, 40, "#7a9a4a") + tufts(5, 380, 420, 30, "#5a7a30")
    b += pit(520, 1100, 420, 860)
    b += line(560, 410, 600, 700, "#b8a070", 4)
    b += quern(820, 840, 1.0) + g(path("M-60 0 C-40 -40 40 -40 60 0 Z", "#f0f0ec"), 1000, 850, .9)
    b += g(rect(-50, -96, 100, 22, "#6a4428", 4) + rect(-44, -74, 14, 74, "#6a4428") + rect(30, -74, 14, 74, "#6a4428"), 690, 860, 1.3) + man(730, 860, 1.3, 1, coat="#16131a", trousers="#16131a", shirt="#16131a", hair="#8f939a", style="short", moust="#8f939a", wide=1.3, tall=1.05, sit=True, arm=[(60, 70), (115, 128)], arm2=[(40, 60), (90, 110)]) + kolpak_at(730, 860, 1.3, 1, 1.05, True)
    # comrades above at the edge, talking down to him
    b += amonk(430, 410, .85, 1, arm=[(30, 40), (60, 70)], tilt=12) + amonk(1010, 410, .85, -1, beard=("#3a2a20", 40), hair="#3a2a20", tilt=14) + amonk(1440, 410, .8, -1, beard=("#a8a49c", 50), hair="#a8a49c")
    return b


def pit_newspaper():
    b = starsky(131, 80, 420, "#0c1030", "#2a3060") + circ(1350, 110, 40, "#f4efd8") + glow(1350, 110, 160, "#f4efd8", .4)
    b += path("M180 380 L180 220 L430 220 L430 380 Z", "#3a3c58") + onion(305, 220, 1.0, "#2a3a5a")
    b += rect(0, 380, W, 40, "#1e2a24")
    b += pit(520, 1100, 420, 860, night=True)
    b += path("M680 420 L620 860 L1000 860 L920 420 Z", "#c8d4f0", e=op(.08))
    b += kneel(780, 850, 1.3, 1, bow=0, hands="pray")
    b += g(rect(-40, -10, 80, 14, "#6a3a2a", 2), 980, 856, 1.0)
    b += candle(1030, 852, .7)
    b += amonk(1180, 410, .9, -1, beard=("#4a3a2a", 40), hair="#4a3a2a", arm=[(30, 40), (70, 60)], tilt=14)
    b += paper(1040, 470, 120, 80, -24, True, "#e8e0c8")
    return b


def ladoga_silence():
    b = vgrad(0, 0, W, 520, "#3a3a70", "#a86a7a", "#f4b070", "#f8d898") + glow(1240, 470, 420, "#ffe0a0", .7) + circ(1240, 470, 60, "#ffe6b0")
    b += water(470, 720, ("#d89870", "#6a5a80", "#3a3a60"), 141, 50, "#ffe0b0", .5, 4)
    b += path("M180 470 C260 452 380 450 460 470 Z", "#3a2e4a") + g(church(0, 0, .3, "#2a2a4a", "#e8d8d0"), 320, 462)
    b += "".join(path(f"M{x} {y} q12 -10 24 0 q12 -10 24 0", "none", "#2a2430", 3) for x, y in ((600, 220), (680, 260), (900, 180)))
    b += deck(700) + rail(620, 0, W)
    b += man(180, 860, 1.0, 1, coat="#2a2a34", hair="#5a4a3a", moust="#5a4a3a", sit=True, seat="#5a3a24") + tophat_at(180, 860, 1.0, 1, 1.0, True)
    b += man(360, 860, 1.0, 1, coat="#5a3a2a", hair="#8a6a4a", beard=("#8a6a4a", 46), sit=True, seat="#5a3a24")
    b += fold(960, 880, 1.65, 1, arm=[(10, 60), (20, 110)], arm2=[(-10, 60), (6, 110)])
    return b


PICS = [
    ("19a_willow_road", willow_road), ("19b_koisu_colonel", koisu_colonel), ("19c_koisu_swim", koisu_swim), ("19d_colonel_tent", colonel_tent),
    ("19e_fita_bureau", fita_bureau), ("19f_show_booth", show_booth), ("19g_fairy_fortune", fairy_fortune), ("19h_monastery_coachman", monastery_coachman),
    ("20a_steamer_deck", steamer_deck), ("20b_elder_prostrations", elder_prostrations), ("20c_stable_sighs", stable_sighs), ("20d_peter_door", peter_door_scene),
    ("20e_candles_vigil", candles_vigil), ("20f_cellar_pit", cellar_pit), ("20g_pit_newspaper", pit_newspaper), ("20h_ladoga_silence", ladoga_silence),
]

if __name__ == "__main__":
    os.makedirs("art", exist_ok=True)
    for n, f in PICS:
        artlib._ids[0] = 0
        open(f"art/{n}.svg", "w").write(svg(f()))
    print(len(PICS), "pictures")

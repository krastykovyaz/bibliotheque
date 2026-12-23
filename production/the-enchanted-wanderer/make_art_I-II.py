#!/usr/bin/env python3
"""Pictures for The Enchanted Wanderer, chapters I and II (the Ladoga steamer, the Filaret story, the horse-tamer; Count K.'s stables, the monk and the whip, the precipice).
Run from the book folder:  ../pipeline/.venv/bin/python make_art_I-II.py   -> art/01*.svg, art/02*.svg"""
import math
import artlib
from art_common import *


# ---------------------------------------------------------------- small helpers of this file
def head_y(y, s, tall=1.0, sit=False):
    """y of the head centre of a man() with feet at y."""
    hip = -100 if sit else -140 * tall
    return y + s * (hip - 122 * tall - 40)


def hat_at(x, y, s, flip, tall, shape, sit=False):
    hip = -100 if sit else -140 * tall
    top = hip - 122 * tall - 40 - 34
    return g(f'<g transform="translate(0 {top:.0f})">{shape}</g>', x, y, s, flip)


def peaked_cap(col="#2a2a34"):
    return path("M-24 10 Q-20 -18 8 -20 Q30 -18 32 8 Z", col) + path("M14 6 L46 10 L30 14 Z", "#17121a") + rect(-24, 4, 58, 7, "#17121a")


def top_hat(col="#1c1a20"):
    return rect(-20, -44, 46, 52, col, 3) + rect(-30, 4, 66, 8, col, 3) + rect(-20, -6, 46, 7, "#6a4a30")


def low_hat(col="#2a2420"):
    return path("M-20 8 Q-18 -26 6 -26 Q28 -26 30 8 Z", col) + ell(5, 8, 40, 7, col)


def klobuk():
    """the white cowl of a metropolitan, with a veil falling behind and a small cross on top."""
    return path("M-26 12 Q-30 -40 4 -46 Q36 -40 32 12 Z", "#f4f1ea") + path("M-26 6 Q-46 50 -40 96 L-14 96 L-10 10 Z", "#e8e4dc") + line(4, -46, 4, -66, GOLD, 4) + line(-5, -58, 13, -58, GOLD, 4)


def hand_at(x, y, s, flip, arm, tall=1.0, sit=False):
    hip = -100 if sit else -140 * tall
    sh = hip - 122 * tall
    return x + arm[1][0] * s * flip, y + s * (sh + arm[1][1])


def lie(fig, x, y, a=90, s=1.0):
    return f'<g transform="translate({x:.0f} {y:.0f}) rotate({a}) scale({s:.3f})">{fig}</g>'


def ghost(inner, o=.55):
    return f'<g opacity="{o}">{inner}</g>'


def whip(x, y, s=1.0, flip=1, lash="M0 0 L60 -120 Q90 -170 150 -150 Q200 -130 230 -170"):
    """handle from the hand at (x, y) and a curling lash."""
    return g(line(0, 0, 50, -100, "#3a2414", 9) + path(lash, "none", "#2a1a10", 4), x, y, s, flip)


def firs(seed, x0, x1, base, h0, h1, col="#24382c", n=40):
    r = R(seed)
    b = ""
    for _ in range(n):
        x, h = r.uniform(x0, x1), r.uniform(h0, h1)
        b += path(f"M{x - h * .2:.0f} {base} L{x:.0f} {base - h:.0f} L{x + h * .2:.0f} {base} Z", col)
    return b


def church(x, y, s=1.0, wall_="#ece6d8", dome="#3a6a52", gold=False):
    dc = GOLD if gold else dome
    b = rect(-90, -120, 180, 120, wall_) + path("M-96 -118 L0 -150 L96 -118 Z", "#8a8a84") + rect(-30, -200, 60, 80, wall_)
    b += path("M-34 -198 C-40 -240 -10 -250 0 -282 C10 -250 40 -240 34 -198 Z", dc) + line(0, -282, 0, -312, GOLD, 4) + line(-10, -300, 10, -300, GOLD, 4)
    b += rect(110, -230, 50, 230, wall_) + path("M106 -228 L135 -290 L164 -228 Z", dc) + line(135, -290, 135, -318, GOLD, 3)
    for dx in (-60, -20, 20, 60):
        b += rect(dx - 8, -96, 16, 40, "#5a5a64", 8)
    b += rect(123, -200, 24, 40, "#3a3a44", 12) + rect(-12, -50, 24, 50, "#4a3a2c", 10)
    for cx in (-62, 62):
        b += rect(cx - 12, -150, 24, 30, wall_) + path(f"M{cx-16} -148 C{cx-18} -170 {cx} -176 {cx} -190 C{cx} -176 {cx+18} -170 {cx+16} -148 Z", dc)
    return g(b, x, y, s)


def steamer(x, y, s=1.0, flip=1):
    """a Ladoga paddle steamer; y = waterline."""
    b = path("M-430 -70 L420 -70 L470 -90 L440 0 L-400 0 Z", "#2a2226") + rect(-430, -78, 900, 10, "#7a2a2a")
    b += rect(-300, -136, 470, 66, "#ece4d2") + "".join(rect(-280 + i * 44, -122, 24, 26, "#3a4a5a", 4) for i in range(10)) + rect(-310, -144, 490, 10, "#8a6a4a")
    b += path("M-150 -70 A110 110 0 0 1 70 -70 Z", "#4a3a34") + "".join(line(-40, -70, -40 + 100 * math.cos(a), -70 - 100 * math.sin(a), "#2a2226", 4) for a in (0.3, 0.8, 1.3, 1.8, 2.3, 2.8))
    b += rect(-70, -330, 46, 190, "#1c1a1e") + rect(-70, -300, 46, 18, "#b8343a")
    b += line(260, -140, 260, -380, "#3a2a24", 6) + line(-360, -78, -360, -330, "#3a2a24", 6) + line(260, -380, 450, -86, "#3a2a24", 2) + line(260, -380, -360, -330, "#3a2a24", 2)
    b += path("M-360 -330 L-300 -320 L-360 -308 Z", "#c8c4bc") + rect(180, -170, 80, 30, "#ece4d2")
    smoke = "".join(circ(-60 - i * 70, -360 - i * 22 + (i % 2) * 14, 30 + i * 9, "#8a8a92", op(f"{.75 - i * .1:.2f}")) for i in range(7))
    return g(smoke + b, x, y, s, flip)


def rail(y, col="#4a3226", x0=0, x1=W):
    return rect(x0, y, x1 - x0, 14, col, 4) + rect(x0, y + 56, x1 - x0, 8, col, 3) + "".join(rect(x, y, 10, 120, col) for x in range(x0 + 20, x1, 120))


def deck(y):
    return vgrad(0, y, W, H - y, "#b89a70", "#6a4e34") + "".join(line(0, y + 14 + i * i * 7, W, y + 14 + i * i * 7, "#5a3e28", 3, op(.5)) for i in range(1, 12))


def bench(x, y, w=300, col="#5a3a24", s=1.0):
    """a deck bench whose seat is at the hip height of a man() sitting at scale s with feet at y."""
    h = 100 * s
    return rect(x - w / 2, y - h, w, 18, col, 4) + rect(x - w / 2 + 10, y - h + 14, 14, h - 14, col) + rect(x + w / 2 - 24, y - h + 14, 14, h - 14, col)


def merchant(x, y, s=1.0, flip=1, **k):
    k.setdefault("coat", "#2e3e66")
    return man(x, y, s, flip, hair="#6a4a2c", style="short", beard=("#6a4a2c", 46), wide=1.2, **k) + hat_at(x, y, s, flip, 1.0, peaked_cap("#24202a"))


def philosopher(x, y, s=1.0, flip=1, **k):
    k.setdefault("coat", "#5a4a3c")
    return man(x, y, s, flip, hair="#3a2c24", style="short", moust="#3a2c24", wide=.85, tall=1.02, **k)


def rarey(x, y, s=1.0, flip=1, **k):
    k.setdefault("coat", "#7a5a34")
    return man(x, y, s, flip, hair="#c8743a", style="short", beard=("#c8743a", 26), trousers="#4a4036", **k)


def boy(x, y, s=1.0, flip=1, **k):
    """Golovan as an eleven-year-old postilion: dark hair, big head, red postilion jacket."""
    k.setdefault("coat", "#9a2e2a")
    return man(x, y, s, flip, hair="#2c2018", style="short", wide=1.05, tall=.78, trousers="#2a2a3a", **k)


def severyan(x, y, s=1.0, flip=1, **k):
    k.setdefault("coat", "#38465a")
    return man(x, y, s, flip, hair="#3a2a1c", style="short", beard=("#3a2a1c", 50), wide=1.2, **k) + hat_at(x, y, s, flip, 1.0, low_hat("#1e1a1c"), sit=k.get("sit", False))


def peasant(x, y, s=1.0, flip=1, **k):
    k.setdefault("coat", "#8a7a5a")
    return man(x, y, s, flip, hair="#a07040", style="short", beard=("#a07040", 40), wide=1.2, trousers="#4a4a5a", **k)


def countess(x, y, s=1.0, flip=1, **k):
    k.setdefault("dress", "#6a4a6a")
    return woman(x, y, s, flip, hair="#8a8078", style="bun", **k)


def old_monk(x, y, s=1.0, flip=1, **k):
    """the little old monk on the cart: grey, a novice's cap."""
    k.setdefault("coat", "#2a2630"); k.setdefault("trousers", "#2a2630")
    return man(x, y, s, flip, hair="#b8b4ac", style="short", beard=("#b8b4ac", 34), wide=.85, tall=.92, **k) + hat_at(x, y, s, flip, .92, path("M-26 14 Q-26 -20 4 -22 Q32 -20 32 14 Z", "#17141a"))


def fly_old(x, y, s=1.0, flip=1, sit=False, **k):
    """flyagin_old that can also sit (the kolpak follows the head)."""
    if not sit:
        return flyagin_old(x, y, s, flip, **k)
    k.setdefault("coat", "#16131a"); k.setdefault("trousers", "#16131a"); k.setdefault("shirt", "#16131a")
    return man(x, y, s, flip, hair="#8f939a", style="short", moust="#8f939a", wide=1.3, tall=1.05, sit=True, **k) + kolpak(x, y + (140 * 1.05 - 100) * s, s, flip, 1.05)


def rider(fig_fn, x, y, s=1.0, flip=1, hs=1.15, hcol="#4a2c1c", fs=.95, arm=None, arm2=None, legcol="#2a2a3a", **k):
    """a horse at (x, y) scale hs, and fig_fn sitting astride: the far leg hidden by the horse, the near leg bent along the flank."""
    seat_x, seat_y = x - 20 * hs * flip, y - 192 * hs
    fig = fig_fn(seat_x, seat_y + 140 * 1.05 * fs, fs, flip, arm=arm, arm2=arm2, **k)
    hb = horse(x, y, hs, flip, hcol)
    saddle = g(path("M-64 -200 Q-20 -184 34 -200 L28 -172 Q-20 -162 -58 -174 Z", "#5a2a1c"), x, y, hs, flip)
    leg = g(path("M0 -6 L40 62 L22 128", "none", legcol, 30) + ell(34, 134, 24, 10, INK), seat_x, seat_y, fs, flip)
    return fig + hb + saddle + leg


def cart(x, y, s=1.0, flip=1, hay=True):
    """a peasant cart (telega), y = ground under the wheels."""
    b = path("M-170 -110 L170 -110 L150 -60 L-150 -60 Z", "#7a5434") + line(-170, -110, 170, -110, "#4a3020", 6)
    if hay:
        b += path("M-180 -108 C-170 -170 -60 -190 40 -178 C120 -172 180 -150 186 -108 Z", "#d8b860") + "".join(path(f"M{a} -120 q10 -16 24 -6", "none", "#b8963a", 3) for a in range(-150, 160, 40))
    for wx in (-100, 100):
        b += circ(wx, -50, 50, "#4a3020") + circ(wx, -50, 38, "none", 'stroke="#2a1a12" stroke-width="5"') + "".join(line(wx, -50, wx + 38 * math.cos(a), -50 + 38 * math.sin(a), "#2a1a12", 4) for a in (0, 1.05, 2.1, 3.14, 4.2, 5.25))
    b += line(170, -86, 300, -130, "#4a3020", 8)
    return g(b, x, y, s, flip)


def calash(x, y, s=1.0, flip=1, top_open=True):
    """an open calash (or a closed carriage); y = ground."""
    b = path("M-200 -170 L120 -170 C150 -170 170 -150 170 -110 L-190 -110 Z", "#2a2430") + rect(-200, -116, 380, 20, "#4a3a2c", 6)
    if top_open:
        b += path("M-200 -170 C-220 -230 -170 -260 -130 -250 L-120 -170 Z", "#1c1822")
    else:
        b += path("M-200 -170 L-180 -320 L130 -320 L150 -170 Z", "#2a2430") + rect(-150, -300, 110, 90, "#c8b890", 6) + rect(-20, -300, 110, 90, "#c8b890", 6)
    b += rect(150, -230, 70, 16, "#3a2a1c", 4) + line(176, -214, 176, -110, "#3a2a1c", 8)
    for wx, r in ((-130, 62), (120, 48)):
        b += circ(wx, -r, r, "#17121a") + circ(wx, -r, r - 12, "#7a5a34") + circ(wx, -r, 8, "#17121a") + "".join(line(wx, -r, wx + (r - 12) * math.cos(a), -r + (r - 12) * math.sin(a), "#17121a", 3) for a in (0, 1.05, 2.1, 3.14, 4.2, 5.25))
    b += line(200, -120, 330, -150, "#17121a", 7)
    return g(b, x, y, s, flip)


def accordion(x, y, s=1.0):
    b = rect(-60, -40, 26, 80, "#8a2a2a", 4) + rect(34, -40, 26, 80, "#8a2a2a", 4) + "".join(rect(-34 + i * 10, -36, 8, 72, "#2a2a3a" if i % 2 else "#d8c8a8") for i in range(7))
    b += "".join(circ(-47, -24 + j * 16, 4, "#e8e0c8") for j in range(4))
    return g(b, x, y, s)


def icon(x, y, s=1.0):
    """an icon in a gold frame with a small burning lamp under it (no lettering)."""
    b = rect(-60, -80, 120, 160, GOLD, 4) + rect(-50, -70, 100, 140, "#5a3a24") + circ(0, -30, 26, "#d8a840") + ell(0, -26, 14, 17, "#c89a6a") + path("M-34 70 L-30 0 Q0 -10 30 0 L34 70 Z", "#7a2a2a")
    b += line(0, 80, 0, 120, "#3a2a1c", 2) + path("M-20 120 L20 120 L12 146 L-12 146 Z", "#9a2a2a") + path("M0 108 C8 116 6 122 0 124 C-6 122 -8 116 0 108 Z", "#ffd04a")
    return glow(x, y + 126 * s, 120 * s, "#ffcf70", .6) + g(b, x, y, s)


def geese(seed, x0, y0, n=7, s=1.0, col="#2a2a30"):
    r = R(seed)
    return "".join(g(path("M-14 0 q7 -12 14 0 q7 -12 14 0 L0 5 Z", col), x0 + i * 40 * s + r.uniform(-6, 6), y0 + abs(i - n // 2) * 16 * s, s) for i in range(n))


def birches(seed, xs, base, h, flip=1):
    r = R(seed)
    b = ""
    for x in xs:
        hh = h * r.uniform(.85, 1.1)
        b += rect(x - 7, base - hh, 14, hh, "#efece2") + "".join(rect(x - 7, base - hh + r.uniform(0, hh), 10, 4, "#2a2a28") for _ in range(6))
        b += "".join(ell(x + r.uniform(-.3, .3) * hh * .6, base - hh * r.uniform(.7, 1.05), r.uniform(.12, .2) * hh, r.uniform(.08, .13) * hh, r.choice(["#6a9a3a", "#88b04a", "#5a8a34"])) for _ in range(9))
    return b


# ---------------------------------------------------------------- chapter I: the Ladoga steamer
def lake_sky(top="#8aa6c4", bot="#dfe6e6"):
    return vgrad(0, 0, W, 520, top, bot)


def p01a_steamer_korela():
    b = lake_sky("#7d9cbc", "#e6eae4") + glow(1180, 140, 420, "#fff6dc", .45)
    b += "".join(ell(x, y, rx, 26, "#f4f2ee", op(.7)) for x, y, rx in ((240, 150, 180), (620, 90, 140), (1020, 200, 220), (1400, 110, 160)))
    b += sea(470, cols=("#7894a8", "#3c5a72"), seed=11, foam=.35)
    # the far shore of Korela: low grey wooden town, a church, firs, the landing stage
    b += path("M0 500 C200 470 400 462 620 476 L620 520 L0 520 Z", "#4a5a4c") + firs(12, 0, 620, 500, 40, 90, "#2e4234", 46)
    b += "".join(g(rect(-34, -30, 68, 30, "#8a8478") + path("M-40 -28 L0 -52 L40 -28 Z", "#5a4a40"), x, 504, .9) for x in (120, 200, 290, 360, 450))
    b += church(260, 500, .55, "#e4ded0", "#4a6a5a") + rect(380, 500, 260, 12, "#5a4a3a") + "".join(rect(x, 500, 6, 30, "#3a2a24") for x in range(390, 640, 40))
    b += path("M1100 480 C1300 460 1500 470 1600 466 L1600 500 L1100 500 Z", "#6a7a70") + firs(13, 1120, 1600, 486, 24, 50, "#4a5a50", 30)
    b += steamer(960, 660, 1.1, -1)
    b += g(boat(0, 0, 1, 1), 300, 720, .7) + geese(14, 1250, 260, 5, .8)
    return b


def p01b_monk_on_deck():
    b = lake_sky("#86a2c0", "#e2e8e4") + sea(430, 560, cols=("#6e8ea6", "#4a6a84"), seed=21, foam=.3)
    b += path("M760 438 C860 400 1020 396 1160 430 L1160 440 L760 440 Z", "#3a4c40") + firs(22, 780, 1150, 432, 26, 56, "#2a3c30", 30) + church(960, 420, .32, "#ece6d8", "#3a6a52")
    b += deck(560) + rail(430)
    b += line(1500, 0, 1500, 560, "#3a2a24", 14) + path("M1500 40 L1360 420", "none", "#6a5a4a", 3)
    b += philosopher(260, 860, 1.3, 1, arm=[(30, 60), (50, 100)], arm2=[(10, 70), (24, 110)])
    b += merchant(470, 880, 1.38, 1, arm=[(34, 50), (70, 40)])
    b += man(660, 860, 1.25, 1, coat="#4a4a3a", hair="#7a5a3a", moust="#7a5a3a", arm=[(20, 60), (40, 100)]) + hat_at(660, 860, 1.25, 1, 1.0, peaked_cap("#4a3a2a"))
    b += woman(820, 870, 1.25, 1, dress="#6a7a5a", hair="#5a4030", style="scarf", arm=[(20, 60), (30, 96)])
    b += flyagin_old(1180, 890, 1.75, -1, arm=[(-4, 66), (6, 118)], arm2=[(10, 70), (30, 112)])
    b += rect(1105, 890 - 1.75 * 140 - 10, 150, 18, "#3a2618", 4)
    return b


def p01c_sergius_appears():
    b = wall("#3e4c48", "#36433f", "#3a2a20", 640)
    # the doors open, light streaming in
    b += rect(1040, 120, 300, 520, "#2a1c16") + vgrad(1060, 140, 260, 500, "#fff6d8", "#f2d896") + glow(1190, 380, 420, "#fff0c0", .55)
    b += path("M1060 140 L1000 160 L1000 640 L1060 640 Z", "#4a3022") + path("M1320 140 L1390 160 L1390 640 L1320 640 Z", "#4a3022")
    b += path("M1060 640 L1320 640 L1500 900 L900 900 Z", "#fff0c0", e=op(.25))
    b += icon(250, 260, .9) + rug(560, 810, 420, "#5a2a2c")
    # the sofa and his Grace dozing with a book
    b += g(rect(-200, -150, 400, 110, "#5a2a34", 22) + rect(-222, -118, 52, 118, "#5a2a34", 18) + rect(170, -118, 52, 118, "#5a2a34", 18) + rect(-180, -60, 360, 56, "#6e3a40", 14), 560, 760)
    b += man(560, 760, 1.25, 1, coat="#2a2430", trousers="#2a2430", hair="#c8c4bc", style="long", beard=("#c8c4bc", 54), sit=True, arm=[(30, 60), (70, 90)], arm2=[(20, 70), (60, 96)])
    b += hat_at(560, 760, 1.25, 1, 1.0, klobuk(), sit=True)
    b += g(rect(-34, -8, 68, 12, "#7a2a20", 3) + rect(-32, -14, 64, 8, "#f2ead6"), 640, 760 - 1.25 * 66)
    # St Sergius in the door
    b += glow(1190, 330, 220, "#fffbe8", .7)
    b += man(1200, 650, 1.45, -1, coat="#5a4630", trousers="#4a3a2a", hair="#d8d4cc", style="long", beard=("#d8d4cc", 70), wide=1.0, arm=[(-10, 60), (-30, 30)], arm2=[(6, 70), (12, 116)])
    return b


def p01d_vision_knights():
    b = vgrad(0, 0, W, H, "#0c1418", "#1c2a2a", "#2a3a34") + starsky(31, 50, 520, "#0b1216", "#1a2626")
    b += glow(300, 520, 500, "#5a7a5a", .25) + glow(1100, 420, 600, "#3a5a40", .25)
    knight = lambda *a, **k: man(*a, coat="#2e6a3c", trousers="#1e3a26", hair="#17141a", style="short", **k)
    # the cavalcade in green array on raven-black horses, galloping across the sky
    knights = ""
    for i, (x, y, s) in enumerate(((1060, 520, .5), (1230, 600, .52), (900, 600, .46), (1180, 450, .42), (760, 520, .42), (980, 420, .38), (640, 600, .4))):
        knights += rider(knight, x, y, 1, -1, s * 1.15, "#0e0c10", s, arm=[(-20, 40), (-50, 10)], legcol="#1e3a26")
        hx, hy = x - 20 * s * 1.15 * -1 + 6 * s * -1, y - 192 * s * 1.15 + s * (140 * 1.05 - 147 - 128 - 40 - 30)
        knights += path(f"M{hx-6:.0f} {hy:.0f} l6 {-34*s/.5:.0f} l8 {34*s/.5:.0f} Z", "#7aaa6a")
    b += knights
    # the proud stratopedarch in front with the dark banner and the serpent on it
    lx, ly, ls = 1420, 720, .7
    arm = [(-26, -50), (-30, -120)]
    hx, hy = hand_at(lx - 20 * ls * 1.15 * -1, ly - 192 * ls * 1.15 + 147 * ls, ls, -1, arm, 1.0)
    b += line(hx, hy + 120, hx - 20, hy - 220, "#4a4a40", 7)
    fx, fy = hx - 20, hy - 220
    b += path(f"M{fx} {fy} L{fx-260} {fy+20} L{fx-220} {fy+80} L{fx-250} {fy+150} L{fx-4} {fy+120} Z", "#141a16")
    b += path(f"M{fx-30} {fy+50} C{fx-70} {fy+20} {fx-100} {fy+100} {fx-140} {fy+70} C{fx-170} {fy+50} {fx-190} {fy+90} {fx-220} {fy+80}", "none", "#8aaa5a", 7) + circ(fx - 28, fy + 50, 9, "#8aaa5a")
    b += rider(lambda *a, **k: man(*a, coat="#1e5a32", trousers="#0e2a1a", hair="#17141a", style="short", moust="#17141a", **k), lx, ly, 1, -1, ls * 1.15, "#0a080c", ls, arm=arm, legcol="#0e2a1a")
    # the dreary shades trailing like lean spring geese
    shades = ""
    for i in range(9):
        x, y = 470 - i * 50 + (i % 3) * 16, 380 + i * 24 + (i % 2) * 30
        shades += g(path("M0 -150 C30 -150 36 -110 30 -80 C40 -40 50 0 70 20 L-50 20 C-30 0 -26 -50 -24 -80 C-30 -110 -24 -150 0 -150 Z", "#cfd8e0") + ell(4, -160, 20, 24, "#dfe6ea"), x, y, .7 - i * .03, -1)
    b += ghost(shades, .42)
    # the monastery asleep below, one lit window
    b += path("M0 780 C300 760 700 770 1000 776 C1300 780 1500 766 1600 772 L1600 900 L0 900 Z", "#0a0e10")
    b += g(church(0, 0, 1, "#2a3234", "#1e2a28").replace("#5a5a64", "#1a1e22"), 420, 830, .8) + g(church(0, 0, 1, "#262e30", "#1a2624"), 1180, 820, .6)
    b += rect(220, 740, 120, 100, "#232a2c") + rect(260, 760, 30, 44, "#ffcf70") + glow(275, 782, 80, "#ffcf70", .6)
    return b


def p01e_merchant_asks():
    b = lake_sky("#9ab0c8", "#ece6d6") + glow(300, 120, 360, "#fff6dc", .4) + sea(430, 560, cols=("#7c96a8", "#526e84"), seed=41, foam=.3)
    b += path("M0 440 C200 420 360 418 520 436 L520 444 L0 444 Z", "#4a5a50") + firs(42, 0, 500, 438, 20, 40, "#3a4a40", 26) + geese(43, 1000, 200, 7, .7)
    b += deck(560) + rail(430)
    b += g(rect(-60, -120, 120, 120, "#6a5038", 6) + rect(-70, -128, 140, 14, "#4a3424", 4), 1460, 700)
    b += bench(1010, 860, 380, s=1.6)
    b += fly_old(1060, 860, 1.6, -1, sit=True, arm=[(-10, 60), (-30, 100)], arm2=[(-8, 70), (-6, 110)])
    b += merchant(700, 880, 1.45, 1, arm=[(40, 40), (110, 30)], arm2=[(10, 70), (30, 110)])
    b += philosopher(470, 870, 1.32, 1, arm=[(20, 60), (40, 96)], arm2=[(10, 70), (24, 110)])
    b += woman(130, 880, 1.25, 1, dress="#7a5a6a", hair="#4a3020", style="scarf", arm=[(16, 60), (28, 96)]) + man(290, 880, 1.3, 1, coat="#4a3a3a", hair="#5a3a24", style="short", moust="#5a3a24", arm=[(20, 60), (40, 100)]) + hat_at(290, 880, 1.3, 1, 1.0, peaked_cap("#2a2a34"))
    return b


def manege(seed):
    b = vgrad(0, 0, W, 620, "#c8b490", "#a8946e") + rect(0, 0, W, 40, "#7a6448")
    for x in range(120, W, 300):
        b += rect(x, 90, 150, 250, "#e8f0f2", 70) + rect(x + 70, 90, 10, 250, "#8a7454") + rect(x, 200, 150, 8, "#8a7454")
        b += path(f"M{x} 340 L{x+150} 340 L{x+250} 620 L{x-60} 620 Z", "#fff6e0", e=op(.14))
    b += "".join(rect(x, 0, 30, 620, "#9a8462") for x in range(0, W, 300))
    b += rect(0, 540, W, 80, "#6a5438") + rect(0, 534, W, 10, "#4a3824")
    b += vgrad(0, 620, W, 280, "#d8c08a", "#a88a5a") + tufts(seed, 640, 880, 0, "#000")
    return b


def p01f_maneater_horse():
    b = manege(51)
    # the vicious horse rearing up, two grooms hanging on the reins, Mr Rarey thrown on the sand, his hat rolling
    b += f'<g transform="translate(820 840) rotate(30)">{horse(0, 0, 1.4, -1, "#1c1418")}</g>'
    b += line(640, 440, 520, 640, "#2a1a10", 4) + line(660, 450, 1000, 640, "#2a1a10", 4)
    b += man(470, 870, 1.25, 1, coat="#6a5a44", hair="#4a3020", arm=[(30, 30), (60, -10)], arm2=[(30, 40), (56, 0)])
    b += man(1060, 880, 1.25, -1, coat="#5a5a48", hair="#7a5a30", moust="#7a5a30", arm=[(30, 30), (60, -10)], arm2=[(30, 40), (56, 0)])
    b += rarey(1330, 880, 1.25, -1, sit=True, arm=[(-10, 60), (-40, 110)], arm2=[(30, 40), (60, 10)], tilt=-10)
    b += rect(1404, 820, 34, 30, "#c8ccd4", 4) + g(top_hat("#1c1a20"), 1500, 870, 1.1)
    b += flyagin_young(200, 890, 1.5, 1, arm=[(30, 50), (14, 80)], arm2=[(30, 50), (18, 84)]) + hat_at(200, 890, 1.5, 1, 1.05, peaked_cap("#2a2a3a"))
    return b


def p01g_taming_at_fili():
    b = vgrad(0, 0, W, 520, "#7ab0e0", "#e4eee8") + glow(1300, 100, 380, "#fff6d0", .5)
    b += hill(470, "#8aa070", 61, 24) + "".join(dacha(x, 500, .32, wall_="#ece0c8", roof="#7a4a3a", veranda=False) for x in (240, 420, 1240, 1420))
    b += hill(540, "#6a8a48", 62, 40) + "".join(tree(x, 560, h, seed=60 + i) for i, (x, h) in enumerate(((120, 220), (600, 160), (1500, 240), (1100, 140))))
    b += vgrad(0, 600, W, 300, "#7a9a48", "#4a6a2c") + tufts(63, 620, 880, 50, "#a0b860")
    b += "".join(ell(x, y, rx, 30, "#d8c8a0", op(.55)) for x, y, rx in ((480, 830, 170), (330, 800, 120), (210, 820, 90)))
    # the man-eater galloping, Flyagin bare to the waist, whip up, cap in his left hand
    x, y, hs, fs = 820, 850, 1.5, 1.25
    arm, arm2 = [(20, -50), (40, -120)], [(50, 30), (110, 40)]
    b += rider(lambda *a, **k: flyagin_young(*a, coat=SKIN, shirt=SKIN, trousers="#2a3a5a", **k), x, y, 1, 1, hs, "#2a1c16", fs, arm=arm, arm2=arm2, legcol="#2a3a5a")
    fx, fy = x - 20 * hs, y - 192 * hs + 147 * fs
    hx, hy = hand_at(fx, fy, fs, 1, arm, 1.05)
    b += whip(hx, hy, 1.1, -1)
    hx2, hy2 = hand_at(fx, fy, fs, 1, arm2, 1.05)
    b += g(path("M-24 8 Q-20 -16 6 -18 Q28 -16 30 8 Z", "#2a2a3a") + path("M14 6 L40 10 L26 14 Z", "#17121a"), hx2 + 10, hy2 - 4, 1.1)
    b += "".join(path(f"M{a} {c} l18 -10 l8 16 Z", "#b06a3a") for a, c in ((420, 860), (470, 872), (380, 878)))
    # the grooms running off every which way
    b += man(160, 830, 1.0, -1, coat="#6a5a44", hair="#5a3a24", arm=[(30, -20), (50, -80)], arm2=[(-30, 40), (-60, 60)])
    b += man(1440, 840, 1.0, 1, coat="#5a5a48", hair="#7a5a30", arm=[(30, -20), (60, -70)], arm2=[(-30, 40), (-60, 60)])
    b += man(1290, 760, .8, 1, coat="#7a6a4a", hair="#3a2a20", arm=[(30, -20), (60, -70)])
    return b


def tavern(lit=True):
    b = wall("#6a4a34", "#5e4230", "#3a2418", 640) + rect(0, 0, W, 50, "#3a2418")
    b += "".join(rect(x, 300, 36, 220, "#7a5a3a", 4) + g(path("M-14 0 L-10 -60 L10 -60 L14 0 Z", "#3a5a3a") + rect(-5, -84, 10, 26, "#3a5a3a"), x + 18, 300) for x in ())
    b += rect(80, 160, 300, 18, "#4a2e1c") + "".join(g(path("M-14 0 L-12 -50 Q0 -60 12 -50 L14 0 Z", c) + rect(-5, -76, 10, 24, c), x, 160) for x, c in ((120, "#3a5a3a"), (170, "#5a3a24"), (220, "#2a3a4a"), (300, "#6a4a2a"), (340, "#3a5a3a")))
    b += rect(1380, 150, 160, 490, "#3a2418") + rect(1396, 166, 128, 474, "#4e3222") + circ(1500, 420, 8, GOLD)
    return b


def p01h_rarey_and_rum():
    b = tavern() + glow(760, 420, 700, "#ffc873", .3)
    b += lamp(760, 120, .8, halo=False).replace('translate(760 120)', 'translate(760 120) rotate(180)') if False else ""
    b += line(760, 0, 760, 160, "#2a1a10", 4) + g(path("M-60 0 L60 0 L40 40 L-40 40 Z", "#c8a050") + ell(0, 40, 40, 8, "#fff0c0"), 760, 160) + glow(760, 210, 380, "#ffcf70", .5)
    b += table(760, 660, 560, 200, "#d8ccb0")
    b += g(path("M-16 0 L-14 -70 Q0 -84 14 -70 L16 0 Z", "#5a2a14") + rect(-6, -100, 12, 32, "#5a2a14") + rect(-10, -48, 20, 26, "#e8dcc0"), 700, 650)
    b += "".join(g(path("M-12 0 L-14 -34 L14 -34 L12 0 Z", "#e8eef0", e=op(.8)) + rect(-12, -14, 24, 12, "#b0602a", 0, op(.7)), x, 652) for x in (820, 880))
    b += chair(1080, 880, 1.2, "#4a2e1c", -1)
    # Flyagin rises, glaring, the tumbler swung up
    up = [(-30, -40), (-20, -120)]
    b += flyagin_young(470, 890, 1.75, 1, arm=[(30, 60), (60, 90)], arm2=up)
    tx, ty = hand_at(470, 890, 1.75, 1, up, 1.05)
    b += g(path("M-14 0 L-16 -36 L16 -36 L14 0 Z", "#e8eef0", e=op(.85)), tx, ty - 4, 1.6)
    # Mr Rarey, red as a beet, shooting off to the door
    b += rarey(1300, 880, 1.5, 1, arm=[(40, 20), (90, 0)], arm2=[(-30, 50), (-70, 70)], tilt=12)
    b += g(top_hat("#1c1a20"), 1100, 890, 1.0)
    return b


def p01i_tale_begins():
    b = vgrad(0, 0, W, 520, "#3a4a7a", "#c87a5a", "#f6c080") + glow(1100, 470, 520, "#ffd890", .6) + circ(1100, 470, 60, "#ffe2a0")
    b += sea(470, 600, cols=("#c88a6a", "#5a4a6a"), seed=91, foam=.4)
    b += path("M0 476 C160 444 340 440 520 470 L520 480 L0 480 Z", "#2a2434") + firs(92, 10, 500, 472, 30, 70, "#221e2c", 30) + church(300, 470, .35, "#4a4458", "#2a2638")
    b += deck(600) + rail(470, "#2e2020")
    b += g(path("M-60 0 C-60 -30 60 -30 60 0 Z", "#8a7a5a") + ell(0, -2, 60, 14, "#6a5a3a"), 1380, 780)
    b += bench(790, 860, 300, "#3a2618", s=1.7) + fly_old(820, 860, 1.7, 1, sit=True, arm=[(30, 60), (60, 70)], arm2=[(20, 70), (40, 110)])
    b += merchant(1120, 880, 1.4, -1, arm=[(10, 70), (20, 110)]) + philosopher(1290, 880, 1.3, -1, arm=[(30, 50), (10, 80)])
    b += man(470, 880, 1.35, 1, coat="#3a3a4a", hair="#6a4a30", moust="#6a4a30", sit=False, arm=[(20, 60), (40, 100)]) + woman(300, 880, 1.25, 1, dress="#5a6a7a", hair="#3a2a20", style="scarf")
    b += geese(93, 1250, 250, 5, .7, "#2a1c2a")
    return b


# ---------------------------------------------------------------- chapter II
def mansion(x, y, s=1.0):
    b = rect(-360, -220, 720, 220, "#e8c878") + path("M-380 -218 L380 -218 L340 -260 L-340 -260 Z", "#6a8a7a") + path("M-140 -260 L0 -340 L140 -260 Z", "#f2e8d0")
    b += "".join(rect(dx - 12, -260, 24, 260, "#f6efe0") for dx in (-120, -60, 0, 60, 120)) + rect(-140, -270, 280, 14, "#f6efe0")
    for dx in (-320, -270, -220, 190, 240, 290):
        for dy in (-190, -100):
            b += rect(dx - 16, dy, 32, 56, "#5a6a7a") + line(dx, dy, dx, dy + 56, "#f6efe0", 3)
    b += rect(-40, -90, 80, 90, "#5a3a24")
    return g(b, x, y, s)


def stable_building(x, y, s=1.0):
    b = rect(-260, -150, 520, 150, "#a8724a") + path("M-290 -146 L0 -240 L290 -146 Z", "#6a4a3a") + "".join(rect(dx - 34, -120, 68, 120, "#4a2e1c", 4) + line(dx, -120, dx, 0, "#3a2014", 3) for dx in (-170, -60, 60, 170))
    return g(b, x, y, s)


def p02a_count_stables():
    b = vgrad(0, 0, W, 520, "#88b8e0", "#eef0e0") + glow(260, 100, 360, "#fff6d0", .5)
    b += hill(430, "#8aa06a", 71, 20) + mansion(560, 470, .62) + "".join(tree(x, 470, h, seed=70 + i) for i, (x, h) in enumerate(((180, 200), (330, 160), (860, 190), (980, 150))))
    b += stable_building(1300, 560, .9)
    b += vgrad(0, 520, W, 380, "#b8a070", "#7a6440") + tufts(72, 560, 880, 30, "#8a7a4a")
    b += "".join(rect(x, 540, 10, 70, "#5a3a24") for x in range(0, W, 110)) + rect(0, 552, W, 8, "#5a3a24") + rect(0, 584, W, 8, "#5a3a24")
    # the wild Kirghiz horses squinting up at the sky like birds
    b += horse(330, 760, .95, 1, "#c8a46a").replace("C126 -190 126 -150", "C126 -190 126 -150")
    b += f'<g transform="translate(600 820) rotate(-12)">{horse(0, 0, 1.05, -1, "#5a3a24")}</g>'
    b += horse(1000, 740, .85, 1, "#8a8478") + horse(1250, 800, 1.0, -1, "#2a1e1a")
    b += geese(73, 720, 120, 6, .8)
    # the boy Golovan and his father, coachman Severyan
    b += boy(830, 880, 1.15, -1, arm=[(30, 30), (50, -20)]) + severyan(660, 890, 1.35, 1, arm=[(20, 60), (50, 100)])
    b += g(path("M0 0 L44 -120", "none", "#3a2414", 7) + path("M44 -120 Q80 -150 120 -120 Q150 -96 170 -130", "none", "#2a1a10", 3), 660 + 50 * 1.35, 890 - 1.35 * (140 + 122 - 100))
    return b


def p02b_monks_road():
    b = vgrad(0, 0, W, 470, "#8cc0e8", "#f0f2e2") + glow(1350, 90, 380, "#fff6d0", .55)
    b += hill(420, "#9ab07a", 81, 16) + church(1400, 430, .5, "#f2ece0", "#3a7a5a") + vgrad(0, 440, W, 460, "#b8c070", "#6a8a3a")
    b += path("M0 900 C300 760 600 600 1120 470 L1200 470 C900 600 760 760 900 900 Z", "#d8c8a0")
    b += birches(82, (40, 330, 760, 990, 1140, 1240), 600, 280) + birches(83, (1450, 1560), 900, 560)
    # the cart ahead with the little monk asleep on the hay, face down, arms spread
    b += horse(1250, 650, .6, 1, "#8a7a6a") + horse(1280, 660, .6, 1, "#6a5a4a") + cart(1080, 660, .7, 1)
    b += lie(old_monk(0, 0, 1.0, 1, arm=[(30, 20), (60, 40)], arm2=[(-30, 20), (-60, 40)]), 990, 566, 90, .55)
    # the postilion, standing in the stirrups, whip up
    x, y, hs, fs = 760, 820, 1.0, 1.0
    arm = [(30, -50), (50, -120)]
    b += rider(lambda *a, **k: boy(*a, **k), x, y, 1, 1, hs, "#c8a46a", fs, arm=arm, arm2=[(40, 40), (70, 30)], legcol="#2a2a3a")
    hx, hy = hand_at(x - 20 * hs, y - 192 * hs + 147 * fs, fs, 1, arm, .78)
    b += whip(hx, hy, 1.0, 1, "M0 0 L50 -100 Q60 -150 20 -170 Q-20 -190 -40 -150")
    # the count's calash behind with father on the box
    b += horse(470, 880, .85, 1, "#2a1e1a") + horse(520, 896, .85, 1, "#4a2c1c")
    cx = 160
    b += count(cx - 20, 900 - 153 + 95, .95, 1, sit=True, arm=[(30, 50), (60, 70)]) + pug(cx - 100, 900 - 150, .6)
    b += calash(cx, 900, .9) + severyan(cx + 160, 900 - 207 + 95, .95, 1, sit=True, arm=[(40, 30), (90, 30)])
    return b


def p02c_monk_in_dream():
    b = vgrad(0, 0, W, H, "#141a34", "#2a3058") + starsky(91, 60, 420, "#10142c", "#24284a")
    b += circ(1300, 140, 54, "#f4ecd0") + glow(1300, 140, 260, "#f4ecd0", .35)
    b += path("M0 520 L0 900 L1600 900 L1600 540 C1200 520 700 510 0 520 Z", "#1c2030") + stable_building(420, 540, 1.1).replace("#a8724a", "#3a3240").replace("#6a4a3a", "#2a2430").replace("#4a2e1c", "#1c1820")
    b += path("M40 900 C140 700 560 690 800 900 Z", "#8a7a4a") + path("M60 900 C160 740 540 730 760 900 Z", "#a89058")
    b += tufts(92, 740, 890, 30, "#6a5a30", 760)
    # the sleeping boy on the hay
    b += lie(boy(0, 0, 1.0, 1, arm=[(10, 60), (40, 80)]), 500, 800, -84, 1.05)
    # the little monk's ghost, weeping
    b += glow(1000, 560, 360, "#c8d8f0", .45)
    b += ghost(old_monk(1000, 860, 1.5, -1, arm=[(-10, 50), (-34, 10)], arm2=[(10, 60), (40, 20)], tilt=10), .62)
    return b


def p02d_precipice():
    b = vgrad(0, 0, W, 600, "#9ab8d8", "#f0ecd8") + glow(300, 120, 360, "#fff6d0", .4)
    b += path("M980 900 C1040 700 1200 640 1600 620 L1600 900 Z", "#8a9aa8", e=op(.8)) + path("M1100 900 C1200 780 1400 760 1600 760 L1600 900 Z", "#6a7a88")
    b += firs(102, 1000, 1600, 650, 30, 70, "#5a6a70", 24) + firs(103, 1100, 1600, 790, 50, 100, "#3a4a4a", 18)
    # the steep road along the edge, the cliff
    b += path("M0 300 L1000 560 L1020 900 L0 900 Z", "#8a6a48") + path("M0 380 L960 600 L960 640 L0 470 Z", "#c8b080") + path("M960 560 L1060 640 L1010 900 L940 900 Z", "#6a4a30")
    b += path("M960 600 C990 700 1000 800 980 900 L1030 900 C1050 800 1040 700 1000 600 Z", "#5a3a24")
    b += tree(140, 400, 260, seed=104) + tufts(105, 640, 880, 30, "#6a5a30", 900)
    # the carriage held back by the throttled wheelers at the very edge
    b += f'<g transform="rotate(14 640 560)">{calash(520, 610, .9, 1, top_open=False)}{horse(800, 620, .9, 1, "#3a2a24")}{horse(840, 630, .9, 1, "#5a3a24")}</g>'
    # the boy hanging on the end of the shaft over the chasm
    arm, arm2 = [(10, -60), (14, -120)], [(-10, -60), (-8, -120)]
    bx, by = 1060, 880
    hx, hy = hand_at(bx, by, 1.0, -1, arm, .78)
    b += line(860, 560, hx + 14, hy - 4, "#3a2a1c", 12)
    b += boy(bx, by, 1.0, -1, arm=arm, arm2=arm2)
    # father thrown off the box, getting up on the road above
    b += severyan(220, 460, .9, 1, arm=[(30, 20), (60, -30)], arm2=[(-20, 40), (-50, 40)])
    b += geese(106, 1260, 220, 5, .7)
    return b


def p02e_road_with_accordion():
    b = vgrad(0, 0, W, 520, "#a8c8e0", "#f2ead2") + glow(1200, 110, 360, "#fff6d0", .5)
    b += hill(460, "#a8b080", 111, 16) + church(1340, 470, .4, "#f2ece0", "#3a6a5a", gold=True) + church(1180, 474, .28, "#ece6d8", "#3a6a7a")
    b += vgrad(0, 470, W, 430, "#c8b060", "#8a8a40") + "".join(path(f"M0 {y} C500 {y-10} 1000 {y+10} 1600 {y}", "none", "#b89a48", 3, op(.6)) for y in range(520, 900, 40))
    b += path("M0 900 C400 760 800 640 1180 500 L1220 500 C900 640 700 780 600 900 Z", "#d8c8a0")
    b += tree(200, 560, 260, seed=112) + geese(113, 300, 160, 7, .8)
    b += horse(900, 820, 1.0, 1, "#8a6a44") + cart(640, 840, 1.0, 1, hay=True)
    b += peasant(650, 740, 1.3, 1, sit=True, arm=[(40, 40), (70, 40)], arm2=[(30, 50), (70, 60)]) + accordion(650 + 60 * 1.3, 740 - 1.3 * 190, 1.3)
    b += boy(520, 835, 1.05, 1, sit=True, arm=[(20, 50), (40, 80)])
    return b


def p02f_count_rooms():
    b = wall("#9a8a64", "#8e7e5a", "#3a251c", 640) + window(1150, 100, 280, 360, ("#a8c0d8", "#e6ece8"), rain=False, seed=121, curtain="#6a3040", garden=True)
    b += frame(160, 140, 230, 180, "#5a4a60") + rug(800, 830, 720, "#6a2a3c") + glow(800, 420, 620, "#ffe0a0", .2)
    b += g(rect(-200, -150, 400, 110, "#3a5a4a", 22) + rect(-222, -118, 52, 118, "#3a5a4a", 18) + rect(170, -118, 52, 118, "#3a5a4a", 18) + rect(-180, -60, 360, 56, "#4a6a5a", 14), 560, 800)
    b += countess(470, 800, 1.3, 1, sit=True, arm=[(20, 50), (40, 80)]) + count(680, 870, 1.4, 1, arm=[(40, 30), (110, 10)])
    b += boy(1000, 880, 1.15, -1, arm=[(30, 40), (40, 70)], arm2=[(30, 50), (40, 80)]) + accordion(1000 - 40 * 1.15, 880 - 1.15 * (140 * .78 + 122 * .78) + 90, 1.0)
    b += man(1300, 880, 1.3, -1, coat="#3a4a7a", hair="#8a5a30", style="short", shirt="#e8c860", arm=[(20, 60), (30, 110)])
    return b


PICS = [
    ("01a_steamer_korela", p01a_steamer_korela),
    ("01b_monk_on_deck", p01b_monk_on_deck),
    ("01c_sergius_appears", p01c_sergius_appears),
    ("01d_vision_knights", p01d_vision_knights),
    ("01e_merchant_asks", p01e_merchant_asks),
    ("01f_maneater_horse", p01f_maneater_horse),
    ("01g_taming_at_fili", p01g_taming_at_fili),
    ("01h_rarey_and_rum", p01h_rarey_and_rum),
    ("01i_tale_begins", p01i_tale_begins),
    ("02a_count_stables", p02a_count_stables),
    ("02b_monks_road", p02b_monks_road),
    ("02c_monk_in_dream", p02c_monk_in_dream),
    ("02d_precipice", p02d_precipice),
    ("02e_road_with_accordion", p02e_road_with_accordion),
    ("02f_count_rooms", p02f_count_rooms),
]

if __name__ == "__main__":
    import os, sys
    os.makedirs("art", exist_ok=True)
    only = sys.argv[1:]
    for n, fn in PICS:
        if only and not any(n.startswith(o) for o in only):
            continue
        artlib._ids[0] = 0
        open(f"art/{n}.svg", "w").write(svg(fn()))
    print(len(PICS), "pictures")

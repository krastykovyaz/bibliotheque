#!/usr/bin/env python3
"""Painter c: The Sealed Angel, pictures c09_englishwoman_curtain .. c12_small_icon (16 pictures)."""
import math
from artlib import *
from scenery import *
from heroes import *
from artlib import _id

DARKWOOD, LOG, LOG2 = "#2a1a12", "#4a3020", "#3a2418"


# ------------------------------------------------------------------ helpers
def shade(cx, cy, r, o=.7, col="#05030a", inner=.0):
    """Darkness everywhere except a lit area round (cx, cy)."""
    i = _id()
    return (f'<defs><radialGradient id="{i}" gradientUnits="userSpaceOnUse" cx="{cx}" cy="{cy}" r="{r}"><stop offset="{inner}" stop-color="{col}" stop-opacity="0"/>'
            f'<stop offset="1" stop-color="{col}" stop-opacity="{o}"/></radialGradient></defs><rect width="{W}" height="{H}" fill="url(#{i})"/>')


def logwall(y0, y1, x0=0, x1=W, col=LOG, col2=LOG2, step=54):
    b = rect(x0, y0, x1 - x0, y1 - y0, col)
    yy = y0
    k = 0
    while yy < y1:
        b += rect(x0, yy, x1 - x0, 4, "#00000055") + rect(x0, yy + step - 18, x1 - x0, 14, col2, 0, op(.45 if k % 2 else .25))
        k += 1
        yy += step
    return b


def floorboards(y0, col="#3a2618", col2="#241610"):
    return vgrad(0, y0, W, H - y0, col, col2) + "".join(line(800 + (x - 800) * .5, y0, x, H, "#00000066", 3) for x in range(-500, 2200, 150))


def skufia(x, y, col="#1e1a1c"):
    return path(f"M{x-24} {y-10} C{x-26} {y-40} {x+20} {y-42} {x+26} {y-12} Z", col) + rect(x - 25, y - 14, 52, 7, "#14101a", 3)


def hermit(x, y, s=1.0, flip=1, **k):
    """Elder Pamva as the small hunched old forest man in a little cap, a grey sacking robe, an axe at his belt (no heroes.py change)."""
    k.setdefault("coat", "#6a625a"); k.setdefault("trousers", "#3a3632")
    k.setdefault("tilt", 8)
    b = man(0, 0, .62, 1, hair="#bdbbb4", style="long", beard=("#c6c4be", 70), wide=.95, tall=.92, **k)
    tt = k["tilt"]
    cap = f'<g transform="scale(.62)">{skufia(6, -288 + (29 if k.get("sit") else 0))}</g>'
    # hunch: a lump on the back
    hunch = ell(-26, -146, 22, 20, k["coat"])
    ax = line(20, -86, 34, -52, "#4a3020", 4) + path("M28 -58 L46 -68 L42 -46 Z", "#8a8a90")
    return g(hunch + b + cap + ax, x, y, s, flip)


def boy(x, y, s=1.0, flip=1, **k):
    """Young Levonty in part 10-11: a thin beardless boy, fair-grey hair, a patched grey coat."""
    k.setdefault("coat", "#7a7a76"); k.setdefault("trousers", "#34322e"); k.setdefault("shirt", "#e4dfd2")
    return man(x, y, s * .84, flip, hair="#cfc29a", style="short", wide=.72, tall=.9, **k)


def lying(x, y, s=1.0, flip=1, coat="#7a7a76", hair="#cfc29a", cover=None, up=True, hands=False, eyes_open=True, blanket_col=None):
    """A person lying on the back, head on the left (a pillow log is the painter's job); (x, y) = the surface they lie on."""
    b = path("M-60 -6 C-60 -50 -10 -54 40 -50 C100 -48 170 -40 190 -16 L196 -4 L-60 -4 Z", coat)
    b += ell(190, -12, 18, 9, INK)
    b += path("M-64 -30 C-64 -60 -28 -64 -10 -58 L-10 -10 L-64 -10 Z", coat)
    hd = f'<g transform="translate(-86 -48) rotate(-90)">{head(0, 0, hair, "short")}</g>'
    if not eyes_open:
        hd += line(-95, -40, -85, -41, INK, 3)
    b += hd
    if hands:
        b += ell(30, -52, 20, 9, SKIN) + ell(54, -50, 18, 8, SKIN2)
    if cover:
        b += path("M-4 -6 C-4 -56 60 -64 120 -58 C170 -52 190 -34 196 -4 Z", cover, e=op(.96))
    return g(b, x, y, s, flip)


def bowing(x, y, s=1.0, flip=1, coat="#3f5f8f", hair="#d8b060"):
    """A man bowed to the ground on his knees, forehead low, hands flat before him."""
    b = limb("M-70 -30 L-40 -40 L0 -22", "#2a2622", 30) + ell(8, -14, 30, 10, INK)
    b += path("M-90 -34 C-80 -96 -10 -110 50 -78 C64 -62 70 -50 66 -40 L-40 -36 Z", coat)
    b += f'<g transform="translate(86 -52) rotate(70)">{head(0, 0, hair, "short")}</g>'
    b += limb("M30 -66 L92 -34 L124 -14", coat, 20) + ell(128, -12, 14, 7, SKIN)
    return g(b, x, y, s, flip)


def kneeler(x, y, s=1.0, flip=1, coat="#3f5f8f", hair="#d8b060"):
    """A man kneeling upright, shins on the floor behind him, hands folded down in front (face right)."""
    b = limb("M-40 -14 L-96 -14", "#2a2622", 26) + limb("M-6 -96 L46 -34", "#2a2622", 34) + ell(-100, -10, 14, 8, INK)
    b += path("M-34 -108 C-40 -190 -30 -250 -26 -268 C-4 -284 30 -284 44 -264 C52 -240 44 -170 34 -108 Z", coat)
    b += limb("M0 -240 L26 -170 L54 -130", coat, 20) + ell(58, -128, 11, 9, SKIN)
    b += head(8, -312, hair, "short")
    return g(b, x, y, s, flip)


def pines_far(y, seed, n, col, h0=260, h1=420):
    r = R(seed)
    return "".join(conifer(r.uniform(-40, W + 40), y + r.uniform(-10, 24), r.uniform(h0, h1), col, seed=i) for i in range(n))


def big_trunk(x, y0, y1, w=60, col="#2a1c14", col2="#3a281c"):
    b = path(f"M{x-w} {y1} C{x-w+10} {y1*.6:.0f} {x-w+4} {y0+200} {x-w+14} {y0} L{x+w-14} {y0} C{x+w-6} {y0+200} {x+w-10} {y1*.6:.0f} {x+w} {y1} Z", col)
    b += "".join(path(f"M{x-w*.6+i*w*.5:.0f} {y1} C{x-w*.6+i*w*.5+8:.0f} {y1*.6:.0f} {x-w*.6+i*w*.5-6:.0f} {y0+120} {x-w*.6+i*w*.5+4:.0f} {y0}", "none", col2, 6, op(.8)) for i in range(4))
    return b


def bookshelf(x, y, w, h, seed=1):
    r = R(seed)
    b = rect(x, y, w, h, "#2a1a12", 4)
    rows = 4
    for k in range(rows):
        yy = y + 12 + k * (h - 20) / rows
        b += rect(x + 6, yy + (h - 20) / rows - 8, w - 12, 8, "#4a3020")
        xx = x + 12
        while xx < x + w - 30:
            bw = r.uniform(14, 26)
            bh = r.uniform(.55, .85) * ((h - 20) / rows - 12)
            b += rect(xx, yy + (h - 20) / rows - 8 - bh, bw, bh, r.choice(["#6a2a2c", "#2f4a3a", "#7a5a2a", "#3a3a5a", "#5a4a3a", "#8a7a5a"]))
            xx += bw + 2
    return b


def gold_cord(x0, y0, x1, y1):
    return path(f"M{x0} {y0} Q{(x0+x1)/2:.0f} {y1+60:.0f} {x1} {y1}", "none", GOLD, 6) + circ(x1, y1 + 18, 10, GOLD) + path(f"M{x1} {y1} l-6 36 M{x1} {y1} l6 36", "none", GOLD, 5)


def banknote(x, y, rot=-10, col="#c8b48a"):
    return f'<g transform="translate({x} {y}) rotate({rot})">' + rect(-34, -16, 68, 32, col, 3) + rect(-28, -10, 56, 20, "none", 0, f'stroke="#7a6a44" stroke-width="2"') + circ(0, 0, 8, "#8a7a54") + "</g>"


def bed(x, y, w=330, h=100, frame="#4a3020", cover="#7a5a3a"):
    """A plank bed with a rough blanket; the top of the mattress is at y - h."""
    return (rect(x - 8, y - h - 14, 20, h + 14, frame) + rect(x + w - 12, y - h - 4, 20, h + 4, frame) +
            rect(x, y - h, w, 22, "#c8b896") + rect(x, y - h + 8, w, 14, cover) + rect(x + 10, y - 14, 18, 14, frame) + rect(x + w - 30, y - 14, 18, 14, frame))


def icon_corner(x, y, w=110, h=150, lamp_on=True):
    """A small old icon in the corner shelf with a red lamp before it (no figure details at this size: dark panel, gold halo, a pale face)."""
    b = rect(x - 8, y + h + 4, w + 16, 12, "#3a2418") + rect(x, y, w, h, "#4a2a14") + rect(x + 8, y + 8, w - 16, h - 16, "#6a3a1a")
    b += circ(x + w / 2, y + h * .36, 30, "#d9a850") + ell(x + w / 2, y + h * .36, 14, 18, "#e6c6a0") + path(f"M{x+w/2-34} {y+h-14} C{x+w/2-30} {y+h*.62:.0f} {x+w/2+30} {y+h*.62:.0f} {x+w/2+34} {y+h-14} Z", "#8a2a2a")
    if lamp_on:
        b += glow(x + w / 2, y + h + 40, 130, "#ff6a40", .55) + line(x + w / 2, y - 60, x + w / 2, y + h + 20, "#2a1a10", 3) + ell(x + w / 2, y + h + 30, 14, 10, "#c0382a") + circ(x + w / 2, y + h + 22, 5, "#ffd070")
    return b


def window_small(x, y, w, h, sky=("#1a2040", "#38426a"), moon_=False):
    b = rect(x - 12, y - 12, w + 24, h + 24, "#2a1a12", 3) + vgrad(x, y, w, h, *sky)
    if moon_:
        b += circ(x + w * .7, y + h * .3, 18, "#f0ead0")
    b += rect(x + w / 2 - 4, y, 8, h, "#2a1a12") + rect(x, y + h / 2 - 4, w, 8, "#2a1a12")
    return b


# ------------------------------------------------------------------ pictures
def englishwoman_curtain():
    b = wall("#3a4a3c", "#46564a", "#3a2418", 700)
    b += bookshelf(60, 90, 360, 480, 3) + bookshelf(1160, 90, 380, 400, 8)
    # window with the bridge-site night sky behind the writing bureau
    b += window(700, 150, 260, 270, ("#142040", "#35467a"), rain=False, garden=False, curtain="#274a34") + moon(860, 250, 22)
    # bureau (right)
    b += rect(1090, 520, 330, 20, "#4a3020", 4) + rect(1110, 540, 290, 170, "#3a2418") + rect(1130, 556, 120, 56, "#4a3020") + rect(1262, 556, 120, 56, "#4a3020") + rect(1110, 700, 22, 20, "#241610") + rect(1378, 700, 22, 20, "#241610")
    b += rect(1180, 500, 110, 24, "#f2ecd8", 2, op(.9)) + line(1200, 510, 1270, 510, "#b8b0a0", 2)
    # green curtain pulled back on a golden cord (left)
    b += path("M110 60 L420 60 L420 700 L110 700 Z", "#25402e") + "".join(path(f"M{150+i*52} 60 C{140+i*52} 300 {170+i*52} 520 {150+i*52} 700", "none", "#1a2e20", 14, op(.7)) for i in range(5))
    b += path("M110 52 L430 52 L430 84 L110 84 Z", "#4a3020") + circ(110, 68, 14, GOLD) + circ(430, 68, 14, GOLD)
    b += path("M420 60 C440 200 470 360 520 560 L560 700 L420 700 Z", "#2f5a3c") + path("M440 120 C480 240 500 330 540 460", "none", "#1e3a28", 10, op(.6))
    b += gold_cord(412, 340, 540, 470)
    b += rect(0, 700, W, 200, "#2e1c14", 0, op(.0))
    b += rug(760, 800, 520, "#5a2a2a")
    # armchair at the curtain (empty, woman has risen), knitting on seat
    b += rect(330, 560, 190, 150, "#6a3a30", 14) + rect(310, 600, 40, 120, "#5a2e28", 14) + rect(500, 600, 40, 120, "#5a2e28", 14) + rect(340, 706, 170, 16, "#2a1a12")
    b += path("M360 596 C400 574 460 574 500 596 L500 620 L360 620 Z", "#c8b8a0") + line(380, 588, 470, 568, "#d8c8a8", 4) + line(392, 596, 482, 572, "#d8c8a8", 4)
    # candle beside the armchair on a small table
    b += rect(550, 640, 46, 10, "#4a3020") + rect(566, 650, 14, 70, "#3a2418") + candle(573, 640, 1.0)
    b += glow(570, 600, 460, "#ffc873", .38)
    # Mark and Luka (right of centre) facing left toward the lady
    b += luka(1010, 820, 1.2, -1, arm=[(10, 70), (-10, 110)]) + mark(1190, 830, 1.15, -1, arm=[(10, 70), (4, 118)])
    b += hat_cap_in_hand(1160, 640)
    # the engineer at the bureau holds out two notes
    b += yakov(1340, 760, 1.12, -1, arm=[(-40, 50), (-96, 36)])
    b += banknote(1212, 640, -12) + banknote(1190, 624, 8)
    # the English lady walking forward, both hands held out
    b += english_lady(700, 830, 1.25, 1, arm=[(46, 36), (96, 36)], arm2=[(40, 40), (90, 52)], dress="#7a7e86")
    b += circ(760, 560, 3, "#cfe0f0") + circ(724, 536, 3, "#cfe0f0")
    b += light_pool(760, 850, 520, 60, "#ffd890", .18)
    return svg(b)


def hat_cap_in_hand(x, y):
    return ell(x, y, 22, 8, "#2a2622") + path(f"M{x-22} {y} C{x-20} {y-20} {x+20} {y-20} {x+22} {y} Z", "#3a3430")


def road_to_moscow():
    b = sky("pale") + clouds(5, 5, 40, 240, "#ffffff", .5)
    b += hill(470, "#b8a574", 3, 30) + hill(520, "#98903f", 5, 36) + hill(580, "#7a6a36", 8, 30)
    # far old town with bell tower
    b += rect(930, 400, 300, 66, "#d8cdb0") + path("M920 402 L1080 352 L1240 402 Z", "#8a4a3a") + rect(1040, 280, 56, 124, "#ece4d0") + path("M1036 282 L1068 232 L1100 282 Z", "#4a6a5a") + circ(1068, 222, 7, GOLD)
    b += rect(1050, 316, 36, 40, "#3a3a4a") + path("M1052 316 q16 -22 32 0 Z", "#3a3a4a") + circ(1214, 380, 40, "#ece4d0") + path("M1170 384 Q1214 330 1258 384 Z", "#4a6a5a")
    b += mist(500, 60, "#efe3c8", .35)
    # birches with autumn leaves
    for i, (bx, h) in enumerate(((120, 440), (260, 360), (1420, 460), (1530, 380))):
        b += rect(bx - 8, 640 - h * .8, 16, h * .8, "#e8e4da") + "".join(rect(bx - 8, 640 - h * .8 + j * 40, 16, 5, "#2a2622") for j in range(int(h * .8 / 40)))
        for j in range(9):
            b += ell(bx + (j % 3 - 1) * 40 + (i % 2) * 8, 640 - h * .8 + (j // 3) * 44 - 10, 46, 30, ["#d9a432", "#c8802a", "#e8c050"][(i + j) % 3])
    b += ground(600, "#a89048", "#6a5a34", 7, "#8a7a3c")
    # a winding dusty road toward the town
    b += path("M360 900 C520 800 720 760 640 700 C580 660 780 620 900 600 C980 586 1000 560 1060 520 L1090 520 C1040 580 1030 620 960 660 C860 720 840 740 940 790 C1020 840 1160 880 1240 900 Z", "#d4bd8c")
    b += path("M640 700 C580 660 780 620 900 600", "none", "#a8905e", 4, op(.5))
    # Mark and the boy walking away along the road, small
    b += boy(520, 790, .95, 1, arm=[(10, 70), (14, 112)]) + pack(520, 790, 205, "#8a6a40")
    b += mark(640, 820, 1.02, 1, arm=[(8, 60), (30, 100)]) + pack(640, 820, 255, "#6a4a30", sabre=True)
    b += light_pool(900, 860, 500, 40, "#fff0c0", .1)
    b += mist(870, 40, "#d8c090", .3, 4)
    return svg(b)


def pack(x, y, hs, col, sabre=False):
    """A bundle on the back of a right-facing figure standing at (x, y); hs = height of his shoulders above the feet."""
    b = ell(x - .14 * hs, y - .84 * hs, .15 * hs, .19 * hs, col) + line(x - .02 * hs, y - 1.0 * hs, x + .03 * hs, y - .78 * hs, "#2a1c14", 4)
    if sabre:
        b += line(x - .34 * hs, y - .64 * hs, x + .02 * hs, y - 1.12 * hs, "#6a6a70", 5) + line(x - .35 * hs, y - .62 * hs, x - .4 * hs, y - .56 * hs, "#4a3020", 7)
    return b


def moscow_trade():
    b = vgrad(0, 0, W, 600, "#a8a6a8", "#e0cdb0")
    # back-street houses, wooden and brick, with a church dome far
    b += rect(0, 120, 520, 520, "#8a5a3c") + path("M-20 130 L260 40 L540 130 Z", "#4a3a34") + "".join(rect(50 + i * 140, 220 + (i % 2) * 30, 70, 90, "#2a2426") + rect(50 + i * 140, 224 + (i % 2) * 30, 70, 8, "#c8b078", 0, op(.5)) for i in range(3))
    b += rect(1080, 100, 560, 540, "#b0734a") + path("M1060 110 L1360 20 L1660 110 Z", "#5a4038") + "".join(rect(1130 + i * 140, 190 + (i % 2) * 40, 70, 96, "#2a2426") for i in range(3))
    b += rect(560, 220, 480, 420, "#c9b48a") + "".join(rect(600 + i * 110, 260, 60, 80, "#3a3040") for i in range(4)) + rect(560, 210, 480, 18, "#7a5a3c")
    b += rect(730, 40, 90, 190, "#e8dcc0") + path("M722 44 Q775 -30 828 44 Z", "#3a5a8a") + circ(775, -22, 8, GOLD)
    b += ground(620, "#7a6a50", "#4a3e30", 4, "#5a4e3a")
    b += rect(0, 640, W, 260, "#6a5a46") + "".join(ell(80 + i * 190, 700 + (i % 3) * 60, 70, 12, "#5a4a38", op(.5)) for i in range(9))
    # benches with icon boards
    def bench(x, y, w, cols):
        o = rect(x, y, w, 14, "#4a3020") + rect(x + 8, y + 14, 12, 70, "#3a2418") + rect(x + w - 20, y + 14, 12, 70, "#3a2418")
        k = 0
        xx = x + 14
        while xx < x + w - 70:
            c = cols[k % len(cols)]
            o += rect(xx, y - 74, 54, 74, c[0], 2) + rect(xx + 5, y - 68, 44, 62, c[1]) + circ(xx + 27, y - 46, 12, "#d9a850") + path(f"M{xx+10} {y-6} C{xx+14} {y-30} {xx+40} {y-30} {xx+44} {y-6} Z", c[2])
            xx += 66
            k += 1
        return o
    smoked = [("#3a2a1c", "#2a1c12", "#6a2a2a"), ("#4a3a2c", "#3a2a1e", "#2f4a5a"), ("#2a2018", "#1e160e", "#7a5a2a")]
    copper = [("#b8904a", "#8a6a2e", "#2f5a4a"), ("#a88040", "#7a5a28", "#7a2a2a")]
    b += bench(70, 740, 380, smoked) + bench(1100, 730, 420, copper) + bench(500, 700, 300, smoked)
    # folding copper icons laid flat, an old font
    b += rect(520, 690, 70, 12, "#c8a050") + rect(600, 690, 70, 12, "#b08a40") + ell(880, 706, 40, 14, "#b49a50") + path("M846 706 q34 -50 68 0 Z", "#c8b060")
    # dealers (sly) and country buyers
    b += man(430, 810, 1.05, 1, coat="#5a3a30", trousers="#2a2420", hair="#3a2a20", beard=("#3a2a20", 50), hat=None, arm=[(30, 60), (60, 70)])
    b += man(620, 830, 1.1, -1, coat="#3a4a5a", trousers="#2a2428", hair="#6a4a30", moust="#4a3a28", arm=[(26, 56), (50, 40)])
    b += mason(760, 850, 1.1, 1, coat="#b8b0a0", hair="#7a6240", arm=[(20, 60), (50, 54)])
    b += woman(930, 860, 1.12, -1, dress="#8a4a3a", hair="#6a5a4a", style="scarf", hat="kerchief", arm=[(20, 50), (46, 60)])
    b += man(1090, 830, 1.08, -1, coat="#4a3a30", trousers="#2a2420", hair="#2a2220", beard=("#2a2220", 50), arm=[(20, 60), (50, 50)])
    b += mason(1260, 860, 1.12, -1, coat="#9a8a70", hair="#4a3a28", arm=[(20, 60), (40, 100)])
    b += man(1440, 810, 1.0, -1, coat="#3a3a3a", trousers="#2a2420", hair="#5a3a20", moust="#3a2a1c", arm=[(26, 50), (60, 62)])
    return svg(b)


def _room_base(dark=False):
    b = wall("#4a3a32", "#52423a", "#2e1e16", 680)
    return b


def moscow_room():
    b = wall("#5a4638", "#634e40", "#2e1e16", 690)
    b += window_small(180, 150, 260, 300, ("#3a3a6a", "#e0925a")) + rect(168, 462, 284, 16, "#3a2418")
    b += rect(150, 130, 340, 12, "#7a5a3a") + path("M170 120 q-10 160 -10 340 M490 120 q10 160 10 340", "none", "#6a5a50", 14, op(.7))
    # bed on the right with plank; table with candle in the middle
    b += bed(1090, 700, 420, 110, "#4a3020", "#7a5a3a")
    b += icon_corner(1410, 190, 100, 140, True)
    b += table(760, 590, 260, 150, "#6a4a30") + candle(760, 574, 1.2)
    b += glow(760, 480, 520, "#ffc873", .38)
    b += rug(700, 800, 420, "#4a2a2a")
    # the boy sits apart by the window on a stool, sad
    b += rect(250, 600, 90, 14, "#4a3020") + rect(262, 612, 12, 90, "#3a2418") + rect(318, 612, 12, 90, "#3a2418")
    b += boy(300, 700, 1.15, 1, sit=True, arm=[(24, 50), (60, 70)], tilt=8, arm2=[(10, 56), (30, 90)])
    # Mark standing before him, persuading
    b += mark(520, 840, 1.3, -1, arm=[(30, 60), (70, 40)])
    b += light_pool(760, 850, 480, 50, "#ffd890", .18)
    b += shade(760, 600, 1050, .55, "#0a050c", .35)
    return svg(b)


def joseph_lament():
    b = rect(0, 0, W, 700, "#2a2220") + "".join(rect(x, 0, 14, 700, "#30262a", 0, op(.5)) for x in range(30, W, 96))
    b += floorboards(700, "#2e1e14", "#140c0a")
    b += window_small(1180, 140, 200, 280, ("#0e1224", "#1c2444"), True)
    b += icon_corner(220, 200, 150, 200, True)
    b += bed(560, 720, 460, 110, "#3a2418", "#5a4a3a")
    b += boy(780, 622, 1.45, 1, sit=True, arm=[(30, 40), (34, -24)], arm2=[(6, 56), (22, 92)], tilt=10)
    # singing and weeping: tears
    b += circ(846, 392, 3, "#cfe0f0") + circ(840, 410, 3, "#cfe0f0")
    # Mark at the door with his hat in his hand
    b += rect(1260, 320, 230, 420, "#1a1210") + rect(1250, 310, 250, 20, "#3a2418") + rect(1250, 310, 16, 440, "#3a2418") + rect(1484, 310, 16, 440, "#3a2418")
    b += mark(1350, 780, 1.25, -1, arm=[(0, 70), (-14, 120)]) + hat_cap_in_hand(1326, 748)
    b += glow(295, 420, 330, "#ff6a40", .35)
    b += shade(600, 480, 1000, .6, "#04020a", .1)
    return svg(b)


def room_plans():
    b = wall("#4a3a32", "#52423a", "#2e1e16", 700)
    b += window_small(1220, 150, 200, 260, ("#0e1224", "#243050"), True)
    # the sabre on a peg
    b += circ(300, 220, 9, "#8a8a90") + path("M286 226 C282 300 282 380 290 470 L310 470 C316 380 318 300 314 226 Z", "#2a2420") + rect(280, 214, 40, 18, "#8a6a30", 4) + rect(290, 470, 20, 14, "#8a6a30", 3) + line(300, 232, 300, 470, "#4a4038", 3)
    b += bed(560, 760, 560, 110, "#3a2418", "#6a5a46")
    # Levonty lies back on the pillow, thin pale face; blanket
    b += rect(560, 640, 120, 26, "#eae4d4", 10)
    b += lying(600, 652, 1.2, 1, coat="#7a7a76", hair="#cfc29a", cover="#5a4a3c", hands=False)
    # Mark on the bed edge, boots off beside the bed
    b += mark(1010, 650, 1.25, -1, sit=True, arm=[(30, 56), (62, 80)], arm2=[(0, 56), (40, 90)])
    b += ell(1130, 784, 34, 12, "#1c1410") + ell(1180, 790, 34, 12, "#1c1410") + rect(1110, 750, 30, 40, "#1c1410") + rect(1166, 756, 30, 38, "#1c1410")
    b += table(1330, 600, 190, 140, "#6a4a30") + candle(1330, 584, 1.2) + glow(1330, 480, 520, "#ffc873", .4)
    b += glow(880, 600, 380, "#ffc873", .15)
    b += shade(1250, 560, 1100, .62, "#06030a", .25)
    return svg(b)


def forest_road():
    b = sky("storm") + clouds(4, 5, 30, 220, "#aab0b8", .5)
    b += pines_far(470, 2, 14, ("#26382c", "#2e4636"), 300, 460) + mist(480, 100, "#9aa6a4", .4)
    b += pines_far(540, 5, 9, ("#1e3224", "#27402e"), 420, 600)
    b += ground(600, "#6a6038", "#34301c", 6, "#4a4424")
    b += path("M450 900 C560 800 720 760 780 700 C830 650 900 620 1000 580 L1040 586 C960 640 900 690 880 740 C860 800 960 860 1080 900 Z", "#9a8660")
    # huge foreground trunks and ferns
    b += big_trunk(110, 0, 900, 70) + big_trunk(1500, 0, 900, 80) + big_trunk(1370, 120, 900, 38, "#241810", "#34241a")
    b += conifer(60, 900, 640, ("#1a2c20", "#223826"), 3) + conifer(1560, 920, 700, ("#1a2c20", "#223826"), 4)
    b += tufts(9, 700, 890, 18, "#8a7a3a")
    # Mark pointing ahead, Levonty quiet beside him
    b += boy(780, 790, 1.12, 1, arm=[(8, 60), (10, 106)]) + mark(910, 800, 1.2, 1, arm=[(34, 20), (96, 10)], hat=None)
    b += pack(780, 790, 222, "#8a6a40") + pack(910, 800, 300, "#6a4a30", sabre=True)
    b += mist(800, 50, "#b0b8b0", .25, 8)
    return svg(b)


def tree_old_man():
    b = vgrad(0, 0, W, H, "#080c1a", "#1a2440") + moon(1260, 160, 40) + stars(4, 60, 280)
    b += pines_far(520, 3, 12, ("#0e1a1e", "#14242a"), 360, 520)
    b += ground(620, "#2a3a34", "#101a18", 7, "#1c2a24") + glow(900, 720, 520, "#cfe0f0", .12)
    # a great pine on the left with a thick branch; Mark crouching on it with a little sabre
    b += big_trunk(190, 0, 900, 90, "#1c1410", "#2a1c14") + path("M250 300 C420 260 600 270 760 330 L760 366 C600 310 420 300 250 360 Z", "#1c1410")
    b += path("M330 280 L260 200 M520 290 L560 210 M670 310 L720 240", "none", "#0e1a1e", 12) + "".join(conifer(x, y, 120, ("#0e1a1e", "#14242a"), 1) for x, y in ((250, 205), (560, 215), (720, 250)))
    b += mark(520, 300, .78, 1, sit=True, arm=[(20, 52), (40, 80)], arm2=[(4, 60), (30, 100)])
    b += line(560, 200, 620, 160, "#b8bcc4", 5)
    # the sick boy lying in the clearing, the old man bent over him
    b += lying(940, 790, 1.2, 1, coat="#7a7a76", hair="#cfc29a", cover="#4a4a4a", eyes_open=False)
    b += hermit(1070, 770, 1.6, -1, arm=[(30, 80), (50, 120)])
    b += light_pool(980, 800, 340, 40, "#cfe0f0", .1)
    b += shade(980, 720, 900, .5, "#02040a", .4)
    return svg(b)


def following_old_man():
    b = vgrad(0, 0, W, H, "#06080f", "#162038") + moon(1400, 130, 34) + stars(8, 50, 240)
    b += pines_far(500, 11, 14, ("#0a1618", "#10202a"), 380, 560)
    b += ground(640, "#1e2c28", "#0a1210", 5, "#16221e")
    b += path("M0 900 C300 820 600 780 900 770 C1100 764 1220 740 1300 700 L1330 706 C1260 770 1100 810 900 830 C600 850 300 900 100 900 Z", "#2e302a")
    # hermitage wall and gate far right, glow through cracks
    b += rect(1180, 560, 420, 140, "#2a1c14") + "".join(rect(1180 + i * 34, 556, 22, 24, "#2a1c14") for i in range(12)) + rect(1300, 540, 130, 170, "#3a281c") + rect(1352, 596, 24, 56, "#1a100c")
    b += "".join(rect(1308 + i * 22, 548, 3, 160, "#ffc060") for i in range(6)) + glow(1366, 620, 220, "#ffc060", .3) + rect(1356, 600, 16, 46, "#ffb040")
    b += big_trunk(90, 0, 900, 70, "#120c0a", "#1c140e") + big_trunk(1520, 0, 900, 60, "#120c0a", "#1c140e")
    # old man leads, boy carries the bundle on his shoulders, Mark follows with a cudgel
    b += hermit(560, 780, 1.7, 1, arm=[(10, 50), (30, 80)])
    b += boy(740, 800, 1.15, 1, arm=[(0, 40), (-16, 20)], tilt=10) + ell(722, 560, 66, 26, "#5a4630") + "".join(line(670 + i * 24, 548 + (i % 2) * 8, 686 + i * 24, 576, "#3a2a1c", 5) for i in range(6))
    b += mark(910, 820, 1.2, 1, arm=[(24, 60), (60, 20)]) + line(970, 640, 1020, 470, "#4a3020", 9)
    b += shade(800, 700, 1000, .45, "#02030a", .4)
    return svg(b)


def hermit_hut():
    b = logwall(0, 700) + floorboards(700, "#2a1a12", "#120a08")
    # straw mat in the corner with the log pillow, Levonty lying
    b += ell(1180, 790, 330, 56, "#8a7438") + "".join(line(900 + i * 24, 780 + (i % 3) * 14, 920 + i * 24, 800, "#b8a050", 3, op(.6)) for i in range(22)) + rect(1010, 720, 130, 46, "#4a3020", 22) + ell(1010, 742, 12, 23, "#6a4a30")
    b += lying(1080, 770, 1.25, 1, coat="#7a7a76", hair="#cfc29a", cover="#5a4a3c", eyes_open=False)
    # a shelf and a small bare window; no ornament
    b += rect(150, 330, 260, 12, "#3a2418") + rect(200, 290, 40, 40, "#6a5a3a") + rect(300, 300, 30, 30, "#3a3a38")
    # the hermit with the candle; Mark whispering to him
    b += hermit(560, 800, 2.1, 1, arm=[(34, 60), (62, 36)])
    b += candle(676, 600, .8) + glow(690, 560, 520, "#ffd070", .5)
    b += mark(300, 830, 1.38, 1, arm=[(30, 50), (62, 54)])
    b += shade(700, 600, 1000, .78, "#050206", .12)
    return svg(b)


def night_vigil():
    b = rect(0, 0, W, H, "#0a0608")
    b += logwall(0, 700, 0, W, "#1e1410", "#160e0a")
    b += floorboards(700, "#160e0a", "#080505")
    # thin light from the closet wall between boards (right side)
    for i in range(10):
        x = 1100 + i * 38
        b += rect(x, 0, 4, 700, "#e0b868", 0, op(.55)) + rect(x - 8, 0, 20, 700, "#e0b868", 0, op(.08))
    b += path("M1090 0 L1480 0 L1560 700 L1030 700 Z", "#e0b868", e=op(.06))
    b += ell(700, 800, 500, 60, "#5a4a26", op(.8)) + "".join(line(280 + i * 30, 790 + (i % 3) * 12, 300 + i * 30, 812, "#8a7840", 3, op(.5)) for i in range(26))
    b += rect(190, 700, 130, 44, "#2a1a12", 22) + rect(190, 800, 130, 44, "#2a1a12", 22)
    b += lying(250, 745, 1.5, 1, coat="#3f5f8f", hair="#d8b060", eyes_open=True, hands=True)
    b += lying(250, 850, 1.3, 1, coat="#7a7a76", hair="#cfc29a", cover="#3a3a3a", eyes_open=False)
    b += ell(850, 740, 4, 4, "#ffd890")
    b += glow(1260, 380, 480, "#e0b868", .16)
    b += glow(430, 740, 420, "#e0b868", .14) + shade(900, 560, 1300, .45, "#02010a", .3)
    return svg(b)


def morning_hut():
    b = logwall(0, 700, 0, W, "#5a3c28", "#4a3020") + floorboards(700, "#4a3220", "#2a1a12")
    # bright morning window/doorway on the right with sun beams
    b += rect(1200, 120, 280, 380, "#fbeab8") + rect(1180, 100, 320, 26, "#3a2418") + rect(1180, 500, 320, 26, "#3a2418") + rect(1180, 100, 26, 426, "#3a2418") + rect(1474, 100, 26, 426, "#3a2418")
    b += rect(1334, 126, 10, 374, "#3a2418") + glow(1340, 320, 600, "#fff0b0", .55)
    b += path("M1200 120 L520 520 L900 700 L1200 500 Z", "#fff0b0", e=op(.18)) + path("M1200 300 L560 640 L760 780 L1200 520 Z", "#fff0b0", e=op(.12))
    # the stick-and-bast cross on the wall
    b += line(430, 150, 430, 330, "#3a2418", 12) + line(380, 206, 480, 206, "#3a2418", 12) + path("M416 228 q14 20 28 0 M420 262 q10 16 22 0", "none", "#c8b070", 4)
    # straw bed with Mark half risen
    b += ell(300, 800, 280, 52, "#c0a448") + "".join(line(60 + i * 22, 792 + (i % 3) * 12, 80 + i * 22, 814, "#e0c860", 3, op(.7)) for i in range(24))
    b += lying(190, 790, 1.2, 1, coat="#7a7a76", hair="#cfc29a", cover="#6a5a46")
    b += mark(420, 790, 1.35, 1, sit=True, arm=[(24, 50), (46, 40)], arm2=[(0, 50), (30, 84)], coat="#3f5f8f")
    # the hermit on the floor plaiting a bast shoe on his knee
    b += hermit(850, 810, 2.0, -1, sit=True, arm=[(20, 60), (40, 52)], arm2=[(10, 70), (30, 84)])
    b += path("M752 700 C760 680 820 680 830 700 L826 722 L758 722 Z", "#c8a860") + line(770, 710, 816, 714, "#8a6a30", 3)
    b += glow(800, 600, 500, "#ffe8a0", .2)
    return svg(b)


def porch_bench():
    b = vgrad(0, 0, W, 560, "#f6dca8", "#fff2d0")
    # forest outside through the open front of the porch
    b += pines_far(500, 9, 9, ("#4a6a50", "#5a7a5a"), 300, 440) + mist(440, 80, "#fbeed0", .55)
    b += ground(540, "#7a7a48", "#4a5030", 3, "#5a6034") + big_trunk(1500, 0, 900, 70, "#3a281c", "#4a3424")
    # porch frame: posts, roof beam, plank floor, back wall of logs on the left
    b += rect(0, 0, W, 90, "#4a3020") + rect(0, 90, W, 14, "#2a1a12") + rect(120, 90, 36, 640, "#5a3c28") + rect(1260, 90, 36, 640, "#5a3c28")
    b += logwall(104, 720, 0, 120, "#6a4a30", "#5a3c28") + rect(1296, 104, 304, 616, "#5a3c28") + rect(1380, 270, 140, 450, "#2a1a12") + glow(1450, 500, 220, "#ffd890", .2)
    b += rect(0, 720, W, 180, "#7a5a38") + "".join(rect(0, 730 + i * 44, W, 4, "#00000040") for i in range(4)) + "".join(line(160 * i, 720, 160 * i + (i - 5) * 30, 900, "#00000030", 3) for i in range(11))
    # plank bench with the boy lying, hands folded
    b += rect(380, 650, 640, 26, "#a67e48", 4) + rect(410, 676, 20, 78, "#6a4a2a") + rect(970, 676, 20, 78, "#6a4a2a")
    b += rect(390, 632, 120, 24, "#e8dcc0", 10)
    b += lying(420, 640, 1.45, 1, coat="#7a7a76", hair="#cfc29a", cover=None, hands=True, eyes_open=False)
    # Mark kneeling at his side, the old man in the doorway
    b += kneeler(960, 790, 1.1, -1)
    b += hermit(1450, 740, 1.8, -1, arm=[(10, 50), (24, 90)])
    b += light_pool(700, 820, 600, 40, "#fff0b0", .25)
    return svg(b)


def forest_morning():
    b = vgrad(0, 0, W, 600, "#9aa8c0", "#f4d6b0") + glow(1200, 360, 500, "#ffe0a0", .45)
    b += pines_far(470, 21, 12, ("#5a7060", "#667a68"), 300, 420) + mist(470, 100, "#f2e6d0", .55, 2)
    b += pines_far(560, 22, 9, ("#34523e", "#40604a"), 420, 560) + mist(600, 90, "#f2e6d0", .45, 4)
    b += ground(640, "#6a7a48", "#34402a", 6, "#4a5c34") + path("M300 900 C500 820 700 770 800 720 C880 690 1000 660 1120 640 L1140 646 C1040 690 960 730 940 780 C920 840 1040 880 1180 900 Z", "#a89868")
    b += big_trunk(160, 0, 900, 62, "#2e2218", "#3e3024") + big_trunk(1460, 0, 900, 56, "#2e2218", "#3e3024")
    # the hermit walking away with the axe and bundle, far along the path
    b += hermit(1040, 660, .86, 1, arm=[(10, 50), (30, 70)]) + ell(1020, 566, 42, 20, "#5a4630") + line(1060, 640, 1092, 604, "#4a3020", 5)
    # Mark bowing to the ground behind him
    b += bowing(600, 800, 1.9, 1)
    b += mist(760, 40, "#f2e6d0", .3, 7)
    return svg(b)


def bridge_piers(y, xs, h=160, w=70):
    b = ""
    for x in xs:
        b += rect(x - w / 2, y - h, w, h, "#7a7a78") + path(f"M{x-w/2-10} {y-h} L{x+w/2+10} {y-h} L{x+w/2} {y-h+18} L{x-w/2} {y-h+18} Z", "#5a5a5a") + "".join(line(x - w / 2, y - h + 24 + k * 34, x + w / 2, y - h + 24 + k * 34, "#00000040", 3) for k in range(4))
    return b


def building_site():
    b = vgrad(0, 0, W, 560, "#080c1c", "#243258") + stars(2, 50, 300) + moon(240, 130, 30)
    b += hill(440, "#161c2a", 6, 24) + waves(520, 900, 3, ("#0c1830", "#1c3252", "#2a4668"), "#8aa0c0")
    # half-built bridge: piers in the water, scaffolding of timber and one span of iron chain
    b += bridge_piers(560, (140, 360, 580, 800), 190, 90) + path("M200 410 Q330 470 440 410 Q550 470 660 410 Q770 470 880 410", "none", "#2a2a30", 8)
    b += "".join(line(x, 410, x - 20, 560, "#4a3020", 6) + line(x - 50, 470, x + 50, 440, "#4a3020", 6) for x in (180, 420, 640, 860))
    # house with lit windows and lanterns on the right bank
    b += rect(930, 440, 600, 290, "#5a4638") + path("M910 446 L1230 340 L1550 446 Z", "#3a2a22") + "".join(rect(980 + i * 130, 500, 70, 90, "#ffc873") + rect(1013 + i * 130, 500, 4, 90, "#3a2a20") for i in range(4))
    b += rect(1300, 560, 90, 170, "#2a1a12") + glow(1100, 560, 460, "#ffc873", .28)
    b += ground(730, "#2a3a2c", "#101a14", 5, "#1a2a1c")
    b += rect(0, 730, W, 170, "#2a2a28") + "".join(ell(60 + i * 170, 780 + (i % 3) * 36, 60, 10, "#3a3a38", op(.5)) for i in range(10))
    # lanterns on posts
    for lx in (880, 1560):
        b += rect(lx - 4, 640, 8, 130, "#2a1a12") + rect(lx - 16, 618, 32, 30, "#3a3a38") + rect(lx - 10, 624, 20, 18, "#ffd070") + glow(lx, 634, 190, "#ffd070", .5)
    # Mark and Sevastyan arrive; Yakov looks at the huge black hands
    b += mark(1000, 850, 1.3, 1, arm=[(10, 70), (12, 112)])
    b += sevastyan(1170, 880, 1.4, 1, arm=[(30, 60), (70, 50)], arm2=[(20, 80), (60, 100)])
    b += yakov(1420, 860, 1.4, -1, arm=[(30, 60), (60, 40)])
    
    b += shade(900, 640, 1250, .5, "#02030a", .4)
    return svg(b)


def hand_big(x, y, s=1.0, flip=1, col="#6a4a38", nails="#3a2a20"):
    """A huge dark painter's hand, palm up under a board, thumb on the edge (feet unused). Local origin = middle of the wrist."""
    b = path("M-90 120 C-80 60 -60 -10 -30 -50 L60 -50 C100 -30 120 20 120 70 L120 130 Z", col)
    b += "".join(path(f"M{-40+i*32} -40 C{-44+i*32} -90 {-38+i*32} -140 {-30+i*32} -150 C{-14+i*32} -156 {-6+i*32} -90 {-8+i*32} -40 Z", col) + ell(-22 + i * 32, -142, 8, 5, "#c0a890", op(.5)) for i in range(4))
    b += path("M-40 20 C-90 -10 -130 -60 -126 -86 C-120 -100 -96 -88 -70 -50 L-30 0 Z", col)
    b += circ(10, 40, 7, "#a88a6a", op(.4)) + circ(40, 70, 5, "#7a5a40", op(.5)) + circ(-10, 20, 4, "#b83a2a", op(.7))
    return g(b, x, y, s, flip)


def small_icon():
    b = rect(0, 0, W, H, "#2a1c14") + vgrad(0, 0, W, H, "#3a2a1e", "#140c08")
    b += glow(1250, 150, 700, "#fff0c0", .35) + path("M1100 0 L1500 0 L1000 900 L600 900 Z", "#fff0c0", e=op(.05))
    # small shells of paint and tiny brushes on the bench
    for i, c in enumerate(("#b83a2a", "#2f5a8a", "#d9a830", "#2f5a3a", "#e8e0d0")):
        b += ell(120 + i * 70, 800, 28, 14, "#e8e0d0") + ell(120 + i * 70, 796, 22, 9, c)
    b += line(120, 860, 330, 840, "#3a2418", 6) + line(330, 840, 370, 836, "#c8a860", 6)
    # the hands
    b += hand_big(420, 900, 3.0, 1, "#5a3e30") + hand_big(1180, 900, 3.0, -1, "#5a3e30")
    # the span board, tilted slightly, with four gold-bordered panels
    bx, by, bw, bh = 470, 70, 660, 660
    b += f'<g transform="rotate(-3 800 400)">'
    b += rect(bx - 16, by - 16, bw + 32, bh + 32, "#e8dcc0", 10) + rect(bx - 6, by - 6, bw + 12, bh + 12, "#5a3418", 6) + rect(bx, by, bw, bh, "#3a2418")
    pw = (bw - 30) / 2
    for k, (px, py) in enumerate(((bx + 10, by + 10), (bx + 20 + pw, by + 10), (bx + 10, by + 20 + pw), (bx + 20 + pw, by + 20 + pw))):
        b += rect(px, py, pw, pw, GOLD, 4) + rect(px + 8, py + 8, pw - 16, pw - 16, ["#3a4f78", "#6a3a4a", "#1e2e4a", "#4a3a28"][k])
        cx, cy = px + pw / 2, py + pw / 2
        if k == 0:    # birth of the Baptist: a little house, mother on bed, child, angel-light
            b += rect(px + 30, py + pw * .4, pw - 60, pw * .38, "#c8b48a") + path(f"M{px+24} {py+pw*.42} L{cx} {py+pw*.14} L{px+pw-24} {py+pw*.42} Z", "#8a4a3a") + ell(cx - 10, py + pw * .62, 40, 12, "#8a2a2a") + circ(cx + 40, py + pw * .66, 9, SKIN)
        elif k == 1:  # birth of the Virgin: bed with Anna, women with a bowl
            b += ell(cx - 24, py + pw * .66, 54, 14, "#a83a3a") + circ(cx - 60, py + pw * .54, 11, SKIN) + circ(cx + 52, py + pw * .5, 10, SKIN) + path(f"M{cx+34} {py+pw*.8} L{cx+34} {py+pw*.56} L{cx+70} {py+pw*.56} L{cx+70} {py+pw*.8} Z", "#5a8a9a") + ell(cx + 52, py + pw * .74, 22, 8, "#e8e0d0")
        elif k == 2:  # nativity: stable with ox and ass, manger, Mary, star
            b += path(f"M{px+16} {py+pw*.82} L{px+16} {py+pw*.34} L{cx} {py+pw*.14} L{px+pw-16} {py+pw*.34} L{px+pw-16} {py+pw*.82} Z", "#5a4028") + path(f"M{px+34} {py+pw*.82} L{px+34} {py+pw*.4} L{cx} {py+pw*.24} L{px+pw-34} {py+pw*.4} L{px+pw-34} {py+pw*.82} Z", "#1a1410")
            b += ell(cx - 44, py + pw * .66, 22, 12, "#8a6a4a") + ell(cx + 44, py + pw * .66, 20, 11, "#a08a70") + ell(cx, py + pw * .74, 26, 10, "#d8b060") + circ(cx - 2, py + pw * .66, 7, SKIN) + path(f"M{cx-20} {py+pw*.82} C{cx-18} {py+pw*.6} {cx+18} {py+pw*.6} {cx+20} {py+pw*.82} Z", "#2a4a8a", e=op(.0))
            b += circ(cx, py + pw * .14, 8, "#f6e090") + glow(cx, py + pw * .14, 40, "#f6e090", .6)
        else:         # birth of St Nicholas: the child washed in a basin
            b += rect(px + 30, py + pw * .36, pw - 60, pw * .44, "#8a6a4a") + ell(cx, py + pw * .74, 40, 12, "#d8d4c8") + circ(cx, py + pw * .66, 10, SKIN) + circ(cx - 56, py + pw * .54, 10, SKIN) + circ(cx + 56, py + pw * .54, 10, SKIN) + path(f"M{cx-70} {py+pw*.8} L{cx-70} {py+pw*.6} L{cx-44} {py+pw*.6} L{cx-44} {py+pw*.8} Z", "#7a2a3a") + path(f"M{cx+44} {py+pw*.8} L{cx+44} {py+pw*.6} L{cx+70} {py+pw*.6} L{cx+70} {py+pw*.8} Z", "#3a6a4a")
        b += rect(px + 8, py + 8, pw - 16, pw - 16, "none", 0, 'stroke="#d9a850" stroke-width="3" opacity=".7"')
    b += "</g>"
    # the hands' thumbs and fingertips over the board edges
    b += hand_big(420, 900, 3.0, 1, "#5a3e30").replace('<g ', '<g opacity="0" ', 1) if False else ""
    return svg(b)


PICTURES = {
    "c09_englishwoman_curtain": englishwoman_curtain, "c10_road_to_moscow": road_to_moscow, "c10_moscow_trade": moscow_trade, "c10_moscow_room": moscow_room,
    "c10_joseph_lament": joseph_lament, "c10_room_plans": room_plans, "c10_forest_road": forest_road, "c10_tree_old_man": tree_old_man,
    "c11_following_old_man": following_old_man, "c11_hermit_hut": hermit_hut, "c11_night_vigil": night_vigil, "c11_morning_hut": morning_hut,
    "c11_porch_bench": porch_bench, "c11_forest_morning": forest_morning, "c12_building_site": building_site, "c12_small_icon": small_icon,
}
META = {
    "c09_englishwoman_curtain": {"alt": "In the engineer's study the English lady rises from her armchair behind a green curtain and walks toward Mark and Luka with her hands held out, while the engineer holds out banknotes.", "focus": [[0.44, 0.45], [0.68, 0.55], [0.82, 0.62]], "fx": "flicker"},
    "c10_road_to_moscow": {"alt": "Mark and the boy Levonty walk a dusty autumn road with small packs toward an old town with a bell tower.", "focus": [[0.38, 0.84], [0.67, 0.34], [0.2, 0.4]], "fx": None},
    "c10_moscow_trade": {"alt": "A crowded back street of Moscow icon dealers with smoked boards and copper icons on benches, dealers haggling with country buyers.", "focus": [[0.3, 0.85], [0.6, 0.85], [0.78, 0.82]], "fx": None},
    "c10_moscow_room": {"alt": "A small rented room in Moscow at evening: one candle burns, the boy Levonty sits sadly by the window and Mark stands before him persuading.", "focus": [[0.2, 0.6], [0.47, 0.6], [0.32, 0.3]], "fx": "flicker"},
    "c10_joseph_lament": {"alt": "A dark room with a small lamp before an icon in the corner; the boy Levonty sits on his bed weeping and singing while Mark waits at the door with his hat in his hand.", "focus": [[0.5, 0.6], [0.85, 0.7], [0.18, 0.4]], "fx": "flicker"},
    "c10_room_plans": {"alt": "By candlelight Mark sits on the edge of the bed with his boots off, talking to the pale boy Levonty who lies on his pillow; a sabre hangs on a peg.", "focus": [[0.4, 0.74], [0.65, 0.7], [0.18, 0.35]], "fx": "flicker"},
    "c10_forest_road": {"alt": "Mark points ahead along a narrow track through huge dark autumn pine forest under a grey sky, with the boy Levonty quietly beside him.", "focus": [[0.55, 0.8], [0.62, 0.45], [0.2, 0.3]], "fx": None},
    "c10_tree_old_man": {"alt": "Night in the forest: Mark crouches on a pine branch holding a little sabre, while a small bent old man with firewood bends over the sick boy lying in the clearing.", "focus": [[0.33, 0.35], [0.62, 0.86], [0.8, 0.12]], "fx": None},
    "c11_following_old_man": {"alt": "At night a small old man leads through the dark forest, the dazed boy carries his bundle of firewood and Mark follows with a cudgel, toward a wall and gate with a glow of light.", "focus": [[0.4, 0.8], [0.85, 0.7], [0.5, 0.5]], "fx": None},
    "c11_hermit_hut": {"alt": "Inside a bare forest hut lit by one wax candle, the small old hermit stands with the candle, Mark whispers to him and the boy Levonty already lies on a straw mat.", "focus": [[0.46, 0.65], [0.17, 0.7], [0.72, 0.85]], "fx": "flicker"},
    "c11_night_vigil": {"alt": "A dark hut at night with thin light between the boards; Mark lies awake on the straw beside the sleeping boy.", "focus": [[0.2, 0.85], [0.75, 0.3], [0.5, 0.6]], "fx": None},
    "c11_morning_hut": {"alt": "Bright morning in the little hut: the old hermit sits on the floor plaiting a bast shoe and smiling while Mark half-risen from the straw looks at him in wonder; a cross of sticks and bast hangs on the wall.", "focus": [[0.5, 0.85], [0.2, 0.78], [0.3, 0.3]], "fx": None},
    "c11_porch_bench": {"alt": "On the quiet wooden porch of the hermitage the boy Levonty lies peacefully on a plank bench with folded hands, Mark kneels beside him and the old man stands in the doorway.", "focus": [[0.3, 0.74], [0.72, 0.82], [0.9, 0.78]], "fx": None},
    "c11_forest_morning": {"alt": "A misty forest at first light: the old hermit walks away along the path with an axe and firewood while Mark bows down to the ground behind him.", "focus": [[0.4, 0.88], [0.65, 0.72], [0.75, 0.3]], "fx": None},
    "c12_building_site": {"alt": "Night at the half-built bridge: Mark and the big-handed icon-painter Sevastyan arrive at the engineer's lit house, and the English engineer looks curiously at Sevastyan's huge hands.", "focus": [[0.4, 0.85], [0.64, 0.85], [0.7, 0.45]], "fx": "flicker"},
    "c12_small_icon": {"alt": "A close view of a span-sized icon board with four small gold-bordered nativity scenes, held in the large dark hands of the painter Sevastyan.", "focus": [[0.38, 0.35], [0.6, 0.62], [0.5, 0.85]], "fx": None},
}

if __name__ == "__main__":
    import os
    os.makedirs("art", exist_ok=True)
    for n, f in PICTURES.items():
        open(f"art/{n}.svg", "w").write(f())

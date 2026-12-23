#!/usr/bin/env python3
"""The illustrations of Sukhodol: art/*.svg (1600x900) and the two covers (3000x3000). Flat colour figures, the same people look the same everywhere:
Natalya (Natashka): small, dark-brown hair under a kerchief, red wool skirt and grey blouse (old: grey, bent); Aunt Tonya: dark hair, slim, saffron dress (mad: ragged robe, peaked cap);
grandfather Pyotr Kirillych: stooping, black hair, motley jerkin; Gervaska: tall, thin, small dark head, blue kazakin; Pyotr Petrovich: handsome, fair-brown, dark green uniform / red slippers;
Arkady Petrovich (the father): broad, fair, moustache; Klavdiya Markovna: small, stout, spectacles, grey beard-down, lilac dress; Yevsey Bodulya: shaggy, bearded, grey shirt.
Violence and the abuse of the serfs are never shown: shadows, an overturned table, a lit window, a figure turned away. Run in this folder: it writes art/*.svg (render.py makes the PNGs)."""
import math, os
import artlib
from artlib import *

# ---------------------------------------------------------------- the people
def natashka(x, y, s=1.0, flip=1, **k):
    k.setdefault("dress", "#a4503c")
    return woman(x, y, s * .9, flip, hair="#5a3a22", style="scarf", **k)


def natalya_old(x, y, s=1.0, flip=1, **k):
    k.setdefault("dress", "#6e625a")
    return woman(x, y, s * .86, flip, hair="#c8c4bc", style="scarf", tilt=3, **k)


def tonya(x, y, s=1.0, flip=1, **k):
    k.setdefault("dress", "#d6a04c")
    return woman(x, y, s * .95, flip, hair="#1c1418", style="bun", **k)


def tonya_mad(x, y, s=1.0, flip=1, **k):
    k.setdefault("dress", "#7a7468")
    return woman(x, y, s * .95, flip, hair="#4a4848", style="scarf", tilt=-4, wide=.9, **k)


def klavdiya(x, y, s=1.0, flip=1, **k):
    k.setdefault("dress", "#5a4a68")
    return woman(x, y, s * .8, flip, hair="#b8b4b0", style="bun", wide=1.35, **k)


def grandfather(x, y, s=1.0, flip=1, **k):
    k.setdefault("coat", "#7a4a7a")
    return man(x, y, s * .96, flip, hair="#161216", style="short", wide=.92, tall=.96, tilt=-6, **k)


def gervaska(x, y, s=1.0, flip=1, **k):
    k.setdefault("coat", "#2c4a8a")
    k.setdefault("trousers", "#2c4a8a")
    return man(x, y, s, flip, hair="#121014", style="short", wide=.74, tall=1.14, **k)


def pyotr(x, y, s=1.0, flip=1, **k):
    k.setdefault("coat", "#34483c")
    return man(x, y, s * .98, flip, hair="#7a5a38", style="short", moust="#6a4a2c", wide=.9, **k)


def arkady(x, y, s=1.0, flip=1, **k):
    k.setdefault("coat", "#6a5a3a")
    return man(x, y, s, flip, hair="#d4b86c", style="short", moust="#c4a85c", wide=1.1, **k)


def yevsey(x, y, s=1.0, flip=1, **k):
    k.setdefault("coat", "#8a8478")
    k.setdefault("trousers", "#6a5e4e")
    return man(x, y, s * .93, flip, hair="#6a5a46", style="short", beard=("#7a6a54", 66), wide=.95, **k)


def yushka(x, y, s=1.0, flip=1, **k):
    k.setdefault("coat", "#1c1a1e")
    return man(x, y, s, flip, hair="#b0602c", style="long", wide=.78, **k)


def klim(x, y, s=1.0, flip=1, **k):
    k.setdefault("coat", "#5a5e66")
    return man(x, y, s * .96, flip, hair="#c8c8c2", style="short", beard=("#c8c8c2", 78), wide=1.0, **k)


def marina(x, y, s=1.0, flip=1, **k):
    k.setdefault("dress", "#20181c")
    return woman(x, y, s * 1.05, flip, hair="#d4a63c", style="scarf", wide=.8, **k)


def sharyi(x, y, s=1.0, flip=1, **k):
    k.setdefault("coat", "#e4dcc8")
    k.setdefault("trousers", "#e4dcc8")
    return man(x, y, s * .9, flip, hair="#cfcfcf", style="short", moust="#cfcfcf", wide=.9, **k)


def maid(x, y, s=1.0, flip=1, **k):
    k.setdefault("dress", "#8a6a8a")
    return woman(x, y, s * .86, flip, hair="#6a4a2a", style="scarf", **k)


def fool(x, y, s=1.0, flip=1, **k):
    k.setdefault("coat", "#8a6a4a")
    return man(x, y, s, flip, hair="#b8501c", style="long", wide=.85, tall=1.06, **k)


def nurse(x, y, s=1.0, flip=1, **k):
    k.setdefault("dress", "#3a3438")
    return woman(x, y, s * .86, flip, hair="#2a2020", style="scarf", **k)


# ---------------------------------------------------------------- places and things
def sky(kind="day", h=520):
    cols = {"day": ("#6aa8d8", "#bcd8ea", "#f2e8c8"), "dusk": ("#3a3a6a", "#a85a6a", "#f0a860"), "night": ("#0c1028", "#1a2248", "#2c3466"), "storm": ("#1c2028", "#3a4048", "#6a6a62"),
            "grey": ("#6a7078", "#9aa0a2", "#c4c2b8"), "gold": ("#7a9ac8", "#e8c888", "#f4d098"), "winter": ("#aeb8c4", "#d4dae0", "#eceae4"), "dawn": ("#6a7aa8", "#e8a888", "#f6d8a0")}[kind]
    return vgrad(0, 0, W, h, *cols)


def steppe(y=520, near="#8a9a4a", far="#b8a860", seed=4, stripes=True):
    b = hill(y, far, seed, 20) + hill(y + 60, near, seed + 1, 24) + vgrad(0, y + 120, W, H - y - 120, near, "#4a5a30")
    if stripes:
        r = R(seed)
        for i in range(7):
            yy = y + 90 + i * 55
            b += path(f"M0 {yy} C400 {yy-18} 900 {yy+12} {W} {yy-8}", "none", r.choice(["#c8b060", "#9aa850", "#b89c48"]), 14 + i * 4, op(.35))
    return b


def snowfield(y=520):
    return hill(y, "#dfe4ea", 9, 14) + vgrad(0, y + 40, W, H - y - 40, "#e8ecf0", "#c0c8d4") + tufts(9, y + 80, H - 20, 24, "#9aa0a8")


def thatch_roof(x, y, w, h, col="#5a4a30"):
    r = R(int(x))
    b = path(f"M{x-w/2-24} {y} L{x-w/2+40} {y-h} L{x+w/2-40} {y-h} L{x+w/2+24} {y} Z", col)
    b += "".join(line(x - w / 2 + 30 + i * (w / 14), y - 4, x - w / 2 + 40 + i * (w / 14) + r.uniform(-6, 6), y - h + 6, "#3a2e1c", 3, op(.5)) for i in range(14))
    return b


def manor(x, y, s=1.0, lit=False, dark=False):
    """the old Sukhodol house: long, low, log walls, a heavy thatched roof, two porches"""
    wl, rf = ("#4a3424", "#3a2e1c") if dark else ("#6a4a32", "#5a4a30")
    b = rect(-300, -130, 600, 130, wl) + "".join(line(-300, -130 + i * 26, 300, -130 + i * 26, "#00000040", 3) for i in range(5))
    b += thatch_roof(0, -126, 560, 120, rf)
    for dx in (-230, -120, 120, 210):
        b += rect(dx - 18, -100, 36, 44, "#ffc873" if lit else "#2a2a30") + line(dx, -100, dx, -56, wl, 3)
    for px in (-64, 64):
        b += rect(px - 26, -86, 52, 86, "#3a2618") + rect(px - 32, -96, 64, 12, "#2e1e12") + path(f"M{px-40} -96 L{px} -130 L{px+40} -96 Z", rf)
    return g(b, x, y, s)


def hut(x, y, s=1.0, lit=False, snow=False, flip=1):
    b = rect(-120, -90, 240, 90, "#7a6a50") + thatch_roof(0, -86, 220, 84, "#4a3e26") + rect(-26, -62, 40, 62, "#2e2218") + rect(46, -66, 34, 30, "#ffc873" if lit else "#2a2a30")
    if snow:
        b += path("M-150 -86 L-80 -170 L80 -170 L146 -86 L110 -92 L70 -150 L-70 -150 L-110 -92 Z", "#eef2f6", op(.9))
    return g(b, x, y, s, flip)


def birch(x, base, h, leaf="#8aa850", bare=False, seed=1):
    r = R(seed)
    b = path(f"M{x-9} {base} L{x-5} {base-h*.8:.0f} L{x+5} {base-h*.8:.0f} L{x+10} {base} Z", "#e8e4dc")
    b += "".join(rect(x - 8 + r.uniform(0, 4), base - r.uniform(10, h * .7), r.uniform(6, 12), 4, INK) for _ in range(9))
    if bare:
        for a in (-40, -15, 20, 45):
            b += path(f"M{x} {base-h*.7:.0f} q{a*.8:.0f} {-h*.15:.0f} {a*1.3:.0f} {-h*.3:.0f}", "none", "#c8c4bc", 4)
    else:
        for _ in range(16):
            b += ell(x + r.uniform(-.16, .16) * h, base - h * .82 + r.uniform(-.14, .08) * h, r.uniform(.06, .1) * h, r.uniform(.07, .12) * h, leaf, op(.92))
    return b


def poplar(x, base, h, col="#6a8a58"):
    return path(f"M{x-8} {base} L{x-6} {base-h*.3:.0f} C{x-h*.16:.0f} {base-h*.6:.0f} {x-h*.06:.0f} {base-h:.0f} {x} {base-h:.0f} C{x+h*.06:.0f} {base-h:.0f} {x+h*.16:.0f} {base-h*.6:.0f} {x+6} {base-h*.3:.0f} L{x+8} {base} Z", col)


def willow(x, base, h, leaf="#7a8a58"):
    r = R(int(x))
    b = path(f"M{x-14} {base} C{x-12} {base-h*.4:.0f} {x-26} {base-h*.6:.0f} {x-30} {base-h*.8:.0f} L{x+22} {base-h*.8:.0f} C{x+14} {base-h*.5:.0f} {x+16} {base-h*.3:.0f} {x+16} {base} Z", "#3a2e22")
    b += "".join(ell(x + r.uniform(-.2, .2) * h, base - h * .84 + r.uniform(-.1, .08) * h, r.uniform(.07, .12) * h, r.uniform(.05, .08) * h, leaf) for _ in range(12))
    return b


def beehive(x, y, s=1.0):
    return g(ell(0, -22, 22, 28, "#c8a050") + rect(-24, -8, 48, 8, "#8a6a30") + circ(0, -10, 4, INK), x, y, s)


def lightning(x, y, h=420, col="#f4f0ff"):
    return glow(x, y + h * .5, 360, "#c8d0ff", .35) + path(f"M{x} {y} L{x-26} {y+h*.34:.0f} L{x+8} {y+h*.4:.0f} L{x-34} {y+h*.78:.0f} L{x+14} {y+h*.5:.0f} L{x-14} {y+h*.46:.0f} L{x+20} {y+h*.16:.0f} Z", col)


def icon_mercurius(x, y, s=1.0, dim=True):
    """the icon of St Mercurius of Smolensk: a headless warrior holding his head and the icon of the Guide, dark board, silver frame"""
    b = rect(-90, -260, 180, 260, "#2a1c14", 6) + rect(-80, -250, 160, 240, "#4a3220") + rect(-90, -260, 180, 260, "none", 6, 'stroke="#b8b8c0" stroke-width="8"')
    b += path("M-30 -60 L-26 -170 L26 -170 L30 -60 Z", "#6a2a22") + rect(-18, -190, 36, 24, "#3a4458") + path("M-44 -150 L-70 -100 M44 -150 L72 -118", "none", "#6a2a22", 14)
    b += circ(-72, -92, 15, "#a8a8b0") + circ(76, -114, 19, "#c8a050") + rect(64, -138, 24, 30, "#8a6a2a", 3) + circ(0, -214, 25, "none", f'stroke="{GOLD}" stroke-width="4" opacity=".7"')
    return g(b, x, y, s) + (glow(x, y - 130 * s, 150 * s, "#ffc873", .25) if dim else "")


def stove(x, y, s=1.0):
    return g(rect(-110, -200, 220, 200, "#d8d0c0", 8) + rect(-110, -210, 220, 24, "#c0b8a8") + path("M-40 -90 L40 -90 L40 -30 L-40 -30 Z", "#1c1210") + ell(0, -60, 36, 20, "#ff9a3a", op(.55)), x, y, s)


def bench(x, y, w=300, col="#5a3e28"):
    return rect(x - w / 2, y - 60, w, 18, col, 4) + rect(x - w / 2 + 14, y - 44, 14, 44, col) + rect(x + w / 2 - 28, y - 44, 14, 44, col)


def chest(x, y, s=1.0, col="#5a4030"):
    return g(rect(-90, -80, 180, 80, col, 6) + rect(-90, -80, 180, 14, "#3a2a1c", 6) + rect(-8, -62, 16, 22, "#b8a050", 2) + "".join(rect(-70 + i * 54, -80, 8, 80, "#2c2018") for i in range(3)), x, y, s)


def card_table(x, y, w=340, cloth="#2a5a3a"):
    return rect(x - w / 2, y, w, 22, cloth, 4) + rect(x - w / 2 + 14, y + 22, 14, 118, "#2a1c14") + rect(x + w / 2 - 28, y + 22, 14, 118, "#2a1c14")


def tarantass(x, y, s=1.0, flip=1):
    b = rect(-120, -110, 240, 50, "#3a4a5a", 10) + path("M-110 -110 C-90 -170 90 -170 110 -110 Z", "#2a2e38") + "".join(circ(a, -30, 42, "none", 'stroke="#1c1814" stroke-width="12"') + circ(a, -30, 8, "#1c1814") + "".join(line(a, -30, a + 36 * math.cos(t), -30 + 36 * math.sin(t), "#1c1814", 4) for t in (0, 1, 2, 3, 4, 5)) for a in (-80, 80))
    return g(b, x, y, s, flip)


def cart(x, y, s=1.0, flip=1, load=False):
    b = path("M-110 -86 L110 -86 L96 -50 L-96 -50 Z", "#7a5a38") + rect(-110, -96, 220, 10, "#5a4228") + "".join(circ(a, -30, 38, "none", 'stroke="#2a1e14" stroke-width="10"') + circ(a, -30, 7, "#2a1e14") + "".join(line(a, -30, a + 32 * math.cos(t), -30 + 32 * math.sin(t), "#2a1e14", 4) for t in (0, 1, 2, 3, 4, 5)) for a in (-70, 70))
    b += line(110, -76, 220, -60, "#5a4228", 8)
    if load:
        b += ell(0, -108, 90, 26, "#c8b068")
    return g(b, x, y, s, flip)


def sledge(x, y, s=1.0, flip=1):
    return g(path("M-130 -20 C-150 -20 -150 -50 -130 -50 L140 -50 C160 -50 160 -20 140 -20 Z", "#5a3a28") + rect(-110, -100, 220, 52, "#6a4630", 6) + rect(-120, -110, 240, 14, "#8a2a3a", 4) + line(-110, -20, 130, -20, "#9aa0a4", 5), x, y, s, flip)


def pug_like_dog(x, y, s=1.0, flip=1):
    return g(ell(0, -34, 44, 22, "#b0a898") + circ(48, -52, 20, "#988e80") + path("M58 -66 L74 -50 L58 -46 Z", "#5a5448") + "".join(rect(a, -24, 10, 26, "#b0a898", 3) for a in (-30, -12, 20, 34)) + path("M-44 -44 q-26 -10 -18 -30", "none", "#988e80", 7), x, y, s, flip)


def borzoi(x, y, s=1.0, flip=1, col="#e8e2d6"):
    return g(path("M-70 -60 C-40 -92 20 -84 52 -66 L84 -78 L110 -62 L96 -50 L60 -50 C30 -30 -30 -34 -70 -48 Z", col) + "".join(path(f"M{a} -50 L{a+4} 0", "none", col, 8) for a in (-56, -34, 34, 50)) + path("M-72 -62 C-100 -70 -108 -40 -116 -22", "none", col, 6), x, y, s, flip)


def cow(x, y, s=1.0, flip=1):
    return g(ell(0, -80, 80, 44, "#e4dcd0") + ell(-30, -86, 26, 20, "#7a5a40") + circ(86, -102, 30, "#d8d0c4") + "".join(rect(a, -50, 14, 50, "#d8d0c4") for a in (-56, -34, 30, 52)) + path("M-80 -96 q-30 20 -18 60", "none", "#d8d0c4", 8), x, y, s, flip)


def hen(x, y, s=1.0, flip=1, col="#c8884a"):
    return g(ell(0, -22, 22, 16, col) + circ(18, -40, 9, col) + path("M24 -42 L36 -38 L24 -35 Z", "#d8a030") + circ(21, -43, 2, INK) + line(-4, -8, -4, 0, "#8a6a30", 3) + line(6, -8, 6, 0, "#8a6a30", 3), x, y, s, flip)


def icon_corner(x, y, s=1.0, lamp_on=True):
    b = rect(-60, -150, 120, 170, "#3a2418", 4) + rect(-46, -136, 92, 130, "#8a6a2a") + ell(0, -100, 28, 34, "#a8643a") + rect(-8, -50, 16, 8, "#d8b050")
    b += rect(-80, -10, 160, 10, "#2a1a10") + rect(-70, -30, 140, 20, "#d8d0c0") + path("M-60 -30 L-30 -30 L-45 -20 Z", "#8a2a2a")
    if lamp_on:
        b += circ(0, -20, 5, "#ffd890") + glow(0, -22, 130, "#ffc060", .5)
    return g(b, x, y, s)


def inn_table_set(x, y, w=500):
    return table(x, y, w, 150, "#d8cfba") + plate(x - 120, y + 8, "#b8602c", .7) + plate(x + 120, y + 8, "#c89048", .7) + cup(x, y + 6, .8)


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


# ================================================================ I
def natalya_questions():
    b = wall("#4a3a2c", "#3c2e22", "#2a1c14", 650) + stove(250, 650, 1.5) + window(1090, 150, 320, 300, ("#3a3a6a", "#a86a6a"), rain=False, garden=True, curtain=None)
    b += table(930, 560, 360, 120, "#c8b898") + lamp(930, 552, 1.0, "#c8603c")
    b += natalya_old(640, 760, 1.4, 1, arm=[(30, 60), (50, 100)]) + child(430, 800, 1.3, 1) + child(520, 810, 1.25, 1, col="#4a6a8a", hair="#7a5a38")
    b += bench(1250, 790, 260)
    return b


def dinner_with_whips():
    b = vgrad(0, 0, W, 900, "#1c120e", "#3a261a", "#241812") + "".join(rect(x, 0, 12, 640, "#00000030") for x in range(40, W, 120))
    b += glow(800, 420, 800, "#ffb860", .3) + rect(0, 640, W, 260, "#1a100c")
    b += table(800, 520, 1200, 160, "#6a4a30") + "".join(plate(x, 528, "#a86a3a", .8) for x in (360, 560, 760, 960, 1160, 1260))
    cols = ["#6a2a2a", "#2a3a5a", "#5a4a2a", "#3a4a3a", "#6a3a5a"]
    for i, x in enumerate((300, 560, 820, 1080, 1320)):
        b += man(x, 700, .96, 1 if i % 2 == 0 else -1, coat=cols[i], hair=["#6a4a2a", "#2a2018", "#c8b070", "#4a3a28", "#8a5a2a"][i], moust="#4a3a28" if i % 2 else None, sit=True)
        b += line(x - 60, 628, x + 120, 596 + (i % 2) * 20, "#1c1410", 8) + line(x + 118, 596 + (i % 2) * 20, x + 168, 668, "#1c1410", 3)
    b += borzoi(180, 840, 1.3, 1) + borzoi(1450, 850, 1.2, -1, "#b8a888") + "".join(ell(x, 862, 18, 6, "#e8e0cc") for x in (520, 760, 1000))
    b += path("M0 0 L1600 0 L1600 120 Q800 60 0 120 Z", "#00000050")
    return b


def father_guitar():
    b = wall("#8a6a48", "#7a5a3a", "#4a3020", 640) + window(1000, 130, 420, 330, ("#7ab0d8", "#e8dcb0"), rain=False, garden=False, curtain="#a8603a")
    b += steppe(300) .replace("<svg", "<svg") if False else ""
    b += rect(1000, 130, 420, 330, "none") + vgrad(1000, 330, 420, 130, "#c8b060", "#8a9a4a")
    b += arkady(560, 780, 1.4, 1, arm=[(28, 70), (86, 104)], arm2=[(40, 54), (66, 90)])
    b += g(ell(0, 0, 44, 56, "#c8884a") + circ(0, 4, 14, "#2a1810") + rect(-6, -150, 12, 100, "#4a2c1a") + rect(-12, -168, 24, 22, "#4a2c1a"), 640, 640, 1.0, 1, 'transform-origin="0 0"') if False else ""
    b += g(ell(0, 0, 40, 52, "#c8884a") + circ(0, 6, 13, "#2a1810") + path("M-4 -44 L-60 -150 L-48 -158 L8 -52 Z", "#4a2c1a"), 690, 570, 1.2, 1)
    b += lamp(1250, 780, .0001, "#000", False) if False else ""
    return b


def willow_hive_road():
    b = sky("gold", 520) + hill(430, "#c8b060", 3, 18) + vgrad(0, 500, W, 400, "#a8b060", "#6a7a38")
    b += path("M600 900 C760 700 840 600 880 520 L920 520 C960 620 1160 720 1500 900 Z", "#8a7a50") + path("M700 900 C800 740 860 640 890 540 L912 540 C940 640 1100 740 1330 900 Z", "#a89a68", op(.7))
    b += "".join(path(f"M{x} 600 q40 100 {w} 130", "none", "#d8c070", 14, op(.6)) for x, w in ((1100, 60), (1250, 90), (200, 30)))
    b += willow(300, 640, 260) + willow(1280, 600, 220) + willow(1480, 620, 200) + beehive(1290, 480, 1.0)
    b += "".join(hut(x, y, s, flip=f) for x, y, s, f in ((220, 560, .5, 1), (420, 540, .42, -1), (1010, 520, .36, 1)))
    b += tarantass(850, 820, 1.2) + man(840, 770, .5, 1, coat="#6a5a3a", style="short") + child(900, 780, 1.2, 1, col="#4a6a8a")
    return b


def peasants_kiss():
    b = wall("#8a6a4a", "#7a5a3a", "#4a3220", 640) + window(180, 150, 300, 260, ("#9ac0e0", "#e8e0c0"), rain=False, curtain="#a8603a") + icon_corner(1350, 560, 1.4)
    b += table(1100, 610, 380, 130, "#c8b898") + path("M1000 590 Q1100 560 1200 590", "none", "#b8603a", 10) + "".join(ell(x, 600, 18, 22, "#f0e8d0") for x in (1030, 1060, 1090, 1180)) + rect(1130, 566, 38, 36, "#c8942a", 6)
    b += arkady(660, 790, 1.5, 1, arm=[(20, 70), (70, 60)]) + yevsey(840, 790, 1.45, -1, coat="#9a8e78", arm=[(22, 70), (-40, 60)])
    b += natalya_old(430, 790, 1.3, 1) + child(1330, 800, 1.2, -1)
    return b


# ================================================================ II
def tonya_in_the_rye():
    b = sky("storm", 560) + glow(1250, 160, 600, "#c8b8d8", .3) + "".join(ell(x, y, w, 70, c, op(.9)) for x, y, w, c in ((300, 130, 520, "#3a2e48"), (1000, 100, 620, "#2c2438"), (1400, 240, 440, "#4a3a58"), (600, 270, 500, "#52446a")))
    b += hill(520, "#4a7a5a", 3, 14) + vgrad(0, 560, W, 340, "#5a7a4a", "#2a3a28") + path("M0 760 C400 700 900 700 1600 750 L1600 900 L0 900 Z", "#3a4a58", op(.8))
    b += "".join(path(f"M{x} 900 L{x+dx} 520", "none", "#9ab258", 5, op(.8)) for x, dx in zip(range(-40, 1700, 36), [(-1) ** i * (20 + i % 5 * 8) for i in range(60)]))
    b += tarantass(260, 840, 1.5) + horse(520, 850, .55, -1, "#3a2c24") + cow(1250, 800, 1.2, -1)
    b += tonya_mad(900, 830, 1.5, 1, arm=[(40, 20), (90, -30)]) + line(990, 536, 1100, 640, "#6a5a3a", 5) + rain(3, 90, .5)
    return b


def manor_porches():
    b = sky("grey", 440) + hill(440, "#5a7a50", 5, 12) + vgrad(0, 500, W, 400, "#4a5e40", "#26331f") + ell(300, 820, 180, 20, "#7a8a98", op(.6)) + ell(1300, 840, 220, 22, "#7a8a98", op(.6))
    b += manor(800, 720, 2.2, False) + birch(120, 700, 440, "#6a7a48") + birch(1500, 710, 420, "#6a7a48")
    b += rect(430, 480, 108, 90, "#d8a860") + rect(436, 486, 96, 78, "#5a4a3a")
    b += g(klavdiya(0, 0, 1, 1), 484, 566, .5) + rect(430, 560, 108, 14, "#3a2618")
    b += natashka(1180, 790, 1.35, -1, arm=[(10, 60), (20, 96)]) + tonya_mad(1450, 880, 1.2, -1) + tarantass(210, 880, 1.2) + rain(8, 80, .4)
    return b


def mercurius_icon():
    b = wall("#241812", "#1a100c", "#140c08", 700) + glow(560, 400, 700, "#ffb860", .25)
    b += icon_mercurius(560, 640, 2.2) + g(rect(-10, -80, 20, 80, "#3a2a1c") + circ(0, -90, 8, "#ffd890") + glow(0, -90, 120, "#ffc060", .6), 780, 700, 1.3)
    b += child(1100, 840, 1.6, -1) + child(1220, 850, 1.5, -1, col="#4a6a8a", hair="#7a5a38") + chest(1350, 760, 1.2)
    b += path("M0 0 L1600 0 L1600 100 Q800 50 0 100 Z", "#00000060")
    return b


# ================================================================ III
def balcony_butterfly():
    b = sky("day", 420) + steppe(420, "#7a9a58", "#a8b868", 6, False) + "".join(birch(x, y, h, "#7aa850", seed=i) for i, (x, y, h) in enumerate(((1300, 700, 420), (1450, 690, 380), (1130, 680, 330)))) + poplar(1000, 680, 360) + "".join(poplar(x, 690, h, "#7a9a68") for x, h in ((1560, 320), (1020, 300)))
    b += rect(0, 560, 1000, 340, "#7a6a50") + rect(0, 650, 1000, 250, "#6a5a42") + "".join(line(0, 650 + i * 40, 1000, 650 + i * 40, "#3a2a1c", 3, op(.5)) for i in range(6))
    b += rect(-10, 120, 400, 440, "#5a4a38") + rect(40, 170, 300, 340, "#c8d4de") + ell(190, 340, 90, 130, "#8a8a98", op(.8)) + ell(190, 340, 70, 110, "#c8d0d8", op(.9)) + path("M70 520 L250 190 L330 190 L330 520 Z", "#ffffff", op(.25))
    b += "".join(path(f"M{x} 640 q{dx} -80 {dx*2} -120", "none", "#4a7a3a", 8) + ell(x + dx * 2, 520, 22, 14, "#7a9a48") for x, dx in ((600, 20), (680, -10), (760, 24), (900, -16)))
    b += child(450, 730, 1.3, 1) + child(560, 740, 1.2, 1, col="#4a6a8a", hair="#7a5a38")
    b += "".join(g(path("M0 0 q-16 -18 -22 6 q8 14 22 -6 Z M0 0 q16 -18 22 6 q-8 14 -22 -6 Z", c) , x, y, s) for x, y, s, c in ((260, 450, 1.4, "#c8603a"), (330, 360, 1.0, "#6a4a8a"), (120, 420, 1.2, "#e8c050"), (210, 300, 1.0, "#4a6aa8"), (400, 300, 1.2, "#d8d0e0")))
    return b


def owl_in_the_barn():
    b = starsky(11, 120, 560, "#080a1c", "#1c2448") + path("M0 640 C500 600 1100 620 1600 590 L1600 900 L0 900 Z", "#10140e") + circ(1330, 120, 70, "#f2e6c0", op(.35))
    b += path("M1230 420 L1330 360 L1450 360 L1520 420 Z", "#0e0c0a") + "".join(line(1320 + i * 36, 366, 1300 + i * 36, 420, "#00000080", 3) for i in range(5))
    b += g(path("M-70 0 L-50 -100 L50 -100 L70 0 Z", "#18120c"), 1000, 640, 1.2)
    b += hut(520, 790, 1.6, True) + glow(660, 740, 220, "#ffc060", .35)
    owl = ell(0, -60, 60, 80, "#7a6a4a") + path("M-40 -128 L-30 -170 L-14 -132 Z M40 -128 L30 -170 L14 -132 Z", "#5a4a30") + circ(-20, -100, 18, "#f4d848") + circ(20, -100, 18, "#f4d848") + circ(-20, -100, 8, INK) + circ(20, -100, 8, INK) + path("M-6 -88 L6 -88 L0 -72 Z", "#c89030")
    b += g(owl, 560, 620, 1.4) + glow(560, 560, 320, "#ffe090", .12)
    b += tonya_mad(730, 800, 1.45, -1, arm=[(30, 20), (50, -60)], arm2=[(-4, 60), (10, 100)]) + line(756, 540, 790, 520, "#c8a050", 8)
    b += path("M1240 140 L1290 220 L1340 140 Z M1290 220 L1290 300", "none", "#c8d0e8", 3, op(.5))
    return b


def starsky(seed, n=70, h=520, top="#0d1030", bot="#2a2c58"):
    r = R(seed)
    return vgrad(0, 0, W, h, top, bot) + "".join(circ(r.uniform(0, W), r.uniform(0, h - 60), r.uniform(1.2, 3), "#f4efe0", op(f"{r.uniform(.4, 1):.2f}")) for _ in range(n))


def natalya_prays():
    b = wall("#241812", "#1a100c", "#140c08", 680) + window(1180, 150, 260, 300, ("#3a3a6a", "#c8c0f0"), rain=False, garden=True, curtain=None)
    b += glow(1310, 300, 500, "#d8d0ff", .25) + icon_mercurius(480, 620, 2.0) + g(rect(-6, -60, 12, 60, "#3a2a1c") + circ(0, -70, 7, "#ffd890") + glow(0, -70, 110, "#ffc060", .6), 700, 660, 1.2)
    b += natalya_old(760, 880, 1.75, -1, arm=[(10, 70), (-20, 72)], arm2=[(10, 70), (-20, 72)]) + child(1100, 860, 1.5, -1) + child(1230, 870, 1.4, -1, col="#4a6a8a", hair="#7a5a38")
    return b


def night_talk():
    b = wall("#2a1e18", "#1e1410", "#18100c", 680) + window(900, 120, 560, 380, ("#2a2a58", "#aab0e8"), rain=False, garden=True, curtain=None) + glow(1180, 300, 600, "#c8d0ff", .22)
    b += bench(420, 820, 400) + child(330, 800, 1.6, 1, col="#d8b8c8", hair="#5a3a2a") + child(450, 810, 1.5, 1, col="#4a6a8a", hair="#7a5a38")
    b += natalya_old(1000, 880, 1.8, -1, arm=[(10, 70), (-24, 76)], arm2=[(10, 70), (-24, 76)])
    b += g(ell(0, 0, 44, 36, "#8a7a5a") + circ(-14, -8, 12, "#f4d848") + circ(14, -8, 12, "#f4d848"), 1380, 420, 0.9) + rect(1300, 450, 160, 12, "#2a1e18")
    return b


# ================================================================ IV
def estate_by_day():
    b = sky("day", 440) + hill(440, "#7a9a58", 2, 14) + vgrad(0, 470, W, 430, "#8a9a50", "#5a6a38") + tufts(5, 560, 880, 30, "#c8b060")
    b += manor(520, 640, 1.7, False) + poplar(1100, 700, 440) + poplar(1200, 700, 400) + willow(1420, 700, 300) + willow(130, 700, 260)
    b += cow(1000, 840, 1.0, -1) + hen(820, 860, 1.4) + hen(900, 880, 1.2, -1) + hut(1330, 560, .5, flip=-1)
    return b


def grandfather_gold():
    b = wall("#2c2018", "#241810", "#1a100c", 680) + window(120, 150, 300, 280, ("#2a2a58", "#6a70b0"), rain=False, curtain=None) + glow(900, 450, 700, "#ffb860", .3)
    b += table(900, 560, 400, 120, "#5a3e28") + lamp(900, 552, 1.0, "#a8503c")
    b += grandfather(700, 800, 1.5, 1, arm=[(30, 70), (90, 80)]) + chest(1200, 780, 1.4)
    b += "".join(circ(1130 + i * 22, 640 - (i % 3) * 8, 10, GOLD) for i in range(6)) + path("M1150 700 L1250 700", "none", "#d8c060", 3)
    return b


def thunder_scissors():
    b = sky("storm", 560) + lightning(1100, 0, 480) + hill(560, "#1c2a24", 3, 20) + vgrad(0, 580, W, 320, "#26342a", "#101810")
    b += manor(520, 700, 1.9, True, True) + glow(520, 560, 500, "#ffc060", .2) + rain(4, 220, .6)
    b += g(path("M0 0 L-16 -90 M0 0 L16 -90", "none", "#c8d0d8", 6) + circ(-20, 4, 9, "none", 'stroke="#c8d0d8" stroke-width="5"') + circ(20, 4, 9, "none", 'stroke="#c8d0d8" stroke-width="5"'), 1220, 860, 1.5)
    b += child(1380, 860, 1.5, -1)
    return b


def french_lessons():
    b = wall("#8a6a4a", "#7a5a3a", "#4a3220", 650) + window(1060, 140, 340, 300, ("#7ab0d8", "#e8dcb0"), rain=False, curtain="#a8603a") + frame(210, 160, 200, 260, "#3a4a58")
    b += table(700, 560, 520, 120, "#5a3e28") + rect(520, 530, 120, 14, "#e8e0c8") + rect(720, 520, 90, 12, "#a84a3a")
    b += g(man(0, 0, 1, 1, coat="#2a2a3a", hair="#161216", style="short", moust="#161216", sit=True, seat="#4a2e1c", arm=[(26, 60), (50, 90)]), 1000, 780, 1.4)
    b += child(520, 800, 1.7, 1, col="#d8b8c8", hair="#5a3a2a") + child(740, 800, 1.7, -1, col="#4a6a8a", hair="#7a5a38")
    return b


def barrel_down_the_hill():
    b = sky("day", 380) + hill(380, "#8a9a58", 6, 18) + path("M0 420 C500 460 1100 640 1600 900 L0 900 Z", "#7a8a48") + vgrad(0, 500, W, 400, "#8a9a50", "#4a5a30")
    b += path("M1000 520 C1100 600 1250 690 1400 780", "none", "#6a5a3a", 70, op(.5))
    b += g(ell(0, 0, 44, 56, "#8a5a30") + "".join(line(-44, y, 44, y, "#3a2a18", 6) for y in (-30, 0, 30)), 1140, 650, 1.1)
    b += "".join(path(f"M{1000+i*40} {540+i*30} q-30 10 -50 0", "none", "#d8d0b8", 4, op(.5 - i * .08)) for i in range(4))
    b += child(420, 760, 1.7, 1) + child(520, 770, 1.6, 1, col="#4a6a8a", hair="#7a5a38") + gervaska(260, 820, 1.3, 1) + birch(1400, 700, 420, "#8aa850")
    return b


def empty_house_storm():
    b = sky("storm", 540) + lightning(400, 0, 400) + hill(520, "#1c2a24", 8, 18) + vgrad(0, 540, W, 360, "#243428", "#0e160e")
    b += manor(900, 720, 2.2, False, True) + "".join(rect(900 + dx - 18, 590, 36, 44, "#ffffff", 0, op(.15)) for dx in (-230, -120, 120, 210))
    b += rain(9, 260, .6) + child(300, 880, 1.2, 1) + path("M1250 300 q40 -30 80 0", "none", "#c8d0e0", 3, op(.4))
    return b


def gervaska_kneels():
    b = wall("#5a4228", "#4a3420", "#2a1c10", 660) + window(120, 150, 300, 280, ("#9ac0e0", "#e8e0c0"), rain=False, curtain="#a8603a") + icon_corner(1380, 560, 1.4)
    b += g(path("M0 0 L0 -300", "none", "#1c1410", 5) + path("M0 -300 q60 -20 100 40", "none", "#1c1410", 4), 1160, 320, 1) 
    b += grandfather(900, 800, 1.7, 1, arm=[(30, 60), (70, 40)]) + gervaska(520, 800, 1.2, 1, arm=[(10, 70), (16, 110)], arm2=[(10, 70), (16, 110)])
    b += rect(0, 800, W, 100, "#00000040") + path("M640 800 L720 800 L700 880 L600 880 Z", "#00000050")
    return b


# ================================================================ V
def pyotr_arrives():
    b = sky("gold", 450) + hill(450, "#7a9a58", 3, 14) + vgrad(0, 490, W, 410, "#8a9a50", "#5a6a38")
    b += path("M300 900 C500 700 700 600 820 520 L900 520 C1000 620 1200 720 1500 900 Z", "#9a8a58") + manor(980, 560, 1.0, False) + willow(1360, 640, 220)
    b += tarantass(560, 790, 1.6) + horse(260, 800, .75, 1, "#4a3020") + pyotr(520, 740, 1.0, 1) + yevsey(380, 780, .9, 1)
    b += "".join(circ(1180 + i * 30, 820 - (i % 2) * 14, 9, "#c8a050") for i in range(3))
    return b


def madeira_dinner():
    b = wall("#4a3424", "#3c2a1c", "#2a1c10", 640) + window(1160, 130, 300, 300, ("#3a3a6a", "#a86a6a"), rain=False, curtain="#6e2a34") + glow(760, 430, 800, "#ffb860", .35)
    b += table(760, 520, 780, 160, "#e0d4b8") + lamp(760, 512, .9, "#c8603c") + "".join(rect(x, 456, 16, 60, "#3a5a38", 3) for x in (560, 960)) + "".join(cup(x, 506, .7) for x in (480, 620, 900, 1040))
    b += pyotr(450, 780, 1.45, 1, sit=True, seat="#4a2e1c", arm=[(26, 60), (60, 70)]) + grandfather(1090, 780, 1.45, -1, sit=True, seat="#4a2e1c", arm=[(26, 60), (60, 70)])
    b += natashka(780, 760, 1.2, 1) + tonya(190, 800, 1.5, 1)
    return b


def mirror_in_the_bathhouse():
    b = rect(0, 0, W, H, "#2a2018") + "".join(rect(0, y, W, 4, "#00000050") for y in range(60, 700, 70)) + glow(800, 420, 800, "#ffc060", .3)
    b += frame(520, 90, 560, 520, "#9aa8a8") + rect(540, 110, 520, 480, "#a8b8b8", 0, op(.5)) + rect(540, 110, 520, 480, "#ffffff", 0, op(.07))
    b += g(pyotr(0, 0, 1, 1, arm=[(30, 70), (60, 60)]), 800, 600, 1.0) + rect(520, 90, 560, 520, "none", 0, 'stroke="#c8d0d0" stroke-width="6" opacity=".4"')
    b += rect(0, 700, W, 200, "#1a120c") + path("M200 700 L1400 700 L1500 900 L100 900 Z", "#3a2a1c") + ell(1260, 780, 90, 20, "#c8b890") + ell(300, 790, 70, 14, "#d8c8a0")
    b += path("M0 0 L1600 0 L1600 70 Q800 30 0 70 Z", "#00000060") + path("M680 220 q60 -30 120 0", "none", "#ffffff", 4, op(.4))
    return b


def dung_cart():
    b = sky("grey", 460) + steppe(460, "#7a8a48", "#a8a668", 9, False) + path("M0 880 C300 780 700 760 1600 700 L1600 900 L0 900 Z", "#6a5a3a")
    b += cart(700, 830, 1.9, 1, True) + horse(380, 830, .9, 1, "#5a4a3a") + yevsey(960, 780, 1.4, -1, arm=[(20, 70), (-30, 90)])
    b += pyotr(1260, 800, 1.35, -1, coat="#6a6a58") + poplar(1480, 720, 380, "#6a8a58") + "".join(ell(1000 + i * 40, 650 - i * 12, 40 - i * 4, 20, "#b8b8b8", op(.35)) for i in range(4))
    return b


def square_and_cathedral():
    b = sky("gold", 480) + rect(0, 480, W, 420, "#a8a090")
    cath = rect(-170, -340, 340, 340, "#e8e2d2") + path("M-190 -340 L0 -440 L190 -340 Z", "#7a8a9a") + rect(-34, -520, 68, 100, "#e8e2d2") + path("M-50 -520 L0 -600 L50 -520 Z", "#c8a850") + circ(0, -620, 10, GOLD)
    cath += "".join(rect(x - 20, -300, 40, 120, "#4a5a6a") + path(f"M{x-20} -300 Q{x} -340 {x+20} -300 Z", "#4a5a6a") for x in (-100, 0, 100)) + rect(-30, -90, 60, 90, "#3a2a20")
    b += g(cath, 480, 640, 1.5) + g(rect(-60, -40, 120, 40, "#8a8a8a") + rect(-70, -64, 140, 24, "#b8b8b8"), 1100, 620, 1.0)
    b += "".join(g(man(0, 0, 1, 1, coat=c, style="short", hair="#3a2a1c"), x, y, s) for x, y, s, c in ((900, 800, .6, "#6a4a3a"), (1030, 830, .7, "#3a4a5a"), (1250, 860, .8, "#7a5a3a"))) + woman(1370, 880, .8, -1, dress="#7a3a4a", style="scarf")
    b += pyotr(740, 860, 1.0, 1, coat="#34483c") + tonya(640, 870, .9, 1)
    return b


def prison_windows():
    b = sky("dusk", 500) + rect(0, 500, W, 400, "#5a5048")
    b += rect(520, 150, 760, 560, "#8a7a6a") + rect(500, 130, 800, 40, "#6a5a4a") + path("M500 130 L900 20 L1300 130 Z", "#5a4a40")
    for r_ in range(2):
        for c_ in range(4):
            x, y = 560 + c_ * 180, 220 + r_ * 220
            b += rect(x, y, 100, 130, "#14100e") + "".join(line(x + 20 + k * 20, y, x + 20 + k * 20, y + 130, "#8a8a90", 4) for k in range(4)) + (glow(x + 50, y + 70, 80, "#ffc060", .4) if (r_ + c_) % 3 == 0 else "")
    b += rect(520, 720, 760, 30, "#4a4038") + path("M0 760 L1600 760 L1600 900 L0 900 Z", "#3a3028")
    b += pyotr(260, 840, 1.45, 1) + tonya(430, 850, 1.3, 1) + "".join(g(man(0, 0, 1, 1, coat="#5a5a5a", style="short", hair="#2a2018"), x, 800, .6) for x in (1400, 1480))
    return b


def tonya_polonaise():
    b = wall("#3a2a3a", "#2c2030", "#1a1018", 660) + glow(800, 380, 900, "#ffd890", .35) + piano(1250, 700, 1.4)
    b += "".join(lamp(x, 300, .7, "#c8803c") for x in (400, 1000)) + rect(0, 660, W, 240, "#2a1a14")
    b += tonya(600, 800, 1.7, 1, dress="#e8c870", arm=[(40, 20), (70, -20)], arm2=[(-30, 50), (-50, 90)]) + pyotr(820, 800, 1.5, -1, coat="#34483c", arm=[(30, 40), (-40, 10)])
    b += grandfather(1020, 790, 1.3, -1, sit=True, seat="#4a2e1c") 
    return b


def officer_in_the_troika():
    b = sky("night", 500) + hill(500, "#10141c", 4, 16) + vgrad(0, 520, W, 380, "#1a2430", "#0a0e14") + path("M0 760 C500 740 1000 780 1600 760 L1600 900 L0 900 Z", "#2a3440") + circ(1300, 140, 60, "#f0ecd0") + glow(1300, 140, 300, "#c8d0ff", .25)
    b += "".join(horse(x, 840, .6, -1, "#1a1418") for x in (330, 480, 630)) + tarantass(1000, 860, 1.4, -1)
    b += pyotr(980, 790, 1.0, -1, coat="#2a3a5a", arm=[(20, 60), (50, 50)]) + glow(900, 760, 220, "#ffd890", .15) + path("M200 840 L100 860 M280 860 L140 880", "none", "#cfd6e4", 4, op(.3))
    return b


def stars_on_the_cart():
    b = starsky(14, 160, 620, "#070a1e", "#1c2448") + path("M0 700 C500 660 1100 700 1600 670 L1600 900 L0 900 Z", "#0e140e") + circ(1250, 130, 55, "#f0ecd0", op(.7)) + path("M200 120 L1400 320", "none", "#ffffff", 3, op(.18))
    b += cart(660, 800, 1.7, 1, True) + horse(300, 800, .85, 1, "#3a2c24") + tonya(780, 740, 1.2, 1, dress="#d6a04c") + natalya_old(920, 760, 1.2, 1) + yevsey(1100, 840, 1.0, -1)
    b += glow(780, 600, 300, "#ffffff", .06)
    return b


# ================================================================ VI
def young_master():
    b = sky("day", 440) + hill(440, "#8a9a58", 3, 14) + vgrad(0, 470, W, 430, "#8a9a50", "#5a6a38") + manor(1000, 650, 1.6, False) + willow(1450, 690, 260)
    b += pyotr(520, 800, 1.7, 1, coat="#34483c", arm=[(20, 60), (40, 100)]) + borzoi(300, 860, 1.2, 1) + natashka(760, 830, 1.2, 1) + gervaska(180, 830, 1.2, 1)
    return b


def grandfather_welcomes():
    b = wall("#6a4a32", "#5a3a28", "#3a2418", 650) + window(1180, 140, 300, 280, ("#9ac0e0", "#e8e0c0"), rain=False, curtain="#a8603a") + icon_corner(160, 560, 1.4)
    b += table(740, 560, 560, 150, "#c8b898") + samovar(740, 552, 1.1) + "".join(cup(x, 556, .8) for x in (560, 920))
    b += grandfather(520, 800, 1.5, 1, arm=[(34, 60), (80, 40)], arm2=[(20, 60), (60, 40)]) + pyotr(1000, 800, 1.5, -1, coat="#34483c")
    return b


def tonya_sobbing():
    b = wall("#2c2028", "#241a20", "#1a1014", 680) + window(1100, 150, 280, 320, ("#2a2a58", "#6a70b0"), rain=True, curtain=None) + glow(1240, 320, 500, "#c8d0ff", .15)
    b += rect(140, 590, 560, 90, "#6a4a58", 10) + rect(120, 530, 120, 150, "#5a3a48", 10) + path("M240 590 L620 590 L660 560 L260 560 Z", "#8a6a78")
    b += tonya_mad(470, 600, 1.3, 1, dress="#d6a04c", arm=[(40, 20), (70, 50)]) + path("M0 0 q20 50 0 100", "none", "#9ab0d8", 3, op(.5))
    b += lamp(900, 800, .6, "#a8503c", False) + rect(780, 780, 240, 18, "#3a2618")
    return b


def gervaska_portrait():
    b = wall("#4a3a2c", "#3c2e22", "#2a1c14", 660) + window(1180, 150, 260, 300, ("#9ac0e0", "#e8e0c0"), rain=False, curtain=None) + glow(800, 400, 700, "#ffb860", .2)
    b += gervaska(760, 860, 2.0, 1, arm=[(10, 70), (16, 112)]) + stove(260, 660, 1.3) + bench(1250, 820, 280)
    b += g(circ(0, 0, 14, "none", 'stroke="#d8c898" stroke-width="3"') + rect(-6, -2, 12, 4, "#d8c898"), 940, 360, 1.5)
    return b


def gervaska_asks_to_be_flogged():
    b = wall("#4a3424", "#3c2a1c", "#2a1c10", 660) + window(1100, 140, 300, 300, ("#3a3a6a", "#a86a6a"), rain=False, curtain=None)
    b += pyotr(1000, 800, 1.7, -1, coat="#34483c", arm=[(24, 70), (-30, 60)]) + gervaska(520, 800, 1.35, 1, arm=[(10, 70), (16, 112)], arm2=[(10, 70), (16, 112)], tilt=0) + rect(0, 780, 760, 120, "#00000030")
    b += path("M100 100 L600 100 L600 300 L100 300 Z", "none", "#00000000") + glow(900, 350, 600, "#ffb860", .18)
    return b


def kitchen_before_the_feast():
    b = wall("#6a5a44", "#5a4a36", "#3a2a1c", 660) + stove(1260, 680, 1.8) + glow(1260, 560, 500, "#ff9a3a", .25)
    b += table(560, 580, 700, 150, "#c8b898") + "".join(ell(x, 570, 40, 14, c) for x, c in ((360, "#f0e8d0"), (460, "#c8884a"), (580, "#a84a3a"), (700, "#e8c860"))) + g(hen(0, 0, 1.2), 780, 580, 1.0)
    b += maid(260, 800, 1.5, 1, arm=[(20, 70), (60, 60)]) + yevsey(900, 800, 1.3, -1, coat="#e4dcc8") + "".join(rect(60 + i * 90, 120, 60, 80, "#a07838", 8) + line(90 + i * 90, 100, 90 + i * 90, 120, "#5a4a30", 4) for i in range(4))
    return b


def grandfather_complains():
    b = wall("#2c2018", "#241810", "#1a100c", 680) + glow(700, 440, 700, "#ffb860", .25) + icon_corner(1350, 580, 1.4) + lamp(700, 560, .9, "#a8503c")
    b += table(700, 570, 460, 130, "#5a3e28") + grandfather(430, 810, 1.6, 1, arm=[(30, 70), (80, 80)], arm2=[(40, 60), (90, 40)]) + pyotr(1000, 810, 1.5, -1, coat="#34483c", arm=[(24, 70), (-20, 90)])
    return b


def candles_after_the_feast():
    b = wall("#241812", "#1a100c", "#140c08", 700) + glow(800, 420, 800, "#ffb860", .3)
    b += table(800, 540, 900, 150, "#e0d4b8") + "".join(candle(x, 536, 1.2) for x in (480, 800, 1120)) + "".join(rect(x, 460, 16, 70, "#3a5a38", 3) for x in (620, 960)) + "".join(plate(x, 548, "#a86a3a", .8) for x in (420, 700, 900, 1180))
    b += "".join(g(man(0, 0, 1, 1, coat=c, hair=h, style="short", moust=m, sit=True, seat="#4a2e1c"), x, 800, 1.3, f) for x, c, h, m, f in ((330, "#6a2a2a", "#6a4a2a", "#4a3a28", 1), (1280, "#2a3a5a", "#2a2018", None, -1)))
    b += pyotr(1020, 800, 1.4, -1, sit=True, seat="#4a2e1c", arm=[(26, 70), (50, 80)]) + natashka(180, 880, 1.2, 1)
    return b


def frost_morning():
    b = sky("winter", 460) + snowfield(460) + manor(900, 640, 1.8, False).replace("#3a2e1c", "#dfe4ea") + birch(200, 740, 420, bare=True) + birch(1420, 750, 440, bare=True) + "".join(circ(100 + i * 160, 100 + (i % 3) * 60, 3, "#ffffff", op(.7)) for i in range(10))
    b += g(rect(-1, -1, 2, 2, "none"), 0, 0, 1) + path("M300 780 C500 760 700 800 900 790", "none", "#b8c0cc", 10, op(.6)) + gervaska(440, 840, 1.3, 1, coat="#6a7a9a") + glow(900, 600, 300, "#ffd890", .15)
    return b


def shadow_on_the_floor():
    b = wall("#2c2028", "#241a20", "#1a1014", 660) + window(1100, 120, 280, 400, ("#aeb8c4", "#d4dae0"), rain=False, curtain=None) + path("M1100 520 L1380 520 L1100 900 L700 900 Z", "#d4dae0", op(.12))
    b += path("M720 900 L1040 900 L1000 790 L760 790 Z", "#00000070") + path("M860 790 C830 740 850 700 880 700 C910 700 920 740 900 790 Z", "#00000070") + "".join(line(790 + i * 40, 790, 770 + i * 50, 700 - i * 10, "#00000060", 6) for i in range(3))
    b += rect(280, 700, 12, 200, "#2a1a10") + g(line(0, 0, 0, -120, "#2a1a10", 5) + path("M0 -120 q40 -40 80 0", "none", "#2a1a10", 5), 620, 790, 1.1)
    b += child(220, 860, 1.1, 1) + glow(1240, 300, 400, "#ffffff", .18)
    return b


# ================================================================ VII
def cart_home():
    b = sky("gold", 460) + steppe(460, "#8a9a48", "#c8b060", 12) + path("M0 860 C500 780 1000 800 1600 740 L1600 900 L0 900 Z", "#8a7448")
    b += cart(760, 840, 1.8, 1, False) + horse(380, 840, .9, 1, "#5a4a3a") + yevsey(960, 760, 1.2, 1) + natashka(820, 740, 1.1, 1) + tonya_mad(1100, 840, 1.1, 1)
    b += poplar(1450, 720, 420) + glow(1250, 200, 400, "#fff4c8", .4)
    return b


def klavdiya_summons():
    b = wall("#4a3a44", "#3c2e38", "#2a1c24", 650) + window(1100, 140, 300, 300, ("#9ac0e0", "#e8e0c0"), rain=False, curtain="#6e2a34") + frame(180, 160, 220, 280, "#3a3a4a")
    b += table(640, 580, 520, 130, "#5a4a58") + "".join(cup(x, 576, .8) for x in (520, 760)) + samovar(900, 572, .9)
    b += klavdiya(980, 810, 1.7, -1, arm=[(30, 60), (70, 40)]) + maid(420, 820, 1.5, 1, arm=[(10, 70), (16, 110)], arm2=[(10, 70), (16, 110)])
    return b


def hair_pulled():
    b = wall("#4a3a44", "#3c2e38", "#2a1c24", 650) + window(1180, 140, 280, 300, ("#9ac0e0", "#e8e0c0"), rain=False, curtain=None) + glow(700, 400, 700, "#ffb860", .2)
    b += klavdiya(1000, 810, 1.9, -1, arm=[(30, 40), (-20, 20)]) + maid(560, 800, 1.5, 1, tilt=8, arm=[(20, 20), (30, -40)]) + path("M560 460 q-30 20 -20 60", "none", "#6a4a2a", 6, op(.6))
    b += path("M300 900 L520 900 L480 780 L340 780 Z", "#00000040") + rect(300, 700, 120, 20, "#3a2618") + ell(230, 720, 30, 10, "#cfd6e4")
    return b


def soshki_hut():
    b = sky("dusk", 500) + hill(500, "#2a3a2a", 8, 14) + vgrad(0, 520, W, 380, "#3a4a30", "#1a2418")
    b += hut(700, 700, 2.2, True) + glow(820, 600, 400, "#ffc060", .3) + birch(260, 780, 480, "#6a8a48") + birch(1400, 790, 440, "#6a8a48") + tufts(3, 760, 880, 20, "#8a9a50")
    b += natashka(1100, 860, 1.3, -1) + yevsey(1260, 860, 1.2, -1) + path("M820 760 q40 -80 100 -150", "none", "#d8d0c0", 18, op(.15))
    return b


def marina_sings():
    b = wall("#3a2c22", "#2c2018", "#1a100c", 660) + window(1100, 140, 300, 300, ("#2a2a58", "#6a70b0"), rain=False, curtain=None) + stove(240, 680, 1.4) + glow(700, 420, 700, "#ffb860", .25)
    b += lamp(760, 570, .9, "#a8503c") + table(760, 580, 400, 120, "#5a3e28") + marina(980, 820, 1.9, -1, arm=[(20, 60), (40, 90)])
    b += child(520, 840, 1.4, 1) + child(400, 850, 1.3, 1, col="#4a6a8a", hair="#7a5a38") + path("M1130 480 q20 -40 50 -20 q20 -30 50 0", "none", "#f0e0b0", 3, op(.4))
    return b


def gervaska_farewell():
    b = sky("dawn", 500) + hill(500, "#6a7a58", 2, 12) + vgrad(0, 520, W, 380, "#7a8a50", "#4a5a30") + path("M500 900 C700 760 900 640 1100 540 L1160 540 C1160 640 1300 760 1400 900 Z", "#9a8a58")
    b += gervaska(560, 830, 1.8, 1, arm=[(10, 70), (16, 112)]) + gervaska(0, 0, 0.001, 1) + "".join(g(rect(-3, -90, 6, 90, "#5a4228"), 980, 840, 1) for _ in range(1))
    b += g(rect(-12, -50, 24, 50, "#8a6a38") + path("M-12 -50 q12 -16 24 0", "#a88848"), 640, 780, 1.4) + natashka(1000, 840, 1.4, -1, arm=[(10, 60), (20, 96)]) + poplar(1450, 740, 420)
    return b


def pilgrims_rest():
    b = sky("gold", 480) + steppe(480, "#8a9a48", "#c8b060", 6, False) + willow(300, 700, 380, "#6a8a50") + "".join(path(f"M{x} 900 L{x+8} 800", "none", "#6a7a48", 4) for x in range(0, 1600, 40))
    b += "".join(g(man(0, 0, 1, 1, coat=c, hair="#a8a498", style="short", beard=("#b0aca0", 60), sit=True), x, 820, 1.0, f) for x, c, f in ((520, "#5a5a58", 1), (720, "#6a5a48", -1))) + natashka(900, 840, 1.2, -1)
    b += "".join(g(path("M0 0 L0 -140", "none", "#5a4228", 6) + circ(0, -146, 8, "#8a6a38"), x, 840, 1) for x in (440, 640)) + cart(1200, 830, 1.2, -1)
    return b


def dream_dwarf():
    b = starsky(21, 100, 560, "#080a1c", "#241a3a") + hill(560, "#10141c", 5, 14) + vgrad(0, 600, W, 300, "#141c18", "#080c0a") + glow(800, 520, 500, "#a090e0", .2)
    b += hut(1100, 760, 1.8, False) + g(ell(0, -50, 34, 56, "#6a5a8a") + circ(0, -126, 26, "#8a7aa8") + path("M-24 -138 L0 -190 L24 -138 Z", "#c84a4a") + circ(-9, -128, 3, "#f4d848") + circ(9, -128, 3, "#f4d848"), 560, 790, 2.2)
    b += g(ell(0, -50, 90, 50, "#e8e0d0") + circ(80, -66, 24, "#d8d0c0") + path("M92 -86 L100 -116 L106 -84 Z", "#8a8478") + rect(-60, -10, 12, 40, "#d8d0c0") + rect(40, -10, 12, 40, "#d8d0c0"), 900, 800, 1.0)
    b += natashka(260, 860, 1.5, 1, tilt=-6)
    return b


# ================================================================ VIII
def bodulya_cart_dust():
    b = sky("gold", 440) + steppe(440, "#9a9a50", "#d0b868", 14, False) + path("M0 840 C400 780 1000 800 1600 760 L1600 900 L0 900 Z", "#9a8458")
    b += cart(740, 840, 1.9, 1, True) + horse(340, 840, .95, 1, "#8a6a4a") + yevsey(960, 770, 1.3, 1) + natalya_old(850, 760, 1.2, 1, dress="#7a6a60")
    b += "".join(ell(80 + i * 90, 800 - (i % 3) * 20, 60, 24, "#e8d8a8", op(.28)) for i in range(7)) + glow(1300, 160, 420, "#fff4c8", .4)
    return b


def returning_to_the_house():
    b = sky("grey", 460) + hill(460, "#6a7a50", 3, 12) + vgrad(0, 490, W, 410, "#6a7a48", "#3a4a2c") + manor(780, 700, 2.3, False, True) + willow(220, 720, 340, "#5a6a48") + willow(1420, 730, 320, "#5a6a48")
    b += "".join(path(f"M{x} 720 q10 -40 40 -50", "none", "#5a6a3a", 6) for x in range(300, 1300, 90)) + natalya_old(1300, 880, 1.4, -1, arm=[(10, 60), (20, 96)]) + cart(220, 880, 1.0, 1)
    return b


def hall_memories():
    b = wall("#4a3a30", "#3c2e24", "#2a1c14", 650) + "".join(rect(x, 140, 150, 330, "#d8d0b8", 4) + rect(x + 10, 150, 130, 310, "#8aa0b0") for x in (150, 1300)) + glow(800, 420, 800, "#ffe0a0", .3)
    b += "".join(lamp(x, 400, .6, "#c8803c") for x in (560, 1040)) + table(800, 660, 700, 140, "#6a4a30") + piano(1160, 760, 1.2) + rug(800, 840, 500)
    b += "".join(g(woman(0, 0, 1, 1, dress=c, style="bun", hair=h), x, 840, s, f).replace('opacity', 'opacity') for x, c, h, s, f in ((420, "#e8d8b8", "#4a3a2a", 1.2, 1), (640, "#d8a8b8", "#2a2018", 1.2, 1))) + "".join(g(man(0, 0, 1, 1, coat="#34483c"), x, 840, 1.2, -1) for x in (980,))
    b += rect(0, 0, W, H, "#e8d8b0", 0, op(.08))
    return b


def nursery_song():
    b = wall("#4a3a30", "#3c2e24", "#2a1c14", 660) + window(1100, 140, 300, 300, ("#2a2a58", "#8a90c8"), rain=False, curtain=None) + glow(500, 460, 700, "#ffb860", .25) + lamp(500, 570, .8, "#a8503c") + table(500, 580, 340, 110, "#5a3e28")
    b += rect(980, 620, 280, 60, "#c8b8a8", 8) + rect(980, 560, 28, 130, "#8a6a4a") + rect(1240, 560, 28, 130, "#8a6a4a") + ell(1120, 620, 100, 26, "#e8e0d0") + child(1130, 620, 1.1, 1, col="#d8b8c8")
    b += nurse(760, 850, 1.7, 1, arm=[(20, 60), (60, 70)]) + path("M860 480 q20 -40 50 -20 q20 -30 50 0", "none", "#f0e0b0", 3, op(.4))
    return b


def klim_arrives():
    b = sky("dusk", 480) + hill(480, "#2a3a2a", 2, 12) + vgrad(0, 500, W, 400, "#4a5a38", "#202c1c") + path("M600 900 C760 740 840 620 880 540 L940 540 C980 640 1180 760 1400 900 Z", "#7a6a48") + manor(1100, 580, 1.0, True, True)
    b += klim(760, 820, 1.6, 1, arm=[(14, 60), (22, 110)]) + g(line(0, 0, 4, -280, "#5a4228", 8), 900, 820, 1.0) + g(rect(-40, -60, 80, 60, "#6a5a48", 8) + rect(-40, -60, 80, 12, "#4a3e30"), 600, 830, 1.1)
    b += natalya_old(1280, 880, 1.2, -1) + hen(1000, 880, 1.2)
    return b


def klim_spell_in_the_dark():
    b = rect(0, 0, W, H, "#0c0a10") + glow(800, 520, 700, "#ffb860", .25)
    b += g(rect(-4, -70, 8, 70, "#3a2a1c") + path("M0 -100 C14 -80 8 -72 0 -70 C-8 -72 -12 -84 0 -100 Z", "#ffd04a"), 800, 760, 1.5)
    b += klim(800, 900, 2.1, 1, arm=[(20, 70), (60, 20)]) + "".join(circ(300 + i * 70, 260 + (i * 53 % 200), 2, "#f4efe0", op(.5)) for i in range(15))
    b += child(280, 860, 1.4, 1) + child(1260, 860, 1.4, -1, col="#4a6a8a", hair="#7a5a38") + path("M300 200 C500 140 800 180 1300 140", "none", "#6a50a0", 3, op(.4))
    return b


def letter_from_the_crimea():
    b = sky("day", 460) + sea(380, 560, cols=("#4a98c8", "#2a6a98"), seed=6) + path("M0 540 C400 500 800 560 1600 520 L1600 900 L0 900 Z", "#7a8a58") + vgrad(0, 600, W, 300, "#7a8a58", "#3a4a2c")
    b += cypress(250, 760, 340) + cypress(1350, 780, 380) + dacha(1000, 720, 1.0, False) + sail(500, 440, .6)
    b += g(rect(-60, -80, 120, 80, "#f2ecda", 2) + "".join(line(-44, -62 + i * 14, 44, -62 + i * 14, "#8a7a68", 2) for i in range(4)) + rect(30, -76, 16, 16, "#b8343a"), 640, 880, 1.8)
    b += natalya_old(300, 880, 1.3, 1)
    return b


def dronya_the_fool():
    b = sky("day", 440) + steppe(440, "#8a9a48", "#c8b060", 5) + path("M0 850 C400 800 1000 820 1600 790 L1600 900 L0 900 Z", "#8a7448")
    b += fool(760, 850, 1.7, 1, arm=[(30, 40), (70, 0)], arm2=[(-30, 50), (-40, 90)]) + "".join(g(path("M0 0 L-8 -70 M0 0 L10 -70 M0 -30 L0 -90", "none", "#c8b060", 4), 900 + i * 40, 840, 1.1) for i in range(4))
    b += hen(500, 880, 1.4) + hen(1100, 880, 1.2, -1) + child(1300, 860, 1.3, -1) + hut(260, 580, .55)
    return b


def timosha():
    b = wall("#4a3a2c", "#3c2e22", "#2a1c14", 660) + window(1100, 140, 300, 300, ("#9ac0e0", "#e8e0c0"), rain=False, curtain=None) + icon_corner(200, 560, 1.4)
    b += stove(1250, 700, 1.3) + g(man(0, 0, 1, 1, coat="#5a5248", hair="#a8a498", style="short", beard=("#b0aca0", 60), sit=True, seat="#4a2e1c", arm=[(26, 60), (50, 90)]), 700, 800, 1.7)
    b += g(line(0, 0, 60, -200, "#5a4228", 8) + path("M60 -200 q40 -20 60 20", "none", "#5a4228", 6), 920, 820, 1) + child(1000, 860, 1.3, -1)
    return b


def storm_and_icons():
    b = sky("storm", 500) + lightning(300, 0, 440) + hill(500, "#1c2a24", 6, 20) + vgrad(0, 520, W, 380, "#243428", "#0e160e") + rain(7, 260, .6)
    b += manor(1000, 700, 1.8, True, True) + glow(1000, 600, 500, "#ffc060", .2)
    b += g(icon_mercurius(0, 0, 1.0, False), 300, 860, 1.0) + natalya_old(560, 870, 1.5, 1, arm=[(30, 40), (60, 20)]) + child(700, 880, 1.2, 1)
    return b


# ================================================================ IX
def yushka_the_monk():
    b = sky("gold", 480) + steppe(480, "#8a9a48", "#c8b060", 11, False) + path("M300 900 C600 740 700 620 780 540 L850 540 C900 640 1100 760 1400 900 Z", "#9a8a58")
    b += yushka(760, 860, 1.8, 1, arm=[(14, 60), (22, 110)]) + g(line(0, 0, 4, -290, "#5a4228", 8), 900, 860, 1.0) + g(path("M-40 0 L-30 -80 L30 -80 L40 0 Z", "#6a5a48"), 620, 860, 1.0) + willow(1380, 700, 360)
    b += "".join(path(f"M{x} 520 q{20} -20 40 0", "none", "#40403a", 3) for x in (200, 300, 420))
    return b


def yushka_in_the_entry():
    b = wall("#3a2c22", "#2c2018", "#1a100c", 680) + glow(800, 420, 700, "#ffb860", .2) + bench(300, 800, 380) + g(rect(-60, -100, 120, 100, "#5a4a38", 6) + rect(-60, -100, 120, 14, "#3a2e22"), 1280, 880, 1.2)
    b += yushka(760, 880, 2.0, 1, arm=[(20, 60), (50, 30)]) + child(1060, 880, 1.7, -1, col="#d8b8c8", hair="#5a3a2a") + g(rect(-4, -70, 8, 70, "#3a2a1c") + circ(0, -78, 7, "#ffd890") + glow(0, -78, 120, "#ffc060", .5), 1000, 780, 1.4)
    return b


def corridor_night():
    b = rect(0, 0, W, H, "#0e0a0c") + path("M500 900 L560 160 L1040 160 L1100 900 Z", "#2a1c18") + rect(640, 200, 320, 600, "#140c0a") + glow(800, 300, 500, "#ffb860", .12)
    b += rect(740, 220, 120, 560, "#3a2418") + circ(836, 500, 6, "#c8a050") + path("M0 900 L500 900 L560 160 L0 0 Z", "#1a100e") + path("M1600 900 L1100 900 L1040 160 L1600 0 Z", "#1a100e")
    b += g(path("M0 0 L-60 -20 L-70 -90 L70 -90 L60 -20 Z", "#00000080") + ell(0, -118, 28, 34, "#00000080"), 640, 880, 2.2) + natashka(1240, 880, 1.3, -1, arm=[(30, 30), (40, -30)])
    return b


def night_of_lightning():
    b = sky("storm", 560) + lightning(900, 0, 520) + lightning(300, 0, 330, "#d8d0ff") + hill(560, "#10181a", 4, 20) + vgrad(0, 580, W, 320, "#1c2a22", "#080e0a") + rain(11, 280, .6)
    b += manor(800, 720, 2.2, True, True) + glow(800, 600, 500, "#ffe8a0", .15) + tonya_mad(260, 880, 1.4, 1, arm=[(40, 20), (70, -30)]) + gervaska(1420, 880, 1.2, -1)
    return b


def house_on_fire():
    b = starsky(31, 120, 520, "#14080c", "#3a1418") + glow(800, 520, 1100, "#ff7a2a", .45) + hill(520, "#1c0c0c", 3, 16) + vgrad(0, 560, W, 340, "#2a1810", "#0e0806")
    b += manor(800, 720, 2.3, False, True) + "".join(path(f"M{x} 560 C{x-40} 460 {x+30} 380 {x} 300 C{x+60} 400 {x+90} 480 {x+40} 560 Z", c) for x, c in ((560, "#ff7a2a"), (720, "#ffa83a"), (900, "#ff5a1a"), (1060, "#ff7a2a"))) + "".join(path(f"M{x} 560 C{x-16} 500 {x+10} 450 {x} 410 C{x+24} 460 {x+30} 510 {x+14} 560 Z", "#ffd84a") for x in (600, 760, 940))
    b += "".join(ell(500 + i * 120, 220 - (i % 3) * 40, 120, 50, "#3a2a2a", op(.5)) for i in range(7)) + g(natalya_old(0, 0, 1, 1), 300, 880, 1.3) + "".join(circ(100 + i * 130, 120 + (i * 61 % 300), 3, "#ffb04a", op(.7)) for i in range(12))
    return b


def pilgrimage_to_voronezh():
    b = sky("winter", 460) + snowfield(460) + path("M0 760 C400 700 1000 720 1600 680 L1600 840 L0 900 Z", "#c8ced8") + birch(220, 700, 400, bare=True) + birch(1450, 690, 380, bare=True)
    b += cart(900, 830, 1.5, 1, True) + horse(560, 830, .9, 1, "#7a5a40") + natalya_old(1100, 820, 1.2, 1, dress="#5a5048") + yevsey(1260, 830, 1.1, 1, coat="#6a6458") + "".join(circ(100 + i * 110, 80 + (i * 47 % 300), 3, "#ffffff", op(.7)) for i in range(14))
    return b


def dead_horses():
    b = sky("winter", 480) + snowfield(480) + hut(1180, 600, .7, snow=True) + birch(250, 720, 420, bare=True)
    b += g(ell(0, -40, 100, 34, "#6a4a34") + path("M80 -44 L130 -70 L140 -50 L90 -30 Z", "#6a4a34") + "".join(line(a, -20, a + 40, 10, "#5a3e2a", 10) for a in (-70, -30, 30, 60)), 640, 810, 1.5) + g(ell(0, -30, 80, 28, "#c8c0b0") + path("M60 -34 L100 -52 L106 -34 L66 -20 Z", "#c8c0b0") + "".join(line(a, -16, a + 36, 8, "#b0a898", 9) for a in (-50, -20, 24, 50)), 1000, 840, 1.3)
    b += natalya_old(300, 860, 1.4, 1, arm=[(10, 60), (20, 96)]) + "".join(g(path("M0 0 q8 -14 16 0 q8 -14 16 0", "none", "#303030", 3), 900 + i * 50, 200 + (i % 2) * 24, 1) for i in range(5)) + rect(0, 0, W, H, "#ffffff", 0, op(.05))
    return b


def sledge_in_the_fog():
    b = rect(0, 0, W, H, "#d4d8de") + vgrad(0, 0, W, H, "#c8ced6", "#e8eaee") + hill(560, "#dde1e7", 3, 10) + "".join(ell(200 + i * 220, 520 + (i % 3) * 80, 260, 60, "#ffffff", op(.4)) for i in range(7))
    b += sledge(760, 760, 1.8, 1) + horse(420, 790, .85, 1, "#6a4a38") + yevsey(820, 650, 1.0, 1, coat="#5a5248") + natalya_old(960, 680, 1.0, 1, dress="#6a5a54") + g(path("M0 0 L0 -280", "none", "#8a8078", 6), 1400, 800, 1) + birch(1300, 760, 360, bare=True)
    return b


def natalya_in_the_snow():
    b = sky("winter", 480) + snowfield(480) + birch(260, 700, 420, bare=True) + path("M1200 520 L1600 480 L1600 560 L1200 580 Z", "#a8b0bc", op(.5))
    b += natalya_old(900, 840, 1.9, 1, arm=[(10, 60), (20, 96)]) + "".join(circ(40 + i * 53, 40 + (i * 97 % 620), 3 + i % 3, "#ffffff", op(.75)) for i in range(30)) + path("M300 880 C500 860 700 880 840 870", "none", "#a8b0bc", 8, op(.6))
    return b


# ================================================================ X
def old_chest():
    b = wall("#3a2c22", "#2c2018", "#1a100c", 680) + window(1100, 140, 300, 300, ("#aeb8c4", "#d4dae0"), rain=False, curtain=None) + icon_corner(260, 580, 1.3) + glow(800, 520, 600, "#ffb860", .2)
    b += chest(800, 800, 2.2) + natalya_old(480, 860, 1.8, 1, arm=[(20, 60), (60, 70)]) + "".join(g(rect(-14, -2, 28, 6, "#d8d0c0") + rect(-10, -8, 20, 4, "#b8a888"), 700 + i * 60, 710 - i * 6, 1.2) for i in range(4)) + rect(1040, 680, 140, 14, "#b8343a")
    return b


def winter_hut_and_lamp():
    b = sky("night", 520) + snowfield(520) + hut(800, 690, 2.4, True, True) + glow(900, 560, 400, "#ffc060", .35) + birch(260, 760, 400, bare=True) + birch(1400, 760, 420, bare=True) + "".join(circ(40 + i * 61, 30 + (i * 79 % 520), 2.5, "#ffffff", op(.7)) for i in range(26))
    b += natalya_old(1200, 880, 1.2, -1) + path("M820 740 q40 -80 100 -150", "none", "#d8d0c0", 18, op(.15))
    return b


def cherkizovo_graveyard():
    b = sky("grey", 500) + snowfield(500).replace("#dfe4ea", "#c8cdd2") + "".join(g(rect(-4, -90, 8, 90, "#4a3e30") + rect(-28, -70, 56, 8, "#4a3e30") + ell(0, 4, 30, 8, "#e8ecf0"), x, y, s) for x, y, s in ((300, 700, 1.4), (520, 740, 1.2), (900, 690, 1.5), (1240, 730, 1.3), (1420, 800, 1.6)))
    b += g(rect(-40, -50, 80, 50, "#d8d0c0") + path("M-48 -50 L0 -96 L48 -50 Z", "#6a4a38") + rect(-6, -108, 12, 22, "#d8d0c0"), 1260, 560, 1.4) + birch(160, 760, 440, bare=True)
    b += natalya_old(720, 880, 1.7, 1, arm=[(10, 70), (-20, 72)], arm2=[(10, 70), (-20, 72)]) + "".join(circ(60 + i * 90, 60 + (i * 73 % 380), 3, "#ffffff", op(.7)) for i in range(14))
    return b


def old_white_nag():
    b = sky("winter", 480) + snowfield(480) + path("M0 700 C400 680 1000 700 1600 660 L1600 900 L0 900 Z", "#e4e8ee")
    b += horse(700, 800, 1.0, 1, "#e8e4dc") + natalya_old(1060, 840, 1.2, -1, dress="#6a5a54") + birch(1400, 700, 380, bare=True) + hut(260, 600, .6, True, True) + "".join(circ(40 + i * 71, 40 + (i * 83 % 420), 3, "#ffffff", op(.7)) for i in range(18))
    return b


# ================================================================ covers
def cover(lang="en"):
    S = 3000
    b = f'<rect width="{S}" height="{S}" fill="#1a1008"/>' + vgrad(0, 0, S, 2200, "#2a1830", "#7a3a3a", "#e8a050")
    r = R(301)
    b += "".join(circ(r.uniform(0, S), r.uniform(0, 900), r.uniform(2, 5), "#f4e8d8", op(f"{r.uniform(.3, .8):.2f}")) for _ in range(60))
    b += circ(2300, 1000, 190, "#f6dca0") + glow(2300, 1000, 800, "#f6c880", .3)
    b += path("M0 1900 C500 1840 1000 1900 1500 1860 C2000 1820 2500 1880 3000 1850 L3000 3000 L0 3000 Z", "#2a1a10") + vgrad(0, 2100, S, 900, "#2a1a10", "#0c0806")
    b += g(manor(0, 0, 1, True, True), 1500, 2250, 3.2) + glow(1500, 2000, 900, "#ffb860", .25)
    b += g(willow(0, 0, 340), 380, 2600, 3.0) + g(willow(0, 0, 300), 2640, 2640, 3.0) + g(poplar(0, 0, 420), 2200, 2400, 3.0) + "".join(g(tufts(i, 0, 40, 6, "#8a7a40"), 0, 2500 + i * 90, 1, 1) for i in range(1))
    b += g(natalya_old(0, 0, 1, 1, arm=[(10, 60), (20, 96)]), 1500, 3000, 3.3)
    if lang == "ru":
        a, t, sub = "ИВАН БУНИН", [("Суходол", 380)], ["ПОВЕСТЬ · 1911"]
    else:
        a, t, sub = "IVAN BUNIN", [("Sukhodol", 380)], ["A NOVELLA · 1911"]
    txt = f'<g font-family="Lora, Georgia, serif" text-anchor="middle"><text x="1500" y="250" font-size="110" letter-spacing="30" fill="{GOLD}">{a}</text>'
    y = 560
    for w, fs in t:
        txt += f'<text x="1500" y="{y}" font-size="{fs}" font-weight="700" fill="{CREAM}">{w}</text>'; y += fs + 10
    txt += f'<rect x="1270" y="{y}" width="460" height="6" fill="{GOLD}"/>'
    for k, w in enumerate(sub):
        txt += f'<text x="1500" y="{y + 130 + k * 120}" font-size="78" letter-spacing="14" fill="{CREAM}" opacity=".9">{w}</text>'
    return svg(b + txt + "</g>", S, S, False)


NAMES = {"01_natalya_questions": natalya_questions, "02_dinner_with_whips": dinner_with_whips, "03_father_guitar": father_guitar, "04_willow_hive_road": willow_hive_road, "05_peasants_kiss": peasants_kiss,
         "06_tonya_in_the_rye": tonya_in_the_rye, "07_manor_porches": manor_porches, "08_mercurius_icon": mercurius_icon, "09_balcony_butterfly": balcony_butterfly, "10_owl_in_the_barn": owl_in_the_barn,
         "12_natalya_prays": natalya_prays, "13_night_talk": night_talk, "14_estate_by_day": estate_by_day, "15_grandfather_gold": grandfather_gold, "17_thunder_scissors": thunder_scissors,
         "18_french_lessons": french_lessons, "19_barrel_down_the_hill": barrel_down_the_hill, "20_empty_house_storm": empty_house_storm, "21_gervaska_kneels": gervaska_kneels,
         "23_madeira_dinner": madeira_dinner, "24_mirror_in_the_bathhouse": mirror_in_the_bathhouse, "25_dung_cart": dung_cart, "26_square_and_cathedral": square_and_cathedral,
         "27_prison_windows": prison_windows, "28_tonya_polonaise": tonya_polonaise, "29_officer_in_the_troika": officer_in_the_troika, "30_stars_on_the_cart": stars_on_the_cart,
         "31_young_master": young_master, "32_grandfather_welcomes": grandfather_welcomes, "33_tonya_sobbing": tonya_sobbing, "34_gervaska_portrait": gervaska_portrait,
         "35_gervaska_asks_to_be_flogged": gervaska_asks_to_be_flogged, "36_kitchen_before_the_feast": kitchen_before_the_feast, "37_grandfather_complains": grandfather_complains,
         "38_candles_after_the_feast": candles_after_the_feast, "40_frost_morning": frost_morning, "41_shadow_on_the_floor": shadow_on_the_floor, "42_cart_home": cart_home,
         "43_klavdiya_summons": klavdiya_summons, "44_hair_pulled": hair_pulled, "45_soshki_hut": soshki_hut, "46_marina_sings": marina_sings, "47_gervaska_farewell": gervaska_farewell,
         "48_pilgrims_rest": pilgrims_rest, "49_dream_dwarf": dream_dwarf, "50_bodulya_cart_dust": bodulya_cart_dust, "51_returning_to_the_house": returning_to_the_house,
         "51b_hall_memories": hall_memories, "52_nursery_song": nursery_song, "53_klim_arrives": klim_arrives, "54_klim_spell_in_the_dark": klim_spell_in_the_dark,
         "55_letter_from_the_crimea": letter_from_the_crimea, "56_dronya_the_fool": dronya_the_fool, "57_timosha": timosha, "58_storm_and_icons": storm_and_icons,
         "59_yushka_the_monk": yushka_the_monk, "60_yushka_in_the_entry": yushka_in_the_entry, "60b_corridor_night": corridor_night, "61_night_of_lightning": night_of_lightning,
         "62_house_on_fire": house_on_fire, "63_pilgrimage_to_voronezh": pilgrimage_to_voronezh, "64_dead_horses": dead_horses, "65_sledge_in_the_fog": sledge_in_the_fog,
         "66_natalya_in_the_snow": natalya_in_the_snow, "68_the_old_chest": old_chest, "69_winter_hut_and_lamp": winter_hut_and_lamp, "70_cherkizovo_graveyard": cherkizovo_graveyard, "71_old_white_nag": old_white_nag}

if __name__ == "__main__":
    import sys
    os.makedirs("art", exist_ok=True)
    for n, fn in NAMES.items():
        if len(sys.argv) > 1 and n not in sys.argv[1:] and "covers" not in sys.argv:
            continue
        if len(sys.argv) > 1 and "covers" in sys.argv and n not in sys.argv[1:]:
            continue
        artlib._ids[0] = 0
        open(f"art/{n}.svg", "w").write(svg(fn()))
    if len(sys.argv) == 1 or "covers" in sys.argv:
        artlib._ids[0] = 0
        open("art/cover.svg", "w").write(cover("en"))
        artlib._ids[0] = 0
        open("art/cover_ru.svg", "w").write(cover("ru"))
    print(len(NAMES), "pictures + covers")

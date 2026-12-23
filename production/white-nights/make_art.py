#!/usr/bin/env python3
"""The illustrations of White Nights: art/*.svg (1600x900) and the two covers (3000x3000). Flat colour figures; the same few people look the same everywhere:
the Dreamer, 26, thin and pale, in a dark frock coat, brown hair, a knotty stick; Nastenka, 17, slim, black hair, a small yellow hat and a black mantilla (or a plain blue
house dress indoors); the old blind grandmother in dark violet with grey hair; deaf Fekla in a kerchief; the lodger, a young man in a dark blue coat; Matryona, the
Dreamer's old servant, in a kerchief and an apron. Run in this folder: it writes art/*.svg (render.py makes the PNGs)."""
import math, os
from artlib import *

YEL, MANT = "#e8b84a", "#26222e"


# ---------------------------------------------------------------- the people
def dreamer(x, y, s=1.0, flip=1, **k):
    k.setdefault("coat", "#34303e")
    return man(x, y, s, flip, hair=BROWN, style="short", wide=.88, **k)


def lodger(x, y, s=1.0, flip=1, **k):
    k.setdefault("coat", "#2c3a5c")
    return man(x, y, s, flip, hair="#c89a54", style="short", moust="#a07838", tall=1.04, wide=.95, **k)


def nast(x, y, s=1.0, flip=1, hat=True, house=False, sit=False, **k):
    """house=True: a plain blue dress and no hat (indoors)."""
    dress = "#4a6a9c" if house else MANT
    hy = -258 if sit else -290
    inner = woman(0, 0, 1, 1, dress=dress, hair="#1c1418", style="short", collar="#efe9dc", sit=sit, **k)
    if hat and not house:
        inner += path(f"M-24 {hy-4} C-24 {hy-44} 36 {hy-44} 34 {hy-6} Z", YEL) + ell(6, hy - 2, 40, 9, "#d8a43a") + path(f"M-20 {hy-8} L30 {hy-10}", "none", "#b8803a", 4)
    return g(inner, x, y, s, flip)


def grandmother(x, y, s=1.0, flip=1, **k):
    k.setdefault("dress", "#5a4466")
    return woman(x, y, s, flip, hair="#c8c4c8", style="bun", wide=1.2, collar="#e8e2d8", **k)


def fekla(x, y, s=1.0, flip=1, **k):
    k.setdefault("dress", "#7a5a3a")
    return woman(x, y, s, flip, hair="#8a4a3a", style="scarf", wide=1.1, **k)


def matryona(x, y, s=1.0, flip=1, **k):
    k.setdefault("dress", "#5a4a3a")
    return woman(x, y, s, flip, hair="#5a5a6a", style="scarf", wide=1.15, collar="#d8d0c0", **k)


def oldman(x, y, s=1.0, flip=1, **k):
    k.setdefault("coat", "#4a4a52")
    return man(x, y, s, flip, hair="#d8d4d0", style="bald", wide=.9, **k)


def drunk(x, y, s=1.0, flip=1, **k):
    return man(x, y, s, flip, coat="#2a2630", hair="#6a5a4a", style="short", wide=1.2, tilt=8, **k)


def ghost(x, y, s=1.0, flip=1, col="#f0d8e8", o=.4):
    """a pale, half-seen figure of a dream"""
    return g(woman(0, 0, 1, 1, dress=col, hair="#f4e8d0", style="long"), x, y, s, flip, op(o))


# ---------------------------------------------------------------- things
def chair(x, y, s=1.0, col="#4a2e1c", flip=1):
    return g(rect(-40, -90, 80, 14, col, 5) + rect(-38, -76, 10, 76, col) + rect(28, -76, 10, 76, col) + rect(-42, -200, 12, 118, col, 5), x, y, s, flip)


def armchair(x, y, s=1.0, col="#6a3a40", flip=1):
    return g(rect(-70, -110, 140, 100, col, 18) + rect(-80, -190, 40, 190, col, 16) + rect(-86, -150, 30, 90, "#4a2830", 10) + rect(46, -150, 30, 90, "#4a2830", 10) + rect(-60, -230, 120, 130, col, 24) + rect(-56, -12, 14, 12, "#2a1a14") + rect(42, -12, 14, 12, "#2a1a14"), x, y, s, flip)


def desk(x, y, w=520, top="#4a2e1c"):
    b = rect(x - w / 2, y, w, 22, top, 4) + rect(x - w / 2 + 20, y + 22, 26, 150, top) + rect(x + w / 2 - 46, y + 22, 26, 150, top) + rect(x - w / 2 + 46, y + 22, w - 92, 60, "#3a2216")
    return b + rect(x - w / 2 + 60, y - 6, 120, 8, "#efe6d2", 2)


def stove(x, y, s=1.0, fire=False):
    b = rect(-90, -330, 180, 330, "#d8cfba") + rect(-98, -340, 196, 18, "#c4b8a0", 3) + "".join(line(-90, -330 + i * 66, 90, -330 + i * 66, "#bfb39a", 3) for i in range(1, 5))
    b += rect(-34, -90, 68, 56, "#2a1a14", 5)
    if fire:
        b += glow(0, -60, 160, "#ff9a3a", .6) + path("M-18 -36 C-24 -60 -4 -66 0 -86 C14 -66 22 -52 14 -36 Z", "#ffb040")
    return g(b, x, y, s)


def bed(x, y, s=1.0, quilt="#6a2c34"):
    return g(rect(-180, -120, 360, 34, "#4a2e1c", 6) + rect(-190, -190, 16, 190, "#4a2e1c") + rect(174, -150, 16, 150, "#4a2e1c") + rect(-170, -150, 340, 70, "#e6dfcf", 14)
             + path("M-60 -140 C-20 -170 140 -170 170 -140 L170 -86 L-60 -86 Z", quilt) + ell(-120, -154, 52, 20, "#f4efe2"), x, y, s)


def book(x, y, s=1.0, col="#6a2c34", flip=1):
    return g(rect(-30, -14, 60, 14, col, 2) + rect(-28, -10, 56, 4, "#efe6d2"), x, y, s, flip)


def letter(x, y, s=1.0, rot=0, glow_=False):
    b = (glow(0, 0, 90, "#fff0c0", .6) if glow_ else "") + rect(-34, -22, 68, 44, "#f6efdc", 3) + path("M-34 -22 L0 4 L34 -22", "none", "#b8a888", 3) + circ(0, 4, 6, "#a8302c")
    return g(b, x, y, s, 1, f'transform="rotate({rot})"') if False else g(b, x, y, s)


def cobweb(x, y, s=1.0, o=.5):
    b = "".join(line(0, 0, 140 * math.cos(a), 140 * math.sin(a), "#d8d8e0", 2) for a in [k * math.pi / 8 for k in range(0, 5)])
    b += "".join(path(f"M{r*1:.0f} 0 Q{r*.9:.0f} {r*.7:.0f} {r*.71:.0f} {r*.71:.0f} Q{r*.4:.0f} {r*.9:.0f} 0 {r:.0f}", "none", "#d8d8e0", 2) for r in (40, 80, 120))
    return g(b, x, y, s, 1, op(o))


def bench(x, y, s=1.0, flip=1, col="#3a2a22"):
    return g(rect(-90, -80, 180, 16, col, 4) + rect(-90, -150, 180, 12, col, 4) + rect(-84, -138, 10, 60, col) + rect(74, -138, 10, 60, col) + rect(-76, -64, 12, 64, col) + rect(64, -64, 12, 64, col), x, y, s, flip)


def lamp_post(x, y, h=420, s=1.0, on=True, glow_r=300):
    b = rect(x - 7, y - h, 14, h, "#1c1c24") + rect(x - 16, y - 20, 32, 20, "#1c1c24") + rect(x - 14, y - h - 8, 28, 10, "#1c1c24") + path(f"M{x-22} {y-h-8} L{x+22} {y-h-8} L{x+14} {y-h-52} L{x-14} {y-h-52} Z", "#fff0b8" if on else "#8a8a90") + path(f"M{x-26} {y-h-52} L{x} {y-h-76} L{x+26} {y-h-52} Z", "#1c1c24")
    return (glow(x, y - h - 30, glow_r, "#ffd88a", .5) if on else "") + b


def railing(y, x0=0, x1=W, top=70, col="#1c1c24"):
    """iron railing standing on a parapet at y"""
    b = rect(x0, y - 6, x1 - x0, 8, col) + rect(x0, y - top, x1 - x0, 7, col)
    for xx in range(x0 + 20, x1, 52):
        b += rect(xx, y - top, 6, top, col) + circ(xx + 3, y - top - 3, 6, col)
    return b


def parapet(y=700, h=60):
    return rect(0, y, W, h, "#6a6a72") + rect(0, y, W, 10, "#8a8a92") + "".join(line(x, y + 10, x, y + h, "#55555e", 2) for x in range(60, W, 120)) + line(0, y + h / 2, W, y + h / 2, "#55555e", 2)


def pavement(y=760):
    b = vgrad(0, y, W, H - y, "#5a5a62", "#2e2e38")
    b += "".join(line(0 + k * 40 - 400, H, 800 + (k * 40 - 400) * .5 - 0, y, "#00000030", 2) for k in range(0, 40))
    b += "".join(line(0, y + 30 + k * 22, W, y + 30 + k * 22, "#00000028", 2) for k in range(7))
    return b


def sky(kind="white", h=540):
    cols = {"white": ("#27456a", "#7fa3b8", "#f3dfb0"), "dusk": ("#4a4c7e", "#c68a86", "#f4c892"), "day": ("#8fb4d4", "#c8dce4", "#f0ecd8"), "grey": ("#7c848e", "#a8aeb4", "#c8c8c4"),
            "night": ("#10152a", "#232c50", "#4a4a6e"), "dawn": ("#6a7ea0", "#d8b0a0", "#f8dca8"), "gold": ("#e8a85a", "#f4d088", "#fbeec4"), "rain": ("#5c646e", "#7c828a", "#9a9ea0")}[kind]
    b = vgrad(0, 0, W, h, *cols)
    if kind in ("night", "white"):
        r = R(5 if kind == "night" else 6)
        b += "".join(circ(r.uniform(0, W), r.uniform(0, h * (.8 if kind == "night" else .5)), r.uniform(1, 2.4), "#fff", op(f"{r.uniform(.3, .95):.2f}")) for _ in range(90 if kind == "night" else 30))
    return b


def moon(x, y, r=60, o=1):
    return glow(x, y, r * 5, "#f6ecc8", .35 * o) + circ(x, y, r, "#f6f0d8") + circ(x - r * .3, y - r * .1, r * .18, "#e0d8bc") + circ(x + r * .25, y + r * .3, r * .12, "#e0d8bc")


def clouds(seed, n=5, y0=60, y1=300, col="#e8e0d4", o=.5, W_=W):
    r = R(seed)
    b = ""
    for _ in range(n):
        x, y, w = r.uniform(0, W_), r.uniform(y0, y1), r.uniform(160, 340)
        b += ell(x, y, w, w * .12, col, op(o)) + ell(x + w * .3, y - w * .06, w * .55, w * .1, col, op(o))
    return b


def skyline(y, seed, tones=("#3a3a50", "#44445c", "#33334a"), lit=.3, x0=0, x1=W, hmin=120, hmax=300, spires=True):
    r = R(seed)
    b, x = "", x0 - 40
    while x < x1:
        w, h = r.uniform(90, 190), r.uniform(hmin, hmax)
        c = r.choice(tones)
        b += rect(x, y - h, w, h + 6, c)
        if spires and r.random() < .13:
            b += path(f"M{x+w*.3:.0f} {y-h} L{x+w*.5:.0f} {y-h-110} L{x+w*.7:.0f} {y-h} Z", "#c8a850" if r.random() < .5 else c)
        elif r.random() < .35:
            b += rect(x - 4, y - h - 8, w + 8, 10, "#00000030")
        for wy in range(int(y - h + 24), int(y - 20), 34):
            for wx in range(int(x + 12), int(x + w - 18), 30):
                if r.random() < lit:
                    b += rect(wx, wy, 14, 20, "#ffd88a", 2) + glow(wx + 7, wy + 10, 24, "#ffd88a", .2)
                else:
                    b += rect(wx, wy, 14, 20, "#00000040", 2)
        x += w + r.uniform(-6, 10)
    return b


def water(y0=520, y1=700, tone=("#2c3c5c", "#54688a"), seed=3, lights=()):
    b = vgrad(0, y0, W, y1 - y0, *tone)
    r = R(seed)
    b += "".join(line(x, yy, x + r.uniform(60, 200), yy, "#ffffff", 2, op(f"{r.uniform(.08, .25):.2f}")) for x, yy in ((r.uniform(0, W), r.uniform(y0 + 10, y1 - 6)) for _ in range(40)))
    for lx in lights:
        b += "".join(line(lx - 16 + k * 3, y0 + 8 + k * 20, lx + 16 - k * 3, y0 + 8 + k * 20, "#ffd88a", 3, op(f"{.5 - k*.05:.2f}")) for k in range(8))
    return b


def canal(kind="white", seed=11, lamps=(300, 1200), far=True, lit=.3, tones=("#3a3a50", "#44445c", "#33334a")):
    """a night canal seen from the pavement: sky, far bank, water, parapet with railing, pavement, lamp posts"""
    b = sky(kind)
    b += (skyline(520, seed, tones, lit) if far else "") + water(520, 700, seed=seed, lights=lamps) + parapet(700) + railing(700) + pavement(760)
    for lx in lamps:
        b += lamp_post(lx, 760, 420, glow_r=320)
    return b


def street(kind="dusk", seed=21, lit=.2, ground="#6a6a72", tones=("#6a5a68", "#7a6a70", "#5a5a6e", "#8a7a6a")):
    b = sky(kind) + skyline(560, seed, tones, lit, hmin=200, hmax=380) + vgrad(0, 560, W, 340, ground, "#2e2e38")
    b += "".join(line(800 + (x - 800) * .12, 560, x, H, "#00000030", 3) for x in range(-800, 2400, 150))
    return b


def room(col="#4a6a58", stripe="#42604e", floor="#3a251c", fy=640, win=True, sky_kind="grey", curtain="#6e2a34", seed=5, rain_=False, wx=1060):
    b = wall(col, stripe, floor, fy)
    if win:
        b += window(wx, 110, 300, 340, {"grey": ("#8a929c", "#b8bcc0"), "rain": ("#6a727c", "#8c9298"), "white": ("#4a6a8a", "#c8d4d8"), "night": ("#1c2440", "#3a4468")}[sky_kind], rain=rain_, seed=seed, curtain=curtain, garden=False)
    return b


def notes(x, y, n=3, col="#f4e8c0", seed=1):
    r = R(seed)
    return "".join(g(circ(0, 0, 9, col) + rect(7, -34, 4, 34, col) + path("M11 -34 q18 4 14 22", "none", col, 4), x + k * r.uniform(40, 70), y - r.uniform(0, 70), 1, 1, op(.8)) for k in range(n))


def cart(x, y, s=1.0, flip=1, load=True):
    b = rect(-130, -50, 260, 24, "#6a4a2c", 4) + circ(-80, -4, 34, "#3a2a1c") + circ(80, -4, 34, "#3a2a1c") + circ(-80, -4, 12, "#6a4a2c") + circ(80, -4, 12, "#6a4a2c")
    if load:
        b += rect(-110, -130, 150, 80, "#8a5a38", 4) + rect(-30, -118, 130, 68, "#6a3a40", 8) + rect(-100, -190, 14, 60, "#4a2e1c") + rect(-30, -190, 14, 60, "#4a2e1c") + rect(-110, -196, 100, 8, "#4a2e1c")
        b += rect(30, -170, 60, 120, "#a8802a", 3) + circ(60, -194, 24, "#d8b86a")
    return g(b, x, y, s, flip)


def boat(x, y, s=1.0, flip=1, load=True):
    b = path("M-150 -20 L150 -20 L110 30 L-110 30 Z", "#5a3a28") + rect(-148, -26, 296, 8, "#3a2418")
    if load:
        b += rect(-100, -90, 90, 66, "#8a5a38", 4) + rect(0, -70, 70, 46, "#6a3a40", 6) + rect(-60, -130, 16, 44, "#4a2e1c") + circ(60, -86, 12, "#d8b86a")
    return g(b, x, y, s, flip)


def facade(x, y, w, h, col, win_col="#4a4a5a", rows=3, cols=4, door=True, roof=None, cornice="#ffffff30"):
    b = rect(x, y - h, w, h, col) + rect(x - 6, y - h - 10, w + 12, 14, cornice)
    if roof:
        b += path(f"M{x-10} {y-h-8} L{x+w/2} {y-h-70} L{x+w+10} {y-h-8} Z", roof)
    for r_ in range(rows):
        for c in range(cols):
            wx = x + (c + .5) * w / cols - 15
            wy = y - h + 28 + r_ * (h - 100) / max(1, rows)
            b += rect(wx, wy, 30, 46, win_col, 2) + line(wx + 15, wy, wx + 15, wy + 46, col, 3) + rect(wx - 4, wy + 46, 38, 6, "#00000030")
    if door:
        b += rect(x + w / 2 - 22, y - 80, 44, 80, "#4a3024", 3)
    return b


def mantel_arch(x, y, w, h, col="#4a4660"):
    return path(f"M{x} {y} L{x} {y-h+w/2} A{w/2} {w/2} 0 0 1 {x+w} {y-h+w/2} L{x+w} {y} Z", col)


# ================================================================= THE PICTURES
def p01_fontanka_old_man():
    b = sky("day") + skyline(500, 101, ("#c8b898", "#d8c8a8", "#b8a888", "#a89878"), .0, hmin=160, hmax=260, spires=False) + water(500, 690, ("#7a98b0", "#a8c0cc"), 3) + parapet(690) + railing(690) + vgrad(0, 750, W, 150, "#9a9a98", "#6a6a6a")
    b += "".join(line(0, 760 + k * 24, W, 760 + k * 24, "#00000020", 2) for k in range(6)) + clouds(7, 5, 60, 260, "#ffffff", .5)
    b += oldman(1120, 880, 1.65, -1, arm=[(30, 60), (80, 40)], arm2=[(-30, 70), (-60, 40)]) + line(1260, 880, 1296, 540, "#6a4a2c", 8) + circ(1298, 534, 12, GOLD)
    b += dreamer(520, 880, 1.65, 1, arm=[(40, 60), (70, 20)], arm2=[(-10, 80), (-20, 110)])
    b += path("M586 560 C600 540 630 540 640 556", "none", "#2a2430", 6) + path("M1100 540 q-30 -10 -40 20", "none", "#4a4a52", 5)
    return b


def p02_houses_speak():
    b = sky("day") + vgrad(0, 640, W, 260, "#8a8a84", "#5a5a58")
    cols = [("#c8b898", 70), ("#e8b8b8", 140), ("#b8c0a8", 70), ("#d8c8a0", 70)]
    x = 60
    for i, (c, _) in enumerate(cols):
        w = 330
        b += facade(x, 640, w, 460 + (i % 2) * 40, c, "#4a4a5a", 2, 2, door=False)
        # a face: two windows are the eyes, the door the mouth
        b += rect(x + w / 2 - 28, 560, 56, 70, "#4a3024", 28) if i != 1 else ""
        x += w + 10
    # the pale pink house is being painted yellow: scaffolding, painter, a bucket
    b += rect(410, 180, 340, 460, "#f0b8b8") + rect(410, 180, 170, 460, "#e8c050")
    b += "".join(rect(420 + k * 150, 260, 44, 76, "#4a4a5a") for k in range(2)) + "".join(rect(420 + k * 150, 400, 44, 76, "#4a4a5a") for k in range(2)) + rect(520, 540, 56, 100, "#4a3024", 28)
    b += "".join(rect(404 + k * 350, 150, 8, 500, "#6a4a2c") for k in range(2)) + rect(396, 380, 366, 10, "#8a5a38") + rect(396, 560, 366, 10, "#8a5a38")
    b += man(600, 380, .55, 1, coat="#e0d8c8", hair=DARK, style="bald", arm=[(60, 20), (110, 0)]) + rect(650, 360, 12, 70, "#e8c050") + rect(640, 350, 60, 24, "#e8c050", 3)
    b += dreamer(1300, 880, 1.5, -1, arm=[(40, 60), (70, 30)]) + g(path("M0 0 Q30 -30 60 0 Q30 -60 0 0", "#fff", "none"), 1180, 560, 1) if False else dreamer(1300, 880, 1.5, -1, arm=[(40, 60), (70, 30)])
    b += "".join(ell(x_, 310 + (k % 2) * 140, 18, 5, "#ffffff", op(.7)) for k, x_ in enumerate((120, 450, 800, 1130, 1450)))
    return b


def p03_empty_study():
    b = room("#4a6a58", "#42604e", seed=31, win=True, sky_kind="grey")
    b += cobweb(130, 20, 1.6, .6) + cobweb(1500, 20, 1.2, .5) + rug(700, 830, 560, "#4a3040") + stove(250, 640, 1.2, False)
    b += desk(700, 600, 500) + chair(520, 790, 1.2) + chair(950, 790, 1.2, flip=-1) + chair(1210, 830, 1.0)
    b += dreamer(690, 790, 1.5, 1, sit=True, seat="#4a2e1c", arm=[(40, 60), (70, 30)], arm2=[(20, 70), (50, 60)], tilt=-4) + matryona(1380, 880, 1.45, -1, arm=[(-30, 70), (-60, 90)], arm2=[(10, 60), (-10, 90)])
    b += rect(1060, 480, 300, 8, "#2a1a14") + "".join(path(f"M{1080 + k * 90} 700 l0 -26", "none", "#a8a8b0", 3) for k in range(3))
    return b


def p04_dacha_exodus():
    b = sky("day") + skyline(500, 41, ("#c8b898", "#d8c8a8", "#b8a888"), 0, hmin=150, hmax=240, spires=False) + water(500, 600, ("#7a98b0", "#a8c0cc"), 4) + vgrad(0, 600, W, 300, "#9a9484", "#6a6458")
    b += boat(1180, 612, .9, -1) + boat(1480, 600, .6, -1)
    b += cart(380, 800, 1.5, 1) + cart(980, 840, 1.7, 1)
    b += fekla(440, 700, .9, 1, sit=True) if False else ""
    b += woman(425, 560, .7, 1, dress="#7a5a3a", hair="#8a4a3a", style="scarf", sit=True)
    b += man(110, 880, 1.45, 1, coat="#6a4a3a", hair=GREY, style="short", arm=[(30, 60), (60, 80)]) + man(720, 880, 1.45, 1, coat="#4a5a6a", hair=DARK, style="short", arm=[(30, 60), (60, 80)])
    b += dreamer(1380, 890, 1.55, -1, arm=[(40, 60), (70, 40)], coat="#34303e") + path("M1300 640 q8 -16 20 -6", "none", "#34303e", 4)
    return b


def p05_town_gate_fields():
    b = sky("gold") + glow(1100, 520, 600, "#ffe8a0", .6) + hill(520, "#b0b878", 51, 18) + vgrad(0, 520, W, 380, "#8ab058", "#4a7a34") + path("M640 900 C700 760 760 640 790 520 L830 520 C900 640 1000 780 1180 900 Z", "#a89a78")
    b += tufts(52, 600, 880, 90, "#3e6a2e") + "".join(rect(40 + k * 60, 620 - k * 2, 30, 90, "#c8d8a0", 2, op(.5)) for k in range(3))
    b += rect(70, 380, 18, 330, "#d8d0c0") + rect(70, 380, 420, 14, "#d8d0c0") + "".join(rect(120 + k * 70, 380, 36, 14, "#c04a3c") for k in range(3)) + rect(480, 380, 18, 330, "#d8d0c0") + rect(40, 700, 110, 12, "#4a3a2a")
    b += g(horse(0, 0, .5, 1) + rect(-30, -140, 150, 20, "#2a1a10"), 1120, 640, .7, -1) + man(1130, 610, .45, 1, coat="#4a5a6a", hair=DARK, style="short", sit=True)
    b += dreamer(780, 890, 1.7, 1, tilt=-4, arm=[(30, 70), (60, 40)], arm2=[(-20, 70), (-10, 100)]) + line(970, 880, 1010, 640, "#6a4a2c", 8)
    b += "".join(path(f"M{1180 + k * 70} {430 - k * 14} q12 -14 24 0 q12 -14 24 0", "none", "#3a3a40", 3) for k in range(4))
    return b


def p08_girl_at_railing():
    b = canal("white", 81, lamps=(260, 1250)) + nast(780, 760, 1.7, -1, arm=[(30, 40), (60, 70)], arm2=[(40, 60), (70, 90)], tilt=6)
    b += dreamer(250, 880, 1.2, 1, arm=[(30, 70), (40, 40)]) + line(330, 870, 370, 640, "#6a4a2c", 7)
    b += path("M840 540 q8 20 4 40", "none", "#a8c8e8", 3, op(.7)) + circ(844, 590, 3, "#a8c8e8")
    return b


def p09_drunk_gentleman_stick():
    b = canal("white", 91, lamps=(200, 760, 1380), lit=.2) + nast(1100, 880, 1.55, 1, arm=[(30, 20), (60, 20)], arm2=[(-40, 70), (-70, 80)], tilt=-8)
    b += drunk(780, 880, 1.65, 1, arm=[(60, 40), (120, 20)], arm2=[(-20, 70), (-40, 40)]) + dreamer(350, 890, 1.65, 1, tilt=-6, arm=[(60, 40), (120, 0)], arm2=[(-30, 70), (-50, 50)]) + line(450, 770, 560, 600, "#6a4a2c", 9)
    b += path("M620 400 q20 -20 40 0", "none", "#fff", 4, op(.0)) + "".join(path(f"M{1200 + k * 30} {640 + k*10} l30 -4", "none", "#ffffff", 3, op(.4)) for k in range(3))
    return b


def p10_arm_in_arm_lamplight():
    b = canal("white", 101, lamps=(800,), lit=.15) + glow(800, 520, 520, "#ffd88a", .25)
    b += dreamer(690, 890, 1.75, 1, arm=[(30, 70), (70, 40)], arm2=[(60, 70), (90, 40)], tilt=-4) + nast(900, 890, 1.6, -1, arm=[(10, 70), (-30, 50)], arm2=[(-10, 70), (-10, 100)], tilt=4)
    return b


def p11_confession_under_lamp():
    b = canal("white", 111, lamps=(470, 1180), lit=.2) + glow(470, 520, 420, "#ffd88a", .22)
    b += dreamer(560, 890, 1.75, 1, arm=[(50, 70), (110, 50)], arm2=[(10, 80), (30, 110)], tilt=-4) + nast(920, 890, 1.65, -1, arm=[(10, 60), (-20, 80)], arm2=[(10, 70), (0, 100)])
    return b


def p11b_dream_romances():
    b = canal("white", 121, lamps=(700,), lit=.1) + glow(700, 520, 600, "#ffd88a", .22)
    b += ghost(1080, 880, 1.7, -1, "#f4d8e8", .4) + ghost(1350, 820, 1.2, -1, "#d8e4f4", .3) + ghost(400, 760, 1.1, 1, "#f4ecd0", .3) + ghost(1200, 700, .9, 1, "#e8d8f0", .25)
    b += dreamer(760, 890, 1.75, 1, arm=[(50, 50), (120, 20)], arm2=[(10, 80), (30, 110)], tilt=-4) + nast(600, 890, 1.6, 1, arm=[(10, 70), (30, 100)], arm2=[(-10, 70), (-10, 100)], tilt=-3)
    return b


def p12_parting_at_lane():
    b = sky("white") + skyline(520, 131, ("#3a3a50", "#44445c"), .3, hmin=260, hmax=420) + vgrad(0, 520, W, 380, "#4a4a58", "#2a2a34")
    b += rect(940, 100, 560, 800, "#4a4658") + rect(940, 100, 560, 14, "#33334a") + "".join(rect(980 + 100 * c, 160 + 160 * r_, 50, 90, "#ffd88a" if (r_ + c) % 3 == 0 else "#2a2a3a", 3) for r_ in range(4) for c in range(5))
    b += rect(700, 160, 240, 740, "#2a2a34") + path("M660 160 L840 90 L980 160 Z", "#33334a")
    b += lamp_post(700, 820, 440) + "".join(line(800 + (x - 800) * .3, 520, x, H, "#00000030", 3) for x in range(-600, 2400, 160))
    b += nast(1020, 880, 1.65, 1, arm=[(30, 20), (60, 10)], arm2=[(10, 70), (30, 100)], tilt=4) + dreamer(420, 890, 1.7, 1, arm=[(50, 60), (100, 20)], arm2=[(10, 80), (30, 110)], tilt=-3)
    return b


def p12b_dont_fall_in_love():
    b = canal("white", 141, lamps=(380, 1280), lit=.2)
    b += nast(960, 890, 1.65, -1, arm=[(10, 50), (-40, 10)], arm2=[(-30, 60), (-60, 20)]) + dreamer(580, 890, 1.75, 1, arm=[(60, 60), (110, 10)], arm2=[(10, 80), (30, 110)], tilt=-4)
    b += g(path("M0 0 L0 -38 M0 -38 q-4 -10 -10 -6 M-8 -26 l-12 -4", "none", "#efe9dc", 6), 800, 590, 1, 1)
    return b


def p13_walking_all_night():
    b = sky("dawn") + skyline(520, 151, ("#6a6a82", "#7a7a92", "#5a5a72"), .05, hmin=140, hmax=260) + water(520, 700, ("#6a7ea0", "#d8b8a0"), 7) + parapet(700) + railing(700) + pavement(760)
    b += glow(900, 500, 700, "#ffe0a8", .5) + moon(1300, 180, 36, .5)
    b += path("M300 700 C420 540 540 540 660 700", "none", "#4a4658", 22) + path("M280 700 L680 700", "none", "#4a4658", 18)
    b += dreamer(930, 890, 1.7, 1, tilt=-4, arm=[(30, 70), (60, 40)], arm2=[(-20, 70), (-10, 100)]) + lamp_post(300, 760, 420, on=False)
    return b


def p14_second_night_meeting():
    b = canal("white", 161, lamps=(300, 1240)) + nast(1000, 890, 1.65, -1, arm=[(40, 70), (50, 100)], arm2=[(20, 70), (40, 100)], tilt=4)
    b += dreamer(640, 890, 1.75, 1, arm=[(60, 70), (100, 90)], arm2=[(40, 70), (80, 100)], tilt=-3)
    return b


def p15_grandmother_pinned():
    b = room("#8a7058", "#7c6450", seed=171, win=False) + glow(800, 460, 700, "#ffc873", .3) + frame(200, 150, 190, 150, "#5a4a60") + frame(1300, 160, 150, 120, "#4a5a50")
    b += rug(800, 840, 680, "#5a2a3c") + armchair(560, 800, 1.4) + grandmother(560, 790, 1.4, 1, sit=True, arm=[(30, 70), (60, 80)], arm2=[(30, 60), (60, 80)])
    b += chair(930, 800, 1.2, flip=-1) + nast(930, 800, 1.35, -1, house=True, sit=True, arm=[(-20, 60), (-50, 80)], arm2=[(-10, 60), (-30, 90)])
    b += line(640, 590, 840, 560, "#e8c050", 4) + circ(840, 560, 7, "#e8c050") + lamp(1220, 700, 1.0) + rect(1100, 700, 250, 16, "#4a2e1c", 4) + rect(1120, 716, 16, 120, "#4a2e1c") + rect(1320, 716, 16, 120, "#4a2e1c")
    return b


def p16_bench_by_the_canal():
    b = canal("white", 181, lamps=(260, 1350)) + bench(800, 830, 2.3)
    b += dreamer(690, 800, 1.6, 1, sit=True, arm=[(50, 60), (90, 40)], arm2=[(10, 80), (30, 100)]) + nast(900, 800, 1.5, -1, sit=True, arm=[(-30, 70), (-50, 90)], arm2=[(-10, 70), (-20, 100)], tilt=3)
    return b


def p18_dreamers_corner():
    b = room("#4a6a58", "#42604e", seed=191, win=True, sky_kind="grey") + cobweb(110, 20, 1.8, .6) + cobweb(1180, 20, 1.2, .5) + stove(260, 640, 1.25, False) + rug(700, 830, 540, "#3a3040")
    b += desk(700, 600, 480) + chair(930, 790, 1.2, flip=-1) + lamp(560, 600, .8, halo=True) + dreamer(560, 800, 1.5, 1, sit=True, seat="#4a2e1c", tilt=-6, arm=[(40, 60), (70, 40)], arm2=[(20, 80), (50, 70)])
    b += "".join(path(f"M{1100 + k * 40} {400 - k * 22} q-20 -30 0 -50 q20 -20 0 -40", "none", "#c8c8d8", 3, op(.4)) for k in range(3))
    return b


def p18c_visitor_flees():
    b = room("#4a6a58", "#42604e", seed=201, win=True, sky_kind="grey") + cobweb(110, 20, 1.6, .5) + stove(1420, 640, 1.0, False) + rug(700, 830, 560, "#3a3040")
    b += table(560, 600, 320, 190, "#8a6a4a") + chair(300, 800, 1.2) + dreamer(380, 890, 1.6, 1, tilt=-8, arm=[(60, 40), (110, 10)], arm2=[(10, 80), (30, 110)])
    b += man(780, 890, 1.6, 1, coat="#5a4a3a", hair="#3a2a1a", style="short", arm=[(-30, 50), (-80, 10)], arm2=[(40, 60), (70, 40)], tilt=-5) + path("M880 600 q60 -24 120 0 l-14 26 l-92 0 Z", "#2a2630")
    b += g(ell(0, -22, 26, 18, "#8a8a92") + circ(24, -32, 12, "#8a8a92") + path("M20 -42 l4 -12 l4 12 Z M32 -42 l4 -12 l4 12 Z", "#8a8a92"), 1150, 900, 1.2)
    return b


def table(x, y, w, h=170, cloth="#e9e2d0"):
    return path(f"M{x-w/2} {y} L{x+w/2} {y} L{x+w/2+16} {y+h*.62:.0f} Q{x} {y+h*.8:.0f} {x-w/2-16} {y+h*.62:.0f} Z", cloth) + ell(x, y, w / 2, 20, "#f6f1e4") + rect(x - w * .38, y + h * .66, 16, h * .34, "#2a1a14") + rect(x + w * .36, y + h * .66, 16, h * .34, "#2a1a14")


def p18b_tell_it_less_beautifully():
    b = canal("white", 211, lamps=(300, 1320)) + bench(800, 830, 2.3)
    b += dreamer(700, 800, 1.6, 1, sit=True, arm=[(60, 40), (110, 0)], arm2=[(10, 80), (30, 100)], tilt=-3) + nast(930, 800, 1.5, -1, sit=True, arm=[(-30, 60), (-50, 40)], arm2=[(-10, 70), (-20, 100)], tilt=6)
    return b


def p19_dusk_walk_dreaming():
    b = sky("dusk") + skyline(540, 221, ("#7a6a78", "#8a7a82", "#6a6a80"), .12, hmin=140, hmax=260) + water(540, 700, ("#6a5a7a", "#d8a890"), 9) + parapet(700) + railing(700) + pavement(760)
    b += glow(900, 480, 700, "#ffc890", .5) + "".join(path(f"M{40 + k * 130} 40 C{80 + k * 130} 160 {10 + k * 130} 280 {70 + k * 130} 420", "none", "#ffd88a", 2, op(.45)) for k in range(12))
    b += "".join(path(f"M0 {80 + k * 46} Q400 {20 + k * 46} 800 {80 + k * 46} T1600 {80 + k * 46}", "none", "#ffe8b0", 2, op(.3)) for k in range(6))
    b += dreamer(820, 890, 1.75, 1, tilt=-8, arm=[(40, 60), (90, 40)], arm2=[(-10, 80), (-30, 110)])
    return b


def p20_lost_old_lady():
    b = street("dusk", 231, .15)
    b += woman(1000, 890, 1.55, -1, dress="#3a3a4a", hair="#d8d4d8", style="bun", wide=1.15, arm=[(-40, 60), (-80, 40)]) + path("M920 470 q40 -34 80 0 l-8 18 l-64 0 Z", "#4a4a5a")
    b += dreamer(600, 890, 1.7, 1, tilt=-6, arm=[(40, 60), (80, 30)], arm2=[(-10, 80), (-20, 110)]) + child(1400, 880, 1.9, -1, "#a8484a", "#4a2a1a") + path("M1330 580 q16 -14 30 0", "none", "#4a2a1a", 3)
    return b


def p21_evening_room_matryona():
    b = room("#3a4a48", "#33403e", seed=241, win=True, sky_kind="night") + rect(0, 0, W, H, "#0a0a18", 0, op(.35)) + rug(700, 830, 560, "#3a2a3a") + glow(900, 640, 520, "#ffc873", .32)
    b += rect(1280, 120, 300, 560, "#2a2420") + glow(1430, 520, 360, "#ff9a3a", .45) + matryona(1450, 880, 1.5, -1, arm=[(-30, 70), (-60, 90)], arm2=[(10, 70), (-10, 100)]) + circ(1350, 640, 28, "#8a5a38")
    b += armchair(640, 860, 1.5, "#5a3040") + dreamer(660, 820, 1.4, 1, sit=True, arm=[(40, 70), (70, 60)], arm2=[(30, 70), (60, 80)], tilt=-12) + book(840, 880, 1.2) + line(720, 640, 780, 600, "#c8b8a0", 4) + "".join(circ(790 + k * 10, 590 - k * 26, 5 + k * 2, "#c8c8d0", op(.35)) for k in range(4))
    return b


def medallion(x, y, r, inner, col="#ffd88a"):
    return circ(x, y, r + 10, col, op(.35)) + circ(x, y, r, "#2a2448") + f'<g transform="translate({x} {y})">{inner}</g>' + circ(x, y, r, "none", f'stroke="{col}" stroke-width="5"')


def p22_dream_pageant():
    b = vgrad(0, 0, W, H, "#1a1838", "#3a2a5a", "#5a3a5a") + glow(800, 420, 800, "#ffc890", .2)
    r = R(7)
    b += "".join(circ(r.uniform(0, W), r.uniform(0, H), r.uniform(1, 3), "#fff", op(f"{r.uniform(.2, .8):.2f}")) for _ in range(80))
    b += medallion(300, 260, 130, path("M-60 40 L-60 -20 L-30 -50 L0 -20 L30 -50 L60 -20 L60 40 Z", "#c8b8a0") + path("M-10 -60 Q0 -110 10 -60", "none", "#e8c050", 8))
    b += medallion(800, 200, 130, path("M-70 30 C-60 -60 60 -60 70 30", "none", "#78c070", 12) + circ(0, -10, 28, "#e4b89a") + path("M-34 -26 C-20 -70 20 -70 34 -26", "none", "#78c070", 10))
    b += medallion(1300, 260, 130, path("M-70 40 L0 -70 L70 40 Z", "#c04a3c") + circ(0, 10, 26, "#f4e8d0") + rect(-6, -30, 12, 40, "#f4e8d0"))
    b += medallion(560, 560, 110, path("M-60 40 L60 -40 M-60 -40 L60 40", "none", "#c8ccd8", 12) + circ(0, 0, 18, "#e8c050"))
    b += medallion(1040, 560, 110, rect(-50, -20, 100, 60, "#e8c8a0", 8) + path("M-50 -20 L0 -62 L50 -20 Z", "#8a3a38") + rect(-10, 4, 20, 36, "#4a3024"))
    b += dreamer(800, 890, 1.35, 1, tilt=-6, arm=[(30, 60), (60, 30)], arm2=[(20, 80), (40, 110)], coat="#34303e")
    b += ghost(250, 800, 1.2, 1, "#f4d8e8", .3) + ghost(1370, 800, 1.2, -1, "#d8e4f4", .3)
    return b


def p23_dream_garden():
    b = sky("dusk") + hill(500, "#4a5a48", 251, 20) + vgrad(0, 500, W, 400, "#3a4a34", "#1c2a1c") + tufts(252, 580, 880, 120, "#2e4a28") + path("M800 900 C780 780 820 680 760 560", "none", "#6a7a58", 120, op(.6))
    b += "".join(tree(x, 620, h, trunk="#2a2018", leaf=("#2e4a34", "#3a5a3a", "#264030"), seed=260 + i) for i, (x, h) in enumerate(((140, 520), (330, 420), (1300, 520), (1500, 440))))
    b += facade(540, 560, 560, 340, "#8a7a68", "#2a2a38", 2, 5, door=True, roof="#4a3a34") + rect(760, 360, 60, 80, "#ffd88a", 3) + glow(790, 400, 90, "#ffd88a", .5)
    b += ghost(660, 880, 1.8, 1, "#f4e8f0", .55) + g(man(0, 0, 1, 1, coat="#e8e0f0", hair="#f4e8d0", arm=[(40, 60), (80, 80)]), 880, 880, 1.8, 1, op(.55))
    return b


def p24_dream_palazzo_ball():
    b = vgrad(0, 0, W, H, "#0e1230", "#2a2a5a") + glow(800, 400, 900, "#ffc873", .3)
    b += facade(0, 700, 1600, 640, "#d8c8a8", "#ffd88a", 3, 8, door=False) + rect(520, 360, 560, 540, "#1a1838") + "".join(rect(540 + 130 * k, 380, 110, 380, "#ffd88a", 55) for k in range(4))
    b += rect(380, 700, 840, 24, "#d8c8a8") + "".join(rect(380 + 40 * k, 724, 14, 130, "#c8b898") for k in range(22)) + rect(380, 850, 840, 20, "#d8c8a8")
    r = R(9)
    b += "".join(circ(r.uniform(380, 1220), r.uniform(660, 700), r.uniform(10, 22), r.choice(["#c04a6a", "#e8a8b8", "#4a8a4a"])) for _ in range(30)) + "".join(circ(r.uniform(0, W), r.uniform(0, 300), r.uniform(1, 3), "#fff", op(.7)) for _ in range(40))
    b += dreamer(740, 890, 1.6, 1, coat="#2a2640", arm=[(40, 50), (90, 30)], arm2=[(40, 70), (70, 40)]) + woman(920, 890, 1.55, -1, dress="#f0e0e8", hair="#1c1418", style="short", arm=[(-30, 60), (-50, 30)], arm2=[(-10, 70), (-30, 60)])
    b += path("M1010 620 q40 -10 50 20 l-30 10 Z", "#2a2630")
    return b


def p26_nastenka_touched():
    b = canal("white", 271, lamps=(280, 1330), lit=.2) + bench(800, 830, 2.3)
    b += dreamer(690, 800, 1.6, 1, sit=True, tilt=-10, arm=[(50, 60), (80, 60)], arm2=[(10, 80), (30, 100)]) + nast(920, 800, 1.5, -1, sit=True, arm=[(-30, 60), (-40, 40)], arm2=[(-10, 70), (-20, 100)], tilt=6)
    b += circ(842, 560, 3.5, "#a8c8e8", op(.8)) + circ(838, 590, 3, "#a8c8e8", op(.7))
    return b


def p27_anniversary_walks():
    b = sky("dusk") + skyline(540, 281, ("#5a5068", "#6a6078", "#4a4a60"), .15, hmin=150, hmax=280) + water(540, 700, ("#4a4468", "#a88890"), 12) + parapet(700) + railing(700) + pavement(760) + lamp_post(1250, 760, 420)
    r = R(13)
    b += "".join(path(f"M{r.uniform(0, W):.0f} {r.uniform(0, 700):.0f} q10 -12 24 -4 q-6 14 -24 4", "#d8a83a", e=op(f"{r.uniform(.5, .95):.2f}")) for _ in range(34))
    b += dreamer(640, 890, 1.7, 1, tilt=-8, arm=[(30, 70), (50, 100)], arm2=[(-10, 80), (-20, 110)]) + "".join(ell(560 - k * 20, 884, 120, 14, "#000", op(.3 - k * .05)) for k in range(1))
    b += ghost(1000, 860, 1.5, -1, "#f4ecd0", .25)
    return b


def p28_hands_pact():
    b = canal("white", 291, lamps=(400, 1200)) + moon(1250, 200, 50) + bench(800, 830, 2.3)
    b += dreamer(690, 800, 1.6, 1, sit=True, arm=[(50, 60), (100, 50)], arm2=[(10, 80), (30, 100)]) + nast(920, 800, 1.5, -1, sit=True, arm=[(-30, 60), (-80, 50)], arm2=[(-10, 70), (-20, 100)], tilt=3)
    b += circ(815, 700, 14, SKIN2)
    return b


def p29_fekla_runs():
    b = room("#8a7058", "#7c6450", seed=301, win=False) + glow(780, 440, 700, "#ffc873", .3) + frame(200, 150, 190, 150, "#5a4a60") + rug(800, 840, 680, "#5a2a3c")
    b += armchair(520, 800, 1.4) + grandmother(520, 790, 1.4, 1, sit=True, tilt=-8, arm=[(20, 70), (50, 80)], arm2=[(20, 70), (40, 90)]) + "".join(circ(580 + k * 22, 440 - k * 20, 10 + k * 3, "#e8e0f0", op(.5)) for k in range(3))
    b += fekla(800, 880, 1.5, 1, sit=False, arm=[(30, 40), (70, 20)]) + rect(1180, 280, 200, 620, "#4a2e1c") + rect(1195, 295, 170, 590, "#1a141c") + nast(1280, 880, 1.5, -1, house=True, arm=[(-20, 70), (-50, 90)], arm2=[(10, 70), (0, 100)])
    b += line(900, 640, 960, 600, "#e8c050", 4) + circ(962, 598, 5, "#e8c050")
    return b


def p30_old_wooden_house():
    b = sky("dusk") + hill(560, "#3a4a38", 311, 14) + vgrad(0, 560, W, 340, "#4a5a3a", "#2a3a22") + path("M0 840 C400 780 1000 780 1600 830 L1600 900 L0 900 Z", "#8a7a5a")
    b += rect(420, 380, 520, 260, "#8a5a3a") + path("M390 384 L680 270 L970 384 Z", "#4a3a34") + rect(540, 230, 260, 150, "#8a5a3a") + path("M520 234 L670 150 L820 234 Z", "#4a3a34")
    b += "".join(rect(470 + k * 160, 450, 70, 100, "#ffd88a" if k != 1 else "#3a3a4a", 3) + line(505 + k * 160, 450, 505 + k * 160, 550, "#8a5a3a", 5) for k in range(3)) + rect(600, 270, 60, 80, "#ffd88a", 3) + rect(700, 270, 60, 80, "#3a3a4a", 3)
    b += glow(500, 500, 280, "#ffd88a", .35) + rect(1050, 560, 14, 330, "#4a3a2a") + rect(1050, 560, 380, 14, "#4a3a2a") + "".join(rect(1060 + k * 60, 574, 8, 300, "#6a5a3a") for k in range(6))
    b += lodger(1000, 890, 1.7, -1, arm=[(30, 60), (60, 80)], arm2=[(-10, 70), (-30, 110)]) + rect(920, 840, 70, 50, "#6a4a2c", 6) + woman(300, 880, 1.2, 1, dress="#5a4466", hair="#c8c4c8", style="bun", wide=1.2, arm=[(30, 60), (50, 60)])
    return b


def p32_reading_scott():
    b = room("#8a7058", "#7c6450", seed=331, win=False) + glow(780, 460, 700, "#ffc873", .35) + rug(800, 840, 680, "#5a2a3c")
    b += armchair(1120, 800, 1.4, flip=-1) + grandmother(1120, 790, 1.4, -1, sit=True, arm=[(-30, 70), (-60, 80)], arm2=[(-30, 60), (-60, 80)]) + table(660, 650, 360, 200, "#7a4a30") + lamp(660, 646, 1.0)
    b += chair(520, 820, 1.2) + nast(520, 820, 1.4, 1, house=True, sit=True, tilt=-6, arm=[(30, 70), (70, 70)], arm2=[(30, 70), (60, 80)]) + "".join(book(780 + k * 6, 646 - k * 14, 1.3, c) for k, c in enumerate(("#6a2c34", "#2c4a6a", "#4a6a2c")))
    b += "".join(book(1330, 880 - k * 16, 1.5, c) for k, c in enumerate(("#4a2c6a", "#6a4a2c", "#2c6a5a", "#6a2c34")))
    return b


def p33_stairs_meeting():
    b = rect(0, 0, W, H, "#5a4a44") + "".join(rect(x, 0, 12, H, "#4a3a36", 0, op(.5)) for x in range(40, W, 110)) + glow(1200, 300, 520, "#ffc873", .3)
    b += path("M0 900 L0 780 L1000 330 L1000 400 L180 900 Z", "#3a2a26") + "".join(path(f"M{k * 160} {900 - k * 70} L{k * 160 + 160} {900 - k * 70 - 70} L{k * 160 + 160} {900 - k * 70 - 50} L{k * 160} {900 - k * 70 + 20} Z", "#6a5240") for k in range(7))
    b += path("M1000 330 L1600 330 L1600 900 L1000 900 Z", "#4a3a34") + "".join(line(1000 + 100 * k, 330, 1000 + 100 * k, 900, "#00000030", 3) for k in range(7)) + rect(1380, 440, 200, 400, "#3a2418") + glow(1480, 500, 160, "#ffd88a", .3)
    b += nast(660, 640, 1.45, 1, house=True, tilt=5, arm=[(20, 60), (30, 90)], arm2=[(10, 70), (0, 100)]) + lodger(300, 850, 1.55, 1, arm=[(50, 70), (80, 60)], arm2=[(10, 80), (30, 110)])
    return b


def p34_barber_of_seville():
    b = rect(0, 0, W, H, "#2a1418") + glow(1000, 280, 900, "#ffc873", .35) + rect(160, 140, 1280, 360, "#e8c880", 8) + rect(200, 180, 1200, 280, "#7a5a3a") + rect(300, 300, 360, 120, "#d8c8a0") + rect(900, 260, 300, 160, "#a89878")
    b += "".join(man(760 + k * 90, 430, .24, 1, coat=c, hair=DARK, arm=[(30, 40), (60, 20)]) for k, c in enumerate(("#c04a3c", "#2c4a6a", "#e8c050"))) + woman(1100, 430, .25, 1, dress="#c04a6a", hair="#1c1418", style="long")
    b += path("M0 0 C160 120 120 380 0 520 Z", "#8a1c2c") + path("M1600 0 C1440 120 1480 380 1600 520 Z", "#8a1c2c") + rect(0, 560, W, 340, "#4a1c28") + rect(0, 540, W, 40, GOLD)
    b += nast(560, 900, 1.6, 1, house=True, arm=[(30, 50), (60, 40)], arm2=[(10, 80), (30, 100)]) + grandmother(900, 900, 1.45, 1, arm=[(30, 70), (50, 80)], arm2=[(30, 60), (50, 80)]) + lodger(1280, 900, 1.6, -1, arm=[(-30, 50), (-80, 40)], arm2=[(10, 80), (30, 110)])
    b += notes(300, 520, 4, "#f4e8c0", 4) + notes(1220, 540, 3, "#f4e8c0", 5)
    return b


def p35_pining_nastenka():
    b = room("#8a7058", "#7c6450", seed=351, win=True, sky_kind="rain", rain_=True, wx=620, curtain="#6a4a5a") + rug(800, 840, 680, "#5a2a3c")
    b += chair(830, 810, 1.3, flip=-1) + nast(840, 800, 1.5, -1, house=True, sit=True, tilt=8, arm=[(-40, 60), (-70, 60)], arm2=[(-10, 70), (-20, 100)]) + grandmother(1270, 790, 1.4, -1, sit=True, arm=[(-30, 70), (-60, 80)], arm2=[(-30, 60), (-60, 80)]) + armchair(1270, 800, 1.4, flip=-1)
    b += "".join(path(f"M{160 + k * 80} 40 l0 70", "none", "#a8c8e8", 2, op(.0)) for k in range(0))
    b += book(1010, 690, 1.3) + rect(950, 700, 120, 12, "#4a2e1c", 3)
    return b


def p37_bundle_to_mezzanine():
    b = room("#6a5a6a", "#5c4c5c", seed=371, win=True, sky_kind="night", wx=1150, curtain="#4a3a50") + rug(700, 840, 560, "#4a3040") + glow(700, 460, 600, "#ffc873", .35) + bed(300, 800, 1.2) + "".join(rect(280 + k * 50, 700, 36, 28, "#e8e0d0", 3) for k in range(2))
    b += table(720, 640, 280, 170, "#7a4a30") + candle(720, 632, 1.1) + rect(1330, 160, 40, 740, "#2a1a14") + lodger(700, 880, 1.65, -1, tilt=-6, arm=[(-30, 40), (-70, 20)], arm2=[(10, 70), (30, 100)]) + nast(1150, 890, 1.55, -1, arm=[(-30, 70), (-50, 90)], arm2=[(-20, 60), (-50, 90)], tilt=6)
    b += g(rect(-40, -60, 80, 60, "#8a6a4a", 10) + path("M-40 -30 L40 -30", "none", "#4a3a2a", 4), 1030, 886, 1.2)
    return b


def p37b_promise_of_a_year():
    b = room("#6a5a6a", "#5c4c5c", seed=381, win=True, sky_kind="night", wx=1150, curtain="#4a3a50") + glow(700, 460, 600, "#ffc873", .35) + rug(700, 840, 560, "#4a3040") + bed(280, 800, 1.2) + g(rect(-40, -60, 80, 60, "#8a6a4a", 10), 300, 710, 1)
    b += candle(720, 660, 1.0) + table(720, 660, 260, 170, "#7a4a30")
    b += lodger(620, 890, 1.7, 1, tilt=-4, arm=[(60, 60), (110, 70)], arm2=[(30, 70), (50, 100)]) + nast(900, 890, 1.55, -1, tilt=4, arm=[(-30, 60), (-80, 70)], arm2=[(-10, 70), (-20, 100)])
    return b


def p38_bench_a_year_ago():
    b = canal("night", 391, lamps=(360, 1250), lit=.15) + moon(1350, 160, 40) + bench(800, 830, 2.3) + rect(0, 0, W, H, "#4a3a2a", 0, op(.18))
    b += lodger(700, 800, 1.6, 1, sit=True, arm=[(50, 60), (90, 50)], arm2=[(10, 80), (30, 100)]) + nast(910, 800, 1.5, -1, sit=True, arm=[(-30, 60), (-60, 60)], arm2=[(-10, 70), (-20, 100)], tilt=4)
    return b


def p39_writing_the_letter():
    b = canal("white", 401, lamps=(300, 1300), lit=.15) + bench(800, 830, 2.3)
    b += dreamer(690, 800, 1.6, 1, sit=True, arm=[(60, 50), (110, 0)], arm2=[(10, 80), (30, 100)], tilt=-4) + nast(920, 800, 1.5, -1, sit=True, arm=[(-30, 60), (-40, 80)], arm2=[(-10, 70), (-20, 100)], tilt=4) + letter(960, 640, 1.2) + notes(560, 500, 0)
    return b


def p40_rosina_letter():
    b = canal("white", 411, lamps=(350, 1280), lit=.2) + nast(960, 890, 1.65, -1, tilt=-4, arm=[(-50, 60), (-100, 70)], arm2=[(-10, 70), (-20, 100)]) + dreamer(640, 890, 1.75, 1, tilt=-4, arm=[(60, 60), (110, 70)], arm2=[(10, 80), (30, 110)])
    b += letter(800, 700, 1.4, 0, True) + notes(560, 460, 4, "#f4e8c0", 8) + notes(960, 440, 3, "#f4e8c0", 9)
    return b


def p42_rainy_day_window():
    b = room("#4a5a58", "#415250", seed=421, win=True, sky_kind="rain", rain_=True, wx=620, curtain="#4a4a60") + rug(700, 840, 560, "#3a3040") + stove(1380, 640, 1.2, True) + armchair(1180, 800, 1.2, "#5a3a40")
    b += dreamer(700, 890, 1.65, 1, tilt=-10, arm=[(30, 70), (50, 60)], arm2=[(40, 70), (80, 50)]) + desk(1000, 600, 300)
    return b


def p43_third_night_waiting():
    b = canal("white", 431, lamps=(300, 1300), lit=.25) + bench(800, 830, 2.3)
    b += dreamer(680, 800, 1.6, 1, sit=True, tilt=-8, arm=[(40, 60), (60, 70)], arm2=[(10, 80), (30, 100)]) + nast(920, 800, 1.5, -1, sit=True, tilt=3, arm=[(-30, 60), (-60, 50)], arm2=[(-10, 70), (-20, 100)])
    return b


def p44_footsteps_in_the_dark():
    b = canal("night", 441, lamps=(260,), lit=.12) + moon(1280, 150, 40) + g(man(0, 0, 1, 1, coat="#0a0a10", hair="#0a0a10", style="short", arm=[(30, 60), (50, 90)]), 1330, 780, 1.1, -1) + "".join(circ(1330, 520 + k * 10, 1, "#fff", 0) for k in range(0))
    b += nast(900, 890, 1.6, 1, arm=[(10, 70), (20, 100)], arm2=[(-20, 50), (-30, 20)], tilt=-5) + dreamer(640, 890, 1.7, 1, tilt=4, arm=[(30, 70), (50, 100)], arm2=[(-20, 70), (-20, 100)])
    return b


def p45_clock_strikes_eleven():
    b = sky("night") + skyline(520, 451, ("#2a2a40", "#33334a"), .2, hmin=200, hmax=360, spires=False) + vgrad(0, 520, W, 380, "#3a3a48", "#1c1c28")
    b += rect(1020, 60, 200, 560, "#3a3a50") + path("M1000 70 L1120 -20 L1240 70 Z", "#5a5a70") + circ(1120, 220, 80, "#f4ecd0") + circ(1120, 220, 70, "none", 'stroke="#3a3a50" stroke-width="5"') + line(1120, 220, 1120, 160, "#1c1c28", 5) + line(1120, 220, 1097, 180, "#1c1c28", 7)
    b += "".join(circ(1120 + 62 * math.sin(k * math.pi / 6), 220 - 62 * math.cos(k * math.pi / 6), 3, "#3a3a50") for k in range(12))
    b += "".join(path(f"M{1060 + k * 40} {-6 + k % 2 * 4} q20 {-14 - k * 3} 40 0", "none", "#ffd88a", 3, op(.5)) for k in range(0)) + lamp_post(400, 800, 440)
    b += nast(760, 890, 1.65, 1, tilt=-6, arm=[(30, 40), (60, 30)], arm2=[(-10, 70), (-10, 100)]) + dreamer(560, 890, 1.7, 1, tilt=-4, arm=[(30, 70), (50, 100)], arm2=[(-20, 70), (-20, 100)])
    return b


def p47_nastenka_compares():
    b = canal("white", 471, lamps=(300, 1300), lit=.2) + glow(800, 520, 520, "#ffd88a", .15)
    b += dreamer(720, 890, 1.75, 1, arm=[(50, 70), (80, 60)], arm2=[(10, 80), (30, 110)], tilt=-4) + nast(960, 890, 1.6, -1, tilt=5, arm=[(-20, 60), (-40, 40)], arm2=[(-10, 70), (-20, 100)])
    return b


def p49_rain_at_her_lane():
    b = sky("rain") + skyline(520, 491, ("#4a4a58", "#555566"), .15, hmin=220, hmax=380) + vgrad(0, 520, W, 380, "#44444e", "#22222c") + rect(940, 120, 540, 780, "#4a4658") + "".join(rect(980 + 100 * c, 180 + 150 * r_, 50, 90, "#ffd88a" if (r_ * 2 + c) % 4 == 0 else "#2a2a3a", 3) for r_ in range(4) for c in range(5))
    b += lamp_post(700, 820, 440) + rain(493, 260, .5) + dreamer(560, 890, 1.7, 1, tilt=-8, arm=[(30, 70), (50, 100)], arm2=[(-10, 80), (-20, 110)]) + "".join(ell(x_, 886, 70, 8, "#fff", op(.12)) for x_ in (400, 800, 1200))
    return b


def p50_nastenka_at_railing():
    b = canal("white", 501, lamps=(300, 1280), lit=.25) + nast(900, 760, 1.7, -1, arm=[(30, 40), (60, 70)], arm2=[(40, 60), (70, 90)], tilt=6) + dreamer(330, 890, 1.5, 1, arm=[(30, 70), (40, 100)], arm2=[(-10, 80), (-10, 110)], tilt=3)
    return b


def p50b_nastenka_bitter():
    b = canal("white", 511, lamps=(380, 1220), lit=.2) + nast(960, 890, 1.65, -1, arm=[(-60, 50), (-110, 20)], arm2=[(-30, 70), (-50, 90)], tilt=-8) + dreamer(620, 890, 1.75, 1, tilt=-6, arm=[(40, 70), (60, 100)], arm2=[(10, 80), (30, 110)])
    return b


def p52_the_confession():
    b = canal("white", 521, lamps=(330, 1280), lit=.2) + bench(1000, 830, 2.0) + nast(1040, 800, 1.5, -1, sit=True, arm=[(-30, 50), (-70, 20)], arm2=[(-10, 70), (-20, 100)], tilt=4)
    b += dreamer(640, 890, 1.8, 1, tilt=-6, arm=[(60, 40), (130, -10)], arm2=[(30, 70), (70, 60)])
    return b


def p52b_tears_may_flow():
    b = canal("white", 531, lamps=(330, 1300), lit=.2) + bench(1000, 830, 2.0) + nast(1060, 800, 1.5, -1, sit=True, arm=[(-30, 50), (-60, 50)], arm2=[(-10, 70), (-20, 100)])
    b += dreamer(680, 890, 1.8, 1, tilt=-14, arm=[(40, 50), (70, 20)], arm2=[(20, 70), (50, 40)]) + "".join(circ(760 + k * 8, 600 + k * 40, 4, "#a8c8e8", op(.8)) for k in range(3))
    return b


def p53_head_on_shoulder():
    b = canal("white", 541, lamps=(280, 1330), lit=.2) + moon(1230, 170, 46, .8)
    b += dreamer(730, 890, 1.8, 1, tilt=-3, arm=[(40, 60), (70, 40)], arm2=[(60, 70), (80, 70)]) + nast(900, 890, 1.65, -1, tilt=-12, arm=[(-20, 70), (-60, 60)], arm2=[(-10, 70), (-20, 100)])
    return b


def p53b_she_declares():
    b = canal("white", 551, lamps=(340, 1250), lit=.2) + nast(960, 890, 1.7, -1, arm=[(-50, 40), (-110, 30)], arm2=[(-20, 70), (-30, 100)]) + dreamer(600, 890, 1.75, 1, arm=[(60, 60), (110, 40)], arm2=[(10, 80), (30, 110)], tilt=-5)
    return b


def p54_like_children():
    b = canal("white", 561, lamps=(260, 1000), lit=.25) + dreamer(560, 890, 1.75, 1, tilt=-8, arm=[(60, 40), (130, 50)], arm2=[(-30, 60), (-60, 20)]) + nast(900, 890, 1.65, 1, tilt=8, arm=[(-60, 50), (-130, 60)], arm2=[(30, 60), (60, 20)])
    b += "".join(path(f"M{700 + k * 30} {430 - k * 24} q8 -14 18 0 q8 -14 18 0", "none", "#f4e8c0", 3, op(.5)) for k in range(3))
    return b


def p56_wandering_in_a_haze():
    b = canal("white", 571, lamps=(180, 640, 1100, 1500), lit=.3) + rect(0, 0, W, H, "#f0e4d0", 0, op(.08)) + glow(800, 600, 800, "#ffe8c0", .2)
    b += dreamer(640, 890, 1.65, 1, arm=[(30, 70), (70, 60)], arm2=[(40, 70), (70, 70)], tilt=-3) + nast(840, 890, 1.55, 1, arm=[(10, 70), (-20, 60)], arm2=[(-10, 70), (-20, 100)], tilt=4)
    return b


def p58_the_young_man_passes():
    b = canal("night", 581, lamps=(200, 1460), lit=.15) + moon(900, 180, 56) + ell(1000, 210, 220, 36, "#e8c050", op(.8)) + ell(1120, 230, 120, 22, "#e8c050", op(.7))
    b += g(man(0, 0, 1, 1, coat="#2c3a5c", hair="#c89a54", style="short", arm=[(30, 60), (50, 90)]), 1300, 880, 1.7, -1)
    b += dreamer(560, 890, 1.75, 1, tilt=-4, arm=[(40, 70), (70, 60)], arm2=[(60, 70), (90, 70)]) + nast(750, 890, 1.6, -1, tilt=-6, arm=[(-20, 70), (-50, 50)], arm2=[(-10, 70), (-20, 100)])
    return b


def p59_she_runs_to_him():
    b = canal("night", 591, lamps=(300, 1200), lit=.15) + moon(1330, 150, 44)
    b += dreamer(360, 890, 1.75, 1, tilt=-10, arm=[(30, 70), (40, 100)], arm2=[(-10, 80), (-10, 110)]) + lodger(1180, 890, 1.7, -1, arm=[(-60, 60), (-110, 60)], arm2=[(-20, 70), (-40, 100)]) + nast(880, 890, 1.6, 1, tilt=-14, arm=[(40, 20), (90, 10)], arm2=[(-40, 60), (-80, 40)])
    b += path("M1040 700 l40 -20", "none", "#fff", 3, op(.0))
    return b


def p61_matryona_brings_letter():
    b = room("#4a5a58", "#415250", seed=611, win=True, sky_kind="rain", rain_=True, wx=620, curtain="#4a4a60") + rug(700, 840, 560, "#3a3040") + desk(500, 600, 400) + chair(430, 800, 1.2)
    b += dreamer(520, 890, 1.65, 1, tilt=-14, arm=[(40, 60), (70, 50)], arm2=[(30, 70), (60, 60)]) + matryona(1120, 890, 1.5, -1, arm=[(-60, 40), (-110, 40)], arm2=[(-10, 70), (-20, 100)]) + letter(950, 580, 1.3)
    return b


def p62_nastenkas_letter():
    b = room("#4a5a58", "#415250", seed=621, win=True, sky_kind="rain", rain_=True, wx=1060, curtain="#4a4a60") + rug(700, 840, 560, "#3a3040") + desk(600, 600, 520) + lamp(420, 600, .9) + armchair(580, 840, 1.4, "#5a3a40")
    b += dreamer(600, 830, 1.5, 1, sit=True, tilt=-8, arm=[(50, 70), (90, 60)], arm2=[(40, 70), (80, 60)]) + letter(740, 580, 1.8, 0, True) + ghost(1180, 880, 1.7, -1, "#d8d0e8", .2)
    return b


def p63_matryona_cobweb():
    b = room("#4a5a58", "#415250", seed=631, win=True, sky_kind="grey", wx=1060) + rug(700, 840, 560, "#3a3040") + stove(250, 640, 1.2, False) + glow(1210, 280, 360, "#fff2c8", .25)
    b += facade(1120, 480, 360, 300, "#d8c060", "#4a4a5a", 2, 3, door=False) if False else ""
    b += matryona(1150, 890, 1.55, -1, arm=[(-40, 20), (-60, -60)], arm2=[(10, 70), (-10, 100)]) + line(1060, 780, 1000, 420, "#6a4a2c", 7) + path("M980 410 l40 -20 l10 30 Z", "#c8b890")
    b += dreamer(620, 890, 1.6, 1, tilt=-12, arm=[(30, 70), (40, 100)], arm2=[(20, 80), (20, 110)], coat="#3a3640") + "".join(circ(300 + k * 8, 540 + k * 3, 3, "#fff", op(.0)) for k in range(0))
    return b


# ---------------------------------------------------------------- covers (3000x3000)
def cover(lang="en"):
    S = 3000
    b = f'<rect width="{S}" height="{S}" fill="#10152a"/>' + vgrad(0, 0, S, 2200, "#10152a", "#27456a", "#7fa3b8", "#f3dfb0")
    r = R(3)
    b += "".join(circ(r.uniform(0, S), r.uniform(0, 1100), r.uniform(2, 5), "#fff", op(f"{r.uniform(.3, .95):.2f}")) for _ in range(110))
    b += circ(2420, 1700, 170, "#f6f0d8") + glow(2420, 1700, 760, "#f6ecc8", .35)
    b += g(skyline(520, 91, ("#2a3050", "#323860", "#262c48"), .35, 0, S // 1.0 // 1, 100, 300).replace("<rect", "<rect"), 0, 2020, 1.0) if False else g(skyline(520, 91, ("#1c2240", "#262c50", "#181e38"), .3, 0, 3000, 120, 320), 0, 1850, 1.0)
    b += rect(0, 2300, S, 700, "#0e1226") + "".join(line(x, 2330, x + r.uniform(60, 200), 2330, "#fff", 4, op(.1)) for x in range(0, S, 140))
    b += vgrad(0, 2300, S, 160, "#27456a", "#54688a") + "".join(line(1000 - 40 + k * 8, 2310 + k * 26, 1000 + 40 - k * 8, 2310 + k * 26, "#ffd88a", 6, op(f"{.5 - k*.05:.2f}")) for k in range(6))
    b += rect(0, 2480, S, 170, "#6a6a72") + rect(0, 2480, S, 20, "#8a8a92") + g(railing(0, 0, 3000, 90, "#0a0a14"), 0, 2490, 1.6)
    b += rect(0, 2650, S, 350, "#34343e") + g(lamp_post(0, 0, 420, 1, True, 420), 700, 2900, 2.4) + g(lamp_post(0, 0, 420, 1, True, 420), 2400, 2900, 2.4)
    b += g(dreamer(0, 0, 1, 1, arm=[(50, 70), (90, 60)], arm2=[(30, 70), (60, 70)], tilt=-4), 1380, 2930, 3.4) + g(nast(0, 0, 1, -1, tilt=3, arm=[(-30, 60), (-60, 60)], arm2=[(-10, 70), (-20, 100)]), 1700, 2930, 3.1)
    if lang == "ru":
        a, t, sub = "ФЁДОР ДОСТОЕВСКИЙ", [("Белые ночи", 350)], ["СЕНТИМЕНТАЛЬНЫЙ РОМАН", "из воспоминаний мечтателя"]
    else:
        a, t, sub = "FYODOR DOSTOEVSKY", [("White Nights", 350)], ["A SENTIMENTAL NOVEL", "from the memoirs of a dreamer"]
    txt = f'<g font-family="Lora, Georgia, serif" text-anchor="middle"><text x="1500" y="260" font-size="96" letter-spacing="30" fill="{GOLD}">{a}</text>'
    y = 640
    for w, fs in t:
        txt += f'<text x="1500" y="{y}" font-size="{fs}" font-weight="700" fill="{CREAM}">{w}</text>'; y += fs + 20
    txt += f'<rect x="1270" y="{y}" width="460" height="6" fill="{GOLD}"/>'
    for k, w in enumerate(sub):
        txt += f'<text x="1500" y="{y + 150 + k * 120}" font-size="{78 if k == 0 else 72}" letter-spacing="{14 if k == 0 else 4}" fill="{CREAM}" opacity=".88">{w}</text>'
    return svg(b + txt + "</g>", S, S, False)


NAMES = {"01_fontanka_old_man": p01_fontanka_old_man, "02_houses_speak": p02_houses_speak, "03_empty_study": p03_empty_study, "04_dacha_exodus": p04_dacha_exodus,
         "05_town_gate_fields": p05_town_gate_fields, "08_girl_at_railing": p08_girl_at_railing, "09_drunk_gentleman_stick": p09_drunk_gentleman_stick,
         "10_arm_in_arm_lamplight": p10_arm_in_arm_lamplight, "11_confession_under_lamp": p11_confession_under_lamp, "11b_dream_romances": p11b_dream_romances,
         "12_parting_at_lane": p12_parting_at_lane, "12b_dont_fall_in_love": p12b_dont_fall_in_love, "13_walking_all_night": p13_walking_all_night,
         "14_second_night_meeting": p14_second_night_meeting, "15_grandmother_pinned": p15_grandmother_pinned, "16_bench_by_the_canal": p16_bench_by_the_canal,
         "18_dreamers_corner": p18_dreamers_corner, "18c_visitor_flees": p18c_visitor_flees, "18b_tell_it_less_beautifully": p18b_tell_it_less_beautifully,
         "19_dusk_walk_dreaming": p19_dusk_walk_dreaming, "20_lost_old_lady": p20_lost_old_lady, "21_evening_room_matryona": p21_evening_room_matryona,
         "22_dream_pageant": p22_dream_pageant, "23_dream_garden": p23_dream_garden, "24_dream_palazzo_ball": p24_dream_palazzo_ball, "26_nastenka_touched": p26_nastenka_touched,
         "27_anniversary_walks": p27_anniversary_walks, "28_hands_pact": p28_hands_pact, "29_fekla_runs": p29_fekla_runs, "30_old_wooden_house": p30_old_wooden_house,
         "32_reading_scott": p32_reading_scott, "33_stairs_meeting": p33_stairs_meeting, "34_barber_of_seville": p34_barber_of_seville, "35_pining_nastenka": p35_pining_nastenka,
         "37_bundle_to_mezzanine": p37_bundle_to_mezzanine, "37b_promise_of_a_year": p37b_promise_of_a_year, "38_bench_a_year_ago": p38_bench_a_year_ago,
         "39_writing_the_letter": p39_writing_the_letter, "40_rosina_letter": p40_rosina_letter, "42_rainy_day_window": p42_rainy_day_window,
         "43_third_night_waiting": p43_third_night_waiting, "44_footsteps_in_the_dark": p44_footsteps_in_the_dark, "45_clock_strikes_eleven": p45_clock_strikes_eleven,
         "47_nastenka_compares": p47_nastenka_compares, "49_rain_at_her_lane": p49_rain_at_her_lane, "50_nastenka_at_railing": p50_nastenka_at_railing,
         "50b_nastenka_bitter": p50b_nastenka_bitter, "52_the_confession": p52_the_confession, "52b_tears_may_flow": p52b_tears_may_flow, "53_head_on_shoulder": p53_head_on_shoulder,
         "53b_she_declares": p53b_she_declares, "54_like_children": p54_like_children, "56_wandering_in_a_haze": p56_wandering_in_a_haze,
         "58_the_young_man_passes": p58_the_young_man_passes, "59_she_runs_to_him": p59_she_runs_to_him, "61_matryona_brings_letter": p61_matryona_brings_letter,
         "62_nastenkas_letter": p62_nastenkas_letter, "63_matryona_cobweb": p63_matryona_cobweb}

if __name__ == "__main__":
    import artlib
    os.makedirs("art", exist_ok=True)
    for n, fn in NAMES.items():
        artlib._ids[0] = 0
        open(f"art/{n}.svg", "w").write(svg(fn()))
    artlib._ids[0] = 0
    open("art/cover.svg", "w").write(cover("en"))
    artlib._ids[0] = 0
    open("art/cover_ru.svg", "w").write(cover("ru"))
    print(len(NAMES), "pictures + cover")

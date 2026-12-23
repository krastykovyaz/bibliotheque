#!/usr/bin/env python3
"""The illustrations of Asya: art/*.svg (1600x900) and the two covers (3000x3000). Flat colour figures, the same people look the same everywhere:
N. N. (the narrator, twenty-five) brown hair, blue-grey frock coat; Gagin curly light-brown hair, olive painter's blouse and round hat; Asya (seventeen, slim, small)
black short curls like a boy's, a pale dress, a straw hat or a muslin scarf; Frau Louise old, grey, in a frilled cap and spectacles. Rhine, vineyards, ash-tree with the Madonna.
Run in this folder: it writes art/*.svg (render.py makes the PNGs)."""
import math, os
import artlib
from artlib import *


# ---------------------------------------------------------------- the people (feet at x, y; head centre at local (5, -290) for women, (6, -302) for men)
def nn(x, y, s=1.0, flip=1, **k):
    k.setdefault("coat", "#34405c")
    return man(x, y, s, flip, hair="#4a3222", style="short", wide=.92, tall=1.02, **k)


def gagin(x, y, s=1.0, flip=1, **k):
    k.setdefault("coat", "#6a7a52")
    return man(x, y, s, flip, hair="#8a5c30", style="short", wide=1.0, **k)


def asya(x, y, s=1.0, flip=1, **k):
    k.setdefault("dress", "#efe6d0")
    return woman(x, y, s * .9, flip, hair="#120e0e", style="short", wide=.85, **k)


def louise(x, y, s=1.0, flip=1, **k):
    k.setdefault("dress", "#4a4248")
    return woman(x, y, s, flip, hair="#c8c4bc", style="bun", wide=1.35, tilt=4, **k)


def elder(x, y, s=1.0, flip=1, **k):
    k.setdefault("coat", "#5a4a6a")
    return man(x, y, s, flip, hair="#c8c4bc", style="bald", wide=1.1, tall=.96, **k)


def at_head(x, y, s, flip, inner, man_=False):
    """Something worn on the head of a figure drawn at (x, y, s, flip)."""
    return g(inner, x, y, s, flip)


def straw_hat(x, y, s=1.0, flip=1, woman_=True, scale=.9, sit=False):
    hx, hy = (5, -292) if woman_ else (6, -304)
    hy += 40 if sit else 0
    return g(ell(hx, hy - 18, 64, 12, "#e2c680") + path(f"M{hx-34} {hy-18} C{hx-30} {hy-60} {hx+30} {hy-60} {hx+36} {hy-18} Z", "#e6cc88") + rect(hx - 34, hy - 28, 70, 8, "#9a4a3a"), x, y, s * scale, flip)


def round_hat(x, y, s=1.0, flip=1, sit=False):
    d = 40 if sit else 0
    return g(ell(6, -308 + d, 52, 10, "#2a2420") + path(f"M-30 {-308 + d} C-34 {-352 + d} 44 {-356 + d} 42 {-308 + d} Z", "#2a2420") + rect(-30, -320 + d, 72, 8, "#8a3a2a"), x, y, s, flip)


def cap(x, y, s=1.0, flip=1, col="#b02838", sit=False):
    d = 40 if sit else 0
    return g(path(f"M-26 {-320 + d} C-24 {-346 + d} 36 {-348 + d} 38 {-320 + d} Z", "#1c1c20") + rect(-26, -326 + d, 64, 9, col) + path(f"M20 {-322 + d} L56 {-318 + d} L22 {-314 + d} Z", "#1c1c20"), x, y, s, flip)


def frill_cap(x, y, s=1.0, flip=1):
    return g(path("M-22 -300 C-20 -340 40 -342 44 -300 C30 -314 0 -314 -22 -300 Z", "#f4f0e6") + path("M-26 -296 q10 -12 22 -2 q10 -12 22 -2 q10 -12 24 0", "none", "#dcd6c6", 5), x, y, s, flip)


def glasses(x, y, s=1.0, flip=1):
    return g(circ(17, -296, 10, "none", 'stroke="#c8c8d0" stroke-width="3"') + circ(40, -298, 10, "none", 'stroke="#c8c8d0" stroke-width="3"'), x, y, s, flip)


def muslin(x, y, s=1.0, flip=1, col="#f4f0e4"):
    return g(path("M-24 -252 C-6 -236 28 -240 44 -256 L52 -190 C20 -180 -10 -190 -30 -200 Z", col, e=op(.9)), x, y, s, flip)


def pipe(x, y, s=1.0, flip=1):
    return g(path("M4 -276 q30 4 40 14", "none", "#3a2418", 7) + circ(46, -258, 9, "#3a2418") + path("M46 -268 q-6 -24 8 -42 q8 -16 -2 -34", "none", "#d8d4cc", 5, op(.4)), x, y, s, flip)


def sail(x, y, s=1.0, col="#f2eee0"):
    return g(path("M0 0 L0 -150 L70 -10 Z", col) + path("M-6 0 L-6 -120 L-56 -6 Z", "#e2dccb") + path("M-50 0 L74 0 L56 16 L-34 16 Z", "#3a2a24") + line(0, 0, 0, -170, "#3a2a24", 4), x, y, s)


def steamer(x, y, s=1.0, flip=1, smoke=True):
    b = path("M-230 0 L230 0 L190 50 L-190 50 Z", "#2a2a38") + rect(-200, -30, 400, 30, "#e8e0d0") + rect(-120, -80, 220, 50, "#f4eee0") + "".join(rect(-100 + k * 44, -68, 26, 24, "#7a9ab8") for k in range(5))
    b += rect(40, -150, 40, 70, "#b83a2a") + rect(40, -158, 40, 10, "#1c1c24") + rect(-150, -170, 5, 140, "#3a2a1c") + path("M-150 -170 L-60 -150 L-150 -130 Z", "#c83a3a")
    if smoke:
        b += "".join(ell(60 - k * 60, -190 - k * 30, 34 + k * 8, 24 + k * 4, "#c8c8c8", op(f"{.7 - k * .1:.2f}")) for k in range(5))
    return g(b, x, y, s, flip)


# ---------------------------------------------------------------- skies, water, land
def stars(seed, n=80, h=520, top="#0a0d2c", bot="#262c5a"):
    r = R(seed)
    return vgrad(0, 0, W, h, top, bot) + "".join(circ(r.uniform(0, W), r.uniform(0, h - 60), r.uniform(1.2, 3), "#f4efe0", op(f"{r.uniform(.4, 1):.2f}")) for _ in range(n))


def day_sky(h=560, warm=False):
    return vgrad(0, 0, W, h, *(("#8ec4ea", "#f0e6c8") if warm else ("#86c0ea", "#e8f0ea")))


def dusk_sky(h=560):
    return vgrad(0, 0, W, h, "#4a5498", "#e0907a", "#f8d890")


def clouds(seed, n=7, y0=40, y1=300, col="#ffffff", o=.75):
    r = R(seed)
    return "".join(ell(r.uniform(0, W), r.uniform(y0, y1), r.uniform(100, 250), r.uniform(18, 40), col, op(f"{o * r.uniform(.5, 1):.2f}")) for _ in range(n))


def moon(x, y, r=60, col="#f6ecd0"):
    return glow(x, y, r * 5, "#f4e8c0", .28) + circ(x, y, r, col) + circ(x + r * .25, y - r * .1, r * .84, col, op(.0))


def river(y, h=H, cols=("#5a8aa8", "#2a4a6a"), seed=3, foam=.5):
    r = R(seed)
    b = vgrad(0, y, W, h - y, *cols)
    for _ in range(30):
        yy = r.uniform(y + 6, h - 6)
        x = r.uniform(-40, W)
        L = r.uniform(40, 140) * (1 + (yy - y) / 220)
        b += path(f"M{x:.0f} {yy:.0f} q{L/4:.0f} -6 {L/2:.0f} 0 t{L/2:.0f} 0", "none", "#e8f2f8", 3, op(f"{foam * r.uniform(.4, 1):.2f}"))
    return b


def moon_column(x, y0, y1, col="#f4e0a0"):
    r = R(9)
    return "".join(rect(x - r.uniform(14, 70) * (1 + (y - y0) / (y1 - y0)), y, r.uniform(40, 130) * (1 + (y - y0) / (y1 - y0)), 5, col, 2, op(f"{r.uniform(.4, .9):.2f}")) for y in range(int(y0), int(y1), 14))


def hills(y, col, seed, amp=34):
    return hill(y, col, seed, amp)


def vine_rows(x0, x1, y0, y1, seed, rows=7, col="#4a7a34"):
    r = R(seed)
    b = ""
    for i in range(rows):
        yy = y0 + (y1 - y0) * i / max(1, rows - 1)
        b += path(f"M{x0} {yy:.0f} Q{(x0+x1)/2:.0f} {yy-18+r.uniform(-8, 8):.0f} {x1} {yy+r.uniform(-10, 10):.0f}", "none", "#2e5a28", 10 + i * 1.5, op(.6))
        for k in range(int((x1 - x0) / 34)):
            xx = x0 + 18 + k * 34 + r.uniform(-4, 4)
            b += ell(xx, yy - 10 + r.uniform(-3, 3), 16 + i, 11 + i * .6, r.choice([col, "#3a6a2e", "#5a8a3c"]))
    return b


def terrace_hill(x0, y0, x1, y1, seed=5, col="#7a9a4a", rows=6):
    """A steep vineyard slope between two heights, with stone steps and rows of vines."""
    b = path(f"M{x0} {y1} C{x0+(x1-x0)*.2:.0f} {y0+40} {x0+(x1-x0)*.6:.0f} {y0} {x1} {y0+20} L{x1} {y1} Z", col)
    b += vine_rows(x0 + 30, x1 - 20, y0 + 80, y1 - 20, seed, rows)
    return b


def half_timber(x, y, s=1.0, lit=False, wall_="#efe8d6", roof="#3a2c2c", w=360):
    """The Gagins' white house with slanting black beams and four bright windows."""
    h = 150
    b = rect(-w / 2, -h, w, h, wall_) + path(f"M{-w/2-26} {-h+4} L{-w/2+50} {-h-100} L{w/2-50} {-h-100} L{w/2+26} {-h+4} Z", roof)
    b += "".join(line(-w / 2 + k * 60, -h, -w / 2 + k * 60 + 36, 0, "#241c1c", 6) for k in range(0, int(w / 60)))
    b += rect(-w / 2, -h, w, 8, "#241c1c") + rect(-w / 2, -8, w, 8, "#241c1c")
    for dx in (-w / 2 + 40, -w / 2 + 120, w / 2 - 164, w / 2 - 84):
        b += rect(dx, -112, 44, 56, "#ffd890" if lit else "#7a9ab8") + line(dx + 22, -112, dx + 22, -56, "#241c1c", 4) + line(dx, -84, dx + 44, -84, "#241c1c", 4)
    b += rect(-16, -70, 34, 70, "#4a3024")
    return g(b, x, y, s)


def ruin(x, y, s=1.0):
    b = path("M-330 0 C-290 -90 -250 -150 -180 -210 L-80 -250 L60 -270 L160 -230 C250 -170 300 -90 340 0 Z", "#7a7468")
    b += path("M-120 -245 L-120 -520 L80 -520 L80 -262 Z", "#4a463e") + path("M-30 -520 L-6 -420 L-26 -360 L4 -300 L-12 -262", "none", "#1c1814", 8)
    b += "".join(rect(-120 + k * 50, -540, 30, 24, "#4a463e") for k in range(5))
    b += rect(80, -330, 200, 90, "#5a564c") + "".join(rect(80 + k * 40, -352, 24, 24, "#5a564c") for k in range(5)) + rect(-330, -250, 210, 60, "#5a564c")
    b += rect(-24, -440, 34, 56, "#16120e") + path("M-24 -384 L-24 -440 C-24 -462 10 -462 10 -440 L10 -384 Z", "#16120e")
    r = R(4)
    for _ in range(26):
        b += ell(r.uniform(-300, 300), r.uniform(-340, -190), r.uniform(14, 30), r.uniform(10, 18), r.choice(["#3a5a30", "#4a6a38", "#2e4a28"]))
    return g(b, x, y, s)


def tree_rich(x, base, h, seed=1, leaf=("#3f5a34", "#4e6a3a", "#33482c"), trunk="#2e2018"):
    return tree(x, base, h, trunk=trunk, leaf=leaf, seed=seed)


def ash_tree(x, y, s=1.0, madonna=True, seed=3):
    b = path("M-26 0 C-34 -140 -20 -260 -6 -400 L40 -400 C26 -260 40 -140 34 0 Z", "#3a2a1e")
    r = R(seed)
    for _ in range(46):
        b += ell(r.uniform(-250, 270), r.uniform(-660, -380), r.uniform(60, 120), r.uniform(34, 62), r.choice(["#3f6a34", "#4e7a3a", "#2e5428", "#5a8a42"]))
    if madonna:
        b += rect(-96, -438, 52, 76, "#c8bca4", 6) + path("M-96 -438 L-70 -470 L-44 -438 Z", "#8a3a2a") + circ(-70, -408, 12, "#ecd4bc") + path("M-86 -392 L-54 -392 L-58 -362 L-82 -362 Z", "#3a4a8a") + circ(-70, -386, 4, "#c8283a")
    return g(b, x, y, s)


def bench(x, y, s=1.0, flip=1, col="#9a9484"):
    return g(rect(-90, -62, 180, 18, col, 3) + rect(-80, -44, 16, 44, col) + rect(64, -44, 16, 44, col), x, y, s, flip)


def cobbles(y, seed=2, col="#6a6458"):
    r = R(seed)
    return vgrad(0, y, W, H - y, col, "#3a362e") + "".join(ell(r.uniform(0, W), r.uniform(y + 10, H - 6), r.uniform(18, 44), r.uniform(6, 14), r.choice(["#7a746a", "#5a554c", "#8a847a"]), op(.55)) for _ in range(90))


def town(x, y, s=1.0, night=False, lit=True, seed=3):
    """Little German town: crowded steep roofs, a Gothic steeple with a gilt cock, a few lit windows."""
    r = R(seed)
    b = ""
    xs = list(range(-420, 440, 90))
    for k, dx in enumerate(xs):
        hh = r.uniform(80, 150)
        w = r.uniform(70, 96)
        wallc = r.choice(["#d8cdb0", "#c8b898", "#e0d4b8", "#b8a888"]) if not night else r.choice(["#3a3a54", "#34344c", "#403e58"])
        roofc = r.choice(["#7a4a3a", "#5a4a4a", "#8a5a42"]) if not night else "#242438"
        b += rect(dx - w / 2, -hh, w, hh, wallc) + path(f"M{dx-w/2-8:.0f} {-hh} L{dx:.0f} {-hh-70-r.uniform(0, 36):.0f} L{dx+w/2+8:.0f} {-hh} Z", roofc)
        for wy in (-hh + 26, -hh + 62):
            if wy < -22:
                b += rect(dx - 10, wy, 18, 24, "#ffd27a" if (night and lit and r.random() < .6) else ("#6a7a98" if not night else "#2a2e48"))
    b += rect(-30, -330, 60, 330, "#cfc4a8" if not night else "#44445e") + path("M-40 -330 L0 -470 L40 -330 Z", "#6a4a3a" if not night else "#2a2a40") + circ(0, -482, 12, "#e0b84a") + path("M-4 -500 q18 -10 26 4", "none", "#e0b84a", 5)
    b += rect(-10, -270, 20, 40, "#2a2430") + rect(-10, -200, 20, 40, "#2a2430")
    return g(b, x, y, s)


def lantern_post(x, y, s=1.0):
    return glow(x, y - 300 * s, 160 * s, "#ffc873", .55) + g(rect(-4, -300, 8, 300, "#1c1814") + rect(-18, -340, 36, 44, "#ffe8a0") + path("M-24 -340 L0 -366 L24 -340 Z", "#1c1814"), x, y, s)


def room(col="#a08a68", stripe="#8e7a5a", night=False, win=True, seed=1, rugcol="#6a3a3c", curtain="#7a4a44", lit=False, wx=1090):
    b = wall(col, stripe, "#3a251c", 640)
    if win:
        b += window(wx, 100, 300, 360, ("#0e1230", "#2a2c58") if night else ("#aecce0", "#e8eee6"), rain=False, seed=seed, curtain=curtain, garden=not night)
    b += rug(760, 830, 700, rugcol)
    if lit:
        b += glow(800, 420, 700, "#ffc873", .35)
    return b


def table_scene(x, y, w=620, cloth="#efe8d8"):
    return table(x, y, w, 170, cloth)


def small_people(seed, n, y0, y1, x0=0, x1=W, s0=.35, s1=.5, coats=("#4a4a60", "#6a4a3a", "#3a5a4a", "#7a5a4a", "#4a3a5a"), women=True):
    r = R(seed)
    out = ""
    for _ in range(n):
        xx, yy = r.uniform(x0, x1), r.uniform(y0, y1)
        sc = s0 + (s1 - s0) * (yy - y0) / max(1, y1 - y0)
        if women and r.random() < .4:
            out += woman(xx, yy, sc, r.choice([1, -1]), dress=r.choice(["#8a4a5a", "#4a6a8a", "#9a8a5a", "#5a7a5a", "#a05a3a"]), hair=r.choice(["#e2b45c", "#8a5a30", "#c8a050"]), style=r.choice(["bun", "long"]))
        else:
            out += man(xx, yy, sc, r.choice([1, -1]), coat=r.choice(coats), hair=r.choice(["#3a2a1c", "#8a6a3c", "#b8a070"]), style="short")
    return out


# ================================================================ the pictures
def traveller():
    b = day_sky(520, True) + clouds(2, 6, 40, 240)
    b += "".join(rect(x, 200, 150, 330, c) + path(f"M{x-14} 204 L{x+75} 110 L{x+164} 204 Z", "#7a4a3a") + "".join(rect(x + 20 + 50 * i, 250 + 70 * j, 30, 36, "#7a8aa8") for i in range(3) for j in range(3)) + "".join(line(x, 200 + k * 80, x + 150, 220 + k * 80, "#3a2a24", 5) for k in range(4))
                 for x, c in ((20, "#e4d8b8"), (200, "#d8c8a0"), (380, "#e8dcc4"), (1050, "#d8cca8"), (1230, "#e4d6b6"), (1410, "#d4c4a0")))
    b += cobbles(520, 4, "#8a8272") + small_people(5, 12, 560, 760, 480, 1000, .45, .6)
    b += tree(700, 560, 330, seed=6) + tree(930, 540, 280, seed=7, leaf=("#4a7a3a", "#5a8a42", "#3a6a30"))
    b += nn(250, 880, 1.7, 1, arm=[(30, 70), (60, 60)], arm2=[(10, 70), (20, 110)]) + g(rect(-18, -50, 36, 50, "#7a5a3a", 6) + path("M-14 -50 q14 -24 28 0", "none", "#3a2a1c", 5), 330, 880, 1.7, 1)
    b += glow(1300, 80, 300, "#fff2c8", .4)
    return b


def town_moonlight():
    b = stars(11, 100, 560, "#0a0d2c", "#2e3468") + moon(1190, 170, 66)
    b += hills(520, "#1a2038", 7, 30) + town(800, 700, 1.7, night=True, lit=True, seed=11)
    b += river(690, H, ("#2a3868", "#0e1430"), 5, .7) + moon_column(1190, 690, 900)
    b += vgrad(0, 640, W, 260, "#2a2e48", "#0e1020") + "".join(ell(x, y, 30, 8, "#5a5a74", op(.5)) for x, y in ((180, 760), (440, 830), (720, 790), (1000, 860), (1300, 800), (1480, 850)))
    b += lantern_post(1480, 800, 1.1) + lantern_post(120, 780, 1.0)
    b += woman(420, 880, 1.5, 1, dress="#c8d4e8", hair="#e8c070", style="long", arm=[(30, 50), (50, 40)]) + woman(560, 870, 1.4, 1, dress="#e8c8d0", hair="#e8d090", style="long", arm=[(40, 40), (60, 40)])
    b += nn(1020, 890, 1.6, -1, arm=[(-40, 60), (-80, 40)])
    return b


def ash_bench():
    b = dusk_sky(480) + clouds(14, 6, 60, 260, "#fff4e0", .6) + river(520, 760, ("#d8a07a", "#6a7aa8"), 6, .55)
    b += terrace_hill(900, 300, 1700, 560, 3) + town(1200, 540, .7, seed=5) + hill(520, "#4a6a3a", 9, 18)
    b += vgrad(0, 740, W, 160, "#6a8a3a", "#3a5a28") + tufts(4, 770, 880, 40, "#9ab04a")
    b += g(path("M-90 0 C-96 -50 -60 -80 0 -82 C60 -80 96 -50 90 0 Z", "#3a2a1e") + path("M-60 -62 L60 -62", "none", "#241a12", 6), 500, 720, 1.2)
    for x, y, sc in ((380, 700, .8), (470, 690, .7), (560, 705, .75)):
        b += man(x, y + 6, sc * .5, 1, coat=("#a8584a", "#6a8aa8", "#d8b84a")[int(x) % 3], hair="#efe8d0", style="short")
    b += "".join(sail(x, 600, s, "#f4ecd8") for x, s in ((300, .6), (700, .8), (1000, .5)))
    b += ash_tree(220, 880, 1.4) + bench(300, 880, 1.5) + nn(310, 880, 1.5, 1, sit=True, seat=None, arm=[(30, 60), (70, 60)])
    return b


def commers():
    b = day_sky(360, True) + clouds(21, 4, 40, 200) + "".join(rect(x, 140, 8, 260, "#3a2a20") + path(f"M{x+8} 150 L{x+160} 175 L{x+8} 205 Z", c) for x, c in ((160, "#c83a3a"), (520, "#ffffff"), (880, "#2a5aa8"), (1250, "#c83a3a")))
    b += rect(60, 280, 1480, 360, "#e0d4b4") + path("M40 284 L800 190 L1560 284 Z", "#8a4a3a") + rect(660, 360, 280, 90, "#4a5a82") + "".join(rect(x, 340, 80, 100, "#9ab0c8") for x in (150, 300, 1100, 1300)) + rect(640, 420, 320, 40, "#c8a050")
    b += vgrad(0, 640, W, 260, "#7a8a4a", "#4a5a2c") + rect(0, 700, W, 14, "#e8e2d2") + "".join(rect(x, 650, 12, 90, "#e8e2d2") for x in range(0, W, 80))
    b += g("".join(ell(x, y, 96, 40, "#3f6a34") for x, y in ((0, 0), (110, 30), (-110, 28), (60, -40), (-60, -40))) + rect(-70, 20, 140, 100, "#6a4a30") + "".join(rect(x, 20, 8, 100, "#4a3020") for x in (-60, 60)), 250, 780, 1.0)
    for x in (480, 800, 1120):
        b += table(x, 760, 330, 140, "#8a6a40")
        b += "".join(cup(x + dx, 748, .8) for dx in (-90, 0, 90))
    b += "".join(man(x, y, s, f, coat=c, hair=h, style="short") + cap(x, y, s, f, cc) for x, y, s, f, c, h, cc in ((410, 830, .95, 1, "#2a5a3a", "#3a2a1c", "#b02838"), (540, 840, .95, -1, "#3a3a6a", "#8a5a2c", "#2a5aa8"), (740, 850, 1.0, 1, "#5a2a3a", "#2a1c14", "#2a8a4a"),
                                                                    (880, 850, 1.0, -1, "#2a5a3a", "#b88a4a", "#b02838"), (1060, 840, .95, 1, "#3a3a6a", "#3a2a1c", "#2a5aa8"), (1190, 835, .95, -1, "#5a2a3a", "#8a5a2c", "#2a8a4a")))
    b += g(ell(0, -30, 80, 36, "#e8e0d0") + ell(-60, -50, 36, 28, "#e8e0d0") + circ(-84, -62, 5, "#1c1614") + rect(-60, -8, 20, 24, "#e8e0d0") + rect(40, -8, 20, 24, "#e8e0d0"), 640, 880, 1.0)
    b += "".join(man(x, 905, s, 1, coat=c, hair="#3a2a1c", style="short") for x, s, c in ((1380, .9, "#5a4a3a"), (1450, .85, "#3a5a6a"), (1500, .8, "#6a4a3a")))
    b += nn(1280, 930, 1.5, -1, arm=[(-20, 70), (-40, 70)])
    return b


def meeting():
    b = dusk_sky(420) + hill(430, "#6a7a58", 12, 20) + "".join(rect(x, 300, 170, 200, "#e0d4b4") + path(f"M{x-10} 304 L{x+85} 220 L{x+180} 304 Z", "#8a4a3a") + rect(x + 60, 360, 50, 60, "#ffd890") for x in (200, 620, 1080, 1360))
    b += vgrad(0, 480, W, 420, "#8a9a58", "#5a6a38") + small_people(33, 7, 540, 640, 60, 1540, .34, .42) + "".join(rect(x, 520, 10, 80, "#5a4a3a") for x in range(0, W, 120)) + "".join(rect(0, y, W, 6, "#5a4a3a") for y in (535, 565))
    b += tree(150, 620, 360, seed=41) + tree(1500, 620, 380, seed=42, leaf=("#c8982c", "#d8b040", "#7a9a4a")) + vgrad(0, 700, W, 200, "#a89868", "#6a5a3a")
    b += nn(560, 900, 1.9, 1, arm=[(30, 70), (60, 60)], tilt=-6)
    b += gagin(1050, 900, 1.8, -1, arm=[(-30, 70), (-50, 50)]) + cap(1050, 900, 1.8, -1, "#3a4a6a")
    b += asya(1270, 900, 1.8, -1, arm=[(-20, 60), (-30, 60)]) + straw_hat(1270, 900, 1.8, -1, True, .9)
    b += g(path("M0 -150 Q30 -130 14 -100", "none", "#6a7a52", 24), 1190, 900, 1.8, 1)
    return b


def vineyard_house():
    b = dusk_sky(560) + clouds(51, 5, 60, 280, "#ffe8c8", .65) + river(480, 740, ("#e8b890", "#b8c0d8"), 9, .5) + hill(470, "#6a7a58", 5, 14)
    b += town(1220, 520, .62, seed=2) + rect(0, 740, W, 160, "#4a5a30")
    b += path("M0 900 L0 640 C300 560 700 420 1100 300 L1600 240 L1600 900 Z", "#7a8a48") + vine_rows(100, 1500, 330, 760, 15, 6) + path("M300 900 C500 700 800 520 1160 330", "none", "#c8b48a", 80)
    b += half_timber(1320, 330, 1.35, lit=False, wall_="#f6ecd8")
    b += gagin(520, 870, 1.5, 1, arm=[(30, 70), (60, 60)]) + cap(520, 870, 1.5, 1, "#3a4a6a")
    b += nn(780, 760, 1.2, 1, arm=[(30, 70), (60, 60)]) + asya(960, 650, .9, 1, arm=[(20, 60), (30, 60)]) + straw_hat(960, 650, .9, 1, True, .9)
    return b


def supper_terrace():
    b = stars(61, 60, 420, "#242a64", "#c8788a") + rect(0, 380, W, 540, "#2a2c48") + hills(430, "#2a3052", 3, 24) + river(470, 700, ("#6a5a88", "#242a58"), 4, .5) + moon(1350, 150, 52)
    b += "".join(rect(x, y, 6, 6, "#ffd27a") for x, y in ((220, 520), (320, 560), (860, 500), (1200, 540), (1400, 520))) + town(900, 540, .6, night=True, seed=8) 
    b += vgrad(0, 640, W, 260, "#4a4630", "#201c12") + g(rect(-380, 0, 760, 24, "#7a5a38", 4) + rect(-340, 24, 22, 150, "#5a3a24") + rect(318, 24, 22, 150, "#5a3a24"), 800, 700, 1.0)
    b += g(rect(-330, -4, 660, 10, "#efe8d8"), 800, 704, 1.0) + g(plate(0, 0, "#c8403c", .9) + plate(150, 6, "#d8b84a", .9), 640, 700, 1.0) + cup(980, 700, 1) + g(path("M-20 0 L-20 -80 L-14 -110 L14 -110 L20 -80 L20 0 Z", "#e8f0e8") + rect(-16, -140, 32, 34, "#d8c8a0", 4), 860, 700, 1.0)
    b += lamp(790, 690, .9, "#c8603c") + gagin(430, 880, 1.7, 1, sit=True, seat="#5a3a24", arm=[(40, 60), (70, 60)]) + nn(1190, 880, 1.7, -1, sit=True, seat="#5a3a24", arm=[(-40, 60), (-70, 60)])
    b += asya(1010, 650, 1.1, -1, arm=[(-20, 60), (-30, 70)])
    b += woman(180, 900, 1.5, 1, dress="#5a4a52", hair="#8a8a88", style="bun", wide=1.2, arm=[(40, 60), (90, 50)], arm2=[(30, 60), (70, 50)]) + g(rect(-60, -8, 120, 10, "#7a5a38", 3) + ell(-20, -18, 24, 10, "#e8f0e8") + ell(30, -18, 16, 8, "#c8403c"), 270, 770, 1.0)
    return b


def moon_boat():
    b = stars(71, 120, 520, "#080c26", "#262c58") + moon(1260, 160, 60) + hills(520, "#14183a", 4, 28) + river(500, H, ("#33407a", "#0a0e26"), 6, .7) + moon_column(1260, 500, 900)
    b += town(380, 530, .5, night=True, seed=3) + "".join(circ(x, 560, 7, "#ffa860", op(.8)) for x in (120, 250, 560, 640))
    b += g(path("M-180 0 L180 0 L140 40 L-140 40 Z", "#4a2e20") + rect(-170, -8, 340, 12, "#6a4a30"), 760, 760, 1.2)
    b += g(path("M0 0 L-220 130", "none", "#5a3a24", 8) + path("M0 0 L240 110", "none", "#5a3a24", 8), 760, 700, 1.0) + nn(850, 748, 1.1, -1, sit=True, arm=[(-30, 60), (-60, 50)])
    b += man(670, 750, 1.0, 1, coat="#4a4034", hair="#b8b8b0", style="short", arm=[(40, 40), (90, 20)], arm2=[(30, 30), (70, 40)]) + g(line(0, 0, 160, 120, "#2a1c14", 8), 700, 650, 1.0)
    b += gagin(150, 560, .6, 1, arm=[(20, 40), (40, 20)]) + asya(70, 560, .55, 1, arm=[(30, 20), (40, 10)]) + rect(0, 540, 220, 40, "#14183a")
    return b


def morning_garden():
    b = day_sky(500, True) + glow(1300, 100, 330, "#fff4c8", .5) + clouds(81, 4, 50, 200, "#fff", .6) + hills(470, "#8aaa60", 12, 20)
    b += g("".join(rect(x, 0, 190, 330, c) + path(f"M{x-16} 4 L{x+95} -90 L{x+206} 4 Z", "#8a4a3a") + rect(x + 55, 90, 80, 100, "#9ab8d0") for x, c in ((0, "#efe2c0"),)), 1000, 480, 1.0)
    b += vgrad(0, 540, W, 360, "#8aaa4a", "#4a6a2c") + tufts(6, 600, 880, 70, "#b8c860") + "".join(circ(x, y, r_, c) for x, y, r_, c in ((300, 700, 14, "#e8a0c0"), (360, 740, 12, "#f4d870"), (1150, 720, 13, "#c8404c"), (1230, 760, 11, "#f0f0e8")))
    b += tree(150, 650, 420, seed=3) + bench(700, 800, 1.6) + g(rect(-70, -4, 140, 8, "#7a5a38") + cup(-20, -4, .7) + cup(30, -4, .7), 880, 700, 1.0) 
    b += nn(680, 870, 1.55, 1, sit=True, arm=[(30, 60), (70, 50)]) + gagin(1020, 870, 1.65, -1, arm=[(-30, 60), (-60, 50)]) + round_hat(1020, 870, 1.65, -1)
    b += "".join(path(f"M{x} {y} q8 -10 16 0 q8 -10 16 0", "none", "#2a2420", 3) for x, y in ((420, 150), (520, 110), (260, 220)))
    return b


def ruin_path():
    b = day_sky(420) + clouds(91, 4, 40, 200) + hill(420, "#6a7a68", 3, 24) + river(300, 460, ("#bcd0dc", "#8aa8bc"), 3, .3) + hill(500, "#4a6a42", 4, 30)
    b += path("M0 900 L0 520 C300 480 500 520 700 580 L1000 640 L1600 600 L1600 900 Z", "#5a7a40") + path("M200 900 C400 760 700 700 1000 640", "none", "#b8a880", 70)
    b += ruin(1180, 700, 1.25) + "".join(tree(x, y, h, seed=100 + i, leaf=("#3a5a30", "#4a6a38", "#2e4a28")) for i, (x, y, h) in enumerate(((130, 760, 380), (330, 700, 300), (560, 690, 260), (1500, 760, 360))))
    b += path("M0 860 C260 800 520 840 800 760", "none", "#8ab0c8", 22, op(.8)) 
    b += asya(1060, 500, .55, 1, arm=[(20, 50), (40, 40)]) + straw_hat(1060, 500, .55, 1, True, .9)
    b += gagin(600, 800, 1.2, 1, arm=[(30, 60), (70, 40)]) + cap(600, 800, 1.2, 1, "#3a4a6a") + nn(760, 770, 1.1, 1, arm=[(30, 70), (60, 60)])
    return b


def beer_stall():
    b = day_sky(520) + clouds(92, 4, 50, 260) + hill(560, "#6a8a5a", 5, 30) + rect(0, 560, W, 340, "#6a7a48")
    b += path("M1000 580 L1000 400 L1400 400 L1400 580 Z", "#6a665a") + "".join(rect(1000 + k * 60, 372, 34, 30, "#6a665a") for k in range(7)) + path("M1400 580 L1400 440 L1600 440 L1600 580 Z", "#7a766a")
    b += ell(180, 660, 120, 60, "#4a6a38") + tree(180, 700, 300, seed=71, leaf=("#4a7a3a", "#5a8a42", "#3a6a30")) + ell(1500, 780, 120, 40, "#3a6a2a")
    b += g(rect(-100, -190, 200, 190, "#7a5a38") + path("M-124 -190 L0 -270 L124 -190 Z", "#5a3a28") + rect(-80, -110, 160, 70, "#3a2a1c") + rect(-70, -150, 140, 10, "#c8a050"), 1230, 800, 1.2)
    b += woman(1230, 790, .9, -1, dress="#5a4a52", hair="#bcbcbc", style="bun", wide=1.0, sit=True, arm=[(-30, 50), (-50, 60)], arm2=[(-20, 60), (-40, 60)]) + glasses(1230, 790, .9, -1)
    b += g(rect(-190, -8, 380, 14, "#6a4a30") + rect(-170, 6, 14, 60, "#4a3020") + rect(156, 6, 14, 60, "#4a3020"), 540, 840, 1.0) + g(ell(0, -10, 22, 6, "#c8c8d0") + rect(-18, -32, 36, 26, "#d8d8e0", 4) + rect(-18, -32, 36, 8, "#f8f4e8", 4), 500, 780, 1.0) + g(ell(0, -10, 22, 6, "#c8c8d0") + rect(-18, -32, 36, 26, "#d8d8e0", 4) + rect(-18, -32, 36, 8, "#f8f4e8", 4), 600, 780, 1.0)
    b += gagin(380, 880, 1.65, 1, sit=True, seat="#6a4a30", arm=[(40, 60), (70, 50)]) + nn(700, 880, 1.65, -1, sit=True, seat="#6a4a30", arm=[(-40, 60), (-70, 50)])
    b += asya(1130, 404, 1.15, -1, sit=True, arm=[(-30, 60), (-60, 40)]) + muslin(1130, 404, 1.15, -1)
    b += "".join(path(f"M{x} {y} q10 -12 20 0 q-10 14 -20 0 Z", "#3a6a8a", e=op(.8)) for x, y in ((880, 560), (920, 600)))
    return b


def the_new_role():
    b = room("#b8a078", "#a08a62", lit=True, win=False, rugcol="#4a3a5a") + window(160, 110, 300, 360, ("#aecce0", "#e8eee6"), rain=False, seed=8, curtain="#7a4a44") + glow(800, 420, 800, "#ffe0a0", .3)
    b += g(rect(-380, 0, 760, 22, "#6a4a30", 4) + rect(-350, 22, 24, 160, "#4a3020") + rect(326, 22, 24, 160, "#4a3020") + rect(-390, -6, 780, 12, "#f4efe2"), 800, 680, 1.0)
    b += g(plate(0, 0, "#b8602c", .85) + plate(210, 4, "#d8b84a", .85) + plate(-210, 4, "#c8803c", .85), 800, 686, 1.0) + g(path("M-14 0 L-12 -50 L12 -50 L14 0 Z", "#e8f0f8", e=op(.75)) + rect(-14, -2, 28, 6, "#e8f0f8"), 880, 680, 1.0)
    b += gagin(380, 900, 1.75, 1, sit=True, seat="#5a3a24", arm=[(40, 60), (80, 50)]) + nn(1230, 900, 1.75, -1, sit=True, seat="#5a3a24", arm=[(-40, 60), (-70, 50)])
    b += asya(800, 740, 1.55, 1, sit=True, seat="#5a3a24", dress="#8a4a6a", arm=[(20, 70), (70, 60)], arm2=[(10, 70), (50, 70)], tilt=-2)
    b += g(path("M0 0 L50 -20 L56 0 Z", "#f4f0e6"), 830, 520, 1.0)
    return b


def frau_louise_house():
    b = stars(111, 60, 380, "#242a64", "#a8688a") + rect(0, 380, W, 520, "#3a3550")
    b += "".join(rect(x, 80, 300, 820, c) + path(f"M{x-10} 84 L{x+150} -10 L{x+310} 84 Z", "#4a3040") for x, c in ((0, "#6a5a6a"), (1300, "#6a5a6a"))) + cobbles(740, 8, "#4a4458")
    # the hunched bird house
    b += rect(520, 120, 520, 620, "#7a6a58") + rect(480, 300, 600, 120, "#82705e") + rect(440, 420, 680, 130, "#8a7662") + rect(400, 550, 760, 200, "#927e6a")
    b += path("M500 124 L780 20 L1060 124 Z", "#4a2a2a") + path("M780 40 L780 -20 L900 -60 L860 -20 Z", "#3a2a24")
    b += "".join(line(x, 300, x + 40, 420, "#2a1c18", 8) for x in range(540, 1040, 80)) + "".join(line(x, 420, x + 40, 550, "#2a1c18", 8) for x in range(500, 1100, 90))
    for x, y in ((620, 200), (880, 200), (620, 340), (880, 340), (600, 470), (900, 470), (580, 610), (920, 610)):
        b += rect(x, y, 60, 70, "#2a2a44")
    b += rect(740, 340, 90, 80, "#ffd27a") + glow(785, 380, 260, "#ffc873", .5) + rect(740, 340, 90, 80, "#ffd27a") + line(785, 340, 785, 420, "#2a1c18", 6) + rect(700, 620, 120, 120, "#4a2e20")
    b += g(asya(0, 0, 1.0, 1, arm=[(30, 20), (40, 10)]), 795, 450, .38) + g(louise(0, 0, 1, -1), 840, 450, .3)
    b += g(path("M0 0 C20 -10 40 -10 60 0", "none", "#5a8a3a", 5) + circ(14, -10, 8, "#e04a4a") + circ(32, -14, 8, "#e04a4a") + circ(48, -8, 8, "#e04a4a"), 760, 510, 1.0)
    b += lantern_post(1200, 800, 1.1) + gagin(560, 890, 1.6, 1, arm=[(30, 50), (50, 0)]) + cap(560, 890, 1.6, 1, "#3a4a6a") + nn(380, 900, 1.6, 1, arm=[(30, 70), (60, 60)])
    return b


def asya_sewing():
    b = room("#a8967a", "#988468", lit=False, win=False, rugcol="#5a4a3c") + window(520, 100, 400, 420, ("#9cc4e0", "#f0eee0"), rain=False, seed=12, curtain="#8a7a6a") + glow(720, 400, 800, "#fff0c8", .25)
    b += g(rect(-60, -4, 120, 8, "#6a4a30") + rect(-4, -90, 8, 90, "#6a4a30") + rect(-50, -90, 100, 6, "#6a4a30") + rect(-44, -158, 88, 70, "#e8e0c8", 3) + "".join(line(-36, -146 + k * 12, 36, -146 + k * 12, "#b84a4a", 3) for k in range(5)), 640, 700, 1.4)
    b += asya(560, 900, 1.9, 1, dress="#7a6a58", sit=True, seat="#5a3a24", arm=[(60, 70), (120, 50)], arm2=[(50, 70), (100, 70)], tilt=6)
    b += gagin(1120, 900, 1.8, -1, arm=[(-30, 70), (-60, 60)]) + round_hat(1120, 900, 1.8, -1) + nn(1360, 900, 1.8, -1, arm=[(-30, 70), (-60, 60)])
    return b


def oak_sketch():
    b = day_sky(520, True) + clouds(131, 5, 30, 220) + hill(480, "#7a9a60", 6, 26) + hill(560, "#5a7a46", 7, 22) + vgrad(0, 600, W, 300, "#6a8a40", "#3a5a28") + tufts(2, 650, 880, 60, "#aac860")
    b += g(path("M-60 0 C-80 -200 -50 -320 -20 -430 L40 -430 C70 -320 90 -200 70 0 Z", "#4a3426") + ell(-6, -230, 22, 60, "#1c1410") + "".join(ell(dx, -dy, rx, ry, c) for dx, dy, rx, ry, c in ((-180, 440, 150, 70, "#3f6a34"), (150, 470, 170, 76, "#4e7a3a"), (0, 540, 180, 80, "#33582c"), (-90, 500, 130, 60, "#4e7a3a"), (220, 400, 120, 56, "#3f6a34"), (-250, 380, 100, 50, "#4e7a3a"))), 1230, 800, 1.2)
    b += g(rect(-70, -40, 140, 44, "#8a8678", 14), 560, 830, 1.0) + gagin(540, 835, 1.5, -1, sit=True, seat=None, arm=[(-40, 60), (-80, 40)]) + round_hat(540, 835, 1.5, -1, True) + g(rect(0, -40, 70, 90, "#f4efe2", 3) + line(8, -30, 60, -10, "#5a4a3a", 3), 460, 700, 1.0)
    b += nn(890, 890, 1.0, -1, sit=True, arm=[(-30, 50), (-70, 60)]) + g(rect(-24, -14, 48, 30, "#5a2a2a", 3) + rect(-24, -14, 48, 6, "#e8e0c8"), 780, 850, 1.0)
    return b


def bed(x, y, s=1.0, quilt="#6a4a5c", sheet="#e6dfcf", flip=1):
    return g(rect(-180, -120, 360, 34, "#4a2e1c", 6) + rect(-190, -190, 16, 190, "#4a2e1c") + rect(174, -150, 16, 150, "#4a2e1c") + rect(-170, -150, 340, 70, sheet, 14)
             + path("M-60 -140 C-20 -170 140 -170 170 -140 L170 -86 L-60 -86 Z", quilt) + ell(-120, -154, 52, 20, "#f4efe2"), x, y, s, flip)


def chair(x, y, s=1.0, col="#4a2e1c", flip=1):
    return g(rect(-40, -90, 80, 14, col, 5) + rect(-38, -76, 10, 76, col) + rect(28, -76, 10, 76, col) + rect(-42, -200, 12, 118, col, 5), x, y, s, flip)


def paper(x, y, w, h, rot=0, text=True, col="#f1ead6"):
    b = rect(0, 0, w, h, col, 3, 'stroke="#c8bc9c" stroke-width="2"')
    if text:
        b += "".join(line(12, 16 + i * 12, w - 12 - (i % 3) * 14, 16 + i * 12, "#5a4a3a", 2, op(.6)) for i in range(int((h - 20) / 12)))
    return f'<g transform="translate({x} {y}) rotate({rot})">{b}</g>'


def easel(x, y, s=1.0, canvas="#f2ecdc", scene=True):
    b = line(-70, 0, -10, -330, "#5a3a24", 10) + line(70, 0, 10, -330, "#5a3a24", 10) + line(0, 0, 0, -300, "#5a3a24", 8) + rect(-110, -330, 220, 170, canvas, 3, 'stroke="#8a6a44" stroke-width="5"')
    if scene:
        b += rect(-100, -320, 200, 150, "#a8c8e0") + path("M-100 -230 C-60 -270 -10 -240 40 -262 C70 -276 90 -252 100 -250 L100 -170 L-100 -170 Z", "#5a7a48") + path("M-100 -190 C-40 -200 20 -176 100 -196 L100 -170 L-100 -170 Z", "#3a5a34")
    return g(b, x, y, s)


def child_fig(x, y, s=1.0, flip=1, col="#9a6a6a", hair="#120e0e", style="short", arm=None):
    return g(woman(0, 0, 1, 1, col, hair, style, arm=arm, wide=.85), x, y, s * .6, flip)


def piano_up(x, y, s=1.0, flip=1):
    return piano(x, y, s) if flip == 1 else g(piano(0, 0, 1), x, y, s, -1)


def asya_reading():
    b = room("#a08a68", "#8e7a5a", lit=False, win=False, rugcol="#5a3a3c") + window(1100, 100, 320, 380, ("#aecce0", "#e8eee6"), rain=False, seed=17, curtain="#6a5a4a") + glow(1250, 300, 700, "#fff0c8", .25)
    b += rect(80, 130, 340, 470, "#4a3020") + "".join(rect(96, 150 + k * 90, 308, 76, "#2a1c14") + "".join(rect(104 + i * 22, 160 + k * 90, 16, 62, c) for i, c in zip(range(13), ("#8a3a3a", "#3a5a7a", "#c8a050", "#4a6a4a", "#7a4a7a") * 3)) for k in range(5))
    b += g(rect(-190, 0, 380, 20, "#6a4a30", 4) + rect(-170, 20, 20, 150, "#4a3020") + rect(150, 20, 20, 150, "#4a3020"), 700, 680, 1.0) + g(rect(-60, -10, 120, 16, "#8a3a3a", 3) + rect(-56, -18, 112, 10, "#f2ecdc", 2), 640, 680, 1.0)
    b += asya(560, 900, 1.8, 1, dress="#7a6a8a", sit=True, seat="#5a3a24", arm=[(30, 70), (-10, -60)], arm2=[(20, 70), (-24, -76)], tilt=14) + nn(1090, 900, 1.8, -1, arm=[(-30, 70), (-70, 50)], tilt=-4)
    return b


def arbour_overheard():
    b = dusk_sky(420) + hill(430, "#4a5a48", 3, 18) + vgrad(0, 440, W, 460, "#5a7a42", "#2a4426") + tufts(5, 700, 880, 60, "#8aaa50")
    b += g(path("M-260 0 C-270 -240 -150 -380 0 -390 C150 -380 270 -240 260 0 Z", "#3a5a34") + "".join(ell(dx, -dy, 60, 34, c) for dx, dy, c in ((-180, 120, "#4a6a3a"), (160, 260, "#2e4a2a"), (0, 340, "#3a5a34"), (-120, 280, "#4a7a3a"), (120, 90, "#3a5a34"))) + path("M-150 0 C-150 -160 -110 -240 0 -250 C110 -240 150 -160 150 0 Z", "#16200f") + "".join(line(x, 0, x, -250, "#6a5a3a", 5, op(.7)) for x in range(-130, 140, 40)) + glow(0, -120, 200, "#ffc873", .25), 800, 760, 1.5)
    b += g(asya(0, 0, 1.0, 1, arm=[(30, 60), (60, 20)]), 760, 760, 1.0) + g(gagin(0, 0, 1.0, -1, arm=[(-30, 60), (-30, 20)]), 850, 760, 1.0)
    b += g(rect(-4, -110, 8, 110, "#5a4a3a") + rect(-4, -110, 8, 110, "#5a4a3a"), 120, 880, 1.2) + "".join(g(rect(-5, -120, 10, 120, "#5a4a3a"), x, 890, 1.2) for x in (60, 260, 360)) + rect(0, 770, 420, 9, "#5a4a3a") + rect(0, 810, 420, 9, "#5a4a3a")
    b += nn(220, 900, 1.7, 1, arm=[(30, 40), (50, 30)], tilt=-8)
    b += "".join(path(f"M{x} {y} q6 -8 12 0 q6 -8 12 0", "none", "#1c1814", 3) for x, y in ((1200, 200), (1280, 150)))
    return b


def hills_walk():
    b = day_sky(460, True) + clouds(7, 6, 40, 260) + hill(430, "#8a9a70", 6, 34) + hill(500, "#5a7a50", 8, 30) + g(path("M-120 0 L-60 -120 L0 -60 L60 -150 L130 0 Z", "#4a4a46"), 1260, 520, 2.2, 1)
    b += vgrad(0, 540, W, 360, "#7aa04a", "#4a6a2c") + path("M200 900 C500 760 900 680 1400 640 L1600 640 L1600 690 C1100 720 800 800 600 900 Z", "#bca870")
    b += "".join(g(rect(-8, -70, 16, 70, "#3a2a1c") + ell(0, -90, 52, 40, "#4e7a3a") + circ(-14, -90, 8, "#d8483c") + circ(18, -100, 8, "#d8483c"), 1000 + k * 110, 640 + (k % 2) * 14, .9 + k * .04) for k in range(5))
    b += g(rect(-70, -100, 140, 100, "#e4d8b8") + path("M-86 -100 L0 -170 L86 -100 Z", "#8a4a3a") + rect(-12, -66, 28, 66, "#4a3024") + rect(60, -56, 14, 60, "#3a5a8a"), 1480, 560, 1.0) + g(rect(-20, -150, 40, 150, "#d8ccb0") + path("M-24 -150 L0 -210 L24 -150 Z", "#5a4a4a"), 1180, 540, 1.0)
    b += "".join(g(line(0, 0, 0, -40, "#d8483c", 4) + ell(0, -50, 10, 6, "#f4f0e6"), x, y, 1.0) for x, y in ((480, 700), (560, 720), (420, 740)))
    b += nn(680, 880, 1.8, 1, arm=[(30, 60), (60, 70)], arm2=[(-20, 60), (-50, 70)]) + g(rect(-40, -226, 56, 70, "#6a4a2a", 8) + rect(-44, -170, 64, 8, "#3a2a1c"), 660, 880, 1.8, 1) 
    return b


def ash_bench_talk():
    b = dusk_sky(480) + clouds(19, 6, 60, 260, "#fff4e0", .6) + river(520, 760, ("#d8a07a", "#6a7aa8"), 6, .55)
    b += terrace_hill(900, 300, 1700, 560, 3) + town(1200, 540, .7, seed=5) + hill(520, "#4a6a3a", 9, 18) + vgrad(0, 740, W, 160, "#6a8a3a", "#3a5a28") + tufts(4, 770, 880, 40, "#9ab04a")
    b += ash_tree(250, 880, 1.5) + bench(620, 880, 1.9)
    b += nn(540, 880, 1.7, -1, sit=True, arm=[(-30, 60), (-70, 60)]) + gagin(720, 880, 1.7, 1, sit=True, arm=[(30, 60), (70, 40)]) + round_hat(720, 880, 1.7, 1, True)
    b += steamer(1150, 770, .4, 1)
    return b


def father_house():
    b = wall("#5a4a40", "#4e3e34", "#241810", 640) + glow(700, 400, 700, "#ffc873", .3)
    b += rect(1000, 80, 300, 360, "#2a1c14") + rect(1014, 94, 272, 332, "#16100c") + rect(1100, 94, 6, 332, "#2a1c14") + rect(1014, 240, 272, 6, "#2a1c14")
    b += rect(80, 120, 380, 500, "#3a2418") + "".join(rect(96, 140 + k * 96, 348, 80, "#1c120c") + "".join(rect(104 + i * 22, 150 + k * 96, 16, 66, c) for i, c in zip(range(14), ("#6a2a2a", "#2a4a6a", "#a88040", "#3a5a3a") * 4)) for k in range(5))
    b += "".join(candle(x, y, 1.4) for x, y in ((560, 460), (900, 480)))
    b += rug(760, 850, 640, "#4a2a30")
    b += g(rect(-90, -60, 180, 50, "#4a2a24", 14) + rect(-100, -240, 40, 240, "#5a3228", 10) + rect(60, -240, 40, 240, "#5a3228", 10) + rect(-100, -330, 200, 120, "#5a3228", 24), 760, 850, 1.6)
    b += elder(770, 850, 1.55, 1, coat="#2a2a34", sit=True, seat=None, arm=[(20, 60), (50, 70)]) 
    b += child_fig(650, 880, 1.7, 1, col="#7a6a5a", arm=[(20, 40), (30, 30)]) 
    b += man(1180, 890, 1.6, -1, coat="#2a4a3a", hair="#8a5c30", style="short", wide=.95, arm=[(-30, 60), (-30, 100)])
    return b


def deathbed():
    b = wall("#4a3c38", "#3e302c", "#201410", 640) + glow(760, 460, 800, "#ffc873", .28)
    b += g(rect(-50, -130, 100, 140, "#3a2410", 4) + rect(-40, -120, 80, 120, "#c8a050") + circ(0, -70, 24, "#e4b89a") + path("M-24 0 C-18 -34 18 -34 24 0 Z", "#7a2a2a") + circ(0, -48, 2, "#ffd04a"), 1330, 380, 1.5) + g(ell(0, 0, 8, 8, "#e04a2a") + glow(0, 0, 70, "#ff8a40", .5), 1330, 420, 1.0)
    b += bed(720, 780, 1.9, "#5a4a5a") + g(ell(0, 0, 54, 48, "#e0b8a0") + path("M-44 -8 C-40 -42 40 -44 44 -10 C26 -26 -20 -26 -44 -8 Z", "#bcbcbc") + path("M-14 8 q14 8 28 0", "none", "#8a5a4a", 4) + path("M-26 -4 q8 -6 16 0 M10 -4 q8 -6 16 0", "none", "#6a4a3a", 3), 590, 580, 1.0)
    b += man(430, 900, 1.8, 1, coat="#2a4a3a", hair="#8a5c30", style="short", wide=.95, arm=[(40, 90), (70, 130)], arm2=[(20, 90), (50, 140)], tilt=14)
    b += man(1060, 900, 1.7, -1, coat="#4a4a50", hair="#c8c4bc", style="bald", wide=.85, arm=[(-30, 60), (-50, 70)]) + child_fig(950, 900, 1.9, -1, col="#8a8a9a", arm=[(-20, 40), (-30, 30)])
    b += candle(1120, 640, 1.6)
    return b


def tatyana_church():
    b = vgrad(0, 0, W, 900, "#4a4258", "#241e2c") + "".join(path(f"M{x} 640 L{x} 300 C{x} 180 {x+240} 180 {x+240} 300 L{x+240} 640 Z", "#2e2840") for x in (60, 360, 1000, 1300))
    b += rect(560, 100, 400, 560, "#d8c8a0") + rect(574, 114, 372, 530, "#b8d0e0") + glow(760, 380, 600, "#f4f0d0", .5) + line(760, 114, 760, 644, "#6a5a3a", 14) + line(574, 380, 946, 380, "#6a5a3a", 14)
    b += vgrad(0, 640, W, 260, "#3a3040", "#16101c") + "".join(candle(x, 700, 1.0) for x in (200, 1380)) + small_people(15, 12, 700, 880, 100, 520, .55, .7, ("#5a3a2a", "#3a3a4a", "#4a3a2a")) + small_people(18, 8, 720, 880, 1000, 1500, .55, .7)
    b += woman(800, 760, 2.0, -1, dress="#3a2a2a", hair="#2a1c1c", style="scarf", arm=[(-20, 60), (-30, 50)], arm2=[(-10, 60), (-20, 40)]) + g(path("M-34 -246 C-28 -230 -24 -200 -50 -170 L50 -170 C40 -200 40 -226 36 -242 Z", "#e0b030"), 800, 760, 2.0, -1)
    b += child_fig(1180, 900, 1.6, -1, col="#4a4a6a", hair="#8a5c30")
    return b


def boarding_school():
    b = wall("#b0a888", "#9a9276", "#4a3626", 660) + rect(560, 110, 480, 280, "#2a3a32", 4) + rect(572, 122, 456, 256, "#34483c") + "".join(line(600, 190 + k * 50, 600 + 120 + k * 60, 190 + k * 50, "#e8e8e0", 3, op(.7)) for k in range(3))
    b += window(120, 120, 240, 300, ("#aecce0", "#e8eee6"), rain=False, seed=3, curtain=None, garden=False) + window(1250, 120, 240, 300, ("#aecce0", "#e8eee6"), rain=False, seed=4, curtain=None, garden=False)
    for k, (yy, sc) in enumerate(((700, .9), (800, 1.1))):
        for xx in (200, 520, 840, 1160, 1480):
            b += g(rect(-70, -70, 140, 8, "#6a4a30") + rect(-60, -62, 10, 70, "#4a3020") + rect(50, -62, 10, 70, "#4a3020"), xx, yy, sc)
    b += "".join(woman(xx, yy + 8, sc * .95, 1, dress="#6a4a3a", hair=hc, style="long", sit=True, arm=[(30, 40), (50, 30)]) for xx, yy, sc, hc in ((200, 700, .9, "#e2b45c"), (520, 700, .9, "#8a5a30"), (1160, 700, .9, "#c8a050"), (1480, 700, .9, "#5a3a20"), (840, 800, 1.1, "#e8c070"), (1480, 800, 1.1, "#8a5a30")))
    b += asya(520, 905, 1.9, 1, dress="#6a4a3a", arm=[(20, 60), (30, 30)]) + man(1200, 760, 1.7, -1, coat="#1c1c24", hair="#6a4a30", style="short", beard=("#6a4a30", 60), arm=[(-30, 60), (-50, 60)])
    return b


def hillside(people=True, pilgrims=False):
    b = day_sky(380, True) + clouds(24, 5, 40, 240) + river(300, 520, ("#a8c8d8", "#7a9ab0"), 5, .35) + hill(470, "#5a7a50", 4, 22) + town(560, 500, .45, seed=4)
    b += path("M0 900 L0 480 C400 440 900 400 1300 330 L1600 300 L1600 900 Z", "#7a9a48") + vine_rows(60, 1560, 420, 860, 31, 7) + half_timber(1330, 340, 1.15, wall_="#f6ecd8")
    b += g(path("M-110 0 C-120 -50 -80 -84 0 -86 C80 -84 120 -50 110 0 Z", "#9a9484"), 600, 820, 1.6)
    if pilgrims:
        b += path("M0 560 C500 540 900 540 1600 580", "none", "#c8b48a", 26) + "".join(g(man(0, 0, 1, 1, coat=c, hair="#3a2a1c", style="short") if k % 3 else woman(0, 0, 1, 1, dress=c, hair="#8a5a30", style="scarf"), 120 + k * 52, 556 + (k % 2) * 8, .26) for k, c in enumerate(("#4a3a2a", "#6a4a4a", "#3a4a5a", "#7a6a4a") * 6))
        b += "".join(g(line(0, 0, 0, -90, "#3a2a1c", 5) + line(-18, -66, 18, -66, "#3a2a1c", 5), x, 556, .5) for x in (260, 780, 1180)) + g(rect(0, -110, 60, 80, "#b83a3a", 3) + line(0, -110, 0, 0, "#3a2a1c", 4), 620, 556, .6)
    return b


def vineyard_return():
    b = hillside()
    b += asya(760, 830, 1.65, -1, dress="#efe6d0", sit=True, arm=[(-20, 60), (-40, 50)]) + nn(480, 830, 1.65, 1, sit=True, arm=[(30, 60), (70, 50)])
    b += gagin(1330, 360, .75, 1, arm=[(20, 50), (40, 40)]) + steamer(1000, 330, .35, -1)
    return b


def pilgrims():
    b = hillside(pilgrims=True)
    b += asya(760, 830, 1.65, -1, dress="#efe6d0", sit=True, arm=[(-20, 60), (-40, 50)], tilt=-8) + nn(480, 830, 1.65, 1, sit=True, arm=[(30, 60), (70, 50)])
    return b


def waltz():
    b = room("#b0986e", "#9c845c", lit=True, win=False, rugcol="#5a3a3c") + window(1180, 100, 300, 380, ("#aecce0", "#f4eed6"), rain=False, seed=23, curtain="#7a4a44") + glow(900, 380, 900, "#fff0c8", .3)
    b += piano(330, 700, 1.25) + gagin(520, 900, 1.7, -1, sit=True, seat="#5a3a24", arm=[(-50, 60), (-90, 20)], arm2=[(-30, 60), (-80, 30)])
    b += asya(920, 900, 1.8, -1, dress="#efe6d0", arm=[(-30, 40), (-60, 20)], arm2=[(20, 40), (50, 50)], tilt=-6) + nn(1010, 900, 1.8, 1, arm=[(40, 40), (60, 20)], arm2=[(-20, 60), (-40, 50)], tilt=6)
    b += "".join(path(f"M{x} {y} C{x+60} {y-40} {x+120} {y-40} {x+160} {y}", "none", "#f4e8c0", 4, op(.5)) for x, y in ((760, 760), (900, 700), (1060, 780)))
    return b


def boat_night():
    b = stars(141, 220, 540, "#06091e", "#1e244e") + hills(540, "#10142e", 6, 24) + river(520, H, ("#1e2a5a", "#080c20"), 8, .5)
    r = R(41)
    b += "".join(circ(r.uniform(0, W), r.uniform(560, 890), r.uniform(1.5, 3.5), "#e8e8d0", op(f"{r.uniform(.3, .8):.2f}")) for _ in range(80))
    b += "".join(rect(x, 560, 5, 5, "#ffa860") for x in (160, 240, 620, 700)) + town(300, 560, .45, night=True, seed=9)
    b += g(path("M-200 0 L200 0 L150 44 L-150 44 Z", "#4a2e20") + rect(-190, -8, 380, 12, "#6a4a30"), 800, 760, 1.2) + g(path("M0 0 L-240 140", "none", "#5a3a24", 8) + path("M0 0 L260 120", "none", "#5a3a24", 8), 800, 700, 1.0)
    b += man(660, 756, 1.1, 1, coat="#4a4034", hair="#b8b8b0", style="short", sit=True, arm=[(40, 50), (70, 60)], tilt=14) + nn(930, 756, 1.1, -1, sit=True, arm=[(-30, 50), (-60, 40)], tilt=-10)
    b += g(path("M0 0 C14 -10 26 -10 40 0", "none", "#2a4a28", 6) + ell(14, -14, 40, 22, "#1c3a1c") + ell(2, -34, 10, 8, "#7a5a3a") + path("M12 -34 l12 -3 l-10 8 Z", "#7a5a3a"), 1380, 720, 1.4)
    b += glow(1100, 400, 400, "#f4e8c0", .1)
    return b


def road_to_house():
    b = day_sky(420, True) + clouds(25, 5, 50, 250) + hill(400, "#7a9a60", 3, 26) + vgrad(0, 440, W, 460, "#7aa04a", "#4a6a2c") + vine_rows(40, 1560, 450, 640, 12, 3)
    b += path("M300 900 C500 760 800 620 1180 430", "none", "#c8b48a", 120) + half_timber(1230, 440, .6, wall_="#f6ecd8") + tree(120, 760, 400, seed=4) + tree(1500, 700, 340, seed=5)
    b += g(circ(0, 0, 8, "#e83a3a"), 1000, 760, 1.0) + nn(640, 900, 1.9, 1, arm=[(40, 70), (70, 40)], arm2=[(-30, 60), (-60, 80)], tilt=-4)
    b += "".join(path(f"M{x} {y} q8 -10 16 0 q8 -10 16 0", "none", "#2a2420", 3) for x, y in ((300, 160), (420, 110), (900, 180)))
    return b


def gagin_painting():
    b = room("#b8a478", "#a38e62", lit=True, win=False, rugcol="#5a4a3c") + window(110, 100, 320, 380, ("#aecce0", "#f4eed6"), rain=False, seed=29, curtain="#8a6a54") + glow(700, 380, 900, "#fff0c8", .3)
    b += easel(520, 880, 1.7) + gagin(740, 900, 1.8, -1, arm=[(-20, 80), (-80, 80)], arm2=[(-10, 70), (-60, 90)], tilt=-6) + g(rect(-4, -60, 8, 60, "#6a4a2a") + ell(0, -70, 28, 22, "#d8c8a0") + circ(-8, -74, 5, "#c83a3a") + circ(8, -70, 5, "#3a6aa8"), 620, 860, 1.7)
    b += asya(1130, 900, 1.8, -1, dress="#7a6a8a", sit=True, seat="#5a3a24", arm=[(-30, 60), (-30, 80)], arm2=[(-20, 70), (-30, 90)], tilt=8) + nn(1400, 900, 1.8, -1, sit=True, seat="#5a3a24", arm=[(-30, 60), (-60, 50)])
    return b


def asya_doorway():
    b = stars(151, 40, 420, "#3a3a78", "#d8806a") + rect(0, 400, W, 500, "#2a2c3a") + vgrad(0, 640, W, 260, "#4a5a30", "#1c2414")
    b += rect(300, 120, 1000, 640, "#e0d4b8") + path("M280 124 L800 -10 L1320 124 Z", "#3a2c2c") + "".join(line(x, 120, x + 40, 760, "#241c1c", 8) for x in range(340, 1300, 100))
    b += rect(680, 330, 240, 430, "#ffd890") + glow(800, 540, 560, "#ffc873", .5) + rect(670, 320, 20, 440, "#241c1c") + rect(910, 320, 20, 440, "#241c1c") + rect(670, 320, 260, 20, "#241c1c") + rect(380, 300, 140, 120, "#4a6a8a") + rect(1080, 300, 140, 120, "#4a6a8a")
    b += asya(800, 760, 2.0, 1, dress="#e0d6c0", arm=[(10, 50), (60, -20)], arm2=[(0, 60), (10, 90)], tilt=-6) + nn(300, 900, 1.8, 1, arm=[(30, 60), (60, 40)])
    b += "".join(path(f"M{x} {y} c10 -20 30 -20 40 0", "none", "#5a8a3a", 6) for x, y in ((1250, 840), (1330, 860), (1420, 830)))
    return b


def note_boy():
    b = day_sky(640, True) + "".join(rect(x, 110, 260, 640, c) + path(f"M{x-14} 114 L{x+130} 0 L{x+274} 114 Z", "#7a4a3a") + "".join(line(x, 110 + k * 100, x + 260, 130 + k * 100, "#2a1c18", 7) for k in range(6)) + "".join(rect(x + 30 + 100 * i, 190 + 180 * j, 56, 76, "#7a9ab8") for i in range(2) for j in range(3)) for x, c in ((0, "#e8dcbc"), (300, "#dccaa4"), (1060, "#e4d4b0"), (1340, "#d8c8a0")))
    b += cobbles(640, 11, "#8a8272") + "".join(path(f"M{x} {y} c10 -20 30 -20 40 0", "none", "#6a7a4a", 5) for x, y in ((680, 700), (900, 780), (760, 840)))
    b += nn(560, 900, 2.0, 1, arm=[(50, 70), (90, 90)], tilt=-4) + g(rect(0, 0, 36, 26, "#f4f0e6", 2) + line(4, 6, 30, 6, "#8a7a6a", 2), 720, 650, 1.0) + child_fig(900, 900, 2.2, -1, col="#5a6a8a", hair="#8a5c30", arm=[(-50, 60), (-110, 60)])
    return b


def gagin_enters():
    b = room("#8e8a72", "#7e7a62", lit=False, win=False, rugcol="#4a3a3c") + window(130, 110, 300, 360, ("#aecce0", "#e8eee6"), rain=False, seed=31, curtain="#5a6a5a") + glow(300, 300, 600, "#fff0c8", .25)
    b += g(circ(0, 0, 60, "#f4eed6", 'stroke="#3a2a1c" stroke-width="8"') + line(0, 0, 0, -42, "#1c1410", 6) + line(0, 0, 30, -4, "#1c1410", 6), 760, 230, 1.0)
    b += g(rect(-180, 0, 360, 20, "#6a4a30", 4) + rect(-160, 20, 20, 150, "#4a3020") + rect(140, 20, 20, 150, "#4a3020"), 560, 680, 1.0) + g(rect(0, 0, 70, 6, "#f4f0e6"), 520, 672, 1.0)
    b += nn(480, 900, 1.8, 1, sit=True, seat="#5a3a24", arm=[(40, 60), (80, 50)]) + rect(1130, 220, 220, 480, "#2a1c14") + rect(1146, 236, 188, 460, "#5a3a28") + glow(1240, 460, 500, "#fff0c8", .18)
    b += gagin(1250, 900, 1.8, -1, arm=[(-30, 70), (-60, 60)]) + round_hat(1250, 900, 1.8, -1)
    return b


def asya_fever():
    b = wall("#4a4258", "#3e364c", "#201a18", 640) + glow(760, 440, 700, "#ffc873", .3) + window(1200, 110, 220, 300, ("#080c26", "#222a52"), rain=False, seed=5, curtain="#5a3a4a", garden=False)
    b += bed(640, 800, 2.0, "#7a5a6a") + g(ell(0, 0, 46, 40, "#e8c0a8") + path("M-40 -6 C-44 -44 40 -46 42 -4 C24 -24 -24 -20 -40 -6 Z", "#120e0e") + path("M-22 -2 q8 -4 16 0 M8 -2 q8 -4 16 0", "none", "#5a3a2a", 3) + ell(-20, 10, 8, 5, "#e08a8a", op(.6)), 520, 596, 1.0)
    b += gagin(980, 900, 1.8, -1, sit=True, seat="#5a3a24", arm=[(-50, 70), (-90, 70)], tilt=8) + g(rect(-8, -160, 16, 160, "#5a3a24") + rect(-60, -166, 120, 12, "#5a3a24"), 1170, 900, 1.0) + candle(1170, 640, 1.8)
    b += rect(1330, 280, 200, 560, "#2a1c14") + louise(1440, 890, 1.5, 1, arm=[(-20, 70), (-50, 40)])
    return b


def note_shown():
    b = room("#9a8e72", "#8a7e62", lit=False, win=False, rugcol="#5a4a3c") + window(1150, 110, 300, 360, ("#aecce0", "#e8eee6"), rain=False, seed=32, curtain="#6a5a4a") + glow(1200, 300, 700, "#fff0c8", .22)
    b += g(rect(-200, 0, 400, 20, "#6a4a30", 4) + rect(-180, 20, 20, 150, "#4a3020") + rect(160, 20, 20, 150, "#4a3020"), 780, 690, 1.0)
    b += gagin(520, 900, 1.8, 1, sit=True, seat="#5a3a24", arm=[(40, 60), (70, 40)], arm2=[(30, 90), (60, 100)], tilt=-10) + g(rect(0, 0, 50, 36, "#f4f0e6", 2) + line(6, 10, 40, 10, "#8a7a6a", 2), 600, 760, 1.2)
    b += nn(1040, 900, 1.8, -1, sit=True, seat="#5a3a24", arm=[(-40, 60), (-70, 50)])
    return b


def hanchen_garden():
    b = day_sky(340, True) + clouds(35, 4, 40, 200) + hill(380, "#7a9a60", 5, 20) + vgrad(0, 380, W, 520, "#8aa050", "#5a7030") + tufts(8, 520, 880, 60, "#a8c05a")
    b += rect(0, 360, W, 40, "#8a7a5a") + "".join(rect(x, 300, 14, 120, "#6a5a40") for x in range(0, W, 140)) + g(rect(-120, -110, 240, 110, "#8a6a40") + path("M-140 -110 L0 -190 L140 -110 Z", "#5a3a28") + "".join(rect(-90 + k * 36, -90, 16, 60, "#e8e0c8") for k in range(6)), 1330, 560, 1.2)
    b += tree(160, 560, 380, seed=9) + tree(520, 520, 300, seed=10, leaf=("#4a7a3a", "#5a8a42", "#3a6a30")) + path("M300 700 L1100 640", "none", "#c8b48a", 46)
    b += "".join(g(rect(-5, -40, 10, 40, "#e8dcc0", 3) + circ(0, -46, 6, "#e8dcc0"), 900 + k * 24, 650 - k * 4, 1.0) for k in range(7)) + circ(560, 690, 12, "#6a4a30")
    b += man(380, 760, 1.2, 1, coat="#5a4a3a", hair="#bcbcb0", style="bald", arm=[(40, 40), (90, 20)], arm2=[(30, 40), (60, 30)]) + man(1090, 740, 1.15, -1, coat="#3a4a5a", hair="#bcbcb0", style="bald")
    b += g(rect(-200, -8, 400, 12, "#6a4a30") + rect(-180, 4, 14, 70, "#4a3020") + rect(166, 4, 14, 70, "#4a3020"), 640, 850, 1.0) + g(ell(0, -10, 22, 6, "#c8c8d0") + rect(-18, -32, 36, 26, "#d8d8e0", 4) + rect(-18, -32, 36, 8, "#f8f4e8", 4), 700, 790, 1.0)
    b += nn(560, 900, 1.7, 1, sit=True, seat="#6a4a30", arm=[(30, 60), (70, 50)]) + man(840, 900, 1.7, -1, coat="#8a4a3a", hair="#b88a4a", style="short", wide=1.4, sit=True, seat="#6a4a30", arm=[(-30, 60), (-60, 50)])
    b += woman(1380, 900, 1.5, -1, dress="#5a6a8a", hair="#8a5a30", style="bun", arm=[(-10, 60), (-40, 60)], arm2=[(-20, 60), (-20, 40)], tilt=-12) + ell(1330, 800, 8, 12, "#7ab8e8", op(.8))
    return b


def louise_stairs():
    b = vgrad(0, 0, W, 900, "#1e1814", "#0a0806") + rect(1160, 160, 140, 180, "#6a7a98") + glow(1230, 250, 520, "#a8b8d8", .25) + line(1230, 160, 1230, 340, "#1c1814", 8)
    b += path("M0 900 L0 620 L420 620 L420 560 L840 560 L840 480 L1260 480 L1260 400 L1600 400 L1600 900 Z", "#2e251e") + "".join(path(f"M{x} {y} L{x+420} {y} L{x+420} {y+60} L{x} {y+60} Z", "#3a2e24") for x, y in ((0, 620), (420, 560), (840, 480)))
    b += rect(1320, 160, 280, 240, "#1c1814") + rect(1060, 300, 14, 600, "#3a2e24") + path("M1060 300 L1600 160", "none", "#3a2e24", 12)
    b += nn(480, 620, 1.6, 1, arm=[(40, 60), (90, 50)], tilt=-4) + louise(1130, 480, 1.25, -1, arm=[(-50, 60), (-100, 50)], arm2=[(-20, 70), (-40, 90)]) + glasses(1130, 480, 1.25, -1)
    b += glow(1130, 300, 260, "#a8b8d8", .15)
    return b


def meeting_room():
    b = wall("#6a5c52", "#5c4e44", "#2a1c14", 650) + glow(480, 360, 700, "#a8b8d8", .2)
    b += window(190, 120, 300, 380, ("#2e3258", "#c8806a"), rain=False, seed=6, curtain="#5a3a3c", garden=False)
    b += g(rect(-60, -80, 120, 14, "#4a3020", 4) + rect(-56, -66, 10, 66, "#4a3020") + rect(46, -66, 10, 66, "#4a3020") + rect(-60, -210, 12, 130, "#4a3020", 4), 360, 900, 1.9)
    b += asya(360, 900, 1.9, 1, dress="#8a6a72", sit=True, arm=[(20, 80), (30, 100)], arm2=[(10, 80), (20, 100)], tilt=-14)
    b += nn(1020, 900, 1.9, -1, arm=[(-30, 70), (-60, 60)]) + rect(1230, 180, 200, 470, "#241810") + rect(1246, 196, 168, 440, "#3a2418")
    return b


def eyes():
    b = wall("#6a5c52", "#5c4e44", "#2a1c14", 650) + glow(800, 400, 800, "#ffc873", .35) + candle(1380, 760, 1.8)
    b += asya(560, 900, 2.3, 1, dress="#7a6a8a", sit=True, arm=[(20, 70), (60, 70)], arm2=[(60, 100), (100, 110)], tilt=-8) + nn(1000, 900, 2.3, -1, arm=[(-40, 90), (-100, 110)], tilt=16)
    return b


def reproach():
    b = wall("#6a5c52", "#5c4e44", "#2a1c14", 650) + glow(800, 400, 800, "#ffc873", .25) + window(1180, 120, 280, 360, ("#242a58", "#a86a7a"), rain=False, seed=7, curtain="#5a3a3c", garden=False)
    b += g(path("M-60 0 C-80 -40 -20 -60 40 -40 C80 -30 70 0 40 4 Z", "#8a6a6a"), 560, 900, 1.6)
    b += asya(420, 900, 1.9, 1, dress="#7a6a8a", sit=True, seat="#4a3020", arm=[(20, 90), (30, 110)], arm2=[(10, 80), (20, 100)], tilt=8)
    b += nn(1000, 900, 1.9, -1, arm=[(-70, 60), (-140, 40)], arm2=[(30, 60), (60, 100)], tilt=-8)
    return b


def kneeling():
    b = wall("#6a5c52", "#5c4e44", "#2a1c14", 650) + glow(800, 420, 800, "#ffc873", .3) + chair(380, 900, 1.9)
    b += ell(640, 850, 230, 80, "#e6dcc4") + path("M560 820 C640 760 740 700 800 690", "none", "#efe6d0", 96) + circ(840, 700, 46, "#e0b8a0") + path("M800 690 C810 650 880 650 888 700 C860 676 826 676 800 690 Z", "#120e0e") + circ(800, 730, 22, "#e0b8a0") + circ(880, 740, 22, "#e0b8a0")
    b += nn(1050, 900, 1.9, -1, arm=[(-50, 80), (-120, 110)], arm2=[(-40, 70), (-100, 130)], tilt=-14)
    return b


def field_night():
    b = stars(161, 240, 560, "#06081c", "#1c2250") + moon(400, 160, 40) + hill(560, "#10143a", 5, 34) + vgrad(0, 560, W, 340, "#1c2a2a", "#0a1210")
    b += town(1300, 600, .5, night=True, seed=12) + "".join(path(f"M{x} 900 C{x+60} 780 {x+300} 700 {x+540} 650", "none", "#2a342c", 50, op(.5)) for x in (0,))
    r = R(5)
    b += "".join(path(f"M{x:.0f} {y:.0f} q6 -26 12 0 M{x+6:.0f} {y:.0f} q0 -34 4 -40", "none", "#4a6a3a", 3, op(.7)) for x, y in ((r.uniform(0, W), r.uniform(640, 890)) for _ in range(70)))
    b += nn(640, 900, 2.2, 1, arm=[(60, 80), (110, 40)], arm2=[(-50, 70), (-110, 60)], tilt=-6)
    return b


def gagin_waiting():
    b = stars(171, 110, 520, "#06091e", "#1e244e") + hill(520, "#10143a", 4, 24) + vgrad(0, 520, W, 380, "#1c2a22", "#0a1210") + vine_rows(0, W, 600, 880, 5, 4, "#2a4a2a")
    b += half_timber(1180, 460, 1.7, lit=True, wall_="#c8c0a8", roof="#241c20") + glow(1180, 380, 560, "#ffc873", .28)
    b += gagin(520, 900, 1.9, -1, arm=[(-30, 60), (-30, 60)], arm2=[(10, 60), (40, 90)]) + g(path("M0 0 L0 -20", "none", "#3a2a1c", 5) + rect(-14, -64, 28, 46, "#ffe8a0") + path("M-18 -64 L0 -84 L18 -64 Z", "#1c1814") + glow(0, -40, 120, "#ffc873", .6), 450, 820, 1.4)
    b += nn(150, 900, 1.9, 1, arm=[(30, 70), (60, 60)])
    return b


def night_search():
    b = stars(181, 90, 520, "#080a24", "#1a1e48") + path("M0 380 C500 330 1000 360 1600 320 L1600 900 L0 900 Z", "#10143a") + moon(1300, 150, 50) + ell(1150, 150, 260, 40, "#2a3058", op(.7))
    b += river(520, H, ("#1c2850", "#080c20"), 6, .45) + path("M0 760 C500 730 1000 740 1600 700 L1600 900 L0 900 Z", "#1c241e") + tufts(3, 780, 890, 40, "#3a5a3a")
    b += g(rect(-22, -150, 44, 150, "#8a8a84") + rect(-54, -112, 108, 36, "#8a8a84") + rect(-30, 0, 60, 14, "#6a6a64"), 1100, 780, 1.3)
    b += g(path("M-30 -10 C-34 -70 -20 -150 0 -190 C20 -150 34 -70 30 -10 Z", "#f4f0e6", e=op(.45)), 1160, 780, 1.4)
    b += nn(560, 900, 2.0, 1, arm=[(60, 60), (120, 30)], arm2=[(-50, 60), (-110, 20)], tilt=-8)
    return b


def window_gagin():
    b = stars(191, 120, 480, "#06091e", "#1e244e") + hill(500, "#10143a", 4, 24) + vgrad(0, 500, W, 400, "#1c2a22", "#0a1210")
    b += half_timber(800, 700, 2.4, lit=False, wall_="#bcb6a2", w=520, roof="#241c20")
    b += rect(560, 580, 110, 130, "#1c1c28") + rect(570, 590, 90, 110, "#2a2a3a")
    b += rect(560, 440, 110, 120, "#ffd890") + glow(615, 500, 360, "#ffc873", .5) + g(rect(0, 0, 40, 36, "#e0b890", 8) + path("M-4 4 C0 -22 44 -24 46 4 C30 -8 10 -10 -4 4 Z", "#8a5c30"), 575, 650, 1.0)
    b += nn(280, 900, 1.9, 1, arm=[(30, 60), (60, 40)]) + glow(900, 500, 300, "#ffc873", .15)
    return b


def empty_house():
    b = day_sky(520, True) + clouds(36, 5, 40, 240) + hill(500, "#7a9a60", 7, 28) + vgrad(0, 520, W, 380, "#7aa04a", "#4a6a2c") + vine_rows(0, W, 600, 860, 14, 4)
    b += half_timber(860, 700, 2.5, lit=False, wall_="#f6ecd8", w=520) + rect(802, 600, 56, 100, "#241410") + "".join(rect(x, 590, 60, 70, "#1c2230") for x in (680, 1000, 1060)) 
    b += "".join(g(rect(0, 0, 26, 18, "#f4f0e6", 2), x, y, 1.0) for x, y in ((700, 770), (780, 800), (880, 790), (960, 820))) + g(rect(-6, -150, 12, 150, "#5a3a24") + path("M-30 -10 L30 -10 L24 24 L-24 24 Z", "#c8a050"), 1180, 840, 1.1)
    b += woman(1220, 900, 1.6, -1, dress="#6a7a9a", hair="#8a5a30", style="scarf", arm=[(-30, 60), (-60, 80)], arm2=[(-20, 70), (-40, 100)]) + nn(420, 900, 1.9, 1, arm=[(30, 70), (60, 60)])
    return b


def louise_note():
    b = day_sky(300, True) + rect(0, 200, W, 700, "#8a7a6a") + "".join(rect(x, 80, 300, 820, c) + path(f"M{x-10} 84 L{x+150} -10 L{x+310} 84 Z", "#6a4a3a") for x, c in ((0, "#c8b898"), (1300, "#d0c0a0"))) + cobbles(740, 8, "#8a8272")
    b += rect(520, 120, 520, 620, "#c0ae92") + rect(480, 300, 600, 120, "#c8b498") + rect(440, 420, 680, 130, "#d0bc9e") + rect(400, 550, 760, 200, "#d8c4a6") + path("M500 124 L780 20 L1060 124 Z", "#6a3a32")
    b += "".join(line(x, 300, x + 40, 420, "#3a2a22", 8) for x in range(540, 1040, 80)) + "".join(line(x, 420, x + 40, 550, "#3a2a22", 8) for x in range(500, 1100, 90))
    for x, y in ((620, 200), (880, 200), (620, 340), (880, 340), (600, 470), (900, 470), (580, 610), (920, 610)):
        b += rect(x, y, 60, 70, "#4a5a78")
    b += rect(740, 440, 130, 100, "#f0e0b0") + line(805, 440, 805, 540, "#3a2a22", 6) + g(louise(0, 0, 1, 1, arm=[(30, 30), (60, 10)]) + frill_cap(0, 0, 1, 1) + glasses(0, 0, 1, 1), 780, 560, .5)
    b += rect(700, 620, 120, 120, "#4a2e20") + nn(380, 900, 1.9, 1, arm=[(30, 70), (60, 40)], tilt=-8)
    return b


def steamer_leaving():
    b = day_sky(420, True) + clouds(37, 5, 40, 240) + hill(440, "#6a8a5a", 6, 22) + river(430, H, ("#7aa8c8", "#3a6a8a"), 4, .5)
    b += ash_tree(260, 470, .62) + vgrad(0, 440, 520, 20, "#4a6a3a", "#4a6a3a") + steamer(980, 660, 1.5, -1) + path("M0 900 C300 780 600 760 800 740 L800 900 Z", "#8a7a5a")
    b += bench(220, 880, 1.6) + woman(180, 880, 1.6, 1, dress="#5a6a8a", hair="#8a5a30", style="bun", sit=True, arm=[(30, 50), (50, 50)]) + man(330, 880, 1.6, -1, coat="#3a4a5a", hair="#3a2a1c", style="short", sit=True, arm=[(-30, 50), (-60, 40)])
    b += nn(1180, 628, 1.3, -1, arm=[(-30, 60), (-60, 80)], arm2=[(-20, 70), (-50, 90)])
    return b


def geranium():
    b = wall("#3a2c28", "#32261f", "#1c120e", 650) + glow(760, 420, 800, "#ffc873", .32)
    b += rect(130, 130, 220, 280, "#1c1410") + rect(142, 142, 196, 256, "#2a2018") + glow(1260, 420, 700, "#f4e0b0", .12)
    b += g(rect(-300, 0, 600, 26, "#5a3a24", 5) + rect(-280, 26, 26, 170, "#3a2418") + rect(254, 26, 26, 170, "#3a2418"), 800, 700, 1.0) + lamp(1000, 690, 1.1, "#8a4a2a")
    b += "".join(paper(x, y, 100, 70, rot, True, "#efe4c8") for x, y, rot in ((560, 640, -6), (680, 650, 4), (610, 600, 10)))
    b += g(path("M0 0 C10 -30 6 -60 -6 -84", "none", "#6a5a3a", 5) + "".join(ell(dx, dy, 14, 9, "#7a6a4a") for dx, dy in ((-10, -86), (-26, -64), (12, -60), (4, -40))) + circ(-4, -96, 7, "#a88a6a"), 760, 690, 1.3)
    b += elder(780, 900, 1.8, 1, coat="#3a3a4a", sit=True, seat="#4a2e1c", arm=[(30, 60), (70, 70)], arm2=[(20, 60), (60, 70)], tilt=8)
    b += g(asya(0, 0, 1.0, 1, dress="#e8dfc8", sit=True, tilt=30, arm=[(20, 60), (30, 70)]) + g(rect(-50, -100, 14, 100, "#5a3a24") + rect(-50, -100, 100, 14, "#5a3a24"), 0, 0, 1), 1230, 850, 1.5) 
    b += glow(1230, 600, 340, "#fff0c8", .25)
    return b


# ---------------------------------------------------------------- covers (3000x3000)
def cover(lang="en"):
    S = 3000
    b = f'<rect width="{S}" height="{S}" fill="#0c1030"/>' + vgrad(0, 0, S, 2200, "#0a0e2e", "#24306a", "#8a5a7a")
    r = R(301)
    b += "".join(circ(r.uniform(0, S), r.uniform(0, 1700), r.uniform(2, 5), "#f4e8d8", op(f"{r.uniform(.3, .9):.2f}")) for _ in range(120))
    b += circ(2200, 1200, 210, "#f6ecd0") + glow(2200, 1200, 900, "#f4e8c0", .25)
    b += path("M0 1850 C400 1780 900 1830 1400 1790 C1900 1760 2500 1810 3000 1780 L3000 3000 L0 3000 Z", "#101440") + vgrad(0, 1850, S, 1150, "#1c2860", "#080c26")
    b += "".join(rect(2200 - r2.uniform(20, 160) * (1 + (y - 1850) / 700), y, r2.uniform(60, 240) * (1 + (y - 1850) / 700), 10, "#f4e0a0", 4, op(f"{r2.uniform(.3, .9):.2f}")) for r2 in (R(8),) for y in range(1870, 2900, 26))
    b += path("M0 2000 C150 1850 450 1700 800 1640 L800 3000 L0 3000 Z", "#0e1a1c") + vine_rows(0, 780, 1800, 2700, 3, 5, "#1e3a22")
    b += g(half_timber(0, 0, 1, True, "#d8d0b8", "#1c1620"), 560, 1700, 2.2) + glow(560, 1560, 700, "#ffc873", .3)
    b += g(asya(0, 0, 1, 1, dress="#e8e0cc", arm=[(30, 50), (60, 60)], arm2=[(20, 60), (40, 90)]), 1000, 3000, 3.7) + g(nn(0, 0, 1, -1, coat="#2a3450", arm=[(-30, 70), (-60, 60)]), 2060, 3000, 3.7)
    if lang == "ru":
        a, t, sub = "ИВАН ТУРГЕНЕВ", [("Ася", 520)], ["ПОВЕСТЬ · 1858"]
    else:
        a, t, sub = "IVAN TURGENEV", [("Asya", 520)], ["A STORY · 1858"]
    txt = f'<g font-family="Lora, Georgia, serif" text-anchor="middle"><text x="1500" y="250" font-size="100" letter-spacing="30" fill="{GOLD}">{a}</text>'
    y = 700
    for w, fs in t:
        txt += f'<text x="1500" y="{y}" font-size="{fs}" font-weight="700" fill="{CREAM}">{w}</text>'; y += fs + 10
    txt += f'<rect x="1270" y="{y}" width="460" height="6" fill="{GOLD}"/>'
    for k, w in enumerate(sub):
        txt += f'<text x="1500" y="{y + 130 + k * 120}" font-size="78" letter-spacing="14" fill="{CREAM}" opacity=".88">{w}</text>'
    return svg(b + txt + "</g>", S, S, False)


NAMES = {"01_traveller": traveller, "02_town_moonlight": town_moonlight, "03_ash_bench": ash_bench, "04_commers": commers, "05_meeting": meeting, "06_vineyard_house": vineyard_house,
         "07_supper_terrace": supper_terrace, "08_moon_column": moon_boat, "09_morning_garden": morning_garden, "10_ruin_path": ruin_path, "11_beer_stall": beer_stall,
         "12_the_new_role": the_new_role, "13_frau_louise_house": frau_louise_house, "14_asya_sewing": asya_sewing, "15_oak_sketch": oak_sketch, "16_asya_reading": asya_reading,
         "17_arbour_overheard": arbour_overheard, "18_hills_walk": hills_walk, "19_ash_bench_talk": ash_bench_talk, "20_father_house": father_house, "21_deathbed": deathbed,
         "22_tatyana_church": tatyana_church, "23_boarding_school": boarding_school, "24_vineyard_return": vineyard_return, "25_pilgrims": pilgrims, "26_waltz": waltz,
         "27_boat_night": boat_night, "28_road_to_house": road_to_house, "29_gagin_painting": gagin_painting, "30_asya_doorway": asya_doorway, "31_note_boy": note_boy,
         "32_gagin_enters": gagin_enters, "33_asya_fever": asya_fever, "34_note_shown": note_shown, "35_hanchen_garden": hanchen_garden, "36_louise_stairs": louise_stairs,
         "37_meeting_room": meeting_room, "38_eyes": eyes, "39_reproach": reproach, "40_kneeling": kneeling, "41_field_night": field_night, "42_gagin_waiting": gagin_waiting,
         "43_night_search": night_search, "44_window_gagin": window_gagin, "45_empty_house": empty_house, "46_louise_note": louise_note, "47_steamer": steamer_leaving,
         "48_geranium": geranium}

def put(f, text):
    """Writes the file only when its content changed (render.py re-shoots only the pictures whose SVG is newer than the PNG)."""
    if not os.path.exists(f) or open(f).read() != text:
        open(f, "w").write(text)


if __name__ == "__main__":
    import sys
    os.makedirs("art", exist_ok=True)
    for n, fn in NAMES.items():
        if len(sys.argv) > 1 and n not in sys.argv[1:]:
            continue
        artlib._ids[0] = 0
        put(f"art/{n}.svg", svg(fn()))
    if len(sys.argv) == 1 or "covers" in sys.argv:
        artlib._ids[0] = 0
        put("art/cover.svg", cover("en"))
        artlib._ids[0] = 0
        put("art/cover_ru.svg", cover("ru"))
    print(len(NAMES), "pictures + covers")

#!/usr/bin/env python3
"""Shared settings and props for the illustrations of The Captain's Daughter (after the helpers of Rudin): rooms, skies, hills, huts, carriages, plus the winter/fortress props
added for this book (see the bottom of the file)."""
import json, math, os
import artlib
from artlib import *




# ---------------------------------------------------------------- things and places
def chair(x, y, s=1.0, col="#4a2e1c", flip=1):
    return g(rect(-40, -90, 80, 14, col, 5) + rect(-38, -76, 10, 76, col) + rect(28, -76, 10, 76, col) + rect(-42, -200, 12, 118, col, 5), x, y, s, flip)


def specs(x, y, s=1.0, flip=1, hy=-294, hx=17):
    return g(circ(hx, hy, 11, "none", 'stroke="#c8c8d0" stroke-width="3"') + circ(hx + 24, hy - 2, 11, "none", 'stroke="#c8c8d0" stroke-width="3"'), x, y, s, flip)


def sofa(x, y, w=380, col="#5a2e34", flip=1):
    return g(rect(-w / 2, -150, w, 120, col, 22) + rect(-w / 2 - 22, -118, 52, 118, col, 18) + rect(w / 2 - 30, -118, 52, 118, col, 18) + rect(-w / 2 + 20, -60, w - 40, 56, "#6e3a40", 14), x, y, 1, flip)


def bed(x, y, s=1.0, quilt="#6a2c34", sheet="#e6dfcf", flip=1):
    return g(rect(-180, -120, 360, 34, "#4a2e1c", 6) + rect(-190, -190, 16, 190, "#4a2e1c") + rect(174, -150, 16, 150, "#4a2e1c") + rect(-170, -150, 340, 70, sheet, 14)
             + path("M-60 -140 C-20 -170 140 -170 170 -140 L170 -86 L-60 -86 Z", quilt) + ell(-120, -154, 52, 20, "#f4efe2"), x, y, s, flip)


def starsky(seed, n=70, h=520, top="#0d1030", bot="#2a2c58"):
    r = R(seed)
    return vgrad(0, 0, W, h, top, bot) + "".join(circ(r.uniform(0, W), r.uniform(0, h - 60), r.uniform(1.2, 3), "#f4efe0", op(f"{r.uniform(.4, 1):.2f}")) for _ in range(n))


def moon(x, y, r=60, o=1):
    return glow(x, y, r * 5, "#f0e6c8", .25) + circ(x, y, r, "#f4ecd0", op(o))


def clouds(seed, n=5, y0=60, y1=260, col="#ffffff", o=.55):
    r = R(seed)
    out = ""
    for _ in range(n):
        x, y = r.uniform(0, W), r.uniform(y0, y1)
        out += "".join(ell(x + r.uniform(-90, 90), y + r.uniform(-14, 14), r.uniform(70, 150), r.uniform(18, 34), col, op(o)) for _ in range(5))
    return out


def sky(kind="day"):
    return {"day": vgrad(0, 0, W, 600, "#8cb8e0", "#e4eef2"), "grey": vgrad(0, 0, W, 600, "#8a909a", "#c4c8cc"), "dusk": vgrad(0, 0, W, 600, "#6a78b0", "#e8a870", "#f6d890"),
            "dawn": vgrad(0, 0, W, 600, "#b8a8c0", "#f0c8a0", "#f8e8c0"), "night": starsky(11, 60, 600), "storm": vgrad(0, 0, W, 600, "#3a404c", "#7a828c"),
            "noon": vgrad(0, 0, W, 600, "#6aa6dc", "#dcecf4")}[kind]


def ryefield(y0=520, seed=5, col=("#d8b24a", "#b88c30"), waves=True):
    b = vgrad(0, y0, W, H - y0, *col)
    r = R(seed)
    if waves:
        for _ in range(60):
            x, y = r.uniform(-100, W), r.uniform(y0 + 10, H)
            b += path(f"M{x:.0f} {y:.0f} q80 -14 170 0", "none", r.choice(["#e8cc6a", "#a87a28", "#c8a040"]), 4, op(".45"))
    return b


def grass(y0=560, cols=("#6a8a48", "#3e5a30"), seed=4, n=70):
    return vgrad(0, y0, W, H - y0, *cols) + tufts(seed, y0 + 20, H, n, "#8aaa5a")


def pathway(x0=640, x1=1000, y0=560, col="#c8b48a"):
    return path(f"M{x0} {y0} L{x1} {y0} L{x1 + 700} {H} L{x0 - 700} {H} Z", col, e=op(.9))


def thatch_hut(x, y, s=1.0, flip=1, lit=False):
    b = rect(-170, -150, 340, 150, "#cbbf9a") + path("M-210 -140 L-120 -250 L120 -250 L210 -140 Z", "#8a7a44") + path("M-210 -140 L210 -140", "none", "#6a5a30", 10)
    b += rect(-110, -112, 56, 50, "#f0c070" if lit else "#4a4a50") + line(-82, -112, -82, -62, "#cbbf9a", 4) + rect(60, -120, 70, 120, "#5a3e2a") + rect(-170, -20, 340, 24, "#9a8a64")
    return g(b, x, y, s, flip)


def fence(x0, x1, y, col="#6a5236"):
    return "".join(rect(x, y - 70, 10, 70, col) for x in range(x0, x1, 46)) + rect(x0, y - 56, x1 - x0, 8, col) + rect(x0, y - 30, x1 - x0, 8, col)


def manor(x, y, s=1.0, lit=False, wall_="#e8dcc0"):
    b = rect(-300, -160, 600, 160, wall_) + path("M-326 -156 L-250 -250 L250 -250 L326 -156 Z", "#6a4a3a") + rect(-80, -330, 160, 90, wall_) + path("M-104 -326 L0 -386 L104 -326 Z", "#6a4a3a")
    for i, dx in enumerate((-250, -190, -130, 90, 150, 210)):
        b += rect(dx, -126, 34, 66, "#ffc873" if lit else "#4a5060") + line(dx + 17, -126, dx + 17, -60, wall_, 3)
    b += "".join(rect(dx, -160, 14, 160, "#f6f0e0") for dx in (-60, -20, 20, 54)) + rect(-70, -170, 140, 14, "#f6f0e0") + rect(-76, 0, 152, 14, "#cfc6b0")
    b += rect(-32, -90, 64, 90, "#4a3024") + "".join(rect(dx, -312, 36, 52, "#4a5060") for dx in (-60, 24))
    return g(b, x, y, s)


def lawn_house(lit=False, time="day", seed=7):
    b = sky(time) + hill(540, "#7a8a6a", seed, 20) + grass(560, seed=seed) + tree(130, 640, 420, seed=seed + 1) + tree(1470, 660, 460, seed=seed + 2) + manor(800, 640, 1.5, lit)
    b += path("M780 640 L820 640 L1100 H L500 H Z".replace("H", str(H)), "#cdbb90")
    return b


def wallroom(col="#8a8460", stripe="#7c7656", lit=False, night=False, win=True, seed=1, rugcol="#5a2a3c", curtain="#6a3040", wx=1090, rain_=False):
    b = wall(col, stripe, "#3a251c", 640)
    if win:
        b += window(wx, 100, 300, 360, ("#0e1230", "#2a2c58") if night else ("#aebcc8", "#dce0dc"), rain=rain_, seed=seed, curtain=curtain, garden=not night)
    b += frame(160, 150, 210, 160, "#5a4a60") + frame(430, 170, 150, 120, "#4a5a50") + rug(760, 830, 700, rugcol)
    if lit:
        b += glow(800, 420, 620, "#ffc873", .35)
    return b


def drawing_room(night=False, seed=3, lit=None):
    lit = night if lit is None else lit
    b = wallroom("#9a8e70", "#8a7e60", lit=lit, night=night, seed=seed, rugcol="#5a2a3c", wx=1160)
    b += g(piano(0, 0, 1.0), 200, 660, 1.0) + sofa(760, 700, 360, "#5a2e34") + lamp(1050, 650, .8, "#e0a04a", halo=night) + g(table(0, 0, 260, 120, "#7a5a3a"), 1000, 690, 1.0)
    return b


def study(night=False, seed=4):
    b = wall("#5a4a3a", "#4e3e2e", "#2e2018", 640) + window(1140, 120, 260, 320, ("#0e1230", "#2a2c58") if night else ("#aebcc8", "#dce0dc"), rain=False, seed=seed, curtain="#3a4a3a", garden=not night)
    b += rect(80, 120, 380, 520, "#3a2616") + "".join(rect(100 + (i % 5) * 70, 140 + (i // 5) * 100, 56, 84, ["#6a2a2a", "#2a4a5a", "#8a6a2a", "#3a3a5a", "#5a3a2a"][(i * 3) % 5]) for i in range(20))
    b += g(rect(-220, -20, 440, 22, "#4a2e1c") + rect(-200, 2, 20, 150, "#4a2e1c") + rect(180, 2, 20, 150, "#4a2e1c"), 840, 650, 1.0) + lamp(840, 630, .7, "#3a8a5a", halo=night)
    if night:
        b += glow(840, 520, 600, "#ffc873", .3)
    return b


def terrace_bg(time="day", seed=2):
    b = sky(time) + hill(500, "#7a8a6a", seed, 20) + grass(540, seed=seed) + tree(1420, 640, 480, seed=seed + 3) + tree(180, 620, 400, seed=seed + 4)
    b += rect(0, 640, W, 260, "#cdc4ae") + rect(0, 620, W, 30, "#e0d8c4") + "".join(rect(x, 340, 40, 290, "#f4eedc") + rect(x - 8, 330, 56, 18, "#e0d8c4") for x in (120, 620, 1120, 1480)) + rect(100, 300, 1460, 30, "#e0d8c4")
    return b


def garden_alley(time="day", seed=6, bench=False, moonlit=False):
    b = sky(time) + hill(470, "#5a7a54", seed, 18) + grass(520, ("#5a7a44", "#2e4a28"), seed) + path("M700 520 L900 520 L1300 H L200 H Z".replace("H", str(H)), "#bba982", e=op(.85))
    for i, x in enumerate((60, 260, 420, 1180, 1340, 1520)):
        b += tree(x, 560 + (i % 3) * 120, 360 + (i % 3) * 110, seed=seed + i, leaf=("#3a5a30", "#4a6a38", "#2a4a28"))
    if bench:
        b += rect(1000, 620, 200, 16, "#4a2e1c") + rect(1000, 590, 200, 10, "#4a2e1c") + rect(1010, 636, 10, 50, "#4a2e1c") + rect(1180, 636, 10, 50, "#4a2e1c")
    if moonlit:
        b += rect(0, 0, W, H, "#0a1030", e=op(.5))
    return b


def pond_bg(time="grey", seed=9):
    b = sky(time) + hill(420, "#4a5a4a", seed, 22) + tree(150, 520, 560, seed=seed, leaf=("#2e4a2a", "#3a5a30", "#264022")) + tree(1450, 540, 600, seed=seed + 1, leaf=("#2e4a2a", "#3a5a30", "#264022"))
    b += vgrad(0, 520, W, 220, "#6a7a84", "#3e4e58") + "".join(line(200 + x, 560 + (x * 7) % 130, 330 + x, 560 + (x * 7) % 130, "#aab8c0", 3, op(.4)) for x in range(0, 1300, 160))
    b += path("M0 700 C400 680 1200 680 1600 700 L1600 900 L0 900 Z", "#5a6a40") + rect(0, 690, W, 24, "#6a5a3a") + tufts(seed, 720, 900, 40, "#8aaa5a")
    return b


def carriage_wheel(cx, cy, r, col="#7a5a34"):
    return circ(cx, cy, r, "#17121a") + circ(cx, cy, r - 12, col) + circ(cx, cy, r - 24, "#17121a") + circ(cx, cy, 10, "#17121a") + "".join(line(cx, cy, cx + (r - 14) * math.cos(a), cy + (r - 14) * math.sin(a), col, 5) for a in (0, 1, 2, 3, 4, 5))


def tarantass(x, y, s=1.0, flip=1):
    b = rect(-170, -130, 340, 40, "#4a3a2a", 10) + path("M-170 -130 L-150 -230 L120 -230 L170 -130 Z", "#2a2218") + rect(-130, -210, 220, 70, "#d8c8a0", 4)
    b += carriage_wheel(-110, -54, 54) + carriage_wheel(120, -54, 54) + line(170, -110, 250, -80, "#17121a", 10)
    return g(b, x, y, s, flip)


def droshky(x, y, s=1.0, flip=1):
    b = rect(-90, -110, 190, 22, "#3a2a1c", 8) + rect(-80, -140, 70, 36, "#6a4a2a", 6) + carriage_wheel(-60, -50, 46) + carriage_wheel(70, -50, 46) + line(100, -100, 220, -80, "#17121a", 8)
    return g(b, x, y, s, flip)


def stove_hut_in():
    b = wall("#6a5a40", "#5a4a30", "#2a1c12", 640) + rect(40, 160, 420, 480, "#e8e0d0", 8) + ell(250, 360, 100, 80, "#2a1c18") + rect(560, 120, 12, 0, "#000")
    b += rect(1100, 260, 200, 260, "#2a1c12") + rect(1130, 290, 140, 200, "#b88a3a") + circ(1200, 360, 40, "#e8c870") + glow(1200, 400, 220, "#ffc873", .5) + line(1200, 100, 1200, 260, "#2a1c12", 6)
    b += rect(560, 560, 440, 22, "#4a3420") + rect(580, 582, 18, 140, "#4a3420") + rect(960, 582, 18, 140, "#4a3420")
    return b


def hotel_room(rain_=True, lit=True, seed=21):
    b = wallroom("#8a7a60", "#7a6a50", lit=lit, night=True, seed=seed, rugcol="#4a3028", curtain="#4a3a3a", wx=1150, rain_=rain_)
    b += sofa(300, 760, 400, "#4a3a2a") + g(table(0, 0, 400, 150, "#5a4a3a"), 800, 680, 1.0) + lamp(800, 676, .8, "#d89a40")
    b += g(rect(-12, -70, 24, 70, "#2a3a2a", 4) + rect(-8, -92, 16, 28, "#2a3a2a"), 900, 680, 1.0) + g(rect(-12, -70, 24, 70, "#4a2a1a", 4) + rect(-8, -92, 16, 28, "#4a2a1a"), 940, 680, 1.0)
    return b


def post_room(seed=22):
    b = wall("#6e6248", "#5e5238", "#3a2a1c", 640) + window(1060, 140, 260, 300, ("#9aa4ac", "#c8ccc8"), rain=True, seed=seed, curtain=None, garden=False)
    b += rect(120, 560, 540, 24, "#4a3420") + rect(140, 584, 20, 150, "#4a3420") + rect(620, 584, 20, 150, "#4a3420") + g(table(0, 0, 330, 140, "#7a5a3a"), 920, 700, 1.0) + samovar(900, 698, .8)
    b += line(520, 140, 520, 330, "#3a2a1c", 5) + rect(470, 330, 100, 70, "#8a6a3a", 4) + glow(700, 600, 300, "#ffc873", .18)
    return b


def barricade_bg():
    b = vgrad(0, 0, W, 560, "#b8a888", "#e8d8b0", "#f0e4c0") + rect(0, 0, W, 560, "#d8c8a0", e=op(.2))
    for x, w, h, c in ((0, 330, 620, "#8a7a68"), (1240, 360, 640, "#7a6a58")):
        b += rect(x, 0, w, h, c) + "".join(rect(x + 30 + (i % 2) * 140, 40 + (i // 2) * 120, 70, 90, "#3a342e") for i in range(10))
    b += vgrad(0, 640, W, 260, "#6a6258", "#3a342e")
    b += g(rect(-300, -200, 600, 200, "#5a4a3a") + "".join(rect(-280 + (i * 53) % 560, -200 + (i * 31) % 160, 70, 40, ["#7a6a5a", "#4a3a2a", "#8a7a6a"][i % 3]) for i in range(22)), 800, 780, 1.4)
    b += g(path("M-180 -10 L-120 -150 L180 -150 L240 -10 Z", "#2e2a28") + rect(-120, -200, 260, 60, "#38322e"), 600, 640, 1.4)
    b += "".join(path(f"M{x} {y} q30 -40 60 0 q-30 -20 -60 0", "none", "#bdb4a0", 20, op(.28)) for x, y in ((300, 400), (700, 250), (1100, 380)))
    return b


def flag(x, y, s=1.0):
    return g(line(0, 0, 0, -330, "#4a3a2a", 10) + path("M4 -330 C60 -350 100 -300 160 -320 L160 -250 C100 -230 60 -280 4 -260 Z", "#c0222a"), x, y, s)


def lamp_light(x, y):
    return glow(x, y, 380, "#ffc873", .38)


def paper_sheet(x, y, w, h, rot=0, col="#f1ead6"):
    return g(rect(-w / 2, -h / 2, w, h, col, 3) + "".join(line(-w / 2 + 10, -h / 2 + 14 + i * 12, w / 2 - 10 - (i % 3) * 14, -h / 2 + 14 + i * 12, "#8a7a5a", 2) for i in range(int(h / 12) - 1)), x, y, 1, 1, f'transform-origin="{x} {y}"') if False else \
        f'<g transform="translate({x} {y}) rotate({rot})">' + rect(-w / 2, -h / 2, w, h, col, 3) + "".join(line(-w / 2 + 10, -h / 2 + 14 + i * 12, w / 2 - 10 - (i % 3) * 14, -h / 2 + 14 + i * 12, "#8a7a5a", 2) for i in range(int(h / 12) - 1)) + "</g>"


def books(x, y, n=4):
    return "".join(rect(x + i * 34, y - 56 - (i % 2) * 8, 28, 56 + (i % 2) * 8, ["#6a2a2a", "#2a4a5a", "#8a6a2a", "#3a3a5a"][i % 4]) for i in range(n))


def embroidery_frame(x, y):
    return ell(x, y, 60, 46, "#e8d8b0", 'stroke="#8a6a3a" stroke-width="6"') + path(f"M{x-30} {y} q15 -30 30 0 q15 30 30 0", "none", "#c04050", 5)


def crowd_light():
    return ""


def spots(seed, n, y0, y1, cols, rmin=3, rmax=8):
    r = R(seed)
    return "".join(circ(r.uniform(0, W), r.uniform(y0, y1), r.uniform(rmin, rmax), r.choice(cols), op(f"{r.uniform(.5, 1):.2f}")) for _ in range(n))


# ---------------------------------------------------------------- the scenes
def S(fn, *a, **k):
    return lambda: fn(*a, **k)


# ================================================================ added for this book: winter steppe, the log fortress, sledges, props
def snow_ground(y0=560, seed=4, cols=("#e8eef4", "#c4d0dc"), n=60):
    r = R(seed)
    b = vgrad(0, y0, W, H - y0, *cols)
    for _ in range(n):
        x, y = r.uniform(-50, W), r.uniform(y0 + 10, H)
        b += path(f"M{x:.0f} {y:.0f} q60 -10 130 0", "none", r.choice(["#ffffff", "#aebccc", "#d4deea"]), 3, op(".55"))
    return b


def snow_sky(kind="grey"):
    return {"grey": vgrad(0, 0, W, 620, "#9aa6b4", "#d4dce4"), "pale": vgrad(0, 0, W, 620, "#b8c8d8", "#eef2f4"), "dusk": vgrad(0, 0, W, 620, "#4a5078", "#d0907a", "#f2d09a"),
            "dawn": vgrad(0, 0, W, 620, "#8a98c0", "#f0b898", "#fbe6b8"), "night": starsky(17, 90, 620, "#080c24", "#26305a"), "storm": vgrad(0, 0, W, 620, "#6a7280", "#b0b8c0"),
            "blue": vgrad(0, 0, W, 620, "#6a9ad0", "#d8e8f4")}[kind]


def snowfall(seed, n=140, o=.8, y0=0, y1=H, big=True):
    r = R(seed)
    return "".join(circ(r.uniform(0, W), r.uniform(y0, y1), r.uniform(1.5, 4.5 if big else 3), "#ffffff", op(f"{r.uniform(.35, o):.2f}")) for _ in range(n))


def blizzard(seed=3, n=70):
    """Streaks of driven snow across the whole picture."""
    r = R(seed)
    out = ""
    for _ in range(n):
        x, y = r.uniform(-100, W), r.uniform(0, H)
        L = r.uniform(80, 260)
        out += path(f"M{x:.0f} {y:.0f} q{L/2:.0f} {r.uniform(-14, 14):.0f} {L:.0f} {r.uniform(18, 50):.0f}", "none", "#ffffff", r.uniform(3, 8), op(f"{r.uniform(.25, .6):.2f}"))
    return out


def snowy_fir(x, base, h, seed=1):
    r = R(seed)
    b = rect(x - 8, base - h * .2, 16, h * .2, "#3a2a20")
    for k in range(5):
        w = h * (.3 - k * .045)
        yy = base - h * .15 - k * h * .17
        b += path(f"M{x - w:.0f} {yy:.0f} L{x:.0f} {yy - h * .3:.0f} L{x + w:.0f} {yy:.0f} Z", "#2c4636") + path(f"M{x - w * .9:.0f} {yy - 2:.0f} L{x:.0f} {yy - h * .3:.0f} L{x + w * .9:.0f} {yy - 2:.0f} Q{x:.0f} {yy - h * .1:.0f} {x - w * .9:.0f} {yy - 2:.0f}", "#e8f0f4", e=op(.9))
    return b


def bare_tree(x, base, h, seed=1, col="#3a2c26"):
    r = R(seed)
    b = path(f"M{x - 10} {base} L{x - 4} {base - h * .5:.0f} L{x + 6} {base - h * .5:.0f} L{x + 12} {base} Z", col)
    for k in range(7):
        a = r.uniform(-70, 70)
        L = h * r.uniform(.25, .45)
        y0 = base - h * r.uniform(.35, .85)
        b += line(x, y0, x + L * math.sin(math.radians(a)), y0 - L * math.cos(math.radians(a)), col, r.uniform(4, 8))
    return b


def log_wall(x0, x1, y, h=140, col="#7a5a3a"):
    """A palisade of pointed logs; y = ground line."""
    b = ""
    n = max(1, int((x1 - x0) / 34))
    for i in range(n):
        xx = x0 + i * 34
        hh = h + (i * 37 % 23) - 10
        b += path(f"M{xx} {y} L{xx} {y - hh} L{xx + 17} {y - hh - 26} L{xx + 32} {y - hh} L{xx + 32} {y} Z", col) + line(xx + 16, y, xx + 16, y - hh, "#00000030", 2)
    return b + rect(x0, y - h * .4, x1 - x0, 8, "#4a3a28")


def snow_cap(x, y, w, h=18):
    return path(f"M{x} {y} q{w/4:.0f} {-h} {w/2:.0f} {-h*.6:.0f} q{w/4:.0f} {h*.5:.0f} {w/2:.0f} {h*.6:.0f} Z", "#f4f8fa")


def isba(x, y, s=1.0, flip=1, lit=True, snow=True):
    """A log cottage with a thatched, snow-covered roof; y = ground."""
    b = rect(-120, -110, 240, 110, "#8a6a44") + "".join(line(-120, -110 + k * 22, 120, -110 + k * 22, "#5a4228", 3) for k in range(1, 5))
    b += path("M-150 -104 L-90 -190 L90 -190 L150 -104 Z", "#a88a50") + (path("M-146 -108 L-88 -186 L88 -186 L146 -108 L120 -112 L0 -176 L-120 -112 Z", "#f0f6f8") if snow else "")
    b += rect(-80, -86, 44, 40, "#ffd28a" if lit else "#3a4048") + rect(-82, -90, 48, 5, "#5a4228") + rect(34, -80, 44, 80, "#4a3220")
    return g(b, x, y, s, flip) + (glow(x - 58 * s * flip, y - 66 * s, 130 * s, "#ffc060", .5) if lit else "")


def church(x, y, s=1.0):
    b = rect(-70, -190, 140, 190, "#e8e0cc") + path("M-80 -190 L0 -250 L80 -190 Z", "#8a3a3a") + rect(-24, -330, 48, 150, "#e8e0cc") + path("M-30 -326 L0 -420 L30 -326 Z", "#2a4a6a")
    b += rect(-4, -460, 8, 50, GOLD) + rect(-20, -440, 40, 8, GOLD) + rect(-16, -130, 32, 80, "#4a3a2a") + "".join(rect(dx, -280, 12, 34, "#2a2a30") for dx in (-12, 2))
    return g(b, x, y, s)


def fortress_gate(x, y, s=1.0, snow=True):
    """Gate of the Belogorsk fortress: two posts, a beam, a small log tower (a hut with a roof)."""
    b = rect(-150, -240, 38, 240, "#6a4a2c") + rect(112, -240, 38, 240, "#6a4a2c") + rect(-160, -270, 320, 40, "#5a3c22") + path("M-170 -268 L0 -350 L170 -268 Z", "#7a5a34")
    if snow:
        b += path("M-168 -270 L0 -346 L168 -270 L150 -274 L0 -330 L-150 -274 Z", "#f4f8fa")
    b += rect(-112, -200, 224, 200, "#2a1e16", 0, op(.35))
    return g(b, x, y, s)


def cannon(x, y, s=1.0, flip=1):
    b = path("M-90 -52 L70 -64 L70 -38 L-90 -34 Z", "#3a3a3e") + ell(-96, -44, 16, 18, "#3a3a3e") + ell(70, -52, 12, 16, "#2a2a2e") + circ(-20, -20, 32, "none", 'stroke="#6a4a2c" stroke-width="10"')
    b += circ(-20, -20, 6, "#6a4a2c") + rect(-70, -34, 90, 14, "#6a4a2c")
    return g(b, x, y, s, flip)


def gallows(x, y, s=1.0, snow=False):
    b = rect(-6, -300, 12, 300, "#3a2a1e") + rect(-110, -312, 220, 14, "#3a2a1e") + line(-100, -300, -50, -270, "#3a2a1e", 8) + line(100, -300, 50, -270, "#3a2a1e", 8)
    b += path("M-70 -298 L-70 -240", "none", "#b8a888", 4) + path("M-70 -240 q-12 4 0 22 q12 -6 0 -22", "none", "#b8a888", 4)
    return g(b, x, y, s)


def sledge(x, y, s=1.0, flip=1, rug="#7a3a2a", hood=True):
    """A kibitka on runners (hooded sledge); the opening faces right."""
    b = path("M-150 6 Q-190 6 -190 -20 L190 -20 Q220 -20 220 10 Q200 14 150 14 Z", "#2a1e16") + path("M-170 -20 L-150 -110 L110 -110 L150 -20 Z", "#8a5a30")
    if hood:
        b += path("M-170 -100 Q-130 -230 40 -200 Q130 -190 160 -100 Z", "#5a3a22") + path("M-150 -104 Q-110 -200 40 -180 Q110 -172 138 -104 Z", "#6a4a2c")
    b += rect(-140, -90, 270, 40, rug) + line(-170, 6, 190, 8, "#17121a", 6)
    return g(b, x, y, s, flip)


def troika(x, y, s=1.0, flip=1, col="#6a3c24"):
    """Three horses abreast with an arched yoke bell, running (rough flat shapes), facing right."""
    b = ""
    for dx, dy, c in ((-60, 30, "#5a3418"), (30, 0, col), (120, 30, "#8a6a4a")):
        b += g(horse(0, 0, .55, 1, c), dx, dy, 1.0)
    b += path("M-6 -260 Q80 -330 170 -260", "none", "#a8281c", 10) + circ(80, -300, 12, GOLD)
    return g(b, x, y, s, flip)


def icon_corner(x, y, s=1.0, lamp_on=True):
    b = rect(-34, -90, 68, 96, "#6a4a2c", 4) + rect(-26, -82, 52, 80, "#c8a850") + circ(0, -62, 12, "#e4b896") + path("M-18 -44 Q0 -52 18 -44 L18 -4 L-18 -4 Z", "#8a2a2a")
    if lamp_on:
        b += glow(0, 10, 90, "#ffb050", .55) + path("M-6 4 Q0 26 6 4 Z", "#ffb040") + line(0, -90, 0, -110, "#3a2a1e", 3)
    return g(b, x, y, s)


def stove(x, y, s=1.0, flip=1):
    b = rect(-120, -210, 240, 210, "#cfc6b0") + rect(-120, -240, 240, 36, "#bdb49c") + path("M-70 -90 Q0 -170 70 -90 L70 0 L-70 0 Z", "#2a1e18") + glow(0, -30, 130, "#ff9a30", .45)
    return g(b, x, y, s, flip)


def planked_room(night=False, seed=2, col="#7a5a3a"):
    """A plain log-walled room (floor and back wall), lit by a window; used for huts, the barracks and the cottage of the fortress."""
    b = rect(0, 0, W, 660, col) + "".join(line(0, k * 66, W, k * 66, "#4a3220", 3) for k in range(1, 10))
    b += vgrad(0, 660, W, H - 660, "#4a3624", "#2a1c12") + "".join(line(800 + (x - 800) * .5, 660, x, H, "#000", 3, op(.25)) for x in range(-500, 2300, 150))
    b += rect(0, 0, W, 660, "#00000018")
    return b


def window_frost(x, y, w, h, night=False):
    sk = ("#101838", "#26305a") if night else ("#c8d8e8", "#eef2f6")
    b = rect(x - 12, y - 12, w + 24, h + 24, "#3a2616", 4) + vgrad(x, y, w, h, *sk) + line(x + w / 2, y, x + w / 2, y + h, "#3a2616", 8) + line(x, y + h / 2, x + w, y + h / 2, "#3a2616", 8)
    if night:
        b += "".join(circ(x + 20 + (k * 53) % (w - 30), y + 14 + (k * 37) % (h - 30), 2, "#f4ecd0") for k in range(7))
    return b


def table_cloth(x, y, w, cloth="#e9e2d0"):
    return table(x, y, w, 160, cloth)


def candle_group(x, y, s=1.0):
    return candle(x - 30, y, s) + candle(x + 30, y + 6, s * .9)


def samovar_set(x, y, s=1.0):
    return samovar(x, y, s) + cup(x + 110 * s, y, s)


def sky_birds(seed=5, n=6, y0=80, y1=260, col="#2a2630"):
    r = R(seed)
    return "".join(path(f"M{(x := r.uniform(100, W - 100)):.0f} {(y := r.uniform(y0, y1)):.0f} q12 -14 24 0 q12 -14 24 0", "none", col, 3) for _ in range(n))


def hills_far(seed=3, y=520, cols=("#bcc8d4", "#a8b6c6")):
    return hill(y, cols[0], seed, 22) + hill(y + 40, cols[1], seed + 5, 18)


def horseman(x, y, s=1.0, flip=1, col="#4a3020", coat="#2a3e6a", cap="#c8a850"):
    """A mounted Cossack, rough (for crowds in the distance)."""
    return g(horse(0, 0, 1, 1, col) + man(14, -118, .9, 1, coat=coat, style="short", sit=True, arm=[(30, 40), (70, 30)]), x, y, s, flip)

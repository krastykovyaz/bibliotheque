#!/usr/bin/env python3
"""The illustrations of Rudin: art/*.svg (1600x900) and the two covers (3000x3000). Flat-colour figures (artlib), the same people look the same everywhere:
Rudin tall, swarthy, dark curls, a dark frock coat; Darya Mikhailovna stately, dark hair, plum silk; Natalya slim, fair-brown, pale grey-white dress;
Lezhnev stout, light brown hair, a nankeen coat; Pandalevsky small, glossy dark hair, violet coat; Pigasov thin, grey, black coat; Basistov young, untidy long hair;
Volyntsev sturdy, fair, moustache, green-grey coat; Alexandra Pavlovna young widow, light dress; Mlle Boncourt old, grey, black dress and spectacles.
SCENES (below) lists where every picture starts (part, paragraph of the English translation) and is written to scenes_plan.json for build_inputs.py.
Run in this folder: it writes art/*.svg (render.py makes the PNGs)."""
import json, math, os
import artlib
from artlib import *


# ---------------------------------------------------------------- the people
def rudin(x, y, s=1.0, flip=1, **k):
    return man(x, y, s * 1.04, flip, **{**dict(coat="#26263a", hair="#1a120e", style="long", wide=.95, tall=1.1), **k})


def darya(x, y, s=1.0, flip=1, **k):
    return woman(x, y, s * 1.02, flip, **{**dict(dress="#6a3a66", hair="#2a1c20", style="bun", wide=1.12), **k})


def natalya(x, y, s=1.0, flip=1, **k):
    return woman(x, y, s * .96, flip, **{**dict(dress="#d6dae4", hair="#7a5636", style="bun"), **k})


def lezhnev(x, y, s=1.0, flip=1, **k):
    return man(x, y, s, flip, **{**dict(coat="#8a8470", hair="#b08a58", style="short", wide=1.22, tall=.95), **k})


def pandal(x, y, s=1.0, flip=1, **k):
    return man(x, y, s * .93, flip, **{**dict(coat="#5a3a6a", hair="#120e12", style="short", wide=.85), **k})


def pigasov(x, y, s=1.0, flip=1, **k):
    return man(x, y, s, flip, **{**dict(coat="#2a2626", hair="#8a8a86", style="bald", moust="#8a8a86", wide=.72, tall=1.02, tilt=3), **k})


def basistov(x, y, s=1.0, flip=1, **k):
    return man(x, y, s * .97, flip, **{**dict(coat="#44506a", hair="#5a3a22", style="long", wide=.8), **k})


def volyn(x, y, s=1.0, flip=1, **k):
    return man(x, y, s * 1.02, flip, **{**dict(coat="#3e5240", hair="#d8b878", style="short", moust="#d8b878", wide=1.15), **k})


def alexandra(x, y, s=1.0, flip=1, **k):
    return woman(x, y, s * .98, flip, **{**dict(dress="#c5d2e0", hair="#7a5232", style="bun"), **k})


def mlle(x, y, s=1.0, flip=1, **k):
    return woman(x, y, s * .92, flip, **{**dict(dress="#2e2c36", hair="#cfcfcf", style="bun", wide=1.1), **k}) + specs(x, y, s * .92, flip, hy=-282, hx=14)


def oldman(x, y, s=1.0, flip=1, **k):
    return man(x, y, s, flip, **{**dict(coat="#7a6a50", hair="#d8d8d0", style="short", beard=("#e0e0d8", 60), wide=.9), **k})


def peasantwoman(x, y, s=1.0, flip=1, **k):
    return woman(x, y, s * .92, flip, **{**dict(dress="#6a5a48", hair="#7a6a58", style="scarf"), **k})


def footman(x, y, s=1.0, flip=1, **k):
    return man(x, y, s, flip, **{**dict(coat="#243252", hair="#4a3a2a", style="short", wide=.9), **k})


def page(x, y, s=1.0, flip=1):
    return child(x, y, s * 1.2, flip, col="#8a2a2a", hair="#3a2a1a")


def kid(x, y, s=1.0, flip=1, col="#4a6a9a"):
    return child(x, y, s * 1.3, flip, col=col, hair="#c8a060")


def maid(x, y, s=1.0, flip=1, **k):
    return woman(x, y, s * .92, flip, **{**dict(dress="#7a5a6a", hair="#5a3a22", style="scarf"), **k})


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


def field_walk():
    b = sky("day") + clouds(3) + hill(500, "#9aa86a", 31, 20) + ryefield(500, 5) + path("M720 520 L760 520 L900 H L500 H Z".replace("H", str(H)), "#d8c8a0", e=op(.9))
    b += g(rect(-60, -50, 120, 50, "#c8b890") + path("M-70 -48 L0 -100 L70 -48 Z", "#8a5a3a"), 1200, 540, 1.0) + g(rect(-60, -50, 120, 50, "#c8b890") + path("M-70 -48 L0 -100 L70 -48 Z", "#8a5a3a"), 1320, 520, .8)
    b += alexandra(760, 780, 1.4, 1, dress="#f2f0e8", arm=[(30, 60), (70, 70)]) + g(ell(0, -300, 90, 16, "#e8d8a0") + path("M-40 -300 Q0 -360 40 -300 Z", "#e8d8a0"), 770, 720, 1.4) + page(480, 640, .9, 1)
    return b


def hut_door():
    b = sky("day") + hill(460, "#8a9a6a", 32, 18) + grass(520, ("#7a9a50", "#4a6a38"), 33) + thatch_hut(1000, 700, 1.7) + fence(120, 700, 640) + tree(240, 600, 420, seed=34)
    b += alexandra(560, 840, 1.5, 1, dress="#f2f0e8") + page(380, 780, .9, 1) + oldman(1140, 880, 1.45, -1, coat="#8a7a60", arm=[(-10, 70), (-20, 90)])
    return b


def hut_inside():
    b = stove_hut_in() + peasantwoman(1150, 850, 1.1, -1, dress="#8a3a3a") + g(rect(-160, -30, 320, 30, "#7a6a4a", 8) + rect(-150, -50, 300, 30, "#8a3a3a", 8) + ell(-110, -56, 36, 16, "#e8dcc0"), 800, 640, 1.0)
    b += alexandra(430, 880, 1.65, 1, dress="#f2f0e8", tilt=4, arm=[(30, 50), (60, 70)]) + oldman(120, 880, 1.5, 1, arm=[(10, 70), (20, 100)])
    return b


def lezhnev_droshky():
    b = sky("day") + clouds(5) + hill(500, "#9aa86a", 35, 20) + ryefield(480, 6) + path("M500 500 L560 500 L1000 H L300 H Z".replace("H", str(H)), "#d8c8a0", e=op(.9))
    b += horse(1180, 780, 1.1, -1, col="#7a4a2a") + line(1180, 700, 1000, 700, "#17121a", 8) + droshky(930, 800, 1.2, 1) + lezhnev(920, 740, 1.3, -1, coat="#a09a82", arm=[(-30, 60), (-60, 50)], sit=True)
    b += alexandra(380, 880, 1.6, 1, dress="#f2f0e8", arm=[(20, 60), (60, 60)]) + g(ell(0, -300, 90, 16, "#e8d8a0") + path("M-40 -300 Q0 -360 40 -300 Z", "#e8d8a0"), 390, 830, 1.6)
    return b


def road_home():
    b = sky("day") + clouds(7) + hill(480, "#8a9a68", 36, 20) + ryefield(500, 8) + path("M600 520 L700 520 L1100 H L100 H Z".replace("H", str(H)), "#d8c8a0", e=op(.9))
    b += tree(1400, 640, 520, seed=37) + alexandra(700, 880, 1.7, 1, dress="#f2f0e8", tilt=5, arm=[(10, 60), (20, 100)]) + g(ell(0, -300, 90, 16, "#e8d8a0") + path("M-40 -300 Q0 -360 40 -300 Z", "#e8d8a0"), 710, 830, 1.7)
    return b


def pandal_road(flower=False):
    b = sky("day") + clouds(9, 4) + hill(500, "#8a9a68", 38, 20) + ryefield(520, 9, col=("#c8b04a", "#9a7a28")) + path("M600 540 L720 540 L1200 H L100 H Z".replace("H", str(H)), "#d8c8a0", e=op(.9))
    b += alexandra(1000, 880, 1.65, -1, dress="#f2f0e8", arm=[(-20, 60), (-50, 90)] if flower else [(10, 60), (20, 100)]) + pandal(580, 880, 1.8, 1, arm=[(30, 40), (80, 20)] if not flower else [(40, 50), (110, 40)])
    if flower:
        b += circ(750, 590, 10, "#4a6aca") + circ(760, 580, 7, "#fff") + line(750, 598, 746, 640, "#4a8a3a", 4)
    return b


def kids_road():
    b = sky("day") + clouds(12, 3) + hill(500, "#8a9a68", 40, 20) + grass(540, seed=41) + path("M640 540 L760 540 L1250 H L50 H Z".replace("H", str(H)), "#d8c8a0", e=op(.9)) + tree(160, 640, 480, seed=42) + tree(1450, 620, 460, seed=43)
    b += basistov(700, 880, 1.65, -1, arm=[(-30, 60), (-60, 60)]) + kid(1000, 880, 1.7, -1, col="#4a6a9a") + kid(1180, 880, 1.7, -1, col="#9a4a4a") + books(580, 880, 3)
    return b


def lasunskaya_house():
    b = lawn_house(lit=False, time="day", seed=44)
    b += footman(480, 880, 1.4, 1) + darya(1150, 900, 1.5, -1, arm=[(-30, 60), (-50, 70)])
    return b


def darya_study():
    b = study(False, 45) + chair(520, 760, 1.4, "#5a3a2a") + darya(540, 800, 1.5, 1, sit=True, seat="#5a3a2a", arm=[(40, 50), (80, 70)]) + pandal(1050, 900, 1.55, -1, arm=[(-30, 50), (-60, 60)])
    return b


def pigasov_portrait():
    b = drawing_room(False, 46) + pigasov(780, 900, 1.9, 1, arm=[(20, 60), (50, 70)], arm2=[(-10, 70), (0, 110)]) + darya(1250, 900, 1.5, -1, arm=[(-20, 60), (-40, 70)]) + path("M600 330 q60 -60 120 0", "none", "#d0c8b0", 6, op(.0))
    b += "".join(path(f"M{x} {y} q14 -22 28 0", "none", "#3a2a1a", 4, op(.5)) for x, y in ((900, 320), (940, 300)))
    return b


def drawing_room_pand():
    b = drawing_room(False, 47) + darya(880, 800, 1.5, -1, sit=True, seat="#5a2e34", arm=[(-20, 60), (-40, 80)]) + pandal(1250, 900, 1.65, -1, tilt=-6, arm=[(-30, 50), (-60, 60)]) + natalya(300, 880, 1.45, 1, arm=[(10, 60), (40, 70)])
    return b


def pigasov_hobby():
    b = drawing_room(False, 48) + pigasov(500, 900, 1.9, 1, arm=[(50, 20), (110, -40)], arm2=[(-10, 70), (0, 110)]) + darya(1100, 800, 1.5, -1, sit=True, seat="#5a2e34", arm=[(-20, 60), (-40, 90)]) + alexandra(1380, 900, 1.5, -1)
    b += pandal(820, 900, 1.6, -1, tilt=4, arm=[(-30, 60), (-60, 70)])
    return b


def basistov_ukr():
    b = drawing_room(False, 49) + pigasov(480, 900, 1.9, 1, arm=[(40, 40), (90, 0)]) + basistov(1000, 900, 1.7, -1, arm=[(-50, 40), (-90, 0)], arm2=[(-30, 70), (-50, 100)]) + darya(1380, 900, 1.4, -1, arm=[(-20, 60), (-40, 80)])
    b += paper_sheet(780, 640, 120, 160, -8)
    return b


def natalya_alexandra():
    b = drawing_room(False, 50) + embroidery_frame(760, 650) + natalya(620, 820, 1.55, 1, sit=True, seat="#5a2e34", arm=[(40, 50), (80, 70)]) + alexandra(1000, 820, 1.5, -1, sit=True, seat="#5a2e34", arm=[(-20, 60), (-50, 80)])
    return b


def waiting_dinner():
    b = wallroom("#9a8e70", "#8a7e60", lit=True, night=False, seed=51, wx=1160) + g(table(0, 0, 900, 200, "#f0e8d8"), 800, 640, 1.0)
    b += "".join(plate(x, 660, "#b8602c", .8) for x in (480, 640, 800, 960, 1120)) + candle(800, 640, 1.0)
    b += darya(300, 900, 1.5, 1, arm=[(20, 60), (60, 70)]) + natalya(1400, 900, 1.4, -1) + pigasov(1180, 900, 1.6, -1) + basistov(450, 900, 1.5, 1)
    return b


def tarantass_arrives():
    b = lawn_house(lit=True, time="dusk", seed=52) + tarantass(400, 860, 1.5, 1) + horse(160, 840, .9, 1, col="#5a3a28") + footman(940, 890, 1.5, 1) + rudin(1100, 900, 1.65, -1, arm=[(-20, 60), (-40, 80)])
    return b


def rudin_enters():
    b = drawing_room(True, 53) + rudin(1000, 910, 1.85, -1, arm=[(-20, 60), (-40, 80)]) + darya(380, 900, 1.5, 1, arm=[(20, 60), (50, 80)]) + natalya(660, 900, 1.4, 1) + pigasov(1380, 900, 1.5, -1, tilt=2)
    return b


def rudin_pigasov():
    b = drawing_room(True, 54) + rudin(560, 910, 1.9, 1, arm=[(50, 20), (110, -30)]) + pigasov(1100, 910, 1.8, -1, arm=[(-30, 60), (-50, 80)]) + darya(1400, 800, 1.35, -1, sit=True, seat="#5a2e34") + volyn(260, 900, 1.5, 1)
    return b


def salon_listening():
    b = drawing_room(True, 55) + rudin(800, 910, 1.95, 1, arm=[(60, -10), (120, -60)], arm2=[(-10, 70), (0, 110)]) + darya(1150, 800, 1.45, -1, sit=True, seat="#5a2e34", arm=[(-20, 60), (-40, 80)]) + natalya(400, 900, 1.5, 1)
    b += basistov(220, 900, 1.5, 1) + volyn(1400, 900, 1.5, -1)
    return b


def tocqueville():
    b = drawing_room(True, 56) + darya(450, 880, 1.6, 1, arm=[(50, 40), (110, 30)]) + paper_sheet(640, 560, 60, 80, -6) + rudin(900, 910, 1.85, -1, arm=[(-30, 50), (-80, 40)]) + pigasov(1400, 700, 1.4, -1, sit=True, seat="#4a2e1c") + lamp(1040, 650, .8, "#e0a04a", halo=False)
    return b


def rudin_vanity():
    b = drawing_room(True, 57) + rudin(600, 910, 1.95, 1, arm=[(50, 20), (100, -20)], tilt=-4) + natalya(1000, 780, 1.4, -1, sit=True, seat="#5a2e34") + darya(1300, 780, 1.4, -1, sit=True, seat="#5a2e34") + volyn(1450, 900, 1.4, -1)
    return b


def write_phrase():
    b = drawing_room(True, 58) + g(table(0, 0, 400, 140, "#7a5a3a"), 760, 700, 1.0) + lamp(760, 690, .8, "#e0a04a")
    b += pigasov(900, 910, 1.9, -1, arm=[(-40, 50), (-80, 70)]) + paper_sheet(780, 640, 100, 60, -4) + rudin(380, 910, 1.8, 1, arm=[(30, 40), (70, 30)]) + darya(1380, 900, 1.4, -1)
    return b


def window_night():
    b = wallroom("#9a8e70", "#8a7e60", lit=True, night=True, seed=59, wx=900) + rect(900, 100, 300, 360, "#0e1230", e=op(.0))
    b += rudin(840, 900, 2.0, 1, arm=[(50, 30), (100, 0)], tilt=-4) + natalya(1280, 860, 1.5, -1, sit=True, seat="#5a2e34") + darya(300, 860, 1.5, 1, sit=True, seat="#5a2e34") + moon(1350, 220, 40)
    return b


def pandal_bedroom():
    b = wallroom("#7a6a58", "#6a5a48", lit=True, night=True, seed=60, curtain="#5a3a4a", wx=1200) + bed(400, 800, 1.3, quilt="#5a3a6a") + candle(780, 700, 1.1)
    b += pandal(900, 910, 1.8, 1, coat="#e8e0d0", arm=[(10, 70), (30, 40)], tilt=-4) + chair(1150, 900, 1.3)
    return b


def rudin_study():
    b = study(False, 61) + chair(460, 780, 1.5) + darya(480, 840, 1.55, 1, sit=True, seat="#5a3a2a", arm=[(40, 50), (90, 60)]) + rudin(1050, 910, 1.9, -1, arm=[(-30, 50), (-60, 60)])
    b += g(line(0, 0, 40, -20, "#e8e0d0", 4) + ell(48, -22, 6, 6, "#c0c0c0", op(.6)), 1180, 560, 1.0)
    return b


def darya_rudin_talk():
    b = study(False, 62) + chair(380, 760, 1.5) + darya(400, 830, 1.6, 1, sit=True, seat="#5a3a2a", arm=[(30, 60), (60, 90)]) + rudin(900, 910, 2.0, -1, arm=[(-30, 50), (-50, 70)], tilt=3) + books(950, 650, 5)
    return b


def lezhnev_study():
    b = study(False, 63) + darya(420, 900, 1.55, 1, arm=[(30, 50), (70, 60)]) + lezhnev(900, 910, 1.8, -1, arm=[(-20, 70), (-30, 100)]) + rudin(1300, 900, 1.8, -1, tilt=2) + chair(1100, 900, 1.2)
    return b


def lezhnev_leaves():
    b = study(False, 64) + lezhnev(1150, 910, 1.85, 1, arm=[(30, 40), (60, 20)]) + darya(500, 900, 1.6, -1, arm=[(-20, 60), (-40, 80)]) + paper_sheet(800, 720, 80, 60, 4)
    return b


def natalya_portrait():
    b = wallroom("#a89c80", "#988c70", lit=False, night=False, seed=65, rugcol="#6a3a3c", curtain="#8a6a6a", wx=1150) + natalya(520, 840, 1.9, 1, sit=True, seat="#6a4a3a", arm=[(40, 50), (80, 80)]) + books(780, 680, 4) + g(table(0, 0, 300, 120, "#7a5a3a"), 860, 700, 1.0) + mlle(1250, 900, 1.5, -1)
    return b


def terrace_walk():
    b = terrace_bg("day", 66) + natalya(500, 890, 1.65, 1, arm=[(30, 50), (60, 70)]) + mlle(300, 900, 1.5, 1) + rudin(1100, 900, 1.9, -1, arm=[(-20, 60), (-50, 70)])
    return b


def garden_rudin_speaks():
    b = garden_alley("day", 67) + natalya(700, 900, 1.6, 1, arm=[(30, 50), (70, 60)]) + rudin(1050, 900, 1.9, -1, arm=[(-50, 20), (-110, -20)], tilt=-3) + mlle(1400, 900, 1.5, -1)
    return b


def salon_evening():
    b = drawing_room(True, 68) + darya(450, 800, 1.5, 1, sit=True, seat="#5a2e34") + rudin(900, 910, 1.85, 1, arm=[(40, 40), (90, 40)]) + volyn(1350, 910, 1.55, -1, arm=[(-30, 60), (-40, 90)]) + natalya(1180, 800, 1.35, -1, sit=True, seat="#5a2e34")
    return b


def lezhnev_alexandra():
    b = wallroom("#a89c80", "#988c70", lit=True, night=True, seed=69, curtain="#6a5a6a", wx=1180) + lamp(1060, 640, .8, "#e0a04a") + g(table(0, 0, 320, 130, "#7a5a3a"), 1060, 690, 1.0)
    b += alexandra(430, 820, 1.6, 1, sit=True, seat="#5a2e34", arm=[(30, 50), (60, 70)]) + lezhnev(800, 910, 1.8, -1, arm=[(-30, 60), (-60, 80)])
    return b


def lezhnev_walks():
    b = wallroom("#a89c80", "#988c70", lit=True, night=True, seed=70, curtain="#6a5a6a", wx=1180) + lamp(1060, 640, .8, "#e0a04a") + g(table(0, 0, 320, 130, "#7a5a3a"), 1060, 690, 1.0)
    b += alexandra(380, 820, 1.55, 1, sit=True, seat="#5a2e34") + lezhnev(1000, 910, 1.95, -1, tilt=3, arm=[(-50, 20), (-100, 10)]) + glow(800, 520, 600, "#ffc873", .15)
    return b


def rudin_in_house():
    b = drawing_room(False, 71) + rudin(500, 910, 1.9, 1, arm=[(40, 50), (80, 60)]) + darya(940, 800, 1.45, -1, sit=True, seat="#5a2e34") + pandal(1300, 910, 1.55, -1, tilt=-5) + basistov(250, 910, 1.4, 1)
    return b


def rudin_natalya_books():
    b = study(False, 72) + natalya(560, 890, 1.7, 1, arm=[(40, 50), (80, 70)]) + rudin(980, 910, 1.95, -1, arm=[(-30, 60), (-60, 50)]) + books(1100, 680, 5) + g(table(0, 0, 360, 140, "#7a5a3a"), 1100, 690, 1.0)
    return b


def natalya_embroidery():
    b = wallroom("#a89c80", "#988c70", lit=False, seed=73, curtain="#8a6a6a", wx=700) + natalya(1000, 840, 1.7, -1, sit=True, seat="#6a4a3a", arm=[(-30, 50), (-70, 70)]) + embroidery_frame(780, 680) + rudin(420, 910, 1.95, 1, arm=[(30, 60), (60, 70)])
    return b


def love_talk():
    b = wallroom("#a89c80", "#988c70", lit=True, night=True, seed=74, curtain="#8a6a6a", wx=1200) + mlle(260, 880, 1.45, 1, tilt=3) + rudin(820, 910, 1.95, 1, arm=[(50, 20), (100, -10)]) + natalya(1180, 800, 1.5, -1, sit=True, seat="#6a4a3a", arm=[(-20, 60), (-40, 80)])
    return b


def natalya_night_room():
    b = wallroom("#8a7a6a", "#7a6a5a", lit=True, night=True, seed=75, curtain="#5a4a6a", wx=1180) + bed(380, 800, 1.3, quilt="#8a6a7a") + candle(900, 700, 1.2) + natalya(780, 900, 1.7, 1, sit=True, seat="#5a3a2a", arm=[(30, 60), (60, 90)])
    return b


def alex_lezhnev_visit():
    b = lezhnev_alexandra()
    return b


def alex_lezhnev_walk():
    b = garden_alley("day", 76) + alexandra(620, 900, 1.65, 1, arm=[(20, 60), (50, 70)]) + lezhnev(1000, 900, 1.85, -1, arm=[(-20, 60), (-30, 100)])
    return b


def lezhnev_pacing():
    b = wallroom("#8a8470", "#7a7460", lit=True, night=True, seed=77, curtain="#4a5a4a", wx=1200) + sofa(300, 780, 380, "#4a5a4a") + alexandra(380, 800, 1.5, 1, sit=True, seat="#4a5a4a", arm=[(30, 50), (60, 70)]) + lezhnev(1000, 910, 1.95, -1, tilt=-3, arm=[(-30, 60), (-60, 60)], arm2=[(10, 70), (20, 100)])
    b += glow(800, 520, 700, "#ffc873", .2)
    return b


def pokorsky_circle():
    b = wall("#4a3e32", "#3e3226", "#241a12", 640) + rect(560, 480, 480, 22, "#4a3420") + g(table(0, 0, 500, 150, "#6a4a30"), 800, 640, 1.0) + candle(780, 640, 1.2) + candle(900, 640, 1.0) + glow(800, 520, 700, "#ffc873", .3)
    b += basistov(300, 910, 1.55, 1, coat="#3a3a4a", hair="#2a1a0e") + lezhnev(520, 910, 1.45, 1, coat="#4a4a4a", hair="#8a6a38", wide=.9) + rudin(1180, 910, 1.8, -1, coat="#34343e", arm=[(-30, 50), (-60, 40)]) + volyn(1420, 910, 1.5, -1, coat="#5a4a3a", hair="#6a4a2a", moust=None)
    b += books(520, 640, 4) + "".join(path(f"M{x} {y} q14 -22 28 0", "none", "#d0c8b0", 3, op(.25)) for x, y in ((700, 300), (900, 260)))
    return b


def student_eloquent():
    b = wall("#4a3e32", "#3e3226", "#241a12", 640) + glow(800, 480, 760, "#ffc873", .28)
    b += rudin(800, 910, 2.05, 1, coat="#34343e", arm=[(60, -10), (120, -70)], tilt=-6) + basistov(300, 910, 1.55, 1, coat="#3a3a4a", hair="#2a1a0e") + lezhnev(1280, 910, 1.55, -1, coat="#4a4a4a", hair="#8a6a38", wide=.9) + g(table(0, 0, 380, 140, "#6a4a30"), 1000, 700, 1.0) + candle(1000, 690, 1.0)
    return b


def lezhnev_pacing2():
    return lezhnev_pacing()


def lezhnev_in_love():
    b = sky("dusk") + hill(500, "#4a5a4a", 78, 20) + grass(560, ("#4a6a3a", "#2a4028"), 79) + rect(1100, 280, 300, 440, "#c8b88a") + rect(1140, 330, 80, 100, "#ffc873") + rect(1260, 330, 80, 100, "#ffc873") + path("M1080 290 L1250 180 L1420 290 Z", "#7a4a3a")
    b += woman(1180, 640, 1.2, 1, dress="#d8a8b0", hair="#6a4a2a", style="bun") if False else natalya(1000, 880, 1.7, -1, dress="#e8c8c8", hair="#5a3a20", arm=[(-20, 60), (-50, 80)]) + lezhnev(500, 880, 1.7, 1, coat="#5a5a5a", hair="#8a6a38", wide=.9, arm=[(30, 50), (60, 40)])
    b += glow(1200, 400, 300, "#ffc873", .3) + moon(300, 160, 40)
    return b


def linden_tryst():
    b = starsky(80, 80, 600) + moon(1300, 200, 50) + grass(560, ("#2a4a38", "#12241c"), 81, 30)
    b += tree(900, 800, 760, trunk="#3a2a20", leaf=("#2e5a3a", "#3a6a44", "#264a32"), seed=82) + lezhnev(620, 900, 1.8, 1, coat="#3a3a4a", hair="#8a6a38", wide=.9, arm=[(40, 20), (90, 0)]) + rect(0, 0, W, H, "#0a1030", e=op(.15))
    return b


def girl_father():
    b = wallroom("#8a7a60", "#7a6a50", lit=True, night=True, seed=83, curtain="#7a5a4a", wx=1250) + oldman(1150, 900, 1.6, -1, coat="#5a4a3a", beard=None, arm=[(-30, 60), (-50, 90)]) + natalya(700, 900, 1.6, 1, dress="#e0c0c0", hair="#5a3a20") + lezhnev(300, 910, 1.6, 1, coat="#4a4a4a", hair="#8a6a38", wide=.9) + lamp(900, 660, .7, "#e0a04a") + g(table(0, 0, 260, 120, "#7a5a3a"), 900, 700, 1.0)
    return b


def lezhnev_parting():
    b = sky("grey") + hill(500, "#6a7a64", 84, 16) + grass(540, ("#5a7a50", "#34502c"), 85) + tarantass(1100, 800, 1.2, -1) + rudin(900, 900, 1.8, -1, coat="#26263a", arm=[(-30, 50), (-60, 60)]) + lezhnev(540, 900, 1.8, 1, coat="#4a4a4a", hair="#8a6a38", wide=.9, arm=[(20, 60), (50, 80)], tilt=-4)
    return b


def volyntsev_enters():
    b = lezhnev_pacing() + volyn(1450, 910, 1.8, -1, arm=[(-30, 60), (-40, 90)])
    return b


def natalya_morning():
    b = wallroom("#8a7a6a", "#7a6a5a", lit=False, seed=86, curtain="#7a6a7a", wx=1100) + g(rect(-60, -40, 120, 60, "#2a1c18", 6) + "".join(rect(-50 + i * 14, -70, 8, 30, "#f4efe2") for i in range(7)), 600, 700, 1.4)
    b += natalya(560, 900, 1.8, 1, dress="#ece6dc", sit=True, seat="#4a2e1c", tilt=8, arm=[(30, 50), (70, 70)])
    return b


def garden_after_rain():
    b = garden_alley("day", 87, bench=False) + clouds(14, 4, 40, 200, "#d8dcdc", .6) + natalya(600, 900, 1.7, 1, arm=[(30, 50), (60, 70)]) + rudin(1050, 900, 1.95, -1, arm=[(-40, 30), (-90, 0)]) + spots(88, 70, 560, 900, ["#bfd8e8", "#e8f2f6"], 2, 5)
    return b


def natalya_flushed():
    b = garden_alley("day", 89, bench=True) + natalya(700, 900, 2.5, 1, arm=[(30, 50), (60, 70)], tilt=-4) + rudin(1250, 900, 1.9, -1, arm=[(-30, 50), (-60, 60)])
    return b


def rudin_calls():
    b = garden_alley("day", 90) + natalya(420, 900, 1.5, 1, tilt=-6) + rudin(1100, 900, 2.0, 1, arm=[(60, -20), (120, -60)]) + glow(900, 300, 400, "#fff0c0", .25)
    return b


def natalya_alone():
    b = garden_alley("day", 91) + natalya(800, 900, 1.9, 1, tilt=8, arm=[(20, 60), (30, 40)]) + spots(92, 20, 600, 900, ["#bfd8e8"], 2, 4)
    return b


def volyntsev_garden():
    b = garden_alley("grey", 93, bench=True) + volyn(800, 900, 1.9, -1, tilt=10, arm=[(-30, 60), (-40, 40)])
    return b


def dinner_awry():
    b = wallroom("#9a8e70", "#8a7e60", lit=True, seed=94, wx=1200) + g(table(0, 0, 1000, 210, "#f0e8d8"), 800, 640, 1.0) + "".join(plate(x, 664, "#b8602c", .8) for x in (420, 600, 800, 1000, 1180)) + candle(800, 640, 1.0)
    b += natalya(260, 900, 1.45, 1, tilt=5) + darya(1400, 900, 1.45, -1) + volyn(560, 900, 1.5, 1, tilt=6) + rudin(1060, 900, 1.7, -1) + pigasov(820, 900, 1.5, 1)
    return b


def pigasov_hero():
    b = drawing_room(True, 95) + pigasov(850, 910, 1.95, 1, arm=[(50, 30), (120, -10)], arm2=[(-10, 70), (0, 110)]) + darya(1250, 800, 1.45, -1, sit=True, seat="#5a2e34", tilt=-8) + rudin(300, 910, 1.8, 1, arm=[(10, 60), (20, 100)]) + alexandra(1480, 900, 1.3, -1)
    return b


def arbour_night():
    b = starsky(96, 80, 620) + moon(1300, 180, 46) + grass(600, ("#2a4a38", "#12241c"), 97, 30)
    for i, x in enumerate((100, 300, 1250, 1450)):
        b += ell(x, 700, 170, 150, "#26402e") + ell(x - 30, 640, 120, 100, "#2e4c36") + "".join(circ(x + (j * 37) % 120 - 60, 640 + (j * 53) % 120 - 40, 8, "#a888c8", op(.7)) for j in range(14))
    b += rect(500, 400, 600, 400, "#1a2a20", e=op(.5)) + path("M480 700 L480 360 C480 200 1120 200 1120 360 L1120 700", "none", "#2e4a34", 40)
    b += rudin(700, 900, 2.0, 1, arm=[(40, 40), (80, 10)]) + natalya(1000, 900, 1.7, -1, arm=[(-20, 60), (-30, 100)])
    return b


def pandal_in_bushes():
    b = arbour_night() + ell(250, 740, 150, 160, "#1a3022") + pandal(250, 860, 1.5, 1, coat="#3a2a4a", tilt=-8, arm=[(20, 50), (40, 30)])
    return b


def volyntsev_gloomy():
    b = wallroom("#8a8470", "#7a7460", lit=False, seed=98, curtain="#4a5a4a", wx=1150) + sofa(500, 790, 400, "#4a5a4a") + volyn(500, 800, 1.7, 1, sit=True, seat="#4a5a4a", tilt=12, arm=[(30, 60), (50, 90)]) + alexandra(1200, 900, 1.5, -1, arm=[(-20, 60), (-30, 90)])
    return b


def rudin_visits_volyn():
    b = wallroom("#8a8470", "#7a7460", lit=False, seed=99, curtain="#4a5a4a", wx=1200) + volyn(1050, 910, 1.9, -1, arm=[(-30, 60), (-60, 50)], arm2=[(-10, 70), (-20, 100)]) + rudin(520, 910, 2.0, 1, arm=[(40, 50), (80, 40)])
    return b


def volyntsev_strain():
    b = wallroom("#8a8470", "#7a7460", lit=False, seed=100, curtain="#4a5a4a", wx=1200) + volyn(1000, 910, 2.1, -1, arm=[(-70, 50), (-110, 70)], arm2=[(-60, 70), (-100, 90)], tilt=-4) + rudin(480, 910, 1.8, 1, tilt=3)
    return b


def alexandra_volyn():
    b = wallroom("#8a8470", "#7a7460", lit=False, seed=101, curtain="#4a5a4a", wx=1200) + sofa(1000, 800, 380, "#4a5a4a") + volyn(1010, 800, 1.7, -1, sit=True, seat="#4a5a4a", arm=[(-20, 60), (-40, 90)]) + alexandra(450, 910, 1.7, 1, arm=[(30, 60), (60, 70)])
    return b


def rudin_home_drive():
    b = starsky(102, 80, 560) + moon(300, 160, 40) + grass(560, ("#2a4a38", "#12241c"), 103, 30) + path("M700 580 L800 580 L1300 H L100 H Z".replace("H", str(H)), "#4a4a40", e=op(.8))
    b += droshky(760, 840, 1.5, 1) + horse(1100, 820, 1.2, -1, col="#4a2a1a") + line(1080, 740, 900, 740, "#17121a", 8) + rudin(740, 770, 1.5, 1, sit=True, tilt=8, arm=[(20, 60), (30, 90)])
    return b


def note_from_maid():
    b = wallroom("#8a7a60", "#7a6a50", lit=True, night=True, seed=104, curtain="#5a3a4a", wx=1200) + rudin(560, 910, 1.95, 1, arm=[(40, 50), (70, 60)]) + maid(1000, 900, 1.6, -1, arm=[(-30, 60), (-60, 50)]) + paper_sheet(780, 590, 60, 40, -10, "#f6f0e0") + candle(760, 700, 1.0)
    return b


def pond_morning():
    return pond_bg("grey", 105)


def natalya_masha():
    b = pond_bg("grey", 106) + natalya(520, 900, 1.8, 1, dress="#d6dae4", arm=[(20, 60), (40, 100)], tilt=4) + maid(250, 900, 1.5, 1) + g(ell(0, 0, 60, 14, "#8a8a80"), 1000, 880, 1.0)
    return b


def meeting_pond():
    b = pond_bg("grey", 107) + natalya(800, 900, 1.9, 1, dress="#d6dae4", arm=[(30, 50), (50, 80)]) + rudin(1180, 900, 2.0, -1, arm=[(-30, 50), (-50, 70)])
    return b


def natalya_weeps():
    b = pond_bg("grey", 108) + natalya(700, 900, 2.2, 1, dress="#d6dae4", tilt=8, arm=[(30, 20), (50, 10)], arm2=[(10, 30), (30, 10)]) + rudin(1150, 900, 1.95, -1, arm=[(-30, 60), (-50, 90)])
    return b


def rudin_implores():
    b = pond_bg("grey", 109) + natalya(520, 900, 1.85, -1, dress="#d6dae4", tilt=-4) + rudin(900, 900, 2.0, -1, arm=[(-60, 30), (-110, 60)], tilt=6) + clouds(30, 3, 60, 200, "#9aa0a8", .5)
    return b


def rudin_on_dam():
    b = pond_bg("grey", 110) + rudin(700, 700, 1.7, 1, tilt=8, arm=[(20, 60), (30, 100)], arm2=[(10, 60), (20, 100)]) + droshky(1250, 820, 1.2, 1) + horse(1500, 820, 1.0, -1) + lezhnev(1240, 720, 1.2, 1, sit=True, arm=[(-20, 60), (-30, 80)])
    return b


def balcony_bg(time="day", seed=111):
    b = sky(time) + clouds(seed, 4) + hill(480, "#8a9a68", seed, 20) + grass(520, seed=seed) + tree(150, 700, 480, seed=seed + 1)
    b += rect(0, 700, W, 200, "#b8a47a") + rect(0, 690, W, 20, "#8a7a56") + "".join(rect(x, 560, 14, 140, "#6a5a3a") for x in range(60, W, 90)) + rect(0, 550, W, 14, "#6a5a3a")
    return b


def volyn_lezhnev_balcony():
    b = balcony_bg("day", 112) + lezhnev(1100, 900, 1.9, -1, arm=[(-30, 60), (-50, 80)]) + chair(1120, 900, 1.5) + volyn(500, 900, 1.9, 1, tilt=4, arm=[(30, 60), (60, 80)]) + g(line(0, 0, 40, -30, "#3a2a1c", 8) + rect(40, -50, 24, 24, "#6a4a2a", 4), 1230, 700, 1.0)
    return b


def letter_reading():
    b = balcony_bg("day", 113) + lezhnev(900, 900, 1.9, 1, tilt=4, arm=[(30, 60), (50, 30)], arm2=[(10, 60), (40, 20)]) + paper_sheet(1010, 560, 90, 120, 6) + volyn(1300, 900, 1.8, -1, arm=[(-30, 60), (-50, 80)]) + alexandra(380, 900, 1.5, 1, arm=[(20, 60), (40, 70)])
    return b


def balcony_talk():
    b = balcony_bg("day", 114) + lezhnev(1050, 900, 1.9, -1, arm=[(-50, 50), (-90, 40)], tilt=-3) + alexandra(520, 900, 1.65, 1, arm=[(20, 60), (50, 80)])
    return b


def lezhnev_runs():
    b = garden_alley("day", 115) + lezhnev(900, 900, 1.9, 1, tilt=-10, arm=[(30, 40), (70, 20)], arm2=[(-30, 40), (-70, 20)]) + alexandra(380, 900, 1.5, 1, arm=[(30, 60), (50, 90)])
    return b


def rudin_locked():
    b = wallroom("#8a7a60", "#7a6a50", lit=True, night=False, seed=116, curtain="#5a3a4a", wx=1200) + g(table(0, 0, 360, 130, "#7a5a3a"), 800, 690, 1.0) + paper_sheet(780, 660, 120, 90, -6) + rudin(1050, 900, 1.9, -1, sit=True, seat="#4a2e1c", tilt=6, arm=[(-30, 50), (-60, 70)])
    b += chair(1050, 900, 1.4)
    return b


def darya_receives():
    b = drawing_room(False, 117) + darya(500, 800, 1.55, 1, sit=True, seat="#5a2e34", arm=[(30, 60), (60, 80)]) + rudin(1100, 910, 1.9, -1, arm=[(-30, 60), (-40, 90)], tilt=3) + pandal(1400, 910, 1.4, -1, tilt=-4)
    return b


def rudin_leaves_room():
    b = wallroom("#8a7a60", "#7a6a50", lit=True, seed=118, curtain="#5a3a4a", wx=1200) + g(rect(-100, -60, 200, 60, "#6a4a2a", 6) + rect(-100, -90, 200, 36, "#7a5a3a", 6), 450, 790, 1.0) + rudin(800, 910, 1.95, 1, tilt=4, arm=[(30, 60), (50, 90)]) + paper_sheet(480, 700, 80, 60, -4)
    return b


def packing():
    b = wallroom("#8a7a60", "#7a6a50", lit=True, seed=119, curtain="#5a3a4a", wx=1200) + g(rect(-140, -90, 280, 90, "#6a4a2a", 10) + rect(-140, -112, 280, 28, "#8a6a3a", 10), 600, 800, 1.0) + rudin(980, 910, 1.9, -1, arm=[(-40, 60), (-70, 90)]) + footman(300, 900, 1.5, 1) + books(1100, 700, 3)
    return b


def departure():
    b = lawn_house(lit=False, time="dusk", seed=120) + tarantass(420, 870, 1.55, 1) + horse(130, 850, .95, 1, col="#5a3a28") + rudin(780, 900, 1.9, 1, arm=[(30, 50), (60, 60)]) + basistov(1080, 900, 1.7, -1, arm=[(-30, 60), (-50, 90)]) + footman(1360, 900, 1.5, -1)
    return b


def basistov_farewell():
    b = lawn_house(lit=False, time="dusk", seed=121) + tarantass(1050, 860, 1.5, -1) + horse(1450, 830, .95, -1, col="#5a3a28") + rudin(780, 900, 1.9, 1, arm=[(30, 50), (60, 60)]) + basistov(500, 900, 1.8, 1, arm=[(30, 60), (70, 40)], tilt=-5)
    return b


def natalya_letter():
    b = wallroom("#8a7a6a", "#7a6a5a", lit=True, night=True, seed=122, curtain="#5a4a6a", wx=1200) + g(table(0, 0, 380, 140, "#7a5a3a"), 760, 700, 1.0) + candle(900, 690, 1.2) + paper_sheet(700, 660, 130, 100, -4, "#f6f0e0")
    b += natalya(560, 900, 1.8, 1, sit=True, seat="#5a3a2a", tilt=10, arm=[(40, 50), (70, 80)])
    return b


def natalya_letter2():
    b = wallroom("#8a7a6a", "#7a6a5a", lit=True, night=True, seed=123, curtain="#5a4a6a", wx=1200) + g(table(0, 0, 380, 140, "#7a5a3a"), 760, 700, 1.0) + candle(900, 690, 1.2) + paper_sheet(700, 660, 130, 100, 4, "#f6f0e0")
    b += natalya(960, 900, 1.8, -1, sit=True, seat="#5a3a2a", tilt=-6, arm=[(-40, 50), (-70, 80)])
    return b


def burn_letter():
    b = wallroom("#8a7a6a", "#7a6a5a", lit=True, night=True, seed=124, curtain="#5a4a6a", wx=1200) + candle(760, 720, 1.5) + natalya(540, 900, 1.9, 1, tilt=4, arm=[(40, 40), (90, 20)])
    b += path("M780 600 q20 -30 40 -10 q-10 30 -40 10", "#3a2a22") + g(path("M0 0 q10 -30 20 -10", "none", "#6a5a50", 4), 800, 540, 1.0) + glow(780, 640, 260, "#ffb050", .35)
    return b


def darya_natalya():
    b = study(False, 125) + chair(480, 780, 1.5) + darya(500, 840, 1.6, 1, sit=True, seat="#5a3a2a", arm=[(40, 50), (80, 70)]) + natalya(1020, 900, 1.6, -1, arm=[(-20, 60), (-30, 90)], tilt=-3)
    return b


def volyn_dinner():
    b = wallroom("#9a8e70", "#8a7e60", lit=True, seed=126, wx=1200) + g(table(0, 0, 900, 200, "#f0e8d8"), 800, 640, 1.0) + "".join(plate(x, 664, "#b8602c", .8) for x in (480, 660, 840, 1020)) + candle(800, 640, 1.0)
    b += darya(320, 900, 1.5, 1) + alexandra(1280, 900, 1.5, -1) + volyn(1100, 900, 1.5, -1) + natalya(560, 900, 1.4, 1, tilt=3) + pigasov(900, 900, 1.4, -1)
    return b


def natalya_alone_night():
    b = wallroom("#7a6a5a", "#6a5a4a", lit=True, night=True, seed=127, curtain="#4a3a5a", wx=1220) + bed(380, 800, 1.3, quilt="#6a5a7a") + candle(900, 700, 1.2) + natalya(800, 900, 1.8, -1, sit=True, seat="#5a3a2a", tilt=6, arm=[(-30, 60), (-50, 90)]) + moon(1350, 220, 40)
    return b


def balcony_baby():
    b = balcony_bg("day", 128) + alexandra(1000, 900, 1.7, -1, dress="#e0e8f0", sit=True, seat="#6a4a2a", arm=[(-20, 60), (-40, 80)]) + woman(420, 900, 1.4, 1, dress="#7a6a8a", hair="#4a3a2a", style="scarf", arm=[(30, 60), (60, 60)]) + kid(520, 870, .8, 1, col="#fff")
    return b


def pigasov_balcony():
    b = balcony_bg("day", 129) + pigasov(500, 900, 1.9, 1, tilt=4, arm=[(30, 60), (60, 70)]) + alexandra(1050, 900, 1.65, -1, dress="#e0e8f0", sit=True, seat="#6a4a2a")
    return b


def lezhnev_arrives():
    b = balcony_bg("dusk", 130) + droshky(1050, 880, 1.3, -1) + horse(1400, 870, 1.0, -1, col="#7a4a2a") + lezhnev(1030, 800, 1.3, -1, sit=True, arm=[(-20, 60), (-30, 80)]) + alexandra(450, 900, 1.6, 1, arm=[(30, 60), (50, 80)]) + basistov(700, 900, 1.6, 1, arm=[(20, 60), (40, 90)])
    return b


def alexandra_letter():
    b = balcony_bg("day", 131) + alexandra(560, 900, 1.7, 1, dress="#e0e8f0", arm=[(30, 60), (50, 40)], arm2=[(10, 50), (30, 30)]) + paper_sheet(700, 640, 70, 90, 6) + pigasov(1150, 900, 1.8, -1, arm=[(-30, 60), (-50, 80)])
    return b


def basistov_talks():
    b = balcony_bg("day", 132) + basistov(560, 900, 1.8, 1, arm=[(30, 40), (70, 20)]) + alexandra(1000, 900, 1.65, -1, dress="#e0e8f0") + lezhnev(1380, 900, 1.8, -1, arm=[(-20, 60), (-30, 90)])
    return b


def pigasov_anecdote():
    b = wallroom("#9a8e70", "#8a7e60", lit=True, seed=133, wx=1200) + g(table(0, 0, 900, 200, "#f0e8d8"), 800, 640, 1.0) + "".join(plate(x, 664, "#b8602c", .8) for x in (480, 660, 840, 1020)) + candle(800, 640, 1.0)
    b += pigasov(300, 900, 1.9, 1, arm=[(40, 40), (90, 0)]) + alexandra(1200, 900, 1.5, -1) + lezhnev(1400, 900, 1.5, -1) + basistov(980, 900, 1.5, -1, tilt=-4)
    return b


def toast():
    b = wallroom("#9a8e70", "#8a7e60", lit=True, seed=134, wx=1200) + g(table(0, 0, 900, 200, "#f0e8d8"), 800, 640, 1.0) + candle(800, 640, 1.0)
    b += lezhnev(500, 900, 1.9, 1, arm=[(30, 40), (60, -20)]) + basistov(1000, 900, 1.9, -1, arm=[(-30, 40), (-60, -10)]) + alexandra(1380, 900, 1.5, -1) + pigasov(240, 900, 1.5, 1)
    b += "".join(g(path("M-8 -30 L8 -30 L5 0 L-5 0 Z", "#e8f0f4", e=op(.7)), x, y, 1.4) for x, y in ((690, 560), (820, 550), (900, 560)))
    return b


def alex_misha():
    b = wallroom("#a89c80", "#988c70", lit=True, night=True, seed=135, curtain="#6a5a6a", wx=1180) + lamp(1060, 640, .8, "#e0a04a") + g(table(0, 0, 320, 130, "#7a5a3a"), 1060, 690, 1.0) + alexandra(500, 910, 1.7, 1, arm=[(30, 60), (60, 70)]) + lezhnev(950, 910, 1.8, -1, arm=[(-30, 60), (-60, 80)])
    return b


def rudin_road():
    b = sky("grey") + clouds(136, 5, 40, 240, "#9aa0a8", .6) + hill(520, "#7a8a68", 137, 16) + grass(560, ("#6a8a58", "#3e5a30"), 138) + path("M700 560 L780 560 L1500 H L-100 H Z".replace("H", str(H)), "#bba982", e=op(.9))
    b += g(rect(-170, -70, 340, 40, "#6a4a2a", 8) + carriage_wheel(-100, -40, 44) + carriage_wheel(100, -40, 44) + rect(-120, -120, 220, 46, "#8a6a3a", 6), 760, 830, 1.5) + horse(1300, 840, 1.1, -1, col="#9a8a7a") + horse(1000, 840, 1.0, -1, col="#4a3a2a") + rudin(580, 770, 1.3, 1, coat="#3a3a4a", sit=True, tilt=6, arm=[(20, 60), (40, 80)])
    return b


def post_station():
    b = post_room(139) + rudin(520, 910, 1.9, 1, tilt=3, arm=[(30, 60), (50, 90)]) + oldman(1100, 910, 1.65, -1, coat="#5a4a3a", beard=("#9a9a90", 50), arm=[(-20, 70), (-30, 100)])
    return b


def post_station2():
    b = post_room(140) + rudin(1060, 900, 1.9, -1, arm=[(-60, 40), (-100, 60)], tilt=-3) + oldman(500, 910, 1.65, 1, coat="#5a4a3a", beard=("#9a9a90", 50), arm=[(30, 70), (50, 100)])
    return b


def rudin_cart():
    b = sky("dawn") + hill(520, "#7a8a68", 141, 16) + grass(560, ("#6a8a58", "#3e5a30"), 142) + path("M700 560 L780 560 L1500 H L-100 H Z".replace("H", str(H)), "#bba982", e=op(.9))
    b += g(rect(-170, -70, 340, 40, "#6a4a2a", 8) + carriage_wheel(-100, -40, 44) + carriage_wheel(100, -40, 44) + rect(-100, -110, 200, 40, "#8a6a3a", 6), 760, 830, 1.5) + horse(1260, 840, 1.1, -1, col="#6a4a3a") + rudin(700, 770, 1.3, 1, coat="#3a3a4a", sit=True, tilt=10, arm=[(20, 60), (30, 80)])
    return b


def hotel_arrival():
    b = sky("grey") + clouds(143, 6, 30, 260, "#8a909a", .6) + rect(0, 560, W, 340, "#5a5648") + rect(300, 160, 1000, 440, "#c8b890") + rect(280, 140, 1040, 30, "#6a4a3a") + "".join(rect(x, 240 + y, 60, 90, "#ffc873" if (x + y) % 3 else "#4a5060") for x in range(360, 1260, 130) for y in (0, 140))
    b += rect(700, 420, 200, 180, "#4a3024") + rect(690, 400, 220, 20, "#6a4a3a") + tarantass(300, 850, 1.45, 1) + horse(60, 830, .9, 1, col="#5a3a28") + lezhnev(1000, 900, 1.8, -1, coat="#7a7664", arm=[(-30, 60), (-60, 80)]) + footman(1280, 900, 1.5, -1, coat="#4a3a3a")
    b += rain(144, 300, .5)
    return b


def hotel_servant():
    b = hotel_room(True, True, 145) + footman(1050, 910, 1.8, -1, coat="#3a3a4a", arm=[(-30, 60), (-60, 80)]) + lezhnev(520, 910, 1.95, 1, coat="#7a7664", arm=[(30, 40), (70, 30)])
    return b


def hotel_dinner():
    b = hotel_room(True, True, 146) + lezhnev(1000, 910, 1.9, -1, coat="#7a7664", arm=[(-30, 50), (-60, 60)]) + rudin(560, 910, 1.95, 1, coat="#3a3a4a", arm=[(30, 50), (60, 60)])
    b += "".join(plate(x, 664, "#b8602c", .6) for x in (740, 870))
    return b


def hotel_talk():
    b = hotel_room(True, True, 147) + rudin(560, 910, 2.0, 1, coat="#3a3a4a", tilt=3, arm=[(40, 40), (90, 20)]) + lezhnev(1050, 910, 1.9, -1, coat="#7a7664", arm=[(-20, 60), (-40, 90)])
    return b


def hotel_drinks():
    b = hotel_room(True, True, 148) + rudin(560, 910, 1.95, 1, coat="#3a3a4a", arm=[(40, 50), (80, 10)]) + lezhnev(1050, 910, 1.9, -1, coat="#7a7664", arm=[(-30, 50), (-70, 10)])
    b += "".join(g(path("M-8 -30 L8 -30 L5 0 L-5 0 Z", "#e8f0f4", e=op(.8)), x, y, 1.4) for x, y in ((760, 600), (860, 600)))
    return b


def hotel_lecture():
    b = hotel_room(True, True, 149) + rudin(800, 910, 2.1, 1, coat="#3a3a4a", arm=[(60, -10), (120, -60)], tilt=-6) + lezhnev(1300, 910, 1.8, -1, coat="#7a7664", arm=[(-20, 60), (-40, 90)])
    return b


def hotel_sad():
    b = hotel_room(True, False, 150) + rudin(560, 910, 1.95, 1, coat="#3a3a4a", tilt=8, arm=[(20, 60), (30, 100)]) + lezhnev(1050, 910, 1.9, -1, coat="#7a7664", arm=[(-20, 60), (-40, 90)]) + glow(800, 520, 500, "#ffc873", .2)
    return b


def hotel_song():
    b = hotel_room(True, True, 151) + rudin(640, 910, 1.95, 1, coat="#3a3a4a", arm=[(40, 40), (90, -20)], tilt=-4) + lezhnev(1000, 910, 1.9, -1, coat="#7a7664", arm=[(-40, 40), (-90, -20)], tilt=4)
    b += "".join(path(f"M{x} {y} c8 -22 26 -14 26 6 c0 14 -16 14 -16 6 M{x + 26} {y + 6} l0 -30", "none", "#f0e0b0", 4, op(.8)) for x, y in ((700, 380), (780, 300), (900, 360), (980, 280)))
    return b


def hotel_farewell():
    b = hotel_room(True, True, 152) + rudin(540, 910, 1.95, 1, coat="#3a3a4a", arm=[(40, 50), (90, 60)]) + lezhnev(940, 910, 1.9, -1, coat="#7a7664", arm=[(-40, 50), (-90, 60)]) + glow(740, 600, 400, "#ffc873", .25)
    return b


def wind_night():
    b = starsky(153, 40, 600, "#151a28", "#3a4258") + rect(0, 0, W, 600, "#10141c", e=op(.4)) + "".join(line(x, y, x + 120, y - 20, "#8a96a8", 3, op(.4)) for x, y in ((100, 200), (400, 300), (800, 150), (1200, 260), (1450, 180)))
    b += rect(0, 700, W, 200, "#1a1e28") + rect(500, 300, 600, 480, "#3a3a46") + rect(560, 380, 100, 130, "#ffc873") + glow(610, 440, 200, "#ffc873", .35) + rect(760, 380, 100, 130, "#4a5060") + rect(940, 380, 100, 130, "#4a5060") + rect(480, 270, 640, 40, "#2a2a34")
    b += rain(154, 120, .4)
    return b


def barricade():
    b = barricade_bg() + flag(900, 540, .9) + rudin(780, 540, 1.15, 1, coat="#3a3a42", arm=[(30, -80), (50, -150)], arm2=[(-10, 70), (0, 110)])
    b += g(ell(0, -300, 90, 14, "#e8d8a0") + path("M-40 -300 Q0 -360 40 -300 Z", "#e8d8a0"), 790, 520, 1.15) + glow(800, 360, 400, "#ffb050", .22)
    b += "".join(circ(x, y, r, "#f0e0c0", op(.25)) for x, y, r in ((300, 300, 40), (1250, 240, 30), (1100, 340, 24)))
    return b


def insurgents():
    b = barricade_bg() + man(380, 900, 1.5, -1, coat="#4a3a2a", style="short", hair="#3a2a1a", arm=[(-30, 60), (-60, 80)]) + man(560, 900, 1.5, -1, coat="#5a4a3a", hair="#2a2018", arm=[(-30, 60), (-50, 90)]) + flag(1100, 660, 1.0)
    b += rect(0, 0, W, H, "#2a1a10", e=op(.12))
    return b


# ---------------------------------------------------------------- the list: (part, paragraph, picture)
SCENES = [
    ("I", 1, "01_field_walk", field_walk), ("I", 8, "03_hut_inside", hut_inside), ("I", 32, "04_lezhnev_droshky", lezhnev_droshky),
    ("I", 61, "05_road_home", road_home), ("I", 65, "06_pandalevsky_road", S(pandal_road, False)), ("I", 76, "06_pandalevsky_road", S(pandal_road, False)), ("I", 87, "06b_pandalevsky_flower", S(pandal_road, True)), ("I", 104, "07_basistov_children", kids_road),
    ("II", 1, "08_lasunskaya_house", lasunskaya_house), ("II", 2, "09_darya_study", darya_study), ("II", 5, "10_pigasov_portrait", pigasov_portrait),
    ("II", 6, "11_drawing_room_pandalevsky", drawing_room_pand), ("II", 27, "12_pigasov_hobby", pigasov_hobby), ("II", 52, "13_basistov_pigasov", basistov_ukr),
    ("II", 77, "14_natalya_alexandra", natalya_alexandra), ("II", 105, "15_waiting_dinner", waiting_dinner), ("II", 112, "16_tarantass_arrives", tarantass_arrives),
    ("III", 1, "17_rudin_enters", rudin_enters), ("III", 33, "18_rudin_pigasov", rudin_pigasov), ("III", 59, "19_salon_listening", salon_listening),
    ("III", 74, "18_rudin_pigasov", rudin_pigasov), ("III", 86, "20_tocqueville", tocqueville), ("III", 99, "21_rudin_vanity", rudin_vanity), ("III", 117, "22_write_phrase", write_phrase),
    ("III", 129, "23_window_night", window_night), ("III", 146, "24_pandalevsky_bedroom", pandal_bedroom),
    ("IV", 1, "25_rudin_study", rudin_study), ("IV", 6, "26_darya_rudin_talk", darya_rudin_talk), ("IV", 20, "25_rudin_study", rudin_study), ("IV", 47, "27_lezhnev_study", lezhnev_study), ("IV", 79, "28_lezhnev_leaves", lezhnev_leaves),
    ("V", 1, "29_natalya_portrait", natalya_portrait), ("V", 5, "30_terrace_walk", terrace_walk), ("V", 33, "31_garden_rudin_speaks", garden_rudin_speaks),
    ("V", 49, "32_salon_evening", salon_evening), ("V", 52, "33_lezhnev_alexandra", lezhnev_alexandra), ("V", 74, "34_lezhnev_walks", lezhnev_walks),
    ("VI", 1, "35_rudin_in_house", rudin_in_house), ("VI", 5, "36_rudin_natalya_books", rudin_natalya_books), ("VI", 7, "37_natalya_embroidery", natalya_embroidery),
    ("VI", 30, "38_love_talk", love_talk), ("VI", 45, "39_natalya_night_room", natalya_night_room), ("VI", 47, "33_lezhnev_alexandra", lezhnev_alexandra),
    ("VI", 72, "41_alexandra_lezhnev_walk", alex_lezhnev_walk), ("VI", 88, "42_lezhnev_pacing", lezhnev_pacing), ("VI", 90, "43_pokorsky_circle", pokorsky_circle),
    ("VI", 97, "44_student_eloquent", student_eloquent), ("VI", 101, "42_lezhnev_pacing", lezhnev_pacing), ("VI", 112, "47_linden_tryst", linden_tryst), ("VI", 116, "48_girl_and_father", girl_father), ("VI", 120, "49_lezhnev_parting", lezhnev_parting), ("VI", 127, "50_volyntsev_enters", volyntsev_enters),
    ("VII", 1, "51_natalya_morning", natalya_morning), ("VII", 2, "52_garden_after_rain", garden_after_rain), ("VII", 28, "53_natalya_flushed", natalya_flushed),
    ("VII", 52, "54_rudin_calls_after", rudin_calls), ("VII", 58, "55_natalya_alone", natalya_alone),
    ("VII", 61, "57_dinner_awry", dinner_awry), ("VII", 71, "58_pigasov_hero", pigasov_hero), ("VII", 75, "59_arbour_night", arbour_night),
    ("VIII", 1, "61_volyntsev_gloomy", volyntsev_gloomy), ("VIII", 12, "62_rudin_visits_volyntsev", rudin_visits_volyn), ("VIII", 39, "63_volyntsev_strain", volyntsev_strain),
    ("VIII", 53, "64_alexandra_volyntsev", alexandra_volyn), ("VIII", 75, "65_rudin_drives_home", rudin_home_drive), ("VIII", 79, "66_note_from_maid", note_from_maid),
    ("IX", 1, "67_pond_morning", pond_morning), ("IX", 4, "68_natalya_masha", natalya_masha), ("IX", 29, "69_meeting_pond", meeting_pond),
    ("IX", 47, "70_natalya_weeps", natalya_weeps), ("IX", 62, "71_rudin_implores", rudin_implores), ("IX", 76, "72_rudin_on_dam", rudin_on_dam),
    ("X", 1, "73_volyntsev_lezhnev_balcony", volyn_lezhnev_balcony), ("X", 34, "74_letter_reading", letter_reading), ("X", 45, "75_balcony_talk", balcony_talk), ("X", 75, "76_lezhnev_runs", lezhnev_runs),
    ("XI", 1, "77_rudin_locked", rudin_locked), ("XI", 4, "78_darya_receives", darya_receives), ("XI", 28, "79_rudin_leaves_room", rudin_leaves_room), ("XI", 30, "80_packing", packing),
    ("XI", 31, "81_departure", departure), ("XI", 34, "82_basistov_farewell", basistov_farewell), ("XI", 37, "83_natalya_letter", natalya_letter), ("XI", 43, "84_natalya_letter_again", natalya_letter2),
    ("XI", 49, "85_burn_letter", burn_letter), ("XI", 52, "86_darya_natalya", darya_natalya), ("XI", 66, "87_volyntsev_dinner", volyn_dinner), ("XI", 68, "88_natalya_alone_night", natalya_alone_night),
    ("XII", 1, "89_balcony_baby", balcony_baby), ("XII", 8, "90_pigasov_balcony", pigasov_balcony), ("XII", 26, "91_lezhnev_arrives", lezhnev_arrives),
    ("XII", 38, "92_alexandra_letter", alexandra_letter), ("XII", 44, "93_basistov_talks", basistov_talks), ("XII", 57, "94_pigasov_anecdote", pigasov_anecdote),
    ("XII", 65, "93_basistov_talks", basistov_talks), ("XII", 67, "95_toast", toast), ("XII", 78, "96_alexandra_misha", alex_misha), ("XII", 83, "97_rudin_road", rudin_road), ("XII", 90, "98_post_station", post_station),
    ("XII", 96, "99_post_station_argument", post_station2),
    ("XIII", 1, "100_hotel_arrival", hotel_arrival), ("XIII", 5, "101_hotel_servant", hotel_servant), ("XIII", 21, "102_hotel_dinner", hotel_dinner), ("XIII", 37, "103_hotel_talk", hotel_talk),
    ("XIII", 42, "107_hotel_sad", hotel_sad), ("XIII", 49, "104_hotel_drinks", hotel_drinks), ("XIII", 59, "105_hotel_lecture", hotel_lecture), ("XIII", 73, "104_hotel_drinks", hotel_drinks), ("XIII", 90, "105_hotel_lecture", hotel_lecture), ("XIII", 96, "103_hotel_talk", hotel_talk),
    ("XIII", 106, "107_hotel_sad", hotel_sad), ("XIII", 122, "107_hotel_sad", hotel_sad), ("XIII", 126, "109_hotel_song", hotel_song), ("XIII", 134, "110_hotel_farewell", hotel_farewell),
    ("XIII", 138, "112_barricade", barricade),
]
NAMES = {}
for _p, _n, _name, _fn in SCENES:
    NAMES.setdefault(_name, _fn)
# pictures drawn once, reused by name where the place returns
REUSE = {}


# ---------------------------------------------------------------- covers (3000x3000)
def branch(x, y, ang, L, seed):
    r = R(seed)
    b = ""
    px, py = 0, 0
    for k in range(9):
        a = math.radians(ang + r.uniform(-12, 12))
        nx, ny = px + L / 9 * math.cos(a), py + L / 9 * math.sin(a)
        b += line(px, py, nx, ny, "#0a0710", 14 - k)
        for sgn in (-1, 1):
            lx, ly = nx + sgn * 40, ny + r.uniform(-30, 20)
            b += ell(lx, ly, 52, 22, "#1a2e22", f'transform="rotate({sgn * 30} {lx:.0f} {ly:.0f})"')
        px, py = nx, ny
    return f'<g transform="translate({x} {y})">{b}</g>'


def cover(lang="en"):
    S_ = 3000
    b = f'<rect width="{S_}" height="{S_}" fill="#10141c"/>' + vgrad(0, 0, S_, 2200, "#141a28", "#2a3248", "#6a5a58")
    r = R(401)
    b += "".join(circ(r.uniform(0, S_), r.uniform(0, 1500), r.uniform(2, 5), "#f4e8d8", op(f"{r.uniform(.3, .9):.2f}")) for _ in range(80))
    b += circ(2350, 1000, 180, "#f2e6cc") + glow(2350, 1000, 800, "#f0d8b0", .22)
    b += path("M0 2150 C500 2100 1000 2150 1500 2110 C2000 2070 2500 2130 3000 2100 L3000 3000 L0 3000 Z", "#161a1a") + vgrad(0, 2300, S_, 700, "#1e2420", "#0a0c0c")
    # the barricade and the red flag
    b += g(rect(-300, -200, 600, 200, "#3a2e26") + "".join(rect(-280 + (i * 53) % 560, -200 + (i * 31) % 160, 70, 40, ["#5a4a3a", "#2a2018", "#6a5a4a"][i % 3]) for i in range(22)), 1500, 3000, 5.2)
    b += g(flag(0, 0, 1.0), 1500, 2200, 4.6) + glow(1500, 1500, 1100, "#ff4a3a", .14)
    b += g(rudin(0, 0, 1, 1, coat="#14141c", arm=[(30, -80), (50, -150)], arm2=[(-10, 70), (0, 110)]), 1500, 2250, 3.7)
    b += branch(0, 700, 18, 1000, 1) + branch(3000, 560, 162, 1000, 2) + branch(0, 2500, -10, 800, 3) + branch(3000, 2400, 190, 800, 4)
    if lang == "ru":
        a, t, sub = "ИВАН ТУРГЕНЕВ", [("Рудин", 460)], ["РОМАН · 1856"]
    else:
        a, t, sub = "IVAN TURGENEV", [("Rudin", 460)], ["A NOVEL · 1856"]
    txt = f'<g font-family="Lora, Georgia, serif" text-anchor="middle"><text x="1500" y="250" font-size="100" letter-spacing="30" fill="{GOLD}">{a}</text>'
    y = 640
    for w, fs in t:
        txt += f'<text x="1500" y="{y}" font-size="{fs}" font-weight="700" fill="{CREAM}">{w}</text>'; y += fs + 10
    txt += f'<rect x="1270" y="{y}" width="460" height="6" fill="{GOLD}"/>'
    for k, w in enumerate(sub):
        txt += f'<text x="1500" y="{y + 130 + k * 120}" font-size="78" letter-spacing="14" fill="{CREAM}" opacity=".88">{w}</text>'
    return svg(b + txt + "</g>", S_, S_, False)


if __name__ == "__main__":
    import sys
    os.makedirs("art", exist_ok=True)
    json.dump([{"part": p, "paragraph": n, "art": name} for p, n, name, _ in SCENES], open("scenes_plan.json", "w"), indent=1)
    for n, fn in NAMES.items():
        if len(sys.argv) > 1 and n not in sys.argv[1:] and "covers" not in sys.argv[1:]:
            continue
        if len(sys.argv) > 1 and n not in sys.argv[1:]:
            continue
        artlib._ids[0] = 0
        _new = svg(fn())
        if not os.path.exists(f"art/{n}.svg") or open(f"art/{n}.svg").read() != _new:      # unchanged files keep their time, so render.py does not redo them
            open(f"art/{n}.svg", "w").write(_new)
    if len(sys.argv) == 1 or "covers" in sys.argv:
        artlib._ids[0] = 0
        for _f, _l in (("art/cover.svg", "en"), ("art/cover_ru.svg", "ru")):
            artlib._ids[0] = 0
            _new = cover(_l)
            if not os.path.exists(_f) or open(_f).read() != _new:
                open(_f, "w").write(_new)
    print(len(SCENES), "scenes,", len(NAMES), "pictures + covers")

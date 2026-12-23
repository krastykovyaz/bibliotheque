#!/usr/bin/env python3
"""Cathedral Folk, block 4 (I.5 diary entries 1861-65, I.6 the dawn on the cliff, I.7 the bathing): the illustrations."""
import math
from leskov_common import *

try:
    import art_4h as HK
except ImportError:
    HK = None

SK = "#dca88c"
SK_D = "#c68c70"


# ---------------------------------------------------------------- helpers
def b4_water(y0, o=.82, top="#9cc0d0", bot="#4a7490", seed=3):
    r = R(seed)
    b = f'<g opacity="{o}">' + vgrad(0, y0, W, H - y0, top, bot) + "</g>"
    for _ in range(46):
        x, y = r.uniform(-60, W), r.uniform(y0 + 6, H)
        b += path(f"M{x:.0f} {y:.0f} q40 -7 90 0", "none", "#e8f2f6", 3, op(f"{r.uniform(.2, .5):.2f}"))
    return b


def b4_nude(fn, x, y, s=1.0, flip=1, **k):
    """A bather: skin-coloured body (torso only is meant to show above the water / rock)."""
    return fn(x, y, s, flip, **{**dict(coat=SK, trousers=SK, shirt=SK, apron=False, chain=False), **k})


def b4_cathedral(x, y, s=1.0, wall_="#f2ece0"):
    b = rect(-170, -170, 340, 170, wall_) + path("M-190 -168 L-140 -230 L140 -230 L190 -168 Z", "#4a7a58")
    b += rect(-60, -330, 120, 110, wall_) + path("M-72 -326 Q0 -420 72 -326 Z", "#d9b04a") + line(0, -420, 0, -470, GOLD, 5) + line(-14, -450, 14, -450, GOLD, 4)
    for dx in (-130, -70, 70, 130):
        b += path(f"M{dx-14} 0 L{dx-14} -80 Q{dx} -108 {dx+14} -80 L{dx+14} 0 Z", "#6a7a8a")
    b += rect(-170, -20, 340, 20, "#d8cfbc") + rect(-26, -90, 52, 90, "#6a4a30")
    b += rect(-240, -220, 70, 220, wall_) + path("M-250 -218 Q-205 -290 -160 -218 Z", "#4a7a58") + circ(-205, -300, 12, GOLD)
    return g(b, x, y, s)


def b4_river_bg(time="dawn", horizon=420, wy=560, mist=True, sun=True, seed=3):
    cols = {"dawn": ("#9ab0d0", "#f4d8a8", "#fbeccb"), "gold": ("#8ab4dc", "#f6dca0", "#fff0c8"), "day": ("#7eb2e0", "#cfe4ee", "#eef6f0")}[time]
    b = vgrad(0, 0, W, horizon + 80, *cols)
    if sun:
        b += glow(1180, horizon - 20, 560, "#fff0b8", .85) + circ(1180, horizon - 10, 64, "#fff6d8", op(.95))
    b += clouds(seed, 3, 40, 200, "#fff2e0", .4)
    b += hill(horizon - 8, "#8aa08a", seed, 14)
    for i in range(34):
        r = R(seed + i)
        x = i * 50 + r.uniform(-10, 10)
        b += path(f"M{x:.0f} {horizon+6} L{x+14:.0f} {horizon-r.uniform(40,70):.0f} L{x+28:.0f} {horizon+6} Z", "#3e5a48", e=op(.9))
    b += hill(horizon + 30, "#5a7a58", seed + 1, 12)
    b += vgrad(0, horizon + 40, W, wy - horizon, "#a8c6d2", "#7aa0b4")
    b += b4_water(wy - 40, .0, seed=seed)
    return b


def b4_mist(y, seed=1, o=.5, n=7, col="#f6f2ea"):
    r = R(seed)
    return "".join(ell(r.uniform(0, W), y + r.uniform(-24, 24), r.uniform(160, 340), r.uniform(18, 34), col, op(f"{o:.2f}")) for _ in range(n))


def b4_rock(x, y, rx=300, ry=48, h=70):
    """A flat river rock; y = centre of its top face. Returns (top, front) so people can sit between."""
    top = ell(x, y, rx, ry, "#8a8a82") + ell(x - 40, y - 6, rx * .7, ry * .6, "#a2a298") + ell(x + 90, y + 6, rx * .3, ry * .3, "#7a7a72")
    front = path(f"M{x-rx} {y} Q{x-rx*.9:.0f} {y+h+30} {x-rx*.4:.0f} {y+h+ry*.9:.0f} Q{x:.0f} {y+h+ry*1.05:.0f} {x+rx*.4:.0f} {y+h+ry*.9:.0f} Q{x+rx*.9:.0f} {y+h+30} {x+rx} {y} Q{x} {y+ry*1.9:.0f} {x-rx} {y} Z", "#6a6a64")
    front += path(f"M{x-rx*.8:.0f} {y+h*.8:.0f} Q{x:.0f} {y+h+ry*1.2:.0f} {x+rx*.8:.0f} {y+h*.8:.0f}", "none", "#e8f2f6", 5, op(.5))
    return top, front


def b4_robe(x, y, s=1.0, col="#8c6aa0", flip=1):
    """Porokhontsev's long silk dressing-gown (a 'chiton' to the ground)."""
    b = path("M-48 -268 C-70 -190 -96 -80 -104 0 L104 0 C96 -80 70 -190 48 -268 Z", col)
    b += path("M-2 -250 C-6 -160 -4 -60 -2 0", "none", "#00000030", 5) + path("M-60 -150 C-40 -146 -10 -150 8 -154", "none", "#00000030", 4)
    b += path("M-30 -268 L-4 -240 L24 -268", "none", "#d8c8e0", 4)
    b += head(6, -302, "#1a1210", "short", None, "#1a1210")
    b += limb("M-44 -250 L-44 -150", col, 24) + limb("M44 -250 L44 -150", col, 24) + circ(-42, -140, 11, SK) + circ(42, -140, 11, SK)
    b += ell(-8, -6, 26, 10, INK) + ell(20, -6, 26, 10, INK)
    return g(b, x, y, s, flip)


def b4_sheeted(x, y, s=1.0, flip=1):
    """Doctor Pugovkin wrapped in a white sheet to the heels (the Commander's statue)."""
    b = path("M-56 -268 C-84 -190 -102 -80 -108 -4 L108 -4 C100 -80 84 -190 58 -268 Z", "#f2f0ea")
    b += path("M-30 -240 C-40 -150 -46 -70 -44 -4 M10 -250 C14 -160 22 -70 30 -4 M44 -230 C50 -150 62 -70 76 -4", "none", "#c8c4bc", 5)
    b += path("M-56 -268 C-30 -296 30 -296 58 -268 L40 -250 L-40 -250 Z", "#e2dfd6")
    b += head(4, -312, "#e6c878", "short", None, None)
    b += ell(-26, -6, 34, 11, INK) + ell(30, -6, 34, 11, INK)
    return g(b, x, y, s, flip)


def b4_rods(x, y, s=1.0):
    return "".join(path(f"M{x+i*7} {y} C{x+i*7+(i-2)*5} {y+60*s} {x+i*5} {y+90*s} {x+i*9} {y+130*s}", "none", "#9a7a4a", 4) for i in range(6)) + line(x - 6, y + 44 * s, x + 44, y + 44 * s, "#6a4a2a", 5)


def b4_telega(x, y, s=1.0, flip=1):
    b = rect(-150, -150, 300, 32, "#6a4a2a", 6) + rect(-150, -190, 300, 44, "#8a6a3a", 4) + line(-150, -190, -150, -150, "#4a3018", 8) + line(150, -190, 150, -150, "#4a3018", 8)
    b += line(-150, -118, 190, -80, "#2a1c10", 10) + carriage_wheel(-80, -52, 52, "#6a4a2a") + carriage_wheel(90, -52, 52, "#6a4a2a")
    return g(b, x, y, s, flip)


def b4_nettles(x, y, w, h, seed=2):
    r = R(seed)
    out = ""
    for _ in range(int(w / 5)):
        a = x + r.uniform(0, w)
        tp = y - r.uniform(h * .5, h)
        out += path(f"M{a:.0f} {y} Q{a+r.uniform(-24,24):.0f} {(y+tp)/2:.0f} {a+r.uniform(-36,36):.0f} {tp:.0f}", "none", r.choice(["#4a8a34", "#5a9a3c", "#3a7028"]), 6)
    for _ in range(int(w / 9)):
        out += ell(x + r.uniform(0, w), y - r.uniform(h * .25, h * .95), 14, 8, r.choice(["#5a9a3c", "#6aaa48"]))
    return out


def b4_skull(x, y, s=1.0):
    b = circ(0, -24, 22, "#efe6d0") + rect(-12, -10, 24, 18, "#efe6d0", 4) + circ(-8, -26, 6, "#3a2a22") + circ(8, -26, 6, "#3a2a22") + path("M-3 -14 L0 -8 L3 -14 Z", "#3a2a22")
    b += "".join(rect(-10 + i * 5, 0, 3, 7, "#d8cfb8") for i in range(5))
    return g(b, x, y, s)


def b4_bone(x, y, s=1.0, rot=0):
    return f'<g transform="translate({x} {y}) rotate({rot}) scale({s})">' + line(-26, 0, 26, 0, "#efe6d0", 7) + circ(-28, -4, 6, "#efe6d0") + circ(-28, 4, 6, "#efe6d0") + circ(28, -4, 6, "#efe6d0") + circ(28, 4, 6, "#efe6d0") + "</g>"


def b4_chandelier(x, y, s=1.0):
    b = line(0, -300, 0, 0, "#6a5030", 4) + ell(0, 0, 110, 14, GOLD) + ell(0, 30, 70, 10, GOLD)
    for dx in range(-100, 101, 40):
        b += rect(dx - 3, -26, 6, 26, "#f4efe2") + circ(dx, -34, 7, "#ffd04a")
    return glow(x, y + 10, 520 * s, "#ffd27a", .5) + g(b, x, y, s)


def b4_tilt(inner, x, y, deg, s=1.0, flip=1):
    return f'<g transform="translate({x} {y}) rotate({deg}) scale({s*flip:.3f} {s:.3f})">{inner}</g>'


# ================================================================= I.5 the diary
def nettle_danilka():
    b = sky("day") + clouds(5, 3, 60, 220, "#ffffff", .5) + hill(520, "#7a8a6a", 4, 18) + grass(580, seed=5)
    b += path("M0 650 L1600 650 L1600 H L0 H Z".replace("H", str(H)), "#c8b48a", e=op(.8))
    b += tree(120, 600, 430, seed=3) + g(house(0, 0, 1.0, "#e0d4b4", "#7a4a3a"), 1220, 640, 1.55)
    b += rect(1040, 560, 18, 90, "#4a2e1c") + rect(1380, 560, 18, 90, "#4a2e1c") + fence(0, 400, 640)
    # porch of the mayor's house + the mayor's bargaining shown by the open door
    b += horse(960, 705, .88, 1, "#4a3020") + horse(1040, 695, .8, 1, "#8a8a82")
    b += b4_telega(520, 710, 1.35, 1)
    # Danilka stands in the cart in nettles, shouting
    b += danilka(520, 640, 1.1, arm=[(12, -30), (20, -90)])
    b += b4_nettles(390, 640, 280, 90, 2) + b4_nettles(440, 700, 160, 60, 6)
    b += peasant(760, 640, 1.0, 1, coat="#7a5a3a", arm=[(30, 40), (70, 60)]) + peasant(330, 700, 1.0, -1, coat="#5a6a7a")
    # watchers
    b += tuberozov(1180, 860, 1.0, -1, arm=[(30, 30), (46, -20)]) + akhilla(1400, 880, .95, -1, arm=[(30, 40), (40, 90)])
    return b


def varnava_arrives():
    b = sky("dusk") + glow(1000, 430, 700, "#ffcf8a", .5) + hill(520, "#8a7a5a", 6, 22) + grass(580, ("#a89a52", "#6a6232"), 7, 40)
    b += tree(120, 640, 500, leaf=("#c08a2a", "#d49a34", "#a8721e"), seed=8) + tree(480, 620, 380, leaf=("#b8742a", "#cc8c32", "#9a6020"), seed=9)
    b += path("M560 580 L860 580 L1300 H L-100 H Z".replace("H", str(H)), "#cbb98e", e=op(.9))
    b += thatch_hut(1200, 700, 1.4, 1, lit=True) + fence(1330, 1600, 720)
    b += prosvirnya(1245, 730, 1.15, -1, arm=[(22, 40), (40, 20)], arm2=[(-8, 50), (-20, 20)])
    # Varnava with a bundle and a stick, tall and lanky
    b += varnava(640, 840, 1.25, 1, arm=[(26, 60), (50, 110)], arm2=[(-14, 50), (-26, 16)])
    b += ell(580, 650, 46, 52, "#8a7a5a") + line(580, 598, 606, 560, "#5a4a30", 5) + line(710, 520, 770, 840, "#5a3a22", 8)
    b += ell(900, 790, 40, 10, "#00000025")
    return b


def dissection_class():
    b = wall("#8a8460", "#7c7656", "#4a3220", 640) + window(1180, 110, 280, 330, ("#c4d0d8", "#e8eaea"), rain=False, curtain=None, garden=False)
    b += rect(220, 110, 420, 250, "#2a3c34", 6) + rect(210, 100, 440, 270, "none", 0, 'stroke="#6a4a2a" stroke-width="12"') + circ(360, 220, 54, "none", 'stroke="#e8e8e0" stroke-width="4"') + path("M450 170 L560 170 M450 230 L540 230", "none", "#e8e8e0", 4)
    b += table(930, 560, 360, 140, "#7a5a3a") + b4_skull(880, 560, 1.6) + b4_bone(990, 546, 1.4, -10) + b4_bone(1040, 556, 1.2, 14)
    b += varnava(1060, 700, 1.3, -1, arm=[(-40, 60), (-90, 100)], arm2=[(-10, 60), (-20, 10)])
    for i, (x, col, hr) in enumerate(((120, "#a8484a", "#c8a050"), (270, "#4a6a9a", "#5a3a22"), (420, "#6a8a5a", "#2a1c14"), (570, "#8a5a8a", "#8a5a2a"))):
        b += rect(x - 70, 640, 140, 14, "#6a4a2a") + rect(x - 60, 654, 10, 120, "#4a3220") + rect(x + 50, 654, 10, 120, "#4a3220")
        b += child(x, 780 if i % 2 else 770, 1.4, 1, col=col, hair=hr)
    return b


def zakhary_tears():
    b = wallroom("#8e8a70", "#807c64", lit=True, win=True, seed=11, rugcol="#5a3a3a", curtain="#5a4a3a", wx=1080)
    b += rect(880, 90, 340, 400, "#c8d4dc", 0, op(.0))
    b += table(1130, 560, 220, 140, "#6a4a30") + cup(1100, 556, 1.1) + glow(1130, 540, 140, "#ffd88a", .3)
    b += tuberozov(560, 760, 1.35, 1, sit=True, seat="#4a2e1c", arm=[(30, 60), (60, 90)], arm2=[(10, 56), (40, 96)])
    b += path("M515 355 C535 372 580 374 612 352 L606 378 C575 392 535 392 508 378 Z", "#e8e2d4")
    b += zakhary(880, 780, 1.35, -1, arm=[(18, 38), (8, -26)], arm2=[(10, 36), (4, 6)])
    b += circ(842, 540, 5, "#a8d0ec", op(.9)) + circ(838, 556, 4, "#a8d0ec", op(.8))
    b += natalya(250, 780, 1.05, 1, arm=[(14, 60), (40, 64)]) + b4_rods(0, 0, 0)
    return b


def lyalin_shop():
    b = wall("#6a5238", "#5c442e", "#3a2616", 660)
    for sy in (140, 270, 400):
        b += rect(60, sy, 520, 14, "#3a2616") + "".join(g(path("M-14 0 L14 0 L6 -64 L-6 -64 Z", "#f4efe6") + circ(0, -68, 7, "#d8d4cc"), 100 + i * 70, sy, 1.0) for i in range(7))
    b += rect(60, 440, 520, 14, "#3a2616") + "".join(ell(110 + i * 80, 430, 28, 22, ["#b88a3a", "#8a3a2a", "#6a8a4a"][i % 3]) for i in range(6))
    b += b4_rods(1260, 110, 1.4) + b4_rods(1310, 120, 1.2) + glow(1000, 200, 520, "#ffc873", .3) + lamp(1000, 270, .0, "#c8603c", halo=False)
    b += line(1000, 0, 1000, 200, "#2a1a10", 4) + path("M960 200 L1040 200 L1020 250 L980 250 Z", "#c8603c") + glow(1000, 250, 220, "#ffd27a", .6)
    b += rect(80, 560, 1000, 28, "#7a5a38") + rect(80, 588, 1000, 140, "#5a3e26") + ell(300, 556, 70, 14, "#e8d8a8") + ell(520, 552, 60, 12, "#b88a3a") + rect(700, 520, 70, 40, "#8a6a3a", 4)
    b += "".join(ell(1180 + (i % 2) * 90, 740 - (i // 2) * 60, 70, 40, "#8a6a3a") + rect(1110 + (i % 2) * 90, 650 - (i // 2) * 60 + 50, 140, 20, "#6a4a2a") for i in range(3))
    b += townsman(960, 840, 1.45, -1, coat="#5a4a3a", apron=True, beard=("#6a4a2a", 50), arm=[(-30, 50), (-70, 110)], arm2=[(-10, 60), (-10, 120)])
    b += child(740, 840, 2.4, 1, col="#5a6a8a", hair="#8a6a3a", arm=[(10, 60), (6, 16)])
    b += circ(724, 590, 4, "#a8d0ec")
    return b


def pavel_walks_home():
    b = sky("day") + glow(300, 220, 500, "#fff2c8", .5) + clouds(8, 4, 40, 240, "#ffffff", .6) + hill(470, "#8aa078", 5, 18) + ryefield(500, 4, ("#d8c068", "#b8a040"), waves=True)
    b += tree(1480, 560, 380, seed=7) + tree(80, 640, 300, seed=11)
    b += path("M1000 480 L1060 480 L1700 H L-100 H Z".replace("H", str(H)), "#cbb68a") + path("M1030 480 L1700 H", "none", "#b8a074", 4)
    # the carriage far away on the road, dust behind it
    b += ell(1080, 560, 120, 26, "#d8c8a0", op(.5)) + ell(1020, 540, 90, 22, "#d8c8a0", op(.4))
    b += horse(1330, 590, .45, 1, "#3a2a20") + tarantass(1150, 590, .52, 1)
    b += tuberozov(1130, 508, .36, 1, sit=True) + peasant(1235, 520, .34, 1, coat="#3a3a4a")
    # Pavel trudges home
    b += man(560, 860, 1.5, 1, coat="#5a4a40", trousers="#3a3030", hair="#7a5a38", style="long", beard=("#7a5a38", 30), wide=.9, arm=[(20, 70), (40, 108)], arm2=[(-20, 60), (-30, 100)])
    b += line(630, 770, 700, 650, "#4a3020", 6) + ell(704, 640, 12, 20, "#c0a050") + g(ell(0, 0, 36, 9, "#00000030"), 570, 868, 1)
    b += g(path("M0 0 Q18 -6 30 4 L34 14 L2 10 Z", "#9a8a6a") + line(2, 0, -8, -6, "#6a4a2a", 3), 700, 640, 1.0)
    b += ell(500, 872, 60, 12, "#d8c8a0", op(.5))
    return b


def governor_ball():
    b = vgrad(0, 0, W, 640, "#d8c8a0", "#b89a6a") + "".join(rect(x, 0, 62, 640, "#f0e8d4") + rect(x - 8, 0, 78, 30, "#d8cdb0") + rect(x - 8, 600, 78, 40, "#d8cdb0") for x in (60, 560, 1040, 1480))
    b += "".join(rect(x, 140, 160, 300, "#2a2a4a") + rect(x, 140, 160, 300, "none", 0, 'stroke="#c79a4a" stroke-width="8"') + glow(x + 80, 290, 240, "#ffe6a0", .25) for x in (250, 1190))
    b += vgrad(0, 640, W, H - 640, "#6a4a2a", "#3a2412") + "".join(line(800 + (x - 800) * .6, 640, x, H, "#00000040", 3) for x in range(-400, 2200, 110))
    b += b4_chandelier(480, 120, 1.0) + b4_chandelier(1120, 120, 1.0)
    # dancing couples far back
    for i, x in enumerate(range(330, 1300, 170)):
        c = ["#9a2e3c", "#3a6a8a", "#8a5a9a", "#3a8a6a", "#c08a3a", "#a04a6a"][i % 6]
        b += woman(x, 640, .62, 1, dress=c, hair=["#3a2418", "#c8a050", "#1a1210"][i % 3], style="bun", wide=1.5) + man(x + 38, 640, .62, -1, coat="#22222e", style="short", hair="#4a3a2a")
    b += tuganov(560, 900, 1.5, 1, coat="#1e1e28", arm=[(30, 20), (74, 6)], arm2=[(10, 56), (20, 100)])
    b += man(1020, 900, 1.45, -1, coat="#2a4a3a", hair="#c8a860", style="short", chain=True, wide=1.0, tall=1.04, arm=[(26, 60), (24, 10)], arm2=[(10, 30), (30, 70)])
    b += woman(250, 900, 1.2, 1, dress="#4a7a9a", hair="#3a2418", wide=1.5) + woman(1330, 900, 1.2, -1, dress="#9a6aa8", hair="#c8a060", wide=1.5) + man(1470, 900, 1.2, -1, coat="#4a2a2a", hair="#8a8a88", style="short", wide=1.1)
    return b


def tuganov_plodomasovo():
    b = study(night=True, seed=12) if False else (wall("#5a4a3a", "#4e3e2e", "#2e2018", 640) + window(1140, 110, 280, 340, ("#0e1230", "#2a2c58"), rain=False, curtain="#3a4a3a", garden=False))
    b += "".join(circ(1140 + (i * 53) % 280, 120 + (i * 37) % 300, 3, "#f4f0e0", op(.7)) for i in range(14))
    b += rect(70, 120, 380, 520, "#3a2616") + "".join(rect(90 + (i % 5) * 70, 140 + (i // 5) * 100, 56, 84, ["#6a2a2a", "#2a4a5a", "#8a6a2a", "#3a3a5a", "#5a3a2a"][(i * 3) % 5]) for i in range(20))
    b += glow(800, 520, 640, "#ffc873", .3) + rug(800, 820, 700, "#5a2a3c")
    b += tuganov(560, 800, 1.35, 1, sit=True, seat="#4a2e1c", coat="#2a2a32", arm=[(40, 60), (90, 90)], arm2=[(10, 56), (40, 96)])
    b += tuberozov(1060, 800, 1.3, -1, sit=True, seat="#4a2e1c", arm=[(30, 60), (60, 70)], arm2=[(10, 56), (30, 96)])
    b += table(810, 610, 280, 140, "#6a4a30") + samovar(760, 608, .8) + cup(870, 606, 1.0) + lamp(810, 560, .0, halo=False)
    b += lamp(1040, 586, .0, halo=False)
    return b


def night_diary():
    b = wall("#4e3e30", "#42342a", "#2a1c12", 640) + window(1180, 100, 260, 330, ("#0a0e28", "#1c2048"), rain=True, seed=4, curtain="#3a2a2a", garden=False)
    b += "".join(line(1190 + (i * 41) % 250, 110 + (i * 59) % 260, 1186 + (i * 41) % 250, 140 + (i * 59) % 260, "#a8b8d0", 2, op(.5)) for i in range(18))
    b += path("M60 640 L140 120 L190 120 L130 640 Z", "#b8924a") + path("M110 640 L190 140 L232 140 L172 640 Z", "#a07c3a") + circ(165, 116, 12, "#6a4a22") + circ(212, 136, 12, "#6a4a22")
    b += glow(720, 440, 700, "#ffc873", .38)
    b += rect(430, 590, 780, 26, "#4a2e1c") + rect(460, 616, 24, 200, "#3a2616") + rect(1150, 616, 24, 200, "#3a2616")
    b += g(path("M-170 0 L170 0 L150 -34 L-150 -34 Z", "#6a2a2a") + path("M0 0 L0 -34", "none", "#2a1a14", 3), 790, 590, 1.0)
    b += g(path("M-120 -2 L0 -34 L0 -4 Z", "#efe6d2") + path("M0 -34 L120 -2 L0 -4 Z", "#f4ecd8") + "".join(line(-100 + i * 8, -6 - i * 2.5, -30 + i * 6, -10 - i * 2.2, "#8a7a5a", 2) for i in range(7)), 790, 586, 1.0)
    b += lamp(1000, 590, 1.0, "#c8603c") + ell(1120, 580, 22, 8, "#1a1a1a") + line(1120, 580, 1180, 520, "#e8e2d0", 4)
    b += tuberozov(660, 818, 1.5, 1, sit=True, seat="#4a2e1c", arm=[(80, 90), (170, 130)], arm2=[(60, 120), (140, 160)])
    b += path("M840 524 L860 564 L870 520", "none", "#e8e2d0", 5)
    return b


def window_prayer():
    b = wall("#7a7260", "#6c6452", "#3a2a1e", 700)
    b += window(900, 70, 520, 520, ("#10142a", "#3a4660"), rain=False, curtain=None, garden=False)
    b += path("M900 330 C1000 300 1180 330 1420 310 L1420 400 C1200 440 1040 410 900 430 Z", "#1a1e30") + path("M900 470 C1100 440 1260 460 1420 430 L1420 590 L900 590 Z", "#23304a")
    b += "".join(circ(930 + (i * 83) % 460, 500 + (i * 29) % 80, 3, "#f2d27a", op(.8)) for i in range(7))
    b += path("M900 70 L1420 70 L1420 150 L900 130 Z", "#d8d0b8") + line(900, 130, 1420, 150, "#8a7a5a", 5)
    b += path("M1230 330 C1260 290 1330 290 1370 340", "none", "#6a7a9a", 4, op(.7)) + "".join(line(920 + (i * 47) % 480, 160 + (i * 61) % 220, 914 + (i * 47) % 480, 190 + (i * 61) % 220, "#a8b8d0", 2, op(.5)) for i in range(14))
    b += rect(800, 590, 700, 22, "#4a3420") + glow(300, 420, 460, "#ffc873", .3) + candle(300, 600, 1.2) + rect(180, 600, 240, 20, "#4a2e1c") + rect(200, 620, 16, 190, "#3a2616") + rect(384, 620, 16, 190, "#3a2616")
    b += tuberozov(720, 850, 1.75, 1, arm=[(40, 20), (60, -20)], arm2=[(30, 60), (60, 90)])
    return b


def cliff_statue():
    b = vgrad(0, 0, W, 600, "#b4b0d0", "#f2c8a8", "#fbe8c4") + glow(300, 520, 600, "#fff0c0", .6) + clouds(9, 3, 50, 220, "#fdeee0", .5)
    b += hill(470, "#9aa4b0", 4, 14) + vgrad(0, 480, W, 150, "#b8c0cc", "#9aa4b4")
    b += rect(0, 590, W, 310, "#6a6a52") + vgrad(0, 640, W, 260, "#5a5a42", "#34402c") + tufts(5, 660, 900, 60, "#7a8a5a")
    b += b4_mist(520, 3, .6, 8) + b4_mist(590, 7, .5, 6)
    # cathedral fence and birches
    b += rect(0, 560, 360, 14, "#2a2a30") + "".join(line(x, 480, x, 570, "#2a2a30", 5) for x in range(10, 360, 30)) + b4_cathedral(180, 480, .7)
    b += tree(1400, 700, 560, seed=15, leaf=("#4a6a44", "#587a4c", "#3a5a38"), trunk="#d8d4c8") + tree(1540, 720, 420, seed=16, leaf=("#4a6a44", "#587a4c", "#3a5a38"), trunk="#d8d4c8")
    b += path("M440 760 C620 740 1040 740 1260 760 L1300 800 L400 800 Z", "#a89a74", e=op(.5))
    # the two attendants behind the 'statue'
    b += man(660, 790, 1.35, 1, coat="#7a2a2a", trousers="#2a2a3a", hair="#12100e", style="short", beard=("#12100e", 60), wide=1.1, arm=[(50, -10), (110, -30)], arm2=[(30, 30), (70, 20)])
    b += woman(990, 800, 1.4, -1, dress="#5a6a8a", hair="#c8c0b0", style="scarf", wide=1.7, arm=[(60, 10), (90, 0)], arm2=[(30, 60), (50, 90)])
    b += g(ell(0, 0, 68, 62, "#e8c060") + ell(-8, -8, 40, 30, "#f6dc90") + ell(0, 0, 68, 62, "none", 'stroke="#9a7020" stroke-width="5"'), 1130, 640, 1.0)
    b += b4_robe(820, 800, 1.55)
    b += path("M700 706 C730 690 750 690 770 700", "none", "#7a2a2a", 20) + circ(768, 700, 11, SK) + path("M968 706 C940 690 900 690 880 700", "none", "#5a6a8a", 16) + circ(880, 700, 11, SK)
    return b


def white_commander():
    b = b4_river_bg("gold", 400, 560, True, True, 5)
    b += b4_cathedral(330, 430, .75) + b4_mist(450, 2, .55, 7)
    b += path("M0 640 C300 600 800 620 1100 660 C1300 690 1500 700 1600 700 L1600 900 L0 900 Z", "#6a8a4a") + tufts(5, 690, 900, 50, "#9ab86a") + vgrad(0, 640, 1600, 260, "#6a8a4a", "#3e5e30")
    b += path("M0 560 C300 540 800 550 1100 600 C1300 640 1500 640 1600 640 L1600 700 L0 700 Z", "#8aa85a", e=op(.0))
    b += ell(500, 880, 290, 20, "#00000030", ) + path("M300 880 L720 862 L720 880 Z", "#00000030")
    b += b4_sheeted(540, 860, 1.7, 1) + g(path("M0 0 L260 -12 L260 8 Z", "#2a3a2a", e=op(.2)), 600, 868, 1)
    b += b4_tilt(b4_sheeted(0, 0, .6), 1230, 840, 0)
    return b


def akhilla_horse():
    b = b4_river_bg("gold", 410, 520, True, True, 7)
    b += b4_cathedral(260, 420, .55) + b4_mist(445, 4, .5, 6)
    b += glow(1180, 520, 400, "#fff0b8", .5)
    hx, hy, hs = 800, 660, 1.5
    b += horse(hx, hy, hs, -1, "#a8402a")
    ax = hx - 20 * hs
    b += b4_nude(man, ax + 20, hy - 190 * hs + 142 * 1.55, 1.55, 1, hair="#14100c", style="long", beard=("#14100c", 40), wide=1.55, arm=[(70, 40), (100, 6)], arm2=[(40, 54), (70, 20)]) if False else ""
    b += b4_nude(man, hx - 10, hy - 140 * hs - 44, 1.55, 1, hair="#14100c", style="long", beard=("#14100c", 40), wide=1.55, arm=[(70, 50), (130, 20)], arm2=[(40, 60), (90, 40)])
    b += b4_water(hy - 120 * hs + 10, .78, "#a8c8d4", "#3e6a88", 4) + ell(hx, hy - 120 * hs + 14, 360, 22, "#e8f2f6", op(.55)) + ell(hx - 40, hy - 120 * hs + 40, 420, 26, "#e8f2f6", op(.35))
    b += path(f"M{hx+250} {hy-100*hs+10:.0f} q60 20 160 0 q-60 -14 -160 0", "none", "#e8f2f6", 4, op(.5))
    # Pizonsky's bald head far left, like a pumpkin
    px, py = 330, 640
    b += ell(px, py + 24, 80, 14, "#e8f2f6", op(.4)) + ell(px, py, 44, 46, "#e4c8a0") + ell(px - 12, py - 14, 20, 14, "#f0dcb8") + circ(px - 14, py - 4, 4, "#4a7ab0") + circ(px + 14, py - 4, 4, "#4a7ab0") + path(f"M{px-6} {py+4} l-4 12 l12 0", "none", "#b88a68", 3)
    b += ell(px, py + 40, 120, 30, "#7aa0b8", op(.8)) + ell(px, py + 36, 70, 8, "#e8f2f6", op(.5))
    return b


def bathers_rock():
    b = b4_river_bg("day", 380, 520, True, True, 9)
    b += b4_cathedral(1380, 420, .55) + b4_mist(430, 5, .4, 6)
    b += vgrad(0, 500, W, 400, "#7aa4bc", "#3a6684")
    for i in range(50):
        r = R(30 + i)
        x, y = r.uniform(-60, W), r.uniform(530, H)
        b += path(f"M{x:.0f} {y:.0f} q40 -8 100 0", "none", "#e8f2f6", 3, op(f"{r.uniform(.2, .5):.2f}"))
    top, front = b4_rock(800, 590, 340, 52, 80)
    b += top
    b += b4_nude(pugovkin, 900, 690, 1.35, -1, sit=True, hair="#e6c878", wide=1.3, arm=[(30, 60), (34, 100)], arm2=[(-10, 60), (-10, 100)])
    b += circ(884, 354, 0, "#000") 
    b += front + ell(800, 700, 360, 20, "#e8f2f6", op(.45))
    # Akhilla swims in and slaps the doctor
    b += ell(480, 700, 120, 20, "#e8f2f6", op(.45)) + b4_nude(man, 450, 790, 1.5, 1, hair="#14100c", style="long", beard=("#14100c", 40), wide=1.55, arm=[(70, -40), (120, -100)], arm2=[(50, 40), (90, 20)])
    b += "".join(path(f"M{300+i*40} 776 q50 -14 120 0", "none", "#e8f2f6", 4, op(.6)) for i in range(4))
    b += b4_water(700, .72, "#8ab0c4", "#3e6a88", 3)
    b += ell(1110, 700, 50, 46, "#e4c8a0") + ell(1100, 686, 20, 12, "#f0dcb8") + circ(1096, 696, 4, "#4a7ab0") + circ(1124, 696, 4, "#4a7ab0") + ell(1110, 730, 90, 16, "#e8f2f6", op(.55))
    b += tuganov(0, 0, 0.0) if False else ""
    # the captain still on the bank
    b += b4_nude(man, 120, 840, 0.001, 1) if False else ""
    b += porokhontsev(210, 700, .55, 1, coat="#ddd8cc", moust="#1a1210") + g(b4_water(0, 0), 0, 0)
    return b


def bench_undress():
    b = b4_river_bg("dawn", 380, 470, True, True, 11)
    b += b4_mist(430, 6, .45, 6) + b4_cathedral(1380, 400, .5)
    # the rock far out with tiny bathers
    top, front = b4_rock(1180, 505, 90, 14, 20)
    b += top + front + man(1160, 515, .22, 1, coat=SK, trousers=SK, shirt=SK) + man(1200, 515, .22, -1, coat=SK, trousers=SK, shirt=SK)
    b += path("M0 560 C400 540 900 556 1600 560 L1600 900 L0 900 Z", "#7a8a58") + vgrad(0, 570, W, 330, "#6a8a4a", "#3a5a30") + tufts(8, 600, 900, 60, "#9ab86a")
    b += rect(260, 760, 800, 12, "#a8284a", e=op(.0)) + ell(640, 820, 480, 56, "#9a2a3c") + ell(640, 820, 410, 44, "none", 'stroke="#d8b050" stroke-width="5"')
    b += rect(440, 640, 360, 24, "#8a6a42", 4) + rect(470, 664, 22, 120, "#5a3e24") + rect(740, 664, 22, 120, "#5a3e24")
    b += g(ell(0, 0, 38, 12, "#c88a3a") + path("M-34 0 C-30 -28 30 -28 34 0 Z", "#d89a48"), 1010, 830, 1.0) + path("M960 800 q50 -50 110 0 L1070 830 L960 830 Z", "#f4f2ec")
    b += porokhontsev(600, 800, 1.5, 1, sit=True, coat="#e0d0d0", trousers="#e8e4dc", moust="#1a1210", chain=False, arm=[(20, 70), (-10, 110)], arm2=[(10, 70), (30, 110)])
    b += path("M552 560 C580 548 640 548 668 560 L660 632 L560 632 Z", "#c8504a", e=op(.0))
    b += man(430, 800, 1.4, 1, coat="#8a2a2a", trousers="#2a2a3a", hair="#12100e", style="short", beard=("#12100e", 60), wide=1.1, arm=[(70, 20), (96, -2)], arm2=[(40, 20), (70, 0)])
    b += natalya(0, 0, 0.0) if False else ""
    b += woman(900, 830, 1.5, -1, dress="#5a6a8a", hair="#c8c0b0", style="scarf", wide=1.7, tilt=8, arm=[(-30, 40), (-60, 30)], arm2=[(-40, 20), (-76, 14)])
    return b


def five_on_rock():
    b = b4_river_bg("day", 340, 480, True, True, 13)
    b += b4_mist(420, 8, .4, 5)
    b += vgrad(0, 470, W, 430, "#8ab4c8", "#386684")
    for i in range(60):
        r = R(60 + i)
        x, y = r.uniform(-60, W), r.uniform(500, H)
        b += path(f"M{x:.0f} {y:.0f} q40 -8 100 0", "none", "#e8f2f6", 3, op(f"{r.uniform(.2, .5):.2f}"))
    top, front = b4_rock(800, 600, 460, 66, 120)
    b += top
    sk = dict(hair="#14100c")
    b += b4_nude(man, 440, 700, 1.55, -1, hair="#e8e4dc", style="bald", wide=1.0, beard=None, arm=[(20, 70), (14, 108)])      # Pizonsky
    b += b4_nude(man, 650, 712, 1.55, 1, hair="#1a1210", style="short", moust="#1a1210", wide=.9, tilt=0, arm=[(20, 60), (30, 100)])    # the captain (thin)
    b += b4_nude(man, 1000, 712, 1.55, -1, hair="#e6c878", style="short", wide=1.3, arm=[(24, 60), (30, 100)])     # doctor
    b += b4_nude(man, 1160, 700, 1.7, 1, hair="#14100c", style="long", beard=("#14100c", 40), wide=1.55, arm=[(20, 70), (20, 110)])  # Akhilla
    # Komar stands washing the captain's head
    b += g(man(0, 0, 1, 1, coat=SK, trousers=SK, shirt=SK, hair="#12100e", style="short", beard=("#12100e", 60), wide=1.1, arm=[(-20, -30), (-40, -90)], arm2=[(-10, 20), (-30, 0)]), 830, 640, 1.6, -1)
    b += circ(742, 410, 0, "#fff") + ell(752, 360, 42, 30, "#f4f4f0", op(.85)) + ell(720, 390, 28, 18, "#f4f4f0", op(.8)) + circ(700, 408, 9, "#f4f4f0", op(.8))
    b += front + ell(800, 740, 500, 24, "#e8f2f6", op(.5))
    b += b4_water(720, .6, "#8ab0c4", "#3e6a88", 7)
    b += g(path("M-20 0 C-14 -30 14 -30 20 0 Z", "#f4f4f0") + ell(0, -4, 22, 6, "#c8d0d8"), 1260, 820, 1.4)
    return b


def pizonsky_echo():
    b = vgrad(0, 0, W, 560, "#82b4e0", "#e4eef0") + glow(1100, 200, 500, "#fff6d0", .5) + clouds(14, 4, 40, 200, "#ffffff", .6)
    b += hill(300, "#8aa88a", 3, 24) + hill(380, "#6a8a62", 5, 20)
    b += "".join(b4_tilt(path("M0 0 L12 -40 L24 0 Z", "#3a5a40"), 40 + i * 53, 400 + (i % 3) * 6, 0) for i in range(30))
    b += b4_cathedral(1260, 420, .7) + "".join(house(x, 450, .22, "#d8c8a0", "#7a4a3a") for x in (940, 1010, 1520, 1570))
    b += hill(450, "#5a7a50", 6, 14) + path("M0 460 L0 640 L1600 600 L1600 470 Z", "#9ab8c2") + path("M0 470 L1600 490", "none", "#b8d0d8", 3, op(.0))
    b += vgrad(0, 470, W, 430, "#8ab8cc", "#38688a") 
    for i in range(50):
        r = R(80 + i)
        x, y = r.uniform(-60, W), r.uniform(500, H)
        b += path(f"M{x:.0f} {y:.0f} q40 -8 100 0", "none", "#e8f2f6", 3, op(f"{r.uniform(.2, .5):.2f}"))
    # echo rings rolling to the hills
    for k, rr in enumerate((250, 360, 480, 620)):
        b += path(f"M{800-rr} {560-rr*.28:.0f} Q800 {560-rr*.7:.0f} {800+rr} {560-rr*.28:.0f}", "none", "#fff6d8", 4, op(f"{.6-k*.12:.2f}"))
    top, front = b4_rock(800, 640, 380, 56, 90)
    b += top
    b += b4_nude(man, 540, 740, 1.4, -1, hair="#e8e4dc", style="bald", wide=1.0, arm=[(20, 40), (20, -60)], arm2=[(10, 60), (14, 100)])
    b += b4_nude(man, 720, 750, 1.4, 1, hair="#1a1210", style="short", moust="#1a1210", wide=.9, arm=[(20, 60), (30, 100)])
    b += b4_nude(man, 1010, 750, 1.4, -1, hair="#e6c878", style="short", wide=1.3, arm=[(20, 60), (30, 100)])
    b += b4_nude(man, 1100, 740, 1.55, 1, hair="#14100c", style="long", beard=("#14100c", 40), wide=1.55, arm=[(20, 70), (20, 110)])
    b += g(man(0, 0, 1, 1, coat=SK, trousers=SK, shirt=SK, hair="#12100e", style="short", beard=("#12100e", 60), wide=1.1, arm=[(10, 40), (20, 90)], arm2=[(-10, 20), (-30, 0)]), 870, 700, 1.4, -1)
    b += front + b4_water(740, .62, "#8ab0c4", "#3e6a88", 9)
    return b


def dunking():
    b = b4_river_bg("day", 360, 500, True, True, 17)
    b += b4_mist(430, 9, .35, 5) + b4_cathedral(1450, 410, .5)
    b += vgrad(0, 490, W, 410, "#8ab4c8", "#386684")
    for i in range(60):
        r = R(110 + i)
        x, y = r.uniform(-60, W), r.uniform(520, H)
        b += path(f"M{x:.0f} {y:.0f} q40 -8 100 0", "none", "#e8f2f6", 3, op(f"{r.uniform(.2, .5):.2f}"))
    top, front = b4_rock(1180, 580, 260, 40, 80)
    b += top
    b += b4_nude(man, 1060, 690, 1.3, -1, hair="#e8e4dc", style="bald", wide=1.0, arm=[(20, 20), (16, -60)], arm2=[(20, 30), (30, -50)])
    b += b4_nude(man, 1180, 700, 1.3, 1, hair="#1a1210", style="short", moust="#1a1210", wide=.9, arm=[(20, 20), (30, -60)], arm2=[(20, 30), (22, -50)])
    b += b4_nude(man, 1300, 700, 1.3, -1, hair="#12100e", style="short", beard=("#12100e", 60), wide=1.1, arm=[(10, 30), (20, -50)], arm2=[(10, 30), (14, -40)])
    b += front
    # shore at the left, Felisata screaming, Akhilla's horse
    b += path("M0 620 C200 600 380 640 420 720 L420 900 L0 900 Z", "#7a8a58") + tufts(12, 700, 900, 24, "#9ab86a")
    b += horse(330, 740, .8, 1, "#a8402a")
    b += woman(130, 790, 1.5, 1, dress="#5a6a8a", hair="#c8c0b0", style="scarf", wide=1.7, tilt=-6, arm=[(8, -20), (20, -90)], arm2=[(-8, -10), (-6, -80)])
    # the dunking: Akhilla, with the doctor in his arm, goes under
    b += b4_water(700, .0)
    b += b4_nude(man, 760, 820, 1.7, 1, hair="#14100c", style="long", beard=("#14100c", 40), wide=1.55, tilt=6, arm=[(30, 60), (70, 40)], arm2=[(60, 60), (110, 30)])
    b += b4_tilt(b4_nude(man, 0, 0, 1, 1, hair="#e6c878", style="short", wide=1.3, arm=[(10, -40), (-10, -110)], arm2=[(20, -50), (30, -120)]), 930, 780, -70, 1.4)
    b += ell(850, 770, 220, 34, "#f4faf8", op(.75)) + "".join(circ(820 + (i * 53) % 220, 700 + (i * 31) % 80, 6 + i % 4, "#f4faf8", op(.8)) for i in range(18))
    b += "".join(path(f"M{790+i*28} {740} q{(i-4)*10} -{60+(i%3)*30} {(i-4)*18} -{110+(i%2)*40}", "none", "#f4faf8", 5, op(.7)) for i in range(9))
    b += b4_water(760, .62, "#8ab0c4", "#3e6a88", 9)
    return b


# ================================================================= the lists
SCENES_4 = [
    ("I.5", 209, "401_nettle_danilka", nettle_danilka),
    ("I.5", 210, "402_varnava_arrives", varnava_arrives),
    ("I.5", 216, "403_dissection_class", dissection_class),
    ("I.5", 218, "404_zakhary_tears", zakhary_tears),
    ("I.5", 221, "405_lyalin_shop", lyalin_shop),
    ("I.5", 224, "406_postmaster_kettle", getattr(H, "postmaster_kettle", None)),
    ("I.5", 230, "407_fresco_porch", getattr(H, "fresco_porch", None)),
    ("I.5", 232, "408_pavel_walks_home", pavel_walks_home),
    ("I.5", 236, "409_governor_ball", governor_ball),
    ("I.5", 238, "410_icon_warrior", getattr(H, "icon_warrior", None)),
    ("I.5", 239, "411_tuganov_plodomasovo", tuganov_plodomasovo),
    ("I.5", 243, "412_night_diary", night_diary),
    ("I.5", 244, "413_window_prayer", window_prayer),
    ("I.5", 245, "414_dawn_after_rain", getattr(H, "dawn_after_rain", None)),
    ("I.6", 2, "415_cliff_statue", cliff_statue),
    ("I.6", 21, "416_white_commander", white_commander),
    ("I.6", 22, "417_akhilla_horse", akhilla_horse),
    ("I.6", 30, "418_bathers_rock", bathers_rock),
    ("I.7", 1, "419_bench_undress", bench_undress),
    ("I.7", 15, "420_five_on_rock", five_on_rock),
    ("I.7", 26, "421_pizonsky_echo", pizonsky_echo),
    ("I.7", 42, "422_bones_yard", getattr(H, "bones_yard", None)),
    ("I.7", 68, "423_dunking", dunking),
]
if H is not None:
    SCENES_4 = [s for s in SCENES_4 if s[3] is not None]
else:
    SCENES_4 = [s for s in SCENES_4 if s[3] is not None]

PART_ART_4 = {"I.6": "415_cliff_statue", "I.7": "420_five_on_rock"}

FIGURES_4 = [
    {"part": "I.5", "after": 210, "art": "402_varnava_arrives", "caption": "Varnava Preepotensky comes home from the seminary", "caption_ru": "Варнава Препотенский приезжает из семинарии"},
    {"part": "I.5", "after": 218, "art": "404_zakhary_tears", "caption": "Father Zakhary in tears before the sick archpriest", "caption_ru": "Отец Захария в слезах перед больным протопопом"},
    {"part": "I.5", "after": 236, "art": "409_governor_ball", "caption": "Tuganov praises the new governor at the nobles' ball", "caption_ru": "Туганов хвалит нового губернатора на дворянском балу"},
    {"part": "I.6", "after": 2, "art": "415_cliff_statue", "caption": "The ‘statue’ on the cliff at dawn", "caption_ru": "«Статуя» на обрыве на рассвете"},
    {"part": "I.7", "after": 15, "art": "420_five_on_rock", "caption": "The bathers on the rock in the river", "caption_ru": "Купальщики на камне посреди реки"},
    {"part": "I.7", "after": 68, "art": "423_dunking", "caption": "Deacon Akhilla begins his campaign against free-thinking", "caption_ru": "Дьякон Ахилла начинает искоренение вольномыслия"},
]

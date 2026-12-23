#!/usr/bin/env python3
"""Resurrection, picture maker 05: chapters 2.IX - 2.XXIII (the apple-orchard talk, the building site, the Petersburg dinner, the general's table-turning, the Senate)."""
import os, json, sys, math
sys.dont_write_bytecode = True
import artlib
from artlib import *

# ---------------------------------------------------------------- cast
def nekh(x, y, s=1.0, flip=1, **k):
    k.setdefault("coat", "#26252f")
    return man(x, y, s, flip, hair="#3a2618", style="short", beard=("#3a2618", 44), moust="#3a2618", tall=1.05, **k)

def peasant(x, y, s=1.0, flip=1, seed=0, **k):
    coats = ["#6a6a58", "#7a5a44", "#58624a", "#8a7a5e", "#5a5048", "#6e6a74", "#7c6648"]
    hairs = ["#d8d4cc", "#5a4026", "#3a2a1c", "#b9b0a2", "#6a5030"]
    k.setdefault("coat", coats[seed % len(coats)])
    beard = (hairs[seed % len(hairs)], 50 + (seed % 3) * 12) if seed % 4 != 3 else None
    return man(x, y, s, flip, hair=hairs[(seed + 2) % len(hairs)], style="short", beard=beard, wide=.95 + (seed % 3) * .06, **k)

def official(x, y, s=1.0, flip=1, coat="#2c3a4a", hair="#8a8a86", **k):
    return man(x, y, s, flip, coat=coat, hair=hair, style=k.pop("style", "short"), **k)

def sky(top, mid, bot, h=620): return vgrad(0, 0, W, h, top, mid, bot)

def cloud(x, y, s, col="#fbf3e4", o=.9):
    return g(ell(0, 0, 150, 34, col) + ell(-60, -26, 80, 38, col) + ell(30, -40, 90, 46, col) + ell(90, -14, 70, 30, col), x, y, s, 1, op(o))

def chandelier(x, y, s=1.0):
    b = line(0, -400, 0, 0, "#2a1a10", 4) + ell(0, 0, 120, 14, GOLD) + "".join(circ(dx, -16, 7, "#fff0b0") + rect(dx - 3, -14, 6, 14, "#f4efe2") for dx in (-100, -50, 0, 50, 100))
    b += path("M-110 6 Q0 70 110 6", "none", GOLD, 4) + ell(0, 10, 60, 8, "#e8c870")
    return glow(x, y - 20 * s, 380 * s, "#ffd890", .5) + g(b, x, y, s)

# ---------------------------------------------------------------- 1. the apple orchard (2.IX)
def orchard():
    b = sky("#a8c8dc", "#cfe0d8", "#e8ecd0") + cloud(300, 150, 1.0) + cloud(1200, 110, .8)
    b += hill(470, "#9ab27a", 4, 20) + hill(520, "#7a9a5c", 7, 22)
    b += rect(0, 560, W, 340, "#6e9650") + vgrad(0, 560, W, 340, "#75a054", "#4d7238")
    b += tufts(3, 600, 880, 70, "#3e6030")
    for i, (tx, th, sd) in enumerate(((120, 520, 1), (1480, 540, 2), (700, 330, 3), (1000, 300, 4), (330, 360, 5))):
        base = 640 if th > 450 else 585
        b += tree(tx, base, th, trunk="#4a3426", leaf=("#5a8a40", "#6a9a48", "#4a7a38"), seed=sd)
        r = R(sd + 40)
        for _ in range(14):
            b += circ(tx + r.uniform(-.24, .24) * th, base - th * .68 + r.uniform(-.2, .2) * th, 8, "#c4452c")
    # table on posts, benches
    b += ell(780, 790, 560, 50, "#00000030")
    for px in (480, 1080):
        b += rect(px, 660, 18, 130, "#5a3e28")
    b += rect(430, 650, 700, 22, "#8a6a44", 3) + rect(430, 672, 700, 8, "#00000030")
    b += rect(390, 745, 780, 20, "#7a5a38", 3) + rect(410, 765, 18, 40, "#5a3e28") + rect(1130, 765, 18, 40, "#5a3e28")
    # peasants on the bench (far side, facing right toward Nekhludov? they sit left to right)
    xs = [480, 560, 640, 720, 800, 880, 960]
    for i, x in enumerate(xs):
        b += peasant(x, 765, .72, 1, seed=i, sit=True)
    b += rect(430, 640, 700, 18, "#8a6a44", 3)
    b += rect(430, 650, 700, 22, "#8a6a44", 3)
    b += rect(1010, 640, 90, 12, "#efe6d2", 0, 'transform="rotate(-3 1055 646)"')
    # Nekhludov opposite (on the right, facing left)
    b += rect(1180, 745, 160, 18, "#7a5a38", 3) + rect(1200, 763, 14, 40, "#5a3e28") + rect(1310, 763, 14, 40, "#5a3e28")
    b += nekh(1270, 765, .8, -1, sit=True, arm=[(-30, 50), (-60, 70)])
    b += rect(430, 650, 700, 22, "#8a6a44", 3)
    b += "".join(circ(r.uniform(100, 1500), r.uniform(650, 870), 4, "#c4452c") for r in [R(9)] for _ in range(14))
    return b

# ---------------------------------------------------------------- 2. the building site and the cab (2.XII)
def building_site():
    b = sky("#f0b878", "#f8d8a0", "#f0e4c4") + glow(1180, 330, 500, "#ffd890", .5)
    b += hill(430, "#b89a7c", 3, 16)
    # grey street
    b += vgrad(0, 640, W, 260, "#8a8478", "#5a544e") + rect(0, 630, W, 14, "#a89a86")
    # the huge house under scaffolding
    b += rect(260, 170, 1080, 470, "#c8b090")
    for ix in range(8):
        for iy in range(3):
            b += rect(310 + ix * 128, 210 + iy * 130, 52, 78, "#6a5a50" if iy < 2 else "#3a302c")
    # scaffold: poles and boards
    for x in range(240, 1380, 100):
        b += rect(x, 120, 12, 520, "#a07a44")
    for y in (200, 330, 460, 590):
        b += rect(230, y, 1160, 12, "#8a6430")
    for x in range(240, 1300, 100):
        b += line(x + 6, 470, x + 106, 340, "#8a6430", 7)
        b += line(x + 6, 340, x + 106, 210, "#8a6430", 7)
    # tiny workers
    r = R(5)
    for k in range(18):
        yy = [200, 330, 460, 590][k % 4]; xx = r.uniform(270, 1330)
        col = r.choice(["#e8e0d0", "#a8484a", "#5a6a7a", "#d8c8a8"])
        b += g(ell(0, -22, 7, 14, col) + circ(0, -42, 6, SKIN), xx, yy, 1.1)
        if k % 3 == 0:
            b += path(f"M{xx+8:.0f} {yy-26:.0f} L{xx+30:.0f} {yy-22:.0f}", "none", "#7a5a3a", 5) + rect(xx + 14, yy - 30, 22, 8, "#9a6a40")
    # board fence
    b += rect(0, 560, 1500, 80, "#8a6a44") + "".join(line(x, 560, x, 640, "#5a4028", 3) for x in range(0, 1500, 60))
    b += rect(1500, 600, 100, 20, "#8a6a44")
    # cart with stone
    b += g(rect(-60, -50, 120, 40, "#6a4a2c") + circ(-40, -10, 22, "#3a2a1c") + circ(40, -10, 22, "#3a2a1c") + rect(-50, -76, 100, 28, "#b8b0a0"), 1370, 760, 1)
    # cab: horse, droshky
    b += ell(620, 870, 330, 22, "#00000030")
    b += horse(330, 800, .9, 1, col="#4a3022")
    b += line(380, 770, 520, 760, "#2a1a10", 6)
    cab = path("M0 -92 L220 -92 L250 -160 L20 -160 Z", "#2a2e3a") + rect(40, -150, 190, 60, "#2a2e3a") + path("M30 -160 C30 -230 150 -240 230 -166 Z", "#1c1a20")
    cab += circ(40, -42, 42, "none", 'stroke="#2a1a10" stroke-width="9"') + circ(200, -48, 48, "none", 'stroke="#2a1a10" stroke-width="9"')
    cab += "".join(line(40, -42, 40 + 42 * math.cos(a * math.pi / 3), -42 + 42 * math.sin(a * math.pi / 3), "#2a1a10", 3) for a in range(6))
    cab += "".join(line(200, -48, 200 + 48 * math.cos(a * math.pi / 3), -48 + 48 * math.sin(a * math.pi / 3), "#2a1a10", 3) for a in range(6))
    b += g(cab, 500, 810, 1.0)
    b += nekh(590, 770, .62, 1, coat="#2a2a34", sit=True)
    b += peasant(690, 790, .6, 1, seed=2, coat="#3a4a6a", sit=True)  # the cabman
    return b

# ---------------------------------------------------------------- 3. the Petersburg dinner (2.XVII)
def dinner():
    b = wall("#6a5a44", "#7a6a50", "#3a2418", 640)
    b += frame(110, 120, 220, 300, "#5a6a58") + frame(1260, 100, 220, 320, "#6a5a4a")
    b += window(660, 90, 280, 380, sky=("#4a5a7a", "#7a8aa8"), rain=False, curtain="#6a2430")
    b += chandelier(800, 140, 1.0)
    # guests behind the table
    cast = [(300, "#8a3a5a", "#6a4a30", "w"), (470, "#2b2a3a", "#2a2018", "m"), (640, "#5a3a7a", "#d4a850", "w"), (960, "#2e4a3a", "#2a2018", "m"), (1130, "#9a5a3a", "#3a2a20", "w"), (1300, "#26262e", "#9a9a96", "m")]
    for x, col, hair, kind in cast:
        if kind == "w":
            b += woman(x, 680, .98, 1 if x < 800 else -1, dress=col, hair=hair, style="bun", sit=True)
        else:
            b += official(x, 680, .98, 1 if x < 800 else -1, coat=col, hair=hair, sit=True, style="short")
    b += nekh(800, 690, 1.0, 1, sit=True)
    # table
    b += rect(150, 590, 1300, 26, "#f6f1e4") + path("M150 612 L1450 612 L1470 800 L130 800 Z", "#ece5d4") + path("M150 612 L1450 612 L1450 640 L150 640 Z", "#00000020")
    for k in range(9):
        b += path(f"M{190+k*150} 616 q10 40 -2 74", "none", "#d6cfba", 5)
    b += ell(800, 600, 640, 16, "#fffaf0", op(.6))
    for x in range(260, 1400, 140):
        b += ell(x, 598, 40, 9, "#dfe3ea") + ell(x, 596, 28, 6, "#f8f6ee")
    b += g(rect(-5, -52, 10, 52, "#cfd6e4") + ell(0, -52, 14, 5, "#8a2430"), 520, 600, 1) + g(rect(-5, -52, 10, 52, "#cfd6e4") + ell(0, -52, 14, 5, "#8a2430"), 1080, 600, 1)
    b += g(ell(0, 0, 90, 14, "#c0c4cc") + path("M-90 0 C-70 -50 70 -50 90 0 Z", "#d6d9e0") + circ(-20, -42, 10, "#c4452c") + circ(10, -48, 10, "#d8a830") + circ(40, -40, 10, "#c4452c"), 800, 606, 1)
    # lackeys by the wall
    b += official(110, 760, 1.0, 1, coat="#3a2430", hair="#4a3a2a", style="short")
    b += official(1500, 760, 1.0, -1, coat="#3a2430", hair="#4a3a2a", style="short")
    return b

# ---------------------------------------------------------------- 4. the general's table-turning (2.XIX)
def general():
    b = rect(0, 0, W, 660, "#2a2230") + "".join(rect(x, 0, 12, 660, "#34283a") for x in range(40, W, 110))
    b += vgrad(0, 660, W, 240, "#2c1e1c", "#120a0c") + rug(800, 790, 560, "#4a2230")
    # tall window with clock tower beyond
    b += rect(1160, 90, 300, 520, "#1a1418", 4) + vgrad(1180, 110, 260, 480, "#2a3a5a", "#6a7a98", "#c8b890")
    b += rect(1280, 250, 56, 330, "#403a44") + path("M1270 250 L1308 160 L1346 250 Z", "#34303c") + circ(1308, 300, 20, "#e8dcb8") + line(1308, 300, 1308, 286, INK, 3) + line(1308, 300, 1318, 304, INK, 3)
    b += line(1310, 90, 1310, 610, "#1a1418", 9) + line(1160, 300, 1460, 300, "#1a1418", 8)
    b += path("M1130 70 C1150 300 1130 480 1090 620 L1160 620 L1160 70 Z", "#4a1e2a") + path("M1490 70 C1470 300 1490 480 1530 620 L1460 620 L1460 70 Z", "#4a1e2a")
    # dim gilded frame
    b += frame(150, 140, 240, 320, "#2a3038")
    # small inlaid round table with candle
    b += ell(700, 780, 300, 36, "#00000050")
    b += rect(692, 560, 16, 220, "#4a2e1c") + ell(700, 785, 70, 12, "#3a2418")
    b += ell(700, 556, 190, 34, "#8a5a34") + ell(700, 548, 190, 30, "#a8703c") + ell(700, 548, 130, 18, "none", 'stroke="#d8b068" stroke-width="3" opacity=".7"')
    b += candle(700, 546, .9)
    # four sitters around: general left, lady right, others behind
    b += official(420, 800, 1.1, 1, coat="#1f2a3a", hair="#e8e4dc", style="bald", sit=True, seat="#3a2418", arm=[(60, 50), (130, 70)])
    b += circ(432, 504, 0.1, "none")
    b += woman(990, 800, 1.05, -1, dress="#5a2e48", hair="#2a2018", style="bun", sit=True, seat="#3a2418", arm=[(-40, 50), (-110, 62)])
    b += woman(560, 700, .88, 1, dress="#3a4a62", hair="#c8a860", style="long", sit=True, seat="#3a2418", arm=[(40, 50), (70, 60)])
    b += glow(700, 520, 360, "#ffc873", .38)
    b += nekh(1120, 800, .5, -1, coat="#26252f") if False else ""
    return b

# ---------------------------------------------------------------- 5. the Senate entrance (2.XX)
def senate():
    b = sky("#8e9ab0", "#b8bfc8", "#dcd8cc", 700) + cloud(400, 120, 1.1, "#e4e6ea", .8) + cloud(1250, 170, .9, "#e4e6ea", .7)
    # building
    b += rect(180, 150, 1240, 520, "#cfc8b4") + path("M140 150 L800 20 L1460 150 Z", "#b8b09a") + path("M300 140 L800 50 L1300 140 Z", "#c8c0aa")
    b += rect(140, 150, 1320, 26, "#aaa28c")
    for ix in range(8):
        b += rect(236 + ix * 66 * 0, 0, 0, 0, "#000")
    for x in (230, 330, 430, 1070, 1170, 1270):
        b += rect(x, 210, 54, 420, "#e4dcc6") + rect(x - 8, 196, 70, 18, "#d0c8b0") + rect(x - 8, 626, 70, 18, "#d0c8b0") + rect(x + 14, 214, 6, 410, "#00000018")
    for x in range(560, 1060, 130):
        b += rect(x, 220, 70, 190, "#4a4a58") + rect(x + 4, 224, 62, 182, "#7a8aa0") + line(x + 35, 224, x + 35, 406, "#4a4a58", 5)
    for x in (560, 690, 820, 950):
        pass
    b += rect(700, 460, 200, 190, "#3a2a24") + path("M690 460 Q800 380 910 460 Z", "#3a2a24") + rect(740, 480, 120, 170, "#1a1216")
    for x in (520, 1010):
        b += rect(x, 470, 70, 170, "#e4dcc6") if False else ""
    b += path("M800 20 L800 -10", "none", GOLD, 3)
    # steps
    for k in range(7):
        b += rect(120 - k * 16, 650 + k * 20, 1360 + k * 32, 22, ["#b0a894", "#a69e8a"][k % 2])
    b += rect(0, 790, W, 110, "#6a645c") + "".join(line(x, 790, x - 120, 900, "#00000030", 3) for x in range(0, 1800, 90))
    # carriages
    for cx, flip, col in ((250, 1, "#1a2a3a"), (1380, -1, "#3a1a22")):
        c = rect(-110, -150, 220, 90, col, 14) + path("M-90 -150 L-60 -210 L70 -210 L96 -150 Z", col) + rect(-50, -200, 100, 44, "#7a8aa0") + circ(-70, -34, 38, "none", 'stroke="#101010" stroke-width="8"') + circ(70, -34, 38, "none", 'stroke="#101010" stroke-width="8"')
        b += ell(cx, 880, 190, 14, "#00000030") + g(c, cx, 872, 1.0, flip) + horse(cx + flip * 220, 870, .6, flip, col="#3a2a20")
    # tiny figures climbing
    b += nekh(700, 740, .36, 1, coat="#26252f") + official(760, 748, .36, 1, coat="#1a1a22", hair="#3a2a20")
    for x, y in ((960, 720), (1010, 704), (360, 700)):
        b += official(x, y, .3, 1, coat="#3a3a48", hair="#7a7a78")
    return b

# ---------------------------------------------------------------- 6. the senators' deliberation (2.XXI)
def deliberation():
    b = rect(0, 0, W, 700, "#4a3a2a") + "".join(rect(x, 0, 12, 700, "#5a4a36", 0, op(.5)) for x in range(20, W, 100))
    b += vgrad(0, 640, W, 260, "#2a1a14", "#0e0808")
    b += rect(0, 0, W, 90, "#3a2a1e") + rect(0, 86, W, 10, GOLD)
    for x in (140, 560, 980, 1340):
        b += rect(x, 150, 140, 340, "#1a1824", 4) + vgrad(x + 10, 160, 120, 320, "#6a7a98", "#a8b0b8") + line(x + 70, 160, x + 70, 480, "#1a1824", 8) + line(x + 10, 300, x + 130, 300, "#1a1824", 6)
    b += chandelier(800, 130, 1.0)
    # long green-cloth table with senators
    seats = [(300, "#2c3a4a", "#9a9a96", "m"), (520, "#2c4a3a", "#6a5a4a", "m"), (1060, "#3a2c4a", "#c0c0bc", "m"), (1280, "#2c3a4a", "#4a3a2a", "m")]
    for x, coat, hair, _ in seats:
        b += official(x, 700, 1.1, 1 if x < 800 else -1, coat=coat, hair=hair, sit=True, style="short")
    b += official(800, 710, 1.2, 1, coat="#1e2a3e", hair="#e6e2da", style="bald", sit=True, arm=[(30, 60), (60, 80)])
    b += rect(80, 610, 1440, 22, "#2e5a40") + path("M80 630 L1520 630 L1560 800 L40 800 Z", "#244a34") + rect(40, 795, 1520, 12, GOLD)
    # papers, inkstands
    for x in (240, 460, 640, 960, 1140, 1360):
        b += rect(x, 596, 80, 12, "#efe9dc", 2, 'transform="rotate(-2)"') if False else rect(x, 598, 80, 12, "#efe9dc", 2)
    b += g(rect(-14, -26, 28, 26, "#1a1824", 3) + path("M10 -26 L40 -70", "none", "#efe9dc", 4), 760, 600, 1)
    b += g(rect(-60, -18, 120, 18, "#8a2a30") + rect(-40, -30, 80, 14, "#c8a850"), 800, 598, 1)
    # standing Wolf at the right end with a paper
    b += official(1450, 860, 1.05, -1, coat="#2c2a3a", hair="#8a8a86", style="short", beard=("#8a8a86", 40), arm=[(-30, 40), (-70, 20)])
    b += rect(1505, 570, 24, 34, "#efe9dc", 2)
    return b

# ---------------------------------------------------------------- 7. Selenin and the chamberlain's uniform (2.XXIII)
def selenin():
    b = wall("#3a4a52", "#465a62", "#2a1c18", 650)
    # white-night window
    b += window(1100, 100, 340, 440, sky=("#b8c4d4", "#e8dcc8"), rain=False, curtain="#2e3a46", garden=False)
    b += path("M1100 480 L1180 440 L1240 470 L1300 420 L1360 470 L1440 450 L1440 540 L1100 540 Z", "#4a4a5a")
    # stand with embroidered court uniform
    b += rect(190, 190, 10, 470, "#2a1a10") + ell(195, 660, 70, 12, "#1a0e0c")
    u = path("M-80 -30 L-110 40 L-90 60 L-70 20 L-70 300 L70 300 L70 20 L90 60 L110 40 L80 -30 Q0 20 -80 -30 Z", "#1f3a5a") + rect(-70, 120, 140, 12, "#c79a4a")
    u += "".join(circ(0, 60 + k * 36, 6, GOLD) for k in range(5)) + path("M-80 -30 Q0 30 80 -30", "none", GOLD, 8)
    u += "".join(path(f"M{-60+k*24} 140 q10 20 0 40", "none", GOLD, 4) for k in range(6)) + "".join(path(f"M{-66+k*22} 250 q10 -20 0 -40", "none", GOLD, 3) for k in range(7))
    b += g(u, 195, 270, 1.0) + rect(120, 240, 150, 10, "#2a1a10") if False else g(u, 195, 270, 1.0)
    b += ell(195, 270, 14, 14, "#c79a4a") if False else ""
    # desk with lamp, papers
    b += official(760, 745, 1.05, -1, coat="#1e2a3a", hair="#6a5a3a", style="short", moust="#6a5a3a", sit=True, seat="#3a2418", arm=[(-30, 50), (-40, 80)])
    b += ell(760, 840, 480, 30, "#00000040")
    b += rect(400, 600, 720, 26, "#4a2e1c") + rect(420, 626, 680, 190, "#3a2418") + "".join(rect(440 + k * 218, 640, 200, 150, "#2e1c14", 4) for k in range(3))
    b += lamp(540, 600, .95, shade="#3a7a5a")
    b += g(rect(0, -22, 120, 22, "#efe6d2") + rect(10, -34, 100, 14, "#d8cdb4") + rect(20, -44, 80, 12, "#efe6d2"), 780, 600, 1)
    b += g(rect(0, -50, 90, 50, "#5a3a24") + rect(8, -44, 74, 8, "#c79a4a"), 960, 600, 1)
    # Selenin seated, head in hand, left of the lamp light
    # Nekhludov standing, small, near the door
    b += nekh(1000, 810, .95, -1, coat="#26252f")
    b += glow(560, 520, 360, "#ffc873", .35)
    return b

ITEMS = [
 dict(name="r05_apple_orchard", fn=orchard, part="2.IX", para=2, alt="Seven peasants sit on a bench at a plank table among apple trees; opposite them Nekhludov explains his plan, papers before him.",
      fig={"caption": "Nekhludov and the peasants", "caption_ru": "Нехлюдов и мужики в саду"}, art_part=False),
 dict(name="r05_building_site", fn=building_site, part="2.XII", para=1, alt="A cab with a horse stops before a huge house in wooden scaffolding, masons and hod carriers small as ants on the planks.",
      fig={"caption": "The great building", "caption_ru": "Огромный строящийся дом"}, art_part=False),
 dict(name="r05_petersburg_dinner", fn=dinner, part="2.XVII", para=1, alt="A dinner in a Petersburg drawing-room under a bright chandelier: guests in fashionable dress at a long white table, lackeys by the walls.",
      fig={"caption": "Dinner at the countess's", "caption_ru": "Обед у графини"}, art_part=False),
 dict(name="r05_table_turning", fn=general, part="2.XIX", para=4, alt="In a dark drawing-room an old general with a white cross and two ladies sit round a small inlaid table by one candle; a clock tower in the window.",
      fig={"caption": "The old general's table", "caption_ru": "Старый генерал за столиком"}, art_part=False),
 dict(name="r05_senate_steps", fn=senate, part="2.XX", para=1, alt="The grand entrance of the Senate building, columns and wide steps, carriages waiting; Nekhludov and the lawyer climb as tiny figures.",
      fig={"caption": "The Senate", "caption_ru": "Сенат"}, art_part=False),
 dict(name="r05_senators_room", fn=deliberation, part="2.XXI", para=1, alt="The senators' consulting room: a long green-clothed table with uniformed senators, the presiding one in the centre, Wolf standing with a paper.",
      fig={"caption": "The senators decide", "caption_ru": "Сенаторы совещаются"}, art_part=False),
 dict(name="r05_selenin_study", fn=selenin, part="2.XXIII", para=1, alt="Selenin sits at his desk under a green lamp, a gold-embroidered chamberlain's uniform on a stand beside him; a pale northern evening in the window.",
      fig={"caption": "Selenin's study", "caption_ru": "Кабинет Селенина"}, art_part=False),
]

if __name__ == "__main__":
    os.makedirs("art", exist_ok=True)
    meta = []
    for it in ITEMS:
        artlib._ids[0] = 0
        open(f"art/{it['name']}.svg", "w").write(svg(it['fn']()))
        meta.append({k: v for k, v in it.items() if k != "fn"})
    json.dump(meta, open("art_meta_r05.json", "w"), ensure_ascii=False, indent=1)
    print(len(ITEMS), "pictures")

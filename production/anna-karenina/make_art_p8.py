#!/usr/bin/env python3
"""Anna Karenina, Part 8: six pictures (the unread book, the volunteers' station, Vronsky on the platform, the harvest, the storm in the grove, the night sky)."""
import os, json, sys, math
sys.dont_write_bytecode = True
import artlib
from artlib import *

# ---------------------------------------------------------------- cast
def koznyshev(x, y, s=1.0, flip=1, **k):      # tall, stout, bald
    k.setdefault("coat", "#4a4a52")
    return man(x, y, s, flip, hair="#8a7a6a", style="bald", moust="#7a6a5a", wide=1.25, tall=1.04, **k)

def vronsky(x, y, s=1.0, flip=1):             # long dark coat, wide black hat, hands in pockets
    b = man(0, 0, 1, 1, coat="#2e2c34", trousers="#2a2830", hair="#1c141a", style="short", moust="#1c141a", wide=1.15, arm=[(14, 60), (16, 100)], arm2=[(-4, 60), (4, 100)])
    b += path("M-44 -150 L50 -150 L58 -34 L-52 -34 Z", "#2e2c34") + path("M-44 -150 L-40 -34", "none", "#1a1820", 4)
    b += ell(8, -334, 40, 9, "#17121a") + path("M-18 -336 C-18 -372 32 -372 32 -336 Z", "#1c1a20")
    return g(b, x, y, s, flip)

def levin(x, y, s=1.0, flip=1, **k):
    k.setdefault("coat", "#7a6a50")
    return man(x, y, s, flip, hair="#4a3020", style="short", beard=("#4a3020", 44), wide=1.2, tall=1.02, **k)

def kitty(x, y, s=1.0, flip=1, **k):
    k.setdefault("dress", "#d9a0b0")
    return woman(x, y, s, flip, hair="#a07850", style="bun", **k)

def peasant(x, y, s=1.0, flip=1, shirt="#b8453a", **k):
    return man(x, y, s, flip, coat=shirt, trousers="#4a4036", hair=k.pop("hair", "#6a4a2a"), style="short", beard=k.pop("beard", None), wide=1.05, **k)

def nanny(x, y, s=1.0, flip=1, **k):
    k.setdefault("dress", "#5a4a58")
    return woman(x, y, s, flip, hair="#d8d0c4", style="scarf", wide=1.1, **k)

def stars(seed, n, y1, x0=0, x1=W):
    r = R(seed); b = ""
    for _ in range(n):
        b += circ(r.uniform(x0, x1), r.uniform(0, y1), r.uniform(.8, 2.8), "#f6f2e0", op(f"{r.uniform(.35, 1):.2f}"))
    return b

def cloud(x, y, s, col="#fbf6ea", o=.92):
    return g(ell(0, 0, 150, 30, col) + ell(-50, -24, 70, 34, col) + ell(40, -32, 80, 40, col) + ell(100, -10, 60, 26, col), x, y, s, 1, op(o))

def tiny_crowd(seed, x0, x1, y0, y1, n, sc=(.26, .36)):
    r = R(seed); b = ""
    pts = sorted(((r.uniform(x0, x1), r.uniform(y0, y1)) for _ in range(n)), key=lambda p: p[1])
    for px, py in pts:
        s = sc[0] + (sc[1] - sc[0]) * (py - y0) / max(1, y1 - y0)
        col = r.choice(["#6a5a4a", "#3a4a5a", "#8a4a40", "#4a5a46", "#7a7466", "#2e2c36"])
        if r.random() < .3:
            b += woman(px, py, s, r.choice((1, -1)), dress=r.choice(["#b88a7a", "#6a7aa0", "#d8d0c0", "#8a5a6a"]), hair=r.choice(["#3a2a24", "#a07850"]), style="scarf")
        else:
            b += man(px, py, s, r.choice((1, -1)), coat=col, hair=r.choice(["#3a2a20", "#6a5a4a", "#16101a"]), style="short", moust="#3a2a20" if r.random() < .5 else None)
    return b


# ---------------------------------------------------------------- 1. the book nobody reviewed
def study():
    b = rect(0, 0, W, 640, "#5f7466") + "".join(rect(x, 0, 14, 640, "#4f6458", 0, op(.5)) for x in range(30, W, 96))
    b += rect(0, 570, W, 70, "#00000030")
    b += vgrad(0, 640, W, 260, "#6a4a30", "#2a1a12") + "".join(line(800 + (x - 800) * .55, 640, x, H, "#000", 3, op(.25)) for x in range(-600, 2300, 130))
    # hot summer window, full of light
    b += window(980, 110, 420, 400, sky=("#f2e4b0", "#fbf3d0"), rain=False, curtain="#c8b890", seed=8)
    b += glow(1190, 320, 520, "#fff0b0", .35)
    # bookshelf on the left, full of calf bindings
    b += rect(70, 70, 560, 540, "#3a2418", 6)
    r = R(7)
    for row in range(4):
        yy = 90 + row * 130; x = 90
        b += rect(80, yy + 112, 540, 12, "#2a1810")
        while x < 590:
            w_ = r.uniform(18, 34); h_ = r.uniform(78, 108)
            b += rect(x, yy + 112 - h_, w_, h_, r.choice(["#7a4a2c", "#4a5a6a", "#8a2e2a", "#a08040", "#3a4a3a", "#5a3a50"]), 2)
            b += rect(x + 3, yy + 112 - h_ + 10, w_ - 6, 4, GOLD, 0, op(.7))
            x += w_ + 2
    # the stacks of the unsold book tied with string, on the floor
    for sx, n in ((90, 5), (190, 4), (290, 6)):
        for i in range(n):
            b += rect(sx, 805 - i * 26, 86, 24, "#8a6a40" if i % 2 else "#9a7a4c", 2, 'stroke="#3a2418" stroke-width="2"') + rect(sx + 6, 810 - i * 26, 74, 4, "#e8dcc0", 0, op(.7))
        b += line(sx + 43, 805 - n * 26, sx + 43, 805, "#d8c8a0", 3)
    b += ell(330, 830, 330, 22, "#00000040")
    # the desk, one book open, an inkwell, a pile of unopened letters
    b += rect(560, 640, 640, 26, "#4a2e1c", 4) + rect(580, 666, 26, 180, "#3a2418") + rect(1150, 666, 26, 180, "#3a2418")
    b += path("M780 632 L880 614 L984 632 L880 640 Z", "#f4efe2") + line(880, 616, 880, 640, "#b8a888", 2)
    b += rect(1040, 612, 24, 28, "#2a2a32", 3) + line(1052, 612, 1090, 560, "#e8e2d4", 4)
    for i in range(4):
        b += path(f"M{1090+i*6} {634-i*6} l76 -6 l6 -26 l-76 6 Z", "#efe6d0", "#b8a888", 2)
    # Sergey Ivanovich sits with his cheek on his hand, looking out of the window
    b += rect(838, 640, 10, 6, "#00000000")
    b += koznyshev(700, 760, 1.0, 1, sit=True, seat="#4a2e1c", arm=[(40, 66), (74, 20)], arm2=[(30, 60), (94, 70)], tilt=-4)
    b += ell(780, 776, 150, 20, "#00000035")
    return b


# ---------------------------------------------------------------- 2. the station: volunteers
def station():
    b = vgrad(0, 0, W, 520, "#a8b8c8", "#e8e0c8", "#f6e8c0")
    # iron canopy
    b += rect(0, 0, W, 90, "#4a4a56") + "".join(path(f"M{x} 90 L{x+130} 0 L{x+260} 90", "none", "#3a3a46", 9) for x in range(-130, W, 260))
    b += "".join(line(x, 90, x, 360, "#3a3a46", 14) for x in (150, 560, 970, 1380)) + rect(0, 86, W, 14, "#3a3a46")
    b += rect(0, 360, W, 20, "#6a6a72", 0, op(.5))
    # the station building behind, with arched windows
    b += rect(0, 300, W, 200, "#c9b890") + "".join(path(f"M{x} 460 L{x} 380 Q{x+30} 340 {x+60} 380 L{x+60} 460 Z", "#4a4a5a") for x in range(60, W, 150))
    b += rect(0, 490, W, 12, "#8a7a60")
    # platform
    b += rect(0, 500, W, 400, "#8a8478") + "".join(line(x, 500, x - (800 - x) * .25, H, "#6a665c", 3, op(.5)) for x in range(-200, 1900, 120))
    b += rect(0, 500, W, 10, "#a8a090")
    # train on the right: dark green carriages, open windows with heads and caps
    b += rect(840, 280, 800, 230, "#2f5a44") + rect(840, 270, 800, 14, "#1c3a2a") + rect(840, 500, 800, 20, "#1c2a24")
    for i in range(7):
        xx = 870 + i * 112
        b += rect(xx, 330, 76, 96, "#2a3040") + rect(xx - 6, 324, 88, 8, "#1c3a2a")
    for xx in (1204, 1428):
        b += rect(xx - 10, 270, 8, 240, "#1c3a2a")
    r = R(2)
    for i in (0, 1, 3, 4, 6):
        xx = 870 + i * 112
        b += circ(xx + 38, 388, 22, SKIN, "") + path(f"M{xx+16} 378 q22 -34 44 0 z", r.choice(["#5a4a3a", "#2a2a32", "#6a5a46"])) + rect(xx + 20, 404, 36, 30, r.choice(["#6a6a5a", "#3a4a5a", "#7a4a3a"]))
    b += path(f"M{870+112*1+60} 400 l40 -18", "none", SKIN, 10) + circ(870 + 112 * 1 + 104, 380, 8, SKIN)
    b += "".join(circ(x, 520, 34, "#17121a") + circ(x, 520, 12, "#7a7a82") for x in (920, 1000, 1360, 1440))
    # waving flags and a banner (colour only, no letters)
    for fx, fy, cols in ((300, 330, ("#c8403a", "#f4efe2", "#2a4a8a")), (470, 350, ("#2a4a8a", "#c8403a", "#f4efe2")), (700, 340, ("#c8403a", "#f4efe2", "#2a4a8a"))):
        b += line(fx, fy, fx + 6, fy + 270, "#4a3020", 6)
        for k, c in enumerate(cols):
            b += path(f"M{fx+6} {fy+k*22} q40 -10 80 6 L{fx+84} {fy+k*22+22} q-40 -14 -78 -6 Z", c)
    # the crowd: back rows small, the volunteers in front
    b += tiny_crowd(41, 60, 800, 560, 640, 18, (.22, .27)) + tiny_crowd(42, 40, 840, 650, 740, 14, (.3, .36))
    # ladies with the collecting boxes (white-and-red tins)
    b += woman(180, 800, .56, 1, dress="#6a7aa0", hair="#3a2a24", style="bun", arm=[(26, 54), (42, 74)]) + rect(212, 668, 22, 30, "#c8403a", 3, 'stroke="#f4efe2" stroke-width="3"')
    b += woman(330, 830, .6, 1, dress="#b88a7a", hair="#a07850", style="bun", arm=[(26, 54), (42, 74)]) + rect(374, 700, 22, 30, "#c8403a", 3, 'stroke="#f4efe2" stroke-width="3"')
    # volunteers: a tall pale young man with a hollow chest, a soldierly one, a merchant's son with a bundle
    b += peasant(560, 840, .66, 1, shirt="#8a8a7a", arm=[(22, 66), (50, 40)], hair="#8a6a4a") + path("M545 650 q10 -30 40 -26", "none", "#17121a", 0)
    b += man(690, 850, .68, -1, coat="#5a5a48", trousers="#3a3a30", hair="#3a2a20", style="short", moust="#3a2a20", wide=1.1, arm=[(26, 56), (60, 30)])
    b += man(450, 870, .7, 1, coat="#6a3a38", trousers="#2a2a32", hair="#2a2020", style="short", arm=[(22, 66), (58, 46)])
    # Oblonsky, ruddy with whiskers, waving a hat; the Princess in a pale hat
    b += man(890, 870, .72, -1, coat="#6a7a5a", trousers="#3a3a40", hair="#4a3020", style="short", beard=("#4a3020", 22), moust="#4a3020", wide=1.15, arm=[(30, 40), (60, -20)], arm2=[(-6, 62), (4, 112)])
    b += woman(1000, 880, .74, -1, dress="#8a5a6a", hair="#e8e0d0", style="bun", arm=[(18, 64), (30, 100)])
    b += ell(1000, 884, 40, 8, "#00000030") + ell(890, 874, 40, 8, "#00000030")
    b += koznyshev(1150, 880, .78, -1, coat="#4a4a52", arm=[(16, 64), (24, 106)])
    b += ell(1150, 884, 44, 8, "#00000030")
    return b


# ---------------------------------------------------------------- 3. Vronsky on the platform at evening
def vronsky_platform():
    b = vgrad(0, 0, W, 560, "#e8a860", "#f0c880", "#f6dca8")
    b += glow(1280, 440, 420, "#fff0c0", .55) + circ(1280, 470, 70, "#fff4d0", op(.9))
    b += hill(470, "#a67a58", 6, 14) + hill(500, "#7a6048", 8, 12)
    b += cloud(300, 150, 1.0, "#f8d0a0", .8) + cloud(900, 90, .8, "#f4c090", .7)
    # signal semaphore and telegraph poles
    b += rect(1010, 250, 12, 280, "#2a2a32") + path("M1022 262 L1090 244 L1090 270 L1022 280 Z", "#c8403a") + circ(1016, 250, 8, "#c8603c")
    b += "".join(line(x, 330, x, 520, "#2a1a14", 8) + line(x - 34, 350, x + 34, 350, "#2a1a14", 5) for x in (160, 520))
    b += path("M160 350 Q340 380 520 350", "none", "#2a1a14", 2) + path("M126 350 Q320 392 486 350", "none", "#2a1a14", 2)
    # the platform with planks, far shed
    b += rect(0, 520, W, 380, "#7a6a58") + "".join(line(x, 520, x - (800 - x) * .5, H, "#4a3a2c", 3, op(.5)) for x in range(-500, 2100, 130))
    b += rect(0, 520, W, 10, "#a89478") + rect(0, 760, W, 8, "#4a3a2c", 0, op(.5))
    # rails at the front, in perspective, the tender coming slowly (a dark mass on the right, wheels)
    b += rect(0, 810, W, 90, "#3a3028") + "".join(rect(x, 822, 44, 20, "#5a4636") for x in range(-30, W, 120))
    b += rect(0, 838, W, 8, "#8a8a92") + rect(0, 870, W, 10, "#8a8a92")
    b += rect(1080, 640, 520, 160, "#17141a") + rect(1080, 620, 520, 24, "#2a2830") + "".join(circ(x, 800, 52, "#17141a") + circ(x, 800, 20, "#5a5a62") for x in (1160, 1290, 1420, 1550))
    # the bales: heaps of sacks on the platform, long raking shadows
    r = R(14)
    for bx, by, sc in ((90, 700, 1.15), (330, 690, 1.0), (560, 680, .85)):
        b += ell(bx + 120, by + 36, 190 * sc, 22 * sc, "#00000050")
        for row in range(3):
            for col in range(4 - row):
                b += rect(bx + col * 78 * sc + row * 38 * sc, by - row * 52 * sc, 74 * sc, 50 * sc, r.choice(["#b89868", "#a88858", "#c8a878"]), 14, 'stroke="#5a4028" stroke-width="3"') + line(bx + col * 78 * sc + row * 38 * sc + 37 * sc, by - row * 52 * sc, bx + col * 78 * sc + row * 38 * sc + 37 * sc, by - row * 52 * sc + 50 * sc, "#6a4a2a", 2)
    # Koznyshev small, far right, near the train, hat in hand
    b += ell(850, 724, 60, 10, "#00000040")
    b += koznyshev(850, 724, .5, -1, coat="#4a4a52", arm=[(16, 64), (24, 106)])
    # Vronsky, nearest, striding, with a tooth-ache hand to his face; long shadow
    b += ell(820, 794, 230, 20, "#00000055")
    b += vronsky(640, 790, 1.0, 1)
    return b


# ---------------------------------------------------------------- 4. the working time: Levin with the peasants
def harvest():
    b = vgrad(0, 0, W, 460, "#7ab0d8", "#b8d6e4", "#f2e6c4")
    b += cloud(260, 120, 1.0) + cloud(1020, 170, .8) + cloud(1400, 90, .6)
    b += hill(430, "#8a9a68", 3, 24) + hill(470, "#a0a45c", 5, 20)
    # the village on the far hill: a small white church
    b += rect(1100, 360, 40, 78, "#f2ecdc") + path("M1094 362 L1120 318 L1146 362 Z", "#4a7a5a") + circ(1120, 312, 8, GOLD) + line(1120, 304, 1120, 290, GOLD, 3)
    b += house(900, 440, .28, "#d9cdb0", "#7a5a40") + house(1260, 450, .24, "#cfc0a0", "#7a5a40")
    # rye and oats: stripes of gold, stubble and sheaves
    b += rect(0, 470, W, 430, "#d8b860")
    r = R(5)
    for row in range(10):
        yy = 480 + row * row * 3.2 + row * 14
        b += rect(0, yy, W, 8 + row, r.choice(["#c8a448", "#e2c870", "#b89638"]), 0, op(.65))
    b += rect(0, 700, W, 200, "#bba050", 0, op(.55))
    b += tufts(8, 640, 880, 70, "#8a7430")
    # shocks of sheaves in rows
    def shock(x, y, s):
        out = ell(x, y, 40 * s, 8 * s, "#00000040")
        for dx in (-22, -8, 6, 20):
            out += path(f"M{x+dx*s} {y} L{x+dx*s*.4:.0f} {y-70*s:.0f} L{x+dx*s*.4+12*s:.0f} {y-70*s:.0f} L{x+dx*s+16*s:.0f} {y} Z", r.choice(["#d9b658", "#c8a448", "#e6c668"]), "#8a6a2a", 2)
        out += line(x - 26 * s, y - 28 * s, x + 28 * s, y - 28 * s, "#7a5a28", 4)
        return out
    for i in range(7):
        b += shock(130 + i * 210, 560 + (i % 2) * 14, .6)
    for i in range(5):
        b += shock(260 + i * 300, 650, .9)
    # the loaded cart with sheaves and a horse, left
    b += ell(440, 830, 240, 20, "#00000040")
    b += horse(300, 818, .9, 1, "#7a4a2c")
    b += rect(400, 600, 360, 180, "#7a5a34", 4) + path("M390 612 C400 540 520 480 620 470 C700 480 780 530 780 612 Z", "#d6b050") + "".join(line(400 + i * 40, 608, 410 + i * 40 + 20, 520 - (i % 3) * 20, "#b8923c", 5) for i in range(9))
    b += circ(470, 790, 62, "#2a1a10") + circ(470, 790, 26, "#7a5a34") + circ(700, 790, 62, "#2a1a10") + circ(700, 790, 26, "#7a5a34")
    # people: one on top with a fork, two raking, women binding, Levin in a rough coat with a sheaf
    b += peasant(590, 560, .5, 1, shirt="#c8483a", arm=[(30, 20), (60, -40)], arm2=[(10, 30), (30, -30)])
    b += peasant(960, 780, .72, -1, shirt="#e8e0cc", arm=[(30, 40), (70, 10)], arm2=[(10, 60), (40, 60)], beard=("#7a6a5a", 40), hair="#d8d0c0")
    b += line(938, 700, 880, 540, "#6a4a2a", 7)
    b += peasant(1130, 740, .62, -1, shirt="#4a6a9a", arm=[(26, 60), (56, 90)], arm2=[(8, 60), (30, 100)])
    b += woman(1330, 720, .62, -1, dress="#c8584a", hair="#e8d8c8", style="scarf", arm=[(20, 70), (40, 100)])
    b += woman(1470, 770, .7, -1, dress="#6a8aa8", hair="#e8d8c8", style="scarf", arm=[(24, 60), (36, 96)], arm2=[(-10, 70), (10, 110)])
    b += levin(1180, 880, .86, -1, coat="#e6e0cc", trousers="#4a4a42", arm=[(30, 30), (60, 60)], arm2=[(8, 60), (30, 100)])
    b += ell(1180, 884, 56, 9, "#00000040") + ell(1330, 722, 40, 7, "#00000030") + ell(1470, 772, 44, 7, "#00000030")
    return b


# ---------------------------------------------------------------- 5. the storm: Kitty and the nurse under the linden
def storm():
    b = vgrad(0, 0, W, 560, "#1c2236", "#3a4258", "#6a7084")
    b += "".join(ell(x, y, rx, ry, c, op(o)) for x, y, rx, ry, c, o in (
        (260, 120, 420, 90, "#141a2a", .9), (800, 60, 520, 100, "#10162a", .95), (1300, 140, 420, 100, "#161c2e", .9), (520, 260, 380, 70, "#2a3248", .8),
        (1100, 280, 440, 70, "#2a3248", .8), (140, 360, 320, 60, "#3a4258", .7), (1480, 380, 280, 60, "#3a4258", .7)))
    # a pale rift on the far horizon, light under the cloud
    b += ell(800, 470, 700, 60, "#c8c0a8", op(.5)) + ell(800, 480, 500, 30, "#e8dcb8", op(.5))
    b += hill(470, "#3a4a3e", 4, 18) + hill(520, "#2e3e34", 6, 16)
    # the lightning, far left, and the oak that has fallen in the wood
    b += path("M300 100 L270 220 L318 226 L262 360 L350 240 L304 234 L340 110 Z", "#fff6c8", "#ffffff", 2) + glow(300, 240, 260, "#e8f0ff", .35)
    b += path("M180 520 L420 500 L520 520 L420 540 Z", "#1a2018") + "".join(line(300 + i * 36, 510, 280 + i * 50, 450 - i * 4, "#1a2018", 8) for i in range(4))
    # the grass is bent flat by the wind, the ground dark and wet
    b += rect(0, 560, W, 340, "#2e3e30") + vgrad(0, 560, W, 340, "#32463a", "#1c2a22")
    r = R(9)
    b += "".join(path(f"M{x:.0f} {y:.0f} q18 -22 44 -26", "none", r.choice(["#4a5e46", "#3a5040", "#5a6e50"]), 3) for x, y in ((r.uniform(0, W), r.uniform(580, 890)) for _ in range(160)))
    b += ell(1100, 810, 380, 30, "#8aa0b4", op(.45)) + ell(300, 860, 250, 22, "#8aa0b4", op(.4))
    # the old linden: heavy trunk on the left, thick crown spreading over the pair
    b += path("M360 900 C380 700 340 560 380 400 L470 400 C500 560 480 720 510 900 Z", "#241a12")
    b += path("M410 460 C300 400 200 380 100 300", "none", "#241a12", 26) + path("M440 440 C560 380 700 360 820 320", "none", "#241a12", 24)
    r = R(21)
    for _ in range(64):
        b += ell(r.uniform(60, 880), r.uniform(120, 400), r.uniform(60, 120), r.uniform(36, 70), r.choice(["#2c3e2a", "#34482e", "#243424", "#3a4e32"]), op(.95))
    # Kitty bent over the child, wet through; the nurse with a shawl; a bundle held out of the rain
    b += kitty(660, 880, 1.15, 1, dress="#c8a0b0", arm=[(30, 80), (70, 120)], arm2=[(20, 80), (60, 130)], tilt=8)
    b += nanny(820, 880, 1.1, -1, arm=[(30, 80), (60, 120)], arm2=[(20, 70), (40, 126)])
    b += ell(740, 884, 150, 14, "#00000050")
    b += path("M705 666 q36 -16 72 0 q-6 40 -36 46 q-32 -6 -36 -46 Z", "#f4efe2", "#b8b0a0", 2) + circ(748, 660, 14, SKIN)
    # Levin running up, small, plaids over his arm, wet, from the right
    b += levin(1250, 700, .46, -1, coat="#6a5a46", arm=[(34, 40), (64, 20)], arm2=[(24, 60), (50, 90)], tilt=-6) + ell(1250, 704, 34, 6, "#00000050")
    b += path("M1210 520 q14 -6 28 6 l-6 24 q-14 -4 -24 -2 Z", "#c8a850")
    # the rain: dense slanting lines
    b += rain(33, 340, .5, "#cfdcec") + rain(34, 120, .8, "#e8f0f8")
    b += mist_rain()
    return b

def mist_rain():
    return ell(800, 700, 800, 60, "#9aaabc", op(.2)) + ell(1200, 560, 500, 40, "#9aaabc", op(.2))


# ---------------------------------------------------------------- 6. the night sky
def night_sky():
    b = vgrad(0, 0, W, 760, "#070b1e", "#12204a", "#2a3a68")
    b += stars(3, 260, 560)
    # the milky way, a pale slanting band
    r = R(12)
    b += path("M-100 640 C300 420 800 300 1700 80 L1700 220 C900 400 400 560 -100 760 Z", "#8a9ad0", None, 0, op(.16))
    b += "".join(circ(r.uniform(100, 1500), 0, 0, "#fff") for _ in range(0))
    for _ in range(300):
        t = r.random(); x = -100 + t * 1800; yy = 700 - t * 600 + r.uniform(-90, 90)
        b += circ(x, yy, r.uniform(.6, 1.8), "#e6ecff", op(f"{r.uniform(.2, .8):.2f}"))
    # a few big stars with glow
    for x, y in ((1180, 120), (340, 190), (840, 300), (1440, 330)):
        b += glow(x, y, 46, "#dfe8ff", .6) + circ(x, y, 3.4, "#ffffff")
    # a low bank of storm clouds in the north-east, lit from within by far lightning
    b += ell(1300, 680, 520, 60, "#1a2038", op(.95)) + ell(1500, 640, 300, 70, "#1e2640") + ell(1180, 650, 300, 40, "#10142a") + glow(1380, 650, 220, "#c8d0ff", .22)
    # the dark country: hills, trees, the manor roof with one lit window, an old hedge and a bench
    b += hill(740, "#0e1424", 5, 16) + hill(780, "#0a0e1c", 2, 14)
    b += house(330, 780, .9, "#1e2234", "#10131f", lit=False)
    b += rect(250, 700, 24, 30, "#ffc873") + glow(262, 712, 120, "#ffc873", .5) + rect(380, 700, 24, 30, "#ffc873", 0, op(.8))
    b += rect(0, 780, W, 120, "#080b16") + tufts(5, 800, 880, 60, "#141a2a")
    b += tree(1180, 800, 360, "#080b16", ("#0c1220", "#0e1626", "#0a0e1c"), 4) + tree(1420, 800, 300, "#080b16", ("#0c1220", "#0e1626", "#0a0e1c"), 7)
    b += rect(740, 786, 180, 12, "#0a0e1c") + rect(750, 798, 10, 40, "#0a0e1c") + rect(900, 798, 10, 40, "#0a0e1c") + rect(730, 740, 10, 56, "#0a0e1c") + rect(730, 740, 190, 8, "#0a0e1c")
    # Levin, a dark figure with his head thrown back, by the bench
    b += levin(980, 820, .74, -1, coat="#11172a", trousers="#0a0e1c", arm=[(10, 50), (20, 92)], arm2=[(-8, 60), (0, 108)], tilt=-14, shirt="#2a3050")
    b += ell(980, 826, 50, 7, "#00000060")
    return b


ITEMS = [
 dict(name="p8_unsold_book", fn=study, part="8.I", para=1, alt="A hot summer study: Sergey Ivanovich sits with his cheek on his hand at the desk, stacks of his unsold book tied with string on the floor beside the shelves.",
      fig=None, art_part=True),
 dict(name="p8_volunteers_station", fn=station, part="8.II", para=1, alt="A crowded Moscow station under an iron canopy: flags, ladies with collecting tins, young volunteers at the carriage windows, Oblonsky waving his hat.",
      fig={"caption": "Volunteers at the station", "caption_ru": "Добровольцы на вокзале"}, art_part=False),
 dict(name="p8_vronsky_platform", fn=vronsky_platform, part="8.V", para=1, alt="At sunset a man in a long coat and black hat paces a platform among heaps of sacks, long shadows on the planks; a tender rolls in on the rails.",
      fig={"caption": "Vronsky on the platform", "caption_ru": "Вронский на платформе"}, art_part=False),
 dict(name="p8_harvest", fn=harvest, part="8.XI", para=2, alt="The busy harvest: sheaves in rows on a golden field, a loaded cart with a horse, peasants with forks and rakes, and Levin in a pale shirt among them.",
      fig={"caption": "The working time", "caption_ru": "Рабочая пора"}, art_part=False),
 dict(name="p8_storm_linden", fn=storm, part="8.XVII", para=15, alt="A thunderstorm: under an old linden a young mother and the nurse shelter the baby from the rain while a bearded man runs toward them across the wet meadow.",
      fig={"caption": "The storm under the linden", "caption_ru": "Гроза под липой"}, art_part=False),
 dict(name="p8_night_sky", fn=night_sky, part="8.XIX", para=3, alt="A deep starry summer night over a country house with one lit window; a lone man with his head thrown back looks up beside a garden bench.",
      fig={"caption": "The stars", "caption_ru": "Звёздное небо"}, art_part=False),
]

if __name__ == "__main__":
    os.makedirs("art", exist_ok=True)
    meta = []
    for it in ITEMS:
        artlib._ids[0] = 0
        open(f"art/{it['name']}.svg", "w").write(svg(it['fn']()))
        meta.append({"name": it["name"], "part": it["part"], "para": it["para"], "alt": it["alt"], "fig": it["fig"], "art_part": it["art_part"]})
    json.dump(meta, open("art_meta_p8.json", "w"), ensure_ascii=False, indent=1)
    print(len(ITEMS), "pictures")

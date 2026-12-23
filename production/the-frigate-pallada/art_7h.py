#!/usr/bin/env python3
"""The Frigate Pallada, block 7 (III.44-58: the calm, the golden clouds, the moon and the fire in the sea; IV.5-17: Simon's Bay, the tide pool, the mountain tulip):
the illustrations WITHOUT people (the Haiku module). Every function returns the SVG body string, 1600x900."""
import math
from fp_common import *


# ---------------------------------------------------------------- common helpers
def _b7_star(x, y, r, col="#fff8e0"):
    return (glow(x, y, r * 6, col, .55) + line(x - r * 3.4, y, x + r * 3.4, y, col, 1.4, op(.55))
            + line(x, y - r * 3.4, x, y + r * 3.4, col, 1.4, op(.55)) + circ(x, y, r, col))


def _b7_moon(x, y, r):
    return glow(x, y, r * 4, "#e8f0ff", .45) + circ(x, y, r, "#ffffff") + circ(x - r * .3, y - r * .2, r * .3, "#eef2fa", op(.6))


# ---------------------------------------------------------------- III.44: the calm under the hanging sails
def b7_calm_under_hanging_sails():
    b = vgrad(0, 0, W, 470, "#5fa6d8", "#b8dcef", "#f8f4e6")
    b += ell(800, 470, 1000, 46, "#fffaf0", op(.55))  # heat haze at the horizon
    # left: a heap of grey-violet rain cloud and its rain curtains falling straight into the sea
    for cx, cy, rx, col in ((140, 430, 120, "#5c5874"), (260, 400, 110, "#6e6a86"), (380, 410, 120, "#7f7a96"),
                            (500, 440, 90, "#5c5874"), (60, 452, 80, "#6e6a86"), (300, 360, 90, "#7f7a96")):
        b += ell(cx, cy, rx, rx * .42, col)
    r = R(12)
    for k in range(10):
        x0 = 40 + k * 56
        for j in range(4):
            x = x0 + j * 7
            b += line(x, 440 + r.uniform(-10, 10), x + 6, 500, "#9aa0b4", 2, op(f"{r.uniform(.35, .6):.2f}"))
    # right: a shaft of strong sunlight and the gold water it lights
    b += path("M1120 0 L1420 0 L1300 470 L1040 470 Z", "#fff8d8", e=op(.3))
    # the sea: a glassy turquoise plane with only a long, slow, low swell (no whitecaps)
    b += vgrad(0, 470, W, 430, "#7fc8c0", "#3f94a8", "#2a6a8e")
    r2 = R(13)
    for _ in range(140):
        y = 478 + r2.random() ** 1.4 * 420
        spread = 30 + (y - 470) * .4
        x = 1180 + r2.gauss(0, spread * .5)
        b += ell(x, y, 4 + (y - 470) * .02 + r2.uniform(0, 6), 1.6 + (y - 470) * .004, "#ffd45a", op(f"{r2.uniform(.4, .9):.2f}"))
    r3 = R(14)
    for i in range(12):
        yy = 486 + i * i * 2.2 + i * 8
        x0 = r3.uniform(-300, W)
        ln = 420 + i * 40
        b += path(f"M{x0:.0f} {yy:.0f} Q{x0 + ln / 2:.0f} {yy - 6 - i * .4:.0f} {x0 + ln:.0f} {yy:.0f}", "none", "#c8ece6", 2.5,
                  op(f"{.2 + r3.uniform(0, .12):.2f}"))
    # the frigate's reflection, faint and broken into wobbling bands; the frigate itself, motionless
    b += f'<g transform="translate(800 560) scale(1 -0.5)" opacity=".2">{frigate(0, 0, 1.0, 1, sails=True)}</g>'
    for yy in range(566, 760, 9):
        b += line(640, yy, 960, yy, "#3f94a8", 3 + (yy - 566) * .01, op(f"{.35 + (yy % 18) / 60:.2f}"))
    b += ell(800, 568, 360, 9, "#1a4a5a", op(.3))
    b += frigate(800, 560, 1.0, 1, sails=True)
    return b


# ---------------------------------------------------------------- III.53: the clouds like golden castles
def _b7_cumulus(x, y, w, h, seed, body="#e8849a", shade="#7a4a6a", lit="#f6b898", gold="#ffd27a"):
    """A cumulus bank of puffs standing on the flat base y, width w, height h."""
    r = R(seed)
    puffs = []
    n = 14
    for i in range(n):
        t = i / (n - 1)
        cx = x + t * w + r.uniform(-w * .03, w * .03)
        bump = max(.25, 1 - abs(t - .5) * 1.6)
        cy = y - h * bump * r.uniform(.7, 1.0)
        puffs.append((cx, cy, w / 9 * r.uniform(.85, 1.15)))
    b = "".join(ell(cx, cy + rx * .2, rx, rx * .8, shade) for cx, cy, rx in puffs)
    b += "".join(ell(cx, cy, rx * .9, rx * .7, body) for cx, cy, rx in puffs)
    b += "".join(ell(cx - rx * .25, cy - rx * .3, rx * .55, rx * .4, lit, op(.9)) for cx, cy, rx in puffs)
    b += "".join(ell(cx - rx * .3, cy - rx * .45, rx * .25, rx * .18, gold, op(.7)) for cx, cy, rx in puffs[: n // 2])
    b += rect(x + w * .05, y - 16, w * .9, 18, shade, 6)
    return b


def _b7_fortress(x, y, s=1.0):
    """A collapsing cloud fortress: a curtain wall, two bastions with pointed roofs, a tall tower with a door."""
    body, edge, sh = "#f0a890", "#b86a86", "#8a5a80"
    b = rect(-210, -70, 420, 70, body) + rect(-210, -70, 420, 10, edge)
    for k in range(4):
        b += rect(-210 + k * 105, -90, 22, 20, body)
    for bx in (-230, 170):
        b += rect(bx, -150, 60, 150, body) + path(f"M{bx - 6} -150 L{bx + 24} -198 L{bx + 66} -150 Z", edge)
    b += rect(-40, -250, 80, 180, body) + path("M-50 -250 L0 -312 L50 -250 Z", edge) + rect(-16, -200, 32, 40, sh, 14)
    b += path("M-210 -70 L-170 -96 L-150 -70 Z", "none") + rect(-100, -40, 16, 26, sh) + rect(90, -40, 16, 26, sh)
    return g(b, x, y, s)


def _b7_domed_island(x, y, s=1.0):
    """An island with domes and forest, lying on the cloud like a rock of cloud-stuff."""
    b = path("M-200 0 Q-180 -40 -120 -36 Q-60 -60 0 -40 Q60 -64 130 -34 Q190 -40 210 0 Z", "#e8a098")
    for dx, dy, r in ((-120, -60, 26), (-30, -78, 34), (70, -66, 28)):
        b += path(f"M{dx - r} {dy} A{r} {r} 0 0 1 {dx + r} {dy} Z", "#f4c878") + line(dx, dy - r, dx, dy - r - 14, "#b86a86", 3)
    for dx in (-160, -80, 20, 110, 170):
        b += ell(dx, -26, 18, 11, "#2e6a5a", op(.8))
    return g(b, x, y, s)


def _b7_flying_ship(x, y, s=1.0):
    """A sailing ship hanging in the air."""
    b = path("M-70 0 L70 0 L52 18 L-50 18 Z", "#c8a0a8") + line(60, 0, 98, -6, "#c8a0a8", 4)
    b += line(-20, 0, -20, -120, "#a07a88", 4) + line(30, 0, 30, -100, "#a07a88", 4)
    b += path("M-20 -118 Q-60 -60 -20 -10 Z", "#f6d8c8", e=op(.9)) + path("M30 -100 Q70 -50 30 -10 Z", "#f6d8c8", e=op(.9))
    return g(b, x, y, s)


def _b7_camel_head(x, y, s=1.0):
    """A camel's head in cloud (the neck, the ears, the long snout)."""
    b = path("M-6 -10 Q-30 -70 -62 -96 L-76 -80 Q-44 -50 -34 0 Z", "#e8a090")
    b += ell(-74, -100, 26, 16, "#eeaa98") + ell(-100, -86, 16, 9, "#eeaa98")
    b += path("M-62 -112 L-68 -134 L-52 -118 Z", "#e8a090") + path("M-86 -110 L-90 -128 L-78 -112 Z", "#e8a090")
    return g(b, x, y, s)


def _b7_soldiers(x, y, n, col="#5a3a5a"):
    """A line of tiny soldiers marching along a cloud bank, standing on the feet line y."""
    b = ""
    for k in range(n):
        sx = x + k * 18
        dy = 2 if k % 2 else 0
        b += rect(sx, y - 30 + dy, 8, 26, col) + circ(sx + 4, y - 36 + dy, 4.5, col) + line(sx + 9, y - 30 + dy, sx + 9, y - 52 + dy, col, 2)
    return b


def b7_clouds_like_golden_castles():
    b = vgrad(0, 0, W, 600, "#3a2c5e", "#6a3a6e", "#b8385a", "#f47a4a", "#ffc060")
    # the higher sky: a band of dark-green jasper tones
    b += rect(0, 90, W, 52, "#2e5e4e", 0, op(.45))
    r = R(21)
    b += "".join(ell(r.uniform(0, W), r.uniform(96, 140), r.uniform(30, 90), r.uniform(8, 18), r.choice(["#3c7a5e", "#1e4a3c", "#4f8a6a"]), op(.5)) for _ in range(12))
    # the sun, low over the sea (its lower half hidden by the sea)
    b += glow(1110, 600, 300, "#ffd070", .7) + circ(1110, 600, 70, "#fff0b0")
    # the enormous clouds shaped like a city in the sky
    b += _b7_cumulus(120, 470, 560, 220, 2)
    b += _b7_fortress(380, 330, 1.0)
    b += _b7_cumulus(860, 330, 360, 150, 5)
    b += _b7_domed_island(1020, 240, 0.9)
    b += _b7_flying_ship(700, 190, 1.0)
    b += _b7_cumulus(1270, 330, 230, 120, 7)
    b += _b7_camel_head(1380, 230, 1.1)
    b += _b7_cumulus(300, 598, 700, 70, 9)
    b += _b7_soldiers(380, 530, 26)
    # the sea: molten copper and dark amber, long lazy swells, a golden road of glitter under the sun
    b += vgrad(0, 600, W, 300, "#a85a26", "#7a3c18", "#4a220e")
    r2 = R(23)
    for i in range(10):
        yy = 640 + i * 26 + r2.uniform(-4, 4)
        x0 = r2.uniform(-300, W)
        ln = 380 + i * 50
        b += path(f"M{x0:.0f} {yy:.0f} Q{x0 + ln / 2:.0f} {yy - 10:.0f} {x0 + ln:.0f} {yy:.0f}", "none", "#5a2a12", 3, op(".45"))
    for _ in range(170):
        y = 606 + r2.random() ** 1.3 * 290
        spread = 12 + (y - 600) * .35
        x = 1110 + r2.gauss(0, spread * .5)
        b += ell(x, y, 3 + (y - 600) * .02 + r2.uniform(0, 4), 1.4 + (y - 600) * .006, "#ffe08a", op(f"{r2.uniform(.4, .9):.2f}"))
    return b


# ---------------------------------------------------------------- III.58: the moon and the fire in the sea
def b7_moon_and_fire_in_the_sea():
    b = vgrad(0, 0, W, 540, "#05081e", "#0b1a40", "#1c3266")
    r = R(58)
    # the stars: fewer and shy around the moon
    for _ in range(110):
        x, y = r.uniform(0, W), r.uniform(0, 470)
        if math.hypot(x - 1260, y - 170) < 230:
            continue
        b += circ(x, y, r.uniform(.8, 2.2), "#f4efe0", op(f"{r.uniform(.4, .9):.2f}"))
    # the Southern Cross (upper left), the two stars of Centaurus, Canopus
    b += _b7_star(470, 96, 6, "#fff8e0") + _b7_star(470, 232, 6, "#fff8e0") + _b7_star(408, 160, 5.5, "#fff8e0") + _b7_star(532, 160, 5.5, "#fff8e0")
    b += _b7_star(640, 60, 6.5, "#f4f8ff") + _b7_star(704, 116, 6.5, "#f4f8ff") + _b7_star(780, 250, 8, "#e8ffb0")
    # the moon, big and clear, high in the upper right
    b += _b7_moon(1260, 170, 100)
    # the sea: dark navy with a glittering silver path from the moon
    b += vgrad(0, 520, W, 380, "#14284f", "#0b1836", "#06101f")
    b += path("M1200 520 L1320 520 L1480 900 L1040 900 Z", "#c8d8f0", e=op(.12))
    for _ in range(170):
        y = 530 + r.random() ** 1.5 * 370
        spread = 20 + (y - 520) * .35
        x = 1260 + r.gauss(0, spread * .4)
        b += ell(x, y, 3 + (y - 520) * .015 + r.uniform(0, 4), 1.4 + (y - 520) * .005, "#e8f0ff", op(f"{r.uniform(.4, .95):.2f}"))
    # the stern rail corner: a black hull, with a rail line and a limp sail edge and ropes in the top-left corner
    b += path("M-20 700 Q420 640 880 720 L1000 760 L1000 920 L-20 920 Z", "#07090f")
    b += path("M-20 700 Q420 640 880 720", "none", "#3a2e24", 6)
    b += path("M-10 -10 L330 -10 C320 60 240 150 40 260 L-10 280 Z", "#d8d0b8", e=op(.85))
    b += path("M60 -10 C120 60 110 140 60 220", "none", "#a89e88", 3, op(.6)) + path("M200 -10 C230 60 200 110 150 160", "none", "#a89e88", 3, op(.5))
    b += line(-10, 120, 180, 30, "#2a2020", 3) + line(-10, 180, 130, 80, "#2a2020", 3)
    # the phosphorescent fire in the wake: streams of green-gold and silver sparks, glowing whirls, molten coals
    b += glow(760, 790, 120, "#8affb0", .45) + glow(900, 820, 140, "#ffc860", .5) + glow(1020, 850, 120, "#8affb0", .4)
    for _ in range(230):
        x, y = r.gauss(840, 120), r.uniform(740, 900)
        col = r.choice(["#8affb0", "#c8ff7a", "#ffd76a", "#dfe8ff", "#ffb84a"])
        b += circ(x, y, r.uniform(1.5, 4.5), col, op(f"{r.uniform(.4, .95):.2f}"))
    for k in range(9):
        x, y = 700 + k * 45 + r.uniform(-10, 10), r.uniform(770, 880)
        b += path(f"M{x:.0f} {y:.0f} q20 -30 40 0 t40 0", "none", "#8affb0" if k % 2 else "#ffd76a", 3, op(".55"))
    return b


# ---------------------------------------------------------------- IV.5: Simon's Bay with the cloud wig
def _b7_house(x, y):
    return rect(x, y - 22, 22, 20, "#f4eee0") + path(f"M{x - 3} {y - 22} L{x + 11} {y - 34} L{x + 25} {y - 22} Z", "#3a3a44")


def _b7_church(x, y):
    return (rect(x - 26, y - 44, 52, 44, "#f4eee0") + rect(x - 7, y - 96, 14, 52, "#f4eee0")
            + path(f"M{x - 10} {y - 96} L{x} {y - 130} L{x + 10} {y - 96} Z", "#3a3a44") + rect(x - 4, y - 24, 8, 24, "#4a3a2c"))


def b7_simons_bay_with_the_cloud_wig():
    b = vgrad(0, 0, W, 560, "#4a5f8c", "#8a9ab8", "#e8b882", "#f4cf96")
    b += glow(1450, 300, 320, "#ffd590", .55)
    # the bare grey-brown mountains: the left range, the highest cliff in the middle, the right mountain
    b += path("M-20 560 L-20 330 L120 250 L260 300 L380 200 L520 280 L600 240 L640 560 Z", "#7a6a5a")
    b += path("M560 560 L700 230 L790 150 L860 170 L930 260 L1000 330 L1080 560 Z", "#5f5248")
    b += path("M1000 560 L1100 330 L1200 240 L1320 200 L1420 240 L1480 320 L1620 400 L1620 560 Z", "#6a5a4a")
    b += "".join(line(x0, y0, x0 + 90, y0 + 6, "#4a4038", 3, op(.4)) for x0, y0 in ((120, 300), (420, 260), (640, 330), (820, 220), (1120, 360), (1360, 280)))
    # the flat cloud like a wig on the right summit, the smoke creeping down the highest cliff
    b += ell(1320, 206, 70, 14, "#f8f4ea") + ell(1290, 204, 40, 11, "#f8f4ea") + ell(1360, 204, 36, 10, "#f8f4ea")
    b += ell(820, 180, 46, 14, "#f4eee4", op(.9)) + ell(800, 222, 38, 12, "#f4eee4", op(.85)) + ell(782, 262, 30, 10, "#f4eee4", op(.8)) + ell(770, 296, 22, 8, "#f4eee4", op(.75))
    # the sea, the little bay, the shore
    b += vgrad(0, 582, W, 318, "#3a6a9a", "#1f4672", "#12305a")
    # about forty small English-style houses at the foot of the mountains
    r = R(44)
    for _ in range(40):
        b += _b7_house(r.uniform(300, 1250), r.uniform(530, 572))
    b += _b7_church(540, 560) + _b7_church(1020, 556)
    # the long low admiralty building with its flagstaff and the sentry box
    b += rect(640, 520, 170, 34, "#f2ead8") + rect(630, 512, 190, 10, "#3a3a44")
    b += "".join(rect(652 + i * 26, 530, 10, 12, "#6a7a8a") for i in range(6))
    b += line(730, 512, 730, 430, "#3a3a44", 3) + rect(731, 432, 30, 18, "#b8323a")
    b += rect(826, 544, 18, 22, "#b8323a") + path("M822 544 L835 532 L848 544 Z", "#3a3a44")
    # the little pier
    b += rect(600, 582, 80, 6, "#6a5040") + "".join(rect(606 + i * 20, 582, 5, 18, "#6a5040") for i in range(4))
    # the English warships at anchor, small
    b += frigate(880, 668, .2, 1, sails=False) + distant_ship(1200, 660, .8)
    # the Noah's Ark rock at the entrance with its jagged 'Roman' rocks and the white surf
    b += ell(150, 664, 160, 10, "#ffffff", op(.7))
    b += path("M30 640 L90 606 L200 598 L262 620 L290 640 L210 652 L60 660 Z", "#5a4a3a") + line(96, 612, 250, 622, "#7a6a58", 3)
    b += ell(360, 672, 60, 8, "#ffffff", op(.7)) + path("M330 660 L346 630 L360 662 Z", "#4a3a30") + path("M370 668 L384 640 L398 670 Z", "#4a3a30")
    # sparse green: dark cedars and oaks
    b += tree(60, 580, 120, seed=3) + tree(1500, 560, 130, seed=4) + tree(1260, 560, 70, seed=6)
    return b


# ---------------------------------------------------------------- IV.14: the tide pool museum
def _b7_urchin(x, y, r, col):
    sp = "".join(line(x + math.cos(a) * r, y + math.sin(a) * r, x + math.cos(a) * r * 1.7, y + math.sin(a) * r * 1.7, col, 3)
                 for a in [k * math.pi / 8 for k in range(16)])
    return sp + circ(x, y, r, col) + circ(x - r * .3, y - r * .3, r * .25, "#ffffff", op(.4))


def _b7_starfish(x, y, r, col):
    pts = []
    for k in range(10):
        a = -math.pi / 2 + k * math.pi / 5
        rr = r if k % 2 == 0 else r * .42
        pts.append(f"{x + math.cos(a) * rr:.1f} {y + math.sin(a) * rr:.1f}")
    return path("M" + " L".join(pts) + " Z", col, "#7a3a1a", 1.5)


def _b7_crab(x, y, col="#c8502a"):
    legs = "".join(line(x + dx, y, x + dx * 1.5, y + 8, col, 3) for dx in (-18, -10, 10, 18))
    return legs + ell(x, y, 16, 10, col) + circ(x - 5, y - 7, 2.5, "#ffffff") + circ(x + 5, y - 7, 2.5, "#ffffff")


def _b7_limpet(x, y, col="#8a8a92"):
    return path(f"M{x - 13} {y + 6} Q{x} {y - 18} {x + 13} {y + 6} Z", col, "#4a4a52", 1.5)


def _b7_shell(x, y, col):
    b = ell(x, y, 13, 9, col)
    b += "".join(line(x, y + 8, x + k * 5, y - 7, "#fff8f0", 1.5, op(.6)) for k in (-2, -1, 0, 1, 2))
    return b


def _b7_weed(x, y, h, col):
    return (path(f"M{x} {y} C{x - 26} {y - h * .35:.0f} {x + 26} {y - h * .65:.0f} {x + 4} {y - h:.0f}", "none", col, 9)
            + path(f"M{x + 6} {y} C{x - 10} {y - h * .4:.0f} {x + 30} {y - h * .7:.0f} {x + 14} {y - h * .85:.0f}", "none", col, 5, op(.8)))


def _b7_boulder(x, y, rx, ry, col):
    return ell(x, y, rx, ry, col) + ell(x - rx * .25, y - ry * .35, rx * .45, ry * .3, "#8a7c70", op(.6))


def b7_tide_pool_museum():
    b = vgrad(0, 0, W, 420, "#4a9ad8", "#a8d8ee", "#f2f0e0")
    # the far mountain and the calm bay with the frigate far away
    b += path("M-20 420 C120 330 260 360 420 300 C560 240 700 330 860 350 C1000 300 1180 330 1300 290 C1420 260 1520 320 1620 340 L1620 430 L-20 430 Z", "#7a8a80")
    b += path("M-20 430 C200 380 400 400 620 372 C840 350 1100 380 1300 360 C1450 350 1540 380 1620 392 L1620 440 L-20 440 Z", "#6a7a6a")
    b += vgrad(0, 410, W, 90, "#3aa8c8", "#2a7ab0")
    b += frigate(1180, 470, .1, 1, sails=True)
    # the rust-coloured sand strip and the dark boulders where the surf crashes in
    b += path("M-20 500 C300 480 700 492 1000 498 C1300 506 1500 486 1620 500 L1620 560 L-20 560 Z", "#b8683a")
    b += _b7_boulder(160, 560, 190, 70, "#4a4038") + _b7_boulder(560, 560, 150, 60, "#3a322c")
    b += _b7_boulder(1060, 580, 220, 80, "#5a4e44") + _b7_boulder(1450, 560, 170, 70, "#4a4038")
    r = R(14)
    for _ in range(60):
        b += circ(r.uniform(300, 720), r.uniform(500, 585), r.uniform(4, 14), "#ffffff", op(f"{r.uniform(.5, .9):.2f}"))
    # the foreground rock floor with the tide pool in it
    b += vgrad(0, 600, W, 300, "#7a6a56", "#3e2e24")
    b += ell(800, 770, 500, 120, "#2a8a9a") + ell(800, 766, 470, 106, "#48c8c4") + ell(800, 772, 430, 90, "#7ae0d8", op(.5))
    b += ell(800, 770, 500, 120, "none", 'stroke="#5a4030" stroke-width="10"')
    # the sea life inside the pool
    b += _b7_urchin(420, 800, 22, "#7a3a9a") + _b7_urchin(640, 840, 20, "#5a9a3a") + _b7_urchin(980, 810, 24, "#c8402a")
    b += _b7_urchin(1180, 745, 18, "#7a3a9a") + _b7_urchin(560, 740, 16, "#5a9a3a") + _b7_urchin(880, 870, 17, "#c8402a")
    b += _b7_starfish(760, 740, 26, "#f08a2a") + _b7_starfish(1060, 850, 22, "#e8602a")
    b += _b7_crab(520, 790) + _b7_crab(1140, 800)
    b += _b7_shell(620, 880, "#f2c0b0") + _b7_shell(720, 820, "#f4e8d8") + _b7_shell(900, 880, "#e8b0a0")
    # limpets stuck to the rim of the pool, and the seaweed on the rock
    b += _b7_limpet(700, 690) + _b7_limpet(900, 700) + _b7_limpet(1200, 706)
    b += _b7_weed(1290, 880, 170, "#6aa83a") + _b7_weed(1340, 900, 120, "#e0882a") + _b7_weed(300, 900, 140, "#3a8a3a") + _b7_weed(250, 880, 110, "#e0882a")
    # the naturalist's open canvas bag at the left edge, with a net and a small hammer lying beside it (no hands)
    b += path("M30 730 Q110 716 200 730 L214 860 L16 860 Z", "#c8b08a", "#6a5030", 4)
    b += rect(34, 722, 172, 14, "#8a6a40", 4)
    b += _b7_shell(70, 752, "#f4e8d8") + _b7_shell(130, 748, "#f2c0b0")
    b += line(60, 760, 60, 840, "#8a6a40", 2, op(.3))
    b += ell(290, 870, 46, 18, "none", 'stroke="#8a7a5a" stroke-width="4"') + line(246, 870, 240, 898, "#6a4a2a", 6)
    b += line(366, 884, 430, 866, "#6a4a2a", 8) + rect(420, 850, 30, 22, "#8a8a90", 3)
    return b


# ---------------------------------------------------------------- IV.17: the mountain tulip in the cabin
def b7_mountain_tulip_in_the_cabin():
    b = cabin(window_sea=False)
    # the narrow bunk with a blue blanket on the left, under the hanging lamp
    b += rect(0, 470, 470, 26, "#5a3c26") + rect(0, 496, 16, 150, "#4a3020") + rect(440, 496, 16, 150, "#4a3020")
    b += path("M0 440 L470 440 L470 500 L0 500 Z", "#efe6d2") + rect(20, 430, 120, 36, "#efe6d2", 16)
    b += path("M130 440 L470 440 L470 500 L130 500 Z", "#3f6a9a") + line(200, 440, 200, 500, "#2e5078", 3, op(.5))
    b += line(420, 0, 420, 140, "#2a2018", 4) + lantern(420, 200, 1.5)
    # the porthole: the sunlit brown mountains of the Cape and a strip of blue bay
    b += rect(1000, 90, 350, 290, "#5a3a22", 6)
    b += vgrad(1020, 110, 310, 170, "#bfe4f4", "#f4e6c8")
    b += path("M1020 290 L1080 220 L1140 250 L1210 180 L1270 230 L1330 200 L1330 300 L1020 300 Z", "#9a6a44")
    b += path("M1020 260 L1100 236 L1190 262 L1260 214 L1330 248 L1330 300 L1020 300 Z", "#c8905a", e=op(.7))
    b += rect(1020, 282, 310, 88, "#2f6f9a")
    b += line(1175, 110, 1175, 370, "#5a3a22", 8) + line(1020, 235, 1330, 235, "#5a3a22", 8)
    # the table under the porthole: a glass of water with the mountain tulip, the notebook, the pen, the inkwell
    b += table(1150, 560, 380, 170, cloth="#7a5230")
    b += path("M1120 560 L1132 470 L1168 470 L1180 560 Z", "#cfe8f0", e=op(.8)) + path("M1124 540 L1132 490 L1168 490 L1176 540 Z", "#7fb8d0", e=op(.7))
    b += path("M1150 480 Q1140 400 1156 300", "none", "#4a8a3a", 5) + ell(1134, 430, 18, 8, "#4a7a3a") + ell(1170, 380, 16, 7, "#4a7a3a")
    petals = "".join(circ(1156 + math.cos(a) * 20, 282 + math.sin(a) * 18, 16, "#d8607a" if k % 2 else "#e8849a")
                     for k, a in enumerate([j * math.pi / 3.5 for j in range(7)]))
    b += petals + circ(1156, 282, 11, "#4a2a1a") + circ(1152, 279, 4, "#3a4a2a")
    b += rect(960, 512, 150, 48, "#efe6d2", 3) + line(1035, 512, 1035, 560, "#8a7a62", 2)
    b += "".join(line(972, 524 + k * 9, 1024, 524 + k * 9, "#8a8070", 1.5) for k in range(4))
    b += line(960, 540, 1100, 552, "#1c1c2c", 5)
    b += path("M1230 556 L1230 520 L1250 508 L1270 520 L1270 556 Z", "#2a4a6a", e=op(.9)) + rect(1240, 500, 20, 10, "#3a2a1a")
    b += rect(1262, 548, 66, 13, "#8a6a30", 6) + rect(1262, 544, 7, 21, "#d9b24c")
    b += path("M1200 560 q14 -12 30 0 l-4 6 q-11 -4 -26 0 Z", "#fbf8f0")
    return b

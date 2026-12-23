#!/usr/bin/env python3
"""Illustrations and covers for The Tale of Igor's Campaign: flat storybook-epic style, the steppe of 1185, red shields and white-stone Kiev.
The battle is shown with restraint (no blood, no falling man).  Run in this folder:  python3 make_art.py && python3 render.py"""
import os
from artlib import *

IGOR = dict(coat="#a8302c", trim=GOLD, cap="helm", hair="#5a3520", beard="#6a4128", belt=GOLD)
VSEV = dict(coat="#2f5183", trim=GOLD, cap="helm", hair="#7a4a26", beard="#8a5a30")
SVY = dict(coat="#6c1f24", trim=GOLD, cap="crown", hair="#c8c4be", beard="#e4e0d8", belt=GOLD)


def warrior(x, y, s=1.0, coat="#5a6a8a", flip=1, sp=True):
    g = spear(x + 62 * flip * s, y - 20 * s, 400 * s) if sp else ""
    g += person(x, y, s, coat, "#c9cfdc", "helm", hair="#5a3520", beard="#6a4128", arms=((-48, -120), (62 * flip, -130)), mood="angry")
    return g + shield(x - 40 * flip * s, y - 30 * s, s)


def host(x0, x1, y, n, s=.55, seed=1, flip=1):
    r = R(seed)
    return "".join(warrior(round(x0 + (x1 - x0) * i / max(1, n - 1)), y + r.randint(-10, 10), s, r.choice(("#5a6a8a", "#6a5040", "#4a5a4a")), flip) for i in range(n))


def shield_wall(x0, x1, y, s=.8, seed=2):
    r = R(seed)
    g = "".join(spear(x, y - 40, 260 + r.randint(-30, 40), lean=r.randint(-30, 30)) for x in range(x0 + 30, x1, 90))
    g += "".join(circ(x, y - 175 * s, 24 * s, "#b9c0cf") + path(f"M{x-24*s} {y-180*s} Q{x} {y-240*s} {x+24*s} {y-180*s} Z", "#b9c0cf") for x in range(x0 + 34, x1, 82))
    return g + "".join(shield(x, y - 10 + r.randint(-6, 6), s) for x in range(x0, x1, 82))


def steppe(y, c="#a89a55", seed=3, gc="#8a7a3a"):
    return ground(y, c, seed) + grass(seed, y + 40, 90, gc, 60)


def arrows(seed, n, x0, x1, y0, y1, ang=(34, 62)):
    r = R(seed)
    out = ""
    for _ in range(n):
        x, y = r.uniform(x0, x1), r.uniform(y0, y1)
        out += path(f"M{x:.0f} {y:.0f} l{ang[0]} {ang[1]}", "none", "#2a1c18", 5) + path(f"M{x+ang[0]:.0f} {y+ang[1]:.0f} l-4 -20 M{x+ang[0]:.0f} {y+ang[1]:.0f} l-17 -9", "none", "#2a1c18", 5)
    return out


def terem(x, y, s=1.0):
    g = rect(-200, -300, 400, 300, "#8a5634")
    g += "".join(rect(-200, -300 + i * 50, 400, 5, "#6a3e24") for i in range(6))
    g += path("M-230 -296 Q-120 -340 0 -470 Q120 -340 230 -296 Z", "#4d6a5c") + circ(0, -482, 16, GOLD)
    g += "".join(rect(a - 30, -220, 60, 90, "#ffd06a", 30) for a in (-110, 0, 110)) + rect(-45, -90, 90, 90, "#4a2c1c", 40)
    return at(x, y, s, g)


@art("1_boyan", "Boyan the old singer plays his gusli on a hill while falcons sweep down toward a flock of white swans", [[0.3, 0.6], [0.72, 0.3], [0.5, 0.75]], "leaves")
def s1():
    b = cloud(320, 170, 1.4) + cloud(1250, 120, 1.1) + ground(600, "#8fae5a", 2) + path("M0 650 Q600 600 1600 690 V740 Q700 660 0 720 Z", "#6fa9bf")
    b += "".join(bird(x, y, s) for x, y, s in ((880, 330, 1.2), (1040, 260, 1.0), (1150, 380, .95), (1290, 300, .85), (990, 440, .8)))
    b += "".join(bird(x, y, s, "#4a3226", r) for x, y, s, r in ((780, 160, .95, 24), (1390, 170, .8, -22), (1200, 140, .65, -10)))
    b += path("M0 900 V660 Q330 560 760 900 Z", "#6f8f48") + person(360, 830, 2.0, "#e4dcc8", "#a8302c", None, hair="#d8d4cc", beard="#eeeae2", belt=CRIM, arms=((-30, -130), (40, -140)), mood="closed")
    b += gusli(380, 596, 1.15, -12) + flowers(2, 800, 45, 700, 1550, 80) + grass(3, 870, 80, "#5c7a3a")
    return svg(b, "#7fb2df", "#f6e6bc")


@art("2_eclipse", "Igor and his host look up as the sun turns dark over the steppe", [[0.62, 0.22], [0.3, 0.65], [0.8, 0.7]])
def s2():
    b = glow(1020, 220, 360, .4, "#ffb060") + circ(1020, 220, 118, "#ffcf6a") + circ(1002, 210, 112, "#1b1c36") + stars(3, 60, 380) + steppe(590, "#5f5240", 4, "#776640")
    b += host(760, 1540, 700, 8, .62, 3) + rider(420, 840, 1.5, "#5a3222", arms=((-20, -130), (60, -250)), mood="angry", **IGOR) + grass(6, 880, 90, "#8a7448", 60)
    return svg(b, "#171a3a", "#a45a42")


@art("3_march", "Igor and his brother Vsevolod ride side by side across the open steppe at the head of their red shields", [[0.33, 0.55], [0.66, 0.55], [0.85, 0.75]])
def s3():
    b = circ(1350, 180, 70, "#fff0c2") + cloud(420, 190, 1.5) + cloud(950, 130, 1.0) + range_(5, 560, 90, "#8f9a78", 6, False)
    b += steppe(560, "#b9a85a", 2) + host(70, 420, 640, 5, .46, 2) + host(1180, 1540, 640, 5, .46, 4)
    b += "".join(spear(x, 650, 380, pennon=CRIM) for x in (330, 1250)) + steppe(720, "#c6b462", 6)
    b += rider(1050, 800, 1.35, "#2c2428", **VSEV) + rider(590, 830, 1.5, "#ece6da", "#b9b0a0", **IGOR) + shield(520, 690, .95) + shield(985, 670, .85) + grass(7, 885, 100, "#8a7a3a", 60)
    return svg(b, "#7aa6d2", "#f7dfa0")


@art("4_battle", "The sons of Rus bar the field with their crimson shields under black clouds and a rain of arrows", [[0.3, 0.7], [0.7, 0.7], [0.5, 0.25]])
def s4():
    b = "".join(cloud(x, y, s, "#232238", .95) for x, y, s in ((250, 150, 2.6), (700, 100, 2.9), (1150, 170, 2.7), (1480, 90, 2.2)))
    b += path("M880 180 L820 330 L880 320 L800 480", "none", "#8fb8ff", 9) + path("M1340 190 L1290 310 L1340 300 L1280 420", "none", "#8fb8ff", 7)
    b += arrows(4, 46, 500, 1550, 220, 470, (-44, 58)) + steppe(600, "#7c6c44", 3, "#665a34")
    b += shield_wall(100, 1560, 800, 1.05) + steppe(830, "#665a34", 8, "#4e4426")
    return svg(b, "#2c2c4c", "#b06a50")


@art("5_kayala", "Evening on the river Kayala: broken lances and fallen banners in the bowing grass, a tree bent low to the earth", [[0.3, 0.55], [0.68, 0.7], [0.8, 0.25]], "leaves")
def s5():
    b = circ(1240, 480, 100, "#f0905a") + glow(1240, 480, 380, .3, "#ff8a5a") + ground(560, "#4c4252", 4) + path("M0 600 Q500 560 1000 640 T1600 620 V700 Q900 750 0 680 Z", "#6a6ca0")
    b += ground(700, "#5a4a4a", 7) + path("M250 790 Q230 560 330 450 Q440 340 590 420", "none", "#3a2a26", 46)
    b += "".join(circ(x, y, r, c) for x, y, r, c in ((590, 430, 78, "#4a5a3a"), (650, 500, 58, "#56683f"), (520, 390, 60, "#56683f"), (660, 580, 36, "#4a5a3a")))
    b += spear(900, 800, 270, lean=110) + spear(1120, 830, 200, lean=-130) + path("M970 790 l190 -40", "none", "#5a3a24", 9)
    b += path("M1280 800 L1480 690", "none", DWOOD, 11) + path("M1420 724 q50 20 100 80 l-130 -18 Z", CRIM) + shield(820, 860, .9).replace("<g ", "<g opacity='1' ", 1)
    b += grass(9, 810, 150, "#8a7058", 80) + "".join(bird(x, y, s, "#1c161c") for x, y, s in ((800, 200, .5), (900, 250, .4), (720, 270, .35)))
    return svg(b, "#2e2c56", "#c96a58")


@art("6_dream", "Svyatoslav, great prince of Kiev, troubled by his dream: by candlelight he sits upon his bed while grey ravens cry at the window", [[0.35, 0.55], [0.75, 0.3], [0.6, 0.75]], "flicker")
def s6():
    b = rect(0, 0, 1600, 640, "#4a2a30") + rect(0, 640, 1600, 260, "#33201c") + "".join(rect(x, 0, 14, 640, "#3a2026") for x in range(0, 1600, 200))
    b += rect(980, 90, 380, 380, "#1c2a52", 180) + stars(4, 0) + "".join(circ(x, y, 3, "#fff6d8") for x, y in ((1050, 180), (1290, 160), (1180, 130), (1310, 300)))
    b += "".join(bird(x, y, s, "#8a8c9a", r) for x, y, s, r in ((1090, 260, .9, 8), (1230, 340, .75, -12), (1170, 200, .55, 0))) + path("M1170 90 V470 M980 300 H1360", "none", "#8a5634", 12)
    b += rect(160, 660, 860, 70, "#6a3a24", 12) + rect(160, 730, 40, 110, DWOOD) + rect(960, 730, 40, 110, DWOOD) + rect(140, 500, 50, 230, "#8a5634", 12) + path("M180 660 Q600 610 1010 660 L1010 720 H180 Z", "#1f1d2a")
    b += person(520, 800, 1.95, mood="sad", arms=((-30, -120), (14, -196)), tilt=7, **SVY) + candle(1180, 700, 90) + rect(1150, 704, 60, 150, DWOOD)
    return svg(b, "#2a1a24", "#1c1216")


@art("7_word", "The great Svyatoslav speaks his golden word, mingled with tears, to the boyars in his hall", [[0.5, 0.45], [0.22, 0.6], [0.8, 0.6]], "flicker")
def s7():
    b = hall() + throne(800, 700, 1.05) + tsar_svy(800, 740)
    b += person(270, 830, 1.5, "#2f5183", GOLD, "boyar", GREEN, beard="#6a4128", arms=((-40, -130), (80, -170)), mood="bowed")
    b += person(480, 800, 1.3, "#3d6a4c", GOLD, "boyar", CRIM, beard="#c8c0b8", mood="bowed") + person(1120, 800, 1.3, "#6a3a58", GOLD, "boyar", BLUE, beard="#3a2818", mood="sad")
    b += person(1340, 830, 1.5, "#7a5a30", GOLD, "boyar", CRIM, beard="#8a837a", arms=((-70, -160), (40, -130)), mood="sad") + candle(100, 620, 90) + candle(1500, 620, 90)
    return svg(b, "#5a2a22", "#2e1a16")


def tsar_svy(x, y):
    return person(x, y, 1.65, mood="sad", arms=((-106, -180), (60, -120)), **SVY)


@art("8_yaroslavna", "Early in the morning Yaroslavna weeps on the rampart at Putivl, stretching her arms to the wind, as a cuckoo flies toward the river", [[0.3, 0.45], [0.75, 0.4], [0.7, 0.75]], "leaves")
def s8():
    b = glow(1300, 420, 420, .4, "#fff0c0") + circ(1300, 420, 80, "#ffe9b4") + cloud(800, 170, 1.6, op=.8) + cloud(1180, 120, 1.0, op=.7) + ground(600, "#7f9a6a", 5)
    b += path("M700 900 Q900 660 1250 650 Q1420 640 1600 600 V700 Q1300 700 1150 900 Z", "#6fa9bf") + forest(5, 640, 8, "#4a6a48", "#5c7c52", .5)
    wall = "#7a4c30"
    b += rect(0, 640, 700, 260, wall) + "".join(rect(0, y, 700, 7, DWOOD) for y in range(690, 900, 52)) + "".join(path(f"M{x} 640 V560 L{x+40} 525 L{x+80} 560 V640 Z", "#8a5a38", DWOOD, 5) for x in (0, 96, 530, 626))
    b += woman(350, 690, 2.0, "#d9d5e2", GOLD, "#b98a45", "kerchief", "#2f5183", arms=((40, -185), (108, -205)), mood="pale")
    b += "".join(path(f"M{x} {y} q90 -30 190 0 t200 -6", "none", "#fff", 7, .7) for x, y in ((720, 300), (660, 380), (800, 470))) + bird(1050, 320, 1.0, "#6a6478", -8)
    return svg(b, "#8f9ed0", "#f8d8b4")


@art("9_escape", "In the night Igor gallops from the Polovtsian tents through the reeds toward the Donets, a white ermine darting beside him", [[0.62, 0.55], [0.15, 0.6], [0.8, 0.2]])
def s9():
    b = stars(7, 170, 460) + moon(1300, 170, 62) + ground(560, "#1f3048", 3)
    for x, s in ((160, 1.0), (330, .7), (60, .6)):
        b += at(x, 620, s, path("M-110 0 Q-100 -150 0 -160 Q100 -150 110 0 Z", "#8a7a6a") + path("M-30 0 Q0 -90 30 0 Z", "#ffb860") + path("M0 -160 V-190", "none", "#8a7a6a", 9))
    b += ground(690, "#22384a", 6) + path("M0 780 Q500 720 900 800 T1600 770 V900 H0 Z", "#2c4a74")
    b += rider(930, 780, 1.6, "#d9d6cc", "#a8a498", coat="#a8302c", trim=GOLD, cap=None, hair="#5a3520", beard="#6a4128", mood="angry")
    b += path("M640 540 h-200 M670 610 h-260 M620 680 h-160", "none", "#8fa6c8", 7, .5)
    b += path("M1220 800 q46 -44 108 -18 q22 -26 46 -10 q-6 24 -30 28 q-40 26 -96 8 l-40 22 Z", "#f4f2ea") + circ(1354, 777, 4, INK) + circ(1212, 804, 9, INK)
    b += "".join(path(f"M{x} 900 q{(x % 7) - 3} -90 {(x % 11) - 5} -{120 + x % 90}", "none", "#50706a", 7) + rect(x + (x % 11) - 11, 760 - x % 90, 13, 34, "#7a5a3a", 7) for x in range(30, 620, 46))
    return svg(b, "#0e1638", "#3a548a")


@art("10_return", "Sunrise over Kiev: Igor rides up to the church of the Mother of God while the people rejoice and maidens sing", [[0.45, 0.55], [0.75, 0.35], [0.2, 0.7]])
def s10():
    b = glow(800, 420, 700, .5, "#fff0b0") + circ(800, 430, 150, "#ffe59a") + kremlin(520, (130, 1500), ((360, 1.0), (1220, 1.25), (1400, .7)))
    b += ground(640, "#a9bf60", 3) + ground(710, "#b9a868", 7)
    b += rider(800, 850, 1.55, "#ece6da", "#b9b0a0", arms=((-30, -130), (100, -250)), coat="#a8302c", trim=GOLD, cap="crown", hair="#5a3520", beard="#6a4128")
    b += woman(250, 850, 1.45, "#a8302c", GOLD, "#3a2418", "kokoshnik", BLUE, arms=((-60, -180), (50, -200))) + woman(440, 840, 1.3, "#3d6a4c", GOLD, "#b98a45", "kerchief", CRIM, arms=((-40, -140), (40, -170)))
    b += person(1180, 850, 1.4, "#2f5183", GOLD, "sable", CRIM, beard="#c8c0b8", arms=((-80, -210), (60, -130))) + woman(1390, 850, 1.35, "#7a3a78", GOLD, "#5a3520", "kokoshnik", CRIM, arms=((-60, -200), (40, -150)))
    b += flowers(4, 820, 50, dy=70)
    return svg(b, "#86b4e2", "#ffd9a0")


def cover(ru=False):
    b = glow(1500, 1500, 1000, .45, "#ffb060") + circ(1500, 1480, 400, "#ffcf6a") + circ(1450, 1450, 380, "#2a2140")
    b += path("M0 2200 Q800 2090 1500 2190 T3000 2150 V3000 H0 Z", "#6a5434")
    b += "".join(spear(x, 2350, 700 + (x * 7) % 160, pennon=CRIM if x % 3 == 0 else None) for x in (200, 420, 650, 870, 2130, 2350, 2580, 2800))
    b += at(0, 1250, 1.875, shield_wall(40, 540, 700, 1.0) + shield_wall(1080, 1580, 700, 1.0, 5))
    b += path("M0 2620 Q700 2540 1500 2650 T3000 2600 V3000 H0 Z", "#4a3a26")
    b += rider(1440, 2740, 3.7, "#ece6da", "#b9b0a0", arms=((-20, -130), (90, -235)), mood="angry", **IGOR) + grass(3, 2900, 130, "#2e2418", 140, 0, 3000)
    t = 'text-anchor="middle" font-family="Georgia, serif" font-weight="bold" fill="#fff8e8"'
    if ru:
        b += f'<text x="1500" y="420" font-size="300" {t}>Слово о полку</text><text x="1500" y="760" font-size="300" {t}>Игореве</text>'
    else:
        b += f'<text x="1500" y="320" font-size="230" {t}>The Tale of</text><text x="1500" y="640" font-size="260" {t}>Igor’s Campaign</text>'
    b += '<path d="M1180 900 H1820" stroke="#e0ac3c" stroke-width="8"/>'
    return svg(b, "#1a1c40", "#c2603f", 3000, 3000)


def write():
    os.makedirs("art", exist_ok=True)
    for n, (fn, *_) in REG.items():
        open(f"art/{n}.svg", "w", encoding="utf-8").write(fn())
    open("art/cover.svg", "w", encoding="utf-8").write(cover())
    open("art/cover_ru.svg", "w", encoding="utf-8").write(cover(True))


if __name__ == "__main__":
    write()
    print("wrote", len(REG), "pictures and 2 covers")

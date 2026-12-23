#!/usr/bin/env python3
"""Notes from the House of the Dead, block 14 (II.6, the prison animals): pictures with people (no-people ones in art_14h.py)."""
from dead_common import *

try:
    import art_14h as HK
except ImportError:
    HK = None

SAND = "#c9b48a"


# ---------------------------------------------------------------- helpers
def b14_summer(sky=("#8fb4d8", "#cfe0ea", "#f2e8c8"), ground=("#b9a57c", "#9a8660"), fy=640, pal=True, seed=2):
    b = vgrad(0, 0, W, fy, *sky) + hill(fy - 60, "#7a8a62", seed + 1, 20) + rect(0, fy, W, H - fy, ground[0]) + ell(800, fy + 90, 900, 100, ground[1], op(.5))
    if pal:
        b += palisade(0, W, fy + 10, 250, seed=seed)
    return b + tufts(seed, fy + 30, H - 20, 14, "#6e7a48")


def b14_dog(x, y, s=1.0, flip=1, col="#8a7a68", ear="#5a4a3a", pose="stand", tail=True):
    """a dog; (x, y) = paws on the ground; faces right"""
    b = ""
    if pose == "stand":
        for a in (-40, -24, 26, 42):
            b += rect(a - 5, -40, 10, 40, col)
        b += ell(0, -60, 54, 26, col) + ell(56, -84, 20, 18, col) + path("M68 -90 L92 -82 L90 -70 L68 -70 Z", col) + circ(90, -82, 4, INK) + path("M52 -102 L46 -78 L62 -88 Z", ear)
        if tail:
            b += path("M-52 -66 C-80 -80 -84 -100 -76 -112", "none", col, 9)
    else:   # lying / rolling on the back, paws up
        b += ell(0, -26, 54, 24, col) + ell(54, -30, 20, 17, col) + circ(66, -34, 3, INK) + path("M52 -48 L44 -30 L60 -38 Z", ear)
        for a, c in ((-22, -50), (-4, -56), (20, -52), (36, -46)):
            b += line(a, -40, c, -66, col, 8)
    return g(b, x, y, s, flip)


def b14_goose(x, y, s=1.0, flip=1, spread=False):
    b = ell(0, -28, 30, 20, "#f4f2ec") + path("M18 -36 C34 -52 30 -70 34 -78", "none", "#f4f2ec", 9) + ell(38, -82, 9, 7, "#f4f2ec") + path("M44 -82 L56 -80 L44 -77 Z", "#e08a2a") + circ(40, -84, 2, INK)
    b += path("M-24 -34 C-40 -36 -44 -26 -34 -18 Z", "#e2dfd4") + line(-6, -10, -6, 0, "#e08a2a", 4) + line(8, -10, 8, 0, "#e08a2a", 4)
    if spread:
        b += path("M-4 -40 L-30 -74 L8 -52 Z", "#fbfaf4") + path("M4 -40 L22 -72 L24 -44 Z", "#fbfaf4")
    return g(b, x, y, s, flip)


def b14_goat(x, y, s=1.0, flip=1, rear=False, wreath=False):
    w = "#f6f2ea"
    b = ""
    if not rear:
        for a in (-42, -26, 28, 44):
            b += rect(a - 4, -50, 8, 50, "#d8d2c4") + rect(a - 5, -6, 10, 6, INK)
        b += ell(0, -78, 58, 30, w) + path("M44 -86 L72 -118 L90 -112 L84 -92 L66 -68 Z", w) + ell(88, -98, 14, 11, w) + circ(88, -104, 3, INK)
        b += path("M64 -118 C60 -150 76 -160 84 -168", "none", "#6a5a46", 6) + path("M70 -116 C70 -144 88 -150 94 -158", "none", "#6a5a46", 6) + path("M80 -88 L82 -64", "none", "#e8e2d6", 5)
        b += path("M-56 -84 L-68 -100", "none", w, 8)
    else:   # rearing on the hind legs, front legs forward
        b += path("M-20 -90 L-36 -4", "none", "#d8d2c4", 12) + path("M10 -90 L2 -4", "none", "#d8d2c4", 12) + ell(0, -118, 28, 50, w, 'transform="rotate(-24 0 -118)"')
        b += path("M12 -150 L44 -90 L70 -86", "none", w, 12) + path("M24 -140 L58 -124", "none", w, 12) + ell(30, -176, 20, 16, w) + circ(36, -180, 3, INK)
        b += path("M20 -190 C14 -216 26 -224 32 -232", "none", "#6a5a46", 6) + path("M30 -190 C30 -214 44 -218 50 -226", "none", "#6a5a46", 6)
    if wreath:
        b += path("M-30 -100 C0 -70 30 -70 56 -96", "none", "#5a8a3a", 9) + "".join(circ(a, -86 + (a * a) / 400 * .1, 6, c) for a, c in ((-18, "#e8c43a"), (6, "#e8e8f0"), (30, "#d86a8a"), (50, "#e8c43a")))
    return g(b, x, y, s, flip)


def b14_eagle(x, y, s=1.0, flip=1):
    c, d = "#5a4228", "#3a2a18"
    b = path("M-30 -40 C-34 -90 -10 -130 22 -128 C40 -126 46 -100 34 -60 L24 -6 L-16 -6 Z", c) + ell(10, -126, 20, 20, "#8a6a42") + path("M26 -128 L50 -118 L28 -110 Z", "#b0903a") + circ(16, -132, 4, "#ffd23a") + circ(17, -132, 1.6, INK)
    b += path("M-30 -80 C-60 -60 -70 -20 -64 4 L-40 -30 Z", d) + line(-6, -6, -6, 4, "#b0903a", 5) + line(14, -6, 14, 4, "#b0903a", 5)
    return g(b, x, y, s, flip)


def b14_kitchen(x, y, s=1.0):
    b = rect(-220, -240, 440, 240, "#e2d8c0") + path("M-240 -236 L-200 -300 L200 -300 L240 -236 Z", "#5a4030") + rect(-40, -200, 80, 200, "#4a3426") + rect(-190, -190, 90, 70, "#3a4658") + line(-145, -190, -145, -120, "#e2d8c0", 4)
    b += rect(60, -190, 130, 70, "#3a4658") + rect(150, -340, 36, 60, "#c8b8a0") + rect(-60, 0, 120, 14, "#8a6a3c")
    return g(b, x, y, s)


def b14_barrel_cart(x, y, s=1.0, flip=1):
    return g(rect(-90, -120, 220, 90, "#6a4a2a", 14) + line(-50, -120, -50, -30, "#2a1a10", 6) + line(30, -120, 30, -30, "#2a1a10", 6) + line(100, -120, 100, -30, "#2a1a10", 6) + circ(-30, -26, 40, "none", 'stroke="#3a2a1a" stroke-width="9"') + circ(-30, -26, 6, "#3a2a1a")
             + line(130, -70, 240, -100, "#4a3020", 8), x, y, s, flip)


def b14_gnedko(x, y, s=1.0, flip=1, dead=False):
    if dead:
        return g(horse(0, 0, 1.0, 1, "#6a3c24"), x, y, s, flip, 'transform-origin="0 0"') if False else (
            f'<g transform="translate({x} {y}) rotate(90) scale({s})">{horse(0,0,1.0,1)}</g>')
    return horse(x, y, s, flip)



def b14_dead_horse(x, y, s=1.0, flip=1, col="#6a3c24"):
    """a horse lying on its side, head on the ground to the right, legs stretched; (x, y) = ground under the belly"""
    b = ell(0, -6, 230, 16, "#00000030")
    for dx, dy in ((-150, 26), (-110, 44), (100, 30), (140, 14)):
        b += path(f"M{dx} -70 L{dx+dy*2.2:.0f} -52 L{dx+dy*3:.0f} -46", "none", col, 18) + ell(dx + dy * 3.1, -46, 8, 12, INK)
    b += ell(0, -78, 190, 72, col) + ell(30, -104, 120, 30, "#ffffff", op(.07)) + ell(-10, -70, 150, 56, "#7a4a30", op(.5))
    b += path("M150 -90 C190 -88 226 -62 250 -34 C262 -22 250 -10 232 -16 C206 -24 176 -44 150 -52 Z", col) + circ(236, -30, 4, INK) + path("M-176 -100 C-230 -90 -236 -50 -222 -26", "none", INK, 16)
    b += path("M130 -140 C160 -130 190 -100 200 -80", "none", INK, 12)
    return g(b, x, y, s, flip)


def b14_crowd(xs, y, seed=4, s=1.0):
    r = R(seed)
    return "".join(convict(x, y + r.uniform(-8, 8), s * r.uniform(.94, 1.04), r.choice((1, -1)), hair=r.choice(("#3a2a1a", "#1a1410", "#6a4a2a")), beard=r.choice((None, ("#3a2a1a", 30), None))) for x in xs)


# ---------------------------------------------------------------- scenes
def gnedko_dead():
    b = b14_summer(("#9ab8d0", "#d4e0e4", "#f4e8c8")) + b14_kitchen(1350, 690, 1.0)
    b += b14_barrel_cart(520, 700, 1.0)   # the evening barrel
    b += b14_dead_horse(800, 800, 1.1)
    b += major(1150, 780, 1.05, -1, arm=[(10, 60), (30, 100)])
    b += convict(260, 800, 1.05, 1, hair="#3a2a1a", beard=("#3a2a1a", 30), arm=[(20, 60), (60, 90)])
    b += peasant(1010, 700, .9, -1, arm=[(12, 70), (-30, 110)])
    b += convict(480, 720, .9, 1, arm=[(20, 70), (38, 130)], arm2=[(0, 60), (10, 110)])
    b += akim(1000, 830, 1.0, -1) + gazin(1290, 830, .95, -1) + petrov(400, 850, 1.05, 1, arm=[(20, 70), (70, 120)])
    return b


def horse_trade():
    b = b14_summer(("#8fb8dc", "#d4e4ea", "#f6ecd0"), pal=True)
    b += gate(1380, 650, .9)
    b += horse(780, 740, 1.2, 1, "#5a5a58")
    b += tatar(740, 740, 1.0, 1, coat="#7a4a3a", hair="#0e0c0c", moust="#0e0c0c", arm=[(30, 40), (70, 30)], style="short", chained=False) if False else ""
    # dealers: Circassian astride the horse, shown above the saddle line
    b += man(790, 600, .95, 1, coat="#3a2a22", trousers="#2a1e18", hair="#0e0c0c", moust="#0e0c0c", sit=True, arm=[(30, 40), (60, 70)])
    b += convict(520, 800, 1.1, 1, beard=("#3a2a1a", 34), arm=[(20, 50), (60, 20)])
    b += petrov(1040, 790, 1.05, -1, arm=[(20, 70), (-40, 40)])
    b += akim(380, 790, 1.0, 1) + skuratov(230, 790, 1.0, 1, arm=[(10, 60), (40, 100)])
    b += isai(1210, 800, 1.0, -1) + man(1130, 840, 1.1, -1, coat="#4a3a2a", trousers="#2a2018", hair="#2a1a10", beard=("#2a1a10", 40), arm=[(20, 70), (-30, 120)])
    b += soldier(1480, 790, 1.0, -1) + convict(100, 800, 1.0, 1)
    return b


def bread_and_salt():
    b = b14_summer(("#8cb2d8", "#d2e2ea", "#f6e6c0")) + b14_kitchen(1380, 690, 1.0)
    b += horse(800, 780, 1.25, 1, "#7a3c1c")
    b += peasant(560, 790, 1.15, 1, coat="#6a5a44", arm=[(30, 40), (110, 20)], arm2=[(10, 60), (20, 110)])
    b += rect(550, 560, 80, 12, "#c89a52", 4) + circ(556, 556, 30, "#c8a85a") + circ(606, 550, 10, "#ffffff")
    b += convict(960, 800, 1.05, -1, arm=[(20, 70), (-60, 20)], hair="#3a2a1a")
    b += goryanchikov(1090, 800, 1.0, -1) + petrov(300, 810, 1.05, 1) + convict(1220, 810, .95, -1, beard=("#3a2a1a", 28))
    b += sergeant(1470, 770, 1.0, -1)
    return b


def sharik_at_the_gate():
    b = b14_summer(("#e8a870", "#f2c890", "#f8e4b8"), ground=("#b0996e", "#8c7650"), pal=True) + gate(800, 640, 1.0)
    b += glow(800, 500, 400, "#ffd890", .35)
    b += b14_dog(570, 800, 1.7, 1, "#7a6a5a")
    b += b14_dog(1180, 850, 1.3, -1, "#d8d2c4", "#b8b0a0", pose="lie")
    b += goryanchikov(420, 800, 1.1, 1, arm=[(20, 70), (50, 150)], arm2=[(10, 70), (20, 120)])
    b += convict(1000, 810, 1.0, -1, beard=("#3a2a1a", 30)) + convict(1130, 790, 1.0, -1) + petrov(1290, 800, 1.0, -1)
    b += soldier(1480, 770, 1.0, -1) + sergeant(640, 650, .75, 1)
    return b


def kultyapka():
    b = b14_summer(("#9cbcd8", "#d8e4e8", "#f4ecd0"), pal=True)
    b += goryanchikov(560, 830, 1.2, 1, arm=[(30, 80), (70, 160)], arm2=[(10, 70), (20, 130)], tilt=6)
    b += b14_dog(1000, 800, 1.4, 1, "#8a8a82", "#5a5a52")      # Sharik watching
    # the puppy: a round shaggy mouse-coloured ball, one ear up, one down, mid-somersault
    b += ell(780, 820, 54, 36, "#a8a39a", 'transform="rotate(-18 780 820)"') + ell(836, 800, 26, 22, "#a8a39a") + path("M826 774 L820 748 L842 770 Z", "#78736a") + path("M850 800 L880 820 L852 828 Z", "#78736a") + circ(844, 798, 3.5, INK)
    b += convict(1270, 800, 1.0, -1, beard=("#3a2a1a", 28)) + akim(1420, 790, 1.0, -1)
    return b


def dog_behind_the_kitchens():
    b = vgrad(0, 0, W, 560, "#aab6c4", "#d4d6d0", "#eae0cc") + rect(0, 560, W, H - 560, "#a8946c") + palisade(0, W, 600, 260, seed=5)
    b += b14_kitchen(250, 720, 1.1)
    b += rect(1100, 640, 400, 80, "#1c1812", 20) + ell(1300, 650, 200, 26, "#0c0a08")    # the pit
    b += convict(640, 800, 1.05, -1, beard=("#3a2a1a", 30), arm=[(20, 70), (-40, 70)]) + convict(930, 800, 1.0, -1, arm=[(20, 70), (-50, 40)])
    b += line(560, 640, 760, 700, "#5a4028", 4)
    b += b14_dog(700, 840, 1.7, -1, "#c8a870", "#8a6a3a")
    b += goryanchikov(1420, 810, .95, -1)    # the narrator walking away
    return b


def geese_go_to_work():
    b = b14_summer(("#a8c4dc", "#dce6e8", "#f6ecd2"), pal=True) + gate(1000, 650, 1.2)
    b += soldier(1260, 800, 1.1, -1) + sergeant(1400, 790, 1.0, -1)
    for i, (x, yy, sp) in enumerate(((520, 830, False), (640, 800, True), (740, 840, False), (860, 810, False), (360, 800, False))):
        b += b14_goose(x, yy, 1.4, 1, sp)
    b += convict(150, 790, 1.05, 1) + akim(250, 810, 1.0, 1) + petrov(930, 780, 1.0, 1, arm=[(20, 70), (60, 60)])
    b += convict(1090, 800, 1.0, 1, beard=("#3a2a1a", 30))
    return b


def vaska_the_goat():
    b = vgrad(0, 0, W, 520, "#f0b87a", "#f6d6a0", "#f8e8c4") + barrack_wall("#9a8a6e", 560) if False else vgrad(0, 0, W, 560, "#f0b87a", "#f6d6a0", "#f8e8c4")
    b += rect(0, 560, W, 340, "#a8946c") + palisade(0, W, 600, 220, seed=3)
    b += rect(560, 220, 880, 380, "#9a8664") + rect(560, 200, 880, 30, "#5a4430") + window_barred(640, 270, 160, 110) + window_barred(1260, 270, 160, 110) + rect(900, 260, 110, 340, "#4a3426")
    for i in range(4):
        b += rect(860 - i * 70 + 140, 600 - 0, 0, 0, "#000") if False else ""
    for i, yy in enumerate((680, 640, 600)):    # porch steps
        b += rect(760 + i * 60, yy, 500 - i * 120, 40, "#8a6a3c" if i % 2 else "#9a7a46") + rect(760 + i * 60, yy + 36, 500 - i * 120, 6, "#4a3420")
    b += b14_goat(1050, 600, 1.25, -1, rear=True, wreath=False)
    b += lezgin(1200, 830) if False else ""
    # Babai tumbling off the steps (head over heels, tilted), in a Lezgin papakha
    b += g(convict(0, 0, 1.05, 1, hair="#0e0c0c", moust="#0e0c0c", chained=True, arm=[(30, 40), (60, 20)], arm2=[(-10, 40), (-30, 10)]), 1260, 790, 1.0, 1, 'transform="rotate(0)"') if False else f'<g transform="translate(1240 790) rotate(-70) scale(1)">{convict(0, 0, 1.05, 1, hair="#0e0c0c", moust="#0e0c0c")}</g>'
    b += convict(520, 800, 1.0, 1, arm=[(20, 70), (60, 20)]) + petrov(380, 810, 1.0, 1, arm=[(20, 70), (40, 20)]) + sirotkin(700, 790, 1.0, 1) + skuratov(1450, 800, 1.05, -1, arm=[(20, 70), (-50, 30)])
    b += b14_goat(160, 830, .9, 1, wreath=True)     # a decorated Vaska on the river-bank memory, left
    return b


def eagle_carried_out():
    b = vgrad(0, 0, W, 600, "#8a96a8", "#c0c4c8", "#ddd2bc") + hill(540, "#8a8a6a", 3, 30) + rect(0, 560, W, 340, "#8a8060") + ell(800, 700, 900, 90, "#9a9070", op(.5))
    b += path("M0 700 L0 560 L1600 480 L1600 700 Z", "#a8987a") + rect(0, 560, W, 22, "#6a5a40")
    b += tufts(8, 600, 880, 18, "#6a6840")
    # the convict with the bundled eagle, hand over its beak
    b += convict(760, 800, 1.2, 1, hair="#3a2a1a", arm=[(40, 40), (100, 30)], arm2=[(20, 50), (60, 60)])
    b += b14_eagle(880, 650, 1.15, 1) + ell(880, 640, 24, 10, "#00000000")
    b += skuratov(420, 790, 1.05, 1, arm=[(30, 40), (70, 0)], style="short") + goryanchikov(280, 800, 1.0, 1) + convict(1060, 800, 1.0, -1, beard=("#3a2a1a", 30))
    b += soldier(1330, 740, 1.05, -1) + convict(1230, 810, 1.0, -1)
    return b


SCENES_14 = [
    ("II.6", 1, "1401_gnedko_dead", gnedko_dead),
    ("II.6", 3, "1402_horse_trade", horse_trade),
    ("II.6", 12, "1403_bread_and_salt", bread_and_salt),
    ("II.6", 15, "1404_gnedko_alone_with_barrel", getattr(HK, "gnedko_alone_with_barrel", None)),
    ("II.6", 19, "1405_sharik_at_the_gate", sharik_at_the_gate),
    ("II.6", 20, "1406_kultyapka", kultyapka),
    ("II.6", 21, "1407_dog_behind_the_kitchens", dog_behind_the_kitchens),
    ("II.6", 22, "1408_geese_go_to_work", geese_go_to_work),
    ("II.6", 23, "1409_vaska_the_goat", vaska_the_goat),
    ("II.6", 24, "1410_eagle_in_the_corner", getattr(HK, "eagle_in_the_corner", None)),
    ("II.6", 28, "1411_eagle_carried_out", eagle_carried_out),
    ("II.6", 32, "1412_eagle_on_the_steppe", getattr(HK, "eagle_on_the_steppe", None)),
]

PART_ART_14 = {"II.6": "1403_bread_and_salt"}

FIGURES_14 = [
    {"part": "II.6", "after": 12, "art": "1403_bread_and_salt", "caption": "The new Gnedko is led into the prison with bread and salt.", "caption_ru": "Нового Гнедка вводят в острог с хлебом-солью."},
    {"part": "II.6", "after": 19, "art": "1405_sharik_at_the_gate", "caption": "Sharik greets the gang returning from work.", "caption_ru": "Шарик встречает партию, вернувшуюся с работы."},
    {"part": "II.6", "after": 23, "art": "1409_vaska_the_goat", "caption": "Vaska the goat and the Lezgin Babai on the porch steps.", "caption_ru": "Козёл Васька и лезгин Бабай на ступенях крыльца."},
    {"part": "II.6", "after": 32, "art": "1412_eagle_on_the_steppe", "caption": "The eagle on the steppe, not once looking back.", "caption_ru": "Орёл в степи: ни разу не оглянулся."},
]

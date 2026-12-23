"""Pictures 14-30 (Parts IV-VIII)."""
from artx import *

PAL = ["#6a5a4a", "#4a5a7a", "#7a4a4a", "#4a6a52", "#5a4a6a"]


def julius_triumph():
    b = sky("#f0c890", "#f8e4b8", h=500) + "".join(column(120 + i * 360, 600, 380) for i in range(5)) + rect(0, 600, W, 300, "#c8b890")
    b += rect(540, 600, 520, 40, "#a89878") + man(800, 600, 1.5, 1, "#a02a3a", "#6a1a2a", "#3a2a1a", "short", arm=[(60, 40), (120, -30)], arm2=[(-60, 40), (-100, -30)]) + g(path("M-60 0 q10 -26 60 -26 q50 0 60 26 Z", "#3a8a3a"), 800, 330, 1.1)
    for i in range(12):
        b += man(100 + i * 125, 800 + (i % 3) * 36, 1.1, 1 if i < 6 else -1, PAL[i % 5], "#2a2a30", "#8a8a8a" if i % 2 else BROWN, "short", arm=[(30, 50), (60, -10)])
    b += g("".join(path(f"M{i*30} 0 l12 -26 l12 26", "none", "#3a8a3a", 4) for i in range(-3, 4)), 800, 320, 1)
    return b


def sparrow_and_dog():
    b = sky("#8a98a8", "#c4c8c0", h=560) + ground(560, "#6a7a4a", "#3e4a2c") + tufts(4, 600, 880, 50, "#2e3a20") + tree(260, 600, 520, "#2e2018", seed=3)
    b += path("M1000 540 L1160 540 L1160 330 L1000 330 Z", "none", "none") + rect(1060, 350, 20, 200, "#4a3a2a") + g(ell(0, 0, 26, 18, "#8a6a40") + circ(0, -30, 12, "#8a6a40"), 1090, 560, 1.0)
    b += dog(1200, 850, 2.0, -1, "#3a2a22", False) + g(path("M0 0 C16 -26 30 -26 40 0 Z", "#8a6a3a") + circ(34, -14, 6, "#8a6a3a"), 600, 880, 1.2)
    b += bird(520, 760, 1.6, "#9a7a50", 1, 2) + glow(520, 760, 250, "#ffe0a0", .2) + rain(14, 80, .35)
    return b


def skull_ball():
    b = rect(0, 0, W, H, "#1a1226") + vgrad(0, 0, W, 520, "#2a1c3a", "#6a3a4a") + rect(0, 620, W, 280, "#8a6a42") + "".join(line(100 + i * 200, 620, 40 + i * 270, 900, "#00000030", 3) for i in range(8))
    for x in (160, 800, 1440):
        b += glow(x, 140, 340, "#ffd27a", .5) + path(f"M{x-4} 0 L{x-4} 80", "none", "#b58a42", 4) + circ(x, 120, 36, "#ffe39a")
    for i in range(6):
        x = 180 + i * 250
        b += g(ell(0, -176, 38, 46, "#f2ecda") + ell(-14, -176, 10, 12, "#2a2030") + ell(14, -176, 10, 12, "#2a2030") + path("M-6 -150 l6 -10 l6 10 Z", "#2a2030") + "".join(rect(-18 + k * 9, -134, 6, 14, "#f2ecda") for k in range(5)) + path("M-60 -120 L-40 -110 L-40 0 L40 0 L40 -110 L60 -120 L20 -128 L-20 -128 Z", ["#a02a4a", "#2a5a8a", "#6a2a7a", "#2a7a5a", "#a07a2a", "#7a2a2a"][i]), x, 880 - (i % 2) * 40, 1.0, 1 if i % 2 else -1)
    return b


def two_hands():
    b = rect(0, 0, W, H, "#1c1a24") + vgrad(0, 0, W, H, "#26202e", "#4a3a40") + glow(800, 450, 700, "#ffe2b0", .22)
    b += g(path("M0 0 C-60 -40 -180 -30 -260 -60 L-260 40 C-180 60 -60 50 0 40 Z", "#e2b48a") + "".join(path(f"M{-10 + i * 6} {-40 + i * 20} C{20 + i * 6} {-44 + i * 20} {60} {-40 + i * 20} {96} {-34 + i * 20}", "none", "#e2b48a", 18) for i in range(3)) + path("M-250 -60 L-330 -70 L-330 50 L-250 40 Z", "#4a5a8a"), 760, 450, 1.5)
    b += g(path("M0 0 C60 -40 150 -30 220 -50 L220 36 C150 56 60 46 0 40 Z", "#9a6a48") + "".join(path(f"M{10 - i * 6} {-36 + i * 20} C{-20} {-40 + i * 20} {-60} {-36 + i * 20} {-92} {-30 + i * 20}", "none", "#9a6a48", 18) for i in range(3)) + path("M220 -50 L300 -60 L300 52 L220 36 Z", "#6a4a3a"), 840, 450, 1.5)
    return b


def rose_garden_dusk():
    b = sky("#3a2a5a", "#c86a6a", "#f4b878", h=600) + sunc(1200, 560, 60, "#ffd9a0", .8) + peaks(3, 600, 40, 80, "#4a3a5a", None, 8) + ground(600, "#3a5a3a", "#1e3a2a")
    r = R(8)
    for i in range(24):
        x, y = r.uniform(80, 1520), r.uniform(640, 880)
        b += ell(x, y, 40, 32, "#2e5a32") + circ(x + r.uniform(-14, 14), y - 12, r.uniform(10, 16), r.choice(["#d84a5a", "#f08a9a", "#e8c0c8", "#c82a4a"]))
    b += woman(560, 760, 1.5, 1, "#e8dcd0", "#5a3a2a", "long", arm=[(30, 70), (60, 60)]) + man(760, 770, 1.5, -1, "#2a2a3a", "#1c1c28", BROWN, "short", arm=[(30, 70), (40, 110)])
    b += g(ell(0, 0, 14, 5, "#f2e6c0"), 640, 590, 1) + moon(300, 200, 36, "#f4ecd2", .2) + starfield(7, 20, 280)
    return b


def death_scene(side, lamp_on=True):
    b = wall("#3a2c32", "#33262c", "#2a1a14", 640) + rect(560, 520, 560, 150, "#d8d2c0") + rect(540, 480, 40, 220, "#4a3024") + rect(1100, 440, 40, 260, "#4a3024") + rect(580, 500, 520, 28, "#b0a898")
    b += man(860, 560, 1.0, 1, "#e8e2d8", "#e8e2d8", "#ccc", "bald", sit=True, arm=[(-20, 50), (-40, 60)], tilt=-10) + lamp(300, 640, 1.0) + table(300, 640, 220, 120, "#6a4a3a")
    b += g(path("M-30 0 L0 -160 L30 0 Z", "#101010") + circ(0, -170, 30, "#101010") + path("M-40 -150 l-60 -40 M40 -150 l60 -40", "none", "#101010", 8), 1300, 880, 1.2, -1, 'opacity=".9"') if side == 1 else ""
    return b


def two_deaths():
    return panels("D", [death_scene(1), thresholdish("dim")])


def thresholdish(tone="warm"):
    b = rect(0, 0, W, H, "#18141c") + rect(560, 160, 480, 600, "#6a4a30", 8) + rect(600, 200, 400, 520, "#c8a870") + glow(800, 460, 520, "#fff0c0", .5)
    b += man(560, 880, 1.4, 1, "#3a4a5a", "#242c36", BROWN, "short", arm=[(30, 70), (70, 60)]) + path("M0 760 L1600 760 L1600 900 L0 900 Z", "#2a1c18")
    return b


def threshold_door():
    b = rect(0, 0, W, H, "#10101a") + rect(480, 120, 640, 720, "#3a2a20", 10) + rect(520, 160, 560, 640, "#e8dcc0") + glow(800, 460, 600, "#fff6d8", .6) + rect(0, 780, W, 120, "#1a1a22")
    b += g(rect(-40, -500, 80, 500, "#2a2018") + circ(26, -250, 10, "#d8b050"), 540, 800, 1, 1, 'opacity=".95"')
    b += woman(380, 880, 1.6, 1, "#2a2a3a", "#2a1a14", "long", arm=[(30, 70), (70, 80)]) + g(ell(0, 0, 60, 14, "#00000066"), 380, 884)
    b += g(ell(0, -300, 80, 220, "#ffffff", op(.28)) + circ(0, -480, 36, "#ffffff", op(.4)), 800, 760, 1)
    return b


def winged_visitor():
    b = wall("#2c2a3a", "#25232f", "#241a18", 650) + window(1050, 150, 320, 380, ("#141a38", "#2a3258"), False, 6, "#3a2a44", False) + starfield(3, 14, 400, "#fff").replace('cx="', 'cx="0') if False else wall("#2c2a3a", "#25232f", "#241a18", 650) + window(1050, 150, 320, 380, ("#141a38", "#2a3258"), False, 6, "#3a2a44", False)
    b += rect(150, 560, 560, 160, "#d8d2c0") + rect(130, 480, 36, 260, "#4a3024") + man(380, 640, 1.0, 1, "#d8d2c8", "#d8d2c8", BROWN, "short", sit=True, arm=[(-10, 60), (10, 70)])
    b += g(path("M0 -240 C-30 -260 -150 -320 -250 -240 C-180 -250 -110 -200 -60 -150 L-60 -60 L60 -60 L60 -150 C110 -200 180 -250 250 -240 C150 -320 30 -260 0 -240 Z", "#f0ecff", e=op(.8)) + ell(0, -170, 36, 42, "#f4eee0") + path("M-50 -120 L50 -120 L70 0 L-70 0 Z", "#f0ecff"), 960, 800, 1.5) + glow(960, 560, 400, "#e8eeff", .3)
    return b


def bas_relief():
    b = rect(0, 0, W, H, "#b8ae98") + "".join(rect(0, i * 90, W, 4, "#00000018") for i in range(10)) + rect(180, 120, 1240, 660, "#cfc6af", 0, 'stroke="#8a806a" stroke-width="10"')
    for x, dy in ((360, 0), (620, 12), (880, -8), (1140, 10)):
        b += g(ell(0, -300, 34, 40, "#e2d8c0") + path("M-40 -250 L40 -250 L56 -20 L-56 -20 Z", "#d6ccb4") + path("M-40 -230 L-90 -170 M40 -230 L80 -150", "none", "#d6ccb4", 18) + path("M-40 -260 q40 -30 80 0", "none", "#8a806a", 4), x, 780 + dy, 1.2) + g(ell(0, 0, 70, 10, "#8a806a", op(.4)), x, 790)
    b += g(path("M0 0 L0 -300 L60 -240 L0 -190", "none", "#8a806a", 6), 1380, 720, 1)
    return b


def roadside_old_man():
    b = sky("#8aa8c8", "#e8dcb8", h=520) + hill(480, "#a8a05a", 4) + ground(520, "#8a8a4a", "#5a5a30") + path("M0 740 C400 700 1200 780 1600 730 L1600 900 L0 900 Z", "#b8a070") + tufts(3, 560, 700, 50, "#5a5a30")
    b += man(480, 880, 1.8, 1, "#6a5a4a", "#3e3428", "#d8d8d0", "bald", beard=("#e0e0d8", 60), arm=[(30, 70), (90, 70)], tilt=0) + g(path("M0 -20 L40 -20 L36 0 L4 0 Z", "#7a5a30") + ell(20, -20, 20, 6, "#a07a40"), 560, 870, 1.5)
    b += woman(1060, 840, 1.4, -1, "#b04a3a", "#cfcac0", "scarf", arm=[(30, 80), (60, 60)]) + g(path("M0 0 L0 -140 M-14 -130 L14 -130", "none", "#4a3a2a", 5), 1260, 800, 1)
    return b


def insect_soup():
    return panels("D", [insect_panel(), soup_panel()])


def insect_panel():
    b = sky("#a8d4f0", "#f0f4d8", h=520) + ground(520, "#6aa03a", "#3e6a24") + tufts(2, 540, 880, 80, "#2e5a20")
    b += g(ell(0, 0, 80, 24, "#2a8a4a") + ell(-70, -10, 40, 18, "#2a8a4a") + path("M-100 -30 L-150 -70 M-60 -30 L-70 -70", "none", "#1a5a2a", 4) + path("M-30 20 L-50 60 M10 20 L10 66 M50 20 L70 60", "none", "#1a5a2a", 5) + path("M0 -20 C20 -80 100 -70 90 -10 Z", "#4ab06a", e=op(.7)), 800, 700, 2.0)
    b += glow(1200, 160, 400, "#fff0b0", .5) + circ(1200, 160, 50, "#fff0b0")
    return b


def soup_panel():
    b = rect(0, 0, W, H, "#4a3a30") + rect(0, 560, W, 340, "#6a4a34") + table(800, 580, 760, 220, "#f0eadc")
    b += g(ell(0, 0, 160, 30, "#e8e8f0") + ell(0, -4, 130, 22, "#c88a3a") + ell(-30, -6, 24, 8, "#e8c880") + "".join(path(f"M{x} -30 q10 -40 -4 -70 q-10 -28 6 -50", "none", "#fff", 6, op(.5)) for x in (-40, 0, 40)), 800, 570, 1.5)
    b += g(path("M0 0 q40 -20 40 -50 l12 0 q4 40 -44 70 Z", "#cfd6e4"), 1100, 580, 1.3)
    return b


def azure_boat():
    b = sky("#5a8ad8", "#a8d0f0", "#e8f4f8", h=560) + sunc(1250, 180, 54, "#fff8d0", .6) + cloud(400, 160, 1.2, o=.8) + cloud(900, 260, .8, o=.7)
    b += vgrad(0, 540, W, 360, "#3a8ac8", "#1a4a8a") + "".join(line(60 + (i * 211) % 1500, 600 + (i * 53) % 280, 140 + (i * 211) % 1500, 600 + (i * 53) % 280, "#e8f4f8", 4, op(.6)) for i in range(26))
    b += g(path("M-170 0 L170 0 L130 50 L-130 50 Z", "#7a4a2a") + rect(-4, -260, 8, 260, "#4a3020") + path("M6 -250 L140 -40 L6 -40 Z", "#f4f0e0") + path("M-6 -230 L-100 -50 L-6 -50 Z", "#e8e0c8"), 640, 720, 1.5) + g(ell(0, 0, 220, 14, "#ffffff", op(.4)), 640, 790)
    b += man(560, 725, .7, 1, "#c8c0a8", "#6a5a4a", BROWN, "short", sit=True) + woman(690, 725, .7, -1, "#d04a4a", "#5a3a2a", "long", sit=True) + bird(1100, 330, .6, "#fff", 1, 1) + bird(1250, 400, .5, "#fff", -1, 1)
    return b


def small_tales():
    return panels("T", [tale_a(), tale_b(), tale_c()])


def tale_a():
    b = sky("#6a7a9a", "#c8a890", h=620) + ground(620, "#4a5a3a", "#2a3a22") + rect(0, 560, W, 70, "#3a2a22") + man(800, 880, 1.8, 1, "#4a3a3a", "#2a2020", BROWN, "short", arm=[(20, 70), (30, 110)]) + glow(800, 580, 300, "#ffd0a0", .2)
    return b


def tale_b():
    b = wall("#5a4a52", "#4e3f46", "#3a251c", 640) + window(560, 140, 480, 360, ("#2a3248", "#6a6a88"), False, 2, "#5a2a34", False) + table(800, 690, 420, 150, "#c8b898") + g(book(0, 0, 100, 24, "#2a4a6a"), 800, 660) + candle(900, 690, 1.2) + man(680, 760, 1.4, 1, "#3a3a4a", "#202030", BROWN, "short", sit=True)
    return b


def tale_c():
    b = sky("#2a2a4a", "#c87a5a", h=600) + peaks(5, 600, 60, 120, "#2a2a3a", None, 6) + ground(600, "#2a3a2a", "#12201a") + moon(1100, 220, 50) + woman(800, 880, 1.8, 1, "#d0c8b8", "#3a2a2a", "long", arm=[(30, 70), (70, 60)]) + starfield(4, 40, 300)
    return b


def two_angels():
    b = sky("#2a2a5a", "#8a6a9a", "#f0c8a0", h=700) + starfield(5, 60, 400) + glow(800, 700, 800, "#fff0c0", .4) + ground(700, "#4a3a5a", "#1a1226")
    for x, flip in ((520, 1), (1080, -1)):
        b += g(path("M0 -260 C-50 -300 -200 -340 -300 -240 C-210 -250 -140 -200 -70 -170 L-70 -60 L70 -60 L70 -170 C140 -200 210 -250 300 -240 C200 -340 50 -300 0 -260 Z", "#f4f0ff", e=op(.9)) + ell(0, -200, 40, 46, "#f8eee0") + path("M-56 -140 L56 -140 L80 0 L-80 0 Z", "#f4f0ff") + path("M-44 -240 q44 -50 88 0", "none", "#ffe080", 6), x, 780, 1.5, flip)
    b += g(path("M0 0 L0 -60 M-30 -30 L30 -30", "none", "#ffe080", 6), 800, 440, 1)
    return b


def egoist_and_feast():
    return panels("D", [egoist(), feast()])


def egoist():
    b = wall("#4a3a42", "#3e2f36", "#2a1a14", 640) + man(800, 800, 1.7, 1, "#6a4a3a", "#3a2a22", "#d8d8d0", "bald", sit=True, arm=[(30, 60), (60, 70)], seat="#5a3a24") + g(path("M-60 0 L0 -50 L60 0 Z", "#101010", e=op(.5)), 800, 160, 1)
    for i in range(5):
        b += g(path("M0 0 L0 -40", "none", "#c8a850", 4) + circ(0, -46, 10, "#e8d890"), 250 + i * 280, 640, 1)
    return b


def feast():
    b = rect(0, 0, W, H, "#3a2a30") + rect(0, 600, W, 300, "#5a3a2a") + table(800, 640, 1200, 220, "#f2ecda") + candle(520, 640, 1.2) + candle(1080, 640, 1.2) + plate(700, 610) + plate(900, 610, "#8a3a2a") + g(path("M-8 0 L8 0 L10 -60 Q0 -76 -10 -60 Z", "#8a2a3a"), 800, 620, 1.2)
    for x, fl in ((380, 1), (1220, -1), (200, 1), (1400, -1)):
        b += man(x, 780, 1.1, fl, PAL[int(x) % 5], "#2a2a30", BROWN, "short", arm=[(40, 50), (70, 30)])
    return b


def sphinx_desert():
    b = sky("#3a2a5a", "#c86a5a", "#f4c878", h=640) + sunc(1200, 580, 70, "#ffe0a0", .8) + starfield(6, 24, 240)
    b += ground(600, "#d8a85a", "#8a5a2a") + path("M0 700 C300 640 700 720 1000 660 C1300 600 1500 680 1600 640 L1600 900 L0 900 Z", "#c8984a")
    b += g(path("M-300 0 L-300 -90 C-290 -140 -240 -150 -200 -130 L-180 -250 C-170 -330 -80 -340 -60 -260 L-40 -140 C20 -130 80 -120 300 -110 L330 0 Z", "#b8884a") + path("M-60 -260 C-80 -330 -170 -330 -180 -250 Z", "#c89858") + circ(-120, -290, 5, "#2a1a10") + path("M-300 -30 L-340 -30 L-340 0 Z", "#a07a3a"), 800, 790, 1.6)
    b += g("".join(ell(i * 60, 0, 30, 6, "#00000030") for i in range(-6, 7)), 800, 800, 1) + glow(800, 480, 280, "#ffdca0", .25)
    return b


def nymphs_and_cross():
    return panels("D", [nymphs(), cross_scene()])


def nymphs():
    b = sky("#6ab8d8", "#e8f4e8", h=520) + ground(500, "#7ab04a", "#3e6a2a") + "".join(birch(120 + i * 220, 620, 360 + (i % 3) * 40, "#88a850", i) for i in range(8)) + haystack(0, 0, 0)
    for i, c in enumerate(("#f8e4d8", "#e8d8f0", "#d8f0e8")):
        b += woman(420 + i * 380, 860 - (i % 2) * 40, 1.3, 1 if i < 2 else -1, c, "#6a4a2a", "long", arm=[(30, 70), (60, -20)])
    b += glow(800, 400, 600, "#fff8c0", .3)
    return b


def cross_scene():
    b = sky("#aab4c8", "#e8e0d0", h=600) + ground(600, "#8a9a6a", "#4a5a3a") + rect(780, 260, 36, 460, "#6a4a30") + rect(700, 330, 200, 34, "#6a4a30") + glow(800, 400, 360, "#ffe8b0", .3)
    b += man(580, 880, 1.5, 1, "#4a4a5a", "#2a2a36", BROWN, "short", arm=[(20, 70), (30, 120)], tilt=12) + woman(1060, 880, 1.4, -1, "#4a4a4a", "#1a1a1a", "scarf", arm=[(30, 80), (50, 50)])
    return b


def plank_over_river():
    b = sky("#8a9ab0", "#d8d4c0", h=500) + ground(500, "#6a7a4a", "#3a4a2a") + vgrad(0, 560, W, 200, "#2a4a68", "#143048") + path("M0 560 C400 540 1200 580 1600 550 L1600 600 L0 600 Z", "#4a5a3a")
    b += rect(250, 570, 1100, 18, "#8a5a30") + "".join(line(300 + i * 90, 600, 270 + i * 100, 640, "#ffffff", 4, op(.5)) for i in range(10))
    b += man(560, 575, 1.2, 1, "#4a3a3a", "#2a2020", "#2a1a10", "short", arm=[(40, 60), (90, 20)]) + man(1180, 880, 1.6, -1, "#3a5a3a", "#223a22", BROWN, "short", arm=[(50, 40), (110, 20)]) + "".join(ell(1000 + i * 40, 560, 14, 6, "#f0f0f0", op(.4)) for i in range(5))
    return b


def christ_in_church():
    b = rect(0, 0, W, H, "#1a1620") + "".join(rect(100 + i * 300, 100, 120, 520, "#2a2438") + path(f"M{100+i*300} 100 Q{160+i*300} 20 {220+i*300} 100", "#2a2438") for i in range(5)) + rect(0, 640, W, 260, "#3a2c30")
    b += glow(800, 420, 500, "#ffe8b0", .35) + g(path("M-44 0 L-30 -250 L30 -250 L44 0 Z", "#e8e0d0") + circ(0, -290, 36, "#f0d8b8") + path("M-36 -300 q36 -50 72 0 l-6 40 l-60 0 Z", "#6a4a2a") + path("M-30 -250 L-90 -170 M30 -250 L90 -170", "none", "#e8e0d0", 14) + circ(0, -290, 56, "none", 'stroke="#ffd870" stroke-width="5"'), 800, 800, 1.7)
    for i in range(8):
        b += man(100 + i * 190, 880, 1.1, 1 if i < 4 else -1, PAL[i % 5], "#2a2a30", "#9a9a9a" if i % 3 == 0 else BROWN, "short", arm=[(10, 70), (20, 60)], tilt=0)
    return b


def sea_stone():
    b = sky("#8aa8c0", "#d8e4e8", h=520) + vgrad(0, 500, W, 400, "#3a6a8a", "#1a3a58") + wave(560, "#4a7a98", 18, 3, .8) + wave(640, "#2a5a7a", 22, 5, .8)
    b += stone(800, 700, 280, 150, "#6a6a62") + glow(800, 600, 400, "#d8e8f0", .2) + "".join(path(f"M{300+i*140} 760 q40 -40 80 0", "none", "#ffffff", 6, op(.6)) for i in range(7)) + bird(300, 280, .8, "#fff", 1, 1)
    return b


def doves_storm():
    b = sky("#2a3040", "#5a6070", h=700) + "".join(cloud(120 + i * 280, 120 + (i % 3) * 50, 1.6, "#3a4050", .9) for i in range(6)) + ground(680, "#4a5a3a", "#1e2e1c")
    b += path("M600 200 L690 380 L660 380 L760 640", "none", "#fff4b0", 8, op(.9)) + rain(2, 100, .4)
    b += g(rect(-70, -200, 140, 200, "#6a5a4a") + path("M-90 -200 L0 -280 L90 -200 Z", "#4a3a2a") + rect(-20, -90, 40, 90, "#2a1a10"), 1200, 800, 1.3)
    for i in range(4):
        b += bird(400 + i * 90, 650 + (i % 2) * 40, 1.1, "#e8e4e0", 1, 2 if i % 2 else 0)
    b += g(ell(0, 0, 30, 18, "#e8e4e0") + circ(-26, -10, 12, "#e8e4e0") + path("M-8 -6 C-20 -50 10 -62 30 -40 Z", "#d8d4d0"), 1000, 540, 1.2)
    return b


PICTURES = {"14_julius_triumph": julius_triumph, "15_sparrow_and_dog": sparrow_and_dog, "16_skull_ball": skull_ball, "17_two_hands": two_hands, "18_rose_garden_dusk": rose_garden_dusk,
            "19_two_deaths": two_deaths, "20_threshold_door": threshold_door, "21_winged_visitor": winged_visitor, "22_bas_relief": bas_relief, "23_roadside_old_man": roadside_old_man,
            "24_insect_and_soup": insect_soup, "25_azure_boat": azure_boat, "26_small_tales": small_tales, "27_two_angels": two_angels, "28_egoist_and_feast": egoist_and_feast,
            "29_sphinx_desert": sphinx_desert, "30_nymphs_and_cross": nymphs_and_cross, "31_plank_over_river": plank_over_river, "32_christ_in_church": christ_in_church,
            "33_sea_stone": sea_stone, "34_doves_storm": doves_storm}

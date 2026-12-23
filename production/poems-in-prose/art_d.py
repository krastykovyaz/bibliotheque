"""Pictures 48-58 (Parts XII-XIV)."""
from artx import *
from art_b import PAL
from art_c import room, writer_and_critic


def argue_panel():
    b = room("#4a3a3a") + man(540, 880, 1.7, 1, "#4a4a6a", "#2a2a40", BROWN, "short", arm=[(40, 60), (100, 20)]) + man(1060, 880, 1.7, -1, "#6a4a3a", "#3a2a22", "#aaa", "short", arm=[(40, 60), (90, 10)]) + glow(800, 400, 300, "#ff9a60", .15)
    return b


def youth_panel():
    b = sky("#9ac8e8", "#f4f0d8", h=560) + ground(560, "#6aa03a", "#3a6a24") + man(560, 880, 1.6, 1, "#4a6a9a", "#2a3a56", "#6a4a2a", "short", arm=[(30, 60), (70, 30)]) + woman(1000, 880, 1.5, -1, "#e8d8d0", "#5a3a2a", "long", arm=[(30, 70), (60, 60)]) + tree(1400, 700, 440, "#2e2018", seed=2)
    return b


def argue_and_youth():
    return panels("D", [argue_panel(), youth_panel()])


def swallow_panel():
    b = sky("#6aa8e0", "#e8f4f8", h=640) + cloud(400, 200, 1.3) + cloud(1200, 300, 1.0) + ground(640, "#7ab04a", "#3e6a2a")
    b += g(path("M-30 0 C-10 -20 10 -20 30 0 C10 -6 -10 -6 -30 0 Z", "#101820") + path("M-30 0 L-60 -14 L-30 -6 Z", "#101820") + path("M-10 -4 C-20 -34 0 -40 12 -18 Z", "#101820") + ell(26, -2, 8, 6, "#c8a070"), 800, 360, 2.6)
    return b


def mountains_panel():
    b = sky("#6a90c0", "#e8e0d8", h=700) + peaks(2, 760, 380, 520, "#7e93a8", "#ffffff", 5, -200, 1800, "#4a5a70") + ground(760, "#f4f8fa", "#d8e4ec")
    return b


def swallow_and_mountains():
    return panels("D", [swallow_panel(), mountains_panel()])


def when_i_am_gone():
    b = sky("#2a2a4a", "#a86a7a", "#f8c898", h=640) + starfield(4, 30, 260) + ground(620, "#3a4a3a", "#1a2a22") + path("M0 700 C300 660 700 720 1000 680 C1300 640 1500 700 1600 670 L1600 900 L0 900 Z", "#1e2e22")
    b += rect(700, 560, 14, 300, "#6a4a30") + rect(650, 620, 114, 14, "#6a4a30") + man(1100, 880, 1.7, -1, "#3a3a4a", "#202030", BROWN, "short", arm=[(20, 70), (30, 110)], tilt=8) + glow(700, 600, 300, "#ffd8a0", .2)
    return b


def hourglass_panel():
    b = room("#3a3a4a") + g(rect(-70, -240, 140, 14, "#8a6a3a") + rect(-70, 0, 140, 14, "#8a6a3a") + path("M-56 -226 L56 -226 L8 -120 L8 -110 L56 -14 L-56 -14 L-8 -110 L-8 -120 Z", "#e8f0f8", e=op(.5)) + path("M-40 -226 L40 -226 L4 -130 Z", "#d8b050") + path("M-30 -14 L30 -14 L0 -60 Z", "#d8b050") + line(0, -126, 0, -60, "#d8b050", 3), 800, 700, 2.2)
    return b


def window_panel():
    b = wall("#4a3a42", "#3e2f36", "#2a1a14", 700) + window(560, 140, 480, 440, ("#2a3a60", "#e0a878"), False, 5, "#5a2a34", False) + man(500, 880, 1.6, 1, "#3a3a4a", "#202030", BROWN, "short", arm=[(30, 60), (70, 50)])
    return b


def hourglass_and_window():
    return panels("D", [hourglass_panel(), window_panel()])


def the_double():
    b = room("#2c2a38") + rect(560, 140, 480, 440, "#1a1a28", 8, 'stroke="#6a5a42" stroke-width="12"') + glow(800, 360, 300, "#8a9ad0", .15)
    b += man(560, 880, 1.8, 1, "#4a4a5a", "#2a2a36", BROWN, "short", arm=[(30, 60), (80, 30)]) + g(man(0, 0, 1.0, -1, "#4a4a5a", "#2a2a36", BROWN, "short", arm=[(30, 60), (80, 30)]), 1040, 880, 1.8, 1, 'opacity=".55"')
    return b


def aphorisms():
    return panels("Q", [aph_a(), aph_b(), aph_c(), aph_d()])


def aph_a():
    return sky("#8aa8c8", "#e8e0c8", h=600) + ground(600, "#7a8a54", "#3e4e2c") + man(800, 880, 1.7, 1, "#4a4a5a", "#2a2a38", BROWN, "short", arm=[(30, 60), (70, 40)])


def aph_b():
    return room("#4a3a32") + table(800, 640, 600, 180, "#e0d8c8") + g(cup(0, 0, 2.4), 760, 600) + candle(1000, 640, 1.4)


def aph_c():
    return sky("#2a3050", "#8a6a8a", h=620) + starfield(3, 40, 360) + ground(600, "#2a3a2a", "#10201a") + woman(800, 880, 1.7, 1, "#d0c8b8", "#3a2a2a", "long", arm=[(30, 70), (60, 60)])


def aph_d():
    return room("#3a3a4a") + g(book(0, 0, 200, 34, "#5a2a2c", True), 800, 640, 1.6) + lamp(1100, 660, 1.0)


def partridge_panel():
    b = sky("#a8c8e0", "#f0ecd8", h=560) + ground(560, "#a8984a", "#5a4a28") + tufts(4, 580, 880, 90, "#6a5a30")
    b += "".join(bird(520 + i * 110, 760 + (i % 2) * 40, 1.2, "#8a6a40", 1 if i % 2 else -1, 0) for i in range(5)) + man(240, 880, 1.5, 1, "#5a4a3a", "#2e2418", BROWN, "short", arm=[(40, 60), (90, 50)])
    return b


def truth_panel():
    b = rect(0, 0, W, H, "#18141c") + glow(800, 400, 600, "#fff0c8", .5) + woman(800, 880, 1.9, 1, "#f4ecd8", "#e8d8a8", "long", arm=[(30, 70), (60, -20)]) + man(360, 880, 1.2, 1, "#3a3a4a", "#202030", BROWN, "short", arm=[(30, 60), (70, 40)]) + man(1240, 880, 1.2, -1, "#4a3a3a", "#2a2020", "#aaa", "bald", arm=[(30, 60), (60, 50)])
    return b


def truth_and_partridges():
    return panels("D", [truth_panel(), partridge_panel()])


def medicine_panel():
    b = room("#4a4a4a") + rect(300, 160, 1000, 400, "#2a2420", 6) + "".join(rect(320 + (i % 9) * 108, 180 + (i // 9) * 120, 70, 100, ["#8ab0c8", "#c88a6a", "#a0c890"][i % 3], 6) for i in range(18)) + table(800, 720, 700, 150, "#d8d0c0")
    b += man(800, 700, 1.4, 1, "#e8e8e0", "#e8e8e0", BROWN, "short", arm=[(30, 60), (70, 30)])
    return b


def brook_panel():
    b = sky("#aad4f0", "#f4f8e8", h=520) + ground(520, "#6aa03a", "#3e6a24") + path("M0 700 C400 640 800 760 1200 680 C1400 640 1500 700 1600 680 L1600 780 C1400 800 1200 790 800 840 C400 880 200 780 0 800 Z", "#5aa8d8") + "".join(line(100 + i * 160, 740 + (i % 3) * 30, 190 + i * 160, 746 + (i % 3) * 30, "#e8f4f8", 4, op(.7)) for i in range(9))
    b += tree(300, 640, 400, "#2e2018", seed=6) + tufts(3, 560, 700, 60, "#2e5a20")
    return b


def medicine_and_brook():
    return panels("D", [medicine_panel(), brook_panel()])


def alpine_climb():
    b = sky("#6aa8d8", "#e8f4f8", h=640) + peaks(2, 820, 460, 640, "#7e93a8", "#ffffff", 4, -200, 1800, "#4a5a70") + peaks(7, 880, 260, 400, "#a3b6c8", "#ffffff", 6, -100, 1700)
    b += path("M0 900 L0 760 C300 700 600 780 900 720 C1200 660 1400 760 1600 700 L1600 900 Z", "#e8f0f4") + path("M500 900 C640 760 760 700 900 640 C1000 600 1100 560 1180 500", "none", "#8a7a6a", 22, op(.7))
    b += man(900, 650, .7, 1, "#a04a3a", "#2a2a3a", BROWN, "short", arm=[(30, 60), (60, 30)]) + man(1000, 600, .7, 1, "#3a4a6a", "#202030", BROWN, "short", arm=[(30, 60), (60, 30)]) + cloud(300, 220, 1.4, "#fff", .8)
    return b


def hut_with_baby():
    b = rect(0, 0, W, H, "#1e1612") + rect(0, 640, W, 260, "#3a281c") + g(rect(-160, -100, 320, 100, "#5a3a24", 6) + rect(-160, -180, 14, 180, "#4a2e1c") + rect(146, -140, 14, 140, "#4a2e1c"), 1180, 780, 1.2)
    b += glow(500, 520, 460, "#ffb050", .45) + g(path("M-30 0 C-50 -60 -30 -100 0 -100 C30 -100 50 -60 30 0 Z", "#ff9a30") + path("M-12 0 C-24 -40 -10 -64 0 -64 C10 -64 24 -40 12 0 Z", "#ffe070"), 500, 780, 1.6)
    b += woman(780, 880, 1.6, -1, "#7a5a4a", "#2a1a14", "scarf", arm=[(30, 70), (60, 80)]) + g(ell(0, 0, 44, 18, "#e8dcc8") + circ(-34, -6, 18, "#f0d8b8"), 1180, 668, 1.2) + man(260, 880, 1.5, 1, "#4a3a2a", "#2a2018", BROWN, "short", sit=True, arm=[(30, 70), (60, 60)])
    return b


def old_oak():
    b = sky("#8aa8c0", "#e8e0c8", h=620) + ground(600, "#6a7a44", "#3a4a2a") + tufts(3, 640, 880, 50, "#2e3a20")
    b += g(path("M-90 0 C-70 -160 -100 -260 -60 -360 C-120 -440 -240 -420 -300 -520 C-360 -640 -200 -740 -60 -700 C0 -760 160 -760 220 -680 C380 -660 400 -500 300 -430 C260 -380 140 -400 90 -350 C70 -260 100 -140 110 0 Z", "#3a2a1c") + "".join(ell(-200 + i * 70, -640 + (i % 3) * 36, 100, 70, ["#4a6a34", "#5a7a3a", "#3a5a2c"][i % 3]) for i in range(7)) + "".join(ell(-120 + i * 80, -520 + (i % 2) * 40, 80, 56, ["#3a5a2c", "#4a6a34"][i % 2]) for i in range(5)), 800, 880, 1.15)
    b += man(1250, 880, 1.2, -1, "#3a3a4a", "#202030", "#bbb", "bald", beard=("#cfcfc8", 40), arm=[(20, 70), (30, 110)], tilt=6) + bird(300, 380, .6, "#2a2a30", 1, 1)
    return b


PICTURES = {"48_argue_and_youth": argue_and_youth, "49_swallow_and_mountains": swallow_and_mountains, "50_when_i_am_gone": when_i_am_gone, "51_hourglass_and_window": hourglass_and_window,
            "52_the_double": the_double, "53_four_aphorisms": aphorisms, "54_truth_and_partridges": truth_and_partridges, "55_medicine_and_brook": medicine_and_brook,
            "56_alpine_climb": alpine_climb, "57_hut_with_baby": hut_with_baby, "58_old_oak": old_oak}

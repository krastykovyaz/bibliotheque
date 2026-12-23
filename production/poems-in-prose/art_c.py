"""Pictures 35-47 (Parts IX-XII)."""
from artx import *
from art_b import PAL, tale_a, tale_b, tale_c, egoist, thresholdish, rose_garden_dusk


def room(col="#4a3a42"):
    return wall(col, "#3e2f36", "#2a1a14", 640)


def tomorrow_scene():
    b = sky("#2a2848", "#d8785a", "#f8d090", h=640) + sunc(800, 600, 80, "#ffe8b0", .9) + ground(620, "#3a4a3a", "#1a2a22") + path("M0 640 C400 600 1200 680 1600 620 L1600 900 L0 900 Z", "#2a3a2a")
    b += man(800, 880, 1.8, 1, "#3a3a4a", "#202030", BROWN, "short", arm=[(20, 70), (30, 110)]) + starfield(2, 20, 240)
    return b


def nature_scene():
    b = sky("#1a2a2a", "#3a5a4a", h=640) + "".join(fir(80 + i * 130, 700, 420 + (i % 3) * 60, "#0f2a20") for i in range(13)) + ground(660, "#1e3a2a", "#0a1a12")
    b += g(path("M-120 0 C-150 -200 -100 -520 0 -560 C100 -520 150 -200 120 0 Z", "#2a3a34", op(0.0) if False else "") if False else path("M-120 0 C-150 -200 -100 -520 0 -560 C100 -520 150 -200 120 0 Z", "#3a4a44") + ell(0, -540, 60, 70, "#4a5a52") + ell(-24, -546, 8, 6, "#d8e8d0") + ell(24, -546, 8, 6, "#d8e8d0") + path("M-60 -560 C-110 -600 -90 -380 -150 -300", "none", "#2a3a34", 30), 800, 880, 1.2)
    b += man(300, 880, .8, 1, "#6a5a4a", "#3a2e24", BROWN, "short", arm=[(30, 60), (60, 30)]) + glow(800, 330, 500, "#a8d8b8", .18)
    return b


def tomorrow_and_nature():
    return panels("D", [tomorrow_scene(), nature_scene()])


def moravian_street():
    b = sky("#8a9ab0", "#d8d4c4", h=520) + ground(520, "#8a8272", "#5a5446")
    for i, c in enumerate(["#d8b890", "#c8a8a0", "#a8b8a8", "#d8c880", "#b8a8c0"]):
        h = 300 + (i % 3) * 50
        b += rect(i * 330 - 20, 520 - h, 330, h + 10, c) + path(f"M{i*330-30} {520-h} L{i*330+145} {520-h-90} L{i*330+320} {520-h} Z", ["#8a4a3a", "#6a4a3a"][i % 2]) + "".join(rect(i * 330 + 30 + k * 100, 520 - h + 60 + j * 80, 50, 56, "#e8cf90" if (k + j) % 2 else "#4a4c58") for k in range(3) for j in range(2) if 60 + j * 80 + 56 < h)
    b += rect(0, 700, W, 200, "#9a9282") + "".join(line(0, 740 + i * 40, W, 740 + i * 40, "#00000014", 3) for i in range(4))
    b += g(path("M0 0 L0 -300", "none", "#4a3a2a", 8) + circ(0, -310, 14, "#ffe39a"), 1400, 760, 1)
    b += woman(520, 880, 1.7, 1, "#4a4a5a", "#2a2a38", "long", arm=[(30, 80), (60, 60)]) + man(1000, 870, 1.5, -1, "#5a4a3a", "#3a2e24", BROWN, "short", arm=[(30, 70), (40, 100)]) + child(780, 880, 1.5, 1, "#c84a4a")
    return b


def deathbed_panel():
    b = room("#3a2c32") + rect(380, 520, 840, 160, "#d8d2c0") + rect(360, 470, 40, 240, "#4a3024") + rect(1200, 430, 40, 280, "#4a3024") + rect(400, 500, 800, 28, "#b0a898")
    b += woman(800, 570, 1.0, 1, "#e8e2d8", "#ccc", "long", sit=True, arm=[(-20, 50), (-40, 60)]) + lamp(300, 640, 1.0)
    return b


def roses_panel():
    b = sky("#8ac8e8", "#f4f0d8", h=520) + ground(520, "#6aa03a", "#3a6a24")
    r = R(4)
    for i in range(30):
        x, y = r.uniform(60, 1540), r.uniform(560, 880)
        b += ell(x, y, 44, 34, "#2e5a32") + circ(x + r.uniform(-16, 16), y - 14, r.uniform(10, 18), r.choice(["#e84a5a", "#f08a9a", "#f4e0e4", "#d82a4a"]))
    b += glow(1200, 160, 400, "#fff0b0", .5)
    return b


def deathbed_and_roses():
    return panels("D", [deathbed_panel(), roses_panel()])


def sea_monkey():
    b = sky("#a8d0e8", "#f4f0e0", h=480) + vgrad(0, 460, W, 440, "#4a9ac0", "#1a5a88") + wave(520, "#5aaad0", 16, 3, .8) + wave(640, "#2a7aa8", 20, 5, .8)
    b += ell(800, 700, 360, 40, "#d8c8a0") + path("M520 700 C560 640 1040 640 1080 700 Z", "#e0d0a8")
    b += g(ell(0, -60, 70, 90, "#8a5a34") + circ(0, -170, 48, "#8a5a34") + ell(0, -160, 30, 28, "#e0b88a") + circ(-14, -172, 4, "#111") + circ(14, -172, 4, "#111") + path("M-70 -90 C-120 -60 -130 -10 -100 20", "none", "#8a5a34", 20) + path("M70 -90 C110 -120 130 -160 100 -200", "none", "#8a5a34", 20) + path("M-20 -2 q20 10 40 0", "none", "#5a3a20", 5), 800, 720, 1.4)
    b += bird(1300, 300, .6, "#fff", 1, 1) + g(rect(0, -90, 8, 90, "#5a3a20") + path("M-34 -90 L4 -150 L42 -90 Z", "#e8d8a8"), 1250, 700, 1)
    return b


def woman_in_light():
    b = rect(0, 0, W, H, "#16141c") + glow(800, 400, 700, "#fff0c8", .55)
    b += g(path("M-110 0 C-90 -200 -70 -320 0 -360 C70 -320 90 -200 110 0 Z", "#f4ecd8") + ell(0, -400, 42, 50, "#f8f0e0") + path("M-44 -420 q44 -60 88 0 l-6 40 l-76 0 Z", "#8a6a3a"), 800, 840, 1.6)
    b += man(300, 880, 1.2, 1, "#2a2a3a", "#1a1a26", BROWN, "short", arm=[(30, 60), (60, 30)], tilt=-6) + woman(1300, 880, 1.2, -1, "#2a3a3a", "#1a2424", "scarf", arm=[(30, 60), (60, 40)])
    return b


def monk_panel():
    b = sky("#8aa8c8", "#e8e0c8", h=560) + ground(560, "#7a8a54", "#3e4e2c") + rect(300, 300, 60, 340, "#d8d0c0") + path("M280 300 L330 220 L380 300 Z", "#6a3a2a") + circ(330, 270, 0, "none")
    b += man(800, 880, 1.7, 1, "#2a2218", "#2a2218", "#6a5a4a", "bald", beard=("#9a9a90", 50), arm=[(30, 70), (70, 40)])
    b += "".join(bird(560 + i * 70, 800 + (i % 2) * 40, 1.0, "#8a6a40", 1, i % 3) for i in range(5))
    return b


def monk_and_sparrows():
    return panels("D", [monk_panel(), mouse_panel()])


def mouse_panel():
    b = room("#4a3a32") + rect(0, 640, W, 260, "#4a3020") + candle(1000, 700, 1.4) + g(ell(0, 0, 40, 20, "#8a8078") + circ(34, -6, 14, "#8a8078") + path("M-40 4 q-40 10 -50 -10", "none", "#8a8078", 4), 600, 800, 1.4)
    b += book(800, 760, 160, 30, "#5a2a2c", True) + g(ell(0, 0, 20, 10, "#fff", op(.3)) if False else "", 0, 0)
    return b


def prayer_panel():
    b = sky("#2a2a4a", "#8a6a8a", h=620) + starfield(3, 40, 360) + ground(600, "#2a3a2a", "#10201a") + g(path("M0 0 L0 -240 M-30 -170 L30 -170", "none", "#c8a850", 8), 1200, 700, 1)
    b += man(620, 860, 1.8, 1, "#3a3a4a", "#202030", BROWN, "short", arm=[(20, 70), (40, 20)], tilt=-8)
    return b


def language_panel():
    b = room("#3a3a4a") + rect(300, 120, 1000, 460, "#2a2420", 6) + "".join(rect(320 + (i % 8) * 120, 140 + (i // 8) * 70, 100, 56, ["#7a2a2c", "#2a4a6a", "#6a5a2a", "#3a5a3a"][i % 4]) for i in range(40))
    b += table(800, 700, 620, 200, "#6a4a2e") + book(740, 680, 160, 30, "#2a4a6a", True) + man(1100, 880, 1.5, -1, "#4a3a5a", "#2a2230", "#ccc", "bald", beard=("#e0e0d8", 40), arm=[(30, 70), (60, 60)])
    return b


def prayer_and_language():
    return panels("D", [prayer_panel(), language_panel()])


def white_woman_steppe():
    b = sky("#8a9ab8", "#e8e4e0", "#f4f0ea", h=620) + ground(580, "#d8e0e8", "#a8b4c4") + snowflakes(5, 80)
    b += g(path("M-90 0 C-80 -200 -60 -300 0 -330 C60 -300 80 -200 90 0 Z", "#fafafa") + ell(0, -364, 36, 44, "#f4ecdc") + path("M-40 -380 q40 -50 80 0 L60 -300 L-60 -300 Z", "#e8e8f0"), 800, 740, 1.5)
    b += man(1250, 860, 1.5, -1, "#3a3a4a", "#202030", BROWN, "short", arm=[(30, 60), (60, 40)], tilt=-6) + glow(800, 520, 400, "#ffffff", .3) + "".join(line(0, 640 + i * 30, W, 660 + i * 30, "#ffffff", 3, op(.3)) for i in range(6))
    return b


def pity_curse_twins():
    return panels("T", [pity_panel(), curse_panel(), twins_panel()])


def pity_panel():
    b = sky("#9a9ab0", "#d8d0c0", h=600) + ground(600, "#7a7a5a", "#3a3a28") + woman(800, 880, 1.7, 1, "#6a5a5a", "#3a2a2a", "scarf", arm=[(30, 70), (70, 50)]) + man(400, 880, 1.2, 1, "#4a4a4a", "#2a2a2a", "#aaa", "bald", sit=True, arm=[(20, 70), (30, 100)])
    return b


def curse_panel():
    b = room("#3a2c2c") + g(path("M-60 0 L-60 -260 Q0 -310 60 -260 L60 0 Z", "#101014"), 800, 760, 1.5) + glow(800, 420, 300, "#c82a2a", .3) + man(800, 880, 1.6, 1, "#6a3a3a", "#3a2020", "#aaa", "bald", beard=("#cfcfc8", 40), arm=[(40, 60), (90, -30)])
    return b


def twins_panel():
    b = sky("#8ac8e8", "#f4f0d8", h=560) + ground(560, "#6aa03a", "#3a6a24") + woman(500, 880, 1.5, 1, "#4a6a9a", "#3a2a1a", "long") + woman(1100, 880, 1.5, -1, "#9a4a6a", "#3a2a1a", "long") + circ(800, 800, 0, "none")
    return b


def blackbird_dawn():
    b = sky("#3a4a7a", "#e89a7a", "#f8d8a0", h=700) + sunc(1000, 640, 70, "#fff0c0", .8) + ground(680, "#2a3a2a", "#12201a") + tufts(3, 700, 880, 40, "#1a2a1a")
    b += tree(300, 700, 560, "#2e2018", seed=3) + g(ell(0, 0, 26, 16, "#18181e") + circ(22, -10, 10, "#18181e") + path("M30 -10 L46 -6 L30 -2 Z", "#e89a30") + path("M-24 0 L-56 10 L-24 10 Z", "#18181e"), 330, 320, 1.6)
    b += cloud(1250, 180, 1.0, "#f8d8c8", .6) + glow(1000, 600, 600, "#ffd8a0", .3)
    return b


def war_panel():
    b = sky("#3a2a2a", "#a85a3a", h=620) + ground(600, "#3a2a22", "#1a1210") + "".join(path(f"M{100+i*180} 600 q20 -140 -10 -300", "none", "#2a2020", 40, op(.5)) for i in range(8))
    b += glow(900, 560, 500, "#ff7a30", .4) + man(500, 880, 1.5, 1, "#4a3a2a", "#2a2018", BROWN, "short", arm=[(30, 60), (70, 40)]) + man(1100, 880, 1.5, -1, "#4a4a3a", "#2a2a20", "#aaa", "short", arm=[(30, 60), (60, 70)])
    return b


def nestless_panel():
    b = sky("#8ab0d0", "#e8e8d8", h=600) + tree(400, 700, 600, "#2e2018", seed=5) + ground(680, "#6a8a44", "#3a5a28") + bird(1100, 540, 1.8, "#8a7a6a", -1, 1) + path("M1050 700 q60 40 120 0", "none", "#8a6a3a", 10) + tufts(2, 700, 880, 30, "#2e4a20")
    return b


def war_and_nestless():
    return panels("D", [war_panel(), nestless_panel()])


def cup_fault_reptile():
    return panels("Q", [cup_panel(), fault_panel(), reptile_panel(), reptile2_panel()])


def cup_panel():
    b = room("#3a3a4a") + table(800, 640, 600, 180, "#e0d8c8") + g(cup(0, 0, 3.0), 800, 600) + glow(800, 520, 260, "#ffe8b0", .3)
    return b


def fault_panel():
    b = room("#4a3a3a") + man(800, 880, 1.8, 1, "#5a3a3a", "#2a2020", BROWN, "short", arm=[(20, 70), (30, 120)], tilt=18) + g(path("M-60 0 L0 -150 L60 0 Z", "#101010", e=op(.45)), 1200, 840, 1.2)
    return b


def reptile_panel():
    b = sky("#8a7a52", "#d8c888", h=520) + ground(520, "#9a8a4a", "#5a4a28") + g(path("M-150 0 C-100 -40 -50 20 0 -10 C60 -40 120 10 170 -20 L210 -10 L170 10 C110 20 60 30 0 10 C-60 30 -100 10 -150 10 Z", "#4a6a3a") + circ(200, -12, 6, "#e8c030"), 800, 700, 2.0)
    return b


def reptile2_panel():
    b = room("#3a2a2a") + man(560, 880, 1.7, 1, "#4a4a5a", "#2a2a36", BROWN, "short", arm=[(30, 60), (70, 40)]) + man(1060, 880, 1.7, -1, "#5a3a3a", "#2a2020", "#aaa", "short", arm=[(30, 60), (60, 70)]) + glow(800, 500, 400, "#ffc873", .15)
    return b


def writer_and_critic():
    b = room("#6a5a52") + rect(150, 140, 300, 400, "#2a1c18", 6) + "".join(rect(166, 156 + i * 76, 268, 58, c) for i, c in enumerate(["#7a2a2c", "#2a4a6a", "#6a5a2a", "#3a5a3a", "#5a2a5a"]))
    b += table(840, 640, 560, 200, "#6a4a2e") + lamp(1000, 640, 1.0)
    b += man(560, 860, 1.7, 1, "#3a4a5a", "#202c36", BROWN, "short", moust="#2a1a10", arm=[(40, 60), (100, 40)]) + man(1180, 860, 1.7, -1, "#6a3a4a", "#3a2030", "#bbb", "bald", beard=("#cfcfc8", 40), arm=[(40, 60), (90, 10)], chain=True)
    b += g(rect(0, 0, 150, 18, "#f0ecdf") + rect(10, -16, 130, 16, "#e4dcc8"), 780, 628, 1)
    return b


PICTURES = {"35_tomorrow_and_nature": tomorrow_and_nature, "36_moravian_street": moravian_street, "37_deathbed_and_roses": deathbed_and_roses, "38_sea_monkey": sea_monkey,
            "39_woman_in_light": woman_in_light, "40_monk_and_sparrows": monk_and_sparrows, "41_prayer_and_language": prayer_and_language, "42_white_woman_steppe": white_woman_steppe,
            "43_pity_curse_twins": pity_curse_twins, "44_blackbird_dawn": blackbird_dawn, "45_war_and_nestless": war_and_nestless, "46_cup_fault_reptile": cup_fault_reptile,
            "47_writer_and_critic": writer_and_critic}

"""Pictures 01-17 (Parts I-IV)."""
from artx import *


def village_noon():
    b = sky("#7fb8e8", "#cfe6f4", "#f6efd0", h=640) + sunc(1280, 140, 56, "#fff3c0", .5) + cloud(420, 170, 1.1, o=.9) + cloud(980, 120, .7)
    b += hill(560, "#7aa64a", 3, 20) + hill(610, "#5f9238", 5, 18) + ground(640, "#4f8230", "#3d6a28") + tufts(2, 650, 880, 40, "#2f5a22")
    b += path("M0 560 C300 540 700 600 1000 570 C1300 540 1500 590 1600 560 L1600 600 L0 620 Z", "#c8d8e0", e='opacity=".5"') + line(1000, 566, 1600, 540, "#4a74c4", 5, op(.7))
    for x, s in ((250, 1.15), (700, 1.0), (1180, 1.2)):
        b += cottage(x, 640 + (x % 3) * 8, s, "#a9744a" if x != 700 else "#b88a5a", "#6a5a3c", False)
    for x, y, s in ((460, 700, 1.1), (900, 730, 1.3), (1380, 710, 1.0)):
        b += haystack(x, y, s)
    b += woman(1010, 880, 1.15, 1, "#b04a3a", "#c8c4bc", "scarf", arm=[(30, 70), (70, 60)]) + g(rect(0, -20, 40, 40, "#8a6a4a", 4) + ell(0, -26, 20, 6, "#f4f0e8"), 1100, 800, 1.2)
    b += man(560, 840, 1.0, 1, "#3a4a6a", "#2a2f44", FAIR, "short") + man(660, 850, 1.0, -1, "#4a6a52", "#2a3a2c", BROWN, "short") + child(330, 840, 1, 1, "#d8a040", FAIR)
    b += dog(1200, 880, .5, -1, "#e8e0c8") + bird(150, 330, .5, "#2a2a30", 1, 1) + bird(240, 280, .45, "#2a2a30", 1, 1)
    return b


def old_woman_milk():
    b = sky("#9ccbea", "#e8f0e0", h=520) + hill(480, "#7aa64a", 4, 14) + ground(520, "#5f9238", "#3d6a28") + cottage(1180, 560, 1.5, "#a9744a", "#6a5a3c") + haystack(260, 700, 1.7)
    b += woman(720, 900, 1.9, 1, "#b04a3a", "#cfcac0", "scarf", arm=[(30, 80), (80, 20)], arm2=[(10, 70), (-4, 20)])
    b += g(path("M-30 0 L-34 -70 Q0 -80 34 -70 L30 0 Z", "#9a6a4a") + ell(0, -70, 34, 8, "#f4f0e8") + circ(-10, -30, 3, "#fff8"), 818, 438, 1.3)
    b += g(path("M0 0 C30 -20 80 -20 100 0 C80 14 20 14 0 0 Z", "#d8a860") + ell(50, -2, 40, 9, "#f0cf8c"), 574, 482, 1.1)
    b += man(1060, 900, 1.5, -1, "#3a3a4a", "#242430", BROWN, "short", arm=[(40, 60), (90, 50)]) + bird(1450, 330, .8, "#ddd", 1, 1)
    return b


def alpine_peaks():
    b = sky("#a5dcc4", "#d8f2e6", "#f4fbf4") + starfield(1, 30, 200, "#fff") + cloud(250, 300, 1.2, "#f4fff8", .6) + cloud(1350, 360, 1.5, "#f4fff8", .5)
    b += peaks(2, 760, 380, 520, "#7e93a8", "#ffffff", 5, -300, 1900, "#4a5a70") + peaks(7, 830, 220, 360, "#a3b6c8", "#ffffff", 7, -100, 1700)
    b += path("M180 840 L520 300 L610 360 L700 250 L1010 840 Z", "#8aa0b6") + path("M520 300 L560 400 L610 360 L650 470 L700 250 L630 330 L600 300 Z", "#ffffff") + path("M700 250 L1010 840 L760 840 Z", "#5a6e88", e='opacity=".45"')
    b += path("M880 840 L1150 120 L1230 200 L1320 90 L1600 840 Z", "#98aec4") + path("M1150 120 L1180 250 L1230 200 L1260 330 L1320 90 L1250 190 L1200 150 Z", "#ffffff") + path("M1320 90 L1600 840 L1360 840 Z", "#566a84", e='opacity=".45"')
    b += wave(780, "#e8f2f6", 20, 4) + path("M0 840 C300 800 600 860 900 830 C1200 800 1500 850 1600 830 L1600 900 L0 900 Z", "#f4f8fa") + glow(800, 160, 500, "#e8fff0", .4)
    b += circ(520, 330, 3, "#fff") + circ(1230, 160, 3, "#fff")
    return b


def blind_old_woman():
    b = sky("#d8cfc0", "#e9dcc4", "#c9b08a", h=560) + hill(520, "#a99468", 2, 18) + ground(560, "#8a7a52", "#6a5a3a") + tufts(5, 580, 880, 50, "#6a5a3a")
    b += path("M780 560 C800 640 760 760 700 900 L1000 900 C940 760 840 650 800 560 Z", "#6e5f40") + ell(800, 690, 150, 36, "#120c0a") + ell(800, 690, 150, 36, "none", 'stroke="#000" stroke-width="6"') + ell(800, 683, 110, 18, "#000")
    b += man(500, 880, 1.45, -1, "#3a3a3a", "#242424", BROWN, "short", arm=[(-20, 70), (-30, 120)]) + glow(500, 520, 200, "#ffeab0", .12)
    b += g(path("M-40 0 C-50 -80 -36 -140 0 -150 C40 -146 50 -80 40 0 Z", "#8a8a88") + path("M-30 -110 C-20 -130 20 -130 30 -110", "none", "#6a6a68", 5) + ell(0, -150, 24, 28, "#e0cfa8") + ell(-8, -154, 6, 4, "#f4f4ee") + ell(8, -154, 6, 4, "#f4f4ee") + path("M-6 -140 L4 -134", "none", "#6a4a30", 3) + path("M-14 -126 q14 10 28 0", "none", "#4a3020", 3), 1160, 860, 1.75)
    b += g(path("M-40 0 C-50 -80 -36 -140 0 -150 C40 -146 50 -80 40 0 Z", "#6e6e6c"), 1160, 860, 1.75, 1, 'opacity="0"')
    b += glow(1160, 600, 150, "#ffd0a0", .18) + rain(3, 0)
    return b


def dog_in_storm():
    b = wall("#4a3a3a", "#3e2f30", "#3a251c", 640) + window(1000, 120, 380, 360, ("#2a3248", "#4a5470"), True, 4, "#5a2a34", False)
    b += path("M1030 150 L1090 280 L1060 280 L1130 440", "none", "#f4f0b0", 6, op(.9)) + lamp(420, 560, 1.0, "#c8603c") + table(420, 560, 260, 140, "#7a5a3a")
    b += rug(700, 800, 380, "#5a2428") + man(300, 860, 1.5, 1, "#4a3a5a", "#2a2230", "#9a6a4a", "short", sit=True, seat="#5a3a24", arm=[(30, 60), (70, 80)])
    b += dog(840, 820, 1.7, -1, "#a07a4a", True) + glow(700, 700, 600, "#ffc873", .18) + rain(5, 40)
    return b


def ghost_between_windows():
    b = rect(0, 0, W, H, "#1b1e2e") + rect(0, 620, W, 280, "#2a1c1a") + window(330, 130, 260, 400, ("#4a5878", "#8a96b0"), False, 3, "#3a2a44", False) + window(1010, 130, 260, 400, ("#4a5878", "#8a96b0"), False, 5, "#3a2a44", False)
    b += glow(800, 400, 380, "#cfd8f0", .18)
    b += path("M780 250 C730 270 720 330 740 360 C700 380 690 520 690 640 L910 640 C910 520 900 380 860 360 C880 330 870 270 820 250 Z", "#d8def0", e='opacity=".55"') + ell(800, 300, 36, 44, "#e8ecf8", op(.7)) + circ(786, 296, 3, "#3a4060") + circ(814, 296, 3, "#3a4060")
    b += path("M300 790 L1300 790 L1300 700 L300 700 Z", "#5a3a34") + rect(260, 640, 70, 220, "#3a2420") + rect(310, 700, 1000, 120, "#d8d2c0") + path("M310 700 L800 640 L1310 700 Z", "#b8b0a0")
    b += man(1050, 740, 1.2, -1, "#e8e2d8", "#e8e2d8", BROWN, "short", sit=True, arm=[(-40, 80), (-20, 60)]) + glow(800, 820, 500, "#8aa0d0", .1)
    return b


def beggar_handclasp():
    b = sky("#8e9ab0", "#c8c4b4", h=520) + rect(0, 520, W, 380, "#6a625a") + "".join(rect(40 + i * 230, 130 + (i % 3) * 30, 210, 400 - (i % 3) * 30, c) + "".join(rect(60 + i * 230 + k * 60, 170 + (i % 3) * 30 + j * 80, 34, 50, "#e8cf90" if (k + j + i) % 3 == 0 else "#4a4c58") for k in range(3) for j in range(3)) for i, c in enumerate(["#9a7a62", "#7a8a8a", "#a89070", "#8a7a8a", "#6a7a6a", "#a8806a", "#7a8498"]))
    b += rect(0, 700, W, 200, "#8a8276") + "".join(line(100 + i * 200, 700, 40 + i * 260, 900, "#00000030", 3) for i in range(8))
    b += man(520, 860, 1.7, 1, "#3a4a6a", "#2a2f44", BROWN, "short", arm=[(40, 70), (100, 40)], arm2=[(60, 70), (110, 20)])
    b += man(1010, 860, 1.5, -1, "#6a5a48", "#4a3e30", "#d8d8d0", "bald", beard=("#cfcfc8", 50), arm=[(40, 60), (80, 40)], arm2=[(30, 70), (90, 70)], tilt=6) + glow(790, 520, 160, "#ffe0a0", .3)
    b += line(850, 520, 880, 700, "#6a4a38", 14, op(.6))
    return b


def potato_traveller():
    b = sky("#b8c4d0", "#e6dcc0", h=470) + hill(440, "#8a8a58", 4, 20) + ground(460, "#7a6a44", "#5a4a30") + "".join(path(f"M{-100+i*30} {470+i*50} Q800 {440+i*52} {1700} {470+i*52}", "none", "#3e3220", 8) for i in range(9))
    b += g(ell(0, 0, 18, 11, "#b8904a") + ell(30, 8, 20, 12, "#a07c3c") + ell(-22, 12, 16, 10, "#c8a050"), 700, 740) + g(ell(0, 0, 18, 11, "#b8904a") + ell(34, 6, 16, 10, "#a07c3c"), 900, 800) + g(ell(0, 0, 20, 12, "#6a4a30"), 1000, 850)
    b += man(430, 880, 1.6, 1, "#4a5a7a", "#2c3246", "#6a4a2a", "short", arm=[(40, 60), (96, 40)], arm2=[(10, 70), (-10, 120)], wide=1.1) + g(rect(-26, -36, 52, 44, "#a08040", 6) + ell(0, -36, 24, 8, "#c8a050"), 360, 800, 1.3)
    b += man(1090, 880, 1.5, -1, "#a0968a", "#6a5e50", "#2a1a10", "short", beard=("#5a4a30", 46), arm=[(40, 70), (90, 40)]) + man(1300, 890, 1.45, -1, "#8a7a6a", "#5a4e40", BROWN, "short", moust="#3a2a1a", arm=[(40, 60), (84, 36)])
    b += bird(1500, 330, .5, "#2a2a30", -1, 1)
    return b


def end_of_world_room():
    b = rect(0, 0, W, 640, "#d8d4c8") + rect(0, 640, W, 260, "#6a5a4a") + "".join(line(800 + (x - 800) * .5, 640, x, 900, "#00000030", 3) for x in range(-400, 2200, 130))
    for x in (130, 620, 1110):
        b += rect(x - 14, 130, 400, 400, "#33302c", 4) + vgrad(x, 144, 372, 372, "#2a2c38", "#5a5a68") + path(f"M{x} 420 C{x+100} 360 {x+200} 470 {x+372} 380 L{x+372} 516 L{x} 516 Z", "#0a0a10") + line(x + 186, 144, x + 186, 516, "#33302c", 10)
    b += path("M130 440 C400 300 700 520 1000 400 C1200 330 1400 460 1500 400 L1500 520 L130 520 Z", "#06060c") + "".join(ell(200 + i * 140, 400 + (i % 2) * 20, 70, 34, "#0e0e18") for i in range(9))
    for x, c in ((260, "#6a5a4a"), (480, "#4a5a6a"), (900, "#7a5a4a"), (1160, "#5a4a5a"), (1380, "#4a6a5a")):
        b += man(x, 880, 1.35, 1 if x < 800 else -1, c, "#2a2a30", BROWN if x % 3 else "#aaa", "short", arm=[(20, 70), (30, 120)])
    b += child(1020, 880, 1.8, -1, "#a85a4a", FAIR, arm=[(20, 60), (60, 20)]) + rect(0, 0, W, H, "#000", 0, 'opacity=".12"')
    return b


def night_cabman():
    b = sky("#161a2c", "#2a3050", "#4a5070", h=640) + starfield(8, 40, 300) + ground(600, "#c8d0e0", "#8a94a8") + peaks(9, 600, 100, 160, "#2a2e44", None, 5)
    for x, y, h in ((200, 600, 280), (1380, 600, 300)):
        b += rect(x, y - h, 14, h, "#1a1a22") + circ(x + 7, y - h - 12, 24, "#ffe39a") + glow(x + 7, y - h - 12, 300, "#ffd27a", .5)
    b += horse(1020, 790, 1.1, -1, "#4a3a30") + path("M1060 640 L880 640 L760 760 L1000 760 Z", "#3a2e2a") + path("M600 770 L1100 770", "none", "#2a1a14", 12) + path("M580 800 L1120 800 L1130 780 L600 780 Z", "#2a1a14")
    b += man(850, 730, 1.15, -1, "#6a6a4a", "#3a3a2a", "#c8a050", "short", sit=True, arm=[(40, 60), (90, 20)]) + man(700, 740, 1.15, -1, "#2a2a3a", "#201e2a", BROWN, "short", sit=True, arm=[(30, 70), (50, 100)])
    b += snowflakes(11, 90) + rect(0, 780, W, 120, "#e8eef6", 0, 'opacity=".12"')
    return b


def fool_critic():
    b = wall("#8a6a5a", "#7a5a4a", "#4a2a20", 640) + rect(180, 150, 280, 360, "#2a1c18", 6) + "".join(rect(200, 170 + i * 80, 240, 60, c) for i, c in enumerate(["#7a2a2c", "#2a4a6a", "#6a5a2a", "#3a5a3a"]))
    b += table(820, 640, 540, 200, "#6a4a2e") + book(760, 600, 160, 36, "#2a4a6a") + g(rect(0, -50, 200, 60, "#f0ecdf") + "".join(line(14, -40 + i * 12, 186, -40 + i * 12, "#9a9a9a", 2) for i in range(4)), 900, 640, 1.0)
    b += man(820, 640, 1.7, 1, "#5a2a4a", "#2a1a2a", "#2a1a10", "short", moust="#2a1a10", arm=[(60, 40), (110, -20)], arm2=[(-40, 70), (-30, 20)], chain=True, wide=1.15) + g(rect(-4, -46, 8, 46, "#c79a4a") + path("M0 -46 L-20 -76 L20 -76 Z", "#c79a4a"), 820, 280, 1) 
    b += man(280, 880, 1.2, 1, "#4a5a4a", "#2a3a2c", BROWN, "short", tilt=10) + man(1330, 880, 1.2, -1, "#4a4a6a", "#2a2a44", "#9a8a6a", "short", tilt=12) + man(1080, 890, 1.0, -1, "#6a4a3a", "#3a2a24", "#2a1a10", "short", tilt=14)
    b += g(path("M-30 0 L-24 -40 L24 -40 L30 0 Z", "#f0ecdf") + line(-18, -28, 18, -28, "#aaa", 2), 480, 560, 1.0) + lamp(1230, 640, .9, "#c8603c")
    return b


def blue_tree_garden():
    b = sky("#8ec8e4", "#e8f0d8", h=420) + rect(0, 400, W, 500, "#c8b88a") + rect(0, 400, W, 40, "#d9cba0") + "".join(rect(i * 200, 220, 200, 200, c) for i, c in enumerate(["#d9c9a0", "#cdbd92"] * 4)) + rect(0, 220, W, 14, "#a89868")
    b += ground(520, "#7ab04a", "#4a7a2c") + tufts(6, 540, 880, 40, "#2f5a22") + rect(780, 380, 36, 180, "#4a3a2a")
    r = R(5)
    for _ in range(30):
        b += ell(800 + r.uniform(-130, 130), 300 + r.uniform(-170, 90), r.uniform(26, 50), r.uniform(18, 34), r.choice(["#2a7ab8", "#3a8ac8", "#2a68a8", "#4a9ad4"]))
    b += glow(800, 250, 320, "#a0d8ff", .22) + circ(740, 320, 24, "#f4f0e0") + circ(870, 270, 30, "#c82a2a") + circ(830, 380, 16, "#d8b830") + path("M735 296 q4 -12 10 -4 M866 242 q6 -14 12 -2", "none", "#2a6a2a", 3)
    b += man(430, 880, 1.45, 1, "#7a6a50", "#4a3e30", "#d8d8d0", "bald", beard=("#e0e0d8", 60), arm=[(40, 50), (90, 10)], tilt=-4) + man(1140, 880, 1.4, -1, "#2a5a8a", "#202a44", "#1a1a1a", "short", arm=[(30, 70), (40, 110)])
    b += rect(1190, 330, 60, 8, "#d8d8d0") 
    return b


def poet_on_pulpit():
    b = sky("#e8c890", "#f6dcb0", h=480) + "".join(column(150 + i * 340, 560, 340 + (i % 2) * 30) for i in range(5)) + rect(0, 560, W, 340, "#c8b890") + "".join(line(0, 600 + i * 60, W, 600 + i * 60, "#00000014", 3) for i in range(5))
    b += rect(640, 560, 320, 160, "#a89878") + rect(620, 540, 360, 30, "#c8b890") + "".join(rect(700 + i * 90, 570, 30, 150, "#8a7a5c") for i in range(3))
    b += man(800, 545, 1.5, 1, "#f2ecdc", "#f2ecdc", "#3a2a1a", "short", arm=[(50, 50), (110, -10)], arm2=[(-20, 60), (-10, 20)]) + g(path("M-40 0 q-10 -30 10 -36 q10 10 12 -4 q18 10 8 40 Z", "#3a8a3a"), 800, 188, 1)
    for i, x in enumerate((140, 270, 400, 1220, 1360, 1480, 560, 1060)):
        b += man(x, 780 + (i % 3) * 50, 1.25, 1 if x < 800 else -1, ["#6a5a4a", "#5a6a5a", "#7a4a4a", "#4a5a7a"][i % 4], "#2a2a30", "#8a8a8a", "bald" if i % 2 else "short", arm=[(40, 60), (60, 10)] if i % 2 else [(20, 70), (30, 40)], tilt=(8 if i % 2 else -8))
    b += man(600, 780, 1.3, 1, "#b02a2a", "#2a2020", BROWN, "short", arm=[(20, 70), (20, 10)]) + g(rect(0, -180, 8, 180, "#6a4a2a") + path("M-14 -190 h36 v-26 h-36 Z", "#8a8a88") + line(0, -216, 0, -150, "#4a4a48", 3), 540, 790, 1.2) + g(rect(0, -180, 8, 180, "#6a4a2a") + path("M-14 -190 h36 v-26 h-36 Z", "#8a8a88"), 1060, 800, 1.2)
    b += g("".join(circ(i * 14, 0, 6, "#d8d8d8", op(.7)) for i in range(-5, 6)), 800, 150, 1)
    return b


PICTURES = {"01_village_noon": village_noon, "02_old_woman_milk": old_woman_milk, "03_alpine_peaks": alpine_peaks, "04_blind_old_woman": blind_old_woman, "05_dog_in_storm": dog_in_storm,
            "06_ghost_between_windows": ghost_between_windows, "07_beggar_handclasp": beggar_handclasp, "08_potato_traveller": potato_traveller, "09_end_of_world_room": end_of_world_room,
            "10_night_cabman": night_cabman, "11_fool_critic": fool_critic, "12_blue_tree_garden": blue_tree_garden, "13_poet_on_pulpit": poet_on_pulpit}

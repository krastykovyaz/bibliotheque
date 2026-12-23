#!/usr/bin/env python3
"""Pictures 17-31 of The Portrait: the fashionable years, the miser, the Academy, the fever."""
from art_common import *


def rich_studio(lit=True, seed=4, col="#c9b896", floor="#8a6a48"):
    b = rect(0, 0, W, 650, col) + "".join(rect(x, 0, 10, 650, "#ffffff", 0, op(.18)) for x in range(50, W, 120)) + rect(0, 600, W, 50, "#00000025") + rect(0, 0, W, 40, "#a8864a")
    b += vgrad(0, 650, W, 250, floor, "#3a2616") + "".join(line(800 + (x - 800) * .5, 650, x, H, "#00000030", 3) for x in range(-500, 2200, 140))
    b += rect(70, 120, 150, 440, "#8a2a38", 8) + path("M70 120 C130 160 160 300 140 560 L70 560 Z", "#6a1c2a") + rect(1380, 120, 150, 440, "#8a2a38", 8) + path("M1530 120 C1470 160 1440 300 1460 560 L1530 560 Z", "#6a1c2a")
    b += rect(560, 90, 300, 400, "#caa04a", 10) + rect(576, 106, 268, 368, "#c8d4dc") + path("M576 106 L844 474 M720 106 L844 270", "none", "#ffffff", 14, op(.5)) + glow(710, 290, 400, "#ffe8b0", .15)
    b += "".join(rect(x, 520, 50, 60, "#e8e2ca", 2) for x in ())
    if lit:
        b += glow(800, 420, 900, "#ffd890", .16)
    return b


def s17_tailor_spree():
    b = vgrad(0, 0, W, 520, "#a8bcd0", "#e6e2d0") + street_row(17, 640, 380, cols=("#e0d0a8", "#d0b8a0", "#b8c4b0", "#e0c8b0")) + cobbles(640, "#8a8680", "#5a564e")
    b += "".join(rect(x, 500, 150, 120, "#2a2a3a", 3) + rect(x + 8, 508, 134, 104, "#a8c0d8") for x in (230, 520, 1000))
    b += footman(1500, 880, 1.4, -1, coat="#3a3a48", arm=[(-4, 70), (-8, 105)]) + chartkov(780, 890, 1.75, 1, rich=True, arm=[(30, 60), (70, 20)], arm2=[(-10, 70), (10, 110)])
    b += g(circ(0, -280, 22, "none", 'stroke="#c8c8d0" stroke-width="4"') + line(22, -280, 60, -230, "#c8c8d0", 3), 785, 890, 1.75)
    b += professor(1280, 640, .75, -1, arm=[(30, 50), (50, 0)]) + path("M1320 410 C1310 380 1350 380 1346 408 C1344 424 1328 424 1330 440", "none", "#2a2a30", 8) + circ(1332, 456, 5, "#2a2a30")
    return b


def s18_new_studio_newspaper():
    b = rich_studio()
    b += easel(300, 840, 1.4, "#d9ccaa") + chartkov(930, 890, 1.75, -1, rich=True, arm=[(-30, 60), (-60, 20)], arm2=[(-10, 70), (-50, 40)])
    b += g(rect(-60, -80, 130, 170, "#f0ead6", 3) + "".join(line(-46, -60 + i * 22, 50, -60 + i * 22, "#4a4a4a", 4) for i in range(7)), 780, 560, 1.0, 1, '')
    b += g(rect(-130, -200, 260, 360, "#6a2a4a", 8), 1360, 700, 1.0, 1, '') if False else ""
    return b


def s19_lady_arrives():
    b = rich_studio() + rect(1180, 120, 260, 520, "#3a2a1c", 6) + rect(1190, 130, 240, 510, "#cfc2a0") + glow(1310, 400, 400, "#fff0c8", .3)
    b += footman(1260, 860, 1.5, -1, arm=[(-20, 70), (-40, 100)]) + lady(780, 890, 1.75, 1, arm=[(30, 40), (80, 10)], arm2=[(10, 60), (20, 90)]) + lise(1000, 890, 1.6, 1, arm=[(10, 60), (14, 100)], arm2=[(0, 60), (4, 90)])
    b += g(circ(0, 0, 18, "none", 'stroke="#c8a040" stroke-width="4"') + line(18, 0, 52, 40, "#c8a040", 4), 870, 575, 1.0)
    b += chartkov(430, 890, 1.75, 1, rich=True, arm=[(20, 70), (40, 30)], arm2=[(10, 70), (10, 100)], tilt=18) + easel(180, 860, 1.2, "#d9ccaa")
    return b


def s20_lise_sitting():
    b = rich_studio() + glow(1000, 260, 700, "#fff4d0", .25) + path("M1200 120 L800 900 L1300 900 L1500 120 Z", "#fff4d0", e=op(.07))
    b += easel(420, 850, 1.55, "#e4d8bc") + chartkov(660, 890, 1.7, -1, rich=True, arm=[(-40, 60), (-100, 30)], arm2=[(-20, 70), (-60, 80)], tilt=-6)
    b += lise(1030, 890, 1.6, -1, sit=True, seat="#7a2a38", arm=[(10, 50), (-10, 80)], arm2=[(0, 50), (-20, 80)])
    b += lady(1380, 890, 1.75, -1, arm=[(-40, 40), (-90, 0)], arm2=[(-10, 80), (-20, 110)])
    return b


def s21_psyche_studio():
    b = rich_studio(False, col="#8e7c64") + rect(0, 0, W, H, "#1a0e18", 0, op(.35)) + glow(520, 380, 700, "#ffcf90", .3)
    b += g(rect(-170, -300, 340, 420, "#e8e0cc", 4) + path("M-60 90 C-70 -60 -40 -130 0 -140 C40 -130 70 -60 60 90 Z", "#e8e4f0") + ell(0, -178, 36, 44, "#e8c8b0") + path("M-40 -190 C-50 -240 50 -240 40 -190 C20 -214 -20 -214 -40 -190 Z", "#c8a060") + path("M-30 -130 C-90 -60 -90 40 -60 90 M30 -130 C90 -60 90 40 60 90", "none", "#c4b8e0", 14), 520, 520, 1.55)
    b += easel(520, 880, 1.8, "#cfc4a6").replace("#cfc4a6", "#00000000") if False else ""
    b += chartkov(1020, 890, 1.75, -1, rich=True, arm=[(-50, 50), (-100, 10)], arm2=[(-20, 70), (-60, 80)], tilt=-4)
    return b


def s22_ladies_see_psyche():
    b = rich_studio() + g(rect(-150, -260, 300, 380, "#e8e0cc", 4) + path("M-52 80 C-60 -50 -34 -110 0 -120 C34 -110 60 -50 52 80 Z", "#e8e4f0") + ell(0, -150, 30, 38, "#e8c8b0") + path("M-34 -160 C-42 -204 42 -204 34 -160 C16 -182 -16 -182 -34 -160 Z", "#c8a060"), 1230, 500, 1.4)
    b += lady(560, 890, 1.75, 1, arm=[(30, 10), (60, -50)], arm2=[(10, 10), (50, -40)]) + lise(800, 890, 1.6, 1, arm=[(30, 30), (50, -20)], arm2=[(10, 40), (30, -10)])
    b += chartkov(1000, 890, 1.65, -1, rich=True, arm=[(0, 60), (10, 100)], arm2=[(0, 70), (-10, 105)], tilt=14)
    return b


def s23_busy_studio():
    b = rich_studio() + easel(420, 850, 1.3, "#d9ccaa") + chartkov(640, 890, 1.65, -1, rich=True, arm=[(-40, 60), (-110, 40)], arm2=[(-20, 70), (-60, 90)], tilt=-8)
    b += man(930, 890, 1.55, -1, coat="#2a3a6a", hair="#3a2a1c", style="short", moust="#3a2a1c", wide=1.2, arm=[(-30, 50), (-40, 10)], arm2=[(10, 70), (30, 100)]) + g(rect(-4, -240, 8, 120, "#9a9a9a") + path("M0 -240 L40 -226 L0 -210 Z", "#c82a2a"), 900, 880, 1.0)
    b += man(1180, 890, 1.55, -1, coat="#4a4a50", hair="#8a8a86", style="bald", wide=1.3, chain=True, arm=[(-30, 70), (-70, 60)], arm2=[(10, 70), (-10, 100)]) + g(rect(-50, -60, 100, 70, "#6a2a2a", 3), 1100, 760, 1.0)
    b += lady(1420, 890, 1.65, -1, dress="#2a5a5a", arm=[(-20, 60), (-30, 100)]) + lady(130, 890, 1.55, 1, dress="#8a4a3a", arm=[(20, 60), (30, 100)])
    b += man(270, 890, 1.4, 1, coat="#3a2a2a", hair="#2a1c18", style="short", sit=True, arm=[(14, 50), (50, 40)])
    return b


def s24_society_dinner():
    b = rect(0, 0, W, 900, "#2a1620") + rect(0, 0, W, 640, "#4a2430") + "".join(rect(x, 0, 12, 640, "#5a2c3a", 0, op(.6)) for x in range(50, W, 120)) + vgrad(0, 640, W, 260, "#4a2e1c", "#180e08")
    b += chandelier(800, 130, 1.4) + table(800, 650, 1200, 190, "#efe8d4")
    b += "".join(plate(x, 690, "#b8602c", .7) + cup(x + 70, 676, .7) for x in (330, 560, 1040, 1270)) + candle(640, 650, 1.1) + candle(960, 650, 1.1)
    b += lady(300, 640, 1.2, 1, dress="#2a6a5a", sit=True, arm=[(10, 40), (40, 60)]) + man(520, 650, 1.2, 1, coat="#2a2a3a", hair="#6a5a4a", style="short", sit=True, arm=[(10, 40), (40, 60)])
    b += lady(1330, 640, 1.2, -1, dress="#7a3a5a", sit=True, arm=[(-10, 40), (-40, 60)]) + man(1120, 650, 1.2, -1, coat="#3a2a2a", hair="#aaa", style="bald", sit=True, arm=[(-10, 40), (-40, 60)])
    b += chartkov(800, 900, 1.65, 1, rich=True, arm=[(40, 20), (100, -40)], arm2=[(10, 70), (30, 90)])
    return b


def s25_praise_press():
    b = rich_studio(True, col="#8a6a52", floor="#4a3220") + rect(0, 0, W, H, "#1a0e08", 0, op(.3))
    b += g(rect(-260, 0, 520, 40, "#3a2216", 6) + rect(-240, 40, 30, 190, "#2e1a10") + rect(210, 40, 30, 190, "#2e1a10"), 600, 700, 1.0)
    b += "".join(rect(380 + i * 70, 676 - (i % 3) * 8, 130, 22, ("#efe9d6", "#e3dcc4")[i % 2], 2) for i in range(5)) + path("M880 560 C920 470 1040 470 1080 560 C1040 520 920 520 880 560 Z", "#4a7a3a") + path("M900 570 C960 540 1000 540 1060 570", "none", "#c8a040", 6)
    b += chartkov(1180, 890, 1.8, -1, rich=True, sit=True, seat="#6a2a38", arm=[(-30, 60), (-80, 30)], arm2=[(-10, 70), (-30, 90)])
    b += g(rect(-60, -90, 120, 160, "#f2ecd8", 3) + "".join(line(-44, -64 + i * 22, 46, -64 + i * 22, "#4a4a4a", 4) for i in range(6)), 1010, 640, 1.0)
    return b


def s26_miser_chests():
    b = rect(0, 0, W, 900, "#0e0a10") + glow(520, 520, 900, "#ffc873", .25) + vgrad(0, 640, W, 260, "#241a1a", "#06040a")
    for x, y in ((220, 780), (1180, 800), (1400, 760)):
        b += g(rect(-120, -110, 240, 110, "#2a2430", 6) + rect(-120, -110, 240, 18, "#3a3040") + rect(-12, -112, 24, 30, "#c8a040") + path("M-110 -110 L-90 -160 L90 -160 L110 -110 Z", "#3a3040") + "".join(rect(-100 + i * 34, -190, 28, 40, ("#c8b878", "#a8c078", "#d8c898")[i % 3], 3) for i in range(6)), x, y, 1.3)
    b += chartkov(700, 890, 1.8, 1, rich=True, coat="#4a2e3a", arm=[(30, 90), (70, 100)], arm2=[(30, 100), (70, 110)], tilt=18) + lamp(940, 800, 1.2, "#8a4a2a")
    b += shadow_figure(1000, 900, 1.6, .5) + vignette_dark(.55)
    return b


def s27_rome_hermit():
    b = vgrad(0, 0, W, 640, "#7ab0d8", "#f2e8c0") + circ(1060, 260, 150, "#d8c8a8") + path("M900 440 L960 340 C1010 260 1110 260 1160 340 L1220 440 Z", "#d8c8a8") + rect(1050, 190, 20, 70, "#d8c8a8") + glow(1060, 280, 420, "#fff0c0", .35)
    b += rect(0, 440, W, 200, "#b8845a") + "".join(cypress(x, 500, 240, "#2f4a34") for x in (840, 1280, 1400))
    b += rect(0, 0, 420, 900, "#6a5a48") + rect(1500, 0, 100, 900, "#6a5a48") + rect(0, 640, W, 260, "#4a3a2c") + rect(0, 0, W, 90, "#6a5a48") + rect(420, 90, 14, 550, "#5a4a3a") + rect(1486, 90, 14, 550, "#5a4a3a")
    b += g(rect(-100, -150, 200, 290, "#e4d8bc", 3) + ell(0, -40, 36, 44, "#dcb898") + path("M-60 130 C-64 40 -34 0 0 -6 C34 0 64 40 60 130 Z", "#5a7aa8"), 210, 330, 1.0) + rect(80, 210, 260, 14, "#caa04a") if False else ""
    b += g(rect(-90, -260, 180, 260, "#e4d8bc", 3) + ell(0, -150, 30, 38, "#dcb898") + path("M-50 -50 C-54 -110 -30 -130 0 -132 C30 -130 54 -110 50 -50 Z", "#5a7aa8"), 210, 560, 1.0)
    b += easel(780, 880, 1.5, "#e8dcc0") + man(1140, 890, 1.65, -1, coat="#4a4a58", hair="#3a2a1c", style="short", wide=.9, arm=[(-40, 60), (-100, 20)], arm2=[(-10, 80), (-40, 100)])
    return b


def s28_academy_hall():
    b = hall("#cfc6a6", "#6a5a46", pillars=True) + chandelier(800, 90, 1.1)
    pic = rect(-230, -300, 460, 600, "#caa04a", 8) + rect(-214, -284, 428, 568, "#d8ecf4") + path("M-214 -284 L214 -284 L214 284 L-214 284 Z", "#dff0f6") + glow(0, -20, 380, "#ffffff", .9) + ell(0, -40, 60, 70, "#f4dcc8") + path("M-100 160 C-110 40 -60 -30 0 -40 C60 -30 110 40 100 160 Z", "#7aa8d8") + path("M-70 -90 C-190 -160 -200 -20 -90 20 M70 -90 C190 -160 200 -20 90 20", "none", "#ffffff", 22)
    b += g(pic, 800, 330, 1.05) + back_crowd(28, 60, 1540, 890, 14, 1.4) + chartkov(800, 900, 1.8, 1, rich=True, arm=[(0, 50), (10, 90)], arm2=[(0, 60), (-10, 95)], tilt=-8)
    return b


def s29_fallen_angel():
    b = poor_studio(False, 3) if False else rect(0, 0, W, 660, "#5a4636") + vgrad(0, 660, W, 240, "#3a2a1e", "#100a06")
    b += glow(540, 380, 700, "#ffcf90", .3) + g(rect(-190, -330, 380, 460, "#d4c8a8", 4) + path("M-60 120 C-80 -30 -40 -120 0 -130 C40 -120 80 -30 60 120 Z", "#2a2a3a") + ell(0, -170, 30, 38, "#c8a888") + path("M-60 -60 C-200 -150 -190 40 -80 80 M60 -60 C200 -150 190 40 80 80", "none", "#1a1a26", 26), 560, 560, 1.4)
    b += "".join(canvas_lean(800 + i * 110, 850 - (i % 2) * 14, 130, 190, ("#5a5a50", "#6a5a48", "#7a6a58")[i % 3], rot=(18, -22, 40)[i % 3]) for i in range(3)) + g(rect(-60, -10, 140, 30, "#4a3a2a", 4), 1300, 880)
    b += chartkov(1180, 890, 1.75, -1, rich=True, arm=[(-50, 50), (-110, 10)], arm2=[(-20, 70), (-50, 90)], tilt=-12, coat="#3a3248") + lamp(1450, 760, 1.1, "#8a4a2a") + vignette_dark(.4)
    return b


def s30_eyes_return():
    b = rich_studio(False, col="#56463a", floor="#2a1a10") + rect(0, 0, W, H, "#0a0408", 0, op(.5))
    b += g(portrait_old(0, 0, 300, 400, True, True), 1160, 100, 1.0)
    b += "".join(path(f"M{x} {y} l{dx} {dy} l{dx2} {dy2} Z", "#d8ccac") for x, y, dx, dy, dx2, dy2 in ((300, 800, 60, 30, -40, 60), (460, 850, 70, -20, 10, 50), (620, 820, -40, 40, 70, 20), (780, 860, 50, 30, -30, 40), (210, 860, 80, 10, 20, 40)))
    b += chartkov(580, 890, 1.8, 1, rich=True, coat="#2a2236", arm=[(40, 20), (90, -40)], arm2=[(30, 60), (60, 110)], tilt=14) + g(canvas_lean(0, 0, 220, 300, "#b8aa88", rot=-30), 800, 800, 1.0)
    b += shadow_figure(1000, 900, 1.3, .45) + vignette_dark(.5)
    return b


def s31_illness_portraits():
    b = rect(0, 0, W, 900, "#120a14") + "".join(g(portrait_old(0, 0, 150, 200, True, True), 30 + (i % 8) * 200, 40 + (i // 8) * 250, 1.0).replace('<g ', f'<g opacity="{.5 + (i % 3) * .2:.1f}" ', 1) for i in range(16))
    b += rect(0, 0, W, H, "#0a0410", 0, op(.35)) + vgrad(0, 640, W, 260, "#241420", "#08040a") + bed_poor(640, 880, 2.0, 1) + glow(640, 700, 500, "#ffcf5a", .12)
    b += chartkov(700, 800, 1.5, -1, sit=True, arm=[(10, 40), (30, 20)], arm2=[(0, 40), (20, 20)], tilt=-18, coat="#d8d4c8").replace('<g ', '<g opacity=".95" ', 1)
    b += man(1250, 890, 1.75, -1, coat="#26262e", hair="#aaa", style="short", beard=("#aaa", 30), arm=[(-30, 60), (-60, 80)], arm2=[(-10, 80), (-20, 110)])
    b += vignette_dark(.5)
    return b

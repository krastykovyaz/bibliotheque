#!/usr/bin/env python3
"""Pictures 01-16 of The Portrait: the picture shop, the portrait, the poor studio, the night, the gold."""
from art_common import *


def day_sky(h=560):
    return vgrad(0, 0, W, h, "#8e9db0", "#d4d0be")


def shop_front(x0=250, x1=1450, top=150, bot=700):
    b = rect(x0, top, x1 - x0, bot - top, "#5a3e2a") + rect(x0 - 24, top - 34, x1 - x0 + 48, 44, "#33241a") + rect(x0, bot - 30, x1 - x0, 30, "#3a2a1e")
    b += rect(x0 + 40, top + 40, x1 - x0 - 80, bot - top - 110, "#2a1e18")
    for i, (kind, xx, yy) in enumerate((("winter", 300, 200), ("red", 470, 220), ("peasant", 640, 190), ("jerusalem", 810, 215), ("winter", 980, 195), ("red", 1150, 215), ("peasant", 1290, 190))):
        b += daub(xx, yy, 130, 170 + (i % 2) * 20, kind, i)
    for i in range(6):
        b += rect(300 + i * 200, 420, 110, 150, ("#e8d8b8", "#d8c8a0", "#cfc0a0")[i % 3], 2) + line(310 + i * 200, 450, 400 + i * 200, 450, "#7a3a2a", 4) + line(310 + i * 200, 480, 390 + i * 200, 480, "#2a3a6a", 4)
    return b


def s01_picture_shop():
    b = day_sky() + street_row(3, 560, 300, cols=("#b8b0a0", "#a8a8a0", "#c0b8a4", "#9fa098")) + vgrad(0, 540, W, 360, "#6a665e", "#3a3630")
    b += shop_front() + rect(0, 700, W, 30, "#2a241e", 0, op(.4))
    b += back_crowd(11, 120, 1500, 880, 9, 1.35) + footman(1230, 880, 1.45, -1, coat="#5a5248", arm=[(10, 70), (40, 50)])
    b += chartkov(430, 880, 1.55, 1, arm=[(10, 70), (-10, 100)], arm2=[(0, 70), (-10, 105)])
    return b


def s02_dealer_pitch():
    b = day_sky() + vgrad(0, 540, W, 360, "#6a665e", "#3a3630") + shop_front(120, 1100, 120, 640)
    b += dealer(1000, 880, 1.75, -1, arm=[(-30, 70), (-70, 20)], arm2=[(-10, 60), (-60, 60)]) + g(daub(0, 0, 230, 280, "winter", 4), 520, 310, 1.0)
    b += chartkov(1380, 880, 1.6, -1, arm=[(10, 70), (-10, 100)], arm2=[(0, 80), (-30, 105)])
    b += g(daub(0, 0, 200, 250, "peasant", 5), 560, 510, 1.0)
    return b


def s03_portrait_found():
    b = vgrad(0, 0, W, H, "#4a3e34", "#1e1814") + rect(0, 700, W, 200, "#2e241c") + glow(800, 380, 700, "#ffcf5a", .16)
    b += "".join(canvas_lean(60 + i * 90, 820 - (i % 3) * 14, 150, 200 + (i * 37) % 80, ("#6a5a48", "#5a4a3a", "#4a4a40")[i % 3], rot=(-14, 6, -4, 10)[i % 4]) for i in range(5))
    b += canvas_lean(1200, 840, 220, 280, "#4a4a58", rot=8) + canvas_lean(1380, 850, 180, 240, "#5a4a3a", rot=-12)
    b += g(portrait_old(0, 0, 330, 440, True, True), 640, 190, 1.0) + dust(3, 40, 100, 800)
    b += chartkov(430, 900, 1.9, 1, arm=[(30, 70), (130, 20)], arm2=[(30, 80), (130, 60)], tilt=-4)
    b += woman_w(1260, 880)
    return b


def woman_w(x, y):
    return grey_woman(x, y, 1.5, -1, col="#7a5a4a", arm=[(-10, 60), (-30, 30)], arm2=[(-10, 70), (-26, 40)], tilt=-8)


def s04_dusk_walk():
    b = vgrad(0, 0, W, 520, "#3a4a7a", "#c8745a", "#f0a860") + moon(1180, 190, 60) + street_row(7, 640, 360, cols=("#8a7a74", "#7a7480", "#8a8078"), lit=.25) + cobbles(640, "#3a3844", "#17151c")
    b += lantern_post(300, 660, 1.2) + lantern_post(1420, 700, 1.3)
    b += path("M0 900 L420 700 L560 720 L220 900 Z", "#0b0a12", e=op(.5))
    b += chartkov(760, 880, 1.7, 1, arm=[(10, 60), (-20, 70)], arm2=[(0, 70), (46, 40)])
    b += '<g transform="rotate(8 940 600)">' + g(portrait_old(0, 0, 160, 220, True, True), 870, 480, 1.0) + '</g>'
    return b


def poor_studio(moonlit=True, seed=2):
    b = rect(0, 0, W, 680, "#4a3c30") + rect(0, 0, W, 90, "#2c2218") + "".join(rect(x, 0, 12, 680, "#3e3228", 0, op(.5)) for x in range(40, W, 110))
    b += vgrad(0, 680, W, 220, "#2e221a", "#120c08") + rect(0, 660, W, 26, "#00000040")
    b += pane(1080, 120, 340, 340, "#8ea4d0" if moonlit else "#a8a6a0", True) + (glow(1250, 290, 700, "#aec4ff", .3) + path("M1080 460 L700 900 L1100 900 L1420 460 Z", "#aec4ff", e=op(.1)) if moonlit else "")
    b += "".join(canvas_lean(80 + i * 130, 700 - (i % 2) * 8, 120, 160 + (i * 41) % 60, ("#5a5a50", "#6a5a48", "#4a5258")[i % 3], rot=(-3, 4, -6)[i % 3]) for i in range(4))
    b += rect(560, 150, 420, 14, "#2a1e16") + plaster_hand(620, 150, 1.0) + bust(780, 150, .55) + plaster_hand(900, 150, 1.0)
    return b


def s05_studio_nikita():
    b = poor_studio(True) + sofa_poor(1150, 790, 1.6, 1) + easel(520, 820, 1.2)
    b += g(portrait_old(0, 0, 200, 270, True, True), 600, 470, 1.0) if False else ""
    b += g(portrait_old(0, 0, 180, 250, True, True), 930, 430, 1.0)
    b += chartkov(1280, 880, 1.65, -1, sit=True, seat="#3a2a1e", arm=[(10, 60), (-30, 80)], arm2=[(0, 60), (-20, 80)]) if False else ""
    b += chartkov(1180, 870, 1.55, 1, sit=True, arm=[(14, 60), (60, 80)], arm2=[(0, 60), (30, 100)])
    b += nikita(480, 880, 1.6, 1, arm=[(10, 70), (60, 60)], arm2=[(0, 70), (30, 70)]) + rect(0, 0, W, H, "#000", 0, op(.15))
    return b


def s06_professor_warns():
    b = rect(0, 0, W, 640, "#7e6e58") + vgrad(0, 640, W, 260, "#5a4a38", "#22180e") + "".join(rect(x, 80, 20, 560, "#6a5a48", 0, op(.5)) for x in range(70, W, 160))
    b += rect(80, 170, 380, 14, "#3a2a1c") + bust(150, 170, .8) + plaster_hand(290, 170, 1.1) + bust(400, 170, .7, "#e0d8c4")
    b += rect(1020, 160, 420, 300, "#2e3a30") + rect(1030, 170, 400, 280, "#3a4a3c") + glow(1240, 300, 400, "#ffe8a0", .2)
    b += easel(1190, 840, 1.4, "#d8c9a4") + professor(560, 880, 1.7, 1, arm=[(40, 70), (110, 20)], arm2=[(0, 80), (20, 110)])
    b += chartkov(900, 880, 1.55, -1, arm=[(10, 70), (-10, 100)], arm2=[(0, 70), (-10, 105)], tilt=6) + glow(800, 400, 600, "#ffd890", .18)
    return b


def s07_envy_rich_painter():
    b = poor_studio(False) + rect(0, 0, 800, 900, "#000", 0, op(.15))
    b += easel(300, 820, 1.2, "#cfc4a6") + chartkov(560, 880, 1.5, -1, sit=True, arm=[(14, 60), (-30, 70)], arm2=[(0, 60), (-20, 90)])
    b += ell(1130, 400, 420, 300, "#f4e2b8", op(.18)) + ell(1130, 400, 380, 265, "#1c1a30", op(.85))
    b += hall("#7a6a8a", "#4a3a3a", pillars=False, fy=470).replace('rect(0,', 'rect(0,') if False else ""
    b += g(rect(-300, -240, 600, 480, "#3a2e50", 40) + glow(0, -60, 340, "#ffd890", .35) + coin_heap(0, 170, .8, 380) + man(-170, 190, 1.0, 1, coat="#7a2a4a", hair="#1c1416", style="short", wide=1.1, chain=True)
           + woman(150, 190, .9, -1, dress="#2a6a5a", hair="#6a4a2a", style="bun"), 1130, 360, .78)
    b += path("M780 520 C860 560 900 560 960 530", "none", "#f4e2b8", 4, op(.5))
    return b


def s08_face_in_moonlight():
    b = poor_studio(True) + rect(0, 0, W, H, "#06040c", 0, op(.4))
    b += canvas_lean(560, 820, 300, 480, "#4a4a58", rot=0) + eyes_pair(710, 470, 1.5)
    b += g(path("M-90 150 C-96 0 -60 -100 0 -100 C60 -100 96 0 90 150 Z", "#a97848") + path("M-110 -20 C-100 -130 100 -130 110 -20 C80 -70 -80 -70 -110 -20 Z", "#241410") + path("M-80 40 L-30 50 M30 50 L80 40", "none", "#1a0e0a", 12) + path("M-34 120 L34 124", "none", "#3a1c14", 8), 710, 540, 1.35).replace('<g ', '<g opacity=".92" ', 1)
    b += eyes_pair(710, 500, 1.5)
    b += chartkov(1180, 880, 1.7, -1, arm=[(-30, 60), (-60, 30)], arm2=[(-10, 70), (-50, 50)], tilt=-10) + vignette_dark(.5)
    return b


def s09_fear_corner():
    b = poor_studio(True) + rect(0, 0, W, H, "#06040c", 0, op(.35))
    b += g(portrait_old(0, 0, 300, 400, True, True), 800, 150, 1.0) + chartkov(260, 880, 1.6, 1, sit=True, arm=[(30, 40), (60, 20)], arm2=[(20, 40), (50, 30)], tilt=-8)
    b += path("M300 900 L880 520 L1020 560 L520 900 Z", "#aec4ff", e=op(.07)) + glow(950, 330, 500, "#ffcf5a", .22) + vignette_dark(.5)
    return b


def s10_dream_old_man():
    b = rect(0, 0, W, 900, "#120c14") + glow(1150, 340, 700, "#ffcf5a", .18) + vgrad(0, 640, W, 260, "#22161a", "#0a060a")
    b += rect(1010, 120, 320, 440, "#241a10") + rect(1030, 140, 280, 400, "#0c0608") + "".join(rect(x, 140, 14, 400, "#00000070") for x in (1100, 1200))
    b += bed_poor(330, 840, 1.5, 1) + g(screen(0, 0, 1.0, "#3a2a34"), 640, 820)
    b += moneylender(960, 840, 1.6, -1, arm=[(-40, 70), (-90, 120)], arm2=[(-20, 80), (-40, 130)])
    b += gold_roll(520, 860, 1.0, -8) + gold_roll(640, 880, .9, 12) + gold_roll(780, 870, 1.0, 3) + glow(650, 860, 420, "#ffd870", .35)
    b += chartkov(260, 700, 1.0, 1, sit=True, arm=[(10, 40), (30, 20)], arm2=[(0, 40), (20, 20)]) if False else ""
    b += vignette_dark(.5)
    return b


def s11_dream_lips():
    b = rect(0, 0, W, 900, "#0c080e") + glow(800, 430, 900, "#ffcf5a", .25)
    b += g(portrait_old(0, 0, 440, 580, True, True), 680, 120, 1.0) + path("M0 900 L0 640 C300 560 560 600 700 700 L700 900 Z", "#05030a") + path("M1600 900 L1600 600 C1300 560 1060 640 900 740 L900 900 Z", "#05030a")
    b += path("M860 560 C920 600 980 600 1040 560", "none", "#1a0c10", 12) + ell(950, 570, 40, 12, "#2a1010", op(.7))
    b += chartkov(330, 900, 1.9, 1, arm=[(10, 60), (30, 10)], arm2=[(0, 70), (20, 20)], tilt=-12).replace('<g ', '<g opacity=".95" ', 1) + vignette_dark(.55)
    b += g(rect(-170, -20, 340, 70, "#e8e4da", 6) + path("M-170 20 C-220 80 -100 120 -60 60 Z", "#d8d4c8"), 1200, 880, 1.0, 1, '')
    return b


def s12_night_window():
    b = starfield(5, 80, 640, "#0c1030", "#242a54") + moon(1020, 220, 76) + "".join(ell(x, y, 220, 36, "#2a3058", op(.8)) for x, y in ((300, 260), (700, 340), (1300, 180)))
    b += path("M0 900 L0 560 L200 520 L200 470 L300 470 L300 520 L520 560 L640 500 L760 500 L760 560 L1000 600 L1200 540 L1200 480 L1300 480 L1300 540 L1600 580 L1600 900 Z", "#0e0e1e")
    b += "".join(rect(x, y, 26, 34, "#ffcf7a") for x, y in ((240, 560), (380, 600), (800, 600), (1060, 640), (1320, 620))) + glow(900, 640, 220, "#ffc873", .22)
    b += rect(0, 0, 260, H, "#241a12") + rect(1400, 0, 200, H, "#241a12") + rect(0, 0, W, 90, "#241a12") + rect(0, 760, W, 140, "#241a12") + rect(250, 80, 12, 700, "#2a1e16") + rect(1390, 80, 12, 700, "#2a1e16")
    b += chartkov(1180, 900, 1.9, -1, arm=[(-20, 30), (-100, -40)], arm2=[(0, 60), (-30, 90)], tilt=-6) if False else ""
    b += g(chartkov(0, 0, 1, 1, arm=[(30, 40), (120, -50)], arm2=[(10, 60), (80, 10)], tilt=6), 520, 960, 2.0)
    return b


def s13_morning_after():
    b = poor_studio(False) + rect(0, 0, W, H, "#7a7a80", 0, op(.2))
    b += g(portrait_old(0, 0, 280, 380, True, False), 780, 160, 1.0) + g(rect(-120, -10, 240, 60, "#eee9dc", 6), 600, 840, 1.0)
    b += chartkov(430, 880, 1.7, 1, sit=True, arm=[(30, 20), (50, -20)], arm2=[(20, 30), (40, -10)], tilt=14) + sofa_poor(430, 880, 1.8, 1).replace('<g ', '<g opacity="0" ', 1)
    b += ell(1100, 320, 300, 200, "#1c1a30", op(.75)) + gold_roll(1050, 330, 1.1, -10) + gold_roll(1180, 300, 1.0, 12) + gold_roll(1110, 400, 1.0, 4) + glow(1120, 340, 300, "#ffd870", .45)
    return b


def s14_landlord_quarter():
    b = poor_studio(False) + "".join(canvas_lean(300 + i * 150, 830, 130, 170, ("#5a5a50", "#6a5a48")[i % 2], rot=(-5, 5)[i % 2]) for i in range(2))
    b += g(portrait_old(0, 0, 220, 300, True, True), 1220, 220, 1.0)
    b += landlord(700, 890, 1.6, 1, arm=[(30, 70), (70, 60)], arm2=[(-10, 80), (-20, 110)]) + officer(1000, 890, 1.65, -1, arm=[(-20, 80), (-40, 110)], arm2=[(-10, 70), (-30, 100)])
    b += chartkov(330, 890, 1.55, 1, arm=[(-4, 70), (10, 100)], arm2=[(0, 70), (10, 104)], tilt=-5)
    return b


def s15_roll_falls():
    b = poor_studio(False) + rect(0, 0, W, H, "#1a1006", 0, op(.3))
    b += g(rect(-170, -230, 340, 460, "#7a5a2a", 8) + rect(-150, -210, 300, 420, "#caa04a", 4) + rect(-130, -190, 260, 380, "#1c1210") + path("M-170 -110 L-90 -140 L-120 -60 Z", "#241a10") + path("M170 -40 L120 40 L170 90 Z", "#241a10"), 800, 420, 1.2)
    b += g(portrait_old(0, 0, 220, 300, True, True), 700, 280, 1.0)
    b += gold_roll(900, 800, 1.6, 8) + glow(900, 800, 420, "#ffd870", .55) + chartkov(1180, 890, 1.75, -1, arm=[(-30, 90), (-80, 130)], arm2=[(-20, 90), (-60, 150)], tilt=16)
    b += officer(430, 890, 1.6, 1, arm=[(30, 50), (110, 10)], arm2=[(0, 80), (20, 110)])
    return b


def s16_gold_table():
    b = rect(0, 0, W, 900, "#1e1610") + glow(800, 640, 900, "#ffd870", .3) + g(portrait_old(0, 0, 280, 380, True, True), 1180, 120, 1.0)
    b += g(rect(-420, -30, 840, 40, "#4a2e1c", 6) + rect(-380, 10, 30, 250, "#3a2216") + rect(350, 10, 30, 250, "#3a2216"), 700, 700, 1.0)
    b += coin_heap(700, 700, 1.9, 420) + gold_roll(420, 690, 1.0, 4) + gold_roll(1000, 690, 1.0, -6)
    b += chartkov(260, 890, 1.7, 1, arm=[(30, 90), (110, 60)], arm2=[(40, 100), (130, 90)], tilt=8) + vignette_dark(.5)
    return b

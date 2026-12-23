#!/usr/bin/env python3
"""Pictures 32-49 of The Portrait: the auction, Kolomna and the moneylender, the father's story, the monastery."""
from art_common import *


def clutter(seed, x0, x1, y):
    """Vases, chairs, a sphinx-footed table and pictures piled up as at an auction."""
    r = R(seed)
    b = ""
    for _ in range(7):
        cx = r.uniform(x0, x1)
        b += g(path("M-20 0 C-40 -50 -20 -80 -10 -100 L10 -100 C20 -80 40 -50 20 0 Z", r.choice(["#c8d8e0", "#d8c8a0", "#a8b8d0"])) + rect(-14, -112, 28, 14, "#c8a040", 3), cx, y, r.uniform(.9, 1.5))
    for _ in range(4):
        cx = r.uniform(x0, x1)
        b += canvas_lean(cx, y + 20, r.uniform(110, 170), r.uniform(150, 220), r.choice(["#6a5a48", "#4a5a58", "#7a5a5a"]), rot=r.uniform(-12, 12))
    return b


def s32_auction_hall():
    b = hall("#a89e84", "#5a4a38", pillars=True) + rect(0, 0, W, H, "#0c0810", 0, op(.25)) + chandelier(800, 90, 1.2)
    b += "".join(pane(x, 130, 100, 260, "#8a96a8", True) for x in (230, 700, 1160)) + clutter(32, 60, 1540, 700)
    b += g(rect(-120, -140, 240, 140, "#4a2e1c", 6) + rect(-100, -150, 200, 14, "#6a4a2c"), 800, 600, .9) + man(800, 580, 1.0, 1, coat="#3a2a2a", hair="#aaa", style="bald", arm=[(30, 40), (60, 0)], arm2=[(0, 60), (10, 90)]) + g(rect(-4, -60, 8, 60, "#8a6a3a") + rect(-18, -70, 36, 18, "#6a4a2a", 3), 880, 450, 1.0)
    b += back_crowd(32, 40, 1560, 890, 16, 1.5)
    return b


def s33_auction_portrait():
    b = hall("#a89e84", "#4a3a2c", pillars=False) + rect(0, 0, W, H, "#0c0810", 0, op(.3)) + glow(800, 420, 900, "#ffcf5a", .2)
    b += g(portrait_old(0, 0, 360, 480, True, True), 620, 170, 1.0) + g(rect(-20, 0, 40, 220, "#3a2616") + rect(-120, 200, 240, 24, "#3a2616"), 800, 670, 1.0)
    b += man(240, 890, 1.7, 1, coat="#2a2a46", hair="#bcbcb8", style="short", wide=1.15, chain=True, arm=[(30, 40), (60, -50)], arm2=[(10, 70), (20, 100)]) + man(1380, 890, 1.7, -1, coat="#3a2a38", hair="#4a3a2a", style="short", moust="#4a3a2a", arm=[(-30, 40), (-70, -40)], arm2=[(-10, 70), (-20, 100)])
    b += back_crowd(33, 380, 1220, 900, 8, 1.55) + vignette_dark(.5)
    return b


def s34_artist_b_speaks():
    b = hall("#a89e84", "#4a3a2c", pillars=True) + chandelier(800, 90, 1.1)
    b += back_crowd(34, 40, 540, 900, 5, 1.55) + back_crowd(35, 1080, 1560, 900, 5, 1.55)
    b += painter_b(800, 900, 1.95, 1, arm=[(30, 40), (70, -60)], arm2=[(10, 70), (20, 100)]) + glow(800, 520, 520, "#fff0c8", .22)
    b += g(portrait_old(0, 0, 150, 200, True, False), 1170, 170, 1.0)
    return b


def s35_kolomna_street():
    b = vgrad(0, 0, W, 640, "#8a8e92", "#c8c4b8") + rect(0, 0, W, H, "#a0a0a0", 0, op(.15))
    b += "".join(facade(x, 300, 200 + (x % 3) * 30, c, 2, .1, int(x), "#4a4040", 640) for x, c in ((20, "#9a9488"), (360, "#a8a090"), (700, "#8f9084"), (1040, "#a09a8c"), (1380, "#948e82"))) + cobbles(640, "#6a6862", "#3a3834")
    b += grey_man(500, 860, 1.5, 1, arm=[(14, 70), (10, 104)]) + grey_woman(780, 860, 1.5, -1, arm=[(0, 60), (-10, 100)]) + grey_man(1100, 870, 1.4, -1, col="#4a4a50", arm=[(0, 70), (-10, 105)])
    b += horse(1500, 760, .7, -1, col="#5a4a3a") + g(rect(-90, -80, 180, 70, "#4a3a2a", 8) + circ(-50, -4, 28, "#2a2420") + circ(50, -4, 28, "#2a2420"), 1330, 760, 1.0) if False else ""
    b += rect(0, 0, W, 900, "#c0c0c0", 0, op(.12))
    return b


def s36_kolomna_rooms():
    b = rect(0, 0, W, 660, "#6e6652") + "".join(rect(x, 0, 12, 660, "#5e5642", 0, op(.6)) for x in range(40, W, 100)) + vgrad(0, 660, W, 240, "#3e3226", "#14100a")
    b += pane(1100, 110, 300, 300, "#9aa0a8", True) + g(circ(0, -60, 70, "#e8e2cc") + circ(0, -60, 60, "#f4efe0") + line(0, -60, 0, -100, "#2a2a2a", 5) + line(0, -60, 30, -50, "#2a2a2a", 5) + line(0, -10, 0, 80, "#8a6a3a", 4) + circ(0, 94, 14, "#c8a040"), 300, 230, 1.5)
    b += g(rect(-200, 0, 400, 30, "#4a3020", 6) + rect(-180, 30, 24, 170, "#3a2418") + rect(156, 30, 24, 170, "#3a2418"), 760, 690, 1.0) + samovar(820, 690, .8) + cup(660, 686, 1.0) + lamp(960, 690, .9, "#8a5a3a")
    b += grey_woman(560, 890, 1.65, 1, col="#58585e", sit=True, seat="#4a3020", arm=[(20, 50), (60, 60)]) + woman(1100, 890, 1.3, -1, dress="#8a8a9a", hair="#6a5a4a", style="bun", arm=[(-10, 60), (-14, 100)], arm2=[(0, 60), (4, 100)])
    b += g(ell(0, -30, 44, 24, "#a89070") + circ(40, -46, 22, "#7a6648") + path("M44 -52 L62 -42 L44 -38 Z", "#4a3a28") + circ(46, -50, 3, INK) + "".join(rect(a, -20, 10, 22, "#a89070", 3) for a in (-28, -8, 14, 28)), 1300, 890, 1.6, -1)
    return b


def s37_moneylender_house():
    b = starfield(37, 60, 600, "#0a0c1e", "#2a2840") + moon(300, 160, 60)
    b += rect(0, 620, W, 280, "#1c1a22") + vgrad(0, 620, W, 280, "#34303c", "#0c0a10")
    b += g(rect(-330, -420, 660, 420, "#4a4650") + "".join(rect(-300 + (i % 3) * 210, -380 + (i // 3) * 190, 150 + (i % 2) * 20, 130, "#1a1a22", 3) + rect(-296 + (i % 3) * 210, -376 + (i // 3) * 190, 70, 126, "#3a3640") for i in range(6)) + rect(-60, -200, 120, 200, "#14121a", 6) + "".join(line(-60, -200 + i * 40, 60, -200 + i * 40, "#5a566a", 3) for i in range(5)), 800, 690, 1.0)
    b += glow(800, 520, 500, "#ffcf5a", .1) + lantern_post(220, 760, 1.3) + moneylender(1060, 890, 1.55, -1, arm=[(-10, 80), (-20, 120)], arm2=[(10, 80), (20, 120)])
    b += landau_small(1340, 880) + vignette_dark(.45)
    return b


def landau_small(x, y):
    b = rect(-130, -120, 260, 70, "#2a1c1c", 14) + path("M-90 -120 L-60 -200 L70 -200 L100 -120 Z", "#1c1216") + rect(-40, -190, 80, 66, "#e8d8b0", 6) + ell(0, -160, 18, 24, "#e8c8b0") + path("M-16 -176 C-14 -200 14 -200 16 -176 Z", "#4a2a3a")
    b += "".join(circ(cx, -34, 40, "#17121a") + circ(cx, -34, 28, "#7a5a34") for cx in (-80, 90))
    return g(b, x, y, 1.1)


def s38_empress_court():
    b = hall("#d8c8a0", "#7a5a46", pillars=True) + chandelier(800, 80, 1.3) + rect(560, 560, 480, 50, "#7a2230") + rect(600, 520, 400, 44, "#8a2a3a") + glow(800, 400, 600, "#ffe8a0", .25)
    b += woman(800, 520, 1.45, 1, dress="#2e5a9a", hair="#d8c8b0", style="bun", wide=1.7, arm=[(40, 40), (90, 0)], arm2=[(-4, 60), (-14, 100)]) + g(path("M-30 0 L-22 -26 L-10 -10 L0 -34 L10 -10 L22 -26 L30 0 Z", "#e8b838"), 805, 150, 1.0)
    b += back_crowd(38, 40, 520, 890, 4, 1.6) + back_crowd(39, 1080, 1560, 890, 4, 1.6) + g(path("M0 0 L10 -40 L-10 -40 Z", "#c8a040"), 800, 100)
    return b


def s39_wedding_beauty():
    b = hall("#e0d0b0", "#8a6a4a", pillars=True) + chandelier(500, 100, 1.2) + chandelier(1100, 100, 1.2) + glow(800, 500, 900, "#ffd890", .25)
    b += back_crowd(40, 40, 420, 890, 4, 1.5) + back_crowd(41, 1180, 1560, 890, 4, 1.5)
    b += man(690, 890, 1.75, 1, coat="#2a3a6a", hair="#d8b878", style="short", wide=1.0, arm=[(30, 60), (70, 40)], arm2=[(0, 70), (10, 100)]) + woman(940, 890, 1.7, -1, dress="#f0e8dc", hair="#3a2a1c", style="bun", wide=1.5, arm=[(-30, 60), (-70, 40)], arm2=[(-10, 70), (-14, 100)])
    b += shadow_figure(1380, 900, 1.5, .5) + vignette_dark(.35)
    return b


def s40_pedestrian_dread():
    b = starfield(40, 50, 560, "#0a0c1e", "#2a2c48") + street_row(40, 640, 340, cols=("#4a4658", "#3e3a4c", "#52505e"), lit=.1) + cobbles(640, "#34323c", "#0e0c12")
    b += lantern_post(1250, 700, 1.3) + glow(1250, 700, 500, "#ffc873", .18)
    b += moneylender(1000, 880, 1.8, 1, arm=[(10, 80), (20, 120)], arm2=[(-10, 80), (-20, 120)])
    b += father(430, 890, 1.75, 1, arm=[(-4, 80), (-10, 110)], arm2=[(0, 70), (-14, 105)], tilt=-8) + grey_man(150, 870, 1.5, 1, col="#4a4a50", arm=[(-20, 60), (-30, 40)], tilt=-12)
    return b


def s41_father_church_painting():
    b = rect(0, 0, W, 640, "#b4a584") + vgrad(0, 640, W, 260, "#6a5a40", "#2a2014") + pane(1160, 90, 300, 380, "#f6ecc8", True) + path("M1160 470 L700 900 L1100 900 L1460 470 Z", "#fff4c8", e=op(.12)) + glow(1310, 280, 600, "#fff0b0", .28)
    pic = rect(-200, -330, 400, 600, "#caa04a", 6) + rect(-186, -316, 372, 572, "#2c3a6a") + circ(0, -150, 112, "#f2d070", op(.4)) + ell(0, -150, 50, 60, "#dcb898") + path("M-90 240 C-100 20 -50 -70 0 -80 C50 -70 100 20 90 240 Z", "#8a1c2a") + circ(0, -150, 80, "none", 'stroke="#f2d070" stroke-width="8"')
    b += g(pic, 540, 590, 1.0) + father(900, 890, 1.75, -1, arm=[(-40, 50), (-120, -10)], arm2=[(-10, 70), (-30, 90)]) + g(rect(-60, -30, 130, 22, "#4a3a2a", 4), 1050, 820)
    return b


def s42_moneylender_sits():
    b = rect(0, 0, W, 900, "#0e0a0e") + path("M600 0 L1000 0 L900 700 L700 700 Z", "#ffcf90", e=op(.1)) + glow(800, 120, 600, "#ffe0a0", .22) + vgrad(0, 640, W, 260, "#2a1c1a", "#08040a")
    b += g(rect(-60, -220, 120, 30, "#3a2a1a") + rect(-50, -190, 20, 190, "#3a2a1a") + rect(30, -190, 20, 190, "#3a2a1a"), 1080, 780, 1.0) if False else ""
    b += g(rect(-70, -120, 140, 30, "#3a2616", 4) + rect(-60, -92, 14, 92, "#3a2616") + rect(46, -92, 14, 92, "#3a2616") + rect(-70, -250, 16, 140, "#3a2616", 4), 1000, 800, 1.5, -1)
    b += moneylender(1000, 800, 1.55, -1, sit=True, arm=[(-40, 70), (-70, 100)], arm2=[(10, 80), (20, 100)])
    b += g(portrait_old(0, 0, 220, 300, True, True), 300, 330, 1.0) + g(line(-60, 0, -10, -280, "#3a2616", 10) + line(60, 0, 10, -280, "#3a2616", 10), 410, 900, 1.0)
    b += father(210, 890, 1.65, 1, arm=[(40, 40), (110, 10)], arm2=[(10, 80), (40, 100)], tilt=-8) + vignette_dark(.55)
    return b


def saint(x, y, s=1.0, eyes=True):
    b = circ(0, -170, 64, "#f2d070", op(.5)) + ell(0, -170, 36, 44, "#dcb898") + path("M-60 0 C-64 -70 -34 -120 0 -126 C34 -120 64 -70 60 0 Z", "#2a4a8a") + path("M-24 -60 L24 -60", "none", "#caa04a", 8)
    if eyes:
        b += glow(-12, -176, 40, GLOWY, .9) + glow(14, -176, 40, GLOWY, .9) + circ(-12, -176, 5, "#ffd870") + circ(14, -176, 5, "#ffd870")
    return g(b, x, y, s)


def s43_rival_pupil_church():
    b = hall("#cfc6a6", "#5a4a38", pillars=False, fy=660) + rect(0, 0, W, H, "#0c0810", 0, op(.2))
    pic = rect(-300, -300, 600, 520, "#caa04a", 6) + rect(-286, -286, 572, 492, "#1a2a5a") + "".join(saint(-170 + i * 170, 190, 1.2) for i in range(3)) + glow(0, -90, 460, GLOWY, .1)
    b += g(pic, 800, 440, 1.2)
    b += abbot(300, 890, 1.75, 1, arm=[(30, 40), (90, 0)], arm2=[(0, 80), (10, 110)]) + man(120, 890, 1.65, 1, coat="#3a3a4a", hair="#bbb", style="bald", chain=True, wide=1.2, arm=[(10, 60), (20, 100)])
    b += man(1440, 890, 1.65, -1, coat="#2a2a3a", hair="#7a7a78", style="short", beard=("#7a7a78", 40), arm=[(-10, 60), (-20, 100)]) + painter_b(1250, 890, 1.6, -1, coat="#5a4a3a", arm=[(-4, 70), (-8, 104)])
    b += father(560, 890, 1.8, 1, arm=[(30, 20), (90, -60)], arm2=[(20, 40), (50, 0)], tilt=10) + vignette_dark(.35)
    return b


def s44_friend_fire():
    b = rect(0, 0, W, 660, "#4e382a") + vgrad(0, 660, W, 240, "#3a2616", "#120a06") + rect(1000, 200, 440, 520, "#2a1c16", 6) + rect(1040, 330, 360, 390, "#0e0806") + glow(1220, 600, 700, "#ff8a2a", .55)
    b += g(path("M-120 0 C-130 -90 -60 -130 -40 -230 C-20 -150 30 -190 50 -100 C70 -150 120 -80 120 0 Z", "#ff9a2a") + path("M-70 0 C-80 -50 -30 -80 -10 -140 C10 -80 50 -60 60 0 Z", "#ffe070"), 1220, 720, 1.2)
    b += g(portrait_old(0, 0, 200, 270, True, True), 500, 150, 1.0).replace('<g ', '<g opacity="0" ', 1)
    b += father(830, 890, 1.8, 1, arm=[(30, 20), (50, -80)], arm2=[(40, 40), (70, -50)], tilt=8) + g(portrait_old(0, 0, 190, 250, True, True), 800, 290, 1.0) if False else ""
    b += father(640, 890, 1.8, 1, arm=[(30, 20), (70, -90)], arm2=[(40, 40), (80, -80)], tilt=8) + g(portrait_old(0, 0, 190, 250, True, True), 780, 260, 1.0)
    b += friend(430, 890, 1.7, 1, arm=[(40, 20), (100, -30)], arm2=[(20, 60), (60, 10)], tilt=-8)
    return b


def s45_friend_tells():
    b = rect(0, 0, W, 660, "#7a6a52") + vgrad(0, 660, W, 240, "#4a3a28", "#1a120a") + pane(100, 120, 300, 340, "#a8b4c0", True) + glow(800, 400, 700, "#ffc873", .18)
    b += ell(1130, 330, 300, 230, "#1c1a30", op(.7)) + g(portrait_old(0, 0, 180, 240, True, True), 1040, 210, 1.0) + path("M1100 540 L1030 640", "none", "#1c1a30", 18, op(.6))
    b += friend(520, 890, 1.75, 1, arm=[(40, 30), (110, -20)], arm2=[(10, 70), (60, 60)], tilt=-8) + father(840, 890, 1.75, -1, arm=[(-4, 80), (-10, 110)], arm2=[(0, 70), (-14, 105)], tilt=6)
    return b


def s46_monk_wilderness():
    b = vgrad(0, 0, W, 620, "#2a2a58", "#d8846a", "#f6d890") + circ(1180, 430, 100, "#ffe8a0") + glow(1180, 430, 560, "#ffd890", .5)
    b += path("M0 560 C300 470 600 540 900 480 C1200 430 1450 500 1600 460 L1600 900 L0 900 Z", "#2e3a2a") + path("M0 700 C400 640 900 700 1600 640 L1600 900 L0 900 Z", "#1c2a1c")
    b += "".join(path(f"M{x} 720 l-6 -{h} l12 0 Z", "#0e1a12") + path(f"M{x-34} {720-h*.5:.0f} L{x} {720-h-60} L{x+34} {720-h*.5:.0f} Z", "#16281a") for x, h in ((90, 240), (230, 300), (1380, 260), (1500, 320), (40, 180)))
    b += g(path("M-180 0 L-120 -190 L0 -250 L120 -190 L180 0 Z", "#4a3220") + "".join(line(-150 + i * 40, 0, -100 + i * 25, -200, "#2a1c10", 6) for i in range(8)) + path("M-30 0 L-30 -110 L40 -110 L40 0 Z", "#0c0806"), 420, 800, 1.0)
    b += "".join(ell(x, 880, w, 20, "#5a5a58") for x, w in ((760, 50), (900, 70), (1040, 40))) + father(1180, 890, 1.8, 1, monk=True, arm=[(40, -40), (60, -130)], arm2=[(-20, -30), (-40, -120)], tilt=-4)
    return b


def s47_son_meets_father():
    b = vgrad(0, 0, W, 600, "#9ac0e0", "#f2e8c8") + hill(520, "#6a8a5a", 47, 20) + rect(0, 560, W, 340, "#b8a882") + rect(1000, 160, 600, 480, "#e4dcc4") + path("M980 170 L1300 40 L1620 170 Z", "#7a2a2a") + rect(1240, 300, 120, 340, "#3a2a1c", 6) + circ(1300, 120, 18, "#e8b838") + line(1300, 100, 1300, 70, "#e8b838", 6)
    b += glow(900, 480, 600, "#fff4d0", .35)
    b += father(900, 890, 1.85, -1, monk=True, arm=[(-30, 50), (-90, 20)], arm2=[(-10, 70), (-30, 100)]) + painter_b(440, 890, 1.75, 1, arm=[(10, 70), (40, 100)], arm2=[(0, 70), (20, 100)], tilt=16)
    b += g(path("M0 0 L14 0 L14 40 L7 54 L0 40 Z", "#e8b838") + path("M0 -30 L14 -30 L14 0 L0 0 Z", "#8a2a2a"), 470, 580, 1.2)
    return b


def s48_father_confides():
    b = rect(0, 0, W, 660, "#3a2a1e") + vgrad(0, 660, W, 240, "#2a1c12", "#0c0806") + "".join(rect(x, 0, 16, 660, "#2a1c12", 0, op(.6)) for x in range(30, W, 130))
    b += g(rect(-130, -320, 260, 340, "#caa04a", 6) + rect(-114, -304, 228, 308, "#1c2a50") + circ(0, -190, 70, "#f2d070", op(.45)) + ell(0, -190, 30, 38, "#dcb898") + path("M-56 -40 C-60 -110 -30 -140 0 -144 C30 -140 60 -110 56 -40 Z", "#8a1c2a"), 1300, 470, 1.0) + candle(1300, 640, 1.2) + glow(1300, 620, 380, "#ffc873", .35)
    b += g(rect(-150, 0, 300, 24, "#3a2616", 6) + rect(-130, 24, 20, 130, "#2e1c10") + rect(110, 24, 20, 130, "#2e1c10"), 900, 740, 1.0)
    b += father(700, 890, 1.85, 1, monk=True, arm=[(40, 50), (100, 20)], arm2=[(10, 80), (40, 100)], tilt=-6) + painter_b(1080, 890, 1.7, -1, arm=[(-4, 70), (-8, 104)], arm2=[(0, 70), (-10, 104)], tilt=-6)
    b += path("M300 0 C380 120 280 220 420 300 L900 300 L900 0 Z", "#05030a", e=op(.35)) + vignette_dark(.5)
    return b


def s49_portrait_gone():
    b = hall("#a89e84", "#4a3a2c", pillars=True) + rect(0, 0, W, H, "#0c0810", 0, op(.25)) + chandelier(800, 90, 1.1)
    b += rect(600, 170, 400, 520, "#c8be9e") + rect(590, 160, 420, 540, "none", 0, 'stroke="#8a806a" stroke-width="6" stroke-dasharray="14 10"') + glow(800, 440, 260, "#ffcf5a", .12) + eyes_pair(800, 410, .9, "#ffcf5a").replace('<g ', '<g opacity=".28" ', 1)
    b += back_crowd(49, 20, 560, 900, 5, 1.6) + back_crowd(50, 1040, 1580, 900, 5, 1.6) + painter_b(800, 920, 1.9, 1, arm=[(30, 40), (80, -30)], arm2=[(10, 70), (20, 100)]) + vignette_dark(.4)
    return b

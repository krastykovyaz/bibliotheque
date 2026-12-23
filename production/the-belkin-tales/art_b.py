"""Pictures of The Blizzard and The Undertaker."""
from cast import *


def pines(seed, y, n=9, x0=0, x1=W, hmin=300, hmax=480, col=("#1f3a30", "#2a4a3c", "#183028"), snow=False):
    r = R(seed)
    out = ""
    for _ in range(n):
        x, h = r.uniform(x0, x1), r.uniform(hmin, hmax)
        c = r.choice(col)
        out += rect(x - 8, y - 40, 16, 40, "#2a1c14") + "".join(path(f"M{x-h*.22*(1-k*.2):.0f} {y-40-k*h*.22:.0f} L{x:.0f} {y-40-k*h*.22-h*.3:.0f} L{x+h*.22*(1-k*.2):.0f} {y-40-k*h*.22:.0f} Z", c) for k in range(4))
        if snow:
            out += path(f"M{x-h*.1:.0f} {y-40-h*.5:.0f} L{x:.0f} {y-40-h*.88:.0f} L{x+h*.1:.0f} {y-40-h*.5:.0f} Z", "#e8eef6", e=op(.7))
    return out


def sleigh(x, y, s=1.0, flip=1, col="#6a3a2a"):
    b = path("M-120 -40 L120 -40 C150 -40 150 -80 120 -86 L-110 -86 Z", col) + path("M-130 -20 C-140 10 -60 10 150 8 L150 0 C60 -4 -100 -4 -130 -20 Z", "#2a1c14") + rect(-100, -150, 160, 70, col, 12) + rect(-90, -140, 140, 14, "#8a5a3a")
    b += line(-120, -86, -120, -20, "#2a1c14", 6) + line(110, -86, 110, -10, "#2a1c14", 6)
    return g(b, x, y, s, flip)


def chapel(x, y, s=1.0, snow=False):
    b = rect(-90, -150, 180, 150, "#a89870") + path("M-110 -148 L0 -230 L110 -148 Z", "#e8eef6" if snow else "#6a4a34") + rect(-16, -300, 32, 80, "#a89870") + path("M-26 -296 L0 -340 L26 -296 Z", "#e8eef6" if snow else "#6a4a34")
    b += rect(-8, -400 + 60, 6, 40, GOLD) + rect(-20, -378 + 60, 30, 6, GOLD) + path("M-24 0 L-24 -90 Q0 -124 24 -90 L24 0 Z", "#4a3428")
    return g(b, x, y, s)


def chapel_sleigh():
    b = night_blue() + stars(171, 70, 400) + moon(1250, 190, 54) + snowfall(172, 220, .95) + snow_ground(560, "#b8c4da", "#6a7a9a")
    b += hill(580, "#c8d2e4", 173, 14) + chapel(360, 620, 1.2, True) + pines(174, 600, 5, 1000, 1550, 260, 380, snow=True)
    b += horse(1060, 840, 1.0, 1, col="#2a2a30") + horse(1250, 850, .95, 1, col="#4a3a34") + sleigh(840, 850, 1.15, 1, "#7a3a2a") + g(horse(0, 0, 1, 1, col="#101014"), 0, 0, 0.001)
    b += path("M600 300 q40 -30 90 -10 q-30 20 -60 40 q20 -50 70 -34", "none", "#0a0a10", 7) + snowfall(175, 140, .9)
    return b


def lovers_chapel():
    b = vgrad(0, 0, W, 560, "#8a6a8a", "#f0c898", "#f8e4b8") + circ(1260, 400, 60, "#fff0c0") + glow(1260, 400, 400, "#ffd890", .6) + snow_ground(580, "#dde4ee", "#a8b4c8")
    b += pines(181, 600, 12, 0, 700, 380, 560, snow=True) + pines(182, 610, 6, 1200, 1600, 360, 500, snow=True) + chapel(830, 640, 1.4, True) + glow(830, 560, 200, "#ffd890", .3)
    b += masha(620, 900, 1.65, 1, dress="#e8e2ee", arm=[(30, 20), (60, 20)]) + g(rect(-60, -240, 120, 20, "#6a3a5a", 8), 0, 0, 0.001) + vladimir(1040, 900, 1.65, -1, arm=[(-30, 10), (-60, 10)])
    b += path("M590 520 C600 470 690 470 700 520 L690 700 L600 700 Z", "#8a3a5a", e=op(.0)) + snowfall(183, 60, .7)
    return b


def masha_letters():
    b = room("#5a4a5a", "#4c3c4c", 650, sky=("#586078", "#9aa0b4"), seed=191, curtain="#7a4a5a", x=1050, w=330) + snowfall(192, 60, .9, 1060, 1370, 100, 460)
    b += rug(740, 850, 520, "#4a3040") + desk(660, 590, 520, "#5a3a2a") + chair(580, 780, 1.1) + candle(900, 584, 1.1) + glow(700, 500, 520, "#ffc873", .3)
    b += masha(640, 800, 1.35, -1, sit=True, arm=[(30, 70), (56, 62)], arm2=[(20, 80), (46, 76)], tilt=8) + notebook(700, 592, 1.0)
    b += rect(150, 560, 220, 140, "#8a6a44", 8) + rect(150, 560, 220, 30, "#a8824e", 8) + rect(240, 610, 40, 40, GOLD, 6) + rect(380, 640, 120, 70, "#e0d8c8", 10) + rect(420, 590, 90, 50, "#d8d0c0", 10)
    b += g(rect(0, 0, 70, 90, "#efe6d2", 3) + circ(35, 60, 14, "#a82a2a"), 1100, 600, 1.0) + bed(1330, 800, .9, quilt="#7a4a6a")
    return b


def garden_flight():
    b = night_blue() + stars(201, 40, 300) + snowfall(202, 260, .95) + snow_ground(520, "#a8b4cc", "#5a6a8a")
    b += g(house(0, 0, 1.0, "#8a8aa0", "#4a4a5a", False), 300, 560, 1.5) + "".join(rect(100 + k * 70, 440, 30, 56, "#14182a") for k in range(3)) + line(560, 520, 1040, 520, "#3a2a20", 8)
    b += pines(203, 640, 6, 1150, 1600, 320, 460, snow=True) + horse(1230, 860, 1.0, -1, col="#3a3a40") + horse(1390, 870, .95, -1, col="#5a4234") + sleigh(1000, 870, 1.2, -1, "#7a3a2a")
    b += coachman(1180, 760, 1.0, -1, coat="#3a2a20", sit=False) if False else coachman(900, 740, .9, -1, sit=True)
    b += masha(540, 900, 1.65, 1, dress="#d8d0e4", arm=[(20, 30), (50, 10)]) + g(rect(0, 0, 60, 40, "#8a6a44", 6), 0, 0, 0.001) + maid(720, 900, 1.5, 1, arm=[(30, 30), (50, 40)]) + snowfall(204, 120, .9)
    return b


def lost_in_the_field():
    b = vgrad(0, 0, W, 900, "#7a7a8a", "#c8c8d0", "#e8e4e0") + snow_ground(520, "#e8eaee", "#c4cad6") + snowfall(211, 420, .95, 0, W, 0, H)
    b += "".join(ell(300 + k * 260, 640 + (k % 3) * 60, 180, 28, "#f8fafc") for k in range(6)) + path("M1180 480 L1230 440 L1300 470 L1350 430 L1400 490 L1450 480 L1450 520 L1180 520 Z", "#4a4a58", e=op(.8))
    b += horse(820, 840, 1.15, 1, col="#4a3a2c") + sleigh(540, 850, 1.1, 1, "#5a3a2a") + vladimir(520, 740, 1.0, 1, coat="#3a4a3a", sit=True, tilt=8, arm=[(30, 40), (50, 20)])
    b += snowfall(212, 160, .9, 0, W, 0, H)
    return b


def village_window():
    b = vgrad(0, 0, W, 600, "#162040", "#3a4a78") + stars(221, 80, 400) + moon(1300, 170, 50) + snow_ground(560, "#a8b4cc", "#6a7a9a") + hill(580, "#c0cce0", 222, 10)
    b += rect(560, 300, 700, 420, "#6a4a30") + path("M520 304 L910 170 L1300 304 Z", "#e0e8f2") + "".join(rect(560, 300 + k * 52, 700, 6, "#523620") for k in range(1, 8))
    b += rect(850, 410, 180, 160, "#f0cc80") + rect(840, 400, 200, 12, "#4a2e1c") + rect(840, 572, 200, 12, "#4a2e1c") + glow(940, 490, 260, "#ffd890", .6) + g(peasant_old(0, 0, 1, 1), 0, 0, 0.001)
    b += ell(940, 470, 46, 52, SKIN) + path("M894 470 C890 560 990 560 986 470 Q940 520 894 470 Z", "#d8d4cc") + ell(940, 428, 46, 20, "#d8d4cc") + circ(926, 468, 4, INK) + circ(956, 468, 4, INK)
    b += horse(300, 860, 1.0, 1, col="#4a3a2c") + g(sleigh(0, 0, 1.0), 0, 0, 0.001) + vladimir(1140, 900, 1.65, -1, arm=[(-30, 40), (-60, 10)], tilt=-4)
    b += "".join(rect(1400 + k * 70, 380, 50, 60, "#2a1a14") for k in range(0)) + snowfall(223, 50, .7)
    return b


def masha_fever():
    b = wall("#4a3a50", "#3e2e44", "#2a1c20", 640) + window(1130, 100, 300, 360, ("#2a3258", "#4a5a88"), rain=False, seed=231, curtain="#5a2a3a", garden=False) + glow(520, 620, 520, "#ffc873", .35)
    b += bed(700, 780, 1.6, quilt="#7a3a4a", sheet="#e6dfcf") + ell(520, 540, 50, 56, SKIN) + path("M470 540 C464 490 540 470 570 510 L570 540 Z", "#8a6a3a") + path("M470 540 C440 610 470 650 500 640 L500 560 Z", "#8a6a3a") + circ(512, 546, 5, INK) + ell(515, 586, 14, 6, "#c8707a")
    b += praskovya(1000, 890, 1.6, -1, sit=True, seat="#3a2216", arm=[(-50, 50), (-90, 20)]) + g(man(0, 0, 1, 1, coat="#2a2a34", hair="#a8a8a0", style="bald", beard=(GREY, 20), arm=[(-20, 60), (-30, 90)]), 1340, 900, 1.6, -1)
    b += table(1180, 700, 200, 120, "#6a4a2a") + rect(1130, 650, 30, 50, "#3a8a6a", 5) + rect(1190, 660, 24, 40, "#d8c8a0", 5) + candle(250, 700, 1.0)
    return b


def regiments_return():
    b = vgrad(0, 0, W, 520, "#a8c8e4", "#f4ecd0") + hill(480, "#8aa860", 241, 18) + vgrad(0, 500, W, 400, "#8a7a54", "#4a3c2a") + path("M0 780 C400 700 900 660 1600 640 L1600 780 C1000 800 500 860 0 900 Z", "#a8987a")
    b += "".join(tree(x, 560, h, trunk="#e8e4da", leaf=("#6a9a4a", "#7ab05a", "#4e8038"), seed=242 + i) for i, (x, h) in enumerate(((90, 400), (1500, 380), (1380, 320))))
    for k, x in enumerate((560, 820, 1080)):
        b += horse(x, 760 + (k % 2) * 40, .62, 1, col=["#4a3224", "#7a5a3a", "#2a2a2c"][k]) + hussar(x + 6, 640 + (k % 2) * 40, .78, 1, coat=["#26365a", "#9a2a34", "#3a4a3a"][k], sit=True)
    b += "".join(path(f"M{80 + k * 120} 620 L{80 + k * 120} 380", "none", "#5a3a20", 5) + path(f"M{80 + k * 120} 390 l60 14 l-60 28 Z", "#a82a34") for k in range(1))
    b += "".join(woman(180 + k * 250, 900, 1.3, 1, dress=c, hair="#6a4a30", style="bun", arm=[(10, -40), (20, -80)]) for k, c in enumerate(("#d8a8b8", "#8ab4d8", "#e8d890")))
    b += "".join(path(f"M{170 + k * 250 + 30} {540 - (k % 2) * 40} q16 -14 34 0 q-8 14 -34 0", "#f4efe2") for k in range(3)) + "".join(path(f"M{1300 + k * 70} {500 - k * 20} q14 -12 30 0 q-8 12 -30 0", "#f4efe2") for k in range(4))
    b += peasant_old(1380, 900, 1.5, -1, arm=[(10, -30), (20, -70)])
    return b


def burmin_hussar():
    b = drawing_room(251, warm=True, lamp_on=True)
    b += table(560, 650, 420, 160, "#d8c9a8") + "".join(rect(420 + k * 54, 626 - k * 2, 38, 54, "#f4efe2", 3, f'transform="rotate({k * 6 - 10} {440 + k * 54} 650)"') for k in range(5))
    b += praskovya(300, 880, 1.45, 1, sit=True, seat="#3a2216", arm=[(40, 50), (80, 30)])
    b += burmin(900, 890, 1.7, -1, coat="#9a2a34", arm=[(-30, 50), (-60, 40)], arm2=[(-4, 60), (10, 90)]) + path("M860 520 L920 540 L930 610 L880 620 Z", "#f4efe2", e=op(.0))
    b += masha(1240, 890, 1.6, -1, dress="#e8e2ee", arm=[(-20, 50), (-40, 30)], tilt=-4)
    b += g(rect(-5, -48, 10, 44, "#f4efe2", 4) + circ(0, -56, 6, "#f4efe2"), 900, 660, 0.001) + piano(1400, 760, .8)
    return b


def pond_willow():
    b = vgrad(0, 0, W, 500, "#a8c8e0", "#f0ecd0") + hill(470, "#8aa860", 261, 16) + vgrad(0, 480, W, 420, "#7a9a4a", "#2e4426") + ell(800, 700, 560, 110, "#5a82a2") + ell(800, 700, 480, 82, "#7aa2c0", op(.5))
    b += "".join(line(520 + k * 90, 690 + (k % 3) * 14, 590 + k * 90, 690 + (k % 3) * 14, "#c8dce8", 3, op(.7)) for k in range(6))
    b += path("M1300 700 L1280 420", "none", "#3a2a20", 28) + "".join(path(f"M{1280 + k * 20 - 100} 430 C{1230 + k * 26 - 100} 560 {1240 + k * 20 - 100} 640 {1214 + k * 24 - 100} 760", "none", c, 9, op(.9)) for k, c in enumerate(("#6a9a4a", "#7ab05a", "#4e8038", "#6a9a4a", "#7ab05a", "#4e8038", "#6a9a4a")))
    b += tufts(262, 780, 880, 90, "#2e4426")
    b += masha(1140, 890, 1.6, -1, dress="#f0ece8", arm=[(-10, 60), (-24, 70)]) + rect(1090, 700, 30, 22, "#7a3a2a", 3) + burmin(560, 890, 1.65, 1, coat="#9a2a34", arm=[(30, 60), (60, 40)], arm2=[(0, 60), (14, 90)])
    return b


def night_church_light():
    b = night_blue() + snowfall(271, 300, .95) + snow_ground(580, "#8a9ab4", "#4a5878") + hill(600, "#a8b6cc", 272, 10)
    b += g(rect(-100, -200, 200, 200, "#6a4a30") + path("M-120 -198 L0 -300 L120 -198 Z", "#c8d2e0") + rect(-18, -380, 36, 90, "#6a4a30") + path("M-28 -376 L0 -420 L28 -376 Z", "#c8d2e0") + rect(-30, -150, 60, 100, "#ffd890"), 1150, 700, 1.5) + glow(1150, 560, 300, "#ffd890", .7)
    b += "".join(sleigh(1450 - k * 0, 880 + 0, .5, -1) for k in range(0)) + sleigh(1380, 830, .6, -1, "#5a3a2a") + sleigh(1480, 860, .5, -1, "#3a3a4a") + "".join(man(1000 + k * 40, 760, .6, 1, coat="#3a3a40", hair="#2a2a2a", style="short") for k in range(2))
    b += horse(520, 860, 1.0, 1, col="#4a3a2c") + sleigh(300, 870, 1.15, 1, "#2a3a5a") + burmin(250, 740, .95, 1, coat="#3a3a48", sit=True)
    b += snowfall(273, 140, .9)
    return b


def church_wedding():
    b = rect(0, 0, W, H, "#2a2220") + rect(0, 0, W, 640, "#4a3a2e") + "".join(rect(100 + k * 300, 100, 120, 380, "#1c2848") + path(f"M{100 + k * 300} 100 Q{160 + k * 300} 20 {220 + k * 300} 100", "#1c2848") for k in range(5))
    b += rect(0, 640, W, 260, "#3a2c24") + rect(560, 300, 480, 340, "#a8802a") + icons(800, 460, 2.4) + "".join(candle(x, 640, 1.0) for x in (500, 1100)) + glow(800, 500, 640, "#ffc873", .35)
    b += g(man(0, 0, 1, 1, coat="#3a2a4a", hair="#d8d4cc", style="bald", beard=("#d8d4cc", 50), arm=[(30, 50), (60, 20)]), 800, 890, 1.5)
    b += burmin(1050, 890, 1.55, -1, coat="#3a3a48", arm=[(-10, 50), (-20, 90)]) + masha(1240, 890, 1.55, -1, dress="#f0eaee", tilt=-14, arm=[(-30, 50), (-50, 80)]) + maid(1400, 890, 1.45, -1, arm=[(-30, 40), (-50, 20)])
    b += "".join(man(300 + k * 130, 890, 1.3, 1, coat=["#3a3a40", "#4a3a2a", "#2a3a4a"][k], hair="#4a3020", style="short") for k in range(3)) + rect(1150, 740, 360, 20, "#4a2e1c", 4)
    return b


# ------------------------------------------------------------------ The Undertaker
def moscow_street(sky=("#a8b4c4", "#ece4cc"), ground="#8a8070", seed=301):
    b = vgrad(0, 0, W, 480, *sky) + hill(450, "#a0a088", seed, 14) + vgrad(0, 470, W, 430, ground, "#3a3a34")
    for k, (x, c) in enumerate(((120, "#cdb98a"), (440, "#b8c0a0"), (1150, "#d8c090"), (1470, "#b8a67a"))):
        b += g(rect(-100, -150, 200, 150, c) + path("M-114 -148 L0 -230 L114 -148 Z", "#7a4a34") + rect(-20, -90, 40, 90, "#4a3428") + rect(40, -120, 40, 40, "#4a4450") + rect(-84, -120, 40, 40, "#4a4450"), x, 520 + (k % 2) * 30, 1.0)
    return b


def hearse_new_house():
    b = moscow_street()
    b += g(rect(-120, -80, 260, 80, "#2a1c14") + rect(-100, -150, 220, 70, "#6a4a30", 4) + rect(-90, -240, 80, 90, "#7a5a3a") + rect(0, -220, 100, 70, "#4a3220") + "".join(circ(x, 4, 44, "#14100c") + circ(x, 4, 30, "#8a6a3a") for x in (-70, 80)), 640, 780, 1.3)
    b += horse(300, 800, .9, 1, col="#4a4a50") + horse(170, 806, .85, 1, col="#6a5a4a")
    b += adrian(960, 890, 1.55, 1, arm=[(30, 60), (40, 100)]) + g(rect(-110, -260, 220, 260, "#e0c870") + path("M-130 -258 L0 -340 L130 -258 Z", "#7a4a34") + rect(-90, -200, 50, 60, "#4a4450") + rect(30, -200, 60, 100, "#4a3428") + rect(-60, -320, 120, 40, "#efe6d2", 3), 1300, 720, 1.6)
    b += g(circ(0, 0, 20, "#e8d890") + path("M-6 18 L-12 54 M6 18 L12 54", "none", "#e8d890", 4) + path("M16 -14 l-18 -4 l-4 -20", "none", "#a82a2a", 4), 1300, 520, 0.001)
    return b


def schultz_visit():
    b = room("#7a6a50", "#6c5c44", 650, window_=False) + window(1150, 90, 300, 360, ("#c0cad0", "#e8e4d4"), rain=False, seed=311, curtain="#6a4a3a", garden=False)
    b += g(rect(0, 0, 200, 70, "#6a4a30", 4) + rect(0, 0, 200, 10, "#8a6a40") + rect(-14, -40, 230, 40, "#7a5a38", 4), 140, 620, 1.0) + "".join(g(rect(-60, -40, 120, 60, c, 6) + rect(-70, -50, 140, 16, "#2a1c14", 4), 250 + k * 40, 580 - k * 70, 1.0) for k, c in enumerate(("#8a6a40", "#4a4a5a", "#6a3a2a")))
    b += table(820, 640, 420, 160, "#d8c9a8") + samovar(820, 630, 1.0) + cup(640, 630) + cup(990, 630) + adrian(640, 900, 1.5, 1, sit=True, seat="#3a2216", arm=[(30, 60), (60, 40)])
    b += schultz(1160, 890, 1.55, -1, arm=[(-30, 60), (-60, 30)]) + "".join(g(rect(0, 0, 60, 16, "#6a6a76", 3), 340 + k * 70, 330 + k * 0, 1.0) for k in range(0))
    return b


def german_party():
    b = room("#8a7a5e", "#7a6a50", 640, window_=False) + glow(800, 420, 640, "#ffc873", .3) + frame(200, 130, 180, 140, "#5a4a60") + frame(1220, 130, 180, 140, "#4a5a50")
    b += table(800, 610, 1100, 200, "#e8e0cc") + "".join(g(rect(-14, -40, 28, 40, "#c8a040", 5) + path("M14 -34 q16 2 -2 20", "none", "#c8a040", 5) + ell(0, -40, 14, 5, "#f4efe2"), 340 + k * 105, 600 + (k % 2) * 6, 1.0) for k in range(9))
    b += plate(800, 596, "#b8602c") + "".join(rect(0, 0, 0, 0, "#000") for k in range(0))
    for k, (x, c) in enumerate(((330, "#6a7a8a"), (480, "#8a6a5a"), (1240, "#5a6a5a"), (1380, "#7a6a8a"))):
        b += schultz(x, 760 + (k % 2) * 30, 1.05, 1 if k < 2 else -1, coat=c, sit=True, arm=[(20, 50), (40, 20)])
    b += schultz(800, 760, 1.2, 1, coat="#6a7a8a", arm=[(20, -20), (40, -70)]) + g(rect(-9, -10, 18, 50, "#3a6a4a", 3), 880, 560, 1.0) + adrian(650, 770, 1.15, 1, sit=True, arm=[(20, 50), (40, 30)], tilt=6)
    b += yurko(1000, 770, 1.15, -1, sit=True, arm=[(-20, 50), (-60, -10)]) + daughter(240, 780, 1.0, 1, sit=True, dress="#c8b25a") + daughter(1480, 780, 1.0, -1, sit=True, dress="#c8b25a")
    return b


def undertaker_drunk():
    b = wall("#3a3a4a", "#30303e", "#1e1618", 650) + glow(520, 500, 640, "#ffc873", .3)
    b += "".join(g(path("M-50 0 L-36 -300 L36 -300 L50 0 Z", c) + rect(-30, -290, 60, 12, "#d8c8a0"), 1200 + k * 150, 790 - (k % 2) * 20, 1.0 + k * 0.04, 1 if k else 1) for k, c in enumerate(("#5a3a2a", "#2a2a34", "#6a4a2a")))
    b += candle(900, 760, 1.1) + table(900, 770, 220, 130, "#3a2a22")
    b += adrian(560, 900, 1.65, 1, sit=True, seat="#3a2216", tilt=6, arm=[(30, 40), (60, 0)], arm2=[(20, 70), (40, 50)]) + maid(360, 900, 1.5, 1, arm=[(30, 60), (50, 100)], tilt=8)
    b += g(path("M0 0 q20 -10 30 -2 l-6 14 q-20 4 -34 -4 Z", "#14100c"), 700, 840, 1.0)
    return b


def tryukhina_wake():
    b = room("#8a8a78", "#7a7a68", 650, window_=False) + window(120, 100, 260, 340, ("#a8b4c0", "#d8dcd8"), rain=False, seed=331, curtain="#6a5a6a", garden=False) + window(1220, 100, 260, 340, ("#a8b4c0", "#d8dcd8"), rain=False, seed=332, curtain="#6a5a6a", garden=False)
    b += table(800, 620, 460, 170, "#4a3a2a") + g(ell(0, -10, 120, 24, "#e6e0d0") + ell(60, -30, 24, 18, "#d8cca8") + rect(-120, -18, 190, 20, "#e8e2d4", 8), 800, 600, 1.0) + candle(560, 610, 1.1) + candle(1050, 610, 1.1) + candle(330, 640, 1.0)
    b += g(man(0, 0, 1, 1, coat="#6a3a2a", hair="#a89a80", style="bald", beard=("#a89a80", 30), wide=1.2), 220, 890, 1.45, 1) + g(man(0, 0, 1, 1, coat="#3a3a54", hair="#6a4a30", style="short", shirt="#e8e2d0", arm=[(20, 60), (40, 40)]), 440, 890, 1.5, 1)
    b += adrian(1180, 900, 1.6, -1, arm=[(-30, 60), (-60, 40)]) + bailiff(1380, 890, 1.45, -1, coat="#4a4a3a", arm=[(-20, 60), (-40, 90)])
    b += "".join(man(640 + k * 150, 890, 1.2, 1, coat="#2a2a34", hair=c, style="bald", beard=(c, 40)) for k, c in enumerate(("#d0d0c8", "#a8a090")))
    return b


def gate_at_night():
    b = night_blue() + stars(341, 90, 360) + moon(1280, 160, 54) + vgrad(0, 500, W, 400, "#4a4a58", "#1c1c24")
    b += g(rect(-200, -300, 400, 300, "#b8a060") + path("M-224 -298 L0 -400 L224 -298 Z", "#4a3a30") + rect(-170, -240, 70, 90, "#2a2a3a") + rect(100, -240, 70, 90, "#2a2a3a") + glow(-135, -200, 80, "#ffd890", .5), 460, 700, 1.4)
    b += rect(700, 460, 300, 260, "#6a5030") + rect(720, 480, 260, 240, "#523820") + rect(820, 580, 70, 140, "#3a2820") + g(rect(0, 0, 70, 4, "#2a1c14"), 0, 0, 0.001)
    b += g(man(0, 0, 1, 1, coat="#1a1a24", hair="#2a2020", style="short", arm=[(20, 60), (40, 100)]) + path("M-30 -300 L30 -300 L0 -350 Z", "#101018"), 1120, 760, 1.2, -1) + adrian(1300, 890, 1.6, -1, arm=[(-50, 20), (-110, -10)], tilt=-6) + glow(1000, 480, 100, "#ffd890", .3)
    b += yurko(180, 880, .9, 1) + rect(160, 560, 6, 300, "#4a4a40") + path("M164 560 l36 -20 l0 40 Z", "#c8c8b8") + glow(300, 520, 140, "#ffd890", .4)
    return b


def guests_of_the_dead():
    b = rect(0, 0, W, 660, "#1a2234") + rect(0, 660, W, 240, "#1a1418") + "".join(g(rect(0, 0, 240, 420, "#2a3a5a", 4) + path("M0 0 L240 0 L220 -20 L20 -20 Z", "#101828") + line(120, 0, 120, 420, "#0a1018", 8) + line(0, 210, 240, 210, "#0a1018", 8) + path("M20 420 L-120 640 L360 640 L220 420 Z", "#8aa0c8", e=op(.14)), x, 100, 1.0) for x in (160, 1180))
    b += "".join(dead(300 + k * 150, 890 - (k % 2) * 36, 1.35 - (k % 2) * .1, 1 if k < 5 else -1, coat=["#4a5a6a", "#5a4a5a", "#3a5a4a", "#6a5a4a", "#4a4a6a"][k % 5]) for k in range(9))
    b += dead(650, 900, 1.6, 1, coat="#2a3a5a") + skeleton(1010, 900, 1.45, -1) + adrian(1370, 900, 1.65, -1, arm=[(-20, -20), (-40, -70)], arm2=[(-14, -10), (-30, -60)], tilt=-8)
    b += glow(800, 400, 700, "#a8c8e8", .12)
    return b


def morning_aksinya():
    b = wall("#8a7a60", "#7a6a50", "#4a3a2c", 650) + window(620, 90, 360, 380, ("#9ad0f0", "#f4ecd0"), rain=False, seed=361, curtain="#8a5a3a", garden=False) + glow(800, 300, 700, "#fff0c0", .35)
    b += bed(430, 790, 1.5, quilt="#5a3a4a", sheet="#e6dfcf") + g(ell(0, 0, 50, 54, SKIN) + path("M-50 -6 C-54 -50 40 -60 50 -6 Z", "#3a2a20") + circ(-12, 0, 5, INK) + circ(16, 0, 5, INK) + path("M-14 26 Q0 34 14 26", "none", "#7a3a3a", 3), 280, 560, 1.0)
    b += g(table(0, 0, 220, 120, "#8a6a44"), 1200, 640, 1.0) + samovar(1200, 630, 1.1) + maid(1050, 890, 1.6, -1, dress="#6a5a8a", arm=[(-30, 50), (-50, 20)]) + daughter(1400, 890, 1.45, -1, dress="#c8b25a") + daughter(1500, 880, 1.35, -1, dress="#d8a0a0")
    b += "".join(path(f"M{1180 + k * 18} {430 - k * 50} q20 -30 -6 -50", "none", "#e8e0d0", 10, op(.25)) for k in range(2))
    return b

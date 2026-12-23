"""Oblomov's Dream pictures, part I: the country and the villages (sections I-II)."""
from artreg import *

# ---------------------------------------------------------------- part I
@art("01_dream_corner")
def _():
    b = sky("dawn") + sun(1150, 330, 70) + clouds(2, 5, 60, 240, "#fff4de", .7)
    b += rolling(430, 26, "#cfd6a2", 3) + rolling(490, 30, "#b4c76e", 4) + river(560, 620, bend=30)
    b += "".join(birch(x, 540, .5, seed=i) for i, x in enumerate((90, 150, 210, 260)))
    b += hamlet(780, 560, .32, 4, 2) + church(1260, 560, .5) + rolling(600, 20, "#98b255", 5)
    b += meadow(650, "#a9c05f", "#6f8a40", 6) + willow(180, 760, 1.3) + bush(1380, 820, 1.4, berries="#d9576a", seed=3) + bush(980, 780, 1.1, seed=4)
    b += "".join(circ(300 + i * 90, 700 + (i % 3) * 30, 3, "#fff6c8", op(.8)) for i in range(14))
    return b

@art("02_low_sky_hills")
def _():
    b = sky("gold") + sun(1200, 380, 90, halo=.7) + clouds(5, 6, 40, 220, "#fff0d0", .8, 1.3)
    b += rolling(430, 20, "#d8c07a", 7) + rolling(520, 30, "#b9bd62", 8) + rolling(620, 40, "#8fae4e", 9) + meadow(700, "#9cb856", "#6a8a3c", 10)
    b += boy(300, 640, .55, run=True, arms="run") + boy(420, 700, .6, shirt="#c9654a", arms="up") + man(860, 780, 1.0, shirt="#d9d2c0", cap="#7a5a3a") 
    b += g(path("M-30 0 Q0 -70 30 0 Z", "#e8d4a0"), 1240, 600, 1.0)
    b += haystack(1420, 720, .8) + birch(1100, 720, .7, seed=3)
    return b

@art("03_spring_peasant")
def _():
    b = sky("day") + clouds(11, 4, 70, 220, "#ffffff", .85) + sun(1300, 180, 50)
    b += rolling(480, 20, "#c9c58a", 12) + vgrad(0, 540, W, 360, "#b59a68", "#7a5a38")
    b += snow_ground(520, "#f2efe6", "#c9c2ae", 3) if False else ""
    for i in range(8):
        b += path(f"M{-40 + i*210} 860 q40 -60 120 -50", "none", "#8fc2d9", 10, op(.8))
    b += "".join(ell(200 + i * 220, 600 + (i % 2) * 40, 90, 14, "#f4f1e8", op(.9)) for i in range(5))
    b += cartw(1250, 760, 1.5) + g(rect(0, -10, 180, 12, "#6b4426") + rect(20, -40, 8, 40, "#6b4426") + rect(140, -40, 8, 40, "#6b4426") + path("M10 -10 L-60 -70", "none", "#5a3a20", 8), 500, 700, 1.4)
    b += rect(430, 480, 400, 14, "#8a6a3e") + rect(430, 494, 14, 200, "#8a6a3e") + rect(816, 494, 14, 200, "#8a6a3e")
    b += man(980, 800, 1.3, shirt="#f3eede", arms="up", face=True) 
    b += "".join(path(f"M{300+i*120} {600+i*8} q10 -20 0 -40 q10 -20 0 -40", "none", "#fff", 8, op(.35)) for i in range(6))
    return b

@art("04_summer_rain")
def _():
    b = sky("grey") + sun(1250, 140, 60, halo=.8) + clouds(14, 6, 40, 200, "#8e9aa8", .8, 1.4)
    b += sunbeams(1250, 140, 7, .18) + rolling(470, 22, "#a7bf6a", 15) + fields(500, 16) + meadow(640, "#8fb04f", "#5f8a3c", 17)
    # rainbow
    for i, c in enumerate(("#e8706a", "#f4a44a", "#f4d35e", "#8fc267", "#6aa8d8", "#9a7ac8")):
        b += path(f"M120 520 Q560 {80 + i*14} 1000 520", "none", c, 14, op(.55))
    b += rain(18, 300) + man(800, 840, 1.6, shirt="#e8dcc0", arms="out", cap=None) + tree(300, 640, 1.0, seed=3) + hamlet(1020, 560, .45, 3, 4, False)
    return b

@art("05_moon_basin")
def _():
    b = sky("night") + stars(20, 80, 380)
    b += glow(1000, 280, 520, "#ffb35a", .38) + circ(1000, 280, 190, "#d98a3e") + circ(1000, 280, 176, "#f1b765") + circ(1000, 280, 130, "none", 'stroke="#e29a50" stroke-width="10"') + circ(950, 250, 14, "#6b3d1c") + circ(1050, 250, 14, "#6b3d1c") + path("M940 320 Q1000 370 1060 320", "none", "#8a4a22", 10)
    b += rolling(560, 20, "#2d3a4a", 21) + hamlet(100, 700, .55, 5, 5, True) + rolling(700, 14, "#243040", 22)
    b += meadow(740, "#3a5a40", "#233a2c", 23, flowers=False)
    b += man(300, 880, 1.7, shirt="#6a4a8a", trousers="#2a2a3a", robe=None, hair="#2a1a10", cap=None, arms="up") + g(rect(0, 0, 70, 90, "#f4ecd0", 4) + line(8, 20, 60, 20, "#8a7a5a", 2) + line(8, 40, 60, 40, "#8a7a5a", 2), 390, 270, 1.0, e="")
    b += ell(1250, 860, 60, 40, "#4a3a2a", op(.0))
    return b

@art("06_hanging_hut")
def _():
    b = sky("day") + clouds(24, 4, 60, 240) + rolling(400, 20, "#cfd8a2", 25) + rolling(480, 30, "#aabf62", 26) + meadow(540, "#9cb856", "#6a8a3c", 27)
    # ravine
    b += path("M300 540 Q700 620 1300 540 L1400 900 L200 900 Z", "#6a5238") + path("M360 600 Q760 680 1240 600 L1320 900 L300 900 Z", "#3f3a2a") + path("M420 660 Q780 740 1200 660 L1260 900 L360 900 Z", "#2e3a2a")
    b += ell(800, 840, 320, 30, "#8fc2d9", op(.6))
    b += g(izba(0, 0, 1.5, smokes=True), 560, 600, 1.0) + "".join(line(x, 590, x - 30 + (x - 560) / 8, 760, "#6b4426", 12) for x in (600, 760, 940))
    b += g(rect(0, -8, 120, 12, "#8a6a3e") + rect(10, -50, 6, 42, "#8a6a3e") + rect(100, -50, 6, 42, "#8a6a3e"), 990, 590, 1.2)
    b += man(1130, 640, .8, shirt="#c9654a", arms="out", beard="#7a5a3a") + hen(380, 560, .8) + birch(200, 600, .9, seed=3) + birch(1450, 620, 1.0, seed=4)
    return b

@art("07_empty_village")
def _():
    b = sky("noon") + clouds(30, 3, 50, 160, "#ffffff", .7) + rolling(440, 14, "#d9d28a", 31) + meadow(520, "#b6c264", "#8aa04a", 32)
    b += path("M600 540 Q800 700 1100 900 L400 900 Q640 700 500 540 Z", "#d2b27a")
    b += izba(60, 640, 1.25, open_door=True) + izba(1000, 620, 1.2, wall="#9a6a3a", open_door=True, smokes=True) + izba(460, 560, .7, open_door=True) 
    for i in range(30):
        r = R(i); b += circ(r.uniform(60, 1540), r.uniform(340, 760), 2.2, INK, op(.7))
    b += g("".join(circ(i * 12, (i % 3) * 10, 3, INK) for i in range(10)), 740, 560, 1.0)
    b += path("M700 740 q20 -40 40 0", "none", "#fff", 0)
    b += g(boy(0, 0, 1.0, shirt="#f4f0e4", pants="#f4f0e4", arms="down"), 440, 880, 1.0) + g(man(0, 0, .9, shirt="#d9d2c0", cap="#7a5a3a", arms="down"), 1340, 540, .45) + g(rect(-2, -26, 140, 3, "#6b4426"), 1300, 540, 1.0)
    b += dog(1180, 860, 1.0, col="#a08060", flip=-1) 
    b += g("".join(path(f"M{i*30} 0 q10 -26 0 -50", "none", "#fff", 5, op(.4)) for i in range(9)), 0, 0, 1) if False else ""
    return b

@art("07b_volga_landing")
def _():
    b = sky("day") + clouds(33, 4, 60, 220, "#ffffff", .8) + rolling(420, 12, "#cfd8a2", 34) + vgrad(0, 420, W, 220, "#7fb4cc", "#4f88a8")
    b += "".join(line(120 + i * 140, 470 + (i % 3) * 40, 200 + i * 140, 470 + (i % 3) * 40, "#d8eef2", 3, op(.7)) for i in range(11))
    # barge
    b += g(poly([(0, 0), (520, 0), (470, -80), (50, -80)], "#6b4426") + rect(60, -190, 360, 110, "#a8743f") + poly([(40, -190), (240, -270), (440, -190)], "#8a5a30") + rect(250, -430, 8, 240, "#4a3220") + path("M258 -430 L420 -330 L258 -260 Z", "#f4ecd2"), 980, 660, 1.0)
    b += rect(0, 640, 900, 18, "#8a6a3e") + vgrad(0, 658, 900, 12, "#6f4624", "#6f4624") + meadow(640 - 110, "#b3c262", "#8aa04a", 35, flowers=False) if False else ""
    b += vgrad(0, 640, W, 260, "#b59a68", "#7a5a38") + rect(0, 630, 1000, 26, "#8a6a3e")
    b += "".join(rect(40 + i * 120, 656, 14, 150, "#6b4426") for i in range(8))
    b += cartw(300, 800, 1.4, hay=True) + horse(130, 820, .8, flip=1) + g("".join(path(f"M{-60+i*40} 0 q20 -50 40 0 Z", "#d7b45a") for i in range(3)), 520, 640, 1.0)
    b += man(700, 640, 1.0, shirt="#5b8fb9", arms="out") + man(820, 640, 1.0, shirt="#c9654a", arms="up") + "".join(g(rect(0, 0, 60, 50, "#e8c878", 8) + line(0, 20, 60, 20, "#8a6a3e", 3), 620 + i * 90, 600 - (i % 2) * 14, 1.0) for i in range(2))
    b += cartw(1300, 840, 1.3, hay=True) + woman(1480, 880, .9, dress="#7a4a8a", arms="out")
    return b

@art("08_ditch_stranger")
def _():
    b = sky("day") + clouds(36, 3, 70, 200) + rolling(400, 16, "#c9d398", 37) + meadow(480, "#a9bf62", "#6f8a40", 38)
    b += path("M0 700 Q400 640 800 690 Q1200 740 1600 680 L1600 900 L0 900 Z", "#6a5238") + path("M0 760 Q400 710 800 750 Q1200 800 1600 750 L1600 900 L0 900 Z", "#3f3a2a")
    b += rect(1050, 560, 520, 28, "#8a6a3e") + rect(1100, 588, 18, 80, "#6b4426") + rect(1480, 588, 18, 80, "#6b4426")
    b += g(sleeper(0, 0, 1.2, shirt="#7a8a98", snore=False), 520, 780, 1.0) + g(rect(0, 0, 60, 50, "#c9a470", 6) + path("M60 10 L240 -40", "none", "#6b4426", 5) + ell(120, -10, 22, 10, "#8a5a30") + ell(180, -26, 22, 10, "#8a5a30"), 260, 800, 1.0)
    for i, x in enumerate((200, 340, 120)):
        b += man(x, 640 + i * 20, .7, shirt=("#b8433a", "#5b8fb9", "#d9d2c0")[i], arms="out", beard="#7a5a3a" if i == 1 else None) + g(line(0, 0, 0, -160, "#6b4426", 6) + poly([(-14, -160), (0, -200), (14, -160)], "#6b4426"), x + 70, 640 + i * 20, 1.0)
    b += "".join(boy(x, 820, .45, shirt=c, arms="up") for x, c in ((820, "#5b8fb9"), (900, "#c9654a")))
    b += man(1250, 560, .85, shirt="#d9d2c0", beard="#cfcfcf", arms="out", hair="#cfcfcf") + man(1370, 560, .85, shirt="#9a7a5a", beard="#cfcfcf", arms="down", hair="#cfcfcf") + g(birch(0, 0, 1.0, seed=4), 1500, 560, 1.0)
    return b

@art("09_map_manor")
def _():
    b = sky("gold") + sun(300, 260, 60) + clouds(40, 4, 40, 200, "#fff4de", .8) + rolling(380, 24, "#d9d09a", 41) + rolling(440, 26, "#c0c870", 42)
    b += meadow(480, "#a9c05f", "#6f8a40", 43) + river(560, 700, bend=40) + hamlet(120, 620, .34, 3, 44) + hamlet(980, 760, .34, 3, 45)
    b += g(manor(0, 0, .6), 640, 470, 1.0) + "".join(birch(560 + i * 50, 480, .6, seed=i) for i in range(3)) + church(1450, 490, .55)
    b += path("M700 880 Q800 700 1000 640 Q1200 580 1400 520", "none", "#d2b27a", 20, op(.9)) + hamlet(1120, 500, .2, 4, 46) + cartw(880, 760, .7)
    b += g(bush(0, 0, 1.2), 420, 860, 1.0) + haystack(1400, 840, 1.0)
    return b


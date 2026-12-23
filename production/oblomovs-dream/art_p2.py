"""Pictures, part II: Ilyusha's day (sections III-VI)."""
from artreg import *

@art("11_mother_prayer")
def _():
    b = room("#e9cf98", "#c9a066", "#a87a46", 640)
    b += window(140, 120, 340, 330, view=lilac(250, 330, 1.6) + lilac(120, 330, 1.2) + rolling(300, 20, "#8fb04f", 3) , curtain="#e08a7a")
    b += icon_corner(1180, 400, 1.7) + rect(1060, 420, 6, 220, "#8a5e34", 0, op(.0))
    b += g(ell(0, 0, 380, 56, "#b8433a") + ell(0, -4, 340, 44, "#d9776a"), 860, 730, 1.0)
    b += woman(760, 720, 1.05, dress="#6f8aa8", apron=None, kerchief=None, hair="#6b4a2a", arms="out", face=True) + boy(950, 720, .85, shirt="#f4f0e4", pants="#f4f0e4", arms="out")
    b += glow(1180, 350, 380, "#ffc27a", .35)
    return b

@art("13_yard_chase")
def _():
    b = sky("day") + clouds(50, 4, 60, 220) + rolling(420, 18, "#c9d398", 51) + meadow(500, "#b0c564", "#7f9a45", 52)
    b += g(manor(0, 0, 1.15), 640, 610, 1.0) + rect(40, 600, 520, 18, "#a67c4e", 0, op(.0))
    b += fence(640, 0, 560, 70, seed=3) + g(rect(-60, -180, 16, 180, "#6b4426") + rect(80, -180, 16, 180, "#6b4426") + rect(-44, -170, 124, 110, "#8a5a30") + path("M-44 -170 L80 -60 M80 -170 L-44 -60", "none", "#6b4426", 8), 290, 640, 1.0)
    b += dovecote(1520, 700, 1.0) + well(1380, 720, 1.0)
    b += woman(520, 840, .95, dress="#b2574a", arms="out", kerchief="#c9a232", old=True) + boy(330, 800, .8, run=True, arms="run", shirt="#5b8fb9")
    b += hen(1120, 820, 1.2) + hen(1230, 840, 1.0, flip=-1) + chick(1180, 850, 1.2) + dog(900, 860, 1.1, flip=1)
    b += birch(100, 720, 1.0, seed=2)
    return b

@art("14_long_shadows")
def _():
    b = sky("gold") + sun(180, 400, 80, halo=.8) + clouds(53, 3, 60, 200, "#fff0d0", .7)
    b += rolling(430, 16, "#cfc88a", 54) + meadow(500, "#d6cf7a", "#8fa550", 55)
    ant = man(0, 0, 1.0, shirt="#2a1a10", trousers="#2a1a10", boots="#2a1a10", cap="#2a1a10", face=False)
    b += shadow(g(ant + cartw(60, 0, .9, barrel=True), 0, 0), 500, 780, 2.4, .5, .22)
    b += g(cartw(0, 0, 1.0, barrel=True), 520, 780, 1.0) + horse(380, 790, .75, flip=1, patch="#8a6a4a") + man(660, 790, 1.0, shirt="#5b8fb9", arms="out", cap="#7a5a3a", beard="#8a6a4a")
    b += shadow(g(boy(0, 0, 1.0, shirt="#2a1a10", pants="#2a1a10", face=False)), 1250, 840, 2.0, .45, .22)
    b += boy(1250, 840, 1.0, shirt="#5b8fb9", arms="up") + woman(1380, 850, .9, dress="#b2574a", arms="fold", old=True)
    b += g(manor(0, 0, .6), 1050, 560, 1.0) + birch(1500, 620, .9, seed=2) + dovecote(900, 560, .5)
    return b

@art("15_old_man_window")
def _():
    b = sky("day") + clouds(56, 3, 60, 200) + rolling(460, 16, "#cfd8a2", 57) + meadow(560, "#b0c564", "#7f9a45", 58)
    b += rect(0, 0, 800, 700, "#d2b87c") + "".join(line(0, y, 800, y, "#b99a5c", 3, op(.7)) for y in range(30, 700, 32)) + rect(0, 660, 800, 40, "#9a7c4a") + rect(780, 0, 30, 700, "#b99a5c")
    old = man(0, 0, 1.0, shirt="#a0a8c0", robe="#7a5a8a", hair="#d9d4c8", cap="#b8433a", arms="out", beard=None)
    b += window(150, 90, 460, 380, view=rect(0, 0, 800, 800, "#f0d8a0") + g(old, 380, 560, 1.15), curtain="#d9776a", sk=("#e8d4a0", "#c9a070"))
    b += window(660, 520, 110, 100, view=g(dog(0, 0, 1.0, col="#8a6a48"), 700, 680, 1.4), day=True, curtain=None) if False else ""
    b += g(dog(0, 0, 1.0, col="#6b5a4a", flip=-1), 860, 860, 1.4) + g(rect(0, 0, 110, 90, "#fbe9b0") + rect(-6, -6, 122, 10, "#4f7fa8") + path("M20 100 q30 40 70 20", "none", "#8fc2d9", 8), 700, 540, 1.0) if False else ""
    b += g(rect(-8, 0, 124, 104, "#f2e8cc") + rect(0, 8, 108, 88, "#fbe9b0") + path("M52 60 q-10 50 20 64", "none", "#8fc2d9", 8) , 640, 540, 1.0) + dog(960, 850, 1.2, col="#4a3a2a", flip=-1)
    b += man(1180, 850, 1.0, shirt="#d9d2c0", arms="out", cap="#7a5a3a") + g(path("M-16 0 L16 0 L12 -70 L-12 -70 Z", "#cfd8e0") + rect(-6, -72, 12, 18, "#6b4426"), 1130, 650, 1.0)
    b += woman(1380, 860, .95, dress="#7a4a8a", arms="out") + g(rect(-14, -40, 28, 40, "#a8743f", 4), 1320, 740, 1.0) + boy(1510, 870, .6, shirt="#c9654a", run=True, arms="run")
    return b

@art("16_kitchen_council")
def _():
    b = room("#e0c288", "#bf9456", "#9a6a3a", 650) + stove(60, 650, 1.35, fire=True, w=300, h=420)
    for i in range(6):
        b += line(700 + i * 130, 0, 700 + i * 130, 70 + (i % 2) * 30, "#6b4426", 3) + ell(700 + i * 130, 100 + (i % 2) * 30, 36, 24, "#b86a4a" if i % 2 else "#d9a060")
    b += "".join(g(circ(0, 0, 14, "#e8c070") + path("M-4 -14 l4 -14 l4 14", "none", "#4a7a3a", 3), 1300 + i * 24, 30 + (i % 3) * 8, 1.0) for i in range(5)) + line(1300, 0, 1300, 20, "#6b4426", 2)
    b += tablew(900, 560, 760, cloth="#f4ecd2") + plate(700, 560, 46, "#c9654a") + plate(850, 556, 46) + plate(1010, 560, 46, "#d9a060") + g(path("M-30 0 Q0 -50 30 0 Z", "#6b4426") + rect(-40, 0, 80, 10, "#4a3220"), 1130, 560, 1.0)
    b += woman(700, 560, .95, dress="#7a4a8a", apron=None, kerchief=None, hair="#6b4a2a", arms="out", face=True) + woman(1000, 560, .85, dress="#8a8a8a", kerchief="#cfcfcf", old=True, arms="fold") + man(1280, 650, 1.0, shirt="#f4f0e4", apron="#f4f0e4", cap="#f4f0e4", arms="out") 
    b += g(path("M-40 0 L40 0 L30 50 L-30 50 Z", "#6a6a6a") + rect(-44, -6, 88, 8, "#4a4a4a") + path("M-30 -10 q10 -40 0 -60 M0 -10 q10 -40 0 -60", "none", "#fff", 6, op(.4)), 300, 560, 1.0) if False else ""
    b += woman(520, 650, .8, dress="#5b8fb9", arms="up", kerchief="#c9a232") 
    return b

@art("17_giant_pie")
def _():
    b = room("#e6c890", "#c29a5c", "#9a6a3a", 600) + tablew(800, 540, 1100, cloth="#f4ecd2")
    b += pie(800, 546, 2.2)
    b += woman(380, 640, 1.0, dress="#b2574a", arms="out") + man(560, 650, 1.0, shirt="#5b8fb9", arms="up", cap=None) + woman(1060, 650, .95, dress="#7a4a8a", arms="out", kerchief=None) + man(1240, 640, 1.0, shirt="#d9d2c0", beard="#7a5a3a", arms="out", cap="#7a5a3a")
    b += g(path("M-30 0 L40 -10 L36 -40 L-24 -34 Z", "#c9904a") + circ(10, -20, 3, "#6b4426") , 1460, 560, 1.4)
    b += man(1440, 800, .9, shirt="#9a7a5a", arms="up", beard="#cfcfcf", hair="#cfcfcf") + "".join(circ(1380 + i * 16, 840 + (i % 2) * 10, 3, "#c9904a") for i in range(8))
    b += glow(800, 400, 500, "#ffd9a0", .35)
    return b

@art("18_noon_heat")
def _():
    b = sky("noon") + sun(800, 120, 120, "#fffbe0", .9) + rolling(520, 8, "#e0d27a", 60) + vgrad(0, 540, W, 360, "#e6d08a", "#c9a85a")
    b += g(manor(0, 0, .9), 480, 650, 1.0) + "".join(path(f"M{100+i*160} {600+(i%2)*60} q40 -14 80 0 q40 14 80 0", "none", "#ffffff", 5, op(.45)) for i in range(9))
    b += dog(240, 830, 1.2, col="#8a6a48", sit=True) + g(ell(0, 0, 80, 14, "#7a5a38", ), 230, 835, 1.0) 
    
    b += path("M1150 760 q40 -30 80 0 M1280 740 q40 -30 80 0", "none", "#3a2a22", 3, op(.0))
    b += haystack(1420, 700, 1.0) + birch(1500, 620, .9, seed=1)
    return b

@art("19_house_asleep")
def _():
    b = sky("noon") + clouds(61, 3, 60, 160) + rolling(430, 14, "#c9d398", 62) + meadow(480, "#a9bf62", "#6f8a40", 63)
    b += tree(520, 640, 1.5, seed=3) + g(izba(0, 0, 1.0, wall="#9a6a3a", door=False) + "".join(path(f"M{40 + i*50} -150 q10 -30 30 -10", "none", "#d7b45a", 8) for i in range(5)), 1100, 600, 1.0)
    b += sleeper(300, 800, 1.1, shirt="#b8433a", kerchief="#b8433a") + sleeper(640, 780, 1.0, shirt="#5b8fb9") + sleeper(1050, 840, 1.0, shirt="#d9d2c0", flip=-1) + g(rect(0, -6, 150, 8, "#6b4426") + rect(150, -20, 10, 22, "#6b4426"), 380, 720, 1.0)
    b += "".join(boy(1330 + i * 70, 800 + (i % 2) * 20, .5, shirt=("#f4f0e4", "#c9654a", "#5b8fb9")[i], arms="down") for i in range(3)) + ell(1440, 850, 150, 16, "#e0cc8a")
    b += g(rect(0, 0, 60, 54, "#a8743f", 8) + ell(30, 0, 30, 8, "#e8d8a0") + "".join(circ(10 + i * 12, -12 - (i % 2) * 8, 3, INK) for i in range(4)), 840, 840, 1.0)
    b += dog(1500, 690, 1.0, col="#8a6a48") + g(rect(0, -80, 110, 80, "#a8743f") + path("M-10 -80 L55 -130 L120 -80 Z", "#8a5a30") + ell(55, -30, 24, 30, "#2a1a10"), 1380, 690, 1.0)
    b += zzz(330, 740, 1.2) + zzz(700, 720, 1.0) + zzz(1100, 780, 1.0)
    return b

@art("20_nanny_asleep")
def _():
    b = sky("noon") + clouds(64, 3, 60, 160) + meadow(560, "#a9bf62", "#6f8a40", 65)
    b += rect(700, 0, 900, 700, "#d2b87c") + "".join(line(700, y, 1600, y, "#b99a5c", 3, op(.7)) for y in range(30, 700, 32)) + window(1000, 120, 240, 220, view=rect(0, 0, 1600, 900, "#f0d8a0"), curtain="#d9776a", sk=("#e8d4a0", "#c9a070"))
    b += rect(560, 640, 900, 30, "#9a7c4a") + rect(560, 670, 900, 30, "#7a5a30") + rect(560, 700, 900, 28, "#6a4a28") + rect(1300, 610, 200, 30, "#a67c4e")
    b += woman(900, 700, 1.15, dress="#8a8a8a", apron="#d9d2c0", kerchief="#e8dcc0", arms="fold", old=True, shut=True) + g(circ(0, 0, 14, "#c9654a") + line(-24, 8, 24, -8, "#d9d2c0", 4) + line(-24, -8, 24, 8, "#d9d2c0", 4), 880, 560, 1.0)
    b += rect(560, 700, 900, 4, "#7a5a30") + zzz(940, 430, 1.1)
    b += boy(260, 850, .95, arms="out", shirt="#5b8fb9", face=True) + g(line(0, 0, 0, 0, INK, 0) + rect(-4, -20, 8, 30, SKIN, 3), 296, 700, 1.0) 
    b += hen(420, 880, 1.2) + dovecote(150, 760, .8) + cat(1500, 860, 1.4, col="#c9904a")
    return b

@art("21_ravine_edge")
def _():
    b = sky("day") + clouds(66, 4, 60, 200) + rolling(360, 18, "#c9d398", 67) + meadow(400, "#a9bf62", "#6f8a40", 68)
    b += path("M0 560 Q400 520 800 620 Q1200 700 1600 560 L1600 900 L0 900 Z", "#5a4430") + path("M100 640 Q500 600 800 700 Q1150 780 1500 650 L1500 900 L100 900 Z", "#33281c") + path("M300 740 Q700 700 900 780 Q1100 840 1350 760 L1350 900 L300 900 Z", "#1e2a22")
    b += "".join(circ(480 + i * 150, 800 + (i % 3) * 20, 7, "#ffe9a0", op(.7)) for i in range(7)) + "".join(birch(x, 640, .8, seed=i) for i, x in enumerate((60, 130)))
    b += bush(1100, 640, 1.0, seed=2) + bush(1250, 650, 1.2, seed=3) + g(boy(0, 0, 1.3, shirt="#5b8fb9", shut=True, arms="out"), 800, 650, 1.0)
    b += g(path("M-20 0 q30 -50 50 0", "none", "#3a2a22", 0), 0, 0, 1)
    b += birch(1450, 600, 1.1, seed=5) + g(pine(0, 0, .5), 1560, 560, 1.0)
    return b

@art("22_samovar_thirst")
def _():
    b = room("#e9cf98", "#c9a066", "#a87a46", 620) + window(110, 110, 300, 300, view=rolling(250, 20, "#8fb04f", 3), curtain="#e08a7a", sk=SKY["gold"]) + icon_corner(1330, 300, 1.3)
    b += tablew(800, 520, 900, cloth="#c9654a") + samovar(800, 530, 1.5) + "".join(cup(x, 520, .8) for x in (520, 620, 980, 1080)) + plate(700, 520, 40, "#d9a060") + plate(900, 524, 40, "#c9654a")
    b += woman(560, 620, .95, dress="#8a8a8a", kerchief="#cfcfcf", old=True, arms="out") + man(1130, 620, 1.0, shirt="#d9d2c0", arms="up", shut=True, beard="#7a5a3a") + woman(380, 620, .95, dress="#7a4a8a", kerchief="#c9a232", arms="out", shut=True) + man(1260, 620, .95, shirt="#9a7a5a", arms="fold", shut=True)
    b += boy(680, 640, .75, shirt="#f4f0e4", arms="out") + woman(1000, 620, .98, dress="#b2574a", apron=None, kerchief=None, arms="down")
    return b

@art("24_dusk_games")
def _():
    b = sky("dusk") + sun(1200, 520, 60, "#ffd9a0", .6) + rolling(540, 16, "#6a5a7a", 70) + vgrad(0, 560, W, 340, "#8a8a50", "#5a6a3a")
    b += g(manor(0, 0, .9), 120, 640, 1.0) + g(rect(-60, -180, 16, 180, "#4a3220") + rect(80, -180, 16, 180, "#4a3220") + rect(-44, -170, 124, 110, "#6a4a2a"), 900, 700, 1.0)
    for i, (x, c) in enumerate(((1100, "#b2574a"), (1250, "#7a4a8a"), (1400, "#5b8fb9"))):
        b += woman(x, 820 + (i % 2) * 20, .9, dress=c, arms="up", flip=1 if i % 2 else -1)
    b += man(1020, 780, .95, shirt="#c9654a", arms="out") + man(1330, 800, .95, shirt="#5b8fb9", arms="up", flip=-1)
    b += g(man(0, 0, 1.0, shirt="#d9d2c0", arms="fold", beard="#7a5a3a") + g(path("M0 0 L50 -30 L60 -10 Z", "#a8743f") + line(0, 0, -70, 40, "#6b4426", 6), 40, -110, 1.0), 640, 800, 1.0)
    b += "".join(circ(300 + i * 130, 700 + (i % 4) * 40, 3, "#ffe38a", op(.9)) for i in range(9)) + glow(240, 520, 160, "#ffcf7a", .5)
    return b

@art("25_sunset_forest")
def _():
    b = sky("dusk") + sun(520, 470, 80, "#ffd9a0", .8) + sunbeams(520, 470, 7, .2, "#ffd890", .8)
    b += "".join(ell(300 + i * 190, 460 + (i % 3) * 30, 180, 10, "#ffc27a", op(.4)) for i in range(6))
    b += rect(0, 470, W, 40, "#4a3a4a", 0, op(.0))
    b += "".join(pine(x, 560 + (x % 3) * 10, 1.0 + (x % 5) * .05, col="#2f4a40") for x in range(-20, 1700, 90)) + rolling(560, 6, "#2f4a40", 71)
    b += rect(0, 540, W, 90, "#2f4a40") + vgrad(0, 600, W, 300, "#7a7a60", "#4a5a40") + river(700, 780, "#d9a8a0", "#ffe0b0", bend=20)
    b += "".join(ell(200 + i * 220, 660 + (i % 2) * 30, 200, 20, "#ffffff", op(.28)) for i in range(7))
    b += g(path("M0 0 q30 -20 60 0 q30 -20 60 0", "none", "#2a2030", 4), 1100, 260, 1.0) + g(path("M0 0 q20 -14 40 0 q20 -14 40 0", "none", "#2a2030", 3), 1250, 320, 1.0)
    b += g(path("M-300 0 L300 0", "none", "#5a3a20", 8) + ell(0, -14, 20, 14, "#6a4a3a") + circ(14, -22, 9, "#6a4a3a"), 1300, 540, 1.0) if False else ""
    b += g(path("M0 0 L300 0", "none", "#3a2a20", 8) + ell(120, -14, 18, 13, "#6a4a3a") + circ(132, -22, 8, "#6a4a3a") + poly([(138, -22), (148, -20), (138, -18)], "#e8b040"), 1200, 580, 1.0)
    return b

@art("26_first_star")
def _():
    b = sky("night") + stars(75, 40, 300) + g(circ(0, 0, 14, "#fff6dc") + "".join(line(0, 0, 30 * math.cos(a), 30 * math.sin(a), "#fff6dc", 3, op(.8)) for a in (0, 1.57, 3.14, 4.71)) + glow(0, 0, 90, "#fff6dc", .6), 620, 160, 1.4)
    b += rolling(560, 14, "#1e2a3c", 76) + vgrad(0, 580, W, 320, "#3a4a50", "#1e2a30")
    b += g(manor(0, 0, 1.2, lit=True), 700, 740, 1.0) + glow(900, 560, 200, "#ffcf7a", .35) + glow(1200, 560, 200, "#ffcf7a", .35)
    for i, x in enumerate((80, 220, 360)):
        b += g(tree(0, 0, 1.2, leaf="#1c2a2c", leaf2="#243436", trunk="#141c1c", seed=i), x, 760, 1.0) + g(circ(0, 0, 8, "#ffe38a"), x - 28, 520, 1.0) + g(circ(0, 0, 8, "#ffe38a"), x + 24, 530, 1.0)
    b += "".join(ell(150 + i * 230, 760 + (i % 2) * 30, 200, 20, "#c8d0d8", op(.25)) for i in range(7))
    b += g(woman(0, 0, 1.0, dress="#b2574a", kerchief=None, arms="down") + boy(60, 0, .8), 1500, 880, 1.0) if False else ""
    return b

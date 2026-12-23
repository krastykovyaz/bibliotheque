"""Pictures, part III: the tales, school and the old ways (sections VII-X)."""
from artreg import *

def night_room():
    return room("#d9a068", "#a8703c", "#8a5a30", 650)

@art("27_nanny_tales")
def _():
    b = night_room() + window(110, 110, 300, 340, view=snowfall(3, 40) + rolling(300, 12, "#e8eef0", 3), day=False, curtain="#c9654a", sk=("#26325a", "#4a5a8a"))
    b += stove(1300, 650, 1.2, fire=True, w=250, h=380) + icon_corner(840, 250, 1.1)
    b += g(rect(0, 0, 420, 40, "#8a5a30") + rect(10, 40, 20, 90, "#6a4424") + rect(390, 40, 20, 90, "#6a4424"), 520, 650, 1.0)
    b += woman(700, 660, 1.2, dress="#8a8a8a", apron="#d9d2c0", kerchief="#e8dcc0", old=True, arms="out") + boy(600, 660, .9, shirt="#f4f0e4", pants="#f4f0e4", arms="out")
    b += glow(1040, 250, 380, "#ffe8b0", .3) + bubble(1100, 230, 300, 200, rect(800, 30, 600, 400, "#8fc2d9") + path("M800 330 Q950 300 1100 330 T1400 330 L1400 430 L800 430 Z", "#5b8fb9") + g(ell(0, 0, 70, 26, "#9ab8c8") + poly([(60, 0), (100, -24), (100, 24)], "#9ab8c8") + circ(-44, -6, 4, INK), 1000, 340, 1.0) + g(rect(0, 0, 90, 70, "#f4ecd2") + poly([(-12, 0), (45, -50), (102, 0)], GOLD) + rect(36, 30, 18, 40, "#6b4426"), 1190, 250, 1.0) + g(woman(0, 0, .35, dress="#c9654a", kerchief=None, arms="up"), 1320, 410, 1.0))
    b += candle(1280, 780, .8) if False else ""
    return b

@art("28_bogatyrs")
def _():
    b = night_room() + window(60, 130, 220, 280, view=snowfall(4, 30) + rolling(250, 12, "#e8eef0", 3), day=False, curtain="#c9654a", sk=("#26325a", "#4a5a8a"))
    vis = rect(160, 20, 1280, 520, "#dde8e4") + vgrad(160, 20, 1280, 300, "#b8d4e4", "#f4ecd2") + rolling(380, 30, "#a9bf62", 5, bottom=540) + rolling(430, 20, "#8fae4e", 6, bottom=540)
    for hx, col, rc, sc in ((420, "#d9d2c4", "#c9654a", .55), (800, "#6b5a4a", "#5b8fb9", .62), (1170, "#f0e8d8", "#7a4a8a", .55)):
        vis += horse(hx, 520, sc, col=col, mane="#4a3a2a") + man(hx + 14 * sc, 520 - 135 * sc, sc * .62, shirt=rc, cap="#cfcfcf", beard="#7a5a3a", arms="up") + g(line(0, 0, 0, -150, "#6b4426", 5) + poly([(-8, -150), (0, -180), (8, -150)], "#cfd8e0"), hx + 60 * sc, 470, 1.0)
    vis += sun(1280, 120, 50)
    b += bubble(800, 290, 650, 270, vis)
    b += woman(700, 880, 1.0, dress="#8a8a8a", apron="#d9d2c0", kerchief="#e8dcc0", old=True, arms="out") + boy(560, 880, .8, shirt="#f4f0e4", pants="#f4f0e4", arms="up")
    return b

@art("28b_howling_dog")
def _():
    b = sky("night") + stars(80, 60, 330) + moonw(1220, 200, 90) + rolling(560, 14, "#2a3a40", 81) + vgrad(0, 600, W, 300, "#4a5a44", "#2a3a2c")
    b += izba(180, 700, 1.7, wall="#8a5a34", roof="#a8843a") + glow(430, 540, 160, "#ffcf7a", .4)
    b += g(woman(0, 0, .5, dress="#8a8a8a", kerchief="#e8dcc0", old=True, arms="up"), 410, 610, 1.0)
    b += dog(1000, 840, 2.4, col="#8a6a48", howl=True) + man(1360, 840, 1.0, shirt="#b8433a", arms="up", beard="#7a5a3a") + g(line(0, 0, 0, -220, "#6b4426", 7), 1280, 760, 1.0)
    b += "".join(circ(1000 + i * 40, 880 + (i % 2) * 10, 3, "#ffd070", op(.8)) for i in range(5)) + birch(1500, 700, 1.0, seed=3, leaf="#4a6a3a", leaf2="#5a7a44")
    return b

@art("29_wooden_leg_bear")
def _():
    b = sky("night") + stars(82, 70, 300) + moonw(1300, 170, 70) + "".join(pine(x, 700 + (x % 3) * 14, 1.5 + (x % 4) * .12, col="#24403a") for x in range(40, 700, 150))
    b += vgrad(0, 700, W, 200, "#3a4a40", "#1e2a24") + g(izba(0, 0, 1.6, wall="#7a4a2a", roof="#9a7a34", door=True), 880, 790, 1.0) + glow(1000, 650, 200, "#ffcf7a", .5)
    b += g(woman(0, 0, .5, dress="#b2574a", kerchief="#c9a232", arms="out", flip=-1) + g(circ(0, 0, 30, "none", 'stroke="#c9a470" stroke-width="6"') + line(0, 0, 40, -30, "#c9a470", 5), 70, -60, 1.0), 1000, 700, 1.0)
    b += bear(520, 820, 1.05, col="#5a3c28") + g(rect(-6, -80, 12, 80, "#c9a470", 3), 590, 820, 1.0) + g(path("M0 0 l30 -4 M0 -10 l30 -4", "none", "#6b4a2e", 4), 400, 700, 1.0)
    b += bubble(1380, 380, 160, 130, rect(1200, 240, 400, 300, "#f4d9a0") + g(woman(0, 0, .55, dress="#8a8a8a", kerchief="#e8dcc0", old=True, arms="out"), 1380, 510, 1.0) + g(boy(0, 0, .42, shirt="#f4f0e4", pants="#f4f0e4", arms="up"), 1330, 470, 1.0))
    return b

@art("30_dark_fears")
def _():
    b = sky("dusk") + rolling(540, 14, "#4a3a5a", 83) + vgrad(0, 560, W, 340, "#5a5a46", "#2a3a2a")
    b += g(manor(0, 0, 1.0, lit=True), 840, 640, 1.0)
    b += g(tree(0, 0, 1.6, leaf="#2a3a36", leaf2="#34463e", trunk="#2a2a22", seed=3), 220, 780, 1.0) + g("".join(circ(dx, dy, 6, "#ffe38a") for dx, dy in ((-30, -300), (30, -300))), 220, 780, 1.0)
    b += g(bush(0, 0, 1.6, col="#2e4a3a"), 520, 830, 1.0) + g(circ(0, 0, 6, "#ffe38a") + circ(30, 0, 6, "#ffe38a"), 490, 760, 1.0) + haystack(1400, 800, 1.3, col="#8a7a4a") + g(circ(0, 0, 6, "#ffe38a") + circ(26, 0, 6, "#ffe38a"), 1370, 700, 1.0)
    b += g(rect(-4, 0, 12, 100, "#4a3a2a") + rect(-4, 0, 12, 100, "#4a3a2a"), 1470, 800, 1.0) if False else ""
    b += man(1040, 850, .9, shirt="#d9d2c0", skin="#e8e0d0", arms="up", face=True) + woman(1180, 860, .9, dress="#7a4a8a", skin="#e8e0d0", arms="up") + woman(1300, 870, .8, dress="#b2574a", skin="#e8e0d0", arms="up", shut=True)
    b += g(rect(0, 0, 40, 120, "#6b8a52") + line(0, 0, 40, 30, "#3a4a2a", 4), 1590, 540, 1.0) if False else ""
    return b

@art("31_german_school")
def _():
    b = sky("day") + clouds(84, 3, 60, 180) + rolling(420, 14, "#c9d398", 85) + meadow(500, "#b0c564", "#7f9a45", 86)
    house = rect(0, -230, 560, 230, "#ead2a8") + poly([(-30, -226), (280, -380), (590, -226)], "#b8433a") + rect(250, -122, 80, 122, "#6b4426") + "".join(rect(x, -190, 80, 90, "#f4ecd2") + rect(x + 8, -182, 64, 74, "#a9cbd2") + line(x + 40, -182, x + 40, -108, "#f4ecd2", 5) for x in (60, 410)) + "".join(rect(x, -190, 14, 90, "#4f7fa8") + rect(x + 86 if False else x + 90, -190, 14, 90, "#4f7fa8") for x in (46, 396))
    b += g(house, 560, 660, 1.0) + fence(720, 480, 1160, 60, col="#f0e6d0", seed=3) + "".join(circ(560 + i * 45, 700, 9, c) for i, c in enumerate(("#d9576a", "#f4d35e", "#d9576a", "#f4d35e", "#d9576a", "#f4d35e", "#d9576a", "#f4d35e", "#d9576a", "#f4d35e", "#d9576a", "#f4d35e", "#d9576a")))
    b += man(900, 800, 1.05, shirt="#3f5a4a", trousers="#2a2a3a", cap="#3a3a4a", beard="#c9a45a", arms="back") + boy(1100, 810, .85, shirt="#5b8fb9", arms="out") + boy(1180, 820, .85, shirt="#c9654a", shut=False) + g(rect(-24, -176, 48, 18, "#f4f0e4"), 1180, 818, 1.0)
    b += cartw(250, 840, 1.4) + horse(70, 850, .85, col="#d9d2c4", patch="#8a6a4a") + man(430, 860, .9, shirt="#9a7a5a", arms="out", cap="#7a5a3a") + g(boy(0, 0, .9, shirt="#f4f0e4", pants="#f4f0e4", arms="up"), 330, 740, 1.0) if False else ""
    b += cartw(300, 850, 1.3) + horse(110, 860, .85) + boy(330, 720, .9, shirt="#f4f0e4", pants="#f4f0e4", arms="up") + man(520, 870, .9, shirt="#9a7a5a", arms="out", cap="#7a5a3a")
    b += birch(1500, 740, 1.0, seed=2) + birch(1430, 760, .85, seed=3)
    return b

@art("32_father_pacing")
def _():
    b = room("#d9a068", "#a8703c", "#8a5a30", 650) + window(1120, 110, 280, 300, view=rolling(250, 14, "#6a8a4a", 3), curtain="#c9654a", sk=SKY["gold"]) + icon_corner(300, 260, 1.2)
    b += sofa(120, 660, 560, col="#6f8aa8") + g(path("M0 0 l40 0 l-8 50 l-30 0 Z", "none"), 0, 0, 1)
    b += man(980, 700, 1.4, shirt="#8a4a3a", trousers="#6f4a7a", boots="#2a1d16", arms="back", beard=None, hair="#cfcfcf", cap=None, robe="#6a4a3a") if False else ""
    b += man(880, 720, 1.45, shirt="#8a5a3a", trousers="#8a7a9a", arms="back", hair="#bfbfbf", cap=None) + "".join(path(f"M{700 + i*70} 770 q10 -10 20 0", "none", "#6a4424", 3, op(.5)) for i in range(4))
    b += woman(500, 700, 1.05, dress="#c9654a", kerchief=None, arms="fold", hair="#4a3020") + tablew(1260, 580, 380, cloth="#f4ecd2") + samovar(1260, 592, .8) + cup(1160, 580, .6)
    b += boy(260, 790, .75, shirt="#f4f0e4", pants="#f4f0e4", arms="down") + g(rect(0, 0, 60, 40, "#c9654a") + circ(30, -10, 16, "#e8c070") , 330, 800, 1.0)
    return b

@art("33_calm_river")
def _():
    b = sky("gold") + sun(800, 440, 100, halo=.9) + clouds(87, 3, 60, 220, "#fff0d0", .7) + rolling(470, 14, "#c9a870", 88) + vgrad(0, 470, W, 300, "#f0b878", "#9ab4c4")
    for i in range(12):
        b += line(100 + i * 120, 520 + (i % 4) * 50, 190 + i * 120, 520 + (i % 4) * 50, "#fff0c8", 3, op(.7))
    b += g(ell(0, 0, 26, 10, "#c9654a", ) + ell(0, -6, 18, 8, "#f4d35e"), 520, 680, 1.0) + g(ell(0, 0, 22, 8, "#f4ecd2") + circ(0, -10, 8, "#f4d35e"), 900, 620, 1.0) + g(ell(0, 0, 30, 10, "#8a5a30") + rect(-4, -26, 8, 24, "#f4ecd2") , 1180, 700, 1.0)
    b += vgrad(0, 760, W, 140, "#8fa550", "#5f7a3c") + willow(180, 790, 1.2) + willow(1450, 800, 1.1)
    b += man(560, 880, 1.1, shirt="#d9d2c0", beard="#cfcfcf", hair="#cfcfcf", arms="fold") + woman(760, 890, 1.0, dress="#b2574a", arms="fold") + man(960, 880, 1.1, shirt="#5b8fb9", arms="fold", cap="#7a5a3a") + woman(1140, 890, .95, dress="#7a4a8a", arms="fold", old=True, kerchief="#cfcfcf")
    b += g(line(0, 0, 150, -260, "#6b4426", 4) + line(150, -260, 150, -150, "#e8dcc0", 1), 1010, 700, 1.0) if False else ""
    return b

@art("34_christening_feast")
def _():
    b = sky("day") + clouds(89, 3, 60, 180) + rolling(440, 14, "#c9d398", 90) + meadow(500, "#b0c564", "#7f9a45", 91)
    b += birch(100, 700, 1.1, seed=2) + birch(1500, 720, 1.2, seed=3) + "".join(g(poly([(0, 0), (30, 0), (15, 40)], c), 300 + i * 100, 300 + 20 * math.sin(i), 1.0) for i, c in enumerate(("#c9654a", "#f4d35e", "#5b8fb9") * 12) if 300 + i * 100 < 1300) + path("M300 300 Q800 360 1300 300", "none", "#8a6a3e", 3)
    b += tablew(800, 620, 1250, cloth="#f4ecd2", h=140) + pie(560, 626, 1.0) + samovar(1000, 630, 1.1) + "".join(g(ell(0, 0, 24, 10, "#d99a4a") + circ(18, -8, 8, "#d99a4a") + poly([(24, -8), (34, -6), (24, -4)], "#8a5a30"), 700 + i * 60, 612, 1.0) for i in range(4)) + "".join(cup(x, 630, .6) for x in (300, 860, 1150, 1260))
    b += woman(380, 700, 1.0, dress="#b2574a", arms="fold", kerchief="#f4d35e") + g(circ(0, 0, 22, "#f4ecd2") + circ(0, -10, 14, SKIN) + path("M-22 0 L22 0 L18 40 L-18 40 Z", "#f4ecd2"), 440, 560, 1.0)
    b += man(700, 700, 1.0, shirt="#2a2a3a", robe="#2a2a3a", beard="#8a6a4a", hair="#8a6a4a", arms="out") + g(line(0, 0, 0, -46, GOLD, 5) + line(-14, -32, 14, -32, GOLD, 5), 790, 590, 1.0) + woman(930, 700, 1.0, dress="#5b8fb9", kerchief=None, hair="#4a3020", arms="up") + man(1140, 700, 1.0, shirt="#9a7a5a", arms="up", beard="#7a5a3a") + woman(1260, 700, 1.0, dress="#7a4a8a", old=True, arms="out", kerchief="#cfcfcf") + man(1400, 700, 1.0, shirt="#c9654a", arms="out")
    return b

@art("35_gallery_collapse")
def _():
    b = sky("day") + clouds(92, 3, 60, 180) + rolling(440, 14, "#c9d398", 93) + meadow(500, "#b0c564", "#7f9a45", 94)
    b += g(manor(0, 0, 1.25), 90, 660, 1.0)
    for i in range(7):
        b += g(rect(-60, -8, 130, 14, "#8a6a3e") + rect(-4, -60, 8, 60, "#8a6a3e"), 420 + i * 95, 760 + (i % 3) * 18, 1.0) if False else ""
    b += g("".join(g(rect(-80, -7, 170, 14, "#a67c4e"), 340 + i * 110, 760 + (i % 3) * 20, 1.0).replace('transform="translate(', 'transform="rotate(' + str((-30, 12, -8, 24, -18, 6)[i % 6]) + ') translate(') for i in range(7)), 0, 0, 1)
    b += "".join(ell(300 + i * 140, 640 + (i % 3) * 30, 130, 60, "#e8e0d0", op(.55)) for i in range(8))
    b += hen(900, 850, 1.5) + "".join(chick(980 + i * 40, 860, 1.6) for i in range(4)) + woman(1200, 880, .95, dress="#8a8a8a", arms="up", kerchief="#cfcfcf", shut=False)
    b += man(1380, 870, .9, shirt="#d9d2c0", arms="up", cap="#7a5a3a") + woman(1500, 880, .9, dress="#7a4a8a", arms="up") + boy(1260, 860, .6, run=True, arms="run", shirt="#c9654a")
    return b

@art("36_porch_carpenter")
def _():
    b = sky("day") + clouds(95, 3, 60, 180) + rolling(440, 14, "#c9d398", 96) + meadow(520, "#b0c564", "#7f9a45", 97)
    b += rect(0, 0, 1600, 620, "#d2b87c", 0, op(.0))
    b += g(manor(0, 0, 1.0), 40, 620, 1.0)
    b += g(rect(0, 0, 480, 30, "#a67c4e") + rect(40, 30, 400, 30, "#8a6a3e") + rect(0, 60, 480, 30, "#7a5a30"), 500, 760, 1.2) + "".join(rect(x, 600, 14, 120, "#6b4426") for x in (520, 1020)) 
    b += man(700, 760, 1.35, shirt="#8a7aa8", robe="#7a5a8a", hair="#cfcfcf", cap="#b8433a", arms="out") + g(rect(0, 0, 0, 0, "none"), 0, 0, 1)
    b += man(1000, 790, 1.15, shirt="#c9a470", apron="#8a6a3e", cap=None, hair="#6b4a2a", beard="#6b4a2a", arms="out") + g(line(0, 0, 0, -160, "#6b4426", 8) + path("M-16 -160 L16 -160 L24 -190 L-24 -190 Z", "#8a8a8a"), 1130, 790, 1.0)
    b += "".join(g(rect(-70, -9, 150, 18, "#8a6a3e"), 1260 + (i % 2) * 40, 820 - i * 24, 1.0).replace('translate(', 'rotate(-60) translate(', 1) for i in range(3)) if False else ""
    b += "".join(g(rect(-8, -170, 16, 170, "#a67c4e"), 1280 + i * 60, 800, 1.0) for i in range(4)) + g(rect(1220, 625, 330, 14, "#8a6a3e"), 0, 0, 1)
    b += cat(1520, 880, 1.2, col="#c9904a")
    return b

@art("37_bridge_fall")
def _():
    b = sky("day") + clouds(98, 3, 60, 180) + rolling(420, 14, "#c9d398", 99) + meadow(480, "#b0c564", "#7f9a45", 100)
    b += path("M0 700 Q400 680 800 720 Q1200 760 1600 700 L1600 900 L0 900 Z", "#6a5238") + path("M200 760 Q700 740 1100 780 L1100 900 L200 900 Z", "#5b8fb9", e=op(.8))
    b += rect(150, 690, 340, 24, "#a67c4e") + rect(950, 700, 340, 24, "#a67c4e") + "".join(rect(500 + i * 80, 700, 70, 20, "#d9b878") for i in range(5))
    b += g(cartw(0, 0, 1.2, barrel=True) + horse(-120, 10, .85), 700, 830, 1.0).replace('transform="translate(700 830)', 'transform="rotate(-24 700 830) translate(700 830)', 1) if False else ""
    b += g(horse(0, 0, .95, col="#d9d2c4", patch="#8a6a4a") + g(cartw(0, 0, 1.3, barrel=True), 330, 0, 1.0) + man(120, -90, .7, shirt="#5b8fb9", arms="up", flip=-1, cap="#7a5a3a"), 600, 790, 1.0)
    b += "".join(ell(560 + i * 90, 800 + (i % 2) * 40, 60, 28, "#e8f4f8", op(.8)) for i in range(6)) + g(rect(0, 0, 110, 110, "#8c5a30", 14) + rect(0, 30, 110, 8, "#4a3220"), 1060, 800, 1.0)
    b += wattle(560, 1100, 1560, 70) + "".join(bush(1250 + i * 160, 560, 1.0, col="#4f7a3a", berries="#8a2a3a", seed=i) for i in range(3)) + cow(1380, 640, .7) + cow(1180, 650, .6, flip=-1) + goat(1500, 640, .8)
    b += woman(220, 690, .95, dress="#b2574a", arms="up") + man(80, 700, .95, shirt="#d9d2c0", arms="up")
    return b

@art("38_drawing_room")
def _():
    b = room("#d9a068", "#a8703c", "#8a5a30", 640) + window(120, 110, 260, 300, view=rect(0, 0, 1600, 900, "#26325a"), day=False, curtain="#c9654a", sk=("#26325a", "#4a5a8a")) + icon_corner(1300, 280, 1.2)
    b += armchair(520, 650, 1.0) + armchair(700, 660, 1.0) + g(rect(0, 0, 0, 0, "none"), 0, 0, 1) + sofa(840, 680, 560, col="#6f8aa8")
    b += "".join(ell(900 + i * 90, 600 + (i % 2) * 40, 22, 14, "#4f6a88", op(.8)) for i in range(5))
    b += woman(1000, 720, 1.05, dress="#c9654a", kerchief=None, arms="fold", hair="#4a3020") + woman(180, 760, 1.0, dress="#8a8a8a", old=True, arms="fold", kerchief="#e8dcc0") + woman(330, 780, 1.0, dress="#7a4a8a", arms="fold", kerchief="#c9a232")
    b += man(1380, 790, 1.35, shirt="#8a5a3a", trousers="#8a7a9a", arms="back", hair="#bfbfbf") + g(rect(-100, 0, 200, 16, "#8a5a30") + rect(-8, 0, 16, 80, "#8a5a30"), 740, 780, 0)
    b += tablew(640, 760, 300, h=90) + candle(640, 770, .7) + glow(640, 640, 320, "#ffd890", .45)
    return b

@art("38b_candle_chest")
def _():
    b = room("#cf9560", "#8a5a30", "#6a4424", 660) + glow(800, 400, 500, "#ffcf7a", .35)
    b += g(rect(0, -110, 400, 110, "#8a5a30", 10) + rect(0, -110, 400, 22, "#a8743f", 10) + rect(190, -90, 20, 30, GOLD) + "".join(g(rect(-8, -50, 16, 50, "#f4ecd2", 3) + path("M-2 -50 l2 -10 l2 10", "none", "#3a2a22", 2), 40 + i * 44, 0, 1.0) for i in range(8) if i % 2 == 0), 400, 800, 1.0)
    b += woman(900, 840, 1.45, dress="#6f8aa8", apron="#f2e6cc", kerchief=None, hair="#4a3020", arms="out", arm_pts=[(-90, -240), (84, -160)]) 
    b += g("".join(circ(i * 24, 0, 12, "none", 'stroke="#c79a4a" stroke-width="5"') for i in range(3)) + g(rect(0, 0, 8, 40, "#c79a4a"), 0, 10, 1.0), 800, 640, 1.0)
    b += man(1280, 800, 1.25, shirt="#d9d2c0", arms="out", beard="#7a5a3a", hair="#cfcfcf", cap="#7a5a3a") + g(path("M0 0 q20 -60 20 -100 q-20 0 -20 100 Z", "#e8dcc0"), 1170, 640, 1.0)
    return b

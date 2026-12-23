"""Pictures, part IV: evenings, the letter, school and the hothouse boy (sections XI-XIV)."""
from artreg import *

def parlor(night=True, fy=650):
    b = room("#d9a068", "#a8703c", "#8a5a30", fy)
    if night:
        b += window(110, 100, 250, 290, view=rect(0, 0, 1600, 900, "#26325a"), day=False, curtain="#c9654a", sk=("#26325a", "#4a5a8a"))
    return b + icon_corner(1320, 250, 1.1)

def clock(x, y, s=1.0, nine=True):
    b = rect(-50, -240, 100, 240, "#6a4424", 8) + circ(0, -170, 38, "#f4ecd2") + circ(0, -170, 38, "none", f'stroke="{GOLD}" stroke-width="5"') + line(0, -170, -30, -170, INK, 4) + line(0, -170, 0, -196, INK, 3) + rect(-6, -110, 12, 70, GOLD, 4) + circ(0, -60, 16, GOLD)
    return g(b, x, y, s)

def yawn(x, y, s, man_=False):
    cy = y - (262 if man_ else 250) * s + 12 * s
    return ell(x, cy, 9 * s, 13 * s, "#7a2a2a")

def laugh(x, y, s, man_=False):
    cy = y - (262 if man_ else 250) * s + 10 * s
    return path(f"M{x-14*s:.0f} {cy-4*s:.0f} Q{x:.0f} {cy+22*s:.0f} {x+14*s:.0f} {cy-4*s:.0f} Z", "#7a2a2a")

def snow_izba(x, y, s=1.0, **k):
    return izba(x, y, s, **k) + g(poly([(-24, -145), (150, -250), (324, -145), (300, -150), (150, -236), (0, -150)], "#ffffff", op(.95)) + path("M-30 -148 Q150 -170 330 -148", "none", "#f4f8fa", 12), x, y, s)

@art("39_guests_yawning")
def _():
    b = parlor() + clock(1040, 650, 1.2) + sofa(520, 680, 520, col="#6f8aa8") + armchair(340, 680, 1.0) + armchair(1200, 700, 1.0)
    b += woman(640, 730, 1.05, dress="#c9654a", kerchief=None, hair="#4a3020", arms="fold") + yawn(640, 730, 1.05) + man(840, 740, 1.05, shirt="#d9d2c0", arms="fold", hair="#cfcfcf", beard="#7a5a3a") + yawn(840, 740, 1.05, True)
    b += woman(330, 760, 1.05, dress="#8a8a8a", old=True, kerchief="#e8dcc0", arms="up") + yawn(330, 760, 1.05) + man(1180, 780, 1.1, shirt="#9a7a5a", arms="up", cap="#7a5a3a") + yawn(1180, 780, 1.1, True)
    b += tablew(760, 780, 260, h=70) + candle(760, 790, .6) + glow(760, 700, 260, "#ffd890", .4) + boy(980, 800, .75, shirt="#f4f0e4", pants="#f4f0e4", shut=True)
    return b

@art("39b_dates_argument")
def _():
    b = parlor() + sofa(120, 690, 560, col="#6f8aa8") + armchair(1180, 690, 1.0)
    b += woman(520, 760, 1.35, dress="#c9654a", kerchief=None, hair="#4a3020", arms="up") + man(1000, 770, 1.35, shirt="#8a5a3a", hair="#bfbfbf", arms="out", cap=None)
    b += boy(300, 740, .8, shirt="#f4f0e4", pants="#f4f0e4", shut=True) + zzz(330, 590, 1.0)
    b += tablew(760, 700, 200, h=70) + plate(760, 700, 36, "#c9a470") + g("".join(path(f"M{i*40} 0 q20 -26 40 0 Z", "#d99a4a") for i in range(3)), 700, 700, 1.0)
    b += g(circ(0, 0, 50, "#fff6dc") + "".join(ell(math.cos(a) * 20, math.sin(a) * 14, 9, 6, "#8a5a30") for a in (0, 2, 4)), 760, 480, 1.0) + glow(760, 480, 120, "#ffe8b0", .4)
    return b

@art("39c_human_life")
def _():
    b = parlor() + sofa(480, 690, 520, col="#6f8aa8") + armchair(380, 700, 1.0) + armchair(1250, 700, 1.0)
    b += man(800, 780, 1.5, shirt="#8a5a3a", trousers="#8a7a9a", hair="#bfbfbf", arm_pts=[(-100, -300), (90, -150)], cap=None)
    b += woman(620, 740, 1.0, dress="#c9654a", kerchief=None, hair="#4a3020", arms="fold") + woman(1100, 750, 1.0, dress="#7a4a8a", kerchief="#c9a232", arms="fold") + man(1260, 780, 1.0, shirt="#d9d2c0", arms="fold", shut=True, beard="#7a5a3a") 
    b += bubble(330, 250, 220, 150, rect(100, 100, 480, 300, "#fff6dc") + g(path("M-40 0 Q0 30 40 0 L30 -26 L-30 -26 Z", "#c9904a") + circ(0, -34, 14, SKIN), 220, 300, 1.2) + g(circ(0, 0, 20, "none", f'stroke="{GOLD}" stroke-width="8"') + circ(30, 0, 20, "none", f'stroke="{GOLD}" stroke-width="8"'), 340, 260, 1.0) + g(line(0, -60, 0, 20, "#6a4424", 10) + line(-26, -34, 26, -34, "#6a4424", 10), 460, 310, 1.0))
    b += tablew(1000, 780, 200, h=60) + candle(1000, 790, .6) + glow(1000, 700, 240, "#ffd890", .35)
    return b

@art("40_laughter")
def _():
    b = parlor() + armchair(300, 700, 1.0) + sofa(460, 690, 560, col="#6f8aa8") + armchair(1260, 700, 1.0)
    for x, c in ((420, "#c9654a"), (760, "#7a4a8a")):
        b += woman(x, 770, 1.15, dress=c, kerchief=None, hair="#4a3020", arms="up", shut=True) + laugh(x, 770, 1.15)
    b += man(580, 780, 1.15, shirt="#8a5a3a", hair="#bfbfbf", arms="out", shut=True) + laugh(580, 780, 1.15, True) + man(1040, 790, 1.15, shirt="#d9d2c0", arms="up", shut=True, beard="#7a5a3a") + laugh(1040, 790, 1.15, True)
    b += woman(1230, 790, 1.1, dress="#8a8a8a", old=True, arms="up", shut=True, kerchief="#e8dcc0") + laugh(1230, 790, 1.1) + boy(880, 820, .85, shirt="#f4f0e4", pants="#f4f0e4", shut=True, arms="up")
    b += man(900, 790, 1.15, shirt="#9a7a5a", arms="fold", cap=None) + path("M876 540 l24 4", "none", "#c9654a", 5) 
    b += g(rect(0, 0, 170, 20, "#8a5a30") + rect(10, 20, 10, 30, "#6a4424") + rect(150, 20, 10, 30, "#6a4424") + path("M0 50 q-30 0 -30 -20 M170 50 q30 0 30 -20", "none", "#6a4424", 8), 1360, 850, .9)
    return b

@art("41_itchy_nose")
def _():
    b = parlor() + clock(1170, 650, 1.5) + sofa(120, 690, 520, col="#6f8aa8")
    b += man(700, 780, 1.45, shirt="#8a5a3a", trousers="#8a7a9a", hair="#bfbfbf", arm_pts=[(-8, -255), (50, -140)], cap=None) + woman(420, 760, 1.15, dress="#c9654a", kerchief=None, hair="#4a3020", arm_pts=[(-30, -230), (36, -230)]) + woman(200, 780, 1.05, dress="#7a4a8a", arms="out", kerchief="#c9a232")
    b += tablew(980, 790, 300, cloth="#f4ecd2", h=60) + g(rect(-10, -80, 20, 80, "#cfe6dc", 6) + rect(-6, -100, 12, 24, "#cfe6dc"), 940, 790, 1.0) + "".join(g(path("M-12 0 L12 0 L8 -26 L-8 -26 Z", "#e8f0f4"), 1010 + i * 40, 790, 1.0) for i in range(3))
    b += man(1380, 850, .95, shirt="#9a7a5a", arms="out", shut=True) + g(rect(0, 0, 0, 0, "none"), 0, 0, 1)
    return b

@art("42_cards_weeping")
def _():
    b = room("#d0d4c8", "#b0b4a8", "#9a7a54", 640) + window(1090, 100, 300, 320, view=rolling(250, 12, "#6a7a60", 3), day=True, curtain="#c9654a", sk=("#b8bfc4", "#d8d8d0")) + icon_corner(400, 250, 1.2)
    b += tablew(800, 600, 760, cloth="#c9654a", h=140) + samovar(1000, 606, .8) + "".join(cup(x, 604, .7) for x in (560, 680, 900)) + g(ell(0, 0, 40, 12, "#f4f0e4") + ell(0, -8, 32, 9, "#a8334a"), 780, 604, 1.0) + "".join(g(rect(0, 0, 40, 56, "#f4f0e4", 4) + circ(20, 28, 8, "#b8433a"), 600 + i * 50, 586 - i * 4, 1.0) for i in range(3))
    b += woman(520, 740, 1.35, dress="#7a4a8a", kerchief="#cfcfcf", old=True, arm_pts=[(-20, -250), (30, -240)], shut=True) + woman(1000, 740, 1.3, dress="#5b8fb9", kerchief="#c9a232", old=True, arms="up", shut=True)
    b += "".join(ell(460 + i * 8, 700 - i * 4 + 40 * (i % 2), 6, 10, "#8fc2d9", op(.9)) for i in range(2)) + g(rect(-4, 0, 60, 46, "#f4f0e4", 6), 560, 600, 1.0)
    return b

@art("43_stove_fumes")
def _():
    b = room("#d9a068", "#a8703c", "#8a5a30", 660) + stove(1240, 660, 1.3, w=260, h=400)
    b += "".join(path(f"M{1260 + i*40} 250 q20 -40 0 -80 q-20 -40 0 -80", "none", "#8a8a8a", 14, op(.45)) for i in range(4)) + door(110, 640, 190, 440, "#8a5a30", ajar=True) + g(snowfall(5, 20), 0, 0, 1) if False else ""
    b += g(sleeper(0, 0, 1.3, shirt="#b8433a", cover="#c9654a") + "".join(ell(30 + i * 22, -64, 20, 10, "#6a9a4a") for i in range(2)), 360, 800, 1.0) + g(sleeper(0, 0, 1.3, shirt="#5b8fb9", cover="#7a8aa8", flip=1) + "".join(circ(-24 + i * 48, -56, 8, "#b8334a") for i in range(2)) + circ(-24, -56, 0, "#b8334a"), 760, 860, 1.0)
    b += g(sleeper(0, 0, 1.2, shirt="#d9d2c0", cover="#e8dcc0", flip=-1), 1100, 850, 1.0) + g(rect(0, 0, 60, 70, "#f4f0e4", 8) + rect(10, -20, 40, 24, "#e8dcc0"), 520, 700, 1.0)
    b += man(220, 760, 1.1, shirt="#f4f0e4", arms="out", shut=True) + g(rect(-40, 0, 80, 4, "#e8f0f4"), 220, 770, 1.0) + woman(1000, 720, 1.0, dress="#7a4a8a", arms="up", shut=True)
    return b

@art("44_letter_arrives")
def _():
    b = parlor(False) + window(110, 100, 250, 290, view=rolling(250, 14, "#6a8a4a", 3), curtain="#c9654a", sk=SKY["gold"])
    b += tablew(700, 680, 760, cloth="#c9654a", h=140) + samovar(520, 690, 1.0) + "".join(cup(x, 684, .6) for x in (800, 900, 1000))
    b += man(1250, 790, 1.2, shirt="#a8743f", robe="#a8743f", hair="#6b4a2a", beard="#6b4a2a", arms="out", flip=-1) + g(rect(0, 0, 70, 46, "#fbf4e0", 3) + path("M0 0 L35 26 L70 0", "none", "#c9b890", 3) + circ(35, 26, 7, "#b8334a"), 1080, 470, 1.4) + glow(1115, 500, 170, "#fff1b8", .6)
    for x, y, s, f, c in ((640, 830, 1.2, "w", "#c9654a"), (880, 830, 1.15, "m", "#8a5a3a"), (330, 820, 1.1, "w", "#8a8a8a")):
        b += (woman(x, y, s, dress=c, kerchief=None, hair="#4a3020", arms="up") if f == "w" else man(x, y, s, shirt=c, hair="#bfbfbf", arms="up", cap=None))
        b += poly([(x + 22 * s, y - (250 if f == "w" else 262) * s), (x + 62 * s, y - (240 if f == "w" else 252) * s), (x + 22 * s, y - (232 if f == "w" else 246) * s)], "#e0b088")
    return b

@art("45_letter_writing")
def _():
    b = room("#cfa070", "#8f6038", "#6a4424", 640) + window(1100, 100, 280, 300, view=rolling(250, 14, "#6a8a4a", 3), curtain="#c9654a", sk=SKY["gold"])
    b += man(640, 790, 1.5, shirt="#8a5a3a", robe="#6a4a7a", hair="#bfbfbf", arm_pts=[(-30, -140), (60, -150)], cap=None) + g("".join(circ(dx, -278, 14, "none", 'stroke="#3a2a22" stroke-width="3"') for dx in (-14, 14)), 640, 790, 1.5)
    b += rect(260, 650, 760, 160, "#7a4a28") + rect(240, 640, 800, 24, "#a8743f", 6) + g(rect(0, 0, 220, 14, "#f4f0e4") + path("M20 -2 q30 -8 20 -14 M70 -2 q40 -10 30 -16", "none", "#3a2a22", 3), 560, 640, 1.0)
    b += g(rect(0, -50, 50, 50, "#2a2a3a", 6) + line(20, -50, 40, -130, "#e8dcc0", 6), 330, 640, 1.0)
    b += woman(1230, 790, 1.2, dress="#c9654a", kerchief=None, hair="#4a3020", arms="out", flip=-1) + g(door(0, 0, 150, 420, "#7a4a28", ajar=True), 1450, 650, 1.0) if False else woman(1230, 790, 1.2, dress="#c9654a", kerchief=None, hair="#4a3020", arms="out", flip=-1)
    b += boy(120, 860, .6, run=False, shirt="#c9654a", arms="out") + man(240, 870, .8, shirt="#9a7a5a", arms="out", cap=None) + g(path("M0 0 q10 -10 20 0", "none", INK, 0), 0, 0, 1)
    return b

@art("46_gazette_reading")
def _():
    b = parlor() + sofa(780, 690, 520, col="#6f8aa8") + armchair(1020, 700, 1.0)
    b += g(rect(0, 0, 320, 18, "#8a5a30") + "".join(rect(10 + i * 50, -80 - (i % 2) * 20, 40, 80 + (i % 2) * 20, c) for i, c in enumerate(("#8a3a3a", "#3a5a8a", "#6a8a3a", "#c9a232", "#7a4a8a", "#8a3a3a"))), 120, 780, 1.0) 
    b += man(520, 800, 1.5, shirt="#8a5a3a", robe="#6a4a7a", hair="#bfbfbf", arm_pts=[(-40, -190), (60, -190)], cap=None) + g(rect(-120, -190, 240, 200, "#f4f0e4", 4) if False else rect(0, 0, 0, 0, "none"), 0, 0, 1)
    b += g(rect(-62, -220, 124, 90, "#f4f0e4", 4) + "".join(line(-50, -208 + i * 14, 50, -208 + i * 14, "#8a7a6a", 3) for i in range(6)) + line(0, -220, 0, -130, "#cfc8b4", 2), 520, 800, 1.5)
    b += woman(840, 780, 1.05, dress="#7a4a8a", kerchief="#c9a232", arms="fold", shut=True) + man(1010, 790, 1.05, shirt="#d9d2c0", arms="fold", cap="#7a5a3a", shut=True) + man(1260, 800, 1.1, shirt="#9a7a5a", arms="fold", beard="#7a5a3a", hair="#6b4a2a", cap=None) + zzz(860, 570, .8)
    b += g("".join(circ(dx, -282, 14, "none", 'stroke="#3a2a22" stroke-width="3"') for dx in (-14, 14)), 520, 800, 1.5)
    b += tablew(700, 820, 160, h=60) if False else ""
    return b

@art("47_monday_departure")
def _():
    b = sky("day") + clouds(101, 3, 60, 180) + rolling(420, 14, "#c9d398", 102) + meadow(500, "#b0c564", "#7f9a45", 103)
    b += g(manor(0, 0, .9), 60, 560, 1.0) + g(rect(-60, -180, 16, 180, "#6b4426") + rect(80, -180, 16, 180, "#6b4426"), 800, 640, 1.0)
    b += horse(1180, 790, 1.15, col="#f0e8d8", patch="#7a5a3a") + cartw(1000, 810, 1.5) + g(rect(0, -70, 120, 80, "#c9a470", 6) + rect(10, -92, 36, 30, "#e8dcc0", 8) + rect(70, -90, 30, 24, "#d9a060", 6), 920, 770, 1.3)
    b += man(1380, 850, 1.05, shirt="#9a7a5a", arms="out", cap="#7a5a3a", hair="#6b4a2a")
    b += woman(520, 860, 1.15, dress="#c9654a", kerchief=None, hair="#4a3020", arms="out", flip=1) + boy(700, 860, .95, shirt="#5b8fb9", arms="down", shut=False) + g(path("M-8 -14 Q0 -22 8 -14", "none", "#9a4a3a", 3), 700, 860 - 158 + 0, .95) + g(ell(0, 0, 18, 28, "#8fc2d9", op(.8)), 722, 700, 1.0)
    b += g("".join(g(path("M-20 0 q20 -26 40 0 q-10 14 -20 8 q-10 6 -20 -8 Z", "#d99a4a"), 0, 0, 1) for _ in range(1)), 640, 760, 1.3)
    return b

@art("48_mother_eyes")
def _():
    b = room("#e0c288", "#bf9456", "#9a6a3a", 640) + window(1150, 100, 270, 300, view=rolling(250, 14, "#6a8a4a", 3), curtain="#e08a7a", sk=SKY["gold"]) + icon_corner(200, 240, 1.1)
    b += tablew(860, 700, 620, cloth="#f4ecd2", h=150) + "".join(plate(700 + i * 100, 700, 44, "#d9a060") for i in range(3)) + samovar(1100, 710, .8)
    b += woman(560, 880, 1.55, dress="#c9654a", apron="#f2e6cc", kerchief=None, hair="#4a3020", arm_pts=[(110, -270), (90, -200)]) + boy(840, 880, 1.45, shirt="#f4f0e4", pants="#8a6a48", arms="down")
    b += g(path("M-14 -4 q14 -10 28 0", "none", "#9a4a3a", 4) + circ(-13, -42, 5, "#fff") + circ(13, -42, 5, "#fff") + circ(-13, -42, 2.6, INK) + circ(13, -42, 2.6, INK), 840, 880 - 172 * 1.45 + 44, 1.45)
    return b

@art("49_german_gate")
def _():
    b = sky("day") + clouds(104, 3, 60, 180) + rolling(420, 14, "#c9d398", 105) + meadow(500, "#b0c564", "#7f9a45", 106)
    b += g(manor(0, 0, .9), 920, 600, 1.0) + g(rect(-70, -260, 18, 260, "#6b4426") + rect(250, -260, 18, 260, "#6b4426") + rect(-52, -230, 302, 120, "#8a5a30") + path("M-52 -230 L250 -110 M250 -230 L-52 -110", "none", "#6b4426", 8), 280, 700, 1.0)
    b += man(210, 830, 1.35, shirt="#3f5a4a", trousers="#2a2a3a", cap="#3a3a4a", beard="#c9a45a", arms="out", flip=1) + woman(560, 840, 1.2, dress="#c9654a", kerchief=None, hair="#4a3020", arms="out") + man(760, 850, 1.2, shirt="#8a5a3a", robe="#6a4a7a", hair="#bfbfbf", arms="out", cap=None, flip=-1)
    b += boy(640, 860, .8, shirt="#f4f0e4", pants="#f4f0e4", arms="down") + g(path("M0 0 l22 -18 l-8 26 Z", "#cfcfcf"), 80, 660, 1.0) + g(path("M-10 0 q20 -24 40 0", "none", INK, 0), 0, 0, 1)
    b += horse(1350, 860, .9, patch="#8a6a4a") + cartw(1200, 870, 1.2)
    return b

@art("49b_old_clerks")
def _():
    b = sky("grey") + clouds(107, 4, 40, 200, "#ffffff", .7) + rolling(520, 20, "#b8b49a", 108)
    b += path("M0 560 L560 560 L640 900 L0 900 Z", "#8a7a5a") + path("M1600 560 L1040 560 L960 900 L1600 900 Z", "#8a7a5a") + path("M560 560 Q800 700 1040 560 L960 900 L640 900 Z", "#2a2420")
    b += g(rect(0, 0, 520, 40, "#f4ecd2", 18) + circ(0, 20, 22, "#f4ecd2") + circ(520, 20, 22, "#f4ecd2") + rect(230, -4, 60, 48, "#b8334a", 4) + line(0, 18, 520, 18, "#d9ccb0", 3), 540, 560, 1.0)
    b += man(180, 560, .95, shirt="#4a3a3a", trousers="#3a3a4a", hair="#8a8a8a", beard="#cfcfcf", arms="out", cap=None) + man(1380, 560, .95, shirt="#2a4a6a", trousers="#2a2a3a", hair="#6b4a2a", arms="out") 
    b += g(man(0, 0, 1.0, shirt="#6a5a4a", trousers="#3a3a4a", hair="#cfcfcf", beard="#cfcfcf", arms="down", cap=None) + g(rect(0, 0, 70, 60, "#e8dcc0", 6) + rect(10, 8, 50, 8, "#b8a880"), 50, -90, 1.0), 360, 860, 1.0)
    b += bubble(350, 200, 300, 150, rect(50, 50, 600, 300, "#fff6dc") + g(path("M-44 0 L-40 -110 L40 -110 L44 0 Z", "#2a4a6a") + rect(-44, -110, 88, 14, GOLD) + "".join(circ(0, -80 + i * 24, 6, GOLD) for i in range(3)) + rect(-60, -110, 18, 70, "#2a4a6a") + rect(42, -110, 18, 70, "#2a4a6a") + circ(0, -140, 28, SKIN) + path("M-30 -150 Q0 -186 30 -150 Z", "#6b4a2a"), 270, 340, 1.4) + g(boy(0, 0, .6, shirt="#5b8fb9"), 460, 340, 1.0))
    return b

@art("50_zakharka_stockings")
def _():
    b = room("#e0c288", "#bf9456", "#9a6a3a", 650) + window(1180, 100, 250, 280, view=rolling(250, 14, "#6a8a4a", 3), curtain="#e08a7a", sk=SKY["gold"])
    b += g(rect(0, 0, 640, 40, "#6a4424") + rect(0, -130, 30, 170, "#6a4424") + rect(610, -200, 30, 240, "#6a4424") + rect(20, -110, 600, 100, "#f4ecd2", 10) + path("M200 -110 Q420 -150 610 -100 L610 -20 L200 -20 Z", "#8a3a3a"), 220, 760, 1.0)
    b += boy(480, 790, 1.55, shirt="#f4f0e4", pants="#f4f0e4", arms="out") + g(rect(0, -14, 150, 40, "#f4f0e4", 18) + rect(-24, -20, 40, 56, "#f4f0e4", 12), 540, 600, 1.0) + g("".join(g(path("M0 -14 L4 -4 L14 -4 L6 4 L10 14 L0 8 L-10 14 L-6 4 L-14 -4 L-4 -4 Z", "#ffd34a"), 0, 0, 1) for _ in range(1)), 770, 560, 1.4)
    b += man(860, 830, .95, shirt="#9a7a5a", arms="up", flip=-1, cap=None, hair="#6b4a2a") + g("".join(man(0, 0, .85, shirt=c, arms="down", cap=None) for c in ("#5b8fb9",)), 1060, 860, 1.0) + man(1220, 860, .85, shirt="#c9654a", arms="down") + man(1380, 870, .85, shirt="#8a8a8a", arms="out")
    return b

@art("51_hothouse_flower")
def _():
    b = sky("day") + clouds(109, 3, 60, 200) + rolling(500, 14, "#c9d398", 110) + meadow(560, "#b0c564", "#7f9a45", 111)
    gl = rect(780, 200, 640, 560, "#d8eef2", 0, op(.35)) + poly([(760, 200), (1100, 60), (1440, 200)], "#d8eef2", op(.45)) + "".join(line(780 + i * 128, 200, 780 + i * 128, 760, "#f4f0e4", 6) for i in range(6)) + line(780, 400, 1420, 400, "#f4f0e4", 6) + line(780, 600, 1420, 600, "#f4f0e4", 6) + rect(770, 750, 660, 22, "#f4f0e4")
    plants = "".join(path(f"M{x} 740 q-40 -120 {d} -220 q60 80 {-d*.3:.0f} 220", "#3f8a4a") for x, d in ((850, -60), (900, 40), (1340, 60), (1390, -40))) + g(circ(0, 0, 28, "#f4a44a") + circ(0, 0, 14, "#d9576a"), 860, 500, 1.0) + g(circ(0, 0, 24, "#d9576a") + circ(0, 0, 12, "#f4d35e"), 1380, 470, 1.0)
    b += gl + plants + g(rect(-60, -30, 120, 30, "#b8643a", 6) + rect(-50, -70, 100, 44, "#b8643a", 6), 1100, 750, 1.0)
    b += g("".join(g(ell(0, 0, 34, 80, c), 0, 0, 1).replace('transform="translate(0 0) scale(1.000 1.000)"', f'transform="rotate({a})"') for a, c in ((0, "#f4a44a"), (60, "#f4a44a"), (-60, "#f4a44a"), (120, "#f4d35e"), (-120, "#f4d35e"))), 1100, 590, 1.0) if False else ""
    b += "".join(ell(1100 + 78 * math.sin(math.radians(a)), 580 - 78 * math.cos(math.radians(a)), 22, 44, c) for a, c in ((0, "#f4a44a"), (60, "#f4d35e"), (-60, "#f4d35e"), (120, "#f4a44a"), (-120, "#f4a44a"), (180, "#f4d35e"))) + boy(1100, 740, 1.1, shirt="#5b8fb9", arms="out")
    b += woman(420, 850, 1.2, dress="#c9654a", kerchief=None, hair="#4a3020", arms="up") + man(250, 860, 1.2, shirt="#8a5a3a", robe="#6a4a7a", hair="#bfbfbf", arms="up", cap=None) + woman(600, 870, 1.0, dress="#8a8a8a", old=True, kerchief="#e8dcc0", arms="out")
    b += woman(100, 880, .95, dress="#7a4a8a", kerchief="#c9a232", arms="up")
    return b

@art("52_snowballs")
def _():
    b = sky("winter") + clouds(112, 4, 40, 200, "#ffffff", .8) + rolling(440, 14, "#e4eaf0", 113) + snow_ground(480, "#f6f3ea", "#d9e2ea", 114)
    b += snow_izba(60, 620, 1.1, wall="#a8743f") + snow_izba(980, 580, .8, wall="#9a6a3a", smokes=True) + birch(760, 600, .9, seed=2, bare=True, snow=True) + birch(1500, 640, 1.0, seed=3, bare=True, snow=True)
    b += "".join(boy(1130 + i * 100, 790 + (i % 2) * 40, .75, shirt=c, hair="#6b4a2a", arms="up", cap="#8a5a3a") for i, c in enumerate(("#c9654a", "#5b8fb9", "#8a8a6a", "#7a4a8a")))
    b += boy(500, 840, 1.15, shirt="#f4f0e4", pants="#8a6a48", run=True, arms="run") + "".join(g(circ(0, 0, 12, "#ffffff") + circ(0, 0, 12, "none", 'stroke="#cfd8e0" stroke-width="2"'), 740 + i * 120, 760 - i * 14, 1.0) for i in range(3))
    b += snowfall(115, 120) + g(path("M0 0 l90 0 M10 22 l110 0 M-6 -22 l76 0", "none", "#ffffff", 6, op(.8)), 300, 780, 1.0)
    return b

@art("53_chase_home")
def _():
    b = sky("winter") + clouds(116, 4, 40, 200, "#ffffff", .8) + rolling(440, 14, "#e4eaf0", 117) + snow_ground(480, "#f6f3ea", "#d9e2ea", 118)
    b += snow_izba(1000, 600, 1.0, wall="#a8743f", smokes=True) + snow_izba(40, 600, .9) 
    for i, (x, c) in enumerate(((220, "#9a7a5a"), (380, "#5b8fb9"), (520, "#c9654a"), (640, "#d9d2c0"))):
        b += man(x, 820 + (i % 2) * 20, .95, shirt=c, arms="up", cap=None, flip=1)
    b += dog(150, 870, 1.0, col="#6b5a4a") + dog(760, 880, 1.0, col="#8a6a48")
    b += g(path("M-70 0 Q-80 -100 0 -130 Q80 -100 70 0 Z", "#c9904a") + path("M-60 -20 Q0 -60 60 -20 L60 0 L-60 0 Z", "#8a3a3a") + circ(0, -150, 34, SKIN) + circ(-10, -156, 4, INK) + circ(12, -156, 4, INK) + path("M-30 -160 Q0 -200 30 -160 Z", "#e8c070") + path("M-34 -150 Q0 -190 34 -150 Q0 -120 -34 -150 Z", "#c9904a", e=op(.0)), 1180, 840, 1.2) + man(1060, 860, 1.0, shirt="#9a7a5a", arms="out", cap=None) + man(1310, 860, 1.0, shirt="#5b8fb9", arms="out", cap=None)
    b += woman(1450, 880, .95, dress="#c9654a", kerchief=None, hair="#4a3020", arms="up") + snowfall(119, 90)
    return b

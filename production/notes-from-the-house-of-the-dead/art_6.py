#!/usr/bin/env python3
"""Block 6 (I.6-I.7): the people scenes; the no-people scenes are in art_6h."""
from dead_common import *
try:
    import art_6h as H
except ImportError:
    H = None


def b6_day(hz=560, seed=3, top="#8a98b0", mid="#c9d0dc", bot="#ece4d6"):
    return sky_winter(top, mid, bot, hz + 40) + hill(hz, "#aebccd", seed, 14) + snow_ground(hz + 40, seed)


def b6_dog(x, y, s=1.0, flip=1):
    b = ell(0, -40, 46, 22, "#1e1a1c") + ell(-8, -42, 18, 12, "#f0ece4") + circ(52, -62, 20, "#1e1a1c") + path("M64 -70 L84 -58 L66 -52 Z", "#1e1a1c") + ell(46, -80, 7, 12, "#141012")
    b += circ(58, -66, 3, "#fff") + circ(80, -59, 4, "#000")
    for a in (-30, -12, 22, 36):
        b += line(a, -30, a, -2, "#1e1a1c", 9)
    b += path("M-44 -48 Q-70 -70 -66 -86", "none", "#1e1a1c", 8)
    return g(b, x, y, s, flip)


def b6_bench(x, y, w=320):
    return rect(x - w / 2, y - 100, w, 16, "#7a5a34", 4) + rect(x - w / 2 + 14, y - 84, 14, 84, "#4a3220") + rect(x + w / 2 - 28, y - 84, 14, 84, "#4a3220")


def b6_log(x, y, w=260, s=1.0):
    return g(rect(-w / 2, -34, w, 34, "#6a4a2c", 16) + ell(w / 2, -17, 10, 17, "#a07c4c") + line(-w / 2 + 20, -20, w / 2 - 30, -20, "#4a3220", 3), x, y, s)


def b6_kal(x, y, n=4, s=1.0):
    return g("".join(ell(i * 30 - 45, -j * 14, 24, 11, "#c89048", "") + ell(i * 30 - 45, -j * 14, 8, 4, "#7a5428") for j in range(2) for i in range(n)), x, y, s)


def b6_soldiers(xs, y, s=.9, flip=1):
    return "".join(soldier(x, y, s, flip if x < 800 else -flip) for x in xs)


def column_at_gate():
    b = vgrad(0, 0, W, 600, "#9aa6ba", "#d8d4cc", "#ece4d6") + snow_ground(560, 4)
    b += palisade(0, W, 580, 270, seed=4) + gate(800, 600, 1.1) + rect(1060, 380, 220, 220, "#6a5238") + path("M1040 380 L1170 320 L1300 380 Z", "#4a3a2c")
    for i in range(6):
        b += convict(300 + i * 120, 690, .78, 1)
    for i in range(6):
        b += convict(280 + i * 130, 830, 1.0, 1, coat=CONV2 if i == 2 else CONV)
    b += sergeant(1020, 740, .9, -1, arm=[(30, 50), (60, 20)])
    b += soldier(150, 760, .95) + soldier(1380, 880, 1.05, -1) + soldier(110, 880, 1.05) + soldier(1400, 740, .9, -1)
    b += officer(1220, 700, .85, -1)
    return b


def townsman_alms():
    b = b6_day(520, 5) + rect(0, 560, W, 40, "#b9b2a4", 0, op(.5))
    b += peasant(260, 800, 1.2, 1, coat="#4a3c34", hair="#3a2a1a", beard=("#3a2a1a", 22), arm=[(40, 60), (90, 40)])
    b += convict(620, 800, 1.2, -1, arm=[(30, 40), (60, 90)], arm2=[(10, 40), (-20, -20)])
    b += circ(560, 640, 6, "#e8e8f0")
    for i, x in enumerate((900, 1040, 1180, 1320)):
        b += convict(x, 770 + (i % 2) * 40, .95, -1)
    b += soldier(1480, 820, 1.0, -1) + soldier(760, 700, .7, -1)
    return b


def skuratov_sings():
    b = b6_day(540, 6)
    b += rect(0, 590, W, 80, "#cfc8bc", 0, op(.5))
    for i, x in enumerate((220, 380, 1180, 1330, 1470)):
        b += convict(x, 720 + (i % 2) * 40, .9, 1, tilt=3)
    b += soldier(80, 780, .9) + soldier(1560, 770, .9, -1)
    b += skuratov(800, 860, 1.45, 1, arm=[(50, -20), (70, -90)], arm2=[(-40, -10), (-70, -70)], tilt=-6)
    b += irons(800, 862, 1.45).replace("<g", '<g opacity="1"', 1)
    b += "".join(path(f"M{980+i*50} {320-i*30} q14 -18 28 0", "none", "#5a3a24", 4, op(.5)) for i in range(3))
    return b


def luka_kuzmich():
    b = b6_day(520, 7)
    for x in (260, 420, 1250, 1400):
        b += convict(x, 740 + (x % 3) * 20, .85, 1 if x < 800 else -1, tilt=-5)
    b += skuratov(560, 860, 1.4, 1, arm=[(40, 30), (80, -10)])
    b += convict(1000, 850, 1.0, -1, wide=.55, tall=.82, hair="#6a4a2a", arm=[(30, 30), (50, 10)], style="short")
    b += soldier(1530, 730, .8, -1)
    return b


def patched_sheepskin():
    b = vgrad(0, 0, W, 900, "#a9b4c4", "#d8d4cc", "#ece4d6") + snow_ground(580, 8)
    b += rect(0, 300, 500, 300, "#6a5238") + rect(0, 290, 500, 20, "#4a3a2c") + rect(1100, 340, 500, 260, "#6a5238")
    b += g(skuratov(0, 0, 1, 1, coat="#8a6a48", arm=[(18, 62), (40, 20)]) + "".join(rect(x, y, w, h, c, 3) for x, y, w, h, c in
        ((-34, -250, 36, 30, "#5a4630"), (6, -210, 40, 34, "#a08060"), (-28, -170, 30, 44, "#4a3a2a"), (14, -140, 36, 28, "#9a7a58"), (-40, -300, 30, 26, "#b09468"))), 800, 880, 1.7)
    b += convict(320, 800, 1.1, 1, tilt=-4) + convict(1300, 820, 1.1, -1, tilt=4)
    return b


def useless_man():
    b = b6_day(540, 9)
    b += convict(520, 850, 1.45, 1, hair="#241a10", moust="#241a10", wide=1.1, arm=[(10, 70), (0, 130)], tilt=8)
    b += skuratov(1180, 700, .85, -1, arm=[(40, -10), (60, -70)], arm2=[(-30, -10), (-50, -60)], tilt=-6)
    b += convict(900, 760, .9, 1, tilt=3)
    b += soldier(1500, 760, .9, -1) + convict(180, 740, .85, 1)
    return b


def peasants_far_bank():
    b = b6_day(430, 10) + vgrad(0, 440, W, 190, "#d8e0ea", "#c4ceda") + rect(0, 430, W, 6, "#8a96a8")
    for i in range(7):
        b += man(200 + i * 190, 520 + (i % 2) * 14, .26, 1, coat="#6a5a44", trousers="#4a4036", beard=("#6a4a2a", 20))
    b += rect(0, 640, W, 260, "#dfe6ee")
    for i, x in enumerate((250, 560, 900, 1250)):
        b += b6_log(x, 770 + (i % 2) * 40, 300, 1.1)
        b += convict(x - 30, 770 + (i % 2) * 40 + 62, 1.0, 1 if i % 2 else -1, sit=True, chained=False, arm=[(20, 50), (50, 20)])
        b += path(f"M{x+10} {770-90+(i%2)*40} q14 -20 -4 -40", "none", "#fff", 6, op(.5))
    b += soldier(60, 860, 1.1) + soldier(1540, 880, 1.15, -1) + soldier(800, 640, .55, 1)
    return b


def kalach_woman():
    b = b6_day(520, 11)
    b += peasantwoman(380, 820, 1.35, 1, dress="#8a4a3a", hair="#d8c0a0", arm=[(50, 40), (90, 60)]) + b6_kal(460, 700, 5, 1.2)
    b += rect(430, 704, 140, 8, "#7a5a34")
    b += baklushin(820, 840, 1.35, -1, arm=[(40, 40), (70, 0)], tilt=-4)
    b += convict(1100, 780, 1.0, -1) + convict(1260, 800, 1.0, -1, tilt=3) + convict(1420, 780, .95, -1)
    b += soldier(100, 700, .8) + soldier(1000, 640, .7, -1)
    b += g(b6_kal(0, 0, 3), 700, 830, 1)
    return b


def overseer_ivan():
    b = b6_day(500, 12) + rect(0, 520, W, 12, "#9fb0c4")
    b += vgrad(0, 530, W, 120, "#cdd9e6", "#b8c6d6") + rect(0, 640, W, 260, "#dfe6ee")
    b += path("M1100 600 Q1280 470 1500 600 L1500 640 L1100 640 Z", "#4a3a2c") + path("M1130 600 Q1290 520 1470 600", "none", "#2a1c14", 8)
    b += sergeant(520, 880, 1.5, -1, coat="#4a4e44", arm=[(60, 30), (130, -20)], arm2=[(-10, 50), (20, 100)])
    b += line(640, 560, 760, 440, "#5a3a20", 8)
    for i, x in enumerate((820, 1000, 1180, 1340)):
        y = 780 + (i % 2) * 50
        b += b6_log(x, y, 280, 1.0) + convict(x - 20, y + 62, 1.0, -1 if i < 2 else 1, sit=True, chained=False, arm=[(20, 50), (40, 90)], tilt=i * 2 - 3)
    b += soldier(1500, 700, .85, -1) + soldier(1560, 830, 1.05, -1)
    return b


def dragging_log():
    b = b6_day(470, 13) + vgrad(0, 480, W, 160, "#d8e0ea", "#c4ceda") + rect(0, 640, W, 260, "#dfe6ee")
    b += path("M1000 500 Q1200 380 1460 500 L1460 580 L1000 580 Z", "#4a3a2c") + path("M1060 500 L1060 580 M1160 450 L1160 580 M1260 440 L1260 580 M1360 470 L1360 580", "none", "#2a1c14", 8)
    for x in (340, 520, 700, 880, 1060):
        b += convict(x, 770 + (x % 3) * 8, 1.05, 1, arm=[(10, 60), (-30, 20)], tilt=10 + x % 5, wide=1.0)
    b += rect(300, 500, 860, 50, "#6a4a2c", 22) + ell(1160, 525, 14, 26, "#a07c4c")
    b += convict(1270, 880, 1.25, -1, tilt=22, arm=[(20, 80), (-20, 140)], arm2=[(20, 80), (-20, 140)], coat=CONV2)
    b += convict(120, 700, .9, 1, tilt=-4) + soldier(1500, 760, 1.0, -1) + soldier(80, 880, 1.0)
    return b


def standing_apart():
    b = b6_day(440, 14) + vgrad(0, 450, W, 190, "#d8e0ea", "#c4ceda") + rect(0, 640, W, 260, "#dfe6ee")
    b += path("M80 640 Q120 520 300 540 L1000 540 Q1200 520 1260 640 Z", "#5a4430") + path("M120 600 L1220 600", "none", "#3a2a1c", 6)
    for i, x in enumerate((330, 470, 610, 760)):
        b += convict(x, 640 + (i % 2) * 20, .8, 1, arm=[(20, 50), (30, 90)], tilt=6 * (i % 2))
    b += convict(980, 780, 1.35, -1, arm=[(40, 40), (100, 10)], tilt=-6, coat=CONV2)
    b += convict(1160, 800, 1.1, -1, arm=[(30, 30), (50, -20)], tilt=3)
    b += goryanchikov(1420, 880, 1.2, -1, arm=[(10, 70), (0, 130)], arm2=[(0, 70), (6, 120)], tilt=10)
    b += soldier(700, 860, 1.05, 1) + soldier(180, 800, 1.0)
    return b


def sharik():
    b = vgrad(0, 0, W, 560, "#37406a", "#c8806a", "#f2c27a") + hill(540, "#3a3450", 15, 10) + rect(0, 560, W, 340, "#9aa6c0")
    b += ell(800, 760, 900, 80, "#b8c0d8", op(.5)) + palisade(0, W, 600, 300, "#3a2c26", 15)
    b += rect(0, 600, W, 300, "#8e9ab6") + ell(800, 780, 800, 70, "#a4aeca", op(.6))
    b += rect(1100, 360, 500, 240, "#5a4838") + rect(1100, 340, 500, 30, "#3a2c22") + window_barred(1180, 440, 90, 70, True) + glow(1225, 475, 70, "#ffc873", .6)
    b += goryanchikov(560, 860, 1.5, 1, arm=[(26, 60), (50, 110)], arm2=[(-10, 70), (-6, 124)])
    b += b6_dog(960, 860, 1.6, -1)
    b += path("M300 880 Q500 870 640 880", "none", "#7a86a6", 6, op(.6))
    return b


def dreaming_freedom():
    b = vgrad(0, 0, W, 560, "#7ea0cc", "#c4d6ec", "#f4e8cc") + ell(1000, 520, 700, 60, "#c4d0dc") + rect(0, 520, W, 380, "#cdd6e2") + hill(540, "#b4c2d6", 17, 10)
    b += "".join(path(f"M{300+i*120} {200+i*20} q40 -30 80 0 q-40 -10 -80 0", "none", "#fff", 4, op(.6)) for i in range(4))
    b += rect(0, 0, 640, 900, "#3a2c22") + rect(960, 0, 640, 900, "#3a2c22")
    for x in range(-10, 640, 60):
        b += rect(x, 0, 52, 900, "#4a3a2c" if (x // 60) % 2 else "#3f3226") + line(x + 26, 0, x + 26, 900, "#00000040", 3)
    for x in range(960, 1620, 60):
        b += rect(x, 0, 52, 900, "#4a3a2c" if (x // 60) % 2 else "#3f3226") + line(x + 26, 0, x + 26, 900, "#00000040", 3)
    b += rect(640, 780, 320, 120, "#cdd6e2")
    b += goryanchikov(400, 900, 1.9, 1, arm=[(30, 60), (70, 20)], arm2=[(10, 70), (34, 10)], tilt=0)
    return b


def chained_to_wall():
    b = rect(0, 0, W, 640, "#5a4a3a") + "".join(rect(0, y, W, 6, "#00000030") for y in range(60, 640, 80)) + vgrad(0, 640, W, 260, "#3a2c22", "#1a1210")
    b += rect(120, 120, 150, 120, "#2a2e48") + rect(130, 130, 130, 100, "#6a86b0") + "".join(rect(130 + 33 * k - 3, 130, 6, 100, "#1a1a1e") for k in (1, 2, 3)) + glow(200, 230, 360, "#cfe0ff", .3)
    b += rect(300, 480, 520, 24, "#7a5a34") + rect(320, 504, 16, 136, "#4a3220") + rect(780, 504, 16, 136, "#4a3220") + rect(300, 480, 520, 40, "#5a4a3a", 0, op(.4))
    b += "".join(circ(300 - i * 0, 0, 0, "#000") for i in range(0))
    b += path("M60 430 Q150 520 240 470 Q330 430 410 500 T680 566", "none", "#1a1a1e", 10) + circ(60, 430, 14, "#3a3a40")
    b += convict(560, 580, 1.4, 1, chained=False, sit=True, hair="#6a5a4a", arm=[(30, 40), (46, 90)], style="short", wide=.9) + circ(690, 570, 14, "#2a2a30")
    b += officer(1180, 880, 1.45, -1) + goryanchikov(1420, 880, 1.45, -1, arm=[(10, 70), (0, 130)])
    b += glow(960, 400, 400, "#ffc873", .3)
    return b


def grindstone():
    b = rect(0, 0, W, 620, "#7a6a54") + "".join(rect(x, 0, 10, 620, "#00000018") for x in range(40, W, 120)) + rect(0, 620, W, 280, "#4a3a2c")
    b += rect(1150, 140, 280, 220, "#2a2e48") + rect(1160, 150, 260, 200, "#cfe0ee") + rect(1285, 150, 10, 200, "#3a2c22") + rect(1160, 240, 260, 10, "#3a2c22") + glow(1290, 300, 500, "#e8f0ff", .3)
    b += circ(640, 600, 240, "#6a665e") + circ(640, 600, 215, "#8a867c") + circ(640, 600, 50, "#3a3630")
    b += "".join(line(640, 600, 640 + 200 * math.cos(a), 600 + 200 * math.sin(a), "#6a665e", 18) for a in [i * math.pi / 3 for i in range(6)])
    b += rect(560, 860, 160, 20, "#3a2c22") + path("M640 600 L640 860", "none", "#3a2c22", 24)
    b += circ(640, 600, 24, "#aaa49a") + line(640, 600, 770, 690, "#3a2c22", 12) + circ(770, 690, 14, "#2a2018")
    b += goryanchikov(450, 880, 1.4, 1, arm=[(80, -30), (180, -80)], arm2=[(30, 60), (170, 20)], tilt=6)
    b += man(860, 880, 1.35, -1, coat="#6a665e", trousers=CONVT, hair="#9a8a6a", wide=.75, arm=[(30, 40), (110, 10)], tilt=8)
    b += rect(980, 520, 360, 60, "#8a6a3c", 6) + rect(1020, 580, 18, 300, "#4a3220") + rect(1280, 580, 18, 300, "#4a3220") + path("M1040 520 q40 -80 80 0 q40 80 80 0 q40 -80 80 0 z", "#c0a070")
    b += peasant(1160, 880, 1.3, -1, coat="#4a4a3c", beard=("#6a4a2a", 20), arm=[(-30, 40), (-70, 10)], apron=True)
    b += "".join(circ(520 + i * 40, 790 + (i % 2) * 20, 5, "#e4dcc8", op(.6)) for i in range(4))
    return b


def shovelling_snow():
    b = vgrad(0, 0, W, 560, "#6a9ad0", "#bcd8f0", "#f4ecd8") + glow(1250, 150, 300, "#fff4c8", .8) + circ(1250, 150, 48, "#fffbe8")
    b += rect(0, 540, W, 360, "#f0f4f8") + ell(800, 560, 1000, 80, "#c4d4ea", op(.5))
    b += rect(60, 300, 640, 260, "#6a5238") + rect(40, 280, 680, 34, "#4a3a2c") + ell(380, 560, 420, 110, "#fff") + ell(160, 520, 160, 70, "#f4f8fc") + rect(130, 360, 90, 60, "#2a2e48") + rect(130, 360, 90, 40, "#fff")
    b += rect(1000, 380, 600, 180, "#6a5238") + ell(1300, 560, 360, 90, "#fff")
    for i, (x, y, f) in enumerate(((560, 860, 1), (820, 800, -1), (1060, 880, 1), (1300, 780, -1), (1480, 860, -1), (360, 800, 1))):
        a = [(24, 70), (60, 120)] if i % 2 else [(30, 60), (80, 30)]
        b += convict(x, y, 1.1, f, arm=a, arm2=[(-10, 60), (30, 110)], tilt=4, chained=True)
        b += line(x + f * 70, y - 120, x + f * 140, y + 6, "#6a4a2a", 7) + path(f"M{x+f*128} {y-6} l{f*34} 0 l{f*10} 22 l{-f*48} 0 Z", "#8a8a92")
    b += "".join(circ(700 + i * 90, 560 - (i % 3) * 70, 12 - i % 3 * 3, "#fff", op(.9)) for i in range(8))
    b += snowfall(18, 25, .5)
    return b


def petrov_napoleon():
    b = b6_day(520, 19) + rect(0, 300, 1600, 270, "#8a7a62") + "".join(rect(x, 300, 6, 270, "#00000020") for x in range(40, W, 100))
    b += window_barred(1050, 380, 150, 110) + rect(0, 560, W, 20, "#5a5040")
    b += snow_ground(580, 19)
    b += petrov(1000, 860, 1.5, -1, arm=[(20, 70), (40, 110)], arm2=[(-10, 60), (4, 110)], tilt=-5)
    b += goryanchikov(560, 860, 1.5, 1, arm=[(40, 40), (80, 30)], arm2=[(0, 70), (6, 120)])
    b += convict(1400, 720, .75, -1) + convict(180, 720, .7, 1)
    return b


def apes_antipodes():
    b = barrack_wall("#8a7a62", 620) + rect(0, 600, W, 300, "#3a2c22") + window_barred(1200, 220, 150, 110, True) + plank_bed(250, 560, 560) + stove(1420, 620, 1.0)
    b += tallow(800, 640, 1.3) + glow(800, 520, 560, "#ffc873", .35)
    b += b6_bench(800, 880, 520)
    b += petrov(960, 880, 1.55, -1, sit=True, chained=False, arm=[(10, 70), (30, 100)], tilt=-8)
    b += goryanchikov(640, 880, 1.55, 1, sit=True, chained=False, arm=[(50, 20), (96, -30)], arm2=[(0, 70), (6, 120)])
    b += convict(140, 560, .7, 1, sit=True, chained=False) + irons(1000, 884, 1.2)
    b += glow(800, 400, 700, "#ffc873", .15)
    return b


def m_warns():
    b = b6_day(540, 21)
    b += rect(0, 300, 560, 280, "#8a7a62") + rect(1160, 280, 440, 300, "#8a7a62") + window_barred(1260, 380, 150, 110) + snow_ground(590, 21)
    b += pole(520, 880, 1.5, 1, hair="#2a2018", moust="#2a2018", wide=.85, arm=[(40, 20), (70, -20)], arm2=[(0, 70), (6, 120)], tilt=-4)
    b += goryanchikov(960, 880, 1.5, -1, arm=[(10, 70), (0, 130)], arm2=[(-4, 60), (-10, 110)], tilt=6)
    b += petrov(1300, 640, .55, -1) + petrov(300, 660, .5, 1, coat="#6a5a44") + soldier(1530, 740, .8, -1)
    return b


def petrov_major():
    b = b6_day(430, 22) + palisade(0, W, 470, 240, seed=22) + gate(1230, 480, .9)
    b += rect(60, 340, 420, 140, "#6a5238") + path("M40 345 L270 270 L500 345 Z", "#4a3a2c")
    b += major(430, 640, .85, 1, arm=[(40, 20), (90, 0)], arm2=[(20, 40), (60, 60)]) + sergeant(300, 650, .8, 1) + soldier(190, 640, .8)
    b += convict(560, 600, .7, 1, tilt=3) + convict(1000, 640, .75, -1) + convict(1100, 620, .7, -1)
    b += petrov(780, 880, 1.75, 1, arm=[(10, 70), (0, 130)], arm2=[(10, 60), (-50, 80)], tilt=-5, coat="#5a5650") + glow(780, 600, 300, "#1a1020", .0001)
    b += "".join(line(240, 300 + i * 0, 240, 300, "#000", 0) for i in range(0))
    b += convict(1420, 850, 1.3, -1, tilt=6) + convict(240, 860, 1.25, 1, tilt=-6, hair="#d0b070")
    return b


def _H(n):
    return getattr(H, n) if H else (lambda: "")


SCENES_6 = [
    ("I.6", 1, "601_gospel_money", _H("gospel_money")),
    ("I.6", 4, "602_column_at_gate", column_at_gate),
    ("I.6", 5, "603_townsman_alms", townsman_alms),
    ("I.6", 6, "604_skuratov_sings", skuratov_sings),
    ("I.6", 12, "605_luka_kuzmich", luka_kuzmich),
    ("I.6", 27, "606_patched_sheepskin", patched_sheepskin),
    ("I.6", 43, "607_useless_man", useless_man),
    ("I.6", 47, "608_frozen_barge", _H("frozen_barge")),
    ("I.6", 50, "609_peasants_far_bank", peasants_far_bank),
    ("I.6", 54, "610_kalach_woman", kalach_woman),
    ("I.6", 61, "611_overseer_ivan", overseer_ivan),
    ("I.6", 65, "612_dragging_log", dragging_log),
    ("I.6", 82, "613_standing_apart", standing_apart),
    ("I.6", 89, "614_sharik", sharik),
    ("I.7", 1, "615_yard_after_snow", _H("yard_after_snow")),
    ("I.7", 2, "616_dreaming_freedom", dreaming_freedom),
    ("I.7", 3, "617_chained_to_wall", chained_to_wall),
    ("I.7", 5, "618_grindstone", grindstone),
    ("I.7", 6, "619_shovelling_snow", shovelling_snow),
    ("I.7", 8, "620_petrov_napoleon", petrov_napoleon),
    ("I.7", 20, "621_apes_antipodes", apes_antipodes),
    ("I.7", 29, "622_lavalliere_book", _H("lavalliere_book")),
    ("I.7", 33, "623_m_warns", m_warns),
    ("I.7", 36, "624_petrov_major", petrov_major),
    ("I.7", 38, "625_night_palisade", _H("night_palisade")),
]

PART_ART_6 = {"I.6": "602_column_at_gate", "I.7": "615_yard_after_snow"}

FIGURES_6 = [
    {"part": "I.6", "after": 8, "art": "604_skuratov_sings", "caption": "Skuratov sings and dances along the road to work, jangling his fetters.", "caption_ru": "Скуратов поёт и приплясывает по дороге на работу, гремя кандалами."},
    {"part": "I.6", "after": 55, "art": "610_kalach_woman", "caption": "The kalach-woman and the convicts haggle over the five kopeks.", "caption_ru": "Калашница и арестанты торгуются из-за подаянного пятака."},
    {"part": "I.6", "after": 89, "art": "614_sharik", "caption": "At dusk behind the barracks: Sharik, the prison dog, runs to me.", "caption_ru": "В сумерках за казармами: Шарик, острожная собака, бежит ко мне."},
    {"part": "I.7", "after": 7, "art": "619_shovelling_snow", "caption": "Shovelling the drifts after a blizzard.", "caption_ru": "Разгребаем снег после бурана."},
    {"part": "I.7", "after": 28, "art": "621_apes_antipodes", "caption": "Petrov asks about apes and the antipodes.", "caption_ru": "Петров расспрашивает про обезьян и антиподов."},
    {"part": "I.7", "after": 37, "art": "624_petrov_major", "caption": "Petrov, who once wanted to kill the Major.", "caption_ru": "Петров, который хотел убить плац-майора."},
]

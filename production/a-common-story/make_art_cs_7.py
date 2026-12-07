#!/usr/bin/env python3
"""A Common Story, group 7 (complete edition): the fireside, the uncle's bad back, and the return to Grachi (Parts XXIII to XXVII)."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from make_art_cs_5 import *
from make_art_cs_5 import R
from make_art_cs_6 import riverside, facade, bench

def fire_room(fire=1.0):
    d, b = room("#4a323a", "#523a42", "#3a2420", 660, "#2a1a1a", step=100)
    b += fireplace(640, 380, 340, 280) + glow(810, 600, 520, .22 * fire + .06) + flames(810, 656, .7 * fire + .15) + rect(700, 300, 70, 46, "#8a6a3a") + circ(735, 322, 16, "#e8dcc0") + candle(920, 346, 40) + picture(1180, 110, 220, 280, "#5a5060") + pwindow(120, 90, 230, 480, "#1c2438")
    return d, b
def manor(x, y, s=1.0, lit=False):
    return (f'<g transform="translate({x} {y}) scale({s})">' + rect(-200, -200, 400, 200, "#d8b870") + path("M-230 -200 L0 -320 L230 -200 Z", "#6a4434") + "".join(rect(wx, -150, 50, 70, GOLD if lit else "#4a4a5a", 'stroke="#f4ecd8" stroke-width="6"') for wx in (-160, -70, 60, 130))
            + rect(-20, -110, 40, 110, "#5a3a28") + rect(-60, -10, 120, 10, "#b89a5a") + '</g>')
def lime(r, x, y, h): return tree(r, x, y, h, h * .7, ("#4a6a3c", "#5c7a48", "#6a8a50"))
def lake(y0=420, y1=560, col="#8fc0d8"): return rect(0, y0, 1600, y1 - y0, col) + "".join(rect(40 + i * 173 % 1500, y0 + 16 + (i * 37) % (y1 - y0 - 24), 90 + (i * 29) % 80, 4, "#fff", 'opacity=".4"') for i in range(22))
def hen(x, y, c="#e8e0d0", s=1.0, flip=1): return f'<g transform="translate({x} {y}) scale({s*flip} {s})">' + ell(0, -18, 20, 14, c) + circ(18, -32, 9, c) + path("M-18 -22 L-38 -44 L-30 -14 Z", c) + path("M26 -32 l10 3 l-10 4 Z", "#d8a030") + circ(18, -42, 4, RED) + line(-4, -6, -4, 0, "#d8a030", 2) + line(6, -6, 6, 0, "#d8a030", 2) + '</g>'
def hut(x, y, w=260, h=150, col="#8a6a4a"):
    return rect(x, y - h, w, h, col) + path(f"M{x-24} {y-h} L{x+w/2} {y-h-100} L{x+w+24} {y-h} Z", "#b89a58") + rect(x + w * .3, y - h * .7, 50, 50, "#3a3a44", 'stroke="#e8e0c8" stroke-width="6"') + "".join(line(x, yy, x + w, yy, "#00000022", 2) for yy in range(int(y - h) + 20, int(y), 22))


# 38 -- the confession by the fire after the concert
def fireside_confession():
    d, b = fire_room()
    b += armch(1160, 800, 1.5, "#4a2a26", -1) + St(1150, 812, 1.5, flip=-1, la=(20, -84), ra=(44, -80), rot=-6, extra=circ(20, -84, 9, "#f4f0e8") + circ(44, -80, 9, "#f4f0e8"), **dict(ALEX, coat="#16161e"))
    b += armch(430, 800, 1.5, "#4a2a26") + Ld(470, 800, 1.35, "#b8a0c8", "#4a2a22", la=(-10, -108), ra=(16, -106), skirt=.75)
    b += rtable(1400, 820, 150, 120) + rect(1376, 664, 48, 36, "#14131a") + rect(1366, 696, 68, 6, "#14131a")
    return finish(d, b, .5)

# 39 -- the heavy cross: the uncle's bad back
def heavy_cross():
    d, b = fire_room(.6)
    b += rect(1420, 120, 180, 540, "#2a1a14") + rect(1440, 140, 160, 520, "#3a2418")
    b += Mn(1270, 800, 1.5, flip=-1, rot=-13, hy=10, la=(-30, -110), ra=(20, -100), **dict(OLDUNCLE, coat="#7a4a3a"))
    b += Ld(980, 800, 1.4, la=(-34, -112), ra=(90, -150), extra=rect(80, -176, 64, 46, "#c8a050", 'rx="14"'), **AUNT)
    b += armch(430, 800, 1.5, "#4a2a26") + Mn(560, 800, 1.45, la=(-40, -98), ra=(50, -130), **ALEX)
    return finish(d, b, .45)

# 40 -- the nephew accuses
def nephew_accuses():
    d, b = fire_room(.8)
    b += armch(1180, 810, 1.6, "#4a2a26", -1) + St(1170, 822, 1.5, flip=-1, rot=-10, la=(-30, -100), ra=(40, -80), extra=rect(-64, -150, 50, 60, "#c8a050", 'rx="14"'), **dict(OLDUNCLE, coat="#7a4a3a")) + rect(1010, 800, 90, 26, "#6a3a3a", 'rx="8"')
    b += Mn(560, 790, 1.55, la=(-70, -190), ra=(90, -140), **ALEX)
    b += Ld(880, 760, 1.3, la=(-34, -112), ra=(34, -112), **AUNT)
    return finish(d, b, .45)

# 41 -- the uncle's sermon on work, rank and money
def uncle_sermon():
    d, b = room("#4a323a", "#523a42", "#3a2420", 660, "#2a1a1a", step=100)
    b += rect(820, 90, 520, 570, "#2a1a14") + rect(850, 120, 460, 540, "#4c544c") + bookcase(1120, 170, 170, 330, R(5)) + desk(880, 520, 300) + "".join(rect(900 + i * 8, 506 - i * 12, 150, 12, PAPER if i % 2 else "#e0d8c0") for i in range(6)) + lamp(1110, 520, .22, 300)
    b += armch(470, 810, 1.6, "#4a2a26") + St(480, 822, 1.5, rot=14, la=(30, -90), ra=(96, -190), extra=rect(-60, -150, 50, 60, "#c8a050", 'rx="14"'), **dict(OLDUNCLE, coat="#7a4a3a"))
    b += Mn(760, 800, 1.5, flip=-1, la=(-20, -104), ra=(20, -104), hy=10, **ALEX) + Ld(200, 760, 1.3, **AUNT)
    return finish(d, b, .45)

# 42 -- the storm over the village
def grachi_storm_village():
    r = R(102); d, b = sky("#3a4048", "#8a8a80")
    b += "".join(ell(r.randint(0, 1600), r.randint(40, 300), r.randint(200, 400), r.randint(60, 110), r.choice(("#2a3038", "#343a44", "#444a52"))) for _ in range(14))
    b += path("M1050 0 L1010 150 L1060 150 L1000 330 L1100 110 L1050 110 L1090 0 Z", "#f8f0b0") + rect(0, 540, 1600, 360, "#8a7a58") + path("M0 640 Q600 600 1600 660 L1600 900 L0 900 Z", "#9a8a64")
    b += hut(60, 590) + hut(420, 570, 240, 140, "#7a6044") + hut(1260, 590, 280, 150) + lime(r, 800, 580, 380).replace('<ellipse', '<ellipse transform="skewX(-10)"', 0)
    b += "".join(path(f"M{700+i*14} {840-i*46} q{60+i*10} -20 {120+i*18} 0 q-{50+i*8} 30 -{110+i*16} 6 Z", "#c8b890", 'opacity=".55"') for i in range(9))
    b += hen(380, 800, flip=-1) + hen(470, 830, "#8a5a3a", flip=-1) + hen(300, 850, "#d8c8a0", 1.1, -1) + "".join(path(f"M{x} {y} l40 -8", "none", 'stroke="#e8e0d0" stroke-width="3" opacity=".6"') for x, y in ((250, 780), (420, 760), (560, 820), (200, 830)))
    b += Ld(1080, 820, 1.35, "#8a4a3a", "#3a2a22", kerch="#e8e0c8", rot=8, la=(-60, -70), ra=(60, -70), extra=rect(-84, -70, 36, 44, "#6a5a48") + rect(52, -70, 36, 44, "#6a5a48") + line(-70, -176, 70, -176, "#5a4030", 6))
    b += ell(700, 700, 50, 30, "#e8e0d0") + circ(748, 682, 18, "#e8e0d0") + path("M756 672 q20 -10 14 12", "none", 'stroke="#8a8070" stroke-width="5"') + rect(668, 720, 8, 34, "#3a3028") + rect(724, 720, 8, 34, "#3a3028")
    return finish(d, b, .35)

# 43 -- the poor house of Marya Karpovna
def karpovna_poor_house():
    d, b = room("#8a7a64", None, "#5a4838", 660, "#3a2c20")
    b += path("M0 0 L1600 0 L1600 70 L0 130 Z", "#5a4a3a") + path("M1150 120 L1340 134 L1330 560 L1160 548 Z", "#c8ccc0") + path("M1150 120 L1340 134 L1330 560 L1160 548 Z", "none", 'stroke="#4a3828" stroke-width="12"') + path("M160 140 L330 150 L320 664 L150 660 Z", "#4a3828") + path("M520 60 l10 80 l-14 60 l10 70", "none", 'stroke="#5a4a3a" stroke-width="4"') + path("M0 660 L1600 690 L1600 700 L0 668 Z", "#3a2c20")
    b += stable(760, 800, 520, 150, "#7a5a3c") + ell(640, 644, 60, 14, "#d8d0c0") + ell(640, 636, 44, 8, "#b87a3a") + "".join(circ(780 + i * 34, 640, 14, "#e8c880") for i in range(4)) + ell(960, 640, 56, 16, "#8a5a3a")
    b += Ld(470, 800, 1.35, "#7a6a70", "#5a4030", kerch="#e8e0c8", la=(-34, -112), ra=(70, -130))
    b += "".join(Mn(x, y, s, c, "#8a6a3a", pants=c) if i % 2 else Ld(x, y, s, c, "#8a6a3a") for i, (x, y, s, c) in enumerate(((300, 820, .7, "#a8785a"), (380, 840, .6, "#7a8a6a"), (600, 850, .55, "#b89a6a"), (240, 850, .5, "#8a7a9a"), (680, 846, .62, "#6a7a8a"))))
    b += chair(1090, 800, 1.5, flip=-1) + St(1070, 800, 1.5, flip=-1, la=(50, -110), ra=(70, -130), extra=line(70, -130, 80, -170, "#c8c0b0", 4), **ANTON)
    return finish(d, b)

# 44 -- Anna Pavlovna's dream of the whirlpool
def anna_dream_lake():
    d, b = room("#8a90a8", None, "#6a6a80", 660, "#5a5a70")
    b += rect(900, 100, 520, 470, "#5a6a90") + ell(1160, 440, 230, 90, "#2a3458") + "".join(ell(1160, 440, 200 - i * 44, 76 - i * 17, "none", f'stroke="#aab4d8" stroke-width="4" opacity="{.3+i*.12}"') for i in range(4)) + circ(1160, 440, 14, "#141a30")
    b += ell(1300, 250, 90, 60, "#c8d0e8", 'opacity=".5"') + rect(900, 100, 520, 470, "none", 'stroke="#d8dcec" stroke-width="16"') + rect(1152, 100, 12, 470, "#d8dcec")
    b += rect(600, 120, 200, 540, "#5a5a74") + Mn(700, 660, 1.4, "#3a4468", "#7a6a5a", skin="#d8d0d0", la=(-40, -98), ra=(120, -170))
    b += armch(300, 800, 1.5, "#6a6a88") + Ld(340, 800, 1.35, "#55557a", "#b8b4c0", kerch="#f1eef4", la=(-10, -108), ra=(16, -106), skirt=.75)
    b += Ld(120, 780, 1.2, "#7a7a98", "#4a4458", kerch="#d8d4e4", la=(-10, -110), ra=(50, -110), extra=ell(30, -110, 50, 8, "#c8c8dc"))
    b += rect(0, 0, 1600, 900, "#c8d0f0", 'opacity=".16"') + "".join(ell(x, y, 260, 40, "#fff", 'opacity=".12"') for x, y in ((300, 200), (900, 700), (1300, 820), (200, 600)))
    return finish(d, b, .3)

# 45 -- Yevsey polishing the boots in Petersburg
def yevsey_boots_petersburg():
    d, b = room("#9a9080", None, "#5a4a3c", 660, "#3a3026")
    b += rect(760, 80, 480, 580, "#3a2c22") + rect(790, 110, 420, 550, "#b4a890") + rect(960, 180, 170, 250, "#c8d0d4") + rect(960, 180, 170, 250, "none", 'stroke="#3a2a22" stroke-width="10"')
    b += desk(860, 500, 300) + "".join(rect(880 + i * 10, 486 - i * 12, 140, 12, PAPER) for i in range(5)) + St(1090, 660, 1.1, flip=-1, la=(40, -110), ra=(60, -112), rot=-14, **dict(ALEX, coat="#4a4a5a"))
    b += "".join(rect(x, 590, 40, 70, "#0e0d10", 'rx="8"') + rect(x, 644, 70, 18, "#0e0d10", 'rx="8"') + rect(x + 8, 600, 6, 40, "#5a5a66") for x in range(80, 480, 84))
    b += f'<g transform="translate(560 800)">' + St(0, 0, 1.45, la=(60, -70), ra=(84, -110), rot=10, extra=rect(64, -110, 36, 60, "#0e0d10", 'rx="8"') + rect(64, -62, 60, 16, "#0e0d10", 'rx="6"') + rect(44, -78, 30, 14, "#8a6a4a"), **YEVSEY) + '</g>' + ell(700, 800, 36, 14, "#1a1a1e") + rect(674, 772, 52, 28, "#2a2a30")
    return finish(d, b)

# 46 -- Anton Ivanych dines and questions Yevsey
def anton_dinner_yevsey():
    d, b = room("#b8a880", "#c0b088", "#6a5038", 660, "#4a3626", step=130)
    b += pwindow(160, 100, 260, 440, "#c8e0e8", "#e8e0d0", "#8a6a48", "#f1ece0") + picture(1180, 130, 200, 240, "#6a5a4a", "#5a4030") + rect(620, 140, 260, 380, "#5a4030") + rect(640, 160, 220, 340, "#3a2a20") + "".join(rect(640, y, 220, 10, "#5a4030") + "".join(ell(676 + i * 50, y - 22, 18, 20, "#e8e0d0") + ell(676 + i * 50, y - 22, 9, 10, "#8aa0b8") for i in range(4)) for y in (270, 380, 490))
    b += rect(500, 620, 640, 20, "#f1ece0") + path("M500 640 L1140 640 L1120 780 L520 780 Z", "#e0d8c8")
    b += ell(800, 610, 110, 22, "#d8d0c0") + ell(800, 596, 84, 26, "#b8743a") + circ(872, 590, 20, "#b8743a") + ell(620, 612, 46, 14, "#d8d0c0") + ell(620, 606, 34, 8, "#7a8a4a") + rect(960, 560, 30, 60, "#8a6a3a", 'rx="10"') + rect(1020, 590, 24, 30, "#e8e0d0")
    b += chair(700, 800, 1.5) + St(720, 800, 1.5, la=(50, -112), ra=(74, -120), extra=path("M-14 -180 L14 -180 L20 -120 L-20 -120 Z", "#f4f0e8") + line(74, -120, 80, -160, "#c8c0b0", 4), **ANTON)
    b += Mn(1260, 800, 1.45, flip=-1, la=(-24, -100), ra=(24, -100), hy=8, **YEVSEY)
    return finish(d, b, .3)

# 47 -- vespers in the village church
def village_church_vespers():
    r = R(107); d, b = room("#3a3038", None, "#4a3a30", 680, "#2a2020")
    b += rect(420, 80, 760, 600, "#5a3a28") + "".join(rect(450 + i * 150, 120, 120, 300, "#2a1c1a") + rect(462 + i * 150, 132, 96, 276, "#c8a050") + ell(510 + i * 150, 230, 26, 34, "#8a5a3a") + path(f"M{474+i*150} 408 Q{510+i*150} 270 {546+i*150} 408 Z", ("#7a2a2a", "#2a4a6a", "#3a5a3a", "#6a3a5a", "#7a5a2a")[i]) for i in range(5)) + rect(720, 430, 160, 250, "#c8a050") + path("M720 430 Q800 360 880 430 Z", "#c8a050") + rect(790, 380, 20, 70, "#f4e0a0") + rect(770, 400, 60, 16, "#f4e0a0")
    b += path("M0 60 L260 100 L1100 700 L700 760 Z", "#f8c070", 'opacity=".22"') + path("M0 200 L160 230 L800 760 L420 800 Z", "#f8c070", 'opacity=".16"') + rect(0, 60, 150, 360, "#f8c070", 'opacity=".5"')
    b += "".join(cndl(x, 640, 40, .18, 120) for x in (500, 620, 980, 1100))
    b += Mn(800, 720, 1.25, "#c8a050", "#c8c4bc", whisk="#c8c4bc", la=(-60, -210), ra=(60, -210), extra=path("M-12 -192 L12 -192 L18 -150 L-18 -150 Z", "#c8c4bc")) + Mn(960, 720, 1.1, "#2a2a30", "#3a2c22", la=(-40, -98), ra=(20, -130), extra=rect(8, -150, 30, 24, "#6a3a32"))
    b += Ld(520, 840, 1.4, la=(-10, -110), ra=(12, -108), **ANNA) + Mn(330, 850, 1.45, la=(-20, -100), ra=(10, -150), hy=10, **dict(ALEX, coat="#3a4468"))
    b += "".join(Ld(x, 870, .95, "#4a4450", "#4a4450", kerch="#f1ece0", rot=-8, la=(-10, -112), ra=(10, -110), flip=-1) for x in (1230, 1400))
    return finish(d, b, .5)

# 48 -- a memory: the father planting the limes
def father_planting_limes():
    r = R(108); d, b = sky("#e8d8b0", "#f0e4c8")
    b += lake(400, 520, "#c8c8a8") + rect(0, 380, 1600, 30, "#a8a070") + rect(0, 520, 1600, 380, "#b8a868") + manor(1250, 620, 1.3)
    b += rect(1020, 500, 460, 16, "#e8dcc0") + "".join(rect(x, 516, 10, 104, "#e8dcc0") for x in range(1020, 1490, 40)) + rect(1020, 610, 460, 14, "#e8dcc0") + Ld(1180, 606, 1.0, "#d8b8a0", "#6a4a30", la=(-10, -108), ra=(14, -106), skirt=.6, extra=ell(0, -130, 30, 26, "#d8b8a0"))
    for i, x in enumerate((200, 420, 640)): b += rect(x - 4, 700 - 150, 8, 150, "#6a5030") + ell(x, 540, 34, 44, "#8a9a50") + ell(x + 14, 520, 24, 30, "#9aa85c") + ell(x, 704, 50, 12, "#8a6a40")
    b += ell(860, 760, 60, 14, "#6a4a2c") + rect(852, 620, 8, 140, "#6a5030") + ell(856, 610, 30, 40, "#8a9a50")
    b += Mn(980, 800, 1.5, "#f1ece0", "#6a4a2a", flip=-1, pants="#6a5a48", la=(-60, -210), ra=(70, -110), extra=line(70, -110, 100, 0, "#5a4030", 7) + path("M86 -6 L114 -6 L108 26 L92 26 Z", "#8a8a90"))
    b += rect(0, 0, 1600, 900, "#e8c890", 'opacity=".22"')
    return finish(d, b, .25)

# 49 -- the village street from the window
def village_street_window():
    r = R(109); d, b = sky("#a9c8e0", "#e8ecd8")
    b += "".join(ell(x, 330, r.randint(120, 200), r.randint(50, 90), "#6a8a50") for x in range(0, 1700, 150)) + rect(0, 340, 1600, 560, "#8aa85a") + path("M0 700 Q500 600 900 560 Q1200 530 1600 540 L1600 620 Q1100 620 800 680 Q400 760 0 860 Z", "#c8b080")
    b += hut(200, 520, 230, 130) + hut(520, 480, 200, 110, "#7a6044") + hut(1260, 500, 240, 130)
    b += rect(900, 430, 14, 100, "#6a5030") + rect(840, 420, 140, 12, "#6a5030") + rect(780, 520, 300, 14, "#6a5030")       # the little bridge
    b += ell(1100, 520, 90, 50, "#d8c070") + rect(1040, 540, 130, 30, "#6a5030") + circ(1070, 580, 22, "none", 'stroke="#3a2c22" stroke-width="7"') + circ(1150, 580, 22, "none", 'stroke="#3a2c22" stroke-width="7"') + ell(1230, 560, 40, 22, "#6a4630") + circ(1272, 546, 14, "#6a4630")
    b += "".join(ell(x, y, 34, 20, c) + circ(x + 30, y - 12, 12, c) for x, y, c in ((380, 640, "#8a5a3a"), (470, 660, "#e8e0d0"), (560, 630, "#3a2c22"), (300, 680, "#c8a070")))
    b += Mn(700, 700, .7, "#e8e0c8", "#6a4a2a", pants="#6a5a48", la=(-40, -98), ra=(50, -200), extra=line(50, -260, 50, -60, "#5a4030", 5)) + Ld(790, 710, .68, "#b8503a", "#3a2a22", kerch="#e8e0c8")
    b += rect(980, 700, 100, 60, "#6a5030") + path("M960 700 L1030 650 L1100 700 Z", "#5a4030") + ell(1140, 760, 44, 20, "#6a5a48") + circ(1178, 748, 14, "#6a5a48")
    b += hen(300, 800) + hen(400, 830, "#8a5a3a") + hen(520, 810, "#3a2c22", 1.2) + hen(590, 812, "#c8502a", 1.2, -1)
    b += rect(0, 0, 1600, 60, "#5a4030") + rect(0, 0, 70, 900, "#5a4030") + rect(1530, 0, 70, 900, "#5a4030") + rect(0, 850, 1600, 50, "#7a5a40") + rect(790, 0, 20, 860, "#5a4030") + rect(0, 300, 1600, 14, "#5a4030")
    b += path("M70 60 L70 850 L190 850 Q130 460 230 60 Z", "#e8e0d0", 'opacity=".9"') + path("M1530 60 L1530 850 L1410 850 Q1470 460 1370 60 Z", "#e8e0d0", 'opacity=".9"')
    return finish(d, b, .2)

# 50 -- bored at the window in autumn
def alexander_window_bored():
    r = R(110); d, b = room("#a89878", None, "#6a5038", 700, "#4a3626")
    b += rect(520, 90, 620, 520, "#a8b0b4") + rect(520, 380, 620, 110, "#7a8a94") + rect(520, 480, 620, 130, "#9a8a50")
    for x in (600, 800, 1040): b += tree_bare(r, x, 520, 110, r.uniform(-.1, .1), 5, "#3a3028", 9) + "".join(ell(x + r.randint(-90, 90), 300 + r.randint(-60, 80), 14, 8, r.choice(("#d8a838", "#c98a2c"))) for _ in range(9))
    b += rect(520, 90, 620, 520, "none", 'stroke="#e8e0d0" stroke-width="18"') + rect(822, 90, 16, 520, "#e8e0d0") + rect(520, 330, 620, 12, "#e8e0d0") + rect(490, 610, 680, 30, "#8a6a48")
    b += "".join(rect(960 + i * 6, 594 - i * 16, 120, 16, c) for i, c in enumerate(("#6a3a32", "#3a4a5a", "#7a6a3a"))) + rect(600, 596, 130, 14, PAPER) + path("M440 70 L440 660 L530 660 Q490 380 560 70 Z", "#c8b8a0") + path("M1220 70 L1220 660 L1130 660 Q1170 380 1100 70 Z", "#c8b8a0")
    b += armch(760, 860, 1.7, "#6a4a3a") + St(780, 872, 1.7, "#a85a3a", "#6a4a2a", skin="#e6caa8", wide=1.35, pants="#6a5a50", la=(30, -90), ra=(60, -150), rot=-6)
    return finish(d, b, .3)

# 51 -- on the balcony at sunset, in mourning
def alexander_balcony_sunset():
    r = R(111); d, b = sky("#5a5a88", "#f0a868")
    b += circ(1150, 350, 70, "#f8d890") + "".join(ell(x, 390, r.randint(120, 190), r.randint(50, 80), "#3a4a3a") for x in range(0, 1700, 150)) + lake(400, 540, "#d89a78") + rect(0, 540, 1600, 200, "#4a5a3a")
    b += path("M700 740 Q900 620 1000 560 Q1060 520 1160 420 L1180 424 Q1100 520 1050 570 Q960 660 860 740 Z", "#b89a70") + lime(r, 180, 700, 560).replace("#4a6a3c", "#2a3a2c").replace("#5c7a48", "#34463a").replace("#6a8a50", "#3a4a3a") + lime(r, 1480, 700, 500).replace("#4a6a3c", "#2a3a2c").replace("#5c7a48", "#34463a").replace("#6a8a50", "#3a4a3a")
    b += rect(0, 720, 1600, 180, "#8a6a4a") + rect(0, 600, 1600, 18, "#e8dcc0") + "".join(rect(x, 618, 12, 102, "#e8dcc0") for x in range(10, 1600, 46)) + rect(0, 712, 1600, 14, "#e8dcc0")
    b += armch(1060, 860, 1.5, "#6a4a3a", -1) + rect(1010, 760, 90, 40, "#55557a", 'rx="10"')
    b += Mn(640, 860, 1.6, "#14141a", "#6a4a2a", skin="#e6caa8", la=(-40, -98), ra=(60, -120), extra=rect(46, -140, 40, 30, PAPER, 'transform="rotate(10 60 -124)"'))
    return finish(d, b, .35)

# 52 -- the dried yellow flower on the letter (a close view)
def yellow_flower_letter():
    d, b = room("#a89878", None, "#6a4a30", 560, "#4a3626")
    b += rect(900, 40, 560, 420, "#a9c8e0") + rect(900, 300, 560, 80, "#8fc0d8") + rect(900, 380, 560, 80, "#7a9a58") + ell(1060, 300, 130, 50, "#5a7e4c") + rect(900, 40, 560, 420, "none", 'stroke="#e8e0d0" stroke-width="18"') + rect(1172, 40, 14, 420, "#e8e0d0")
    b += rect(0, 560, 1600, 340, "#7a5236") + rect(0, 560, 1600, 14, "#5a3a26")
    b += rect(420, 600, 620, 230, PAPER, 'transform="rotate(-6 730 715)"') + path("M420 600 L730 740 L1040 600", "none", 'stroke="#c8bca0" stroke-width="5" transform="rotate(-6 730 715)"') + circ(730, 742, 26, "#a83a2a", 'transform="rotate(-6 730 715)"') + "".join(rect(520, 650 + i * 30, 300 - i * 50, 6, "#8a8070", 'transform="rotate(-6 730 715)" opacity=".7"') for i in range(2))
    b += path("M560 760 Q700 700 860 640", "none", 'stroke="#8a8a4a" stroke-width="7"') + "".join(ell(880 + 44 * math.cos(a), 630 + 44 * math.sin(a), 34, 16, "#e0b838", f'transform="rotate({math.degrees(a):.0f} {880+44*math.cos(a):.0f} {630+44*math.sin(a):.0f})"') for a in (i * 6.283 / 8 for i in range(8))) + circ(880, 630, 22, "#c8902c")
    b += rect(140, 640, 230, 150, "#e8dcc0", 'transform="rotate(12 250 715)"') + "".join(rect(170, 680 + i * 26, 160, 5, "#a89878", 'transform="rotate(12 250 715)"') for i in range(3))
    b += rect(1200, 560, 150, 190, "#d8a838", 'rx="20" opacity=".9"') + rect(1190, 540, 170, 34, "#e8e0d0", 'rx="8"') + rect(1400, 660, 120, 90, "#8a3a4a", 'rx="14"') + rect(1392, 646, 136, 24, "#6a4a30", 'rx="6"') + rect(1100, 480, 12, 100, "#2a2a30") + line(1106, 480, 1150, 380, PAPER, 5)
    return finish(d, b, .25)

# 53 -- writing to Petersburg by one candle
def alexander_desk_candle():
    r = R(113); d, b = room("#5a4c44", None, "#3a2a20", 680, "#2a1c16")
    b += rect(560, 90, 560, 440, "#4a5080") + rect(560, 330, 560, 90, "#6a6a98") + rect(560, 420, 560, 110, "#2a3a34") + lime(r, 660, 470, 330).replace("#4a6a3c", "#1e2c28").replace("#5c7a48", "#263630").replace("#6a8a50", "#2c3c34") + circ(1000, 180, 30, "#e8e8f0")
    b += rect(560, 90, 560, 440, "none", 'stroke="#c8bca8" stroke-width="18"') + rect(832, 90, 16, 440, "#c8bca8") + path("M470 70 L470 600 L570 600 Q530 340 600 70 Z", "#8a7a6a") + path("M1210 70 L1210 600 L1110 600 Q1150 340 1080 70 Z", "#8a7a6a")
    b += desk(620, 600, 560) + cndl(1080, 600, 70, .32, 460) + rect(820, 584, 150, 16, PAPER) + rect(990, 588, 90, 12, PAPER, 'transform="rotate(-8 1030 594)"') + rect(660, 570, 120, 30, "#6a3a32") + circ(720, 566, 12, "#e0b838")
    b += chair(800, 840, 1.6) + St(820, 840, 1.6, "#14141a", "#6a4a2a", skin="#e6caa8", la=(50, -128), ra=(80, -138), rot=6, extra=line(80, -138, 96, -176, PAPER, 3)) + rect(742, 630, 14, 60, "#14141a")
    return finish(d, b, .45)


FILES = dict(fireside_confession=fireside_confession, heavy_cross=heavy_cross, nephew_accuses=nephew_accuses, uncle_sermon=uncle_sermon, grachi_storm_village=grachi_storm_village,
             karpovna_poor_house=karpovna_poor_house, anna_dream_lake=anna_dream_lake, yevsey_boots_petersburg=yevsey_boots_petersburg, anton_dinner_yevsey=anton_dinner_yevsey,
             village_church_vespers=village_church_vespers, father_planting_limes=father_planting_limes, village_street_window=village_street_window,
             alexander_window_bored=alexander_window_bored, alexander_balcony_sunset=alexander_balcony_sunset, yellow_flower_letter=yellow_flower_letter, alexander_desk_candle=alexander_desk_candle)
if __name__ == "__main__":
    for n, fn in FILES.items():
        open(f"{OUT}/{n}.svg", "w", encoding="utf-8").write(fn()); print("wrote", n)

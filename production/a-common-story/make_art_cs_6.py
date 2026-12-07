#!/usr/bin/env python3
"""A Common Story, group 6 (complete edition): Yulia's story, the days on the sofa, the fishing and Liza (Parts XVIII to XXII)."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from make_art_cs_5 import *
from make_art_cs_5 import R
import make_art_cs_3 as k3
horse = k3.horse

def facade(x, y, w, h, col, r, lit=.3, rows=3, cols=None, wc="#2a2f3e"):
    cols = cols or max(2, int(w // 80))
    s = rect(x, y - h, w, h, col) + rect(x - 6, y - h - 12, w + 12, 14, "#00000033")
    for i in range(rows):
        for j in range(cols):
            s += rect(x + (j + .5) * w / cols - 16, y - h + 30 + i * (h - 40) / rows, 32, 46, GOLD if r.random() < lit else wc)
    return s
def snow(r, n=120, ymax=900): return "".join(circ(r.randint(0, 1600), r.randint(0, ymax), r.choice((2, 3, 3, 4)), "#fff", 'opacity=".8"') for _ in range(n))
def riverside(r, c1="#a9c8e0", c2="#e4ead8", water="#7fa6bc", wy=390, by=600, bank="#6f9450", far="#5a7e4c", sun=None):
    """A river seen from a grassy bank: the far bank with trees, water with ripples, the near bank below `by`."""
    d, b = sky(c1, c2)
    if sun: b += circ(sun[0], sun[1], 60, sun[2]) + circ(sun[0], sun[1], 110, sun[2], 'opacity=".25"')
    b += "".join(ell(x, wy - 26 + r.randint(-10, 10), r.randint(90, 150), r.randint(40, 70), far) for x in range(0, 1700, 140)) + rect(0, wy - 16, 1600, 30, far)
    b += rect(0, wy, 1600, by - wy + 40, water) + "".join(rect(r.randint(0, 1500), r.randint(wy + 14, by), r.randint(50, 180), 4, "#ffffff", 'opacity=".35"') for _ in range(34))
    b += path(f"M0 {by} Q400 {by-36} 800 {by-6} T1600 {by-14} L1600 900 L0 900 Z", bank)
    b += "".join(path(f"M{x} {y} l6 -18 l6 18 Z", "#5a8040") for x, y in ((r.randint(0, 1590), r.randint(by + 30, 890)) for _ in range(70)))
    return d, b
def bench(x, y, w=300, col="#4a3426"):
    return rect(x, y - 60, w, 14, col) + rect(x, y - 130, w, 12, col) + rect(x, y - 104, w, 10, col) + rect(x + 14, y - 130, 12, 130, "#33261e") + rect(x + w - 26, y - 130, 12, 130, "#33261e")
def rods(x, y, n=5, col="#3a2c1c"):
    return "".join(line(x + i * 34, y, x + 180 + i * 46, y - 260 + i * 12, col, 4) + line(x + 180 + i * 46, y - 260 + i * 12, x + 190 + i * 46, y - 120, "#e8e4d8", 1.5) + circ(x + 190 + i * 46, y - 120, 4, RED) for i in range(n))
def parasol(x, y, col="#c8503a"): return line(x, y, x, y - 130, "#3a2a22", 4) + path(f"M{x-70} {y-120} Q{x} {y-190} {x+70} {y-120} Z", col)


# 15 -- the sledge cab on the Liteynaya
def cab_liteynaya():
    r = R(71); d, b = sky("#3a4466", "#b08a8a")
    for x, w, h, c in ((0, 330, 430, "#5a5468"), (330, 260, 360, "#6a5a62"), (590, 380, 470, "#4e4a60"), (970, 300, 390, "#665a66"), (1270, 330, 440, "#565068")): b += facade(x, 610, w, h, c, r, .4)
    b += rect(0, 610, 1600, 290, "#dfe4ec") + path("M0 640 Q400 620 800 650 T1600 630 L1600 700 L0 700 Z", "#cdd4e0")
    for x in (240, 820, 1400): b += rect(x - 5, 420, 10, 200, "#1c1c26") + rect(x - 16, 384, 32, 40, GOLD) + glow(x, 404, 150, .3)
    b += horse(840, 770, 1.15, "#4a3428")
    b += path("M360 790 Q350 730 420 720 L640 720 L690 760 L720 790 Z", "#2a2230") + path("M330 800 Q520 820 760 800 L770 812 Q520 836 330 812 Z", "#14121a") + line(700, 760, 930, 690, "#3a2a22", 5)
    b += St(600, 760, 1.05, "#3a4a3a", "#6a5a4a", whisk="#6a5a4a", hat="cap", wide=1.3, la=(60, -110), ra=(70, -104), rot=-6) + St(450, 762, 1.15, la=(20, -90), ra=(40, -86), hat="top", **dict(ALEX, coat="#3a3a50"))
    return finish(d, b + snow(r, 110, 700))

# 16 -- the girl raised on novels
def yulia_reading_novels():
    r = R(72); d, b = room("#6a5a52", "#74645a", "#3a2c26", 680, "#2a1e1a", step=120)
    b += rect(520, 110, 560, 470, "#e8a070") + circ(900, 300, 70, "#f4d48a") + facade(560, 580, 300, 250, "#6a4a40", r, .2, 3, 3, "#4a3430") + path("M540 330 L710 250 L880 330 Z", "#4a302a")
    b += rect(520, 110, 560, 470, "none", 'stroke="#e0d4bc" stroke-width="16"') + rect(796, 110, 10, 470, "#e0d4bc") + rect(520, 580, 560, 40, "#8a6a52") + rect(500, 610, 600, 16, "#5a4030")
    b += path("M450 90 L450 640 L530 640 Q500 360 560 90 Z", "#7a4a5a") + path("M1150 90 L1150 640 L1070 640 Q1100 360 1040 90 Z", "#7a4a5a")
    b += Ld(760, 640, 1.2, "#c8d0e0", "#2a1c18", skin=PALE, la=(-6, -128), ra=(18, -126), skirt=.7, extra=rect(-22, -150, 48, 30, "#8a3a32"))
    b += "".join(rect(880 + i * 6, 600 - i * 20, 110, 20, c) for i, c in enumerate(("#6a3a32", "#3a4a5a", "#7a6a3a", "#5a2a4a", "#3a5a4a")))
    b += stable(280, 800, 260, 150) + rect(210, 630, 120, 20, "#8a8478") + rect(222, 616, 96, 14, "#a8a090") + line(360, 650, 372, 600, PAPER, 3)
    return finish(d, b)

# 17 -- the French tutor (and the Russian teacher) in the schoolroom
def french_tutor_notebook():
    d, b = room("#8a8a78", None, "#5a4636", 650, "#3a2c22")
    b += pwindow(160, 90, 260, 460, "#d4dcd8", "#5a6a5a") + rect(1150, 150, 230, 500, "#3a2c22") + rect(1168, 168, 194, 482, "#b0a890") + picture(620, 120, 280, 200, "#c8c0a0", "#5a4030") + path("M640 300 Q700 180 760 250 Q820 160 880 300 Z", "#8aa08a")
    b += Ld(1230, 648, 1.05, "#6a5a70", "#5a4a40", kerch="#f1e6cc") + Mn(1310, 648, 1.1, "#3a3a44", "#8a8478", wide=1.3, bald=True)
    b += stable(700, 760, 420, 150) + rect(560, 596, 120, 14, "#3a4a5a") + rect(720, 600, 90, 10, PAPER) + rect(860, 560, 30, 50, "#2a2a30")
    b += chair(520, 770, 1.3) + Ld(530, 770, 1.1, "#c8d0e0", "#2a1c18", skin=PALE, la=(-10, -110), ra=(70, -124), skirt=.6)
    b += Mn(900, 790, 1.4, "#3a4a6a", "#2a2018", whisk="#2a2018", flip=-1, la=(-30, -110), ra=(110, -140), pants="#c8c0a8", extra=rect(-52, -128, 40, 30, PAPER, 'transform="rotate(-10 -30 -110)"'))
    return finish(d, b)

# 18 -- the German teacher's cupboard
def german_tutor_cupboard():
    r = R(74); d, b = room("#7a7468", None, "#5a4a3c", 660, "#3a3026")
    b += path("M0 0 L1600 0 L1600 120 L0 300 Z", "#5a5448") + rect(1120, 250, 200, 220, "#b8c0c8") + rect(1120, 250, 200, 220, "none", 'stroke="#3a3026" stroke-width="12"') + rect(1214, 250, 10, 220, "#3a3026")
    b += rect(560, 260, 300, 400, "#4a3426") + rect(580, 280, 260, 360, "#1e1612") + "".join(rect(580, y, 260, 10, "#4a3426") for y in (390, 500)) + rect(600, 330, 60, 60, "#6a3a32") + rect(690, 440, 80, 60, "#3a4a5a")
    b += path("M880 300 L1010 320 L1010 668 L880 660 Z", "#5a4030") + circ(900, 480, 8, "#c8a050")
    b += rect(250, 610, 60, 52, "#1c1612") + rect(240, 652, 90, 12, "#1c1612") + rect(330, 620, 50, 42, "#1c1612") + path("M440 664 L470 560 L500 664 Z", "#f1ece0") + rect(1060, 590, 50, 74, "#8a9aa0", 'rx="16"') + rect(1076, 560, 18, 34, "#8a9aa0") + rect(1160, 600, 70, 64, "#6a4a30") + line(1196, 600, 1230, 560, "#3a2a22", 6)
    b += "".join(ell(660 + r.randint(-110, 130), 380 + r.randint(-90, 60), r.randint(40, 90), r.randint(20, 40), "#d8d0c0", 'opacity=".22"') for _ in range(9))
    b += Mn(680, 790, 1.5, "#4a4438", "#8a8478", bald=True, la=(-60, -210), ra=(70, -214), extra=rect(-80, -246, 50, 64, "#6a4a3a", 'transform="rotate(-18 -60 -214)"') + rect(34, -250, 50, 64, "#4a5a4a", 'transform="rotate(16 60 -214)"'))
    return finish(d, b)

# 19 -- the ballroom
def yulia_debut():
    r = R(75); d, b = room("#6a5a48", "#74644e", "#8a6a48", 640, "#4a3a2a", step=160)
    b += "".join(rect(x, 60, 120, 560, "#e8dcc0", 'opacity=".5"') + rect(x - 14, 40, 148, 30, "#c9a050") for x in (100, 520, 960, 1380))
    for cx in (420, 1180): b += glow(cx, 150, 520, .22) + rect(cx - 4, 0, 8, 100, "#c9a050") + ell(cx, 130, 170, 22, "none", 'stroke="#c9a050" stroke-width="8"') + "".join(f'<path d="M{x} 120 q-7 -16 0 -30 q7 14 0 30 Z" fill="#fff0b0"/>' for x in range(cx - 150, cx + 160, 38))
    for i, (x, c1, c2) in enumerate(((240, "#7a3a5a", "#22222c"), (1030, "#3a6a6a", "#2a2a44"), (1320, "#c8a0b0", "#22222c"))):
        b += Ld(x, 720, 1.05, c1, "#3a2a22", la=(-30, -140), ra=(50, -150), flip=1) + Mn(x + 90, 720, 1.1, c2, "#2a2018", la=(-60, -150), ra=(40, -98))
    b += Ld(720, 820, 1.5, la=(-40, -110), ra=(36, -104), **YULIA)
    b += rtable(1440, 860, 240, 130, "#2c5a3c", cloth="#2c5a3c") + St(1300, 880, 1.4, "#2a3a2a", "#6a5a4a", whisk="#6a5a4a", wide=1.4, la=(30, -100), ra=(80, -120), extra=circ(0, -166, 9, "#e8c050") + rect(74, -138, 22, 30, PAPER))
    return finish(d, b)

# 20 -- the summer walk away from the fireworks
def summer_walk_fireworks():
    r = R(76); d, b = sky("#2c3458", "#c98a6a")
    b += stars(r, 40, 1600, 300)
    for cx, cy, c in ((1150, 200, "#f4d48a"), (1350, 300, "#e88a6a"), (980, 320, "#e8e0f0")):
        b += "".join(line(cx, cy, cx + 90 * math.cos(a / 12 * 6.283), cy + 90 * math.sin(a / 12 * 6.283), c, 3, 'opacity=".8"') for a in range(12)) + circ(cx, cy, 8, c)
    b += rect(0, 560, 1600, 340, "#2a3a2c") + path("M0 900 Q500 700 900 640 L1100 640 Q800 760 700 900 Z", "#8a7a60", 'opacity=".7"')
    b += "".join(Mn(x, 600, .5, "#14141c", "#14141c", skin="#14141c") for x in range(1000, 1500, 36)) + rect(1080, 520, 220, 60, "#1c1c26") + path("M1060 520 L1190 460 L1320 520 Z", "#1c1c26") + "".join(circ(x, 540, 6, GOLD) for x in range(1100, 1300, 30))
    for x, h in ((120, 620), (430, 540), (760, 480)): b += tree(r, x, 640 + h * .1, h, h * .7, ("#1c2c24", "#24362a"), "#16201a")
    b += Ld(470, 830, 1.5, la=(-34, -112), ra=(40, -130), **YULIA) + Mn(600, 830, 1.55, la=(-40, -130), ra=(40, -98), hat="top", **ALEX)
    return finish(d, b, .45)

# 21 -- the visions of the life given up
def magic_circle_visions():
    d, b = tsalon()
    b += sofa(180, 700, 520, "#6a2a44", "#7a3452") + Ld(330, 700, 1.25, la=(-20, -108), ra=(70, -120), **YULIA) + St(540, 730, 1.35, la=(10, -80), ra=(30, -76), **ALEX)
    b += rtable(110, 760, 160, 120) + lamp(110, 640, .22, 380)
    for cx, cy, rr in ((900, 250, 150), (1220, 200, 170), (1160, 500, 150), (1460, 420, 120)): b += circ(cx, cy, rr, "#c8c0e0", 'opacity=".16"') + circ(cx, cy, rr - 16, "#c8c0e0", 'opacity=".1"')
    v = 'opacity=".55"'
    b += f'<g {v}>' + Mn(850, 330, .7, "#d8d0e8", "#d8d0e8", skin="#d8d0e8", la=(-60, -230), ra=(40, -98)) + Mn(950, 330, .7, "#d8d0e8", "#d8d0e8", skin="#d8d0e8", la=(-40, -98), ra=(60, -230)) + rect(884, 190, 10, 30, "#e8e0f0") + '</g>'
    b += f'<g {v}>' + Ld(1170, 290, .75, "#e8d8e8", "#d8d0e8", skin="#d8d0e8", la=(-30, -140), ra=(50, -150)) + Mn(1250, 290, .78, "#d8d0e8", "#d8d0e8", skin="#d8d0e8", la=(-60, -150), ra=(40, -98)) + "".join(circ(x, 80, 5, "#fff0b0") for x in range(1140, 1310, 30)) + '</g>'
    b += f'<g {v}>' + rect(1080, 520, 170, 12, "#d8d0e8") + rect(1100, 532, 12, 60, "#d8d0e8") + rect(1220, 532, 12, 60, "#d8d0e8") + St(1120, 590, .62, "#d8d0e8", "#d8d0e8", skin="#d8d0e8", la=(40, -110), ra=(60, -112)) + '</g>'
    b += f'<g {v}>' + "".join(rect(1410 + i * 4, 470 - i * 14, 100, 12, "#e8e0f0", f'transform="rotate({i*4-6} 1460 460)"') for i in range(6)) + '</g>'
    return finish(d, b, .42)

# 22 -- Yulia in fury
def yulia_fury():
    d, b = room("#8a6a6a", "#94746e", "#4a3434", 660, "#2a1c1c", rug="#6a2a34", step=110)
    b += pwindow(1150, 80, 260, 500, "#e8e4dc", "#8a3a4a") + path("M1150 580 L700 900 L1300 900 L1410 580 Z", "#fff", 'opacity=".07"') + picture(250, 120, 200, 260, "#6a5a60")
    b += sofa(160, 680, 420, "#6a2a44", "#7a3452") + rect(300, 560, 150, 60, "#c8a050", 'transform="rotate(-12 360 590)"')
    b += rect(560, 760, 90, 50, "#8aa0b8", 'transform="rotate(70 600 780)"') + circ(690, 800, 12, "#8aa0b8") + circ(720, 770, 8, "#8aa0b8")
    b += Ld(830, 800, 1.6, la=(-90, -270), ra=(70, -150), rot=4, extra="".join(line(sx, -206, sx * 1.6, -160, "#2a1c18", 7) for sx in (-14, 14)), **YULIA)
    b += Mn(1180, 810, 1.55, flip=-1, la=(-30, -100), ra=(30, -100), extra=rect(-52, -104, 44, 36, "#14131a") + rect(-60, -72, 60, 6, "#14131a"), **ALEX)
    return finish(d, b, .3)

# 23 -- the uncle comes to the rescue
def uncle_nephew_rescue():
    r = R(79); d, b = lodging(False)
    b += "".join(circ(r.randint(1020, 1200), r.randint(160, 470), 3, "#fff") for _ in range(16))
    b += rect(60, 110, 220, 540, "#4a3426") + rect(84, 134, 172, 516, "#2a2420") + Mn(170, 660, 1.3, la=(-40, -98), ra=(70, -130), extra=rect(56, -150, 36, 60, "#14121a", 'rx="8"') + rect(60, -100, 60, 16, "#14121a", 'rx="6"'), **YEVSEY)
    b += rect(1260, 540, 300, 26, "#4a3022") + rect(1270, 490, 280, 54, "#8a8478") + rect(1544, 450, 16, 200, "#3a2418")
    b += chair(520, 800, 1.5) + St(540, 800, 1.5, la=(30, -90), ra=(60, -86), cross=True, **UNCLE)
    b += Mn(980, 810, 1.55, flip=-1, rot=-4, la=(-60, -150), ra=(60, -120), extra=rect(48, -128, 44, 36, "#14131a") + rect(40, -96, 60, 6, "#14131a"), **ALEX)
    return finish(d, b)

def sofa_room(night=False):
    d, b = lodging(night, True)
    b += sofa(200, 680, 520, "#5a4a3a" if not night else "#2e2a30", "#6a5846" if not night else "#38323a")
    return d, b

# 24 -- the dispute by the sofa
def sofa_dispute():
    d, b = sofa_room()
    b += St(430, 716, 1.4, "#8a5a3a", "#6a4a2a", skin="#e6caa8", la=(40, -120), ra=(30, -124), rot=-14, pants="#6a5a50")
    b += chair(930, 800, 1.5, flip=-1) + St(910, 800, 1.5, flip=-1, la=(30, -90), ra=(70, -200), **UNCLE)
    b += stable(1300, 800, 240, 140) + "".join(rect(1200 + (i % 4) * 40 + ((i // 4) % 2) * 0, 640 + (i // 4) * 0, 36, 10, "#3a2a22" if i % 2 else "#e8dcc0") for i in range(5)) + line(1420, 660, 1500, 420, "#3a2c1c", 5) + line(1380, 660, 1430, 400, "#3a2c1c", 5)
    b += rect(760, 640, 60, 12, "#3a4a5a", 'transform="rotate(12 790 646)"') + rect(120, 600, 60, 60, "#6a4a3a", 'rx="12"')
    return finish(d, b)

# 25 -- the wasted face (a close view)
def alexander_wasted_face():
    d, b = room("#a89c88", None, "#6a5240", 860, "#3a2c22")
    b += rect(1050, 60, 380, 520, "#8a4a38") + "".join(rect(1050, y, 380, 4, "#6a3428") for y in range(90, 580, 40)) + rect(1050, 60, 380, 520, "none", 'stroke="#3a2a22" stroke-width="18"') + rect(1232, 60, 14, 520, "#3a2a22")
    b += Mn(560, 1190, 3.0, "#8a5a3a", "#6a4a2a", skin="#dcc4a4", la=(-60, -70), ra=(110, -150), extra=rect(100, -160, 60, 12, "#6a4a2a", 'rx="5"') + ell(-7, -209, 2.4, 1.6, "#5a4030") + ell(7, -209, 2.4, 1.6, "#5a4030") + path("M-11 -206 Q-7 -203 -3 -206 M3 -206 Q7 -203 11 -206", "none", 'stroke="#b89a7a" stroke-width="1"') + line(-8, -221, 8, -221, "#b89a7a", 1.2) + line(-7, -217, 7, -217, "#b89a7a", 1))
    b += Mn(1180, 1130, 2.7, flip=-1, rot=-6, la=(-40, -98), ra=(60, -110), **dict(UNCLE, hair="#5a504a", whisk="#5a504a"))
    return finish(d, b, .3)

# 26 -- the revels in the restaurant
def restaurant_revels():
    r = R(82); d, b = room("#4a2e2e", "#543636", "#2a1a18", 650, "#1a1010", step=100)
    b += pwindow(1240, 90, 230, 430, "#3a4a6a", "#6a2a2a") + picture(200, 120, 260, 180, "#5a4a3a") + picture(620, 100, 200, 240, "#4a5a50")
    b += rect(260, 620, 1040, 26, "#e8e0d0") + path("M260 646 L1300 646 L1270 800 L290 800 Z", "#d8d0c0") + glow(780, 500, 600, .2)
    b += "".join(rect(x, 560, 22, 60, c, 'rx="8"') + rect(x + 6, 536, 10, 28, c) for x, c in ((340, "#2a4a3a"), (470, "#3a2a22"), (620, "#2a4a3a"), (900, "#3a2a22"), (1050, "#2a4a3a"), (1190, "#2a4a3a"))) + candle(760, 620, 70) + candle(980, 620, 50)
    b += "".join(path(f"M{x} {y} l10 -16 l8 18 l-14 8 Z", "#c8e0e8", 'opacity=".8"') for x, y in ((r.randint(300, 1300), r.randint(820, 880)) for _ in range(14)))
    for x, c, h, la, ra in ((330, "#2a2a34", "#2a2018", (-70, -260), (40, -98)), (560, "#3a2e3a", "#6a4a2a", (-40, -98), (70, -270)), (1010, "#22222c", "#3a2c24", (-80, -250), (40, -98)), (1240, "#2e3440", "#8a6a4a", (-40, -98), (80, -260))):
        b += Mn(x, 640, 1.35, c, h, la=la, ra=ra, extra=path(f"M{la[0]-10 if la[1]<-200 else ra[0]-10} -290 l20 0 l-6 26 l-8 0 Z", "#e8e0c0"))
    b += Mn(790, 640, 1.35, la=(-40, -98), ra=(40, -98), **dict(ALEX, skin=PALE))
    return finish(d, b, .45)

# 27 -- brooding at night on the sofa
def alexander_brooding_night():
    d, b = sofa_room(True)
    b += path("M1010 480 L500 900 L1100 900 L1210 480 Z", "#8a9ac8", 'opacity=".12"') + rect(1010, 150, 200, 330, "#5a6a98", 'opacity=".5"') + circ(1150, 220, 26, "#e8e8f0")
    b += f'<g transform="translate(450 600) rotate(-78)">' + Mn(0, 0, 1.4, "#5a4a44", "#6a4a2a", skin="#c8b8a8", la=(-40, -98), ra=(-6, -140)) + '</g>'
    for cx, cy, rr in ((640, 300, 190), (840, 240, 150), (460, 330, 90)): b += ell(cx, cy, rr, rr * .6, "#c8c8e0", 'opacity=".14"')
    b += '<g opacity=".5">' + rect(520, 330, 380, 6, "#d8d8ec") + Ld(660, 334, .7, "#e8e8f4", "#c8c8dc", skin="#d8d8ec", la=(-30, -112), ra=(50, -140)) + Mn(760, 334, .75, "#c8c8dc", "#c8c8dc", skin="#d8d8ec", la=(-60, -140), ra=(40, -98)) + ell(560, 250, 60, 50, "#c8c8dc") + rect(554, 280, 12, 54, "#c8c8dc") + '</g>'
    return finish(d, b, .5)

# 28 -- old Kostyakov in the Sands
def kostyakov_peski():
    r = R(84); d, b = sky("#a8c0d8", "#e8e0c8")
    for x, w, h, c in ((0, 360, 260, "#8a6a4a"), (400, 300, 220, "#9a7a52"), (760, 380, 280, "#7a6044"), (1200, 400, 240, "#8f7350")):
        b += rect(x, 600 - h, w, h, c) + path(f"M{x-20} {600-h} L{x+w/2} {600-h-110} L{x+w+20} {600-h} Z", "#5a4034") + "".join(rect(x + 40 + i * 100, 600 - h + 60, 56, 70, "#e8e4d0", 'stroke="#f4f0e0" stroke-width="8"') for i in range(int(w // 110))) + "".join(line(x, y, x + w, y, "#00000022", 2) for y in range(600 - h + 20, 600, 22))
    b += "".join(rect(x, 520, 8, 90, "#6a5a48") for x in range(360, 400, 12)) + rect(0, 600, 1600, 300, "#b8a888") + rect(0, 600, 1600, 40, "#a89878") + tree(r, 1130, 600, 330, 220)
    # the funeral going by
    b += horse(1050, 770, .9, "#1a1a1e", mane="#0a0a0e") + rect(700, 640, 300, 90, "#1c1a22") + rect(720, 600, 260, 44, "#2a2630", 'rx="10"') + path("M690 640 L1010 640 L990 620 L710 620 Z", "#3a3440") + circ(770, 760, 44, "none", 'stroke="#1c1a22" stroke-width="10"') + circ(940, 760, 44, "none", 'stroke="#1c1a22" stroke-width="10"') + line(1000, 700, 1060, 680, "#1c1a22", 5)
    b += "".join(Mn(x, 800 - (i % 2) * 14, .85, "#1c1a22", "#2a2018", hat="top") if i % 3 else Ld(x, 800, .8, "#1c1a22", "#2a2018", kerch="#14121a") for i, x in enumerate(range(380, 680, 60)))
    b += Mn(250, 850, 1.6, "#8a6a5a", "#8a8478", whisk="#8a8478", hat="cap", wide=1.2, la=(-20, -100), ra=(20, -100), extra=rect(-42, -100, 84, 12, "#e8dcc0") + path("M30 -96 l30 20 l-20 14 Z", "#e8dcc0"))
    return finish(d, b)

# 29 -- Kostyakov scolds over his rods
def kostyakov_scolds():
    r = R(85); d, b = riverside(r)
    b += tree(r, 180, 700, 620, 460) + rods(620, 700, 6)
    b += Mn(560, 780, 1.45, la=(-70, -200), ra=(60, -150), flip=-1, wide=1.15, rot=-4, **KOST)
    b += Mn(1060, 790, 1.4, la=(-40, -98), ra=(30, -120), flip=-1, hat="top", **LFATHER) + rect(900, 760, 60, 50, "#6a7a80", 'rx="6"') + line(900, 760, 960, 760, "#3a3a40", 4)
    b += rect(1300, 700, 170, 26, "#7a7468", 'rx="12"') + St(1370, 706, .95, flip=-1, la=(10, -80), ra=(30, -76), rot=-8, **ALEX)
    return finish(d, b, .25)

# 30 -- the fisherman in a picturesque pose
def idyllic_fisherman():
    r = R(86); d, b = riverside(r, sun=(1300, 150, "#f4e8b0"))
    b += tree(r, 420, 720, 680, 520) + line(560, 640, 880, 420, "#3a2c1c", 4) + line(880, 420, 890, 560, "#e8e4d8", 1.5) + circ(890, 560, 4, RED)
    b += St(500, 760, 1.4, la=(60, -110), ra=(30, -84), rot=-12, extra=path("M-12 -182 L12 -182 L4 -164 L-4 -164 Z", "#5a8ac8"), **dict(ALEX, coat="#4a5a7a", pants="#c8c0a8"))
    b += Ld(1040, 800, 1.45, la=(-34, -112), ra=(50, -150), flip=-1, extra=parasol(50, -150), **LIZA) + Mn(1200, 800, 1.35, flip=-1, hat="top", **LFATHER)
    return finish(d, b, .25)

# 31 -- Liza's profile in the wind
def liza_profile_wind():
    r = R(87); d, b = riverside(r, "#b8c8d8", "#e8e0d0", "#86a4b4")
    b += tree(r, 1400, 720, 600, 440) + bench(1130, 790, 320) + St(1260, 800, 1.3, flip=-1, la=(30, -110), ra=(40, -70), **ALEX)
    b += Mn(450, 800, 1.4, hat="top", la=(-40, -98), ra=(60, -120), **LFATHER)
    b += Ld(600, 810, 1.55, "#d8c8d8", "#3a2a22", la=(-60, -124), ra=(34, -112), extra=path("M14 -214 Q60 -220 84 -196 Q56 -204 14 -200 Z", "#3a2a22") + path("M60 -90 Q150 -70 190 -20 Q110 -40 70 -20 Z", "#d8c8d8") + path("M20 -176 Q90 -170 110 -130 Q60 -150 22 -150 Z", "#8a9ab8"))
    b += "".join(path(f"M{x} {y} q30 -10 60 0", "none", 'stroke="#fff" stroke-width="3" opacity=".5"') for x, y in ((760, 300), (900, 340), (300, 250), (1050, 260)))
    return finish(d, b, .25)

# 32 -- the samovar on the bank
def samovar_on_bank():
    r = R(88); d, b = riverside(r, "#c8b8a0", "#f0d8a8", "#9aa8a8", sun=(300, 330, "#f8d890"))
    b += tree(r, 1380, 720, 640, 480) + stable(760, 800, 360, 130, "#8a6a48") + rect(590, 660, 340, 12, "#f1ece0")
    b += rect(730, 560, 70, 100, "#c8a050", 'rx="20"') + rect(752, 530, 26, 34, "#a8843a") + rect(740, 656, 50, 12, "#a8843a") + line(800, 610, 830, 620, "#a8843a", 6) + "".join(ell(765 + i * 10, 500 - i * 34, 18 + i * 6, 12 + i * 3, "#fff", 'opacity=".4"') for i in range(4))
    b += "".join(rect(x, 640, 26, 20, "#f4f0e8") for x in (630, 680, 860)) + rect(900, 610, 20, 50, "#6a3a22", 'rx="6"')
    b += Ld(590, 810, 1.4, la=(-34, -112), ra=(70, -130), **LIZA) + St(1020, 820, 1.4, flip=-1, wide=1.15, la=(30, -90), ra=(90, -130), extra=rect(84, -150, 20, 26, "#e8e0c8"), **KOST)
    b += Mn(1200, 800, 1.3, flip=-1, hat="top", **LFATHER) + Mn(250, 800, 1.4, la=(-40, -98), ra=(60, -150), rot=-3, **ALEX)
    return finish(d, b, .25)

# 33 -- Childe Harold on the bench by the brook
def childe_harold_bench():
    r = R(89); d, b = sky("#a9c8e0", "#dce8d0")
    b += "".join(ell(x, 380 + r.randint(-20, 20), r.randint(120, 200), r.randint(70, 120), "#5a7e4c") for x in range(0, 1700, 150)) + rect(0, 400, 1600, 500, "#6f9450")
    b += path("M0 640 Q300 600 600 680 T1200 700 T1600 660 L1600 760 Q1300 800 1000 780 T400 760 T0 730 Z", "#8fc0d8") + path("M100 680 q60 -14 120 0 M700 730 q60 -14 120 0 M1250 730 q60 -14 120 0", "none", 'stroke="#fff" stroke-width="4" opacity=".6"')
    b += "".join(path(f"M{x} {y} l6 -18 l6 18 Z", "#5a8040") for x, y in ((r.randint(0, 1590), r.randint(420, 620)) for _ in range(50)))
    b += tree(r, 1050, 600, 620, 520) + bench(560, 620, 420)
    b += Ld(690, 626, 1.3, la=(-20, -108), ra=(60, -116), **LIZA) + St(860, 640, 1.35, flip=-1, la=(46, -112), ra=(-10, -120), extra=rect(-36, -146, 50, 34, "#6a3a32") + rect(-32, -142, 42, 26, PAPER), **ALEX)
    return finish(d, b, .25)

# 34 -- hurrying across the field to the river
def alexander_hurries_to_river():
    r = R(90); d, b = sky("#a9c8e0", "#f0e8c8")
    b += circ(1300, 170, 70, "#f8e8a0") + "".join(ell(x, 430, r.randint(100, 160), r.randint(50, 90), "#5a7e4c") for x in range(700, 1700, 130)) + rect(600, 440, 1000, 40, "#8fb8d0")
    b += rect(0, 470, 1600, 430, "#c8b060") + path("M0 470 Q500 440 700 470 L700 480 L0 520 Z", "#b8a050") + path("M200 900 Q500 700 900 560 Q1100 500 1300 480 L1340 484 Q1100 540 960 620 Q700 760 600 900 Z", "#a88a58")
    b += "".join(line(x, y, x + 4, y - 26, "#a8903c", 3) for x, y in ((r.randint(0, 1590), r.randint(520, 890)) for _ in range(160)))
    b += Ld(1260, 500, .4, **LIZA) + Mn(1300, 500, .42, hat="top", **LFATHER)
    b += Mn(760, 820, 1.5, rot=8, la=(-90, -140), ra=(50, -110), **dict(ALEX, coat="#4a5a7a"))
    b += Mn(520, 850, 1.45, rot=4, wide=1.15, la=(-40, -90), ra=(60, -150), extra="".join(line(-30 - i * 6, -30, 40 + i * 14, -330, "#3a2c1c", 3.5) for i in range(4)) + rect(-66, -96, 50, 50, "#6a7a80", 'rx="6"'), **KOST)
    return finish(d, b, .25)

# 35 -- Liza waiting at sunset
def liza_waiting_sunset():
    r = R(91); d, b = riverside(r, "#5a5a88", "#f0a060", "#c88a70", bank="#3a4a34", far="#2a3a34", sun=(1050, 372, "#f8d080"))
    b += rect(980, 400, 140, 200, "#f8d080", 'opacity=".25"') + path("M300 470 Q340 486 400 470 L392 480 Q340 496 306 480 Z", "#1a1a22") + Mn(350, 474, .32, "#1a1a22", "#1a1a22", skin="#1a1a22")
    b += tree(r, 1320, 720, 640, 480, ("#1e2c24", "#28382a"), "#16201a") + bench(900, 800, 340, "#2a2018")
    b += Ld(1040, 806, 1.4, "#c8b8b0", "#2a1c18", la=(-60, -150), ra=(8, -196), extra=rect(-2, -206, 22, 18, PAPER))
    b += path("M0 720 L420 690 L440 706 L0 760 Z", "#2a3428")
    return finish(d, b, .4)

# 36 -- the path to the summerhouse
def path_to_summerhouse():
    r = R(92); d, b = sky("#4a5078", "#e8a878")
    b += stars(r, 20, 1600, 200) + "".join(ell(x, 430, r.randint(120, 200), r.randint(80, 130), "#2a3a30") for x in range(0, 1700, 150)) + rect(0, 440, 1600, 460, "#3a4a34")
    b += rect(0, 440, 700, 200, "#8a7a48") + "".join(line(x, 640, x + 6, 450, "#7a6a3c", 2) for x in range(0, 700, 22))
    b += path("M300 900 Q700 760 1000 640 L1120 640 Q900 780 760 900 Z", "#7a6a54")
    b += rect(1040, 380, 360, 270, "#1c1814") + "".join(line(x, 380, x, 650, "#3a2c24", 3) for x in range(1060, 1400, 28)) + "".join(line(1040, y, 1400, y, "#3a2c24", 3) for y in range(400, 650, 30)) + path("M1000 384 L1220 260 L1440 384 Z", "#3a2a24") + rect(1160, 440, 110, 210, "#0e0c0a")
    b += tree(r, 1500, 660, 520, 380, ("#1c2c24", "#24362a"), "#16201a") + tree(r, 120, 680, 560, 420, ("#1c2c24", "#24362a"), "#16201a")
    b += Ld(820, 760, 1.25, la=(-34, -112), ra=(40, -120), flip=-1, **LIZA) + Mn(600, 830, 1.45, la=(-40, -98), ra=(50, -120), **ALEX)
    return finish(d, b, .45)

# 37 -- the leap over the parting bridge
def drawbridge_leap():
    r = R(93); d, b = sky("#10142a", "#2a3050")
    b += stars(r, 70, 1600, 380) + circ(1280, 160, 50, "#e8e8f0") + rect(0, 420, 1600, 480, "#0c1020") + "".join(rect(r.randint(0, 1500), r.randint(440, 880), r.randint(60, 240), 4, "#5a6a98", 'opacity=".4"') for _ in range(50))
    for x, w, h in ((0, 200, 90), (220, 260, 130), (1100, 240, 110), (1360, 240, 80)): b += rect(x, 420 - h, w, h, "#161a30") + "".join(rect(x + 30 + i * 60, 420 - h + 30, 18, 24, GOLD, 'opacity=".7"') for i in range(int(w // 70)))
    b += path("M0 560 L640 600 L640 640 L0 610 Z", "#3a2c22") + path("M960 600 L1600 560 L1600 610 L960 640 Z", "#3a2c22") + "".join(rect(x, 520 + (x * .06 if x < 640 else (1600 - x) * .06), 8, 60, "#2a2018") for x in list(range(20, 640, 70)) + list(range(980, 1600, 70)))
    b += "".join(path(f"M{x} 640 q40 30 110 0 l-10 50 q-50 20 -90 0 Z", "#2a2018") for x in (60, 330, 520, 980, 1240, 1460))
    b += path("M660 720 Q800 700 940 720 L930 780 Q800 800 670 780 Z", "#1a1410") + rect(700, 660, 200, 60, "#2a2018")
    b += f'<g transform="translate(790 560) rotate(14)">' + Mn(0, 0, 1.3, la=(-90, -210), ra=(90, -220), **dict(ALEX, coat="#3a4468")).replace('<rect x="-26.0" y="-72" width="22.0" height="72"', '<rect x="-26.0" y="-72" width="22.0" height="72" transform="rotate(38 -15 -72)"').replace('<rect x="4.0" y="-72" width="22.0" height="72"', '<rect x="4.0" y="-72" width="22.0" height="72" transform="rotate(-44 15 -72)"') + '</g>'
    b += Mn(1200, 590, 1.0, "#4a4038", "#8a8478", hat="cap", la=(-60, -190), ra=(40, -98)) + rect(1250, 470, 8, 120, "#2a2018") + rect(1238, 440, 32, 36, GOLD) + glow(1254, 458, 130, .3)
    return finish(d, b, .45)


FILES = dict(cab_liteynaya=cab_liteynaya, yulia_reading_novels=yulia_reading_novels, french_tutor_notebook=french_tutor_notebook, german_tutor_cupboard=german_tutor_cupboard,
             yulia_debut=yulia_debut, summer_walk_fireworks=summer_walk_fireworks, magic_circle_visions=magic_circle_visions, yulia_fury=yulia_fury, uncle_nephew_rescue=uncle_nephew_rescue,
             sofa_dispute=sofa_dispute, alexander_wasted_face=alexander_wasted_face, restaurant_revels=restaurant_revels, alexander_brooding_night=alexander_brooding_night,
             kostyakov_peski=kostyakov_peski, kostyakov_scolds=kostyakov_scolds, idyllic_fisherman=idyllic_fisherman, liza_profile_wind=liza_profile_wind, samovar_on_bank=samovar_on_bank,
             childe_harold_bench=childe_harold_bench, alexander_hurries_to_river=alexander_hurries_to_river, liza_waiting_sunset=liza_waiting_sunset, path_to_summerhouse=path_to_summerhouse,
             drawbridge_leap=drawbridge_leap)
if __name__ == "__main__":
    for n, fn in FILES.items():
        open(f"{OUT}/{n}.svg", "w", encoding="utf-8").write(fn()); print("wrote", n)

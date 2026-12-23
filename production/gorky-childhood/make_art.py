#!/usr/bin/env python3
"""Illustrations for «My Childhood» (Детство): art/<name>.svg 1600x900, covers 3000x3000. Run in this folder; optional picture names (or "covers") as arguments."""
import math, os, sys
sys.dont_write_bytecode = True
import artlib
from artlib import *
from chars import *

# ------------------------------------------------------------------ settings
def room(col="#6a5a46", stripe="#5e4e3c", fy=650, floor="#3a2418"):
    return rect(0, 0, W, H, "#2a2024") + wall(col, stripe, floor, fy)
def day(sky=("#93b6d0", "#ece4cc")):
    return vgrad(0, 0, W, H, *sky)
def night(): return vgrad(0, 0, W, H, "#0e1226", "#2c3050")
def stars(seed=3, n=60, h=380):
    r = R(seed); return "".join(circ(r.uniform(0, W), r.uniform(0, h), r.uniform(1, 2.6), "#f1e6cc", op(f"{r.uniform(.4,.9):.2f}")) for _ in range(n))
def clouds(seed, n=8, col="#f4f0e6", o=.7, h=260):
    r = R(seed); b = ""
    for _ in range(n):
        x, y = r.uniform(0, W), r.uniform(50, h)
        b += "".join(ell(x + d * 60, y + abs(d) * 10, 90 - abs(d) * 20, 34 - abs(d) * 6, col, op(o)) for d in (-1, 0, 1))
    return b
def snow(seed, n=260):
    r = R(seed); return "".join(circ(r.uniform(0, W), r.uniform(0, H), r.uniform(2, 5), "#ffffff", op(f"{r.uniform(.3,.85):.2f}")) for _ in range(n))
def river(y, h, cols=("#8fb0c4", "#4a6c88"), seed=2, glint="#f4f0e0", n=70):
    r = R(seed); b = vgrad(0, y, W, h, *cols)
    for _ in range(n):
        yy = r.uniform(y + 8, y + h - 6); k = (yy - y) / h
        b += rect(r.uniform(-40, W), yy, r.uniform(30, 90) * (.5 + k), 3 + 2 * k, glint, 2, op(f"{r.uniform(.12,.4):.2f}"))
    return b
def shore(y, col="#4e6a48", seed=4):
    b = hill(y - 30, col, seed, 24, h=int(y + 20)); r = R(seed + 9)
    for i in range(46):
        x = i * 36 + r.uniform(-14, 14); hh = r.uniform(30, 62)
        b += path(f"M{x:.0f} {y-hh-8:.0f} L{x+18:.0f} {y-4:.0f} L{x-18:.0f} {y-4:.0f} Z", "#34503a")
    return b + rect(0, y, W, 22, "#b0986c")
def town(y, seed=6, lit=True, col="#2c2a3a", snowy=False):
    r = R(seed); b = ""; x = -20
    while x < W:
        w, h = r.uniform(150, 260), r.uniform(150, 290)
        b += rect(x, y - h, w - 8, h, col) + path(f"M{x-8:.0f} {y-h:.0f} L{x+w/2-4:.0f} {y-h-60:.0f} L{x+w:.0f} {y-h:.0f} Z", "#e4e8ee" if snowy else "#1e1c28")
        for i in range(int((w - 40) // 56)):
            for j in range(int(h // 90)):
                b += rect(x + 24 + i * 56, y - h + 28 + j * 86, 28, 42, "#ffc873" if lit and r.random() < .3 else "#16141e")
        x += w
    return b
def fence(y, h=150, col="#6a4a30"):
    return "".join(rect(x, y - h, 46, h, col) + path(f"M{x} {y-h} l23 -26 l23 26 Z", col) for x in range(0, W, 56)) + rect(0, y - h * .7, W, 16, "#4a3020")
def flames(x, y, s=1.0):
    return g(path("M-60 0 C-90 -70 -30 -90 -34 -170 C6 -130 4 -96 24 -82 C34 -120 62 -126 54 -166 C100 -100 90 -46 60 0 Z", "#ff7a22") +
             path("M-30 0 C-44 -50 -6 -66 -2 -108 C22 -76 46 -46 30 0 Z", "#ffc43a") + path("M-12 0 C-18 -26 0 -34 2 -52 C14 -34 20 -18 12 0 Z", "#fff0b0"), x, y, s)
def icons(x, y):
    b = ""
    for i, (dx, w_, h_) in enumerate(((-130, 100, 130), (0, 130, 170), (150, 100, 130))):
        yy = y - h_ / 2
        b += rect(x + dx - w_ / 2, yy, w_, h_, GOLD, 8) + rect(x + dx - w_ / 2 + 10, yy + 10, w_ - 20, h_ - 20, "#4a1c14")
        b += circ(x + dx, yy + h_ * .38, w_ * .24, "#e8b84a") + circ(x + dx, yy + h_ * .38, w_ * .13, SKIN2) + path(f"M{x+dx-w_*.28:.0f} {yy+h_-12:.0f} Q{x+dx:.0f} {yy+h_*.3:.0f} {x+dx+w_*.28:.0f} {yy+h_-12:.0f} Z", "#7a2420" if i == 1 else "#2e4a6a")
    b += line(x, y + 110, x, y + 130, "#b58a42", 3) + glow(x, y + 146, 220, "#ff9a4a", .7) + ell(x, y + 146, 24, 16, "#b8342c") + circ(x, y + 126, 8, "#ffd04a")
    return b
def bench(x, y, w, col="#6a4a30"):
    return rect(x, y - 70, w, 20, col, 5) + rect(x + 20, y - 54, 18, 54, col) + rect(x + w - 38, y - 54, 18, 54, col)
def bed(x, y, blanket="#8a3c34"):
    return (rect(x, y - 260, 36, 260, "#4a2e1e", 8) + rect(x + 30, y - 110, 620, 34, "#6a4a30") + rect(x + 626, y - 190, 36, 190, "#4a2e1e", 8) +
            ell(x + 140, y - 140, 110, 40, "#ece6d8") + path(f"M{x+200} {y-160} C{x+330} {y-200} {x+500} {y-160} {x+630} {y-140} L{x+646} {y-80} L{x+180} {y-80} Z", blanket))
def lying_head(x, y, col="#4a2c1c"):
    return circ(x, y, 40, SKIN) + path(f"M{x-40} {y} C{x-46} {y-52} {x+24} {y-58} {x+40} {y-14} C{x+10} {y-30} {x-20} {y-20} {x-24} {y+14} Z", col) + circ(x + 2, y - 4, 4, INK) + circ(x + 24, y - 4, 4, INK) + path(f"M{x+6} {y+18} q9 4 18 0", "none", "#7a3028", 3)
def vat(x, y, dye="#2e4a8a", s=1.0):
    return g(path("M-110 -150 L110 -150 L88 0 L-88 0 Z", "#6a4a30") + rect(-106, -124, 212, 14, "#3a2a20") + rect(-94, -44, 188, 14, "#3a2a20") + ell(0, -150, 110, 24, "#8a6a44") + ell(0, -148, 94, 17, dye), x, y, s)
def bird(x, y, s=1.0, col="#c03c30"):
    return g(ell(0, 0, 20, 15, "#6a6a74") + ell(4, 3, 14, 11, col) + circ(14, -12, 10, "#201a20") + path("M22 -13 l12 3 l-12 4 Z", "#3a3030") + path("M-16 -4 L-40 -14 L-18 6 Z", "#2a2a32") + line(0, 14, 0, 24, "#3a2a20", 3), x, y, s)
def apples(x, y): return "".join(circ(x + i * 26, y - (i % 2) * 8, 13, "#b8382c") for i in range(4))
def cross(x, y, ang, s=1.0):
    return f'<g transform="translate({x} {y}) rotate({ang}) scale({s})">' + rect(-22, -320, 44, 460, "#8a6440", 4) + rect(-130, -230, 260, 42, "#8a6440", 4) + line(-8, -300, -8, 120, "#6a4a2c", 5) + "</g>"

# ------------------------------------------------------------------ I
def father_floor():
    b = room("#4a4650", "#403c48", 600) + window(660, 110, 280, 300, curtain="#3a3448")
    b += rect(330, 700, 900, 90, "#2a2430", 20)
    b += path("M420 690 C560 650 900 662 1050 690 L1060 750 L420 752 Z", "#eeeae0") + ell(1085, 720, 46, 24, SKIN2) + ell(1120, 734, 42, 20, SKIN2)
    b += ell(380, 692, 56, 46, "#c8a088") + path("M330 690 C318 640 380 624 432 660 C400 658 368 664 356 690 L344 722 Z", "#6a4424") + circ(372, 682, 11, "#b87a3a") + circ(402, 682, 11, "#b87a3a") + path("M366 714 q20 10 40 0", "none", "#5a3424", 9)
    b += path("M560 690 Q640 660 700 688 Q640 702 580 704 Z", "#c8a088")
    b += mother(190, 860, 1.55, 1, dress="#a8322e", loose=True, tilt=18, sit=True, arm=[(40, 50), (80, 80)])
    b += gran(1280, 870, 1.55, -1, tilt=10, sad=True, arm=[(30, 60), (70, 90)]) + alyosha(1440, 868, 1.6, -1, col="#c8c0b0", sad=True, arm=[(20, 40), (50, 40)])
    b += candle(1130, 640, 1.2) + rect(1090, 640, 80, 14, "#4a2e1e")
    return b
def steamer_rail():
    b = day(("#8ab0d0", "#f4dcae")) + clouds(5) + circ(1330, 170, 56, "#fff0c0") + glow(1330, 170, 340, "#ffe0a0", .6) + shore(410, "#a8782c", 7)
    b += house(340, 405, .35, "#e8e0d0", "#3f6a4a") + house(1150, 405, .3, "#d9cdb0", "#8a3c30") + river(432, 340, seed=11)
    b += rect(0, 770, W, 130, "#8a6a48") + "".join(line(x, 770, x - 40, 900, "#5a4028", 4) for x in range(60, 1700, 120))
    b += gran(720, 850, 1.7, 1, arm=[(40, 40), (108, 30)]) + alyosha(960, 850, 1.85, 1, arm=[(34, 40), (50, 30)])
    b += rect(0, 660, W, 20, "#eeeade", 6) + "".join(rect(x, 676, 16, 110, "#eeeade") for x in range(20, W, 100))
    return b
# ------------------------------------------------------------------ II
def brawl():
    b = room("#6a4c36", "#5c402e", 620) + icons(1400, 200) + window(120, 110, 240, 260, curtain="#6e2a34")
    b += table(820, 590, 520) + plate(680, 585) + samovar(830, 580, .9) + cup(960, 585)
    b += mikhail(470, 850, 1.75, 1, tilt=14, arm=[(56, 20), (122, 6)], arm2=[(40, 50), (100, 60)])
    b += yakov(760, 860, 1.7, -1, tilt=-18, arm=[(46, 0), (80, -46)], arm2=[(30, 50), (90, 30)])
    b += ded(1150, 850, 1.75, -1, arm=[(30, -10), (56, -76)], arm2=[(40, 40), (90, 30)])
    b += gran(1370, 860, 1.45, -1, sad=True, arm=[(36, 30), (86, 10)]) + alyosha(150, 870, 1.55, 1, sad=True)
    b += g(cup(0, 0), 620, 850, 1.3).replace("scale(1.300 1.300)", "scale(1.3) rotate(110)")
    return b
def tablecloth():
    b = room("#4a3c3a", "#40322f", 620, "#2a1c16") + lamp(1400, 420, .9) + rect(1330, 420, 150, 18, "#4a2e1e")
    b += vat(820, 830, "#24408a", 1.5)
    b += path("M700 600 C730 520 900 520 940 600 C990 660 1010 760 960 790 C920 720 900 680 880 620 C820 600 760 610 700 600 Z", "#f4f1e8") + path("M760 602 C800 590 870 596 884 620 C850 632 790 628 760 602 Z", "#3458a8")
    b += alyosha(530, 850, 2.3, 1, arm=[(40, 30), (82, 26)], arm2=[(30, 30), (70, 40)])
    b += child(1170, 850, 2.0, -1, col="#5a5a6a", hair="#1c141a", arm=[(30, 40), (70, 20)])
    b += "".join(ell(x, y, 26, 9, "#2e4a8a", op(.8)) for x, y in ((640, 862), (1000, 872), (940, 846), (700, 884)))
    return b
def sickbed():
    b = room("#4a3a4a", "#403242", 640) + window(1120, 110, 260, 300, rain=False, curtain="#4a2c4a") + icons(230, 190)
    b += bed(380, 820) + lying_head(520, 662)
    b += chair_(1180, 840) + ded(1170, 840, 1.85, -1, sit=True, arm=[(36, 40), (90, 20)], arm2=[(20, 60), (60, 80)])
    b += plate(900, 690, "#c89048", .7) + candle(1460, 640, 1.3) + table(1460, 645, 150, 170, "#6a5a5a")
    return b
def chair_(x, y, col="#6a4a30"):
    return rect(x - 40, y - 108, 90, 16, col, 4) + rect(x - 34, y - 96, 12, 96, col) + rect(x + 34, y - 96, 12, 96, col) + rect(x + 42, y - 240, 14, 140, col)
# ------------------------------------------------------------------ III
def tsyganok_dance():
    b = room("#7a5636", "#6c4a2e", 610) + lamp(1420, 430, 1.1) + rect(1350, 430, 150, 16, "#4a2e1e") + icons(180, 180)
    b += rug(800, 850, 420, "#5a2a2a") + chair_(1330, 840) + yakov(1320, 840, 1.6, -1, sit=True, arm=[(26, 56), (76, 70)], arm2=[(40, 40), (90, 34)])
    b += ell(1205, 635, 58, 66, "#b8783a") + ell(1205, 635, 16, 18, "#3a2014") + line(1205, 590, 1120, 440, "#6a3c20", 18)
    b += tsyganok(760, 840, 1.85, 1, arm=[(60, 0), (112, -46)], arm2=[(-60, 4), (-106, -30)], tilt=-8)
    b += gran(300, 860, 1.6, 1, sing=True) + alyosha(500, 868, 1.4, 1) + grigory(1500, 860, 1.25, -1, apron=False)
    return b
def the_cross():
    b = day(("#8a9098", "#c8c4bc")) + clouds(9, 10, "#6a707c", .7, 300) + town(560, 4, False, "#6a5c54") + rect(0, 556, W, 344, "#8a7a62") + fence(620, 110)
    b += cross(790, 560, 58, 1.15)
    b += tsyganok(700, 850, 1.65, 1, shirt="#dca42c", tilt=30, arm=[(36, 0), (66, -40)])
    b += mikhail(1150, 850, 1.5, -1, arm=[(30, 40), (70, 30)]) + yakov(420, 850, 1.5, 1, arm=[(34, 40), (70, 20)])
    b += tufts(4, 700, 890, 40, "#5a5a3a")
    return b
# ------------------------------------------------------------------ IV
def dyeworks_fire():
    b = night() + stars(4, 40, 300) + glow(800, 420, 850, "#ff7a22", .8)
    b += rect(520, 330, 560, 300, "#2a1810") + path("M490 334 L800 190 L1110 334 Z", "#1c100c") + "".join(rect(x, 400, 90, 110, "#ffb03a") for x in (580, 755, 930))
    for x, y, s in ((560, 330, 1.2), (690, 280, 1.7), (850, 260, 2.0), (1010, 320, 1.4), (625, 505, .7), (975, 505, .6), (805, 505, .8)): b += flames(x, y, s)
    b += "".join(circ(850 + i * 46, 170 - i * 14, 26 + i * 9, "#3a3040", op(.6)) for i in range(9))
    b += rect(0, 620, W, 280, "#c8c0cc") + ell(800, 660, 420, 60, "#ff9a4a", op(.5))
    b += gran(400, 860, 1.7, 1, arm=[(46, 20), (110, -10)], arm2=[(40, 50), (90, 60)])
    b += ded(1200, 850, 1.6, -1, arm=[(30, 30), (80, -20)]) + alyosha(130, 868, 1.6, 1) + grigory(1450, 860, 1.3, -1)
    return b
def sharap():
    b = night() + glow(1400, 500, 800, "#ff7a22", .85) + rect(1330, 300, 270, 340, "#2a1810") + flames(1420, 340, 1.8) + flames(1540, 420, 1.3)
    b += rect(0, 640, W, 260, "#b8b0c0") + fence(660, 130, "#3a2a20")
    b += f'<g transform="rotate(-24 660 760)">{horse(660, 780, 1.8, 1, "#3a2418")}</g>'
    b += gran(1090, 860, 1.75, -1, arm=[(40, 0), (96, -50)], arm2=[(30, 40), (80, 30)]) + ded(280, 850, 1.55, 1, tilt=-16, arm=[(36, 20), (96, -20)])
    b += line(930, 420, 850, 420, "#2a1a10", 5) + snow(3, 90)
    return b
def night_prayer():
    b = room("#2e2638", "#282032", 640, "#241814")
    b += window(130, 100, 240, 300, ("#141a30", "#2a3450"), False, curtain="#3a2a48", garden=False) + icons(1230, 250)
    b += gran_kneel(980, 850, 1.9, 1, loose=True, closed=True, tilt=-8)
    b += bed(90, 830, "#5a4a7a") + lying_head(230, 672)
    return b
# ------------------------------------------------------------------ V
def letters():
    b = room("#7a6248", "#6c563e", 620) + window(1180, 100, 260, 300, rain=False, curtain="#6e3a2a") + icons(220, 180)
    b += table(800, 640, 560, 180, "#d8c8a8") + lamp(560, 636, .8)
    b += path("M720 622 L800 606 L880 622 L880 644 L800 630 L720 644 Z", "#f4efe2") + "".join(line(736 + i * 14, 624 - (i % 2) * 4, 742 + i * 14, 632 - (i % 2) * 4, INK, 3) for i in range(4))
    b += ded(1150, 850, 1.85, -1, sit=True, seat="#6a4a30", arm=[(40, 40), (112, 24)])
    b += alyosha(450, 850, 2.1, 1, sit=True, seat="#5a3a24", arm=[(36, 36), (80, 24)])
    b += '<g font-family="Lora, Georgia, serif" font-size="96" font-weight="700" fill="#efe6d2" opacity=".85"><text x="560" y="250">Азъ</text><text x="800" y="200">Буки</text><text x="1020" y="270">Веди</text></g>'
    return b
def siege():
    b = night() + stars(8, 40, 250) + town(520, 9, True) + rect(0, 516, W, 384, "#4a4250") + fence(640, 190, "#4a3424")
    b += house(1220, 690, 1.7, "#7a6a5a", "#2e3a34", True) + rect(1150, 540, 90, 150, "#ffc873")
    b += mikhail(440, 850, 1.75, 1, tilt=12, arm=[(40, -30), (84, -84)], arm2=[(30, 40), (70, 30)]) + line(560, 420, 640, 250, "#6a4a30", 22)
    b += ded(1190, 700, 1.0, -1, arm=[(30, 30), (70, 10)]) + gran(1360, 860, 1.5, -1, sad=True, arm=[(40, 20), (100, 0)])
    b += "".join(ell(x, y, 22, 14, "#8a8078") for x, y in ((720, 840), (780, 866), (660, 872)))
    return b
# ------------------------------------------------------------------ VI
def broken_window():
    b = room("#3a2e3a", "#322834", 650, "#241610") + window(620, 90, 360, 400, ("#101428", "#242c48"), False, curtain="#5a2a34", garden=False)
    b += "".join(path(d, "none", "#e8eef6", 5) for d in ("M790 270 l-90 -60 M790 270 l60 -110 M790 270 l120 30 M790 270 l-40 130 M790 270 l-120 30",))
    b += "".join(path(f"M{x} {y} l34 8 l-18 30 Z", "#cfe0ee", e=op(.8)) for x, y in ((700, 660), (860, 700), (760, 760), (930, 650)))
    b += mikhail(800, 440, .8, 1, arm=[(30, -30), (60, -70)], sit=True) + rect(610, 450, 380, 46, "#2a1a14") + line(850, 270, 940, 120, "#7a5a3a", 16)
    b += ded(360, 850, 1.8, 1, shirt="#d8d0c0", vest="", arm=[(36, 20), (80, -10)], bare=True) + gran(1180, 870, 1.7, -1, loose=True, sad=True, arm=[(40, 10), (90, -40)])
    b += candle(230, 640, 1.4) + table(230, 645, 150, 170, "#6a5a5a") + alyosha(1450, 860, 1.5, -1, col="#d8d0c0", sad=True)
    return b
# ------------------------------------------------------------------ VII
def two_gods():
    b = room("#54384a", "#492f40", 640) + icons(1060, 240) + window(120, 110, 250, 300, ("#1a2038", "#4a4868"), False, curtain="#5a3048", garden=False) + stars(2, 14, 300).replace('cx="', 'data-x="')
    b += circ(300, 180, 28, "#f1e6cc") + gran_kneel(760, 850, 2.0, 1, tilt=-12) + alyosha(380, 860, 1.6, 1, sit=True, col="#d8d0c0")
    b += bench(290, 862, 190)
    return b
def grigory_street():
    b = day(("#a8b4c4", "#e0d8c8")) + clouds(6) + town(600, 12, False, "#8a7060") + rect(0, 596, W, 304, "#9a8a74") + "".join(ell(x, y, 40, 9, "#7a6a58") for x in range(60, 1600, 150) for y in (700, 800))
    b += grigory(1080, 850, 1.75, -1, apron=False, arm=[(40, 50), (90, 50)], arm2=[(30, 60), (60, 90)]) + line(940, 640, 900, 870, "#6a4a30", 12)
    b += gran(760, 855, 1.55, 1, sad=True, arm=[(36, 50), (100, 30)]) + ell(930, 600, 34, 18, "#c89048")
    b += alyosha(300, 862, 1.7, 1, sad=True)
    return b
# ------------------------------------------------------------------ VIII
def good_business():
    b = room("#4c4a38", "#424030", 620) + window(120, 100, 250, 300, rain=False, curtain="#4a5a3a")
    b += rect(1040, 150, 420, 18, "#5a3a24") + rect(1040, 310, 420, 18, "#5a3a24")
    for i, c in enumerate(("#3a7a5a", "#a84a3a", "#4a6a9a", "#c89a3a", "#6a4a8a", "#3a8a8a")):
        x, y = 1080 + i * 68, 150 if i % 2 else 310
        b += path(f"M{x-22} {y} L{x-22} {y-48} L{x-8} {y-66} L{x-8} {y-92} L{x+8} {y-92} L{x+8} {y-66} L{x+22} {y-48} L{x+22} {y} Z", c, e=op(.9))
    b += table(780, 620, 560, 200, "#6a5040") + rect(660, 560, 90, 56, "#5a5a62", 6) + flames(705, 560, .35) + ell(705, 540, 60, 16, "#8a8a94") + ell(705, 536, 46, 10, "#d8dce4")
    b += samovar(940, 610, .6) + rect(840, 580, 60, 34, "#a86a3a") + glow(705, 530, 180, "#ffb050", .6)
    b += good(1150, 850, 1.75, -1, tilt=14, arm=[(40, 30), (130, 20)], arm2=[(30, 50), (80, 70)]) + alyosha(350, 850, 2.0, 1, arm=[(30, 40), (60, 20)])
    return b
def ivan_tale():
    b = night() + stars(12, 80, 420) + circ(1330, 160, 60, "#f1e6cc") + glow(1330, 160, 260, "#f1e6cc", .4) + hill(560, "#1c2a30", 5) + hill(660, "#26363a", 8)
    b += "".join(tree(x, 660, 300 + (x % 3) * 30, "#14100e", ("#16241e", "#1c2c24", "#101a16"), x) for x in (90, 230, 1480))
    b += man(620, 800, 1.5, 1, coat="#d8d0c0", trousers="#8a8478", hair="#e8e4da", style="long", beard=("#e8e4da", 90), moust="#e8e4da", tilt=8, arm=[(30, 40), (50, 20)], arm2=[(30, 50), (40, 30)])
    b += man(1010, 800, 1.7, -1, coat="#8a2a28", trousers="#2a2430", hair="#2a1a14", style="long", beard=("#2a1a14", 40), moust="#2a1a14", arm=[(30, 20), (70, -40)], arm2=[(40, 50), (90, 50)])
    b += line(900, 460, 830, 250, "#d8dce4", 14) + line(868, 390, 920, 372, GOLD, 12)
    b += path("M0 790 Q800 750 1600 800 L1600 900 L0 900 Z", "#1a2420")
    return b
def farewell():
    b = day(("#8a9ab0", "#d8d4cc")) + clouds(14, 8, "#a8acb8", .8) + town(560, 15, False, "#6a5c54") + rect(0, 556, W, 344, "#8a7a62") + fence(600, 80, "#5a4030")
    b += rect(960, 640, 360, 70, "#6a4a30") + circ(1020, 730, 52, "none", 'stroke="#2a1a10" stroke-width="14"') + circ(1260, 730, 52, "none", 'stroke="#2a1a10" stroke-width="14"')
    b += horse(1460, 790, .95, 1, "#6a4a34") + line(1320, 660, 1400, 620, "#3a2a20", 9) + rect(1000, 570, 110, 70, "#5a3a28", 6) + rect(1120, 590, 130, 50, "#7a6a50", 6)
    b += good(1150, 650, 1.15, -1, sit=True, arm=[(30, -10), (70, -40)])
    b += alyosha(380, 862, 2.0, 1, sad=True, arm=[(30, 0), (56, -40)])
    return b
# ------------------------------------------------------------------ IX
def peter_coachman():
    b = room("#5a4430", "#4e3a28", 640, "#2e2016")
    b += window(1220, 130, 220, 230, rain=False, curtain=None) + bench(220, 850, 820) + samovar(1120, 640, .8) + table(1150, 645, 200, 170, "#8a6a50")
    b += petr(760, 850, 2.0, -1, sit=True, arm=[(40, 50), (90, 40)]) + alyosha(390, 850, 2.1, 1, sit=True, arm=[(30, 56), (56, 80)])
    b += "".join(path(f"M{x} 180 q60 70 0 150 q-60 -80 0 -150", "none", "#8a6a40", 12) for x in (180, 330)) + circ(520, 240, 80, "none", 'stroke="#3a2414" stroke-width="18"')
    return b
def the_well():
    b = day() + clouds(16) + rect(0, 560, W, 340, "#7e9a58") + fence(580, 170) + tree(1430, 800, 620, seed=8)
    b += rect(640, 640, 320, 190, "#8a6a44", 8) + "".join(line(640, y, 960, y, "#5a4028", 6) for y in (690, 740, 790)) + ell(800, 640, 160, 36, "#5a4028") + ell(800, 642, 128, 24, "#14100e")
    b += rect(650, 360, 22, 290, "#5a4028") + rect(928, 360, 22, 290, "#5a4028") + path("M620 368 L800 270 L980 368 Z", "#4a3020") + rect(668, 420, 264, 24, "#6a4a30") + line(800, 432, 800, 640, "#c8b080", 7)
    b += alyosha(530, 850, 1.9, 1, arm=[(40, 20), (90, -10)], arm2=[(40, 30), (96, 20)]) + child(1070, 850, 1.85, -1, col="#4a6a9a", hair="#d8c060", arm=[(36, 20), (76, -10)]) + child(1230, 860, 1.65, -1, col="#6a6a74", hair="#8a5a30")
    b += tufts(6, 700, 890, 60, "#4a6432")
    return b
def colonel():
    b = day(("#a8c4d8", "#e8dcc0")) + house(1180, 640, 2.2, "#d9cdb0", "#3f5a4a") + rect(0, 636, W, 264, "#8a8a60") + fence(660, 90, "#7a5a3c")
    b += man(1010, 850, 1.85, -1, coat="#3a4a3a", trousers="#2a2a34", hair="#e8e4da", moust="#e8e4da", beard=("#e8e4da", 36), arm=[(40, 10), (104, -10)], wide=1.05) + rect(988, 396, 70, 22, "#2a3a30", 8)
    b += alyosha(600, 862, 2.0, 1, sad=True, arm=[(10, 56), (6, 104)])
    b += bird(230, 640, 1.4, "#e8a03a") + tree(160, 820, 460, seed=3)
    return b
# ------------------------------------------------------------------ X
def bullfinches():
    b = day(("#8ca8c8", "#e8e4e4")) + town(470, 18, False, "#8a7a78", True) + fence(560, 130, "#5a4434") + rect(0, 556, W, 344, "#e8ecf2")
    for x, h in ((250, 520), (1330, 470)):
        b += line(x, 820, x, 820 - h * .7, "#3a2a20", 24) + "".join(line(x, 820 - h * k, x + d, 820 - h * k - 90, "#3a2a20", 10) for k, d in ((.45, -150), (.5, 140), (.62, -100), (.66, 110)))
    b += "".join(bird(x, y, s) for x, y, s in ((110, 440, 1.5), (390, 405, 1.3), (1240, 450, 1.4), (1470, 455, 1.2), (860, 760, 1.6)))
    b += rect(940, 730, 120, 70, "none", 0, 'stroke="#6a4a30" stroke-width="8"') + "".join(line(955 + i * 22, 730, 955 + i * 22, 800, "#6a4a30", 4) for i in range(5)) + line(940, 800, 640, 700, "#8a7a60", 4)
    b += alyosha(540, 850, 2.1, 1, col="#6a4a34", sit=False, arm=[(36, 40), (50, 74)]) + snow(5, 180)
    return b
def mother_returns():
    b = room("#6a4a48", "#5c3e3e", 630) + window(1200, 100, 260, 300, ("#a8b4c8", "#e8e8ec"), False, curtain="#6e2a34", garden=False) + icons(230, 180)
    b += snow(7, 40).replace('cx="', 'data-x="') + rect(560, 150, 260, 480, "#2a1a14") + rect(580, 170, 220, 460, "#c8d0dc")
    b += mother(720, 850, 1.75, -1, dress="#a8322e", arm=[(36, 40), (84, 60)]) + alyosha(470, 855, 1.8, 1, arm=[(34, 20), (70, -10)])
    b += gran(1060, 860, 1.6, -1, arm=[(30, 60), (60, 80)]) + ded(1360, 850, 1.6, -1)
    return b
def guests():
    b = room("#6a4030", "#5c3628", 600) + icons(1420, 190) + lamp(800, 560, .9)
    b += grigory(150, 800, 1.2, 1, apron=False, sit=True) + granny_green(430, 780, 1.55, 1, sit=True) + man(1010, 770, 1.3, -1, coat="#3a4a5a", hair="#8a8680", style="bald", beard=("#a8a49c", 50), sit=True)
    b += mother(1250, 790, 1.35, -1, dress="#4a5a8a", sit=True) + yakov(1470, 830, 1.45, -1, sit=True, arm=[(26, 56), (76, 70)]) + ell(1370, 650, 50, 58, "#b8783a") + ell(1370, 650, 14, 16, "#3a2014") + line(1370, 610, 1300, 490, "#6a3c20", 15)
    b += table(720, 640, 900, 220) + samovar(600, 630, .9) + plate(430, 636) + plate(1000, 636, "#8a3a30") + cup(880, 636) + cup(340, 636) + cup(720, 660)
    return b
# ------------------------------------------------------------------ XI
def grandmother_tells():
    b = room("#3c3450", "#342c46", 640, "#241814") + window(1180, 110, 260, 310, ("#141a30", "#2a3450"), False, curtain="#4a2a48", garden=False) + stars(19, 10, 300).replace('cx="', 'data-x="') + circ(1370, 190, 26, "#f1e6cc")
    b += bed(90, 840, "#5a4a7a") + lying_head(230, 682)
    b += chair_(900, 850) + gran(890, 850, 1.9, -1, sit=True, arm=[(30, 56), (90, 30)], arm2=[(20, 66), (60, 90)])
    b += candle(1330, 640, 1.6) + table(1330, 645, 190, 170, "#6a5a5a")
    b += g(maxim(0, 0, 1, 1, barefoot=False), 560, 420, .72, 1, op(.3)) + g(mother(0, 0, 1, 1, dress="#c8a0a0"), 700, 420, .72, -1, op(.3))
    return b
def ice_hole():
    b = night() + stars(21, 70, 360) + circ(280, 160, 52, "#f1e6cc") + glow(280, 160, 300, "#c8d4f0", .4) + town(420, 22, True, "#242438", True) + rect(0, 416, W, 484, "#aab8d0")
    b += ell(800, 690, 310, 96, "#e8eef6") + ell(800, 694, 250, 72, "#101828")
    b += g(circ(0, -40, 40, SKIN) + path("M-40 -44 C-44 -100 44 -100 42 -46 C14 -66 -14 -66 -40 -44 Z", "#6a4424") + circ(-12, -40, 4.5, INK) + circ(14, -40, 4.5, INK) + path("M-18 -18 q18 -8 36 0", "none", "#6a4424", 7) + ell(0, -12, 12, 9, "#3a1a18"), 800, 710, 1.2)
    b += path("M746 692 Q690 680 640 668 M854 692 Q910 680 962 668", "none", "#eeeae0", 30) + circ(636, 668, 17, SKIN) + circ(966, 668, 17, SKIN)
    b += mikhail(330, 790, 1.55, 1, tilt=12, arm=[(40, 40), (90, 50)]) + yakov(1290, 800, 1.55, -1, arm=[(30, 30), (70, 10)]) + snow(9, 120)
    return b
def wedding():
    b = day(("#9ac0dc", "#f4e4c0")) + clouds(24) + house(1240, 640, 1.9, "#e8e0d0", "#8a3c30") + rect(0, 636, W, 264, "#e4e8ee")
    b += rect(380, 250, 300, 390, "#e8e0d0") + path("M360 254 L530 120 L700 254 Z", "#3f6a8a") + ell(530, 122, 44, 56, GOLD) + line(530, 40, 530, 80, GOLD, 9) + line(510, 56, 550, 56, GOLD, 8) + path("M470 640 L470 500 Q530 430 590 500 L590 640 Z", "#5a3a24")
    b += maxim(820, 860, 1.7, 1, barefoot=False, coat="#2e3448", arm=[(30, 56), (66, 90)]) + mother(1010, 860, 1.6, -1, dress="#f4f0ea", arm=[(30, 50), (60, 80)])
    b += gran(1380, 870, 1.35, -1) + snow(11, 90)
    return b
# ------------------------------------------------------------------ XII
def bishop():
    b = room("#8a9078", "#7c826c", 610, "#4a3424") + window(100, 90, 250, 300, rain=False, curtain=None) + rect(660, 90, 420, 240, "#24342c", 6) + rect(660, 330, 420, 14, "#6a4a30")
    b += man(1180, 830, 1.65, -1, coat="#1a1620", trousers="#1a1620", shirt="#1a1620", hair="#c8c4bc", style="long", beard=("#d8d4cc", 84), moust="#d8d4cc", tilt=10, arm=[(36, 40), (104, 20)])
    b += path("M1130 420 L1138 340 Q1184 316 1230 340 L1238 420 Z", "#1a1620") + line(1184, 324, 1184, 288, GOLD, 8) + line(1170, 300, 1198, 300, GOLD, 7) + circ(1172, 556, 12, GOLD)
    b += alyosha(830, 850, 2.1, 1, arm=[(36, 30), (70, 20)])
    b += "".join(child(x, 800, 1.35, 1, col=c, hair=h) for x, c, h in ((150, "#4a6a54", "#c89a50"), (330, "#5a5a6a", "#2a1a14"), (510, "#6a4a7a", "#8a5a30")))
    b += rect(70, 720, 540, 22, "#5a3a24") + rect(90, 740, 18, 110, "#4a2e1e") + rect(560, 740, 18, 110, "#4a2e1e")
    return b
def pit_garden():
    b = day(("#8ab4d8", "#f0e8c8")) + clouds(26) + fence(430, 150) + rect(0, 426, W, 474, "#6e8a48") + tree(150, 700, 520, seed=11) + tree(1470, 660, 460, seed=13)
    b += path("M330 620 Q800 520 1270 620 L1190 860 Q800 910 410 860 Z", "#5a3a24") + path("M400 640 Q800 570 1200 640 L1150 740 Q800 710 450 740 Z", "#3a2418")
    r = R(5)
    b += "".join(rect(r.uniform(430, 1140), r.uniform(722, 750), 26, 18, r.choice(["#3a8ac8", "#c83a4a", "#e8c040", "#4aa86a", "#f4f0e8"]), 4) for _ in range(46))
    b += rect(420, 756, 760, 40, "#a85a3c", 6) + "".join(line(x, 756, x, 796, "#6a3424", 4) for x in range(480, 1180, 72))
    b += alyosha(770, 840, 2.1, 1, sit=True, arm=[(30, 40), (70, 20)]) + bird(1010, 560, 1.7, "#e8c040") + bird(520, 590, 1.3)
    b += tufts(9, 780, 895, 50, "#4a6432")
    return b
# ------------------------------------------------------------------ XIII
def rag_pickers():
    b = day(("#a0b8cc", "#ecdcc0")) + clouds(28) + town(520, 25, False, "#7a6458") + fence(590, 110, "#5a4030") + rect(0, 586, W, 314, "#9a8668")
    r = R(31)
    b += "".join(path(f"M{x:.0f} {y:.0f} l{r.uniform(14,40):.0f} {r.uniform(-12,4):.0f} l{r.uniform(-4,16):.0f} 18 Z", r.choice(["#6a6a72", "#d8d0c0", "#8a4a3a", "#4a3a30"])) for x, y in ((r.uniform(0, W), r.uniform(690, 890)) for _ in range(60)))
    for x, s, f, col, hair in ((330, 2.0, 1, "#b0482e", "#4a2c1c"), (640, 1.75, 1, "#4a6a54", "#c89a50"), (980, 1.85, -1, "#5a5a6a", "#1c141a"), (1270, 1.65, -1, "#8a7a4a", "#8a5a30")):
        b += alyosha(x, 850, s, f, col=col, hair=hair, arm=[(36, 40), (56, 70)]) + path(f"M{x-f*70} 690 Q{x-f*140} 800 {x-f*90} 850 L{x-f*10} 850 Q{x+f*20} 780 {x-f*30} 694 Z", "#c8a878") + line(x - f * 60, 690, x - f * 30, 694, "#6a4a30", 8)
    return b
def last_farewell():
    b = room("#3a3442", "#322c3a", 640, "#241a16") + window(1160, 90, 280, 330, ("#c8a078", "#f0d8a8"), False, curtain="#4a2c3a", garden=False) + icons(230, 200)
    b += bed(380, 830, "#6a5a7a") + lying_head(520, 672, "#d8aa54")
    b += alyosha(1180, 852, 2.1, -1, sad=True, arm=[(30, 40), (70, 30)]) + candle(230, 640, 1.4) + table(230, 645, 160, 170, "#5a4a5a")
    return b
def into_the_world():
    b = day(("#6a86b4", "#f8c88c")) + clouds(30, 9, "#f8e0c8", .7) + circ(1130, 470, 90, "#ffe4a0") + glow(1130, 470, 520, "#ffd890", .7)
    b += hill(520, "#6a6a54", 4) + hill(620, "#56603e", 7) + path("M300 900 C700 760 900 660 1120 540 L1160 544 C1100 680 960 780 900 900 Z", "#c8a878")
    b += house(200, 640, .8, "#8a7a68", "#3a3030") + tree(1450, 800, 480, seed=17)
    b += alyosha(690, 850, 2.2, 1, col="#5a4434", arm=[(10, 20), (-30, -10)]) + ell(612, 588, 66, 52, "#c8a878") + line(640, 544, 690, 600, "#6a4a30", 8)
    return b

# name: (function, chapter, opens the chapter, Russian paragraph index the picture follows, alt, caption EN, caption RU)
ART = {
 "father_on_the_floor": (father_floor, "I", True, 0, "A dead man lies on the floor of a dim room; a woman in red kneels at his head, a stout grandmother and a small boy stand by.", "In the narrow, darkened room", "В полутемной тесной комнате"),
 "on_the_volga": (steamer_rail, "I", False, 90, "A grandmother in black and a small boy stand at a steamer's rail looking at golden banks of the Volga.", "Up the Volga with grandmother", "По Волге с бабушкой"),
 "uncles_fight": (brawl, "II", True, 9, "Two uncles grapple beside the supper table while the small red-bearded grandfather raises his arm.", "The uncles fall on each other", "Дядья сцепились"),
 "blue_tablecloth": (tablecloth, "II", False, 102, "A boy lowers a white tablecloth into a vat of blue dye while his cousin watches.", "The holiday tablecloth goes into the dye", "Праздничная скатерть в чане"),
 "sickbed": (sickbed, "II", False, 165, "The grandfather sits by the bed of the sick boy and tells him his story.", "Grandfather remembers the Volga", "Дед вспоминает Волгу"),
 "tsiganok_dances": (tsyganok_dance, "III", True, 0, "A broad young man in a yellow shirt dances in the kitchen while an uncle plays the guitar and grandmother sings.", "Tsiganok dances", "Пляшет Цыганок"),
 "the_cross": (the_cross, "III", False, 197, "A young man bends under a huge wooden cross in a yard, two uncles holding its ends.", "The oaken cross", "Дубовый крест"),
 "fire": (dyeworks_fire, "IV", True, 0, "The dye-works burns in the winter night; grandmother, grandfather and the boy stand in the yard.", "Fire in the dye-works", "Пожар в красильне"),
 "sharap": (sharap, "IV", False, 90, "A horse rears in the firelight as grandmother comes forward to calm it.", "Grandmother and Sharap", "Бабушка и Шарап"),
 "night_prayer": (night_prayer, "IV", False, 9, "Grandmother kneels in prayer before the lit icons while the boy watches from his bed.", "Grandmother's evening prayer", "Бабушкина молитва"),
 "first_letters": (letters, "V", True, 0, "Grandfather shows the boy the Slavonic letters in a book by lamplight.", "Az, buki, viedi", "Аз, буки, веди"),
 "uncle_at_the_gate": (siege, "V", False, 100, "A drunken uncle swings a stake before the house at night; the old people stand at the lit door.", "Uncle Michael storms the house", "Дядя Михаил ломится в дом"),
 "broken_window": (broken_window, "VI", True, 0, "A man climbs at a shattered window in the dark while grandfather and grandmother face him.", "A night of broken glass", "Ночь и разбитое окно"),
 "two_gods": (two_gods, "VII", True, 0, "Grandmother kneels before the icons in the moonlit room, the boy sitting near.", "Grandmother's God", "Бабушкин бог"),
 "blind_gregory": (grigory_street, "VII", False, 132, "Grandmother puts bread into the hand of a tall blind old man in the street; the boy looks on.", "Blind Gregory begs in the street", "Слепой Григорий просит милостыню"),
 "good_business": (good_business, "VIII", True, 17, "A thin long-haired lodger in spectacles works over bottles and molten metal while the boy watches.", "In the room of “Good-business”", "В комнате у Хорошего Дела"),
 "warrior_and_hermit": (ivan_tale, "VIII", False, 104, "In a dark forest a warrior raises his sword over a white-bearded hermit.", "Grandmother's tale of the warrior and the hermit", "Бабушкина сказка о Мироне-отшельнике"),
 "departure": (farewell, "VIII", False, 298, "The lodger drives away on a loaded cart while the boy waves from the yard.", "The lodger goes away", "Постоялец уезжает"),
 "uncle_peter": (peter_coachman, "IX", True, 2, "The wizened old coachman sits on a bench talking with the boy.", "Uncle Peter the coachman", "Извозчик дядя Петр"),
 "at_the_well": (the_well, "IX", False, 94, "Three boys crowd round a wooden well in a garden, one hauling on the rope.", "The little one has fallen into the well", "Малыш упал в колодец"),
 "the_colonel": (colonel, "IX", False, 153, "A white-moustached old colonel sternly points the boy out of his yard.", "The colonel forbids the yard", "Полковник гонит со двора"),
 "bullfinches": (bullfinches, "X", True, 0, "A boy sets traps for red-breasted bullfinches in a snowy garden.", "Catching bullfinches", "Ловля снегирей"),
 "mother_comes_home": (mother_returns, "X", False, 53, "A tall woman in red comes in from the winter and the boy runs to meet her.", "Mother has come back", "Мать вернулась"),
 "guests": (guests, "X", False, 263, "Guests sit round a table with a samovar while an uncle tunes his guitar.", "A Sunday evening with guests", "Воскресные гости"),
 "grandmothers_story": (grandmother_tells, "XI", True, 1, "Grandmother sits by the bed telling a story; faint figures of the boy's father and mother appear behind her.", "How father and mother met", "Бабушка рассказывает об отце"),
 "the_wedding": (wedding, "XI", False, 149, "A young man and a young woman in white come out of a village church into the snow.", "A wedding without leave", "Свадьба самокруткой"),
 "ice_hole": (ice_hole, "XI", False, 164, "On a frozen pond at night a man clings to the edge of an ice hole while two others stand over him.", "Maxim in the ice hole", "Максим в проруби"),
 "bishop_at_school": (bishop, "XII", True, 0, "An old bishop in black questions the boy before his classmates.", "Bishop Chrysanthus visits the school", "Епископ Хрисанф в школе"),
 "pit_garden": (pit_garden, "XII", False, 51, "The boy sits in a sunken garden seat of brick set with bits of coloured glass.", "My own place in the garden", "Свое место в саду"),
 "rag_pickers": (rag_pickers, "XIII", True, 20, "Four boys with sacks gather rags and bones along a street.", "Gathering rags and bones", "Тряпичники"),
 "mothers_death": (last_farewell, "XIII", False, 193, "A boy stands beside the bed where his fair-haired mother lies, as evening light fills the window.", "By mother's bed", "У постели матери"),
 "into_the_world": (into_the_world, "XIII", False, 209, "A boy with a bundle sets out along a road toward the rising sun.", "Out into the world", "В люди"),
}

# ------------------------------------------------------------------ covers
def cover(lang="en"):
    S = 3000
    b = vgrad(0, 0, S, S, "#14203c", "#3c3660", "#a85a58", "#e8a868")
    r = R(8)
    b += "".join(circ(r.uniform(0, S), r.uniform(0, 1000), r.uniform(2, 5), "#f4e8d8", op(f"{r.uniform(.3, .8):.2f}")) for _ in range(70))
    b += circ(2300, 1650, 150, "#ffe6b0") + glow(2300, 1650, 750, "#ffd890", .5)
    b += path("M0 1900 C600 1760 1100 1880 1600 1830 C2200 1780 2600 1860 3000 1780 L3000 2100 L0 2100 Z", "#3a3050")
    b += vgrad(0, 1960, S, 500, "#c88870", "#4a4068")
    for _ in range(90):
        y = r.uniform(1990, 2420); k = (y - 1950) / 500
        b += rect(r.uniform(0, S), y, r.uniform(60, 220) * (.4 + k), 5 + 6 * k, "#ffd8a0", 4, op(f"{r.uniform(.12, .4):.2f}"))
    b += path("M0 2420 C500 2340 1100 2440 1700 2400 C2300 2360 2700 2430 3000 2390 L3000 3000 L0 3000 Z", "#241a26")
    b += gran(1280, 2830, 4.0, 1, arm=[(40, 66), (96, 66)]) + alyosha(2010, 2840, 4.4, -1, arm=[(30, 40), (66, 30)])
    if lang == "ru": a, t, sub, fs = "МАКСИМ ГОРЬКИЙ", "Детство", "ПОВЕСТЬ · 1913", 440
    else: a, t, sub, fs = "MAXIM GORKY", "My Childhood", "A MEMOIR · 1913", 370
    txt = f'<g font-family="Lora, Georgia, serif" text-anchor="middle"><text x="1500" y="270" font-size="110" letter-spacing="26" fill="#e8c070">{a}</text>'
    txt += f'<text x="1500" y="720" font-size="{fs}" font-weight="700" fill="{CREAM}">{t}</text><rect x="1270" y="830" width="460" height="7" fill="{GOLD}"/>'
    txt += f'<text x="1500" y="970" font-size="74" letter-spacing="14" fill="{CREAM}" opacity=".92">{sub}</text>'
    return svg(b + txt + "</g>", S, S, False)

if __name__ == "__main__":
    os.makedirs("art", exist_ok=True)
    want = sys.argv[1:]
    for n, v in ART.items():
        if want and n not in want: continue
        artlib._ids[0] = 0; open(f"art/{n}.svg", "w").write(svg(v[0]()))
    if not want or "covers" in want:
        artlib._ids[0] = 0; open("art/cover.svg", "w").write(cover("en")); artlib._ids[0] = 0; open("art/cover_ru.svg", "w").write(cover("ru"))
    print(len(ART), "pictures + covers")

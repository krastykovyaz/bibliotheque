#!/usr/bin/env python3
"""Resurrection, illustrations r02: chapters 1.XVIII - 1.XXXII (departure, jurors' room, exhibits, spring street, Korchagin dinner, study at night, women's cell)."""
import os, json, sys, math
sys.dont_write_bytecode = True
import artlib
from artlib import *

# ------------------------------------------------------------ cast
def nekh_young(x, y, s=1.0, flip=1, **k):
    k.setdefault("coat", "#3a4a3c")
    return man(x, y, s, flip, hair="#4a3020", style="short", moust="#6a4a30", tall=1.03, **k)

def nekh(x, y, s=1.0, flip=1, **k):
    k.setdefault("coat", "#26242e")
    return man(x, y, s, flip, hair="#3a2618", style="short", beard=("#3a2618", 46), moust="#3a2618", tall=1.04, **k)

def maslova(x, y, s=1.0, flip=1, **k):
    k.setdefault("dress", "#8c8c88")
    return woman(x, y, s, flip, hair="#ece8de", style="scarf", **k)

def prisoner_f(x, y, s=1.0, flip=1, **k):
    k.setdefault("dress", "#7e7e7a")
    return woman(x, y, s, flip, hair=k.pop("hair", "#e6e0d2"), style="scarf", **k)

def sky(top, mid, bot, h=620): return vgrad(0, 0, W, h, top, mid, bot)

def shadow(x, y, rx=60): return ell(x, y + 4, rx, rx * .16, "#000", op(.28))

def smoke(seed, x0, x1, y0, y1, n=14, col="#d8d4cc", o=.16):
    r = R(seed); b = ""
    for _ in range(n):
        b += ell(r.uniform(x0, x1), r.uniform(y0, y1), r.uniform(60, 170), r.uniform(18, 40), col, op(f"{r.uniform(o*.5, o):.2f}"))
    return b

def chair(x, y, s=1.0, col="#4a2e1c", flip=1):
    return g(rect(-40, -90, 80, 14, col, 5) + rect(-38, -76, 10, 76, col) + rect(28, -76, 10, 76, col) + rect(-42, -200, 12, 118, col, 5), x, y, s, flip)

def floorboards(y0, col1="#4a3020", col2="#2a1a14"):
    b = vgrad(0, y0, W, H - y0, col1, col2)
    for i in range(1, 9):
        yy = y0 + (H - y0) * (i / 9) ** 1.4
        b += line(0, yy, W, yy, "#000", 2, op(.22))
    return b


# ------------------------------------------------------------ 1. 1.XVIII p8: the passage at the aunts' house, the envelope
def departure_hall():
    b = wall("#8a7458", "#7a6448", "#3a2618", 660, 4)
    b += floorboards(660, "#4a3020", "#22140e")
    # tall pale door at left (outside), a door ajar at right with the lit maids' room beyond
    b += rect(60, 170, 220, 490, "#5a4028", 4) + rect(76, 186, 188, 220, "#4e3622") + rect(76, 424, 188, 218, "#4e3622") + circ(250, 420, 9, GOLD)
    b += rect(1180, 190, 250, 470, "#3a2618", 4) + path("M1200 210 L1410 210 L1410 650 L1200 650 Z", "#e8b866") + glow(1300, 440, 330, "#ffc873", .5)
    b += path("M1200 210 L1250 230 L1250 640 L1200 650 Z", "#5a4028")
    b += rect(1260, 250, 130, 380, "#c88a4a", 0, op(.55)) + rect(1272, 330, 100, 90, "#a8603a", 6, op(.6))
    # hanging coats and a shelf with a candle
    b += rect(380, 260, 520, 14, "#2a1a14") + "".join(circ(420 + i * 100, 276, 6, GOLD) for i in range(5))
    b += path("M460 280 L520 280 L540 520 L440 520 Z", "#4a4a58") + path("M600 280 L670 280 L690 560 L580 560 Z", "#6a4a3a") + path("M760 280 L830 280 L840 500 L750 500 Z", "#3a4a3a")
    b += rect(470, 450, 100, 14, "#2a1a14", 4) + candle(520, 450, 1.0)
    # a bench by the wall with a girl's kerchief
    b += rect(840, 560, 240, 18, "#3a2618", 6) + rect(852, 578, 14, 82, "#3a2618") + rect(1050, 578, 14, 82, "#3a2618") + path("M900 556 q40 -26 90 0 q-40 12 -90 0 Z", "#d8d4c8")
    # the envelope on the floor, a corner of the note showing
    b += ell(1090, 704, 62, 12, "#000", op(.28)) + path("M1050 690 L1136 684 L1140 714 L1056 722 Z", "#efe9dc") + path("M1050 690 L1096 704 L1136 684", "none", "#b8b0a0", 3) + path("M1130 690 L1160 676 L1166 686 L1138 700 Z", "#8aa070")
    # young Nekhludov hurrying away to the door on the left, head down, one hand to his face
    b += shadow(400, 742, 70) + nekh_young(400, 742, 1.1, -1, arm=[(26, 56), (14, 28)], arm2=[(-8, 60), (-4, 110)])
    b += glow(520, 380, 300, "#ffc873", .35)
    return b


# ------------------------------------------------------------ 2. 1.XIX p1: the jurors' room, smoke, the window
def jurors_room():
    b = wall("#b5a98c", "#a89c7e", "#4a3020", 620, 6)
    b += floorboards(620, "#5a4028", "#2a1a12")
    b += window(120, 120, 380, 360, ("#aebccc", "#e6e2d0"), rain=False, curtain=None, garden=False)
    # spring roofs and a bare birch with first green seen through the window
    b += rect(120, 380, 380, 100, "#8a6a58") + path("M120 380 L220 330 L330 380 Z", "#6a4a3a") + path("M340 380 L420 322 L500 380 Z", "#7a5a48")
    b += path("M440 480 C440 380 446 300 430 210", "none", "#5a4a40", 5) + "".join(circ(430 + dx, 240 + dy, 7, "#8ab05a") for dx, dy in ((-14, 10), (10, 30), (-6, 60), (16, 80), (-18, 100)))
    # a small portrait frame and a clock on the wall
    b += rect(760, 140, 120, 160, "#2a1a14", 4) + rect(772, 152, 96, 136, "#6a5a48") + circ(820, 210, 28, "#c8b090") + path("M780 288 Q820 232 860 288 Z", "#3a3a4a")
    b += circ(1200, 190, 52, "#e9e2d0") + circ(1200, 190, 52, "none", 'stroke="#2a1a14" stroke-width="10"') + line(1200, 190, 1200, 156, INK, 4) + line(1200, 190, 1224, 200, INK, 4)
    # a long table with a green cloth and an inkpot and papers, jurors around it
    b += rect(650, 560, 760, 38, "#2e4a38", 6) + rect(670, 598, 20, 160, "#2a1a14") + rect(1370, 598, 20, 160, "#2a1a14")
    b += rect(700, 548, 90, 12, "#efe9dc") + rect(900, 546, 110, 14, "#e6dfcf") + rect(1180, 548, 80, 12, "#efe9dc")
    seats = [(740, "#4a3a5a", "#3a2a20", None, False), (960, "#5a3a2a", "#2a2a2a", ("#2a1c14", 56), False), (1180, "#3a4a3a", "#8a8a88", None, True)]
    for sx, coat, hair, beard, wideb in seats:
        b += shadow(sx, 760, 70) + man(sx, 760, 1.0, -1, coat=coat, hair=hair, style="short", beard=beard, sit=True, seat="#4a2e1c", wide=1.35 if wideb else 1.0, arm=[(30, 60), (60, 70)])
    b += man(1340, 760, 1.0, -1, coat="#6a4a3a", hair="#3a2a1c", style="short", beard=("#3a2a1c", 70), sit=True, seat="#4a2e1c", wide=1.5, arm=[(30, 60), (46, 40)])
    # Nekhludov by the window, sitting on a chair, cigarette, looking out; back to the table
    b += shadow(380, 780, 70) + chair(380, 780, 1.0, "#3a2418", 1) + nekh(360, 780, 1.0, -1, sit=True, arm=[(26, 56), (50, 36)])
    b += smoke(3, 200, 1200, 220, 480, 18) + smoke(5, 700, 1300, 260, 480, 10, "#e6dfd0", .22)
    b += glow(310, 300, 360, "#fff2d0", .35)
    return b


# ------------------------------------------------------------ 3. 1.XX p39: the exhibits on the court table
def exhibits():
    b = wall("#4a3e34", "#3e342a", "#2a1a14", 400, 7)
    b += rect(0, 0, W, 400, "#4a4036") + rect(0, 380, W, 30, "#2a1a14")
    # high wainscot, the Tsar's portrait frame (an empty dark gilt frame with a sash only), a long mirror-like prism glimpsed
    b += rect(560, 40, 220, 280, GOLD, 6) + rect(578, 58, 184, 244, "#2e2a3a") + path("M578 302 L578 230 Q670 180 762 230 L762 302 Z", "#6a2a34") + circ(670, 150, 32, "#c8a888") + path("M638 118 Q670 78 702 118 Z", "#3a2a24")
    b += rect(950, 90, 120, 190, GOLD, 4) + rect(962, 102, 96, 166, "#a8b4b4", 0, op(.7)) + path("M962 102 L1058 268", "none", "#fff", 5, op(.4))
    # the judges' bench behind: three small seated figures in uniform; the president resting his head on hand
    b += rect(300, 300, 1000, 120, "#3a1e18") + rect(300, 296, 1000, 14, "#5a3a24")
    for x, c, bd in ((560, "#8a2a2a", None), (800, "#6a2230", ("#cfc9c0", 70)), (1040, "#2a2a4a", None)):
        b += man(x, 410, .72, 1, coat=c, hair="#a8a098", style="bald" if bd else "short", beard=bd, sit=True, arm=[(30, 40), (40, 20)])
    b += rect(280, 408, 1040, 30, "#4a2a1c")
    # foreground: the table with green cloth, with the objects
    b += path("M60 560 L1540 560 L1600 900 L0 900 Z", "#2e5038") + rect(40, 546, 1520, 26, "#5a3a24", 6)
    b += line(0, 700, 1600, 700, "#000", 3, op(.12))
    # a glass jar with something pale, a stoppered bottle, a clay jar, a small box with a ring, an envelope, a pair of grey trousers? (a folded cloth)
    def jar(x, y, s, col, lid):
        return g(path("M-46 0 C-52 -80 -52 -130 -40 -170 L40 -170 C52 -130 52 -80 46 0 Z", col, None, 0, op(.78)) + rect(-44, -184, 88, 18, lid, 4) + path("M-30 -40 C-20 -100 -18 -140 -20 -156", "none", "#fff", 6, op(.5)) + ell(0, -30, 36, 14, "#a89878", op(.6)), x, y, s)
    b += shadow(330, 770, 110) + jar(330, 770, 1.35, "#c8d8d0", "#8a7a5a")
    b += shadow(560, 780, 90) + jar(560, 780, 1.1, "#bfd0c2", "#8a7a5a")
    b += shadow(800, 800, 80) + g(path("M-40 0 C-50 -90 -30 -150 -22 -200 L22 -200 C30 -150 50 -90 40 0 Z", "#6a8a4a", None, 0, op(.85)) + rect(-14, -230, 28, 36, "#c8b078", 4) + path("M-22 -90 C-10 -130 -6 -160 -8 -180", "none", "#fff", 5, op(.45)), 800, 800, 1.2)
    b += shadow(1050, 790, 100) + g(path("M-70 0 L-80 -90 L80 -90 L70 0 Z", "#8a5a3a") + ell(0, -90, 80, 20, "#6a4028") + ell(0, -94, 62, 12, "#2a1a14"), 1050, 790, 1.2)
    b += shadow(1280, 740, 80) + g(path("M-70 0 L70 -8 L74 40 L-66 46 Z", "#efe9dc") + path("M-70 0 L2 28 L70 -8", "none", "#b8b0a0", 3) + circ(-10, -10, 20, "none", 'stroke="#d9a850" stroke-width="7"') + circ(-10, -26, 6, "#c8d8f0"), 1280, 748, 1.1)
    # a juror dozing at far right edge in foreground: only head and shoulders visible above the cloth
    b += man(1480, 640, 1.15, -1, coat="#5a3a2a", hair="#3a2a1c", style="short", beard=("#3a2a1c", 70), wide=1.5, tilt=-8, arm=[(30, 60), (30, 90)])
    b += rect(1380, 560, 220, 340, "#2e5038")
    b += glow(800, 120, 600, "#ffe8b0", .22)
    return b


# ------------------------------------------------------------ 4. 1.XXV p1: the spring street at dusk after the trial
def spring_street():
    b = sky("#6a7aa0", "#e0a888", "#f6d8a8", 520)
    b += glow(1100, 470, 360, "#ffd890", .5) + hill(480, "#9a8a98", 4, 10)
    # buildings on both sides
    def bld(x, w, h, col, lit=True, seed=1):
        r = R(seed); o = rect(x, 520 - h, w, h + 160, col)
        for i in range(int(w // 70)):
            for j in range(int(h // 90)):
                o += rect(x + 18 + i * 70, 520 - h + 24 + j * 90, 34, 52, "#ffd27a" if lit and r.random() < .45 else "#3a3a4e")
        return o + rect(x - 6, 520 - h - 12, w + 12, 14, "#4a3a3a")
    b += bld(0, 330, 360, "#b8886a", True, 1) + bld(330, 260, 280, "#a8a088", True, 2) + bld(1180, 260, 300, "#a87a62", True, 3) + bld(1440, 200, 380, "#b89a78", True, 4)
    # a green-leaved birch beyond the railings
    b += tree(1000, 560, 260, "#e6e0d4", ("#7aa44a", "#8ab858", "#6a9440"), 7) + tree(760, 540, 190, "#d8d0c4", ("#7aa44a", "#8ab858"), 8)
    # street: wet cobbles reflecting sky
    b += vgrad(0, 520, W, 380, "#8a7a78", "#4a3e44")
    r = R(9)
    for _ in range(90):
        x, y = r.uniform(0, W), r.uniform(540, 890)
        b += ell(x, y, r.uniform(20, 46), r.uniform(5, 10), r.choice(["#6a5e60", "#9a8a88", "#e8c8a0"]), op(.45))
    b += path("M560 520 L1040 520 L1500 900 L100 900 Z", "#e8c090", None, 0, op(.16))
    # a sleigh-less cab (drozhky) with horse crossing at the right; lamplighter with ladder at left; Nekhludov walking away
    b += shadow(1200, 720, 160) + horse(1130, 720, .52, -1, "#2a2a2e")
    b += g(rect(-60, -80, 190, 18, "#2a2a2e", 6) + rect(-50, -140, 150, 60, "#1c1c22", 8) + circ(-30, -26, 30, "none", 'stroke="#1a1a1a" stroke-width="7"') + circ(80, -26, 30, "none", 'stroke="#1a1a1a" stroke-width="7"'), 1350, 720, 1.0)
    b += man(1340, 720, .58, -1, coat="#3a3a4a", hair="#2a2a2a", style="short", beard=("#2a2a2a", 50), sit=True, wide=1.3)
    b += shadow(560, 790, 40) + nekh(560, 790, .8, 1)
    b += g(line(0, 0, 14, -280, "#2a1a14", 8) + line(40, 0, 28, -280, "#2a1a14", 8) + "".join(line(2 + i * .0, -40 * i, 40, -40 * i + 4, "#2a1a14", 6) for i in range(1, 7)), 230, 760, 1.0)
    b += rect(224, 470, 14, 330, "#2a2a2e") + g(rect(-14, 0, 28, 40, "#ffd27a") + path("M-20 0 L0 -18 L20 0 Z", "#2a2a2e"), 231, 470, 1) + glow(231, 490, 140, "#ffd27a", .5)
    b += smoke(2, 100, 1500, 500, 560, 6, "#f2d8c0", .22)
    return b


# ------------------------------------------------------------ 5. 1.XXVI p7: the Korchagins' dining room
def korchagin_dinner():
    b = wall("#7a2a34", "#6a2430", "#3a2418", 560, 8)
    b += floorboards(560, "#5a3a2a", "#22140e")
    b += rug(800, 800, 700, "#3a2c4a")
    # tall mirror and a gilt-framed painting, a chandelier glow
    b += rect(120, 100, 260, 360, GOLD, 8) + rect(136, 116, 228, 328, "#b8b8c8", 0, op(.6)) + path("M136 116 L364 444", "none", "#fff", 6, op(.3))
    b += rect(1240, 120, 280, 300, GOLD, 6) + rect(1256, 136, 248, 268, "#4a5a50") + path("M1256 404 L1256 300 Q1340 230 1400 300 T1504 270 L1504 404 Z", "#6a7a58")
    b += glow(800, 120, 650, "#ffd890", .6) + line(800, 0, 800, 90, GOLD, 6) + "".join(line(800, 90, 800 + dx, 150, GOLD, 5) + circ(800 + dx, 150, 14, "#fff0c0") + glow(800 + dx, 150, 70, "#fff0c0", .7) for dx in (-90, -45, 0, 45, 90))
    # footman in white gloves at the sideboard on the left, at the back
    b += rect(440, 420, 320, 150, "#4a2a1c", 6) + rect(430, 410, 340, 14, "#6a4228") + ell(520, 398, 40, 12, "#c8c8d0") + "".join(rect(600 + i * 34, 360, 18, 50, "#d8e4ec", 5) for i in range(3))
    b += man(940, 590, .94, -1, coat="#1c1c26", hair="#6a4a30", style="short", moust="#6a4a30", shirt="#f4f0e6", arm=[(22, 60), (60, 70)], arm2=[(-4, 60), (6, 110)])
    # diners: old Korchagin at head left (white whiskers, bald), Missy, Kolosov, a lady
    b += man(270, 722, 1.0, 1, coat="#2a2a34", hair="#e8e4dc", style="bald", beard=("#e8e4dc", 56), sit=True, wide=1.2, arm=[(40, 50), (70, 56)])
    b += woman(560, 722, 1.0, 1, dress="#c04a5a", hair="#6a3a28", style="bun", sit=True, arm=[(20, 40), (50, 50)], arm2=[(0, 50), (10, 80)], wide=.9)
    b += man(1130, 722, 1.0, -1, coat="#4a3a2a", hair="#2a2018", style="short", moust="#2a2018", sit=True, wide=1.2, arm=[(30, 50), (60, 60)])
    b += woman(1380, 722, 1.0, -1, dress="#4a6a5a", hair="#b89a68", style="bun", sit=True, arm=[(20, 40), (40, 50)], wide=1.1)
    # the dining table with white cloth, plates, glasses, a silver dish
    b += path("M180 640 L1420 640 L1500 760 L100 760 Z", "#f2ede0") + ell(800, 640, 620, 26, "#fbf8ee") + path("M100 760 L1500 760 L1500 900 L100 900 Z", "#d8d2c2")
    for x in range(260, 1400, 170):
        b += plate(x, 690, "#b8602c" if x % 2 else "#c89048", .7) + rect(x + 60, 664, 10, 30, "#cfe0e8", 4, op(.8))
    b += g(ell(0, 0, 90, 20, "#c8c8d0") + path("M-60 0 Q0 -90 60 0 Z", "#d8d8e0"), 800, 668, 1.0)
    b += rect(520, 620, 14, 54, "#e8e4d8", 2) + rect(1070, 620, 14, 54, "#e8e4d8", 2)
    b += rect(0, 640, 100, 24, "#f2ede0", 0, op(0))
    # Nekhludov just entering, standing at the right near the door
    b += rect(1500, 280, 100, 340, "#3a2418") + shadow(1450, 850, 70) + nekh(1450, 850, 1.1, -1, arm=[(10, 60), (20, 100)])
    return b


# ------------------------------------------------------------ 6. 1.XXVIII p4: the study at night, the portrait, the old servant
def study_night():
    b = wall("#2a3a38", "#233230", "#2a1a14", 640, 5)
    b += floorboards(640, "#4a3020", "#1c100c")
    b += rug(760, 830, 640, "#5a2a2c")
    # window with fog and one distant lamp
    b += rect(1180, 110, 330, 420, "#1a1418", 4) + vgrad(1196, 126, 298, 388, "#2a3248", "#6a7288") + smoke(4, 1196, 1494, 380, 510, 12, "#c8ccd8", .3) + circ(1360, 460, 8, "#ffd27a") + glow(1360, 460, 90, "#ffd27a", .6)
    b += line(1345, 126, 1345, 514, "#1a1418", 10) + line(1196, 280, 1494, 280, "#1a1418", 8)
    b += path("M1160 90 L1190 90 L1196 600 L1150 640 Z", "#4a2a34") + path("M1530 90 L1500 90 L1494 600 L1540 640 Z", "#4a2a34")
    # the large portrait: a lady in a dark dress, gilt frame, painted
    b += rect(150, 90, 380, 480, GOLD, 8) + rect(172, 112, 336, 436, "#5a4a3a") + glow(340, 260, 200, "#e8c8a0", .25)
    b += path("M190 548 L190 430 Q250 350 340 350 Q430 350 490 430 L490 548 Z", "#2a2a3a") + path("M300 360 Q340 410 380 360 L360 340 L320 340 Z", "#f0e0d0")
    b += ell(340, 280, 48, 60, "#e8c8a8") + path("M290 270 C286 210 390 210 392 270 C380 240 310 240 290 270 Z", "#3a2a24") + circ(358, 272, 4, "#2a1a14") + circ(324, 272, 4, "#2a1a14")
    # desk (side view) with a lamp, books and tea, the master sitting with his head on his hand
    b += rect(600, 600, 560, 30, "#5a3a24", 6) + rect(620, 630, 26, 200, "#3a2418") + rect(1110, 630, 26, 200, "#3a2418") + rect(640, 640, 480, 70, "#4a2e1c")
    b += lamp(900, 600, 1.0, "#3a6a4a") + "".join(rect(680 + i * 28, 530 + (i % 2) * 8, 24, 70 - (i % 2) * 8, c) for i, c in enumerate(("#7a2a2a", "#2a4a6a", "#8a6a2a")))
    b += cup(1040, 600, 1.0) + rect(990, 596, 70, 6, "#cfd6e4")
    b += chair(740, 830, 1.0, "#3a2418", -1) + shadow(760, 836, 80) + nekh(780, 836, 1.0, -1, sit=True, arm=[(34, 58), (18, 2)], arm2=[(-4, 60), (10, 100)], tilt=-6)
    # old servant Korney with grey whiskers clearing a tray, turned away at the left of the desk
    b += shadow(560, 880, 60) + man(560, 880, 1.0, 1, coat="#3a3430", hair="#bfb8aa", style="bald", beard=("#bfb8aa", 36), moust="#bfb8aa", wide=1.0, arm=[(20, 70), (70, 100)], arm2=[(10, 70), (60, 90)]) 
    b += g(rect(-80, 0, 160, 10, "#b8a888", 4) + cup(-40, 0, .8) + plate(30, 0, "#b8602c", .6), 650, 708, 1.0)
    b += glow(900, 520, 560, "#ffc873", .4)
    return b


# ------------------------------------------------------------ 7. 1.XXX p1: the women's cell
def women_cell():
    b = rect(0, 0, W, H, "#8a8070") + vgrad(0, 0, W, 560, "#9a9080", "#7a7064")
    # back wall with two barred windows, a big holy corner icon and a stove-like dark barrel (the parasha) left
    for wx in (330, 900):
        b += rect(wx - 12, 120, 304, 264, "#4a4238") + vgrad(wx, 132, 280, 240, "#e2eaf0", "#c8d4dc") + glow(wx + 140, 252, 220, "#fff6d8", .5)
        b += "".join(line(wx + 28 + i * 56, 132, wx + 28 + i * 56, 372, "#2a2620", 8) for i in range(5)) + line(wx, 250, wx + 280, 250, "#2a2620", 6)
    b += rect(630, 200, 90, 130, "#5a4a30", 4) + rect(640, 210, 70, 110, "#c89a3a") + ell(675, 255, 18, 22, "#a8603a") + glow(675, 260, 80, "#ffd890", .45)
    # floor: planks, trapezoid sleeping platforms (bunks) left and right
    b += vgrad(0, 540, W, 360, "#6a5a48", "#3a2e24") + "".join(line(800 + (x - 800) * .4, 540, x, H, "#000", 3, op(.25)) for x in range(-400, 2200, 160))
    b += path("M0 520 L160 520 L360 620 L360 900 L0 900 Z", "#7a5a38") + path("M0 520 L160 520 L360 620 L0 640 Z", "#9a7448") + path("M0 640 L360 620 L360 690 L0 720 Z", "#5a4228")
    b += path("M1600 520 L1440 520 L1240 620 L1240 900 L1600 900 Z", "#7a5a38") + path("M1600 520 L1440 520 L1240 620 L1600 640 Z", "#9a7448") + path("M1600 640 L1240 620 L1240 690 L1600 720 Z", "#5a4228")
    b += rect(430, 440, 90, 120, "#3a3028", 12) + ell(475, 440, 45, 12, "#2a2018")
    # women: at the windows holding bars (backs, grey), on the left bunk a lump asleep under a coat, a stout one sewing with glasses, a mother with a child
    b += prisoner_f(390, 560, 1.0, 1, arm=[(10, -50), (20, -112)], arm2=[(-4, -54), (6, -116)]) + prisoner_f(970, 560, 1.0, -1, dress="#6e7a86", arm=[(10, -50), (24, -110)], arm2=[(-4, -54), (8, -116)])
    b += prisoner_f(1080, 560, 1.0, -1, dress="#8a7a6a", hair="#d8c8b0", arm=[(10, -50), (14, -112)], arm2=[(-4, -54), (4, -116)])
    b += ell(130, 650, 100, 40, "#6a6a66") + ell(80, 640, 36, 28, "#7a7a76") + ell(200, 640, 36, 24, "#8a8a84") 
    b += shadow(210, 800, 100) + woman(210, 790, 1.15, 1, dress="#7a7a74", hair="#6a6a66", style="scarf", sit=True, wide=1.4, seat="#6a4a2a", arm=[(40, 60), (66, 60)])
    b += shadow(1380, 800, 90) + prisoner_f(1380, 790, 1.1, -1, dress="#8a8a80", sit=True, seat="#6a4a2a", arm=[(30, 60), (40, 70)], wide=1.1) + child(1290, 800, 1.5, -1, "#a8584a", "#e2c47c")
    # a child on the floor in the middle with a wooden toy, and a woman in grey crossing the room
    b += shadow(800, 830, 40) + child(800, 836, 1.8, 1, "#7a8aa0", "#d8b868") + rect(850, 818, 40, 10, "#c89a58", 3)
    b += shadow(660, 860, 60) + maslova(660, 860, 1.12, 1, arm=[(10, 60), (12, 112)])
    b += path("M0 0 L0 900 L40 900 L40 0 Z", "#000", None, 0, op(.2)) + path("M1600 0 L1600 900 L1560 900 L1560 0 Z", "#000", None, 0, op(.2))
    return b


ITEMS = [
 dict(name="r02_departure_hall", fn=departure_hall, part="1.XVIII", para=8, alt="A dim passage in the aunts' house: a door ajar to the lit maids' room, a lone envelope on the floor, a young officer hurrying away with his hand to his face.",
      fig={"caption": "The envelope in the passage", "caption_ru": "Конверт в сенях"}, art_part=False),
 dict(name="r02_jurors_room", fn=jurors_room, part="1.XIX", para=1, alt="The jurors' room thick with cigarette smoke; jurors lounge at a green-clothed table while Nekhludov sits alone at the window.",
      fig={"caption": "The jurors' room", "caption_ru": "Комната присяжных"}, art_part=False),
 dict(name="r02_exhibits", fn=exhibits, part="1.XX", para=39, alt="On the court table lie the exhibits: glass jars, a bottle, a clay pot, an envelope and a ring; drowsy judges behind, a juror dozing at the edge.",
      fig={"caption": "The exhibits", "caption_ru": "Вещественные доказательства"}, art_part=False),
 dict(name="r02_spring_street", fn=spring_street, part="1.XXV", para=1, alt="A spring dusk in the city after the trial: wet cobbles, lit windows, budding birches, a cab and a lamplighter, one tall man walking alone.",
      fig={"caption": "Spring evening after the trial", "caption_ru": "Весенний вечер после суда"}, art_part=False),
 dict(name="r02_korchagin_dinner", fn=korchagin_dinner, part="1.XXVI", para=7, alt="The Korchagins' splendid dining room with a chandelier and a long white table; the old prince, Missy and guests at dinner, Nekhludov entering.",
      fig={"caption": "At the Korchagins' table", "caption_ru": "За столом Корчагиных"}, art_part=False),
 dict(name="r02_study_night", fn=study_night, part="1.XXVIII", para=4, alt="Night in Nekhludov's study: a lamp on the desk, a large portrait on the wall, fog at the window, the old servant clearing tea while the master sits with his head in his hand.",
      fig={"caption": "A night of reckoning", "caption_ru": "Ночь раздумий"}, art_part=False),
 dict(name="r02_women_cell", fn=women_cell, part="1.XXX", para=1, alt="The women's prison cell: two barred windows, plank bunks along the walls, women in grey, children, one woman sewing; a new arrival in a kerchief stands among them.",
      fig={"caption": "The women's cell", "caption_ru": "Женская камера"}, art_part=False),
]

if __name__ == "__main__":
    os.makedirs("art", exist_ok=True)
    meta = []
    for it in ITEMS:
        artlib._ids[0] = 0
        open(f"art/{it['name']}.svg", "w").write(svg(it['fn']()))
        meta.append({k: v for k, v in it.items() if k != "fn"})
    json.dump(meta, open("art_meta_r02.json", "w"), ensure_ascii=False, indent=1)
    print(len(ITEMS), "pictures")

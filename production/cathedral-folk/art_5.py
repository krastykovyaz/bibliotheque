#!/usr/bin/env python3
"""Cathedral Folk, block 5 (I.8-I.15): the people pictures. The no-people pictures come from art_5h.py (Haiku)."""
from leskov_common import *

HT = 900
try:
    import art_5h as H
except ImportError:
    H = None


# ------------------------------------------------------------------ helpers (b5_)
def b5_serbolova(x, y, s=1.0, flip=1, **k):
    return woman(x, y, s, flip, **{**dict(dress="#2a2a34", hair="#2a1c16", style="bun", collar="#d8d4cc", wide=1.1), **k})


def b5_varnava(x, y, s=1.0, flip=1, shirt_only=True, **k):
    d = dict(coat="#d8d0bc", trousers="#4a4650", shirt="#c8bfa8") if shirt_only else {}
    return varnava(x, y, s, flip, **{**d, **k})



def b5_skirt(x, y, s, flip, sc, tall, wide, coat):
    hip = -140 * tall
    ww = 40 * wide
    d = f"M{-ww*.95:.0f} {hip+30:.0f} L{ww*.85:.0f} {hip+30:.0f} L{ww*1.05+10:.0f} -22 Q{ww*.1:.0f} -8 {-ww*1.0-10:.0f} -22 Z"
    return g(path(d, coat) + path(f"M{-ww*.1:.0f} {hip+30:.0f} L{-ww*.1:.0f} -16", "none", "#00000030", 4), x, y, s * sc, flip)


def tub(x, y, s=1.0, flip=1, **k):
    return tuberozov(x, y, s, flip, **k) + b5_skirt(x, y, s, flip, 1.06, 1.05, 1.3, "#3a2a26")


def akh(x, y, s=1.0, flip=1, **k):
    return akhilla(x, y, s, flip, **k) + b5_skirt(x, y, s, flip, 1.18, 1.04, 1.55, "#1e1c22")


def b5_cathedral(x, y, s=1.0, wall_="#ece4d0"):
    b = rect(-250, -250, 500, 250, wall_) + rect(-250, -20, 500, 20, "#cfc6b0")
    b += rect(-70, -400, 140, 160, wall_) + path("M-84 -396 C-84 -470 84 -470 84 -396 Z", "#3f6a56") + path("M-30 -450 C-30 -520 30 -520 0 -560 C30 -520 30 -450 30 -450 Z", GOLD)
    b += line(0, -560, 0, -600, GOLD, 5) + line(-12, -588, 12, -588, GOLD, 4)
    for dx in (-190, 190):
        b += rect(dx - 38, -330, 76, 90, wall_) + path(f"M{dx-44} -326 C{dx-44} -396 {dx+44} -396 {dx+44} -326 Z", "#3f6a56") + line(dx, -388, dx, -418, GOLD, 4)
    b += rect(230, -420, 100, 420, wall_) + rect(230, -420, 100, 14, "#cfc6b0") + path("M226 -420 L280 -520 L334 -420 Z", "#3f6a56") + line(280, -520, 280, -560, GOLD, 4)
    b += rect(252, -380, 56, 80, "#2a2a32") + path("M252 -300 Q280 -360 308 -300 L308 -380 L252 -380 Z", "#16161c")
    for dx in (-190, -120, 120, 190):
        b += rect(dx - 14, -200, 28, 74, "#4a5060") + path(f"M{dx-14} -126 Q{dx} -150 {dx+14} -126 Z", "#4a5060")
    b += rect(-34, -140, 68, 140, "#5a3e2a") + path("M-34 -140 Q0 -190 34 -140 Z", "#5a3e2a")
    return g(b, x, y, s)


def b5_street(time="day", seed=3, y0=470):
    b = sky(time) + hill(y0 - 40, "#7c9a62", seed, 14) + vgrad(0, y0, W, HT - y0, "#b8a888", "#8a7a5a")
    b += path(f"M0 {y0+90} L{W} {y0+90} L{W} {y0+120} L0 {y0+120} Z", "#7a8a52", e=op(.7))
    return b


def b5_fence_h(x0, x1, ytop, ybot, col="#7a6a54", seed=2):
    r = R(seed)
    out = ""
    for x in range(x0, x1, 34):
        h = ybot - ytop + r.uniform(-14, 6)
        out += rect(x, ybot - h, 28, h, col) + path(f"M{x} {ybot-h:.0f} L{x+14} {ybot-h-14:.0f} L{x+28} {ybot-h:.0f} Z", col)
    out += rect(x0, ytop + 40, x1 - x0, 10, "#5a4a38") + rect(x0, ybot - 50, x1 - x0, 10, "#5a4a38")
    return out


def b5_bushes(y, seed=5, n=14, col=("#4c7440", "#3c6234", "#5c8448"), berry=None, x0=0, x1=W):
    r = R(seed)
    out = ""
    for _ in range(n):
        x = r.uniform(x0, x1)
        out += ell(x, y + r.uniform(-8, 10), r.uniform(60, 110), r.uniform(40, 70), r.choice(col))
        if berry:
            out += "".join(circ(x + r.uniform(-60, 60), y + r.uniform(-30, 30), 5, berry) for _ in range(5))
    return out


def b5_garden(seed=3, fence=True, fy=470):
    b = sky("day") + hill(fy - 30, "#7c9a62", seed, 12) + grass(fy, ("#6f9450", "#3e5f30"), seed, 50)
    if fence:
        b += b5_fence_h(0, W, fy - 40, fy + 70, seed=seed)
    b += b5_bushes(fy + 90, seed, 12, berry="#c04050")
    b += path("M640 900 L1040 900 L900 600 L760 600 Z", "#dcc890", e=op(.95))
    return b


def b5_bones(x, y, s=1.0, n=14, seed=1):
    r = R(seed)
    out = ""
    for _ in range(n):
        a, b_ = x + r.uniform(-70, 70) * s, y + r.uniform(-14, 6) * s
        L = r.uniform(26, 50) * s
        t = r.uniform(-.5, .5)
        dx, dy = L * math.cos(t), L * math.sin(t)
        out += line(a, b_, a + dx, b_ + dy, "#efe6cc", 8 * s) + circ(a, b_, 6 * s, "#efe6cc") + circ(a + dx, b_ + dy, 6 * s, "#efe6cc")
    out += ell(x + 50 * s, y - 14 * s, 18 * s, 15 * s, "#f2ead2") + circ(x + 46 * s, y - 16 * s, 3 * s, INK) + circ(x + 56 * s, y - 16 * s, 3 * s, INK)
    return out


def b5_bench(x, y, w=420, col="#6a4e36"):
    return rect(x, y - 100, w, 18, col, 4) + rect(x + 20, y - 82, 14, 82, col) + rect(x + w - 34, y - 82, 14, 82, col)


def b5_icon_corner(x, y, s=1.0):
    b = rect(-50, -90, 100, 130, "#4a3020", 4) + rect(-40, -80, 80, 110, "#b8923c") + circ(0, -40, 26, "#d9b866") + circ(0, -40, 14, "#8a5a3a") + path("M-18 -18 Q0 10 18 -18 Z", "#8a2a2a")
    b += line(0, 44, 0, 70, "#8a6a30", 3) + ell(0, 78, 12, 9, "#c84a3a") + glow(0, 78, 70, "#ff9a5a", .55)
    return g(b, x, y, s)


def b5_cottage_room(night=False, wx=1150, col="#8f7f60", stripe="#7e6e50", seed=2, win=True):
    b = wall(col, stripe, "#4a3220", 650)
    if win:
        b += window(wx, 130, 240, 300, ("#9fb4c4", "#dfe6dc") if not night else ("#0e1230", "#2a2c58"), rain=False, seed=seed, curtain="#8a7a68", garden=not night)
    if night:
        b += glow(780, 430, 640, "#ffc873", .3)
    return b


def b5_moon_street(seed=4):
    b = starsky(seed, 80, 560, "#0a0e2c", "#2c3260") + moon(1280, 150, 56)
    b += hill(470, "#1c2a3c", seed, 20) + vgrad(0, 540, W, 360, "#2a3040", "#12141e")
    b += path("M0 560 L1600 560", "none", "#0a0c18", 2)
    return b


# ------------------------------------------------------------------ the scenes
def tilbury_window():
    b = sky("day") + hill(420, "#7c9a62", 4, 14)
    b += vgrad(900, 400, 700, 140, "#7fa4c0", "#a6c4d4") + ell(1300, 470, 60, 8, "#e6f0f4", op(.6)) + ell(1180, 450, 40, 6, "#e6f0f4", op(.5))
    b += grass(520, ("#6f9450", "#4e7a3a"), 5, 40) + path("M200 900 L700 900 L1400 700 L1200 700 Z", "#cdb98f", e=op(.9))
    b += rect(-20, 70, 640, 640, "#e0d4b4") + rect(-20, 70, 640, 40, "#8a6a4a") + rect(-20, 690, 640, 50, "#9a8a64")
    b += rect(120, 180, 300, 330, "#2a1a14", 4) + vgrad(136, 196, 268, 298, "#6a5a4a", "#9a8a70")
    b += tub(280, 640, .78, 1, arm=[(20, 60), (30, 80)])
    b += line(280, 196, 280, 494, "#2a1a14", 8) + line(136, 330, 404, 330, "#2a1a14", 6) + rect(100, 506, 340, 26, "#4a3020")
    b += g(droshky(0, 0, 1.0, -1), 1330, 720, 1.3) + g(horse(0, 0, 1.0, -1, "#8a8c92"), 930, 720, 1.2)
    b += b5_serbolova(1290, 666, 1.0, -1, sit=True, arm=[(10, 60), (-40, 40)])
    b += path("M1200 300 Q1280 240 1360 300 Z", "#2a2a34") + line(1280, 270, 1270, 420, "#4a3a2a", 4)
    return b


def akhilla_confesses():
    b = b5_cottage_room(False, 1150, "#9a8a68", "#8a7a58", 3)
    b += b5_icon_corner(300, 330, 1.2) + rug(760, 840, 640, "#5a3a3c")
    b += g(table(0, 0, 360, 150, "#e9e2d0"), 560, 640, 1.0) + samovar(520, 650, .8) + cup(660, 646, .8)
    b += natalya(430, 760, 1.0, 1, sit=True, seat="#4a2e1c", arm=[(24, 50), (60, 70)])
    b += akh(1010, 830, 1.0, -1, arm=[(50, 20), (96, -40)], arm2=[(60, 30), (90, 10)], tilt=-6)
    return b


def road_to_cathedral():
    b = sky("dawn") + hill(430, "#7c9a62", 6, 14) + b5_street("dawn", 6, 470)
    b += b5_cathedral(1180, 560, 1.15) + b5_fence_h(0, 900, 440, 560, seed=7) + tree(120, 560, 400, seed=4)
    b += path("M300 900 L1000 900 L1100 560 L1000 560 Z", "#cdb98f", e=op(.8))
    b += tub(760, 800, 1.0, 1, arm=[(20, 60), (56, 70)]) + line(820, 800, 840, 500, "#4a3020", 8)
    b += akh(420, 820, 1.0, 1, arm=[(-20, 60), (-50, 30)], arm2=[(40, 30), (70, 10)], tilt=8)
    return b


def vestibule_bier():
    b = rect(0, 0, W, HT, "#6a6458") + rect(0, 0, W, 600, "#7a7466") + vgrad(0, 600, W, 300, "#4a4640", "#2a2824")
    b += "".join(rect(x, 0, 6, 600, "#00000020") for x in range(0, W, 120))
    # doorway to the nave: warm light and candles
    b += rect(540, 90, 380, 510, "#2a2018") + path("M540 190 Q730 20 920 190 Z", "#2a2018") + vgrad(570, 150, 320, 450, "#f0c070", "#a8782c") + glow(730, 330, 380, "#ffd890", .6)
    b += "".join(rect(620 + i * 70, 300, 8, 46, "#f4efe2") + circ(624 + i * 70, 290, 7, "#ffd04a") for i in range(4))
    b += rect(1150, 130, 170, 220, "#4a3a2a") + rect(1160, 140, 150, 200, "#b8923c") + circ(1235, 220, 40, "#d9b866") + ell(1235, 380, 12, 9, "#c84a3a") + glow(1235, 380, 90, "#ff9a5a", .5)
    # bier
    b += rect(1050, 600, 440, 18, "#3a2a1c", 4) + rect(1070, 618, 14, 110, "#3a2a1c") + rect(1456, 618, 14, 110, "#3a2a1c") + rect(1040, 596, 460, 8, "#2a1c12")
    b += b5_varnava(1260, 700, 1.0, 1, sit=True, arm=[(30, 70), (60, 70)], arm2=[(10, 60), (40, 100)], tilt=-3)
    b += b5_serbolova(250, 840, 1.1, 1, tilt=10, arm=[(24, 60), (36, 40)], arm2=[(10, 60), (30, 50)])
    b += tub(820, 880, .9, -1, arm=[(30, 50), (50, 60)]) + akh(1010, 880, .9, -1, arm=[(30, 40), (40, 70)])
    return b


def fence_garden_bones():
    b = b5_garden(8, False, 450)
    b += daryanov(1100, 560, 1.0, -1, arm=[(30, 40), (60, 26)], arm2=[(20, 40), (50, 20)])
    b += b5_fence_h(0, W, 410, 560, seed=11)
    b += b5_bushes(600, 8, 12, berry="#c04050")
    b += path("M640 900 L1040 900 L900 600 L760 600 Z", "#dcc890", e=op(.95))
    b += b5_bench(480, 860, 460) + b5_bones(600, 830, 1.1, 18, 3)
    b += b5_varnava(660, 860, 1.0, 1, sit=True, arm=[(26, 60), (60, 90)], arm2=[(10, 70), (50, 110)], tilt=-4)
    b += rect(880, 840, 90, 28, "#a0502c", 3) + rect(900, 820, 70, 22, "#b0603a", 3)
    return b


def bench_tale():
    b = b5_garden(9, True, 420)
    b += b5_bush_front() if False else ""
    b += b5_bench(430, 860, 640)
    b += b5_bones(1260, 840, 1.3, 20, 4) + rect(1100, 822, 90, 30, "#a0502c", 3)
    b += b5_varnava(600, 860, 1.05, 1, sit=True, arm=[(60, 10), (120, -20)], arm2=[(10, 60), (50, 100)], tilt=-2)
    b += daryanov(900, 860, 1.05, 1, sit=True, arm=[(20, 70), (50, 56)], arm2=[(-10, 60), (10, 90)], tilt=-3)
    return b


def hens_shoo_mother():
    b = b5_cottage_room(False, 1180, "#8a7a5c", "#7a6a4c", 4)
    b += b5_icon_corner(330, 320, 1.4) + rug(800, 850, 700, "#4a3030")
    b += prosvirnya(560, 840, 1.15, 1, arm=[(30, -20), (66, -90)], arm2=[(30, -10), (50, -80)])
    b += b5_varnava(930, 850, 1.0, -1, tilt=-4, arm=[(0, 70), (0, 110)])
    b += "".join(path(f"M{x} {y} q10 -16 20 0", "none", "#6a5a48", 3) for x, y in ((700, 470), (740, 450), (690, 440)))
    return b


def danilka_evening():
    b = vgrad(0, 0, W, 600, "#5a5aa0", "#e8a470", "#f6d490") + hill(480, "#4a5a50", 5, 20) + vgrad(0, 520, W, 380, "#7a6a54", "#3e3228")
    b += b5_fence_h(0, 1000, 430, 590, "#5a4a3a", 4) + house(1350, 590, .9, "#cdbb90", "#5a4a40", True) + glow(1300, 480, 300, "#ffc873", .35)
    b += b5_street.__doc__ and "" or ""
    b += danilka(1000, 800, 1.0, -1, arm=[(10, 60), (40, 80)])
    b += b5_varnava(500, 840, 1.0, 1, shirt_only=False, arm=[(40, 50), (110, 80)], arm2=[(10, 60), (30, 100)])
    b += circ(626, 740, 7, "#d9d9d0")
    return b


def empty_room_mother():
    b = b5_cottage_room(False, 1180, "#8a8264", "#7a7254", 5)
    b += rug(800, 860, 700, "#3e2e2c")
    # bare wall with pegs
    b += "".join(rect(200 + i * 110, 250 + (i % 2) * 90, 14, 14, "#3a2a20") for i in range(7)) + rect(1120, 760, 30, 60, "#6a5a4a")
    b += prosvirnya(330, 840, 1.1, 1, arm=[(26, 40), (50, 20)], arm2=[(20, 60), (40, 80)], tilt=4)
    b += b5_varnava(900, 850, 1.05, -1, arm=[(30, -50), (50, -130)], arm2=[(0, -40), (-20, -120)], tilt=3)
    return b


def bizyukina_parlour():
    b = wallroom("#8a7a68", "#7a6a58", lit=True, night=True, seed=2, rugcol="#5a2a3c", curtain="#6a2a3c", wx=1160)
    b += lamp(1080, 656, .9, "#e0a04a") + g(table(0, 0, 300, 120, "#7a5a3a"), 1060, 690, 1.0) + sofa(460, 760, 460, "#5a2e34")
    b += books(980, 620, 4) + paper_sheet(1180, 604, 80, 56, -8)
    b += bizyukina(480, 790, 1.0, 1, sit=True, arm=[(20, 70), (50, 60)], arm2=[(20, 60), (40, 90)])
    b += b5_varnava(960, 860, 1.0, -1, shirt_only=False, arm=[(40, 10), (90, -30)], arm2=[(0, 70), (10, 110)], tilt=-3)
    return b


def night_capor_run():
    b = b5_moon_street(6)
    b += house(300, 580, 1.0, "#9a9484", "#3a3a48", False) + house(1250, 600, 1.0, "#9a9484", "#3a3a48", True) + glow(1250, 480, 260, "#ffc873", .35)
    b += b5_fence_h(500, 1100, 480, 600, "#3a3a44", 3)
    b += rect(0, 0, W, HT, "#0a1030", e=op(.15))
    inner = b5_varnava(0, 0, 1.05, 1, shirt_only=False, arm=[(50, 70), (120, 90)], arm2=[(-30, 60), (-50, 30)])
    b += f'<g transform="translate(760 840) rotate(12)">' + inner + "</g>"
    b += ell(900, 800, 36, 30, "#cfc6a8") + path("M866 790 Q900 760 934 790", "none", "#9a2e3c", 5) + circ(920, 810, 6, "#efe6cc")
    b += "".join(line(520 + i * 30, 870, 480 + i * 30, 870, "#000", 4, op(.2)) for i in range(4))
    return b


def mother_grave():
    b = vgrad(0, 0, W, 600, "#6a6aa0", "#e8a870", "#f4d890") + hill(470, "#3a4a46", 3, 20) + vgrad(0, 500, W, 400, "#4a5a40", "#22301c")
    b += tree(160, 560, 480, "#241a14", ("#33452c", "#415a36", "#2a3a24"), 4) + tree(1450, 580, 500, "#241a14", ("#33452c", "#415a36", "#2a3a24"), 5)
    for x, y, s_ in ((380, 560, .9), (560, 590, .8), (1060, 570, 1.0), (1240, 600, .9), (860, 560, .7)):
        b += g(rect(-4, -90, 8, 90, "#3a2a1c") + rect(-26, -66, 52, 8, "#3a2a1c"), x, y, s_)
    b += ell(780, 760, 150, 36, "#5a4636") + ell(780, 744, 110, 26, "#6a5240") + g(rect(-5, -110, 10, 110, "#6a4a2a") + rect(-26, -86, 52, 8, "#6a4a2a"), 780, 750, 1.0)
    b += g(path("M0 0 L20 -90 L36 -92 L40 -80", "none", "#5a4a38", 8) + path("M30 -92 L52 -78 L8 -70 Z", "#7a7a80"), 940, 790, 1.0)
    b += glow(690, 720, 160, "#ffc873", .5) + g(rect(-12, -40, 24, 40, "#c8b080", 3) + circ(0, -20, 6, "#ffe090"), 690, 780, 1.0)
    b += prosvirnya(620, 850, 1.3, 1, tilt=8, arm=[(20, 60), (30, 78)], arm2=[(10, 50), (24, 80)])
    return b


def akhilla_fence_night():
    b = b5_moon_street(9)
    b += house(1230, 600, 1.0, "#8a8474", "#2a2a36", False) + b5_fence_h(560, 1500, 470, 640, "#3a3a44", 9)
    b += rect(0, 0, W, HT, "#0a1030", e=op(.15))
    b += akh(540, 860, 1.25, 1, arm=[(40, 10), (110, -30)], arm2=[(50, 30), (96, 10)], tilt=-4)
    b += g(path("M0 0 L0 -330", "none", "#3a2a1c", 12), 760, 840, 1.0)
    b += moon(1280, 150, 56) if False else ""
    return b


def cherry_bush():
    b = b5_garden(5, False, 430)
    b += tree(150, 640, 460, seed=2, leaf=("#3f6a34", "#4e7a3a", "#33582c")) + tree(1450, 640, 440, seed=3, leaf=("#3f6a34", "#4e7a3a", "#33582c"))
    b += b5_serbolova(830, 640, 1.0, 1, arm=[(30, 40), (46, -30)])
    b += b5_bushes(620, 7, 7, ("#3f6a34", "#4e7a3a", "#33582c"), berry="#b82a3a", x0=640, x1=1100)
    b += b5_bones(520, 800, 1.2, 18, 6)
    b += b5_varnava(470, 850, 1.1, 1, arm=[(10, 60), (40, 100)], arm2=[(30, -10), (40, -50)], tilt=-4)
    b += daryanov(1230, 800, 1.0, -1, arm=[(30, 50), (50, 40)])
    return b


def prosvirnya_complains():
    b = b5_cottage_room(False, 1190, "#8f8060", "#7e7050", 6)
    b += b5_icon_corner(300, 320, 1.4) + rug(780, 860, 700, "#5a3a3c")
    b += rect(930, 560, 250, 22, "#4a3420", 5) + rect(960, 580, 16, 180, "#4a3420") + rect(1140, 580, 16, 180, "#4a3420") + samovar(1040, 560, .7)
    b += b5_serbolova(1180, 840, 1.0, -1, sit=True, seat="#4a2e1c", arm=[(20, 70), (40, 80)])
    b += daryanov(780, 850, 1.0, -1, sit=True, seat="#4a2e1c", arm=[(30, 60), (60, 70)])
    b += prosvirnya(450, 850, 1.1, 1, arm=[(20, 40), (38, 0)], arm2=[(20, 60), (40, 80)], tilt=-4)
    return b


def holy_water_kitchen():
    b = wall("#8a7a5a", "#7a6a4a", "#3a2a1c", 650) + rect(40, 140, 420, 500, "#e8e0d0", 8) + ell(250, 340, 110, 80, "#2a1c18") + glow(250, 360, 200, "#ff9a4a", .5)
    b += rect(560, 240, 300, 20, "#4a3420") + "".join(rect(580 + i * 70, 190, 50, 50, c, 4) for i, c in enumerate(("#8a5a3a", "#a0784a", "#6a4a2a", "#9a6a3a")))
    b += window(1150, 130, 220, 280, ("#9fb4c4", "#dfe6dc"), rain=False, seed=3, curtain=None, garden=True)
    b += g(table(0, 0, 300, 120, "#7a5a3a"), 780, 700, 1.0)
    b += g(path("M-14 0 L-18 -90 Q0 -130 18 -90 L14 0 Z", "#8a5a3a") + rect(-8, -118, 16, 14, "#6a4a2a"), 840, 680, 1.0) + cup(740, 690, .9)
    b += path("M840 568 Q790 590 750 640", "none", "#cfe4f0", 6, op(.8))
    b += prosvirnya(560, 850, 1.2, 1, arm=[(30, 30), (74, 4)], arm2=[(20, 60), (40, 70)], tilt=3)
    b += daryanov(1160, 850, 1.0, -1, arm=[(30, 60), (50, 70)], arm2=[(0, 60), (10, 100)])
    return b


def dinner_table():
    b = b5_cottage_room(False, 1200, "#9a8a68", "#8a7a58", 7)
    b += b5_icon_corner(300, 320, 1.3) + rug(780, 860, 760, "#5a3a3c")
    b += b5_serbolova(430, 850, 1.0, 1, sit=True, seat="#4a2e1c", arm=[(20, 70), (50, 90)])
    b += daryanov(640, 850, 1.0, 1, sit=True, seat="#4a2e1c", arm=[(20, 70), (50, 90)])
    b += b5_varnava(1170, 850, 1.05, -1, sit=True, seat="#4a2e1c", arm=[(10, 90), (-30, 120)], arm2=[(-10, 70), (-60, 100)])
    b += g(table(0, 0, 780, 130, "#f0e8d6"), 800, 690, 1.0) + samovar(760, 690, .75) + plate(560, 700, "#b8602c", .8) + plate(1010, 702, "#b8602c", .8) + plate(860, 704, "#c89048", .7)
    b += prosvirnya(960, 850, 1.0, 1, arm=[(30, 40), (66, 60)], arm2=[(10, 60), (30, 80)])
    return b


def plates_smash():
    b = b5_cottage_room(False, 1200, "#9a8a68", "#8a7a58", 7)
    b += rug(780, 860, 760, "#5a3a3c") + b5_icon_corner(300, 320, 1.3)
    b += g(table(0, 0, 560, 130, "#f0e8d6"), 1020, 700, 1.0)
    b += b5_varnava(1150, 850, 1.05, -1, sit=True, seat="#4a2e1c", arm=[(10, 90), (-30, 120)], arm2=[(-10, 70), (-60, 100)])
    b += b5_serbolova(790, 850, 1.0, -1, arm=[(20, 70), (40, 80)])
    b += "".join(path(f"M{x} {y} l{a} {-b_} l{c} {d} Z", "#f4f4ee", "#6a8ac0", 2) for x, y, a, b_, c, d in ((420, 840, 30, 6, 12, 22), (480, 850, 24, 14, -4, 20), (540, 836, 20, 8, 20, 14), (380, 860, 14, 10, 26, 8)))
    b += prosvirnya(260, 800, 1.2, 1, tilt=-10, arm=[(10, 70), (30, 20)], arm2=[(20, 60), (40, 20)])
    return b


# ------------------------------------------------------------------ the lists
_PEOPLE = [
    ("I.8", 1, "501_tilbury_window", tilbury_window), ("I.8", 7, "502_akhilla_confesses", akhilla_confesses),
    ("I.8", 12, "503_road_to_cathedral", road_to_cathedral), ("I.8", 42, "504_vestibule_bier", vestibule_bier),
    ("I.9", 5, "507_fence_garden_bones", fence_garden_bones), ("I.10", 1, "508_bench_tale", bench_tale),
    ("I.10", 17, "509_hens_shoo_mother", hens_shoo_mother), ("I.10", 25, "511_danilka_evening", danilka_evening),
    ("I.11", 1, "512_empty_room_mother", empty_room_mother), ("I.11", 17, "513_bizyukina_parlour", bizyukina_parlour),
    ("I.11", 23, "514_night_capor_run", night_capor_run), ("I.12", 5, "516_mother_grave", mother_grave),
    ("I.12", 9, "517_akhilla_fence_night", akhilla_fence_night), ("I.13", 1, "518_cherry_bush", cherry_bush),
    ("I.14", 1, "519_prosvirnya_complains", prosvirnya_complains), ("I.14", 11, "520_holy_water_kitchen", holy_water_kitchen),
    ("I.15", 1, "521_dinner_table", dinner_table), ("I.15", 16, "522_plates_smash", plates_smash),
]
_NOPEOPLE = [("I.9", 1, "505_noon_street", "noon_street"), ("I.9", 3, "506_churchyard_hens", "churchyard_hens"), ("I.10", 21, "510_school_room", "school_room"),
             ("I.12", 1, "515_stripped_room", "stripped_room"), ("I.15", 21, "523_shards_door", "shards_door")]

_all = list(_PEOPLE)
if H is not None:
    _all += [(p, q, n, getattr(H, f)) for p, q, n, f in _NOPEOPLE]
SCENES_5 = sorted(_all, key=lambda t: (int(t[0].split(".")[0] == "I") and 0, int(t[0].split(".")[1]), t[1]))

PART_ART_5 = {"I.8": "503_road_to_cathedral", "I.9": "506_churchyard_hens", "I.10": "509_hens_shoo_mother", "I.11": "514_night_capor_run",
              "I.12": "516_mother_grave", "I.13": "518_cherry_bush", "I.14": "519_prosvirnya_complains", "I.15": "522_plates_smash"}

FIGURES_5 = [
    {"part": "I.8", "after": 11, "art": "501_tilbury_window", "caption": "Serbolova's tilbury stops under the archpriest's window.", "caption_ru": "Тюльбюри Серболовой у окна протопопа."},
    {"part": "I.9", "after": 10, "art": "507_fence_garden_bones", "caption": "Daryanov looks over the fence at Varnava and his bones.", "caption_ru": "Дарьянов смотрит через забор на Варнаву и его кости."},
    {"part": "I.10", "after": 20, "art": "509_hens_shoo_mother", "caption": "\"Shoo, shoo!\" the old mother claps her hands at her son.", "caption_ru": "«Кш-ш-шь!» — хлопает мать в ладони перед носом сына."},
    {"part": "I.11", "after": 28, "art": "514_night_capor_run", "caption": "Varnava runs home through the night with the bones in a bonnet.", "caption_ru": "Варнава бежит ночью с костями в капоре."},
    {"part": "I.13", "after": 4, "art": "518_cherry_bush", "caption": "Serbolova laughs behind the cherry bushes.", "caption_ru": "Серболова смеётся за вишнёвыми кустами."},
    {"part": "I.14", "after": 12, "art": "520_holy_water_kitchen", "caption": "The old mother and her charmed water.", "caption_ru": "Просвирня и наговорная вода."},
    {"part": "I.15", "after": 18, "art": "522_plates_smash", "caption": "The two treasured plates break on the floor.", "caption_ru": "Две заветные тарелки разбились вдребезги."},
]

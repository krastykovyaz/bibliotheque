#!/usr/bin/env python3
"""Cathedral Folk, block 7 (II.4 - II.8): the illustrations. People scenes are drawn here; the no-people scenes come from art_7h (Haiku module)."""
from leskov_common import *

try:
    import art_7h as HK
except ImportError:
    HK = None

GAP = "#2a1a14"


# ---------------------------------------------------------------- helpers
def b7_stool(x, y, w=120, h=64, col="#6a3a40"):
    return rect(x - w / 2, y - h, w, 22, col, 10) + rect(x - w / 2 + 8, y - h + 18, 12, h - 18, "#3a2418") + rect(x + w / 2 - 20, y - h + 18, 12, h - 18, "#3a2418")


def b7_hat(x, y, s=1.0, flip=1, col="#2a2230", plume="#c8302a"):
    """Hat above a head at local (6,-302)."""
    return g(ell(6, -326, 36, 9, col) + path("M-18 -326 C-14 -364 28 -364 30 -326 Z", col) + path("M24 -352 C60 -380 70 -330 44 -318", "none", plume, 6), x, y, s, flip)


def b7_emperor(x, y, s=1.0, flip=1, **k):
    inner = man(0, 0, 1, 1, **{**dict(coat="#2e4a38", trousers="#ece8dc", hair="#d8c090", style="short", wide=1.05, tall=1.04), **k})
    inner += ell(-32, -262, 20, 8, GOLD) + ell(36, -262, 20, 8, GOLD) + path("M-30 -258 L34 -150", "none", "#7aa0d8", 12, op(.85)) + circ(8, -214, 6, GOLD)
    return g(inner, x, y, s, flip)


def b7_term(x, y, s=1.0, flip=1, cap=False, **k):
    inner = termosesov(0, 0, 1, 1, **{**dict(coat="#5a3a24", trousers="#3a2a1c"), **k})
    inner += rect(-33, -178, 68, 12, "#17121a") + ell(31, -300, 15, 8, "#a8664e")
    if cap:
        inner += path("M-24 -342 C-18 -378 32 -378 38 -342 Z", "#2a2a30") + rect(-25, -346, 64, 14, "#2f6a3a") + ell(38, -334, 20, 5, "#17121a") + circ(8, -340, 5, GOLD)
    return g(inner, x, y, s, flip)


def b7_borno(x, y, s=1.0, flip=1, cap=True, **k):
    inner = man(0, 0, 1, 1, **{**dict(coat="#8c8c90", trousers="#7a7a80", hair="#c8b890", style="short", wide=.85), **k})
    if cap:
        inner += path("M-20 -336 C-14 -362 28 -362 34 -336 Z", "#5a6a8a") + rect(-21, -340, 56, 9, "#b04a4a")
    return g(inner, x, y, s, flip)


def b7_kid(x, y, s=1.0, col="#7a6a5a", hair="#5a3a22", flip=1, tilt=0, arm=None):
    return g(woman(0, 0, 1, 1, col, hair, "short", tilt=tilt, arm=arm), x, y, s * .52, flip)


def b7_ermoshka(x, y, s=1.0, flip=1, arm=None):
    return b7_kid(x, y, s * 1.5, "#2e4a7a", "#3a2a1a", flip, 0, arm)


def b7_bear(x, y, s=1.0, flip=1, col="#8a5a34", rot=0):
    b = ell(-18, -8, 20, 9, "#5a3a22") + ell(18, -8, 20, 9, "#5a3a22")
    b += rect(-32, -64, 24, 58, col, 10) + rect(8, -64, 24, 58, col, 10) + ell(0, -90, 44, 58, col)
    b += path("M-34 -110 C-70 -90 -62 -66 -44 -50", "none", col, 20) + path("M34 -110 C70 -96 70 -70 54 -52", "none", col, 20)
    b += circ(-24, -190, 14, col) + circ(24, -190, 14, col) + circ(-24, -190, 6, "#3a2216") + circ(24, -190, 6, "#3a2216")
    b += circ(0, -158, 40, col) + ell(2, -154, 24, 26, SKIN) + circ(-6, -158, 4, INK) + circ(12, -158, 4, INK)
    b += path("M-26 -192 L-30 -214 M26 -192 L30 -214", "none", "#3a2216", 5)
    return f'<g transform="translate({x:.0f} {y:.0f}) rotate({rot}) scale({s*flip:.3f} {s:.3f})">{b}</g>'


def b7_dog(x, y, s=1.0, flip=1):
    b = ell(0, -26, 34, 18, "#f2eee2") + circ(40, -40, 16, "#f2eee2") + ell(54, -36, 10, 7, "#f2eee2") + circ(56, -38, 3, INK) + ell(34, -52, 8, 14, "#d8d0bc")
    b += rect(-26, -20, 8, 20, "#f2eee2") + rect(18, -20, 8, 20, "#f2eee2") + path("M-34 -34 C-50 -48 -46 -60 -38 -64", "none", "#f2eee2", 8)
    return g(b, x, y, s, flip)


def b7_calash(x, y, s=1.0, flip=1, col="#2e3a4a", horsecol="#6a3c24", riders=""):
    b = riders
    b += rect(-160, -150, 320, 74, col, 16) + rect(-170, -160, 340, 12, "#17121a", 4) + path("M-160 -150 L-150 -200 L-60 -200 L-50 -150 Z", col)
    b += carriage_wheel(-100, -48, 48) + carriage_wheel(100, -48, 38) + line(160, -100, 330, -150, "#17121a", 10)
    b += g(horse(0, 0, 1, 1, horsecol), 410, 0, 1)
    return g(b, x, y, s, flip)


def b7_moscow_street(seed=5):
    r = R(seed)
    b = vgrad(0, 0, W, 520, "#9cc0e0", "#f0e6d0")
    cols = ["#d8b890", "#c8a078", "#e0cca0", "#b89a8a", "#d8d0b0"]
    x = -40
    while x < W:
        w = r.randint(200, 300)
        h = r.randint(260, 380)
        c = r.choice(cols)
        b += rect(x, 560 - h, w, h, c) + rect(x, 560 - h - 14, w, 16, "#7a5a48")
        for wx in range(int(x) + 26, int(x + w) - 40, 62):
            for wy in range(560 - h + 30, 520, 80):
                b += rect(wx, wy, 32, 46, "#4a5060") + rect(wx - 4, wy - 6, 40, 6, "#f0e8d8")
        x += w
    # a church with a golden onion dome
    b += rect(1260, 150, 120, 410, "#f0ece0") + rect(1280, 100, 80, 60, "#f0ece0") + path("M1270 112 C1270 40 1370 40 1370 112 Z", GOLD) + line(1320, 44, 1320, 14, GOLD, 5) + line(1306, 26, 1334, 26, GOLD, 5)
    b += vgrad(0, 560, W, 340, "#a89a82", "#6a5e50")
    b += "".join(ell(80 + (i * 173) % 1500, 600 + (i * 71) % 280, 40, 8, "#8a7c66", op(.5)) for i in range(26))
    return b


def b7_room_light(seed=3, night=True, wx=1100, col="#9a8e70", stripe="#8a7e60", rugcol="#5a2a3c", curtain="#6a3040", lit=True):
    return wallroom(col, stripe, lit=lit, night=night, seed=seed, rugcol=rugcol, curtain=curtain, wx=wx)


def b7_bare_room(night=False, seed=7):
    b = wall("#7c8a76", "#6c7a66", "#4a3a2c", 640) + window(1160, 120, 260, 320, ("#aebcc8", "#dce0dc"), rain=False, seed=seed, curtain=None, garden=True)
    b += rect(60, 260, 120, 160, "#6c7a66") + rect(70, 270, 100, 140, "#8a9a84", e=op(.4))
    return b


def b7_orangery(rock=True, seed=3):
    # the ballroom behind a high arch (left), the orangery with its palm and tubs (right)
    b = vgrad(0, 0, W, 640, "#2c4a3a", "#527058")
    b += "".join(rect(x, 0, 6, 640, "#1a2a22", 0, op(.5)) for x in range(900, W, 130)) + rect(0, 120, W, 6, "#1a2a22", 0, op(.4))
    b += rect(40, 70, 640, 570, "#f2ecd8") + path("M70 640 L70 260 C70 110 650 110 650 260 L650 640 Z", "#f6d98e")
    b += glow(360, 240, 380, "#fff0c0", .8) + line(360, 90, 360, 190, GOLD, 5) + ell(360, 210, 90, 22, "#f6e6a0") + "".join(circ(300 + i * 30, 232, 5, "#fff6d0") for i in range(5))
    r = R(seed)
    cc = ["#2a2a3a", "#7a2a3a", "#2a4a3a", "#c8c0b0", "#3a3a5a", "#6a4a3a"]
    for row, (y0, n) in enumerate(((560, 11), (610, 11))):
        for i in range(n):
            b += ell(110 + i * 50 + (row * 22), y0, 24, 40, r.choice(cc)) + circ(110 + i * 50 + (row * 22), y0 - 44, 17, r.choice(["#e4b89a", "#3a2a1a", "#c8b070", "#8a8a8a"]))
    b += rect(40, 70, 40, 570, "#fffaf0") + rect(640, 70, 40, 570, "#fffaf0") + rect(30, 60, 660, 26, "#fffaf0")
    b += vgrad(0, 640, W, 260, "#b8b090", "#6e6852") + "".join(line(0, 640 + i * 52, W, 640 + i * 52, "#00000022", 3) for i in range(1, 6))
    for x, hh in ((780, 380), (1520, 400)):
        b += rect(x - 40, 560, 80, 90, "#6a3a2a", 6) + tree(x, 580, hh, leaf=("#2e5a30", "#3a6a38", "#245028"), seed=int(x)) + "".join(circ(x + (i * 37) % 120 - 60, 360 + (i * 53) % 120, 8, "#e88a2a") for i in range(7))
    px = 1330
    b += path(f"M{px-16} 760 C{px-12} 600 {px-8} 480 {px} 340 C{px+8} 480 {px+12} 600 {px+16} 760 Z", "#4a3a28")
    for ang in (-150, -120, -90, -60, -30, 10, 190):
        a = math.radians(ang)
        ex, ey = px + 250 * math.cos(a), 340 + 230 * math.sin(a) + 60
        b += path(f"M{px} 340 Q{px + 120 * math.cos(a):.0f} {340 + 160 * math.sin(a) - 30:.0f} {ex:.0f} {ey:.0f}", "none", "#2e6a34", 26) + path(f"M{px} 340 Q{px + 120 * math.cos(a):.0f} {340 + 160 * math.sin(a) - 30:.0f} {ex:.0f} {ey:.0f}", "none", "#3e8040", 8)
    b += rect(px - 70, 740, 140, 70, "#6a3a2a", 6)
    if rock:
        b += path("M1060 800 L1090 700 L1150 640 L1260 626 L1330 664 L1370 800 Z", "#8a8478") + path("M1150 640 L1260 626 L1300 650 L1190 662 Z", "#aaa498") + path("M1100 740 L1180 700 L1170 790 Z", "#6e6a60")
    return b


def b7_study_figures_bg():
    return b7_bare_room()


# ---------------------------------------------------------------- II.4
def dwarf_tells():
    b = b7_room_light(3, True, 1100)
    b += g(table(0, 0, 260, 120, "#7a5a3a"), 640, 700, 1.0) + samovar(640, 698, .8)
    b += tuberozov(240, 810, 1.0, 1, sit=True, seat="#4a2e1c", arm=[(30, 34), (62, -26)])
    b += natalya(470, 800, 1.0, 1, sit=True, seat="#4a2e1c")
    b += b7_stool(860, 800, 150, 60, "#6a3a40") + dwarf(860, 742, 1.1, 1, arm=[(34, 34), (84, -6)], arm2=[(-10, 60), (6, 104)])
    b += akhilla(1160, 850, 1.0, -1, arm=[(40, 66), (34, 124)], arm2=[(28, 64), (24, 120)], tilt=-8)
    b += zakhary(1440, 820, 1.0, -1, sit=True, seat="#4a2e1c")
    b += woman(1290, 790, .4, -1, dress="#7a5a8a", hair="#b8b0a8", style="bun")
    return b


def orangery_rock():
    b = b7_orangery(True)
    b += b7_emperor(640, 830, 1.12, 1)
    b += man(430, 830, 1.0, 1, coat="#2a3a5a", hair="#e0e0d8", style="short", wide=1.0, chain=True, arm=[(20, 70), (30, 120)])
    b += dwarf(1230, 628, 1.0, -1, arm=[(10, 60), (4, 112)])
    b += glow(900, 640, 400, "#ffe0a0", .22)
    return b


def emperor_hand():
    b = b7_orangery(False, 4) + rect(0, 0, W, H, "#10200f", e=op(.18))
    b += path("M760 900 L800 740 L900 690 L1030 686 L1100 740 L1140 900 Z", "#8a8478") + path("M900 690 L1030 686 L1060 712 L920 716 Z", "#aaa498")
    b += man(380, 830, 1.0, 1, coat="#2a3a5a", hair="#e0e0d8", style="short", wide=1.0, chain=True)
    b += dwarf(960, 700, 1.7, -1, arm=[(10, 60), (4, 112)], tilt=10)
    b += b7_emperor(640, 890, 1.5, 1, arm=[(80, 60), (176, 8)], tilt=-4)
    b += glow(1000, 480, 260, "#ffe8b0", .18)
    return b


def b7_moscow_room():
    b = wallroom("#b0a07a", "#9e8e68", lit=True, night=False, seed=11, rugcol="#6e2a2c", curtain="#7a3a3a", wx=1160)
    b += rect(700, 100, 200, 8, "#c79a4a") + glow(800, 160, 360, "#ffc873", .3)
    return b


def ladies_bargain():
    b = b7_moscow_room()
    b += g(table(0, 0, 240, 110, "#7a5a3a"), 800, 730, 1.0) + cup(740, 724) + cup(860, 724) + rect(780, 700, 40, 24, "#e8e0cc")
    b += marfa(330, 800, 1.0, 1, sit=True, seat="#4a2e1c", arm=[(30, 40), (70, -4)])
    b += woman(1280, 806, 1.05, -1, dress="#5a4a78", hair="#cfc8b8", style="bun", sit=True, seat="#4a2e1c", wide=1.5, arm=[(24, 50), (60, 30)])
    b += dwarf(660, 880, 1.45, 1, coat="#7a2a2a", hair="#2a1e16", arm=[(26, 40), (50, 74)]) + b7_hat(660, 880, .42 * 1.45, 1)
    b += woman(960, 880, .52, -1, dress="#f2eaf2", hair="#f0e098", style="short", arm=[(8, 50), (20, 90)])
    return b


def bear_costumes():
    b = b7_moscow_room()
    b += g(table(0, 0, 300, 110, "#7a5a3a"), 1260, 700, 1.0) + cup(1200, 694) + cup(1320, 694) + samovar(1260, 690, .55)
    b += marfa(990, 810, 1.0, 1, sit=True, seat="#4a2e1c", arm=[(34, 30), (74, 2)])
    b += woman(1560, 820, 1.0, -1, dress="#5a4a78", hair="#cfc8b8", style="bun", sit=True, seat="#4a2e1c", wide=1.5)
    b += rug(560, 840, 560, "#6e2a2c")
    b += b7_bear(500, 850, 1.6, 1, "#8a5a34", -4)
    b += b7_bear(720, 810, 1.5, -1, "#7a4a2c", -72)
    b += b7_dog(880, 860, 1.4, -1)
    return b


def petrovka_carriage():
    b = b7_moscow_street(5)
    r1 = marfa(-40, -76, 1.0, 1, arm=[(34, 40), (14, -30)]) + dwarf(70, -76, 1.0, 1)
    b += b7_calash(250, 880, .86, 1, "#2e3a4a", "#6a3c24", r1)
    r2 = woman(-30, -76, 1.05, 1, dress="#5a4a78", hair="#cfc8b8", style="bun", wide=1.5, arm=[(24, 50), (60, 30)]) + woman(60, -76, .5, 1, dress="#f2eaf2", hair="#f0e098", style="short")
    b += b7_calash(1360, 770, .6, -1, "#5a2a3a", "#2a2a30", r2)
    return b


# ---------------------------------------------------------------- II.5
def finger_count():
    b = b7_room_light(8, True, 1180)
    b += g(table(0, 0, 220, 110, "#7a5a3a"), 600, 700, 1.0) + lamp(600, 694, .7, "#e0a04a")
    b += tuberozov(220, 810, 1.0, 1, sit=True, seat="#4a2e1c", arm=[(30, 50), (50, 24)])
    b += akhilla(820, 850, 1.0, 1, arm=[(46, 38), (64, -14)], arm2=[(30, 52), (74, -4)])
    b += zakhary(1140, 830, 1.0, -1, sit=True, seat="#4a2e1c", arm=[(30, 40), (56, -4)])
    b += dwarf(1360, 840, 1.0, -1, arm=[(20, 60), (40, 90)]) + woman(1480, 840, .4, -1, dress="#7a5a8a", hair="#b8b0a8", style="bun")
    return b


def dwarf_on_palm():
    b = b7_room_light(9, True, 1180)
    b += g(table(0, 0, 220, 110, "#7a5a3a"), 330, 700, 1.0) + samovar(330, 698, .7)
    b += zakhary(480, 830, 1.0, 1, sit=True, seat="#4a2e1c", arm=[(30, 40), (56, 0)])
    b += akhilla(760, 850, 1.0, 1, arm=[(60, 20), (100, -10)])
    b += dwarf(880, 486, 1.0, -1, arm=[(10, 50), (-24, 24)], tilt=-4)
    b += tuberozov(1260, 850, 1.0, -1, arm=[(40, 40), (62, -26)])
    b += woman(1450, 850, .42, -1, dress="#7a5a8a", hair="#b8b0a8", style="bun")
    return b


def camellias():
    b = wall("#a8946e", "#988460", "#4a3220", 640) + window(1150, 110, 260, 320, ("#aebcc8", "#dce0dc"), rain=False, seed=4, curtain="#7a4a3a", garden=True)
    b += rug(760, 840, 640, "#5a2a3c")
    b += sofa(250, 740, 460, "#4a5a46") + rect(40, 560, 24, 110, "#4a5a46", 6)
    for x, y, flo in ((690, 820, "#c8203a"), (1120, 780, "#f0a0b8"), (1400, 800, "#e85a7a")):
        b += rect(x - 60, y - 70, 120, 70, "#8a4a2a", 8) + "".join(ell(x + (i % 4 - 1.5) * 34, y - 110 - (i // 4) * 50, 38, 28, ["#2a5a34", "#2e6a3a", "#245028"][i % 3]) for i in range(10))
        b += "".join(circ(x + (i % 4 - 1.5) * 30, y - 120 - (i // 3) * 36, 11, flo) for i in range(9))
    b += chair(1040, 840, 1.1) + path("M1000 700 C1000 650 1070 660 1080 720 L1070 790 L1000 790 Z", "#3a2a26")
    b += woman(470, 840, 1.0, 1, dress="#a0607a", hair="#6a4a32", style="bun", arm=[(30, 50), (60, 10)])
    b += tuberozov(880, 850, 1.0, 1, coat="#3a2e2c", arm=[(52, 36), (104, 22)], arm2=[(30, 50), (40, 80)], tilt=6)
    b += rect(1010, 500, 8, 8, "#f0f0f0", e=op(0))
    return b


# ---------------------------------------------------------------- II.6
def parlor_despair():
    b = drawing_room(False, 5, False)
    b += rect(1180, 300, 280, 330, "#d8d0c0", 6) + rect(1230, 440, 180, 190, "#2a1c18") + rect(1160, 410, 320, 22, "#b8ae9c") + rect(1220, 360, 70, 50, "#2a2a2a", 6) + circ(1255, 385, 16, "#f4efe2") + line(1255, 385, 1255, 372, INK, 3) + line(1255, 385, 1266, 388, INK, 3)
    b += "".join(circ(1340 + i * 40, 396, 12, c) + path(f"M{1340 + i * 40 - 14} 410 L{1340 + i * 40 + 14} 410 L{1340 + i * 40} 372 Z", c) for i, c in enumerate(("#c85a7a", "#5a8ac8")))
    for x in (130, 520):
        b += line(x, 260, x, 300, GOLD, 6) + path(f"M{x-40} 300 Q{x} 340 {x+40} 300", "none", GOLD, 6) + rect(x - 40, 254, 8, 30, "#f4efe2") + rect(x + 32, 254, 8, 30, "#f4efe2") + glow(x - 36, 250, 70, "#ffd27a", .5) + glow(x + 36, 250, 70, "#ffd27a", .5)
    b += bizyukina(800, 850, 1.15, 1, arm=[(70, -10), (44, -80)], arm2=[(-60, -10), (-40, -80)], tilt=-8)
    return b


def song_school():
    b = b7_bare_room()
    b += glow(700, 400, 600, "#ffe8b0", .2)
    cols = ["#7a6a5a", "#6a5040", "#8a6a50", "#5a6a5a", "#7a5a5a", "#6a5a6a", "#8a7a5a"]
    hairs = ["#5a3a22", "#c8a060", "#2a1a12", "#8a5a30", "#3a2a1a", "#d8b878", "#4a3a2a"]
    xs = [690, 790, 890, 990, 1090, 1190, 1290]
    for i, x in enumerate(xs):
        b += b7_kid(x, 790, 1.55, cols[i], hairs[i], -1 if i % 2 else 1, 0)
    b += b7_ermoshka(1430, 790, 1.0, -1, arm=[(34, 40), (14, -30)])
    b += rect(640, 700, 860, 36, "#4a2e1c", 4) + rect(660, 736, 16, 110, "#3a2418") + rect(1470, 736, 16, 110, "#3a2418") + rect(940, 736, 16, 110, "#3a2418")
    b += bizyukina(380, 850, 1.1, 1, arm=[(50, 20), (96, -76)], arm2=[(10, 50), (14, 96)])
    b += line(482, 530, 520, 430, "#8a6a3a", 7)
    return b


# ---------------------------------------------------------------- II.7
def guests_arrive():
    b = sky("day") + hill(520, "#7a8a6a", 4, 20) + vgrad(0, 540, W, 360, "#b8a47a", "#8a7650")
    b += tree(150, 640, 420, seed=3) + tree(1500, 600, 380, seed=5)
    b += house(1160, 720, 1.4, wall_="#d6d2a8", roof="#4a6a4a") + rect(1000, 650, 120, 70, "#8a6a44") + rect(990, 640, 140, 14, "#6a4a30")
    b += g(head(0, 0, "#6a4a32", "short") + rect(-14, 22, 28, 26, "#8a2a3a", 4) + rect(-24, 40, 50, 18, "#efe9dc", 3), 1204, 626, .75)
    b += tarantass(210, 740, .72, 1) + g(horse(0, 0, 1, 1, "#6a3c24"), 540, 740, .55) + g(horse(0, 0, 1, 1, "#3a2a22"), 640, 720, .5)
    b += b7_ermoshka(1060, 870, 1.0, 1)
    b += b7_term(640, 880, 1.18, 1, cap=True, tilt=8) + b7_borno(930, 880, .82, 1, cap=True)
    return b


def window_dummy():
    return ""


# ---------------------------------------------------------------- II.8
def vase_falls():
    b = wallroom("#9a8e70", "#8a7e60", lit=True, night=False, seed=13, rugcol="#5a2a3c", curtain="#6a3040", wx=140)
    b += ell(360, 440, 40, 36, "#9a4a2a", op(.0))
    b += g(rect(-26, -4, 52, 44, "#a8502a", 6) + rect(-30, -14, 60, 14, "#b8602a", 4) + path("M-20 -14 C-34 -50 -8 -66 0 -40 C10 -66 36 -50 20 -14 Z", "#3a7a3a"), 330, 410, 1.0, 1, 'transform-origin="330 410"')
    b += "".join(circ(300 + i * 14, 470 + (i * 37) % 60, 5, "#4a3020", op(.8)) for i in range(7))
    b += chair(520, 820, 1.2) + bizyukina(560, 820, 1.0, 1, sit=True, arm=[(50, 30), (110, 8)], arm2=[(-24, 40), (-70, 14)], tilt=6)
    b += rect(1250, 250, 220, 390, "#3a2a1c", 4) + rect(1264, 266, 192, 374, "#c8b890")
    b += b7_term(960, 850, 1.18, -1, arm=[(60, 24), (120, 60)])
    b += b7_borno(1330, 850, .85, -1, cap=False)
    b += g(table(0, 0, 200, 90, "#7a5a3a"), 360, 700, .7)
    return b


def peas_urchins():
    b = b7_room_light(14, False, 1160, "#a89a76", "#98906c", "#6e2a2c", "#7a3a3a", False)
    b += sofa(250, 740, 330, "#5a2e34") + b7_borno(250, 760, .85, 1, cap=False)
    b += bizyukina(520, 860, 1.0, 1, arm=[(30, 40), (60, 30)])
    b += b7_term(840, 870, 1.18, 1, arm=[(60, 36), (118, 6)], tilt=6)
    b += b7_kid(1040, 830, 1.9, "#7a6a5a", "#5a3a22", -1, -10)
    b += b7_kid(1210, 840, 1.6, "#6a5040", "#c8a060", -1, 0) + b7_kid(1330, 840, 1.5, "#5a6a5a", "#2a1a12", -1, 0) + b7_kid(1440, 850, 1.5, "#8a6a50", "#8a5a30", -1, 0)
    b += b7_ermoshka(1180, 740, .9, -1)
    return b


def lecture():
    b = b7_room_light(15, False, 1160, "#a89a76", "#98906c", "#6e2a2c", "#7a3a3a", False)
    b += sofa(1180, 740, 340, "#5a2e34") + b7_borno(1190, 770, .85, -1, cap=False, tilt=14)
    b += chair(830, 840, 1.1, flip=-1) + bizyukina(790, 850, 1.0, -1, sit=True, arm=[(30, 40), (46, 6)], tilt=-4)
    b += b7_term(420, 870, 1.18, 1, arm=[(70, 20), (96, -64)], arm2=[(30, 56), (50, 112)], tilt=-4)
    b += b7_ermoshka(1480, 860, .9, -1)
    return b


def lovesick():
    b = b7_room_light(16, False, 1180, "#a89a76", "#98906c", "#6e2a2c", "#7a3a3a", False)
    b += rect(150, 250, 210, 390, "#3a2a1c", 4) + rect(164, 264, 182, 376, "#e8c880") + glow(255, 440, 300, "#ffd88a", .4)
    b += b7_term(256, 640, .62, 1, coat="#3a2a20", cap=False)
    b += sofa(800, 740, 460, "#5a2e34") + bizyukina(790, 790, 1.15, 1, sit=True, arm=[(14, 46), (8, 20)], arm2=[(4, 26), (14, 4)], tilt=-14)
    b += "".join(circ(560 + i * 90, 300 + (i * 61) % 120, 6, "#c0303c", op(.5)) for i in range(8))
    return b


# ---------------------------------------------------------------- Haiku scenes (no people)
def _hf(n):
    return getattr(HK, n)


SCENES_7 = [
    ("II.4", 1, "701_dwarf_tells", dwarf_tells),
    ("II.4", 8, "702_orangery_rock", orangery_rock),
    ("II.4", 17, "703_emperor_hand", emperor_hand),
    ("II.4", 32, "704_ladies_bargain", ladies_bargain),
    ("II.4", 35, "705_bear_costumes", bear_costumes),
    ("II.4", 40, "706_petrovka_carriage", petrovka_carriage),
    ("II.5", 11, "707_prayer_table", (HK.prayer_table if HK else None)),
    ("II.5", 24, "708_finger_count", finger_count),
    ("II.5", 51, "709_dwarf_on_palm", dwarf_on_palm),
    ("II.5", 64, "710_old_church", (HK.old_church if HK else None)),
    ("II.5", 72, "711_dust_on_hill", (HK.dust_on_hill if HK else None)),
    ("II.5", 97, "712_camellias", camellias),
    ("II.6", 1, "713_bizyukin_house", (HK.bizyukin_house if HK else None)),
    ("II.6", 2, "714_parlor_despair", parlor_despair),
    ("II.6", 4, "715_stripped_study", (HK.stripped_study if HK else None)),
    ("II.6", 41, "716_song_school", song_school),
    ("II.7", 1, "717_guests_arrive", guests_arrive),
    ("II.8", 1, "718_vase_falls", vase_falls),
    ("II.8", 16, "719_peas_urchins", peas_urchins),
    ("II.8", 28, "720_lecture", lecture),
    ("II.8", 45, "721_lovesick", lovesick),
]
if HK is None:
    SCENES_7 = [s for s in SCENES_7 if s[3] is not None]

PART_ART_7 = {"II.4": "701_dwarf_tells", "II.5": "708_finger_count", "II.6": "714_parlor_despair", "II.7": "717_guests_arrive", "II.8": "718_vase_falls"}

FIGURES_7 = [
    {"part": "II.4", "after": 8, "art": "702_orangery_rock", "caption": "The dwarf on the artificial rock under the Chinese palm, as the Emperor walks toward him", "caption_ru": "Карлик на искусственной скале под пальмой; к нему идёт государь"},
    {"part": "II.4", "after": 35, "art": "705_bear_costumes", "caption": "The two dwarfs wrestle in bear suits while their mistresses drink coffee", "caption_ru": "Карлики в медвежьих платьицах борются на ковре, пока госпожи пьют кофе"},
    {"part": "II.5", "after": 52, "art": "709_dwarf_on_palm", "caption": "Akhilla lifts Nikolai Afanasyevich on his palm", "caption_ru": "Ахилла сажает Николая Афанасьевича на ладонь"},
    {"part": "II.6", "after": 53, "art": "716_song_school", "caption": "Bizyukina teaches the street boys a song", "caption_ru": "Бизюкина учит уличных мальчишек песне"},
    {"part": "II.8", "after": 29, "art": "720_lecture", "caption": "Termosesov explains to the stunned hostess what is to be done", "caption_ru": "Термосесов объясняет оторопевшей хозяйке, что к чему"},
]

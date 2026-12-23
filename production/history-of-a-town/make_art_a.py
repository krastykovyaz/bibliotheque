#!/usr/bin/env python3
"""Pictures 01-06 (with figures 05b, 06b) and both covers of The History of a Town."""
import json, math, os, sys
sys.dont_write_bytecode = True
os.chdir(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ".")
import artlib
from artlib import *
from props import *

COATS = ["#8a4a3a", "#4a5a6a", "#6a6a3a", "#7a5a3a", "#5a3a5a", "#3a5a4a", "#9a7a4a"]
DRESS = ["#a8484a", "#4f6f9c", "#c08a3a", "#5a7a4a", "#8a4a6a"]
GREEN = "#2e4a38"
WOOD = "#4a2e1c"


def desk(x, y, w=520, top="#4a2e1c"):
    """y = the top surface; a bare desk (props.desk has a stray pen)."""
    return rect(x - w / 2, y, w, 22, top, 4) + rect(x - w / 2 + 20, y + 22, 26, 150, top) + rect(x + w / 2 - 46, y + 22, 26, 150, top) + rect(x - w / 2 + 46, y + 22, w - 92, 60, "#3a2216")


# ---------------------------------------------------------------- hats and figures
def tricorn(x, y, s=1.0, col="#1c1820"):
    return g(path("M-46 -6 C-30 -16 -26 -46 2 -44 C28 -46 32 -18 50 -10 C24 -2 -22 0 -46 -6 Z", col) + path("M-46 -6 C-20 -14 24 -16 50 -10", "none", GOLD, 4) + circ(14, -24, 6, "#c4503c"), x, y, s)


def peasant_hat(x, y, col="#5a4432"):
    return path(f"M{x-28} {y-16} L{x-22} {y-58} L{x+22} {y-58} L{x+28} {y-16} Z", col) + rect(x - 33, y - 24, 66, 12, "#3a2a20", 6)


def head_at(x, y, s, flip, tall=1.0, sit=False):
    hip = -100 if sit else -140 * tall
    return x + 6 * s * flip, y + (hip - 122 * tall - 40) * s


def epaulettes(sh):
    b = ""
    for dx in (-30, 30):
        b += ell(dx, sh + 4, 20, 8, GOLD) + "".join(line(dx + k, sh + 8, dx + k, sh + 24, GOLD, 3) for k in (-14, -7, 0, 7, 14))
    return b


def officer(x, y, s=1.0, flip=1, coat=GREEN, hat=True, hair=BROWN, moust=None, arm=None, arm2=None, wide=1.0, tall=1.0, tilt=0):
    sh = -262 * tall
    b = man(0, 0, 1, 1, coat, "#e4dccb", hair, "short", moust=moust, arm=arm, arm2=arm2, wide=wide, tall=tall, tilt=tilt)
    b += rect(-30, -38, 22, 34, INK, 5) + rect(12, -38, 22, 34, INK, 5) + epaulettes(sh)
    b += "".join(circ(24, sh + 40 + i * 20, 4, GOLD) for i in range(4)) + rect(-38, -150 * tall, 74, 12, GOLD)
    if hat:
        b += tricorn(6, sh - 56)
    return g(b, x, y, s, flip)


def soldier(x, y, s=1.0, flip=1, coat="#2f4a6a"):
    b = line(30, -10, 30, -390, "#5a3a24", 9) + path("M30 -432 L40 -392 L20 -392 Z", "#b8bcc4")
    b += officer(0, 0, 1, 1, coat, arm=[(18, 60), (32, 90)], moust="#2a1c16")
    return g(b, x, y, s, flip)


def muzhik(x, y, s=1.0, flip=1, k=0, hat=True, arm=None, arm2=None, beard=True):
    hairs = [BROWN, "#8a5a30", GREY, DARK, FAIR]
    h = hairs[k % 5]
    b = man(0, 0, 1, 1, COATS[k % len(COATS)], "#3a2c28", h, "short", beard=(h, 56 + 8 * (k % 3)) if beard else None, arm=arm, arm2=arm2, wide=1.0 + .1 * (k % 3))
    b += rect(-38, -150, 72, 11, ["#c4503c", "#d9a23a", "#e4dccb"][k % 3])
    if hat:
        b += peasant_hat(6, -302, ["#5a4432", "#4a4a52", "#6a3a2a"][k % 3])
    return g(b, x, y, s, flip)


def baba(x, y, s=1.0, flip=1, k=0, arm=None, arm2=None):
    return woman(x, y, s, flip, DRESS[k % 5], ["#c4503c", "#e4dccb", "#d9a23a", "#4f6f9c"][k % 4], "scarf", arm=arm, arm2=arm2)


UP = [(46, -10), (50, -86)]
UP2 = [(-44, 2), (-56, -74)]
FWD = [(52, 30), (108, 14)]


def crowd(y, x0, x1, n, s, seed, look=1, raise_=.35, jit=14):
    r = R(seed)
    out = []
    for i in range(n):
        x = x0 + (x1 - x0) * i / max(1, n - 1) + r.uniform(-22, 22)
        k = r.randrange(20)
        yy = y + r.uniform(-jit, jit)
        a = UP if r.random() < raise_ else None
        fl = look(x) if callable(look) else look
        if r.random() < .34:
            out.append((yy, baba(x, yy, s * 1.02, fl, k, arm=a)))
        else:
            out.append((yy, muzhik(x, yy, s, fl, k, hat=r.random() < .6, arm=a, beard=r.random() < .75)))
    return "".join(b for _, b in sorted(out, key=lambda t: t[0]))


# ---------------------------------------------------------------- town
def bell_tower(x, base, s=1.0, wall_="#ece3cc"):
    b = rect(-120, -250, 240, 250, wall_) + rect(-134, -264, 268, 18, "#c4b490")
    b += path("M-40 0 L-40 -90 Q0 -140 40 -90 L40 0 Z", "#4a3024")
    b += rect(-92, -450, 184, 188, wall_) + rect(-106, -466, 212, 18, "#c4b490")
    b += path("M-46 -290 L-46 -390 Q0 -446 46 -390 L46 -290 Z", "#3a2c3a") + path("M-22 -386 C-24 -360 -26 -340 -34 -326 L34 -326 C26 -340 24 -360 22 -386 Q0 -404 -22 -386 Z", "#b58a42") + circ(0, -320, 7, "#8a6a28")
    b += rect(-64, -580, 128, 116, wall_) + circ(0, -522, 34, "#f6f1e4") + line(0, -522, 0, -548, INK, 5) + line(0, -522, 18, -514, INK, 5) + rect(-76, -594, 152, 16, "#c4b490")
    b += path("M-70 -592 C-86 -660 -30 -670 -10 -700 L10 -700 C30 -670 86 -660 70 -592 Z", "#4a7a64") + rect(-6, -790, 12, 92, GOLD) + circ(0, -712, 14, GOLD) + line(-20, -766, 20, -766, GOLD, 8)
    b += "".join(rect(dx, -250, 14, 250, "#d8ccb0") for dx in (-112, 98))
    return g(b, x, base, s)


def izba(x, base, s=1.0, col="#8a6644", roof="#5a4a3a", lit=False):
    b = rect(-100, -130, 200, 130, col) + "".join(line(-100, -130 + i * 22, 100, -130 + i * 22, "#00000040", 3) for i in range(1, 6))
    b += path("M-122 -124 L0 -220 L122 -124 Z", roof) + path("M-70 -128 L0 -184 L70 -128 Z", col)
    for dx in (-72, -12, 48):
        b += rect(dx - 4, -100, 34, 46, "#e4dccb") + rect(dx, -96, 26, 38, "#ffc873" if lit else "#3a3444") + line(dx + 13, -96, dx + 13, -58, "#e4dccb", 3)
    b += rect(-14, -170, 28, 26, "#3a3444")
    return g(b, x, base, s)


def sentry(x, base, s=1.0):
    b = rect(-46, -220, 92, 220, "#efe6d2")
    for i in range(6):
        b += path(f"M-46 {-200+i*40} L46 {-240+i*40} L46 {-220+i*40} L-46 {-180+i*40} Z", INK)
    b += rect(-28, -180, 56, 180, "#2a1c16") + path("M-60 -216 L0 -268 L60 -216 Z", "#6a2a2c")
    return g(b, x, base, s)


def sky_ground(sky, ground, hy=560, seed=5, hill_col="#7a8a62"):
    return vgrad(0, 0, W, hy + 40, *sky) + hill(hy - 40, hill_col, seed, 22) + vgrad(0, hy, W, H - hy, *ground)


def cloud(x, y, s=1.0, col="#f4efe2", o=.8):
    return g(ell(0, 0, 90, 26, col) + ell(-30, -16, 44, 28, col) + ell(28, -22, 50, 32, col), x, y, s, 1, op(o))


def papers(x, y, s=1.0, n=7, seed=1):
    """A tied bundle of old notebooks; (x, y) = bottom middle."""
    r = R(seed)
    b = ""
    for i in range(n):
        dx = r.uniform(-10, 10)
        b += rect(-70 + dx, -18 - i * 17, 140, 17, r.choice(["#d9c9a0", "#c8b488", "#e8dcc0", "#b89a70"]), 3) + line(-62 + dx, -9 - i * 17, 60 + dx, -9 - i * 17, "#8a744e", 2, op(.6))
    top = -n * 17 - 1
    b += rect(-10, top, 12, n * 17 + 1, "#8a3a30") + path(f"M-4 {top} q-30 -26 -34 -6 q8 10 34 6 q26 -26 34 -8 q-6 12 -34 8", "none", "#8a3a30", 5)
    return g(b, x, y, s)


def loose_sheet(x, y, a=0, s=1.0):
    return f'<g transform="translate({x} {y}) rotate({a}) scale({s})">' + rect(-30, -20, 60, 42, "#e8dcc0", 2) + "".join(line(-22, -10 + i * 9, 20, -10 + i * 9, "#7a6448", 2) for i in range(4)) + "</g>"


# ---------------------------------------------------------------- pictures
def p01():
    b = wall("#6e6250", "#605444", "#33241a", 660)
    b += window(1150, 90, 260, 320, ("#b0bcc0", "#e0dccc"), rain=False, curtain=None, garden=False)
    b += path("M1150 90 L1410 90 L900 900 L520 900 Z", "#ffe6b0", e=op(.09))
    r = R(11)
    for sx in (60, 340):
        b += rect(sx, 120, 250, 540, "#3a2216", 4)
        for k in range(4):
            yy = 250 + k * 134
            b += rect(sx + 8, yy, 234, 12, "#24160e")
            for cx in (sx + 66, sx + 180):
                b += papers(cx, yy, .7 + r.uniform(-.05, .08), r.randrange(4, 8), r.randrange(99))
    b += chair(720, 800, 1.45)
    b += man(736, 800, 1.5, 1, "#3a4a6a", "#2a2630", "#4a3020", "short", moust="#4a3020", sit=True, arm=[(30, 58), (90, 66)], arm2=[(40, 52), (96, 52)], tilt=9)
    b += desk(1010, 610, 560)
    b += loose_sheet(890, 590, -8, 1.3) + papers(1190, 604, .9, 9, 3) + papers(1080, 604, .7, 4, 8) + candle(960, 604, 1.3)
    b += papers(150, 860, 1.25, 8, 4) + papers(350, 840, 1.0, 5, 9) + papers(1440, 850, 1.35, 10, 2) + papers(1300, 880, 1.0, 5, 12)
    for x, y, a in ((480, 830, 20), (560, 870, -15), (1160, 860, 40), (290, 880, -30)):
        b += loose_sheet(x, y, a, 1.1)
    b += "".join(path(f"M1600 0 Q{1500-i*20} {20+i*30} {1600-i*50} {i*50}", "none", "#e8e0d0", 2, op(.35)) for i in range(1, 4))
    return b


def p02():
    b = wall("#3a3040", "#342a3a", "#241814", 660)
    b += window(1080, 100, 300, 340, ("#141c38", "#2e3a5c"), rain=False, curtain="#4a2430", garden=False)
    b += circ(1300, 180, 34, "#f0e8c8") + bell_tower(1170, 440, .36, "#4a4660")
    b += "".join(circ(x, y, 3, "#f4efe2") for x, y in ((1110, 150), (1180, 130), (1350, 260), (1260, 120)))
    b += icons(200, 260, 1.25) + bookshelf(420, 660)
    b += glow(820, 520, 620, "#ffb860", .42)
    b += chair(640, 820, 1.55)
    quill_arm = [(34, 56), (100, 50)]
    b += man(654, 820, 1.6, 1, "#5a4a32", "#2a241c", GREY, "bald", beard=(GREY, 44), sit=True, arm=quill_arm, arm2=[(30, 66), (84, 70)], tilt=12)
    b += desk(960, 624, 600)
    hx, hy = 654 + 100 * 1.6, 820 + (-222 + 50) * 1.6
    b += path(f"M{hx-4:.0f} {hy+26:.0f} L{hx+22:.0f} {hy-60:.0f} C{hx+50:.0f} {hy-130:.0f} {hx+84:.0f} {hy-130:.0f} {hx+74:.0f} {hy-150:.0f} C{hx+20:.0f} {hy-140:.0f} {hx:.0f} {hy-80:.0f} {hx+12:.0f} {hy-54:.0f} Z", "#f4efe2")
    b += line(hx - 6, hy + 30, hx + 20, hy - 60, "#c8b488", 4)
    b += candle(1020, 618, 2.0) + papers(1190, 618, .85, 7, 5) + ell(920, 608, 26, 9, INK) + rect(896, 584, 48, 26, "#2a2a3a", 8)
    b += papers(1330, 850, 1.2, 9, 6) + loose_sheet(540, 860, -20, 1.2) + loose_sheet(1120, 870, 25, 1.1)
    # the cat asleep
    b += ell(250, 822, 90, 44, "#5a4a44") + circ(316, 806, 34, "#5a4a44") + path("M290 790 L292 756 L312 776 Z M322 774 L346 758 L344 794 Z", "#5a4a44") + path("M306 806 q8 6 16 0 M330 806 q8 6 14 -2", "none", INK, 3) + path("M170 830 q-20 40 90 34", "none", "#5a4a44", 20)
    return b


def p03():
    b = sky_ground(("#9ac0dc", "#f0e4c4"), ("#8a9a56", "#4a5030"), 540, 21)
    b += circ(1340, 130, 60, "#f8e090") + cloud(330, 140, 1.1) + cloud(900, 90, .8)
    b += "".join(tree(x, 560, h, seed=30 + i) for i, (x, h) in enumerate(((90, 300), (620, 180), (700, 210), (780, 170), (1520, 330))))
    b += path("M0 800 C400 720 900 700 1600 610 L1600 720 C1100 800 600 860 100 900 L0 900 Z", "#b09a6c")
    # the calf on the roof of the bathhouse
    b += izba(270, 610, 1.05, "#7a5434") + rect(206, 388, 150, 16, "#5a4a3a", 6) + rect(262, 396, 16, 16, "#5a4a3a")
    b += g(ell(0, -44, 56, 28, "#b06a3a") + ell(-14, -46, 20, 14, "#efe6d2") + "".join(rect(a, -26, 11, 30, "#b06a3a", 4) for a in (-40, -18, 14, 34)) + circ(58, -70, 24, "#b06a3a") + ell(72, -62, 16, 12, "#e8c0a0") + circ(62, -76, 3.5, INK) + path("M46 -92 l-8 -18 M66 -92 l10 -18", "none", "#e8dcc0", 7), 290, 392, 1.0)
    b += man(150, 605, .5, 1, "#8a4a3a", arm=FWD, arm2=FWD)
    # marsh with the gingerbread prince-to-be far off
    b += ell(890, 648, 210, 40, "#5a7a70") + ell(875, 654, 150, 23, "#6a8a7a")
    b += "".join(line(x, 660, x + 8, 596, "#4a5a30", 5) + ell(x + 8, 598, 6, 16, "#6a4a2a") for x in (710, 740, 1030, 1060))
    b += man(900, 642, .62, -1, "#9a3a5a", sit=True, seat="#c79a4a", wide=1.5, hair=FAIR, arm=[(30, 30), (44, -10)]) + rect(856, 482, 22, 28, "#a8641c", 3)
    # the quest
    b += muzhik(180, 830, .95, 1, 0, arm=FWD)
    b += muzhik(330, 862, 1.04, 1, 4, hat=False, arm=[(40, -20), (26, -70)])
    # two quarrelling, heads bunged together
    b += f'<g transform="rotate(11 500 820)">{muzhik(500, 820, .98, 1, 1, hat=False, arm=[(40, 40), (86, 44)])}</g>'
    b += f'<g transform="rotate(-11 720 820)">{muzhik(720, 820, .98, -1, 2, hat=False, arm=[(40, 40), (86, 44)])}</g>'
    b += "".join(path(f"M{610+dx} {480+dy} l8 18 l18 6 l-16 10 l-2 18 l-12 -14 l-18 4 l10 -16 l-8 -16 l18 6 Z", "#ffd04a") for dx, dy in ((-28, -10), (30, -30)))
    # porridge in a sack
    b += path("M800 850 C770 780 820 750 830 730 L880 730 C892 752 940 790 906 850 Z", "#b89a6a") + ell(855, 730, 40, 14, "#efe0a8") + ell(846, 722, 22, 12, "#efe0a8") + line(866, 724, 918, 660, "#8a6a40", 9)
    b += muzhik(980, 850, 1.0, -1, 3, arm=FWD)
    b += baba(1110, 815, .95, 1, 2, arm=UP)
    b += muzhik(1230, 862, 1.04, 1, 5, arm=[(30, 10), (70, -50)])
    b += line(1300, 862, 1310, 450, "#6a4a2a", 10) + path("M1310 452 C1360 430 1400 480 1456 456 L1446 530 C1400 552 1360 506 1308 530 Z", "#c4503c") + circ(1378, 490, 22, "#e8c060")
    b += muzhik(1450, 840, .96, 1, 6, hat=False, arm=UP, arm2=UP2)
    # the flung caps
    for x, y, a in ((420, 330, -30), (640, 270, 20), (940, 340, 40), (1120, 260, -15)):
        b += f'<g transform="rotate({a} {x} {y})">{peasant_hat(x, y + 36, "#5a4432")}</g>'
    b += dog(620, 885, .9) + tufts(33, 860, 900, 40, "#5a6a30")
    return b


# front-facing busts: origin = middle of the bottom edge of the canvas
def bust(coat, shoulder=110, face_rx=52, face_ry=64, neck=True, cy=-190, skin=SKIN):
    b = path(f"M{-shoulder} 0 C{-shoulder} -80 {-shoulder*.6:.0f} -112 0 -116 C{shoulder*.6:.0f} -112 {shoulder} -80 {shoulder} 0 Z", coat)
    b += path("M-20 -114 L20 -114 L0 -50 Z", "#efe9dc")
    if neck:
        b += rect(-18, cy + face_ry - 20, 36, 40, SKIN2)
    for dx in (-1, 1):
        ex = dx * shoulder * .72
        b += ell(ex, -78, 30, 12, GOLD) + "".join(line(ex + k, -72, ex + k + dx * 3, -46, GOLD, 4) for k in (-20, -10, 0, 10, 20))
    b += ell(0, cy, face_rx, face_ry, skin) + circ(-face_rx, cy, 11, SKIN2) + circ(face_rx, cy, 11, SKIN2)
    return b


def eyes(cy=-200, dx=20, brow=0, col=INK):
    b = circ(-dx, cy, 6, col) + circ(dx, cy, 6, col)
    b += line(-dx - 14, cy - 18 - brow, -dx + 12, cy - 18 + brow, "#5a3a24", 6) + line(dx - 12, cy - 18 + brow, dx + 14, cy - 18 - brow, "#5a3a24", 6)
    return b


def por_macaroni():
    b = bust("#7a2e3a", 120, 62, 66)
    b += path("M-66 -196 C-90 -290 90 -290 66 -196 C50 -250 -50 -250 -66 -196 Z", "#efe9dc") + "".join(circ(sx * 64, -180 + i * 24, 17, "#efe9dc") for sx in (-1, 1) for i in range(2))
    b += eyes(-196, 22, -5) + ell(0, -176, 13, 17, SKIN2) + path("M-34 -148 C-20 -166 -4 -150 0 -156 C4 -150 20 -166 34 -148 C20 -156 8 -142 0 -148 C-8 -142 -20 -156 -34 -148 Z", "#4a2a18") + path("M-20 -140 Q0 -122 20 -140", "none", "#8a3a30", 5)
    b += ell(62, -34, 44, 14, "#dfe3ea") + "".join(path(f"M{34+i*9} -40 q{-14+i*3} -30 4 -44 q14 -14 2 -30", "none", "#f0d060", 5) for i in range(7)) + line(88, -36, 100, -116, "#b8bcc4", 6)
    return b


def por_tall():
    b = bust("#2f4a6a", 70, 34, 88, cy=-228)
    b += eyes(-250, 14, 3) + path("M-4 -240 L-10 -196 L8 -196 Z", SKIN2)
    b += path("M-52 -160 C-30 -196 -8 -182 0 -176 C8 -182 30 -196 52 -160 C30 -174 14 -164 0 -164 C-14 -164 -30 -174 -52 -160 Z", "#2a1c16") + line(-12, -154, 12, -154, "#8a3a30", 4)
    b += rect(-38, -380, 76, 84, INK, 8) + path("M-30 -300 L0 -350 L30 -300 Z", GOLD) + rect(-44, -304, 88, 12, GOLD, 4) + ell(0, -388, 14, 22, "#c4503c")
    return b


def por_organ():
    """The governor with a casket for a head: a music box, lid open."""
    b = bust(GREEN, 116, 1, 1, neck=False, skin=GREEN)
    b += rect(-16, -132, 32, 24, "#2a1c16")
    b += path("M-78 -250 L-62 -306 L62 -306 L78 -250 Z", "#5a3420") + path("M-66 -254 L-54 -296 L54 -296 L66 -254 Z", "#7a2c34")
    b += rect(-78, -252, 156, 124, "#6a3e22", 10) + rect(-66, -240, 132, 100, "#2a1a14", 6)
    b += rect(-52, -214, 104, 42, "#c79a4a", 18) + "".join(circ(-42 + (i * 17) % 90, -206 + (i * 11) % 28, 3, "#5a3a10") for i in range(18))
    b += "".join(line(-48 + i * 9, -170, -48 + i * 9, -146 - i % 3 * 5, "#d8d8e0", 4) for i in range(12))
    b += line(78, -190, 104, -190, "#b58a42", 9) + line(104, -190, 104, -164, "#b58a42", 9) + circ(104, -158, 10, "#5a3420")
    b += "".join(g(ell(0, 0, 10, 8, GOLD) + line(9, 0, 9, -34, GOLD, 4) + path("M9 -34 q18 6 12 20", "none", GOLD, 4), x, y, .8) for x, y in ((-92, -300), (86, -320)))
    return b


def por_frenchman():
    b = bust("#5a7a9a", 96, 46, 60, cy=-186)
    b += path("M-56 -186 C-80 -290 -30 -300 0 -272 C30 -310 84 -270 56 -186 C50 -244 20 -250 0 -236 C-22 -252 -50 -240 -56 -186 Z", "#e2b45c")
    b += path("M-34 -198 q12 -12 24 0 M10 -198 q12 -12 24 0", "none", INK, 5) + circ(-30, -168, 11, "#e08a80", op(.7)) + circ(30, -168, 11, "#e08a80", op(.7))
    b += path("M-2 -192 L-6 -170 L8 -170 Z", SKIN2) + path("M-22 -156 Q0 -132 24 -158 Z", "#8a3a30")
    b += path("M0 -112 L-42 -132 L-38 -92 Z M0 -112 L42 -132 L38 -92 Z", "#e07a8a") + circ(0, -112, 11, "#c4503c")
    b += line(-70, -30, -96, -120, "#4a6a30", 6) + "".join(circ(-96 + 15 * math.cos(a), -130 + 15 * math.sin(a), 11, "#f4efe2") for a in (0, 1.26, 2.5, 3.8, 5.0)) + circ(-96, -130, 9, "#f0c040")
    return b


def por_tiny():
    b = g(bust("#6a5a3a", 74, 40, 46, cy=-156), 0, 0, .82)
    b += path("M-34 -150 C-30 -184 30 -184 34 -150 C14 -164 -14 -164 -34 -150 Z", GREY)
    b += circ(-13, -130, 4, INK) + circ(13, -130, 4, INK) + circ(-13, -130, 13, "none", 'stroke="#3a2a20" stroke-width="3"') + circ(13, -130, 13, "none", 'stroke="#3a2a20" stroke-width="3"') + line(-1, -130, 1, -130, "#3a2a20", 3)
    b += ell(0, -114, 6, 8, SKIN2) + path("M-9 -100 q9 -6 18 0", "none", "#8a3a30", 4)
    b += rect(-70, -34, 140, 34, "#4a3024", 4) + rect(-56, -54, 112, 20, "#e8dcc0", 3) + line(-44, -44, 44, -44, "#7a6448", 3)
    return b


def por_gloomy():
    b = bust("#4a4a52", 126, 58, 66, cy=-184)
    b += path("M-60 -200 C-62 -262 62 -262 60 -200 L58 -222 C30 -230 -30 -230 -58 -222 Z", "#2a2420")
    b += rect(-48, -214, 96, 14, "#3a2820", 6) + circ(-20, -192, 5, INK) + circ(20, -192, 5, INK) + path("M-6 -190 L-12 -156 L12 -156 Z", SKIN2) + line(-26, -138, 26, -138, "#5a2a24", 6)
    b += ell(0, -122, 34, 10, "#8a6a60", op(.45))
    return b


def p04():
    b = wall("#5e3a44", "#523240", "#33211a", 690, 4)
    b += rect(0, 40, W, 14, GOLD, 0, op(.7))
    pics = [(170, por_macaroni), (430, por_tall), (690, por_organ), (940, por_frenchman), (1180, por_tiny), (1420, por_gloomy)]
    sizes = [(230, 320, 190), (180, 420, 110), (240, 340, 170), (220, 310, 200), (190, 250, 250), (230, 330, 180)]
    bg = ["#4a5a50", "#6a7488", "#5a4a60", "#8a9aa0", "#4a5a50", "#5a5048"]
    for (cx, fn), (w, h, y), col in zip(pics, sizes, bg):
        artlib._ids[0] += 1
        cid = f"clip{artlib._ids[0]}"
        b += line(cx - 50, y, cx, 48, "#2a1a14", 3) + line(cx + 50, y, cx, 48, "#2a1a14", 3)
        b += rect(cx - w / 2 - 6, y - 6, w + 16, h + 16, "#00000055", 6) + rect(cx - w / 2, y, w, h, GOLD, 6) + rect(cx - w / 2 + 8, y + 8, w - 16, h - 16, "#8a6a2a", 3)
        b += f'<clipPath id="{cid}"><rect x="{cx-w/2+16:.0f}" y="{y+16}" width="{w-32}" height="{h-32}"/></clipPath>'
        k = {por_tall: .9, por_tiny: .95, por_organ: .9, por_gloomy: .88, por_macaroni: .85, por_frenchman: .82}[fn]
        b += f'<g clip-path="url(#{cid})">' + rect(cx - w / 2 + 16, y + 16, w - 32, h - 32, col) + g(fn(), cx, y + h - 16, k) + "</g>"
        b += rect(cx - 36, y + h + 22, 72, 18, "#c79a4a", 3)
        b += circ(cx, y, 9, GOLD)
    b += "".join(candle(x, 660, 1.3) for x in (560, 1060))
    b += "".join(rect(x - 60, 660, 120, 14, WOOD, 4) + rect(x - 8, 674, 16, 130, WOOD) + ell(x, 806, 48, 10, WOOD) for x in (560, 1060))
    b += rug(800, 850, 640, "#6e2a2c")
    b += chair(170, 850, 1.1) + sentry(1500, 860, .9)
    b += dog(800, 866, 1.0)
    return b


def music_box(x, y, s=1.0):
    """The little organ mechanism on its wooden base; (x, y) = bottom middle."""
    b = rect(-130, -34, 260, 34, "#5a3420", 6) + rect(-118, -40, 236, 8, "#7a4a2a")
    b += rect(-100, -104, 16, 70, "#8a6a2a") + rect(70, -104, 16, 70, "#8a6a2a")
    b += rect(-90, -112, 166, 56, "#d9a850", 24) + "".join(circ(-76 + (i * 29) % 140, -102 + (i * 17) % 38, 3.5, "#6a4a10") for i in range(30))
    b += "".join(line(-76 + i * 12, -40, -76 + i * 12, -62 - (i % 4) * 3, "#e0e4ec", 6) for i in range(13))
    b += line(86, -84, 120, -84, "#b58a42", 8) + line(120, -84, 120, -124, "#b58a42", 8) + circ(120, -130, 11, "#3a2216")
    b += circ(-104, -86, 24, "#b58a42") + "".join(line(-104, -86, -104 + 32 * math.cos(i * math.pi / 5), -86 + 32 * math.sin(i * math.pi / 5), "#b58a42", 6) for i in range(10)) + circ(-104, -86, 9, "#5a3a10")
    return g(b, x, y, s)


def casket(x, y, s=1.0):
    """The head-case: a round-topped padded box, closed, on a napkin."""
    b = path("M-110 4 L110 4 L132 26 L-132 26 Z", "#efe9dc")
    b += rect(-84, -110, 168, 114, "#6a3e22", 14) + path("M-90 -108 C-86 -196 86 -196 90 -108 Z", "#7a4a2a") + rect(-92, -116, 184, 14, GOLD, 5)
    b += rect(-84, -40, 168, 8, GOLD) + rect(-14, -100, 28, 32, GOLD, 4) + circ(0, -88, 5, INK) + path("M0 -88 L0 -76", "none", INK, 4) + circ(0, -182, 10, GOLD)
    return g(b, x, y, s)


def p05():
    b = wall("#38324a", "#322c42", "#221812", 660, 6)
    b += window(110, 90, 270, 320, ("#121a36", "#2a365a"), rain=False, curtain="#3a2438", garden=False) + circ(310, 160, 30, "#f0e8c8") + bell_tower(205, 410, .34, "#3e3a56")
    b += rect(1300, 140, 210, 520, "#4a2e1c", 4) + rect(1316, 156, 178, 504, "#3a2216") + line(1496, 160, 1496, 656, "#ffc873", 5) + circ(1340, 410, 10, GOLD)
    for yy in (200, 420):
        b += rect(1340, yy, 130, 180, "none", 0, f'stroke="#5a3a26" stroke-width="6"')
    # clocks on the wall
    for x, y, rr in ((520, 180, 56), (680, 140, 36), (1130, 200, 48)):
        b += rect(x - rr * .5, y, rr, rr * 2.2, WOOD, 6) + circ(x, y, rr, WOOD) + circ(x, y, rr * .78, "#efe6d2") + line(x, y, x, y - rr * .55, INK, 4) + line(x, y, x + rr * .4, y + rr * .15, INK, 4)
    b += rect(830, 250, 250, 12, "#2a180e") + "".join(circ(x, 236, r, "#b58a42") + circ(x, 236, r * .4, "#3a2216") for x, r in ((865, 14), (905, 22), (960, 12), (1010, 18)))
    b += glow(800, 500, 600, "#ffb860", .4)
    b += chair(500, 830, 1.5)
    b += man(512, 830, 1.55, 1, "#6a5a3a", "#2a241c", "#8a5a30", "short", beard=("#8a5a30", 36), sit=True, arm=[(40, 46), (108, 40)], arm2=[(34, 62), (96, 66)], tilt=12)
    b += desk(920, 640, 720)
    b += music_box(786, 634, .95) + candle(960, 634, 1.7) + casket(1100, 616, 1.05) + tricorn(1240, 636, 1.2)
    # tools: chisel, gimlet, file
    b += line(880, 652, 940, 646, "#c8ccd4", 7) + line(940, 646, 970, 643, "#8a5a30", 12)
    b += line(1000, 656, 1048, 656, "#9aa0ac", 6) + line(1048, 644, 1048, 668, "#8a5a30", 11)
    b += rug(760, 862, 420, "#4a2a34")
    b += path("M180 820 q60 -30 120 0 l-10 50 q-50 20 -100 0 Z", "#8a9ab0") + ell(240, 818, 60, 14, "#6a7a90") + rect(330, 760, 34, 100, "#3a5a48", 10, op(.9)) + rect(340, 732, 14, 32, "#3a5a48", 3)
    return b


def governor(x, y, s, flip, varnished, spot_front):
    b = officer(0, 0, 1, 1, GREEN, hat=True, moust="#3a2418", arm=[(48, 20), (84, -18)], arm2=[(-34, 56), (-10, 100)])
    # the birthmark: on this cheek for one, on the other (hidden, peeping at the far side of the nose) for the double
    b += circ(14, -292, 5.5, "#4a2418") if spot_front else circ(32, -297, 3.5, "#4a2418")
    if varnished:
        b += path("M-6 -318 q-10 16 -4 34", "none", "#fff8e8", 5, op(.85)) + circ(12, -322, 4, "#fff") + path("M24 -310 q6 4 5 10", "none", "#fff", 3)
        b += "".join(path(f"M{px} {py} l4 -12 l4 12 l12 4 l-12 4 l-4 12 l-4 -12 l-12 -4 Z", "#fff6c8") for px, py in ((-56, -320), (54, -360)))
    return g(b, x, y, s, flip)


def droshky(x, y, s=1.0, flip=1):
    b = rect(-110, -130, 200, 40, "#3a2a3a", 16) + path("M-110 -130 q-30 -60 20 -80 l20 74 Z", "#3a2a3a") + line(80, -110, 190, -90, WOOD, 10)
    for wx in (-80, 60):
        b += circ(wx, -52, 52, "none", 'stroke="#2a1a14" stroke-width="11"') + "".join(line(wx, -52, wx + 50 * math.cos(i * math.pi / 4), -52 + 50 * math.sin(i * math.pi / 4), "#6a4a2a", 6) for i in range(8)) + circ(wx, -52, 10, GOLD)
    return g(b, x, y, s, flip)


def p05b():
    b = sky_ground(("#a8bcd0", "#f0dcb8"), ("#9a8a6a", "#4a3c2c"), 540, 44, "#8a9468")
    b += cloud(260, 130) + cloud(1280, 100, .8)
    b += bell_tower(800, 570, .66) + "".join(izba(x, 565, .95, c) for x, c in ((130, "#8a6644"), (380, "#9a7a54"), (1220, "#7a5a3c"), (1470, "#8a6644")))
    b += crowd(660, 80, 520, 6, .72, 51, 1) + crowd(660, 1080, 1520, 6, .72, 52, -1)
    b += crowd(646, 640, 960, 4, .62, 53, lambda x: 1 if x < 800 else -1)
    b += droshky(1420, 800, 1.0, -1) + droshky(180, 800, 1.0, 1)
    b += ell(620, 852, 130, 20, "#000", op(.25)) + ell(980, 852, 130, 20, "#000", op(.25))
    b += governor(615, 850, 1.45, 1, False, True) + governor(985, 850, 1.45, -1, True, False)
    b += crowd(905, 40, 330, 3, 1.0, 54, 1, .6) + crowd(905, 1270, 1560, 3, 1.0, 55, -1, .6)
    return b


def p06():
    b = sky_ground(("#6a7a9c", "#e8b890"), ("#8a7a62", "#3a2e24"), 600, 61, "#6a7458")
    b += cloud(280, 170, 1.3, "#c8b0b8") + cloud(1200, 120, 1.0, "#c8b0b8") + cloud(1420, 260, .7, "#e0c0b8")
    b += "".join(izba(x, y, s, c, lit=False) for x, y, s, c in ((100, 620, 1.0, "#8a6644"), (330, 600, .85, "#9a7a54"), (520, 610, .7, "#7a5a3c"), (1100, 610, .72, "#8a6644"), (1290, 600, .9, "#9a7a54"), (1500, 625, 1.05, "#7a5a3c")))
    b += bell_tower(800, 660, .82)
    b += "".join(bird(x, y, .7, f, "#3a3a44", "#24242c") for x, y, f in ((640, 110, 1), (690, 70, 1), (950, 130, -1), (1010, 80, -1), (600, 200, 1)))
    b += crowd(694, 90, 1510, 19, .58, 62, lambda x: 1 if x < 800 else -1, .4, 8)
    b += crowd(772, 50, 1550, 14, .74, 63, lambda x: 1 if x < 800 else -1, .45)
    b += crowd(895, 60, 560, 5, 1.0, 64, 1, .55) + crowd(895, 1060, 1540, 5, 1.0, 65, -1, .55)
    b += muzhik(800, 884, 1.05, 1, 9, hat=False, arm=UP, arm2=UP2)
    b += line(680, 850, 690, 520, "#6a4a2a", 9) + "".join(line(690, 520, 690 + dx, 462, "#6a4a2a", 6) for dx in (-22, 0, 22))
    b += dog(690, 896, .8)
    return b


def lady(x, y, s, flip, dress, hair, arm=None, arm2=None, sash=GOLD, hat_col=INK):
    b = woman(0, 0, 1, flip if False else 1, dress, hair, "bun", arm=arm, arm2=arm2, wide=1.15)
    b += path("M-22 -248 L22 -148", "none", sash, 13) + ell(-22, -246, 18, 8, GOLD) + ell(26, -244, 18, 8, GOLD) + tricorn(3, -306, 1.05, hat_col)
    return g(b, x, y, s, flip)


def sabre(x, y, a, s=1.0):
    return f'<g transform="translate({x:.0f} {y:.0f}) rotate({a}) scale({s})">' + path("M0 0 C30 -60 44 -110 40 -170 C60 -110 40 -50 14 4 Z", "#dfe3ea") + line(-12, -4, 22, 8, GOLD, 9) + line(4, 4, -6, 30, WOOD, 11) + "</g>"


def p06b():
    b = sky_ground(("#8aa0c0", "#f0d0a0"), ("#9a8a6a", "#4a3a2a"), 580, 71, "#7a8a5a")
    b += cloud(800, 120, 1.0) + cloud(360, 90, .6)
    b += bell_tower(800, 590, .6) + izba(560, 600, .8, "#9a7a54") + izba(1040, 600, .8, "#8a6644")
    b += crowd(640, 560, 1040, 7, .56, 72, lambda x: 1 if x < 800 else -1, .3, 6)
    # the fortified house of Iraidka on the right
    b += rect(1240, 250, 360, 420, "#c8a878") + path("M1210 258 L1420 110 L1640 258 Z", "#6a3a30") + "".join(line(1240, 290 + i * 40, 1600, 290 + i * 40, "#00000030", 3) for i in range(10))
    b += rect(1300, 310, 170, 180, "#efe6d2") + rect(1312, 322, 146, 156, "#2a1e2a")
    artlib._ids[0] += 1
    cid = f"win{artlib._ids[0]}"
    b += f'<clipPath id="{cid}"><rect x="1312" y="322" width="146" height="156"/></clipPath><g clip-path="url(#{cid})">' + lady(1390, 660, 1.0, -1, "#4a3a6a", "#2a1c16", arm=[(36, 30), (62, -20)], sash="#c4503c") + "</g>"
    b += rect(1286, 486, 200, 20, WOOD, 4)
    b += sabre(1328, 420, -40, .8)
    b += papers(1280, 730, 1.0, 4, 3) + rect(1330, 620, 100, 110, "#6a4a2a", 8) + rect(1330, 644, 100, 9, INK) + rect(1330, 698, 100, 9, INK) + rect(1440, 600, 140, 140, "#5a3a22") + line(1440, 600, 1580, 740, WOOD, 10) + line(1580, 600, 1440, 740, WOOD, 10)
    b += officer(1190, 760, .8, -1, "#5a4a32", arm=[(40, 30), (90, 10)], hat=True) + soldier(1520, 870, 1.0, -1, "#6a3a3a")
    # Clementinka with her soldiers on the left
    b += "".join(soldier(x, y, s, 1) for x, y, s in ((90, 790, .88), (240, 760, .82), (390, 800, .9)))
    b += soldier(150, 890, 1.0, 1)
    b += lady(540, 860, 1.32, 1, "#a8303c", "#e2b45c", arm=[(40, 20), (84, -10)], arm2=[(-40, 40), (-6, 88)], sash="#efe6d2")
    b += sabre(540 + 84 * 1.32, 860 - (252 + 10) * 1.32, 28, 1.15)
    # a goose and cabbages for the dismissed officials
    b += ell(920, 868, 190, 24, "#4a3424")
    for x in (800, 880, 960, 1040):
        b += circ(x, 850, 30, "#8ab06a") + path(f"M{x-28} 850 q8 -34 30 -22 M{x+26} 852 q-4 -30 -28 -26", "none", "#5a8a4a", 5)
    b += muzhik(770, 800, .7, 1, 2, arm=FWD)
    b += g(ell(0, -30, 38, 22, "#f4efe2") + path("M26 -40 q20 -40 14 -58", "none", "#f4efe2", 14) + circ(40, -98, 12, "#f4efe2") + path("M48 -102 l22 6 l-22 6 Z", "#d9a23a") + circ(43, -101, 2.5, INK) + line(-6, -10, -8, 0, "#d9a23a", 6) + line(12, -10, 14, 0, "#d9a23a", 6), 930, 800, 1.1)
    return b


META = [
    ("01_archive", p01, "I", 1, False, "In the dusty town archive the Editor reads by candlelight among shelves and bundles of old manuscript notebooks.", "The town archive", "Городской архив"),
    ("02_archivist", p02, "II", 1, False, "At night the old town archivist writes the chronicle with a quill beside a tall candle, while a cat sleeps on the floor.", "The last archivist", "Последний архивариус"),
    ("03_bunglers", p03, "III", 1, False, "A comic crowd of Bunglers sets out to find a prince, bumping heads and tossing caps, with a calf on a bathhouse roof.", "In search of a prince", "В поисках князя"),
    ("04_portraits", p04, "IV", 1, False, "A wall of portraits of very different town governors, among them a macaroni cook, a giant, a dandy and one with a music box.", "The town governors", "Градоначальники"),
    ("05_music_box", p05, "V", 1, False, "At night the clockmaker Baibakov repairs a little organ mechanism beside the closed case of the governor's head.", "A secret night repair", "Тайная ночная починка"),
    ("05b_two_governors", p05b, "V", 67, True, "Two identical town governors, one freshly varnished, face each other before an astonished crowd.", "Two identical governors", "Два одинаковых градоначальника"),
    ("06_bell_tower", p06, "VI", 1, False, "An agitated crowd of townsfolk gathers under the tall bell tower of Glupov at sunset.", "Under the bell tower", "Под колокольней"),
    ("06b_pretenders", p06b, "VI", 23, True, "Clementinka with sabre and soldiers marches on the house where her rival Iraidka has fortified herself.", "Rival lady governors", "Соперницы-градоначальницы"),
]

# ---------------------------------------------------------------- covers
def cover(lang):
    S = 3000
    b = rect(0, 0, S, S, "#2a1e2c")
    b += rect(70, 70, S - 140, S - 140, "none", 24, f'stroke="{GOLD}" stroke-width="10"') + rect(100, 100, S - 200, S - 200, "none", 14, f'stroke="{GOLD}" stroke-width="3" opacity=".7"')
    # the emblem: a medallion with the town, the governor's uniform with a music box for a head
    cx, cy, rr = 1500, 1990, 830
    b += glow(cx, cy, 1250, "#e8b070", .28)
    b += f'<clipPath id="medal"><circle cx="{cx}" cy="{cy}" r="{rr}"/></clipPath><g clip-path="url(#medal)">'
    b += vgrad(cx - rr, cy - rr, 2 * rr, 2 * rr, "#5a6a94", "#e8b88a", "#f0cc98")
    b += bell_tower(cx, 2350, 1.48, "#e4d8bc")
    for k, x in enumerate((780, 1040, 1960, 2220)):
        b += izba(x, 2350, 1.15, "#8a6644", "#6a3a30", lit=True)
    b += rect(cx - rr, 2346, 2 * rr, 500, "#6a5a48") + "".join(ell(cx - 800 + (i * 137) % 1600, 2390 + (i // 12) * 70 + (i % 3) * 14, 30, 9, "#57483a") for i in range(84))
    b += sentry(850, 2560, 1.15) + sentry(2150, 2560, 1.15)
    b += g(por_organ(), cx, 2830, 2.55)
    b += "</g>"
    b += circ(cx, cy, rr + 14, "none", f'stroke="{GOLD}" stroke-width="30"') + circ(cx, cy, rr + 52, "none", f'stroke="{GOLD}" stroke-width="6"')
    if lang == "ru":
        author, lines, fs, sub, ls = "М. Е. САЛТЫКОВ-ЩЕДРИН", ["История", "одного города"], 270, "РОМАН · 1870", 10
    else:
        author, lines, fs, sub, ls = "MIKHAIL SALTYKOV-SHCHEDRIN", ["The History", "of a Town"], 290, "A NOVEL · 1870", 8
    txt = f'<g font-family="Lora, Georgia, serif" text-anchor="middle"><text x="1500" y="270" font-size="96" letter-spacing="{ls}" fill="{GOLD}">{author}</text>'
    for i, w in enumerate(lines):
        txt += f'<text x="1500" y="{560 + i * (fs + 10)}" font-size="{fs}" font-weight="700" fill="{CREAM}">{w}</text>'
    y = 560 + fs + 10 + 80
    txt += f'<rect x="1270" y="{y}" width="460" height="6" fill="{GOLD}"/>'
    txt += f'<text x="1500" y="{y + 100}" font-size="66" letter-spacing="12" fill="{CREAM}" opacity=".9">{sub}</text></g>'
    return artlib.svg(b + txt, S, S, False)


if __name__ == "__main__":
    os.makedirs("art", exist_ok=True)
    meta = []
    for name, fn, part, para, fig, alt, cap, cap_ru in META:
        artlib._ids[0] = 0
        open(f"art/{name}.svg", "w").write(artlib.svg(fn()))
        assert len(alt) <= 170 and len(cap.split()) <= 6, name
        meta.append({"name": name, "part": part, "para": para, "figure": fig, "alt": alt, "caption": cap, "caption_ru": cap_ru})
    json.dump(meta, open("art_meta_a.json", "w"), ensure_ascii=False, indent=1)
    for name, lang in (("cover", "en"), ("cover_ru", "ru")):
        artlib._ids[0] = 0
        open(f"art/{name}.svg", "w").write(cover(lang))
    print("done")

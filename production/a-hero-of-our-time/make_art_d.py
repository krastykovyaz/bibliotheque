#!/usr/bin/env python3
"""Pictures of letter d: Princess Mary, second half (June 5 to the end, the duel)."""
import math
import artlib
from artlib import *
from scenery import *
from heroes import *


# ------------------------------------------------------------------ my helpers
def at(x, y, sc, flip, lx, ly):
    """World position of a local point (lx, ly) of a figure drawn with g(.., x, y, sc, flip)."""
    return x + flip * sc * lx, y + sc * ly


def epaulets(x, y, s=1.0, flip=1, tall=1.03, wide=1.08):
    sh = -(140 + 122) * tall
    b = ""
    for dx in (-34 * wide, 36 * wide):
        b += rect(dx - 16, sh - 2, 32, 12, "#d9b45c", 3) + "".join(rect(dx - 16 + i * 6, sh + 8, 3, 12, "#c79a4a") for i in range(6))
    return g(b, x, y, s * 1.03, flip)


def rider(fn, hx, hy, hs=1.0, flip=1, hcol="#6a3c24", ps=1.0, dx=-8, **k):
    """A person on a horse (horse from artlib.horse, faces right; rider seated at the horse's back)."""
    back = hy - 190 * hs
    py = back + 100 * ps
    out = horse(hx, hy, hs, flip, hcol)
    out += fn(hx + flip * dx * hs, py, ps * hs, flip, sit=True, **k)
    return out


def poplar(x, base, h, col=("#2e4a30", "#3a5a38")):
    out = rect(x - 4, base - h * .2, 8, h * .2, "#3a2a1c")
    out += path(f"M{x} {base-h} C{x+h*.13:.0f} {base-h*.7:.0f} {x+h*.12:.0f} {base-h*.25:.0f} {x+4} {base-h*.14:.0f} L{x-4} {base-h*.14:.0f} C{x-h*.12:.0f} {base-h*.25:.0f} {x-h*.13:.0f} {base-h*.7:.0f} {x} {base-h} Z", col[0])
    out += path(f"M{x} {base-h} C{x+h*.07:.0f} {base-h*.7:.0f} {x+h*.06:.0f} {base-h*.3:.0f} {x+2} {base-h*.16:.0f} L{x} {base-h*.16:.0f} Z", col[1])
    return out


def chair(x, y, s=1.0, flip=1, col="#6a3a30"):
    b = rect(-46, -92, 92, 16, col, 5) + rect(-42, -78, 10, 78, "#2a1a14") + rect(32, -78, 10, 78, "#2a1a14") + rect(-50, -200, 12, 112, col, 5) + rect(-46, -204, 20, 10, GOLD, 3)
    return g(b, x, y, s, flip)


def armchair(x, y, s=1.0, flip=1, col="#6a2a34"):
    b = rect(-70, -96, 140, 22, col, 8) + rect(-62, -74, 14, 74, "#2a1a14") + rect(48, -74, 14, 74, "#2a1a14") + rect(-80, -250, 34, 170, col, 12) + rect(-78, -150, 150, 18, col, 8)
    return g(b, x, y, s, flip)


def door(x, y, w=170, h=360, col="#5a3a28", knob=True, open_=None):
    """y = the floor line; x = left edge."""
    b = rect(x - 12, y - h - 12, w + 24, h + 12, "#2a1a14") + rect(x, y - h, w, h, col)
    b += rect(x + 16, y - h + 18, w - 32, h * .4, "#00000028", 4) + rect(x + 16, y - h * .5, w - 32, h * .44, "#00000028", 4)
    if knob:
        b += circ(x + w - 22, y - h * .45, 8, GOLD)
    return b


def mirror(x, y, w, h):
    b = rect(x - 16, y - 16, w + 32, h + 32, GOLD, 10) + rect(x - 6, y - 6, w + 12, h + 12, "#6a5028", 6)
    b += vgrad(x, y, w, h, "#7e8c9c", "#b6c2cc") + path(f"M{x+w*.15:.0f} {y+h} L{x+w*.5:.0f} {y} L{x+w*.62:.0f} {y} L{x+w*.28:.0f} {y+h} Z", "#ffffff", e=op(.12))
    return b


def paper(x, y, w=70, h=48, rot=0, col="#f2ecdc", seal=None):
    b = rect(-w / 2, -h / 2, w, h, col, 2) + "".join(line(-w / 2 + 8, -h / 2 + 10 + i * 9, w / 2 - 8 - (i % 2) * 14, -h / 2 + 10 + i * 9, "#8a8272", 2) for i in range(4))
    if seal:
        b += circ(w / 2 - 14, h / 2 - 10, 7, seal)
    return f'<g transform="translate({x:.0f} {y:.0f}) rotate({rot})">{b}</g>'


def bottle(x, y, s=1.0, col="#2e5a3a"):
    return g(path("M-12 0 L-12 -52 Q-12 -62 -5 -70 L-5 -96 L5 -96 L5 -70 Q12 -62 12 -52 L12 0 Z", col) + rect(-4, -102, 8, 8, "#c79a4a") + rect(-9, -40, 18, 22, "#e8dcc0", 0, op(.7)), x, y, s)


def wineglass(x, y, s=1.0):
    return g(path("M-12 -34 L12 -34 Q10 -12 0 -10 Q-10 -12 -12 -34 Z", "#e8dcc0", e=op(.8)) + line(0, -10, 0, 0, "#e8dcc0", 3) + line(-9, 0, 9, 0, "#e8dcc0", 3) + ell(0, -30, 11, 3, "#7a2a34"), x, y, s)


def chandelier(x, y, s=1.0):
    b = glow(x, y + 10 * s, 330 * s, "#ffd890", .6)
    c = line(0, -200, 0, 0, "#6a5028", 5) + ell(0, 0, 120, 16, "#c79a4a") + ell(0, 0, 100, 9, "#e8c46a")
    for i in range(7):
        cx = -100 + i * 33
        c += rect(cx - 3, -22, 6, 20, "#f4efe2") + path(f"M{cx} -40 C{cx+7} -30 {cx+4} -24 {cx} -22 C{cx-4} -24 {cx-6} -32 {cx} -40 Z", "#ffd04a")
    c += path("M-110 8 q110 56 220 0", "none", "#e8c46a", 3, op(.7))
    return b + g(c, x, y, s)


def hall(floor="#8a6238", wallc="#e8dcc0", stripe="#d6c8a8", fy=600):
    b = rect(0, 0, W, fy, wallc) + "".join(rect(x, 0, 10, fy, stripe, 0, op(.5)) for x in range(40, W, 120))
    b += rect(0, fy - 60, W, 60, "#00000020") + rect(0, fy - 66, W, 8, "#a8946a")
    b += vgrad(0, fy, W, H - fy, floor, "#3a2414") + "".join(line(800 + (x - 800) * .5, fy, x, H, "#00000040", 3) for x in range(-500, 2200, 150))
    return b


def arched(x, y, w, h, sky=("#0c1228", "#2a3560"), seed=1):
    """An arched night window of the Assembly hall."""
    i = artlib._id()
    b = rect(x - 12, y - 12, w + 24, h + 12, "#a8946a") + f'<defs><clipPath id="{i}"><path d="M{x} {y+h} L{x} {y+w/2} Q{x} {y} {x+w/2} {y} Q{x+w} {y} {x+w} {y+w/2} L{x+w} {y+h} Z"/></clipPath></defs>'
    b += f'<g clip-path="url(#{i})">' + vgrad(x, y, w, h, *sky) + stars(seed, 14, y + h)  + "</g>"
    b += line(x + w / 2, y, x + w / 2, y + h, "#a8946a", 6) + line(x, y + h * .4, x + w, y + h * .4, "#a8946a", 5)
    return b


def couple(x, y, s=1.0, dress="#e8c4d0", coat="#2f4a38", hairw="#2a1c18", flip=1):
    """A dancing pair seen at a distance."""
    return woman(x + 22 * s * flip, y, s * .9, -flip, dress=dress, hair=hairw, arm=[(20, 50), (40, 70)]) + man(x - 22 * s * flip, y, s, flip, coat=coat, hair="#3a2a1c", arm=[(30, 50), (46, 62)])


def smoke(x, y, n=5, s=1.0, col="#d8d0c4", o=.35):
    return "".join(ell(x + i * 14 * s, y - i * 34 * s, (28 + i * 9) * s, (16 + i * 5) * s, col, op(f"{o * (1 - i * .12):.2f}")) for i in range(n))


def notebook(x, y, s=1.0, rot=0):
    b = rect(-34, -4, 68, 10, "#3a2a22", 2) + path("M-32 -4 L-26 -34 L30 -34 L34 -4 Z", "#f2ecdc") + "".join(line(-24 + i * 2, -26 + i * 6, 24, -26 + i * 6, "#8a8272", 2) for i in range(4))
    return f'<g transform="translate({x:.0f} {y:.0f}) rotate({rot}) scale({s})">{b}</g>'


def burka(x, y, s=1.0, flip=1):
    return g(path("M-40 -250 C-10 -270 30 -270 50 -250 L96 0 L-96 0 Z", "#2a2420") + path("M-30 -240 C-10 -255 20 -255 40 -240", "none", "#4a4038", 8), x, y, s, flip)


def shadow(x, y, rx=70, ry=12, o=.35):
    return ell(x, y, rx, ry, "#000", op(f"{o:.2f}"))


def rock_peaks(y, seed, cols=("#8a90a8", "#6a7090", "#4a5070"), snow=True, amp=150, layers=3):
    return mountains(y, cols, seed, snow=snow, amp=amp, layers=layers)


def elbrus(x, y, w=360, h=280):
    return path(f"M{x-w/2} {y} L{x-w*.15:.0f} {y-h*.82:.0f} L{x-w*.06:.0f} {y-h:.0f} L{x+w*.05:.0f} {y-h*.92:.0f} L{x+w*.2:.0f} {y-h*.78:.0f} L{x+w/2} {y} Z", "#dfe6f2") + \
        path(f"M{x-w*.2} {y} L{x-w*.1:.0f} {y-h*.5:.0f} L{x+w*.02:.0f} {y-h*.3:.0f} L{x+w*.14:.0f} {y-h*.55:.0f} L{x+w*.3:.0f} {y} Z", "#b8c4dc", e=op(.7))


def sandy_ledge(pts, col="#c8b088"):
    d = "M" + " L".join(f"{a} {b}" for a, b in pts) + " Z"
    return path(d, col) + path(d, "none", "#8a7450", 4, op(.5))


# ================================================================== PICTURES
def pm31_grushnitsky_dressing_for_ball():
    b = wall("#4a3036", "#563c42", "#2a1a16", 640)
    b += window(1170, 130, 250, 310, ("#33406a", "#e0925a"), rain=False, garden=False, curtain="#5a2a34")
    b += mirror(330, 90, 300, 520) + g(grushnitsky(0, 0, .95, 1, coat="#2f4a38", chain=True), 480, 590, 1, 1, op(.4))
    b += rect(330, 40, 300, 12, "#00000000") + table(480, 650, 360, 130, "#3a2a2a")
    b += bottle(380, 652, .8, "#4a6a8a") + bottle(420, 652, .7, "#7a3a4a") + bottle(560, 652, .8, "#2e5a3a") + candle(620, 650, .8)
    b += rug(800, 840, 560, "#5a2a2c") + light_pool(800, 820, 420, 50, "#ffd890", .25)
    b += shadow(790, 805, 120, 16) + grushnitsky(790, 805, 1.2, -1, coat="#2f4a38", chain=True, arm=[(26, 40), (-10, -20)], arm2=[(-8, 62), (4, 112)])
    b += epaulets(790, 805, 1.2, -1)
    b += circ(*at(790, 805, 1.2 * 1.03, -1, -10, -(140 + 122) * 1.03 + 70), 12, "#fbfaf4")
    b += ell(*at(790, 805, 1.2 * 1.03, -1, -30, -150), 8, 5, "#8a5a30")
    b += armchair(1060, 810, 1.15, -1, "#6a2a34") + shadow(1040, 812, 150, 14, .3) + pechorin(1040, 812, 1.2, -1, sit=True, arm=[(24, 56), (60, 70)], arm2=[(-4, 60), (30, 86)])
    b += table(1250, 660, 120, 120, "#3a2a2a") + candle(1250, 650, 1.0)
    return svg(b)


def pm32_walk_to_the_assembly_and_ballroom():
    b = hall("#9a7042", "#efe4c8", "#ddd0ae", 610)
    for k, x in enumerate((90, 330, 1130, 1370)):
        b += arched(x, 130, 130, 400, seed=k + 3) + rect(x - 30, 120, 190, 14, "#00000000")
    b += chandelier(520, 90, 1.1) + chandelier(1080, 90, 1.1)
    # musicians
    b += rect(620, 560, 360, 50, "#6a4a30") + "".join(man(660 + i * 70, 560, .46, 1, coat="#3a4a64", arm=[(20, 50), (46, 56)]) for i in range(5))
    for i, (cx, col) in enumerate(((330, "#e8c4d0"), (700, "#a8c4e0"), (950, "#e0d0a0"), (1250, "#c8a8d8"), (1420, "#e8e8f0"))):
        b += couple(cx, 690 + (i % 2) * 14, .52, col, ("#2f4a38", "#3a4254", "#6a6a60")[i % 3], flip=1 if i % 2 else -1)
    b += light_pool(800, 800, 700, 60, "#ffd890", .18)
    mx, my = 760, 860
    b += shadow(mx, my, 100, 14) + mary(mx, my, 1.32, -1, dress="#f6f2ea", arm=[(22, 40), (24, -26)], arm2=[(-6, 58), (14, 98)])
    fx, fy = at(mx, my, 1.32 * .96, -1, 24, -252 - 26)
    b += path(f"M{fx:.0f} {fy:.0f} l-34 -26 l8 -14 Z", "#f8e8d0") + path(f"M{fx:.0f} {fy:.0f} l-34 -26 M{fx:.0f} {fy:.0f} l-26 -4", "none", "#c79a4a", 3)
    b += shadow(470, 870, 100, 14) + grushnitsky(470, 870, 1.34, 1, coat="#2f4a38", chain=True, arm=[(30, 50), (62, 20)])
    b += epaulets(470, 870, 1.34, 1)
    b += shadow(1100, 880, 100, 14) + pechorin(1100, 880, 1.3, -1, arm=[(18, 62), (30, 100)])
    return svg(b)


def pm33_mazurka_and_supper_after_ball():
    b = hall("#a07446", "#f2e8cc", "#e0d4b0", 590)
    for k, x in enumerate((80, 1380)):
        b += arched(x, 120, 140, 400, seed=k + 8)
    b += chandelier(400, 70, 1.2) + chandelier(800, 60, 1.3) + chandelier(1200, 70, 1.2)
    for i, (cx, cy, col) in enumerate(((250, 700, "#e8c4d0"), (480, 740, "#a8c4e0"), (1060, 720, "#e0d0a0"), (1300, 750, "#c8a8d8"), (150, 790, "#e0e8c8"))):
        b += couple(cx, cy, .62, col, ("#2f4a38", "#3a4254", "#6a6a60")[i % 3], flip=1 if i % 2 else -1)
    b += light_pool(800, 840, 760, 70, "#ffd890", .2)
    b += shadow(760, 880, 160, 18) + pechorin(720, 880, 1.45, 1, arm=[(40, 50), (84, 50)], arm2=[(-10, 60), (-40, 80)])
    b += mary(910, 880, 1.4, -1, dress="#f8f6f0", arm=[(24, 54), (-44, 56)], arm2=[(-8, 60), (-30, 80)])
    b += grushnitsky(1490, 880, 1.3, -1, coat="#2f4a38", chain=True, arm=[(14, 72), (-14, 98)], arm2=[(-10, 70), (16, 100)]) + epaulets(1490, 880, 1.3, -1)
    # supper table far left
    b += table(130, 700, 300, 120, "#f4efe2") + plate(80, 696, "#b8602c", .6) + plate(190, 700, "#c89048", .6) + bottle(130, 690, .7) + candle(250, 690, .7)
    b += dragoon(60, 760, .7, 1) + man(250, 760, .68, -1, coat="#3a4254", hair="#3a2a1c", moust="#3a2a1c") + man(330, 764, .66, -1, coat="#6a6a60", hair="#4a3a2a")
    return svg(b)


def pm34_veras_carriage_on_the_road():
    b = sky("morning") + hill(520, "#b8c4a0", 3, 14) + ground(560, "#a8b48a", "#6a7a58", 6)
    b += wallhouse(220, 610, 1.1, "#ece4cc", "#8a4a3a") + wallhouse(1380, 600, 1.0, "#e8dcc0", "#3f6a4a") + poplar(560, 620, 280) + poplar(620, 625, 240)
    b += road(900, 600, "#c4b08a", 800, 1500, 700) + tufts(11, 700, 880, 14, "#6a7a48")
    b += poplar(80, 900, 520) + tree(1500, 900, 380, seed=6)
    b += horse(780, 790, .98, -1, "#3a2a22") + horse(960, 800, 1.0, -1, "#6a3c24")
    b += vera(1230, 760, .88, -1, arm=[(14, 60), (-20, 40)]) + vera_husband(1380, 760, .86, -1, coat="#3a3a34")
    b += carriage(1260, 795, 1.12, -1, "#2f4a4a", open_=True)
    b += shadow(330, 880, 100, 14) + pechorin(330, 880, 1.28, 1, hat="cap", arm=[(14, 60), (26, 100)])
    return svg(b)


def pm36_werner_visits_pechorin():
    b = wall("#8a7a62", "#9a8a72", "#6a4a30", 650)
    b += window(1100, 130, 300, 330, ("#9ec4e0", "#e8f0f4"), rain=False, garden=True, curtain="#8a6a4a") + light_pool(1000, 850, 520, 60, "#fff0c0", .22)
    b += rect(120, 380, 170, 270, "#6a4a30") + rect(130, 390, 150, 120, "#8a6a48") + "".join(rect(140, 400 + i * 40, 130, 8, "#5a3a24") for i in range(3))
    b += rug(760, 850, 520, "#5a3a2c")
    b += table(760, 640, 260, 150, "#e9e2d0") + samovar(700, 632, .6) + cup(800, 632, .9) + cup(850, 628, .8) + notebook(740, 628, .6)
    b += chair(480, 810, 1.15, 1, "#6a3a30") + shadow(520, 812, 130, 14, .3) + werner(500, 812, 1.28, 1, sit=True, coat="#232830", arm=[(26, 56), (70, 40)], arm2=[(-4, 60), (30, 80)])
    # cane
    b += line(660, 810, 640, 600, "#4a3020", 8) + circ(640, 596, 9, GOLD)
    b += armchair(1080, 820, 1.2, -1, "#4a5a4a") + shadow(1050, 822, 140, 14, .3) + pechorin(1050, 822, 1.25, -1, sit=True, arm=[(24, 50), (62, 60)], arm2=[(-8, 60), (30, 86)])
    return svg(b)


def pm37_kislovodsk_narzan_valley():
    b = sky("day") + clouds(5, 5, 50, 220, "#ffffff", .6) + mountains(250, ("#8aa0b0", "#6a8a8a", "#4a6a60"), 12, snow=False, amp=140)
    b += hill(430, "#6a9a58", 4, 30) + hill(520, "#4e8048", 6, 24)
    # restaurant on a hill among poplars
    b += path("M980 560 C1060 450 1180 440 1300 470 C1420 500 1500 540 1600 560 L1600 900 L980 900 Z", "#4a7a40") + wallhouse(1250, 478, .75, "#efe6cc", "#8a4a3a")
    b += "".join(poplar(1090 + i * 52, 520 + (i % 2) * 14, 190 + (i * 37) % 70) for i in range(9))
    # stream with foam and lime avenue
    b += path("M300 900 C420 760 560 700 700 640 C820 590 900 570 980 562 L1010 582 C940 604 860 630 770 676 C660 730 560 800 520 900 Z", "#7ab0c8") + path("M440 880 C520 780 640 730 780 664", "none", "#f4f8fa", 5, op(.7))
    b += "".join(tree(70 + i * 130, 640 + i * 44, 230 + i * 20, "#3a2a1c", ("#2f6a3c", "#3f7a44", "#285a34"), seed=i + 3) for i in range(6))
    b += path("M520 900 C640 820 720 760 860 690 C960 640 1040 610 1100 590 L1120 600 C1050 640 960 700 880 740 C760 800 700 860 640 900 Z", "#c4ad84")
    # foreground window frame, Pechorin with lorgnette
    b += rect(0, 700, W, 200, "#3a2a1c") + rect(0, 690, W, 16, "#5a4230") + rect(0, 0, 70, 900, "#2a1a14") + rect(1530, 0, 70, 900, "#2a1a14") + rect(0, 0, W, 50, "#2a1a14")
    b += pechorin(300, 900, 1.5, 1, arm=[(34, 40), (86, -30)], arm2=[(10, 50), (40, 10)])
    lx, ly = at(300, 900, 1.5 * 1.02, 1, 86, -(140 + 122) * 1.06 - 30)
    b += rect(lx - 6, ly - 8, 40, 16, "#2a2a30", 4) + circ(lx + 36, ly, 10, "#8aa8c8")
    b += rect(1140, 330, 70, 12, "#8a4a3a") + rect(1150, 340, 8, 60, "#5a3a2a") + rect(1196, 340, 8, 60, "#5a3a2a")  # Vera's balcony
    b += woman(1176, 342, .22, 1, dress="#8a9ab4", hair="#2a1e1c")
    return svg(b)


def pm38_vera_and_the_women():
    b = sky("evening") + hill(500, "#4a5a60", 3, 30) + ground(580, "#566a48", "#2e3a28", 5)
    b += rect(560, 220, 900, 440, "#d8c8a4") + path("M520 224 L700 120 L1320 120 L1500 224 Z", "#7a3a30")
    for i, x in enumerate((620, 800, 1000, 1180, 1330)):
        b += rect(x, 300, 80, 130, "#ffc873") + line(x + 40, 300, x + 40, 430, "#4a3a2a", 6) + glow(x + 40, 365, 110, "#ffc873", .3)
    b += rect(900, 440, 140, 220, "#4a3024") + rect(780, 640, 400, 30, "#a8946a") + rect(760, 668, 440, 22, "#9a8660")
    b += tree(520, 700, 380, seed=4) + poplar(1560, 760, 420) + poplar(1500, 740, 360)
    b += carriage(280, 800, 1.05, 1, "#2f4a4a", open_=True) + horse(500, 810, 1.0, 1, "#3a2a22")
    b += shadow(900, 760, 90, 12) + ligovskaya(900, 770, 1.12, 1, arm=[(20, 60), (50, 70)])
    b += mary(1050, 780, 1.1, 1, dress="#e3d9e4", arm=[(14, 60), (20, 96)]) + vera(1180, 785, 1.1, -1, arm=[(14, 60), (-10, 60)])
    b += pechorin(1380, 840, 1.25, -1, hat="cap", arm=[(24, 60), (40, 90)])
    b += light_pool(1000, 780, 360, 40, "#ffc873", .2)
    b += rect(1240, 230, 14, 10, "#00000000")
    return svg(b)


def pm39_ring_rock_and_the_ford():
    b = sky("dusk") + sun(700, 400, 66, "#fff0c0") + mountains(280, ("#8a7a98", "#6a5a80", "#4a4468"), 21, snow=False, amp=120)
    b += hill(520, "#4a4a58", 8, 16)
    # the Ring: a rock gateway on the hill crest, the sun shining through the round opening
    rock = ("M480 560 C490 470 520 380 570 330 C610 290 670 270 730 280 C800 270 880 320 910 400 C940 470 950 520 960 560 Z")
    b += path(rock, "#3a3040") + circ(700, 440, 74, "#ffd890") + circ(700, 440, 52, "#fff4c8") + glow(700, 440, 260, "#ffc873", .55)
    b += path("M600 560 C610 520 640 490 700 490 C760 490 800 520 820 560 Z", "#3a3040")
    b += path(rock, "none", "#241c2c", 5, op(.5))
    b += hill(580, "#3a4a38", 9, 18) + ground(620, "#3e4e34", "#223020", 10)
    # far cavalcade on the hill road
    for i in range(6):
        fn = (cossack, grushnitsky, mary, maxim, narrator, mary)[i]
        kw = {"hat": "straw"} if fn is mary else ({"hat": "cap"} if fn in (grushnitsky, narrator) else {})
        b += rider(fn, 1000 + i * 100, 640 + (i % 2) * 10, .32, 1, ("#6a3c24", "#3a2a22", "#8a6a4a")[i % 3], **kw)
    # the river (ford)
    b += vgrad(0, 730, W, 170, "#7a9ab0", "#3a5a72")
    r = R(31)
    for _ in range(60):
        x, y = r.uniform(0, W), r.uniform(745, 895)
        b += path(f"M{x:.0f} {y:.0f} q20 -9 40 0 q20 9 40 0", "none", "#e8f0f4", 3, op(f"{r.uniform(.25, .7):.2f}"))
    b += ell(180, 790, 160, 16, "#5a5650") + ell(1400, 800, 140, 14, "#5a5650") + boulders(7, 6, 770, 800)
    b += shadow(620, 880, 200, 14, .3) + rider(mary, 600, 870, 1.05, 1, "#8a6a4a", 1.0, hat="straw", dress="#e3d9e4", arm=[(14, 60), (40, 70)])
    b += shadow(1000, 890, 200, 14, .3) + rider(pechorin, 980, 880, 1.1, 1, "#2a2220", 1.0, hat="papakha", cloak="#3a3228", arm=[(-30, 70), (-60, 110)])
    b += line(900, 700, 800, 610, "#1c141a", 3)
    for hx in (540, 600, 730, 780, 930, 1000, 1130, 1180):
        b += ell(hx, 880, 34, 8, "#f4f8fa", op(.7))
    return svg(b)


def pm40_mary_declares_on_the_ride_home():
    b = sky("dusk") + moon(1200, 170, 36) + stars(5, 40, 240) + mountains(300, ("#6a6088", "#4a4870", "#2e3050"), 14, snow=False, amp=130)
    b += mist(560, 120, "#c8b8c8", .3) + hill(560, "#3a4234", 5, 24) + ground(640, "#3a4234", "#1e2418", 6, "#4a5a3a")
    b += path("M-100 900 C300 800 700 740 1100 690 C1300 665 1500 650 1700 640 L1700 700 C1500 715 1300 740 1100 790 C800 860 500 900 300 940 Z", "#8a7a68")
    b += cliff(-80, 330, 420, 560, "#3a3340", 4) + conifer(160, 700, 380, seed=2) + conifer(60, 760, 440, seed=3)
    b += path("M1100 700 L1700 650 L1700 900 L1300 900 Z", "#241c2c", e=op(.0))
    # the party trots ahead, far
    for i in range(6):
        fn = (cossack, grushnitsky, mary, maxim, narrator, werner)[i]
        kw = {"hat": "straw"} if fn is mary else ({"hat": "cap"} if fn in (grushnitsky, narrator) else {})
        b += rider(fn, 1100 + i * 80, 664 - i * 6, .28, 1, ("#6a3c24", "#3a2a22", "#8a6a4a")[i % 3], **kw)
    b += shadow(560, 870, 210, 16, .4) + rider(mary, 540, 860, 1.25, -1, "#8a6a4a", 1.0, hat="straw", dress="#e3d9e4", tilt=-6, arm=[(14, 56), (-10, 80)])
    b += shadow(1000, 880, 210, 16, .4) + rider(pechorin, 1000, 880, 1.28, 1, "#2a2220", 1.0, hat="papakha", cloak="#3a3228", arm=[(14, 60), (26, 96)])
    b += ell(620, 640, 12, 8, "#d8706a", op(.0))
    return svg(b)


def pm42_conspiracy_overheard_at_the_window():
    # the lit room, seen through the open window; dark shutters frame it; Pechorin outside in the dark
    b = rect(0, 0, W, H, "#0a0a12") + rect(220, 70, 1160, 700, "#7a4a30") + rect(220, 70, 1160, 80, "#5a3a28")
    b += rect(250, 100, 1100, 520, "#6a4a38") + "".join(rect(x, 100, 12, 520, "#7a5a44", 0, op(.5)) for x in range(270, 1340, 100)) + vgrad(250, 620, 1100, 150, "#3a2418", "#1c0e0a")
    b += glow(800, 300, 640, "#ffc873", .5)
    b += rect(780, 100, 4, 70, "#2a1a14") + path("M730 170 L850 170 L880 230 L700 230 Z", "#c8603c") + ell(790, 232, 60, 10, "#ffd890")
    b += smoke(500, 420, 6, 1.4, "#d8d0c4", .22) + smoke(1050, 400, 6, 1.4, "#d8d0c4", .2)
    b += table(790, 520, 760, 220, "#8a3a3a") + "".join(bottle(450 + i * 120, 524, .7 + (i % 3) * .05, ("#2e5a3a", "#7a3a4a", "#4a6a8a")[i % 3]) for i in range(7)) + "".join(wineglass(480 + i * 95, 528, .8) for i in range(8))
    b += dragoon(1020, 700, 1.0, -1, arm=[(30, 20), (70, -10)], sit=True) + shadow(1020, 702, 100, 10, .3)
    b += grushnitsky(590, 700, 1.0, 1, sit=True, coat="#3a4a3a", arm=[(30, 40), (60, 50)])
    b += man(430, 700, .98, 1, sit=True, coat="#3a4254", hair="#3a2a1c", moust="#3a2a1c") + man(1180, 700, .98, -1, sit=True, coat="#59593e", hair="#4a3a2a", moust="#4a3a2a")
    b += man(800, 640, .9, 1, sit=True, coat="#37303f", hair="#100c14", moust="#100c14", arm=[(26, 56), (50, 40)])
    b += rect(0, 0, 250, H, "#080810") + rect(1350, 0, 250, H, "#080810") + path("M1350 60 L1600 20 L1600 900 L1350 900 Z", "#10101a") + rect(190, 770, 1220, 130, "#12121a") + rect(170, 760, 1260, 18, "#2a2a34")
    b += pechorin(110, 900, 1.5, 1, coat="#14141c", hat="papakha", cloak="#12121a", arm=[(30, 40), (70, 20)]) + path("M240 70 L250 100 L250 770 L240 790 Z", "#080810")
    return svg(b)


def pm44_mary_at_the_well_rejected():
    b = sky("morning") + mountains(300, ("#9ab0b8", "#7a9a98", "#5a8078"), 5, snow=False, amp=130) + hill(480, "#6a9a58", 5, 20)
    b += "".join(tree(40 + i * 150, 560 + (i % 2) * 20, 330, "#3a2a1c", ("#3a7a44", "#4a8a4c", "#2a6a3c"), seed=i + 9) for i in (0, 3, 7, 10))
    b += ground(560, "#a8a07a", "#7a7458", 7, "#8a8a60") + gallery(560, 520, 700, 250, "#e0d8bc", "#7a4a3a", 7)
    b += path("M120 900 C500 780 900 740 1500 760 L1600 900 Z", "#c4b890", e=op(.5))
    # a well: stone basin and a roof
    b += rect(1180, 480, 12, 90, "#7a6a50") + rect(1330, 480, 12, 90, "#7a6a50") + path("M1160 480 L1262 420 L1364 480 Z", "#7a3a30") + rect(1190, 560, 140, 40, "#8a8a84") + ell(1260, 560, 70, 12, "#6a9ab0")
    b += ligovskaya(1060, 650, .62, 1, arm=[(20, 60), (50, 70)]) + vera_husband(1140, 654, .6, 1, coat="#3a3a34")
    for x, y, col, fn in ((1420, 670, "#6a3a3a", woman), (1500, 680, "#5a6a4a", man)):
        b += (woman(x, y, .58, -1, dress="#8a6a8a", hat="kerchief") if fn is woman else man(x, y, .6, -1, coat="#6a6a60", hat="cap", arm=[(20, 60), (40, 40)]))
    b += cup(1190, 600, .6) + cup(1330, 600, .6)
    b += shadow(660, 870, 260, 16, .3) + mary(590, 870, 1.45, 1, dress="#e3d9e4", hat="straw", tilt=-4, arm=[(30, 60), (92, 112)], arm2=[(22, 66), (80, 118)])
    b += pechorin(870, 880, 1.42, -1, hat="cap", tilt=6, arm=[(30, 60), (86, 110)], arm2=[(-4, 66), (-10, 110)])
    return svg(b)


def pm46_conjurer_poster_at_restaurant():
    b = sky("day") + rect(0, 0, W, 560, "#00000000") + hill(420, "#6a9a58", 3, 14) + ground(520, "#a8a07a", "#6a6850", 3, "#7a8a58")
    b += rect(250, 150, 1100, 530, "#e8dcc0") + rect(230, 130, 1140, 30, "#8a4a3a") + path("M210 134 L330 60 L1270 60 L1390 134 Z", "#8a4a3a")
    b += rect(250, 600, 1100, 80, "#8a7a62") + "".join(rect(x, 170, 70, 120, "#59627a") + rect(x - 8, 170, 8, 120, "#4a3a2a") + rect(x + 70, 170, 8, 120, "#4a3a2a") for x in (300, 400, 1130, 1230))
    b += door(700, 680, 200, 400, "#4a3024") + rect(600, 640, 400, 40, "#a8946a")
    # long poster on the door post
    b += rect(1000, 190, 110, 400, "#f6f0e0", 3) + rect(1000, 190, 110, 400, "none", 0) + path("M1000 190 L1110 190 L1110 590 L1000 590 Z", "none", "#8a7a62", 3)
    b += "".join(line(1014, 250 + i * 18, 1096 - (i % 3) * 12, 250 + i * 18, "#4a4036", 3) for i in range(16)) + rect(1018, 202, 74, 32, "#c8603c", 3) + circ(1055, 218, 9, "#f6f0e0") + path("M1040 204 L1070 204 L1066 192 L1044 192 Z", "#2a2420")
    b += poplar(150, 700, 520) + poplar(1480, 720, 500) + poplar(1410, 700, 380)
    b += woman(560, 830, 1.2, 1, dress="#e8c4d0", hat="straw", arm=[(20, 60), (40, 30)]) + mary(680, 850, 1.22, 1, dress="#e3d9e4", hat="straw")
    b += man(1000, 850, 1.25, 1, coat="#8a8a7a", trousers="#c8c0a8", hat="cap", arm=[(20, 50), (46, 10)]) + grushnitsky(1180, 860, 1.25, -1, coat="#2f4a38", chain=True) + epaulets(1180, 860, 1.25, -1)
    b += man(330, 860, 1.2, 1, coat="#6a5a48", hat="cap") + ligovskaya(1410, 850, 1.15, -1, arm=[(20, 60), (50, 70)])
    return svg(b)


def pm49_marys_lit_window_from_the_balcony():
    b = sky("night") + stars(9, 70, 300) + rect(0, 0, W, 900, "#00000000")
    b += mountains(260, ("#1c2240", "#161a34", "#10142a"), 8, snow=False, amp=90, layers=2)
    b += rect(0, 300, W, 600, "#1a1a28") + path("M0 380 L1600 380 L1600 330 L0 330 Z", "#12121c")
    b += rect(320, 120, 960, 620, "#2e2a36") + rect(300, 100, 1000, 40, "#1e1a26") + rect(300, 740, 1000, 30, "#3a3440")
    # the lit window with the half-drawn curtain
    b += rect(560, 260, 440, 400, "#2a1a14") + rect(580, 280, 400, 360, "#ffc873") + glow(780, 460, 500, "#ffb860", .5)
    b += rect(580, 280, 400, 360, "#e8a860", 0, op(.3)) + rect(580, 560, 400, 80, "#9a4a3a") + rect(580, 500, 130, 70, "#f0e8d8") + rect(600, 540, 360, 30, "#c79a4a", 0, op(.0))
    b += woman(780, 640, .72, -1, dress="#f0e8e0", hair="#241a1c", style="bun", sit=True, shawl="#b01c34", arm=[(18, 60), (24, 96)])
    b += rect(720, 524, 70, 10, "#241a1c") + path("M700 520 L760 520 L740 510 Z", "#f8f4ea")
    b += path("M570 270 L690 270 C690 380 640 470 626 650 L570 650 Z", "#7a2a3a") + path("M1010 270 L890 270 C900 340 940 420 950 650 L1010 650 Z", "#7a2a3a") + line(580, 262, 1000, 262, GOLD, 8)
    b += rect(560, 650, 440, 24, "#3a2a22")
    # balcony above with knotted shawls
    b += rect(1040, 130, 230, 18, "#4a3a30") + "".join(rect(1046 + i * 36, 70, 6, 60, "#4a3a30") for i in range(7)) + rect(1040, 66, 230, 8, "#4a3a30")
    b += path("M1140 148 C1130 260 1150 330 1130 420 C1120 480 1100 540 1110 660", "none", "#d8a8b8", 9) + path("M1170 148 C1180 220 1160 290 1176 400", "none", "#b8c8d8", 8)
    b += circ(1134, 330, 9, "#d8a8b8") + circ(1176, 330, 9, "#b8c8d8") + circ(1120, 520, 9, "#d8a8b8")
    b += tree(250, 900, 560, "#10101a", ("#1a2a28", "#1e3030", "#142220"), seed=3) + poplar(1450, 900, 640, ("#101c1c", "#162424"))
    b += ell(500, 860, 260, 50, "#14201c") + ell(1100, 880, 300, 50, "#101a18") + tufts(3, 780, 880, 20, "#1e2e28")
    b += pechorin(450, 880, 1.15, 1, coat="#12121c", arm=[(20, 60), (60, 40)]) + shadow(450, 884, 80, 10, .4)
    return svg(b)


def pm51_breakfast_overheard_at_restaurant_door():
    b = sky("day") + hill(380, "#6a9a58", 5, 20) + ground(450, "#8aa070", "#6a8458", 6, "#5a7a48")
    # lime avenue outside, left
    b += "".join(tree(60 + i * 170, 560 + i * 10, 400 - i * 12, "#3a2a1c", ("#3a7a44", "#4a8a4c", "#2a6a3c"), seed=i + 2) for i in range(4))
    b += path("M0 700 C300 640 600 620 800 610 L800 900 L0 900 Z", "#c4b890", e=op(.7))
    for x, y in ((250, 760), (470, 730)):
        b += (man(x, y, .8, 1, coat="#8a8a7a", trousers="#b8b098", hat="cap", arm=[(20, 50), (50, 20)]) + cup(*at(x, y, .8, 1, 54, -150), .5)) if x == 250 else woman(x, y, .78, 1, dress="#a8c4a8", hat="straw", arm=[(20, 60), (50, 30)]) + cup(*at(x, y, .78, 1, 50, -150), .5)
    # restaurant frontage with the door of the corner room
    b += rect(780, 60, 820, 560, "#e8dcc0") + path("M760 64 L860 20 L1600 20 L1600 64 Z", "#8a4a3a") + rect(780, 560, 820, 60, "#8a7a62")
    b += rect(1090, 190, 300, 370, "#2a1a14") + rect(1100, 200, 280, 350, "#3a2a22") + glow(1240, 400, 260, "#ffc873", .25)
    for i, (x, col) in enumerate(((1120, "#6a6a60"), (1180, "#3a4254"), (1250, "#2f4a38"), (1320, "#59593e"))):
        b += man(x, 556, .5, -1, coat=col, hair="#3a2a1c", moust="#3a2a1c", arm=[(18, 50), (40, 40)]) if i % 2 == 0 else man(x, 540, .5, 1, coat=col, hair="#4a3a2a", sit=False)
    b += rect(820, 170, 190, 200, "#59627a") + line(915, 170, 915, 370, "#4a3a2a", 8) + line(820, 270, 1010, 270, "#4a3a2a", 6)
    b += rect(1400, 170, 190, 200, "#59627a") + line(1495, 170, 1495, 370, "#4a3a2a", 8) + line(1400, 270, 1590, 270, "#4a3a2a", 6)
    # breakfast table
    b += table(1010, 700, 360, 190, "#f4efe2") + plate(930, 700, "#b8602c", .7) + plate(1090, 704, "#c89048", .7) + cup(1010, 696, .8) + bottle(1170, 698, .6, "#4a6a8a")
    b += chair(760, 860, 1.1, 1) + vera_husband(780, 850, 1.1, 1, sit=True, coat="#3a3a34", arm=[(24, 56), (60, 52)])
    b += chair(1290, 862, 1.1, -1) + pechorin(1270, 852, 1.15, -1, sit=True, coat="#3a3f50", hat="cap", arm=[(20, 56), (54, 60)])
    return svg(b)


def pm52_grushnitskys_slander_and_challenge():
    b = wall("#8a7a5a", "#96866a", "#5a3a24", 640) + rect(0, 0, W, 8, "#5a3a24")
    b += window(120, 150, 230, 300, ("#9ec4e0", "#e8f0f4"), rain=False, garden=True, curtain="#7a5a3a") + light_pool(700, 830, 700, 60, "#fff0c0", .2)
    # open doorway, bright morning behind Pechorin
    b += rect(1170, 120, 330, 520, "#f4ecd2") + rect(1150, 100, 370, 30, "#3a2418") + rect(1150, 100, 30, 560, "#3a2418") + rect(1490, 100, 30, 560, "#3a2418")
    b += glow(1340, 400, 400, "#fff4c8", .4) + poplar(1380, 640, 300) + poplar(1450, 640, 240) + rect(1170, 590, 330, 60, "#c4b890")
    b += rug(560, 860, 560, "#5a2a2c") + table(560, 600, 640, 210, "#7a3a3a")
    for i, x in enumerate((290, 400, 510, 620, 730, 840)):
        b += man(x, 640, .82, 1 if i < 3 else -1, coat=("#3a4254", "#2f4a38", "#6a6a60", "#37303f", "#59593e", "#3a4254")[i], hair=("#3a2a1c", "#100c14", "#4a3a2a")[i % 3], moust="#3a2a1c", sit=False)
    b += plate(400, 596, "#b8602c", .6) + cup(560, 596, .7) + bottle(700, 596, .6)
    b += shadow(560, 862, 110, 14) + grushnitsky(560, 870, 1.3, 1, coat="#2f4a38", chain=True, arm=[(30, 50), (50, 10)]) + epaulets(560, 870, 1.3, 1)
    b += ell(*at(560, 870, 1.3 * 1.03, 1, 6, -330), 24, 18, "#d8604a", op(.35))
    b += dragoon(760, 878, 1.32, 1, arm=[(20, 70), (-4, 100)])
    b += shadow(1260, 880, 100, 14) + pechorin(1260, 880, 1.38, -1, arm=[(16, 64), (28, 104)])
    return svg(b)


def pm53_porch_challenge_and_vera_husband():
    b = sky("day") + hill(380, "#6a9a58", 4, 20) + ground(450, "#8aa070", "#6a8458", 6, "#5a7a48")
    b += rect(0, 120, W, 440, "#e8dcc0") + path("M0 124 L1600 124 L1600 60 L0 60 Z", "#8a4a3a") + rect(0, 520, W, 40, "#8a7a62")
    b += rect(560, 220, 420, 300, "#2a1a14") + rect(570, 230, 400, 290, "#4a3a2e") + glow(770, 400, 240, "#ffc873", .22)
    b += rect(60, 200, 200, 210, "#59627a") + line(160, 200, 160, 410, "#4a3a2a", 8) + rect(1220, 200, 200, 210, "#59627a") + line(1320, 200, 1320, 410, "#4a3a2a", 8)
    b += rect(1000, 150, 18, 370, "#c8b898") + rect(540, 150, 18, 370, "#c8b898")
    # steps
    for i in range(4):
        b += rect(380 - i * 20, 560 + i * 54, 900 + i * 40, 56, ("#b0a488", "#a89c80", "#9c9074", "#908468")[i])
    b += poplar(1520, 760, 500) + poplar(80, 780, 420)
    b += shadow(760, 800, 90, 12) + dragoon(660, 800, 1.2, -1, coat="#3f5e3c", tilt=10, arm=[(14, 70), (4, 110)]) 
    b += ell(*at(660, 800, 1.2 * 1.04, -1, 6, -340), 28, 22, "#c4c890", op(.3))
    b += pechorin(920, 810, 1.3, -1, arm=[(26, 60), (50, 50)]) + vera_husband(1160, 830, 1.25, -1, coat="#3a3a34", tilt=-8, arm=[(30, 40), (86, 66)])
    b += circ(*at(1160, 830, 1.25, -1, 52, -255 + 50), 6, "#8ab0d0", op(.0))
    b += man(300, 850, .82, 1, coat="#6a6a60", hat="cap", arm=[(20, 50), (40, 60)]) + woman(1480, 560, .6, -1, dress="#a8c4a8", hat="straw")
    return svg(b)


def pm55_werner_reports_the_conspiracy():
    b = wall("#4a5a52", "#566a60", "#3a2a1c", 640)
    b += rect(980, 120, 420, 420, "#2a1a14") + vgrad(996, 136, 388, 388, "#f4d8a0", "#fff4d8") + line(1190, 136, 1190, 524, "#2a1a14", 12) + line(996, 300, 1384, 300, "#2a1a14", 10)
    b += path("M960 560 L1420 560 L1700 900 L700 900 Z", "#f4d890", e=op(.25))
    b += rect(150, 160, 200, 300, "#3a2418") + rect(170, 180, 160, 100, "#6a4a30") + circ(250, 240, 26, "#c79a4a", op(.0))
    # sofa
    b += rect(180, 560, 520, 100, "#5a3a40", 14) + rect(170, 470, 540, 110, "#6a4a50", 16) + rect(170, 640, 540, 20, "#2a1a14")
    b += table(1140, 680, 260, 140, "#e9e2d0") + cup(1100, 674, .8) + notebook(1190, 672, .6)
    b += shadow(560, 880, 220, 16, .3)
    # Pechorin lounging with a pipe, calm
    b += pechorin(420, 650, 1.15, 1, sit=True, arm=[(26, 60), (70, 50)], arm2=[(-4, 60), (34, 90)])
    b += line(*at(420, 650, 1.15 * 1.02, 1, 70, -277 + 50), 560, 600, "#4a3020", 6) + circ(566, 604, 12, "#4a3020")
    b += smoke(580, 580, 4, .9, "#d8d0c4", .35)
    b += werner(980, 880, 1.45, -1, coat="#232830", hat=None, arm=[(24, 50), (56, 20)], arm2=[(-4, 66), (8, 110)])
    b += ell(960, 876, 30, 12, "#101014") + ell(1012, 876, 30, 12, "#101014") + rect(932, 850, 40, 16, "#101014", 3) + rect(990, 850, 40, 16, "#101014", 3)
    b += rect(*at(980, 880, 1.45 * .88, -1, 10, -330), 0, 0, "#000")
    b += shadow(1000, 884, 100, 12, .5) + path("M1020 884 L1400 910 L1200 920 Z", "#000", e=op(.15))
    return svg(b)


def pm56_night_before_the_duel_reflections():
    b = wall("#2c2630", "#362e3a", "#1c1214", 700) + rect(0, 0, W, H, "#0a0610", 0, op(.35))
    b += window(1150, 160, 260, 320, ("#05060f", "#10142a"), rain=False, garden=False, curtain=None) + stars(4, 10, 460)
    b += door(120, 700, 210, 440, "#3a2418") + rect(222, 440, 22, 50, "#c79a4a") + circ(232, 470, 8, "#c79a4a") + path("M226 456 l-16 -24 l10 0 Z", "#c79a4a")
    b += glow(760, 520, 700, "#ffb860", .45) + light_pool(760, 840, 600, 60, "#ffd890", .25)
    b += table(780, 640, 520, 200, "#2a2a3a") + notebook(700, 632, 1.4, -4) + candle(900, 632, 1.4) + path("M980 626 L1060 614 L1056 628 L982 640 Z", "#3a2a1c") + rect(1010, 604, 70, 22, "#1c1410", 3)
    b += paper(560, 628, 90, 60, 8) + bottle(1040, 624, .8, "#3a4a5a")
    b += chair(700, 870, 1.4, 1, "#3a2a2a") + shadow(740, 872, 200, 16, .4) + pechorin(700, 872, 1.45, 1, sit=True, tilt=8, arm=[(30, 70), (86, 100)], arm2=[(-4, 60), (40, 96)])
    b += rug(760, 880, 520, "#3a1c24")
    return svg(b)


def pm57_fortress_n_rainy_window():
    b = rect(0, 0, W, 700, "#6a5a48") + "".join(rect(x, 0, 6, 700, "#5a4a38") for x in range(0, W, 60)) + vgrad(0, 700, W, 200, "#4a3626", "#2a1c14")
    b += window(760, 130, 620, 470, ("#8a929c", "#cfd6dc"), rain=True, garden=False, curtain=None, seed=7)
    b += rect(780, 300, 580, 220, "#8a929c", 0, op(.55)) + circ(1000, 250, 30, "#e8d898", op(.8)) + circ(1000, 250, 50, "#e8d898", op(.25))
    b += rect(780, 440, 580, 150, "#98a4a8", 0, op(.6)) + path("M780 520 C900 440 1000 500 1140 450 C1240 420 1320 480 1360 470 L1360 590 L780 590 Z", "#8a9a94", e=op(.55))
    b += rect(1360, 118, 50, 480, "#4a3626", 2, op(.9)) + path("M1360 118 L1330 130 L1330 590 L1360 598 Z", "#5a4630") + rect(746, 118, 18, 480, "#4a3626")
    b += rect(740, 598, 700, 20, "#3a261c")
    # peg with an absent hunter's things: Maxim's coat and burka
    b += rect(140, 180, 14, 14, "#2a1c14") + rect(250, 180, 14, 14, "#2a1c14") + rect(100, 170, 220, 12, "#4a3626") + path("M130 180 L130 400 L190 400 L190 180 Z", "#59593e") + path("M240 180 L270 180 L300 460 L220 460 Z", "#2a2420")
    b += table(560, 650, 420, 180, "#5a4636") + notebook(530, 642, 1.3, 0) + cup(660, 640, .9) + candle(450, 644, .8)
    b += chair(600, 880, 1.3, 1, "#4a3626") + shadow(640, 882, 180, 14, .4) + pechorin(600, 880, 1.4, 1, sit=True, coat="#2f3850", arm=[(24, 60), (66, 74)], arm2=[(-4, 60), (30, 94)])
    b += rain(5, 60, .35)
    return svg(b)


def pm59_morning_ride_into_the_gorge():
    b = sky("morning") + sun(300, 300, 50, "#fff0d0") + mountains(280, ("#9ab0c0", "#7a98a8", "#5a7a88"), 31, snow=True, amp=150)
    b += hill(560, "#5a8a58", 3, 26) + path("M0 560 C300 520 540 540 700 590 L700 900 L0 900 Z", "#4a7a48") + path("M1600 540 C1300 500 1000 540 840 590 L840 900 L1600 900 Z", "#3e6c40")
    b += path("M-10 260 C120 300 260 420 380 560 C470 660 560 780 640 900 L-10 900 Z", "#6a6258") + path("M1610 240 C1480 290 1340 400 1220 540 C1130 650 1040 780 980 900 L1610 900 Z", "#5a5a54")
    b += path("M-10 420 C120 470 240 560 330 700 L420 900 L-10 900 Z", "#7a7062", e=op(.7)) + path("M1610 400 C1470 450 1340 540 1250 690 L1180 900 L1610 900 Z", "#6a6a62", e=op(.7))
    b += "".join(tree(40 + i * 60, 760 + (i % 3) * 30, 260 + (i % 4) * 40, "#2e2018", ("#2f6a3c", "#3f7a44", "#285a34"), seed=i) for i in range(4))
    b += "".join(tree(1500 - i * 60, 770 + (i % 3) * 30, 260 + (i % 4) * 40, "#2e2018", ("#2f6a3c", "#3f7a44", "#285a34"), seed=i + 8) for i in range(4))
    # a half-overgrown road and a noisy stream
    b += path("M600 900 C740 800 780 720 760 640 C750 600 760 580 780 570 L820 580 C800 600 820 640 860 720 C920 800 960 860 1060 900 Z", "#b8a07c")
    b += path("M300 760 C600 720 1000 720 1400 790 L1400 840 C1000 780 600 780 300 820 Z", "#7ab0c8") + "".join(path(f"M{360+i*70} {770+(i%3)*14} q20 -10 40 0", "none", "#f4f8fa", 4, op(.8)) for i in range(15))
    b += g(fortress(580, 360, 800), 0, 0, 1, 1, op(.9))
    # horsemen in the stream, galloping toward the gorge
    b += shadow(560, 850, 240, 14, .25) + rider(werner, 520, 860, 1.1, 1, "#6a3c24", .95, hat="papakha", coat="#6a6a60", arm=[(26, 60), (60, 90)], arm2=[(22, 66), (56, 92)])
    b += shadow(1020, 880, 240, 14, .25) + rider(pechorin, 980, 880, 1.2, 1, "#2a2220", 1.0, hat="papakha", cloak="#3a3228", arm=[(24, 60), (60, 80)])
    for hx in (480, 540, 620, 940, 1000, 1080):
        b += ell(hx, 862, 30, 8, "#f4f8fa", op(.75))
    return svg(b)


def bushes(seed, n, y0, y1, x0=0, x1=W, cols=("#3a5a34", "#4a6a3c", "#2e4a2c")):
    r = R(seed)
    return "".join(ell(r.uniform(x0, x1), r.uniform(y0, y1), r.uniform(30, 70), r.uniform(20, 40), r.choice(cols)) for _ in range(n))


def pm61_meeting_at_foot_of_the_rock():
    b = sky("morning") + sun(1250, 230, 44, "#fff0d0") + mountains(300, ("#a0b0c0", "#8098a8", "#607888"), 41, snow=True, amp=120)
    b += hill(560, "#6a8a58", 3, 20) + ground(600, "#6a8a54", "#3e5a34", 4)
    # the steep rock on the left with a zigzag path up to the ledge
    b += cliff(-60, 100, 980, 620, "#7a6e62", 7) + path("M-60 720 L-60 260 C80 220 220 150 340 120 C480 90 600 120 700 170 C780 230 860 300 920 720 Z", "#7a6e62")
    b += path("M340 120 C480 90 600 120 700 170 C640 190 520 200 420 220 C380 180 360 150 340 120 Z", "#c8b088") + path("M340 120 C480 90 600 120 700 170", "none", "#8a7450", 4, op(.5))
    b += path("M780 700 C720 640 640 620 560 590 C480 560 440 520 520 480 C600 440 560 400 480 370 C400 340 360 300 440 250", "none", "#d4bc92", 20) + path("M780 700 C720 640 640 620 560 590 C480 560 440 520 520 480 C600 440 560 400 480 370 C400 340 360 300 440 250", "none", "#8a7450", 3, op(.4))
    b += path("M300 700 L260 300 M520 700 L470 260 M700 700 L660 300", "none", "#00000030", 6)
    b += bushes(4, 12, 640, 720, 900, 1300) + bushes(6, 8, 700, 760, 0, 900, ("#3a5a34", "#2e4a2c"))
    # three men waiting on the ledge, far above
    b += dragoon(470, 190, .3, 1) + grushnitsky(560, 180, .3, 1, coat="#2f4a38") + man(630, 176, .3, -1, coat="#6a6a60", hat="cap", wide=1.5, hair="#4a3a2a")
    # horses tied in the bushes
    b += horse(1100, 740, .62, -1, "#6a3c24") + horse(1230, 750, .6, -1, "#3a2a22") + horse(1340, 740, .58, -1, "#8a6a4a") + bushes(9, 10, 700, 760, 1000, 1450) + rect(1060, 690, 4, 40, "#3a2a1c")
    b += shadow(1000, 870, 230, 14, .3) + pechorin(1000, 880, 1.4, -1, hat="cap", arm=[(30, 40), (46, 24)], arm2=[(-4, 66), (0, 110)])
    wx, wy = at(1000, 880, 1.4 * 1.02, -1, 46, -277 + 24)
    b += circ(wx, wy - 10, 9, "#e8c46a") + circ(wx, wy - 10, 5, "#fff6d8")
    b += werner(1250, 890, 1.4, -1, hat="papakha", coat="#6a6a60", arm=[(20, 60), (30, 100)]) + shadow(1250, 892, 100, 12, .3)
    return svg(b)


def pm62_conditions_set_at_the_cliff_foot():
    b = sky("morning") + mountains(340, ("#a0b0c0", "#8098a8", "#607888"), 45, snow=True, amp=100, layers=2) + hill(600, "#6a8a58", 9, 20) + ground(640, "#6a8a54", "#3e5a34", 3)
    b += cliff(900, 0, 800, 760, "#7a6e62", 11) + path("M900 760 L900 200 C1000 160 1100 120 1200 90 C1300 60 1500 80 1700 50 L1700 760 Z", "#7a6e62")
    b += rect(1100, 90, 320, 22, "#c8b088") + path("M1100 112 L1420 112", "none", "#8a7450", 4, op(.5)) + path("M1090 90 L1430 80 L1420 112 L1100 112 Z", "#c8b088")
    b += path("M900 760 L900 200 L1100 150 L1000 760 Z", "#00000030") + path("M1250 700 L1210 120 M1500 760 L1450 80", "none", "#00000030", 8)
    b += bushes(2, 9, 720, 800, 900, 1600) + bushes(5, 6, 800, 880, 0, 500, ("#3a5a34", "#2e4a2c"))
    b += shadow(520, 880, 240, 16, .3) + pechorin(420, 880, 1.45, 1, hat="cap", arm=[(30, 30), (66, -90)], arm2=[(-4, 66), (0, 110)])
    b += grushnitsky(760, 880, 1.4, -1, coat="#7d7e82", hat=None, tilt=-4, arm=[(14, 68), (20, 112)]) + dragoon(1000, 870, 1.3, -1, arm=[(14, 70), (4, 110)])
    b += man(620, 890, 1.25, 1, coat="#6a6a60", hat="cap", wide=1.5, hair="#4a3a2a", moust="#4a3a2a") + werner(280, 892, 1.3, 1, hat="papakha", coat="#6a6a60")
    b += horse(1350, 840, .6, -1, "#6a3c24") + bushes(14, 5, 820, 860, 1250, 1500)
    return svg(b)


def pm64_the_ledge_before_the_shots():
    b = vgrad(0, 0, W, 520, "#f0c890", "#f8e6c0") + sun(1100, 270, 54, "#fff8e0") + glow(800, 400, 900, "#ffd890", .3)
    for k, (y0, col) in enumerate(((360, "#c8a6a8"), (420, "#a8a0b8"), (470, "#8a90ac"), (520, "#707a9c"))):
        b += mountains(y0, (col,), 50 + k, snow=(k < 2), amp=100 - k * 14, layers=1)
        b += mist(y0 + 60, 50, "#fff0d0", .35, k)
    b += elbrus(430, 470, 400, 300)
    b += path("M0 560 L1600 560 L1600 640 L0 640 Z", "#8a90ac", e=op(.0)) + mist(600, 120, "#f6dcb0", .55, 12)
    # the ledge: sand, a dark chasm in front
    b += rect(0, 640, W, 260, "#1a1420") + sandy_ledge([(230, 660), (1370, 660), (1480, 760), (1330, 810), (270, 810), (130, 750)])
    b += path("M0 640 L230 660 L130 750 L270 810 L330 900 L0 900 Z", "#2a2030") + path("M1600 640 L1370 660 L1480 760 L1330 810 L1270 900 L1600 900 Z", "#2a2030")
    b += shadow(540, 790, 90, 10, .3) + pechorin(520, 790, 1.12, 1, hat="cap", arm=[(20, 60), (30, 104)])
    b += shadow(1100, 790, 90, 10, .3) + grushnitsky(1100, 790, 1.12, -1, coat="#7d7e82", arm=[(20, 62), (30, 106)])
    b += werner(800, 780, 1.14, 1, hat="papakha", coat="#6a6a60", arm=[(20, 40), (36, -30)]) + shadow(800, 780, 80, 10, .3)
    cx, cy = at(800, 780, 1.14 * .88, 1, 36, -(140 + 122) * 1 * 1 + 0 - 30 + 62)
    b += circ(cx, cy - 6, 10, "#f4f4f8") + glow(cx, cy - 6, 70, "#ffffff", .6)
    b += dragoon(300, 790, 1.05, 1, arm=[(14, 70), (4, 110)]) + man(1290, 790, 1.05, -1, coat="#6a6a60", hat="cap", wide=1.5, hair="#4a3a2a", moust="#4a3a2a")
    return svg(b)


def ledge_back(sunx=300, tone=0):
    """Golden morning sky with layered peaks and mist, for the duel ledge (the viewer is at the level of the peaks)."""
    b = vgrad(0, 0, W, 560, "#f2c288", "#faecc8") + sun(sunx, 300, 50, "#fff8e0") + glow(800, 420, 900, "#ffd890", .3)
    for k, (y0, col) in enumerate(((380, "#cfa8a0"), (440, "#aa9eb4"), (490, "#8a8eaa"), (540, "#6e789a"))):
        b += mountains(y0, (col,), 60 + k + tone, snow=(k < 2), amp=100 - k * 14, layers=1) + mist(y0 + 50, 46, "#fff0d0", .35, k + tone)
    return b


def pm65_ledge_after_the_first_shot():
    b = ledge_back(1250, 3) + elbrus(250, 520, 460, 340) + mist(580, 120, "#f6dcb0", .5, 4)
    b += rect(0, 700, W, 200, "#1a1420") + sandy_ledge([(0, 700), (1180, 700), (1330, 780), (1250, 860), (0, 880)])
    b += path("M1180 700 L1330 780 L1250 860 L1310 900 L1600 900 L1600 700 Z", "#2a2030")
    # thin powder smoke drifting over the brink
    b += ell(1290, 650, 70, 18, "#e8e4e0", op(.35)) + ell(1340, 610, 50, 12, "#e8e4e0", op(.28)) + ell(1390, 575, 34, 9, "#e8e4e0", op(.2))
    b += shadow(1180, 860, 90, 12, .3) + pechorin(1120, 860, 1.35, -1, hat="cap", arm=[(14, 64), (24, 104)], arm2=[(-8, 62), (4, 110)])
    gx = 640
    b += shadow(gx, 860, 100, 12, .3) + dragoon(gx - 220, 860, 1.4, 1, tilt=-6, arm=[(30, 60), (88, 80)]) + man(gx + 240, 860, 1.35, -1, coat="#6a6a60", hat="cap", wide=1.5, hair="#4a3a2a", moust="#4a3a2a", arm=[(30, 60), (82, 80)])
    b += grushnitsky(gx, 860, 1.42, -1, coat="#7d7e82", tilt=4, arm=[(14, 70), (24, 118)], arm2=[(-8, 60), (4, 110)])
    px, py = at(gx, 860, 1.42 * 1.03, -1, 24, -(140 + 122) * 1.03 + 118)
    b += path(f"M{px:.0f} {py:.0f} l{-34*-1:.0f} 8 l-4 10 l-30 -6 Z", "#2a2428") + circ(px, py, 10, SKIN)
    return svg(b)


def pm66_the_pistol_reloaded():
    b = ledge_back(620, 7) + elbrus(1300, 520, 420, 300) + mist(590, 120, "#f6dcb0", .5, 6)
    b += rect(0, 690, W, 210, "#1a1420") + sandy_ledge([(80, 700), (1520, 700), (1440, 800), (1500, 880), (100, 880), (170, 790)])
    b += path("M0 690 L80 700 L170 790 L100 880 L0 900 Z", "#2a2030") + path("M1600 690 L1520 700 L1440 800 L1500 880 L1600 900 Z", "#2a2030")
    b += shadow(330, 870, 100, 12, .3) + grushnitsky(330, 870, 1.4, 1, coat="#7d7e82", tilt=14, arm=[(14, 70), (20, 112)])
    b += shadow(760, 860, 140, 12, .3) + man(760, 870, 1.5 * .88, 1, hair="#141018", style="short", wide=.78, hat="papakha", coat="#6a6a60", trousers="#1a1c22", tall=.6, tilt=10, arm=[(26, 40), (60, 60)], arm2=[(10, 50), (46, 70)])
    wx, wy = at(760, 870, 1.5 * .88, 1, 60, -(140 + 122) * .6 + 60)
    b += path(f"M{wx:.0f} {wy:.0f} l50 -12 l4 12 l-48 10 Z", "#2a2428") + g(path("M-10 0 L10 0 L14 -34 L-14 -34 Z", "#8a5a30") + rect(-4, -44, 8, 10, "#c79a4a"), wx + 70, wy + 26, 1, 1)
    b += dragoon(1080, 870, 1.4, -1, arm=[(20, 20), (60, -70)], arm2=[(10, 30), (50, -30)]) + shadow(1080, 872, 100, 12, .3)
    b += pechorin(1390, 870, 1.3, -1, hat="cap", arm=[(26, 54), (-14, 66)], arm2=[(-26, 60), (14, 70)]) + shadow(1390, 872, 90, 12, .3)
    return svg(b)


def pm68_two_notes_werner_and_vera():
    b = wall("#36303c", "#40384a", "#241810", 650) + rect(0, 0, W, H, "#0a0610", 0, op(.3))
    b += window(1000, 150, 240, 300, ("#05060f", "#10142a"), rain=False, garden=False, curtain="#4a2430") + stars(6, 8, 440)
    b += glow(500, 520, 620, "#ffb860", .4) + light_pool(500, 850, 520, 60, "#ffd890", .22)
    b += table(520, 640, 560, 200, "#3a2a30") + candle(660, 634, 1.2) + paper(450, 632, 80, 54, -8) + paper(560, 626, 68, 50, 6, "#f6ecdc", "#b01c34") + cup(380, 632, .9)
    b += chair(380, 870, 1.35, 1, "#3a2a2a") + shadow(430, 872, 180, 14, .4) + pechorin(380, 870, 1.4, 1, sit=True, arm=[(30, 70), (84, 100)], arm2=[(-4, 60), (40, 96)])
    # servant in the lit doorway
    b += rect(1180, 190, 300, 480, "#e8c88a") + glow(1330, 420, 300, "#ffd890", .3) + rect(1160, 170, 340, 24, "#2a1a14") + rect(1160, 170, 24, 500, "#2a1a14") + rect(1476, 170, 24, 500, "#2a1a14")
    b += servant(1330, 700, 1.25, 1, coat="#5a4a3a", arm=[(18, 62), (38, 70)])
    return svg(b)


def pm69_veras_letter_continued():
    # dusk gallop on the stony road, the Podkumok roaring, a black cloud on the western ridge
    b = vgrad(0, 0, W, 600, "#2a2438", "#c8744a") + glow(1250, 480, 500, "#e8924a", .35)
    b += path("M900 0 L1600 0 L1600 460 C1500 500 1380 470 1260 500 C1160 520 1040 480 960 400 C880 300 880 120 900 0 Z", "#1a1622") + ell(1200, 200, 380, 120, "#14101c", op(.9)) + ell(1000, 140, 220, 80, "#1e1828", op(.9))
    b += mountains(380, ("#4a3a58", "#33284a", "#221a38"), 61, snow=False, amp=150)
    b += cliff(-80, 260, 560, 640, "#2e2630", 9) + cliff(1180, 340, 520, 560, "#2a222c", 3)
    b += path("M0 700 C300 640 700 620 1000 640 C1300 660 1500 700 1600 740 L1600 900 L0 900 Z", "#2e2a2c")
    b += path("M0 800 C400 760 900 770 1600 820 L1600 900 L0 900 Z", "#8a9aa4", e=op(.75)) + "".join(path(f"M{40+i*90} {810+(i%4)*14} q22 -14 44 0 q22 14 44 0", "none", "#f4f8fa", 4, op(.75)) for i in range(18))
    b += path("M-60 900 C300 760 700 700 1100 690 C1300 685 1500 700 1700 720 L1700 770 C1500 750 1300 745 1100 750 C800 760 500 820 200 900 Z", "#8a7a6a") + boulders(3, 16, 690, 780)
    # the galloping rider
    b += '<g transform="rotate(-6 900 700)">' + horse(900, 720, 1.25, 1, "#4a2e24") + pechorin(900 - 4, 720 - 190 * 1.25 + 100 * 1.25 - 10, 1.25, 1, sit=True, hat="papakha", cloak="#2a2620", tilt=10, arm=[(36, 50), (80, 80)]) + "</g>"
    b += "".join(ell(770 + i * 14, 690 + i * 16, 5, 4, "#f4f8fa", op(.8)) for i in range(6))
    b += "".join(line(520 - i * 30, 640 + i * 22, 640 - i * 30, 650 + i * 22, "#d8c8b8", 4, op(.4)) for i in range(4))
    b += ell(500, 740, 160, 34, "#a8967a", op(.35)) + ell(440, 720, 100, 24, "#a8967a", op(.3))
    return svg(b)


def horse_down(x, y, s=1.0, flip=1, col="#2a1c1e"):
    """A horse fallen on its side on the road: round flank, stiff legs, neck and head stretched on the ground."""
    b = ell(0, -60, 150, 62, col) + ell(-20, -78, 110, 30, "#ffffff", op(.06))
    for a, c in ((-80, -150), (-40, -118), (50, 150), (90, 190)):
        b += path(f"M{a} -40 L{(a+c)/2:.0f} -20 L{c} {-6 + abs(a) % 20}", "none", col, 18) + ell(c, -4 + abs(a) % 20, 12, 7, INK)
    b += path("M120 -80 C170 -70 210 -40 250 -20 L284 -14 L286 6 L240 8 C190 0 150 -30 110 -36 Z", col) + path("M130 -90 C170 -80 200 -50 236 -24", "none", INK, 12)
    b += path("M-140 -70 C-190 -64 -210 -40 -230 -14", "none", INK, 16)
    return g(b, x, y, s, flip)


def lying_man(fn, x, y, s=1.0, **k):
    return f'<g transform="translate({x:.0f} {y:.0f}) rotate(90)">{fn(0, 0, s, 1, **k)}</g>'


def pm71_dead_horse_and_tears_on_the_steppe():
    b = sky("night") + stars(2, 70, 380) + moon(1240, 150, 40) + mountains(350, ("#2a3252", "#1e2442", "#161a34"), 71, snow=True, amp=150)
    b += mist(520, 90, "#6a7aa0", .25, 4) + hill(560, "#1e2a2c", 3, 22) + ground(620, "#1c2a28", "#0c1414", 8, "#2a3c34")
    b += path("M-60 900 C300 800 640 760 820 730 C940 710 1020 690 1100 650 C1180 610 1300 580 1700 560 L1700 640 C1360 650 1240 670 1160 720 C1060 790 900 800 760 850 C600 890 400 900 300 920 Z", "#4a4a4a", e=op(.8))
    b += path("M380 900 L430 760 L1200 700 L1500 900 Z", "#0a1214", e=op(.0))
    b += tufts(4, 640, 880, 40, "#2a4036") + tufts(8, 780, 890, 24, "#34503f")
    # a lamp-lit window far away (the house at the settlement)
    b += rect(140, 590, 90, 60, "#1a1a22") + rect(160, 606, 24, 24, "#ffc873") + glow(172, 618, 80, "#ffc873", .5)
    b += horse_down(1000, 735, 1.15, -1) + shadow(1000, 738, 190, 16, .5)
    # wet grass in the foreground, the man lying face down
    b += ell(500, 880, 260, 40, "#0c1a18") + lying_man(pechorin, 400, 810, .95, coat="#2a2a38", hat=None)
    b += tufts(12, 800, 890, 30, "#34503f") + tufts(15, 840, 898, 18, "#1c3028")
    return svg(b)


def pm72_werners_warning_at_night():
    b = wall("#2c2630", "#362e3a", "#1c1214", 650) + rect(0, 0, W, H, "#0a0610", 0, op(.25))
    # the open window: night view of the river, lime trees, lights across the water, the dark house of the princess
    b += rect(150, 120, 560, 560, "#2a1a14") + vgrad(176, 146, 508, 508, "#05060f", "#161a34") + stars(3, 14, 400)
    b += rect(176, 470, 508, 184, "#0e1220") + path("M176 540 C300 520 440 560 684 530 L684 654 L176 654 Z", "#2a3a52") + "".join(path(f"M{210+i*60} {580+(i%3)*14} q14 -6 28 0", "none", "#6a86a8", 3, op(.6)) for i in range(8))
    b += rect(470, 380, 150, 100, "#0a0c18") + path("M456 384 L545 340 L634 384 Z", "#0a0c18") + rect(500, 410, 22, 26, "#141830")
    for lx, ly in ((250, 440), (300, 452), (360, 436), (630, 470)):
        b += glow(lx, ly, 34, "#ffc873", .8) + circ(lx, ly, 4, "#fff0c0")
    b += "".join(tree(200 + i * 70, 560, 220 + (i % 3) * 30, "#0a0c14", ("#0e1a1a", "#122220", "#0a1414"), seed=i) for i in range(3)) + tree(660, 580, 260, "#0a0c14", ("#0e1a1a", "#122220"), seed=9)
    b += path("M150 120 L176 146 L176 654 L150 680 Z", "#1c110d") + rect(176, 400, 508, 12, "#00000000") + path("M176 146 L260 150 L240 650 L176 654 Z", "#10101a", e=op(.8))
    b += rect(130, 680, 600, 20, "#3a261c") + light_pool(430, 860, 360, 40, "#9ab0d8", .1)
    b += chair(520, 870, 1.35, -1, "#3a2a2a") + shadow(470, 872, 160, 14, .4) + pechorin(480, 870, 1.4, -1, sit=True, coat="#14141c", shirt="#d8d4c8", arm=[(30, 70), (-30, 70)], arm2=[(-4, 60), (30, 96)], tilt=-4)
    # the door with the doctor leaving
    b += rect(1100, 180, 330, 500, "#e8c88a", 0, op(.9)) + glow(1260, 440, 320, "#ffd890", .3) + rect(1080, 160, 370, 24, "#2a1a14") + rect(1080, 160, 24, 530, "#2a1a14") + rect(1426, 160, 24, 530, "#2a1a14")
    b += shadow(1260, 705, 90, 10, .4) + werner(1260, 710, 1.35, 1, hat="papakha", coat="#232830", arm=[(14, 66), (24, 108)])
    return svg(b)


def drawing_room(wallc, stripe, daylight=True):
    b = wall(wallc, stripe, "#6a4a30", 650)
    b += window(1090, 130, 300, 340, ("#9ec4e0", "#e8f0f4") if daylight else ("#8a929c", "#cfd6dc"), rain=False, garden=True, curtain="#8a6a8a") + light_pool(1000, 860, 520, 60, "#fff0c0", .22)
    b += piano(330, 650, .95) + frame(520, 160, 220, 170, "#5a6a58") + frame(110, 150, 120, 160, "#6a5a48")
    b += rug(800, 860, 640, "#6a3a40")
    return b


def pm73_princess_ligovskaya_proposes():
    b = drawing_room("#c8b49c", "#d0bca4", True)
    b += table(790, 650, 340, 200, "#e9e2d0") + cup(720, 642, .9) + cup(880, 644, .9) + plate(790, 640, "#c89048", .6)
    b += armchair(560, 840, 1.25, 1, "#7a3a50") + shadow(580, 842, 160, 14, .3) + ligovskaya(560, 842, 1.38, 1, sit=True, dress="#4b3a5a", arm=[(40, 70), (104, 112)], arm2=[(10, 60), (50, 100)])
    b += armchair(1050, 850, 1.2, -1, "#4a5a4a") + shadow(1010, 852, 140, 14, .3) + pechorin(1010, 852, 1.3, -1, sit=True, tilt=4, arm=[(24, 56), (50, 64)], arm2=[(-4, 60), (30, 86)])
    b += ell(*at(560, 842, 1.38, 1, 34, -140 - 112 - 38 + 8), 20, 14, "#d86a5a", op(.3))
    return svg(b)


def pm74_last_talk_with_mary():
    b = wall("#8a8a92", "#989aa2", "#5a4a3a", 650)
    b += window(1000, 120, 330, 380, ("#8a929c", "#cfd6dc"), rain=False, garden=True, curtain="#6a5a7a") + light_pool(900, 860, 640, 60, "#e8f0f8", .18)
    b += frame(150, 160, 170, 230, "#5a6a58") + rug(700, 860, 520, "#4a3a50")
    b += armchair(480, 850, 1.5, 1, "#5a4a6a") + shadow(520, 852, 180, 14, .35) + mary(480, 850, 1.55, 1, sit=True, dress="#e8e0ea", tilt=-6, arm=[(30, 76), (80, 104)], arm2=[(10, 70), (60, 108)])
    b += shadow(1000, 880, 100, 14, .35) + pechorin(1020, 884, 1.5, -1, tilt=8, arm=[(16, 66), (28, 108)], arm2=[(-8, 62), (0, 112)])
    return svg(b)


NAMES = ["pm31_grushnitsky_dressing_for_ball", "pm32_walk_to_the_assembly_and_ballroom", "pm33_mazurka_and_supper_after_ball", "pm34_veras_carriage_on_the_road", "pm36_werner_visits_pechorin",
         "pm37_kislovodsk_narzan_valley", "pm38_vera_and_the_women", "pm39_ring_rock_and_the_ford", "pm40_mary_declares_on_the_ride_home", "pm42_conspiracy_overheard_at_the_window",
         "pm44_mary_at_the_well_rejected", "pm46_conjurer_poster_at_restaurant", "pm49_marys_lit_window_from_the_balcony", "pm51_breakfast_overheard_at_restaurant_door",
         "pm52_grushnitskys_slander_and_challenge", "pm53_porch_challenge_and_vera_husband", "pm55_werner_reports_the_conspiracy", "pm56_night_before_the_duel_reflections",
         "pm57_fortress_n_rainy_window", "pm59_morning_ride_into_the_gorge", "pm61_meeting_at_foot_of_the_rock", "pm62_conditions_set_at_the_cliff_foot", "pm64_the_ledge_before_the_shots",
         "pm65_ledge_after_the_first_shot", "pm66_the_pistol_reloaded", "pm68_two_notes_werner_and_vera", "pm69_veras_letter_continued", "pm71_dead_horse_and_tears_on_the_steppe",
         "pm72_werners_warning_at_night", "pm73_princess_ligovskaya_proposes", "pm74_last_talk_with_mary"]
PICTURES = {n: globals()[n] for n in NAMES}


def M(alt, focus, fx=None):
    return {"alt": alt, "focus": focus, "fx": fx}


META = {
    "pm31_grushnitsky_dressing_for_ball": M("Grushnitsky in a green dress uniform with huge gold epaulets and a chain admires himself before a tall mirror while Pechorin watches coolly from an armchair.", [[0.5, 0.45], [0.3, 0.3], [0.68, 0.5]], "flicker"),
    "pm32_walk_to_the_assembly_and_ballroom": M("In the lit ballroom Princess Mary in white holds a fan to her lips while Grushnitsky talks to her and Pechorin comes up behind.", [[0.45, 0.6], [0.28, 0.55], [0.68, 0.6]], "flicker"),
    "pm33_mazurka_and_supper_after_ball": M("Couples dance the mazurka under chandeliers; Pechorin dances with Mary in white while Grushnitsky glowers at the edge and officers whisper at a supper table.", [[0.5, 0.55], [0.93, 0.6], [0.08, 0.6]], "flicker"),
    "pm34_veras_carriage_on_the_road": M("On a morning street a carriage with Vera and her elderly husband drives away while Pechorin stands in the road watching it pass.", [[0.2, 0.7], [0.78, 0.6], [0.52, 0.65]], None),
    "pm36_werner_visits_pechorin": M("Doctor Werner and Pechorin sit at a tea table by a sunny window in Pechorin's lodging, Werner smiling slyly.", [[0.32, 0.65], [0.65, 0.65], [0.5, 0.7]], None),
    "pm37_kislovodsk_narzan_valley": M("A green valley at Kislovodsk with lime avenues and a stream; Pechorin at a window raises a lorgnette toward a distant balcony.", [[0.19, 0.55], [0.75, 0.4], [0.5, 0.65]], None),
    "pm38_vera_and_the_women": M("At dusk the Ligovskoys' carriage has arrived at the Kislovodsk house; the princess, Mary and Vera stand on the steps and Pechorin greets them.", [[0.62, 0.8], [0.8, 0.8], [0.5, 0.3]], None),
    "pm39_ring_rock_and_the_ford": M("Pechorin leads Mary's horse across a shallow river at sunset, with the rock called the Ring glowing behind and the cavalcade on the far bank.", [[0.5, 0.8], [0.44, 0.45], [0.75, 0.7]], None),
    "pm40_mary_declares_on_the_ride_home": M("At dusk on the mountain road Mary reins in her horse beside Pechorin while the rest of the party trots away ahead.", [[0.35, 0.65], [0.62, 0.65], [0.8, 0.7]], None),
    "pm42_conspiracy_overheard_at_the_window": M("Through an open window, drunken officers around a table with bottles, the dragoon captain and Grushnitsky among them, while a cloaked Pechorin listens in the dark outside.", [[0.5, 0.55], [0.07, 0.4], [0.65, 0.65]], "flicker"),
    "pm44_mary_at_the_well_rejected": M("At the Narzan well Mary clasps Pechorin's hands while Princess Ligovskaya and Vera's husband walk away among the promenaders.", [[0.45, 0.6], [0.8, 0.65], [0.5, 0.25]], None),
    "pm46_conjurer_poster_at_restaurant": M("Visitors in summer clothes read a long poster announcing a conjurer beside the restaurant door in the sun.", [[0.65, 0.4], [0.4, 0.8], [0.75, 0.8]], None),
    "pm49_marys_lit_window_from_the_balcony": M("At night Pechorin stands in the dark garden outside a lit window where Mary sits on her bed in a crimson shawl over a book; knotted shawls hang from the balcony above.", [[0.5, 0.5], [0.28, 0.85], [0.75, 0.3]], None),
    "pm51_breakfast_overheard_at_restaurant_door": M("Pechorin and Vera's husband breakfast at a table beside the open door of a room where young men talk; invalids with glasses walk the lime avenue.", [[0.75, 0.9], [0.5, 0.65], [0.76, 0.5]], None),
    "pm52_grushnitskys_slander_and_challenge": M("Grushnitsky, red-faced, stands before a table of young men with the dragoon captain beside him while Pechorin appears in the doorway.", [[0.35, 0.62], [0.78, 0.55], [0.45, 0.4]], None),
    "pm53_porch_challenge_and_vera_husband": M("On the restaurant steps Pechorin speaks calmly to the dragoon captain while Vera's husband takes his hand.", [[0.5, 0.55], [0.7, 0.58], [0.45, 0.4]], None),
    "pm55_werner_reports_the_conspiracy": M("In the afternoon sun Werner, in coat and galoshes, reports to a calm Pechorin who lounges on a sofa with a pipe.", [[0.62, 0.65], [0.3, 0.55], [0.78, 0.25]], None),
    "pm56_night_before_the_duel_reflections": M("At two in the morning Pechorin sits alone at a table by one candle, writing in his journal in a locked room.", [[0.5, 0.65], [0.5, 0.45], [0.1, 0.5]], "flicker"),
    "pm57_fortress_n_rainy_window": M("On a rainy autumn day Pechorin sits at a window of a fortress room with a notebook; grey cloud hides the mountains and the coat of the absent Maxim Maximych hangs on a peg.", [[0.38, 0.7], [0.7, 0.4], [0.1, 0.35]], "rain"),
    "pm59_morning_ride_into_the_gorge": M("At dawn Pechorin and Werner ride into a green gorge across a stream, with a small fortress behind them and snow peaks beyond.", [[0.33, 0.62], [0.62, 0.6], [0.5, 0.45]], None),
    "pm61_meeting_at_foot_of_the_rock": M("At the foot of a steep rock a path zigzags to a ledge where three men wait; Pechorin looks at his watch below, with horses tied in the bushes.", [[0.63, 0.6], [0.3, 0.15], [0.8, 0.8]], None),
    "pm62_conditions_set_at_the_cliff_foot": M("Pechorin points up at a narrow ledge on the cliff while Grushnitsky stands pale and the seconds and doctor look on.", [[0.28, 0.55], [0.8, 0.12], [0.5, 0.6]], None),
    "pm64_the_ledge_before_the_shots": M("Six men stand on a sandy ledge over a chasm among golden mist and a sea of peaks while the doctor holds up a silver coin.", [[0.5, 0.78], [0.25, 0.55], [0.82, 0.55]], None),
    "pm65_ledge_after_the_first_shot": M("On the ledge a thin drift of smoke rises over the edge as Pechorin steps back and the seconds embrace Grushnitsky.", [[0.4, 0.55], [0.72, 0.6], [0.82, 0.72]], None),
    "pm66_the_pistol_reloaded": M("The doctor crouches to reload a pistol while the dragoon captain protests and Grushnitsky stands with bowed head on the sunlit ledge.", [[0.47, 0.75], [0.2, 0.55], [0.68, 0.5]], None),
    "pm68_two_notes_werner_and_vera": M("Pechorin sits at a candlelit table with two folded notes, a servant waiting in the lit doorway.", [[0.3, 0.65], [0.28, 0.7], [0.83, 0.55]], "flicker"),
    "pm69_veras_letter_continued": M("At dusk Pechorin gallops a foaming horse along a stony road by a roaring river under a black cloud.", [[0.55, 0.55], [0.2, 0.9], [0.8, 0.3]], None),
    "pm71_dead_horse_and_tears_on_the_steppe": M("On a moonlit steppe the fallen horse lies on the road and Pechorin lies face down in the wet grass, weeping.", [[0.28, 0.9], [0.62, 0.8], [0.1, 0.7]], None),
    "pm72_werners_warning_at_night": M("Pechorin sits by the open night window above the river and the dark house of the princess while Werner leaves through the lit doorway.", [[0.3, 0.55], [0.17, 0.5], [0.8, 0.5]], None),
    "pm73_princess_ligovskaya_proposes": M("In a morning drawing-room the stout princess drums her fingers on the table and speaks tearfully to the silent Pechorin.", [[0.35, 0.65], [0.65, 0.65], [0.84, 0.2]], None),
    "pm74_last_talk_with_mary": M("Mary, thin and pale, sits with folded hands and looks up at Pechorin who stands stiff and cold before her.", [[0.3, 0.65], [0.65, 0.6], [0.7, 0.3]], None),
}

if __name__ == "__main__":
    import os
    os.makedirs("art", exist_ok=True)
    for n, f in PICTURES.items():
        open(f"art/{n}.svg", "w").write(f())

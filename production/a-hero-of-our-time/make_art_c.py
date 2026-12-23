#!/usr/bin/env python3
"""Princess Mary, first half (May 11 - June 4): 30 pictures."""
import math, os
from artlib import *
from artlib import _id
from scenery import *
from heroes import *


# ------------------------------------------------------------------ helpers of my own
def clipg(x, y, w, h, inner):
    i = _id()
    return f'<defs><clipPath id="{i}"><rect x="{x}" y="{y}" width="{w}" height="{h}"/></clipPath></defs><g clip-path="url(#{i})">{inner}</g>'


def cherry(x, y, dx, dy, seed=1, n=14, bend=-40):
    r = R(seed)
    b = path(f"M{x} {y} Q{x+dx*.5:.0f} {y+dy*.5+bend:.0f} {x+dx} {y+dy}", "none", "#4a3228", 9)
    for k in range(3):
        t = r.uniform(.3, .8)
        px, py = x + dx * t, y + dy * t + bend * 2 * t * (1 - t) * 1.0
        b += path(f"M{px:.0f} {py:.0f} q{r.uniform(-60,60):.0f} {r.uniform(-40,50):.0f} {r.uniform(-90,90):.0f} {r.uniform(-30,60):.0f}", "none", "#4a3228", 5)
    for _ in range(n * 3):
        t = r.uniform(.05, 1)
        px, py = x + dx * t + r.uniform(-60, 60), y + dy * t + bend * 2 * t * (1 - t) + r.uniform(-50, 50)
        b += circ(px, py, r.uniform(7, 15), r.choice(["#fbf0f2", "#f8dde4", "#fff8f6", "#f2c4d0"]), op(.95))
        if r.random() < .3:
            b += ell(px + 12, py + 6, 14, 6, "#6a8a46", op(.9))
    return b


def petals(seed, n, x0=0, x1=W, y0=0, y1=H):
    r = R(seed)
    return "".join(ell(r.uniform(x0, x1), r.uniform(y0, y1), 6, 3.5, r.choice(["#fbf0f2", "#f4cfd8"]), f'opacity=".8" transform="rotate({r.uniform(0,180):.0f})"') for _ in range(n))


def snow_chain(y, seed=2, col="#eef3fa", amp=70):
    r = R(seed)
    x = -40
    pts = [(-60, y + 120)]
    while x < W + 100:
        x += r.uniform(60, 130)
        pts.append((x, y - r.uniform(.2, 1) * amp))
    pts.append((W + 140, y + 120))
    return path("M" + " L".join(f"{a:.0f} {b:.0f}" for a, b in pts) + " Z", col, e=op(.9))


def view_window(x, y, w, h, kind="morning", branches=True, seed=3, sash=True, bars=True):
    a, b = SKIES[kind]
    inner = vgrad(x, y, w, h, a, b)
    inner += snow_chain(y + h * .52, seed, "#f3f6fb", h * .12) + mountains(y + h * .62, ("#8aa4c8", "#6b87b0", "#52709a"), seed, False, h * .22, 2)
    inner += hill(y + h * .84, "#7a9a58", seed + 2, 12) + hill(y + h * .94, "#5a7a42", seed + 3, 10)
    if branches:
        inner += cherry(x + w + 40, y - 20, -w * .75, h * .3, seed, 12, -60) + cherry(x - 30, y + h * .3, w * .4, -h * .18, seed + 4, 7, 30)
    out = rect(x - 18, y - 18, w + 36, h + 36, "#6a4a30", 4) + clipg(x, y, w, h, inner)
    if bars:
        out += rect(x + w / 2 - 5, y, 10, h, "#6a4a30") + rect(x, y + h * .38, w, 8, "#6a4a30")
    return out


def sill(x, y, w):
    return rect(x - 30, y, w + 60, 26, "#9a7a54") + rect(x - 40, y + 26, w + 80, 12, "#6a4a30")


def divan(x, y, w, col="#7a3c3c"):
    b = rect(x, y - 150, w, 150, "#5e2a2e", 18) + rect(x - 30, y - 80, 50, 130, col, 14) + rect(x + w - 20, y - 80, 50, 130, col, 14)
    b += rect(x, y, w, 62, col, 8) + rect(x + 10, y + 60, 16, 30, "#2a1a14") + rect(x + w - 26, y + 60, 16, 30, "#2a1a14")
    b += ell(x + 80, y - 70, 70, 30, "#c8a860") + path(f"M{x+20} {y+4} L{x+w-20} {y+4}", "none", "#00000030", 6)
    return b


def lying(x, y, s=1.0, flip=1, fn=pechorin, **k):
    return f'<g transform="translate({x} {y}) scale({s*flip:.3f} {s:.3f}) rotate(-90)">{fn(0, 0, 1, 1, **k)}</g>'


def shaft(x0, y0, x1, y1, wtop, wbot, o=.16, col="#fff3c8"):
    return path(f"M{x0} {y0} L{x0+wtop} {y0} L{x1+wbot} {y1} L{x1} {y1} Z", col, e=op(o))


def flies(seed, n, x0, y0, x1, y1):
    r = R(seed)
    out = ""
    for _ in range(n):
        x, y = r.uniform(x0, x1), r.uniform(y0, y1)
        out += circ(x, y, 3, "#1a1414", op(.8)) + line(x - 5, y - 4, x + 1, y - 2, "#ffffff", 2, op(.7))
    return out


def werner_g(x, y, s=1.0, flip=1, **k):
    """Werner with light yellow gloves (sitting: shoulders at -222)."""
    out = werner(x, y, s, flip, **k)
    a = k.get("arm") or [(14, 66), (22, 116)]
    a2 = k.get("arm2") or [(-8, 62), (4, 112)]
    sh = -100 - 122 if k.get("sit") else -140 * 1 - 122
    gl = "".join(circ(h[0], sh + h[1], 12, "#ecd45a") for h in (a[1], a2[1]))
    return out + g(gl, x, y, s * .88, flip)


def cane(x, y, h=300, lean=40, col="#3a2a1c"):
    return line(x, y, x + lean, y - h, col, 9) + circ(x + lean, y - h, 9, "#c79a4a")


def crutch(x, y, s=1.0, flip=1, h=230):
    return g(line(0, 0, 30, -h, "#6a4a30", 8) + rect(10, -h - 6, 46, 10, "#6a4a30", 4), x, y, s, flip)


def bench(x, y, w=300, s=1.0):
    b = rect(0, -70, w, 14, "#6a4a30") + rect(0, -150, w, 12, "#6a4a30") + rect(0, -118, w, 12, "#6a4a30") + rect(14, -56, 14, 56, "#3a2a1c") + rect(w - 28, -56, 14, 56, "#3a2a1c") + rect(8, -158, 12, 94, "#3a2a1c") + rect(w - 20, -158, 12, 94, "#3a2a1c")
    return g(b, x, y, s)


def parasol(x, y, r=70, col="#e8c4cc"):
    return path(f"M{x-r} {y} Q{x} {y-r*1.2:.0f} {x+r} {y} Q{x+r*.5:.0f} {y+10} {x} {y+4} Q{x-r*.5:.0f} {y+10} {x-r} {y} Z", col) + line(x, y - r * .5, x, y + 120, "#4a3a2a", 4)


def blush(x, y, s=1.0, flip=1, dx=22, dy=-300, r=8, col="#e87a82"):
    return g(circ(dx, dy, r, col, op(.7)), x, y, s, flip)


def wall_light(x, y, s=1.0):
    return g(rect(-8, 0, 16, 60, "#5a4a3a") + rect(-26, -10, 52, 14, GOLD), x, y, s)


def lime_row(y, xs, seed, col=("#4a6a36", "#5a7a40", "#3a5a2e"), h=420, trunk="#3a2a1e"):
    return "".join(tree(x, y + (i % 2) * 14, h * (1 - (i % 3) * .05), trunk, col, seed + i) for i, x in enumerate(xs))


def rider(x, y, s, fn, horse_col="#6a3c24", flip=1, hfn=None, lady=False, rs=.78, **k):
    """A rider on a horse: horse feet at (x, y), horse scale s; the torso is clipped at the hip, a leg hangs along the flank."""
    h = (hfn or horse)(0, 0, 1, 1, horse_col)
    ci = _id()
    body = fn(0, 0, 1, 1, sit=True, **k)
    clipy = -50 if lady else -94
    leg = "" if lady else path("M0 -206 L34 -160 L8 -118", "none", "#201d28", 26) + ell(8, -112, 20, 8, INK)
    clip = f'<defs><clipPath id="{ci}"><rect x="-300" y="-800" width="600" height="{800 + clipy}"/></clipPath></defs>'
    inner = f'<g transform="translate(-6 {100*rs-205:.0f}) scale({rs})"><g clip-path="url(#{ci})">{body}</g></g>'
    return g(h + clip + leg + inner, x, y, s, flip)


def gallop_horse(x, y, s=1.0, flip=1, col="#3a2a24"):
    b = ""
    for a, c, d in ((88, 170, -50), (60, 130, -90), (-90, -170, -60), (-60, -140, -100)):
        b += path(f"M{a} -130 L{(a+c)/2:.0f} {d-30} L{c} {d}", "none", col, 20) + ell(c, d + 2, 14, 7, INK)
    b += path("M-118 -170 C-96 -212 -40 -196 6 -194 C46 -196 64 -214 92 -246 L120 -272 L132 -296 L142 -268 L196 -218 L184 -194 L134 -216 C126 -190 126 -150 94 -126 C40 -104 -60 -104 -106 -126 Z", col)
    b += path("M-114 -176 C-190 -190 -200 -150 -230 -130", "none", INK, 18) + path("M122 -276 C96 -258 80 -232 54 -204", "none", INK, 16) + circ(148, -250, 4, INK)
    return g(b, x, y, s, flip)


# ================================================================== pictures
def pm01():
    b = wall("#dccfae", "#cfc09c", "#7a5638", 690)
    b += view_window(800, 60, 560, 480, "morning", True, 3)
    b += shaft(800, 540, 480, 880, 560, 420, .14)
    b += sill(800, 548, 560)
    # the room: a narrow bed, a shelf with a sabre, a chair with a coat
    b += rect(60, 480, 340, 16, "#6a4a30") + path("M60 560 L400 560 L400 620 L60 620 Z", "#5a6a8a") + rect(60, 620, 14, 100, "#3a2a1c") + rect(386, 620, 14, 100, "#3a2a1c") + rect(60, 520, 90, 60, "#efe6d2", 10)
    b += rect(500, 150, 200, 10, "#6a4a30") + rect(530, 110, 60, 40, "#3a4a60") + line(520, 300, 700, 240, "#8a8a92", 6) + line(700, 240, 730, 232, "#c79a4a", 10)
    b += pechorin(660, 880, 1.5, 1, arm=[(50, 66), (122, 94)], arm2=[(-4, 70), (60, 94)])
    b += light_pool(900, 850, 380, 40, "#fff2c0", .25)
    b += cherry(1640, -10, -520, 230, 7, 12, -50) + petals(4, 26, 700, 1500, 40, 900)
    return svg(b)


def path_up(c="#cdb892"):
    return path("M-100 880 L1180 440 L1290 440 L520 900 Z", c) + path("M-30 900 L1190 460", "none", "#a8946e", 4, op(.5))


def pm02():
    b = sky("day") + clouds(5, 4, 60, 200, o=.5) + snow_chain(330, 4, "#f6f8fc", 70) + mountains(360, ("#7d9ac0", "#6682ac", "#4e6a94"), 6, False, 130, 3)
    b += hill(430, "#6a8a4a", 8, 30) + hill(470, "#5a7c40", 9, 20)
    # the covered gallery of the spring at the top of the path
    b += gallery(1180, 460, 330, 130, n=5) + wallhouse(1440, 470, .5)
    b += path_up() + rect(0, 760, 120, 140, "#4a6a38")
    b += lime_row(560, [1100, 1010, 880, 760, 1330], 20, h=300)
    b += lime_row(900, [1460, 80], 30, h=560)
    # strollers, far to near
    b += man(1130, 500, .4, 1, coat="#6a6a7a") + woman(1180, 500, .4, 1, dress="#c4709a") + woman(1085, 505, .4, 1, dress="#7ab0c0", hat="straw")
    b += man(980, 570, .55, 1, coat="#c8c4b8", shirt="#8cc4ee") + man(1040, 575, .55, 1, coat="#5a7a9a", shirt="#8cc4ee") + woman(930, 570, .55, 1, dress="#e8d8e0", hat="straw") + parasol(945, 330, 40)
    b += man(780, 670, .78, 1, coat="#d8d0c0", shirt="#8cc4ee", arm=[(20, 50), (46, 20)]) + man(860, 676, .78, 1, coat="#6a5a78", shirt="#8cc4ee") + man(930, 690, .78, 1, coat="#3a3a4a", shirt="#8cc4ee")
    b += woman(620, 780, 1.0, 1, dress="#d890a8", hat="straw", arm=[(30, -6), (36, -48)]) + woman(500, 790, 1.0, 1, dress="#7a9ac0", hat="straw", arm=[(30, -6), (36, -48)]) + parasol(630, 448, 62, "#f2e0e6") + parasol(512, 458, 62, "#c8d8f0")
    b += man(300, 880, 1.15, 1, coat="#6a5a46", trousers="#4a4234", hat="straw", arm=[(10, 70), (30, 120)]) + woman(440, 890, 1.15, 1, dress="#8a6a3a", hat="kerchief", shawl="#a85a3a") + child(520, 890, 1.15, 1, "#6a8a6a")
    return svg(b)


def spring_bg(kind="day"):
    b = sky(kind) + clouds(3, 3, 60, 160, o=.45) + snow_chain(270, 5, "#f6f8fc", 60) + mountains(300, ("#7d9ac0", "#6682ac", "#4e6a94"), 3, False, 110, 3)
    b += hill(470, "#6a8a4a", 8, 24) + ground(540, "#c8b48a", "#a8946e", 11, "#8a7a56")
    return b


def pm03():
    b = spring_bg("morning")
    b += wallhouse(330, 560, 1.7, "#f0e8d0", "#7a8a60") + gallery(40, 520, 120, 100, n=3)
    b += lime_row(600, [1300, 1500], 40, h=500) + fence(800, 1000, 1600)
    b += pechorin(740, 860, 1.35, 1, arm=[(34, 40), (66, 16)], arm2=[(30, 50), (62, 30)]) + grushnitsky(900, 860, 1.35, -1, arm=[(34, 40), (62, 18)], arm2=[(30, 52), (60, 34)])
    b += crutch(1010, 870, 1.35, 1, 250)
    b += g(circ(-18, -258, 7, "#c8b050"), 900, 860, 1.4, -1)
    b += tree(1180, 860, 520, seed=44)
    return svg(b)


def pm04():
    b = spring_bg("day")
    b += wallhouse(1180, 600, 2.0, "#f0e8d0", "#7a8a60")
    # well pavilion
    b += rect(560, 480, 12, 160, "#6a4a30") + rect(760, 480, 12, 160, "#6a4a30") + path("M540 486 L666 410 L790 486 Z", "#7a4a3a") + rect(580, 600, 170, 40, "#9a9084")
    b += ligovskaya(900, 850, 1.3, 1, dress="#5a4a6a", arm=[(20, 60), (40, 100)]) + mary(1050, 850, 1.3, 1, dress="#cfd2d8", arm=[(20, 60), (34, 100)]) + path("M1000 540 q40 20 70 100 l-20 6 q-20 -60 -60 -80 Z", "#f4f0e8", e=op(.9))
    b += g(rect(-24, -10, 48, 16, "#6a2a50", 6), 1018, 853, 1.3) + g(rect(-24, -10, 48, 16, "#6a2a50", 6), 1085, 853, 1.3)
    # two army men peeking from the corner of the little house
    b += pechorin(1480, 880, 1.1, -1) + grushnitsky(1370, 884, 1.1, -1)
    b += tree(200, 900, 560, seed=7) + lime_row(900, [60], 8, h=600)
    return svg(b)


def well_pav(x, y, s=1.0, roofc="#7a4a3a"):
    b = rect(-100, -190, 12, 190, "#6a4a30") + rect(88, -190, 12, 190, "#6a4a30") + path("M-130 -186 L0 -270 L130 -186 Z", roofc) + rect(-100, -60, 200, 60, "#9a9084") + rect(-104, -66, 208, 12, "#b8aea0")
    b += line(-100, -120, 100, -120, "#6a4a30", 6) + ell(0, -66, 70, 12, "#2a2a30")
    return g(b, x, y, s)


def pm05():
    b = spring_bg("day")
    b += gallery(900, 520, 600, 190, n=6) + well_pav(1180, 640, 1.2)
    b += ground(620, "#c8b48a", "#a8946e", 14, "#8a7a56")
    b += mary(1180, 860, 1.35, -1, dress="#cfd2d8", arm=[(20, 60), (34, 100)], tilt=-6) + ligovskaya(1400, 840, 1.1, -1, dress="#5a4a6a")
    b += grushnitsky(600, 880, 1.45, 1, arm=[(10, 20), (42, -22)], arm2=[(20, 60), (50, 100)]) + crutch(700, 890, 1.45, 1, 250)
    b += pechorin(300, 890, 1.35, 1, arm=[(18, 70), (28, 120)], arm2=[(-6, 70), (14, 110)])
    b += g(path("M10 -300 Q22 -296 28 -306", "none", "#7a2a2a", 3), 300, 890, 1.35)
    return svg(b)


def pm06():
    b = spring_bg("morning")
    b += gallery(60, 560, 900, 250, n=8, col="#e0d6bc") + rect(60, 330, 900, 230, "#3a2a2a", e=op(.35))
    b += bench(480, 570, 300, 1.0) + ligovskaya(640, 560, .95, -1, sit=True, dress="#5a4a6a")
    b += ground(640, "#d8c498", "#b8a47a", 16, "#9a8a66")
    b += grushnitsky(1170, 880, 1.5, -1, arm=[(10, 70), (30, 40)], arm2=[(20, 60), (50, 90)]) + crutch(1290, 890, 1.5, 1)
    b += mary(850, 880, 1.45, 1, dress="#b8bcc6", tilt=18, arm=[(40, 90), (118, 168)], arm2=[(30, 80), (84, 150)])
    b += g(path("M-10 -8 L10 -8 L7 12 L-7 12 Z", "#d8ecf4", e=op(.9)), 955, 750, 1.5) + g(path("M-10 -8 L10 -8 L7 12 L-7 12 Z", "#d8ecf4", e=op(.9)), 940, 730, 1.3)
    b += tree(1480, 900, 560, seed=17)
    return svg(b)


def sit_chair(fn, x, y, s, flip, seat="#7a5a3c", **k):
    return fn(x, y, s, flip, sit=True, seat=seat, **k)


def pm07():
    b = wall("#dccfae", "#cfc09c", "#7a5638", 650)
    b += view_window(980, 80, 400, 400, "morning", True, 5) + sill(980, 486, 400) + shaft(980, 490, 560, 880, 400, 360, .13)
    b += shelf(60, 170, 280, 340, 3) + frame(420, 220, 150, 120, "#6a7a60") + rug(760, 810, 540, "#7a3a3a")
    b += table(790, 700, 190, 180, "#e9e2d0") + g(path("M-34 0 L34 0 L30 -18 C20 -50 -20 -50 -30 -18 Z", "#2a2a30") + rect(-30, -22, 60, 8, "#1a1a1e"), 760, 696, 1.0)
    b += cane(850, 700, 260, -30)
    b += sit_chair(pechorin, 520, 840, 1.25, 1, "#7a5a3c", arm=[(40, 60), (100, 70)], arm2=[(10, 60), (50, 100)])
    b += werner_g(1130, 850, 1.3, -1, sit=True, seat="#6a3c3c", arm=[(40, 70), (70, 130)], arm2=[(10, 60), (40, 108)])
    b += cherry(1500, -10, -380, 160, 9, 8, -30) + petals(8, 14, 900, 1400, 80, 800)
    return svg(b)


def shelf(x, y, w=260, h=300, seed=1):
    r = R(seed)
    b = rect(x, y, w, h, "#4a3220", 4)
    for k in range(3):
        yy = y + 10 + k * (h - 20) / 3
        b += rect(x + 8, yy + (h - 20) / 3 - 8, w - 16, 8, "#6a4a30")
        xx = x + 14
        while xx < x + w - 30:
            bw, bh = r.uniform(12, 24), r.uniform(50, (h - 20) / 3 - 14)
            b += rect(xx, yy + (h - 20) / 3 - 8 - bh, bw, bh, r.choice(["#7a2a2a", "#2a4a6a", "#5a6a3a", "#8a6a2a", "#4a2a4a"]))
            xx += bw + 2
    return b


def room_dress(kind=0):
    """Props for Pechorin's lodging: rug, shelf, framed print, a hook with a coat and sabre."""
    b = rug(800, 800, 520, "#7a3a3a")
    if kind == 0:
        b += shelf(60, 190, 260, 330, 3) + frame(380, 200, 150, 120, "#6a7a60")
    else:
        b += shelf(1290, 190, 260, 330, 5) + frame(560, 190, 150, 120, "#7a8a9a")
    return b


def hot_room():
    return wall("#e0d2ac", "#d3c39c", "#8a6240", 650)


def pm08():
    b = hot_room()
    b += view_window(120, 70, 420, 420, "day", True, 6) + sill(120, 496, 420)
    b += shaft(120, 490, 360, 880, 420, 520, .22, "#fff0b8")
    b += shelf(600, 130, 280, 330, 9) + rug(980, 830, 600, "#7a3a3a")
    b += divan(640, 700, 900) + lying(1450, 650, 1.25, 1, pechorin, arm=[(-30, -14), (-14, -54)], arm2=[(-30, 10), (-12, -54)])
    b += cane(570, 780, 330, 50) + sit_chair(werner_g, 330, 880, 1.5, 1, "#6a3c3c", arm=[(40, 70), (80, 130)], arm2=[(10, 60), (40, 100)])
    b += flies(3, 26, 150, 380, 800, 800) + rect(0, 620, W, 280, "#ffe8a0", e=op(.06))
    return svg(b)


def pm09():
    b = wall("#e2c8a0", "#d4b78e", "#7a5030", 650)
    b += view_window(1100, 80, 380, 400, "evening", True, 8) + sill(1100, 486, 380) + shaft(1100, 490, 700, 880, 380, 400, .2, "#ffd890")
    b += shelf(500, 140, 280, 330, 4) + rug(700, 830, 560, "#7a3a3a")
    b += divan(120, 700, 800) + lying(240, 660, 1.0, -1, pechorin, arm=[(-30, -14), (-14, -54)], arm2=[(-30, 10), (-12, -54)])
    b += table(1060, 740, 220, 170, "#e9e2d0") + cup(1020, 736, 1.0) + cup(1100, 738, 1.0)
    b += werner_g(1000 - 40, 880, 1.45, -1, sit=True, seat="#6a3c3c", arm=[(60, 80), (100, 130)], arm2=[(20, 70), (60, 100)])
    b += flies(5, 10, 300, 300, 800, 700)
    return svg(b)


def pm10():
    b = wall("#d8c8a8", "#cab996", "#6a4a30", 650)
    b += view_window(1000, 80, 420, 460, "day", False, 5) + sill(1000, 546, 420) + shaft(1000, 550, 560, 890, 420, 440, .2)
    b += shelf(560, 130, 260, 300, 6) + rug(800, 830, 560, "#7a3a3a") + divan(160, 720, 760)
    b += pechorin(660, 720, 1.4, 1, sit=True, arm=[(10, 60), (-6, 100)], arm2=[(-8, 62), (4, 110)], tilt=-4)
    b += werner_g(500, 880, 1.4, 1, sit=True, seat="#6a3c3c", arm=[(60, 50), (118, 20)], arm2=[(10, 60), (50, 100)])
    return svg(b)



def flush(x, y, s=1.0, flip=1, hy=-306, r=24):
    return g(ell(8, hy, r, r * 1.1, "#d8524a", op(.4)), x, y, s, flip)


def pm11():
    b = sky("evening") + clouds(2, 3, 40, 160, "#ffe0c0", .4) + snow_chain(300, 7, "#fbeede", 50) + mountains(330, ("#8a82a8", "#6a6490", "#4a4a78"), 9, False, 100, 2)
    b += hill(430, "#6a7a4a", 4, 20) + ground(470, "#c8b48a", "#a89468", 21, "#8a7a56")
    b += lime_row(560, [60, 260, 470, 700, 900, 1110, 1330, 1540], 50, ("#5a7a3a", "#6a8a44", "#4a6a30"), 380)
    b += light_pool(800, 600, 600, 60, "#ffd890", .18)
    # a lame old gentleman with two ladies in the middle distance
    b += man(760, 640, .62, -1, coat="#6a5a4a", trousers="#3a3a3a", arm=[(20, 70), (36, 110)]) + crutch(800, 644, .62, 1, 200) + woman(850, 640, .62, -1, dress="#a86a8a", hat="straw") + woman(910, 640, .62, -1, dress="#6a8aa8", hat="straw")
    # left bench: the princess and her mother among admirers
    b += bench(100, 790, 340, 1.15) + mary(250, 830, 1.2, 1, sit=True, dress="#e8dce8", hat="straw") + ligovskaya(360, 830, 1.2, 1, sit=True, dress="#4b3a5a")
    b += man(500, 790, 1.15, -1, coat="#3a4a6a", shirt="#9ad0f0", arm=[(20, 60), (50, 40)]) + man(80, 790, 1.15, 1, coat="#7a6a8a", shirt="#9ad0f0") + man(580, 800, 1.2, -1, coat="#d8d4c8", shirt="#9ad0f0")
    # right bench: the officer and his laughing circle
    b += bench(1080, 800, 360, 1.15) + pechorin(1250, 836, 1.2, 1, sit=True, arm=[(30, 70), (60, 90)]) + man(1020, 800, 1.2, 1, coat="#3a4a3a", arm=[(20, 50), (50, 10)]) + man(1480, 800, 1.2, -1, coat="#d0cabc", arm=[(30, 60), (60, 40)], tilt=-6) + werner_g(1400, 810, 1.2, -1)
    return svg(b)


def pm12():
    b = wall("#d7c7a4", "#c9b790", "#7a5638", 650)
    b += view_window(160, 80, 520, 440, "day", True, 11, bars=True) + sill(160, 526, 520) + shaft(160, 530, 300, 890, 520, 380, .14)
    b += rug(900, 810, 640, "#7a3a3a") + rect(1360, 300, 140, 460, "#4a3224", 4) + rect(1372, 316, 116, 440, "#6a4a34", 4) + circ(1470, 540, 8, GOLD)
    b += shelf(1000, 150, 280, 300, 12)
    b += grushnitsky(600, 880, 1.5, 1, arm=[(40, 30), (92, -20)], arm2=[(30, 50), (70, 80)]) + flush(600, 880, 1.55, 1, -310, 18)
    b += table(900, 700, 150, 150, "#4a3a2a") + g(rect(0, 0, 40, 8, "#c8c0a8") + rect(4, -14, 32, 14, "#e8e0d0"), 870, 690, 1.0)
    b += sit_chair(pechorin, 1120, 880, 1.45, -1, "#7a5a3c", arm=[(30, 60), (60, 100)], arm2=[(10, 60), (40, 112)])
    b += g(path("M20 -250 q20 -4 34 6", "none", "#7a2a2a", 3), 1120, 880, 1.45, -1)
    return svg(b)


def pm13():
    b = wall("#d2c2a0", "#c4b28c", "#6a4a30", 650)
    b += window(1100, 100, 260, 320, ("#b8cfe0", "#e8e0c8"), rain=False, garden=False, curtain="#8a5a4a")
    b += rug(760, 840, 600, "#6a3a3a")
    b += table(900, 640, 380, 260, "#6a4a34") + g(rect(0, -50, 22, 50, "#3a6a4a") + rect(7, -66, 8, 18, "#3a6a4a"), 1000, 640, 1.0) + g(path("M-14 -28 L14 -28 L10 0 L-10 0 Z", "#d8ecf4"), 1060, 640)
    b += grushnitsky(600, 890, 1.55, 1, arm=[(50, 70), (106, 106)], arm2=[(30, 30), (60, -30)])
    b += flush(600, 890, 1.6, 1, -310, 26)
    b += g(circ(106, -150, 12, "none", 'stroke="#d8dce6" stroke-width="5"'), 600, 890, 1.6, 1)
    b += g(line(130, -150, 160, -190, "#fff", 3, op(.6)) + line(130, -130, 168, -150, "#fff", 3, op(.6)), 600, 890, 1.6, 1)
    b += sit_chair(pechorin, 1260, 890, 1.45, -1, "#7a5a3c", arm=[(30, 60), (50, 90)], arm2=[(10, 60), (36, 100)])
    return svg(b)


def rock_frame(opening, rock="#2c262e", hi="#4a4250", seed=3):
    r = R(seed)
    b = path("M0 0 H1600 V900 H0 Z " + opening, rock, e='fill-rule="evenodd"')
    for _ in range(26):
        x, y = r.uniform(0, 1600), r.uniform(0, 900)
        b += path(f"M{x:.0f} {y:.0f} l{r.uniform(-60,60):.0f} {r.uniform(20,80):.0f}", "none", hi, 5, op(.5))
    return b


def storm_view(kind="storm", cloud_hi=True):
    b = vgrad(0, 0, W, 900, "#3a3a52", "#8a8290") + clouds(4, 7, 80, 360, "#b8b0c0", .6) + mountains(400, ("#6a6a8a", "#4a4a68", "#33334a"), 12, False, 160, 3)
    b += ell(900, 250, 420, 60, "#2a2a3a", op(.6))
    return b


def alley_view(flip=1):
    b = storm_view() + hill(620, "#4a6a3a", 22, 30) + hill(700, "#3a5a30", 23, 20)
    for i in range(7):
        x = 880 + i * 70 * flip
        b += path(f"M{x-34} 780 Q{x} {420-i*8} {x+34} 780", "none", "#2e4a2a", 14) + "".join(circ(x + (k - 3) * 8, 520 + abs(k - 3) * 40 - i * 6, 14, "#4a7a3a") for k in range(7))
    b += ground(760, "#4a6a3a", "#2a3a22", 24, "#3a5a2c")
    return b


def pm14():
    b = alley_view()
    b += rock_frame("M520 900 L560 430 Q600 150 960 120 Q1380 140 1420 420 L1460 900 Z")
    b += rect(0, 810, W, 90, "#3a3238") + rect(150, 690, 470, 60, "#5a4e5a", 8) + rect(150, 740, 470, 80, "#4a3e4a")
    b += vera(430, 780, 1.45, 1, sit=True, hat="straw", shawl="#1c1a22", dress="#8a9ab4", arm2=[(6, 50), (44, 92)]) + pechorin(300, 780, 1.4, 1, sit=True, arm=[(30, 56), (112, 74)], arm2=[(0, 60), (20, 100)])
    b += light_pool(560, 840, 340, 40, "#bcc4e0", .15)
    return svg(b)


def pm15():
    b = alley_view()
    b += "".join(path(f"M{x} {y} q{-40} {-60} {-100} {-70}", "none", "#2a4a28", 8) for x, y in ((1180, 700), (1260, 690), (1340, 710), (1000, 730))) + path("M780 150 L840 300 L810 300 L880 460", "none", "#fff6d0", 7, op(.85))
    b += rect(0, 0, W, 900, "#14101c", e=op(.18))
    b += rock_frame("M60 900 L100 440 Q150 150 560 110 Q1000 130 1040 420 L1080 900 Z", "#26212a", "#403a48", 8)
    b += rect(0, 810, W, 90, "#34303a") + rect(1000, 690, 560, 60, "#5a4e5a", 8) + rect(1000, 740, 560, 80, "#4a3e4a")
    b += vera(1230, 780, 1.45, -1, sit=True, hat="straw", shawl="#1c1a22", dress="#8a9ab4", tilt=-8, arm2=[(6, 50), (40, 92)]) + pechorin(1380, 780, 1.4, -1, sit=True, arm=[(26, 56), (92, 80)], arm2=[(0, 60), (20, 100)])
    return svg(b)


def tower(x, y, s=1.0, cos=True):
    b = ""
    for dx in (-50, 50):
        b += line(dx * 1.3, 0, dx * .7, -260, "#5a3e28", 10)
    b += line(-60, -60, 40, -170, "#5a3e28", 6) + line(60, -60, -40, -170, "#5a3e28", 6) + rect(-60, -290, 120, 16, "#6a4a30") + path("M-64 -300 L0 -360 L64 -300 Z", "#5a3e28") + rect(-54, -300, 8, 12, "#5a3e28") + rect(46, -300, 8, 12, "#5a3e28")
    return g(b, x, y, s)


def grass_fg(seed, n, y0, y1, cols=("#6a8a3a", "#8aa44a", "#4a6a2a", "#a8b45a")):
    r = R(seed)
    out = ""
    for _ in range(n):
        x, y = r.uniform(-20, W), r.uniform(y0, y1)
        h = r.uniform(50, 130) * (y / 900 + .4)
        out += path(f"M{x:.0f} {y:.0f} q{r.uniform(-30,30):.0f} {-h*.5:.0f} {r.uniform(-50,50):.0f} {-h:.0f}", "none", r.choice(cols), 4, op(.9))
    return out


def pm16():
    b = sky("day") + clouds(5, 5, 60, 220, "#ffffff", .6) + snow_chain(370, 8, "#f8faff", 60) + mountains(400, ("#7d9ac0", "#6682ac", "#4e6a94"), 14, False, 130, 3)
    b += hill(500, "#9aa85a", 16, 20) + ground(520, "#a8b060", "#6a7a3a", 17, "#7a8a40")
    b += tower(250, 570, .7) + g(cossack(0, 0, .45, 1), 250, 570 - 170, 1) + tower(1440, 560, .55)
    b += gallop_dust(900, 840)
    b += rider(920, 820, 1.55, pechorin, "#5a3a28", -1, gallop_horse, rs=.82, hat="papakha", cloak="#2a2a30")
    b += grass_fg(5, 330, 560, 900) + grass_fg(6, 120, 760, 900, ("#4a6a2a", "#6a8a3a"))
    return svg(b)


def gallop_dust(x, y):
    return "".join(ell(x + 330 + k * 70, y - 20 - (k % 2) * 16, 60 + k * 14, 18 + k * 4, "#d8c8a0", op(.35 - k * .05)) for k in range(5))


def pm17():
    b = sky("day") + clouds(7, 4, 50, 180, "#ffffff", .5) + snow_chain(300, 3, "#f8faff", 60) + mountains(330, ("#7d9ac0", "#6682ac", "#4e6a94"), 18, False, 110, 3)
    b += path("M-100 900 L-100 380 Q300 420 560 560 L800 640 L1100 560 Q1400 400 1700 360 L1700 900 Z", "#6a8a46") + path("M-100 900 L-100 520 Q300 500 560 620 L800 700 L1100 640 Q1400 520 1700 500 L1700 900 Z", "#7a9a52")
    b += path("M780 600 Q760 760 520 900 L1120 900 Q900 760 860 600 Z", "#c8b48c") + path("M-100 790 Q600 740 1700 810 L1700 850 Q700 800 -100 840 Z", "#5a8ab0")
    b += tufts(8, 560, 900, 30, "#4a6a2a") + "".join(conifer(x, y, h, seed=x) for x, y, h in ((60, 560, 220), (1540, 580, 260)))
    # the party halted on the road: ladies in dark habits, gentlemen in Circassian coats
    b += rider(280, 830, .95, mary, "#5a4630", 1, None, True, rs=.8, dress="#2c2c44", hat="straw") + rider(520, 810, .9, lambda *a, **k: woman(*a, hair="#4a3a2a", style="bun", **k), "#7a7a76", 1, None, True, rs=.8, dress="#34495e")
    b += rider(700, 780, .8, lambda *a, **k: man(*a, coat="#3a4a5a", hair="#4a3624", style="short", **k), "#2a2420", 1, None, False, rs=.8, hat="papakha")
    b += rider(960, 810, .95, mary, "#c8c4b8", 1, None, True, rs=.8, dress="#cfd2d8", hat="straw") + grushnitsky(1100, 850, 1.1, -1, arm=[(30, 40), (-46, -60)], arm2=[(20, 60), (50, 100)]) + g(line(0, 0, 30, -12, "#c8c8d0", 4), 1100, 700, 1.0, -1)
    b += rider(1360, 850, 1.1, pechorin, "#2a2420", -1, None, False, rs=.8, hat="papakha", cloak="#2a2a30")
    b += conifer(1480, 900, 360, seed=3)
    b += ell(1470, 800, 110, 150, "#3a5a2c") + ell(1440, 760, 80, 100, "#4a6a38") + ell(1500, 700, 60, 70, "#3a5a2c")
    return svg(b)


def desk(x, y, w=380, col="#5a3a26"):
    """Writing desk, y = the top surface."""
    return rect(x, y, w, 20, "#6a4a34", 4) + rect(x + 14, y + 20, w - 28, 80, col) + rect(x + 22, y + 100, 18, 150, "#2a1a14") + rect(x + w - 40, y + 100, 18, 150, "#2a1a14") + rect(x + 40, y + 34, 110, 52, "#3a261a", 4) + circ(x + 95, y + 60, 6, GOLD)


def settee(x, y, w=420, col="#6a5a7a"):
    return rect(x, y - 190, w, 120, "#54466a", 18) + rect(x - 24, y - 120, 50, 120, col, 12) + rect(x + w - 26, y - 120, 50, 120, col, 12) + rect(x, y - 90, w, 80, col, 10) + rect(x + 12, y - 12, 16, 28, "#2a1a14") + rect(x + w - 28, y - 12, 16, 28, "#2a1a14")


def armchair(x, y, w=190, col="#6a3c3c", s=1.0):
    b = rect(0, -240, w, 200, "#4a2a2e", 26) + rect(-26, -130, 56, 130, col, 16) + rect(w - 30, -130, 56, 130, col, 16) + rect(0, -100, w, 80, col, 12) + rect(10, -20, 14, 24, "#2a1a14") + rect(w - 24, -20, 14, 24, "#2a1a14")
    return g(b, x, y, s)


def chandelier(x, y, r=110, n=6):
    b = line(x, 0, x, y - 20, "#7a5a2a", 5) + glow(x, y + 20, r * 4, "#ffc873", .6) + ell(x, y, r, 16, "#c79a4a") + ell(x, y + 10, r * .7, 10, "#a8803a")
    for k in range(n):
        cx = x - r + k * 2 * r / (n - 1)
        b += rect(cx - 4, y - 36, 8, 30, "#f4efe2") + path(f"M{cx} {y-58} C{cx+8} {y-46} {cx+5} {y-40} {cx} {y-38} C{cx-6} {y-40} {cx-8} {y-48} {cx} {y-58} Z", "#ffd04a")
    return b


def ballroom(fy=640, wallc="#e8dcc0", floorc="#b08a58"):
    b = wall(wallc, "#d8c8a4", floorc, fy)
    for x in (140, 520, 1080, 1460):
        b += rect(x - 26, 0, 52, fy, "#f4ecd8") + rect(x - 34, fy - 30, 68, 30, "#c8b890") + rect(x - 34, 0, 68, 24, "#c8b890")
    for x in (330, 800, 1270):
        b += rect(x - 90, 130, 180, 330, "#2a3560") + path(f"M{x-90} 130 Q{x} 40 {x+90} 130 Z", "#2a3560") + rect(x - 94, 458, 188, 14, "#c8b890")
    return b


def pair(x, y, s, wc, mc, flipm=1, hairw="#241a1c"):
    return woman(x + 38 * s, y, s, -flipm, dress=wc, hair=hairw, style="bun", arm=[(10, 50), (-10, 80)], arm2=[(-30, 30), (-44, 10)]) + man(x - 18 * s, y, s, flipm, coat=mc, arm=[(30, 40), (60, 20)], arm2=[(30, 66), (66, 90)])


def pm18():
    b = sky("night") + stars(8, 110, 380) + moon(1050, 330, 56) + snow_chain(470, 9, "#aab8d8", 60) + mountains(480, ("#4a5a8a", "#323f6a", "#232c4e"), 3, False, 120, 2)
    b += path("M-60 700 C80 430 320 330 520 360 C700 380 800 520 960 640 L960 700 Z", "#1b2038") + ell(420, 330, 150, 20, "#7080a8", op(.55)) + ell(520, 345, 110, 14, "#8a98bc", op(.5))
    b += ground(660, "#2a3a44", "#141c26", 31, "#34484c") + path("M300 900 L700 640 L900 640 L1300 900 Z", "#3c4a5c") + light_pool(900, 700, 300, 50, "#aab8e0", .2)
    b += lime_row(640, [90, 300, 1330, 1510], 60, ("#1e3328", "#283f30", "#16281f"), 520, "#14100e")
    b += glow(1050, 330, 380, "#bcc8f0", .2)
    b += bench(120, 840, 360, 1.3) + pechorin(330, 876, 1.35, 1, sit=True, hat="cap", arm=[(24, 60), (60, 90)], arm2=[(0, 60), (20, 100)])
    b += grushnitsky(1050, 880, 1.35, -1, arm=[(10, 60), (40, 110)], arm2=[(20, 40), (50, 80)]) + crutch(960, 890, 1.35, -1)
    return svg(b)


def pm19():
    b = rect(0, 0, W, 900, "#0c1126") + stars(5, 60, 100)
    b += rect(0, 0, W, 900, "#171c34") + rect(360, 80, 1180, 700, "#241a10", 6)
    inner = wall("#e6c888", "#d6b676", "#9a6a3a", 520) + chandelier(950, 210, 120, 6) + chandelier(640, 190, 70, 4)
    for x in (470, 1440):
        inner += rect(x - 20, 0, 40, 520, "#f2e6c8")
    inner += pair(1100, 700, 1.05, "#c8688a", "#2f3850") + pair(760, 730, 1.2, "#e8e0f0", "#37303f") + pair(1280, 650, .85, "#7aa0c8", "#3f5e3c") + pair(600, 640, .8, "#e0b050", "#2c3244") + pair(930, 620, .75, "#a06aa8", "#2f3850")
    inner += glow(950, 260, 520, "#ffc873", .35) + rect(360, 80, 1180, 700, "#ffb050", e=op(.07))
    b += clipg(380, 100, 1140, 660, inner)
    for x in (380 + 1140 / 3, 380 + 2280 / 3):
        b += rect(x - 6, 100, 12, 660, "#d8cdb0")
    b += rect(380, 100 + 330 - 6, 1140, 12, "#d8cdb0") + rect(370, 90, 1160, 14, "#d8cdb0") + rect(370, 756, 1160, 22, "#a89878") + rect(360, 80, 20, 700, "#d8cdb0") + rect(1520, 80, 20, 700, "#d8cdb0")
    b += rect(0, 780, W, 120, "#0e1224") + path("M300 900 L400 780 L1500 780 L1600 900 Z", "#26283a")
    b += grushnitsky(400, 1500, 3.0, 1, arm=[(30, 40), (50, 10)], arm2=[(10, 40), (30, 60)]) + rect(0, 0, 360, 900, "#0a0c1a", e=op(.0))
    b += glow(560, 640, 220, "#ffc873", .25)
    return svg(b)


def pm20():
    b = ballroom(620)
    b += chandelier(800, 150, 140, 7) + chandelier(330, 120, 70, 4) + chandelier(1280, 120, 70, 4)
    b += pair(250, 700, .6, "#c8688a", "#37303f") + pair(1400, 690, .6, "#7aa0c8", "#2f3850") + pair(520, 690, .62, "#e0b050", "#3f5e3c")
    # the dragoon captain and his comrades laughing at the edge
    b += dragoon(120, 810, 1.15, 1, arm=[(30, 50), (60, 30)]) + man(260, 800, 1.05, 1, coat="#2f3850", arm=[(20, 50), (40, 70)], tilt=-8) + man(390, 790, 1.0, 1, coat="#37303f", tilt=6)
    b += pechorin(700, 880, 1.55, 1, arm=[(46, 56), (92, 62)], arm2=[(20, 40), (58, 52)])
    b += mary(870, 880, 1.5, -1, dress="#f0e8ec", tilt=-9, arm=[(8, 30), (-20, 40)], arm2=[(-30, 46), (-36, 16)], hat=None)
    # the drunken gentleman: tail-coat, long moustaches, flushed
    b += man(1290, 870, 1.35, -1, coat="#232830", trousers="#2a2a2e", hair="#7a5a2c", style="short", moust="#7a5a2c", wide=1.0, tilt=10, arm=[(40, 60), (86, 40)], arm2=[(10, 70), (30, 120)]) + flush(1290, 870, 1.35, -1, -310, 20)
    b += g(path("M32 -316 Q80 -312 104 -270", "none", "#7a5a2c", 7), 1290, 870, 1.35, -1)
    return svg(b)


def pm21():
    b = ballroom(600, "#e6dac0", "#a8804e")
    b += chandelier(800, 130, 120, 6)
    # a line of dancers in the mazurka, small and far
    for k, x in enumerate(range(200, 1500, 190)):
        b += pair(x, 640 + (k % 2) * 16, .5, ["#c8688a", "#7aa0c8", "#e0b050", "#e8e0f0", "#a06aa8"][k % 5], ["#2f3850", "#37303f", "#3f5e3c"][k % 3])
    b += settee(400, 880, 620) + mary(740, 860, 1.5, 1, sit=True, dress="#f2ecf0", arm=[(10, 40), (30, 70)]) + pechorin(520, 860, 1.5, 1, sit=True, arm=[(30, 56), (70, 80)])
    b += blush(740, 860, 1.5, 1, 26, -240, 8)
    b += table(1330, 700, 300, 200, "#efe6d4") + candle(1280, 690, 1.0) + plate(1380, 686, "#b8602c", .9) + cup(1450, 690, 1.0)
    b += werner_g(1230, 880, 1.2, 1, arm=[(20, 60), (40, 100)])
    return svg(b)


def pm22():
    b = sky("evening") + clouds(2, 3, 40, 150, "#ffe0c0", .45) + mountains(330, ("#8a82a8", "#6a6490", "#4a4a78"), 9, False, 100, 2)
    b += hill(430, "#6a7a4a", 4, 20) + ground(470, "#d0b88a", "#a89468", 21, "#8a7a56")
    b += lime_row(560, [60, 280, 520, 1060, 1300, 1540], 70, ("#5a7a3a", "#6a8a44", "#4a6a30"), 420)
    b += man(330, 600, .6, 1, coat="#6a6a7a") + woman(400, 600, .6, 1, dress="#a86a8a", hat="straw") + man(1200, 600, .55, -1, coat="#3a4a6a", shirt="#9ad0f0") + woman(1130, 604, .6, -1, dress="#6a8aa8", hat="straw") + parasol(1135, 440, 40, "#f2e0e6")
    b += light_pool(800, 880, 700, 60, "#ffc873", .22)
    b += pechorin(600, 890, 1.72, 1, arm=[(30, 64), (62, 84)], arm2=[(10, 60), (20, 110)]) + grushnitsky(900, 890, 1.72, -1, arm=[(30, 64), (62, 84)], arm2=[(40, 20), (16, -26)])
    b += g(circ(0, 0, 0, "none"), 0, 0) + glow(1100, 330, 400, "#ffc873", .25)
    return svg(b)


def lig_room(wallc="#6a4a54", stripe="#7a5a64", floor="#4a2e24"):
    b = wall(wallc, stripe, floor, 650)
    b += rug(800, 810, 700, "#4a2a34")
    return b


def pm23():
    b = lig_room()
    b += frame(560, 140, 200, 150, "#6a7a60") + frame(150, 180, 150, 120, "#7a6a60") + window(1260, 120, 240, 340, ("#10162c", "#2a3560"), rain=False, garden=False, curtain="#8a4a5a")
    b += moon(1380, 240, 22)
    b += table(380, 700, 300, 180, "#e9e2d0") + samovar(330, 692, .9) + cup(440, 690, 1.0) + cup(500, 694, 1.0)
    b += ligovskaya(180, 870, 1.35, 1, sit=True, seat="#5a3a3c") + man(560, 880, 1.25, -1, sit=True, seat="#5a3a3c", coat="#3a3a4a", arm=[(20, 60), (40, 90)])
    b += piano(930, 830, 1.15) + mary(660, 880, 1.3, 1, dress="#e8dcec", sit=True, arm=[(30, 50), (60, 60)], arm2=[(10, 50), (46, 60)])
    b += grushnitsky(1070, 890, 1.35, -1, arm=[(30, -6), (50, -44)], arm2=[(14, 60), (20, 110)]) 
    b += lamp(960, 530, .7, halo=True) + light_pool(800, 800, 500, 40, "#ffd890", .18)
    b += armchair(1190, 880, 220, "#5a3a3c", 1.2) + vera(1370, 880, 1.3, -1, sit=True, dress="#8a9ab4") + pechorin(1260, 890, 1.3, 1, arm=[(14, 60), (30, 108)])
    b += glow(1380, 800, 300, "#05050a", .55)
    return svg(b)


def pm24():
    b = wall("#5a6a58", "#6a7a66", "#4a3226", 650) + rug(800, 810, 700, "#6a3a3a")
    b += frame(260, 140, 200, 150, "#8a7a5a") + frame(1000, 160, 150, 120, "#7a8a9a") + window(560, 110, 260, 340, ("#10162c", "#2a3560"), rain=False, garden=False, curtain="#8a4a5a")
    b += g(piano(0, 0, 1), 1000, 840, 1.25, -1)
    b += lamp(1300, 560, .7) + candle(700, 640, 1.0) + glow(1000, 500, 460, "#ffc873", .2)
    b += mary(1000, 880, 1.4, -1, dress="#e8dcec", tilt=-5, arm=[(30, 30), (60, 60)], arm2=[(10, 50), (30, 90)]) + rect(1040, 790, 60, 14, "#5a3a2a")
    b += pechorin(250, 880, 1.45, 1, arm=[(34, 60), (50, 80)], arm2=[(10, 60), (40, 78)])
    b += grushnitsky(1330, 880, 1.45, -1, sit=True, seat="#5a3a3c", arm=[(20, 60), (40, 100)])
    b += light_pool(700, 880, 500, 40, "#ffd890", .15)
    return svg(b)


def ground_fg(y, a="#d0b88a", b_="#a89468"):
    return ground(y, a, b_, 33, "#8a7a56")


def pm25():
    b = spring_bg("morning")
    b += gallery(900, 540, 700, 220, n=7, col="#e6dcc2") + rect(900, 320, 700, 220, "#3a2a2a", e=op(.3)) + well_pav(300, 600, .9)
    b += ground_fg(600)
    b += bench(420, 790, 420, 1.3)
    b += mary(600, 830, 1.4, -1, sit=True, dress="#e0e4ee", hat="straw", arm=[(24, 26), (40, -22)], arm2=[(10, 40), (30, 70)], tilt=-4)
    b += g(circ(40, -22 - 220, 12, "#f8f6f0"), 600, 830, 1.34, -1)
    b += grushnitsky(800, 830, 1.35, -1, sit=True, arm=[(30, 40), (80, -10)], arm2=[(20, 60), (50, 90)])
    b += crutch(930, 850, 1.3, 1)
    b += pechorin(1300, 900, 1.4, -1, arm=[(20, 64), (40, 96)], arm2=[(30, 70), (0, 80)]) + rect(1370, 330, 44, 570, "#e6dcc2") + rect(1360, 320, 64, 18, "#b8a888")
    b += tree(90, 900, 600, seed=61)
    return svg(b)


def pm26():
    b = wall("#d8c9a6", "#cbba94", "#7a5638", 660)
    b += view_window(120, 90, 560, 480, "day", False, 21, bars=True) + sill(120, 576, 560) + shaft(120, 580, 100, 890, 560, 560, .12)
    # Mashuk slope in the garden view
    b += shelf(1180, 130, 280, 300, 24) + rug(900, 830, 600, "#7a3a3a")
    b += desk(740, 650, 520) + g(rect(0, 0, 150, 12, "#f4eedc") + path("M0 0 L75 -20 L150 0 Z", "#f8f2e4") + line(20, -4, 70, -14, "#8a7a6a", 2) + line(86, -14, 134, -4, "#8a7a6a", 2) + line(24, 6, 70, -6, "#8a7a6a", 2), 880, 648, 1.0)
    b += line(1000, 648, 1040, 580, "#f2ecdc", 5) + line(1040, 580, 1052, 560, "#6a4a30", 3) + rect(1080, 616, 18, 34, "#2a2a2e", 3) + candle(1180, 650, .8)
    b += sit_chair(pechorin, 1040, 900, 1.5, -1, "#7a5a3c", arm=[(34, 76), (16, -8)], arm2=[(16, 64), (60, 100)])
    return svg(b)


def pm27():
    b = wall("#d7c7a4", "#c9b790", "#7a5638", 650) + rug(800, 810, 640, "#7a3a3a")
    b += view_window(480, 90, 440, 400, "day", True, 27) + sill(480, 496, 440) + shelf(120, 150, 240, 300, 28)
    # a doorway on the right with the doctor
    b += rect(1240, 250, 280, 640, "#4a3224") + rect(1262, 272, 236, 618, "#1c1816") + rect(1230, 240, 300, 22, "#6a4a34")
    b += werner_g(1380, 890, 1.45, -1, arm=[(10, 70), (-30, 100)])
    b += g(path("M20 -358 Q30 -346 44 -352", "none", "#7a2a2a", 3), 1380, 890, 1.28, -1)
    b += table(900, 700, 330, 200, "#e9e2d0") + g(rect(0, -64, 24, 64, "#2e5a3a") + rect(8, -86, 8, 26, "#d8b050"), 880, 696, 1.0) + g(path("M-12 -34 L12 -34 L9 0 L-9 0 Z", "#e8f2f6", e=op(.9)), 980, 700) + g(path("M-12 -34 L12 -34 L9 0 L-9 0 Z", "#e8f2f6", e=op(.9)), 1030, 704)
    b += grushnitsky(420, 890, 1.55, 1, arm=[(34, 20), (86, -40)], arm2=[(40, 30), (96, -6)]) + pechorin(680, 890, 1.55, -1, arm=[(40, 20), (96, -20)], arm2=[(30, 30), (70, 10)])
    return svg(b)


def pm28():
    b = sky("evening") + clouds(9, 4, 40, 200, "#ffd0b0", .45) + mountains(330, ("#8a7aa8", "#6a5e90", "#4a4478"), 30, False, 150, 3)
    b += sun(1280, 300, 40) + hill(470, "#5a6a40", 32, 30)
    # the slope: a zigzag path between boulders and bushes
    b += path("M-100 900 L-100 520 Q500 440 1700 560 L1700 900 Z", "#6a7a46") + path("M-100 900 L-100 640 Q600 560 1700 700 L1700 900 Z", "#7a8a4e")
    b += path("M80 900 C420 850 820 780 640 700 C500 640 880 610 960 570", "none", "#d2bc92", 120) + path("M960 570 C1040 540 1100 520 1180 480", "none", "#c8b088", 44)
    b += boulders(35, 14, 540, 880, ("#8a8078", "#6a6258", "#9a9088"))
    for x, y, r in ((300, 620, 70), (1100, 640, 80), (1400, 720, 100), (60, 760, 90), (1000, 800, 90)):
        b += ell(x, y, r, r * .6, "#3a5a2c") + ell(x + 30, y - 20, r * .7, r * .45, "#4a6a38")
    # the file of climbers
    for k, (x, y, sc, col) in enumerate(((1130, 500, .3, "#c4709a"), (1070, 520, .34, "#7ab0c0"), (1010, 540, .38, "#3a4a6a"), (940, 570, .42, "#e8d8e0"), (770, 650, .55, "#a86a8a"))):
        b += (man if k % 3 == 2 else woman)(x, y, sc, 1, **({"coat": col} if k % 3 == 2 else {"dress": col, "hat": "straw"}))
    b += pechorin(620, 880, 1.3, 1, arm=[(34, 60), (78, 72)], arm2=[(10, 60), (20, 110)]) + mary(790, 880, 1.3, 1, dress="#efe8ee", hat="straw", arm=[(-30, 50), (-72, 70)], arm2=[(10, 60), (26, 100)])
    b += tree(1500, 900, 520, seed=71) + tree(90, 900, 480, seed=72)
    return svg(b)


def pm29():
    b = sky("dusk") + stars(4, 30, 250) + mountains(400, ("#6a5a88", "#4a4474", "#35325a"), 33, False, 150, 3) + sun(230, 520, 36, "#ffd8a0") + mist(560, 90, "#f0d0c0", .3)
    # the far rim, then the hollow (mist and darkness), then the near rim
    b += path("M-100 640 Q300 560 700 600 Q1100 640 1700 570 L1700 900 L-100 900 Z", "#3a3250") + mist(640, 100, "#c8b0b8", .3, 5)
    b += path("M-100 700 Q200 660 500 700 Q900 780 1200 700 Q1500 640 1700 690 L1700 900 L-100 900 Z", "#2a243e") + mist(780, 70, "#a890a8", .35, 6)
    b += path("M-100 790 Q400 760 800 820 Q1200 880 1700 800 L1700 900 L-100 900 Z", "#1a1628")
    # the two figures at the edge of the rim in the middle distance
    b += path("M300 640 Q600 610 1000 660 L1100 700 L260 700 Z", "#4a4058")
    b += pechorin(660, 664, .95, -1, arm=[(30, 60), (60, 70)], arm2=[(10, 60), (20, 100)]) + mary(560, 664, .95, -1, dress="#efe8ee", arm=[(10, 60), (30, 90)], arm2=[(-6, 60), (-24, 20)], tilt=-5)
    # ladies squealing, covering their eyes, a little way off
    for k, (x, c) in enumerate(((1060, "#c4709a"), (1190, "#7ab0c0"), (1330, "#e0b050"))):
        b += woman(x, 676 + k * 6, .9, -1, dress=c, hat="straw", arm=[(24, 24), (30, -26)], arm2=[(0, 50), (12, 90)]) 
    b += man(1250, 690, .9, -1, coat="#3a4a6a", arm=[(20, 30), (26, -24)]) + man(1440, 696, .9, -1, coat="#5a5a6a", arm=[(20, 40), (50, 60)])
    b += ground(800, "#1c1828", "#0c0a14", 36, "#2a2438") + path("M-100 900 L-100 760 Q100 720 300 800 L400 900 Z", "#0e0c18") + path("M1700 900 L1700 740 Q1450 700 1300 800 L1250 900 Z", "#0e0c18")
    return svg(b)


def pm30():
    b = lig_room("#5a3e4a", "#6a4a58", "#3e2620")
    b += window(1240, 100, 260, 380, ("#10162c", "#2a3560"), rain=False, garden=False, curtain="#8a4a5a") + moon(1370, 230, 26)
    b += frame(300, 150, 220, 160, "#6a7a60") + frame(620, 190, 150, 120, "#7a6a60")
    b += settee(220, 880, 500, "#6a5a7a") + mary(460, 870, 1.45, 1, sit=True, dress="#e8dcec", tilt=4, arm=[(30, 56), (50, 90)], arm2=[(10, 50), (46, 78)])
    b += table(790, 740, 170, 160, "#3a2a2a") + lamp(790, 740, .8, shade="#d8703c") + light_pool(800, 880, 520, 40, "#ffd890", .2)
    b += pechorin(980, 900, 1.45, -1, sit=True, seat="#6a3c3c", arm=[(40, 20), (96, -10)], arm2=[(30, 70), (60, 100)])
    b += armchair(1300, 890, 230, "#4a2a34", 1.35) + vera(1400, 890, 1.35, -1, sit=True, dress="#8a9ab4", tilt=4, arm2=[(6, 50), (-12, 100)])
    b += glow(1440, 800, 380, "#04040a", .6)
    return svg(b)

import json
_names = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "art_assign.json")))["c"]
PICTURES = {n: globals()[n[:4]] for n in _names if n[:4] in globals()}

_M = {
 "pm01": ("A young officer in a plain coat leans on the sill of an open window in a small room, looking out over cherry blossom at blue mountains and distant snow peaks.", [[.45, .42], [.64, .3], [.2, .62]], None),
 "pm02": ("On a sunny morning, shabby provincial families and fashionable ladies with parasols and dandies in pale-blue neckties climb a path toward the spring.", [[.2, .85], [.42, .75], [.7, .6]], None),
 "pm03": ("Two young army men embrace beside the little bath-house at the spring; one, a cadet in a grey greatcoat, has a crutch.", [[.5, .4], [.35, .35], [.2, .3]], None),
 "pm04": ("An older lady and a slim young girl in pearl-grey walk toward the well while two army men watch from the corner of the house.", [[.6, .6], [.88, .7], [.2, .6]], None),
 "pm05": ("A lame cadet strikes a dramatic pose on his crutch beside the well while a young princess turns her head and his friend stands smiling.", [[.45, .45], [.74, .6], [.2, .6]], None),
 "pm06": ("A slim girl in grey bends to pick up a glass from the sand and hand it to a cadet on a crutch, while an older princess sits on a bench in the gallery.", [[.55, .65], [.74, .55], [.35, .62]], None),
 "pm07": ("A small frail doctor in yellow gloves sits by the open window across a small table from the officer who talks with him.", [[.7, .62], [.35, .6], [.5, .75]], None),
 "pm08": ("In a hot room the officer lies on the divan with hands behind his head staring at the ceiling while the doctor sits in an armchair; flies drift in the sunlight.", [[.75, .7], [.2, .62], [.18, .25]], None),
 "pm09": ("In the afternoon the doctor leans forward in his armchair to tell the officer on the divan the gossip; the officer smiles at the ceiling.", [[.2, .72], [.65, .65], [.85, .3]], None),
 "pm10": ("The doctor lays a hand on the pale officer's chest while the officer looks away toward the window.", [[.45, .6], [.58, .5], [.78, .35]], None),
 "pm11": ("On the evening boulevard a haughty young princess sits with her mother among admirers on one bench, while on another an officer entertains a laughing circle.", [[.2, .75], [.75, .7], [.5, .65]], None),
 "pm12": ("A cadet in a soldier's greatcoat talks eagerly and self-importantly while the officer sits at ease in an armchair, listening with a hidden smile.", [[.38, .45], [.72, .62], [.2, .3]], None),
 "pm13": ("The cadet, red in the face, thumps the table with his fist, a silver ring on his finger, while the officer sits calmly watching.", [[.5, .55], [.38, .35], [.78, .6]], None),
 "pm14": ("In a rocky grotto a pale woman in a straw hat and black shawl sits on a stone bench beside an officer who holds her hand, with a storm gathering outside.", [[.3, .65], [.6, .4], [.75, .6]], None),
 "pm15": ("In the grotto during the thunderstorm the pale woman sits close to the officer while outside the dark sky and bending bushes show the gusts.", [[.8, .65], [.3, .35], [.5, .75]], None),
 "pm16": ("An officer in Circassian dress gallops a spirited horse through tall grass on the steppe beneath blue mountains, with Cossack lookout towers on either side.", [[.58, .6], [.15, .45], [.9, .6]], None),
 "pm17": ("A party of riders in a grassy ravine halts by a brook; a cadet leads a young princess's horse by the bridle as an officer in Circassian dress emerges from behind a bush.", [[.55, .65], [.85, .6], [.2, .75]], None),
 "pm18": ("At night on the lime-tree boulevard a lone officer sits on a bench under the rising moon as a lame cadet hurries toward him along the path.", [[.2, .7], [.68, .65], [.65, .3]], None),
 "pm19": ("Seen from the dark outside, a cadet presses his face to a window glass looking at ladies waltzing in a candle-lit ballroom.", [[.2, .65], [.55, .6], [.6, .25]], "flicker"),
 "pm20": ("An officer waltzes with a young princess in a pale gown while a flushed drunken gentleman with long moustaches approaches and a dragoon captain and comrades laugh at the edge of the floor.", [[.5, .6], [.8, .65], [.14, .65]], "flicker"),
 "pm21": ("During the mazurka an officer and a young princess sit side by side on a settee at the edge of the floor, while a small doctor in black stands by the supper table.", [[.45, .6], [.78, .7], [.6, .15]], "flicker"),
 "pm22": ("On the evening boulevard a cadet grips an officer's hand with theatrical rapture while strollers pass under the trees.", [[.4, .55], [.5, .65], [.65, .45]], None),
 "pm23": ("In the Ligovskoys' drawing-room guests take tea while a young princess sits at the piano, a cadet leans on it gazing at her, and a pale woman speaks to an officer at the window.", [[.5, .7], [.78, .65], [.2, .65]], "flicker"),
 "pm24": ("A young princess rises from the piano with a teasing face toward an officer who stands apart smiling, while a cadet watches her from a chair.", [[.62, .65], [.17, .65], [.85, .65]], "flicker"),
 "pm25": ("On a bright morning at the spring a young princess sits turned away from a talkative cadet, yawning into her gloved hand, while an officer watches from beside a column.", [[.4, .62], [.55, .62], [.8, .65]], None),
 "pm26": ("An officer sits alone at a writing desk by the window, head on his hand, with an open journal and a pen, looking out at the garden and the slope.", [[.75, .62], [.5, .66], [.22, .35]], None),
 "pm27": ("A delighted young man bursts in and embraces the officer, a bottle of champagne and glasses on the table, while the small doctor in black stands in the doorway with a dry smile.", [[.35, .55], [.6, .75], [.87, .62]], None),
 "pm28": ("At evening a company climbs a narrow path on the slope of Mashuk between bushes and rocks while an officer helps a young princess up the path.", [[.45, .68], [.58, .8], [.62, .55]], None),
 "pm29": ("At dusk at the edge of the Chasm a young princess stands on an officer's arm with wet eyes while other ladies cover their eyes a little way off.", [[.36, .75], [.7, .75], [.5, .6]], None),
 "pm30": ("Late in the evening in the drawing-room an officer tells stories to a young princess who listens intently, while a pale woman sits in the shadow of an armchair by the window.", [[.3, .7], [.62, .72], [.88, .75]], "flicker"),
}
META = {n: {"alt": _M[n[:4]][0], "focus": _M[n[:4]][1], "fx": _M[n[:4]][2]} for n in _names}

if __name__ == "__main__":
    os.makedirs("art", exist_ok=True)
    for n, f in PICTURES.items():
        open(f"art/{n}.svg", "w").write(f())

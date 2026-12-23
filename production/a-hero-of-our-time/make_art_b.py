#!/usr/bin/env python3
"""Pictures of letter b: Maxim Maximych (mm), Taman (t), The Fatalist (fa)."""
import math, os
from artlib import *
from scenery import *
from heroes import *
import artlib

PICTURES, META = {}, {}


def pic(name, alt, focus, fx=None):
    def deco(f):
        PICTURES[name] = f
        META[name] = {"alt": alt, "focus": focus, "fx": fx}
        return f
    return deco


# ------------------------------------------------------------ my helpers
def clipped(x, y, w, h, inner):
    i = artlib._id()
    return f'<defs><clipPath id="{i}"><rect x="{x}" y="{y}" width="{w}" height="{h}"/></clipPath></defs><g clip-path="url(#{i})">{inner}</g>'


def smoke(x, y, n=5, s=1.0, col="#d8d4cc", o=.45, seed=1):
    r = R(seed)
    return "".join(ell(x + r.uniform(-8, 8) * k * s + k * 6 * s, y - k * 22 * s, (12 + k * 6) * s, (9 + k * 4) * s, col, op(f"{o*(1-k/(n+1)):.2f}")) for k in range(n))


def plank_wall(col, fy, floor="#3a2a1e", seed=2, line="#00000026"):
    r = R(seed)
    b = rect(0, 0, W, fy, col) + "".join(rect(x, 0, 3, fy, line) for x in range(0, W, 110))
    b += "".join(path(f"M{r.uniform(0,W):.0f} {r.uniform(0,fy-60):.0f} q10 18 0 40", "none", line, 3) for _ in range(14))
    b += rect(0, fy - 60, W, 60, "#00000026") + rect(0, fy - 66, W, 8, "#00000040")
    b += vgrad(0, fy, W, H - fy, floor, "#150d0c") + "".join(line_(0, fy + k * 50 + k * k * 4, W, fy + k * 50 + k * k * 4) for k in range(1, 6))
    return b


def line_(x1, y1, x2, y2): return line(x1, y1, x2, y2, "#00000040", 3)


def stove(x, y, s=1.0, lit=True, col="#e8e2d0"):
    b = rect(-90, -330, 180, 330, col) + rect(-100, -346, 200, 22, "#cfc8b4") + rect(-100, -20, 200, 20, "#b9b29c")
    b += "".join(line(-90, -330 + k * 55, 90, -330 + k * 55, "#00000018", 3) for k in range(1, 6))
    b += rect(-34, -170, 68, 70, "#2a1f1c", 8) + (rect(-24, -150, 48, 36, "#ff9a30", 6, op(.85)) + glow(0, -130, 150, "#ff9a30", .45) if lit else "")
    return g(b, x, y, s)


def bottle(x, y, col="#2e5a3a", s=1.0):
    return g(path("M-14 0 L-14 -80 Q-14 -96 -6 -108 L-6 -140 L6 -140 L6 -108 Q14 -96 14 -80 L14 0 Z", col) + rect(-14, -60, 28, 22, "#e8dcb8") + rect(-6, -146, 12, 8, "#8a1c1c"), x, y, s)


def pheasant(x, y, s=1.0):
    b = ell(0, -16, 64, 18, "#dfe3ea") + ell(0, -26, 44, 20, "#a85a28") + ell(-10, -34, 22, 8, "#c8803c") + path("M30 -30 L60 -44 L58 -30 Z", "#8a4a20")
    return g(b, x, y, s)


def kazbek(x, base, h, w=420):
    b = path(f"M{x-w/2} {base} L{x-w*.1} {base-h*.78} L{x} {base-h} L{x+w*.14} {base-h*.8} L{x+w/2} {base} Z", "#7f93b6")
    b += path(f"M{x-w*.3} {base-h*.45} L{x-w*.1} {base-h*.78} L{x} {base-h} L{x+w*.14} {base-h*.8} L{x+w*.32} {base-h*.45} L{x+w*.1} {base-h*.55} L{x-w*.06} {base-h*.42} Z", "#f2f5fa")
    b += path(f"M{x} {base-h} L{x+w*.14} {base-h*.8} L{x+w*.32} {base-h*.45} L{x+w*.1} {base-h*.3} Z", "#c8d2e4", e=op(.6))
    return b


def terek(y0, y1, col=("#6d7782", "#8a939c"), seed=2):
    r = R(seed)
    b = vgrad(0, y0, W, y1 - y0, *col)
    for _ in range(26):
        x, y = r.uniform(0, W), r.uniform(y0 + 4, y1 - 4)
        b += path(f"M{x:.0f} {y:.0f} q14 -6 28 0 q14 6 28 0", "none", "#e8eef2", 3, op(f"{r.uniform(.2,.5):.2f}"))
    return b


def low_houses(y, seed=1, n=9, cols=("#b9ae98", "#a89c86", "#c4b8a0"), x0=0, x1=W):
    r = R(seed)
    out = ""
    for i in range(n):
        x = x0 + (x1 - x0) * i / n + r.uniform(0, 40)
        w, h = r.uniform(80, 130), r.uniform(40, 62)
        out += rect(x, y - h, w, h, r.choice(cols)) + path(f"M{x-8} {y-h} L{x+w*.5} {y-h-28} L{x+w+8} {y-h} Z", "#6a5648") + rect(x + w * .2, y - h * .6, 14, 18, "#3a3844")
    return out


def bench(x, y, w=240, col="#6a4e34"):
    return rect(x - w / 2, y - 100, w, 14, col, 3) + rect(x - w / 2 + 14, y - 86, 12, 86, col) + rect(x + w / 2 - 26, y - 86, 12, 86, col)


def trunk_chest(x, y, s=1.0, col="#6a4a2c"):
    return g(rect(-70, -70, 140, 70, col, 4) + path("M-70 -70 Q0 -110 70 -70 Z", "#7a5a38") + rect(-70, -44, 140, 8, "#3a2a1c") + rect(-8, -52, 16, 20, "#c79a4a"), x, y, s)


def notebook(x, y, rot=0, s=1.0):
    return f'<g transform="translate({x} {y}) rotate({rot}) scale({s})">' + rect(-26, -18, 52, 36, "#e8dfc4", 2) + rect(-26, -18, 8, 36, "#6a3c2c") + "".join(line(-12, -8 + k * 8, 20, -8 + k * 8, "#8a7a6a", 2) for k in range(3)) + '</g>'


def dust(x, y, n=7, s=1.0, col="#c9b894", o=.5, seed=2):
    r = R(seed)
    return "".join(ell(x + r.uniform(-1, 1) * 80 * s + k * 40 * s, y - r.uniform(0, 60) * s, r.uniform(40, 90) * s, r.uniform(24, 50) * s, col, op(f"{o*(1-k/(n+2)):.2f}")) for k in range(n))


def window_open(x, y, w, h, view, frame="#4a3424"):
    return rect(x - 16, y - 16, w + 32, h + 32, frame, 4) + clipped(x, y, w, h, view) + line(x + w / 2, y, x + w / 2, y + h, frame, 10) + line(x, y + h * .5, x + w, y + h * .5, frame, 8) + rect(x - 26, y + h + 14, w + 52, 16, "#5a4430")


def tin_kettle(x, y, s=1.0):
    return g(path("M-30 0 L-24 -50 Q0 -64 24 -50 L30 0 Z", "#9aa0a8") + path("M24 -40 l30 -22 l4 8 l-26 22 Z", "#9aa0a8") + path("M-22 -52 Q0 -92 22 -52", "none", "#6a7078", 5) + ell(0, -52, 24, 6, "#6a7078"), x, y, s)


def lantern(x, y, s=1.0):
    return glow(x, y - 60 * s, 200 * s, "#ffc873", .6) + g(rect(-3, -150, 6, 150, "#3a2a1e") + rect(-4, -170, 60, 6, "#3a2a1e") + rect(30, -164, 24, 34, "#ffd070") + path("M26 -164 L58 -164 L42 -180 Z", "#2a1c14"), x, y, s)


def sheet_note(x, y):
    return ell(x, y, 48, 8, "#e8dfc4")


# ------------------------------------------------------------ MAXIM MAXIMYCH
@pic("mm01_vladikavkaz_inn_window", "Two men smoke at a table with a roast pheasant and a bottle in a bare Vladikavkaz inn, one by the window onto the Terek and Kazbek, the other by a lit stove.",
     [[.3, .45], [.72, .6], [.5, .7]])
def mm01():
    view = vgrad(0, 0, W, 900, "#aeb6bc", "#d6d8d4") + kazbek(300, 400, 300, 420) + mountains(380, ("#8a96aa", "#6a7690", "#55607a"), 11, snow=False, amp=110, layers=2) + terek(400, 470) + ground(470, "#6d6a50", "#4a4636", 7) + low_houses(520, 3, 6, x0=150, x1=500)
    b = plank_wall("#6a5640", 640, "#3a2a1e", 4)
    b += window_open(150, 120, 440, 330, view) + stove(1330, 660, 1.05)
    b += table(800, 590, 330, 170, "#8a7a62") + pheasant(780, 580, 1.2) + bottle(900, 584, s=.9) + cup(690, 582, .9)
    b += narrator(470, 770, 1.3, 1, sit=True, seat="#5a4430", arm=[(30, 60), (80, 80)], hat=None) + smoke(560, 470, 5, 1, seed=3)
    b += maxim(1125, 770, 1.3, -1, sit=True, seat="#5a4430", arm=[(30, 50), (70, 70)]) + smoke(1030, 460, 5, 1, seed=4)
    b += glow(1330, 560, 360, "#ff9a30", .22)
    return svg(b)


@pic("mm02_inn_yard_arrival_sunset", "At sunset a smart empty travelling carriage and carts of Armenian traders roll into the inn yard while a moustached servant in a Hungarian jacket knocks out his pipe, with cold peaks and mist behind.",
     [[.5, .72], [.78, .72], [.2, .35]])
def mm02():
    b = sky("evening") + sun(1180, 330, 50, "#ffd6a0") + mountains(380, ("#8a7aa0", "#665a88", "#4a4670"), 9, amp=190) + mist(500, 110, "#f2dccc", .5, 4) + mist(560, 60, "#f6e6d8", .45, 5)
    b += ground(560, "#8a7a5a", "#4a4030", 6) + road(900, 560, "#a69070", 800, 1100, 400)
    b += wallhouse(280, 590, 1.5, "#e2d8bc", "#8a4a3a", True) + fence(640, 0, 520, "#6a5640")
    b += cart(1250, 700, .9, -1) + cart(1400, 640, .7, -1) + ox(1130, 720, .8, -1) + cossack(1330, 760, .9, -1, coat="#6a4a3a", hat="kerchief")
    b += carriage(640, 780, 1.1, 1, "#27424a", "#d9b858", open_=False) + horse(960, 790, .95, 1, "#3a2a22")
    b += servant(1000, 840, 1.15, -1, coat="#7a3a30", moust="#2a1c14", arm=[(30, 50), (50, 20)]) + smoke(930, 560, 4, .8, seed=2)
    return svg(b)


@pic("mm04_inn_gate_waiting_night", "The old staff-captain sits alone on a bench by the inn gate at night under stars, a lantern beside him and lit inn windows behind.",
     [[.5, .62], [.82, .35], [.3, .4]])
def mm04():
    b = sky("night") + stars(5, 90, 500) + moon(260, 170, 36) + mountains(520, ("#2a3252", "#222a48", "#1a2038"), 3, snow=False, amp=200)
    b += ground(640, "#2a3228", "#12160f", 4, "#1e2a1c") + wallhouse(1180, 720, 2.0, "#a8a090", "#4a2e2a", True)
    b += rect(80, 330, 220, 330, "#2a2420") + path("M60 330 L190 270 L320 330 Z", "#1a1412") + rect(120, 400, 70, 260, "#1a1210")
    b += gate_post(330, 760, 1.4) + gate_post(700, 760, 1.4) + path("M330 560 Q515 480 700 560", "none", "#5a4a3a", 14)
    b += lantern(610, 760, 1.3) + light_pool(520, 800, 300, 40)
    b += bench(560, 780, 300) + maxim(500, 780, 1.1, 1, sit=True, arm=[(20, 70), (40, 100)], cloak=None) + smoke(570, 440, 3, .7, seed=3)
    b += glow(1130, 580, 260, "#ffc873", .3)
    return svg(b)


@pic("mm06_pechorin_on_bench", "A pale fair young officer in a dusty velvet coat sits idly on a bench by the inn gate with a cigar, looking toward the blue Caucasus, his carriage hitched behind.",
     [[.45, .5], [.75, .6], [.2, .3]])
def mm06():
    b = sky("morning") + clouds(4, 5, 60, 240, "#fff4e0", .6) + mountains(360, ("#8aa0c4", "#6a82ac", "#546a94"), 14, amp=190) + mist(480, 80, "#f4e6d8", .35, 5)
    b += ground(560, "#8a8a5a", "#4a4a34", 3) + road(900, 560, "#b6a27c", 720, 1000, 160)
    b += carriage(1150, 740, 1.2, -1, "#2c4448") + horse(840, 750, 1.05, -1, "#7a4a2a") + horse(690, 745, 1.0, -1, "#3a2a22")
    b += soldier(1380, 780, 1.0, -1, coat="#6a5a46", hat="cap")
    b += wallhouse(260, 620, 1.2, "#e2d8bc", "#8a4a3a") + bench(600, 780, 360) + gate_post(90, 860, 1.2)
    b += pechorin(520, 780, 1.45, 1, sit=True, coat="#3a2a3a", arm=[(20, 70), (60, 66)], arm2=[(10, 70), (30, 120)]) + smoke(640, 500, 4, .7, "#dad4cc", .5, 6)
    return svg(b)


@pic("mm07_gate_meeting", "Out of breath, the old staff-captain seizes the cool outstretched hand of the elegant young traveller beside his waiting carriage.",
     [[.5, .5], [.34, .45], [.7, .42]])
def mm07():
    b = sky("pale") + mountains(380, ("#8a9ab6", "#6e7e9e", "#566684"), 8, amp=170) + mist(480, 70, "#f0e8dc", .4, 7) + ground(560, "#7e8458", "#434a30", 8) + road(900, 560, "#b2a07e", 800, 1000, 200)
    b += carriage(1250, 700, 1.3, -1, "#2c4448") + horse(1550, 710, 1.1, -1, "#7a4a2a")
    b += soldier(1080, 740, .85, -1, coat="#52463a", hat="cap")
    b += pechorin(560, 830, 1.5, 1, arm=[(30, 60), (110, 72)], arm2=[(-8, 60), (4, 112)])
    b += maxim(880, 830, 1.5, -1, arm=[(30, 54), (90, 60)], arm2=[(30, 60), (70, 80)]) + ell(905, 880, 50, 9, "#00000040")
    b += dust(1000, 840, 4, .6, "#d6c8a8", .4, 3)
    return svg(b)


@pic("mm08_carriage_leaves", "The traveller is already seated in his carriage, which drives away in dust along a stony road while the old staff-captain stands staring after it.",
     [[.7, .5], [.3, .65], [.55, .8]])
def mm08():
    b = sky("day") + clouds(2, 4, 60, 260) + mountains(400, ("#8aa6c8", "#6a88b0", "#4e6a94"), 12, amp=180) + ground(520, "#7a7e54", "#444a2e", 9)
    b += road(900, 520, "#b0a07a", 540, 1200, 150) + boulders(3, 14, 640, 880) + tufts(5, 620, 880, 12, "#4a5a34")
    b += dust(860, 700, 7, 1.1, "#d6c8a8", .6, 5)
    b += pechorin(560, 618, .66, -1, coat="#3a2a3a", sit=True)
    b += carriage(560, 640, 1.0, -1, "#2c4448", hood=False)
    b += horse(260, 690, .8, -1, "#3a2a22") + horse(130, 690, .8, -1, "#6a3c24")
    b += maxim(1230, 840, 1.55, -1, arm=[(10, 70), (22, 110)])
    return svg(b)


@pic("mm09_yard_papers", "In the inn yard beside his cart the old staff-captain throws old notebooks on the ground one after another while the narrator watches and gathers them.",
     [[.62, .55], [.38, .62], [.5, .85]])
def mm09():
    b = sky("pale") + mountains(330, ("#98a6bc", "#7a88a4", "#5e6a88"), 6, amp=150) + mist(450, 70, "#f0e8dc", .4, 5)
    b += ground(500, "#8a7e5a", "#4a4230", 2) + wallhouse(240, 640, 1.8, "#e2d8bc", "#8a4a3a") + fence(560, 560, 1600, "#6a5640")
    b += cart(1250, 760, 1.5, -1) + trunk_chest(1010, 790, 1.2)
    b += "".join(notebook(x, y, r, 1.2) for x, y, r in ((700, 850, 14), (790, 872, -20), (860, 836, 40), (620, 880, 8), (930, 880, -8)))
    b += notebook(880, 610, 25, 1.2) + notebook(800, 680, -30, 1.1) + notebook(740, 740, 20, 1.0)
    b += maxim(1020, 850, 1.45, -1, arm=[(34, 50), (86, 20)]) + narrator(450, 850, 1.4, 1, hat="cap", arm=[(20, 80), (30, 150)])
    return svg(b)


@pic("mm10_inn_parting", "In the plain inn room at morning the narrator in his cap, ready to leave, and the old staff-captain standing stiff and cold part drily.",
     [[.35, .5], [.65, .5], [.82, .35]])
def mm10():
    view = vgrad(0, 0, W, 900, "#f6d8a8", "#e8ecf0") + mountains(300, ("#a8b4cc", "#8a98b4", "#6a7a9c"), 17, amp=110, layers=2) + ground(380, "#7a7a54", "#4a4a34", 2)
    b = plank_wall("#7a6850", 640, "#3a2a1e", 6) + window_open(640, 120, 320, 330, view) + glow(800, 420, 520, "#ffe3b0", .28)
    b += table(1330, 600, 300, 170, "#6a5a44") + samovar(1330, 585, .8) + cup(1230, 592, .8) + cup(1440, 592, .8)
    b += bench(220, 790, 240) + trunk_chest(190, 780, 1.1) + g(rect(-60, -50, 120, 50, "#8a6a3a", 4) + rect(-60, -30, 120, 6, "#4a3a22"), 330, 800, 1)
    b += narrator(500, 840, 1.45, 1, hat="cap", cloak="#5a4a3a") + maxim(1000, 840, 1.45, -1, arm=[(0, 70), (4, 118)], hat=None) + smoke(1060, 400, 0)
    return svg(b)


@pic("t01_travellers_desk_preface", "By a tallow candle at night a traveller-writer bends over a table covered with the thick worn notebooks of a dead man's journal, pen in hand.",
     [[.45, .55], [.62, .7], [.3, .3]], "flicker")
def t01():
    b = plank_wall("#3a2c34", 640, "#2a1c18", 3) + window_open(1120, 130, 280, 300, vgrad(0, 0, W, 900, "#0c1228", "#2a3560") + stars(7, 30, 600), "#2a1a14") + moon(1260, 240, 28)
    b += rect(80, 90, 200, 260, "#2a2024", 4) + rect(90, 100, 180, 120, "#4a3a44") + rect(100, 230, 160, 100, "#3a2c34")
    b += table(780, 560, 700, 200, "#4a3a2a")
    b += "".join(notebook(560 + i * 60, 548 - (i % 2) * 6, -8 + i * 6, 1.4) for i in range(4)) + "".join(notebook(1000 + i * 50, 546, 4 - i * 8, 1.3) for i in range(3))
    b += rect(780, 536, 150, 14, "#e8dfc4", 2) + notebook(840, 542, 3, 1.5)
    b += candle(930, 540, 1.3) + light_pool(780, 560, 380, 40, "#ffd890", .3)
    b += narrator(540, 820, 1.35, 1, sit=True, seat="#4a3424", tilt=14, arm=[(40, 76), (110, 106)], arm2=[(10, 80), (60, 112)])
    return svg(b)


# ------------------------------------------------------------ TAMAN
def reed_hut(x, y, s=1.0, lit=False, door=True, wall_="#a89878"):
    """A low Taman hut: whitewashed clay walls, a heavy shaggy reed roof, a small door; y = the ground."""
    r = R(5)
    b = rect(-180, -110, 360, 110, wall_) + rect(-180, -20, 360, 20, "#00000020")
    b += path("M-230 -104 L-150 -190 L150 -190 L230 -104 Z", "#8a7448")
    b += "".join(path(f"M{-220+i*22} -104 q4 -40 {r.uniform(-4,4):.0f} -80", "none", "#6a5632", 3) for i in range(20))
    b += path("M-230 -104 L230 -104", "none", "#5a4628", 8)
    if door:
        b += rect(-40, -82, 56, 82, "#241a14")
    b += rect(70, -88, 56, 40, "#ffc873" if lit else "#3a3a40") + (glow(98, -68, 120, "#ffc873", .5) if lit else line(98, -88, 98, -48, "#6a5a48", 4))
    return g(b, x, y, s)


def sea_night(y0, y1=H, seed=2, cols=("#101a30", "#1c2c4c"), foam="#cfd8e6", o=.5):
    r = R(seed)
    b = vgrad(0, y0, W, y1 - y0, *cols)
    for _ in range(int((y1 - y0) / 6)):
        x, y = r.uniform(0, W), r.uniform(y0 + 6, y1)
        b += path(f"M{x:.0f} {y:.0f} q18 -9 36 0 q18 9 36 0", "none", foam, 3, op(f"{r.uniform(.1,o):.2f}"))
    return b


def moon_path(x, y0, y1, w0=60, w1=220):
    return path(f"M{x-w0/2} {y0} L{x+w0/2} {y0} L{x+w1/2} {y1} L{x-w1/2} {y1} Z", "#e8ecf4", e=op(.16))


def rock_shore(y0, seed=3, cols=("#3a3a44", "#2c2c36", "#4a4a54"), n=14):
    r = R(seed)
    return "".join(path(f"M{x-s_:.0f} {yy} Q{x-s_*.6:.0f} {yy-s_*.9:.0f} {x:.0f} {yy-s_*.8:.0f} Q{x+s_*.7:.0f} {yy-s_*.7:.0f} {x+s_:.0f} {yy} Z", r.choice(cols))
                   for x, yy, s_ in ((r.uniform(0, W), r.uniform(y0, H), r.uniform(40, 120)) for _ in range(n)))


def foam_line(y, seed=2, n=20, o=.7):
    r = R(seed)
    return "".join(path(f"M{x:.0f} {yy:.0f} q{r.uniform(20,40):.0f} -14 {r.uniform(50,90):.0f} 0", "none", "#f0f4fa", r.uniform(4, 8), op(f"{r.uniform(.3,o):.2f}"))
                   for x, yy in ((r.uniform(0, W), y + r.uniform(-18, 18)) for _ in range(n)))


def burka_lump(x, y, s=1.0, col="#2e2a28"):
    """A Cossack asleep, rolled in his burka, head to the right."""
    return g(path("M-110 0 C-100 -50 -40 -62 30 -52 C70 -50 100 -30 110 0 Z", col) + circ(100, -22, 22, SKIN2) + path("M84 -34 C100 -56 124 -40 122 -20 Z", "#241c18") + ell(-10, -48, 60, 10, "#ffffff10"), x, y, s)


def hair_wring(x, y, s=1.0):
    return ""


@pic("t02_taman_arrival_night", "At night a mud-spattered post cart with a tired team stops at the gate of a stone house in Taman, where a Cossack sentry with a musket and an officer in a greatcoat stand in the lamplight, the moonlit shore hut far behind.",
     [[.4, .7], [.7, .65], [.88, .45]])
def t02():
    b = sky("night") + stars(12, 80, 360) + moon(1250, 150, 50) + hill(470, "#161c2e", 3, 14)
    b += sea_night(450, 560, 4) + moon_path(1250, 450, 560, 40, 200)
    b += reed_hut(1380, 560, .55, True) + fence(600, 1000, 1600, "#2a2018")
    b += ground(560, "#2a2a28", "#10100e", 5, "#1c2418") + path("M0 700 Q600 650 1600 720 L1600 900 L0 900 Z", "#26221e")
    b += rect(60, 250, 520, 430, "#cfc6b0") + rect(40, 236, 560, 30, "#6a4a3a") + "".join(rect(100 + i * 130, 330, 60, 80, "#ffc873" if i in (1, 3) else "#2a2a34") for i in range(4))
    b += rect(250, 470, 190, 210, "#2a2420") + path("M250 470 Q345 380 440 470 Z", "#2a2420") + rect(190, 420, 14, 260, "#4a3a30") + rect(486, 420, 14, 260, "#4a3a30")
    b += lantern(520, 700, 1.2) + glow(430, 640, 440, "#ffc873", .35)
    b += cart(930, 840, 1.25, 1, "#6a5a40") + horse(1160, 850, .95, 1, "#4a3a2c") + horse(1300, 850, .9, 1, "#2a2220")
    b += dust(780, 840, 4, .8, "#6a6458", .5, 3) + ell(930, 855, 150, 14, "#00000050")
    b += soldier(640, 810, 1.2, -1, coat="#3a4a64", hat="papakha", arm=[(20, 60), (40, 30)]) + rect(668, 560, 5, 190, "#2a2018")
    b += pechorin(790, 830, 1.2, 1, cloak="#4a4a46", hat="cap") + cossack(430, 770, 1.0, 1, coat="#3a4a64")
    return svg(b)


@pic("t03_blind_boy_at_the_door", "In the dark doorway of a reed-roofed shore hut at night an officer holds a sulphur match up to the face of a thin blind boy with white sightless eyes, sea mist around them.",
     [[.5, .5], [.58, .45], [.3, .6]])
def t03():
    b = sky("night") + stars(14, 50, 300) + moon(1350, 130, 44) + sea_night(330, 460, 2) + mist(440, 120, "#aab4c8", .35, 4) + ground(470, "#2a2a26", "#0e0e0c", 4, "#1c2418")
    b += rect(350, 160, 900, 760, "#a89878") + path("M300 190 L400 70 L1200 70 L1300 190 Z", "#7a6840")
    b += "".join(path(f"M{320+i*30} 190 q4 -60 0 -110", "none", "#5a4a28", 3) for i in range(32))
    b += rect(560, 260, 400, 640, "#0c0808") + vgrad(570, 270, 380, 630, "#16100c", "#2a1c14") + rect(540, 250, 20, 650, "#4a3a2a") + rect(960, 250, 20, 650, "#4a3a2a") + rect(540, 240, 440, 22, "#4a3a2a")
    b += g(blind_boy(0, 0, 1, 1, arm=[(10, 70), (22, 114)]), 700, 900, 1.9, 1)
    b += rect(1040, 380, 120, 100, "#6a6458") + line(1040, 380, 1160, 480, "#2a2a2a", 5)
    b += pechorin(1180, 920, 1.75, -1, cloak="#4a4a46", hat="cap", arm=[(-4, 80), (-8, 140)], arm2=[(60, 20), (100, -30)])
    b += glow(940, 440, 260, "#ffd070", .6) + path("M930 438 C940 410 934 400 930 396 C922 410 920 430 930 438 Z", "#ffd34a") + line(918, 450, 938, 438, "#e8d8a8", 4)
    b += mist(700, 140, "#aab4c8", .22, 8)
    return svg(b)


@pic("t04_hut_interior_night_watch", "Inside a poor hut at night an officer sits awake by a candle stub beside a Cossack asleep in his burka, while through the window a blind boy with a bundle slips down a steep moonlit path.",
     [[.5, .6], [.82, .38], [.22, .8]], "flicker")
def t04():
    view = vgrad(0, 0, W, 900, "#0c1228", "#2a3560") + stars(3, 30, 300) + moon(80, 90, 28) + sea_night(260, 400, 2) + path("M0 330 L260 330 L330 400 L0 400 Z", "#3a3a44") + path("M0 400 Q120 330 340 300 L340 400 Z", "#2a2a30")
    view += g(blind_boy(0, 0, 1, 1, arm=[(10, 70), (22, 110)]) + rect(-10, -150, 36, 44, "#c8b898", 4), 190, 330, .5, 1)
    b = plank_wall("#7a6850", 600, "#2a1e16", 8, "#00000030") + rect(0, 0, W, 600, "#00000050")
    b += window_open(1000, 100, 360, 320, f'<g transform="translate(1000 100)">{view}</g>', "#3a2a1e") + line(1060, 140, 1110, 210, "#e8ecf4", 3) + line(1110, 210, 1100, 250, "#e8ecf4", 3)
    b += stove(300, 610, 1.15, False, "#9a9280") + trunk_chest(560, 640, 1.9, "#5a3a26")
    b += table(1000, 680, 430, 170, "#5a4430") + candle(1030, 668, 1.1) + light_pool(1000, 720, 360, 50)
    b += burka_lump(560, 840, 1.1)
    b += pechorin(1260, 800, 1.35, -1, sit=True, seat="#4a3424", coat="#3a3a44", arm=[(-10, 70), (-40, 110)])
    return svg(b)


@pic("t05_taman_shore_storm_night", "On a rocky Black Sea shore at night with foam on the boulders and a distant ship's lantern, a blind boy sits on the stones with a bundle beside a girl in white, while a hidden watcher peers from behind a foreground rock.",
     [[.5, .62], [.9, .78], [.3, .35]], None)
def t05():
    b = sky("storm") + rect(0, 0, W, 900, "#0a0e1a", 0, 'opacity=".62"') + moon(300, 120, 34, "#d8dcd8")
    b += clouds(3, 6, 40, 280, "#2a3040", .6) + sea_night(380, 620, 5, ("#0c1428", "#1c2c48"), o=.6)
    b += circ(1200, 420, 5, "#ffd070") + glow(1200, 420, 60, "#ffd070", .6) + path("M1180 420 L1220 420 L1200 380 Z", "#161214") + rect(1196, 380, 4, 40, "#161214")
    b += foam_line(560, 3, 16) + cliff(-40, 500, 520, 300, "#2e2c34", 4) + cliff(1160, 540, 520, 300, "#2e2c34", 5)
    b += mist(620, 120, "#b8c0d0", .3, 5) + ground(640, "#34322e", "#14120f", 6, "#2a2a22") + rock_shore(640, 3, n=10)
    b += foam_line(640, 7, 18, .8) + ell(760, 706, 170, 22, "#d8dce6", op(.2))
    b += blind_boy(690, 770, 1.95, 1, sit=True, seat=None) + g(rect(-24, -60, 60, 50, "#c8b898", 4), 770, 756, 1.3)
    b += undine(870, 780, 1.5, -1, dress="#e8e8e4", arm=[(8, 60), (30, 20)])
    b += path("M-60 900 L-30 650 Q80 560 240 600 Q420 660 470 900 Z", "#1c1b24") + path("M0 900 Q-20 760 120 700 Q300 690 340 900 Z", "#26242e")
    b += g(head(0, 0, "#2a1c18", "short"), 180, 690, 1.0, 1) + path("M130 706 Q170 664 240 678 L250 730 Z", "#26242e")
    b += "".join(path(f"M{300+i*18} 760 q-10 -50 -4 -70", "none", "#2a3a22", 4) for i in range(9))
    return svg(b)


def crimea_view():
    """A morning sea view for a window (local coordinates 0..W): lilac strip of the Crimean shore ending in a cliff with a white lighthouse tower."""
    b = vgrad(0, 0, W, 900, "#6fa8dc", "#cfe4f2") + clouds(5, 4, 30, 150, "#ffffff", .8)
    b += path("M0 330 L0 300 Q300 290 520 296 L700 300 L720 270 L760 266 L770 300 L900 304 L900 330 Z", "#9a86b4")
    b += rect(718, 232, 18, 40, "#f4f2ee") + path("M714 232 L727 214 L740 232 Z", "#b8483a") + waves(330, 900, 3, ("#4a86b4", "#2e6a9c", "#245a88"), "#eaf4fa")
    return b


@pic("t07_taman_morning_window_and_fortress", "On a bright morning an officer in a greatcoat looks out of a low hut window at a blue sky with torn clouds, the lilac strip of the Crimean shore ending in a cliff with a white lighthouse tower.",
     [[.35, .35], [.7, .6], [.2, .75]])
def t07():
    b = rect(0, 0, W, H, "#4a3a2a") + "".join(rect(0, y, W, 4, "#00000030") for y in range(0, 700, 70))
    b += rect(60, 60, 980, 720, "#c8bca0") + clipped(100, 100, 900, 640, f'<g transform="translate(100 -60) scale(.9)">{crimea_view()}</g>')
    b += rect(60, 60, 980, 40, "#6a5a40") + rect(60, 740, 980, 40, "#6a5a40") + rect(60, 60, 40, 720, "#6a5a40") + rect(1000, 60, 40, 720, "#6a5a40") + line(550, 100, 550, 740, "#6a5a40", 14)
    b += rect(40, 770, 1020, 26, "#7a6448") + rect(1040, 0, 560, H, "#3a2c20") + rect(1040, 0, 24, H, "#00000040")
    b += rect(0, 800, W, 100, "#2a1e16") + g(rect(-60, -60, 120, 60, "#6a4a2c", 4), 1400, 880, 1.2)
    b += pechorin(1180, 900, 1.9, -1, hat=None, coat="#4a4a48", arm=[(-30, 90), (-110, 40)], arm2=[(10, 80), (-40, 150)])
    b += glow(500, 300, 500, "#ffffff", .15)
    return svg(b)


@pic("t09_taman_girl_on_the_roof", "In the afternoon an officer in a burka sits on a stone by the fence looking out over the stormy sea while a slim girl in a striped dress with long loose braids stands singing on the reed roof of the hut, shading her eyes.",
     [[.3, .3], [.7, .72], [.45, .55]], None)
def t09():
    b = sky("storm") + clouds(3, 7, 30, 280, "#d8dde4", .55) + path("M0 0 L700 0 Q500 120 0 140 Z", "#6a7280", e=op(.4)) + glow(1200, 160, 400, "#fff0c8", .35)
    b += waves(380, 640, 6, ("#4a5a6c", "#5c6e82", "#4a5c70"), "#f0f4f8") + foam_line(560, 4, 18, .8) + cliff(0, 620, 700, 80, "#7a6e5e", 6)
    b += ground(660, "#8a8460", "#4a4630", 9) + fence(720, 0, 1000, "#6a5640", 70)
    b += reed_hut(1180, 740, 1.6, False) + boulders(2, 6, 760, 890)
    b += undine(1180, 440, 1.3, 1, dress="#c0a4a0", arm=[(26, -20), (50, -60)], arm2=[(-8, 60), (4, 110)]) + "".join(rect(1180 - 74 + 22 * k, 440 - 170, 9, 168, "#8a3a48", 0, op(.55)) for k in range(7))
    b += rect(300, 780, 140, 40, "#6a645c") + ell(370, 782, 80, 24, "#7a746a")
    b += pechorin(370, 790, 1.5, 1, sit=True, cloak="#3a342e", hat="cap", coat="#3a3a40", arm=[(14, 70), (30, 40)])
    return svg(b)


def harbour_bg(y=470):
    b = waves(y - 60, y + 40, 4, ("#6a8aa8", "#4a6c8c"), "#eef4f8") + path(f"M1000 {y} L1600 {y-8} L1600 {y+40} L1000 {y+40} Z", "#6a5e50")
    b += "".join(rect(1100 + i * 110, y - 160 + (i % 2) * 20, 5, 150, "#3a2a1e") + path(f"M{1105+i*110} {y-150+(i%2)*20} L{1160+i*110} {y-60} L{1105+i*110} {y-60} Z", "#e8e2d0") for i in range(3))
    return b


@pic("t10_taman_girl_and_old_woman", "Beside the hut in the afternoon the girl in a striped dress with fair braids stops and stares into the officer's eyes, while a deaf old woman stands laughing in the doorway and the harbour lies behind.",
     [[.5, .5], [.2, .55], [.78, .5]])
def t10():
    b = sky("day") + clouds(4, 5, 60, 260, "#ffffff", .7) + hill(420, "#9ab0b8", 5, 10) + harbour_bg(450) + ground(480, "#8e8a62", "#4c4a34", 11) + road(900, 500, "#b4a27c", 1000, 1200, 200)
    b += reed_hut(300, 700, 1.7, False) + fence(760, 560, 1600, "#6a5640", 70) + boulders(5, 6, 790, 890)
    b += old_woman(380, 700, 1.2, 1, arm=[(10, 60), (34, 90)]) + rect(280, 610, 0, 0, "#000")
    b += undine(780, 830, 1.5, -1, dress="#d8c8b8", arm=[(14, 60), (40, 70)], arm2=[(-14, 60), (-20, 100)]) + "".join(rect(780 - 55 + 18 * k, 830 - 215, 8, 210, "#8a3a48", 0, op(.5)) for k in range(6))
    b += pechorin(1060, 850, 1.55, -1, hat="cap", cloak="#4a4a48", arm=[(-10, 80), (-14, 130)])
    return svg(b)


@pic("t11_taman_doorway_talk", "At the hut door in the evening the officer has stopped the girl in the doorway; she laughs with her head thrown back, about to jump away like a startled bird.",
     [[.45, .35], [.65, .4], [.3, .8]])
def t11():
    b = sky("dusk") + stars(5, 30, 180) + mist(470, 90, "#e8c8b0", .4, 5) + hill(500, "#3a3548", 6, 12) + ground(560, "#4a4838", "#201e18", 3)
    b += rect(260, 120, 1000, 800, "#a89878") + path("M200 150 L330 30 L1190 30 L1320 150 Z", "#7a6840") + "".join(path(f"M{220+i*34} 150 q4 -50 0 -100", "none", "#5a4a28", 3) for i in range(32))
    b += rect(480, 260, 400, 640, "#1a120e") + vgrad(490, 270, 380, 630, "#3a2a1c", "#1a120e") + glow(680, 600, 340, "#ff9a30", .38) + rect(460, 250, 24, 650, "#4a3a2a") + rect(880, 250, 24, 650, "#4a3a2a") + rect(460, 240, 444, 24, "#4a3a2a")
    b += undine(660, 900, 1.9, 1, tilt=-18, dress="#d4cdc0", arm=[(60, -10), (90, -70)], arm2=[(-10, 70), (-20, 120)]) + "".join(rect(660 - 90 + 28 * k, 900 - 255, 10, 250, "#8a3a48", 0, op(.5)) for k in range(7))
    b += pechorin(1140, 920, 1.85, -1, cloak="#4a4a48", hat="cap", arm=[(-50, 70), (-130, 20)], arm2=[(10, 80), (-6, 130)])
    return svg(b)


@pic("t12_taman_hut_candle_evening", "Dusk inside the Taman hut: a candle on a rough table, a travelling pipe and a tin kettle by the stove, the girl in a light dress sitting silent opposite the officer, an old Cossack asleep on straw in the corner.",
     [[.5, .55], [.25, .8], [.82, .55]], "flicker")
def t12():
    b = plank_wall("#6a5a44", 620, "#2a1e16", 9, "#00000030") + rect(0, 0, W, 620, "#00000050") + glow(800, 560, 700, "#ffb860", .18)
    b += rect(1180, 120, 160, 200, "#1c2a44") + rect(1180, 120, 160, 200, "#00000000") + line(1260, 120, 1260, 320, "#3a2a1e", 8) + rect(1170, 108, 180, 14, "#3a2a1e")
    b += stove(240, 640, 1.2, True, "#8a8270") + tin_kettle(150, 440, 1.2)
    b += g(path("M-200 0 Q-180 -34 -100 -30 L160 -26 Q220 -22 230 0 Z", "#b89a58") + "".join(path(f"M{-190+i*30} -8 l{(-1)**i*18} -24", "none", "#8a7240", 3) for i in range(14)), 1250, 870, 1.2)
    b += g(cossack(0, 0, 1, 1), 1230, 830, .0001) + g(burka_lump(0, 0, 1.0, "#3a3a4a") , 1250, 840, 1.1)
    b += table(800, 640, 440, 170, "#6a4e34") + candle(790, 632, 1.2) + g(path("M0 0 L50 -6 L56 4 L4 8 Z", "#3a2a1e") + ell(54, -10, 12, 12, "#5a4a3a"), 900, 636, 1) + light_pool(800, 690, 420, 50, "#ffd890", .3)
    b += pechorin(520, 830, 1.5, 1, sit=True, seat="#4a3424", coat="#3a3a44", arm=[(30, 60), (100, 70)])
    b += undine(1090, 830, 1.5, -1, sit=True, seat="#4a3424", dress="#d8d2c4", arm=[(14, 60), (40, 100)])
    return svg(b)


@pic("t13_taman_night_boat", "On a black starry night with only two stars a girl in a thin dress leads an officer by the hand down a steep path to a lone boat moored at the water's edge, heavy slow waves below and another boat adrift far out.",
     [[.5, .5], [.3, .7], [.82, .72]], None)
def t13():
    b = vgrad(0, 0, W, 560, "#05070f", "#10182c") + circ(420, 130, 3.2, "#f4f0e0") + circ(900, 90, 2.6, "#f4f0e0") + sea_night(520, 900, 8, ("#080c18", "#142038"), o=.55)
    b += path("M-40 0 L-40 900 L620 900 L560 700 L420 520 L300 330 L240 150 L180 0 Z", "#0a0a10")
    b += path("M180 0 L240 150 L300 330 L420 520 L560 700 L620 900 L700 900 L640 700 L500 500 L380 300 L300 100 L260 0 Z", "#16161e")
    b += path("M300 300 L430 500 L560 690 L610 760 L650 760 L590 660 L450 470 L330 280 Z", "#3a3438")
    b += g(boat(0, 0, 1, 1, "#7a6648") + path("M-130 -24 L-240 -4", "none", "#8a7a5a", 5), 800, 740, 1.5, 1) + glow(800, 720, 260, "#cfd8f0", .25) + ell(800, 752, 220, 20, "#cfd8e6", op(.3))
    b += foam_line(790, 3, 10, .6) + path("M650 860 L1000 860", "none", "#cfd8e6", 6, op(.25))
    b += boat(1260, 640, .35, -1, "#2a2018") + foam_line(655, 5, 5, .4)
    b += undine(480, 560, .8, 1, dress="#e8e8e4", arm=[(30, 20), (70, 40)]) + pechorin(560, 650, .85, 1, cloak="#4a4a46", hat="cap", arm=[(-20, 60), (-50, 60)])
    b += mist(800, 120, "#2a3550", .35, 5)
    return svg(b)


@pic("t14_taman_smugglers_on_shore", "On the moonlit Taman shore a girl in a wet white shift wrings sea water from her long hair, a man in a Tatar cap with a big knife steps from a boat and the blind boy drags a sack over the stones, while the watcher lies hidden in the grass above the cliff.",
     [[.45, .6], [.7, .65], [.12, .12]], None)
def t14():
    b = sky("night") + stars(21, 70, 360) + moon(1200, 160, 54) + sea_night(360, 640, 9, ("#142238", "#26405e"), o=.5) + moon_path(1200, 360, 640, 50, 300)
    b += ground(640, "#3a3c40", "#14161a", 5, "#2a3a2c") + rock_shore(660, 8, ("#4a4c54", "#3a3c46", "#5a5c64"), 9) + foam_line(650, 2, 14, .7)
    b += boat(1080, 700, 1.3, -1, "#3a2c20", sail=None) + path("M1000 660 L1010 560", "none", "#2a1c14", 6)
    b += yanko(1210, 800, 1.3, -1, arm=[(10, 70), (4, 110)]) + rect(1160, 640, 8, 40, "#6a6a70", 0, 'transform="rotate(30 1160 640)"')
    b += undine(560, 810, 1.6, 1, dress="#e4e4e0", arm=[(30, -10), (50, -60)], arm2=[(30, -20), (44, -70)], tilt=6)
    b += blind_boy(900, 840, 1.6, -1, arm=[(30, 40), (70, 60)]) + g(ell(0, -22, 62, 30, "#a89a78") + path("M-62 -22 q-30 4 -54 -6", "none", "#8a7a5a", 8), 1010, 862, 1.0, 1) + path("M930 860 L1000 850", "none", "#6a5a42", 6)
    b += path("M-40 0 L-40 250 Q300 220 620 150 L660 0 Z", "#161a1c") + path("M-40 250 Q300 220 620 150 L640 190 Q300 280 -40 300 Z", "#2c3430") + tufts(4, 140, 280, 40, "#4a5a3c", 640)
    b += g(head(0, 0, "#2a1c18", "short"), 260, 150, 1.0, 1) + path("M200 170 Q240 120 330 140 L340 200 Z", "#1c2420") + tufts(6, 120, 220, 20, "#5a6a48", 480)
    return svg(b)


@pic("t15_taman_sail_into_moonlight", "A boat with a small sail leaves the shore across dark waves under a big moon while a blind boy stands alone on the stones, a lit hut window far behind him.",
     [[.7, .55], [.2, .7], [.1, .45]], None)
def t15():
    b = sky("night") + stars(31, 90, 420) + moon(1000, 190, 72) + sea_night(380, 900, 11, ("#101a30", "#223858"), o=.55) + moon_path(1000, 380, 900, 90, 700)
    b += glow(1000, 560, 260, "#e8ecf4", .25) + boat(1000, 600, 1.3, 1, "#4a3a2c", "#f2ecd8") + path("M1060 620 q100 14 240 0", "none", "#e8ecf4", 5, op(.35))
    b += path("M-40 700 L-40 560 Q160 540 420 700 Z", "#0e1420") + reed_hut(140, 580, .5, True)
    b += path("M-40 900 L-40 640 Q200 600 520 680 Q760 740 900 900 Z", "#242430") + rock_shore(700, 12, ("#34343e", "#2a2a34", "#44444e"), 10) + foam_line(700, 4, 12, .7)
    b += blind_boy(420, 780, 1.95, 1, arm=[(10, 70), (22, 114)])
    b += glow(420, 640, 280, "#cfd8f0", .08)
    return svg(b)


# ------------------------------------------------------------ THE FATALIST
def card(x, y, rot=0, s=1.0, heart=False):
    b = rect(-24, -34, 48, 68, "#f6f1e4", 5) + (path("M0 12 C-18 -2 -14 -18 0 -8 C14 -18 18 -2 0 12 Z", "#b02a34") + path("M-16 -24 l6 0 l-3 10 Z", "#b02a34") if heart else rect(-10, -10, 20, 24, "#222", 2))
    return f'<g transform="translate({x} {y}) rotate({rot}) scale({s})">{b}</g>'


def coins(x, y, n=8, seed=1):
    r = R(seed)
    return "".join(ell(x + r.uniform(-60, 60), y + r.uniform(-8, 8), 12, 5, "#e6b84a") + ell(x + r.uniform(-60, 60), y + r.uniform(-10, 6), 12, 5, "#f2cc66") for _ in range(n))


def pistol(x, y, rot=0, s=1.0):
    return f'<g transform="translate({x} {y}) rotate({rot}) scale({s})">' + path("M0 0 L52 -6 L54 4 L10 10 L2 30 L-10 28 Z", "#3a3a40") + rect(40, -8, 30, 6, "#8a8a92") + "</g>"


def sabre(x, y, rot=0, s=1.0):
    return f'<g transform="translate({x} {y}) rotate({rot}) scale({s})">' + path("M0 0 Q40 50 10 150 L0 150 Q22 50 -4 4 Z", "#b8c0cc") + rect(-10, -14, 20, 16, "#c79a4a", 3) + "</g>"


def kinzhal(x, y, rot=0, s=1.0):
    return f'<g transform="translate({x} {y}) rotate({rot}) scale({s})">' + path("M-6 0 L6 0 L8 90 L0 110 L-8 90 Z", "#c0c8d4") + rect(-10, -22, 20, 24, "#5a3a22", 3) + "</g>"


def officer_at(x, y, s=1.0, flip=1, coat="#3a4a64", hair="#4a3624", **k):
    return man(x, y, s, flip, coat=coat, trousers="#2a2a3a", hair=hair, style="short", moust=hair, **k)


@pic("fa01_stanitsa_card_table", "In the low whitewashed room of Major S in a Cossack village, worn officers sit round a candlelit table with cards thrown aside and pipes smoking while a tall dark lieutenant rises in the corner.",
     [[.5, .55], [.2, .5], [.8, .55]], "flicker")
def fa01():
    b = rect(0, 0, W, 640, "#d8ceb4") + rect(0, 0, W, 640, "#00000026") + rect(0, 580, W, 60, "#00000020") + vgrad(0, 640, W, 260, "#4a3626", "#1c1210")
    b += rect(0, 0, W, 90, "#6a5640") + "".join(rect(x, 0, 18, 90, "#4a3a2a") for x in range(100, W, 320))
    b += rect(60, 140, 200, 260, "#2a2220") + rect(68, 148, 184, 244, "#3a4a6a") + glow(160, 270, 260, "#9ab0d0", .1) + rect(1380, 160, 160, 220, "#2a2220") + rect(1388, 168, 144, 204, "#2a3550")
    b += table(800, 610, 720, 190, "#8a6a44") + "".join(card(520 + i * 70, 596 + (i % 2) * 8, (-1) ** i * (10 + i * 4), .7, i == 3) for i in range(7)) + coins(1000, 600, 6) + bottle(640, 600, "#3a2a22", .8) + cup(1100, 604, .8)
    b += candle(780, 592, 1.1) + candle(920, 596, 1.0) + light_pool(800, 660, 520, 60, "#ffd890", .28) + glow(800, 400, 600, "#ffc873", .15)
    b += officer_at(1120, 860, 1.0, -1, hair="#6a4a2a", coat="#4a5a44", sit=True, seat="#5a4430", arm=[(30, 60), (80, 80)]) + smoke(1060, 560, 4, .9, seed=2)
    b += officer_at(520, 860, 1.0, 1, hair="#2a2018", coat="#3a4a64", sit=True, seat="#5a4430", arm=[(30, 60), (80, 80)]) + smoke(590, 566, 4, .9, seed=3)
    b += officer_at(350, 700, .9, 1, hair="#8a6a3a", coat="#4a4a58", arm=[(14, 60), (60, 70)]) + officer_at(1300, 700, .9, -1, hair="#3a2a20", coat="#3a4a64", arm=[(14, 60), (40, 40)])
    b += vulich(1500, 880, 1.3, -1, arm=[(20, 70), (30, 120)])
    return svg(b)


def weapon_wall(x, y, n=3):
    b = rect(x - 20, y - 30, 360, 330, "#4a3a2c", 6, op(.5))
    b += kinzhal(x + 40, y + 20, 0, 1.2) + sabre(x + 110, y, 12, 1.0) + pistol(x + 190, y + 50, 0, 1.1) + pistol(x + 190, y + 110, 0, 1.1) + sabre(x + 290, y, -8, .9)
    return b


@pic("fa03_major_room_the_bet", "In the major's room gold coins lie on a table as a bet is laid with the major as judge, while a tall dark lieutenant takes a pistol from the weapons hung on the wall and the officers cry out.",
     [[.22, .45], [.55, .62], [.8, .5]], "flicker")
def fa03():
    b = rect(0, 0, W, 640, "#d4cab0") + rect(0, 0, W, 640, "#00000030") + vgrad(0, 640, W, 260, "#4a3626", "#1c1210") + rect(0, 0, W, 80, "#6a5640")
    b += weapon_wall(110, 170) + path("M120 230 q-30 100 20 160", "none", "#b02a34", 6, op(.0))
    b += table(900, 640, 700, 190, "#8a6a44") + coins(900, 628, 14, 3) + coins(760, 632, 6, 5) + candle(1080, 628, 1.1) + candle(700, 630, 1.0) + glow(900, 420, 700, "#ffc873", .18)
    b += vulich(300, 880, 1.45, 1, arm=[(30, -20), (60, -120)], arm2=[(-8, 62), (4, 112)])
    b += officer_at(640, 860, 1.0, 1, hair="#8a6a3a", coat="#4a4a58", sit=True, seat="#5a4430", arm=[(40, -30), (50, -90)])
    b += officer_at(1180, 860, 1.0, -1, hair="#2a2018", coat="#3a4a64", sit=True, seat="#5a4430", arm=[(40, -30), (50, -100)])
    b += old_prince(1000, 700, 1.1, -1, coat="#3a4a44", hat=None, sit=False, arm=[(30, 40), (60, 20)]) + officer_at(1440, 840, 1.15, -1, hair="#6a4a2a", coat="#4a5a44", arm=[(30, -20), (40, -80)]) + smoke(1190, 560, 4, .9, seed=5)
    return svg(b)


@pic("fa05_ace_of_hearts_falls", "In a tense hush the ace of hearts flutters down toward the table while every officer stares, a forage cap hanging above the window pierced through its middle and smoke drifting from a hole in the wall.",
     [[.5, .5], [.3, .3], [.7, .75]], None)
def fa05():
    b = rect(0, 0, W, 640, "#d4cab0") + rect(0, 0, W, 640, "#00000030") + vgrad(0, 640, W, 260, "#4a3626", "#1c1210") + rect(0, 0, W, 80, "#6a5640")
    b += window_open(1100, 150, 300, 300, vgrad(0, 0, W, 900, "#2a3560", "#7a7a9a"), "#4a3424") + g(path("M-30 0 C-34 -30 22 -34 30 -8 L34 0 Z", "#3a4254") + rect(-32, -6, 64, 8, "#232a38") + circ(0, -14, 4, "#f6e8a0"), 1250, 120, 1.4) + rect(1244, 100, 4, 8, "#3a2a1e")
    b += circ(240, 300, 8, "#1a1210") + circ(240, 300, 18, "#00000040") + smoke(240, 290, 6, 1.6, "#bcb8b0", .5, 8)
    b += table(800, 650, 760, 200, "#8a6a44") + coins(800, 638, 10, 2) + candle(950, 636, 1.2) + glow(800, 420, 700, "#ffc873", .15)
    b += card(780, 410, 24, 2.6, True) + path("M740 330 q40 -20 60 10", "none", "#ffffff", 3, op(.3)) + path("M800 500 q-30 -20 -20 -50", "none", "#ffffff", 3, op(.3))
    b += officer_at(420, 870, 1.15, 1, hair="#8a6a3a", coat="#4a4a58", sit=True, seat="#5a4430", arm=[(20, 60), (70, 80)])
    b += officer_at(1170, 870, 1.15, -1, hair="#2a2018", coat="#3a4a64", sit=True, seat="#5a4430", arm=[(20, 60), (70, 80)])
    b += officer_at(620, 700, 1.0, 1, hair="#6a4a2a", coat="#4a5a44") + officer_at(980, 700, 1.0, -1, hair="#4a3624", coat="#5a5a6a")
    b += vulich(120, 880, 1.4, 1, arm=[(10, 70), (30, 120)])
    return svg(b)


@pic("fa06_stanitsa_street_moonrise", "In an empty lane of the Cossack village late at night low mud-walled huts and wattle fences are silhouetted against a huge red moon rising behind the jagged roofline, as a lone officer in a greatcoat walks home looking up.",
     [[.5, .3], [.72, .78], [.2, .55]], None)
def fa06():
    b = vgrad(0, 0, W, 700, "#0a1030", "#4a2a4a") + stars(17, 100, 400) + glow(900, 520, 600, "#ff7040", .45) + circ(900, 500, 150, "#d8502c") + circ(900, 500, 150, "#ff8a50", op(.25))
    b += mist(640, 90, "#7a3a4a", .4, 2)
    roofs = ""
    xs = [-20, 140, 330, 520, 1180, 1380, 1560]
    for i, x0 in enumerate(xs):
        w, h = 220 + (i % 3) * 40, 120 + (i % 2) * 50
        roofs += rect(x0, 700 - h, w, h, "#1a1218") + path(f"M{x0-24} {700-h} L{x0+w*.5} {700-h-80} L{x0+w+24} {700-h} Z", "#120c12") + rect(x0 + 40, 700 - h * .6, 26, 30, "#ffc873" if i == 3 else "#201820")
    b += roofs + rect(0, 700, W, 200, "#1a1218") + vgrad(0, 690, W, 210, "#2a2028", "#0e0a0e") + path("M600 900 L760 690 L1060 690 L1380 900 Z", "#3a2a30", e=op(.6))
    b += fence(760, 0, 560, "#120c10", 90) + fence(780, 1160, 1600, "#120c10", 90)
    b += light_pool(900, 760, 200, 20, "#ff7040", .2)
    b += g(path("M-100 0 L100 0 L70 -420 L-70 -420 Z", "#0a060a"), 60, 900, 1.0) + g(path("M-100 0 L100 0 L70 -420 L-70 -420 Z", "#0a060a"), 1560, 900, 1.0)
    b += pechorin(820, 860, 1.45, 1, cloak="#2e2e30", hat="cap", tilt=-6, arm=[(-4, 80), (-8, 130)])
    return svg(b)


@pic("fa07_lane_slain_pig", "In a moonlit lane of the Cossack village an officer who has stumbled stands over the carcass of a pig cut in two while two Cossacks run from a side lane.",
     [[.42, .72], [.78, .5], [.2, .4]], None)
def fa07():
    b = vgrad(0, 0, W, 620, "#0c1230", "#3a4a78") + stars(9, 70, 300) + moon(1300, 170, 56)
    b += hill(560, "#1c2234", 4, 10) + wallhouse(250, 600, 1.7, "#6a6a70", "#2a2428") + wallhouse(1300, 620, 1.9, "#707078", "#2a2428") + rect(640, 480, 300, 140, "#2a2a3a") + path("M620 480 L790 420 L960 480 Z", "#1a1a26")
    b += ground(620, "#4a4a4c", "#222226", 6, "#34382c") + path("M520 900 L720 620 L900 620 L1200 900 Z", "#5a5654", e=op(.7)) + fence(680, 0, 520, "#2a2220", 80) + fence(690, 1240, 1600, "#2a2220", 80)
    b += ell(780, 840, 190, 18, "#000000", op(.3))
    b += g(path("M-90 0 C-96 -50 -40 -72 0 -66 L0 0 Z", "#cdb2a4") + path("M10 0 L10 -66 C60 -70 96 -46 90 0 Z", "#c4a89a") + path("M-4 -56 L-4 -4", "none", "#8a6a62", 4) + circ(-70, -52, 10, "#e8d4c8") + rect(-70, -4, 10, 12, "#8a6a62") + rect(60, -4, 10, 12, "#8a6a62"), 810, 840, 1.5, 1)
    b += pechorin(520, 850, 1.55, 1, cloak="#33353c", hat="cap", tilt=6, arm=[(-4, 80), (-8, 130)])
    b += cossack(1160, 760, 1.0, -1, arm=[(30, 40), (60, 30)]) + cossack(1380, 760, .85, -1, arm=[(30, 40), (60, 30)]) + dust(1260, 780, 3, .5, "#6a6a70", .3, 2)
    return svg(b)


def hut_bolted(x, y, s=1.0):
    b = rect(-200, -150, 400, 150, "#cfc4a8") + path("M-230 -148 L-160 -230 L160 -230 L230 -148 Z", "#7a6a48") + "".join(path(f"M{-220+i*22} -148 q3 -40 0 -76", "none", "#5a4a2a", 3) for i in range(20))
    b += rect(-60, -120, 90, 120, "#4a3220") + line(-60, -60, 30, -60, "#2a1c14", 6) + rect(-70, -66, 110, 10, "#2a2a2e") + rect(80, -110, 76, 56, "#6a5238") + rect(80, -110, 76, 56, "#00000030") + line(80, -82, 156, -82, "#2a2a2e", 5)
    b += rect(-170, -110, 76, 56, "#6a5238") + line(-170, -82, -94, -82, "#2a2a2e", 5)
    return g(b, x, y, s)


def morning_village(horizon=470):
    b = sky("morning") + clouds(6, 4, 50, 200, "#fff0dc", .55) + hill(horizon, "#9a9a7a", 3, 12) + low_houses(horizon + 40, 5, 8, ("#d8ccb0", "#c8bca0"), 0, W)
    b += ground(horizon + 60, "#8a8a5c", "#4a4a32", 4) + fence(horizon + 80, 0, 500, "#6a5640", 60) + fence(horizon + 80, 1200, 1600, "#6a5640", 60)
    return b


@pic("fa09_village_crowd_before_hut", "Early morning in the Cossack village: officers, Cossacks and wailing women crowd round a hut whose doors and shutters are bolted from inside, an old woman with a haggard face sitting on a thick log with her head in her hands.",
     [[.5, .6], [.22, .75], [.8, .6]], None)
def fa09():
    b = morning_village(430) + hut_bolted(800, 650, 1.65)
    b += g(rect(-70, -34, 140, 34, "#6a5238", 14) + ell(-70, -17, 10, 17, "#8a6a48"), 340, 820, 1.4)
    b += old_woman(330, 820, 1.35, 1, sit=True, arm=[(30, 70), (40, 20)], arm2=[(20, 70), (30, 10)], tilt=18, dress="#4a3a3a")
    b += woman(560, 760, 1.0, 1, dress="#7a4a4a", hair="#2a1c18", style="scarf", arm=[(30, -20), (40, -80)], arm2=[(10, 30), (24, -50)], tilt=-10) + woman(1160, 770, 1.05, -1, dress="#4a5a7a", hair="#3a2a1c", style="scarf", arm=[(20, -10), (30, -70)], arm2=[(0, 40), (10, -30)], tilt=8)
    b += officer_at(1000, 860, 1.2, -1, coat="#3a4a64", hair="#3a2a20", arm=[(20, 70), (36, 110)]) + officer_at(690, 880, 1.25, 1, coat="#4a5a44", hair="#8a6a3a", arm=[(20, 60), (60, 40)])
    b += cossack(1350, 840, 1.15, -1, arm=[(20, 70), (30, 110)]) + cossack(1480, 780, 1.0, -1) + officer_at(460, 760, .9, 1, coat="#3a4a64", hair="#2a2018") + cossack(1250, 740, .9, -1, coat="#3a4a64")
    b += pechorin(1030, 740, 1.0, -1, hat=None) 
    return svg(b)


@pic("fa10_hut_door_esaul_parley", "At the barred door of the hut an old grey esaul calls to the man inside, the major and officers stand in a half circle and three Cossacks wait by the door, while the narrator quietly walks round the corner of the hut toward a shuttered window.",
     [[.45, .55], [.2, .6], [.9, .6]], None)
def fa10():
    b = morning_village(450) + hut_bolted(660, 660, 1.75)
    b += rect(1100, 440, 420, 330, "#cfc4a8") + rect(1090, 432, 440, 20, "#7a6a48") + rect(1190, 520, 100, 110, "#6a5238") + line(1190, 575, 1290, 575, "#2a2a2e", 6)
    b += old_prince(520, 850, 1.4, 1, coat="#3a4a64", hat="papakha", arm=[(30, 50), (70, 20)])
    b += cossack(540, 700, 1.0, 1, arm=[(10, 70), (20, 110)]) + cossack(660, 700, 1.0, 1) + cossack(780, 700, .95, 1)
    b += officer_at(250, 880, 1.3, 1, coat="#3a4a64", hair="#6a4a2a") + officer_at(110, 840, 1.1, 1, coat="#4a5a44", hair="#2a2018") + officer_at(960, 900, 1.35, -1, coat="#3a4a64", hair="#8a6a3a", arm=[(20, 70), (30, 110)]) + officer_at(1090, 850, 1.2, -1, coat="#4a4a58", hair="#3a2a20")
    b += officer_at(780, 900, 1.45, -1, coat="#4a4a58", hair="#3a2a20", arm=[(30, 60), (50, 90)])
    b += narrator(1360, 740, .85, -1, hat="cap", cloak="#5a4a3a")
    return svg(b)


@pic("fa11_fortress_maxim_maximych", "In a fortress room an old staff-captain in a plain coat sits by the stove with his pipe and a glass of tea, shaking his head gravely as a younger officer tells his story.",
     [[.7, .55], [.3, .55], [.5, .3]], "flicker")
def fa11():
    b = plank_wall("#7a6a54", 640, "#3a281c", 10) + rect(0, 0, W, 640, "#00000030")
    b += stove(1380, 660, 1.3, True, "#e8e2d0") + glow(1380, 560, 400, "#ff9a30", .22)
    b += window_open(560, 140, 300, 300, vgrad(0, 0, W, 900, "#33406a", "#d8885a"), "#4a3424")
    b += table(790, 690, 360, 170, "#6a4e34") + cup(740, 682, 1.1) + candle(900, 680, 1.1) + light_pool(790, 740, 340, 40, "#ffd890", .3)
    b += narrator(400, 870, 1.5, 1, sit=True, seat="#4a3424", coat="#3a4a64", hat="cap", arm=[(30, 60), (90, 50)])
    b += maxim(1130, 870, 1.5, -1, sit=True, seat="#4a3424", hat=None, arm=[(30, 56), (60, 80)], tilt=6) + smoke(1060, 560, 5, 1.1, seed=3)
    return svg(b)


if __name__ == "__main__":
    os.makedirs("art", exist_ok=True)
    for n, f in PICTURES.items():
        open(f"art/{n}.svg", "w").write(f())

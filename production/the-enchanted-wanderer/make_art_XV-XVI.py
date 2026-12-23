#!/usr/bin/env python3
"""Pictures for chapters XV and XVI of The Enchanted Wanderer: the prince grows tired of Grusha, the horse-yard, Grusha's jealousy,
Evgenia Semyonovna's house in town, the nurse and the cupboard corridor, the talk overheard through the door, Makary's fair on the Volga,
the vanished wing, and the night on the river bank.  Run from the book folder:  ../pipeline/.venv/bin/python make_art_XV-XVI.py"""
import os
import artlib
from art_common import *


# ---------------------------------------------------------------- own helpers
def town_view(x, y, w, h):
    """Roofs, a church and onion domes of a provincial town, seen through a window (drawn inside x..x+w, y..y+h)."""
    i = artlib._id()
    b = rect(x, y + h * .55, w, h * .45, "#b8b0a0")
    r = R(x)
    for k in range(6):
        hx = x + k * w / 6 + r.uniform(-10, 10)
        hh = r.uniform(40, 80)
        b += rect(hx, y + h - hh - 30, w / 6 - 6, hh + 30, r.choice(["#e8dcc0", "#d8c8a8", "#c8d0c8"])) + path(f"M{hx-4:.0f} {y+h-hh-30:.0f} L{hx+w/12-3:.0f} {y+h-hh-60:.0f} L{hx+w/6-2:.0f} {y+h-hh-30:.0f} Z", r.choice(["#8a4a3a", "#4a6a5a", "#6a5a4a"]))
    b += church(x + w * .62, y + h * .72, .42, gold=True) + onion(x + w * .25, y + h * .62, .6, "#3a6a8a")
    return f'<clipPath id="{i}"><rect x="{x}" y="{y}" width="{w}" height="{h}"/></clipPath><g clip-path="url(#{i})">{b}</g>'


def interior(col, stripe, floor="#3a251c", fy=640, win=None, night=False, curtain="#6a3040", frames=(), door=None, lit=False, seed=1, rugcol=None, town=False):
    b = wall(col, stripe, floor, fy)
    if win:
        x, y, w, h = win
        b += window(x, y, w, h, ("#0e1230", "#2a2c58") if night else ("#a8c4dc", "#e6ecea"), rain=False, seed=seed, curtain=curtain, garden=not night and not town)
        if town:
            b += town_view(x, y, w, h) + line(x + w / 2, y, x + w / 2, y + h, "#2a1a14", 10) + line(x, y + h * .36, x + w, y + h * .36, "#2a1a14", 8)
            for fx, d in ((x - 16, 1), (x + w + 16, -1)):
                b += path(f"M{fx-d*30} {y-30} L{fx+d*w*.2:.0f} {y-30} C{fx+d*w*.16:.0f} {y+h*.4:.0f} {fx+d*8} {y+h*.5:.0f} {fx+d*w*.15:.0f} {y+h+50} L{fx-d*34} {y+h+50} Z", curtain)
            b += rect(x - 62, y - 44, w + 124, 18, GOLD, 6)
        if night:
            r = R(seed)
            b += "".join(circ(r.uniform(x + 10, x + w - 10), r.uniform(y + 10, y + h * .6), r.uniform(1, 2.2), "#f4efe0", op(.8)) for _ in range(14))
    for fx, fy_, fw, fh, inner in frames:
        b += frame(fx, fy_, fw, fh, inner)
    if door:
        dx, dw = door
        b += rect(dx - 14, fy - 400, dw + 28, 400, "#2a1a14") + rect(dx, fy - 386, dw, 386, "#6a4a30") + rect(dx + 16, fy - 360, dw - 32, 150, "#5a3c26", 4) + rect(dx + 16, fy - 190, dw - 32, 150, "#5a3c26", 4) + circ(dx + dw - 22, fy - 190, 7, GOLD)
    if rugcol:
        b += rug(800, 830, 680, rugcol)
    if lit:
        b += glow(800, 420, 640, "#ffc873", .3)
    return b


def sofa_s(x, y, s=1.0, w=380, col="#5a2e34", flip=1):
    return g(rect(-w / 2, -150, w, 120, col, 22) + rect(-w / 2 - 22, -118, 52, 118, col, 18) + rect(w / 2 - 30, -118, 52, 118, col, 18) + rect(-w / 2 + 20, -60, w - 40, 56, "#00000022", 14)
             + rect(-w / 2 + 6, -24, 12, 24, "#2a1a14") + rect(w / 2 - 18, -24, 12, 24, "#2a1a14"), x, y, s, flip)


def guitar(x, y, s=1.0, rot=-30):
    b = ell(0, 0, 46, 38, "#a8642c") + ell(0, -44, 36, 30, "#a8642c") + circ(0, -22, 12, "#3a2014") + rect(-6, -180, 12, 120, "#3a2014") + rect(-10, -206, 20, 30, "#2a160e", 4)
    b += "".join(line(-3 + i * 2, -200, -3 + i * 2, 20, "#e8dcc0", 1, op(.7)) for i in range(4)) + rect(-14, 10, 28, 6, "#3a2014")
    return f'<g transform="translate({x:.0f} {y:.0f}) rotate({rot}) scale({s:.3f})">{b}</g>'


def nurse(x, y, s=1.0, flip=1, **k):
    k.setdefault("dress", "#6a4a3a")
    return woman(x, y, s, flip, hair="#8a5a7a", style="scarf", collar="#d8d0c0", **k)


def maid(x, y, s=1.0, flip=1, **k):
    k.setdefault("dress", "#5a7a6a")
    return woman(x, y, s, flip, hair="#8a5a30", style="bun", **k) + g(path("M-6 -230 L36 -230 L44 -110 L-12 -110 Z", "#efe9dc"), x, y, s, flip)


def lyuda(x, y, s=1.0, flip=1, arm=None):
    return child(x, y, s, flip, "#e8c8d0", "#7a5434", arm=arm)


def valet(x, y, s=1.0, flip=1, **k):
    k.setdefault("coat", "#2a3a5a")
    return man(x, y, s, flip, hair="#c8c0b0", style="short", trousers="#e8e2d2", wide=.95, **k) + g(rect(-30, -250, 60, 10, GOLD) + rect(-30, -200, 60, 8, GOLD), x, y, s, flip)


def carriage(x, y, s=1.0, flip=1, col="#2a2a3a", horses=True, people=None):
    """A closed town carriage drawn by two horses (facing right)."""
    b = ""
    if horses:
        b += horse(250, 0, .82, 1, "#3a2418") + horse(300, 10, .82, 1, "#5a3420")
        b += line(110, -120, 340, -150, "#1a1418", 4) + line(110, -110, 380, -130, "#1a1418", 4)
    b += path("M-150 -260 L120 -260 L130 -210 L150 -110 L120 -70 L-150 -70 L-170 -120 Z", col) + rect(-160, -276, 290, 22, "#1a1a24", 8)
    b += rect(-120, -240, 90, 80, "#c8d8e0", 6) + rect(-10, -240, 90, 80, "#c8d8e0", 6)
    if people:
        b += people
    b += rect(-160, -78, 320, 10, GOLD, 3) + path("M120 -150 L190 -150 L200 -120", "none", "#1a1418", 6) + rect(150, -170, 60, 18, "#3a2a2a", 4)
    for wx, r_ in ((-100, 64), (110, 50)):
        b += circ(wx, -50, r_, "#1a1418") + circ(wx, -50, r_ - 10, "#6a4a30") + "".join(line(wx, -50, wx + (r_ - 10) * math.cos(a * math.pi / 6), -50 + (r_ - 10) * math.sin(a * math.pi / 6), "#1a1418", 4) for a in range(12)) + circ(wx, -50, 10, GOLD)
    return g(b, x, y, s, flip)


def church(x, y, s=1.0, wall_="#ece4d2", dome="#3a6a5a", gold=False):
    dc = "#d8a83c" if gold else dome
    b = rect(-80, -160, 160, 160, wall_) + rect(-40, -230, 80, 70, wall_) + path("M-46 -230 C-50 -290 0 -310 0 -340 C0 -310 50 -290 46 -230 Z", dc)
    b += line(0, -340, 0, -380, "#c8a040", 4) + line(-12, -366, 12, -366, "#c8a040", 4)
    b += "".join(rect(dx, -130, 18, 50, "#4a4a58", 8) for dx in (-56, -9, 38)) + rect(-90, -168, 180, 10, "#c8c0b0")
    b += rect(110, -300, 50, 300, wall_) + path("M104 -300 L135 -380 L166 -300 Z", dc) + rect(122, -270, 26, 40, "#4a4a58", 10)
    return g(b, x, y, s)


def stall(x, y, s=1.0, awn=("#c83a3a", "#f0e6d0"), goods=("#c83a3a", "#3a6ac8", "#e8b83a", "#3a9a5a")):
    b = rect(-120, -150, 240, 150, "#8a6a4a") + rect(-110, -140, 220, 90, "#3a2a20")
    for i in range(8):
        b += path(f"M{-140 + i * 35} -200 L{-105 + i * 35} -200 L{-105 + i * 35} -150 Q{-122 + i * 35} -136 {-140 + i * 35} -150 Z", awn[i % 2])
    b += rect(-146, -212, 292, 14, "#5a3a24")
    r = R(int(x))
    for i in range(6):
        b += rect(-104 + i * 36, -134, 30, 80, r.choice(goods), 3) + line(-104 + i * 36, -110, -74 + i * 36, -110, "#00000030", 3)
    return g(b, x, y, s)


def bale(x, y, s=1.0, col="#c83a3a"):
    return g(rect(-50, -60, 100, 60, col, 8) + line(-50, -40, 50, -40, "#00000040", 4) + line(-50, -22, 50, -22, "#00000040", 4) + rect(-50, -64, 100, 10, "#ffffff30", 4), x, y, s)


def barge(x, y, s=1.0, flip=1, sail_=True):
    b = path("M-160 0 L170 0 L130 34 L-130 34 Z", "#5a3a24") + rect(-120, -30, 180, 30, "#8a6a40", 4) + rect(-100, -54, 60, 24, "#b8a070", 4)
    if sail_:
        b += line(40, 0, 40, -200, "#3a2a1c", 5) + path("M46 -190 L46 -20 L150 -30 Q120 -110 46 -190 Z", "#efe6d0")
    return g(b, x, y, s, flip)


def onion(x, y, s=1.0, col="#d8a83c"):
    return g(rect(-18, -60, 36, 60, "#ece4d2") + path("M-22 -60 C-26 -90 0 -100 0 -120 C0 -100 26 -90 22 -60 Z", col) + line(0, -120, 0, -140, "#c8a040", 3), x, y, s)


def manor(x, y, s=1.0, lit=False, wall_="#e8dcc0", roof="#4a6a5a", cols=True):
    b = rect(-320, -200, 640, 200, wall_) + path("M-340 -196 L-300 -250 L300 -250 L340 -196 Z", roof)
    if cols:
        b += path("M-110 -200 L0 -290 L110 -200 Z", wall_) + path("M-90 -206 L0 -276 L90 -206 Z", "#d8ccb0") + "".join(rect(dx - 9, -200, 18, 200, "#f4ecd8") for dx in (-90, -30, 30, 90))
    for i, dx in enumerate((-290, -230, -170, 140, 200, 260)):
        b += rect(dx, -160, 34, 80, "#ffd27a" if lit else "#4a5a6a") + line(dx + 17, -160, dx + 17, -80, wall_, 3)
    for dx in (-60, 0):
        b += rect(dx + 14, -170, 34, 100, "#ffd27a" if lit else "#4a5a6a")
    b += rect(-120, -16, 240, 16, "#c8bca0")
    return g(b, x, y, s)


def cupboard(x, y, w=200, h=420, col="#5a3a24"):
    b = rect(x - w / 2, y - h, w, h, col, 4) + rect(x - w / 2 - 8, y - h - 16, w + 16, 20, "#3a2416", 4)
    b += rect(x - w / 2 + 12, y - h + 16, w / 2 - 18, h - 40, "#6a4a30", 4) + rect(x + 6, y - h + 16, w / 2 - 18, h - 40, "#6a4a30", 4) + circ(x - 10, y - h / 2, 5, GOLD) + circ(x + 10, y - h / 2, 5, GOLD)
    return b


def skirt(x, y, col, w=90, h=300):
    return line(x, y - 14, x, y + 4, "#3a2a1c", 3) + path(f"M{x-18} {y} L{x+18} {y} C{x+w*.5:.0f} {y+h*.5:.0f} {x+w*.6:.0f} {y+h*.8:.0f} {x+w*.7:.0f} {y+h} L{x-w*.7:.0f} {y+h} C{x-w*.6:.0f} {y+h*.8:.0f} {x-w*.5:.0f} {y+h*.5:.0f} {x-18} {y} Z", col) + path(f"M{x-w*.3:.0f} {y+h*.3:.0f} L{x-w*.4:.0f} {y+h} M{x+w*.2:.0f} {y+h*.35:.0f} L{x+w*.3:.0f} {y+h}", "none", "#00000026", 4)


def cot(x, y, s=1.0):
    b = rect(-130, -110, 260, 20, "#e8dcc4", 6) + "".join(rect(-130 + i * 26, -200, 8, 110, "#d8c8a4") for i in range(11)) + rect(-136, -210, 272, 14, "#c8b490", 6)
    b += rect(-140, -210, 14, 210, "#c8b490") + rect(126, -210, 14, 210, "#c8b490") + path("M-110 -110 C-80 -140 80 -140 110 -110 Z", "#e8a0b0") + ell(-80, -126, 34, 14, "#f8f4ea")
    return g(b, x, y, s)


def piano_r(x, y, s=1.0):
    return piano(x, y, s)


def door_crack_frame():
    """Darkness of the cupboard corridor around the narrow view through the crack of the door (used softly, to stay readable)."""
    i = artlib._id()
    return (f'<defs><radialGradient id="{i}" cx=".5" cy=".5" r=".72"><stop offset=".62" stop-color="#0a0608" stop-opacity="0"/><stop offset="1" stop-color="#0a0608" stop-opacity=".85"/></radialGradient></defs>'
            + rect(0, 0, W, H, f"url(#{i})") + rect(0, 0, 70, H, "#1a120e") + rect(W - 70, 0, 70, H, "#1a120e") + rect(60, 0, 14, H, "#3a2a1c") + rect(W - 74, 0, 14, H, "#3a2a1c"))


# ---------------------------------------------------------------- the pictures
def p15a():
    """XV 1: Grusha sings; the prince lolls on the sofa and yawns; Flyagin sits by the door and listens."""
    b = interior("#6a3a3c", "#5e3234", "#3a221c", win=(560, 110, 260, 330), night=True, curtain="#3a2a4a", frames=((150, 160, 200, 150, "#4a3a50"),), door=(1360, 170), lit=True, seed=5, rugcol="#4a2a3a")
    b += candle(470, 470, 1.0) + g(rect(-60, 0, 120, 14, "#3a2416", 4) + rect(-8, 14, 16, 160, "#3a2416") + rect(-40, 168, 80, 10, "#3a2416"), 470, 470, 1) + candle(1000, 470, 1.0) + g(rect(-60, 0, 120, 14, "#3a2416", 4) + rect(-8, 14, 16, 160, "#3a2416") + rect(-40, 168, 80, 10, "#3a2416"), 1000, 470, 1)
    b += sofa_s(330, 800, 1.35, 400, "#2c4a3c")
    b += prince(300, 870, 1.45, 1, sit=True, arm=[(26, 46), (24, -26)], arm2=[(-30, 40), (-60, 30)], tilt=-10)
    b += grusha(800, 880, 1.6, -1, arm=[(36, 44), (54, 20)], arm2=[(10, 60), (30, 96)], tilt=-8)
    b += guitar(760, 640, 1.15, -36)
    b += flyagin_young(1290, 880, 1.45, -1, sit=True, seat="#4a2e1c", arm=[(30, 60), (70, 104)], arm2=[(10, 60), (50, 110)])
    b += glow(800, 560, 420, "#ffd27a", .25)
    return b


def p15b():
    """XV 6: the prince, grown gloomy, walks about waving his hand: 'my affairs are in a very bad way'; Flyagin stands and listens."""
    b = interior("#5a6a5a", "#4e5e4e", "#3a2a1c", win=(1020, 100, 340, 380), curtain="#6a3a2a", frames=((140, 150, 220, 170, "#5a4a3a"), (420, 180, 140, 110, "#4a5a50")), seed=11, rugcol="#5a2a2c")
    b += table(560, 650, 360, 160, "#e6dcc8") + g(path("M-12 0 L-12 -70 L-6 -90 L-6 -110 L6 -110 L6 -90 L12 -70 L12 0 Z", "#2a4a2a") + rect(-6, -116, 12, 10, "#c8a040"), 500, 640, 1.1) + g(path("M-14 0 L14 0 L10 -40 L-10 -40 Z", "#d8e0e8", e=op(.8)), 580, 640, 1) + plate(650, 644, "#a84a3a", .8)
    b += prince(900, 880, 1.55, -1, arm=[(40, 30), (96, -20)], arm2=[(-10, 60), (6, 110)], tilt=6)
    b += flyagin_young(1260, 890, 1.55, -1, arm=[(10, 64), (24, 112)], arm2=[(-8, 62), (6, 112)])
    b += g(rect(-90, -120, 180, 90, "#6a3a2c", 20) + rect(-110, -100, 46, 100, "#6a3a2c", 16) + rect(64, -100, 46, 100, "#6a3a2c", 16) + rect(-90, -230, 180, 130, "#7a4434", 30), 200, 760, 1.1)
    return b


def p15c():
    """XV 25: the horse-yard full of bought horses; the prince rolls off again in his carriage; Grusha, with child, at the porch of her wing; Flyagin with the horses."""
    b = vgrad(0, 0, W, 560, "#8ab8dc", "#dce8ec", "#f2e8cc") + glow(1300, 120, 300, "#fff4c8", .5)
    b += hill(470, "#8a9a6a", 31, 20) + hill(520, "#6a8a4a", 32, 26) + "".join(tree(x, 540, h, seed=40 + i) for i, (x, h) in enumerate(((80, 260), (1500, 300), (1380, 220))))
    b += vgrad(0, 540, W, 360, "#b8a070", "#8a7048") + tufts(33, 560, 880, 30, "#6a6a3a")
    # Grusha's wing on the right
    b += g(rect(-190, -170, 380, 170, "#e8dcc0") + path("M-210 -166 L-150 -240 L150 -240 L210 -166 Z", "#7a4a3a") + "".join(rect(dx, -140, 36, 70, "#4a5a6a") for dx in (-160, -100, 70, 130)) + rect(-30, -110, 60, 110, "#5a3a24")
           + rect(-70, -14, 140, 14, "#c8bca0") + rect(-60, -130, 8, 116, "#e8e0cc") + rect(52, -130, 8, 116, "#e8e0cc") + path("M-80 -126 L0 -170 L80 -126 Z", "#7a4a3a"), 1320, 640, 1.1)
    # fence of the horse-yard
    b += "".join(rect(x, 560, 12, 120, "#6a4a30") for x in range(40, 1000, 110)) + rect(30, 590, 980, 10, "#7a5a3a") + rect(30, 630, 980, 10, "#7a5a3a")
    b += horse(220, 700, .85, 1, "#6a3c24") + horse(470, 690, .8, -1, "#c8b8a0") + horse(720, 700, .85, 1, "#2a2020") + horse(380, 760, .95, 1, "#8a5a30")
    b += flyagin_young(640, 880, 1.45, 1, arm=[(30, 40), (70, 10)]) + line(740, 590, 800, 640, "#3a2a1c", 4)
    b += horse(860, 880, 1.0, -1, "#5a3420")
    b += grusha(1320, 760, 1.15, -1, wide=1.25, arm=[(20, 60), (0, 86)], arm2=[(-4, 60), (10, 96)], tilt=6)
    b += carriage(1110, 548, .46, -1)
    return b


def p15d():
    """XV 32: tea in Grusha's wing; Grusha weeps and beats her breast with jealousy; Flyagin tries to talk her round."""
    b = interior("#7a4a3a", "#6c4032", "#3a221c", win=(160, 110, 280, 340), night=True, curtain="#a8442c", frames=((1180, 150, 170, 140, "#5a3a4a"),), lit=True, seed=21)
    b += g(path("M-60 -170 L60 -170 L60 -10 L-60 -10 Z", "#c89a46") + rect(-40, -150, 80, 120, "#3a2a2a") + circ(0, -90, 20, "#e8c88a") + glow(0, -90, 50, "#ffd27a", .6), 1460, 260, .9)
    b += table(800, 640, 460, 170, "#c8a87a") + samovar(720, 640, 1.0) + cup(860, 636, 1.0) + cup(960, 636, .9) + g(ell(0, 0, 40, 10, "#e8e0cc") + ell(0, -6, 30, 8, "#a8442c"), 640, 650, .8) + lamp(1040, 640, .7, "#c8603c")
    b += grusha(480, 880, 1.6, 1, wide=1.15, arm=[(30, 40), (14, 14)], arm2=[(20, 40), (6, 22)], tilt=10, dress="#8a2a3a")
    b += flyagin_young(1180, 880, 1.55, -1, sit=True, seat="#4a2e1c", arm=[(40, 40), (90, 20)], arm2=[(20, 60), (60, 90)])
    return b


def p15e():
    """XV 47: Flyagin comes to town, to the house of the prince's former love, kind Evgenia Semyonovna; she sits pensive by her piano."""
    b = interior("#c8c0a8", "#bab29a", "#4a3424", win=(1000, 90, 360, 400), curtain="#5a6a8a", frames=((520, 150, 180, 140, "#5a6a5a"),), seed=31, rugcol="#4a5a7a", town=True)
    b += piano(330, 660, 1.2)
    b += evgenia(560, 880, 1.6, 1, sit=True, seat="#5a3a4a", tilt=14, arm=[(20, 60), (50, 90)], arm2=[(10, 60), (40, 100)])
    b += flyagin_young(1150, 890, 1.6, -1, arm=[(10, 60), (24, 110)], arm2=[(-6, 62), (8, 112)])
    b += g(rect(-12, -40, 24, 40, "#e8dcc4") + ell(0, -40, 40, 10, "#e8dcc4") + path("M-20 -40 C-40 -80 0 -110 0 -70 C10 -110 40 -80 20 -40 Z", "#6a8a4a") + circ(0, -86, 10, "#e86a7a"), 860, 640, 1.2)
    b += g(rect(-60, 0, 120, 14, "#3a2416", 4) + rect(-8, 14, 16, 220, "#3a2416") + rect(-40, 230, 80, 10, "#3a2416"), 860, 640, 1)
    return b


def p15f():
    """XV 65: in Evgenia Semyonovna's nursery the old nurse Tatyana Yakovlevna treats Flyagin to tea; the housemaid runs in: 'the prince has come!'"""
    b = interior("#d8c8b0", "#cab8a0", "#5a4030", win=(140, 100, 280, 340), curtain="#b86a6a", frames=((560, 160, 120, 100, "#7a8a6a"),), door=(1360, 170), seed=41, rugcol="#8a5a4a")
    b += cot(560, 700, 1.1)
    b += table(820, 680, 320, 160, "#e8dcc8") + samovar(760, 680, .8) + cup(880, 676, .9) + g(path("M-10 0 L10 0 L8 -46 L4 -50 L4 -62 L-4 -62 L-4 -50 L-8 -46 Z", "#c8d8c0", e=op(.85)), 940, 678, 1)
    b += nurse(620, 880, 1.45, 1, sit=True, seat="#6a4a30", arm=[(40, 30), (80, 20)], arm2=[(20, 50), (60, 40)]) + ell(735, 543, 26, 6, "#f4efe2")
    b += flyagin_young(1080, 880, 1.5, -1, sit=True, seat="#6a4a30", arm=[(30, 50), (76, 40)], arm2=[(10, 60), (50, 90)])
    b += lyuda(300, 880, 1.3, 1, arm=[(20, 40), (40, 10)])
    b += maid(1420, 870, 1.3, -1, arm=[(40, 20), (90, -30)], arm2=[(30, 40), (60, 20)])
    return b


def p15g():
    """XV 70: the narrow cupboard corridor; Flyagin, hidden under the mistress's skirts hanging on the wall, listens at the locked door to the prince's voice."""
    b = vgrad(0, 0, W, 660, "#4a3a30", "#3a2c24") + vgrad(0, 660, W, 240, "#3a2418", "#1a100c")
    b += "".join(line(800 + (x - 800) * .55, 660, x, H, "#000", 3, op(.25)) for x in range(-600, 2300, 130))
    # far door at the end of the corridor with light round its edges
    b += rect(700, 240, 200, 420, "#a87a4a") + rect(712, 252, 176, 408, "#4a2e1c") + glow(800, 450, 300, "#ffc873", .35) + rect(706, 246, 188, 6, "#ffd88a") + rect(706, 246, 6, 414, "#ffd88a", e=op(.8)) + rect(888, 246, 6, 414, "#ffd88a", e=op(.8)) + circ(870, 470, 7, GOLD)
    b += cupboard(330, 760, 320, 600) + cupboard(1300, 760, 340, 620, "#4a3020")
    # a peg-rail with skirts
    b += rect(480, 130, 200, 12, "#3a2416") + skirt(520, 140, "#7a8aa0", 110, 380) + skirt(600, 150, "#8a5a6a", 110, 360) + skirt(650, 146, "#5a6a5a", 100, 340)
    b += flyagin_young(620, 880, 1.4, 1, sit=True, seat="#3a2416", arm=[(20, 60), (60, 100)], arm2=[(10, 60), (40, 100)], tilt=-8)
    b += skirt(470, 400, "#6a7a90", 190, 330) + skirt(800, 560, "#9a6a7a", 170, 200) + rect(780, 540, 60, 10, "#3a2416")
    b += g(ell(0, 0, 30, 8, "#e8e0cc") + path("M-18 -20 L18 -20 C16 0 -16 0 -18 -20 Z", "#f8f6ee"), 1010, 760, 1.2) + g(path("M-10 0 L10 0 L8 -46 L4 -50 L4 -62 L-4 -62 L-4 -50 L-8 -46 Z", "#c8d8c0", e=op(.85)), 1060, 770, 1.1)
    b += rect(990, 770, 120, 10, "#3a2416") + rect(1000, 780, 10, 100, "#3a2416") + rect(1090, 780, 10, 100, "#3a2416")
    b += glow(620, 460, 220, "#ffc873", .15)
    return b


def ev_room(night=False, carriage_x=None, carriage_back=False):
    b = interior("#b8c0b0", "#aab2a2", "#4a3424", win=(1000, 90, 380, 430), curtain="#5a6a8a", frames=((170, 150, 190, 150, "#5a6a5a"), (420, 170, 130, 110, "#7a6a5a")), seed=51, rugcol="#4a5a7a")
    if carriage_x is not None:
        b += rect(1000, 330, 380, 160, "#9a9a8a") + rect(1000, 460, 380, 30, "#8a8070")
        b += f'<clipPath id="wc"><rect x="1000" y="90" width="380" height="430"/></clipPath><g clip-path="url(#wc)">' + carriage(carriage_x, 480, .55, -1 if carriage_back else 1) + "</g>"
        b += line(1190, 90, 1190, 520, "#2a1a14", 10) + line(1000, 245, 1380, 245, "#2a1a14", 8)
    return b


def p16a():
    """XVI 1: through the crack above the door: the prince sits on the sofa; Evgenia Semyonovna stands at the window watching the carriage take her child away."""
    b = ev_room(carriage_x=1250)
    b += sofa_s(480, 800, 1.35, 440, "#5a3a4a")
    b += prince(430, 870, 1.45, 1, sit=True, arm=[(40, 50), (90, 40)], arm2=[(-20, 60), (-50, 80)])
    b += evgenia(1050, 880, 1.6, 1, arm=[(-30, 60), (-50, 100)], arm2=[(-20, 60), (-40, 100)], tilt=4)
    b += door_crack_frame()
    return b


def p16b():
    """XVI 13: 'I need money... just twenty thousand': the prince paints his cloth-mill plans; Evgenia Semyonovna listens and is silent."""
    b = ev_room()
    b += table(820, 650, 300, 160, "#e6e0d0") + lamp(820, 650, .7, "#8a9ab0", halo=False)
    b += sofa_s(420, 800, 1.35, 440, "#5a3a4a")
    b += evgenia(330, 870, 1.55, 1, sit=True, arm=[(30, 60), (50, 96)], arm2=[(10, 60), (40, 100)], tilt=6)
    b += prince(1100, 880, 1.6, -1, arm=[(50, 20), (110, -10)], arm2=[(40, 50), (90, 40)], tilt=-4)
    b += paper(700, 612, 90, 60, -8) + paper(760, 618, 80, 54, 6)
    return b


def p16c():
    """XVI 30: the cloudberries are refused; the prince kisses Evgenia Semyonovna's hands in farewell as the carriage comes back."""
    b = ev_room(carriage_x=1300, carriage_back=True)
    b += table(360, 650, 300, 160, "#e6e0d0") + g(ell(0, 0, 50, 12, "#d8e4ec") + path("M-44 -2 L44 -2 L30 -40 L-30 -40 Z", "#c8dce8", e=op(.85)) + "".join(circ(-24 + i * 12, -44 - (i % 2) * 6, 9, "#e8902c") for i in range(5)), 360, 646, 1)
    b += evgenia(640, 880, 1.6, 1, arm=[(30, 50), (70, 60)], tilt=-2)
    b += prince(930, 880, 1.55, -1, arm=[(40, 50), (84, 64)], arm2=[(20, 60), (40, 96)], tilt=18)
    return b


def p16d():
    """XVI 67: Makary's fair at Nizhny: bright stalls and bales of cloth on the Volga bank, the Asiatic merchants, and Flyagin taking orders and samples."""
    b = vgrad(0, 0, W, 460, "#6aa8d8", "#cfe4ec", "#f4ead0") + glow(300, 120, 320, "#fff4c8", .55)
    # the far bank with the kremlin and churches
    b += hill(300, "#9aa88a", 61, 30) + path("M700 300 L1600 230 L1600 380 L700 380 Z", "#8a9a6a")
    b += "".join(rect(x, 250 - (x - 900) * .06, 50, 60, "#b8584a") for x in range(900, 1560, 120)) + path("M880 300 L1600 260 L1600 290 L880 330 Z", "#b8584a")
    b += church(1180, 255, .45, gold=True) + church(1420, 238, .4) + onion(1000, 270, .7)
    b += vgrad(0, 360, W, 170, "#5a8ab0", "#3a6a90") + "".join(path(f"M{x} {y} q20 -5 40 0 t40 0", "none", "#e8f2f8", 2, op(.5)) for x, y in ((100, 400), (500, 380), (900, 420), (1300, 400), (300, 470), (1100, 470)))
    b += barge(300, 420, .6) + barge(760, 440, .55, -1) + barge(1240, 430, .5) + barge(1500, 470, .7, -1, False)
    b += vgrad(0, 520, W, 380, "#c8b088", "#9a8058")
    b += stall(160, 640, 1.0) + stall(1420, 640, 1.0, ("#3a6ac8", "#f0e6d0")) + stall(560, 600, .75, ("#3a9a5a", "#f0e6d0")) + stall(1060, 600, .75, ("#e8b83a", "#c83a3a"))
    b += tatar(330, 760, .9, 1, coat="#2c6a8a") + tatar(1240, 750, .85, -1, coat="#8a6a2c")
    b += bale(820, 870, 1.2, "#c83a3a") + bale(940, 870, 1.1, "#3a6ac8") + bale(880, 800, 1.0, "#e8b83a") + bale(200, 880, 1.0, "#3a9a5a")
    b += tatar(480, 880, 1.4, 1, coat="#a8442c", arm=[(40, 50), (90, 40)]) + khan(1340, 880, 1.4, -1, coat="#5a2a6a", arm=[(40, 50), (96, 40)])
    b += flyagin_young(900, 870, 1.5, -1, coat="#38465a", arm=[(40, 40), (96, 30)], arm2=[(20, 60), (60, 70)])
    b += g(rect(-40, -26, 80, 52, "#c83a3a", 4) + rect(-40, -6, 80, 12, "#e8b83a"), 770, 450, 1)
    return b


def p16e():
    """XVI 69: Flyagin comes back and cannot recognise the place: Grusha's wing is pulled down and a new building stands there; new haughty servants, and no one will say where she is."""
    b = vgrad(0, 0, W, 540, "#9ab0c4", "#d8dcd4", "#e8dcc0")
    b += hill(470, "#8a9a72", 71, 18) + "".join(tree(x, 540, h, seed=70 + i, leaf=("#c8982c", "#a87a30", "#7a8a4a")) for i, (x, h) in enumerate(((90, 300), (1530, 280), (420, 220))))
    b += vgrad(0, 540, W, 360, "#a89a78", "#7a6a4c") + path("M520 900 C640 760 760 660 820 600 L960 600 C1000 680 1080 780 1200 900 Z", "#c8b894")
    # the new building, freshly painted
    b += manor(980, 610, .9, wall_="#f2ecd8", roof="#4a7a8a")
    b += "".join(rect(x, 500, 10, 110, "#b8a88a") for x in (1290, 1340)) + rect(1270, 500, 90, 8, "#b8a88a") + g(rect(-60, -24, 120, 24, "#c8a878") + rect(-50, -48, 100, 24, "#b8986a"), 680, 640, 1)
    b += valet(1110, 760, 1.05, -1, arm=[(30, 40), (10, 70)], arm2=[(-10, 50), (4, 100)]) + valet(820, 680, .7, 1)
    b += nurse(330, 840, 1.25, 1, dress="#5a4a5a", arm=[(30, 40), (60, 20)], tilt=4)
    b += flyagin_young(620, 890, 1.6, 1, arm=[(30, 30), (40, -20)], arm2=[(-8, 62), (4, 112)], tilt=-6)
    b += g(ell(0, 0, 40, 30, "#8a7a5a") + line(0, -30, 30, -70, "#3a2a1c", 5), 520, 880, 1)
    return b


def p16f():
    """XVI 70: the wedding night: Flyagin sits on the steep bank above the little river; across the water the house blazes with lights and their reflections walk like pillars; out of the dark something comes flying at him."""
    b = starsky(81, 90, 600, "#070a1e", "#1e2244")
    b += hill(420, "#141a2a", 82, 18) + "".join(tree(x, 470, h, trunk="#0c0e14", leaf=("#161c26", "#1a2230", "#10141c"), seed=83 + i) for i, (x, h) in enumerate(((180, 200), (1350, 230), (1520, 190))))
    b += glow(900, 360, 520, "#ffc873", .3) + manor(900, 470, .95, lit=True, wall_="#c8b48a", roof="#2a3040")
    b += "".join(glow(x, 300, 30, "#ffe0a0", .6) for x in (640, 760, 1040, 1160))
    b += vgrad(0, 470, W, 230, "#141a30", "#0a0e1e")
    r = R(84)
    for x in (623, 683, 743, 783, 843, 900, 959, 1035, 1095, 1155):
        b += "".join(path(f"M{x + r.uniform(-6, 6):.0f} {476 + j * 24} q{r.uniform(6, 12):.0f} -4 {r.uniform(14, 26):.0f} 0 q{r.uniform(-4, 4):.0f} 10 {r.uniform(-14, -6):.0f} 12 Z", "#ffd27a", e=op(f"{max(.12, .85 - j * .08):.2f}")) for j in range(9))
    b += path("M0 640 C300 610 600 640 900 700 C1100 740 1300 760 1600 750 L1600 900 L0 900 Z", "#0e1210") + tufts(85, 700, 880, 26, "#1e2a1e")
    b += flyagin_young(420, 840, 1.45, 1, sit=True, arm=[(40, 50), (86, 60)], arm2=[(20, 60), (60, 70)], tilt=-6, coat="#28303e") + glow(470, 620, 220, "#ffd27a", .08)
    # something comes flying at him out of the dark: a pale, half-seen girl's shape
    b += g(woman(0, 0, 1, 1, dress="#b0a8b8", hair="#0a0810", style="long", arm=[(40, 10), (90, -20)], arm2=[(40, 20), (80, -10)], tilt=10), 160, 830, 1.15, e=op(.45))
    b += glow(160, 640, 180, "#c8c8e8", .25)
    return b


PICS = [("15a_grusha_sings_the_prince_yawns", p15a), ("15b_my_affairs_are_bad", p15b), ("15c_the_horse_yard", p15c), ("15d_tea_in_grushas_wing", p15d),
        ("15e_evgenia_semyonovna", p15e), ("15f_the_nurses_tea", p15f), ("15g_behind_the_cupboards", p15g),
        ("16a_through_the_crack", p16a), ("16b_twenty_thousand", p16b), ("16c_the_cloudberries", p16c), ("16d_makarys_fair", p16d),
        ("16e_the_wing_is_gone", p16e), ("16f_night_by_the_river", p16f)]

if __name__ == "__main__":
    os.makedirs("art", exist_ok=True)
    for n, f in PICS:
        artlib._ids[0] = 0
        open(f"art/{n}.svg", "w").write(svg(f()))
    print(len(PICS), "pictures")

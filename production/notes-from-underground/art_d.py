#!/usr/bin/env python3
"""Illustrations 46-60 of Notes from Underground (module d): the dinner at the Hotel de Paris, the night ride, the house, Liza."""
import math, re
from art_common import *
from artlib import _id


# ---------------------------------------------------------------- small helpers
def hpos(x, y, s, flip, pt, sit=False, tall=1.0):
    """world position of an arm point (dx, dy from the shoulder) of a man drawn with man(x, y, s, flip)"""
    hip = -100 if sit else -140 * tall
    sh = hip - 122 * tall
    return x + flip * s * pt[0], y + s * (sh + pt[1])


def headpos(x, y, s, flip, sit=False, tall=1.0):
    hip = -100 if sit else -140 * tall
    sh = hip - 122 * tall
    return x + flip * s * 6, y + s * (sh - 40)


def blush(x, y, s, flip, sit=False, tall=1.0, o=.55):
    hx, hy = headpos(x, y, s, flip, sit, tall)
    return ell(hx + flip * s * 10, hy + s * 9, s * 11, s * 8, "#d8504a", op(o))


def lean(inner, x, y, deg):
    return f'<g transform="rotate({deg} {x:.0f} {y:.0f})">{inner}</g>'


def clipped(inner, x, y, w, h, rx=0):
    i = _id()
    return f'<defs><clipPath id="{i}"><rect x="{x:.0f}" y="{y:.0f}" width="{w:.0f}" height="{h:.0f}" rx="{rx}"/></clipPath></defs><g clip-path="url(#{i})">{inner}</g>'


def silhouette(svgtext, col="#000"):
    return re.sub(r'(fill|stroke)="#[0-9a-fA-F]+"', rf'\1="{col}"', svgtext)


def dark(o=.4, col="#0a0814"):
    return rect(0, 0, W, H, col, 0, f'opacity="{o}"')


def wall_clock(x, y, s=1.0, hh=5, mm=0):
    """tall wall clock, (x, y) = centre of the dial"""
    b = rect(-60, -70, 120, 300, "#3a2216", 10) + path("M-66 -70 L0 -112 L66 -70 Z", "#3a2216") + circ(0, 0, 52, "#b58a42") + circ(0, 0, 44, "#efe6d2")
    b += "".join(line(38 * math.sin(math.radians(k * 30)), -38 * math.cos(math.radians(k * 30)), 32 * math.sin(math.radians(k * 30)), -32 * math.cos(math.radians(k * 30)), INK, 3) for k in range(12))
    ha, ma = math.radians((hh % 12 + mm / 60) * 30), math.radians(mm * 6)
    b += line(0, 0, 22 * math.sin(ha), -22 * math.cos(ha), INK, 6) + line(0, 0, 34 * math.sin(ma), -34 * math.cos(ma), INK, 3.5) + circ(0, 0, 5, INK)
    b += rect(-34, 70, 68, 140, "#22140e", 6) + line(0, 76, 10, 180, "#b58a42", 3) + circ(10, 186, 16, "#c79a4a")
    return g(b, x, y, s)


def door(x, y, w=200, h=420, col="#4a2e1c", open_=0, light="#ffd890"):
    """(x, y) = bottom-left of the door opening"""
    b = rect(x - 16, y - h - 16, w + 32, h + 16, "#2a1a10", 4)
    if open_:
        b += rect(x, y - h, w, h, light) + glow(x + w / 2, y - h / 2, h * .8, "#ffc873", .45)
        b += path(f"M{x} {y-h} L{x+open_} {y-h+30} L{x+open_} {y-20} L{x} {y} Z", col)
    else:
        b += rect(x, y - h, w, h, col) + rect(x + 22, y - h + 26, w - 44, h * .38, "#00000030", 4) + rect(x + 22, y - h * .52, w - 44, h * .4, "#00000030", 4) + circ(x + w - 26, y - h * .48, 8, GOLD)
    return b


def wine_glass(x, y, s=1.0, wine="#7a1e2a", fill=.5):
    b = ell(0, 0, 12, 3, "#dfe6ea", op(.8)) + line(0, 0, 0, -26, "#dfe6ea", 3)
    b += path("M-14 -56 L14 -56 C14 -34 8 -26 0 -26 C-8 -26 -14 -34 -14 -56 Z", "#e8f0f4", e=op(.45))
    if fill:
        b += path("M-12 -44 L12 -44 C12 -32 7 -28 0 -28 C-7 -28 -12 -32 -12 -44 Z", wine, e=op(.9))
    return g(b, x, y, s)


def flute(x, y, s=1.0):
    b = ell(0, 0, 11, 3, "#dfe6ea", op(.8)) + line(0, 0, 0, -22, "#dfe6ea", 3) + path("M-8 -72 L8 -72 L6 -24 L-6 -24 Z", "#e8f0f4", e=op(.5)) + path("M-7 -58 L7 -58 L6 -26 L-6 -26 Z", "#f0d878", e=op(.85))
    return g(b, x, y, s)


def bottle(x, y, s=1.0, col="#2a3a24", foil=GOLD):
    b = path("M-16 0 L-16 -70 C-16 -84 -6 -88 -6 -100 L-6 -126 L6 -126 L6 -100 C6 -88 16 -84 16 -70 L16 0 Z", col) + rect(-7, -134, 14, 18, foil, 2) + rect(-14, -60, 28, 30, "#e8dcc0", 2)
    b += line(-10, -70, -10, -8, "#ffffff", 3, op(.25))
    return g(b, x, y, s)


def candelabra(x, y, s=1.0, n=5):
    """(x, y) = foot on the table"""
    b = ell(0, 0, 30, 8, "#a8803a") + rect(-5, -110, 10, 110, "#b58a42") + ell(0, -60, 12, 9, "#c79a4a")
    xs = [(-70 + 140 * k / (n - 1)) for k in range(n)]
    for cx in xs:
        cy = -110 - (20 if abs(cx) < 1 else 0)
        b += path(f"M0 -100 Q{cx:.0f} -100 {cx:.0f} {cy+6:.0f}", "none", "#b58a42", 6) + ell(cx, cy + 6, 10, 4, "#b58a42") + rect(cx - 5, cy - 34, 10, 36, "#f4efe2")
        b += path(f"M{cx:.0f} {cy-56:.0f} C{cx+9:.0f} {cy-44:.0f} {cx+5:.0f} {cy-36:.0f} {cx:.0f} {cy-34:.0f} C{cx-5:.0f} {cy-36:.0f} {cx-8:.0f} {cy-44:.0f} {cx:.0f} {cy-56:.0f} Z", "#ffd04a")
    return glow(x, y - 150 * s, 330 * s, "#ffd27a", .6) + g(b, x, y, s)


def chandelier(x, y, s=1.0):
    b = line(0, -y / s - 10, 0, 0, "#6a5a30", 4) + ell(0, 20, 90, 22, GOLD) + ell(0, 14, 70, 14, "#a8803a")
    b += "".join(rect(-75 + i * 25, -18, 7, 34, "#fff6d0") + ell(-71.5 + i * 25, -24, 4, 7, "#ffd04a") for i in range(7))
    b += "".join(path(f"M{-80 + i * 20} 36 l0 24", "none", "#e8eef6", 3, op(.6)) for i in range(9))
    return glow(x, y, 460 * s, "#fff0c0", .5) + g(b, x, y, s)


def tall_mirror(x, y, w, h, refl=""):
    b = mirror(x, y, w, h) + path(f"M{x+20} {y+h-20} L{x+w*.4:.0f} {y+20} L{x+w*.55:.0f} {y+20} L{x+40} {y+h-20} Z", "#ffffff", e=op(.08))
    if refl:
        b += clipped(refl, x, y, w, h)
    return b + rect(x - 30, y - 40, w + 60, 26, GOLD, 8) + circ(x + w / 2, y - 40, 22, GOLD)


def pilaster(x, top=60, bot=640, col="#7a5a36"):
    return rect(x - 22, top, 44, bot - top, col) + rect(x - 30, top, 60, 18, GOLD, 3) + rect(x - 30, bot - 24, 60, 24, GOLD, 3) + line(x, top + 30, x, bot - 34, "#00000030", 6)


def hotel(seed=1, night_win=True, fy=640, wallc="#5e2c2e", stripe="#52262a"):
    b = wall(wallc, stripe, "#3a2418", fy)
    b += "".join(line(0, fy + 20 + k * 34, W, fy + 20 + k * 34, "#2a180e", 3, op(.5)) for k in range(8))
    b += rect(0, 40, W, 16, GOLD, 0, op(.6)) + rect(0, fy - 90, W, 10, GOLD, 0, op(.4))
    return b


def waiter(x, y, s=1.2, flip=1, tray=True, plates=2):
    arm = [(34, 44), (66, 16)] if tray else [(14, 66), (22, 116)]
    b = man(x, y, s, flip, coat="#16141c", trousers="#16141c", hair="#4a3a2a", style="short", moust="#4a3a2a", apron=True, arm=arm,
            arm2=[(-10, 60), (-4, 110)])
    b += g(rect(-6, -228, 18, 70, "#efe9dc", 2), x, y, s, flip)  # napkin over the arm
    if tray:
        tx, ty = hpos(x, y, s, flip, arm[1])
        b += ell(tx, ty - 8 * s, 70 * s, 12 * s, "#c8ccd4") + "".join(g(ell(0, 0, 36, 9, "#f4f2ea") + ell(0, -6, 22, 10, "#c8b8a0" if k else "#e8e0cc"), tx - 24 * s + k * 46 * s, ty - 16 * s, s) for k in range(plates))
    return b


def long_table(x0, x1, y, cloth="#e9e4d6", floor=840):
    """side view of a long table under a white cloth down to the floor; y = the top"""
    b = rect(x0, y - 8, x1 - x0, 22, "#f6f2e6", 6) + path(f"M{x0} {y+10} L{x1} {y+10} L{x1+10} {floor} L{x0-10} {floor} Z", cloth)
    b += "".join(path(f"M{x:.0f} {y+20} q8 {(floor-y)*.5:.0f} -4 {floor-y-20:.0f}", "none", "#c8c2b2", 4, op(.6)) for x in range(int(x0) + 50, int(x1) - 20, 90))
    return b + rect(x0 - 10, floor - 8, x1 - x0 + 20, 10, "#00000030")


def wardrobe(x, y, w=300, h=560, col="#3a2418"):
    """(x, y) = bottom-left"""
    b = rect(x, y - h, w, h, col, 4) + rect(x - 12, y - h - 24, w + 24, 30, "#2e1c12", 4) + line(x + w / 2, y - h + 20, x + w / 2, y - 20, "#1a100a", 4)
    b += rect(x + 20, y - h + 30, w / 2 - 34, h - 60, "#00000025", 4) + rect(x + w / 2 + 14, y - h + 30, w / 2 - 34, h - 60, "#00000025", 4)
    b += circ(x + w / 2 - 14, y - h / 2, 6, GOLD) + circ(x + w / 2 + 14, y - h / 2, 6, GOLD)
    return b


def screen_(x, y, w=360, h=380, col="#6a4a40", pat="#7a5a48"):
    """folding screen of three panels, (x, y) = bottom-left"""
    b = ""
    pw = w / 3
    for k in range(3):
        px = x + k * pw
        sk = 14 if k == 1 else 0
        b += path(f"M{px:.0f} {y-h-sk:.0f} L{px+pw:.0f} {y-h+sk:.0f} L{px+pw:.0f} {y+sk:.0f} L{px:.0f} {y-sk:.0f} Z", col if k != 1 else pat)
        b += path(f"M{px+18:.0f} {y-h+20:.0f} L{px+pw-18:.0f} {y-h+20+sk:.0f} L{px+pw-18:.0f} {y-30+sk:.0f} L{px+18:.0f} {y-30:.0f} Z", "none", "#00000030", 4)
        b += line(px, y - h - sk, px, y - sk, "#2a1a10", 6)
    return b


def boxes(x, y, seed=1):
    r = R(seed)
    b, cx = "", x
    for _ in range(4):
        w, h = r.uniform(70, 130), r.uniform(50, 110)
        b += rect(cx, y - h, w, h, r.choice(["#5a3e2a", "#4a3424", "#6a4a30"]), 3) + line(cx, y - h + 12, cx + w, y - h + 12, "#00000030", 3)
        cx += w - 10
    b += path(f"M{x+20} {y-110} C{x+60} {y-150} {x+140} {y-130} {x+200} {y-108} C{x+160} {y-96} {x+70} {y-94} {x+20} {y-110} Z", "#6a5a5a")
    b += path(f"M{x+150} {y-100} C{x+190} {y-140} {x+250} {y-120} {x+280} {y-90} L{x+160} {y-86} Z", "#7a6a58")
    return b


def candle_stub(x, y, s=1.0, low=True):
    h = 18 if low else 48
    b = ell(0, 0, 22, 6, "#8a6a30") + rect(-7, -h, 14, h, "#efe6d2") + path(f"M-7 {-h} q-4 10 0 {h-4}", "none", "#d8cfb8", 4)
    b += path(f"M0 {-h-30} C12 {-h-14} 7 {-h-4} 0 {-h-2} C-7 {-h-4} -10 {-h-14} 0 {-h-30} Z", "#ffcc44")
    return glow(x, y - (h + 14) * s, 260 * s, "#ffc060", .6) + g(b, x, y, s)


def face_front(x, y, r, hair, eyes=True, rot=0, shut=False):
    """a face seen from the front (for heads on pillows)"""
    b = path(f"M{-r*1.25:.0f} {r*.2:.0f} C{-r*1.5:.0f} {-r*1.4:.0f} {r*1.5:.0f} {-r*1.4:.0f} {r*1.25:.0f} {r*.2:.0f} C{r*1.6:.0f} {r*1.2:.0f} {r*1.2:.0f} {r*1.6:.0f} {r*.9:.0f} {r*1.7:.0f} L{-r*.9:.0f} {r*1.7:.0f} C{-r*1.2:.0f} {r*1.6:.0f} {-r*1.6:.0f} {r*1.2:.0f} {-r*1.25:.0f} {r*.2:.0f} Z", hair)
    b += ell(0, r * .1, r * .82, r, SKIN) + path(f"M{-r*.86:.0f} {-r*.25:.0f} C{-r*.6:.0f} {-r*1.1:.0f} {r*.6:.0f} {-r*1.1:.0f} {r*.86:.0f} {-r*.25:.0f} C{r*.4:.0f} {-r*.6:.0f} {-r*.4:.0f} {-r*.6:.0f} {-r*.86:.0f} {-r*.25:.0f} Z", hair)
    for ex in (-r * .32, r * .32):
        if eyes and not shut:
            b += ell(ex, r * .05, r * .2, r * .12, "#f4f0e8") + circ(ex, r * .06, r * .09, INK)
        else:
            b += path(f"M{ex-r*.18:.0f} {r*.08:.0f} q{r*.18:.0f} {r*.1:.0f} {r*.36:.0f} 0", "none", INK, 2)
    b += path(f"M0 {r*.2:.0f} L{r*.08:.0f} {r*.5:.0f} L{-r*.06:.0f} {r*.52:.0f}", "none", SKIN2, 2.5) + line(-r * .18, r * .72, r * .18, r * .72, "#a8645a", 3)
    return f'<g transform="translate({x:.0f} {y:.0f}) rotate({rot})">{b}</g>'


def lantern(x, y, s=1.0, on=True):
    """hanging or standing lantern, (x, y) = bottom"""
    b = rect(-22, -60, 44, 60, "#ffd890" if on else "#8a8470", 4) + rect(-28, -68, 56, 10, "#1c1c24", 3) + rect(-28, -4, 56, 8, "#1c1c24", 3) + path("M-14 -68 Q0 -96 14 -68", "none", "#1c1c24", 4)
    b += line(-22, -60, -22, 0, "#1c1c24", 4) + line(22, -60, 22, 0, "#1c1c24", 4)
    return (glow(x, y - 30 * s, 260 * s, "#ffc873", .6) if on else "") + g(b, x, y, s)


def coffin(x, y, s=1.0, rot=0, col="#c8a46a"):
    b = path("M-150 -26 L-60 -40 L150 -30 L150 30 L-60 40 L-150 26 Z", col) + path("M-150 -26 L-60 -40 L150 -30 L150 -18 L-60 -28 L-150 -14 Z", "#e0c08a")
    b += line(-140, 4, 140, 4, "#9a7a48", 3, op(.6)) + line(-60, -40, -60, 40, "#9a7a48", 3, op(.5))
    return f'<g transform="translate({x:.0f} {y:.0f}) rotate({rot}) scale({s})">{b}</g>'


def cot(x, y, s=1.0, blanket="#6a7080", empty=True):
    """iron hospital cot, side view, (x, y) = floor under the middle"""
    b = line(-170, -70, 170, -70, "#3a3e48", 6) + line(-170, -150, -170, 0, "#3a3e48", 7) + line(170, -120, 170, 0, "#3a3e48", 7) + line(-170, -150, -150, -150, "#3a3e48", 6)
    b += rect(-166, -96, 332, 26, "#d4d0c4", 6) + ell(-128, -100, 36, 12, "#e4e0d4")
    if empty:
        b += rect(-100, -100, 270, 12, blanket, 4)
    return g(b, x, y, s)


def snowlines(seed, n=80, o=.5, dx=-80, col="#e8eef6"):
    """streaks of driving snow, for speed"""
    r = R(seed)
    out = ""
    for _ in range(n):
        a, c = r.uniform(0, W + 100), r.uniform(0, H)
        out += line(a, c, a + dx, c + r.uniform(6, 20), col, 2.5, op(f"{r.uniform(.15, o):.2f}"))
    return out


def mist(seed, y0, y1, n=6, col="#c8ccd0", o=.18):
    r = R(seed)
    return "".join(ell(r.uniform(0, W), r.uniform(y0, y1), r.uniform(300, 600), r.uniform(40, 90), col, op(f"{r.uniform(o * .5, o):.2f}")) for _ in range(n))


def lying(x, y, s=1.0, flip=1, blanket="#5a4a5a", hair="#6a4630", face="front", body_len=300, eyes=True, rot=0, shut=False):
    """a person lying in bed under a blanket, head at (x, y) (on the pillow), body to the right (flip=1)"""
    b = path(f"M30 -10 C80 -50 {body_len*.5:.0f} -56 {body_len:.0f} -40 L{body_len+20:.0f} 40 L20 40 Z", blanket)
    b += path(f"M30 -6 C90 -40 {body_len*.4:.0f} -44 {body_len*.7:.0f} -36", "none", "#00000025", 6)
    out = g(b, x, y, s, flip)
    out += face_front(x, y - 6 * s, 26 * s, hair, eyes=eyes, rot=rot, shut=shut)
    return out


# ---------------------------------------------------------------- 46-60
def p46_wall_clock_hurry():
    b = wall("#5a5242", "#4e4638", "#30221a", 660) + dark(.25)
    b += window(140, 110, 300, 360, ("#141a2c", "#2a3248"), rain=True, seed=46, curtain="#4a3a3a", garden=False) + snowfall(46, 60, .9, 150, 430, 120, 460)
    b += rect(140, 400, 300, 70, "#9aa0aa", 0, op(.5))
    b += candle(620, 610, .9) + table_(600, 610, 300) + notebook(560, 606, 1.0, True) + rect(640, 596, 70, 10, "#e8dcc0")
    b += "".join(g(rect(-40, -6, 80, 10, "#e8e0cc", 2), 300 + k * 130, 790 + (k % 2) * 30, 1) for k in range(4))
    b += bed(1340, 780, .95, "#4a3a44", "#d8d0bc") + path("M1180 650 C1240 600 1320 660 1420 620 L1450 700 L1200 720 Z", "#5a4a50")
    b += chair(330, 780, 1.0, "#4a2e1c") + path("M300 600 C320 640 360 640 380 600 L390 690 L300 690 Z", "#6a5a4a")
    b += wall_clock(900, 230, 1.15, 5, 0) + glow(900, 230, 160, "#ffd890", .2)
    b += door(1010, 670, 190, 440, "#3a2418", open_=60, light="#3a3a46")
    um = UM(0, 0, 1.45, 1, coat="#4a3c36", arm=[(60, 30), (110, 20)], arm2=[(-60, 40), (-110, 0)])
    b += lean(g(um, 860, 840), 860, 840, 8)
    hx, hy = 860 + 1.45 * 110, 840 + 1.45 * (-262 + 20)
    b += lean(g(ell(0, 0, 36, 10, HAT) + rect(-24, -32, 48, 32, HAT, 8), hx + 30, hy + 4, 1), 860, 840, 8)
    return b


def p47_empty_private_room():
    b = hotel(47)
    b += tall_mirror(120, 140, 230, 430) + pilaster(420) + window(520, 140, 240, 340, ("#141a2c", "#262c44"), rain=False, curtain="#4a1e24", garden=False) + snowfall(47, 30, .8, 530, 750, 150, 470)
    b += pilaster(900) + tall_mirror(1000, 140, 230, 430) + pilaster(1340) + wall_clock(1460, 250, 1.0, 5, 55)
    b += chandelier(800, 60, .9)
    b += long_table(240, 1360, 640)
    for k in range(9):
        x = 300 + k * 125
        if k < 6:
            b += ell(x, 640, 40, 8, "#f4f2ea") + wine_glass(x + 36, 640, .8, fill=0)
    b += candelabra(560, 640, .9) + candelabra(1100, 640, .9) + rect(940, 622, 260, 14, "#e8e2d2")
    b += waiter(240, 860, 1.25, 1, True, 3)
    b += UM(820, 870, 1.5, 1, arm=[(40, 40), (40, -6)], arm2=[(-8, 62), (4, 112)]) + blush(820, 870, 1.5, 1)
    wx, wy = hpos(820, 870, 1.5, 1, (40, -6))
    b += circ(wx + 6, wy - 8, 11, GOLD) + circ(wx + 6, wy - 8, 7, "#efe6d2") + path(f"M{wx+6:.0f} {wy-19:.0f} Q{wx-20:.0f} {wy+30:.0f} {820-10:.0f} {870-1.5*200:.0f}", "none", GOLD, 2)
    return b


def p48_zverkov_enters():
    b = hotel(48)
    b += door(120, 680, 260, 500, "#4a2a1c", open_=70, light="#e8c888") + pilaster(470)
    b += tall_mirror(560, 130, 220, 420) + chandelier(860, 60, .8)
    b += window(1160, 130, 280, 380, ("#141a2c", "#262c44"), rain=False, curtain="#4a1e24", garden=False) + snowfall(48, 30, .8, 1170, 1430, 140, 500)
    b += long_table(560, 1000, 660) + candelabra(780, 660, .7) + "".join(wine_glass(620 + k * 70, 660, .7, fill=0) for k in range(5))
    b += FER(150, 700, .95, 1, arm=[(30, 40), (40, 10)]) + TRU(330, 720, 1.05, 1, arm=[(20, 60), (40, 100)])
    b += SIM(480, 760, 1.12, 1, arm=[(20, 60), (30, 110)])
    zv = ZV(0, 0, 1.45, 1, arm=[(46, 70), (110, 90)])
    b += lean(g(zv, 720, 850), 720, 850, 14)
    b += UM(1240, 860, 1.45, -1, arm=[(-6, 64), (-2, 114)], arm2=[(-8, 62), (4, 112)]) + blush(1240, 860, 1.45, -1, o=.35)
    return b


def seated_row(specs):
    out = ""
    for f, x, y, s, flip, k in specs:
        out += f(x, y, s, flip, sit=True, **k)
    return out


def p49_dinner_table():
    b = hotel(49, fy=600) + tall_mirror(100, 120, 200, 380) + tall_mirror(1300, 120, 200, 380) + pilaster(380, 60, 600) + pilaster(1220, 60, 600)
    b += chandelier(800, 50, .9) + glow(800, 400, 600, "#ffc873", .25)
    b += window(640, 120, 320, 300, ("#141a2c", "#262c44"), rain=False, curtain="#4a1e24", garden=False) + snowfall(49, 30, .8, 650, 950, 130, 410)
    ty = 660
    b += seated_row([
        (ZV, 260, 830, 1.2, 1, dict(arm=[(40, 20), (70, -30)])),
        (TRU, 560, 830, 1.15, -1, dict(arm=[(30, 60), (60, 90)])),
        (SIM, 800, 830, 1.12, -1, dict(arm=[(30, 60), (60, 92)])),
        (FER, 1020, 830, 1.05, -1, dict(arm=[(40, 30), (60, 0)], tilt=-10)),
        (UM, 1360, 830, 1.15, -1, dict(arm=[(30, 60), (60, 90)])),
    ])
    b += blush(1360, 830, 1.15, -1, sit=True)
    gx, gy = hpos(260, 830, 1.2, 1, (70, -30), sit=True)
    b += flute(gx + 2, gy + 30, 1.1)
    b += long_table(160, 1460, ty)
    b += bottle(430, ty, .9) + bottle(470, ty, .8, "#3a2418") + bottle(930, ty, .9) + bottle(700, ty, .85, "#5a2028")
    for x in (360, 640, 880, 1100):
        b += ell(x, ty, 42, 9, "#f4f2ea") + ell(x - 4, ty - 4, 22, 8, "#c88a5a") + wine_glass(x + 50, ty, .8)
    b += ell(1290, ty, 42, 9, "#f4f2ea") + ell(1290, ty - 4, 24, 9, "#a87a48") + wine_glass(1240, ty, .8, fill=.5)
    b += candelabra(520, ty, .75) + candelabra(1180, ty, .75)
    b += waiter(1540, 880, 1.05, -1, True, 2)
    return b


def p50_zverkov_toast():
    b = hotel(50, fy=620) + dark(.3) + tall_mirror(620, 110, 260, 400) + pilaster(500, 60, 620) + pilaster(1000, 60, 620)
    b += glow(800, 520, 700, "#ffc060", .3)
    b += SIM(760, 760, 1.0, -1, sit=True, arm=[(30, 60), (60, 80)]) + FER(940, 760, .95, -1, sit=True, arm=[(30, 40), (50, 10)], tilt=-8)
    b += path("M906 460 q10 6 18 0", "none", INK, 2)
    zx, zy = 330, 900
    zv = ZV(0, 0, 1.6, 1, arm=[(50, 20), (100, -40)], arm2=[(10, 60), (40, 90)], tilt=12)
    b += lean(g(zv, zx, zy), zx, zy, 10)
    gx, gy = hpos(zx, zy, 1.6, 1, (100, -40), tall=1.06)
    b += lean(flute(gx + 2, gy + 34, 1.5), zx, zy, 10)
    ux, uy = 1330, 900
    b += UM(ux, uy, 1.6, -1, sit=True, arm=[(40, 50), (70, 20)]) + blush(ux, uy, 1.6, -1, sit=True, o=.65)
    b += long_table(-20, 1640, 700, floor=900)
    b += candelabra(800, 700, 1.0) + bottle(600, 700, 1.0) + bottle(1000, 700, .95, "#5a2028") + plate(680, 700, "#b8602c", .9) + plate(940, 700, "#c8884a", .9)
    b += wine_glass(1030, 700, .9)
    gx, gy = hpos(ux, uy, 1.6, -1, (70, 20), sit=True)
    b += wine_glass(gx, gy + 34, 1.2) + path(f"M{gx-26:.0f} {gy-10:.0f} l-8 -6 M{gx+26:.0f} {gy-10:.0f} l8 -6", "none", "#e8e0cc", 2, op(.7))
    return b


def p51_pacing_the_wall():
    b = hotel(51, fy=620, wallc="#4e2a2a", stripe="#44242a") + dark(.2)
    b += stove(160, 650, .9) + tall_mirror(560, 120, 200, 380) + pilaster(420, 60, 620) + pilaster(900, 60, 620)
    b += window(1000, 130, 260, 300, ("#141a2c", "#262c44"), rain=False, curtain="#4a1e24", garden=False) + snowfall(51, 25, .8, 1010, 1250, 140, 420)
    b += chandelier(1160, 40, .7)
    ux = 640
    b += UM(ux, 650, .85, -1, arm=[(-30, 60), (-40, 90)], arm2=[(-30, 60), (-36, 92)])
    b += "".join(ell(ux - 200 + k * 70, 652, 14, 4, "#00000040") for k in range(6))
    b += path("M260 610 L1020 610", "none", "#00000020", 6)
    ty = 720
    b += seated_row([
        (ZV, 1080, 880, 1.15, -1, dict(arm=[(40, 20), (70, -40)])),
        (TRU, 1300, 880, 1.15, -1, dict(arm=[(40, 10), (60, -40)], tilt=-14)),
        (SIM, 1480, 880, 1.1, -1, dict(arm=[(30, 60), (60, 90)])),
        (FER, 900, 880, 1.0, 1, dict(arm=[(40, 20), (60, -20)], tilt=-14)),
    ])
    b += long_table(820, 1640, ty, floor=900)
    for x in (920, 1150, 1380):
        b += bottle(x, ty, .9, "#2a3a24") + wine_glass(x + 50, ty, .8)
    b += candelabra(1260, ty, .7, 3) + bottle(1540, ty, .8, "#5a2028")
    for k in range(6):
        b += path(f"M{900+k*130} 420 C{960+k*130} 360 {880+k*130} 300 {960+k*130} 240 S{1000+k*130} 160 {940+k*130} 100", "none", "#c8c0b8", 46, op(.045))
    b += path("M1020 470 q14 -20 4 -40 M1260 440 q12 -20 0 -40", "none", "#e8e0cc", 3, op(.5))
    return b


def sleigh(x, y, s=1.0):
    b = path("M-160 -30 L170 -30 C220 -30 230 -80 214 -110 L196 -110 C206 -84 196 -50 168 -50 L-150 -50 Z", "#1c1814")
    b += rect(-150, -150, 250, 100, "#2a1e18", 14) + rect(-170, -210, 40, 160, "#2a1e18", 10) + rect(70, -130, 120, 80, "#2a1e18", 10)
    b += line(-120, -50, -120, -30, "#1c1814", 8) + line(120, -50, 120, -30, "#1c1814", 8)
    return g(b, x, y, s)


def p52_night_cab():
    b = street(52, ("#0c1020", "#2a3048"), snow=0, lamps=(), col="#1c2234", ground="#d4d8de", gy=700)
    for k, x in enumerate((140, 520, 980, 1400)):
        b += glow(x, 330, 230, "#ffd890", .5) + rect(x - 160, 324, 320, 10, "#ffe0a0", 0, 'opacity=".35"') + rect(x - 4, 340, 8, 360, "#1c1c24", 0, op(.6))
    b += rect(0, 700, W, 200, "#8a909c") + "".join(path(f"M{-100+k*260} {780+(k%3)*30} l200 -6", "none", "#9aa0ac", 4, op(.6)) for k in range(8))
    b += horse(1180, 800, 1.0, 1, "#4a3a30") + path("M1040 650 L800 660 M1050 680 L800 700", "none", "#2a1e18", 6)
    b += path("M1100 646 C1020 620 940 610 840 600", "none", "#5a3a24", 3)
    b += sleigh(640, 820, 1.1)
    # driver on the box, the narrator behind leaning forward
    b += man(820, 690, 1.05, 1, coat="#3a3430", trousers="#2a2420", hair="#3a2a20", style="short", beard=("#4a3a2a", 60), wide=1.35, sit=True, arm=[(40, 50), (110, 60)])
    b += g(ell(6, -322, 36, 10, "#1c1814") + rect(-22, -360, 56, 40, "#1c1814", 10), 820, 690, 1.05)
    um = UM(0, 0, 1.1, 1, sit=True, arm=[(50, 40), (90, 30)], arm2=[(40, 60), (80, 70)])
    b += lean(g(um, 560, 700), 560, 700, 14) + lean(hat_on(560, 700, 1.1, 1, -270), 560, 700, 14)
    b += snowfall(52, 160, .9) + snowlines(52, 120, .45, -110)
    return b


def p53_brothel_hall_mirror():
    b = wall("#4a2228", "#401e24", "#2a1612", 680) + dark(.35)
    b += rect(1180, 120, 300, 560, "#7a1e24") + "".join(path(f"M{1190+k*48} 120 q10 280 -4 560", "none", "#5a141a", 10) for k in range(6)) + rect(1160, 100, 340, 26, GOLD, 6)
    b += sofa(1330, 800, 340, "#5a2830")
    b += lamp(240, 640, .8, "#a8402c") + table_(240, 640, 180)
    # door with a woman's shadow
    b += rect(60, 180, 200, 460, "#2a1a10") + rect(76, 196, 168, 444, "#c88a5a") + glow(160, 400, 260, "#ffb060", .35)
    b += g(woman(0, 0, 1, 1, "#1a0c10", "#1a0c10", "bun", arm=[(10, 60), (6, 110)]), 150, 640, 1.2, 1, op(.75))
    # the mirror and his reflection
    mx, my, mw, mh = 620, 130, 320, 470
    refl = g(UM(0, 0, 1, -1, coat="#3a3036"), 0, 0) + hat_on(0, 0, 1, -1, -336)
    refl = f'<g transform="translate({mx+mw/2+30:.0f} {my+mh+260:.0f}) scale(1.55 1.75) skewX(-6)" opacity=".72">{refl}</g>'
    refl += rect(mx, my, mw, mh, "#c8d8e0", 0, op(.16))
    b += tall_mirror(mx, my, mw, mh, refl)
    b += rect(mx - 40, my + mh + 30, mw + 80, 20, "#3a2216", 4) + rect(mx - 20, my + mh + 50, 20, 160, "#2a180e") + rect(mx + mw, my + mh + 50, 20, 160, "#2a180e")
    ux, uy = 980, 900
    b += UM(ux, uy, 1.55, -1, arm=[(10, 64), (-10, 110)], arm2=[(-8, 62), (4, 112)]) + hat_on(ux, uy, 1.55, -1, -336)
    b += ell(ux - 6 * 1.55, uy - 1.55 * 370, 22 * 1.55, 5, "#f4f6fa", e=op(.85)) + snowfall(53, 12, .95, ux - 50, ux + 30, uy - 1.55 * 372, uy - 1.55 * 350)
    b += snowfall(530, 8, .8, ux - 70, ux + 40, uy - 1.55 * 250, uy - 1.55 * 220)
    return b


def dark_room(fy=660):
    b = wall("#3e342c", "#362c26", "#221812", fy) + rect(0, 0, W, 60, "#1a1410")
    return b


def p54_dark_room_eyes():
    b = dark_room()
    b += wardrobe(80, 700, 320, 600) + boxes(420, 700, 54) + wall_clock(1480, 200, .8, 2, 0)
    b += screen_(1120, 700, 330, 380, "#4a3430", "#56403a")
    b += bed(820, 800, 1.6, "#4a3a44", "#cfc6b0")
    b += lying(640, 560, 1.4, 1, "#4a3a44", "#241a18", eyes=True, rot=-12, body_len=330)
    b += lying(790, 556, 1.35, 1, "#56485a", "#6a4630", eyes=True, rot=10, body_len=290)
    b += path("M800 590 C820 576 860 576 880 590", "none", "#8a98ac", 14)
    b += candle_stub(1040, 660, 1.0) + rect(990, 660, 110, 60, "#3a2418", 3)
    b += dark(.45) + glow(1030, 600, 520, "#ffb860", .22)
    b += glow(790, 556, 90, "#fff0d0", .18)
    return b


def p55_liza_in_the_dark():
    b = dark_room(640) + dark(.3)
    b += screen_(80, 660, 420, 420, "#4a3430", "#56403a") + wardrobe(1240, 660, 300, 560)
    b += rect(560, 600, 520, 130, "#3a2a24", 10) + rect(540, 560, 560, 60, "#cfc6b0", 18) + path("M600 570 C760 530 960 540 1080 570 L1080 610 L600 610 Z", "#4a3a44")
    b += rect(540, 500, 26, 260, "#3a2418") + rect(1080, 520, 26, 240, "#3a2418")
    b += rect(1110, 690, 130, 80, "#4a3424", 3) + candle_stub(1170, 690, 1.0)
    b += glow(900, 420, 520, "#ffc060", .25)
    b += UM(700, 800, 1.45, 1, sit=True, arm=[(40, 50), (76, 30)], arm2=[(20, 70), (60, 100)])
    b += LIZ(960, 800, 1.35, -1, sit=True, tilt=16, arm=[(30, 80), (70, 110)], arm2=[(20, 80), (60, 112)])
    sx, sy = 950, 800 - 1.35 * 200
    b += path(f"M{sx-60:.0f} {sy-10:.0f} C{sx-30:.0f} {sy-36:.0f} {sx+30:.0f} {sy-36:.0f} {sx+60:.0f} {sy-10:.0f} L{sx+70:.0f} {sy+110:.0f} L{sx+10:.0f} {sy+90:.0f} L{sx-30:.0f} {sy+120:.0f} Z", "#6a5458", e=op(.95))
    b += glow(840, 330, 220, "#ffd890", .2)
    return b


def p56_coffin_cellar():
    b = vgrad(0, 0, W, H, "#5a606c", "#8a8c90") + bldgs(56, 560, "#4a4a52", night=False, n=9, hmin=360, hmax=480)
    b += rect(0, 560, W, 340, "#4a4a4e") + rect(0, 560, W, 12, "#2a2a30")
    b += rect(420, 600, 640, 300, "#2a2622") + rect(440, 620, 600, 280, "#16140f")
    for k in range(6):
        b += rect(450 + k * 40, 640 + k * 40, 300, 18, "#3a342c")
    b += rect(440, 800, 600, 100, "#3a4a54", 0, op(.8)) + "".join(line(460 + k * 70, 820 + (k % 2) * 30, 520 + k * 70, 820 + (k % 2) * 30, "#8aa0b0", 3, op(.6)) for k in range(8))
    b += coffin(720, 700, 1.1, -22) + "".join(line(640 + k * 30, 700 + k * 6, 630 + k * 30, 760 + k * 10, "#8aa0b0", 3, op(.7)) for k in range(6))
    b += man(380, 640, 1.2, 1, coat="#4a4238", trousers="#3a322a", hair="#3a2a20", beard=("#3a2a20", 46), wide=1.25, arm=[(60, 50), (120, 70)], arm2=[(50, 60), (110, 80)])
    b += g(man(0, 0, 1, -1, coat="#5a4a3a", trousers="#3a322a", hair="#6a4a2c", beard=("#5a4a3a", 40), wide=1.2, arm=[(60, 40), (110, 70)], arm2=[(50, 50), (100, 90)]), 1080, 640, 1.15)
    b += path("M512 560 L600 640 M948 560 L860 690", "none", "#a8987a", 4)
    b += lantern(1180, 640, 1.0) + lantern(200, 600, .8, on=False)
    b += snowfall(56, 160, .7) + rain(56, 60, .3) + mist(56, 300, 600, 5, "#dcdcdc", .14)
    return b


def p57_preaching_lamp():
    b = dark_room(640) + dark(.35)
    b += wardrobe(1260, 660, 280, 560) + screen_(60, 660, 300, 400, "#4a3430", "#56403a")
    # wavering shadow of the raised hand on the wall
    sh_ = g(UM(0, 0, 1, 1, sit=True, arm=[(30, -30), (40, -100)]), 0, 0)
    b += f'<g transform="translate(700 640) scale(1.9 1.8) skewX(-10)" opacity=".35">{silhouette(sh_)}</g>'
    b += rect(420, 600, 600, 130, "#3a2a24", 10) + rect(400, 560, 640, 60, "#cfc6b0", 18) + path("M440 570 C620 530 860 540 1020 570 L1020 610 L440 610 Z", "#4a3a44")
    b += rect(400, 500, 26, 260, "#3a2418") + rect(1020, 520, 26, 240, "#3a2418")
    b += lamp(320, 700, .7, "#8a4a2c") + rect(220, 700, 200, 160, "#3a2418", 3)
    b += UM(560, 800, 1.5, 1, sit=True, arm=[(30, -20), (50, -96)], arm2=[(30, 70), (70, 96)])
    b += LIZ(900, 800, 1.35, 1, sit=True, tilt=10, arm=[(20, 70), (60, 100)], arm2=[(10, 70), (50, 100)])
    b += glow(600, 330, 200, "#ffd890", .25)
    return b


def p58_hospital_ward():
    b = wall("#3a4658", "#34404e", "#1e2430", 520) + dark(.25, "#08101e")
    for k in range(4):
        b += rect(260 + k * 300, 120, 120, 220, "#1a2436") + rect(270 + k * 300, 130, 100, 200, "#2a3850") + line(320 + k * 300, 130, 320 + k * 300, 330, "#1a2436", 6)
    for k, (x, s) in enumerate(((1180, .45), (1000, .5), (800, .55), (560, .6))):
        b += cot(x, 560 + k * 18, s, "#4a5468")
    for k, (x, s) in enumerate(((1440, .45), (1520, .5))):
        b += cot(x, 560 + k * 30, s, "#4a5468")
    b += lamp(1340, 470, .4, "#a8a070") + rect(1290, 470, 100, 80, "#2a2a30")
    b += woman(1420, 560, .55, -1, dress="#3a3a48", hair="#5a5450", style="scarf", sit=True, seat="#3a2a20", tilt=28, arm=[(14, 60), (30, 96)])
    b += cot(560, 860, 1.6, empty=False)
    b += g(path("M30 -10 C80 -50 150 -56 300 -40 L320 40 L20 40 Z", "#7a8090"), 400, 690, 1.45)
    b += path("M330 690 C300 700 280 720 270 760 L300 760 C310 730 330 712 360 704 Z", "#6a4630")
    b += f'<g transform="translate(372 684) rotate(-90) scale(1.45)">{head(0, 0, "#6a4630", "long")}</g>' 
    b += dark(.15, "#0a1430") + glow(380, 660, 220, "#c8d8f0", .15)
    return b


def p59_grave_in_mud():
    b = vgrad(0, 0, W, H, "#5a6068", "#8a8e90") + mist(59, 200, 520, 8, "#dcdcdc", .3)
    for k, x in enumerate((140, 320, 1240, 1420, 1540)):
        sc = .7 + .1 * (k % 2)
        b += g(rect(-6, -140, 12, 140, "#3a3a40") + rect(-40, -110, 80, 12, "#3a3a40") + rect(-26, -78, 52, 8, "#3a3a40"), x, 560 + k * 6, sc)
    b += "".join(GENT(x, 540, .6, 1 if x < 800 else -1, n=k) + top_hat(x, 540, .6, 1 if x < 800 else -1) for k, x in enumerate((420, 500, 1080, 1160)))
    b += LADY(580, 540, .58, 1, n=4, dress="#1e1c22")
    b += rect(0, 540, W, 360, "#4a4038") + mist(590, 500, 600, 4, "#c8ccd0", .25)
    b += path("M0 560 C300 540 600 600 900 570 S1400 560 1600 580 L1600 900 L0 900 Z", "#3e342c")
    # the grave
    gx0, gx1, gy0 = 420, 1180, 640
    b += path(f"M{gx0} {gy0} L{gx1} {gy0} L{gx1-30} 860 L{gx0+30} 860 Z", "#1e1812") + rect(gx0 + 40, 780, gx1 - gx0 - 80, 80, "#3a4a50", 0, op(.85))
    b += "".join(line(gx0 + 60 + k * 90, 800 + (k % 2) * 20, gx0 + 120 + k * 90, 800 + (k % 2) * 20, "#8aa0a8", 3, op(.6)) for k in range(7))
    b += coffin(800, 740, 1.4, 2, "#b8945a")
    b += line(640, 740, 640, 620, "#8a7a5a", 4) + line(960, 744, 960, 620, "#8a7a5a", 4)
    b += man(520, 900, 1.25, 1, coat="#3a3a34", trousers="#2a2a24", hair="#3a2a20", beard=("#3a2a20", 44), wide=1.3, arm=[(40, 20), (80, -40)], arm2=[(40, 40), (80, 0)])
    b += line(620, 450, 590, 900, "#5a4a30", 8) + path("M572 860 L610 860 L606 920 L576 920 Z", "#7a7a80")
    b += man(1080, 900, 1.25, -1, coat="#4a4034", trousers="#2a2a24", hair="#5a4a3a", beard=("#4a3a2a", 40), wide=1.3, arm=[(40, 40), (80, 30)], arm2=[(30, 60), (70, 50)])
    b += line(980, 520, 1010, 820, "#5a4a30", 8) + path("M990 800 L1030 800 L1028 860 L994 860 Z", "#7a7a80")
    b += path(f"M{gx0-20} 900 L{gx0+30} 800 L{gx1-30} 800 L{gx1+20} 900 Z", "#3e342c") + path(f"M{gx0-40} 820 C{gx0+200} 790 {gx1-200} 800 {gx1+40} 820 L{gx1+40} 900 L{gx0-40} 900 Z", "#4a3e32")
    b += "".join(ell(x, 650, 60, 18, "#5a4a3a") for x in (360, 1240)) + lantern(1260, 640, 1.0)
    b += snowfall(59, 150, .75) + rain(59, 50, .3) + mist(591, 700, 880, 4, "#c8ccd0", .12)
    return b


def p60_liza_sobbing():
    b = dark_room(640) + dark(.3)
    b += wardrobe(80, 680, 300, 600) + screen_(1180, 680, 360, 420, "#4a3430", "#56403a")
    b += rect(460, 620, 760, 120, "#3a2a24", 10) + rect(440, 580, 800, 60, "#cfc6b0", 18) + rect(440, 520, 26, 260, "#3a2418") + rect(1220, 540, 26, 240, "#3a2418")
    b += ell(560, 580, 90, 28, "#e8e2d4")
    # Liza face down: shoulders, back, hair spread on the pillow
    b += path("M600 590 C640 540 760 534 880 550 C980 560 1080 556 1180 572 L1190 616 L590 616 Z", "#8a98ac")
    b += path("M840 560 C900 540 1080 540 1190 570 L1190 616 L830 616 Z", "#4a3a44")
    b += path("M520 570 C520 530 600 520 640 548 C620 570 580 580 520 570 Z", "#6a4630") + path("M500 590 C510 560 600 548 650 576 L640 600 Z", "#6a4630")
    b += path("M620 566 C600 540 560 540 540 556", "none", "#8a98ac", 18) + circ(540, 560, 10, SKIN)
    b += path("M660 540 q6 -12 12 0 M700 536 q6 -12 12 0", "none", "#e8e0cc", 2, op(.6))
    b += candle_stub(1290, 700, 1.0) + rect(1240, 700, 110, 80, "#4a3424", 3)
    ux, uy = 820, 860
    b += UM(ux, uy, 1.4, 1, sit=True, tilt=10, arm=[(20, 70), (50, 100)], arm2=[(-60, 50), (-140, 46)])
    b += glow(1100, 520, 420, "#ffc060", .15)
    return b


PIC = {
    "46_wall_clock_hurry": p46_wall_clock_hurry,
    "47_empty_private_room": p47_empty_private_room,
    "48_zverkov_enters": p48_zverkov_enters,
    "49_dinner_table": p49_dinner_table,
    "50_zverkov_toast": p50_zverkov_toast,
    "51_pacing_the_wall": p51_pacing_the_wall,
    "52_night_cab": p52_night_cab,
    "53_brothel_hall_mirror": p53_brothel_hall_mirror,
    "54_dark_room_eyes": p54_dark_room_eyes,
    "55_liza_in_the_dark": p55_liza_in_the_dark,
    "56_coffin_cellar": p56_coffin_cellar,
    "57_preaching_lamp": p57_preaching_lamp,
    "58_hospital_ward": p58_hospital_ward,
    "59_grave_in_mud": p59_grave_in_mud,
    "60_liza_sobbing": p60_liza_sobbing,
}

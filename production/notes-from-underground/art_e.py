#!/usr/bin/env python3
"""Illustrations 61-73 of Notes from Underground (Part Two: Liza, Apollon, the end)."""
from art_common import *
from artlib import _id

GOWN = "#5e4c40"      # the narrator's shabby dressing gown
OILC = "#2c2a26"      # oilcloth sofa
SNOWSKY = ("#4c5664", "#7e8894")


# ---------------------------------------------------------------- small helpers of this module
def rot(inner, a, cx, cy):
    return f'<g transform="rotate({a} {cx:.0f} {cy:.0f})">{inner}</g>'


def dim(o=.35, col="#0a0814"):
    return rect(0, 0, W, H, col, 0, op(o))


def gown(x, y, s=1.0, flip=1, col=GOWN, tall=1.0):
    """the long skirt of a dressing gown over a standing man (feet at x, y)"""
    hip = -140 * tall
    b = path(f"M-34 {hip-20:.0f} L36 {hip-20:.0f} C44 {hip+40:.0f} 52 -80 56 -46 L-50 -46 C-46 -90 -40 {hip+40:.0f} -34 {hip-20:.0f} Z", col)
    b += line(-34, hip - 6, 36, hip - 6, "#3a2a22", 8) + path(f"M10 {hip-4:.0f} L4 {hip+40:.0f} M14 {hip-4:.0f} L22 {hip+36:.0f}", "none", "#3a2a22", 5)
    b += line(20, hip - 16, 26, -50, "#00000030", 4)
    return g(b, x, y, s, flip)


def UMG(x, y, s=1.0, flip=1, **k):
    """the narrator in his dressing gown"""
    k.setdefault("coat", GOWN)
    out = UM(x, y, s, flip, **k)
    if not k.get("sit"):
        out += gown(x, y, s, flip)
    return out


def face(x, y, s, flip, inner):
    return g(inner, x, y, s, flip)


def man_head(sit=False, tall=1.0):
    hip = -100 if sit else -140 * tall
    return 6, hip - 122 * tall - 40


def wom_head(sit=False):
    return 5, (-108 if sit else -140) - 112 - 38


def smile(hx, hy):
    return path(f"M{hx+10} {hy+15} Q{hx+17} {hy+21} {hx+24} {hy+14}", "none", "#8a3a34", 3)


def frown(hx, hy):
    return path(f"M{hx+11} {hy+19} Q{hx+17} {hy+14} {hx+23} {hy+18}", "none", "#7a3a34", 3) + line(hx + 6, hy - 13, hx + 20, hy - 9, "#241a18", 3)


def blush(hx, hy, o=.45):
    return ell(hx + 6, hy + 4, 24, 24, "#d23c2c", op(o))


def specs(hx, hy):
    return circ(hx + 14, hy - 4, 8, "none", 'stroke="#c8c0a0" stroke-width="2.5"') + line(hx + 2, hy - 6, hx - 14, hy - 8, "#c8c0a0", 2.5)


def tears(hx, hy):
    return path(f"M{hx+12} {hy+2} q-3 8 0 10 q3 -2 0 -10 Z", "#bcd4e8") + path(f"M{hx+8} {hy+16} q-3 8 0 10 q3 -2 0 -10 Z", "#bcd4e8")


def shout(hx, hy):
    return ell(hx + 19, hy + 18, 6, 8, "#3a1414") + line(hx + 4, hy - 14, hx + 20, hy - 6, "#241a18", 3)


def tousle(hx, hy):
    return "".join(path(f"M{hx+a} {hy-24} l{d} -18", "none", "#241a18", 6) for a, d in ((-20, -10), (-10, -4), (0, 4), (10, 10), (-24, -18)))


def screen(x, y, n=3, w=120, h=340, col="#6c5a3c", col2="#5e4e34"):
    """a folding screen standing on the floor at y, its left edge at x"""
    b = ""
    for i in range(n):
        px = x + i * w
        dy = 8 if i % 2 else 0
        b += rect(px, y - h + dy, w, h - dy, "#3a2618", 4) + rect(px + 9, y - h + dy + 9, w - 18, h - dy - 40, col if i % 2 == 0 else col2)
        b += path(f"M{px+20} {y-h+dy+60} C{px+w*.5} {y-h+dy+90} {px+w*.3} {y-h+dy+160} {px+w-20} {y-h+dy+200}", "none", "#00000022", 10)
        b += rect(px + 10, y - 30, 10, 30, "#2a1a10") + rect(px + w - 20, y - 30, 10, 30, "#2a1a10")
    return b


def wclock(x, y, s=1.0, t=(0, 40)):
    """wall clock hanging with its face at (x, y)"""
    b = rect(-44, -60, 88, 220, "#3a2216", 10) + path("M-50 -60 L0 -96 L50 -60 Z", "#3a2216") + circ(0, -10, 34, "#e6dabc") + circ(0, -10, 34, "none", f'stroke="{GOLD}" stroke-width="4"')
    b += "".join(circ(28 * math.sin(k * math.pi / 6), -10 - 28 * math.cos(k * math.pi / 6), 2.2, INK) for k in range(12))
    a1, a2 = math.radians(t[0] * 30), math.radians(t[1] * 6)
    b += line(0, -10, 16 * math.sin(a1), -10 - 16 * math.cos(a1), INK, 4) + line(0, -10, 26 * math.sin(a2), -10 - 26 * math.cos(a2), INK, 3)
    b += rect(-26, 36, 52, 112, "#24140c", 6) + line(0, 40, 8, 126, GOLD, 3) + circ(8, 130, 12, GOLD)
    return g(b, x, y, s)


def door(x, fy, w=210, h=440, open_=0.0, beyond="#120e14", col="#5a4230"):
    """a door whose left jamb is x; open_ 0..1 shows the dark (or lit) gap; the leaf swings into the room on the right"""
    b = rect(x - 18, fy - h - 18, w + 36, h + 18, "#2e1e14", 3) + rect(x, fy - h, w, h, beyond)
    if open_ <= 0:
        b += rect(x, fy - h, w, h, col) + rect(x + 22, fy - h + 26, w - 44, h * .38, "#00000030", 4) + rect(x + 22, fy - h * .52, w - 44, h * .42, "#00000030", 4)
        b += rect(x + w - 34, fy - h * .5, 16, 26, GOLD, 3)
    else:
        lw = w * (1 - open_)
        b += path(f"M{x+w} {fy-h} L{x+w+lw*.55:.0f} {fy-h-26} L{x+w+lw*.55:.0f} {fy+26} L{x+w} {fy} Z", col) + rect(x + w + lw * .55 - 22, fy - h * .5, 10, 24, GOLD, 3)
    return b


def latch(x, y):
    return rect(x - 6, y - 4, 40, 8, "#a08040", 3) + circ(x, y, 8, "#8a6a30")


def osofa(x, y, w=420, col=OILC):
    """an old oilcloth sofa, glossy, a bit torn; y = floor"""
    b = rect(-w / 2, -170, w, 130, col, 18) + rect(-w / 2 - 24, -126, 56, 126, col, 18) + rect(w / 2 - 32, -126, 56, 126, col, 18)
    b += rect(-w / 2 + 26, -70, w - 52, 58, "#38342e", 12) + rect(-w / 2 + 26, -12, 16, 12, "#1a1410") + rect(w / 2 - 42, -12, 16, 12, "#1a1410")
    b += path(f"M{-w/2+40} -150 Q0 -162 {w/2-40} -150", "none", "#ffffff18", 6) + path(f"M{-w/2+40} -62 L{w/2-40} -62", "none", "#ffffff14", 5)
    b += path(f"M{w*.18:.0f} -120 l20 18 l-12 8 Z", "#6a5a40") + "".join(circ(-w / 2 + 60 + k * (w - 120) / 4, -130, 4, "#5a4a3a") for k in range(5))
    return g(b, x, y)


def glass_tea(x, y, s=1.0, full=.8):
    b = path("M-14 -48 L14 -48 L11 0 L-11 0 Z", "#d8e0e0", e=op(.55)) + path(f"M-12 {-44*full:.0f} L12 {-44*full:.0f} L10.5 -2 L-10.5 -2 Z", "#a85a20", e=op(.85))
    b += rect(-16, -22, 32, 22, "#9a9a8a", 3) + path("M16 -18 q12 2 0 16", "none", "#9a9a8a", 4)
    return g(b, x, y, s)


def note(x, y, s=1.0, a=0, col="#b8c8b0"):
    return g(rot(rect(-30, -16, 60, 32, col, 2) + rect(-24, -10, 48, 20, "none", 0, 'stroke="#7a8a70" stroke-width="2"') + circ(0, 0, 6, "#8a9a80"), a, 0, 0), x, y, s)


def crumpled(x, y, s=1.0, col="#9ab0c8"):
    b = path("M-34 -6 L-22 -26 L-4 -20 L8 -34 L30 -22 L36 2 L22 14 L2 10 L-16 18 L-32 8 Z", col)
    b += path("M-22 -26 L-6 -4 L8 -34 M-6 -4 L22 14 M-6 -4 L-32 8", "none", "#6a809a", 2) + path("M-4 -20 L30 -22 L-6 -4 Z", "#b6c8dc")
    return g(b, x, y, s)


def stool(x, y, s=1.0):
    return g(rect(-50, -110, 100, 14, "#4a2e1c", 4) + rect(-42, -96, 10, 96, "#3a2216") + rect(32, -96, 10, 96, "#3a2216"), x, y, s)


def wet_window(x, y, w, h, seed, sky=SNOWSKY):
    b = window(x, y, w, h, sky, rain=True, seed=seed, curtain=None, garden=False)
    b += snowfall(seed, int(w * h / 2600), .8, x + 6, x + w - 6, y + 6, y + h - 6)
    b += rect(x, y + h - 22, w, 22, "#c8ccd0", 0, op(.7)) + line(x + w / 2, y, x + w / 2, y + h, "#2a1a14", 10)
    return b


def poor_room(seed=1, light=0.0, fy=660, wallc=("#6a604c", "#5e5442")):
    """the narrator's shabby flat: dingy paper, stains, a crack"""
    b = wall(wallc[0], wallc[1], "#2e221a", fy, seed)
    r = R(seed)
    for _ in range(6):
        b += ell(r.uniform(80, 1520), r.uniform(60, fy - 120), r.uniform(30, 90), r.uniform(20, 60), "#3a3020", op(f"{r.uniform(.12, .25):.2f}"))
    b += path(f"M{r.uniform(200, 1400):.0f} 0 l18 60 l-10 40 l24 70", "none", "#2a2418", 3, op(.5))
    return b


def table_lamp(x, y, s=1.0, o=.5):
    """dim oil lamp with a green shade; y = surface"""
    b = ell(0, 0, 26, 7, "#6a5a30") + rect(-5, -70, 10, 70, "#8a7240") + ell(0, -36, 16, 12, "#9a8048")
    b += path("M-28 -120 L28 -120 L50 -70 L-50 -70 Z", "#4a6a4a") + ell(0, -66, 36, 6, "#fff0c0")
    return glow(x, y - 80 * s, 460 * s, "#ffc873", o) + g(b, x, y, s)


def kneel(x, fy, s=1.0, flip=1, dress="#8a98ac", **k):
    """Liza kneeling / sitting on the floor at fy: body from the hips up, skirt pooled on the floor"""
    fig = LIZ(0, 110, 1, 1, dress=dress, **k)
    pool = path("M-30 -40 C-60 -20 -110 -10 -110 10 C-60 26 70 26 110 10 C110 -10 60 -20 30 -40 Z", dress) + path("M-80 8 Q0 20 90 6", "none", "#00000030", 6)
    return g(f'<g>{fig}</g>' + pool, x, fy, s, flip)


# ---------------------------------------------------------------- 61
def p61_liza_letter():
    b = wall("#4a3030", "#402828", "#24161a", 660, 61) + dim(.25)
    b += mirror(1160, 150, 120, 160) + rect(1150, 140, 140, 180, "#000", 0, op(.25))
    b += screen(40, 700, 3, 120, 360, "#6a3a3a", "#5a3030") + bed(380, 820, 1.0, "#5a2830", "#b8ae98")
    b += rect(170, 0, 14, 340, "#2a1a14") * 0
    b += table_(820, 600, 380) + candle(900, 600, 1.0)
    box = rect(-60, -46, 120, 46, "#6a4424", 4) + path("M-60 -46 L-50 -96 L70 -96 L60 -46 Z", "#7a5030") + rect(-52, -40, 104, 30, "#3a2416") + rect(-44, -36, 40, 20, "#e8dcc0", 2)
    b += g(box, 740, 600)
    b += glow(840, 430, 520, "#ffc873", .38)
    hx, hy = wom_head()
    b += LIZ(640, 850, 1.38, 1, arm=[(40, 40), (82, 6)], arm2=[(30, 70), (70, 100)])
    b += face(640, 850, 1.38, 1, smile(hx, hy) + ell(hx + 8, hy + 8, 18, 12, "#e8806a", op(.3)))
    b += g(rot(rect(-34, -24, 68, 48, "#f2ead6", 2) + "".join(line(-24, -12 + i * 9, 22, -12 + i * 9, "#8a7a60", 1.5) for i in range(4)), -12, 0, 0), 640 + 82 * 1.38 + 30, 850 + (-252 + 6) * 1.38 - 4)
    mx, my = man_head()
    b += UM(1150, 860, 1.42, -1, arm=[(26, 62), (26, 14)], arm2=[(-10, 64), (10, 104)])
    b += face(1150, 860, 1.42, -1, frown(mx, my) + ell(mx, my, 24, 29, "#000", op(.12)))
    b += rect(0, 0, W, H, "#1a0c10", 0, op(.12))
    return b


# ---------------------------------------------------------------- 62
def p62_letter_to_simonov():
    b = poor_room(62, wallc=("#7a7260", "#6e6654")) + wet_window(150, 110, 340, 380, 62)
    b += glow(320, 300, 520, "#dfe6ee", .25)
    b += screen(560, 660, 3, 110, 330, "#6a6048", "#5e5440")
    b += stool(1010, 660, 1.0) + samovar(1010, 550, .9)
    b += door(1260, 700, 230, 470, .55, beyond="#1a1418")
    b += table_(560, 640, 460)
    b += APO(1380, 700, 1.32, -1, arm=[(26, 58), (-14, 50)], arm2=[(-16, 62), (22, 56)])
    ax, ay = man_head(tall=1.05)
    b += face(1380, 700, 1.32, -1, path(f"M{ax+10} {ay+18} L{ax+24} {ay+16}", "none", "#5a3a34", 3) + line(ax + 4, ay - 14, ax + 22, ay - 13, "#6a6a64", 3))
    b += UM(470, 860, 1.3, 1, sit=True, seat="#4a2e1c", coat=GOWN, arm=[(50, 40), (110, 14)], arm2=[(40, 50), (90, 30)])
    # on the table: letter, sealing wax, candle, six notes
    b += rect(600, 616, 90, 26, "#f2ead6", 2) + circ(640, 629, 8, "#a02a24") + line(672, 600, 700, 586, "#b03030", 7) + candle(780, 640, .6)
    b += "".join(note(520 + i * 9 - 60, 632 - i * 3, .75, -8 + i * 5, "#a8b8c8" if i % 2 else "#b8c8b0") for i in range(6))
    return b


# ---------------------------------------------------------------- 63
def p63_waiting_for_liza():
    b = poor_room(63) + screen(90, 680, 3, 110, 330, "#5e5440", "#544a38") + osofa(620, 700, 440)
    b += wclock(860, 220, .9, (9, 50)) + table_(330, 660, 220) + table_lamp(330, 660, .8, .42)
    b += door(1220, 700, 230, 480, 0)
    b += latch(1250, 470)
    b += dim(.32)
    b += glow(330, 560, 460, "#ffc873", .28)
    mx, my = man_head()
    b += UM(1050, 870, 1.42, 1, tilt=8, arm=[(60, 20), (128, -10)], arm2=[(30, 50), (40, 90)])
    b += face(1050, 870, 1.42, 1, line(mx + 4, my - 14, mx + 20, my - 8, "#241a18", 3))
    b += glow(1150, 500, 300, "#ffc873", .12)
    return b


# ---------------------------------------------------------------- 64
def p64_daydream_redeemer():
    i = _id()
    b = vgrad(0, 0, W, H, "#e8b8b8", "#c88a90", "#6a3a44") + rect(0, 660, W, 240, "#7a3a44") + rug(800, 800, 700, "#a85a6a")
    b += "".join(rect(x, 0, 16, 660, "#f0d0c8", 0, op(.35)) for x in range(40, W, 110))
    b += bookshelf(170, 690) + bookshelf(1430, 690)
    for vx in (420, 1180):
        b += rect(vx - 50, 520, 100, 140, "#6a3a2a", 6) + rect(vx - 22, 430, 44, 90, "#c8d8e0", 10)
        r = R(vx)
        b += "".join(circ(vx + r.uniform(-60, 60), 400 + r.uniform(-60, 30), r.uniform(14, 24), r.choice(["#e86a7a", "#f4c0c8", "#f8e8a0", "#d84a5a"])) for _ in range(12))
    b += frame(560, 90, 480, 170, "#b88a6a")
    b += glow(800, 360, 520, "#fff0a0", .85) + "".join(line(800, 360, 800 + 900 * math.cos(a / 18 * math.pi), 360 + 900 * math.sin(a / 18 * math.pi), "#fff4c0", 14, op(.18)) for a in range(36))
    b += circ(806, 335, 64, "none", 'stroke="#ffe680" stroke-width="10" opacity=".8"')
    b += UM(800, 820, 1.6, 1, coat="#7a1e2e", trousers="#2a1a20", arm=[(40, 60), (96, 96)], arm2=[(20, 64), (70, 110)])
    b += g(path("M-2 -250 L-26 -180 L-10 -150 M24 -250 L36 -190 L22 -150", "none", GOLD, 6), 800, 820, 1.6)
    b += kneel(1000, 820, 1.3, -1, dress="#c8d0e0", tilt=10, arm=[(50, 30), (100, 50)], arm2=[(40, 40), (90, 66)])
    hx, hy = wom_head()
    b += g(rot(tears(hx, hy), 10, hx, hy + 20), 1000, 820 + 110 * 1.3, 1.3, -1)
    b += "".join(circ(r_[0], r_[1], 10, "#f4a0b0", op(.8)) for r_ in ((660, 770), (720, 790), (1180, 780), (560, 800), (1240, 800)))
    b += (f'<defs><radialGradient id="{i}" cx=".5" cy=".46" r=".7"><stop offset=".55" stop-color="#ffe8f0" stop-opacity="0"/>'
          f'<stop offset="1" stop-color="#ffe8f0" stop-opacity=".9"/></radialGradient></defs>' + rect(0, 0, W, H, f"url(#{i})"))
    return b


# ---------------------------------------------------------------- 65
def p65_apollon_portrait():
    b = poor_room(65, wallc=("#5e5646", "#544c3c")) + dim(.3)
    # the partition: boards from the top to the floor, the corner beyond it on the right
    b += rect(900, 0, 700, 660, "#4a4232") + rect(900, 660, 700, 240, "#2a1e16")
    b += "".join(line(x, 0, x, 660, "#3a3226", 3) for x in range(940, W, 60))
    b += glow(1250, 470, 460, "#ffc873", .55)
    b += table_(1230, 640, 300) + candle(1300, 640, 1.0)
    b += APO(1170, 880, 1.36, 1, sit=True, seat="#3a2216", arm=[(40, 50), (90, 30)], arm2=[(40, 56), (86, 40)])
    ax, ay = man_head(sit=True, tall=1.05)
    b += face(1170, 880, 1.36, 1, specs(ax, ay - 4) + ell(ax + 18, ay + 20, 4, 3, "#5a2a24"))
    bx, by = 1170 + 90 * 1.36, 880 + (-100 - 122 * 1.05 + 36) * 1.36
    b += g(path("M0 0 L-6 -60 L34 -52 L40 6 Z", "#4a2018") + path("M3 -4 L-2 -56 L30 -50 L34 2 Z", "#efe6d2") + line(14, -52, 18, -4, "#8a7a60", 2), bx - 10, by + 6, 1.1)
    # partition edge (we look past it)
    b += rect(880, 0, 40, 900, "#3a2e22") + rect(886, 0, 8, 900, "#5a4a36")
    b += rect(300, 620, 360, 18, "#4a3020", 4) + notebook(420, 618, .8) + osofa(240, 700, 300)
    b += wclock(560, 200, .8, (11, 10))
    mx, my = man_head()
    b += UM(700, 870, 1.42, 1, arm=[(26, 64), (40, 104)], arm2=[(-20, 60), (-6, 106)])
    b += face(700, 870, 1.42, 1, frown(mx, my) + blush(mx, my, .3))
    return b


# ---------------------------------------------------------------- 66
def p66_wages_standoff():
    b = poor_room(66, wallc=("#7a6e58", "#6e624e")) + window(620, 100, 320, 360, ("#8a8e8a", "#b0b0a8"), rain=False, seed=66, curtain=None, garden=False)
    b += rect(620, 100, 320, 360, "#8a7a5a", 0, op(.35)) + "".join(ell(R(i).uniform(640, 920), R(i + 9).uniform(120, 440), 40, 26, "#6a5a40", op(.2)) for i in range(5))
    b += glow(780, 280, 460, "#e8e0c8", .25) + wclock(1080, 210, .75, (2, 15))
    b += table_(460, 640, 420) + "".join(note(400 + k * 40, 628 - k * 2, .8, -12 + k * 10, "#b8c8b0") for k in range(3)) + "".join(ell(540 + k * 18, 636, 10, 4, "#c8a858") for k in range(3))
    b += screen(1330, 680, 2, 120, 330, "#6a6048", "#5e5440")
    mx, my = man_head()
    b += UM(560, 870, 1.42, 1, coat=GOWN, arm=[(46, 30), (92, -14)], arm2=[(18, 56), (36, 96)])
    b += face(560, 870, 1.42, 1, blush(mx, my, .35) + frown(mx, my))
    b += note(560 + 92 * 1.42 + 18, 870 + (-262 - 14) * 1.42, 1.1, -20, "#a8b8c8")
    b += gown(560, 870, 1.42, 1)
    b += APO(1090, 880, 1.5, -1, tilt=-10, arm=[(6, 62), (4, 118)], arm2=[(-6, 62), (-4, 116)])
    ax, ay = man_head(tall=1.05)
    b += face(1090, 880, 1.5, -1, rot(line(ax + 10, ay + 18, ax + 24, ay + 17, "#5a3a34", 3), -10, ax, ay + 20))
    return b


# ---------------------------------------------------------------- 67
def p67_liza_in_the_doorway():
    b = poor_room(67) + wclock(700, 200, .85, (7, 20)) + screen(40, 680, 2, 110, 320, "#5e5440", "#544a38")
    # the open door; a cold grey hall with Apollon beyond
    b += rect(860, 180, 380, 520, "#2e3038") + glow(1050, 380, 320, "#c8ccd8", .25)
    b += APO(1150, 620, .95, -1, arm=[(26, 58), (-14, 50)], arm2=[(-16, 62), (22, 56)])
    b += rect(842, 162, 416, 18, "#2e1e14") + rect(842, 162, 18, 540, "#2e1e14") + rect(1240, 162, 18, 540, "#2e1e14")
    b += path("M1258 180 L1360 150 L1360 740 L1258 700 Z", "#5a4230")
    hx, hy = wom_head()
    coat = "#46505e"
    b += LIZ(1000, 720, 1.25, -1, dress=coat, arm=[(10, 62), (-4, 100)], arm2=[(10, 60), (24, 100)])
    hat = ell(2, hy - 26, 34, 9, "#3a3440") + rect(-20, hy - 52, 42, 30, "#3a3440", 10) + circ(16, hy - 36, 6, "#8a4a5a")
    snow = "".join(circ(-26 + k * 9, -252 + (k % 2) * 4, 4, "#f4f4f4") for k in range(7))
    b += g(hat + snow, 1000, 720, 1.25, -1)
    b += snowfall(67, 30, .7, 860, 1240, 200, 700)
    b += osofa(400, 760, 460)
    b += UM(380, 800, 1.32, -1, sit=True, coat=GOWN, tilt=12, arm=[(30, 40), (-20, 30)], arm2=[(40, 50), (20, 20)])
    mx, my = man_head(sit=True)
    b += face(380, 800, 1.32, -1, rot(blush(mx, my, .3), 12, mx, my + 20))
    b += g(path("M-40 -230 C-60 -150 -40 -110 -30 -100 L60 -100 C70 -140 50 -200 40 -230 Z", GOWN), 380, 800, 1.32, -1)
    b += dim(.12)
    return b


# ---------------------------------------------------------------- 68
def p68_tea_silence():
    b = poor_room(68) + wet_window(620, 100, 360, 340, 68) + osofa(1320, 700, 400)
    b += door(40, 700, 200, 470, .3, beyond="#100c10")
    b += APO(120, 680, 1.0, 1, arm=[(10, 60), (40, 70)]) + rect(240, 230, 120, 470, "#5a4230") + rect(22, 212, 18, 490, "#2e1e14")
    b += dim(.28)
    b += table(800, 610, 440, cloth="#d8ceb4")
    b += samovar(800, 610, .95) + glass_tea(690, 612, 1.0) + glass_tea(910, 612, 1.0) + table_lamp(1010, 606, .7, .45)
    b += UM(560, 870, 1.32, 1, sit=True, seat="#4a2e1c", arm=[(30, 60), (60, 90)])
    b += LIZ(1060, 870, 1.32, -1, sit=True, seat="#4a2e1c", tilt=8, arm=[(26, 60), (50, 90)], arm2=[(20, 60), (46, 92)])
    mx, my = man_head(sit=True)
    b += face(560, 870, 1.32, 1, frown(mx, my))
    return b


# ---------------------------------------------------------------- 69
def p69_the_tirade():
    b = poor_room(69) + wclock(1250, 200, .85, (12, 5)) + dim(.45)
    # his huge shadow on the wall from the low lamp
    b += g(man(0, 0, 1, 1, coat="#000", trousers="#000", hair="#000", shirt="#000", arm=[(-60, -40), (-110, -120)], arm2=[(70, -50), (120, -130)]), 940, 690, 1.6, 1, op(.25))
    b += table_(240, 660, 240) + table_lamp(240, 660, .8, .6)
    b += g(rot(chair(0, 0, 1.0), -80, 0, 0), 470, 870, 1.2)
    b += osofa(1180, 760, 460)
    mx, my = man_head()
    b += UM(760, 880, 1.45, 1, coat=GOWN, arm=[(-50, -30), (-90, -110)], arm2=[(60, -36), (110, -110)])
    b += gown(760, 880, 1.45, 1)
    b += face(760, 880, 1.45, 1, tousle(mx, my) + shout(mx, my) + blush(mx, my, .4))
    hx, hy = wom_head(sit=True)
    b += LIZ(1150, 820, 1.32, -1, sit=True, arm=[(20, 60), (40, 96)], arm2=[(10, 60), (30, 96)])
    b += face(1150, 820, 1.32, -1, ell(hx, hy, 24, 29, "#f4f0ff", op(.35)) + circ(hx + 12, hy - 4, 4.5, "#fff") + circ(hx + 12, hy - 4, 2.8, INK) + ell(hx + 18, hy + 17, 3, 4, "#5a2a2a"))
    b += glow(240, 560, 700, "#ffb060", .18)
    return b


# ---------------------------------------------------------------- 70
def p70_embrace():
    b = poor_room(70, wallc=("#6a5a46", "#5e503e")) + dim(.3)
    b += table_(220, 620, 260) + samovar(200, 616, .8) + glass_tea(300, 618) + glass_tea(110, 618)
    b += glow(1240, 420, 640, "#ffc873", .5) + table_(1400, 560, 200) + table_lamp(1400, 560, .8, .5)
    b += g(osofa(0, 0, 720), 780, 880, 1.0)
    # the narrator lying face down on the sofa, his head on the cushion at the right
    b += ell(955, 795, 66, 26, "#6a5a44")
    um = UM(0, 0, 1, 1, coat=GOWN, arm=[(50, -20), (36, -70)], arm2=[(40, -10), (30, -60)])
    b += g(rot(um, 90, 0, 0), 600, 770, 1.12)
    # Liza kneeling at his head, her arms over his shoulders
    b += kneel(1150, 880, 1.3, -1, tilt=14, arm=[(56, 40), (110, 56)], arm2=[(50, 30), (104, 44)])
    hx, hy = wom_head()
    b += g(rot(tears(hx, hy), 14, hx, hy + 20), 1150, 880 + 110 * 1.3, 1.3, -1)
    b += glow(1050, 640, 420, "#ffd890", .25)
    return b


# ---------------------------------------------------------------- 71
def p71_behind_the_screen():
    b = poor_room(71) + wclock(1020, 190, .8, (4, 35)) + bed(1250, 780, 1.1, "#5a4a3a", "#bcb4a0")
    b += stool(860, 720, .9) + candle(860, 620, .9)
    b += dim(.42)
    b += glow(860, 540, 420, "#ffc873", .35)
    b += kneel(1120, 790, 1.15, 1, dress="#46505e", tilt=34, arm=[(36, 40), (76, 34)], arm2=[(30, 50), (64, 44)])
    # the narrator behind the screen, peering through the slit
    mx, my = man_head()
    b += UM(428, 900, 1.45, 1, tilt=6, arm=[(30, 50), (20, 100)])
    b += screen(-40, 900, 4, 120, 620, "#4e4434", "#463c2e")
    sx = -40 + 4 * 120
    b += rect(sx - 4, 506, 46, 394, "#3a2618", 4) + rect(sx + 4, 514, 30, 360, "#463c2e")
    b += "".join(ell(sx + 2, 500 + k * 20, 12, 8, SKIN) for k in range(4))
    b += circ(440 + (mx + 12) * 1.45, 900 + (my - 4) * 1.45, 0, "none")
    b += rect(0, 0, W, H, "#000", 0, op(.08))
    return b


# ---------------------------------------------------------------- 72
def p72_note_on_table():
    b = poor_room(72) + screen(60, 680, 3, 110, 340, "#5e5440", "#544a38") + wclock(560, 200, .8, (1, 25))
    # the open door to the stairs
    b += rect(940, 180, 300, 520, "#0e1018")
    for k in range(6):
        b += rect(940 + k * 30, 470 + k * 40, 300 - k * 30, 40, "#1c1e28" if k % 2 else "#22242e")
    b += snowfall(72, 40, .5, 950, 1230, 200, 690) + glow(1180, 600, 200, "#c8d0e0", .2)
    b += rect(922, 162, 336, 18, "#2e1e14") + rect(922, 162, 18, 540, "#2e1e14") + rect(1240, 162, 18, 540, "#2e1e14")
    b += path("M1258 180 L1380 140 L1380 750 L1258 700 Z", "#5a4230")
    b += dim(.35)
    b += path("M560 900 L740 900 L1240 700 L940 700 Z", "#ffe8b8", e=op(.18))
    b += table_(560, 640, 380) + crumpled(560, 630, 1.0) + glow(560, 620, 120, "#ffe8b8", .3) + candle(680, 640, .5)
    # him, seen from behind, coat half on, reaching out into the stairwell
    back = UM(0, 0, 1, 1, coat="#3a3036", arm=[(50, 20), (110, -8)], arm2=[(-26, 60), (-10, 110)])
    back += ell(6, -302, 26, 31, "#241a18") + path("M-40 -250 C-60 -180 -50 -150 -44 -120 L-20 -130 C-30 -170 -24 -220 -10 -260 Z", "#4a3c36")
    b += g(back, 1050, 760, 1.15)
    return b


# ---------------------------------------------------------------- 73
def p73_snowy_yard_run():
    b = vgrad(0, 0, W, H, "#0a0e1c", "#2a3044")
    b += bldgs(73, 560, "#1e2438", n=9, hmin=260, hmax=460)
    b += path("M0 560 L1600 560 L1600 900 L0 900 Z", "#4a5060") + path("M560 560 L1040 560 L1600 900 L0 900 Z", "#7a8290")
    b += path("M760 560 L840 560 L1100 900 L500 900 Z", "#8e96a2", e=op(.5))
    for x, y, s in ((640, 600, .45), (960, 600, .45), (420, 700, .75), (1220, 700, .75)):
        b += lampost(x, y, s)
    b += glow(960, 560, 160, "#ffd890", .5)
    b += LIZ(985, 600, .26, 1, dress="#46505e") + g(ell(2, -328, 34, 9, "#3a3440") + rect(-20, -354, 42, 30, "#3a3440", 10), 985, 600, .26)
    b += path("M200 900 C400 800 700 700 950 600", "none", "#9aa2ae", 6, op(.5))
    um = UM(0, 0, 1, 1, coat=GOWN, tilt=-6, arm=[(70, -10), (140, -40)], arm2=[(-50, 40), (-80, 90)]) + gown(0, 0, 1, 1)
    b += g(rot(um, 12, 0, 0), 520, 880, 1.25)
    b += snowfall(731, 260, .95) + snowfall(732, 60, .9, 0, W, 0, H)
    b += rect(0, 0, W, H, "#0a1020", 0, op(.12))
    return b


PIC = {
    "61_liza_letter": p61_liza_letter,
    "62_letter_to_simonov": p62_letter_to_simonov,
    "63_waiting_for_liza": p63_waiting_for_liza,
    "64_daydream_redeemer": p64_daydream_redeemer,
    "65_apollon_portrait": p65_apollon_portrait,
    "66_wages_standoff": p66_wages_standoff,
    "67_liza_in_the_doorway": p67_liza_in_the_doorway,
    "68_tea_silence": p68_tea_silence,
    "69_the_tirade": p69_the_tirade,
    "70_embrace": p70_embrace,
    "71_behind_the_screen": p71_behind_the_screen,
    "72_note_on_table": p72_note_on_table,
    "73_snowy_yard_run": p73_snowy_yard_run,
}

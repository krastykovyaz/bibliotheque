#!/usr/bin/env python3
"""Notes from Underground, illustrations 01-15 (Part One): the garret, the office, the wall, the mouse, the gentlemen, twice two, toothache, the crystal palace."""
from art_common import *
from artlib import _id


# ---------------------------------------------------------------- small helpers of this module
def rot(inner, a, cx, cy): return f'<g transform="rotate({a} {cx:.0f} {cy:.0f})">{inner}</g>'


def silhouette(inner, col=(.05, .04, .07), a=.55):
    i = _id()
    return (f'<defs><filter id="{i}"><feColorMatrix type="matrix" values="0 0 0 0 {col[0]}  0 0 0 0 {col[1]}  0 0 0 0 {col[2]}  0 0 0 {a} 0"/></filter></defs>'
            f'<g filter="url(#{i})">{inner}</g>')


def dim(o=.4, col="#0a0814"): return rect(0, 0, W, H, col, 0, f'opacity="{o}"')


def face(x, y, s=1.0, flip=1, kind="angry", sit=False, tall=1.0):
    """marks on the face of a man() at (x, y): angry, teeth, laugh, smirk, groan"""
    hc = (-100 if sit else -140 * tall) - 122 * tall - 40
    b = ""
    if kind in ("angry", "teeth", "groan"):
        b += line(2, hc - 16, 22, hc - 8, INK, 4)
    if kind == "teeth":
        b += rect(12, hc + 11, 16, 8, "#f4efe2", 2) + line(12, hc + 15, 28, hc + 15, INK, 1.5) + line(18, hc + 11, 18, hc + 19, INK, 1) + line(23, hc + 11, 23, hc + 19, INK, 1)
    if kind == "laugh":
        b += path(f"M12 {hc+12} Q22 {hc+26} 28 {hc+12} Z", "#5a1a1e") + path(f"M6 {hc-12} Q12 {hc-16} 18 {hc-12}", "none", INK, 2.5)
    if kind == "smirk":
        b += path(f"M12 {hc+16} Q20 {hc+18} 26 {hc+11}", "none", "#6a2a2a", 3)
    if kind == "groan":
        b += ell(20, hc + 16, 5, 6, "#4a1a1e")
    return g(b, x, y, s, flip)


def lying(fig_fn, fx, fy, s=1.0, **k):
    """a man() lying on his back, head to the left, face up; (fx, fy) = feet point, fy = the body line"""
    return rot(fig_fn(0, 0, s, 1, **k), -90, 0, 0).replace('<g transform="rotate(-90 0 0)">', f'<g transform="translate({fx:.0f} {fy:.0f}) rotate(-90)">', 1)


def clock(x, y, r=40):
    return (circ(x, y, r + 10, "#4a2e1c") + circ(x, y, r, "#e6dcc0") + "".join(circ(x + r * .8 * math.cos(a * math.pi / 6), y + r * .8 * math.sin(a * math.pi / 6), 3, INK) for a in range(12))
            + line(x, y, x + r * .1, y - r * .6, INK, 4) + line(x, y, x + r * .55, y + r * .25, INK, 3) + rect(x - 4, y + r + 8, 8, 70, "#4a2e1c") + circ(x, y + r + 84, 14, GOLD))


def screen(x, y, h=420, n=3, col="#5a4a3a", trim="#3a2a20", flip=1):
    b = ""
    for i in range(n):
        dx = i * 110 * flip
        sk = 14 if i % 2 else -14
        b += path(f"M{x+dx} {y-h} L{x+dx+110*flip} {y-h+sk} L{x+dx+110*flip} {y+sk} L{x+dx} {y} Z", col if i % 2 else trim)
        b += path(f"M{x+dx+14*flip} {y-h+20} L{x+dx+96*flip} {y-h+20+sk} L{x+dx+96*flip} {y-30+sk} L{x+dx+14*flip} {y-30} Z", "#00000025")
    return b


def stub(x, y, s=1.0, flame=True):
    b = ell(0, 0, 20, 6, "#b58a42") + rect(-6, -16, 12, 16, "#efe6d2") + path("M-6 -16 q6 6 12 0 l0 8 l-12 0 Z", "#d8ccb0")
    if flame:
        b += path("M0 -44 C10 -30 6 -20 0 -19 C-6 -20 -8 -30 0 -44 Z", "#ffd04a")
    return (glow(x, y - 30 * s, 150 * s, "#ffc060", .55) if flame else "") + g(b, x, y, s)


def cobweb(x, y, r, dx=1, dy=1, o=.45):
    b = ""
    angs = [i * 22.5 for i in range(5)]
    for a in angs:
        t = math.radians(a)
        b += line(x, y, x + dx * r * math.cos(t), y + dy * r * math.sin(t), "#d8d4cc", 1.5)
    for k in (.3, .5, .7, .9):
        pts = [(x + dx * r * k * math.cos(math.radians(a)), y + dy * r * k * math.sin(math.radians(a))) for a in angs]
        d = f"M{pts[0][0]:.0f} {pts[0][1]:.0f} " + " ".join(f"Q{(pts[i][0]+pts[i+1][0])/2 - dx*6:.0f} {(pts[i][1]+pts[i+1][1])/2 - dy*6:.0f} {pts[i+1][0]:.0f} {pts[i+1][1]:.0f}" for i in range(len(pts) - 1))
        b += path(d, "none", "#d8d4cc", 1.2)
    return f'<g opacity="{o}">{b}</g>'


def armchair(x, y, s=1.0, col="#5a3a34", flip=1):
    b = rect(-90, -330, 70, 300, col, 26) + rect(-80, -140, 200, 70, col, 16) + rect(-80, -80, 200, 60, "#3a2420", 8)
    b += rect(-96, -200, 50, 130, "#4a2e2a", 18) + rect(-80, -20, 14, 20, "#2a1a14") + rect(104, -20, 14, 20, "#2a1a14")
    return g(b, x, y, s, flip)


def arm_front(x, y, s=1.0, col="#5a3a34", flip=1):
    return g(rect(60, -190, 90, 40, col, 16) + rect(96, -170, 50, 150, col, 14), x, y, s, flip)


def bottle(x, y, s=1.0, col="#2e4a2e"):
    return g(rect(-16, -80, 32, 80, col, 6) + rect(-6, -116, 12, 40, col, 3) + rect(-8, -122, 16, 8, "#6a4a2a", 2) + rect(-10, -60, 8, 40, "#ffffff30", 3), x, y, s)


def glass(x, y, s=1.0, wine="#7a1e2a"):
    return g(path("M-14 -46 L14 -46 L8 -14 L-8 -14 Z", "#dfe8ec", e='opacity=".75"') + path("M-11 -36 L11 -36 L7 -16 L-7 -16 Z", wine) + rect(-2, -14, 4, 12, "#dfe8ec") + ell(0, 0, 11, 3, "#dfe8ec"), x, y, s)


def stones(x0, y0, x1, y1, seed, base="#7a7a78", bh=70):
    r = R(seed)
    ci = _id()
    b = rect(x0, y0, x1 - x0, y1 - y0, base)
    row = 0
    y = y0
    while y < y1:
        x = x0 - (60 if row % 2 else 0)
        while x < x1:
            w = r.uniform(120, 200)
            c = r.choice(["#00000010", "#00000022", "#ffffff10", "#00000000", "#0000001a"])
            b += rect(x + 3, y + 3, w - 6, bh - 6, c, 4) + line(x, y, x, y + bh, "#00000045", 3)
            x += w
        b += line(x0, y, x1, y, "#00000050", 4)
        y += bh
        row += 1
    return f'<defs><clipPath id="{ci}"><rect x="{x0}" y="{y0}" width="{x1-x0}" height="{y1-y0}"/></clipPath></defs><g clip-path="url(#{ci})">{b}</g>'


def garret(night=True, fog=True, seed=1):
    """the underground man's room: cramped, bare, a fogged window on the left, a screen, a bed behind it"""
    b = wall("#5e5a44", "#54503c", "#2e2218", 650)
    b += rect(0, 0, W, 60, "#3a3628") + path("M0 60 L1600 60 L1600 90 L0 90 Z", "#00000030")
    sky = ("#8a7a48", "#c8ae6a") if fog else ("#141a2c", "#2a3048")
    b += window(150, 150, 300, 360, sky, rain=False, seed=seed, curtain=None, garden=False)
    if fog:
        b += glow(250, 280, 160, "#fff0b0", .55) + g(rect(-3, -150, 6, 150, "#4a4430") + rect(-10, -170, 20, 22, "#f4e0a0", 3), 250, 450, .9, 1, op(.6))
        b += rect(150, 150, 300, 360, "#d8c890", 0, op(.25))
    b += screen(1180, 660, 430, 3, "#6a5a40", "#4a3e2c")
    b += rect(1260, 160, 220, 80, "#6a5a40") + path("M1210 560 L1250 230", "none", "#00000040", 3)
    b += "".join(rect(560 + k * 9, 110, 3, 3, "#00000040") for k in range(0))
    b += rect(1040, 150, 70, 40, "#e0d4b0", 2, op(.15))
    if night:
        b += dim(.45)
    return b


# ---------------------------------------------------------------- the pictures
def p01_garret_fog():
    b = garret(True, True, 1)
    b += glow(250, 330, 360, "#e8c870", .25)
    b += chair(1500, 820, 1.1, "#3a2416", -1) + rect(1400, 660, 0, 0, "none")
    b += rect(1440, 600, 120, 40, "#4a4a58", 6, op(.8)) + path("M1430 640 q60 -30 130 0", "none", "#2a2a34", 8)
    b += table_(900, 640, 340) + lamp(960, 640, .72, "#b8803a")
    b += UMO(720, 810, 1.25, 1, sit=True, seat="#3a2416", coat="#6a5a54", arm=[(40, 70), (100, 86)], arm2=[(30, 70), (86, 96)])
    b += notebook(850, 640, 1.2) + line(824, 622, 850, 590, "#1c1414", 3) + rect(780, 628, 30, 10, "#e8e0cc")
    b += g(rect(-14, -30, 28, 30, "#2a2420", 4) + line(4, -30, 20, -66, "#e8e0d0", 2), 1010, 640, .9)
    b += path("M640 470 q10 -20 0 -40", "none", "#c8c0b0", 0)
    b += path("M90 700 L520 700 L560 900 L40 900 Z", "#d8c070", e=op(.07))
    return b


def p02_petitioner():
    b = wall("#7a8070", "#6e7464", "#3a2c24", 620)
    for x in (140, 1220):
        b += window(x, 90, 240, 320, ("#9aa0a8", "#c0c4c4"), rain=False, seed=x, curtain=None, garden=False)
    b += rect(580, 120, 340, 250, "#5a4a38", 4) + "".join(rect(596 + c * 54, 136 + r * 58, 46, 50, "#4a3a2a") + rect(604 + c * 54, 146 + r * 58, 30, 8, "#e6dcc0") for r in range(4) for c in range(6))
    b += clock(1040, 160, 34)
    # official behind the counter
    b += UMO(820, 860, 1.35, -1, coat="#3e4c40", arm=[(30, 60), (60, 100)], arm2=[(20, 60), (-20, 100)]) + face(820, 860, 1.35, -1, "teeth")
    b += rect(820 - 34, 860 - 302 * 1.35 + 20, 0, 0, "none")
    b += rect(460, 600, 760, 40, "#5a3a24", 4) + rect(480, 640, 720, 260, "#4a2e1c") + "".join(rect(500 + k * 180, 670, 140, 200, "#3e2616", 6) for k in range(4))
    b += rect(560, 586, 120, 14, "#efe6d2", 2) + rect(570, 576, 110, 10, "#e0d4b8", 2) + g(rect(-8, -30, 16, 30, "#2a2420", 3) + line(2, -30, 18, -60, "#e8e0d0", 2), 1100, 600)
    # the petitioner, bowing
    pet = CLK(0, 0, 1.3, 1, n=3, coat="#5a5040", trousers="#3a3428", arm=[(40, 50), (90, 40)], arm2=[(30, 60), (80, 60)])
    b += g(rot(pet + face(0, 0, 1.3, 1, "smirk"), 14, 0, 0), 330, 870)
    b += g(rect(-4, -30, 54, 40, "#efe6d2", 2, 'transform="rotate(-12)"'), 470, 545)
    b += g(ell(0, 0, 40, 12, "#2a2420") + rect(-26, -40, 52, 40, "#2a2420", 8), 230, 868, .8)
    # another man waiting on a bench
    b += rect(1300, 740, 280, 20, "#4a2e1c", 4) + rect(1310, 760, 14, 100, "#3a2216") + rect(1550, 760, 14, 100, "#3a2216")
    b += CLK(1450, 860, 1.05, -1, n=1, sit=True, coat="#4a4a3a", arm=[(20, 60), (40, 96)]) + hat_on(1450, 860, 1.05, -1, dy=-312)
    b += rect(0, 0, W, H, "#6a7a90", 0, op(.12))
    return b


def p03_empty_chairs():
    b = garret(True, False, 3)
    gents = "".join(GENT(x, 650, .95, 1 if i % 2 else -1, n=i) + top_hat(x, 650, .95, 1 if i % 2 else -1) for i, x in enumerate((250, 460, 680, 900, 1100)))
    b += silhouette(gents, a=.62)
    b += glow(1250, 520, 600, "#ffc873", .3)
    chairs = ((220, 860, 1.25, 1), (420, 790, 1.05, 1), (630, 750, .9, 1), (860, 760, .9, -1), (1020, 810, 1.0, -1))
    for x, y, s, f in chairs:
        b += ell(x, y, 60 * s, 10 * s, "#000", op(.25)) + chair(x, y, s, "#4a2e1c", f)
    b += table_(1380, 640, 280) + lamp(1420, 640, .7, "#b8803a") + notebook(1320, 640)
    b += UMO(1220, 850, 1.3, -1, coat="#6a5a54", arm=[(40, 30), (100, -10)], arm2=[(30, 60), (60, 80)]) + face(1220, 850, 1.3, -1, "smirk")
    return b


def p04_insect_shadow():
    b = garret(True, False, 4) + dim(.25)
    bug = path("M800 120 C680 120 620 240 640 380 C660 520 740 600 800 610 C860 600 940 520 960 380 C980 240 920 120 800 120 Z", "#0c0a10")
    bug += ell(800, 100, 80, 50, "#0c0a10") + line(800, 120, 800, 600, "#2a2430", 6)
    bug += path("M770 60 C730 -10 650 -20 560 40 M830 60 C870 -10 950 -20 1040 40", "none", "#0c0a10", 9)
    for dy, sp in ((220, 150), (330, 180), (450, 160)):
        bug += path(f"M650 {dy} L{650-sp} {dy-40} L{650-sp-50} {dy+40} M950 {dy} L{950+sp} {dy-40} L{950+sp+50} {dy+40}", "none", "#0c0a10", 14)
    b += f'<g opacity=".62">{bug}</g>'
    b += glow(800, 560, 420, "#ffc873", .45)
    b += table_(800, 640, 440) + lamp(850, 640, .75, "#b8803a") + notebook(720, 640, 1.1) + g(rect(-14, -30, 28, 30, "#2a2420", 4), 940, 640)
    b += UMO(640, 810, 1.25, 1, sit=True, seat="#3a2416", coat="#6a5a54", arm=[(40, 70), (96, 88)], arm2=[(10, 50), (40, 4)]) + face(640, 810, 1.25, 1, "angry", sit=True)
    b += stub(1350, 660, .8, False) + rect(1300, 660, 120, 12, "#3a2416")
    return b


def p05_shame_bed():
    b = garret(True, False, 5) + dim(.3)
    b += clock(1060, 230, 40)
    r = R(55)
    for x, y, sc, f in ((120, 160, 1.3, 1), (1450, 140, 1.2, -1), (260, 420, .9, 1), (1480, 420, 1.0, -1), (720, 150, .8, 1)):
        b += f'<g opacity="{r.uniform(.12, .2):.2f}">' + g(head(0, 0, "#c8c4bc", "short") + path("M10 14 Q20 22 28 12", "none", INK, 2), x, y, sc, f) + "</g>"
    # the bed
    bx, by, s = 760, 820, 1.25
    b += rect(bx - 470, by - 260, 22, 260, "#3a2416") + rect(bx + 420, by - 190, 22, 190, "#3a2416") + rect(bx - 460, by - 140, 880, 40, "#3a2416", 6)
    b += rect(bx - 450, by - 190, 860, 60, "#cfc6b2", 12) + ell(bx - 360, by - 210, 80, 28, "#e6dfcf")
    b += lying(UMO, bx + 30, by - 240, s * .95, coat="#cfc6b2", trousers="#cfc6b2", arm=[(40, -20), (24, -70)], arm2=[(30, -10), (10, -60)])
    b += path(f"M{bx-160} {by-250} C{bx-60} {by-300} {bx+300} {by-300} {bx+420} {by-240} L{bx+420} {by-150} L{bx-170} {by-150} Z", "#5a3a40")
    b += ell(bx + 30, by - 262, 66, 60, "#5a3a40")
    b += path(f"M{bx-100} {by-270} C{bx} {by-290} {bx+200} {by-290} {bx+300} {by-262}", "none", "#00000030", 5)
    hx, hy = bx + 30 - 302 * s * .95 + 0, by - 240 - 6 * s * .95
    b += chair(1350, 840, 1.0, "#3a2416", -1) + stub(1340, 750, 1.0)
    return b


def p06_man_and_wall():
    b = vgrad(0, 0, W, H, "#5a5e6a", "#8a8a8c")
    b += stones(0, 40, W, 760, 6, "#7c7a74", 86)
    b += rect(0, 40, W, 16, "#5a5852") + rect(0, 700, W, 200, "#4a4844") + rect(0, 700, W, 10, "#00000040")
    b += rect(0, 0, 300, 900, "#3a3a40") + rect(260, 0, 40, 900, "#2a2a30") + stones(0, 0, 260, 700, 66, "#4a4a50", 70)
    b += glow(900, 380, 600, "#fff0d0", .15)
    b += GENT(900, 860, 1.6, 1, n=2, tilt=24, arm=[(6, 64), (10, 116)], arm2=[(-4, 64), (4, 116)]) + ell(920, 860, 120, 14, "#000", op(.25))
    b += g(rect(-26, -10, 52, 54, "#12121a", 4) + ell(0, -10, 44, 9, "#12121a"), 900 - 4 * 1.6, 860 - (262 - 120) * 1.6, 1.0)
    b += UMO(330, 800, .85, 1, coat="#5a4a50", arm=[(30, 60), (-10, 76)], arm2=[(20, 60), (36, 70)]) + face(330, 800, .85, 1, "smirk")
    b += path("M1300 720 q40 -20 90 0 q40 20 80 0", "none", "#00000030", 4)
    return b


def mouse(x, y, s=1.0, flip=1):
    b = path("M-120 -10 C-200 0 -260 30 -330 10 C-380 -6 -400 30 -440 60", "none", "#b8a8a0", 10)
    b += ell(0, -110, 120, 110, "#8a8684") + ell(30, -80, 70, 80, "#b0aaa4")
    b += ell(90, -230, 70, 60, "#8a8684") + path("M140 -250 L210 -218 L150 -196 Z", "#8a8684") + circ(212, -218, 9, "#3a2a2a")
    b += circ(60, -300, 44, "#8a8684") + circ(60, -300, 30, "#d8a0a0") + circ(118, -288, 30, "#8a8684") + circ(118, -288, 19, "#d8a0a0")
    b += circ(150, -238, 9, INK) + circ(153, -241, 3, "#fff")
    b += path("M150 -228 Q132 -224 120 -232", "none", "#3a3434", 3)
    b += "".join(line(200, -218, 270, -238 + k * 16, "#3a3434", 1.5) for k in range(3))
    b += ell(120, -150, 22, 14, "#d8a8a0") + ell(110, -118, 22, 14, "#d8a8a0")
    b += ell(-30, -4, 50, 14, "#d8a8a0") + ell(60, -4, 40, 12, "#d8a8a0")
    return g(b, x, y, s, flip)


def p07_mouse_hole():
    fy = 520
    b = wall("#6a6448", "#5e583e", "#3a2818", fy) + rect(0, fy, W, H - fy, "#2a1a10")
    b += rect(0, fy - 100, W, 100, "#4a3424") + rect(0, fy - 104, W, 10, "#5a4030")
    b += path(f"M240 {fy} L240 {fy-60} Q300 {fy-120} 360 {fy-60} L360 {fy} Z", "#0c0806")
    # floor section: boards, then the hollow under them
    b += rect(0, fy, W, 34, "#7a5434") + "".join(line(x, fy, x, fy + 34, "#4a3020", 3) for x in range(0, W, 230))
    b += rect(0, fy + 34, W, 8, "#3a2416")
    b += path(f"M0 {fy+42} L1600 {fy+42} L1600 900 L0 900 Z", "#1a120c")
    for x in (120, 520, 1480):
        b += rect(x, fy + 42, 60, 360, "#4a3020") + line(x + 30, fy + 60, x + 30, 900, "#3a2416", 3)
    b += path(f"M180 {fy+42} L520 {fy+42} L520 900 L180 900 Z", "#140e0a")
    b += path(f"M300 {fy} L300 {fy+42}", "none", "#0c0806", 0) + rect(250, fy, 100, 44, "#0c0806")
    # the lair under the floor
    lx = 860
    b += path(f"M580 {fy+42} L1480 {fy+42} L1480 860 C1300 880 800 880 580 860 Z", "#241810")
    b += glow(lx + 120, fy + 220, 420, "#ffc060", .5)
    b += rect(580, 830, 900, 70, "#3a2818") + "".join(ell(R(k).uniform(620, 1440), R(k + 50).uniform(845, 880), R(k).uniform(6, 14), 5, "#c8a060") for k in range(30))
    b += stub(lx + 120, 836, 1.6)
    b += ell(1200, 830, 110, 24, "#6a4a3a") + ell(1200, 820, 90, 18, "#8a6a52") + path("M1120 822 q40 -22 90 -6 q40 10 70 -4", "none", "#5a3a2a", 4)
    b += path("M680 836 L760 806 L770 836 Z", "#e0c060") + path("M690 830 L752 810", "none", "#c8a040", 3)
    b += g(rect(-20, -40, 40, 40, "#9a9aa6", 6) + ell(0, -40, 20, 6, "#b8b8c4"), 1360, 840, 1)
    # the brooding mouse in the lair, and the great mouse at the hole
    b += g(mouse(0, 0, 1, -1), 1000, 836, .45)
    b += mouse(560, fy, .78, 1)
    b += dim(.18)
    return b


def p08_gentlemen_jeer():
    b = drawing_room(8, warm=True) + dim(.35, "#1a1020") + glow(900, 300, 700, "#ffc873", .22)
    b += UMO(270, 840, 1.35, 1, coat="#5a4a50", arm=[(16, 60), (30, 106)], arm2=[(-10, 60), (-2, 106)]) + face(270, 840, 1.35, 1, "angry")
    b += circ(270 + 30 * 1.35, 840 - (262 - 106) * 1.35, 13, SKIN2)
    xs = ((700, 820, 1.15, 0, "point"), (900, 800, 1.05, 1, "laugh"), (1080, 830, 1.2, 2, "lapel"), (1260, 800, 1.05, 3, "point"), (1430, 830, 1.15, 4, "laugh"))
    for x, y, s, n, pose in xs:
        arm = {"point": [(40, 30), (96, 20)], "laugh": [(20, 50), (30, 70)], "lapel": [(24, 46), (6, 40)]}[pose]
        arm2 = [(-10, 60), (8, 70)] if pose == "laugh" else None
        b += GENT(x, y, s, -1, n=n, arm=arm, arm2=arm2) + top_hat(x, y, s, -1) + face(x, y, s, -1, "laugh", tall=.98 + .03 * (n % 3))
    return b


def p09_twice_two():
    b = vgrad(0, 0, W, H, "#2a2a44", "#7a5a60") + glow(1300, 560, 500, "#e8a060", .3)
    b += rect(0, 700, W, 200, "#3a3638") + rect(0, 700, W, 10, "#00000040")
    b += stones(380, 90, 1220, 700, 9, "#6e6c6a", 80) + rect(370, 80, 860, 16, "#4e4c4a") + rect(360, 690, 880, 18, "#4e4c4a")
    ch = "#eceae0"
    marks = ""
    xs = [480, 510, 600, 630, 760, 790, 820, 850]
    for x in xs:
        marks += line(x, 250, x - 4, 400, ch, 9)
    marks += line(540, 325, 570, 325, ch, 8) + line(555, 305, 555, 345, ch, 8) + line(670, 310, 720, 310, ch, 8) + line(670, 340, 720, 340, ch, 8)
    marks += line(880, 320, 900, 330, ch, 0)
    b += f'<g opacity=".88">{marks}</g>' + path("M940 280 C960 300 960 340 940 380", "none", ch, 0)
    for i, x in enumerate((1150, 1320, 1470)):
        s = 1.0 + .05 * i
        b += GENT(x, 820, s, -1, n=i + 1, arm=[(30, 60), (-14, 72)], arm2=[(20, 60), (40, 66)]) + top_hat(x, 820, s, -1) + face(x, 820, s, -1, "smirk", tall=.98 + .03 * ((i + 1) % 3))
    b += UMO(700, 860, 1.4, 1, coat="#5a4a50", arm=[(24, -40), (40, -110)], arm2=[(-10, 60), (-6, 108)]) + face(700, 860, 1.4, 1, "angry")
    b += circ(700 + 40 * 1.4, 860 - (262 + 110) * 1.4, 15, SKIN2)
    return b


def p10_toothache():
    b = wall("#6e6048", "#625440", "#33241a", 650) + glow(560, 400, 600, "#ffc873", .35)
    b += table_(380, 640, 300) + candle(380, 640, 1.0) + rect(250, 630, 60, 10, "#e8e0cc")
    # the ajar door to the next room
    dx = 1080
    b += rect(dx - 20, 140, 400, 530, "#3a2416") + rect(dx, 160, 360, 510, "#2a1c16") + glow(dx + 220, 420, 320, "#ffc873", .4)
    b += rect(dx + 40, 380, 300, 120, "#cfc6b2", 10) + rect(dx + 40, 470, 300, 30, "#3a2416")
    b += LADY(dx + 170, 560, .8, -1, n=2, sit=True, arm=[(20, 40), (40, 0)]) + child(dx + 300, 560, .9, -1, hair="#6a4a2c", arm=[(20, 40), (30, 70)])
    b += rect(dx + 30, 440, 320, 60, "#6a4a5a", 10)
    b += face(dx + 170, 560, .8, -1, "angry", sit=False) * 0
    b += path(f"M{dx} 160 L{dx+170} 200 L{dx+170} 690 L{dx} 670 Z", "#5a3a24") + circ(dx + 150, 430, 9, GOLD)
    b += lamp(dx + 280, 380, .4, "#b8803a", halo=False)
    # the narrator, bandaged, groaning
    x, y, s = 720, 860, 1.4
    b += UMO(x, y, s, 1, coat="#e4dccb", trousers="#d6cdb8", arm=[(34, 30), (28, -26)], arm2=[(-10, 60), (0, 106)]) + face(x, y, s, 1, "groan")
    hx, hy = x + 6 * s, y - 302 * s
    b += ell(hx, hy + 6 * s, 34 * s, 40 * s, "none", f'stroke="#f4f0e6" stroke-width="{14*s:.0f}" opacity=".95"')
    b += path(f"M{hx-6*s} {hy-40*s} l-14 -30 l24 12 l10 -30 l8 34 Z", "#f4f0e6")
    for k in range(3):
        mx, my = hx + 60 * s + k * 34, hy + 10 - k * 30
        b += path(f"M{mx} {my} q10 -12 20 0 t20 0 t20 0", "none", "#f0e8d0", 4, op(.8 - k * .2))
    return b


def p11_armchair_dust():
    b = wall("#5a5440", "#504a38", "#2e2218", 650) + dim(.25)
    b += window(1120, 120, 280, 340, ("#c8c0a0", "#e8dcb8"), rain=False, seed=11, curtain="#4a3a34", garden=False)
    b += path("M1120 160 L1400 160 L900 900 L240 900 Z", "#ffe8b0", e=op(.16))
    r = R(111)
    for _ in range(90):
        t = r.random()
        yy = 160 + t * 740
        xl, xr = 1120 + (240 - 1120) * t, 1400 + (900 - 1400) * t
        b += circ(r.uniform(xl, xr), yy, r.uniform(1.5, 4), "#fff4d0", op(f"{r.uniform(.3, .8):.2f}"))
    b += cobweb(0, 0, 220, 1, 1) + cobweb(W, 0, 180, -1, 1) + cobweb(0, 650, 120, 1, -1, .3)
    b += armchair(520, 840, 1.3, "#5a3a34")
    b += UMO(540, 830, 1.3, 1, sit=True, coat="#6a5a54", tilt=14, arm=[(40, 60), (90, 96)], arm2=[(30, 70), (70, 100)])
    b += arm_front(520, 840, 1.3, "#5a3a34")
    b += table_(1000, 700, 160) + stub(980, 700, 1.0, False) + path("M972 684 q-6 -20 4 -34 q-10 -14 2 -30", "none", "#c8c0b0", 2, op(.5))
    b += g(rect(-60, -24, 120, 24, "#6a3a2c", 3) + rect(-54, -46, 108, 22, "#3a4a5a", 3) + rect(-62, -66, 116, 20, "#5a5a3a", 3) + rect(-60, -70, 116, 6, "#d8d0c0", 2, op(.5)), 1300, 860)
    b += bookshelf(170, 720) + rect(80, 300, 180, 6, "#d8d0c0", 0, op(.4))
    return b


def p12_cobweb_laziness():
    b = wall("#8a7c56", "#7e704c", "#3e2a1c", 650)
    b += window(1150, 110, 300, 360, ("#d8d0a8", "#f0e6c4"), rain=False, seed=12, curtain="#7a5a3a", garden=False)
    b += path("M1150 150 L1450 150 L1100 900 L500 900 Z", "#fff0c0", e=op(.18)) + glow(1300, 300, 500, "#fff0c0", .3)
    b += cobweb(0, 0, 200, 1, 1)
    b += sofa(620, 830, 640, "#6a4a3a")
    sx, sy, s = 900, 700, 1.15
    b += lying(UMO, sx, sy, s, coat="#7a6a5a", arm=[(60, 20), (130, -10)], arm2=[(40, 10), (60, 40)])
    b += path(f"M{sx-170} {sy-40} C{sx-80} {sy-70} {sx+20} {sy-60} {sx+30} {sy-30} L{sx+30} {sy+20} L{sx-170} {sy+20} Z", "#8a3a34")
    b += "".join(line(sx - 160 + k * 40, sy - 52 + (k % 2) * 4, sx - 160 + k * 40, sy + 20, "#e8c890", 4, op(.5)) for k in range(5))
    b += glass(sx - 268 * s - 2, sy - 130 * s + 6, 1.3)
    b += table_(1050, 720, 180) + bottle(1020, 720) + glass(1090, 720, 1.0)
    b += chair(1380, 860, 1.1, "#4a2e1c", -1)
    b += g(rect(-120, -230, 240, 180, GOLD, 4) + rect(-108, -218, 216, 156, "#5a6a58") + ell(-30, -120, 60, 40, "#7a8a6a") + rect(-108, -100, 216, 38, "#4a5a40") + circ(50, -180, 22, "#e8d8a0"), 1360, 760, 1, 1, 'transform="rotate(-6)"' * 0)
    b += rect(0, 0, W, H, "#e8c890", 0, op(.06))
    return b


def p13_toast_to_picture():
    b = wall("#7a4a3a", "#6e4234", "#3a2418", 660) + glow(800, 200, 800, "#ffc873", .3)
    for x, y, w, h in ((80, 160, 200, 160), (300, 200, 140, 180), (80, 360, 180, 140)):
        b += frame(x, y, w, h, "#5a5040")
    px, py, pw, ph = 640, 110, 720, 470
    b += rect(px - 26, py - 26, pw + 52, ph + 52, GOLD, 6) + rect(px - 12, py - 12, pw + 24, ph + 24, "#8a6a2a") + vgrad(px, py, pw, ph, "#3a3a30", "#5a4a30")
    b += glow(px + 520, py + 140, 220, "#e8c070", .5) + hill(0, "#2a2a20", 13, 30, pw, ph).replace('<path d="M', '<path transform="translate(640 400) scale(1 .4)" d="M', 1)
    b += tree(px + 140, py + 400, 260, "#1c1810", ("#2a3020", "#343a28", "#22281a"), 3)
    for k, xx in enumerate((px + 330, px + 380, px + 430)):
        b += g(man(0, 0, 1, 1 if k % 2 else -1, coat=["#5a2a20", "#3a4a5a", "#6a5a3a"][k], hair="#2a2018"), xx, py + 420, .22)
    b += rect(px - 40, py + ph + 40, pw + 80, 10, "#2a1810") + glow(px + pw / 2, py - 20, 260, "#ffe0a0", .3) + rect(px + pw / 2 - 60, py - 46, 120, 14, "#b58a42", 4)
    b += UMO(480, 860, 1.45, 1, coat="#5a4a50", arm=[(30, -10), (60, -60)]) + glass(480 + 60 * 1.45, 860 - (262 + 60) * 1.45 + 10, 1.5) + face(480, 860, 1.45, 1, "smirk")
    b += GENT(1180, 840, 1.15, -1, n=1, arm=[(26, 50), (6, 40)]) + face(1180, 840, 1.15, -1, "smirk", tall=1.01)
    b += GENT(1340, 850, 1.2, -1, n=2, arm=[(30, 60), (20, 110)]) + top_hat(1340, 850, 1.2, -1)
    b += LADY(1470, 860, 1.1, -1, n=1, arm=[(30, 40), (40, 20)])
    b += GENT(250, 880, 1.25, 1, n=3, arm=[(40, 40), (70, 10)]) + top_hat(250, 880, 1.25, 1, dy=-344) + face(250, 880, 1.25, 1, "laugh", tall=.98)
    return b


def p14_golden_age_dream():
    b = rect(0, 0, W, H, "#1a1218")
    wx, wy, ww, wh = 520, 90, 960, 620
    gold = vgrad(wx, wy, ww, wh, "#f8d890", "#f0a850", "#c8783a")
    gold += glow(wx + ww * .55, wy + 330, 420, "#fff4c0", .9)
    gold += hill(wy + 440, "#d89848", 14, 20)
    # the crystal hall
    cx, cy = wx + 480, wy + 420
    gold += rect(cx - 260, cy - 140, 520, 140, "#f8ecc8", 0, op(.85)) + path(f"M{cx-280} {cy-140} Q{cx} {cy-360} {cx+280} {cy-140} Z", "#e8f4f8", e=op(.75))
    gold += "".join(line(cx - 260 + k * 52, cy - 140, cx - 260 + k * 52, cy, "#c8a050", 3) for k in range(11))
    gold += "".join(path(f"M{cx-280+k*56} {cy-140} Q{cx-140+k*28} {cy-330 + abs(k-5)*12} {cx} {cy-340}", "none", "#c8a050", 2) for k in range(11))
    for dx in (-400, 400):
        gold += rect(cx + dx - 50, cy - 160, 100, 160, "#f0dcb0") + path(f"M{cx+dx-60} {cy-160} Q{cx+dx} {cy-260} {cx+dx+60} {cy-160} Z", "#e8b860") + rect(cx + dx - 6, cy - 290, 12, 40, GOLD)
    gold += rect(wx, wy + 500, ww, 120, "#c89048")
    gold += "".join(rect(wx + 80 + k * 180, wy + 520, 140, 14, "#f8ecd8", 4) for k in range(5))
    fx = wx + 480
    gold += ell(fx, wy + 590, 80, 14, "#a8c8d8") + rect(fx - 6, wy + 520, 12, 70, "#e8d8b0") + path(f"M{fx} {wy+520} Q{fx-50} {wy+480} {fx-70} {wy+580} M{fx} {wy+520} Q{fx+50} {wy+480} {fx+70} {wy+580}", "none", "#e8f4ff", 4, op(.8))
    r = R(140)
    for k in range(16):
        x = wx + r.uniform(40, ww - 40)
        if abs(x - fx) < 90:
            continue
        y = wy + r.uniform(560, 610)
        gold += (LADY(x, y, .16, 1 if k % 2 else -1, n=k, arm=[(20, -30), (30, -70)]) if k % 2 else CLK(x, y, .16, -1, n=k, arm=[(20, -30), (36, -70)]))
    for k in range(8):
        gold += circ(wx + r.uniform(0, ww), wy + r.uniform(40, 250), r.uniform(2, 4), "#fff8e0", op(.7))
    i = _id()
    b += f'<defs><clipPath id="{i}"><rect x="{wx}" y="{wy}" width="{ww}" height="{wh}"/></clipPath></defs><g clip-path="url(#{i})">{gold}</g>'
    b += glow(wx + ww / 2, wy + wh / 2, 900, "#ffc873", .25)
    b += rect(wx - 30, wy - 30, ww + 60, 30, "#2a1a14") + rect(wx - 30, wy + wh, ww + 60, 40, "#3a2618") + rect(wx - 30, wy - 30, 30, wh + 70, "#2a1a14") + rect(wx + ww, wy - 30, 30, wh + 70, "#2a1a14")
    b += line(wx + ww / 2, wy, wx + ww / 2, wy + wh, "#2a1a14", 16) + line(wx, wy + wh * .38, wx + ww, wy + wh * .38, "#2a1a14", 12)
    b += path(f"M{wx-40} 40 L{wx+90} 40 C{wx+60} 300 {wx+20} 500 {wx+70} 820 L{wx-40} 820 Z", "#3a1e24")
    b += rect(0, 760, W, 140, "#120c10")
    b += UMO(300, 900, 1.7, 1, coat="#3a3036", trousers="#1a1418", arm=[(30, 60), (60, 90)], arm2=[(-6, 64), (4, 116)]) + face(300, 900, 1.7, 1, "smirk")
    b += rect(0, 0, W, H, "#1a1218", 0, op(.0))
    return b


def p15_lecturer_tables():
    b = wall("#6a6a5c", "#5e5e50", "#3a2c22", 640) + glow(500, 300, 600, "#fff0d0", .2)
    bx, by, bw, bh = 140, 110, 640, 400
    b += rect(bx - 16, by - 16, bw + 32, bh + 32, "#4a2e1c", 4) + rect(bx, by, bw, bh, "#2a3430") + rect(bx - 10, by + bh + 14, bw + 20, 12, "#4a2e1c")
    r = R(150)
    for c in range(5):
        x0 = bx + 30 + c * 124
        b += line(x0 + 106, by + 20, x0 + 106, by + bh - 20, "#d8d8cc", 2, op(.5))
        for k in range(8):
            n = r.randint(1, 6)
            y = by + 34 + k * 44
            b += "".join(line(x0 + 6 + j * 12, y, x0 + 4 + j * 12, y + 26, "#e8e8dc", 4, op(.85)) for j in range(n))
            if n == 5:
                b += line(x0, y + 20, x0 + 64, y + 4, "#e8e8dc", 3, op(.85))
    b += GENT(880, 830, 1.3, -1, n=1, arm=[(40, 10), (80, -40)]) + line(880 - 80 * 1.3, 830 - (262 + 40) * 1.3, 700, 330, "#6a4a2a", 7) + face(880, 830, 1.3, -1, "smirk", tall=1.01)
    b += rect(940, 620, 140, 16, "#4a2e1c") + rect(960, 636, 100, 200, "#3a2216")
    rows = ((1140, 700, .75), (1400, 700, .75), (1090, 800, .9), (1380, 800, .9))
    for i, (x, y, s) in enumerate(rows[:2]):
        b += rect(x - 70, y - 100 * s, 180, 10, "#3a2216")
        b += GENT(x, y, s, -1, n=i + 2, sit=True, seat="#3a2216", arm=[(30, 60), (-14, 72)], arm2=[(20, 60), (40, 66)])
    b += rect(980, 720, 620, 20, "#4a2e1c")
    b += UMO(1270, 900, 1.2, -1, coat="#5a4a50", arm=[(20, -50), (30, -120)]) + face(1270, 900, 1.2, -1, "angry")
    for i, (x, y, s) in enumerate(rows[2:]):
        if i == 1:
            x = 1500
        b += GENT(x, y + 80, s * 1.15, -1, n=i, sit=True, seat="#3a2216", arm=[(30, 60), (-14, 72)], arm2=[(20, 60), (40, 66)])
    b += rect(960, 840, 640, 20, "#4a2e1c")
    return b


PIC = {
    "01_garret_fog": p01_garret_fog,
    "02_petitioner": p02_petitioner,
    "03_empty_chairs": p03_empty_chairs,
    "04_insect_shadow": p04_insect_shadow,
    "05_shame_bed": p05_shame_bed,
    "06_man_and_wall": p06_man_and_wall,
    "07_mouse_hole": p07_mouse_hole,
    "08_gentlemen_jeer": p08_gentlemen_jeer,
    "09_twice_two": p09_twice_two,
    "10_toothache": p10_toothache,
    "11_armchair_dust": p11_armchair_dust,
    "12_cobweb_laziness": p12_cobweb_laziness,
    "13_toast_to_picture": p13_toast_to_picture,
    "14_golden_age_dream": p14_golden_age_dream,
    "15_lecturer_tables": p15_lecturer_tables,
}

#!/usr/bin/env python3
"""Illustrations 31-45 of Notes from Underground (Part Two: the street, the office, the officer, Simonov, the school, the mirror). PIC = {name: function -> SVG body}."""
from art_common import *
from artlib import _id


# ---------------------------------------------------------------- small helpers of this module
def figtop(s=1.0, tall=1.0, sit=False):
    """local y of the shoulders of a man() figure"""
    return (-100 if sit else -140 * tall) - 122 * tall


def collar_up(x, y, s=1.0, flip=1, col="#2a2428", tall=1.0, sit=False):
    """a raised coat collar around the neck of a man() figure"""
    sh = figtop(s, tall, sit)
    return g(path(f"M-30 {sh+14} C-34 {sh-14} -26 {sh-30} -14 {sh-34} L-6 {sh-8} L14 {sh-6} L22 {sh-26} C30 {sh-20} 34 {sh-4} 32 {sh+16} Z", col), x, y, s, flip)


def fur_collar(x, y, s=1.0, flip=1, tall=1.0):
    sh = figtop(s, tall) + 16
    return g(path(f"M-36 {sh+20} C-40 {sh-10} -22 {sh-26} -4 {sh-16} C8 {sh-10} 20 {sh-12} 30 {sh-22} C40 {sh-6} 40 {sh+14} 34 {sh+30} C10 {sh+10} -10 {sh+14} -36 {sh+20} Z", "#5a3e28")
             + path(f"M-30 {sh+8} q10 -6 18 -2 M4 {sh-4} q10 -6 18 -2", "none", "#7a5a3c", 4), x, y, s, flip)


def face_mark(x, y, s=1.0, flip=1, tall=1.0, sit=False, kind="smirk", col="#6a3a30"):
    """a little expression on a man() head: smirk, frown, open (crying out), pock (pock marks and brows), tear"""
    sh = figtop(s, tall, sit)
    hx, hy = 6, sh - 40
    if kind == "smirk":
        b = path(f"M{hx+8} {hy+17} Q{hx+16} {hy+22} {hx+24} {hy+14}", "none", col, 3)
    elif kind == "frown":
        b = path(f"M{hx+10} {hy+20} Q{hx+16} {hy+15} {hx+23} {hy+19}", "none", col, 3) + path(f"M{hx+6} {hy-12} L{hx+19} {hy-8}", "none", "#2a1e1a", 3)
    elif kind == "open":
        b = ell(hx + 17, hy + 18, 5, 6, "#4a2020") + path(f"M{hx+5} {hy-11} L{hx+18} {hy-13}", "none", "#2a1e1a", 3)
    elif kind == "pock":
        r = R(int(x) + 7)
        b = "".join(circ(hx + r.uniform(-12, 20), hy + r.uniform(-2, 20), r.uniform(1.6, 2.8), "#b47a62") for _ in range(16))
        b += path(f"M{hx+2} {hy-12} L{hx+22} {hy-8}", "none", "#1c1410", 5) + path(f"M{hx-6} {hy+12} C{hx} {hy+32} {hx+18} {hy+30} {hx+26} {hy+16}", "none", "#3a2c28", 6, op(.55))
        b += path(f"M{hx+9} {hy+20} L{hx+22} {hy+18}", "none", col, 3)
    elif kind == "tear":
        b = path(f"M{hx+12} {hy+4} q-3 8 0 12 q3 -4 0 -12 Z", "#bfe0f4") + path(f"M{hx+10} {hy+19} Q{hx+16} {hy+15} {hx+23} {hy+19}", "none", col, 3)
    else:
        b = ""
    return g(b, x, y, s, flip)


def shine(x, y, s=1.0, flip=1, tall=1.0, sit=False):
    """glossy worn streaks on a coat"""
    sh = figtop(s, tall, sit)
    return g(path(f"M-18 {sh+30} Q-10 {sh+70} -16 {sh+112}", "none", "#c8d0d8", 5, op(.45)) + path(f"M18 {sh+20} Q26 {sh+60} 22 {sh+100}", "none", "#c8d0d8", 4, op(.35)), x, y, s, flip)


def hat_in_hand(x, y, s=1.0):
    return g(ell(0, 0, 30, 9, "#1c1c22") + rect(-20, -2, 40, 36, "#1c1c22", 6), x, y, s)


def shadow_fig(fig, o=.55, blur=6):
    i = _id()
    return (f'<defs><filter id="{i}" x="-20%" y="-20%" width="140%" height="140%"><feColorMatrix type="matrix" values="0 0 0 0 .06  0 0 0 0 .04  0 0 0 0 .05  0 0 0 1 0"/>'
            f'<feGaussianBlur stdDeviation="{blur}"/></filter></defs><g filter="url(#{i})" opacity="{o}">{fig}</g>')


def clipped(inner, x, y, w, h, rx=0):
    i = _id()
    return f'<defs><clipPath id="{i}"><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}"/></clipPath></defs><g clip-path="url(#{i})">{inner}</g>'


def wall_clock(x, y, s=1.0, t=(10, 2)):
    b = rect(-46, -70, 92, 250, "#4a2e1c", 8) + path("M-46 -70 L0 -110 L46 -70 Z", "#3a2216") + circ(0, -18, 38, "#e8dcc0") + circ(0, -18, 38, "none", 'stroke="#8a6a2a" stroke-width="5"')
    b += "".join(circ(30 * math.sin(k * math.pi / 6), -18 - 30 * math.cos(k * math.pi / 6), 2.5, INK) for k in range(12))
    hh, mm = t
    b += line(0, -18, 18 * math.sin(hh * math.pi / 6), -18 - 18 * math.cos(hh * math.pi / 6), INK, 5) + line(0, -18, 28 * math.sin(mm * math.pi / 6), -18 - 28 * math.cos(mm * math.pi / 6), INK, 3)
    b += rect(-28, 34, 56, 130, "#2a1a10", 4) + line(0, 40, 10, 140, "#b58a42", 3) + circ(10, 146, 12, GOLD)
    return g(b, x, y, s)


def paper_ball(x, y, s=1.0, rot=0):
    b = path("M-16 0 C-22 -12 -12 -24 0 -22 C14 -26 22 -12 18 -2 C20 8 6 12 -4 10 C-14 12 -18 6 -16 0 Z", "#e8e0cc") + path("M-8 -14 L4 -4 L-2 6 M6 -18 L10 -6", "none", "#b8ac90", 2)
    return f'<g transform="translate({x:.0f} {y:.0f}) rotate({rot}) scale({s:.3f})">{b}</g>'


def book(x, y, w=90, h=22, col="#7a2c34", rot=0):
    return f'<g transform="translate({x:.0f} {y:.0f}) rotate({rot})">' + rect(-w / 2, -h, w, h, col, 3) + rect(-w / 2 + 4, -h + 4, w - 8, h - 8, "#e8dcc0", 1) + rect(-w / 2, -h, 8, h, col) + "</g>"


def books_pile(x, y, n=5, seed=1):
    r = R(seed)
    b, yy = "", y
    for k in range(n):
        w = r.uniform(80, 120)
        b += book(x + r.uniform(-10, 10), yy, w, r.uniform(16, 24), r.choice(["#7a2c34", "#3a4a6a", "#5a5a3a", "#8a6a3a", "#4a3a5a"]), r.uniform(-4, 4))
        yy -= 20
    return b


def tin_tea(x, y, s=1.0):
    b = path("M-30 0 L-26 -50 C-20 -62 20 -62 26 -50 L30 0 Z", "#8a8e94") + path("M26 -40 L54 -58 L50 -52 L28 -30", "#8a8e94") + path("M-28 -40 q-26 6 -2 30", "none", "#6a6e74", 6) + ell(0, -60, 18, 5, "#a8acb2") + circ(0, -66, 5, "#6a6e74")
    b += rect(60, -36, 36, 36, "#8a8e94", 3) + path("M96 -30 q14 4 0 22", "none", "#6a6e74", 5) + ell(78, -36, 18, 4, "#4a3018")
    return g(b, x, y, s)


def bread(x, y, s=1.0):
    return g(path("M-46 0 C-50 -26 -20 -38 10 -34 L10 0 Z", "#b07a3e") + path("M10 -34 L16 -30 L12 -18 L18 -10 L12 0 L10 0 Z", "#e8d0a0") + ell(30, -4, 9, 5, "#c89a5a"), x, y, s)


def cab(x, y, s=1.0, flip=1, horse_col="#3a2a22", body="#2a2620", driver="#3a3e48"):
    """a winter cab (sledge) with a hunched bearded driver; horse in front (to the right)"""
    b = horse(300, 0, .82, 1, horse_col)
    b += line(110, -120, 230, -150, "#1c1814", 7) + path("M150 -180 Q220 -300 290 -190", "none", "#1c1814", 8)
    b += path("M-200 -24 L120 -24 C150 -24 170 -40 176 -70", "none", "#1c1814", 8)
    b += path("M-190 -40 L-200 -170 C-200 -190 -180 -196 -160 -190 L-150 -120 L60 -110 L110 -150 L120 -40 Z", body) + path("M-186 -150 L-150 -150", "none", "#4a443a", 6)
    b += man(40, -60, .78, 1, coat=driver, trousers="#2a2a30", hair="#2a2018", beard=("#3a2a20", 54), sit=True, tilt=8, arm=[(40, 60), (90, 60)])
    b += g(rect(-22, -34, 52, 34, "#1c1c22", 8) + ell(4, 0, 34, 8, "#1c1c22"), 52, -286, .78)
    b += path("M100 -150 L250 -140", "none", "#1c1814", 3)
    return g(b, x, y, s, flip)


def sleigh(x, y, s=1.0, flip=1, body="#5a2430", horse_col="#4a3226", fur="#6a5a48", n=0):
    """an elegant sleigh with a passenger (lady or gentleman) and a coachman"""
    b = horse(330, 0, .82, 1, horse_col) + line(120, -110, 250, -150, "#1c1814", 7) + path("M-200 -24 L130 -24 C160 -24 180 -46 180 -76", "none", GOLD, 7)
    b += (LADY(-60, -70, .8, 1, n=n, sit=True) if n % 2 == 0 else GENT(-60, -70, .8, 1, n=n, sit=True)) + (top_hat(-60, -70, .8, 1, -290) if n % 2 else "")
    b += path("M-200 -40 C-220 -120 -200 -180 -160 -190 L-130 -110 L60 -110 C100 -130 120 -170 130 -180 L130 -40 Z", body) + path("M-170 -110 L80 -110", "none", fur, 22)
    b += man(70, -110, .75, 1, coat="#2a3040", hair="#2a2018", beard=("#3a2a20", 50), sit=True, arm=[(40, 60), (90, 50)]) + g(rect(-20, -40, 50, 40, "#1c1c22", 8) + ell(4, 0, 34, 8, "#1c1c22"), 78, -326, .75)
    return g(b, x, y, s, flip)


def slush(seed, y0, y1, n=40, col="#5a5448"):
    r = R(seed)
    return "".join(ell(r.uniform(0, W), r.uniform(y0, y1), r.uniform(40, 130), r.uniform(6, 16), r.choice([col, "#7a7468", "#d8d4cc"]), op(f"{r.uniform(.3, .7):.2f}")) for _ in range(n))


def wet_snow(seed, n=160, o=.75):
    r = R(seed)
    out = ""
    for _ in range(n):
        a, c = r.uniform(0, W + 80), r.uniform(0, H)
        rr = r.uniform(3, 7)
        out += ell(a, c, rr, rr * 1.25, "#f4f2ec", op(f"{r.uniform(.35, o):.2f}"))
        if r.random() < .4:
            out += line(a + 4, c - 18, a, c - 2, "#f4f2ec", 2, op(".25"))
    return out


def um_room(light="day", wx=1020, wy=110, ww=330, wh=380, snow=True, seed=11):
    """the narrator's room: sallow peeling wallpaper, bare boards; light = day / night / morning"""
    wallc, stripe = ("#8a805c", "#7a704e") if light != "night" else ("#4a4636", "#403c2e")
    b = wall(wallc, stripe, "#2e2018", 660)
    r = R(seed)
    for _ in range(7):
        px, py = r.uniform(60, W - 120), r.uniform(60, 520)
        b += path(f"M{px:.0f} {py:.0f} l{r.uniform(30, 70):.0f} {r.uniform(-6, 10):.0f} l{r.uniform(-10, 14):.0f} {r.uniform(24, 50):.0f} l{r.uniform(-60, -30):.0f} {r.uniform(-4, 8):.0f} Z", "#00000018" if light == "night" else "#a8a07c")
        b += path(f"M{px+6:.0f} {py+46:.0f} q20 14 50 4", "none", "#5a5038", 2, op(.4))
    sky = {"day": ("#8a96a6", "#c4c8cc"), "night": ("#0e1226", "#242c4a"), "morning": ("#9aacbe", "#d6dce0")}[light]
    b += window(wx, wy, ww, wh, sky, rain=False, seed=seed, curtain="#5a4a3a", garden=False)
    b += rect(wx, wy + wh - 50, ww, 50, "#c8ccd0" if light != "night" else "#5a6070") + path(f"M{wx} {wy+wh-50} Q{wx+ww*.3:.0f} {wy+wh-66:.0f} {wx+ww*.6:.0f} {wy+wh-52:.0f} T{wx+ww} {wy+wh-58}", "#d8dce0" if light != "night" else "#6a7080")
    if snow:
        b += clipped(snowfall(seed, 70, .9, wx, wx + ww, wy, wy + wh) + "".join(line(a, wy + 20, a - 8, wy + wh - 40, "#e8eef6", 2, op(".25")) for a in range(int(wx) + 30, int(wx + ww), 46)), wx, wy, ww, wh)
    return b


def desk_unit(x, y, s=1.0, flip=1, who=None, write=True):
    """a clerk seated at a sloping office desk in front of him (side view). who = a function like CLK; facing right by default."""
    hand_ = (96, -150)
    fig = who(0, 0, 1, 1, sit=True, seat="#3a2216", arm=[(46, 66), (hand_[0], hand_[1] + 222)]) if who else ""
    d = rect(60, -150, 190, 14, "#4a2e1c", 3) + path("M60 -150 L250 -170 L250 -150 Z", "#5a3a24") + rect(66, -136, 176, 70, "#3a2216") + rect(70, -66, 14, 66, "#3a2216") + rect(228, -66, 14, 66, "#3a2216")
    d += path("M92 -162 L200 -174 L204 -160 L96 -150 Z", "#efe6d2") + path("M120 -172 L216 -182 L218 -172 L124 -162 Z", "#e0d4b8")
    d += rect(214, -186, 18, 14, "#1c1c22", 3)
    top = circ(hand_[0], hand_[1], 10, SKIN) + (line(hand_[0] + 2, hand_[1], hand_[0] + 22, hand_[1] - 34, "#e8e0cc", 3) if write else "")
    return g(fig + d + top, x, y, s, flip)


def nevsky(seed, sky=("#6a6680", "#d8b890"), snow=120, wet=False):
    """the Nevsky Prospect seen across: far houses with lit shop windows, the roadway with sleighs, our pavement in front"""
    b = vgrad(0, 0, W, H, *sky) + glow(1300, 360, 500, "#ffcc88", .35)
    r = R(seed)
    x = -30
    cols = ["#9a8a74", "#b0a088", "#8a8a8c", "#a8907a", "#9a9a8a"]
    while x < W:
        w, h = r.uniform(240, 360), r.uniform(330, 430)
        c = r.choice(cols)
        b += rect(x, 560 - h, w, h + 40, c) + rect(x, 560 - h - 14, w, 16, "#00000030") + rect(x - 4, 560 - h - 22, w + 8, 10, "#5a5048")
        for wy in range(int(560 - h) + 30, 420, 66):
            for wx in range(int(x) + 22, int(x + w) - 34, 54):
                lit = r.random() < .45
                b += rect(wx, wy, 26, 40, "#ffd890" if lit else "#4a4a58") + rect(wx - 3, wy - 6, 32, 6, "#00000025")
        for sx in range(int(x) + 16, int(x + w) - 70, 110):
            b += rect(sx, 446, 92, 110, "#3a2a20", 3) + rect(sx + 6, 452, 80, 98, "#ffcf7a") + glow(sx + 46, 500, 90, "#ffd27a", .55)
            for k in range(3):
                b += rect(sx + 12 + k * 24, 520 - r.uniform(10, 40), 16, 40, r.choice(["#7a2c34", "#3a4a6a", "#8a6a3a", "#5a3a5a"]), 3)
            b += line(sx + 46, 452, sx + 46, 550, "#3a2a20", 4)
        b += rect(x + 10, 420, w - 20, 22, r.choice(["#2a3a5a", "#5a2a2a", "#2a4a3a"]), 3)
        x += w + 6
    b += rect(0, 556, W, 120, "#cfccc6") + slush(seed, 570, 670, 30, "#8a8478") + "".join(path(f"M{k} 600 Q{k+300} 612 {k+600} 604", "none", "#9a948a", 4, op(.5)) for k in range(-200, W, 400))
    b += rect(0, 670, W, 16, "#6a665e") + rect(0, 686, W, H - 686, "#bcb8b0") + "".join(line(0, 720 + k * 50, W, 720 + k * 50, "#a8a49c", 3, op(.6)) for k in range(4))
    b += slush(seed + 1, 700, 890, 18, "#8a8478")
    return b


def nevsky_lamps(xs=(120, 1040, 1520), y=700):
    return "".join(lampost(x, y, 1.15, True) for x in xs)


# ---------------------------------------------------------------- the pictures
def p31_snow_street_lamp():
    b = vgrad(0, 0, W, H, "#7a745e", "#c8b88a", "#a8a080")
    b += bldgs(31, 640, "#5c5850", lit="#ffcf7a", night=True, n=9, hmin=360, hmax=560, wd=200)
    b += rect(0, 0, W, 640, "#d8c898", 0, op(.18))
    b += rect(0, 640, W, H - 640, "#4e4a44") + slush(31, 650, 890, 50, "#6a6254") + rect(0, 640, W, 10, "#00000040")
    b += path("M0 760 Q400 744 800 760 T1600 756 L1600 776 Q1200 770 800 778 T0 780 Z", "#3a3630", e=op(.6))
    for x in (230, 860, 1450):
        b += lampost(x, 700, 1.2, True) + glow(x, 330, 160, "#fff0b0", .5)
    b += cab(1120, 720, .85, -1)
    b += hatted(CLK(380, 760, .78, 1, n=1, arm=[(10, 60), (14, 100)]), 380, 760, .78) + collar_up(380, 760, .78, 1, "#3a4254")
    b += LADY(560, 740, .7, -1, n=2, arm=[(10, 50), (20, 60)]) + path("M520 520 L600 520 L608 498 Q560 470 512 498 Z", "#3a3036")
    b += hatted(CLK(1420, 790, .82, -1, n=3), 1420, 790, .82, -1) + collar_up(1420, 790, .82, -1, "#2e3a4a")
    b += glow(760, 600, 420, "#ffd890", .18)
    b += UM(720, 860, 1.4, 1, tilt=16, arm=[(26, 60), (34, 98)], arm2=[(-6, 60), (-10, 100)]) + collar_up(720, 860, 1.4, 1, "#3a2e2a")
    b += g(path("M-40 0 L-90 4 M-30 -10 L-80 -8", "none", "#e8e4dc", 3, op(.5)), 660, 640, 1)
    b += ell(720, 862, 90, 12, "#2a2620", op(.5))
    b += wet_snow(31, 230, .85)
    return b


def p32_office_colleagues():
    b = wall("#9aa08a", "#8a907a", "#3a2c24", 600)
    for x in (140, 640, 1140):
        b += window(x, 70, 250, 330, ("#9aa8bc", "#d4d8dc"), rain=False, seed=x, curtain=None, garden=False) + rect(x, 300, 250, 100, "#d8dcdc", 0, op(.6))
        b += glow(x + 125, 260, 260, "#eef2f6", .25)
    b += rect(560, 430, 160, 100, "#3a2216", 3) + rect(570, 440, 140, 80, "#c8b88a")
    b += path("M1500 120 L1600 80 L1600 600 L1500 600 Z", "#7a806a")
    # back row (smaller)
    for i, x in enumerate((150, 520, 890)):
        b += desk_unit(x, 640, .78, 1, lambda *a, **k: CLK(*a, n=i + 2, **k))
    # front row
    b += desk_unit(120, 880, 1.15, 1, lambda *a, **k: CLK(*a, n=0, coat="#2e3a4a", **k), write=False)
    b += g(head(6, figtop(sit=True) - 40, "#1c1410", "short", beard=("#2a201c", 34)), 120, 880, 1.15)
    b += face_mark(120, 880, 1.15, 1, sit=True, kind="pock")
    b += desk_unit(560, 880, 1.15, 1, lambda *a, **k: CLK(*a, n=1, coat="#3a4a58", **k)) + shine(560, 880, 1.15, 1, sit=True) + face_mark(560, 880, 1.15, 1, sit=True, kind="smirk")
    # the narrator in the corner, facing them, bent over his papers
    b += rect(1180, 600, 420, 300, "#000000", 0, op(.12))
    b += desk_unit(1440, 860, 1.2, -1, lambda *a, **k: UM(*a, tilt=18, **k), write=True)
    b += rect(1480, 520, 60, 80, "#1c1c22", 3)
    b += g(path("M0 0 L18 -30", "none", "#8a96a6", 3, op(.35)), 0, 0)
    return b


def p33_broad_romantic():
    b = wall("#6a5640", "#5e4c38", "#2e2018", 650)
    # window to the embankment at dusk
    wx, wy, ww, wh = 760, 90, 440, 420
    view = vgrad(wx, wy, ww, wh, "#3a3a5a", "#c88a6a", "#e8b87a") + rect(wx, wy + 230, ww, 70, "#6a5a6a") + "".join(rect(wx + k * 60, wy + 190 - (k % 3) * 20, 56, 110, "#5a4a5a") for k in range(8))
    view += "".join(rect(wx + 20 + k * 60, wy + 220 - (k % 3) * 20, 10, 14, "#ffd890") for k in range(7))
    view += rect(wx, wy + 300, ww, 90, "#4a5a7a") + "".join(line(wx + 20 + k * 50, wy + 330 + (k % 2) * 20, wx + 60 + k * 50, wy + 330 + (k % 2) * 20, "#e8b87a", 3, op(.6)) for k in range(8))
    view += rect(wx, wy + 380, ww, 40, "#8a8070") + rect(wx, wy + 372, ww, 10, "#6a6258") + lampost(wx + 330, wy + 380, .5, True)
    b += rect(wx - 14, wy - 14, ww + 28, wh + 28, "#2a1a14", 4) + clipped(view, wx, wy, ww, wh) + rect(wx - 24, wy + wh + 8, ww + 48, 18, "#3a261c")
    for fx, d in ((wx - 16, 1), (wx + ww + 16, -1)):
        b += path(f"M{fx-d*30} {wy-30} L{fx+d*ww*.2:.0f} {wy-30} C{fx+d*ww*.16:.0f} {wy+wh*.4:.0f} {fx+d*8} {wy+wh*.5:.0f} {fx+d*ww*.15:.0f} {wy+wh+50} L{fx-d*34} {wy+wh+50} Z", "#6a2a34")
    b += rect(wx - 62, wy - 44, ww + 124, 18, GOLD, 6) + line(wx + ww / 2, wy, wx + ww / 2, wy + wh, "#2a1a14", 10) + line(wx, wy + wh * .36, wx + ww, wy + wh * .36, "#2a1a14", 8)
    # shelf with Schiller's bust and books
    b += rect(80, 270, 420, 16, "#3a2216") + books_pile(150, 270, 4, 33)
    b += "".join(rect(260 + k * 22, 190, 18, 80, c, 2) for k, c in enumerate(["#7a2c34", "#3a4a6a", "#5a5a3a", "#8a6a3a", "#4a3a5a", "#6a2c2c"]))
    b += rect(420, 230, 60, 40, "#d8d0c0") + path("M410 232 C410 190 490 190 490 232 Z", "#e0d8c8") + rect(440, 150, 20, 46, "#e0d8c8") + ell(450, 130, 26, 32, "#e8e0d0") + path("M424 120 C420 92 482 88 478 124 C470 106 438 104 430 128 Z", "#d0c8b6") + path("M470 128 L484 138 L470 142 Z", "#e8e0d0")
    b += glow(450, 170, 120, "#fff0c0", .25)
    # table with bottle, glasses, candles
    b += table(980, 640, 520, cloth="#e2d8c4") + candle(820, 632, .8) + candle(1150, 632, .8)
    b += path("M1000 632 L1000 560 C1000 540 1012 530 1012 500 L1024 500 C1024 530 1036 540 1036 560 L1036 632 Z", "#2a4a2a") + path("M1080 632 L1074 600 L1094 600 Z", "#e8e0cc", e=op(.8))
    b += books_pile(900, 630, 2, 9)
    b += glow(980, 480, 600, "#ffc873", .3)
    # the romantic: cloak behind, then the man with a raised glass, then a large hat
    gx, gy, gs = 640, 860, 1.5
    b += g(path("M-46 -250 C-110 -160 -140 -60 -150 10 L50 10 C60 -100 50 -200 40 -250 Z", "#1c1a26"), gx, gy, gs)
    b += GENT(gx, gy, gs, 1, n=1, coat="#22202c", arm=[(56, -20), (96, -100)], arm2=[(30, 50), (40, 40)], tilt=-10)
    b += g(path("M96 -362 L82 -330 L110 -330 Z", "#f0e8d8", e=op(.9)) + ell(96, -362, 12, 6, "#c8202c", op(.7)) + line(96, -330, 96, -340, "#f0e8d8", 3), gx, gy, gs)
    b += g(path("M-44 -250 C-30 -264 30 -266 44 -250 C46 -230 30 -224 0 -226 C-30 -224 -48 -230 -44 -250 Z", "#1c1a26"), gx, gy, gs)
    b += g(f'<g transform="rotate(-10 6 -322)">' + ell(6, -334, 70, 12, "#16141c") + path("M-30 -336 C-30 -380 40 -384 42 -336 Z", "#16141c") + rect(-30, -348, 72, 8, "#5a2a2a") + "</g>", gx, gy, gs)
    b += face_mark(gx, gy, gs, 1, kind="open")
    # the narrator in the corner, sour
    b += UM(1420, 880, 1.3, -1, sit=True, seat="#3a2216", arm=[(30, 56), (-10, 60)], arm2=[(20, 60), (-12, 56)], tilt=6) + face_mark(1420, 880, 1.3, -1, sit=True, kind="frown")
    b += glow(1420, 600, 260, "#ffc873", .12)
    return b


def p34_night_reading():
    b = um_room("night", wx=1060, wy=100, ww=320, wh=360, snow=True, seed=34)
    b += glow(720, 520, 620, "#ffc873", .45)
    b += bed(380, 840, 1.25, "#4a3a34", "#c8bea8")
    b += table_(900, 630, 360) + candle(900, 622, 1.0) + books_pile(1000, 624, 6, 34) + tin_tea(780, 628, .9) + bread(1040, 520, .7) * 0 + bread(880, 628, .8)
    b += g(ell(0, 0, 50, 10, "#8a8e94") + ell(0, -2, 40, 7, "#a8acb2"), 1070, 790, 1) * 0
    b += books_pile(1120, 860, 3, 341)
    # the narrator on the edge of the bed with a book
    ux, uy, us = 560, 860, 1.35
    gown = "#5e4c3c"
    b += g(path("M-36 -240 L36 -240 L50 -90 L120 -84 L118 -40 L-44 -40 Z", gown), ux, uy, us)
    b += UM(ux, uy, us, 1, sit=True, coat=gown, arm=[(40, 66), (78, 52)], arm2=[(30, 70), (66, 62)], tilt=14)
    b += g(path("M-30 -150 L40 -146", "none", "#3a2a22", 8) + path("M30 -146 L36 -116 M38 -146 L50 -118", "none", "#3a2a22", 6), ux, uy, us)
    b += g('<g transform="rotate(-24 76 -170)">' + rect(52, -196, 54, 60, "#6a2a30", 3) + rect(56, -194, 46, 56, "#efe6d2") + line(79, -194, 79, -138, "#a89878", 2) + "</g>", ux, uy, us)
    b += g(circ(78, -170, 10, SKIN) + circ(66, -160, 10, SKIN), ux, uy, us)
    b += paper_ball(300, 860, 1) * 0
    b += rect(0, 0, W, H, "#0a0814", 0, op(.12))
    return b


def p35_tavern_billiards():
    b = wall("#5a4632", "#4e3c2a", "#2a1c14", 620)
    # window with snow
    b += window(1260, 90, 260, 330, ("#1a2238", "#3a4460"), rain=False, seed=35, curtain="#4a2a2a", garden=False) + clipped(snowfall(35, 60, .9, 1260, 1520, 90, 420), 1260, 90, 260, 330)
    # cue rack
    b += rect(60, 140, 200, 30, "#3a2216", 4) + rect(60, 430, 200, 20, "#3a2216", 4) + "".join(line(80 + k * 26, 150, 84 + k * 26, 440, "#c8a06a", 6) for k in range(7))
    # tables with drinkers at the back
    b += table_(420, 560, 240) + CLK(320, 700, .8, 1, n=2, sit=True, seat="#3a2216", arm=[(30, 60), (60, 40)]) + CLK(520, 700, .8, -1, n=4, sit=True, seat="#3a2216")
    b += g(path("M-8 0 L-6 -40 L6 -40 L8 0 Z", "#2a4a2a") + rect(30, -22, 14, 22, "#e8e0cc", 2, op(.8)), 420, 556, 1)
    # the billiard table
    b += path("M460 600 L1200 600 L1300 720 L360 720 Z", "#2a1a10") + path("M480 610 L1180 610 L1270 712 L390 712 Z", "#2e6a42") + path("M480 610 L1180 610 L1270 712 L390 712 Z", "none", "#1c4a2c", 10)
    b += rect(360, 720, 940, 40, "#3a2216", 4) + "".join(rect(x, 760, 34, 80, "#2a1a10") for x in (380, 820, 1250))
    b += circ(700, 660, 11, "#f4efe2") + circ(900, 680, 11, "#c8302c") + circ(1040, 650, 11, "#f4efe2") + line(1090, 640, 1300, 560, "#c8a06a", 6)
    # the hanging lamp
    b += line(830, 0, 830, 300, "#1c1410", 4) + path("M760 360 L900 360 L870 300 L790 300 Z", "#3a5a3a") + ell(830, 360, 70, 10, "#fff0c0") + glow(830, 470, 560, "#ffd890", .45)
    # onlookers smirking with a cue
    b += CLK(1360, 820, 1.05, -1, n=1, arm=[(20, 60), (-10, 120)]) + line(1340, 300, 1350, 820, "#c8a06a", 7) + face_mark(1360, 820, 1.05, -1, kind="smirk")
    b += CLK(1500, 840, 1.1, -1, n=3, arm=[(10, 60), (30, 40)]) + face_mark(1500, 840, 1.1, -1, kind="smirk")
    b += CLK(240, 860, 1.15, 1, n=0, coat="#4a3a3a", arm=[(30, 50), (40, 30)]) + face_mark(240, 860, 1.15, 1, kind="smirk")
    # the officer lifts the narrator aside
    b += UM(640, 830, 1.38, 1, tilt=-14, arm=[(4, 62), (2, 110)], arm2=[(-10, 62), (-6, 110)]) + face_mark(640, 830, 1.38, 1, kind="open")
    b += ell(640, 880, 80, 10, "#000", op(.35))
    b += OFF(960, 880, 1.5, -1, arm=[(110, 30), (196, 12)], arm2=[(100, 40), (232, 20)])
    return b


def p36_unsent_letter():
    b = um_room("night", wx=1180, wy=110, ww=280, wh=340, snow=True, seed=36)
    # huge shadow of the officer on the wall
    b += shadow_fig(OFF(600, 690, 1.75, 1, arm=[(40, 50), (60, 110)]) + "", .95, 3)
    b += wall_clock(1040, 250, .9, (11, 7))
    b += glow(820, 560, 520, "#ffc873", .55)
    b += table_(820, 620, 460) + candle(940, 612, 1.1) + g(path("M-60 -4 L50 -10 L56 2 L-54 8 Z", "#efe6d2"), 780, 616, 1) + path("M700 606 L760 604", "none", "#3a3a4a", 2)
    b += g(rect(-10, -26, 20, 26, "#1c1c22", 3) + line(4, -26, 24, -66, "#e8e0cc", 3), 640, 616, 1)
    b += UM(1060, 860, 1.4, -1, sit=True, seat="#3a2216", tilt=14, arm=[(54, 66), (180, 70)], arm2=[(40, 20), (30, -20)]) + face_mark(1060, 860, 1.4, -1, sit=True, kind="open")
    b += g(line(180, -152, 200, -190, "#e8e0cc", 3), 1060, 860, 1.4, -1)
    for i, (x, y) in enumerate(((560, 860), (420, 820), (760, 880), (300, 870), (1300, 870), (660, 800))):
        b += paper_ball(x, y, 1.1 - (i % 3) * .1, i * 40)
    return b


def p37_nevsky_prospect():
    b = nevsky(37, ("#5a5a76", "#c8a888", "#e0bc90"))
    b += sleigh(560, 640, .5, 1, n=0) + sleigh(1280, 650, .5, -1, "#2a3a5a", n=1) + sleigh(180, 630, .42, -1, "#3a2a2a", n=3)
    b += nevsky_lamps((90, 980, 1540), 700)
    b += LADY(330, 810, .85, 1, n=0) + hatted(GENT(420, 820, .9, 1, n=2), 420, 820, .9) * 0 + GENT(430, 820, .9, 1, n=2) + top_hat(430, 820, .9, 1)
    b += OFF(1200, 810, .9, -1, coat="#5a2a2a") + LADY(1320, 820, .85, -1, n=3)
    b += OFF(780, 870, 1.35, 1)
    b += GENT(1050, 860, 1.05, -1, n=0) + top_hat(1050, 860, 1.05, -1)
    b += UM(1460, 890, 1.15, -1, tilt=10, arm=[(14, 64), (14, 104)]) + collar_up(1460, 890, 1.15, -1, "#3a2e2a")
    b += snowfall(37, 110, .8)
    return b


def p38_borrowing_antonych():
    b = wall("#7a5a3c", "#6c4e32", "#2e1c12", 650) + rect(0, 0, W, H, "#1a0e08", 0, op(.25))
    b += frame(160, 140, 200, 160, "#5a4a3a") + frame(1280, 170, 160, 130, "#4a4a3a") + icons(1460, 300, .9)
    b += glow(760, 470, 520, "#ffc873", .55)
    # side table with samovar
    b += table_(230, 590, 260) + samovar(230, 590, 1.0) + cup(320, 588, .9) + cup(150, 588, .9)
    # card table with laid-out patience
    b += path("M500 620 L1000 620 L1030 660 L470 660 Z", "#2e5a3a") + rect(470, 660, 560, 14, "#3a2216") + rect(490, 674, 18, 170, "#3a2216") + rect(992, 674, 18, 170, "#3a2216")
    r = R(38)
    for k in range(7):
        for j in range(2):
            b += g(rect(-16, -10, 32, 22, "#f4efe2", 2) + rect(-10, -6, 8, 8, r.choice(["#b02a2a", INK])), 560 + k * 62 + j * 8, 630 + j * 16, 1)
    b += lamp(880, 620, .85, "#3a6a3a", halo=False)
    # Anton Antonych
    ax, ay, a_s = 620, 860, 1.4
    b += g(path("M-38 -232 L38 -232 L46 -100 L120 -96 L118 -40 L-46 -40 Z", "#6a3a3a"), ax, ay, a_s)
    b += man(ax, ay, a_s, 1, coat="#6a3a3a", trousers="#3a2a2a", hair="#b8b4ac", style="bald", sit=True, seat="#4a2e1c", arm=[(40, 66), (84, 50)], arm2=[(30, 70), (70, 70)], tilt=4)
    b += g(path("M-30 -146 L40 -142", "none", "#d8b868", 7), ax, ay, a_s)
    b += g(path("M70 -190 C64 -214 98 -218 100 -194 L102 -170 L68 -170 Z", "#5a3a1c") + rect(76, -200, 22, 6, GOLD, 2) + circ(84, -176, 10, SKIN), ax, ay, a_s)
    b += g(path("M14 -260 Q24 -254 30 -260", "none", "#6a3a30", 3) + path("M-20 -300 C-24 -280 -18 -266 -10 -262", "none", "#c8c4bc", 6), ax, ay, a_s)
    # the narrator, meek
    b += UM(1180, 860, 1.42, -1, tilt=12, arm=[(10, 70), (24, 92)], arm2=[(16, 66), (30, 94)]) + hat_in_hand(1150, 700, 1.0)
    return b


def p39_officer_steps_aside():
    b = nevsky(39, ("#4a4c64", "#8a8a96", "#b8b0a0"))
    b += sleigh(700, 640, .5, 1, n=2) + sleigh(1360, 650, .5, -1, "#2a3a5a", n=1)
    b += nevsky_lamps((80, 900, 1530), 700)
    b += crowd(39, [210, 1320, 1450], 820, .85, 2)
    b += GENT(330, 840, .9, 1, n=3) + top_hat(330, 840, .9, 1)
    # the officer steps aside, looking past him
    b += OFF(1060, 880, 1.4, -1, tilt=-4, arm=[(30, 60), (60, 90)], arm2=[(-10, 60), (-20, 100)])
    b += g(path("M60 -10 q30 -10 60 0", "none", "#bcb8b0", 6, op(.6)), 1060, 880, 1.4, -1)
    # the narrator walks straight on, triumphant, in his new overcoat with a beaver collar
    b += UM(720, 885, 1.45, 1, coat="#3a3a42", tilt=-8, arm=[(18, 64), (24, 110)]) + fur_collar(720, 885, 1.45, 1)
    b += hat_on(720, 885, 1.45, 1, -328) + face_mark(720, 885, 1.45, 1, kind="smirk")
    b += wet_snow(39, 160, .8)
    return b


def p40_dream_hero():
    b = vgrad(0, 0, W, H, "#f8e8b0", "#d8b060", "#8a6a30")
    for x in (100, 420, 1180, 1500):
        b += rect(x - 46, 40, 92, 620, "#e8d098") + rect(x - 60, 30, 120, 30, "#c8a050") + rect(x - 60, 640, 120, 30, "#c8a050") + "".join(line(x - 30 + k * 20, 60, x - 30 + k * 20, 640, "#c8a868", 4, op(.5)) for k in range(4))
    b += rect(0, 660, W, 240, "#b89048") + "".join(line(0, 680 + k * 40, W, 680 + k * 40, "#a07a38", 3, op(.5)) for k in range(6))
    b += glow(800, 340, 760, "#fff6d0", .85) + "".join(path(f"M800 0 L{700 + k * 50} 900", "none", "#fff8e0", 26, op(".12")) for k in range(5))
    # the pedestal and the hero
    b += rect(620, 700, 360, 70, "#d8c088", 6) + rect(600, 764, 400, 26, "#b8a068", 6)
    b += UM(800, 705, 1.3, 1, coat="#4a3c36", tilt=-10, arm=[(60, -10), (120, -60)], arm2=[(-60, -10), (-120, -60)])
    sh = figtop()
    b += g('<g transform="rotate(-10 6 -282)">' + "".join(ell(6 + 30 * math.cos(a), sh - 62 + 9 * math.sin(a), 11, 5, "#4a7a3a", f'transform="rotate({math.degrees(a)+90:.0f} {6+30*math.cos(a):.1f} {sh-62+9*math.sin(a):.1f})"') for a in [k * math.pi / 7 for k in range(14)]) + "</g>", 800, 705, 1.3)
    # weeping admirers around
    adm = [(170, 860, .95, 1, "L", 0), (330, 880, 1.05, 1, "C", 1), (480, 850, .95, 1, "L", 3), (1120, 850, .95, -1, "L", 1), (1280, 880, 1.05, -1, "C", 2), (1440, 860, .95, -1, "L", 2)]
    for x, y, s, f, kind, n in adm:
        if kind == "L":
            b += LADY(x, y, s, f, n=n, arm=[(30, 10), (34, -50)])
            b += g(rect(26, -300, 22, 16, "#fff", 4), x, y, s, f)
        else:
            b += CLK(x, y, s, f, n=n, arm=[(40, 30), (90, -10)]) + face_mark(x, y, s, f, kind="tear")
    b += CLK(600, 880, 1.0, 1, n=4, arm=[(50, 0), (120, -50)], tilt=-10) + face_mark(600, 880, 1.0, 1, kind="tear")
    b += LADY(1010, 890, 1.0, -1, n=0, arm=[(40, 0), (90, -60)], tilt=-8)
    for k in range(18):
        r = R(400 + k)
        b += path(f"M{r.uniform(60, 1540):.0f} {r.uniform(40, 500):.0f} l8 18 l-16 0 Z", r.choice([GOLD, "#f8e0a0", "#e8c070"]), "", 0, op(".7"))
    b += glow(800, 450, 900, "#fff0c0", .25)
    return b


def p41_simonov_stairs():
    b = rect(0, 0, W, H, "#8a7a5a")
    r = R(41)
    for _ in range(14):
        px, py = r.uniform(0, W), r.uniform(0, 700)
        b += path(f"M{px:.0f} {py:.0f} l{r.uniform(30, 90):.0f} {r.uniform(-10, 20):.0f} l{r.uniform(-20, 20):.0f} {r.uniform(30, 70):.0f} l{r.uniform(-80, -30):.0f} {r.uniform(-10, 10):.0f} Z", "#a8987a", e=op(".8")) + path(f"M{px+10:.0f} {py+40:.0f} l14 30", "none", "#5a4a3a", 2, op(".5"))
    # landing window with yellow light
    b += window(130, 80, 220, 300, ("#e8c070", "#f8e0a0"), rain=False, seed=41, curtain=None, garden=False)
    b += path("M350 120 L1100 520 L1100 760 L350 380 Z", "#fff0b0", "", 0, op(".16"))
    # the flight of steps rising to the right
    n = 9
    for k in range(n):
        x0 = 300 + k * 96
        y0 = 880 - k * 58
        b += rect(x0, y0 - 58, 1600 - x0, 58, "#4a3a2c" if k % 2 else "#54443a") + rect(x0, y0 - 58, 1600 - x0, 8, "#6a5a48")
    b += rect(0, 880, W, 20, "#3a2c20")
    top = 880 - n * 58
    b += rect(300 + n * 96, top - 2, 1600, 6, "#6a5a48")
    # door with a small lamp on the landing
    b += rect(1300, top - 300, 190, 300, "#3a2216", 4) + rect(1316, top - 284, 158, 284, "#5a3a24") + rect(1330, top - 270, 130, 110, "#4a2e1c") + rect(1330, top - 140, 130, 120, "#4a2e1c") + circ(1450, top - 140, 8, GOLD)
    b += line(1250, top - 300, 1250, top - 340, "#1c1410", 4) + rect(1232, top - 300, 36, 40, "#e8d8a0", 4) + glow(1250, top - 280, 220, "#ffd890", .6)
    # sagging railing
    pts = [(300 + k * 96 + 40, 880 - k * 58 - 58) for k in range(n)]
    for (x, y) in pts:
        b += line(x, y, x, y - 150 + (12 if 2 < pts.index((x, y)) < 6 else 0), "#2a1a10", 7)
    b += path(f"M{pts[0][0]} {pts[0][1]-150} Q{(pts[0][0]+pts[-1][0])/2:.0f} {(pts[0][1]+pts[-1][1])/2-110:.0f} {pts[-1][0]} {pts[-1][1]-150}", "none", "#3a2216", 14)
    # the narrator climbing, hat in hand
    k = 4
    ux, uy = 300 + k * 96 + 50, 880 - k * 58 - 58
    b += UM(ux, uy, 1.25, 1, tilt=6, arm=[(10, 70), (16, 104)], arm2=[(-10, 60), (-30, 100)])
    b += hat_in_hand(ux - 36, uy - 150, 1.2)
    b += rect(0, 0, W, H, "#1a1008", 0, op(.2)) + glow(ux + 40, uy - 250, 300, "#ffe0a0", .2)
    return b


def simonov_room(seed=42):
    b = wall("#7a7058", "#6c624c", "#2e2018", 660)
    b += stove(160, 720, 1.05, False)
    b += window(980, 110, 280, 340, ("#1e2640", "#3a4460"), rain=False, seed=seed, curtain="#4a4038", garden=False) + clipped(snowfall(seed, 50, .9, 980, 1260, 110, 450), 980, 110, 280, 340)
    b += frame(1340, 200, 170, 130, "#4a5a50") + bookshelf(1480, 720) * 0
    # the door on the left
    b += rect(330, 170, 210, 500, "#2a1a10", 4) + rect(344, 184, 182, 486, "#141010") + path("M344 184 L420 200 L420 690 L344 670 Z", "#5a3a24") + glow(440, 420, 200, "#ffd890", .12)
    return b


def p42_simonov_room():
    b = simonov_room(42) + glow(960, 520, 520, "#ffc873", .45)
    b += SIM(1000, 860, 1.25, -1, sit=True, seat="#4a2e1c", arm=[(30, 60), (60, 80)], tilt=6)
    b += TRU(1240, 860, 1.25, -1, sit=True, seat="#4a2e1c", arm=[(30, 66), (40, 90)])
    b += table_(940, 640, 360) + lamp(1040, 640, .8, "#6a5a3a", halo=False) + cup(860, 636, .9) + cup(940, 636, .9) + g(path("M-50 -4 L40 -8 L44 2 L-46 6 Z", "#efe6d2"), 940, 640, 1)
    b += g(circ(60, -142, 10, SKIN), 1000, 860, 1.25, -1)
    b += FER(800, 860, 1.15, -1, arm=[(20, 60), (40, 40)]) + face_mark(800, 860, 1.15, -1, kind="smirk", col="#8a3a30")
    b += UM(450, 860, 1.35, 1, tilt=8, arm=[(20, 66), (40, 100)]) + hat_in_hand(500, 720, 1.1) + collar_up(450, 860, 1.35, 1, "#3a2e2a")
    return b


def p43_school_zverkov():
    b = wall("#9a9478", "#8c866a", "#3a2c20", 620)
    # blackboard, map, stove, windows
    b += rect(560, 140, 460, 280, "#3a2a1a", 4) + rect(574, 154, 432, 252, "#2a3a32") + "".join(path(f"M{620 + k * 90} {230 + (k % 2) * 60} q30 -20 60 0", "none", "#c8d0c8", 3, op(.4)) for k in range(4))
    b += rect(1110, 140, 300, 220, "#6a4a2a", 3) + rect(1120, 150, 280, 200, "#c8d4d8")
    b += path("M1140 200 C1170 170 1240 180 1250 220 C1260 260 1200 290 1170 270 C1150 250 1130 230 1140 200 Z", "#c8b878") + path("M1280 190 C1330 170 1390 200 1380 250 C1370 300 1300 320 1290 280 C1280 240 1260 210 1280 190 Z", "#a8c088") + path("M1200 300 C1230 290 1260 310 1250 330 C1230 340 1200 330 1200 300 Z", "#d8a878")
    b += stove(150, 700, 1.0, False) + window(300, 120, 200, 300, ("#9aa8bc", "#d4d8dc"), rain=False, seed=43, curtain=None, garden=False)
    # benches
    for row, (y, s) in enumerate(((640, .8), (760, .9))):
        b += rect(340, y - 70, 720, 16, "#5a3a24", 3) + rect(360, y - 54, 680, 30, "#4a2e1c") + rect(370, y - 24, 14, 24, "#3a2216") + rect(1020, y - 24, 14, 24, "#3a2216")
    # the fair boy surrounded by laughing boys
    zx, zy = 820, 880
    boy = lambda x, y, s, f, hair, coat, **k: man(x, y, s, f, coat=coat, trousers="#2a2a34", hair=hair, style="short", wide=.9, **k)
    b += boy(600, 870, .74, 1, "#5a3a24", "#3a4258", arm=[(40, 10), (50, -40)]) + face_mark(600, 870, .74, 1, kind="open")
    b += boy(1060, 870, .74, -1, "#2a1e1a", "#3a4258", arm=[(40, 20), (60, -20)]) + face_mark(1060, 870, .74, -1, kind="open")
    b += boy(700, 895, .76, 1, "#8a6a3a", "#2e3a4a", arm=[(30, 40), (60, 30)]) + face_mark(700, 895, .76, 1, kind="smirk")
    b += boy(950, 895, .76, -1, "#3a2a20", "#2e3a4a", arm=[(30, 40), (50, 10)]) + face_mark(950, 895, .76, -1, kind="smirk")
    b += man(zx, zy, .8, 1, coat="#2c4068", hair="#d8b868", style="short", tall=1.06, shirt="#f4efe2", arm=[(40, 50), (70, 20)]) + face_mark(zx, zy, .8, 1, kind="smirk")
    b += glow(zx, zy - 200, 220, "#fff0c0", .3)
    # the lonely thin boy at a desk in the corner
    b += UM(1530, 860, .78, -1, sit=True, seat="#3a2216", arm=[(30, 50), (60, 40)], tilt=-4)
    b += rect(1230, 680, 240, 14, "#5a3a24", 3) + rect(1240, 694, 220, 110, "#4a2e1c") + rect(1250, 804, 14, 56, "#3a2216") + rect(1436, 804, 14, 56, "#3a2216") + rect(1260, 670, 80, 8, "#efe6d2", 2) + book(1380, 680, 60, 14, "#5a3a24")
    b += rect(0, 0, W, H, "#0a0a14", 0, op(.08))
    return b


def p44_ferfichkin_trudolyubov():
    b = simonov_room(44) + glow(900, 560, 520, "#ffc873", .5)
    b += TRU(1180, 860, 1.3, -1, sit=True, seat="#4a2e1c", arm=[(30, 60), (80, 76)])
    b += SIM(680, 860, 1.25, 1, sit=True, seat="#4a2e1c", arm=[(40, 60), (96, 70)], arm2=[(30, 60), (80, 76)], tilt=10)
    b += table_(920, 640, 420) + candle(1060, 632, .8)
    r = R(44)
    for k, x in enumerate((820, 920, 1020)):
        for j in range(5 + k * 2):
            b += rect(x - 30 + r.uniform(-3, 3), 632 - j * 6, 60, 8, r.choice(["#b8c0a0", "#c8b8a0", "#a8b8c8"]), 1)
    b += g(rect(-28, -18, 56, 34, "#c8b8a0", 2, 'transform="rotate(-20)"'), 780, 590, 1) + g(circ(0, 0, 8, "#d8b868") + circ(14, 4, 8, "#d8b868"), 960, 632, 1)
    b += FER(980, 850, 1.2, -1, arm=[(30, 60), (60, 50)], arm2=[(20, 60), (10, 90)], tilt=-6)
    b += face_mark(980, 850, 1.2, -1, kind="smirk", col="#8a3a30") + g(path("M14 -350 q20 -6 30 6", "none", "#b0522e", 4), 980, 850, 1.2, -1) * 0
    b += UM(360, 870, 1.3, 1, tilt=10, arm=[(20, 60), (40, 100)], arm2=[(10, 60), (30, 96)]) + hat_in_hand(400, 730, 1.05)
    return b


def p45_mirror_dressing():
    b = um_room("morning", wx=1150, wy=110, ww=300, wh=360, snow=True, seed=45)
    b += glow(1300, 400, 420, "#e8f0ff", .3) + path("M1150 470 L1450 470 L1300 900 L700 900 Z", "#e8f0ff", "", 0, op(".07"))
    b += wall_clock(200, 230, .9, (8, 2))
    # small cracked mirror
    mx, my, mw, mh = 540, 200, 180, 230
    b += mirror(mx, my, mw, mh)
    b += clipped(g(head(0, 0, "#241a18", "short"), mx + 80, my + 110, 2.2, 1) + g(rect(-50, 46, 120, 100, "#d9d2c0") + path("M-6 40 L18 40 L10 70 Z", "#2a2a30"), mx + 80, my + 110, 2.2, 1) + rect(mx, my, mw, mh, "#c8d4dc", 0, op(.15)), mx, my, mw, mh)
    b += path(f"M{mx+30} {my} L{mx+70} {my+80} L{mx+52} {my+140} L{mx+96} {my+230} M{mx+70} {my+80} L{mx+140} {my+110}", "none", "#e8f0f4", 3, op(.8))
    # the chair with the coat and the stained trousers
    b += chair(1140, 860, 1.2, "#4a2e1c", -1)
    b += path("M1100 620 C1060 640 1060 720 1080 780 L1140 780 L1150 640 Z", "#4a3c36") + path("M1110 660 L1250 660 L1260 700 L1120 700 Z", "#2a2428") + path("M1240 690 L1250 860 L1220 860 L1214 700 Z", "#2a2428") + ell(1232, 780, 14, 20, "#4a3e2c", op(.8))
    b += bed(1450, 860, 1.0, "#4a4a58")
    # the narrator before the mirror, pinching his cravat
    b += UM(800, 870, 1.5, -1, coat="#d9d2c0", trousers="#2a2428", arm=[(30, 40), (18, -4)], arm2=[(26, 44), (-2, -2)], tilt=-4)
    b += g(path("M-6 -270 L20 -270 L16 -250 L-2 -250 Z", "#2a2a30") + path("M6 -262 L-4 -236 L14 -236 Z", "#2a2a30") + line(-30, -270, -30, -140, "#3a3a3a", 4) + line(34, -270, 34, -140, "#3a3a3a", 4), 800, 870, 1.5, -1)
    b += face_mark(800, 870, 1.5, -1, kind="frown")
    b += g(rect(-12, 0, 40, 10, "#8a8e94") + path("M-30 0 L-20 -16 L40 -16 L50 0 Z", "#6a6e74"), 360, 640, 1) + table_(360, 640, 220)
    b += g(ell(0, 0, 40, 10, "#c8ccd0") + rect(-20, -40, 40, 40, "#a8acb2", 4), 330, 640, 1)
    return b


PIC = {
    "31_snow_street_lamp": p31_snow_street_lamp,
    "32_office_colleagues": p32_office_colleagues,
    "33_broad_romantic": p33_broad_romantic,
    "34_night_reading": p34_night_reading,
    "35_tavern_billiards": p35_tavern_billiards,
    "36_unsent_letter": p36_unsent_letter,
    "37_nevsky_prospect": p37_nevsky_prospect,
    "38_borrowing_antonych": p38_borrowing_antonych,
    "39_officer_steps_aside": p39_officer_steps_aside,
    "40_dream_hero": p40_dream_hero,
    "41_simonov_stairs": p41_simonov_stairs,
    "42_simonov_room": p42_simonov_room,
    "43_school_zverkov": p43_school_zverkov,
    "44_ferfichkin_trudolyubov": p44_ferfichkin_trudolyubov,
    "45_mirror_dressing": p45_mirror_dressing,
}

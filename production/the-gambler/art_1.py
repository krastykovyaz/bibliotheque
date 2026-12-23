#!/usr/bin/env python3
"""Artist 1: pictures for The Gambler (01-04, 06-12, 14-25)."""
from gam_lib import *

# ------------------------------------------------------------ local helpers
def shadow(x, y, rx, o=.28):
    return ell(x, y, rx, rx * .14, "#000", op(o))


def valise(x, y, s=1.0, col="#6a4428"):
    """hangs from (x, y) = top of the handle"""
    b = path("M-16 0 C-16 -22 16 -22 16 0", "none", "#2a1a10", 5) + rect(-42, 0, 84, 62, col, 8) + rect(-42, 22, 84, 8, "#3a2412") + rect(-6, 20, 12, 14, GOLD, 2)
    return g(b, x, y, s)


def carriage_back(wheel_col="#3a2a20"):
    b = ""
    b += circ(-110, -62, 62, "#17121a") + circ(-110, -62, 52, wheel_col) + circ(-110, -62, 12, "#17121a")
    b += "".join(line(-110, -62, -110 + 52 * math.cos(a), -62 + 52 * math.sin(a), "#17121a", 4) for a in [i * .52 for i in range(12)])
    b += circ(100, -46, 46, "#17121a") + circ(100, -46, 38, wheel_col) + circ(100, -46, 9, "#17121a")
    b += "".join(line(100, -46, 100 + 38 * math.cos(a), -46 + 38 * math.sin(a), "#17121a", 3) for a in [i * .52 for i in range(12)])
    b += rect(-170, -166, 24, 50, "#2a1a1e", 6)  # seat back
    b += path("M-175 -150 L-175 -240 C-140 -250 -60 -250 -20 -240 L-20 -150 Z", "#7a2030")  # back cushion
    b += path("M20 -150 L20 -224 C40 -230 80 -230 110 -224 L110 -150 Z", "#7a2030")
    return b


def carriage_front(body="#1e2a44", horse_x=None, horsecol="#6a3c24", hood=False):
    b = path("M-185 -150 C-190 -104 -160 -86 -120 -86 L130 -86 C170 -86 190 -110 200 -150 L200 -160 L-185 -160 Z", body)
    b += path("M-185 -150 L200 -150", "none", GOLD, 5) + path("M-170 -112 L176 -112", "none", GOLD, 3, op(.8))
    b += rect(-170, -166, 372, 14, "#2a1a1e", 6)
    b += circ(-110, -62, 62, "none", f'stroke="#17121a" stroke-width="10"')
    b += circ(-110, -62, 52, "none", f'stroke="#7a2030" stroke-width="3"')
    b += circ(100, -46, 46, "none", 'stroke="#17121a" stroke-width="8"')
    b += rect(-174, -118, 4, 40, GOLD)
    if hood:
        b += path("M-182 -244 C-150 -330 -60 -330 -30 -244 L-40 -240 C-70 -296 -140 -296 -170 -240 Z", "#14141a")
    if horse_x is not None:
        b += line(200, -108, horse_x - 80, -150, "#3a2a1c", 9)
    return b


def carriage(x, y, s=1.0, flip=1, riders=None, horse=True, **k):
    """riders: svg drawn in LOCAL coords between back and front parts (seat top at y=-150)."""
    b = ""
    if horse:
        b += horse_fn(300, 0, 1.0)
    b += carriage_back() + (riders or "") + carriage_front(horse_x=300 if horse else None, **k)
    return g(b, x, y, s, flip)


def horse_fn(x, y, s=1.0, flip=1, col="#6a3c24"):
    return horse(x, y, s, flip, col)


def bench(x, y, s=1.0, flip=1, col="#6a4a2a"):
    b = rect(-110, -86, 220, 14, col, 4) + rect(-110, -200, 220, 12, col, 4) + rect(-110, -160, 220, 12, col, 4) + rect(-104, -200, 10, 130, "#3a2412") + rect(94, -200, 10, 130, "#3a2412") + rect(-96, -72, 12, 72, "#2a1a10") + rect(84, -72, 12, 72, "#2a1a10")
    return g(b, x, y, s, flip)


def swan(x, y, s=1.0, flip=1):
    b = ell(0, 0, 40, 18, "#f4f2ec") + path("M24 -2 C46 -6 38 -40 44 -52 C50 -62 58 -56 56 -48", "none", "#f4f2ec", 9) + path("M56 -50 L72 -46 L56 -42 Z", "#e08a30") + circ(52, -52, 2.5, INK)
    b += path("M-44 -2 C-60 -10 -52 -22 -34 -12 Z", "#f4f2ec")
    return g(b, x, y, s, flip) + ell(x, y + 14 * s, 46 * s, 7 * s, "#fff", op(.25))


def hotel_front(x0, x1, ytop, ybase, wall_="#e6d8b8", lit=True, rows=2, step=110, skip=(), roof="#8a5a3a"):
    b = rect(x0, ytop, x1 - x0, ybase - ytop, wall_) + rect(x0 - 20, ytop - 28, x1 - x0 + 40, 32, roof, 3) + rect(x0 - 10, ytop + 4, x1 - x0 + 20, 8, "#cfc2a0")
    rowh = (ybase - ytop - 90) / rows
    for r in range(rows):
        yy = ytop + 40 + r * rowh
        n = 0
        for xx in range(int(x0 + 50), int(x1 - 80), step):
            if any(abs(xx - sx) < 70 for sx in skip):
                continue
            on = lit and (n + r) % 3 != 1
            if on:
                b += glow(xx + 22, yy + 40, 80, "#ffd070", .5)
            b += rect(xx - 4, yy - 4, 52, rowh - 40 + 8, "#cfc2a0", 3) + rect(xx, yy, 44, rowh - 40, "#ffcf6a" if on else "#4a5a70") + line(xx + 22, yy, xx + 22, yy + rowh - 40, "#8a7a5a", 3) + line(xx, yy + (rowh - 40) / 2, xx + 44, yy + (rowh - 40) / 2, "#8a7a5a", 3)
            n += 1
    return b


def fountain(x, y, s=1.0):
    b = ell(0, 0, 160, 38, "#8a8a92") + ell(0, -6, 148, 32, "#7aa4bc") + ell(0, -14, 120, 22, "#a8cce0", op(.7))
    b += rect(-16, -150, 32, 144, "#9a9aa2") + ell(0, -150, 70, 16, "#8a8a92") + ell(0, -154, 60, 11, "#7aa4bc") + rect(-8, -220, 16, 70, "#9a9aa2") + ell(0, -222, 30, 8, "#8a8a92")
    for d in (-1, 1):
        b += path(f"M0 -232 C{d*40} -270 {d*90} -200 {d*100} -150", "none", "#d8ecf6", 5, op(.8))
        b += path(f"M0 -164 C{d*60} -190 {d*130} -100 {d*130} -20", "none", "#d8ecf6", 4, op(.7))
    b += path("M0 -234 L0 -170", "none", "#d8ecf6", 6, op(.8))
    return g(b, x, y, s)


# ============================================================ 01
@pic("01_hotel_arrival")
def p01():
    hy = 610
    b = vgrad(0, 0, W, hy, "#f2b27a", "#f8e2b4") + glow(1250, 250, 560, "#ffd890", .55)
    b += hill(330, "#b09a78", 3, 18) + hill(380, "#8a8a64", 8, 14)
    b += "".join(tree(x, 420, 200, seed=x) for x in (60, 230, 1400, 1540))
    b += hotel_front(120, 1480, 170, 570, rows=2, skip=(800,))
    b += path("M620 170 L800 70 L980 170 Z", "#d8c8a4") + path("M650 170 L800 90 L950 170 Z", "none", "#b8a880", 4) + circ(800, 140, 16, "#f4ead0") + line(800, 140, 800, 128, INK, 3) + line(800, 140, 810, 142, INK, 3)
    b += rect(600, 170, 400, 36, "#d8c8a4") + "".join(column(x, 580, 380, 40) for x in (640, 720, 880, 960))
    b += rect(740, 440, 120, 140, "#3a2216", 8) + rect(748, 450, 50, 128, "#ffd070", 4) + rect(804, 450, 48, 128, "#ffd070", 4) + glow(800, 520, 140, "#ffd070", .6)
    b += rect(560, 566, 480, 14, "#d8cfb6") + rect(530, 578, 540, 14, "#cfc6ae") + rect(500, 590, 600, 20, "#bdb298")
    b += rect(0, hy, W, H - hy, "#c8b48a") + vgrad(0, hy, W, H - hy, "#cdb88c", "#8a7650")
    b += "".join(ell(x, y, 40, 5, "#a8946a", op(.5)) for x, y in ((200, 700), (900, 880), (1450, 760), (700, 830), (1100, 660)))
    b += fountain(310, 720, 1.0)
    b += gas_lamp(1000, 640, .9) + gas_lamp(1500, 700, 1.0)
    # carriage
    rid = ""
    b += carriage(1400, 800, .72, -1, riders=rid)
    # steps party
    b += shadow(1000, 600, 70) + shadow(930, 600, 40)
    b += general(940, 596, .66, 1) + woman(1010, 598, .64, -1, dress="#5a3a6a", hair="#6a4a30", style="bun", wide=1.5)
    # porter and Alexei
    b += shadow(790, 790, 80) + porter(790, 790, 1.2, 1, arm=[(14, 66), (26, 90)])
    b += shadow(560, 860, 90) + alexei(560, 860, 1.4, 1, arm=[(18, 78), (30, 130)], arm2=[(-8, 62), (4, 112)])
    b += valise(560 + 30 * 1.4, 860 + (-270 + 130) * 1.4 * 1 + 4, 1.3)
    return b


# ============================================================ 02
@pic("02_general_study")
def p02():
    b = wall("#4a5a4a", "#3e4e3e", "#4a2e1c", 640)
    b += rect(0, 0, W, 40, "#2a1a14")
    # bookshelves left
    for k in range(3):
        b += rect(40 + k * 20, 70, 240, 500, "#3a2412", 6) if k == 0 else ""
    for r in range(5):
        b += rect(52, 90 + r * 96, 216, 8, "#5a3a22")
        xx = 56
        rr = R(r)
        while xx < 258:
            w = rr.randint(10, 22)
            b += rect(xx, 100 + r * 96 - rr.randint(52, 68) + 62 - 60 + 64, w, 62 - 4, rr.choice(["#7a2a30", "#2a4a6a", "#8a6a30", "#4a5a3a", "#5a3a5a"]) if False else rr.choice(["#7a2a30", "#2a4a6a", "#8a6a30", "#4a5a3a", "#5a3a5a"]))
            xx += w + 2
    b += window(1120, 110, 280, 340, ("#8a9ab8", "#d8dccc"), rain=False, curtain="#6a2a34") 
    b += frame(420, 130, 190, 140, "#3a4a44") + glow(1260, 280, 400, "#ffe8b0", .25)
    b += rug(700, 800, 650, "#5a2a34")
    # bureau
    b += rect(560, 540, 640, 22, "#6a4a2a", 4) + rect(570, 560, 620, 190, "#4a301c", 4) + rect(580, 574, 600, 160, "#5a3a22", 3)
    b += "".join(rect(600 + i * 200, 586, 160, 60, "#4a301c", 3) + circ(680 + i * 200, 616, 6, GOLD) for i in range(3))
    # general behind (seated at left? he sits right, facing left)
    b += shadow(1060, 760, 120)
    b += rect(990, 420, 150, 340, "#2a1a14", 14) 
    b += general(1060, 705, 1.25, -1, sit=True, seat="#4a2a2c", arm=[(40, 66), (112, 108)], arm2=[(30, 60), (90, 96)])
    b += rect(560, 540, 640, 22, "#6a4a2a", 4) + rect(570, 560, 620, 190, "#4a301c", 4) + rect(580, 574, 600, 160, "#5a3a22", 3)
    b += "".join(rect(600 + i * 200, 586, 160, 60, "#4a301c", 3) + circ(680 + i * 200, 616, 6, GOLD) for i in range(3))
    # desk top items
    b += chips(700, 545, 5, 1.0) + gold_coins(790, 546, 1.2, 4) + banknotes(880, 542, .8)
    b += rect(930, 520, 80, 14, "#8a2a2a", 2) + rect(934, 506, 72, 14, "#efe6d2", 2) + line(1010, 500, 1060, 480, "#efe6d2", 4)
    b += lamp(620, 540, .9, "#3a6a4a")
    # alexei and children
    b += shadow(330, 850, 110) + alexei(330, 850, 1.4, 1, arm=[(20, 70), (60, 100)])
    b += shadow(520, 840, 40) + nadya(520, 840, 1.9, -1) + shadow(190, 842, 40) + misha(180, 842, 1.9, 1)
    return b


# ============================================================ 03
@pic("03_cavalcade")
def p03():
    b = avenue(440, seed=11)
    b += glow(800, 440, 600, "#ffe8b0", .3)
    def rider_man(f, x, y, s, **k):
        return horse(x, y, s, 1, "#5a3a22") + f(x - 10 * s, y - 196 * s + 100 * .9 * s, .9 * s, 1, sit=True, **k)
    # des grieux and general in the back
    b += shadow(1150, 630, 130) + horse(1150, 630, .7, 1, "#3a2a22") + desgrieux(1150 - 7, 630 - 196 * .7 + 63, .63, 1, sit=True)
    b += shadow(1430, 720, 160) + horse(1430, 720, .86, 1, "#7a4a2a") + general(1430 - 8, 720 - 196 * .86 + 77, .77, 1, sit=True)
    # polina
    b += shadow(1180, 800, 170) + horse(1180, 800, 1.0, 1, "#4a2a1e")
    b += woman(1176, 800 - 190 + 108, .98, 1, dress="#4c5a58", sit=True, wide=1.2, arm=[(26, 50), (80, 66)])
    # carriage
    b += shadow(700, 850, 280) + carriage(560, 850, .85, 1, riders=blanche(-60, -50, 1.0, 1, sit=True, arm=[(26, 50), (56, 20)]) + mme_cominges(70, -50, .95, 1, sit=True))
    b += tufts(4, 780, 890, 12, "#3a5a28")
    b += shadow(150, 880, 90) + alexei(150, 880, 1.2, 1) + shadow(300, 870, 40) + nadya(300, 870, 1.9, 1) + shadow(240, 872, 36) + misha(235, 872, 1.9, 1)
    return b


def tophat(x, y, s=1.0, flip=1, tall=1.0, col="#17121a", sit=False, band="#3a3a44"):
    """top hat on a man() figure whose feet are at (x, y)."""
    hy = (-100 - 122 * tall - 40 - 16) if sit else (-(140 + 122) * tall - 40 - 16)
    b = ell(0, 0, 36, 7, col) + rect(-21, -40, 42, 40, col, 3) + rect(-21, -10, 42, 7, band)
    return g(b, x + flip * 6 * s, y + hy * s, s, flip)


def bonnet(x, y, s=1.0, flip=1, col="#d8c8a8", ribbon="#b3243a", sit=False, seat_hip=-140, big=False):
    """bonnet on a woman() figure (feet/seat at (x, y))."""
    hip = -108 if sit else -140
    hy = hip - 112 - 38 - 22
    b = ell(0, 0, 30, 14, col) + path("M-28 -2 C-30 20 -22 30 -10 30 L-10 8 Z", col) + ell(0, -4, 18, 8, ribbon)
    return g(b, x + flip * 4 * s, y + hy * s, s, flip)


def arm_up(x, y, s=1.0, flip=1):
    return ""


def window_view(x, y, w, h, kind="fields", speed=False):
    b = rect(x - 12, y - 12, w + 24, h + 24, "#2a1a14", 6) + vgrad(x, y, w, h, "#9cc0e0", "#e8ecd8")
    b += rect(x, y + h * .56, w, h * .44, "#7a9a4a") + rect(x, y + h * .56, w, h * .14, "#8aaa55")
    for i, c in enumerate(("#6a8a3a", "#8c9a4a", "#b8a85a", "#5a7a3a")):
        yy = y + h * (.64 + i * .09)
        b += path(f"M{x} {yy:.0f} L{x+w} {yy-18-i*8:.0f} L{x+w} {yy+30:.0f} L{x} {yy+40:.0f} Z", c, None, 0, op(.85))
    b += hill(y + h * .5, "#6a8a6a", 3, 10, w=int(w) + 0) if False else ""
    for k in range(3):
        px = x + 100 + k * 190
        b += rect(px, y + h * .2, 6, h * .5, "#3a2a20") + rect(px - 22, y + h * .24, 50, 5, "#3a2a20")
    b += "".join(line(x + 20 + k * 90, y + 40 + k * 17 % 130, x + 140 + k * 90, y + 40 + k * 17 % 130, "#fff", 3, op(.35)) for k in range(5)) if speed else ""
    b += ell(x + w * .8, y + h * .24, 70, 22, "#fff", op(.7)) + ell(x + w * .25, y + h * .18, 90, 20, "#fff", op(.6))
    b += rect(x - 12, y - 12, w + 24, 12, "#2a1a14")
    return b


# ============================================================ 04
@pic("04_railway_astley")
def p04():
    b = rect(0, 0, W, 700, "#5a3a24") + "".join(rect(x, 0, 6, 700, "#3a2414", 0, op(.6)) for x in range(0, W, 200))
    b += rect(0, 0, W, 90, "#3a2414") + rect(0, 80, W, 12, "#c8a050") + vgrad(0, 700, W, 200, "#3a2218", "#1a0e0a")
    b += rect(0, 600, W, 100, "#00000030")
    b += window_view(600, 130, 560, 360, speed=True) + line(880, 130, 880, 490, "#2a1a14", 12)
    b += rect(570, 490, 620, 24, "#3a2414", 3)
    # rack with hats and bags
    b += rect(100, 150, 380, 8, "#c8a050") + line(120, 158, 120, 200, "#c8a050", 4) + line(460, 158, 460, 200, "#c8a050", 4)
    b += rect(140, 120, 120, 30, "#6a4428", 8) + rect(150, 132, 100, 6, "#3a2412") + ell(330, 138, 40, 12, "#17121a") + rect(305, 100, 50, 38, "#17121a", 3)
    b += rect(1200, 150, 300, 8, "#c8a050") + rect(1240, 118, 130, 32, "#4a5a3a", 8) + ell(1420, 138, 36, 10, "#2a2a30") + rect(1400, 104, 40, 34, "#2a2a30", 3)
    b += glow(840, 100, 300, "#ffd890", .45) + rect(830, 0, 20, 50, "#2a1a14") + path("M800 50 L880 50 L866 100 L814 100 Z", "#ffe8a0")
    # benches
    for x0, w_ in ((250, 330), (1020, 360)):
        b += rect(x0, 560, w_, 50, "#2a4a3a", 10) + rect(x0 if x0 < 600 else x0 + w_ - 40, 330, 40, 280, "#2a4a3a", 10) + rect(x0, 610, w_, 70, "#3a2412", 4)
    b += shadow(430, 700, 150) + shadow(1200, 700, 150)
    b += alexei(430, 710, 1.5, 1, sit=True, arm=[(30, 60), (82, 38)], arm2=[(-10, 70), (30, 112)])
    b += astley(1200, 710, 1.5, 1, sit=True, arm=[(14, 60), (-20, 86)], arm2=[(0, 70), (40, 80)], tilt=-6)
    b += tophat(1200, 710, 1.5, 1, 1.1, sit=True)
    return b


# ============================================================ 06
def dining_room(day=False):
    b = rect(0, 0, W, 640, "#6a2a30" if not day else "#8a7050") + "".join(rect(x, 60, 150, 520, "#7a343a" if not day else "#9a8060", 4) + rect(x + 10, 70, 130, 500, "none", 0, f'stroke="{GOLD}" stroke-width="3" opacity=".5"') for x in range(30, W, 190))
    b += vgrad(0, 640, W, H - 640, "#5a3a22", "#1e120a") + rect(0, 570, W, 70, "#00000030")
    return b


def long_table(y_top=600, x0=150, x1=1450, cloth="#efe9dc"):
    b = rect(x0, y_top, x1 - x0, 24, cloth, 4) + rect(x0 - 10, y_top + 18, x1 - x0 + 20, 8, "#d8d2c2", 3)
    b += path(f"M{x0} {y_top+22} L{x1} {y_top+22} L{x1} {y_top+200} L{x0} {y_top+200} Z", "#e4ddcc")
    b += "".join(path(f"M{x} {y_top+22} C{x+8} {y_top+90} {x-8} {y_top+130} {x} {y_top+200}", "none", "#c8c0aa", 3) for x in range(int(x0) + 60, int(x1), 110))
    return b


def table_things(xs, y_top):
    b = ""
    for i, x in enumerate(xs):
        b += plate(x, y_top + 6, "#b8602c" if i % 2 else "#8a9a4a", .9)
        if i % 2 == 0:
            b += rect(x + 50, y_top - 34, 14, 40, "#2a4a2a", 3) + rect(x + 54, y_top - 50, 6, 18, "#2a4a2a")
        else:
            b += path(f"M{x+48} {y_top-20} L{x+80} {y_top-20} L{x+76} {y_top-2} L{x+52} {y_top-2} Z", "#f4efe2", None, 0, op(.8))
    return b


@pic("06_dinner_outburst")
def p06():
    b = dining_room()
    b += chandelier(560, 110, 1.0) + chandelier(1140, 110, 1.0) + glow(800, 400, 700, "#ffc873", .2)
    b += window(1200, 120, 240, 300, ("#101636", "#2c2e5a"), rain=False, curtain="#4a1a24", garden=False)
    sc = "#3a1a1c"
    seat = [(300, general, dict(), 1), (540, desgrieux, dict(), 1), (770, blanche, dict(), 1), (1000, polina, dict(tilt=14), 1), (1190, astley, dict(), -1)]
    for x, f, kw, fl in seat:
        b += shadow(x, 700, 80, .3)
    b += general(300, 705, 1.2, 1, sit=True, seat=sc, arm=[(30, 60), (60, 36)])
    b += desgrieux(540, 705, 1.2, 1, sit=True, seat=sc, arm=[(30, 80), (64, 40)])
    b += blanche(780, 705, 1.2, 1, sit=True, seat=sc, arm=[(30, 70), (60, 40)])
    b += polina(1010, 705, 1.2, 1, sit=True, seat=sc, tilt=14, arm=[(20, 60), (40, 90)])
    b += astley(1250, 705, 1.2, -1, sit=True, seat=sc, arm=[(30, 80), (30, 60)], arm2=[(10, 70), (30, 70)])
    b += long_table(610, 120, 1480) + table_things((250, 460, 700, 900, 1120, 1330), 610)
    b += candle(620, 612, 1.0) + candle(1010, 612, 1.0)
    # alexei standing right, speaking
    b += shadow(1400, 880, 100) + alexei(1420, 890, 1.45, -1, arm=[(30, 70), (86, 20)], arm2=[(-4, 66), (-40, 72)], tilt=-8)
    return b


# ============================================================ 07
@pic("07_abbe_cardinal")
def p07():
    b = rect(0, 0, W, 700, "#5a3a4a") + "".join(rect(x, 80, 170, 560, "#6a4658", 4) + rect(x + 12, 92, 146, 536, "none", 0, f'stroke="{GOLD}" stroke-width="3" opacity=".5"') for x in range(30, 1100, 200))
    b += vgrad(0, 700, W, 200, "#4a2e1c", "#1a0e0a") + rect(0, 620, W, 80, "#00000030")
    # doorway to the lit room
    b += rect(1090, 140, 440, 570, "#2a1a14", 6) + rect(1110, 160, 400, 550, "#e8c888") + glow(1310, 440, 380, "#fff0b8", .6)
    b += rect(1110, 160, 400, 40, "#b8905a", 0, op(.6)) + rect(1110, 640, 400, 70, "#c8a468")
    b += rect(1290, 520, 12, 120, "#4a2e1c") + rect(1260, 636, 70, 14, "#4a2e1c", 4)
    b += ell(1296, 520, 90, 18, "#8a1018") + path("M1236 516 C1240 440 1352 440 1356 516 Z", "#b01a24") + ell(1296, 518, 90, 14, "#c8202c", op(.0)) 
    b += "".join(line(1296 + d, 530, 1296 + d * 1.1, 590 + abs(d) % 7, "#b01a24", 3) for d in (-70, -55, -40, 40, 55, 70)) + "".join(circ(1296 + d * 1.1, 594 + abs(d) % 7, 4, "#b01a24") for d in (-70, -55, -40, 40, 55, 70))
    b += rect(1120, 200, 140, 200, "#7a3a2c", 4, op(.9)) + path("M1130 640 L1130 400 L1250 400 L1250 640 Z", "#6a2a34", None, 0, op(.35))
    b += rect(1100, 140, 20, 570, "#6a2a34") + rect(1500, 140, 30, 570, "#6a2a34")
    # salon furniture
    b += lamp(330, 600, .8, "#a8603c") if False else ""
    b += frame(180, 150, 190, 150, "#4a3a50") + rect(480, 130, 10, 60, GOLD) + rect(465, 150, 40, 10, GOLD)
    b += glow(560, 300, 380, "#ffc873", .25)
    b += shadow(480, 840, 100) + alexei(480, 850, 1.5, 1, arm=[(26, 66), (-12, 74)], arm2=[(-8, 62), (30, 92)])
    # the abbé: small, fussy, black with a lamp
    b += shadow(880, 840, 80) + man(880, 850, 1.15, -1, coat="#17141a", trousers="#17141a", hair="#d8d4cc", style="bald", wide=1.05, tall=.88, shirt="#efe6d2", arm=[(40, 40), (46, -40)], arm2=[(-4, 60), (-30, 70)])
    b += glow(870 - 46 * 1.15, 850 + (-(140 + 122) * .88 - 40) * 1.15, 200, "#ffd890", .7)
    hx, hy = 880 - 46 * 1.15, 850 + (-(140 + 122) * .88 - 0) * 1.15 - 34
    b += rect(hx - 12, hy - 8, 24, 28, "#c8a050", 4) + path(f"M{hx-14} {hy-8} L{hx+14} {hy-8} L{hx+8} {hy-40} L{hx-8} {hy-40} Z", "#f6e8b0") + ell(hx, hy - 20, 6, 12, "#ffd04a")
    return b


# ============================================================ 08
def parasol(x, y, s=1.0, col="#c8a0a8", flip=1):
    b = line(0, 0, 0, -150, "#4a3a2a", 5) + path("M-110 -150 C-110 -230 110 -230 110 -150 C80 -170 40 -150 0 -168 C-40 -150 -80 -170 -110 -150 Z", col) + circ(0, -222, 4, "#4a3a2a")
    return g(b, x, y, s, flip)


@pic("08_park_walk_polina")
def p08():
    b = avenue(470, seed=21)
    b += glow(800, 470, 700, "#fff0c0", .35) + glow(1300, 80, 400, "#fff6d0", .6)
    # benches along path
    b += bench(250, 700, .9, 1) + bench(1360, 690, .85, -1)
    b += "".join(ell(x, 880, 120, 12, "#e8e0a0", op(.25)) for x in (400, 1200))
    # far strollers
    b += woman(740, 540, .3, 1, dress="#7a5a8a", wide=1.4) + man(790, 540, .3, 1, coat="#3a3a4a")
    b += shadow(930, 870, 100) + polina(930, 870, 1.45, 1, arm=[(14, 60), (-30, 84)], arm2=[(-10, 60), (14, 90)])
    b += parasol(660 + 28, 870 - 232, 1.0, "#d8b0b0") if False else ""
    b += shadow(600, 870, 100) + alexei(600, 870, 1.45, 1, arm=[(30, 70), (84, 30)], arm2=[(-10, 70), (-20, 94)])
    return b


# ============================================================ 09
@pic("09_schlangenberg_cliff")
def p09():
    b = vgrad(0, 0, W, 520, "#7aa8d8", "#e8ecdc") + glow(1200, 160, 420, "#fff6d0", .6)
    b += ell(300, 120, 140, 30, "#fff", op(.8)) + ell(420, 140, 100, 24, "#fff", op(.7)) + ell(1000, 90, 120, 24, "#fff", op(.7))
    b += hill(420, "#8aa6c0", 5, 40) + hill(470, "#6a8ea0", 9, 30) + hill(530, "#5a8a60", 2, 20)
    # valley
    b += rect(0, 560, W, 120, "#6a9a4a") + path("M0 640 C400 600 800 650 1600 590 L1600 620 C800 680 400 630 0 670 Z", "#6aa8d0", None, 0, op(.9))
    for i, (x, y) in enumerate(((900, 590), (980, 600), (1060, 585), (1180, 596), (1260, 588), (860, 612))):
        b += rect(x, y - 24, 34, 24, "#e8dcc0") + path(f"M{x-4} {y-24} L{x+17} {y-42} L{x+38} {y-24} Z", "#a8503a")
    b += rect(1110, 530, 22, 56, "#e8dcc0") + path("M1106 532 L1121 490 L1136 532 Z", "#4a6a8a")
    b += "".join(path(f"M{x} 600 l12 -50 l12 50 Z", "#2a4a30") for x in (700, 730, 1380, 1420, 1460))
    # foreground rock
    b += path("M0 900 L0 660 C160 640 300 700 520 720 L1600 760 L1600 900 Z", "#8a8478") + path("M0 700 C160 690 300 730 520 740 L1600 780 L1600 800 C1000 790 500 780 0 760 Z", "#a8a090") + path("M0 760 C300 770 900 800 1600 820 L1600 900 L0 900 Z", "#6a665a")
    b += path("M-20 900 L-20 560 L120 520 L200 600 L260 900 Z", "#6a665a") + path("M-20 560 L120 520 L200 600 L90 610 Z", "#9a9488")
    b += "".join(tufts(s, 740, 860, 5, "#5a7a3a") for s in (1, 2))
    # pines
    b += "".join(path(f"M{x} {y} l-30 90 h18 l-34 70 h22 l-30 60 h96 l-30 -60 h22 l-34 -70 h18 Z", "#2a4a30") for x, y in ((1480, 560),(1560, 600)))
    # figures behind railing
    b += shadow(760, 800, 90) + polina(560, 800, 1.35, 1, arm=[(16, 60), (-6, 88)], arm2=[(-10, 56), (20, 92)])
    ax, ay = 930, 805
    b += shadow(ax, ay, 90) + f'<g transform="rotate(9 {ax} {ay})">' + alexei(ax, ay, 1.35, 1, arm=[(40, 70), (100, 122)], arm2=[(30, 64), (80, 120)]) + "</g>"
    # railing in front
    for x in range(380, 1560, 190):
        b += rect(x, 640, 16, 190, "#6a4a2a", 3)
    b += rect(370, 650, 1200, 16, "#8a6a3a", 3) + rect(370, 710, 1200, 12, "#7a5a30", 3)
    b += "".join(line(380, 660, 1560, 660, "#000", 1, op(0)) for _ in range(1))
    return b


# ============================================================ 10
def crowd_in_front(b, specs, steps_y=None):
    return b


@pic("10_kursaal_exterior")
def p10():
    b = vgrad(0, 0, W, 560, "#1c2250", "#d8946a") + glow(1250, 480, 560, "#ffb878", .55)
    r = R(4)
    b += "".join(circ(r.uniform(0, W), r.uniform(0, 260), r.uniform(1, 2.2), "#f4efe2", op(.8)) for _ in range(60))
    b += circ(240, 150, 30, "#f6efd8") + circ(252, 144, 28, "#1e2452")
    b += hill(480, "#2a3248", 2, 30) + "".join(tree(x, 560, 280, leaf=("#1e2e34", "#2a3a38", "#18262c"), seed=x) for x in (60, 190, 1420, 1540))
    # building
    b += rect(260, 240, 1080, 340, "#e8e2d4") + rect(240, 214, 1120, 34, "#d0c8b4") + rect(250, 246, 1100, 10, "#b8b09a")
    b += path("M440 214 L800 90 L1160 214 Z", "#dcd4c0") + path("M500 214 L800 120 L1100 214 Z", "#cfc6b0") + circ(800, 180, 20, "#f4e8c0") + glow(800, 180, 100, "#ffe090", .5)
    b += rect(440, 214, 720, 30, "#dcd4c0") + "".join(column(x, 580, 336, 44) for x in (480, 590, 700, 900, 1010, 1120))
    b += rect(700, 320, 200, 260, "#2a1a14", 6) + rect(712, 332, 176, 248, "#ffd878") + glow(800, 460, 240, "#ffd878", .6)
    b += rect(712, 332, 176, 20, "#c8a050", 0, op(.5)) + line(800, 332, 800, 580, "#8a6a30", 4)
    for xx in (300, 360, 1180, 1240, 1060 + 0):
        if 700 < xx < 900:
            continue
        b += rect(xx, 300, 40, 150, "#ffd878") + glow(xx + 20, 375, 90, "#ffd878", .5) + line(xx + 20, 300, xx + 20, 450, "#8a7a5a", 3)
    # steps
    for i in range(5):
        b += rect(440 - i * 20, 580 + i * 22, 720 + i * 40, 22, "#d8d0bc" if i % 2 else "#cac2ae")
    b += vgrad(0, 690, W, 210, "#6a5a4a", "#2a2018") + rect(0, 690, W, 4, "#00000040")
    b += gas_lamp(330, 700, 1.0) + gas_lamp(1270, 700, 1.0) + gas_lamp(100, 760, 1.1) + gas_lamp(1500, 760, 1.1)
    # crowd on steps
    r = R(9)
    for k, (x, y, sc_) in enumerate(((560, 600, .55), (620, 610, .55), (700, 620, .55), (880, 622, .55), (960, 612, .55), (1030, 602, .55))):
        if k % 2:
            b += woman(x, y, sc_, 1, dress=r.choice(["#6a3a5a", "#3a5a6a", "#7a5a3a", "#5a3a4a"]), hair="#2a1c14", wide=1.5) + bonnet(x, y, sc_, 1, col="#d8c8a8")
        else:
            c = r.choice(["#3a3036", "#2a2a38", "#4a3a2a"])
            b += gambler(x, y, sc_, 1, coat=c) + tophat(x, y, sc_, 1)
    b += woman(1120, 760, 1.0, -1, dress="#8a3a4a", wide=1.6, hair="#2a1c14") + bonnet(1120, 760, 1.0, -1, col="#e8d8b8")
    b += gambler(1220, 790, 1.05, -1, coat="#2a2a38") + tophat(1220, 790, 1.05, -1)
    b += general(1300, 800, .0, 1) if False else ""
    # coach
    b += shadow(330, 880, 250) + carriage(420, 880, .8, -1, riders=gambler(-20, -50, 1.0, 1, sit=True, coat="#2a2a38"), horse=True, body="#14264a")
    b += tophat(420 - (-20) * .8 * 1, 880 + (-50) * .8, .8, -1, 1.0, sit=True) if False else ""
    b += glow(130, 640, 120, "#ffd890", .3)
    return b



# ============================================================ 11
def hall_table(x, y, w, cloth="#1f6a3e", nplayers=4, seed=1, croupier_flip=1, skip_croupier=False):
    r = R(seed)
    b = ""
    for k in range(nplayers):
        px = x - w * .38 + k * w * .76 / max(nplayers - 1, 1)
        b += (gambler(px, y - 8 + r.uniform(-4, 4), .85, r.choice([1, -1]), coat=r.choice(["#3a3036", "#2a2a38", "#4a3a2a", "#2a3a38"]), hair=r.choice(["#2a1c14", "#6a5a4a", "#cfc9c0"])) if k % 2 == 0 else
              woman(px, y - 8, .85, r.choice([1, -1]), dress=r.choice(["#6a3a5a", "#3a5a6a", "#7a5a3a", "#5a3a4a"]), hair="#2a1c14", wide=1.2))
    if not skip_croupier:
        b += croupier(x, y - 4, .85, croupier_flip)
    b += gaming_table(x, y + 60, w, 90, cloth)
    b += "".join(chips(x - w * .3 + i * w * .18, y + 40 + (i % 2) * 8, 3 + i % 3, .7) for i in range(4))
    return b


@pic("11_hall_first_look")
def p11():
    b = hall(True, seed=3, crowd=False)
    b += hall_table(480, 700, 760, seed=2) + hall_table(1150, 700, 760, seed=5, croupier_flip=-1)
    b += shadow(790, 890, 110) + alexei(790, 895, 1.5, 1, arm=[(34, 70), (58, 20)], arm2=[(-8, 62), (4, 112)])
    ax, ay = 790 + 58 * 1.5, 895 + (-270 + 20) * 1.5
    b += ell(ax + 4, ay - 8, 16, 16, "#f0d060") + ell(ax + 4, ay - 8, 11, 11, "#ffe888") + glow(ax, ay - 8, 50, "#ffe888", .6)
    return b


# ============================================================ 12
def hand_reach(x, y, ang, coin=True, cuff="#efe9dc", sleeve="#3a3036", L=420):
    """a forearm coming from below the frame, pointing at angle (deg, 0 = up), ending in a hand at (x, y)."""
    a = math.radians(ang)
    sx, sy = x - L * math.sin(a), y + L * math.cos(a)
    b = line(sx, sy, x - 30 * math.sin(a), y + 30 * math.cos(a), sleeve, 56) + line(x - 40 * math.sin(a), y + 40 * math.cos(a), x - 30 * math.sin(a), y + 30 * math.cos(a), cuff, 58)
    b += ell(x, y, 24, 30, SKIN) + "".join(line(x + d, y - 22, x + d * 1.2, y - 40, SKIN, 8) for d in (-14, -5, 5, 14)) + (ell(x - 6, y - 10, 15, 6, "#f0d060") + ell(x - 6, y - 13, 15, 6, "#ffe888") if coin else "")
    return b


@pic("12_roulette_wheel_croupier")
def p12():
    b = rect(0, 0, W, H, "#1a0c10") + rect(0, 0, W, 300, "#3a1a20") + glow(800, 260, 800, "#ffc873", .35) + rect(0, 240, W, 60, "#00000040")
    # cloth in perspective
    b += path("M180 300 L1420 300 L1700 900 L-100 900 Z", "#1f6a3e") + path("M180 300 L1420 300 L1700 900 L-100 900 Z", "none", "#c8a050", 8)
    b += path("M180 300 L1420 300 L1440 340 L160 340 Z", "#4a2e1c")
    # grid right
    for rr in range(3):
        y0, y1 = 520 + rr * 110, 620 + rr * 110
        for cc in range(8):
            t0, t1 = cc / 8, (cc + 1) / 8
            xl0, xr0 = 800 + (1560 - 800) * 0, 1560
            x00 = 780 + (y0 - 300) * .45 + t0 * (1500 - (y0 - 300) * .1 - 780 - (y0 - 300) * .45) * 1
            x01 = 780 + (y0 - 300) * .45 + t1 * (1500 - (y0 - 300) * .1 - 780 - (y0 - 300) * .45)
            x10 = 780 + (y1 - 300) * .45 + t0 * (1500 - (y1 - 300) * .1 - 780 - (y1 - 300) * .45)
            x11 = 780 + (y1 - 300) * .45 + t1 * (1500 - (y1 - 300) * .1 - 780 - (y1 - 300) * .45)
            col = "#b3243a" if (rr + cc) % 2 else "#17171c"
            b += path(f"M{x00:.0f} {y0} L{x01:.0f} {y0} L{x11:.0f} {y1} L{x10:.0f} {y1} Z", col, "#e8e0c8", 3, op(.92))
    # wheel
    b += ell(520, 500, 400, 200, "#2a180c") + ell(520, 490, 380, 188, "#6a4424")
    b += f'<g transform="translate(520 490) scale(1 .5)">{wheel(0, 0, 350)}</g>'
    b += ell(520, 490, 20, 10, "#f0d890") + line(520, 490, 520, 360, "#c8a050", 8) + circ(520, 352, 12, "#c8a050")
    b += circ(690, 442, 8, "#f6f2e8") + circ(688, 440, 3, "#fff")
    # croupier (behind)
    b += croupier(1010, 322, .8, -1, arm=[(30, 60), (-60, 110)], arm2=[(10, 60), (-40, 100)])
    b += path("M180 300 L1420 300 L1440 340 L160 340 Z", "#4a2e1c")
    b += line(960, 300, 840, 560, "#6a4a2a", 10) + g(rect(-56, -6, 112, 14, "#8a6a3a", 3), 840, 562, 1.0, 1, 'transform="rotate(25)"') if False else line(960, 300, 840, 560, "#6a4a2a", 10) + f'<g transform="translate(836 566) rotate(-12)">{rect(-60, -7, 120, 14, "#8a6a3a", 3)}</g>'
    # stakes
    for (x, y, n) in ((960, 700, 4), (1200, 740, 3), (1340, 650, 5), (1100, 840, 2), (900, 610, 2)):
        b += shadow(x, y + 8, 26, .3) + chips(x, y, n, 1.2)
    b += gold_coins(1280, 830, 1.5, 4) + banknotes(1020, 780, 1.1)
    # hands
    b += hand_reach(840, 780, -20, True) + hand_reach(1420, 760, 24, True, sleeve="#4a3a2a", L=380) + hand_reach(300, 760, -12, False, sleeve="#6a3a5a", L=360)
    b += glow(520, 470, 500, "#ffe8b0", .22)
    return b


# ============================================================ 14
@pic("14_first_stakes")
def p14():
    b = hall(True, seed=7, crowd=False)
    b += rect(0, 560, W, 80, "#00000040")
    # crowd behind
    r = R(14)
    for i in range(10):
        x = 60 + i * 170
        b += (gambler(x, 650, .8, r.choice([1, -1]), coat=r.choice(["#3a3036", "#2a2a38", "#4a3a2a"]), hair=r.choice(["#2a1c14", "#6a5a4a", "#cfc9c0"])) if i % 3 else woman(x, 650, .8, r.choice([1, -1]), dress=r.choice(["#6a3a5a", "#3a5a6a", "#7a5a3a"]), hair="#2a1c14", wide=1.2))
    b += croupier(1180, 740, 1.15, -1, arm=[(30, 60), (-50, 110)], mouth=None) if False else croupier(1180, 740, 1.15, -1, arm=[(30, 60), (-50, 110)])
    # seated old gambler and Alexei behind him
    b += shadow(650, 790, 100) + alexei(470, 830, 1.35, 1, arm=[(26, 64), (50, 20)], tilt=6)
    b += rect(560, 380, 24, 330, "#2a1a14", 8) if False else ""
    b += gambler(660, 790, 1.4, 1, coat="#3a3a3a", hair="#cfc9c0", sit=True, seat="#4a2a2c", arm=[(40, 80), (110, 130)], arm2=[(30, 70), (90, 120)])
    b += gaming_table(800, 900, 1560, 170)
    b += chips(880, 770, 3, 1.4) + chips(960, 790, 2, 1.4) + chips(1120, 780, 6, 1.3) + chips(1300, 810, 3, 1.3)
    b += banknotes(560, 860, 1.5) + banknotes(630, 840, 1.3) + gold_coins(450, 870, 1.6, 4)
    b += ell(1000, 740, 22, 10, "#f0d060") + ell(1000, 736, 22, 10, "#ffe888")
    b += glow(900, 740, 200, "#ffe8b0", .25)
    return b


# ============================================================ 15
@pic("15_supper_polina")
def p15():
    b = dining_room()
    b += glow(800, 420, 800, "#ffc873", .12) + rect(0, 0, W, 900, "#1a0a10", 0, op(.35))
    b += chandelier(800, 90, .9)
    # background tables with diners
    for x, c in ((260, "#6a3a5a"), (1380, "#3a5a6a")):
        b += table(x, 520, 160, 120, "#e9e2d0") + candle(x, 520, .7)
        b += woman(x - 100, 600, .6, 1, dress=c, hair="#2a1c14", sit=True, seat="#3a1a1c") + gambler(x + 100, 600, .6, -1, sit=True, seat="#3a1a1c")
    b += waiter(1060, 560, .7, 1, arm=[(30, 40), (60, 40)])
    b += window(430, 130, 150, 260, ("#101636", "#2c2e5a"), rain=False, curtain="#4a1a24", garden=False) + window(1010, 130, 150, 260, ("#101636", "#2c2e5a"), rain=False, curtain="#4a1a24", garden=False)
    sc = "#3a1a1c"
    b += shadow(540, 810, 100) + polina(540, 815, 1.35, 1, sit=True, seat=sc, arm=[(20, 50), (60, 62)], arm2=[(0, 50), (40, 64)])
    b += shadow(1040, 810, 100) + alexei(1060, 815, 1.35, -1, sit=True, seat=sc, arm=[(30, 40), (70, 60)], arm2=[(10, 50), (50, 40)], tilt=-8)
    b += table(800, 630, 330, 190, "#efe9dc")
    b += candle(800, 632, 1.2) + cup(720, 632, .9) + cup(890, 632, .9) + plate(760, 640, "#b8602c", .7)
    b += rect(850, 590, 16, 44, "#2a4a2a", 3)
    b += rect(0, 0, W, 900, "#ffb060", 0, op(.05))
    return b


# ============================================================ 16
@pic("16_hotel_terrace")
def p16():
    b = vgrad(0, 0, W, 520, "#2a2a60", "#e09a68") + glow(300, 500, 600, "#ffb878", .5)
    b += hill(470, "#2a3a48", 3, 24) + "".join(tree(x, 560, 260, leaf=("#1e2e34", "#2a3a38", "#18262c"), seed=x) for x in (60, 200, 420, 560))
    # hotel wall right
    b += rect(980, 0, 620, 640, "#cfc2a0") + "".join(rect(1030 + k * 190, 120, 100, 300, "#ffcf6a") + glow(1080 + k * 190, 270, 140, "#ffd070", .5) + line(1080 + k * 190, 120, 1080 + k * 190, 420, "#8a7a5a", 4) + line(1030 + k * 190, 270, 1130 + k * 190, 270, "#8a7a5a", 4) + rect(1020 + k * 190, 100, 120, 20, "#b8a880") for k in range(3))
    b += rect(980, 0, 14, 640, "#b8a880") + rect(1060, 450, 130, 190, "#3a2216") + rect(1068, 458, 114, 182, "#ffd070") + glow(1125, 540, 180, "#ffd070", .5)
    # terrace floor and balustrade
    b += vgrad(0, 600, W, 300, "#b8a888", "#6a5a44") + "".join(line(800 + (x - 800) * .3, 600, x, 900, "#000", 2, op(.15)) for x in range(-400, 2000, 160))
    b += rect(0, 560, 980, 22, "#d8cfb6") + "".join(rect(x, 580, 20, 70, "#d8cfb6", 6) + ell(x + 10, 580, 16, 5, "#e8e0cc") for x in range(10, 980, 64)) + rect(0, 650, 980, 14, "#cfc6ae")
    b += gas_lamp(220, 650, 1.0) + gas_lamp(900, 660, 1.0)
    b += "".join(line(x, 40, x + 150, 70, "#2a2a30", 3) for x in (0,)) + "".join(circ(130 + k * 120, 70 + (k % 2) * 8, 10, "#ffe8a0") + glow(130 + k * 120, 70, 50, "#ffd890", .5) for k in range(8))
    b += path("M0 50 C300 110 700 110 980 50", "none", "#2a2a30", 3)
    # party at tables
    sc = "#4a2a2c"
    def tab(x, y):
        return table(x, y, 200, 130, "#efe9dc") + candle(x, y, .7)
    b += shadow(1060, 800, 100) + shadow(780, 810, 100)
    b += mme_cominges(1180, 790, 1.15, -1, sit=True, seat=sc) + general(960, 790, 1.15, 1, sit=True, seat=sc, arm=[(30, 60), (60, 70)]) + desgrieux(1230, 760, .0, 1) if False else ""
    b += general(930, 800, 1.2, 1, sit=True, seat=sc, arm=[(30, 56), (66, 60)])
    b += blanche(1240, 800, 1.2, -1, sit=True, seat=sc, arm=[(30, 56), (50, 40)]) + desgrieux(1400, 800, 1.2, -1, sit=True, seat=sc, arm=[(30, 70), (60, 60)])
    b += tab(1090, 690) 
    b += shadow(640, 780, 100) + polina(640, 790, 1.2, -1, sit=True, seat=sc, arm=[(20, 50), (40, 70)])
    b += table(500, 700, 200, 130, "#efe9dc") + candle(500, 700, .7)
    # alexei and children apart on left
    b += shadow(180, 870, 80) + alexei(200, 880, 1.35, 1)
    b += shadow(360, 872, 40) + nadya(360, 872, 1.8, -1) + shadow(300, 876, 36) + misha(300, 876, 1.8, 1)
    return b



# ============================================================ 17
def salon(day=False, wall_col="#4a5a48"):
    b = rect(0, 0, W, 650, wall_col) + "".join(rect(x, 70, 140, 540, "#566a54", 4) + rect(x + 10, 80, 120, 520, "none", 0, f'stroke="{GOLD}" stroke-width="3" opacity=".45"') for x in range(30, W, 180))
    b += rect(0, 600, W, 50, "#00000030") + vgrad(0, 650, W, 250, "#5a3a22", "#1e120a") + "".join(line(800 + (x - 800) * .4, 650, x, H, "#000", 3, op(.2)) for x in range(-600, 2300, 150))
    return b


@pic("17_telegram_talk")
def p17():
    b = salon()
    b += rug(900, 840, 620, "#5a2a34")
    # doorway left with Alexei
    b += rect(40, 110, 300, 560, "#17101a", 10) + rect(60, 130, 260, 540, "#2a2430") + glow(190, 400, 260, "#6a5a7a", .35)
    b += rect(24, 100, 332, 24, "#c8a050", 6) + path("M40 124 C80 200 70 400 60 670 L40 670 Z", "#6a2a34") + path("M340 124 C300 200 310 400 320 670 L340 670 Z", "#6a2a34")
    b += shadow(190, 700, 70) + alexei(190, 700, 1.3, 1, tilt=-4, arm=[(14, 60), (40, 70)])
    b += rect(40, 660, 300, 14, "#3a2412")
    # wall things
    b += frame(520, 120, 200, 150, "#3a4a60") + frame(1180, 110, 160, 210, "#5a4a3a")
    b += rect(1400, 200, 120, 220, "#3a2412", 6) + circ(1460, 280, 36, "#f4ead0") + line(1460, 280, 1460, 258, INK, 3) + line(1460, 280, 1476, 286, INK, 3) + rect(1420, 220, 80, 18, GOLD, 4)
    # table and people
    b += shadow(980, 810, 300)
    b += general(720, 790, 1.35, 1, sit=True, seat="#4a2a2c", arm=[(40, 60), (100, 20)], arm2=[(30, 50), (70, 60)])
    b += mme_cominges(1260, 790, 1.3, -1, sit=True, seat="#4a2a2c", arm=[(30, 70), (-40, 80)], arm2=[(10, 60), (-20, 70)])
    b += desgrieux(1000, 770, 1.3, 1, arm=[(30, 80), (60, 130)], tilt=8)
    b += table(990, 660, 400, 180, "#6a2a34") + rect(930, 640, 140, 24, "#f4efe2", 2) + line(940, 646, 1040, 646, "#8a8a8a", 2) + line(940, 654, 1020, 654, "#8a8a8a", 2)
    b += lamp(1160, 660, .6, "#c8603c") + cup(850, 660, .8)
    b += glow(990, 640, 300, "#ffe8b0", .3)
    return b


# ============================================================ 18
@pic("18_blanche_carriage")
def p18():
    b = vgrad(0, 0, W, 560, "#9ab8d8", "#f0e0c0") + glow(1300, 200, 500, "#fff0c0", .5)
    b += hill(360, "#8aa078", 3, 20)
    b += hotel_front(40, 1560, 120, 570, rows=2, step=130, skip=(800,), wall_="#ece0c0") + rect(660, 120, 280, 450, "#e0d2ae")
    b += "".join(column(x, 580, 380, 44) for x in (700, 770, 830, 900)) + rect(660, 112, 280, 30, "#d0c2a0") + rect(730, 420, 140, 160, "#3a2216", 8) + rect(740, 430, 56, 150, "#ffd070") + rect(804, 430, 56, 150, "#ffd070")
    b += rect(560, 566, 480, 14, "#d8cfb6") + rect(520, 580, 560, 18, "#cfc6ae")
    b += rect(0, 600, W, 300, "#c8b48a") + vgrad(0, 600, W, 300, "#d0bc90", "#8a7650")
    b += gas_lamp(120, 700, 1.1) + gas_lamp(1500, 700, 1.1)
    # onlookers
    b += porter(250, 612, .55, 1) + waiter(1020, 610, .55, -1) + woman(1090, 612, .55, -1, dress="#6a5a7a", wide=1.6, hair="#2a1c14")
    # carriage with a second horse
    b += shadow(740, 860, 380)
    b += horse(1000, 842, 1.15, 1, "#e0d8cc")
    rid = (mme_cominges(-60, -50, 1.0, 1, sit=True)
           + man(60, -50, 1.0, 1, sit=True, coat="#7a7a96", hair="#d8c08a", style="short", wide=.85, tall=.9, arm=[(20, 60), (40, 90)])
           + blanche(0, -50, 1.0, 1, sit=True, arm=[(26, 50), (56, 20)]))
    # order: mother (back), prince, Blanche in front
    rid = mme_cominges(-100, -50, 1.0, 1, sit=True) + blanche(-8, -50, 1.0, 1, sit=True, arm=[(26, 50), (56, 20)]) + man(100, -50, .8, 1, sit=True, coat="#7a7a96", hair="#d8c08a", wide=.85, tall=.9)
    rid += bonnet(-8, -50, 1.0, 1, col="#f0e8d8", ribbon="#b3243a", sit=True)
    rid += path("M-8 -312 C0 -360 40 -380 70 -360 C50 -352 30 -340 20 -306 Z", "#f4efe2", None, 0, op(.9)) + path("M-6 -318 C20 -380 70 -400 96 -370", "none", "#b3243a", 6) + path("M0 -316 C30 -360 60 -380 84 -366", "none", "#f4efe2", 5)
    rid += parasol(64, -232, 1.0, "#e8c8d0")
    b += carriage(520, 870, 1.05, 1, riders=rid, horse=True, body="#1a2a52", hood=False)
    # des grieux riding beside
    b += shadow(1380, 800, 120) + horse(1380, 800, .8, 1, "#3a2a22") + desgrieux(1380 - 8, 800 - 196 * .8 + 72, .72, 1, sit=True)
    b += tophat(1380 - 8, 800 - 196 * .8 + 72, .72, 1, 1.0, sit=True)
    return b


# ============================================================ 19
@pic("19_astley_bench")
def p19():
    b = avenue(470, autumn=True, seed=33)
    b += rect(0, 0, W, H, "#ff9a50", 0, op(.16)) + glow(1200, 470, 700, "#ffb868", .5) + rect(0, 0, W, 470, "#3a2a6a", 0, op(.15))
    b += gas_lamp(1000, 640, .9) + gas_lamp(420, 620, .7)
    # far Polina
    b += shadow(1180, 520, 20) + polina(1180, 520, .42, 1) + parasol(1180 + 6, 520 - 80, .42, "#c88090")
    b += shadow(720, 810, 260) + bench(720, 810, 1.55, 1, "#6a4a2a")
    b += alexei(800, 810, 1.3, 1, sit=True, arm=[(26, 60), (60, 70)], arm2=[(0, 60), (20, 80)], tilt=4) if False else ""
    b += astley(640, 812, 1.3, 1, sit=True, arm=[(14, 60), (40, 76)], arm2=[(0, 62), (20, 80)]) + alexei(840, 812, 1.3, 1, sit=True, arm=[(14, 60), (40, 80)], arm2=[(0, 62), (20, 84)], tilt=10)
    b += tophat(640, 812, 1.3, 1, 1.1, sit=True)
    return b


# ============================================================ 20
@pic("20_kursaal_loss")
def p20():
    b = hall(True, seed=12, crowd=False)
    r = R(20)
    for i in range(8):
        x = 100 + i * 200 + r.uniform(-20, 20)
        b += (gambler(x, 650, .8, r.choice([1, -1]), coat=r.choice(["#3a3036", "#2a2a38", "#4a3a2a"]), hair=r.choice(["#2a1c14", "#6a5a4a", "#cfc9c0"])) if i % 3 else woman(x, 650, .8, r.choice([1, -1]), dress=r.choice(["#6a3a5a", "#3a5a6a", "#7a5a3a"]), hair="#2a1c14", wide=1.2))
    b += croupier(1120, 745, 1.2, -1, arm=[(30, 60), (-70, 90)])
    b += gaming_table(900, 900, 1500, 170)
    # sweeping rake with gold
    b += gold_coins(860, 830, 1.4, 5) + gold_coins(940, 812, 1.2, 3) + chips(700, 800, 3, 1.2) + g(rake(0, 0, 1.0, 1), 790, 838, 1.5, 1)
    b += glow(800, 800, 260, "#ffe8b0", .25)
    # alexei
    b += shadow(360, 890, 100) + alexei(360, 900, 1.55, 1, tilt=10, arm=[(-4, 70), (-6, 124)], arm2=[(-12, 70), (-14, 124)])
    # empty pockets (white linings turned out)
    ax, ay = 360, 900
    for dx in (-26, 38):
        b += path(f"M{ax+dx*1.55:.0f} {ay-120*1.55:.0f} l-18 52 l30 6 Z", "#efe9dc") + path(f"M{ax+dx*1.55:.0f} {ay-120*1.55:.0f} l-18 52", "none", "#b8b2a4", 3)
    return b


# ============================================================ 21
@pic("21_dinner_telegram")
def p21():
    b = dining_room(day=True)
    b += window(40, 100, 280, 380, ("#9cc0e0", "#e8ecd8"), rain=False, curtain="#6a3a2a", garden=True) + glow(180, 300, 500, "#fff0c0", .25)
    b += chandelier(800, 90, .9) + glow(800, 400, 700, "#ffe0a0", .12)
    # background table with diners and a waiter
    b += table(1180, 480, 220, 120, "#efe9dc") + woman(1060, 560, .55, 1, dress="#6a5a7a", sit=True, seat="#4a2a1c", hair="#2a1c14") + gambler(1300, 560, .55, -1, sit=True, seat="#4a2a1c")
    sc = "#3a1a1c"
    for x in (270, 500, 740, 960, 1210):
        b += shadow(x, 705, 80, .3)
    b += polina(270, 710, 1.25, 1, sit=True, seat=sc, tilt=14, arm=[(20, 60), (36, 90)])
    b += desgrieux(510, 710, 1.25, 1, sit=True, seat=sc, arm=[(10, 70), (-10, 56)], arm2=[(0, 60), (30, 60)], tilt=-8)
    b += blanche(750, 710, 1.25, 1, sit=True, seat=sc, tilt=-12, arm=[(30, 60), (46, 20)])
    b += general(980, 710, 1.3, 1, sit=True, seat=sc, arm=[(40, 40), (90, -10)], arm2=[(30, 60), (60, 70)], tilt=6)
    b += alexei(1230, 710, 1.25, -1, sit=True, seat=sc, arm=[(20, 70), (30, 80)], tilt=10)
    b += long_table(615, 120, 1480) + table_things((250, 470, 700, 930, 1170, 1380), 615)
    b += candle(620, 618, 1.0) + candle(1060, 618, 1.0)
    b += waiter(1520, 890, 1.3, -1, arm=[(30, 40), (-30, 60)]) + shadow(1500, 890, 80)
    b += g(ell(0, 0, 50, 10, "#c8c8d0") + path("M-40 0 C-30 -50 30 -50 40 0 Z", "#d8d8e0"), 1450, 680, 1.0) if False else ""
    return b


# ============================================================ 22
@pic("22_german_debate")
def p22():
    b = dining_room()
    b += chandelier(800, 100, 1.0) + glow(800, 400, 700, "#ffc873", .2)
    b += window(1100, 130, 200, 300, ("#101636", "#2c2e5a"), rain=False, curtain="#4a1a24", garden=False)
    sc = "#3a1a1c"
    b += frame(300, 140, 200, 150, "#3a4a50")
    for x in (780, 1000, 1230, 1450):
        b += shadow(x, 715, 80, .3)
    b += general(790, 715, 1.2, -1, sit=True, seat=sc, arm=[(30, 56), (50, 60)])
    b += desgrieux(1010, 715, 1.2, -1, sit=True, seat=sc, arm=[(10, 70), (-10, 60)], arm2=[(0, 60), (-30, 70)], tilt=-6)
    b += mme_cominges(1240, 715, 1.2, -1, sit=True, seat=sc, arm=[(10, 60), (-30, 74)], arm2=[(0, 60), (-20, 70)])
    b += astley(1450, 715, 1.2, -1, sit=True, seat=sc, arm=[(10, 70), (0, 80)], arm2=[(0, 70), (10, 80)])
    b += long_table(620, 640, 1560) + table_things((780, 1000, 1220, 1440), 620)
    # knitting
    b += circ(1170, 600, 22, "#b3243a") + line(1160, 604, 1100, 590, "#d8d4cc", 3) + line(1184, 586, 1240, 560, "#d8d4cc", 3) + path("M1166 600 C1140 640 1180 660 1170 700", "none", "#b3243a", 3)
    b += candle(900, 622, .9) + candle(1340, 622, .9)
    # alexei
    b += shadow(300, 880, 100) + alexei(330, 890, 1.55, 1, arm=[(34, 60), (96, 14)], arm2=[(-4, 66), (-20, 70)], tilt=-4)
    return b


# ============================================================ 23
def cow(x, y, s=1.0, flip=1, col="#f0ece4", spot="#3a2a22"):
    b = ""
    for dx in (-60, -34, 38, 64):
        b += rect(dx - 7, -50, 14, 50, col if dx in (-34, 38) else "#d8d2c8") + rect(dx - 8, -10, 16, 10, "#2a2018")
    b += ell(0, -96, 98, 48, col) + ell(-30, -104, 26, 18, spot) + ell(46, -88, 22, 20, spot) + ell(-62, -80, 16, 12, spot)
    b += ell(-8, -54, 22, 14, "#e8a8a0") + path("M-94 -108 C-120 -90 -118 -60 -112 -40", "none", spot, 6) + circ(-112, -36, 7, spot)
    b += path("M80 -118 L120 -134 L132 -108 L130 -82 L96 -72 Z", col) + ell(128, -88, 18, 15, "#e8b0a8") + circ(126, -126, 4, INK) + path("M92 -130 l-10 -22 M112 -136 l6 -22", "none", "#d8c8a0", 6) + ell(94, -122, 12, 7, spot)
    return g(b, x, y, s, flip)


def nightcap(x, y, s=1.0, flip=1, tall=1.0):
    hy = -(140 + 122) * tall - 40 - 24
    b = path("M-22 0 C-24 -30 6 -44 28 -28 C42 -16 46 6 42 22 L30 20 C32 4 26 -6 16 -4 L24 0 Z", "#f4f0e6") + rect(-24, -6, 48, 9, "#d8d2c4", 3) + circ(40, 24, 7, "#f4f0e6")
    return g(b, x + flip * 6 * s, y + hy * s, s, flip)


@pic("23_german_farm")
def p23():
    b = vgrad(0, 0, W, 520, "#8cbce8", "#f0ecd0") + ell(300, 120, 140, 26, "#fff", op(.85)) + ell(1200, 160, 170, 28, "#fff", op(.8)) + glow(1400, 120, 300, "#fff6d0", .5)
    b += hill(440, "#9ab870", 3, 30) + hill(500, "#7aa850", 7, 26) + hill(570, "#5a9040", 12, 20)
    # fields stripes
    b += path("M0 560 L1600 520 L1600 590 L0 640 Z", "#c8b04a", None, 0, op(.7)) + path("M0 640 L1600 590 L1600 640 L0 700 Z", "#8aa84a", None, 0, op(.8))
    # barn left-back
    b += rect(80, 330, 380, 230, "#9a2a24") + path("M60 336 L270 230 L480 336 Z", "#5a2a20") + rect(210, 410, 120, 150, "#6a1a18") + line(210, 410, 330, 560, "#e8e0cc", 6) + line(330, 410, 210, 560, "#e8e0cc", 6) + rect(210, 410, 120, 150, "none", 0, 'stroke="#e8e0cc" stroke-width="6"')
    b += rect(100, 560, 340, 10, "#2a1a14")
    # house right-back (half-timbered)
    b += rect(980, 340, 420, 230, "#efe6d0") + path("M950 346 L1190 230 L1430 346 Z", "#a8503a") + rect(1160, 230, 36, 60, "#8a7a6a")
    b += "".join(rect(980 + k * 105, 340, 10, 230, "#4a2e1c") for k in range(5)) + rect(980, 440, 420, 10, "#4a2e1c") + rect(980, 560, 420, 10, "#4a2e1c")
    b += "".join(rect(1020 + k * 150, 370, 56, 60, "#6a8ab0") + rect(1016 + k * 150, 366, 64, 6, "#4a2e1c") + rect(1006 + k * 150, 430, 84, 14, "#a8503a") for k in range(3)) + rect(1170, 470, 56, 100, "#6a3a20")
    b += tree(860, 600, 280, seed=5, leaf=("#4a7a34", "#5a8a3e", "#3a6a2c")) + tree(560, 590, 200, seed=9, leaf=("#5a8a3e", "#6a9a46", "#4a7a34"))
    b += rect(0, 600, W, 300, "#6a9a44") + vgrad(0, 600, W, 300, "#78a84c", "#44702c") + path("M600 900 C700 800 900 700 1200 640 L1260 650 C980 720 860 820 820 900 Z", "#c8b48a")
    # fence
    for x in range(0, 700, 80):
        b += rect(x, 600, 10, 60, "#8a6a3a") 
    b += rect(0, 618, 700, 8, "#8a6a3a") + rect(0, 640, 700, 8, "#8a6a3a")
    # cows
    b += cow(300, 700, .7, 1) + cow(480, 680, .55, -1, "#c8683a", "#f0ece4") + cow(1500, 720, .7, -1)
    # haystack
    b += ell(160, 700, 90, 22, "#8a6a30", op(.4)) + path("M70 700 C70 600 250 600 250 700 Z", "#d8b050") + "".join(line(80 + k * 24, 690, 100 + k * 28, 630 + (k % 3) * 8, "#b8903a", 3) for k in range(6))
    # father with pitchfork and boy
    fx, fy, fs = 860, 840, 1.35
    b += shadow(fx, fy, 100)
    b += man(fx, fy, fs, 1, coat="#efe9dc", trousers="#7a5a38", hair="#bdb8b0", style="short", moust=None, wide=1.0, tall=.98, shirt="#d8d2c4", arm=[(20, 60), (50, 60)], arm2=[(10, 60), (36, 90)])
    b += nightcap(fx, fy, fs, 1, .98)
    hx = fx + 50 * fs
    b += line(hx, fy - 8, hx + 10, fy - 330, "#6a4a2a", 8) + path(f"M{hx+10-22} {fy-370} L{hx+10-22} {fy-330} L{hx+10+22} {fy-330} L{hx+10+22} {fy-370}", "none", "#8a8a90", 6) + line(hx + 10, fy - 370, hx + 10, fy - 330, "#8a8a90", 6)
    b += shadow(1120, 860, 50) + misha(1130, 860, 2.0, -1, arm=[(10, 50), (-20, 70)])
    b += rect(1170, 820, 40, 34, "#8a8a90", 4) + path("M1172 820 C1180 800 1200 800 1208 820", "none", "#4a4a50", 4)
    return b


# ============================================================ 24
@pic("24_park_lake_polina")
def p24():
    b = vgrad(0, 0, W, 420, "#3a3a7a", "#f0a870") + glow(800, 400, 700, "#ffc878", .6) + circ(800, 410, 50, "#ffe8b0") 
    b += ell(300, 120, 160, 26, "#f0b090", op(.6)) + ell(1260, 150, 200, 28, "#f0a888", op(.6))
    b += hill(380, "#4a4a68", 3, 16) + "".join(tree(x, 440, 200 + (x % 70), leaf=("#26343a", "#2e4040", "#1e2c34"), seed=x) for x in (40, 160, 300, 440, 1160, 1290, 1420, 1540))
    # lake
    b += vgrad(0, 430, W, 260, "#d89a70", "#3a3a68") + "".join(ell(800, 440 + i * 36, 90 - i * 6 + (i % 2) * 20, 6, "#ffe8b0", op(.5 - i * .05)) for i in range(5))
    b += "".join(ell(x, 470 + (x % 90), 130, 4, "#fff0d0", op(.18)) for x in range(100, 1500, 260))
    # reflections of trees
    b += "".join(ell(x, 460, 70, 18, "#1e2c34", op(.55)) for x in (40, 160, 300, 440, 1160, 1290, 1420, 1540))
    # swans
    b += swan(330, 585, 1.2, 1) + swan(790, 550, 1.3, 1) + swan(820, 606, 0.9, -1) + swan(1100, 540, 1.1, 1) + swan(1200, 575, .8, 1)
    # shore bank
    b += path("M0 690 C300 650 600 700 900 670 C1200 650 1400 700 1600 670 L1600 900 L0 900 Z", "#4a6a38") + vgrad(0, 700, W, 200, "#4a6a38", "#2a4020") + path("M0 700 C300 690 600 720 900 700 C1200 690 1400 720 1600 700 L1600 730 L0 730 Z", "#6a8a48", None, 0, op(.6))
    b += tufts(8, 720, 880, 18, "#6a9a40") + "".join(path(f"M{x} 700 l-4 -50 M{x+8} 700 l6 -60 M{x+16} 700 l-2 -44", "none", "#5a7a38", 4) for x in (100, 230, 1380, 1490))
    b += path("M300 900 C500 820 700 780 900 790 C1100 780 1300 830 1400 900 Z", "#c8a878", None, 0, op(.6))
    b += glow(800, 700, 600, "#ffc878", .2)
    b += shadow(560, 880, 100) + alexei(560, 885, 1.5, 1, arm=[(30, 70), (84, 24)], arm2=[(-10, 66), (-20, 70)])
    b += shadow(940, 880, 100) + polina(940, 885, 1.45, -1, arm=[(14, 60), (-10, 84)], arm2=[(-10, 60), (14, 86)])
    return b


# ============================================================ 25
@pic("25_polina_close_talk")
def p25():
    b = vgrad(0, 0, W, 700, "#f0b868", "#f8e0a8") + glow(240, 360, 760, "#fff0b8", .8) + circ(240, 360, 70, "#fff6d8")
    b += hill(560, "#c8a860", 4, 26) + hill(640, "#a89050", 8, 20)
    r = R(25)
    # chestnut trunks and golden foliage
    for x, w_ in ((60, 120), (420, 80), (700, 60), (1180, 90), (1480, 140)):
        b += rect(x - w_ / 2, 0, w_, 780, "#3a2a1c") + rect(x - w_ / 2 + 6, 0, 8, 780, "#5a4028", 0, op(.7)) + path(f"M{x-w_/2:.0f} 780 L{x-w_:.0f} 840 L{x+w_:.0f} 840 L{x+w_/2:.0f} 780 Z", "#3a2a1c")
    for _ in range(40):
        b += ell(r.uniform(0, W), r.uniform(-20, 200), r.uniform(60, 130), r.uniform(30, 60), r.choice(["#c8982c", "#d8b040", "#e0a840", "#b88a28"]), op(.92))
    b += rect(0, 700, W, 200, "#8a6a38") + vgrad(0, 700, W, 200, "#b8985a", "#5a4224") + path("M0 760 C400 730 1200 730 1600 760 L1600 790 C1200 760 400 760 0 790 Z", "#d8b878", None, 0, op(.4))
    b += "".join(ell(r.uniform(0, W), r.uniform(720, 880), r.uniform(14, 28), 5, r.choice(["#c8982c", "#a86a28", "#d8b040"]), op(.8)) for _ in range(30))
    b += glow(800, 500, 800, "#ffd078", .25)
    b += shadow(560, 905, 140) + alexei(560, 905, 1.85, 1, arm=[(36, 70), (104, 20)], arm2=[(-8, 64), (40, 70)], tilt=-3)
    b += shadow(1060, 905, 140) + polina(1060, 905, 1.8, -1, arm=[(14, 56), (-34, 82)], arm2=[(-10, 56), (28, 84)])
    return b


if __name__ == "__main__":
    import sys
    render_all(sys.argv[1:] or None)

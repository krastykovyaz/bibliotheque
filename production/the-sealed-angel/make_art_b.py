#!/usr/bin/env python3
"""Painter b: chapters 6-9 of The Sealed Angel (morning at the works, the lamb dream, Marai, the official and the traders, the seizure of the icons, bishop, engineer's study)."""
from artlib import *
from scenery import *
from heroes import *


# ------------------------------------------------------------------ own helpers
def shadow(x, y, rx, o=.35):
    return ell(x, y, rx, rx * .12, "#000", op(o))


def angel_icon(x, y, s=1.0, damaged=False, rot=0, lit=True):
    """The icon of the guardian Angel on a board (about 200x280 at s=1; centre at x,y): gold ground, white wings with azure undersides, red robe,
    cross in the right hand, sword of fire in the left, fair curls; damaged = dark smeared face and streaks (no writing)."""
    b = rect(-100, -140, 200, 280, "#4a2e1c", 6) + rect(-90, -130, 180, 260, "#b88a34", 4) + rect(-82, -122, 164, 244, "#d4a64a", 2)
    b += path("M-82 -122 L82 -122 L82 122 L-82 122 Z", "none", "#8a2a24", 5)
    # wings: azure underside behind, white feathers in front
    for d in (-1, 1):
        b += path(f"M{d*18} -22 C{d*70} -100 {d*96} -120 {d*86} -40 C{d*84} 6 {d*60} 40 {d*30} 52 Z", "#3f7fb8")
        b += path(f"M{d*20} -26 C{d*60} -92 {d*84} -108 {d*76} -44 C{d*74} -4 {d*52} 28 {d*28} 40 Z", "#f4f1e8")
        b += "".join(path(f"M{d*(24+i*10)} {-6+i*10} L{d*(64+i*4)} {-34+i*14}", "none", "#c8c6bc", 2) for i in range(4))
    b += path("M-40 -22 C-20 -34 20 -34 40 -22 L52 108 L-52 108 Z", "#a02a2a") + path("M-34 -16 L34 -16 L40 12 L-40 12 Z", "#c24a3a") + path("M-4 -16 L4 -16 L8 108 L-8 108 Z", "#7a1c1c")
    b += circ(0, -60, 60, "#e8c060", op(.5)) + circ(0, -60, 44, "#f0d27a") + circ(0, -60, 44, "none", 'stroke="#b8862c" stroke-width="3"')
    face = ell(0, -58, 20, 25, "#e8c4a0")
    curls = "".join(circ(math.cos(a) * 25, -62 + math.sin(a) * 28, 9, "#e2b45c") for a in [i * math.pi / 5 + math.pi * .1 for i in range(9)] if True)
    b += curls + face + circ(-7, -60, 2, INK) + circ(7, -60, 2, INK) + path("M-6 -46 Q0 -42 6 -46", "none", "#a06a50", 2)
    # cross (viewer's left hand side) and sword of fire
    b += rect(-61, -74, 5, 116, "#d8b04a") + rect(-77, -46, 36, 5, "#d8b04a") + circ(-58, 6, 8, "#e8c4a0")
    b += path("M52 8 L56 -88 L64 8 Z", "#ff8a30") + path("M56 4 L58 -62 L61 4 Z", "#ffe070") + rect(46, 6, 24, 5, "#d8b04a") + circ(58, 14, 8, "#e8c4a0")
    if damaged:
        b += path("M-26 -76 C-10 -90 18 -84 26 -66 C34 -44 20 -30 0 -28 C-22 -30 -34 -52 -26 -76 Z", "#1c1210", e=op(.88))
        b += path("M-18 -40 C-26 -10 -22 20 -30 60 M10 -34 C16 0 8 30 16 70", "none", "#2a1c14", 7, op(.55))
        b += "".join(circ(x_, y_, r_, "#2a1c14", op(.6)) for x_, y_, r_ in ((-30, -34, 7), (22, -20, 5), (-6, -8, 6)))
    if lit:
        b += glow(0, 0, 190, "#ffc873", .18)
    return g(b, x, y, s, 1, f'transform-origin="0 0"') if not rot else f'<g transform="translate({x:.0f} {y:.0f}) rotate({rot}) scale({s:.3f})">{b}</g>'


def saint_icon(x, y, s=1.0, robe="#8a2a24", ground="#d4a64a", hair="#4a3424"):
    b = rect(-60, -86, 120, 172, "#4a2e1c", 4) + rect(-52, -78, 104, 156, ground, 3)
    b += circ(0, -38, 28, "#f0d27a") + circ(0, -34, 14, "#d8b090") + path("M-30 78 L-28 -4 Q0 -20 28 -4 L30 78 Z", robe) + circ(0, -34, 15, "none", f'stroke="{hair}" stroke-width="4"')
    return g(b, x, y, s)


def icon_row(x0, y, n, gap, s=.5, seed=1):
    r = R(seed)
    cols = ["#8a2a24", "#2f5a7a", "#3f6a4a", "#6a2a5a", "#a05a2a"]
    return "".join(saint_icon(x0 + i * gap, y, s, r.choice(cols), r.choice(["#d4a64a", "#c8923a", "#b88a34"])) for i in range(n))


def logwall(x0, y0, x1, y1, base="#6e4a2e", step=48):
    """A timber wall of horizontal logs."""
    b = rect(x0, y0, x1 - x0, y1 - y0, base)
    r = R(7)
    y = y0
    k = 0
    while y < y1:
        col = ["#7a5434", "#6a4528", "#74502f"][k % 3]
        b += rect(x0, y, x1 - x0, step - 4, col) + rect(x0, y + step - 6, x1 - x0, 5, "#2a1810", 0, op(.55)) + rect(x0, y + 4, x1 - x0, 5, "#ffffff", 0, op(.05))
        for _ in range(3):
            b += path(f"M{r.uniform(x0, x1):.0f} {y+r.uniform(10, step-12):.0f} q30 -4 60 0", "none", "#00000030", 2)
        y += step
        k += 1
    return b


def plank_floor(fy, col="#6a4a30", dark="#2a1a12"):
    b = vgrad(0, fy, W, H - fy, col, dark)
    b += "".join(line(800 + (x - 800) * .5, fy, x, H, "#00000050", 3) for x in range(-700, 2400, 160))
    b += "".join(line(0, fy + k * k * 9 + 14, W, fy + k * k * 9 + 14, "#0000002a", 2) for k in range(1, 8))
    return b


def doorway(x, y, w, h, inside="#1a1218", frame="#3a2416"):
    return rect(x - 14, y - 14, w + 28, h + 14, frame) + rect(x, y, w, h, inside)


def bed(x, y, s=1.0):
    b = rect(-170, -70, 340, 70, "#4a2c1c", 6) + rect(-176, -150, 24, 150, "#3a2216") + rect(152, -110, 24, 110, "#3a2216")
    b += path("M-150 -70 C-150 -110 150 -110 150 -70 Z", "#d8d0c0") + path("M-30 -86 C0 -112 100 -108 150 -78 L150 -50 L-30 -50 Z", "#7a4a54") + ell(-110, -92, 44, 16, "#f0eadc")
    return g(b, x, y, s)


def lectern(x, y, s=1.0):
    b = path("M-50 -150 L50 -150 L40 -120 L-40 -120 Z", "#4a3020") + rect(-6, -120, 12, 100, "#3a2216") + rect(-40, -22, 80, 22, "#3a2216") + rect(-34, -166, 68, 18, "#e8dcc0") + path("M-34 -166 L34 -166 L28 -150 L-28 -150 Z", "#b8a070")
    return g(b, x, y, s)


def lamp_small(x, y, s=1.0):
    """A small hanging or standing icon-lamp (red glass) with a flame; (x, y) = the flame centre."""
    return glow(x, y, 160 * s, "#ff9a50", .5) + g(path("M-10 0 L10 0 L6 22 L-6 22 Z", "#b0302a") + path("M0 -22 C8 -8 4 0 0 2 C-4 0 -8 -8 0 -22 Z", "#ffd04a"), x, y, s)


def hang_lamp(x, y0, y1, s=1.0):
    return line(x, y0, x, y1, "#2a1a10", 3) + lamp_small(x, y1 + 6, s)


def wing_candle(x, y, s=1.0):
    return candle(x, y, s)


def kamilavka(x, y):
    """A bishop's black cylindrical cap on a head centred at (x, y), local figure coordinates."""
    return path(f"M{x-23} {y-8} L{x-26} {y-52} L{x+28} {y-52} L{x+26} {y-8} Z", "#16141a") + rect(x - 30, y - 56, 62, 8, "#241f28", 3) + path(f"M{x-27} {y-8} L{x+27} {y-8}", "none", "#3a3440", 3)


def bishop_c(x, y, s=1.0, flip=1, sit=False, **k):
    tall = 1.04
    sh = (-100 if sit else -140 * tall) - 122 * tall
    k.setdefault("coat", "#16141a")
    return bishop(x, y, s, flip, sit=sit, **k) + g(kamilavka(6, sh - 40), x, y, s * 1.04, flip)


def post_beard_official(x, y, s=1.0, flip=1, **k):
    k.setdefault("coat", "#2f4a3a")
    return man(x, y, s * 1.08, flip, trousers="#222428", hair="#16120e", style="short", beard=("#16120e", 66), hat="cap", wide=1.15, **k)


def kneel_marai(x, y, s=1.0, flip=1):
    """Marai kneeling / sitting back on his heels: the sit pose with a black caftan skirt over the legs."""
    b = marai(0, 0, 1, 1, sit=True, arm=[(30, 70), (70, 112)], arm2=[(20, 80), (60, 120)], tilt=8)
    skirt = path("M-60 -112 L50 -112 C100 -90 120 -40 128 -4 L-70 -4 Z", "#26232a") + path("M30 -90 C60 -70 90 -40 108 -6", "none", "#00000040", 5)
    return g(b + skirt, x, y, s, flip)


def sofa(x, y, w=380, col="#5a2a34"):
    return rect(x - w / 2, y - 120, w, 130, col, 14) + rect(x - w / 2 - 22, y - 90, 40, 100, "#4a1e28", 14) + rect(x + w / 2 - 18, y - 90, 40, 100, "#4a1e28", 14) + rect(x - w / 2 + 20, y - 56, w - 40, 56, "#6e3642", 10) + rect(x - w / 2 + 14, y - 9, w - 28, 10, "#2a1810")


def desk(x, y, w=520, col="#4a2e20"):
    """Desk seen from the front; y = top surface."""
    b = rect(x - w / 2, y, w, 26, col, 4) + rect(x - w / 2 + 18, y + 26, w - 36, 150, "#3a2216") + rect(x - w / 2 + 40, y + 40, 150, 100, "#2e1a10", 4) + rect(x + w / 2 - 190, y + 40, 150, 100, "#2e1a10", 4)
    b += circ(x - w / 2 + 115, y + 90, 6, GOLD) + circ(x + w / 2 - 115, y + 90, 6, GOLD)
    return b


def plans(x, y, w=200, rot=-3):
    b = path(f"M{-w/2} 0 L{w/2} -10 L{w/2+10} 40 L{-w/2+10} 50 Z", "#e8e4d4") + path(f"M{-w/2+16} 10 L{w/2-20} 4 M{-w/2+20} 24 L{w/2-10} 18 M{-w/2+24} 36 L{w/2-30} 32", "none", "#6a7a96", 2)
    b += circ(-20, 18, 22, "none", 'stroke="#6a7a96" stroke-width="2"') + line(-20, 18, 14, 4, "#6a7a96", 2)
    return f'<g transform="translate({x:.0f} {y:.0f}) rotate({rot})">{b}</g>'


def bookcase(x, y, w, h, seed=1, framed=False):
    r = R(seed)
    b = rect(x, y, w, h, "#3a2216") + rect(x + 8, y + 8, w - 16, h - 16, "#241410")
    rows = 4
    rh = (h - 16) / rows
    for i in range(rows):
        yy = y + 8 + i * rh
        xx = x + 14
        while xx < x + w - 30:
            bw = r.uniform(10, 22)
            bh = r.uniform(rh * .6, rh * .9)
            b += rect(xx, yy + rh - bh - 6, bw, bh, r.choice(["#6a2a2a", "#2f4a6a", "#3f5a3a", "#8a6a34", "#4a3a5a", "#7a4a34"]))
            xx += bw + 1
        b += rect(x + 8, yy + rh - 6, w - 16, 6, "#4a2e1c")
    return b


def green_curtain(x, y, w, h):
    b = rect(x, y, w, h, "#2a5a44")
    b += "".join(path(f"M{x+i*w/7:.0f} {y} L{x+i*w/7+6:.0f} {y+h}", "none", "#1a3e2e", 6, op(.6)) for i in range(8))
    b += rect(x - 6, y - 10, w + 12, 12, "#8a6a30") + path(f"M{x+w*.5:.0f} {y+30} Q{x+w*.5:.0f} {y+h*.5:.0f} {x+w*.5+30:.0f} {y+h*.8:.0f}", "none", "#d9b05a", 4)
    return b


def office_bg(night=True, fy=640, sconce=True):
    b = wall("#4a3a30", "#523f34", "#2a1a14", fy)
    b += rect(0, fy - 150, W, 12, "#2a1a12") + rect(0, fy - 138, W, 138, "#00000026")      # dado
    return b


def frame_pic(x, y, w, h, kind):
    """An English framed picture: kind = 'sea', 'hunt', 'bridge' (no writing)."""
    b = rect(x, y, w, h, "#7a5a28", 3) + rect(x + 8, y + 8, w - 16, h - 16, "#e8e0cc")
    if kind == "sea":
        b += vgrad(x + 14, y + 14, w - 28, h - 28, "#8fb0cc", "#d8e4ea") + path(f"M{x+14} {y+h*.62:.0f} q{w*.12:.0f} -12 {w*.24:.0f} 0 t{w*.24:.0f} 0 t{w*.24:.0f} 0 L{x+w-14} {y+h-14} L{x+14} {y+h-14} Z", "#3a6a8a") + path(f"M{x+w*.4:.0f} {y+h*.6:.0f} l{w*.1:.0f} {-h*.3:.0f} l{w*.1:.0f} {h*.3:.0f} Z", "#f4efe0")
    elif kind == "hunt":
        b += rect(x + 14, y + 14, w - 28, h - 28, "#8a9a6a") + path(f"M{x+14} {y+h*.6:.0f} Q{x+w*.5:.0f} {y+h*.4:.0f} {x+w-14} {y+h*.6:.0f} L{x+w-14} {y+h-14} L{x+14} {y+h-14} Z", "#4e6a3a") + ell(x + w * .4, y + h * .62, w * .12, h * .1, "#6a3c24") + ell(x + w * .62, y + h * .66, w * .1, h * .09, "#3a2a20")
    else:
        b += vgrad(x + 14, y + 14, w - 28, h - 28, "#d8d4c0", "#a8b4b8") + rect(x + 14, y + h * .62, w - 28, h * .3, "#6a8a9a") + path(f"M{x+14} {y+h*.58:.0f} Q{x+w*.5:.0f} {y+h*.3:.0f} {x+w-14} {y+h*.58:.0f}", "none", "#3a3a40", 4)
    return b


def river_bg(y0, y1, near="#6a8aa0", far="#a8c0cc"):
    return vgrad(0, y0, W, y1 - y0, far, near)


def ripples(seed, y0, y1, n, col="#e8f0f4", o=.5):
    r = R(seed)
    return "".join(path(f"M{r.uniform(0,W):.0f} {r.uniform(y0,y1):.0f} q16 -6 32 0 q16 6 32 0", "none", col, 3, op(f"{r.uniform(.2,o):.2f}")) for _ in range(n))


def pier(x, y, w, h, col="#8a8c90"):
    """A granite bridge pier of squared blocks with a cutwater; y = waterline."""
    b = path(f"M{x-w/2} {y} L{x-w/2} {y-h} L{x+w/2} {y-h} L{x+w/2} {y} L{x+w/2-20} {y+12} L{x-w/2+20} {y+12} Z", col)
    rows = int(h / 38)
    for i in range(rows):
        yy = y - h + i * 38
        b += line(x - w / 2, yy, x + w / 2, yy, "#00000040", 3)
        off = 0 if i % 2 else w / 4
        for xx in range(int(x - w / 2 + off), int(x + w / 2), int(w / 2)):
            b += line(xx, yy, xx, yy + 38, "#00000030", 3)
    return b


def scaffold(x, y, w, h, col="#8a6a42"):
    b = ""
    for i in range(0, int(w) + 1, int(w / 3)):
        b += line(x + i, y, x + i, y - h, col, 9)
    for j in range(1, 4):
        b += line(x, y - h * j / 3.2, x + w, y - h * j / 3.2, col, 7)
    b += line(x, y, x + w, y - h * .6, col, 6) + line(x + w, y, x, y - h * .6, col, 6)
    return b


def jew_trader(x, y, s=1.0, flip=1, **k):
    return jewish_trader(x, y, s, flip, **k)


def banknotes(x, y, s=1.0):
    """A roll of banknotes tied with a string (pale green-grey paper)."""
    return g(rect(-22, -9, 44, 18, "#b8c4a0", 4) + rect(-22, -9, 8, 18, "#9aa886", 3) + line(0, -9, 0, 9, "#6a7a5a", 3), x, y, s)


def seal(x, y, s=1.0):
    return g(rect(-8, -26, 16, 26, "#2a2420", 3) + ell(0, 2, 16, 7, "#b58a42") + ell(0, 2, 11, 4, "#8a2a24"), x, y, s)


def hand_xy(sh_y, d):
    return d


# ------------------------------------------------------------------ pictures
def c06_morning_work():
    b = sky("morning") + sun(260, 330, 54) + clouds(3, 4, 60, 220, "#fff2e0", .5)
    b += hill(430, "#8a9a8a", 11, 18) + river_bg(450, 640, "#7a9ab0", "#d8d4c0") + ripples(2, 470, 630, 26)
    # the half-built pier with scaffolding and a derrick
    b += pier(560, 560, 200, 190, "#9a9a9c") + pier(930, 560, 160, 120, "#9a9a9c")
    b += scaffold(430, 372, 260, 210) + line(560, 372, 560, 160, "#6a4a2a", 12) + line(560, 170, 700, 380, "#6a4a2a", 7) + line(560, 180, 460, 230, "#6a4a2a", 5) + line(640, 280, 640, 420, "#3a2a1c", 3)
    b += rect(626, 420, 28, 26, "#8a8c90")
    b += ground(600, "#8a8a6a", "#5a5a44", 6, "#6a6a4a")
    # stone blocks
    for (bx, by, bw, bh) in ((120, 700, 190, 86), (250, 760, 150, 70), (1100, 790, 200, 90), (1330, 700, 150, 70), (60, 800, 120, 80)):
        b += rect(bx, by, bw, bh, "#a0a0a2", 3) + rect(bx, by, bw, 12, "#c0c0c0", 0, op(.5)) + rect(bx, by + bh - 8, bw, 8, "#00000030")
    b += scaffold(1240, 650, 220, 190)
    # masons at work
    b += mason(190, 700, 1.0, 1, coat="#c8c0ae", arm=[(30, 60), (68, 90)], arm2=[(40, 70), (70, 100)]) + line(274, 612, 258, 640, "#4a4a50", 6)
    b += mason(420, 780, 1.1, -1, coat="#b8b0a0", hair="#3a2a1c", arm=[(-4, 70), (30, 40)], arm2=[(30, 70), (60, 60)])
    b += mason(760, 700, .85, 1, coat="#a8a090", hair="#6a5030", arm=[(24, 80), (40, 40)])
    b += mason(1360, 690, .9, -1, coat="#b0a898", hair="#2a2220", arm=[(26, 40), (58, 20)])
    # Mark and Luka
    b += mark(1000, 830, 1.12, 1, arm=[(20, 70), (40, 100)]) + luka(1190, 836, 1.12, -1, coat="#7a4a44", arm=[(10, 80), (24, 120)], tilt=-4)
    b += shadow(1000, 830, 50) + shadow(1190, 836, 56)
    # the porch with Mikhailitsa, small, far right
    b += wallhouse(1500, 640, .6, "#d8ccb0", "#6a4a3a") + rect(1460, 598, 110, 12, "#5a4a3a") + mikhailitsa(1456, 606, .4, 1, sit=True)
    return svg(b)


def c06_the_dream_and_the_lamb():
    b = wall("#3a2a2a", "#432f30", "#20120e", 640)
    b += rect(0, 520, W, 12, "#2a1a14") + logwall(0, 0, 330, 640, "#5a3a26", 52) * 0
    # prayer-room door at the right, open, lit by an icon lamp
    b += doorway(1060, 150, 340, 490, "#6a4a30") + rect(1060, 150, 340, 490, "#7a5434") + vgrad(1074, 164, 312, 470, "#3a2418", "#8a5a34")
    b += glow(1220, 380, 380, "#ffb060", .6) + saint_icon(1140, 330, .8, "#2f5a7a") + angel_icon(1270, 360, .62) + hang_lamp(1228, 168, 200, 1.3)
    b += plank_floor(640, "#4a3022", "#180e0c") + ell(1220, 700, 240, 34, "#ffb870", op(.3))
    # bed with the couple
    b += bed(500, 760, 1.5)
    b += g(path("M-30 -80 C-6 -110 90 -108 140 -80 L140 -60 L-30 -60 Z", "#d8d0c0"), 500, 760, 1.5)
    # Luka asleep: head on pillow, beard, blanket
    b += ell(380, 640, 38, 40, "#e4b89a") + path("M350 652 C360 700 410 700 420 660 Z", "#4a4442") + ell(380, 620, 40, 22, "#3a3230") + ell(520, 700, 140, 36, "#7a4a54")
    # Mikhailitsa sits up in nightdress
    b += mikhailitsa(610, 712, 1.28, -1, dress="#e8e2d0", hat=None, sit=True, arm=[(10, 60), (-10, 104)])
    # the little lamp on a stool
    b += rect(780, 640, 70, 90, "#3a2216") + rect(768, 628, 94, 14, "#4a2e1c") + lamp(815, 628, .45, "#b04a3a")
    # the lamb in the doorway
    b += shadow(1200, 656, 80, .5)
    b += ell(1180, 616, 66, 40, "#f2eee2") + "".join(circ(1130 + i * 22, 596 + (i % 2) * 14, 24, "#f6f2e8") for i in range(6))
    b += rect(1140, 636, 10, 28, "#b8b0a0") + rect(1170, 640, 10, 24, "#b8b0a0") + rect(1214, 640, 10, 24, "#b8b0a0") + rect(1238, 634, 10, 28, "#b8b0a0")
    b += ell(1262, 580, 26, 22, "#f2eee2") + path("M1270 570 L1292 590 L1270 596 Z", "#d8b8a0") + circ(1266, 576, 3, INK) + path("M1252 562 q-16 -10 -22 8 q10 10 22 2 Z", "#e0d4c0")
    b += glow(500, 430, 260, "#ffb870", .22)
    return svg(b)


def c06_marai_over_the_angel():
    b = wall("#5a4638", "#634c3c", "#3a2a20", 620)
    b = rect(0, 0, W, 620, "#7a5a40") + logwall(0, 0, W, 620, "#7a5a40", 50)
    b += rect(0, 0, W, 620, "#d8a090", 0, op(.12))
    # window with dawn river and boat
    b += window(1000, 130, 340, 300, ("#6a6a98", "#f4b890"), rain=False, garden=False, curtain=None)
    b += rect(1000, 330, 340, 100, "#7a8aa8", 0, op(.9)) + ripples(4, 340, 420, 8) + boat(1170, 390, .35, 1, hull="#3a2a1c") + rect(1000, 128, 340, 6, "#2a1a14", 0, op(0))
    b += glow(1170, 280, 420, "#ffc8a0", .35)
    # icons on the walls and a small lamp
    b += icon_row(130, 250, 3, 130, .62, 3) + hang_lamp(420, 100, 170, 1.0) + angel_icon(780, 270, .45)
    b += plank_floor(620, "#5a4028", "#201410") + ell(800, 780, 520, 60, "#f4c0a0", op(.16))
    # the pillar of twelve bricks with a clean cloth, the icon on it, lying (tilted)
    pillar = ""
    for i in range(12):
        row, col = divmod(i, 3)
        pillar += rect(660 + col * 54 - (row % 2) * 14, 714 - row * 22, 50, 20, "#a04a30" if (i % 2) else "#b05a38", 2)
    b += shadow(740, 735, 150, .4) + pillar + path("M650 622 L850 622 L864 646 L640 646 Z", "#f4f0e4") + angel_icon(750, 602, .5, damaged=False, rot=-84)
    b += glow(750, 640, 200, "#ffd890", .2)
    # Marai kneeling, Luka and Mikhailitsa behind
    b += luka(1010, 760, 1.1, -1, arm=[(0, 80), (6, 118)]) + mikhailitsa(1150, 770, 1.05, -1, arm=[(8, 60), (-12, 80)], arm2=[(-8, 60), (-24, 70)])
    b += shadow(560, 790, 120, .5) + kneel_marai(560, 790, 1.32, 1)
    return svg(b)


def c07_official_and_the_jews():
    b = rect(0, 0, W, H, "#1c1218") + wall("#2a1c20", "#301f24", "#1a0f0c", 640)
    b += glow(620, 470, 800, "#ff9a50", .38) + plank_floor(640, "#3a2418", "#120a08")
    # a window, black night
    b += window(120, 120, 240, 300, ("#080c18", "#1c2444"), rain=False, garden=False, curtain=None)
    # table with candle, ledger, seal
    b += table(660, 560, 460, 180, "#4a2a2a") + candle(640, 548, 1.3) + seal(760, 546, 1.0) + rect(520, 530, 70, 14, "#d8c8a0") + rect(520, 524, 70, 6, "#8a6a40")
    # the stout official behind the table, seated
    b += official(660, 700, 1.3, -1, sit=True, seat="#3a2216", chain=True, arm=[(-14, 70), (-34, 112)], arm2=[(10, 70), (22, 104)])
    b += g(rect(-10, -4, 20, 6, "#d9b45c"), 0, 0)
    # doorway at the right and the crowd of small traders
    b += doorway(1180, 200, 280, 440, "#2a1a1c") + glow(1320, 440, 300, "#e0a070", .18)
    xs = [(1120, 700, 1.0), (1260, 690, .92), (1400, 700, .95), (1470, 640, .8), (960, 760, 1.05)]
    for i, (x, y, s) in enumerate(xs):
        b += shadow(x, y, 46, .4) + jew_trader(x, y, s, -1, arm=[(-28, 54), (-60, 40)] if i % 2 == 0 else [(-20, 60), (-50, 56)], arm2=[(-6, 60), (-26, 70)])
        b += banknotes(x - 60 * s, y - 232 * s if False else y - 190 * s, .9)
    b += light_pool(700, 780, 440, 50, "#ffc070", .2)
    return svg(b)


def c07_official_locked_in():
    b = wall("#8a7a6a", "#907f70", "#4a3828", 650)
    b += rect(0, 0, W, 8, "#2a1a12")
    # big window at the right with a town street seen through it
    wx, wy, ww, wh = 900, 90, 600, 440
    street = vgrad(wx, wy, ww, wh, "#aebcc8", "#d8d4c4") + rect(wx, wy + 250, ww, 190, "#b8a888")
    for i, (hx, hh, col, sh_) in enumerate(((wx + 10, 200, "#c8b48e", "#6a4a34"), (wx + 190, 240, "#b09a78", "#5a4a3a"), (wx + 380, 210, "#c0a884", "#6a4a34"))):
        street += rect(hx, wy + 260 - hh, 180, hh, col) + rect(hx + 20, wy + 260 - hh * .5, 140, hh * .5 - 6, sh_) + rect(hx - 8, wy + 260 - hh - 22, 196, 24, "#5a3a2a")
        street += "".join(line(hx + 20 + k * 23, wy + 260 - hh * .5, hx + 20 + k * 23, wy + 254, "#00000040", 2) for k in range(7))
    for (px, py, ps, fl) in ((wx + 100, wy + 440, .5, 1), (wx + 170, wy + 450, .5, -1), (wx + 250, wy + 432, .46, 1), (wx + 330, wy + 446, .5, -1), (wx + 410, wy + 436, .46, 1), (wx + 490, wy + 442, .5, -1)):
        street += jew_trader(px, py, ps, fl, arm=[(30 * fl * fl, -10), (46, -50)] if fl == 1 else [(-26, -10), (-44, -50)])
    b += rect(wx - 16, wy - 16, ww + 32, wh + 32, "#2a1a14") + street + line(wx + ww / 3, wy, wx + ww / 3, wy + wh, "#2a1a14", 12) + line(wx + 2 * ww / 3, wy, wx + 2 * ww / 3, wy + wh, "#2a1a14", 12) + line(wx, wy + wh * .4, wx + ww, wy + wh * .4, "#2a1a14", 10)
    b += rect(wx - 30, wy + wh + 14, ww + 60, 20, "#3a2618")
    b += plank_floor(650, "#6a4a30", "#2a1a12")
    b += light_pool(1000, 740, 380, 40, "#fff0c0", .18) + path("M880 600 L1500 600 L1560 900 L800 900 Z", "#fff0d0", e=op(.07))
    # bare table, official with head in hands
    b += table(520, 600, 480, 150, "#8a6a4a") + rect(380, 590, 40, 6, "#d8c8a0", 0, op(0))
    b += official(470, 770, 1.25, 1, sit=True, seat="#3a2216", tilt=14, arm=[(16, 40), (34, -34)], arm2=[(30, 60), (46, -10)])
    b += rect(570, 590, 46, 14, "#d8c8a0", 2) + seal(700, 596, 1.1)
    return svg(b)


def c07_the_lady_and_pimen():
    b = wall("#6a5a68", "#725f70", "#3a2a22", 650)
    # window, broad river view
    b += window(1000, 100, 420, 330, ("#9ab8d0", "#e8e4d4"), rain=False, garden=False, curtain="#7a2a3a")
    b += rect(1000, 290, 420, 140, "#7a9ab4") + ripples(6, 300, 420, 14) + hill(290, "#7a8a70", 3, 8, 1400) * 0
    b += rect(1000, 270, 420, 24, "#6a7a64") + line(1210, 100, 1210, 430, "#2a1a14", 10)
    b += plank_floor(650, "#6a4a38", "#2a1812") + rug(700, 800, 560, "#6e2a34")
    # sofa with the husband
    b += sofa(1170, 720, 400) + man(1180, 700, 1.12, -1, sit=True, coat="#3a3a4a", moust="#6a5a40", hair="#6a5a40", arm=[(10, 80), (-10, 100)], tilt=6, wide=1.05)
    b += rect(1018, 630, 40, 10, "#00000000")
    # the lady, tall in a fine dress, pointing sharply
    b += shadow(560, 800, 100) + woman(560, 800, 1.2, 1, dress="#2a4a6a", hair="#2a1c18", style="bun", wide=1.3, collar="#f4efe2", arm=[(60, 20), (130, -20)], arm2=[(-4, 70), (6, 110)], tilt=-3)
    # little Pimen twisting his cap
    b += shadow(260, 810, 56) + pimen(260, 810, 1.1, 1, tilt=5, arm=[(10, 70), (24, 100)], arm2=[(6, 80), (28, 100)]) + ell(300, 700, 14, 5, "#2a2a30")
    b += frame(150, 160, 220, 160, "#5a4a60") + lamp(840, 0, .01, halo=False)
    return svg(b)


def c07_pimen_red_in_the_corner():
    b = logwall(0, 0, W, 650, "#7a5434", 50) + rect(0, 0, W, 650, "#000", 0, op(.12))
    b += plank_floor(650, "#6a4a30", "#2a1a12")
    # a bench along the left wall, beams, a lamp
    b += rect(0, 480, 340, 18, "#4a2e1c") + rect(10, 498, 14, 160, "#3a2216") + rect(310, 498, 14, 160, "#3a2216")
    b += hang_lamp(800, 0, 150, 1.4) + glow(800, 300, 620, "#ffc873", .25)
    # corner: dark vertical joint shading at far left
    b += rect(0, 0, 90, 650, "#00000040") + icon_row(560, 190, 2, 140, .52, 5)
    # Pimen in the corner, red, blowing nose into a cloth; Luka scolding with a raised finger
    b += shadow(180, 790, 52) + pimen(180, 790, 1.2, 1, tilt=-6, arm=[(30, 40), (40, -30)], arm2=[(6, 70), (12, 100)]) + rect(220, 520, 28, 24, "#f4efe2", 4)
    b += shadow(560, 810, 66) + luka(560, 810, 1.2, -1, arm=[(-36, 20), (-30, -70)], arm2=[(0, 80), (6, 116)], tilt=4)
    # masons at the door
    b += doorway(1250, 250, 220, 400, "#6a8aa8") + rect(1250, 250, 220, 400, "#a8c4d6", 0, op(.5))
    for (x, y, s, c, h) in ((1190, 760, 1.0, "#b8b0a0", "#3a2a1c"), (1350, 700, .94, "#a8a090", "#6a5030"), (1470, 730, .98, "#b4aa98", "#2a2220")):
        b += shadow(x, y, 46) + mason(x, y, s, -1, coat=c, hair=h, arm=[(8, 70), (12, 112)])
    return svg(b)


def c07_landing_at_bridge():
    b = sky("day") + clouds(5, 5, 50, 260) + hill(380, "#8aa088", 8, 14)
    b += river_bg(400, 900, "#4a6a88", "#9ab6c8") + ripples(9, 430, 880, 60)
    # far bank with the unfinished bridge pier
    b += pier(380, 430, 150, 110, "#9a9a9c") + scaffold(310, 328, 140, 100)
    # high bank (right), path, the house
    b += path("M700 900 L1000 700 L1260 560 L1600 520 L1600 900 Z", "#7a8a52") + path("M720 900 L1010 712 L1250 580 L1330 584 L1060 740 L860 900 Z", "#b09a76")
    b += tufts(4, 640, 880, 18, "#4a6034", 1600) + wallhouse(1400, 540, 1.1, "#d8ccb0", "#6a4a3a") + rect(1344, 486, 150, 14, "#5a4a3a")
    b += mikhailitsa(1470, 548, .62, -1) + mark(1366, 552, .66, 1) + conifer(1560, 560, 340, seed=2) + conifer(1250, 520, 260, seed=3)
    # the big boat at the bank
    b += boat(340, 740, 2.1, 1, hull="#5a3a26") + rect(130, 590, 420, 10, "#3a2616") + line(130, 590, 130, 760, "#3a2616", 6)
    # officials, gendarmes, soldiers walking up the path
    b += gendarme(740, 830, .96, 1) + official(900, 760, .9, 1) + gendarme(1040, 700, .82, 1) + official(1150, 632, .72, 1) + gendarme(300, 700, .9, 1, coat="#6a7686")
    # masons climbing dripping out of the water with crowbars
    for (x, y, s, h) in ((560, 880, 1.0, "#3a2a1c"), (650, 850, .95, "#6a5030"), (470, 860, 1.0, "#2a2220")):
        b += shadow(x, y, 50, .3) + mason(x, y, s, 1, coat="#8a8e90", hair=h, arm=[(20, 70), (50, 30)], arm2=[(30, 80), (60, 60)])
        b += line(x + 50 * s, y - 220 * s, x + 80 * s, y - 100 * s, "#4a4a52", 6)
        b += "".join(circ(x + k * 12, y - 6 + (k % 2) * 6, 4, "#bcd4e4", op(.8)) for k in range(-3, 4))
    return svg(b)


def _long_room(candle_pts, fy=660):
    b = logwall(0, 0, W, fy, "#7a5434", 52) + rect(0, 0, W, fy, "#10080a", 0, op(.22)) + plank_floor(fy, "#5a3a24", "#1a0e0a")
    # rafter beams
    b += "".join(rect(x, 0, 18, fy, "#2a1a10", 0, op(.5)) for x in (300, 760, 1240))
    for (cx, cy) in candle_pts:
        b += candle(cx, cy, 1.0)
    return b


def c08_room_icons_seized():
    b = _long_room([(300, 700), (1200, 700)], 640)
    b += glow(800, 300, 900, "#ffc070", .22)
    # rows of icons on the walls
    b += icon_row(130, 200, 6, 130, .6, 1) + icon_row(130, 400, 5, 150, .6, 2) + icon_row(1020, 200, 4, 130, .6, 3) + angel_icon(1180, 410, .46)
    b += hang_lamp(500, 0, 80, 1.1) + hang_lamp(1060, 0, 100, 1.1) + lectern(1350, 760, 1.4) + candle(1350, 520, .9)
    # Marai bound at the wrists, standing calmly
    b += shadow(330, 800, 76, .5) + marai(330, 800, 1.2, 1, arm=[(10, 76), (30, 106)], arm2=[(0, 78), (22, 110)]) + line(334, 560, 350, 570, "#8a7a5a", 6)
    # officials and soldiers taking icons down, drilling their edges
    b += shadow(620, 810, 56) + official(620, 810, 1.1, 1, arm=[(30, 50), (62, 6)], arm2=[(20, 60), (50, 24)]) + saint_icon(716, 700, .8, "#2f5a7a")
    b += shadow(900, 820, 56) + gendarme(900, 820, 1.1, -1, arm=[(-30, 50), (-50, 6)], arm2=[(-20, 60), (-44, 30)]) + saint_icon(820, 704, .8, "#6a2a5a")
    b += shadow(1100, 810, 56) + official(1100, 810, 1.08, -1, arm=[(-20, 70), (-40, 106)]) + shadow(1010, 800, 40, .1)
    # Luka facing them, wet masons at the door
    b += shadow(480, 870, 70) + luka(480, 870, 1.3, 1, arm=[(20, 70), (36, 100)])
    b += doorway(1440, 220, 140, 420, "#a8c4d6") + rect(1440, 220, 140, 420, "#d6e6ee", 0, op(.4))
    for (x, y, s, h) in ((1470, 760, 1.0, "#3a2a1c"), (1560, 740, .94, "#6a5030"), (1380, 790, 1.02, "#2a2220")):
        b += mason(x, y, s, -1, coat="#8a8e90", hair=h, arm=[(6, 70), (10, 110)])
    return svg(b)


def c08_the_threat_in_the_room():
    b = _long_room([(1180, 720)], 640)
    b += glow(900, 300, 900, "#ffc070", .2)
    # walls with some icons and some pale rectangles where icons hung
    b += icon_row(120, 220, 3, 130, .6, 4) + "".join(rect(150 + i * 130 - 50, 340, 100, 150, "#a6845a", 0, op(.55)) for i in range(3)) + "".join(rect(700 + i * 130 - 50, 140, 100, 150, "#a6845a", 0, op(.55)) for i in range(3))
    b += hang_lamp(780, 0, 150, 1.2)
    # pantry door behind the lectern, left; Mikhailitsa edging towards it
    b += doorway(1260, 230, 200, 410, "#1a1014") + lectern(1180, 640, 1.2)
    b += shadow(1290, 780, 48) + mikhailitsa(1290, 780, 1.1, 1, arm=[(10, 50), (30, 20)], arm2=[(-4, 50), (14, 20)]) + path("M1236 560 q20 30 50 24 q10 -20 -4 -40 Z", "#8a4a3a")
    # the black-bearded official shouting at humble, bare-headed Luka
    b += shadow(840, 820, 70) + post_beard_official(840, 820, 1.25, 1, arm=[(50, 40), (90, -6)], arm2=[(10, 80), (16, 116)])
    b += shadow(520, 840, 62) + luka(520, 840, 1.2, -1, arm=[(-8, 80), (0, 118)], arm2=[(-4, 80), (-10, 116)], tilt=-7)
    # soldiers shouldering strung icon boards toward the door (left, with daylight)
    b += doorway(40, 250, 170, 390, "#8aa4b8") + rect(40, 250, 170, 390, "#c8dce8", 0, op(.35))
    for (x, y, s) in ((300, 760, 1.0), (170, 800, 1.08)):
        b += shadow(x, y, 50) + gendarme(x, y, s, -1, arm=[(-10, 20), (-34, -70)], arm2=[(-6, 50), (-20, -50)])
    b += line(110, 520, 330, 460, "#4a3a2a", 5) + "".join(saint_icon(130 + i * 56, 560 - i * 16, .34, c) for i, c in enumerate(["#2f5a7a", "#8a2a24", "#3f6a4a", "#6a2a5a"]))
    # the night vow, faintly in the foreground right: Mark and Levonty by the door under one lamp
    b += light_pool(1100, 880, 300, 24, "#ffc070", .12)
    return svg(b)


def c09_bishops_altar_window():
    b = rect(0, 0, W, H, "#241a22") + rect(0, 0, W, 560, "#2e2430")
    # stone altar apse: arched window with evening sky
    b += path("M560 560 L560 240 Q800 40 1040 240 L1040 560 Z", "#18101a") + path("M580 560 L580 250 Q800 70 1020 250 L1020 560 Z", "#f0a878") + vgrad(580, 140, 440, 420, "#5a5a8a", "#f2b486")
    b += path("M580 560 L580 250 Q800 70 1020 250 L1020 560 Z", "none", "#18101a", 14) + line(800, 100, 800, 560, "#18101a", 12) + line(580, 400, 1020, 400, "#18101a", 8)
    b += glow(800, 360, 520, "#ffc890", .3)
    # side wall plaster, arched niche frescoes
    b += "".join(path(f"M{x} 560 L{x} 340 Q{x+90} 250 {x+180} 340 L{x+180} 560 Z", "#3a2a38") for x in (160, 1260)) + "".join(path(f"M{x+16} 560 L{x+16} 346 Q{x+90} 270 {x+164} 346 L{x+164} 560 Z", "#4a3444") for x in (160, 1260))
    b += plank_floor(560, "#6a5a68", "#201820") * 0 + vgrad(0, 560, W, 340, "#3a2c38", "#140e14")
    # windowsill + table of offering
    b += rect(540, 556, 520, 24, "#8a7a8a") + rect(380, 700, 840, 36, "#5a2a34") + rect(400, 736, 800, 164, "#4a1e28") + rect(400, 736, 800, 12, "#d8b05a")
    b += angel_icon(800, 430, .62, damaged=True) + lamp_small(930, 520, 1.4)
    b += glow(930, 520, 220, "#ff9a50", .35)
    # bishop studying, two servants behind
    b += shadow(480, 860, 70) + bishop_c(480, 860, 1.25, 1, coat="#16141a", arm=[(40, 60), (80, 40)], arm2=[(10, 90), (20, 120)], tilt=8)
    b += shadow(1150, 880, 54) + monk(1150, 880, 1.1, -1, arm=[(0, 80), (8, 116)]) + shadow(1290, 860, 50) + monk(1290, 860, 1.02, -1, coat="#2a2630", arm=[(4, 80), (10, 116)])
    # golden vestment trim on the bishop
    b += g(path("M-36 -150 L30 -150 L40 -250 L-30 -250 Z", "#c79a4a", e=op(.8)), 480, 860, 1.25) * 0
    return svg(b)


def c09_yakov_pleads_with_bishop():
    b = wall("#5a3a3a", "#643f40", "#2a1810", 640)
    b += rect(0, 480, W, 14, "#3a2216")
    # tall window with the autumn city street (Pimen and Mark in the distance)
    b += window(1080, 70, 330, 400, ("#a8b4bc", "#e8dcc0"), rain=False, garden=False, curtain="#4a2430")
    b += rect(1080, 320, 330, 150, "#b8a070") + "".join(rect(1086 + i * 50, 210 + (i % 3) * 18, 44, 120 - (i % 3) * 18, c) for i, c in enumerate(["#c8a878", "#a88a60", "#d0b888", "#b09870", "#c4a272", "#a08060", "#b8986a"][:6]))
    b += "".join(circ(1110 + i * 52, 300 + (i % 2) * 20, 22, c) for i, c in enumerate(["#c46a2a", "#d49a3a", "#a8482a", "#d4a040", "#b8602a", "#c88a30"]))
    b += mark(1190, 470, .18, 1) + pimen(1230, 470, .17, -1)
    b += plank_floor(640, "#6a4a38", "#2a1812") + rug(700, 800, 600, "#6e2a34")
    # icon corner with lamp above
    b += angel_icon(300, 250, .5) + hang_lamp(300, 0, 70, 1.0) + icon_row(140, 250, 1, 0, .5, 2)
    # bishop seated in an armchair, raising a hand in refusal
    b += shadow(720, 830, 110) + bishop_c(700, 830, 1.3, -1, sit=True, seat="#4a1e28", arm=[(66, 40), (116, -20)], arm2=[(10, 80), (20, 100)])
    # Yakov Yakovlevich bows slightly
    b += shadow(260, 840, 58) + yakov(260, 840, 1.2, 1, tilt=10, arm=[(24, 70), (30, 100)], arm2=[(0, 60), (20, 90)])
    # a small table with a lamp
    b += table(1010, 650, 260, 180, "#e0d4bc") * 0 + table(1170, 700, 220, 180, "#5a2a34") + lamp(1170, 690, .5, "#c8603c")
    return svg(b)


def _study_base(variant):
    b = office_bg()
    if variant == 0:
        b += green_curtain(120, 70, 280, 500) + frame_pic(560, 100, 200, 150, "bridge") + frame_pic(820, 130, 140, 190, "sea")
        b += rect(1240, 120, 280, 400, "#080c1a") + rect(1240, 120, 280, 400, "#0c1228", 0, op(.5)) + line(1380, 120, 1380, 520, "#2a1a14", 10) + line(1240, 300, 1520, 300, "#2a1a14", 8) + moon(1330, 220, 24)
        b += rect(1226, 106, 308, 14, "#2a1a14") + rect(1226, 520, 308, 18, "#3a2618")
    elif variant == 1:
        b += bookcase(80, 60, 360, 500, 3) + frame_pic(560, 110, 180, 130, "hunt") + frame_pic(780, 110, 220, 150, "bridge")
        b += green_curtain(1250, 70, 260, 460)
    elif variant == 2:
        b += bookcase(1100, 80, 460, 520, 5) + green_curtain(90, 70, 250, 480)
        b += frame_pic(420, 90, 210, 150, "sea") + frame_pic(660, 110, 160, 210, "hunt") + frame_pic(850, 100, 200, 140, "bridge")
    else:
        b += green_curtain(1220, 70, 300, 500) + bookcase(80, 90, 300, 480, 8)
    b += plank_floor(640, "#5a3a28", "#1c100c") + rug(780, 800, 700, "#5a2a34")
    return b


def c09_engineer_study():
    b = _study_base(0)
    # desk, plans, lamp
    b += glow(560, 470, 700, "#ffc070", .3) + desk(780, 600, 560) + plans(700, 586, 220) + plans(880, 590, 150, 5) + lamp(980, 600, .85, "#2f6a4a")
    # Yakov sits behind the desk
    b += rect(700, 460, 130, 150, "#3a2216", 6) * 0
    b += yakov(780, 730, 1.15, 1, sit=True, seat="#3a2216", arm=[(26, 40), (70, 44)], arm2=[(10, 60), (46, 44)])
    b += desk(780, 650, 600) + plans(740, 636, 240) + plans(920, 640, 150, 5) + lamp(1010, 650, .9, "#2f6a4a") + glow(800, 600, 400, "#ffc070", .2)
    # Mark and Luka stand with caps in their hands (left)
    b += shadow(330, 830, 56) + mark(330, 830, 1.15, 1, arm=[(14, 80), (26, 112)], arm2=[(6, 84), (20, 112)]) + ell(354, 722, 18, 5, "#2a2420")
    b += shadow(180, 840, 66) + luka(180, 840, 1.2, 1, arm=[(12, 84), (26, 114)], arm2=[(4, 86), (18, 116)]) + ell(204, 732, 18, 5, "#2a2420")
    return svg(b)


def c09_engineer_handshake():
    b = _study_base(3)
    b += desk(1000, 660, 520) + plans(900, 646, 220) + lamp(1160, 660, .9, "#2f6a4a") + glow(1000, 560, 500, "#ffc070", .2)
    b += shadow(640, 840, 70) + yakov(640, 840, 1.3, -1, arm=[(-50, 40), (-86, 80)], arm2=[(0, 70), (6, 106)]) + shadow(420, 850, 68) + luka(420, 850, 1.26, 1, arm=[(50, 40), (86, 80)], arm2=[(4, 86), (10, 114)])
    return svg(b)


def c09_masters_and_schools():
    b = _study_base(1)
    b += glow(900, 480, 700, "#ffc070", .3) + desk(960, 640, 700) + lamp(720, 640, .9, "#2f6a4a")
    # a small old icon on the table (with a fine stand)
    b += angel_icon(1010, 560, .24, lit=False) * 0 + saint_icon(1010, 574, .5, "#8a2a24") + rect(970, 624, 80, 12, "#3a2216")
    b += g(rect(-20, -6, 40, 6, "#e8e2d2") + rect(-18, -12, 36, 6, "#f4efe2"), 1130, 640, 1)
    # Mark speaking earnestly with one hand raised; the engineer listens with notebook
    b += shadow(560, 830, 62) + mark(560, 830, 1.28, 1, arm=[(34, 20), (70, -40)], arm2=[(10, 80), (22, 112)])
    b += shadow(1300, 850, 62) + yakov(1300, 850, 1.24, -1, arm=[(-24, 40), (-46, 64)], arm2=[(10, 70), (-10, 90)]) + rect(1218, 722, 36, 44, "#f0eadc", 3)
    return svg(b)


def c09_the_notebook():
    b = _study_base(2)
    b += glow(700, 480, 700, "#ffc070", .28) + desk(700, 660, 560) + lamp(560, 660, .8, "#2f6a4a") + plans(780, 648, 200)
    b += shadow(900, 850, 62) + yakov(1000, 850, 1.24, -1, arm=[(-30, 50), (-52, 20)], arm2=[(10, 70), (-4, 52)]) + rect(930, 705, 40, 52, "#f0eadc", 3) + rect(934, 710, 4, 42, "#6a3a2a")
    b += shadow(460, 850, 60) + mark(460, 850, 1.24, 1, tilt=-3, arm=[(30, 80), (44, 70)], arm2=[(20, 84), (40, 74)])
    return svg(b)


def c09_heavenly_ladder():
    b = _study_base(0)
    # a faint lithograph of a golden ladder with climbing tiny figures hangs on the wall
    lad = rect(520, 70, 240, 360, "#7a5a28", 4) + rect(530, 80, 220, 340, "#e8dcb8") + vgrad(536, 86, 208, 328, "#f4e8c4", "#d8b870")
    lad += line(600, 410, 640, 96, "#8a5a28", 7) + line(680, 410, 650, 96, "#8a5a28", 7) + "".join(line(604 + k * 2, 396 - k * 24, 676 - k * 1.6, 396 - k * 24, "#8a5a28", 4) for k in range(13))
    lad += "".join(circ(636 + (k % 3) * 5, 380 - k * 52, 6, "#3a2a1c") + rect(630 + (k % 3) * 5, 386 - k * 52, 12, 18, "#3a2a1c") for k in range(6)) + circ(640, 90, 18, "#f0d27a")
    b += lad + glow(900, 470, 600, "#ffc070", .3) + desk(1100, 660, 560) + lamp(1300, 660, .8, "#2f6a4a") + plans(1060, 648, 220)
    b += shadow(560, 850, 62) + mark(560, 850, 1.3, 1, arm=[(50, 30), (110, -20)], arm2=[(-30, 40), (-70, -10)])
    b += shadow(1000, 850, 62) + yakov(1000, 850, 1.24, -1, tilt=-4, arm=[(-30, 60), (-50, 100)], arm2=[(30, 70), (50, 106)])
    return svg(b)


PICTURES = {n: f for n, f in globals().items() if n.startswith("c0") and callable(f)}
PICTURES = {k: PICTURES[k] for k in ["c06_morning_work", "c06_the_dream_and_the_lamb", "c06_marai_over_the_angel", "c07_official_and_the_jews", "c07_official_locked_in", "c07_the_lady_and_pimen",
                                       "c07_pimen_red_in_the_corner", "c07_landing_at_bridge", "c08_room_icons_seized", "c08_the_threat_in_the_room", "c09_bishops_altar_window",
                                       "c09_yakov_pleads_with_bishop", "c09_engineer_study", "c09_masters_and_schools", "c09_the_notebook", "c09_heavenly_ladder"]}
META = {
    "c06_morning_work": {"alt": "Early morning at the Dnieper bridge works: masons among stone blocks and scaffolding, pale Luka arriving and young Mark watching him anxiously.", "focus": [[0.68, 0.7], [0.5, 0.3], [0.15, 0.78]], "fx": None},
    "c06_the_dream_and_the_lamb": {"alt": "Night in the little closet: Mikhailitsa sits up in bed, Luka sleeps, and a white lamb stands in the lit prayer-room doorway.", "focus": [[0.38, 0.7], [0.76, 0.65], [0.5, 0.78]], "fx": "flicker"},
    "c06_marai_over_the_angel": {"alt": "At dawn old Marai kneels before the angel icon laid on a pillar of twelve bricks while Luka and Mikhailitsa stand pale behind him.", "focus": [[0.35, 0.78], [0.47, 0.7], [0.7, 0.75]], "fx": None},
    "c07_official_and_the_jews": {"alt": "At night a stout official with a seal sits by one candle while small Jewish traders crowd at the door offering rolls of banknotes.", "focus": [[0.42, 0.65], [0.7, 0.7], [0.48, 0.4]], "fx": "flicker"},
    "c07_official_locked_in": {"alt": "The official sits alone with his head in his hands in a shut room, while through the window a crowd of traders gestures in the street.", "focus": [[0.32, 0.75], [0.7, 0.4], [0.52, 0.7]], "fx": None},
    "c07_the_lady_and_pimen": {"alt": "In a drawing-room a fashionable lady points sharply at little red-faced Pimen while her husband sits glum on a sofa before a window onto the river.", "focus": [[0.35, 0.72], [0.17, 0.8], [0.73, 0.78]], "fx": None},
    "c07_pimen_red_in_the_corner": {"alt": "In the artel's timber room Pimen blows his nose in a corner while Luka scolds him with a raised finger and masons look in from the door.", "focus": [[0.12, 0.75], [0.35, 0.72], [0.85, 0.75]], "fx": "flicker"},
    "c07_landing_at_bridge": {"alt": "Officials and gendarmes land from a big boat on the high bank while wet masons with crowbars climb from the river toward the house where Mark and Mikhailitsa stand.", "focus": [[0.22, 0.8], [0.4, 0.88], [0.88, 0.62]], "fx": None},
    "c08_room_icons_seized": {"alt": "In the candle-lit timber room officials and soldiers take old icons from the walls, calm old Marai stands bound and black-bearded Luka faces them.", "focus": [[0.2, 0.85], [0.4, 0.8], [0.7, 0.6]], "fx": "flicker"},
    "c08_the_threat_in_the_room": {"alt": "The official shouts at humble bare-headed Luka while soldiers carry strung icon boards to the door and Mikhailitsa edges toward the pantry.", "focus": [[0.52, 0.8], [0.33, 0.85], [0.8, 0.82]], "fx": "flicker"},
    "c09_bishops_altar_window": {"alt": "At evening in the cathedral altar the damaged angel icon with its dark smeared face stands on a windowsill with a small lamp while the bishop studies it, two servants behind him.", "focus": [[0.5, 0.48], [0.3, 0.8], [0.76, 0.85]], "fx": "flicker"},
    "c09_yakov_pleads_with_bishop": {"alt": "In the bishop's reception room the English engineer bows before the seated bishop, who raises a hand in refusal.", "focus": [[0.44, 0.75], [0.16, 0.8], [0.76, 0.35]], "fx": None},
    "c09_engineer_study": {"alt": "In the engineer's evening study Yakov Yakovlevich sits at a desk with bridge plans while Mark and Luka stand before him with caps in their hands.", "focus": [[0.48, 0.74], [0.2, 0.84], [0.62, 0.64]], "fx": "flicker"},
    "c09_masters_and_schools": {"alt": "Mark explains icon-painting with a raised hand, a small old icon on the desk, while the engineer listens with his notebook.", "focus": [[0.35, 0.78], [0.63, 0.5], [0.82, 0.8]], "fx": "flicker"},
    "c09_the_notebook": {"alt": "The engineer takes out his notebook as Mark tells of the old Russian masters; English framed pictures hang behind them.", "focus": [[0.62, 0.8], [0.29, 0.78], [0.5, 0.3]], "fx": "flicker"},
    "c09_heavenly_ladder": {"alt": "Mark describes the great icon of the heavenly ladder with outstretched hands while the engineer leans on his desk with a curious smile.", "focus": [[0.35, 0.75], [0.62, 0.77], [0.4, 0.3]], "fx": "flicker"},
}
if __name__ == "__main__":
    import os
    os.makedirs("art", exist_ok=True)
    for n, f in PICTURES.items():
        open(f"art/{n}.svg", "w").write(f())

#!/usr/bin/env python3
"""The Gambler, pictures 26-52 (artist 2)."""
from gam_lib import *
import artlib


# ================================================================ my helpers
def P(fn, x, y, s=1.0, flip=1, extra="", pre="", lean=0, piv=(0, 0), sy=1.0, **k):
    """A person with extras drawn in the person's own local frame (pre = behind, extra = in front)."""
    inner = pre + fn(0, 0, 1.0, 1, **k) + extra
    if lean:
        inner = f'<g transform="rotate({lean} {piv[0]} {piv[1]})">{inner}</g>'
    return f'<g transform="translate({x:.0f} {y:.0f}) scale({s*flip:.3f} {s*sy:.3f})">{inner}</g>'


def bend(fn, x, y, s, flip, deg, hy, extra="", pre="", **k):
    """Bend the upper body about the hip line hy (local y): legs stay put."""
    fig = fn(0, 0, 1.0, 1, **k)
    i, j = artlib._id(), artlib._id()
    low = f'<clipPath id="{i}"><rect x="-400" y="{hy+8}" width="800" height="600"/></clipPath><g clip-path="url(#{i})">{fig}</g>'
    up = (f'<clipPath id="{j}"><rect x="-600" y="-900" width="1200" height="{900+hy+8}"/></clipPath>'
          f'<g transform="rotate({deg} 0 {hy})"><g clip-path="url(#{j})">{fig}</g>{extra}</g>')
    return g(pre + low + up, x, y, s, flip)


def at(x, y, s, flip, lx, ly):
    return (x + lx * s * flip, y + ly * s)


def tophat(x, y, s=1.0, rot=0):
    b = ell(0, 0, 34, 8, "#17121a") + rect(-21, -50, 42, 50, "#1c1820", 3) + rect(-21, -14, 42, 8, "#5a4a52") + ell(0, -50, 21, 5, "#2a2430")
    return f'<g transform="translate({x:.0f} {y:.0f}) rotate({rot}) scale({s})">{b}</g>'


def closed_parasol(x, y, ang, col="#b05060", s=1.0):
    b = line(0, 20, 0, -150, "#4a3020", 7) + path("M-14 -70 L0 -250 L14 -70 Q0 -60 -14 -70 Z", col) + path("M-5 20 q-10 14 -22 4", "none", "#4a3020", 6)
    return f'<g transform="translate({x:.0f} {y:.0f}) rotate({ang}) scale({s})">{b}</g>'


def stick_(x, y, ang, L=250, s=1.0):
    b = line(0, 0, 0, -L, "#3a2a1c", 9) + rect(-9, -L - 8, 22, 14, "#c8a050", 4)
    return f'<g transform="translate({x:.0f} {y:.0f}) rotate({ang}) scale({s})">{b}</g>'


def bench(x, y, w=360, s=1.0, col="#6a4a2a"):
    b = rect(-w / 2, -226, w, 22, col, 5) + rect(-w / 2, -190, w, 22, col, 5) + rect(-w / 2 + 6, -204, 16, 100, "#4a3220") + rect(w / 2 - 22, -204, 16, 100, "#4a3220")
    b += rect(-w / 2 - 6, -102, w + 12, 18, col, 5) + rect(-w / 2 + 14, -84, 14, 84, "#3a2818") + rect(w / 2 - 28, -84, 14, 84, "#3a2818")
    return g(b, x, y, s)


def armchair(col="#7a2a34"):
    """In the local frame of a sitting man (seat top at -100, back behind at x=-62)."""
    return (rect(-82, -250, 36, 190, col, 14) + rect(-70, -100, 160, 34, col, 10) + rect(-62, -250, 14, 150, "#00000020") + rect(-84, -190, 150, 30, col, 12)
            + rect(-80, -66, 14, 66, "#2a1a14") + rect(66, -66, 14, 66, "#2a1a14") + rect(-84, -170, 40, 70, col, 8))


def sofa(x, y, w=380, col="#6a3a48"):
    b = rect(-w / 2, -190, w, 120, col, 22) + rect(-w / 2 - 10, -140, 46, 130, col, 14) + rect(w / 2 - 36, -140, 46, 130, col, 14) + rect(-w / 2 + 30, -100, w - 60, 56, col, 10)
    b += rect(-w / 2 + 30, -100, w - 60, 56, "#ffffff14", 10) + line(0, -100, 0, -44, "#00000040", 3) + rect(-w / 2 + 10, -8, 18, 16, "#2a1a14") + rect(w / 2 - 28, -8, 18, 16, "#2a1a14")
    b += "".join(circ(-w / 2 + 70 + k * 40, -176, 5, GOLD) for k in range(int(w / 40) - 2))
    return g(b, x, y)


def door(x, y, w, h, col="#5a3a28", opened=False):
    b = rect(x - 12, y - h - 12, w + 24, h + 12, "#2a1a14", 4)
    if opened:
        b += rect(x, y - h, w, h, "#18121a") + path(f"M{x} {y-h} L{x-w*.5:.0f} {y-h+18} L{x-w*.5:.0f} {y-8} L{x} {y} Z", col) + glow(x + w / 2, y - h / 2, w, "#ffd890", .18)
    else:
        b += rect(x, y - h, w, h, col) + rect(x + 14, y - h + 14, w / 2 - 20, h * .4, "#00000030", 3) + rect(x + w / 2 + 6, y - h + 14, w / 2 - 20, h * .4, "#00000030", 3)
        b += rect(x + 14, y - h * .5, w / 2 - 20, h * .42, "#00000030", 3) + rect(x + w / 2 + 6, y - h * .5, w / 2 - 20, h * .42, "#00000030", 3) + circ(x + w - 18, y - h * .46, 7, GOLD)
    return b


def salon(win=True, wx=900, dx=None, night=False, seed=1, wall_col="#82584a", stripe="#744c40"):
    b = wall(wall_col, stripe, "#4a2c20", 640) + rect(0, 140, W, 10, GOLD, 0, op(.55))
    if win:
        b += window(wx, 110, 300, 380, ("#aebcc8", "#dce0dc"), rain=False, curtain="#7a2a3a", garden=True, seed=seed)
    b += frame(70, 200, 200, 150, "#5a4a60") + frame(330, 220, 130, 110, "#4a5a50")
    if dx is not None:
        b += door(dx, 640, 150, 330, "#5a3a28", opened=True)
    b += rug(800, 810, 740, "#5a2430") + chandelier(740, 120, .9)
    return b


def win_open(x, y, w, h, morning=True):
    b = rect(x - 16, y - 16, w + 32, h + 32, "#3a261c", 4) + vgrad(x, y, w, h, "#9cc4e0", "#f6ecd0")
    r = R(4)
    b += glow(x + w * .7, y + h * .5, 260, "#fff4c8", .5)
    for i in range(7):
        bx = x + i * w / 7 - 10
        bh = r.uniform(70, 150)
        b += rect(bx, y + h - bh, w / 7 + 6, bh, r.choice(["#9a7a68", "#8a6a5a", "#a88a74"])) + path(f"M{bx-4:.0f} {y+h-bh:.0f} L{bx+w/14:.0f} {y+h-bh-34:.0f} L{bx+w/7+10:.0f} {y+h-bh:.0f} Z", "#6a4a40")
        b += rect(bx + 10, y + h - bh + 16, 10, 14, "#3a2a30") + rect(bx + 10 + w / 14, y + h - bh + 16, 10, 14, "#3a2a30")
        b += rect(bx + 20, y + h - bh - 30, 8, 22, "#7a5a50")
    b += rect(x - 6, y + h - 16, w + 12, 16, "#3a261c") + line(x + w / 2, y, x + w / 2, y + h, "#3a261c", 8)
    b += path(f"M{x} {y} L{x-90} {y+36} L{x-90} {y+h-10} L{x} {y+h} Z", "#bcd0e0", e=op(.85)) + path(f"M{x} {y} L{x-90} {y+36} L{x-90} {y+h-10} L{x} {y+h} Z", "none", "#3a261c", 8)
    return b


def sun_shaft(x, y, w, h, tx, op_=.16):
    return path(f"M{x} {y} L{x+w} {y} L{tx+w+160} 900 L{tx} 900 Z", "#fff4c8", e=op(op_))


def bed(x, y, w=480):
    b = rect(0, -200, 30, 200, "#4a2e1c", 6) + rect(w - 20, -150, 24, 150, "#4a2e1c", 6) + rect(10, -96, w - 20, 40, "#d8d0bc", 12)
    b += path(f"M30 -100 C80 -150 150 -90 220 -120 C290 -150 330 -90 {w-30} -104 L{w-30} -30 L30 -30 Z", "#5a3a46") + ell(70, -116, 54, 18, "#f1ece0") + ell(150, -62, 90, 12, "#00000022")
    b += path(f"M200 -60 C230 -20 300 0 330 -40 L340 -30 C300 8 220 0 190 -52 Z", "#e8e0d0")
    b += rect(14, -30, 16, 30, "#2a1a14") + rect(w - 20, -30, 16, 30, "#2a1a14")
    return g(b, x, y)


def washstand(x, y):
    b = rect(-70, -180, 140, 12, "#7a5a3a", 3) + rect(-64, -168, 10, 168, "#4a3220") + rect(54, -168, 10, 168, "#4a3220") + rect(-64, -90, 128, 8, "#4a3220")
    b += ell(-20, -184, 44, 10, "#e8e4da") + path("M-60 -184 L20 -184 C10 -150 -50 -150 -60 -184 Z", "#f4f0e6") + path("M30 -184 L56 -184 L52 -250 Q44 -270 36 -250 Z", "#e8e4da") + path("M56 -230 q18 4 6 30", "none", "#e8e4da", 5)
    b += rect(-46, -330, 90, 100, "#c8a050", 4) + rect(-38, -322, 74, 84, "#a8c0cc") + path("M-38 -322 L36 -238 L36 -322 Z", "#ffffff44") + rect(46, -150, 18, 70, "#f1ece0", 2)
    return g(b, x, y)


def trunk(x, y, w=200):
    b = rect(0, -110, w, 110, "#5a3a24", 8) + rect(10, -150, w - 20, 44, "#6a4a2c", 10) + rect(20, -110, 14, 110, "#c8a050") + rect(w - 34, -110, 14, 110, "#c8a050") + rect(w / 2 - 10, -100, 20, 22, "#c8a050", 4)
    b += rect(30, -160, 70, 12, "#f1ece0", 1) + rect(40, -170, 60, 12, "#e8e0cc", 1)
    return g(b, x, y)


def papers(x, y, s=1.0):
    return g(rect(-40, -6, 80, 8, "#f1ece0", 1) + rect(-34, -12, 70, 8, "#e8e0cc", 1) + rect(-20, -18, 60, 8, "#f6f1e6", 1) + rect(24, -30, 5, 34, "#2a2a30") + ell(-30, -4, 10, 5, "#2a2a30"), x, y, s)


def small_room(door_open=True, bed_x=40):
    b = wall("#a39870", "#968a64", "#4a3022", 640) + rect(0, 140, W, 8, "#00000030")
    b += win_open(660, 160, 240, 320) + sun_shaft(660, 480, 240, 0, 480, .16) + frame(90, 220, 170, 130, "#5a5a50")
    b += door(1340, 640, 160, 330, "#5a3a28", opened=door_open) + washstand(1120, 640) + bed(bed_x, 650, 480) + trunk(980, 640, 190)
    return b


def park_bg(hz=440, seed=3, autumn=False, sun=True):
    leaf = ("#c8982c", "#d8b040", "#9a6a2a") if autumn else ("#3f6a34", "#4e8040", "#33582c")
    b = vgrad(0, 0, W, hz, "#9cbcd8", "#f0e8cc")
    if sun:
        b += glow(1250, hz - 140, 520, "#fff0c0", .45)
    b += hill(hz - 20, "#86a67a", seed, 16) + hill(hz - 4, "#5e8a56", seed + 1, 12)
    r = R(seed)
    for _ in range(26):
        b += ell(r.uniform(0, W), hz - r.uniform(0, 30), r.uniform(40, 90), r.uniform(30, 55), r.choice(leaf), op(.9))
    b += vgrad(0, hz, W, H - hz, "#6a9a48", "#3e6a2c")
    return b


def pathway(pts, col="#cdb98a"):
    return path("M" + " L".join(f"{a} {c}" for a, c in pts) + " Z", col)


def swing(x, y, s=1.0):
    b = line(-70, 0, -50, -150, "#5a3a24", 10) + line(70, 0, 50, -150, "#5a3a24", 10) + line(-60, -150, 60, -150, "#5a3a24", 10)
    b += line(-26, -150, -26, -52, "#2a2420", 3) + line(26, -150, 26, -52, "#2a2420", 3) + rect(-34, -54, 68, 8, "#8a5a30", 3)
    return g(b, x, y, s)


def seesaw(x, y, s=1.0):
    return g(path("M-12 0 L0 -50 L12 0 Z", "#5a3a24") + path("M-100 -40 L100 -64 L100 -54 L-100 -30 Z", "#c8a050") + rect(-104, -62, 8, 22, "#5a3a24") + rect(96, -76, 8, 22, "#5a3a24"), x, y, s)


def hat_flowers(x, y):
    """On a baroness's head, local frame (head centre at x, y)."""
    return (ell(x, y - 36, 46, 9, "#c9b6c0") + path(f"M{x-24} {y-36} Q{x-20} {y-70} {x} {y-66} Q{x+24} {y-70} {x+26} {y-36} Z", "#b5a4b0")
            + circ(x - 12, y - 66, 9, "#d8506a") + circ(x + 8, y - 70, 8, "#e8c040") + circ(x + 20, y - 62, 7, "#d8506a") + circ(x - 2, y - 74, 6, "#5a9a50"))


def small_crowd(items, y, s):
    b = ""
    for k, (xx, fl, kind) in enumerate(items):
        if kind == "m":
            b += gambler(xx, y, s, fl, coat=["#3a3036", "#2a2a38", "#4a3a2a", "#2a3a38"][k % 4], hair=["#2a1c14", "#6a5a4a", "#cfc9c0"][k % 3])
        else:
            b += woman(xx, y, s, fl, dress=["#6a3a5a", "#3a5a6a", "#7a5a3a", "#5a3a4a"][k % 4], hair=["#2a1c14", "#8a5a30", "#d8b070"][k % 3], wide=1.3)
    return b


def blush(x, y, r=16):
    return ell(6, -292, 22, 26, "#d03a3a", op(.32))


# ================================================================ 26
@pic("26_slave_bench")
def p26():
    b = park_bg(430, 11)
    b += pathway([(560, 436), (700, 436), (900, 900), (260, 900)])
    for xx in (120, 1480):
        b += tree(xx, 640, 520, seed=xx)
    b += swing(300, 560, 1.15) + seesaw(560, 570, 1.1) + rect(740, 520, 8, 70, "#5a3a24") + path("M690 520 L798 520 L750 480 Z", "#b8603a")
    b += child(380, 585, 1.05, 1, col="#c88aa0", hair="#d8b070") + child(470, 600, 1.0, -1, col="#4a6aa0", hair="#8a6a40") + child(620, 590, 1.0, 1, col="#a8484a", hair="#5a3a24")
    b += woman(860, 570, .55, -1, dress="#5a6a7a", hair="#6a5a4a", wide=1.3)
    b += bench(1180, 880, 420, 1.35)
    b += P(polina, 1260, 880, 1.35, -1, sit=True, arm=[(8, 54), (22, 92)], arm2=[(0, 58), (20, 96)])
    hat = tophat(104, -176, 1.0, 20)
    b += bend(alexei, 790, 880, 1.45, 1, 24, -144, extra=hat, arm=[(60, 44), (104, 82)], arm2=[(40, 54), (80, 100)])
    return b


# ================================================================ 27
@pic("27_polina_angry")
def p27():
    b = park_bg(450, 5)
    b += pathway([(600, 456), (760, 456), (1200, 900), (100, 900)], "#c6b282")
    b += tree(1330, 900, 1250, trunk="#3a2a1e", leaf=("#3f6a34", "#4e8040", "#2e5028"), seed=9) + rect(1280, 300, 120, 600, "#3a2a1e", 20)
    b += tree(1330, 900, 1100, trunk="#3a2a1e", leaf=("#3f6a34", "#4e8040", "#2e5028"), seed=19)
    b += glow(1100, 120, 500, "#fff0c0", .25)
    b += ell(900, 860, 380, 30, "#00000030")
    b += P(polina, 1010, 870, 1.5, -1, arm=[(6, 70), (-4, 118)], arm2=[(8, 64), (22, 112)],
           extra=circ(-4, -134, 12, SKIN) + circ(22, -140, 12, SKIN) + path("M-10 -140 q12 8 24 0", "none", "#00000040", 3))
    b += P(alexei, 580, 880, 1.5, 1, arm=[(50, 40), (96, 74)], arm2=[(36, 54), (82, 96)], tilt=4)
    return b


# ================================================================ 28
@pic("28_polina_points_baroness")
def p28():
    b = park_bg(430, 14)
    b += pathway([(980, 436), (1100, 436), (1500, 900), (900, 900), (1140, 560)], "#cdb98a")
    b += pathway([(1100, 436), (1180, 436), (1600, 780), (1600, 900), (1500, 900)], "#cdb98a")
    for xx in (80, 1500):
        b += tree(xx, 700, 560, seed=xx + 3)
    b += small_crowd([(870, 1, "w"), (940, -1, "m")], 505, .45)
    b += P(baroness, 1230, 640, .95, -1, extra=hat_flowers(5, -274), arm=[(14, 60), (30, 100)])
    b += P(baron, 1380, 650, .8, -1, arm=[(18, 70), (30, 118)], extra=line(30, -123, 40, 0, "#3a2a1c", 8))
    b += P(polina, 620, 880, 1.45, 1, arm=[(50, 0), (116, -32)], arm2=[(10, 60), (20, 104)],
           extra=closed_parasol(116, -284, 66, "#b05060", 1.0))
    b += P(alexei, 330, 880, 1.45, 1, arm=[(20, 10), (50, -40)], arm2=[(10, 30), (36, -10)], tilt=-4)
    return b


# ================================================================ 29
@pic("29_baroness_promenade")
def p29():
    b = avenue(480, seed=22)
    b += small_crowd([(520, 1, "w"), (600, 1, "m"), (1010, -1, "m")], 540, .55) + small_crowd([(850, 1, "m"), (910, -1, "w")], 510, .42)
    b += P(baron, 560, 650, .95, -1, arm=[(18, 70), (30, 118)], extra=line(30, -123, 42, 0, "#3a2a1c", 8) + circ(30, -123, 6, GOLD))
    b += P(baroness, 800, 660, .95, -1, extra=hat_flowers(5, -274), arm=[(14, 60), (30, 100)])
    b += small_crowd([(1040, -1, "m")], 600, .8)
    b += bench(1260, 890, 440, 1.35)
    b += P(alexei, 1190, 890, 1.35, -1, sit=True, tilt=-10, arm=[(20, 50), (46, 80)])
    b += P(polina, 1370, 890, 1.35, -1, sit=True, tilt=-8, arm=[(8, 54), (20, 90)], arm2=[(30, 30), (36, 6)])
    return b


# ================================================================ 30
@pic("30_alexei_alone_thinking")
def p30():
    b = wall("#4a4254", "#40384c", "#2a1a16", 640) + rect(0, 140, W, 8, "#00000030")
    b += window(930, 100, 320, 400, ("#0a0e26", "#262a52"), rain=True, curtain="#4a2a3a", garden=False, seed=8)
    b += rain(5, 0) + glow(1090, 300, 380, "#8aa0d0", .12)
    b += frame(180, 190, 200, 150, "#3a3a50") + rug(700, 830, 640, "#3a2030")
    b += table(700, 700, 520, 170, "#4a3a44") + lamp(930, 700, 1.3, "#c8603c") + glow(800, 600, 640, "#ffc873", .3)
    b += papers(780, 702, 1.3) + papers(1010, 700, .8)
    b += P(alexei, 560, 880, 1.4, 1, sit=True, seat="#3a2a2a", tilt=6, arm=[(40, 50), (96, 92)], arm2=[(30, 56), (84, 98)])
    return b


# ================================================================ 31
@pic("31_bow_to_baroness")
def p31():
    b = avenue(480, seed=31)
    b += small_crowd([(470, 1, "w"), (560, -1, "m"), (1200, -1, "w"), (1280, -1, "m")], 560, .6)
    b += small_crowd([(1420, -1, "w"), (200, 1, "m")], 640, .8)
    b += P(baron, 1010, 760, 1.15, -1, arm=[(18, 70), (30, 118)], extra=line(30, -123, 42, 0, "#3a2a1c", 8))
    b += P(baroness, 1280, 770, 1.15, -1, extra=hat_flowers(5, -274), arm=[(30, 60), (60, 92)], arm2=[(-10, 60), (-34, 90)])
    hat = tophat(100, -168, 1.0, 40)
    b += bend(alexei, 640, 870, 1.4, 1, 62, -144, extra=hat, arm=[(52, 48), (108, 100)], arm2=[(-10, 56), (-30, 100)])
    return b


# ================================================================ 32
@pic("32_jawohl")
def p32():
    b = avenue(480, seed=32)
    b += small_crowd([(1450, -1, "m"), (1530, -1, "w"), (200, 1, "w"), (300, 1, "m")], 600, .7)
    b += small_crowd([(480, 1, "m"), (560, 1, "w")], 540, .5)
    b += P(baroness, 1330, 800, 1.15, 1, lean=6, extra=hat_flowers(5, -274), arm=[(30, 40), (60, 20)], arm2=[(10, 50), (30, 80)])
    b += P(baron, 1040, 840, 1.3, -1, arm=[(35, -25), (55, -85)], extra=line(46, -326, 130, -480, "#3a2a1c", 11) + rect(120, -496, 24, 16, "#c8a050", 3))
    b += P(alexei, 640, 880, 1.5, 1, lean=-6, arm=[(50, 20), (108, 0)], arm2=[(-40, 24), (-96, 4)])
    return b


# ================================================================ 33-35 salon
@pic("33_general_suite")
def p33():
    b = salon(True, 880, dx=60)
    b += sofa(620, 650, 400) + table_small(1330, 640)
    b += P(alexei, 280, 850, 1.3, 1, arm=[(14, 66), (22, 116)])
    b += P(general, 780, 860, 1.45, -1, arm=[(54, -10), (88, -60)], arm2=[(36, 10), (52, -20)], extra=blush(14, -286, 17))
    b += P(desgrieux, 1090, 800, 1.25, -1, arm=[(30, 40), (50, 76)], arm2=[(-6, 62), (4, 112)])
    return b


def table_small(x, y):
    b = rect(-60, -220, 120, 12, "#5a3a24", 4) + rect(-8, -210, 16, 210, "#4a2e1c") + ell(0, 0, 54, 10, "#3a2418")
    # Blanche's lorgnette + fan
    b += circ(-14, -240, 15, "none", 'stroke="#c8a050" stroke-width="4"') + circ(-14, -240, 12, "#ffffff22") + circ(22, -240, 15, "none", 'stroke="#c8a050" stroke-width="4"') + circ(22, -240, 12, "#ffffff22") + line(36, -236, 70, -215, "#c8a050", 4)
    b += path("M-50 -216 L-20 -246 L10 -216 Z", "#d86a8a", e=op(.0))
    return g(b + glow(4, -240, 60, "#fff0c0", .35), x, y, 1.5)


@pic("34_general_scolds")
def p34():
    b = salon(True, 1040)
    b += table(1340, 640, 300, 170, "#5a2430") + lamp(1250, 640, 1.0, "#c8603c")
    b += P(general, 540, 870, 1.6, 1, arm=[(50, -6), (96, -50)], arm2=[(40, 20), (84, -4)], extra=blush(14, -286, 17), lean=3)
    b += P(alexei, 960, 880, 1.45, -1, tilt=-2)
    b += P(desgrieux, 1400, 810, 1.25, -1, arm=[(28, 50), (60, 96)], arm2=[(10, 56), (40, 100)], tilt=-5, extra=path("M16 -296 q10 6 22 -2", "none", "#00000050", 3))
    return b


@pic("35_general_pleads")
def p35():
    b = salon(True, 1000)
    b += sofa(1250, 650, 340)
    b += P(general, 640, 870, 1.55, 1, arm=[(50, 40), (118, 96)], arm2=[(44, 50), (114, 100)], tilt=6, extra=blush(14, -286, 17))
    b += P(alexei, 920, 880, 1.55, -1, tilt=14, arm=[(26, 60), (44, 100)], arm2=[(24, 62), (46, 106)])
    return b


# ================================================================ 37-41 Alexei's room
@pic("37_alexei_room_morning")
def p37():
    b = small_room(door_open=False)
    b += papers(1030, 830, 1.0)
    b += P(alexei, 820, 880, 1.45, -1, arm=[(22, 30), (14, -8)], arm2=[(24, 30), (30, -4)], coat="#e4e0d4", extra="")
    return b


@pic("38_desgrieux_visit")
def p38():
    b = small_room(door_open=True)
    b += P(alexei, 340, 725, 1.35, 1, sit=True, arm=[(20, 56), (40, 96)], arm2=[(20, 60), (36, 100)], tilt=4)
    hat = tophat(52, -138, 1.0, 10)
    b += P(desgrieux, 940, 880, 1.45, -1, extra=hat, arm=[(34, 54), (52, 90)], tilt=-6)
    return b


@pic("39_desgrieux_lolling")
def p39():
    b = small_room(door_open=False)
    ch = armchair("#5a3a48")
    b += bend(desgrieux, 1080, 870, 1.45, -1, -14, -100, pre=ch, sit=True, tilt=-10, arm=[(30, 40), (54, 14)], arm2=[(10, 56), (40, 96)],
              extra="")
    b += P(alexei, 560, 880, 1.45, 1, arm=[(50, 30), (100, 50)], arm2=[(30, 56), (70, 100)], tilt=3)
    return b


@pic("40_desgrieux_threat")
def p40():
    b = small_room(door_open=False)
    b += table(1010, 700, 280, 170, "#e4dcc4")
    b += tophat(1040, 696, .9, 0) + papers(950, 700, .8)
    ch = rect(-60, -100, 100, 18, "#5a3a28", 6) + rect(-62, -230, 14, 140, "#5a3a28", 6) + rect(-58, -90, 12, 90, "#5a3a28") + rect(24, -90, 12, 90, "#5a3a28")
    b += g(ch, 1400, 860, 1.4, -1)
    b += P(desgrieux, 520, 870, 1.5, 1, arm=[(60, -12), (118, -40)], arm2=[(-4, 60), (6, 104)], tilt=-4,
           extra=line(118, -302, 134, -312, SKIN, 10))
    b += P(alexei, 1220, 880, 1.45, -1, lean=10, arm=[(70, 52), (150, 96)], arm2=[(40, 54), (76, 100)])
    return b


@pic("41_polina_note")
def p41():
    b = small_room(door_open=True)
    b += glow(680, 330, 520, "#fff4c8", .22)
    shake = "".join(f'<g transform="translate({dx} {dy}) rotate({r})">{rect(-34,-22,68,50,"#f6f1e6",1) + "".join(line(-26, -12 + i * 10, 24, -12 + i * 10, "#6a5a52", 2) for i in range(4))}</g>' for dx, dy, r, in ((0, 0, -4),))
    paper = g(shake, 76, -270 + 56, 1.0) + path("M40 -226 l-8 4 M110 -222 l8 6 M76 -190 l0 -8", "none", "#c8b8a0", 2)
    b += P(alexei, 640, 880, 1.6, 1, arm=[(30, 52), (68, 52)], arm2=[(22, 50), (74, 62)], extra=paper, tilt=5)
    b += P(desgrieux, 1250, 800, 1.2, -1, arm=[(10, 60), (30, 100)], arm2=[(30, 40), (44, 76)], extra=tophat(44, -186, .9, 0))
    return b


# ================================================================ 43-45
def cafe_bg():
    b = vgrad(0, 0, W, 300, "#a9c4d8", "#e8e0c8") + rect(0, 70, W, 520, "#cdb890")
    for k in range(6):
        b += rect(90 + k * 260, 150, 190, 300, "#2a2230", 6) + rect(100 + k * 260, 160, 170, 280, "#6a4a38" if k % 2 else "#ffcf80", 4, op(.55)) + line(185 + k * 260, 160, 185 + k * 260, 440, "#2a2230", 6)
    stripes = "".join(path(f"M{k*100} 20 L{k*100+100} 20 L{k*100+120} 120 L{k*100+20} 120 Z", "#a8283a" if k % 2 else "#f1ece0") for k in range(17))
    b += stripes + rect(0, 120, W, 8, "#00000030") + rect(0, 590, W, H - 590, "#8a7a62")
    b += "".join(line(x, 590, 800 + (x - 800) * 1.9, H, "#00000030", 2) for x in range(0, 1700, 110))
    b += "".join(line(0, y, W, y, "#00000022", 2) for y in (650, 730, 830))
    for lx in (300, 800, 1300):
        b += glow(lx, 190, 160, "#ffd890", .45) + line(lx, 128, lx, 170, "#2a2a30", 3) + circ(lx, 184, 16, "#fff0b8")
    # tables in the back
    for tx, fl in ((230, 1), (1360, -1)):
        b += ell(tx, 640, 50, 10, "#f1ece0") + rect(tx - 4, 640, 8, 50, "#2a2a30") + small_crowd([(tx - 80, 1, "m"), (tx + 70, -1, "w")], 700, .5)
    b += rect(30, 520, 90, 80, "#4a3020", 6) + ell(75, 500, 80, 50, "#3f6a34") + ell(50, 480, 40, 40, "#4e8040")
    return b


@pic("43_cafe_coffee")
def p43():
    b = cafe_bg()
    b += table(800, 700, 300, 170, "#f1ece0") + cup(750, 706) + cup(850, 706)
    smoke = "".join(path(f"M{44+i*4} -262 q-14 -26 4 -44 q18 -18 0 -40", "none", "#f4f0e8", 4, op(.45 - i * .12)) for i in range(3))
    cig = line(30, -250, 52, -256, "#f6f1e6", 5) + circ(54, -257, 3, "#e8603a")
    b += P(astley, 1060, 880, 1.35, -1, sit=True, seat="#3a2a20", arm=[(26, 60), (50, 96)], arm2=[(14, 62), (40, 100)])
    b += P(alexei, 540, 880, 1.35, 1, sit=True, seat="#3a2a20", arm=[(30, 20), (28, -26)], arm2=[(36, 58), (84, 98)], extra=cig + smoke)
    b += P(waiter, 1400, 860, 1.25, -1, arm=[(26, 40), (50, 20)], extra=rect(34, -218, 70, 8, "#c8c8d0", 3) + cup(60, -224, .8))
    return b


@pic("44_astley_eyes")
def p44():
    b = rect(0, 0, W, H, "#3a2a2a") + rect(0, 0, W, 600, "#4a3434") + glow(800, 300, 800, "#ffd890", .3)
    b += "".join(rect(x, 0, 60, 600, "#5a3e3e", 0, op(.5)) for x in range(30, W, 140))
    b += rect(0, 700, W, 200, "#2a1a14")
    b += P(astley, 1230, 1040, 2.5, -1, sit=True, seat="#3a2a20", arm=[(26, 60), (50, 96)], arm2=[(14, 62), (40, 100)])
    b += P(alexei, 420, 1040, 2.5, 1, sit=True, seat="#3a2a20", tilt=4, arm=[(30, 60), (70, 96)], arm2=[(36, 58), (84, 98)])
    b += ell(800, 800, 460, 70, "#f1ece0") + rect(340, 800, 920, 100, "#e4dcc8") + cup(700, 800, 2.6) + cup(930, 806, 2.6)
    return b


@pic("45_blanche_story")
def p45():
    b = vgrad(0, 0, W, 520, "#b8d0e0", "#f4ecd0") + rect(0, 120, W, 440, "#d8ccb0")
    for k in range(9):
        for j in range(2):
            b += rect(60 + k * 180, 160 + j * 150, 70, 100, "#4a5a70") + rect(60 + k * 180 - 8, 156 + j * 150, 86, 8, "#bdb298")
    b += rect(560, 380, 480, 180, "#cfc6ae") + "".join(column(x, 560, 280, 46) for x in (600, 760, 900, 1020)) + rect(540, 250, 520, 36, "#bdb298") + path("M540 250 L800 190 L1060 250 Z", "#a89c80")
    b += rect(740, 420, 120, 140, "#4a3a30") + glow(800, 490, 140, "#ffd890", .4)
    b += rect(0, 560, W, 340, "#8a7e6a") + "".join(line(0, 640 + k * 70, W, 640 + k * 70, "#00000018", 2) for k in range(4))
    # carriage
    pre = ""
    fig = ""
    base = 690
    b += horse(1330, 840, 1.0, 1, "#4a3020")
    b += line(1000, 760, 1230, 760, "#3a2a1c", 8)
    b += P(prince, 930, base, 1.15, 1, sit=True, arm=[(20, 56), (50, 90)])
    b += P(blanche, 760, base, 1.15, 1, sit=True, arm=[(30, 40), (66, 66)], arm2=[(10, 56), (20, 98)], extra=closed_parasol(66, -150 + 6, 12, "#d8506a", .8))
    b += path("M500 620 L1080 620 L1100 780 L520 780 Z", "#1c2a3a") + rect(500, 610, 590, 18, "#c8a050", 6) + path("M520 780 L1100 780 L1120 800 L500 800 Z", "#0e1a28")
    b += path("M520 690 L1090 690 L1100 700 L510 700 Z", "#c8a050") + rect(700, 640, 190, 110, "#00000022", 8)
    # crest
    b += path("M800 650 L852 650 L852 700 Q826 726 800 700 Z", "#c8a050") + path("M806 656 L846 656 L846 698 Q826 716 806 698 Z", "#a8283a") + path("M826 662 L826 710", "none", "#f0d870", 4) + path("M812 678 L840 678", "none", "#f0d870", 4) + path("M810 650 L816 636 L826 646 L836 636 L842 650 Z", "#f0d870")
    for wx, rr in ((600, 100), (1010, 100)):
        b += circ(wx, 790, rr, "#17121a") + circ(wx, 790, rr - 12, "#c89a40") + circ(wx, 790, 14, "#17121a") + "".join(line(wx, 790, wx + (rr - 12) * math.cos(a), 790 + (rr - 12) * math.sin(a), "#17121a", 5) for a in [i * .52 for i in range(12)])
    # memory look
    b += rect(0, 0, W, H, "#c8a050", 0, op(.18)) + rect(-30, -30, W + 60, H + 60, "none", 0, 'stroke="#efe6d2" stroke-width="110" opacity=".55"')
    return b


# ================================================================ 47-52
def facade_bg():
    b = vgrad(0, 0, W, 500, "#a8c0d8", "#efe6cc") + rect(0, 20, W, 560, "#d8ccb0")
    for k in range(9):
        for j in range(2):
            b += rect(70 + k * 180, 70 + j * 140, 70, 96, "#52627a") + rect(60 + k * 180, 66 + j * 140, 90, 8, "#bdb298") + rect(70 + k * 180 + 34, 70 + j * 140, 3, 96, "#d8ccb0")
    b += rect(220, 250, 1160, 40, "#bdb298") + rect(240, 290, 1120, 14, "#a89c80") + "".join(column(x, 580, 290, 50) for x in (290, 560, 1040, 1310))
    b += rect(700, 360, 200, 220, "#3a2a24") + rect(704, 364, 192, 214, "#ffd890", 0, op(.5)) + line(800, 364, 800, 580, "#3a2a24", 8) + glow(800, 480, 260, "#ffd890", .5)
    return b


def steps_bg(top=580, n=5, hh=44):
    b = rect(0, top, W, H - top, "#a89a80")
    for i in range(n):
        y = top + i * hh
        b += rect(150 - i * 70, y, 1300 + i * 140, hh, "#e4dcc8" if i % 2 else "#d8cfb6") + rect(150 - i * 70, y + hh - 6, 1300 + i * 140, 6, "#00000026")
    b += rect(0, top + n * hh, W, H - top - n * hh, "#7a6e5a") + "".join(line(0, top + n * hh + k * 40, W, top + n * hh + k * 40, "#00000018", 2) for k in range(1, 6))
    return b


def porters_chair(x, y, s, flip=1, n=2, babushka_k=None):
    """chair carried on long poles by porters: (far porters, chair + pole extensions, near porters)."""
    k = babushka_k or {}
    pos_front, pos_back = 232, -358
    arms = dict(arm=[(30, 70), (58, 104)], arm2=[(24, 70), (52, 104)])
    far = ""
    if n >= 4:
        far += porter(x + flip * (pos_back + 30) * s, y - 14, s * .95, flip, coat="#4a3220", **arms) + porter(x + flip * (pos_front - 30) * s, y - 14, s * .95, flip, coat="#4a3220", **arms)
    ext = g("".join(line(a, yy, c, yy, "#3a2a1c", 9) for yy in (-160, -138) for a, c in ((-180, -300), (146, 290))), x, y, s, flip)
    near = porter(x + flip * pos_back * s, y + 6, s, flip, **arms) + porter(x + flip * pos_front * s, y + 6, s, flip, **arms)
    return far, babushka_chair(x, y, s, flip, True, **k) + ext, near


@pic("47_porch_babushka_chair")
def p47():
    b = facade_bg() + steps_bg(580, 5, 44)
    b += small_crowd([(380, 1, "w"), (470, 1, "m"), (1130, -1, "m"), (1230, -1, "w"), (1330, -1, "m"), (560, 1, "w")], 600, .75)
    # astonished guests: arms up
    b += P(woman, 1160, 604, .78, -1, dress="#4a6a8a", hair="#2a1c14", wide=1.3, arm=[(20, 20), (30, -10)], arm2=[(10, 40), (20, 20)])
    b += P(gambler, 480, 600, .78, 1, coat="#3a3a50", hair="#6a5a4a", arm=[(26, 10), (40, -30)])
    # trunks and bags lower left
    b += trunk(1330, 885, 200) + trunk(1260, 800, 120) + g(rect(0, -80, 110, 80, "#7a4a2a", 14) + rect(30, -100, 50, 24, "#5a3a24", 8), 1170, 890)
    far, ch, near = porters_chair(940, 770, 1.2, 1, 4)
    b += far + ch + near
    b += P(potapych, 400, 860, 1.3, 1, arm=[(26, 50), (36, 90)], extra=rect(10, -90, 70, 60, "#7a4a2a", 10))
    b += P(marfa, 250, 870, 1.25, 1, arm=[(26, 50), (36, 90)], arm2=[(16, 50), (30, 96)], extra=ell(36, -66, 36, 30, "#a8483a"))
    return b


@pic("49_staircase_procession")
def p49():
    b = stairs_hall()
    # servants peeping over a solid balustrade at the top
    b += P(waiter, 560, 640, .9, 1) + P(marfa, 760, 650, .9, 1, dress="#4a6a8a") + P(porter, 1000, 640, .9, -1, coat="#4a4a58") + P(woman, 1180, 648, .9, -1, dress="#6a4a5a", hair="#2a1c14", wide=1.2)
    b += rect(150, 440, 1300, 150, "#6a4a2c", 8) + rect(150, 430, 1300, 24, "#4a2e1c", 6) + "".join(rect(190 + k * 80, 454, 30, 130, "#5a3a22", 6) for k in range(16))
    b += rect(150, 590, 1300, 14, "#3a2416")
    b += P(alexei, 610, 705, 1.0, 1, arm=[(14, 70), (30, 118)])
    far, ch, near = porters_chair(1010, 820, .92, 1, 4)
    b += far + ch + near
    b += P(potapych, 560, 880, 1.15, 1, arm=[(26, 50), (36, 90)], extra=rect(10, -90, 60, 50, "#7a4a2a", 10))
    b += P(marfa, 430, 890, 1.1, 1, arm=[(26, 50), (36, 90)], extra=ell(36, -66, 30, 26, "#a8483a"))
    return b


@pic("50_babushka_enters_suite")
def p50():
    b = salon(True, 1060, dx=50)
    b += sofa(1040, 650, 380)
    b += P(alexei, 130, 690, .95, 1)
    far, ch, near = porters_chair(600, 850, .9, 1, 2, babushka_k=dict(arm=[(14, 60), (30, 100)]))
    b += far + ch + near
    b += P(polina, 880, 740, 1.15, -1, arm=[(10, 50), (24, 90)], arm2=[(20, 60), (36, 98)])
    b += P(general, 1000, 860, 1.4, -1, arm=[(40, -20), (60, -70)], arm2=[(34, 0), (50, -40)], extra=blush(14, -286, 17))
    b += P(desgrieux, 1170, 850, 1.35, -1, arm=[(30, 20), (56, -10)], arm2=[(10, 56), (40, 100)])
    b += P(blanche, 1310, 850, 1.35, -1, arm=[(30, 20), (50, -16)], arm2=[(14, 56), (20, 98)])
    b += P(mme_cominges, 1470, 850, 1.3, -1, arm=[(30, 30), (60, 20)])
    return b


@pic("51_blanche_curtsy")
def p51():
    b = salon(True, 1080)
    b += P(potapych, 1430, 760, 1.2, -1, arm=[(20, 60), (30, 100)])
    b += babushka_chair(1070, 870, 1.45, -1, False, arm=[(30, 20), (50, -30)])
    sx, sy = at(1070, 870, 1.45, -1, 20, -276)
    b += stick_(sx + 69, sy + 40, -60, 320, 1.0)
    b += P(general, 260, 850, 1.4, 1, arm=[(30, 40), (48, 20)], arm2=[(30, 50), (44, 30)], tilt=4, extra=blush(14, -286, 17))
    b += P(blanche, 640, 880, 1.45, 1, sy=.9, tilt=6, arm=[(36, 70), (60, 104)], arm2=[(20, 70), (44, 100)])
    return b


@pic("52_babushka_questions")
def p52():
    b = salon(True, 640, dx=None)
    b += door(1390, 640, 150, 330, "#5a3a28", opened=True)
    b += P(potapych, 1080, 800, 1.3, -1, arm=[(20, 60), (30, 100)])
    b += babushka_chair(800, 870, 1.55, -1, False, arm=[(30, 20), (56, -30)])
    sx, sy = at(800, 870, 1.55, -1, 20, -276)
    b += stick_(sx + 30, sy + 74, -24, 330, 1.0)
    b += P(general, 330, 860, 1.4, 1, tilt=10, arm=[(24, 70), (40, 110)], arm2=[(30, 68), (46, 112)], extra=blush(14, -286, 17))
    b += P(desgrieux, 540, 800, 1.2, 1, arm=[(40, 30), (66, 0)], arm2=[(30, 50), (60, 20)])
    b += P(polina, 1220, 780, 1.2, -1, arm=[(10, 56), (24, 96)])
    b += P(astley, 1360, 780, 1.2, -1, extra=tophat(46, -160, .8, 0), arm=[(14, 70), (30, 110)])
    return b


if __name__ == "__main__":
    import sys
    render_all(sys.argv[1:] or None)

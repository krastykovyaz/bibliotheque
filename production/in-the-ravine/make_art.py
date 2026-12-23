#!/usr/bin/env python3
"""The illustrations of In the Ravine (Chekhov, 1900): art/*.svg (1600x900) and the two covers (3000x3000). Flat colour figures; the same people look the same everywhere:
old Tsybukin small, grey-bearded, black frock coat and big cap; Varvara stout, dark dress, grey bun; Aksinya slender, fair, green dress; Lipa slight, brown kerchief, pink dress at the
wedding; Anisim small, red beard, black coat; Stepan the deaf one in a brown coat; Crutch (Yelizarov) very tall and lean, white beard; Praskovya thin, dark kerchief.
The scalding of the child is never shown: only steam on a kitchen window and two shadows. Run in this folder: it writes art/*.svg (render.py makes the PNGs)."""
import math, os
import artlib
from artlib import *

# ---------------------------------------------------------------- the people
GREY = "#cfcfc6"


def tsy(x, y, s=1.0, flip=1, **k):
    k.setdefault("coat", "#1c1a22")
    k.setdefault("hair", GREY); k.setdefault("wide", .82); k.setdefault("tall", .88)
    return man(x, y, s, flip, style="short", beard=(GREY, 58), **k)


def anisim(x, y, s=1.0, flip=1, **k):
    k.setdefault("coat", "#26262e")
    k.setdefault("hair", "#8a4a2a")
    return man(x, y, s, flip, style="short", beard=("#a85a2a", 40), wide=.92, tall=.9, **k)


def stepan(x, y, s=1.0, flip=1, **k):
    k.setdefault("coat", "#6a5a48")
    return man(x, y, s, flip, hair="#7a5a3a", style="short", wide=.9, **k)


def crutch(x, y, s=1.0, flip=1, **k):
    k.setdefault("coat", "#7a6a50")
    return man(x, y, s, flip, hair="#e4e4dc", style="short", beard=("#e4e4dc", 52), wide=.72, tall=1.12, **k)


def yakov(x, y, s=1.0, flip=1, **k):
    k.setdefault("coat", "#6a5a4a")
    return man(x, y, s, flip, hair="#bdbdb4", style="bald", wide=.8, tall=.95, **k)


def moujik(x, y, s=1.0, flip=1, hair="#6a4a2a", **k):
    k.setdefault("coat", "#6a5a4a")
    return man(x, y, s, flip, hair=hair, style="short", beard=("#2a2018", 56), wide=.9, **k)


def priest(x, y, s=1.0, flip=1, **k):
    k.setdefault("coat", "#d9bd62")
    return man(x, y, s, flip, hair="#4a3a30", style="long", beard=("#4a3a30", 90), **k)


def varvara(x, y, s=1.0, flip=1, **k):
    k.setdefault("dress", "#3a3a46")
    return woman(x, y, s, flip, hair="#8a7a6a", style="bun", wide=1.25, **k)


def aksinya(x, y, s=1.0, flip=1, **k):
    k.setdefault("dress", "#4e9a58")
    return woman(x, y, s, flip, hair="#d8b070", style="bun", **k)


def lipa(x, y, s=1.0, flip=1, **k):
    k.setdefault("dress", "#8c7a6a")
    k.setdefault("hair", "#6a4a2a")
    return woman(x, y, s * .94, flip, style="scarf", **k)


def praskovya(x, y, s=1.0, flip=1, **k):
    k.setdefault("dress", "#5a4a44")
    return woman(x, y, s * .93, flip, hair="#a8a8a4", style="scarf", tilt=3, **k)


def cap(x, y, s=1.0, flip=1, tall=1.0, col="#2a2630"):
    """A man's cap on the head of man(x, y, s, flip, tall=tall)."""
    hx, hy = x + 6 * s * flip, y + s * (-262 * tall - 40)
    return g(ell(0, -26, 27, 13, col) + rect(-27, -32, 54, 13, col, 5) + path("M12 -22 L46 -14 L14 -10 Z", col), hx, hy, s, flip)


def kerchief(x, y, s=1.0, flip=1, col="#a84a4a"):
    hx, hy = x + 5 * s * flip, y + s * (-252 - 38)
    return g(path("M-30 -6 C-30 -50 24 -56 30 -12 C14 -24 -8 -22 -14 -4 L-26 22 Z", col), hx, hy, s, flip)


def bow(x, y, s, flip, ang, fn, **k):
    return f'<g transform="rotate({ang} {x} {y-120*s})">{fn(x, y, s, flip, **k)}</g>'


def paper(x, y, w, h, rot=0, text=True, col="#f1ead6"):
    b = rect(0, 0, w, h, col, 3, 'stroke="#c8bc9c" stroke-width="2"')
    if text:
        b += "".join(line(12, 16 + i * 12, w - 12 - (i % 3) * 14, 16 + i * 12, "#5a4a3a", 2, op(.6)) for i in range(int((h - 20) / 12)))
    return f'<g transform="translate({x} {y}) rotate({rot})">{b}</g>'


def starsky(seed, n=70, h=520, top="#0d1030", bot="#2a2c58"):
    r = R(seed)
    return vgrad(0, 0, W, h, top, bot) + "".join(circ(r.uniform(0, W), r.uniform(0, h - 60), r.uniform(1.2, 3), "#f4efe0", op(f"{r.uniform(.4, 1):.2f}")) for _ in range(n))


# ---------------------------------------------------------------- places
def sky_day(h=520, a="#86bce4", b="#e8f0ea"):
    return vgrad(0, 0, W, h, a, b)


def ground(y, c1="#6e8a48", c2="#3e5428"):
    return vgrad(0, y, W, H - y, c1, c2)


def hut(x, y, s=1.0, wall_="#c9b48a", roof="#8a7a48", lit=False):
    b = rect(-110, -92, 220, 92, wall_) + path("M-132 -88 L-86 -150 L86 -150 L132 -88 Z", roof) + rect(-70, -66, 38, 34, "#ffc873" if lit else "#4a5058") + rect(30, -66, 38, 34, "#ffc873" if lit else "#4a5058")
    b += line(-51, -66, -51, -32, wall_, 3) + line(49, -66, 49, -32, wall_, 3) + rect(-8, -50, 26, 50, "#5a3a28")
    return g(b, x, y, s)


def church(x, y, s=1.0, wall_="#f0ece0", roof="#3f6a4a"):
    b = rect(-120, -150, 240, 150, wall_) + path("M-136 -148 L0 -230 L136 -148 Z", roof) + rect(-34, -330, 68, 190, wall_) + path("M-42 -326 L0 -400 L42 -326 Z", roof)
    b += path("M0 -400 L0 -440 M-14 -424 L14 -424", "none", GOLD, 5) + rect(-14, -300, 28, 56, "#2a2630") + "".join(rect(dx, -110, 24, 60, "#4a5058") for dx in (-80, 56)) + rect(-14, -64, 28, 64, "#5a3a28")
    b += ell(-86, -156, 28, 34, roof) + path("M-86 -190 l0 -22", "none", GOLD, 4)
    return g(b, x, y, s)


def mill(x, y, s=1.0, chim=3, smoke=True):
    b = rect(-150, -110, 300, 110, "#8a4a3a") + path("M-160 -108 L-100 -160 L100 -160 L160 -108 Z", "#5a3a3a")
    b += "".join(rect(-120 + i * 62, -84, 34, 40, "#d8c070") for i in range(5))
    for i in range(chim):
        cx = -110 + i * 100
        b += rect(cx, -290 + i * 20, 28, 140 - i * 20, "#7a3a2a")
        if smoke:
            b += ell(cx + 20, -310 + i * 20, 40, 18, "#8a8a90", op(.5)) + ell(cx + 50, -340 + i * 20, 52, 20, "#9a9aa0", op(.35))
    return g(b, x, y, s)


def fence(x0, x1, y, col="#6a4a30", n=None):
    n = n or int((x1 - x0) / 40)
    return "".join(rect(x0 + i * (x1 - x0) / n, y - 70, 14, 70, col) for i in range(n + 1)) + rect(x0, y - 52, x1 - x0, 8, col) + rect(x0, y - 26, x1 - x0, 8, col)


def willow(x, base, h, seed=1, col=("#4f6a3a", "#5e7a40", "#3f5a30")):
    r = R(seed)
    b = path(f"M{x-12} {base} L{x-8} {base-h*.5:.0f} L{x+8} {base-h*.5:.0f} L{x+14} {base} Z", "#3a2a1c")
    for _ in range(22):
        px, py = x + r.uniform(-.3, .3) * h, base - h * .62 + r.uniform(-.22, .22) * h
        b += ell(px, py, r.uniform(.07, .12) * h, r.uniform(.08, .14) * h, r.choice(col))
        b += line(px, py, px + r.uniform(-8, 8), py + r.uniform(40, 90), r.choice(col), 3, op(.8))
    return b


def birch(x, base, h, leaf=("#5a8a40", "#6a9a48", "#4a7a38")):
    b = path(f"M{x-8} {base} L{x-5} {base-h*.6:.0f} L{x+5} {base-h*.6:.0f} L{x+9} {base} Z", "#e8e4dc") + "".join(rect(x - 7, base - k * h * .1, 12, 5, "#2a2420") for k in range(1, 6))
    r = R(int(x))
    for _ in range(18):
        b += ell(x + r.uniform(-.2, .2) * h, base - h * .75 + r.uniform(-.2, .2) * h, r.uniform(.06, .11) * h, r.uniform(.05, .09) * h, r.choice(leaf))
    return b


def icons(x, y, s=1.0, lit=True):
    b = rect(-70, -150, 140, 150, "#2a1a14", 4) + rect(-60, -140, 56, 100, "#b88a3a") + rect(8, -140, 52, 100, "#c8a050") + circ(-32, -108, 14, "#e8c890") + circ(34, -108, 14, "#e8c890")
    b += rect(-58, -34, 116, 8, "#4a2a1c")
    b += (glow(0, -20, 90, "#ff5a3a", .7) + circ(0, -14, 8, "#ff7a4a") + line(0, -30, 0, -20, "#e8c890", 3)) if lit else ""
    return g(b, x, y, s)


def interior(col="#9a7a56", stripe="#8a6a48", night=False, lit=True, fy=650):
    b = wall(col, stripe, "#4a3020", fy)
    if lit:
        b += glow(800, 420, 760, "#ffc873", .3 if not night else .42)
    return b


def hut_window(x, y, w=240, h=300, night=False, geranium=True, frost=False):
    b = rect(x - 12, y - 12, w + 24, h + 24, "#3a2418", 4) + vgrad(x, y, w, h, *(("#10163a", "#2a3058") if night else ("#a9c8e0", "#e6efea")))
    b += line(x + w / 2, y, x + w / 2, y + h, "#3a2418", 8) + line(x, y + h * .4, x + w, y + h * .4, "#3a2418", 8)
    if geranium:
        b += rect(x - 16, y + h + 6, w + 32, 14, "#5a3a28") + "".join(circ(x + 30 + i * (w - 60) / 4, y + h - 6, 14, "#c8303a") + ell(x + 30 + i * (w - 60) / 4 - 10, y + h + 2, 14, 8, "#3a6a34") for i in range(5))
    return b


def moon(x, y, r=60, full=False):
    return glow(x, y, r * 4, "#f2ecd0", .3) + circ(x, y, r, "#f2ecd0") + ("" if full else circ(x + r * .45, y - r * .1, r * .9, "#101436"))


def cart(x, y, s=1.0, flip=1, col="#7a5a34", load=None):
    b = rect(-120, -90, 240, 40, col, 6) + rect(-120, -140, 12, 52, col) + rect(108, -140, 12, 52, col)
    b += "".join(circ(cx, -34, 40, "#2a1c14") + circ(cx, -34, 30, "#8a6a40") + circ(cx, -34, 6, "#2a1c14") + "".join(line(cx, -34, cx + 30 * math.cos(a), -34 + 30 * math.sin(a), "#2a1c14", 3) for a in (0, 1, 2, 3, 4, 5)) for cx in (-70, 76))
    b += line(120, -70, 230, -86, "#2a1c14", 8) + (load or "")
    return g(b, x, y, s, flip)


def brickpile(x, y, s=1.0):
    b = ""
    for r_ in range(4):
        for c in range(6 - r_):
            b += rect(-90 + r_ * 15 + c * 30, -r_ * 16 - 16, 28, 14, "#b84a2a" if (r_ + c) % 2 else "#c85a32", 2)
    return g(b, x, y, s)


# ---------------------------------------------------------------- the pictures
def ukleyevo_ravine():
    b = sky_day(560, "#8cc4ea", "#f2eed8") + glow(1250, 110, 320, "#fff4c8", .5)
    b += hill(470, "#a8b878", 11, 14)
    # the village in the hollow: only the belfry and the chimneys show above the edge
    b += church(560, 520, .62) + mill(900, 520, .6) + mill(1180, 526, .5, chim=2) + g(rect(-6, -130, 12, 130, "#7a3a2a") + ell(6, -150, 36, 14, "#8a8a90", op(.5)), 1380, 520, 1)
    b += hill(520, "#6e8a48", 12, 12) + vgrad(0, 540, W, 360, "#7e9a54", "#4a6a30") + tufts(3, 560, 880, 50, "#d8c870")
    b += path("M-100 880 C300 780 700 700 1000 690 C1300 680 1600 700 1700 690 L1700 770 C1300 780 900 790 560 880 Z", "#c8b48a") + path("M-100 880 C300 780 700 700 1000 690", "none", "#a8946a", 6)
    b += "".join(path(f"M{x} {y} q8 -8 16 0 q-8 10 -16 0 Z", "#2a2420") for x, y in ((300, 150), (360, 190), (420, 140)))
    b += moujik(1000, 830, 1.2, 1, coat="#7a6a58", arm=[(30, 50), (60, 20)]) + cap(1000, 830, 1.2, 1) + woman(840, 870, 1.15, 1, dress="#9a5a4a", hair="#4a3020", style="scarf")
    return b


def tsybukin_house():
    b = sky_day(520, "#9ac4dc", "#eae6d4") + hill(500, "#9aa878", 21, 12) + mill(250, 560, .8, chim=3) + mill(1500, 575, .55, chim=2)
    b += vgrad(0, 540, W, 360, "#7a8a54", "#4a4a30") + path("M0 760 C500 730 1100 740 1600 770 L1600 900 L0 900 Z", "#6a5a42") + ell(500, 850, 240, 22, "#4a3e2c") + ell(1100, 820, 200, 18, "#4a3e2c")
    b += church(1330, 700, 1.25) + house(640, 740, 1.65, wall_="#d6cfc0", roof="#6a7a8a", lit=True)
    b += rect(430, 650, 60, 44, "#3a2418", 3) + rect(437, 656, 46, 30, "#e8d8a0", 2) + "".join(circ(447 + i * 14, 640, 7, "#c8303a") for i in range(3))
    b += willow(130, 790, 300, 5) + willow(1000, 770, 240, 7) + fence(90, 400, 800)
    b += tsy(760, 790, 1.15, 1, arm=[(10, 80), (20, 110)]) + cap(760, 790, 1.15, 1, .88, "#1c1a22")
    return b


def varvara_alms():
    b = sky_day(420, "#a8cce4", "#eee8d4") + ground(400, "#8a9a58", "#5a6a38")
    b += rect(0, 120, 900, 560, "#d6cdb4") + path("M-30 130 L450 20 L930 130 Z", "#6a7a8a") + hut_window(80, 220, 200, 240) + hut_window(560, 220, 200, 240) + glow(180, 340, 260, "#ffc873", .3)
    b += rect(300, 300, 220, 380, "#5a3a28") + rect(312, 312, 196, 368, "#7a5a3c") + rect(260, 670, 300, 30, "#a89874") + rect(230, 700, 360, 24, "#988864")
    b += rect(0, 700, W, 200, "#b8a47a") + ell(1100, 820, 400, 50, "#a8946a", op(.6)) + fence(940, 1600, 640)
    b += varvara(400, 670, 1.1, 1, arm=[(40, 60), (90, 70)], arm2=[(0, 60), (10, 100)])
    b += woman(1000, 860, 1.25, -1, dress="#6a4a3a", hair="#7a5a3a", style="scarf", arm=[(-40, 50), (-90, 40)]) + man(1180, 860, 1.25, -1, coat="#5a5248", hair="#7a6a5a", style="short", beard=("#7a6a5a", 40), arm=[(-30, 60), (-50, 90)])
    b += woman(1380, 860, 1.2, -1, dress="#4a4a58", hair="#9a9a98", style="scarf") + g(line(0, 0, 4, -300, "#4a3a2a", 8), 1450, 870, 1.0) + g(circ(0, 0, 9, GOLD), 884, 490, 1)
    b += g(circ(0, 0, 11, "#e8c870") + circ(0, 0, 6, "#b8903a"), 520, 530, 1)
    return b


def morning_droshky():
    b = vgrad(0, 0, W, 560, "#f2c8a0", "#f6e2c0", "#cfe0e8") + glow(300, 560, 500, "#ffe0a0", .55) + ground(560, "#8a9a58", "#5a6a38") + path("M0 700 C500 680 1100 690 1600 710 L1600 900 L0 900 Z", "#b8a47a")
    b += house(340, 700, 1.35, wall_="#d6cfc0", roof="#6a7a8a", lit=True) + fence(560, 780, 720)
    b += horse(1330, 820, 1.2, 1, col="#17121a") + line(1130, 730, 1280, 700, "#2a1c14", 8) + g(circ(0, -44, 44, "#2a1c14") + circ(0, -44, 34, "#c8a050") + circ(0, -44, 6, "#2a1c14") + rect(-100, -150, 190, 40, "#3a2a1c", 8) + rect(-100, -110, 30, 50, "#3a2a1c") + line(-70, -60, 120, -60, "#2a1c14", 6), 960, 840, 1.2)
    b += tsy(970, 760, 1.2, 1, sit=True, arm=[(30, 60), (50, 70)]) + cap(970, 760, 1.2, 1, .88, "#1c1a22")
    b += aksinya(260, 880, 1.3, 1, arm=[(30, 60), (46, 20)], dress="#6e8a58") + varvara(120, 880, 1.2, 1, dress="#2a2a34", arm=[(14, 70), (20, 110)])
    b += moujik(640, 860, 1.1, 1, arm=[(20, 60), (30, 40)]) + "".join(circ(1420 + i * 18, 590, 6, "#e86a6a") for i in range(3))
    return b


def khryminy_joyride():
    b = vgrad(0, 0, W, 560, "#6a78b0", "#e8a870", "#f6d890") + moon(1380, 150, 50, True) + hill(540, "#5a6a58", 31, 12) + ground(560, "#6a7a48", "#3e4a2a")
    b += path("M0 700 C500 680 1100 690 1600 710 L1600 900 L0 900 Z", "#a89472") + "".join(ell(300 + i * 200, 740 + (i % 2) * 20, 130, 20, "#d8c8a0", op(.5)) for i in range(5))
    b += hut(1380, 640, 1.1, lit=True) + willow(1150, 660, 260, 8) + church(160, 600, .9)
    b += horse(640, 800, 1.1, -1, col="#6a3c24") + horse(820, 810, 1.1, -1, col="#2a2018") + line(760, 690, 980, 730, "#17121a", 7) + g(rect(-130, -170, 240, 60, "#7a2a2a", 10) + rect(-130, -110, 240, 20, "#2a1c14") + "".join(circ(cx, -34, 46, "#17121a") + circ(cx, -34, 34, "#c8a050") for cx in (-70, 70)), 1100, 820, 1)
    b += man(1060, 740, 1.15, -1, coat="#3a3a58", hair="#2a2018", style="short", moust="#2a2018", sit=True) + man(1140, 740, 1.15, -1, coat="#5a3a3a", hair="#8a6a3a", style="short", sit=True, arm=[(30, 50), (60, 30)])
    b += aksinya(1330, 880, 1.3, -1, dress="#e8e0d0", arm=[(-30, 60), (-50, 90)]) + g(path("M-60 -10 Q0 -80 60 -10 Z", "#a84a5a") + line(0, -46, 0, 80, "#3a2a1c", 4), 1300, 600, 1.1)
    b += g(ell(0, 0, 36, 24, "#e8dcc0") + circ(30, -14, 14, "#d8c8a0"), 380, 880, 1)
    return b


def interior_pair(lit_col="#a8845a"):
    return interior(lit_col, "#98744c")


def anisim_letters():
    b = interior() + icons(220, 470, 1.4) + hut_window(1180, 130, 240, 280, night=False)
    b += table(800, 640, 760, 200, "#e4dcc4") + samovar(1000, 650, 1.0) + cup(620, 640, 1.2) + cup(700, 646, 1.2)
    b += tsy(520, 800, 1.55, 1, sit=True, arm=[(50, 20), (96, -10)], arm2=[(40, 30), (84, 0)]) + varvara(1120, 820, 1.4, -1, sit=True)
    b += paper(584, 510, 120, 150, -10) + g(path("M0 0 q20 -10 40 0", "none", "#3a2a1a", 3), 600, 640, 1)
    return b


def anisim_sleigh():
    b = vgrad(0, 0, W, 560, "#6a7078", "#a8aeb2") + rect(0, 520, W, 380, "#d8dcdc") + rain(77, 120, .5, "#f4f6f8") + "".join(circ((i * 97) % 1600, (i * 53) % 900, 3, "#fff", op(.8)) for i in range(60))
    b += house(430, 640, 1.9, wall_="#cfc8b8", roof="#5a6a78", lit=False) + hut_window(300, 380, 120, 130, geranium=False)
    b += g(tsy(0, 0, 1, 1) + cap(0, 0, 1, 1, .88, "#1c1a22"), 330, 512, .42) + g(varvara(0, 0, 1, -1), 400, 512, .38)
    b += path("M0 780 C400 740 900 770 1600 800 L1600 900 L0 900 Z", "#b8c0c4") + horse(900, 800, 1.1, -1, col="#4a3a2c") + g(path("M0 0 L180 0 Q220 -20 230 -50 L-10 -60 Z", "#3a2a1c") + rect(10, -60, 12, 60, "#3a2a1c"), 1140, 800, 1.1)
    b += anisim(1180, 770, 1.15, -1, sit=True, coat="#3a3a44") + moujik(1270, 770, 1.05, -1, sit=True)
    return b


def bride_viewing():
    b = interior() + icons(1330, 470, 1.4) + hut_window(120, 130, 220, 270, night=False)
    b += table(760, 650, 700, 190, "#e8e0c8") + "".join(plate(x, 662, c, .75) for x, c in ((560, "#b8602c"), (760, "#c89048"), (960, "#a84a3a"))) + g(rect(-12, -66, 24, 66, "#3a5a3a") + rect(-5, -90, 10, 26, "#3a5a3a"), 860, 640, 1)
    b += tsy(500, 810, 1.4, 1, sit=True, arm=[(40, 40), (80, 30)]) + woman(1010, 810, 1.35, -1, dress="#5a4a58", hair="#7a6a5a", style="bun", sit=True, arm=[(-30, 50), (-60, 30)])
    b += anisim(670, 840, 1.4, 1, arm=[(30, 40), (40, 10)], tilt=2)
    b += lipa(1280, 880, 1.5, -1, dress="#e098ae", arm=[(-4, 60), (6, 100)]) + path("M1226 332 q8 -10 14 4 l-4 22 Z", "#d8303a") + circ(1224, 352, 12, "#e83844")
    b += rect(1400, 200, 300, 700, "#2a1c14") + praskovya(1500, 880, 1.45, -1, arm=[(-10, 60), (-24, 20)], arm2=[(-4, 60), (-18, 28)])
    return b


def dressmakers():
    b = sky_day(500, "#9ac4dc", "#f0ecd8") + hill(480, "#a8b878", 41, 12) + church(1300, 500, .5) + hut(1040, 500, .5) + hut(1470, 510, .45) + ground(500, "#b0b868", "#7a8a48") + tufts(9, 520, 880, 80, "#d8c870")
    b += ell(700, 760, 520, 120, "#8a7a42") + ell(700, 730, 480, 100, "#9a8a4c")
    for x, fl, dr in ((520, 1, "#5a4a64"), (800, -1, "#4a5a64")):
        b += woman(x, 800, 1.45, fl, dress=dr, hair="#8a7a6a", style="scarf", sit=True, arm=[(20 * fl, 40), (10 * fl, -30)], arm2=[(0, 40), (10, -10)], tilt=8 * fl)
        b += "".join(circ(x + fl * 12 + 8 * i, 560 + 30 * i, 5, "#7ac0e8") for i in range(3))
    b += g(rect(-34, -50, 68, 50, "#d8d0b0", 8) + rect(-26, -64, 52, 18, "#f4efe2", 4) + "".join(rect(-24 + i * 14, -92, 8, 36, "#f4efe2") for i in range(4)), 660, 790, 1.2)
    return b


def samorodov_talk():
    b = interior() + icons(1330, 470, 1.4) + hut_window(120, 130, 220, 270)
    b += table(740, 650, 760, 200, "#e4dcc4") + samovar(940, 660, .95)
    b += "".join(circ(560 + 22 * i + (j % 2) * 10, 636 - 6 * j, 11, "#e8ecf0", e='stroke="#9aa0a8" stroke-width="2"') for i in range(4) for j in range(2))
    b += tsy(1210, 820, 1.4, -1, sit=True, arm=[(-20, 60), (-40, 80)]) + varvara(1060, 830, 1.35, -1, sit=True)
    b += anisim(430, 850, 1.45, 1, arm=[(30, 30), (60, -20)], arm2=[(10, 80), (20, 120)], coat="#2a2a34") + rect(446, 842, 34, 12, "#2a2a30", 4) + "".join(circ(468 + i * 7, 484, 3, "#c8303a") for i in range(3))
    b += path("M360 520 l8 -30 l50 0 l8 30 z", "#2a2630", e=op(.0)) + g(line(0, 0, 0, 36, "#c8303a", 6), 456, 480, 1)
    return b


def wedding_morning():
    b = sky_day(520, "#9ac8e4", "#f4eed8") + ground(520, "#8a9a58", "#5a6a38") + path("M0 700 C500 680 1100 690 1600 710 L1600 900 L0 900 Z", "#b8a47a")
    b += house(1180, 640, 1.7, wall_="#d6cfc0", roof="#6a7a8a", lit=True) + willow(110, 640, 300, 3) + fence(0, 300, 660)
    for i, tx in enumerate((300, 620, 940)):
        b += g(rect(-150, -80, 300, 18, "#f2ede0") + rect(-130, -62, 12, 62, "#3a2418") + rect(118, -62, 12, 62, "#3a2418") + g(path("M-120 -86 q50 -34 100 0 z", "#b8602c") + ell(30, -88, 40, 12, "#c89048") + circ(100, -92, 8, "#3a5a3a") + rect(110, -120, 10, 36, "#3a5a3a"), 0, 0, 1), tx, 780, 1.2)
    b += tsy(500, 860, 1.4, 1, arm=[(30, 60), (60, 50)], arm2=[(-10, 60), (-30, 70)]) + cap(500, 860, 1.4, 1, .88, "#1c1a22")
    b += aksinya(1230, 880, 1.35, -1, dress="#e8e0d0", arm=[(-40, 20), (-70, -20)], tilt=-6) + woman(780, 880, 1.2, 1, dress="#2a2a34", hair="#8a7a6a", style="bun", wide=1.25, arm=[(20, 50), (50, 40)])
    b += horse(1480, 850, .8, -1, col="#3a2a1c") + g(path("M0 0 q30 40 60 0", "none", "#c8303a", 6) + path("M0 20 q30 40 60 0", "none", "#3a78c8", 6), 1440, 600, 1)
    return b


def church_wedding():
    b = rect(0, 0, W, H, "#2a2024") + vgrad(0, 0, W, 640, "#3a2a2c", "#5a4234") + rect(0, 640, W, 260, "#6a5240")
    b += rect(260, 110, 1080, 520, "#2a1a14") + "".join(rect(280 + c * 130, 130 + r_ * 160, 112, 140, "#b88a3a", 6) + circ(336 + c * 130, 200 + r_ * 160, 28, "#e8c890") for c in range(8) for r_ in range(3))
    b += rect(740, 130, 120, 480, "#6a4a1a") + path("M770 200 L830 200 L830 560 L770 560 Z", "#1a1014") + glow(800, 160, 400, "#ffc873", .3)
    b += g(path("M0 0 L0 90", "none", GOLD, 5) + circ(0, 130, 54, "none", f'stroke="{GOLD}" stroke-width="6"') + "".join(rect(-4 + math.cos(a) * 54, 126 + math.sin(a) * 54, 8, 26, "#f4efe2") + glow(math.cos(a) * 54, 112 + math.sin(a) * 54, 40, "#ffd27a", .8) for a in (0, 1, 2, 3, 4, 5)), 800, 0, 1.3)
    b += "".join(candle(x, 640, 1.3) for x in (360, 480, 1120, 1240)) + priest(800, 790, 1.35, 1, arm=[(40, 50), (70, 20)])
    b += anisim(930, 880, 1.45, -1, coat="#17121a", arm=[(-20, 70), (-30, 110)]) + lipa(680, 880, 1.45, 1, dress="#e098ae", hair="#6a4a2a", arm=[(10, 70), (24, 100)]) + path("M650 330 q10 -8 18 2 l-4 22 Z", "#d8303a", e='opacity=".0"')
    b += g(circ(0, 0, 18, "none", f'stroke="{GOLD}" stroke-width="6"') + circ(0, 0, 8, "#e8c870"), 760, 330, 1) + g(circ(0, 0, 18, "none", f'stroke="{GOLD}" stroke-width="6"'), 940, 330, 1)
    b += "".join(woman(x, 900 + (i % 2) * 6, 1.1, 1, dress=c, hair="#6a5a4a", style="scarf") for i, (x, c) in enumerate(((140, "#7a4a5a"), (260, "#4a5a7a"), (1380, "#6a7a4a"), (1500, "#7a5a3a"))))
    return b


def table_guests(cx=800, ty=650, w=1400):
    b = ""
    cols = ["#5a4a58", "#6a5a3a", "#3a4a58", "#5a3a3a", "#4a5a3a", "#6a4a4a", "#3a3a4a"]
    for i in range(9):
        x = 150 + i * 160
        fn = (lambda x_, f=1: woman(x_, 790, 1.2, 1, dress=cols[i % 7], hair="#6a5a4a", style="scarf", sit=True)) if i % 3 == 1 else (lambda x_, f=1, c=cols[i % 7], i=i: man(x_, 790, 1.2, 1, coat=c, hair=["#4a3a2a", "#8a8a80", "#6a4a2a"][i % 3], style="short", sit=True, beard=("#4a3a2a", 50) if i % 2 else None))
        b += fn(x)
    return b


def wedding_feast():
    b = rect(0, 0, W, H, "#4a3626") + wall("#9a7a56", "#8a6a48", "#4a3020", 640) + glow(800, 420, 900, "#ffc873", .3) + icons(1450, 470, 1.2)
    b += table_guests() + table(800, 650, 1500, 210, "#f0ece0") + "".join(plate(150 + i * 140, 660, c, .65) for i, c in zip(range(10), ["#b8602c", "#c89048", "#a84a3a"] * 4))
    b += "".join(g(ell(0, 0, 14, 40, "#3a5a3a") + rect(-5, -70, 10, 40, "#3a5a3a"), x, 636, .9) for x in (330, 640, 960, 1280))
    b += crutch(820, 800, 1.5, 1, arm=[(30, 20), (50, -50)], arm2=[(-10, 60), (-30, 100)]) + g(path("M-10 0 L10 0 L6 26 L-6 26 Z", "#e8ecf0"), 884, 200, 1) + anisim(1130, 900, 1.2, -1, arm=[(-20, 60), (-26, 100)])
    return b


def samorodov_toast():
    b = interior() + icons(1330, 470, 1.4) + hut_window(120, 130, 220, 270, night=True) + glow(800, 420, 800, "#ffc873", .25)
    b += table(800, 660, 900, 200, "#e8e0c8") + "".join(plate(x, 672, c, .7) for x, c in ((540, "#b8602c"), (1060, "#c89048")))
    b += g(rect(-14, -80, 28, 80, "#6a3a20") + rect(-6, -108, 12, 30, "#6a3a20") + rect(-12, -64, 24, 30, "#e8d8a0"), 800, 650, 1.1)
    b += anisim(560, 850, 1.45, 1, sit=True, arm=[(40, 30), (80, -40)]) + g(circ(0, 0, 3, "#fff"), 640, 560, 1) + lipa(420, 850, 1.45, 1, dress="#e098ae", hair="#6a4a2a", sit=True)
    b += woman(1120, 850, 1.4, -1, dress="#5a4a58", hair="#7a6a5a", style="bun", sit=True, arm=[(-20, 40), (-50, 10)])
    b += g(path("M-8 0 L8 0 L5 22 L-5 22 Z", "#f4efe2") + rect(-4, 22, 8, 12, "#f4efe2"), 650, 566, 1)
    return b


def wedding_dance():
    b = rect(0, 0, W, H, "#3a2a22") + wall("#8a6a4c", "#7a5a40", "#4a3020", 640) + glow(800, 400, 900, "#ffc873", .38) + rug(800, 800, 760, "#6a2a2c")
    b += man(420, 780, 1.2, 1, coat="#5a3a3a", hair="#2a2018", style="short", sit=True, arm=[(20, 60), (50, 60)])
    b += aksinya(800, 880, 1.6, 1, dress="#4e9a58", arm=[(40, 20), (90, -20)], arm2=[(-30, 40), (-60, 30)], tilt=-5) + path("M700 860 C640 880 520 900 440 880 C560 870 640 850 700 800 Z", "#3e8a4a")
    b += man(1180, 880, 1.45, -1, coat="#2a2a38", hair="#2a2018", style="short", moust="#2a2018", arm=[(-30, 40), (-60, 10)], arm2=[(10, 40), (30, 0)]) + g(ell(0, 0, 14, 40, "#3a5a3a") + rect(-5, -70, 10, 40, "#3a5a3a"), 1120, 520, 1) + g(ell(0, 0, 14, 40, "#3a5a3a"), 1250, 560, 1)
    b += stepan(1450, 880, 1.35, -1, sit=True, arm=[(-20, 60), (-30, 50)]) + "".join(circ(1370 + i * 18, 600 + (i % 2) * 8, 7, "#8a6a3a") for i in range(5))
    b += "".join(candle(x, 640, 1.1) for x in (560, 1040))
    return b


def varvara_unbelief(bowing=False):
    b = interior("#8a6a50", "#7a5a40", night=True) + hut_window(1150, 140, 220, 260, night=True) + icons(250, 480, 1.7) + glow(250, 400, 360, "#ff5a3a", .35) + glow(520, 340, 200, "#4a7ae8", .3)
    b += g(circ(0, 0, 9, "#4a7ae8") + circ(0, 0, 4, "#bcd0ff") + line(0, -30, 0, -9, "#e8c890", 3), 520, 360, 1) + rug(760, 820, 640, "#5a2a2c")
    b += g(rect(-40, -40, 80, 40, "#5a3a24", 4), 1000, 770, 1.0)
    if not bowing:
        b += varvara(980, 860, 1.55, -1, sit=True, seat="#5a3a28", arm=[(-30, 60), (-60, 80)], arm2=[(-20, 60), (-50, 90)]) + g(path("M0 0 L60 -20 L74 20 L10 30 Z", "#c8303a") + line(60, -20, 90, -90, "#e8e0d0", 3), 830, 640, 1)
        b += anisim(600, 880, 1.55, 1, arm=[(30, 50), (60, 40)], arm2=[(10, 80), (20, 120)])
    else:
        b += varvara(980, 860, 1.55, -1, sit=True, seat="#5a3a28", arm=[(-10, 20), (-30, 0)], arm2=[(-10, 30), (-40, 10)], tilt=-5)
        b += bow(680, 880, 1.55, 1, 52, anisim, arm=[(30, 90), (60, 130)], arm2=[(10, 80), (20, 120)])
    return b


def anisim_bows():
    return varvara_unbelief(True)


def leaving_ukleyevo():
    b = sky_day(560, "#7ab8e8", "#eef2e4") + hill(540, "#9ab070", 61, 16) + vgrad(0, 560, W, 340, "#8aa254", "#4a6a30")
    # the ravine behind: village far down
    b += path("M0 560 C300 640 600 700 900 700 C1200 700 1400 640 1600 560 L1600 900 L0 900 Z", "#7a9448") + church(300, 700, .6) + "".join(hut(x, y, .42, lit=False) for x, y in ((520, 730), (700, 742), (860, 730), (1020, 740), (1180, 722))) + mill(1420, 690, .5, chim=2)
    b += "".join(g(ell(0, 0, 30, 18, "#3a2a1c") + ell(-10, 0, 18, 14, "#e8e0d0"), x, y, 1) for x, y in ((420, 790), (480, 800), (560, 790)))
    b += path("M-100 900 C400 840 900 760 1700 700 L1700 790 C1000 830 600 900 400 900 Z", "#c8b48a")
    b += "".join(path(f"M{x} {y} q8 -8 16 0 q-8 10 -16 0 Z", "#2a2420") for x, y in ((200, 150), (400, 120), (900, 180), (1250, 130), (1400, 200)))
    b += horse(1060, 760, 1.15, 1, col="#f2eee6") + line(1250, 690, 1330, 700, "#2a1c14", 7) + g(rect(-100, -140, 200, 40, "#3a2a1c", 8) + rect(-100, -110, 30, 50, "#3a2a1c") + "".join(circ(cx, -30, 38, "#17121a") + circ(cx, -30, 28, "#c8a050") for cx in (-60, 60)), 1420, 780, 1.2)
    b += tsy(1440, 720, 1.2, 1, sit=True, arm=[(30, 60), (50, 70)]) + cap(1440, 720, 1.2, 1, .88, "#1c1a22") + anisim(1360, 730, 1.15, -1, sit=True, arm=[(-10, 60), (-20, 90)])
    return b


def lipa_stairs():
    b = sky_day(420, "#80bce8", "#f0f2e6") + ground(400, "#8a9a58", "#5a6a38") + rect(0, 140, 800, 560, "#d6cdb4") + path("M-30 150 L400 40 L830 150 Z", "#6a7a8a") + hut_window(70, 240, 200, 240) + hut_window(520, 240, 200, 240)
    b += rect(280, 300, 240, 400, "#5a3a28") + "".join(rect(240 + i * 14, 600 + i * 28, 320 - i * 28, 28, "#b8a47a" if i % 2 else "#a89874") for i in range(4)) + rect(0, 720, W, 180, "#b8a47a")
    b += fence(800, 1600, 700) + "".join(tree(x, 700, 300, seed=x // 100, leaf=("#6a9a48", "#7aaa50", "#5a8a40")) for x in (1150, 1480))
    b += bow(420, 790, 1.7, 1, 28, lipa, dress="#9a8a78", arm=[(40, 90), (80, 130)], arm2=[(30, 60), (40, 110)]) + g(ell(0, 0, 70, 22, "#8a6a3a") + path("M-70 0 L-60 -40 L60 -40 L70 0 Z", "#9a7a44") + ell(0, -40, 60, 14, "#4a3a2a"), 600, 830, 1)
    b += tsy(1020, 840, 1.25, -1, arm=[(-30, 60), (-50, 40)]) + cap(1020, 840, 1.25, -1, .88, "#1c1a22") + moujik(1300, 860, 1.25, -1, coat="#6a5a4a", hair="#9a9a92", arm=[(-30, 40), (-40, 10)])
    b += "".join(path(f"M{x} {y} q8 -8 16 0 q-8 10 -16 0 Z", "#2a2420") for x, y in ((300, 140), (500, 110), (900, 160))) + "".join(circ(x, y, 5, "#fff", op(.9)) for x, y in ((250, 200), (700, 180)))
    return b


def pilgrims_road():
    b = vgrad(0, 0, W, 560, "#8a98c8", "#f0c890", "#f8e4b0") + glow(1100, 540, 520, "#ffd890", .6) + hill(540, "#7a8a58", 71, 14) + ground(560, "#8a9a50", "#5a6a30")
    b += path("M-100 880 C300 780 800 700 1300 660 L1650 650 L1650 700 C1100 740 700 800 500 900 Z", "#c8b48a") + tufts(14, 620, 880, 70, "#d8c070")
    b += "".join(g(path("M0 0 L0 -70", "none", "#c8a850", 4) + ell(0, -78, 8, 20, "#d8b850"), x, y, 1) for x, y in ((200, 700), (260, 720), (1300, 600), (1350, 610), (1420, 600)))
    b += crutch(1020, 820, 1.35, -1, arm=[(-30, 60), (-50, 90)], arm2=[(30, 50), (60, 40)]) + g(rect(0, 0, 26, 30, "#b8a070", 4) + line(0, 0, -10, -60, "#3a2a1c", 3), 1060, 560, 1)
    b += lipa(780, 850, 1.45, -1, dress="#e098ae", arm=[(-20, 70), (-24, 100)]) + g(ell(0, 0, 14, 8, "#2a2018"), 760, 780, 1)
    b += praskovya(300, 740, .8, -1) + "".join(path(f"M{x} {y} q8 -8 16 0 q-8 10 -16 0 Z", "#2a2420") for x, y in ((600, 160), (680, 220), (480, 190)))
    return b


def grove_rest():
    b = vgrad(0, 0, W, 900, "#f0c890", "#cfe0b0", "#6a8a48") + glow(1300, 280, 700, "#ffd890", .5)
    b += "".join(path(f"M{x} 0 L{x+120} 900 L{x+200} 900 L{x+60} 0 Z", "#ffe6a8", e=op(.16)) for x in (200, 560, 940, 1200))
    r = R(8)
    for i in range(10):
        x = 60 + i * 160 + r.uniform(-20, 20)
        b += rect(x, 120, 26, 800, "#e8e4d8") + "".join(rect(x, 200 + k * 90 + r.uniform(0, 30), 26, 8, "#2a2420") for k in range(7)) + "".join(ell(x + r.uniform(-60, 90), r.uniform(0, 260), r.uniform(50, 90), r.uniform(30, 50), r.choice(["#7aa850", "#8ab858", "#6a9a48", "#d8c050"])) for _ in range(5))
    b += ground(760, "#7a9a48", "#4a6a30") + tufts(16, 780, 880, 60, "#d8c870")
    b += g(rect(-18, -150, 36, 150, "#b8a888") + path("M-18 -150 L18 -150 L0 -170 Z", "#c8b898") + rect(-10, -120, 20, 8, "#2a2420"), 880, 820, 1.2)
    b += crutch(640, 860, 1.5, 1, arm=[(30, 60), (60, 20)]) + g(rect(0, 0, 26, 30, "#b8a070", 4), 560, 560, 1) + lipa(520, 880, 1.45, 1, dress="#e098ae", arm=[(8, 60), (14, 100)])
    b += praskovya(1180, 880, 1.4, -1, arm=[(-10, 60), (-20, 20)]) + "".join(woman(x, 700, .7, -1, dress=c, hair="#6a4a2a", style="scarf") + rect(x - 40, 640, 80, 90, c, 0, op(.0)) for x, c in ((1360, "#c8604a"), (1460, "#5a7ac8")))
    return b


def ravine_view():
    b = vgrad(0, 0, W, 560, "#5a6a8a", "#c8a8a0", "#f0d8b0") + "".join(ell(1300 + i * 70, 120 + (i % 2) * 40, 190, 60, c, op(.8)) for i, c in enumerate(("#3a3a50", "#4a4a60", "#5a5a70"))) + g(path("M0 0 L-40 60 L-8 60 L-50 140", "none", "#ffe890", 5), 1440, 220, 1)
    b += ground(500, "#8a9a50", "#5a6a30") + path("M0 520 C400 560 800 640 1100 660 C1300 670 1500 640 1600 600 L1600 900 L0 900 Z", "#6a8a40")
    b += "".join(rect(x, 560 + (x % 40), 8, 40, "#d8c070") for x in range(40, 1500, 36)) + "".join(g(path("M0 0 L-12 -34 M0 0 L12 -34 M0 0 L0 -38", "none", "#c8a850", 4), x, y, 1) for x, y in ((300, 680), (420, 700), (540, 690), (700, 720), (900, 730)))
    b += vgrad(300, 600, 800, 140, "#7a8a58", "#4a6a38") + church(620, 700, .6) + willow(480, 720, 150, 12) + willow(760, 726, 140, 13) + mill(960, 720, .55, chim=3) + path("M300 700 C500 740 700 750 900 730", "none", "#8ab8d8", 14, op(.7))
    b += path("M1100 900 C1100 800 1220 760 1400 740 L1650 740 L1650 790 C1450 790 1320 830 1300 900 Z", "#c8b48a")
    b += cart(1250, 800, .75, 1) + moujik(1180, 780, .8, 1, sit=True) + moujik(1260, 780, .8, 1, sit=True, coat="#8a4a4a") + horse(1480, 830, .6, 1, col="#6a4a2a")
    b += "".join(woman(x, y, .85, -1, dress=c, hair="#6a4a2a", style="scarf") for x, y, c in ((1480, 880, "#c8604a"), (1560, 886, "#6a8ac8"))) + man(1200, 900, .95, 1, coat="#5a5a6a", hair="#3a2a1a", style="short")
    b += g(rect(-12, -44, 24, 44, "#d8d0b0") + circ(0, -56, 12, "#e4b89a") + circ(0, -56, 16, "none", 'stroke="#3a2a1c" stroke-width="2"') + rect(-14, -90, 28, 30, "#3a3a50") + path("M12 -52 L44 -62 L46 -42 Z", "#c89a46"), 1000, 880, 1.25)
    return b


def crutch_tells():
    b = vgrad(0, 0, W, 560, "#7a88b8", "#f0c890", "#f8e4b0") + hill(540, "#7a8a58", 81, 14) + ground(560, "#8a9a50", "#5a6a30") + tufts(17, 600, 880, 80, "#d8c070")
    b += church(1200, 600, .7) + willow(1000, 610, 200, 14) + mill(1400, 610, .5, chim=2) + path("M900 640 C1100 660 1300 660 1500 640", "none", "#8ab8d8", 14, op(.6))
    b += crutch(620, 840, 1.55, 1, sit=True, arm=[(40, 30), (90, -20)], arm2=[(30, 40), (70, 10)]) + g(path("M0 0 l-6 -30 l12 0 z", "#e8d8a0"), 700, 640, 1)
    b += lipa(300, 880, 1.2, 1, dress="#e098ae", sit=True, arm=[(30, 50), (50, 90)]) + praskovya(1000, 880, 1.2, -1, sit=True, arm=[(-30, 50), (-40, 90)])
    b += g(ell(0, 0, 12, 7, "#2a2018") + ell(24, 4, 12, 7, "#2a2018"), 360, 876, 1) + g(rect(0, 0, 26, 30, "#b8a070", 4), 780, 842, 1)
    return b


def fog_hill():
    b = vgrad(0, 0, W, 600, "#1a2048", "#4a4a78", "#c89898") + "".join(circ((i * 211) % 1600, (i * 97) % 330, 2.2, "#f4efe0", op(.8)) for i in range(40))
    b += hill(500, "#2a3a3a", 91, 18) + vgrad(0, 560, W, 340, "#e8ecf0", "#b8c0d0") + "".join(ell(200 + i * 150, 600 + (i % 3) * 36, 220, 60, "#f4f6f8", op(.7)) for i in range(10))
    b += g(path("M0 0 L0 -60 M-14 -40 L14 -40", "none", GOLD, 5), 780, 560, 1.4) + "".join(glow(x, y, 50, "#ffc873", .7) + circ(x, y, 4, "#ffe0a0") for x, y in ((420, 620), (560, 640), (980, 630), (1120, 650), (1300, 640)))
    b += hill(760, "#2a3a2a", 92, 12) + path("M0 900 L0 780 C300 740 700 760 1000 740 C1300 720 1500 760 1600 740 L1600 900 Z", "#2a3a2a") + tufts(19, 780, 880, 50, "#4a6a3a")
    b += woman(560, 880, 1.55, 1, dress="#3a2a3a", hair="#3a2a1a", style="scarf", sit=True) + praskovya(380, 880, 1.45, 1, dress="#2a2a34", sit=True)
    b += circ(1200, 250, 3, "#fff")
    return b


def tea_at_the_gate():
    b = starsky(95, 80, 600, "#0a0e28", "#2a3058") + moon(1380, 130, 40, False) + ground(600, "#3a4a2a", "#1a2418") + house(1080, 640, 1.5, wall_="#9a9488", roof="#3a4a58", lit=True) + rect(440, 200, 20, 600, "#1a1410", 0, op(.0))
    b += birch(360, 740, 440, leaf=("#3a5a38", "#4a6a40", "#2a4a30")) + glow(560, 640, 520, "#ffc873", .55) + table(560, 700, 360, 150, "#e4dcc4") + lamp(560, 690, .95) + samovar(430, 700, .6) + cup(670, 696, .9)
    b += tsy(380, 880, 1.45, 1, sit=True, coat="#e8e0d0", arm=[(40, 40), (74, 20)]) + aksinya(740, 880, 1.4, -1, sit=True, arm=[(-30, 40), (-50, 30)])
    b += "".join(man(x, 870 + (i % 2) * 14, 1.1, 1 if i < 2 else -1, coat="#2a2a2a", hair="#17121a", style="short", beard=("#17121a", 70), sit=True) + cap(x, 870 + (i % 2) * 14, 1.1, 1 if i < 2 else -1, 1, "#2a2a2a") for i, x in enumerate((1180, 1280, 1380, 1480)))
    b += rect(930, 560, 24, 280, "#3a2a1c") + g(rect(0, 0, 110, 150, "#2a1c14") + rect(10, 10, 90, 130, "#ffc873") + stepan(55, 140, .35, 1, arm=[(10, 20), (14, 30)]), 960, 580, 1)
    return b


def false_roubles():
    return tea_at_the_gate()


def shed_moon():
    b = rect(0, 0, W, H, "#1a1618") + rect(0, 560, W, 340, "#3a2c20") + "".join(rect(x, 0, 6, 560, "#2a2018", 0, op(.7)) for x in range(0, W, 90))
    b += path("M1000 0 L1600 0 L1600 900 L1000 900 Z", "#9ab0d8", e=op(.0)) + path("M1100 0 L1600 0 L1600 900 L900 900 L1000 560 Z", "#d8e4f4", e=op(.16)) + glow(1500, 120, 700, "#cfdcf4", .45)
    b += g(path("M0 0 L260 -10 Q330 -40 340 -90 L-10 -100 Z", "#4a3826") + rect(20, -100, 12, 100, "#4a3826") + rect(250, -90, 12, 90, "#4a3826") + path("M-20 10 L300 10", "none", "#c8c8d0", 8), 180, 640, 1.4)
    b += g(ell(0, 0, 64, 12, "#8a6a4a") + rect(-60, -40, 120, 36, "#d8d0c0", 12) + circ(-48, -50, 24, "#e4b89a") + path("M-66 -56 C-74 -30 -44 -26 -26 -40 Z", "#6a4a2a") + path("M-20 -40 L70 -30 L70 -6 L-20 -6 Z", "#6a4a54"), 640, 840, 1.6)
    b += g(ell(0, 0, 64, 12, "#8a6a4a") + rect(-60, -40, 120, 36, "#cfc8b8", 12) + circ(-48, -50, 22, "#e4b89a") + path("M-66 -52 C-72 -26 -44 -22 -26 -36 Z", "#a8a8a4") + path("M-20 -40 L70 -30 L70 -6 L-20 -6 Z", "#5a4a54"), 380, 850, 1.6)
    b += g(rect(-100, -44, 200, 42, "#f2f0ea", 20) + circ(-90, -50, 26, "#e4b89a") + path("M-114 -56 C-122 -26 -86 -22 -64 -40 Z", "#d8b070") + path("M-50 -20 L110 -14 L110 -2 L-50 4 Z", "#cfd8e8"), 1200, 700, 1.4) + ell(1200, 710, 200, 18, "#8a6a4a", op(.5))
    b += tsy(1030, 600, 1.6, -1, coat="#f0eee6", arm=[(-10, 60), (-30, 90)]) + glow(1030, 400, 220, "#cfdcf4", .25)
    b += g(ell(0, 0, 10, 8, "#000", op(.0)), 0, 0, 1)
    return b


def prison_shadow():
    b = vgrad(0, 0, W, 560, "#3a3a46", "#7a7078", "#b0a49c") + ground(560, "#5a6048", "#2e3424") + path("M0 740 C500 720 1100 730 1600 750 L1600 900 L0 900 Z", "#5a4e40")
    b += house(560, 740, 1.8, wall_="#a8a094", roof="#7a4a3a", lit=False) + rect(940, 600, 200, 150, "#8a8678") + rect(960, 616, 150, 134, "#4a6a48") + rect(960, 616, 150, 18, "#3a5438")
    b += path("M0 0 L1600 0 L1600 900 L0 900 Z", "#0c0a10", e=op(.22)) + path("M1400 0 L1600 0 L1600 380 C1500 300 1420 200 1400 0 Z", "#0c0a10", e=op(.0))
    # the prison seen far off, in a roundel
    b += circ(1380, 230, 150, "#8a8a98", 'stroke="#c79a4a" stroke-width="6"') + rect(1290, 170, 180, 130, "#4a4a56") + "".join(rect(1306 + i * 46, 190, 28, 40, "#17151c") + line(1320 + i * 46, 190, 1320 + i * 46, 230, "#8a8a98", 3) for i in range(3)) + rect(1290, 270, 180, 30, "#5a5a68")
    b += tsy(1000, 880, 1.5, -1, coat="#2a2a30", hair="#a8a8a0", arm=[(-20, 60), (-30, 90)]) + cap(1000, 880, 1.5, -1, .88, "#2a2630")
    b += path("M1100 860 C1300 800 1400 900 1600 860 L1600 900 L1100 900 Z", "#000", e=op(.25))
    return b


def baby_nikifor():
    b = interior("#a8845a", "#98744c") + hut_window(1180, 130, 240, 280) + icons(260, 480, 1.5) + rug(800, 840, 640, "#7a3a2c")
    b += g(line(0, -300, 0, -150, "#3a2418", 5) + path("M-120 -150 C-120 -100 -60 -60 0 -60 C60 -60 120 -100 120 -150 Z", "#8a5a34") + path("M-96 -140 C-80 -108 -40 -88 0 -88 C40 -88 80 -108 96 -140 Z", "#e8e0d0") + circ(-50, -150, 24, "#e4b89a") + circ(-50, -130, 6, "#c86a6a") + path("M-20 -120 C20 -130 70 -130 90 -134 L84 -104 C40 -98 0 -92 -20 -100 Z", "#d8c8b0") + ell(-72, -168, 12, 6, "#b8884a"), 760, 780, 1.6)
    b += lipa(1050, 900, 1.65, -1, dress="#9a8a78", arm=[(-30, 60), (-60, 70)], arm2=[(-10, 40), (-30, 60)], tilt=-6) + g(path("M0 0 l16 -10 l-4 30 z", "#d8c8b0"), 950, 640, 0)
    b += varvara(420, 880, 1.5, 1, sit=True, seat="#5a3a28", arm=[(30, 50), (50, 80)])
    return b


def cart_with_news():
    b = vgrad(0, 0, W, 560, "#6a78b0", "#e0a880", "#f0d0a0") + ground(560, "#6a7a48", "#3e4a2a") + path("M0 700 C500 680 1100 690 1600 710 L1600 900 L0 900 Z", "#a89472") + rect(0, 840, W, 60, "#b8a47a")
    b += house(1160, 740, 1.5, wall_="#cfc8b8", roof="#6a7a8a", lit=True) + g(rect(-60, -140, 120, 140, "#7a5a38") + rect(-50, -130, 100, 120, "#9a7a48") + rect(-48, -70, 40, 70, "#3a2a1c") + "".join(circ(30, -90 + i * 10, 3, "#e8e0d0") for i in range(3)), 760, 740, 1.2)
    b += "".join(ell(200 + i * 130, 830, 100, 14, "#d8c8a0", op(.5)) for i in range(4)) + cart(200, 840, 1.15, 1) + "".join(moujik(120 + i * 70, 790, 1.0, 1, coat=["#6a5a4a", "#5a6a5a", "#7a5a4a"][i], sit=True) for i in range(3))
    b += horse(520, 820, .9, 1, col="#4a3a2c")
    b += moujik(740, 880, 1.45, 1, coat="#6a5a4a", hair="#9a9a92", arm=[(30, 50), (60, 20)]) + aksinya(900, 890, 1.45, -1, arm=[(-20, 60), (-30, 40)], arm2=[(-10, 60), (-14, 80)]) + g(rect(-6, -30, 12, 30, "#4a8a5a") + rect(-8, -38, 16, 10, "#4a8a5a"), 872, 640, 1) + g(path("M0 0 l22 -16 l-4 30 z", "#cfc8b8"), 860, 650, 0)
    b += varvara(1010, 640, 0.0001, 1)
    return b


def old_man_fears():
    b = interior("#6a5440", "#5a4630", night=True) + hut_window(1180, 130, 240, 280, night=True) + icons(250, 470, 1.5) + glow(250, 400, 360, "#ff5a3a", .3) + rug(800, 840, 640, "#4a2a2c")
    b += table(800, 650, 560, 190, "#d8d0b8") + lamp(800, 640, 1.0) + "".join(circ(640 + i * 26, 636 - (i % 2) * 6, 11, "#e8ecf0", e='stroke="#9aa0a8" stroke-width="2"') for i in range(4))
    b += tsy(520, 870, 1.55, 1, sit=True, seat="#5a3a28", arm=[(40, 40), (80, 50)], arm2=[(30, 50), (60, 60)], tilt=6) + varvara(1060, 880, 1.5, -1, sit=True, seat="#5a3a28", arm=[(-30, 50), (-60, 50)])
    return b


def keys_thrown():
    b = sky_day(420, "#90c4e4", "#f0eedc") + ground(400, "#8a9a58", "#5a6a38") + rect(0, 120, 760, 560, "#d6cdb4") + path("M-30 130 L380 20 L790 130 Z", "#6a7a8a") + hut_window(80, 220, 200, 240) + hut_window(480, 220, 200, 240)
    b += rect(0, 700, W, 200, "#b8a47a") + birch(980, 760, 560) + fence(1160, 1600, 700) + g(rect(-6, -30, 12, 30, "#3a2418"), 0, 0, 0)
    b += table(1100, 790, 300, 130, "#e4dcc4") + samovar(1030, 790, .75) + cup(1170, 790, .9)
    b += tsy(1230, 860, 1.4, -1, sit=True, coat="#e8e0d0", arm=[(-20, 60), (-40, 90)]) + varvara(1380, 880, 1.4, -1, sit=True, arm=[(-30, 70), (-30, 20)], arm2=[(-10, 50), (-20, 80)])
    b += aksinya(520, 880, 1.6, 1, dress="#6e9a58", arm=[(40, 20), (90, -30)], arm2=[(-30, 50), (-50, 20)], tilt=-5)
    b += g("".join(circ(40 * i, -6 * i, 9, "none", f'stroke="{GOLD}" stroke-width="4"') + line(40 * i, -6 * i, 40 * i - 14, 14 - 6 * i, "#8a8a92", 4) for i in range(5)) + rect(-24, -14, 28, 28, "#8a8a92", 4), 720, 520, 1) + "".join(line(700 + i * 40, 560 - i * 6, 640 + i * 40, 560 - i * 6, "#fff", 3, op(.5)) for i in range(2))
    b += g(rect(0, 0, 90, 8, "#c8c8d0", 3) + circ(100, 4, 10, "#c8c8d0"), 880, 700, 1) + "".join(moujik(x, 900, 1.0, -1, coat=c) for x, c in ((140, "#6a5a4a"), (260, "#5a5a6a"))) + "".join(woman(x, 910, 1.0, -1, dress="#8a5a4a", hair="#6a4a2a", style="scarf") for x in (80,))
    return b


def steam_and_shadow():
    """The kitchen seen from the yard: steam in the window and the door, two standing shadows on the wall. The act is never shown."""
    b = sky_day(420, "#9ab8d4", "#e8ecea") + ground(400, "#8a9a58", "#5a6a38") + rect(0, 200, W, 500, "#c6bda4") + path("M-30 210 L800 60 L1630 210 Z", "#6a7a8a") + rect(0, 700, W, 200, "#b8a47a")
    # kitchen window, white with steam, and the door
    b += rect(520, 300, 380, 300, "#3a2418", 6) + rect(540, 320, 340, 260, "#e8ecee") + glow(710, 450, 260, "#ffffff", .8) + "".join(ell(560 + (i * 53) % 300, 350 + (i * 37) % 200, 90, 46, "#ffffff", op(.55)) for i in range(7))
    b += "".join(path(f"M{x} 300 C{x-40} 220 {x+40} 160 {x} 80", "none", "#f4f6f8", 40, op(.55)) for x in (600, 720, 820))
    b += rect(1000, 330, 240, 370, "#5a3a28") + rect(1012, 342, 216, 358, "#e8ecee", 0, op(.0))
    b += path("M1000 330 L1240 330 L1240 700 L1000 700 Z", "#3a2418") + path("M1030 360 L1210 360 L1210 700 L1030 700 Z", "#d8dce0") + glow(1120, 520, 300, "#ffffff", .75) + "".join(ell(1070 + (i * 41) % 120, 400 + (i * 61) % 240, 80, 50, "#ffffff", op(.6)) for i in range(6))
    # the two shadows on the lit steam inside the door: standing, facing each other
    b += g(ell(0, -170, 26, 32, "#4a5058", op(.55)) + path("M-40 0 L-30 -140 Q0 -150 30 -140 L40 0 Z", "#4a5058", e=op(.55)) + path("M30 -130 l40 -22", "none", "#4a5058", 14, op(.55)), 1090, 700, 1.0) + g(ell(0, -170, 26, 32, "#4a5058", op(.55)) + path("M-44 0 L-30 -140 Q0 -150 30 -140 L44 0 Z", "#4a5058", e=op(.55)), 1180, 700, 1.0)
    b += "".join(path(f"M{x} {y} C{x-14} {y-30} {x+14} {y-50} {x} {y-80}", "none", "#f4f6f8", 14, op(.6)) for x, y in ((1050, 340), (1150, 330), (1210, 350)))
    # the yard: ropes with washing, the deaf man with linen in his arms
    b += line(60, 220, 480, 260, "#6a5a4a", 4) + line(1280, 260, 1600, 210, "#6a5a4a", 4)
    b += "".join(path(f"M{x} {y} l60 0 l8 120 l-76 0 Z", c) for x, y, c in ((100, 230, "#f4f0e8"), (190, 236, "#c8d8e8"), (290, 242, "#f4f0e8"), (1330, 256, "#e8d0d0"), (1430, 246, "#f4f0e8"), (1520, 232, "#c8d8e8")))
    b += stepan(1400, 890, 1.55, -1, arm=[(-20, 70), (-60, 60)], arm2=[(10, 70), (-40, 60)]) + g(ell(0, 0, 70, 34, "#f4f0e8") + ell(24, -18, 50, 26, "#e8e0d0"), 1330, 690, 1.0)
    b += "".join(path(f"M{x} 620 C{x-20} 560 {x+20} 520 {x} 460", "none", "#f4f6f8", 22, op(.5)) for x in (560, 880))
    return b


def hospital_pond():
    b = vgrad(0, 0, W, 560, "#7a5a8a", "#e8884a", "#f8d890") + glow(1200, 520, 700, "#ffb050", .55) + path("M0 420 L0 900 L1600 900 L1600 300 C1200 330 800 410 0 420 Z", "#4a5a3a")
    b += hill(480, "#6a6a48", 55, 20) + vgrad(0, 540, W, 360, "#6a7a44", "#3a4a28")
    b += g(rect(-220, -150, 440, 150, "#eee6d4") + path("M-240 -148 L-150 -210 L150 -210 L240 -148 Z", "#7a4a3a") + "".join(rect(-190 + i * 76, -120, 50, 80, "#ffb050") + glow(-165 + i * 76, -80, 70, "#ffb050", .5) for i in range(5)), 560, 520, 1.6)
    b += path("M400 640 C700 600 1100 600 1500 650 L1500 800 C1100 840 700 830 400 790 Z", "#7aa8c0") + path("M460 680 C700 650 1100 650 1440 690", "none", "#f0e4c8", 6, op(.5)) + ell(960, 700, 400, 40, "#e8a860", op(.4))
    b += horse(1150, 690, .75, -1, col="#6a4a2a") + woman(1300, 700, .95, -1, dress="#8a5a4a", hair="#6a4a2a", style="scarf", arm=[(-20, 60), (-50, 50)])
    b += g(rect(-14, -44, 28, 44, "#c8303a") + circ(0, -56, 14, "#e4b89a") + rect(-24, 0, 44, 20, "#2a2018"), 640, 830, 1.0)
    b += lipa(1000, 880, 1.5, -1, dress="#8c7a6a", sit=False, arm=[(20, 60), (10, 80)], arm2=[(0, 50), (4, 80)]) + g(ell(0, 0, 40, 14, "#e8e0d0") + ell(-4, -6, 30, 12, "#f4efe2"), 1030, 700, 1.0)
    b += "".join(path(f"M{x} {y} q8 -8 16 0 q-8 10 -16 0 Z", "#2a2420") for x, y in ((300, 160), (360, 200), (500, 140)))
    return b


def night_field():
    b = starsky(111, 120, 600, "#0a0e30", "#2a3466") + moon(1250, 150, 70, False) + ground(560, "#2a3a2a", "#101a14") + hill(520, "#1a2a24", 112, 14)
    b += path("M-100 900 C300 800 700 740 1100 700 L1650 680 L1650 730 C1100 770 700 830 500 900 Z", "#6a7088", e=op(.7)) + tufts(20, 640, 880, 70, "#4a6a4a")
    b += g(rect(-120, -90, 240, 90, "#d8d0b8") + path("M-130 -88 L-80 -130 L80 -130 L130 -88 Z", "#5a4a4a") + "".join(rect(-100 + i * 52, -70, 30, 30, "#ffc873") for i in range(4)) + glow(0, -60, 160, "#ffc873", .5), 250, 590, .7)
    b += lipa(780, 850, 1.65, 1, dress="#8c7a6a", arm=[(10, 60), (30, 70)], arm2=[(0, 60), (24, 78)], tilt=-4) + g(path("M-18 -12 L24 -10 L28 24 L-12 28 Z", "#e8e0d0") + ell(6, -16, 12, 8, "#d8c8b0"), 800, 640, 1.2)
    b += g(path("M0 0 C14 -10 30 -4 34 6 C22 4 12 6 0 0 Z", "#a8505a"), 470, 700, 1.6) + g(path("M0 0 q8 -10 18 0 q-8 12 -18 0 Z", "#2a2420"), 1000, 200, 1)
    b += "".join(circ(x, y, 3, "#fff", op(.9)) for x, y in ((90, 80), (320, 150), (640, 60), (900, 140)))
    return b


def carters_fire():
    b = rect(0, 0, W, H, "#0a0c1c") + starsky(121, 90, 520, "#05071a", "#1a2250") + ground(520, "#1a2418", "#0a100c") + path("M-100 900 C300 800 700 740 1100 720 L1650 710 L1650 760 C1100 790 700 840 500 900 Z", "#2a3048", e=op(.7))
    b += glow(900, 760, 520, "#ff8a3a", .55) + g(ell(0, 0, 70, 16, "#2a1c14") + "".join(path(f"M{dx} 0 q6 -20 12 0 z", c) for dx, c in ((-40, "#ff5a2a"), (-16, "#ff8a3a"), (10, "#ffb050"), (32, "#ff6a2a"))), 900, 800, 1.3)
    b += cart(260, 800, 1.5, 1, load=rect(-60, -180, 120, 90, "#6a4a2a", 20) + ell(0, -186, 60, 16, "#8a6a40")) + cart(1340, 810, 1.3, -1, load="".join(ell(-70 + i * 50, -122, 34, 28, "#cfc09a") for i in range(4)))
    b += horse(580, 800, .95, 1, col="#3a2a20") + horse(1100, 820, .85, -1, col="#4a3a2c")
    b += glow(960, 600, 300, "#ff9a4a", .35) + tsy(880, 880, 1.45, 1, coat="#5a5a52", arm=[(20, 70), (90, 40)], arm2=[(-4, 60), (-30, 100)]) + glow(980, 640, 70, "#ffb060", .8)
    b += man(640, 870, 1.45, 1, coat="#6a5a4a", hair="#7a5a3a", style="short", tall=1.12, wide=.7, arm=[(10, 70), (20, 110)])
    b += g(ell(0, -20, 30, 18, "#7a6a50") + circ(26, -34, 14, "#5a4a38") + "".join(rect(a, -10, 6, 20, "#7a6a50") for a in (-20, -8, 8, 18)), 1060, 880, 1.2)
    b += lipa(1330, 880, 1.45, -1, dress="#6a5a54", arm=[(-10, 60), (4, 76)], arm2=[(0, 60), (10, 76)]) + g(path("M-18 -12 L24 -10 L28 24 L-12 28 Z", "#d8d0c0"), 1316, 640, 1.1)
    return b


def cart_under_stars():
    b = starsky(131, 130, 600, "#0a0e30", "#3a3a6a") + moon(1300, 140, 60, False) + ground(560, "#2a3a2a", "#101a14") + hill(520, "#1a2a24", 132, 14)
    b += path("M-100 760 C400 740 1000 740 1700 760 L1700 840 C1000 820 400 820 -100 840 Z", "#5a5a72") + tufts(21, 640, 740, 40, "#3a5a3a") + tufts(22, 850, 900, 20, "#3a5a3a")
    b += horse(500, 770, 1.0, 1, col="#3a2a20") + cart(240, 790, 1.2, 1, load=g(ell(0, 0, 52, 70, "#6a5a3a") + rect(-52, -70, 104, 12, "#3a2a1c"), 0, -140, 1.0)) + horse(1060, 780, 1.0, 1, col="#4a3a2c") + cart(800, 800, 1.2, 1, load=rect(-70, -170, 140, 80, "#c8bc98", 30))
    b += tsy(870, 740, 1.2, 1, coat="#5a5a52", sit=True, arm=[(20, 50), (40, 70)]) + lipa(720, 750, 1.25, 1, dress="#6a5a54", sit=True, arm=[(10, 40), (20, 60)]) + g(path("M-18 -12 L24 -10 L28 24 L-12 28 Z", "#d8d0c0"), 740, 600, 1.1)
    b += man(260, 700, 1.2, 1, coat="#6a5a4a", hair="#7a5a3a", style="short", sit=True, tall=1.12, wide=.7)
    b += "".join(circ(x, y, 3, "#fff", op(.9)) for x, y in ((90, 80), (320, 150), (640, 60), (900, 140)))
    return b


def funeral_table():
    b = rect(0, 0, W, H, "#4a3626") + wall("#9a7a56", "#8a6a48", "#4a3020", 640) + glow(800, 420, 900, "#ffc873", .3) + icons(1450, 470, 1.2) + hut_window(120, 130, 220, 270, night=False, geranium=False)
    cols = ["#2a2a34", "#3a3a4a", "#4a3a3a", "#2a3a3a", "#3a2a3a", "#4a4a3a"]
    for i, x in enumerate((220, 400, 580, 1010, 1190, 1370)):
        b += (woman(x, 790, 1.2, 1 if x < 800 else -1, dress=cols[i], hair="#6a5a4a", style="scarf", sit=True) if i % 2 else man(x, 790, 1.2, 1 if x < 800 else -1, coat=cols[i], hair="#5a4a3a", style="short", sit=True, beard=("#5a4a3a", 50)))
    b += table(800, 650, 1400, 210, "#ece6d4") + "".join(plate(150 + i * 140, 660, c, .65) for i, c in zip(range(10), ["#c8a060", "#b8602c", "#e8d8a0"] * 4)) + "".join(candle(x, 640, .9) for x in (520, 800, 1080))
    b += priest(800, 880, 1.45, 1, coat="#2a2a34", arm=[(50, 40), (100, 10)]) + g(line(0, 0, 40, -20, "#c8c8d0", 4) + ell(52, -24, 14, 9, "#d8a060"), 900, 520, 1)
    b += lipa(1100, 900, 1.5, -1, dress="#2a2a34", arm=[(-30, 60), (-60, 70)], arm2=[(-10, 60), (-24, 60)]) + g(ell(0, 0, 50, 12, "#c8c8d0") + rect(-30, -26, 60, 24, "#e8e0d0", 8), 1040, 690, 1.0)
    return b


def aksinya_works():
    b = sky_day(520, "#8cc4ea", "#f0ecd6") + hill(500, "#9ab070", 141, 14) + ground(520, "#8aa254", "#4a6a30") + path("M0 720 C500 700 1100 710 1600 730 L1600 900 L0 900 Z", "#b8a47a")
    b += mill(300, 600, 1.1, chim=3) + g(path("M-90 0 L-70 -110 L70 -110 L90 0 Z", "#b84a2a") + rect(-40, -60, 80, 60, "#2a1c14", 20) + glow(0, -30, 70, "#ff7a3a", .6), 760, 620, 1.2) + brickpile(980, 700, 1.3) + brickpile(1180, 690, 1.1) + brickpile(1400, 640, .9)
    b += "".join(woman(x, 740 + (i % 2) * 20, .95, -1, dress=["#c8604a", "#6a8ac8", "#8a5a4a"][i % 3], hair="#6a4a2a", style="scarf", arm=[(-20, 50), (-30, 40)]) + rect(x - 40, 650, 36, 14, "#b84a2a", 2) for i, x in enumerate((1100, 1200, 1300, 1380)))
    b += g(path("M0 0 L180 0 Q230 -20 240 -60 L-10 -70 Z", "#3a2a1c") + rect(10, -70, 12, 70, "#3a2a1c") + rect(220, -64, 12, 64, "#3a2a1c") + "".join(circ(cx, 6, 40, "#17121a") + circ(cx, 6, 30, "#c8a050") for cx in (40, 190)), 430, 850, 1.05) + horse(250, 850, 1.05, 1, col="#6a4a2a")
    b += aksinya(560, 790, 1.5, 1, dress="#4e9a58", sit=True, arm=[(30, 40), (60, 30)]) + g(path("M-70 -10 Q0 -90 70 -10 Z", "#e8e0d0") + line(0, -50, 0, 90, "#3a2a1c", 4), 560, 440, 1.2)
    return b


def old_man_fur_coat():
    b = vgrad(0, 0, W, 560, "#d8a860", "#f0d8a0", "#e8e4cc") + hill(520, "#b89a4a", 151, 16) + ground(540, "#a8943e", "#6a5a28") + path("M0 700 C500 680 1100 690 1600 710 L1600 900 L0 900 Z", "#a89472")
    b += church(260, 640, .95) + hut(1100, 650, 1.0, wall_="#c9b48a") + hut(1420, 660, .9) + "".join(birch(x, 720, h, leaf=("#d8a830", "#c88a28", "#e8c040")) for x, h in ((640, 340), (860, 300), (1250, 260)))
    b += "".join(path(f"M{x} {y} q8 -10 18 0 q-8 12 -18 0 Z", "#d8a02c", e=op(.9)) for x, y in ((300, 780), (700, 830), (1000, 860), (400, 880), (1300, 800), (600, 760)))
    b += tsy(800, 880, 1.8, 1, coat="#7a5a3a", wide=1.25, arm=[(10, 70), (20, 110)], arm2=[(-8, 70), (0, 110)]) + cap(800, 880, 1.8, 1, .88, "#3a2e28")
    b += g(ell(0, -20, 30, 18, "#7a6a50") + circ(26, -34, 14, "#5a4a38"), 1100, 890, 1.0)
    return b


def church_gate_bench():
    b = vgrad(0, 0, W, 560, "#f0c870", "#f6e4b0", "#e8e4cc") + hill(520, "#b89a4a", 161, 16) + ground(540, "#a8943e", "#6a5a28")
    b += church(1180, 640, 1.5) + g(rect(-70, -170, 20, 170, "#d8d0b8") + rect(50, -170, 20, 170, "#d8d0b8") + rect(-80, -186, 160, 20, "#8a6a3a") + path("M-90 -186 L0 -230 L90 -186 Z", "#6a7a8a"), 700, 700, 1.4)
    b += path("M0 700 C500 680 1100 690 1600 710 L1600 900 L0 900 Z", "#a89472") + rect(200, 760, 640, 22, "#6a4a30") + rect(230, 780, 16, 80, "#6a4a30") + rect(780, 780, 16, 80, "#6a4a30") + rect(200, 700, 640, 14, "#6a4a30")
    b += tsy(300, 780, 1.45, 1, coat="#7a5a3a", wide=1.25, sit=True, arm=[(10, 50), (20, 70)]) + cap(300, 780, 1.45, 1, .88, "#3a2e28")
    b += crutch(560, 800, 1.5, 1, sit=True, arm=[(30, 40), (70, 20)]) + yakov(780, 790, 1.5, 1, sit=True, arm=[(30, 40), (70, 0)], arm2=[(10, 60), (20, 80)])
    b += "".join(path(f"M{x} {y} q8 -10 18 0 q-8 12 -18 0 Z", "#d8a02c", e=op(.9)) for x, y in ((120, 820), (500, 870), (900, 850), (1300, 880), (1450, 810)))
    return b


def brick_girls_road():
    b = vgrad(0, 0, W, 560, "#7a6a98", "#f0a870", "#f8d890") + glow(300, 560, 520, "#ffb860", .55) + hill(540, "#5a6a48", 171, 14) + ground(560, "#6a7a44", "#3a4a28")
    b += path("M-100 880 C300 800 800 740 1300 710 L1650 700 L1650 760 C1100 780 700 840 500 900 Z", "#b8a47a") + church(1380, 640, .8) + hut(1100, 650, .7, lit=True)
    cols = ["#c8604a", "#6a8ac8", "#8a6a4a", "#a8505a", "#5a8a6a"]
    for i, (x, y) in enumerate(((560, 780), (660, 800), (760, 800), (860, 820), (470, 810), (940, 830))):
        b += woman(x, y, 1.15, 1, dress=cols[i % 5], hair="#6a4a2a", style="scarf", arm=[(14, 60), (20, 90)])
    b += lipa(330, 880, 1.6, 1, dress="#d8704a", arm=[(20, 60), (30, 90)], tilt=-10) + praskovya(180, 900, 1.45, 1, arm=[(20, 70), (30, 100)]) + g(rect(0, 0, 30, 34, "#e8e0d0", 6), 250, 660, 1)
    b += tsy(1180, 880, 1.45, -1, coat="#7a5a3a", wide=1.2, arm=[(-30, 60), (-60, 40)]) + cap(1180, 880, 1.45, -1, .88, "#3a2e28") + g(path("M0 0 L30 0 L26 20 L2 20 Z", "#e8d8a0") + ell(15, -4, 16, 8, "#c89048"), 1100, 600, 1)
    b += g(ell(0, 0, 60, 12, "#d84a3a", op(.0)), 0, 0, 1) + "".join(path(f"M{x} {y} q8 -10 18 0 q-8 12 -18 0 Z", "#2a2420") for x, y in ((500, 150), (580, 210), (700, 160)))
    return b


# ---------------------------------------------------------------- covers (3000x3000)
def cover(lang="en"):
    S = 3000
    b = f'<rect width="{S}" height="{S}" fill="#0e1018"/>' + vgrad(0, 0, S, 2200, "#10142e", "#4a3a5a", "#d89a6a")
    r = R(301)
    b += "".join(circ(r.uniform(0, S), r.uniform(0, 1100), r.uniform(2, 5), "#f4e8d8", op(f"{r.uniform(.3, .9):.2f}")) for _ in range(80))
    b += circ(2560, 960, 150, "#f2e6cc") + circ(2630, 920, 134, "#4a3a5a") + glow(2560, 960, 700, "#f0d8b0", .22)
    # the ravine: dark slopes with the village below, fog in the bottom, the belfry
    b += path("M0 1500 C500 1450 900 1700 1500 1900 C2100 1700 2500 1450 3000 1500 L3000 3000 L0 3000 Z", "#17201c") + path("M0 1800 C500 1760 900 1960 1500 2100 C2100 1960 2500 1760 3000 1800 L3000 3000 L0 3000 Z", "#1c2a22")
    b += "".join(ell(200 + i * 300, 2420 + (i % 3) * 40, 340, 90, "#e8ecf0", op(.45)) for i in range(10))
    b += g(church(0, 0, 1), 1500, 2330, 1.9) + g(mill(0, 0, 1, 3), 2150, 2330, 1.5) + g(hut(0, 0, 1, lit=True), 980, 2380, 1.5) + g(hut(0, 0, 1, lit=True), 760, 2330, 1.2) + g(hut(0, 0, 1, lit=True), 1900, 2400, 1.3)
    b += glow(980, 2250, 200, "#ffc873", .45) + glow(760, 2220, 160, "#ffc873", .45) + glow(1900, 2290, 160, "#ffc873", .4)
    b += g(lipa(0, 0, 1, 1, dress="#8c7a6a", arm=[(10, 70), (30, 80)], arm2=[(0, 60), (24, 78)]) + g(path("M-18 -12 L24 -10 L28 24 L-12 28 Z", "#e8e0d0"), 40, -150, 1.0), 560, 3000, 3.6)
    b += g(tsy(0, 0, 1, -1, coat="#2a2028", arm=[(-10, 60), (-20, 90)]) + cap(0, 0, 1, -1, .88, "#2a2630"), 2440, 3000, 3.4)
    if lang == "ru":
        a, t, sub = "АНТОН ЧЕХОВ", [("В овраге", 400)], ["ПОВЕСТЬ · 1900"]
    else:
        a, t, sub = "ANTON CHEKHOV", [("In the", 330), ("Ravine", 330)], ["A STORY · 1900"]
    txt = f'<g font-family="Lora, Georgia, serif" text-anchor="middle"><text x="1500" y="250" font-size="100" letter-spacing="30" fill="{GOLD}">{a}</text>'
    y = 560
    for w, fs in t:
        txt += f'<text x="1500" y="{y}" font-size="{fs}" font-weight="700" fill="{CREAM}">{w}</text>'; y += fs + 10
    txt += f'<rect x="1270" y="{y}" width="460" height="6" fill="{GOLD}"/>'
    for k, w in enumerate(sub):
        txt += f'<text x="1500" y="{y + 130 + k * 120}" font-size="78" letter-spacing="14" fill="{CREAM}" opacity=".88">{w}</text>'
    return svg(b + txt + "</g>", S, S, False)


NAMES = {"01_ukleyevo_ravine": ukleyevo_ravine, "02_tsybukin_house": tsybukin_house, "03_varvara_alms": varvara_alms, "04_morning_droshky": morning_droshky, "05_khryminy_joyride": khryminy_joyride,
         "06_anisim_letters": anisim_letters, "07_anisim_sleigh": anisim_sleigh, "08_bride_viewing": bride_viewing, "09_dressmakers": dressmakers, "10_samorodov_talk": samorodov_talk,
         "11_wedding_morning": wedding_morning, "12_church_wedding": church_wedding, "13_wedding_feast": wedding_feast, "13b_samorodov_toast": samorodov_toast, "14_wedding_dance": wedding_dance,
         "15_varvara_unbelief": varvara_unbelief, "15b_anisim_bows": anisim_bows, "16_leaving_ukleyevo": leaving_ukleyevo, "17_lipa_stairs": lipa_stairs, "18_pilgrims_road": pilgrims_road,
         "19_grove_rest": grove_rest, "20_ravine_view": ravine_view, "20b_crutch_tells": crutch_tells, "21_fog_hill": fog_hill, "22_tea_at_the_gate": tea_at_the_gate, "24_shed_moon": shed_moon,
         "25_prison_shadow": prison_shadow, "26_baby_nikifor": baby_nikifor, "27_cart_with_news": cart_with_news, "28_old_man_fears": old_man_fears, "29_keys_thrown": keys_thrown,
         "30_steam_and_shadow": steam_and_shadow, "31_hospital_pond": hospital_pond, "32_night_field": night_field, "33_carters_fire": carters_fire, "34_cart_under_stars": cart_under_stars,
         "35_funeral_table": funeral_table, "36_aksinya_works": aksinya_works, "36b_old_man_fur_coat": old_man_fur_coat, "37_church_gate_bench": church_gate_bench, "38_brick_girls_road": brick_girls_road}
if __name__ == "__main__":
    import sys
    os.makedirs("art", exist_ok=True)
    for n, fn in NAMES.items():
        if len(sys.argv) > 1 and n not in sys.argv[1:]:
            continue
        artlib._ids[0] = 0
        open(f"art/{n}.svg", "w").write(svg(fn()))
    if len(sys.argv) == 1 or "covers" in sys.argv:
        artlib._ids[0] = 0
        open("art/cover.svg", "w").write(cover("en"))
        artlib._ids[0] = 0
        open("art/cover_ru.svg", "w").write(cover("ru"))
    print(len(NAMES), "pictures + covers")

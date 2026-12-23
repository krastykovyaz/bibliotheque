#!/usr/bin/env python3
"""Anna Karenina, Part 1: twelve pictures (1.I - 1.XXXI)."""
import os, json, sys, math
sys.dont_write_bytecode = True
import artlib
from artlib import *

# ---------------------------------------------------------------- the cast
def stiva(x, y, s=1.0, flip=1, **k):
    k.setdefault("coat", "#6a4a3a")
    return man(x, y, s, flip, hair="#4a2c1c", style="short", moust="#4a2c1c", wide=1.12, **k)

def levin(x, y, s=1.0, flip=1, **k):
    k.setdefault("coat", "#6a5a40")
    return man(x, y, s, flip, hair="#4a3020", style="short", beard=("#4a3020", 52), tall=1.03, wide=1.12, **k)

def karenin(x, y, s=1.0, flip=1, **k):
    k.setdefault("coat", "#1c1a22")
    return man(x, y, s, flip, hair="#7a7a82", style="short", beard=("#9a9aa0", 16), tall=1.1, wide=.82, tilt=6, **k)

def vronsky(x, y, s=1.0, flip=1, **k):
    k.setdefault("coat", "#3a4660")
    return man(x, y, s, flip, hair="#2a1c16", style="short", moust="#2a1c16", wide=1.16, **k)

def anna(x, y, s=1.0, flip=1, **k):
    k.setdefault("dress", "#1e1a24")
    return woman(x, y, s, flip, hair="#1a1218", style="bun", wide=1.12, **k)

def kitty(x, y, s=1.0, flip=1, **k):
    k.setdefault("dress", "#e4a0aa")
    return woman(x, y, s * .96, flip, hair="#a67c4c", style="bun", wide=.92, **k)

def dolly(x, y, s=1.0, flip=1, **k):
    k.setdefault("dress", "#7a6a5a")
    return woman(x, y, s, flip, hair="#5a3a24", style="bun", wide=1.0, **k)

def topper(x, y, s=1.0, flip=1, tall=1.0, col="#17141a"):
    hx = x + 6 * s * flip; hy = y - 302 * tall * s - 36 * s
    return g(ell(0, 0, 38, 8, col) + rect(-24, -54, 48, 56, col, 4) + rect(-24, -16, 48, 8, "#4a3a40"), hx, hy, s, 1)

def fur_cap(x, y, s=1.0, flip=1, col="#6a4a3a"):
    hx = x + 6 * s * flip; hy = y - 302 * s - 30 * s
    return g(ell(0, 0, 36, 18, col) + ell(0, -12, 28, 14, col), hx, hy, s, 1)

def officer_cap(x, y, s=1.0, flip=1, col="#2a3040"):
    hx = x + 6 * s * flip; hy = y - 302 * s - 34 * s
    return g(ell(0, 0, 34, 7, "#141418") + rect(-30, -26, 60, 24, col, 4) + rect(-32, -6, 64, 8, "#d9c58a"), hx, hy, s, 1)

def chair(x, y, s=1.0, col="#4a2e1c", flip=1):
    return g(rect(-40, -90, 80, 14, col, 5) + rect(-38, -76, 10, 76, col) + rect(28, -76, 10, 76, col) + rect(-42, -200, 12, 118, col, 5), x, y, s, flip)

def shadow(x, y, rx, o=.3): return ell(x, y, rx, rx * .1, "#000", op(o))

# ---------------------------------------------------------------- things
def sofa(x, y, w, col="#6a3a24", dark="#4a2616"):
    b = rect(x, y - 230, w, 150, col, 34)
    for i in range(6):
        for j in range(2):
            b += circ(x + 40 + i * (w - 80) / 5, y - 190 + j * 60, 5, dark)
    b += rect(x - 26, y - 150, 60, 120, col, 28) + rect(x + w - 34, y - 150, 60, 120, col, 28)
    b += rect(x + 10, y - 100, w - 20, 58, col, 14) + rect(x + 10, y - 66, w - 20, 24, dark, 6)
    b += rect(x + 20, y - 44, 18, 44, "#1a0e0a") + rect(x + w - 38, y - 44, 18, 44, "#1a0e0a")
    return b

def books(x, y, w, h, seed):
    r = R(seed); b = rect(x, y, w, h, "#2a1a14")
    for row in range(int(h // 90)):
        xx = x + 6
        while xx < x + w - 14:
            bw = r.uniform(12, 24); bh = r.uniform(54, 78)
            b += rect(xx, y + row * 90 + 86 - bh, bw, bh, r.choice(["#7a2a2a", "#2a4a5a", "#c79a4a", "#3a5a3a", "#6a4a7a", "#a8683a"]))
            xx += bw + 2
        b += rect(x, y + row * 90 + 86, w, 6, "#4a2e1c")
    return b

def desk(x, y, w, top="#2a3a2e"):
    return rect(x, y, w, 20, "#3a2418", 4) + rect(x + 6, y - 10, w - 12, 14, top, 3) + rect(x + 20, y + 20, 26, 130, "#2a180e") + rect(x + w - 46, y + 20, 26, 130, "#2a180e") + rect(x + 52, y + 20, w - 104, 46, "#33200f")

def papers(x, y, n, seed):
    r = R(seed)
    return "".join(path(f"M{x+r.uniform(-30,30):.0f} {y-i*3:.0f} l50 -6 l12 22 l-52 8 Z", "#f4efe2", "#cfc8b6", 1) for i in range(n))

def snow_sky(top="#b8c8d8", mid="#e6e0d8", low="#f4dcc0"):
    return vgrad(0, 0, W, 560, top, mid, low)

def drift(y, col, seed, amp=22):
    return hill(y, col, seed, amp)

def frost_tree(x, base, h, seed=1):
    return tree(x, base, h, "#3a3030", ("#e6ecf0", "#d4dce6", "#f4f6f8", "#c4cede"), seed)

def snowfall(seed, n, col="#fff"):
    r = R(seed)
    return "".join(circ(r.uniform(0, W), r.uniform(0, H), r.uniform(1.4, 3.4), col, op(f"{r.uniform(.3, .85):.2f}")) for _ in range(n))

def pearl_chandelier(x, y, s=1.0):
    b = line(0, -400, 0, -90, "#8a6a30", 6) + ell(0, -60, 130, 14, "#c79a4a") + ell(0, -40, 96, 10, "#b58a42")
    for i in range(-5, 6):
        b += rect(i * 24 - 3, -90, 6, 26, "#f4efe2") + path(f"M{i*24} -98 C{i*24+8} -84 {i*24+3} -78 {i*24} -78 C{i*24-4} -80 {i*24-8} -86 {i*24} -98 Z", "#ffd04a")
    return glow(x, y - 70 * s, 360 * s, "#ffd27a", .55) + g(b, x, y, s)

def carriage(x, y, w, body="#2f5a4a", lit=True, h=190):
    b = rect(x, y - h, w, h - 36, body, 6) + rect(x - 6, y - h - 12, w + 12, 18, "#1c1a20", 4)
    nwin = int(w // 110)
    for i in range(nwin):
        wx = x + 26 + i * (w - 52) / max(nwin - 0.4, 1)
        b += rect(wx, y - h + 28, 62, 66, "#ffd27a" if lit else "#3a4650", 4)
    b += rect(x - 4, y - 54, w + 8, 18, "#1c1a20")
    for wx in (x + 60, x + 100, x + w - 100, x + w - 60):
        b += circ(wx, y - 22, 22, "#1a181c") + circ(wx, y - 22, 8, "#6a6a70")
    return b

def locomotive(x, y, s=1.0, flip=1):
    b = rect(-250, -190, 360, 130, "#1a1a20", 10) + rect(-250, -250, 120, 70, "#14141a", 6) + rect(-256, -262, 132, 14, "#2a2a30")
    b += rect(100, -260, 36, 90, "#14141a") + path("M92 -262 L144 -262 L160 -290 L76 -290 Z", "#22222a")
    b += circ(112, -150, 64, "#242430") + circ(112, -150, 46, "#14141a") + circ(112, -150, 14, "#ffe9a0")
    b += rect(-250, -70, 380, 24, "#6a2420") + path("M130 -70 L170 -30 L170 -10 L130 -10 Z", "#6a2420")
    for wx, r_ in ((-190, 44), (-80, 44), (40, 38)):
        b += circ(wx, -42, r_, "#1a181c") + circ(wx, -42, r_ - 14, "#4a4a52") + circ(wx, -42, 8, "#8a8a90")
    return g(b, x, y, s, flip)

def steam(seed, x0, y0, n, col="#f2f0ee", o=.6):
    r = R(seed); b = ""
    for i in range(n):
        b += circ(x0 + r.uniform(-60, 160) + i * 14, y0 - i * 28 + r.uniform(-14, 14), r.uniform(34, 84), col, op(f"{r.uniform(o*.5, o):.2f}"))
    return b

def lamppost(x, y, s=1.0, col="#2a2a30", lit="#ffd27a"):
    b = rect(-6, -300, 12, 300, col) + rect(-14, -312, 28, 14, col) + path("M-22 -312 L22 -312 L16 -366 L-16 -366 Z", lit) + path("M-26 -366 L26 -366 L0 -392 Z", col)
    return glow(x, y - 330 * s, 220 * s, "#ffd27a", .7) + g(b, x, y, s)

# ---------------------------------------------------------------- 1. the study and the leather sofa (opener)
def study():
    b = wall("#5c6a4c", "#4e5c3e", "#46291c", 660)
    # the window with its cloth blind, a strip of light under it
    b += rect(1046, 86, 312, 394, "#2a1a14", 4) + vgrad(1060, 100, 284, 366, "#ffeeb4", "#f8d98a")
    b += rect(1060, 100, 284, 288, "#b8a06c") + "".join(line(1060, 104 + i * 36, 1344, 104 + i * 36, "#a88f5c", 2) for i in range(8))
    b += rect(1060, 380, 284, 8, "#8a7040") + circ(1202, 400, 6, "#6a5030") + line(1202, 388, 1202, 396, "#6a5030", 2)
    b += path("M1060 470 L1344 470 L1100 900 L760 900 Z", "#ffe9a0", e=op(.22)) + path("M1100 470 L1300 470 L1060 900 L860 900 Z", "#fff6c8", e=op(.18))
    b += rect(1030, 478, 346, 20, "#3a261c")
    # books and a picture
    b += books(60, 90, 300, 360, 5) + frame(470, 120, 260, 190, "#8a7a5a")
    # a dressing gown on a hook (the grey one with blue lining)
    b += rect(374, 150, 12, 12, GOLD) + path("M360 166 C340 220 336 300 346 420 L420 420 C428 300 424 220 402 166 Z", "#8e8c94") + path("M394 170 L408 420 L420 420 C428 300 424 220 402 166 Z", "#4f6f9c")
    b += rug(640, 790, 540, "#5a2a28")
    # sofa and Stiva waking on it
    b += sofa(300, 700, 560)
    b += stiva(560, 700, 1.0, 1, coat="#e8e2d2", trousers="#cfc6b2", sit=True, arm=[(8, 56), (30, 30)], arm2=[(-4, 60), (10, 100)], tilt=-6)
    b += rect(320, 540, 120, 36, "#efe9dc", 14) + rect(334, 548, 90, 20, "#d8d0bc", 8)       # the pillow he hugged
    # golden-leather slippers sewn by Dolly, on the floor
    b += ell(700, 828, 36, 12, "#c79a4a") + ell(760, 840, 36, 12, "#b58a42") + ell(700, 824, 20, 6, "#e6c070")
    # the desk with a lamp, a pear and letters
    b += desk(1000, 640, 470) + papers(1180, 620, 4, 3) + ell(1320, 622, 22, 16, "#c8d070") + line(1320, 606, 1324, 594, "#4a3a20", 3) + glow(1180, 560, 200, "#ffe9a0", .25)
    b += ell(1090, 628, 16, 6, "#17121a") + line(1090, 628, 1070, 590, "#e8e2d0", 3)
    return b

# ---------------------------------------------------------------- 2. Dolly among the scattered things
def dolly_room():
    b = wall("#9a8a98", "#8a7a88", "#4a3426", 670)
    b += window(1180, 130, 260, 330, sky=("#8a94a2", "#b8bec6"), rain=False, curtain="#6a4a5a", garden=False)
    b += rug(660, 800, 560, "#6a4a4e")
    # chest of drawers with an open drawer, clothes spilling out
    b += rect(140, 420, 330, 230, "#4a2a1c", 6) + rect(150, 430, 310, 210, "#5a3a28", 4) + rect(150, 520, 310, 4, "#2a160e") + rect(150, 584, 310, 4, "#2a160e")
    b += rect(190, 560, 230, 70, "#6a4430", 4) + path("M200 570 C240 520 300 540 340 560 C380 540 420 560 410 590 L200 596 Z", "#e8e2d4") + path("M300 560 C330 590 360 600 380 640 L330 650 Z", "#a85a60")
    b += circ(300, 480, 7, GOLD) + circ(300, 550, 7, GOLD)
    # an open trunk, a heap of dresses and shoes
    b += rect(760, 640, 380, 150, "#5a3a24", 8) + path("M760 642 L1140 642 L1090 540 L810 540 Z", "#3a2416") + rect(780, 660, 340, 20, "#7a5a3a", 4)
    b += path("M800 650 C860 590 940 600 1000 640 L1100 650 L820 690 Z", "#c8c0b0") + path("M880 640 C920 600 960 610 1010 650 Z", "#7a8a9a")
    b += ell(560, 850, 30, 10, "#2a1c14") + ell(620, 862, 30, 10, "#2a1c14") + path("M470 820 L520 800 L540 830 L480 846 Z", "#cfc6b6") + path("M900 810 L960 790 L990 820 L920 840 Z", "#a85a60")
    # toys of the children, left lying
    b += circ(1240, 820, 28, "#c05a3a") + rect(1226, 800, 28, 8, "#17121a") + path("M1180 860 l60 -10 l-10 34 Z", "#4a7a5a") + circ(1100, 850, 20, "#e8d090")
    # Dolly, thin, tired, at the open drawer; Stiva small at the door
    b += rect(1480, 280, 120, 400, "#3a261c") + rect(1488, 290, 104, 380, "#5a4030")
    b += shadow(620, 800, 130) + dolly(620, 800, 1.06, 1, dress="#7a6a5a", arm=[(40, 60), (110, 80)], arm2=[(30, 70), (100, 40)], tilt=-4)
    b += stiva(1470, 790, .92, -1, coat="#4a3a3a", arm=[(-4, 70), (6, 110)], arm2=[(-6, 70), (4, 110)], tilt=10)
    return b

# ---------------------------------------------------------------- 3. the office
def office():
    b = vgrad(0, 0, W, 560, "#6a6a52", "#8a8a68", "#a49a74") + rect(0, 560, W, 340, "#4a3a2a")
    b += "".join(line(x, 560, 800 + (x - 800) * 1.6, 900, "#2a1e14", 3, op(.45)) for x in range(-400, 2200, 160))
    # tall windows and a portrait
    for wx in (110, 420, 1130, 1420):
        b += rect(wx, 90, 120, 340, "#2a1e14", 4) + vgrad(wx + 8, 98, 104, 324, "#c4d4e0", "#eae6d0") + line(wx + 60, 98, wx + 60, 422, "#2a1e14", 6) + line(wx + 8, 200, wx + 112, 200, "#2a1e14", 5)
    b += rect(710, 80, 180, 240, GOLD, 6) + rect(722, 92, 156, 216, "#3a2a22") + ell(800, 180, 46, 54, "#d6a888") + path("M730 300 L770 230 L830 230 L870 300 Z", "#6a2a2a")
    b += path("M800 20 L800 70", "none", "#8a6a30", 4)
    # the great desk with green cloth, Stiva at it with papers
    b += rect(340, 560, 920, 40, "#3a2418", 6) + rect(330, 520, 940, 48, "#2c5a42", 6) + rect(330, 566, 940, 8, "#17321f") + rect(360, 600, 40, 190, "#2a180e") + rect(1200, 600, 40, 190, "#2a180e")
    b += rect(700, 410, 220, 108, "#5a3a24", 10) + rect(716, 424, 188, 80, "#7a5434", 8)
    b += stiva(800, 626, 1.0, 1, coat="#3a3a4a", sit=True, arm=[(30, 40), (80, 56)], arm2=[(6, 50), (50, 60)])
    b += papers(940, 524, 6, 7) + papers(560, 524, 5, 9) + ell(1100, 508, 20, 12, "#17121a") + line(1100, 506, 1080, 470, "#e8e2d0", 3) + circ(430, 500, 12, GOLD) + rect(424, 506, 12, 18, GOLD)
    # the elegant Grinevich at the left with a long-nailed hand, the secretary behind
    b += man(250, 840, .98, 1, coat="#6a7a8a", trousers="#3a3a42", hair="#2a1e16", style="short", moust="#2a1e16", wide=.8, arm=[(24, 50), (50, 20)]) 
    b += man(1440, 880, 1.06, -1, coat="#3a3a42", trousers="#2a2a30", hair="#6a4a30", style="short", beard=("#6a4a30", 20), wide=1.0, arm=[(-4, 66), (16, 114)])
    # Levin on the threshold, small, in his country coat, hat in hand
    b += rect(1570, 380, 140, 420, "#2a1e14") + shadow(1010, 820, 90)
    b += levin(1000, 820, 1.02, -1, coat="#6a5a40", arm=[(-10, 60), (-30, 110)], arm2=[(10, 66), (20, 110)])
    return b

# ---------------------------------------------------------------- 4. the rink
def rink():
    b = snow_sky("#9fb8d0", "#e2dcd6", "#f6d8bc")
    b += circ(1250, 280, 56, "#fff2d0", op(.9)) + glow(1250, 280, 260, "#ffe2b0", .5)
    b += hill(430, "#dfe6ee", 3, 18) + hill(470, "#eef2f6", 8, 22)
    # the wooden hill-slide pavilion and flags at the back, snowy trees
    b += rect(1020, 280, 400, 190, "#8a5a38", 4) + path("M1000 282 L1220 190 L1440 282 Z", "#a86a3a") + rect(1080, 320, 70, 150, "#c8a870") + rect(1240, 330, 70, 140, "#c8a870") + path("M1020 282 L1420 282", "none", "#f4f6f8", 10)
    b += line(1220, 190, 1220, 120, "#5a3a20", 5) + path("M1220 124 L1280 140 L1220 156 Z", "#c04a3a")
    b += "".join(frost_tree(x, 470, h, i + 3) for i, (x, h) in enumerate(((120, 340), (360, 280), (660, 240), (900, 300))))
    # ice: a pale oval with scratches, banks of snow around it
    b += ell(800, 700, 880, 260, "#cfe0ec") + ell(800, 700, 820, 230, "#dcebf4") + ell(800, 720, 780, 210, "#e6f0f6")
    r = R(21)
    for _ in range(46):
        a = r.uniform(80, 1500); c = r.uniform(520, 860)
        b += path(f"M{a:.0f} {c:.0f} q{r.uniform(40,120):.0f} {r.uniform(-14,14):.0f} {r.uniform(120,260):.0f} {r.uniform(-8,8):.0f}", "none", "#ffffff", 2, op(".7"))
    b += ell(800, 930, 1000, 120, "#f1f4f8")
    # tiny skaters
    cols = ["#a8484a", "#4f6f9c", "#6a8a5a", "#c79a4a", "#7a5a8a", "#3a3a4a"]
    for i in range(16):
        xx = r.uniform(150, 1450); yy = r.uniform(580, 840); sc = .2 + (yy - 560) / 1000
        fl = r.choice((-1, 1))
        b += shadow(xx, yy + 2, 22 * sc * 3, .25)
        b += (woman(xx, yy, sc, fl, dress=r.choice(cols), hair=r.choice(["#5a3a24", "#a67c4c", "#1a1218"]), style="bun") if i % 2 else man(xx, yy, sc, fl, coat=r.choice(cols), trousers="#2a2a34"))
    # Kitty at the far edge in a short fur jacket; Levin stepping on the ice, big, in front
    b += shadow(1000, 760, 60, .3) + kitty(1000, 760, .52, -1, dress="#a8484a", arm=[(30, 56), (50, 40)], arm2=[(30, 50), (40, 64)])
    b += shadow(330, 880, 100, .3) + levin(330, 880, .94, 1, coat="#6a5a40", arm=[(30, 40), (50, 36)], arm2=[(-14, 50), (-16, 100)]) + fur_cap(330, 880, .94, 1, "#6a4a3a")
    # a bench and the dropped skates
    b += rect(60, 770, 160, 14, "#5a3a24") + rect(70, 784, 10, 50, "#3a2418") + rect(200, 784, 10, 50, "#3a2418") + path("M100 820 l40 -4 l8 14 l-48 6 Z", "#8a8a92")
    b += snowfall(4, 40)
    return b

# ---------------------------------------------------------------- 5. the restaurant, the oysters
def restaurant():
    b = rect(0, 0, W, H, "#4a2a2a") + rect(0, 0, W, 640, "#6a3a30")
    for i in range(6):
        ax = 80 + i * 280
        b += rect(ax, 140, 200, 500, "#4a2622", 4) + path(f"M{ax} 290 C{ax} 120 {ax+200} 120 {ax+200} 290 Z", "#e6dcc4", e=op(.9)) + rect(ax + 16, 300, 168, 320, "#3a2a2a") + rect(ax + 24, 310, 152, 300, "#8a8a84", e=op(.35))
    b += rect(0, 640, W, 16, "#2a1a14") + vgrad(0, 656, W, 244, "#4a2a1c", "#1c100c")
    b += pearl_chandelier(380, 180, .9) + pearl_chandelier(1220, 180, .9)
    # a fan palm in a tub
    b += rect(1420, 540, 90, 100, "#5a3a24", 6) + "".join(path(f"M1465 560 C{1465+d*80} {460-abs(d)*20} {1465+d*170} {420+abs(d)*40} {1465+d*220} {520+abs(d)*50}", "none", "#3f6a4a", 12) for d in (-1.4, -.8, -.3, .3, .8, 1.4))
    # the table: white cloth, oysters on pearl shells, a bottle in ice
    b += path("M180 600 L1420 600 L1520 800 Q800 900 80 800 Z", "#ece6d6") + ell(800, 600, 620, 34, "#faf6ea")
    b += ell(760, 640, 150, 34, "#dcd8d0") + ell(760, 628, 120, 24, "#e8e4de")
    r = R(2)
    for i in range(10):
        a = i * math.pi * 2 / 10
        b += ell(760 + math.cos(a) * 90, 630 + math.sin(a) * 16, 26, 11, "#b8aec4") + ell(760 + math.cos(a) * 90, 628 + math.sin(a) * 16, 18, 7, "#e8e2d2") + ell(760 + math.cos(a) * 90, 628 + math.sin(a) * 16, 11, 4, "#a8a090")
    b += circ(760, 622, 14, "#f0d878") + path("M752 612 q8 -10 16 0", "none", "#c8a850", 3)
    b += rect(1080, 540, 76, 74, "#d6dde2", 4) + ell(1118, 548, 44, 12, "#f4f6f8") + rect(1100, 440, 30, 100, "#2a3a2a") + rect(1106, 410, 18, 36, "#2a3a2a") + rect(1104, 408, 22, 10, "#d9c58a")
    b += cup(450, 614, 1.2) + cup(1000, 620, 1.2) + plate(580, 628, "#c8a870", .8)
    # Levin and Stiva at the table
    b += stiva(380, 800, 1.04, 1, coat="#3a3a4a", sit=True, arm=[(40, 60), (110, 90)], arm2=[(30, 60), (80, 40)], seat="#4a2218") 
    b += levin(1230, 800, 1.04, -1, coat="#6a5a40", sit=True, arm=[(-20, 70), (-60, 60)], arm2=[(-4, 66), (-40, 76)], seat="#4a2218")
    # the Tatar waiter with the flying napkin and tails
    b += man(900, 760, .9, -1, coat="#1c1a22", trousers="#1c1a22", hair="#17121a", style="short", moust="#17121a", apron=True, arm=[(-30, 50), (-70, 36)], arm2=[(-6, 70), (4, 100)])
    b += path("M840 560 C800 540 770 580 740 560 L750 600 C780 616 810 580 840 600 Z", "#f6f2e6")
    return b

# ---------------------------------------------------------------- 6. the drawing room: Levin's proposal
def proposal():
    b = wall("#667a6a", "#586c5c", "#5a3a28", 640)
    b += frame(150, 90, 240, 300, "#7a6a4a") + frame(1170, 100, 280, 220, "#8a7a5a") + piano(300, 690, 1.08)
    b += window(700, 90, 240, 330, sky=("#2a3a58", "#4a5a78"), rain=False, curtain="#7a3a44", garden=False)
    b += rug(800, 800, 640, "#6a2a38")
    # the round table with lamp, an album, Kitty seated and bowed
    b += table(1090, 560, 330, 190, "#d8c8d8") + lamp(1090, 560, 1.15, "#d86a50") + rect(1200, 540, 70, 12, "#7a3a2a")
    b += chair(1250, 770, 1.1, "#5a2a24", -1) + kitty(1190, 780, 1.04, -1, dress="#b494d0", sit=True, arm=[(-30, 60), (-60, 58)], arm2=[(-10, 60), (-20, 80)], seat="#5a2a24", tilt=-14)
    # Levin, tall, turning to go, hat in hand
    b += shadow(560, 820, 90) + levin(560, 820, 1.08, 1, coat="#3a3a42", arm=[(14, 70), (26, 118)], arm2=[(-10, 60), (14, 90)], tilt=-8)
    b += ell(600, 590, 26, 8, "#17121a") + rect(580, 574, 40, 16, "#17121a", 3)
    b += glow(1090, 440, 520, "#ffc873", .38)
    return b

# ---------------------------------------------------------------- 7. the Moscow station, the accident far off
def moscow_station():
    b = vgrad(0, 0, W, 560, "#7a8a9c", "#b4bcc4", "#e0d0c0")
    # the iron-and-glass canopy at the right edge, in frost
    b += path("M900 0 L1600 0 L1600 330 C1400 250 1100 220 900 220 Z", "#4a5260") + "".join(line(900 + i * 80, 0, 900 + i * 80, 230 + i * 6, "#2a3040", 6) for i in range(9))
    b += rect(0, 540, W, 360, "#b8bcc0") + rect(0, 540, W, 16, "#8a8e94")
    # rails and sleepers in perspective, a train coming on the nearer track
    for k, off in enumerate((0, 90)):
        b += line(0, 700 - off * .3, 1600, 640 - off * .15, "#2a2a30", 8) + line(0, 780 - off * .3, 1600, 700 - off * .15, "#2a2a30", 8)
    for i in range(24):
        b += line(40 + i * 70, 640 + (i % 2) * 4, -60 + i * 70, 800, "#4a3a2a", 6, op(.6))
    b += locomotive(640, 700, 1.08, -1) + carriage(840, 690, 520, "#3a5a4a") + carriage(1380, 690, 520, "#6a4a3a")
    b += steam(3, 300, 330, 11) + steam(4, 1100, 230, 5, "#ffffff", .35)
    b += glow(380, 590, 160, "#ffe9a0", .5)
    # far, left of the engine: a small crowd round something under a grey cloth, a gendarme
    b += ell(150, 800, 100, 10, "#000", op(.2)) + path("M96 808 C100 790 180 786 198 806 L200 812 L92 812 Z", "#8a8a90") + line(98, 806, 196, 806, "#6a6a70", 3)
    for dx, sc, c in ((60, .26, "#3a3a4a"), (230, .28, "#5a4a3a"), (260, .24, "#2a2a30"), (30, .25, "#6a4a3a"), (300, .22, "#3a3a4a")):
        b += man(dx, 812 + (dx % 11), sc, 1, coat=c, trousers="#2a2a30")
    b += man(120, 760, .26, 1, coat="#2a2a30", trousers="#2a2a30") + g(rect(-18, -4, 36, 12, "#cfcfd2"), 126, 468, 1)
    # lamp posts, foreground figures: Vronsky in a greatcoat and Stiva, from behind-ish
    b += lamppost(1240, 560, 1.0) + lamppost(560, 560, .8)
    b += shadow(1050, 880, 90) + vronsky(1050, 880, 1.3, -1, coat="#3a4660", arm=[(-4, 70), (6, 112)], arm2=[(-8, 62), (-30, 90)]) + officer_cap(1050, 880, 1.3, -1)
    b += shadow(1230, 890, 100) + stiva(1230, 890, 1.2, -1, coat="#5a4a3a", arm=[(-6, 68), (4, 112)]) + topper(1230, 890, 1.2, -1, 1.0, "#2a2428")
    b += snowfall(9, 26)
    return b

# ---------------------------------------------------------------- 8. Anna at Dolly's
def anna_dolly():
    b = wall("#b8a89a", "#a8988a", "#6a4a34", 630)
    b += window(130, 110, 300, 360, sky=("#a8b4c0", "#d4d8dc"), rain=False, curtain="#8a5a60", garden=False)
    b += frame(560, 120, 240, 170, "#9a8a6a") + frame(1250, 140, 190, 250, "#8a7a5a")
    b += rug(800, 800, 620, "#7a5a58")
    # sofa with both women side by side, hands joined
    b += sofa(520, 760, 640, "#7a5e6a", "#5a4250")
    b += dolly(760, 760, 1.12, 1, dress="#8a7a8a", sit=True, arm=[(30, 80), (84, 110)], arm2=[(20, 60), (60, 100)], tilt=6)
    b += anna(1000, 760, 1.12, -1, dress="#2a2430", sit=True, arm=[(30, 80), (84, 108)], arm2=[(20, 60), (60, 100)], tilt=-4)
    b += circ(860, 640, 5, "#efe9dc") 
    # coffee tray on a little table, the children in the doorway
    b += rect(1330, 600, 150, 14, "#4a2e1c") + rect(1396, 614, 20, 150, "#3a2418") + rect(1350, 764, 110, 10, "#3a2418") + cup(1380, 600, 1.2) + cup(1430, 604, 1.1) + ell(1400, 596, 60, 8, "#c79a4a")
    b += rect(120, 560, 200, 340, "#3a261c") + rect(130, 570, 180, 330, "#5a4030")
    b += child(220, 880, 1.45, 1, col="#a8484a", hair="#e2b45c") + child(300, 890, 1.25, 1, col="#4f6f9c", hair="#a67c4c", arm=[(10, 60), (20, 90)])
    b += glow(900, 360, 480, "#fff0c0", .22)
    return b

# ---------------------------------------------------------------- 9. the ball
def ball():
    b = vgrad(0, 0, W, 560, "#f0dcb0", "#e6c78a", "#c8a064") + rect(0, 560, W, 340, "#8a6a4a")
    # columns and tall mirrors
    for x in (40, 380, 1180, 1520):
        b += rect(x, 40, 60, 560, "#efe6d0", 6) + rect(x - 10, 560, 80, 30, "#d8cdb0") + rect(x - 10, 30, 80, 24, "#d8cdb0")
    for x in range(480, 1120, 220):
        b += rect(x, 120, 170, 400, GOLD, 8) + rect(x + 12, 132, 146, 376, "#b4a888") + path(f"M{x+12} 400 Q{x+80} 300 {x+158} 380 L{x+158} 508 L{x+12} 508 Z", "#8a8470", e=op(.5))
    # floral garlands
    for i in range(10):
        b += circ(100 + i * 160, 70 + (i % 2) * 10, 22, ["#e8a0b0", "#e8d078", "#a8d090"][i % 3])
    b += pearl_chandelier(500, 150, 1.0) + pearl_chandelier(1100, 150, 1.0)
    # the parquet in perspective
    b += vgrad(0, 600, W, 300, "#a07a50", "#5a3a24") + "".join(line(800 + (x - 800) * .3, 600, x, 900, "#3a2416", 3, op(.4)) for x in range(-800, 2500, 150))
    b += ell(800, 760, 600, 130, "#f6e6c0", op(.18))
    # dancers: small coloured gowns and black tailcoats everywhere
    r = R(12)
    gowns = ["#f4efe2", "#e8a0b0", "#a8c8e0", "#e8d078", "#b494d0", "#8ab890", "#f0b080"]
    for i in range(26):
        xx = r.uniform(80, 1520); yy = r.uniform(610, 780); sc = .26 + (yy - 600) / 700
        b += woman(xx, yy, sc, r.choice((-1, 1)), dress=r.choice(gowns), hair=r.choice(["#5a3a24", "#a67c4c", "#1a1218"]), style="bun") + man(xx + 38 * sc * 2, yy + 2, sc, -1, coat="#17141c", trousers="#17141c", hair=r.choice(["#2a1c16", "#5a3a24"]), style="short")
    # Anna in black velvet in the middle, Kitty lilac in the foreground, Vronsky near her
    b += shadow(820, 860, 120, .3) + anna(820, 860, 1.2, 1, dress="#17121c", arm=[(40, 50), (110, 20)], arm2=[(-20, 60), (-34, 100)])
    b += path("M796 478 q22 24 52 0", "none", "#f4efe2", 7) + "".join(circ(802 + i * 12, 476 + math.sin(i * .7) * 6, 4, "#f4efe2") for i in range(4))
    b += shadow(480, 880, 110) + vronsky(480, 880, 1.2, 1, coat="#27283a", arm=[(34, 40), (86, 40)], arm2=[(-8, 62), (4, 112)]) + path("M450 570 l30 36", "none", "#c8a030", 3)
    b += shadow(1240, 890, 110) + kitty(1240, 890, 1.18, -1, dress="#b494d0", arm=[(-30, 60), (-50, 90)], arm2=[(-4, 60), (6, 100)])
    b += path("M1198 566 q10 -16 24 0 q-6 14 -24 0", "#f4efe2") + circ(1260, 582, 5, "#8ab890")
    return b

# ---------------------------------------------------------------- 10. Levin comes home at dusk
def levin_home():
    b = vgrad(0, 0, W, 520, "#3a3a6a", "#a8688a", "#f0b078")
    b += circ(1180, 440, 50, "#ffe2a0") + glow(1180, 440, 300, "#ffc873", .55)
    b += hill(470, "#e0d4dc", 4, 16) + hill(520, "#f0e6ea", 9, 22)
    # the old manor with all windows lit, and a birch avenue
    b += house(1180, 560, 1.15, "#e0d0b0", "#3f5a4a", True) + glow(1180, 500, 300, "#ffc873", .3)
    b += "".join(frost_tree(x, 600 + (x % 7), h, i + 11) for i, (x, h) in enumerate(((820, 280), (940, 260), (1440, 300), (1520, 270), (260, 250))))
    b += ell(800, 880, 1000, 240, "#f4eaee") + ell(500, 780, 700, 90, "#e6d8e2") + ell(1100, 760, 560, 60, "#e6d8e2")
    # the sledge road: ruts curving to the house
    b += path("M0 880 C300 800 700 760 1000 680 C1100 650 1160 640 1180 620", "none", "#c8b4c0", 60, op(.7)) + path("M0 850 C300 780 700 740 1000 664", "none", "#8a7a8a", 3) + path("M0 910 C300 830 700 790 1000 700", "none", "#8a7a8a", 3)
    # the sledge with a horse, driver and Levin in a fur coat
    b += g(horse(0, 0, 1, 1, "#4a3022") , 560, 800, .54) + path("M590 800 L880 806", "none", "#3a2a1e", 3)
    b += g(path("M-10 0 L190 0 L210 -40 L170 -64 L-10 -64 Z", "#6a3a2a") + path("M-24 -4 Q-34 -20 -16 -34", "none", "#2a1a14", 6) + line(-6, 0, 190, 0, "#2a1a14", 8), 760, 822, 1)
    b += man(840, 818, .46, 1, coat="#4a3a2a", hair="#3a2a20", beard=("#3a2a20", 40), sit=True)
    b += man(780, 826, .42, 1, coat="#5a3a2a", hair="#2a1a14", style="short", sit=True) 
    b += snowfall(12, 50, "#fff")
    # footprints and a dog
    b += "".join(ell(1020 + i * 30, 740 - i * 6, 8, 4, "#a89aa8") for i in range(6))
    return b

# ---------------------------------------------------------------- 11. the blizzard night platform
def blizzard():
    b = vgrad(0, 0, W, H, "#10162a", "#24304a", "#3a4660")
    b += rect(0, 680, W, 220, "#6a6a78") + "".join(rect(i * 120, 680, 3, 220, "#3a3a46") for i in range(14))
    # the carriage side at left, with a warm lit window and steps
    b += rect(-80, 140, 560, 560, "#2a3a4a", 8) + rect(-80, 130, 560, 24, "#16161c") + rect(-80, 640, 560, 20, "#16161c")
    for i in range(2):
        b += rect(-10 + i * 230, 250, 170, 170, "#ffcc78", 6) + glow(75 + i * 230, 336, 200, "#ffc873", .45) + line(75 + i * 230, 250, 75 + i * 230, 420, "#2a3a4a", 8)
    b += rect(420, 260, 120, 420, "#1c2a38") + rect(430, 300, 100, 380, "#e8b868")
    b += rect(540, 660, 90, 24, "#4a4a56") + rect(550, 690, 80, 18, "#4a4a56")
    # the station wall right, a lamp post in the storm
    b += rect(1180, 0, 420, 700, "#2a2a38") + rect(1260, 200, 120, 200, "#ffcc78", 0, op(.7)) + lamppost(980, 690, 1.15)
    b += glow(980, 340, 440, "#ffe2a0", .35)
    b += ell(1000, 700, 300, 26, "#f4f6f8", op(.8)) + ell(300, 706, 260, 18, "#f4f6f8", op(.7))
    # Anna wrapped, stepping down; Vronsky meeting her out of the storm
    b += shadow(650, 740, 70, .4) + anna(650, 740, 1.0, 1, dress="#3a3446", arm=[(30, 60), (60, 40)], arm2=[(0, 60), (14, 80)])
    b += shadow(870, 800, 80, .4) + vronsky(870, 800, 1.1, -1, coat="#2a3040", arm=[(-24, 56), (-44, 30)], arm2=[(-4, 64), (6, 108)]) + officer_cap(870, 800, 1.1, -1)
    # the storm: slanted snow streaks and flakes, drifted snow piling on the platform
    r = R(31)
    for _ in range(220):
        a, c = r.uniform(-100, W), r.uniform(0, H)
        b += line(a, c, a - r.uniform(60, 130), c + r.uniform(14, 40), "#f4f6f8", r.choice((2, 3, 4)), op(f"{r.uniform(.25, .8):.2f}"))
    return b

# ---------------------------------------------------------------- 12. Karenin meets Anna at the Petersburg station
def karenin_station():
    b = vgrad(0, 0, W, 560, "#b4bcc8", "#dcd6d0", "#f0dcc4")
    b += path("M0 0 L1600 0 L1600 160 C1300 100 300 100 0 160 Z", "#4a5260") + "".join(line(i * 100, 0, i * 100, 130 + abs(800 - i * 100) / -12 + 70, "#2a3040", 5) for i in range(17))
    b += rect(0, 560, W, 340, "#a8aab0") + rect(0, 560, W, 14, "#7a7c84")
    b += carriage(-20, 640, 680, "#3a5a4a") + steam(5, 40, 330, 8) + glow(180, 520, 200, "#ffe2a0", .3)
    # a carriage with lamp and the horse and coachman Kondraty on the right
    b += g(rect(0, -150, 260, 100, "#17141a", 10) + path("M10 -150 L40 -214 L230 -214 L252 -150 Z", "#17141a") + rect(40, -204, 90, 50, "#7a8a96") + rect(140, -204, 86, 50, "#7a8a96") + circ(40, -30, 44, "#2a2a30") + circ(220, -30, 44, "#2a2a30") + circ(40, -30, 14, "#6a5a40") + circ(220, -30, 14, "#6a5a40") + circ(264, -130, 8, "#ffe2a0"), 1230, 800, 1)
    b += g(horse(0, 0, 1, -1, "#2a2420"), 1190, 790, .66) + man(1330, 700, .5, -1, coat="#2a2a50", trousers="#1a1a24", hair="#5a3a24", style="short", beard=("#5a3a24", 36), sit=True)
    b += lamppost(1000, 580, 1.0)
    # Karenin tall, stooped, in black, with a top hat and thin grey cheeks; Anna in a dark travelling coat with veil
    b += shadow(660, 880, 100) + karenin(660, 880, 1.24, 1, arm=[(20, 70), (70, 80)], arm2=[(-4, 70), (6, 112)]) + topper(660, 880, 1.24, 1, 1.1)
    b += shadow(880, 890, 100) + anna(880, 890, 1.14, -1, dress="#2a2630", arm=[(-26, 50), (-70, 82)], arm2=[(-4, 60), (6, 96)], tilt=-6)
    # Vronsky bowing a little behind, small, in uniform
    b += vronsky(470, 780, .56, 1, coat="#3a4660", arm=[(10, 66), (20, 110)]) + officer_cap(470, 780, .56, 1)
    b += snowfall(17, 18)
    return b

ITEMS = [
 dict(name="p1_study", fn=study, part="1.I", para=2, alt="Stepan Oblonsky wakes on the leather sofa of his study, a strip of morning light under the blind, golden slippers on the floor.",
      fig=None, art_part=True),
 dict(name="p1_dolly_trunks", fn=dolly_room, part="1.IV", para=1, alt="Dolly, thin and frightened, stands among scattered clothes at an open drawer while her husband hesitates at the door.",
      fig={"caption": "Dolly among the scattered things", "caption_ru": "Долли среди разбросанных вещей"}, art_part=False),
 dict(name="p1_office", fn=office, part="1.V", para=20, alt="In the high government office Oblonsky sits at a green-clothed desk with papers while Levin, in a country coat, stands uneasily by the door.",
      fig={"caption": "In Oblonsky's office", "caption_ru": "В присутствии у Облонского"}, art_part=False),
 dict(name="p1_rink", fn=rink, part="1.IX", para=4, alt="Skaters on the frosty pond of the Zoological Garden; Levin stands by the ice and far away Kitty glides in a short fur jacket.",
      fig={"caption": "The skating rink", "caption_ru": "Каток в Зоологическом саду"}, art_part=False),
 dict(name="p1_oysters", fn=restaurant, part="1.X", para=29, alt="In the restaurant Oblonsky and Levin sit at a white table with oysters on pearl shells, and a Tatar waiter with a napkin stands by.",
      fig={"caption": "Oysters at the restaurant", "caption_ru": "Устрицы в ресторане"}, art_part=False),
 dict(name="p1_proposal", fn=proposal, part="1.XIII", para=8, alt="In the lamp-lit drawing room Kitty sits at the round table with bowed head while Levin, hat in hand, turns to leave.",
      fig={"caption": "Levin's proposal", "caption_ru": "Предложение Левина"}, art_part=False),
 dict(name="p1_moscow_station", fn=moscow_station, part="1.XVIII", para=39, alt="A winter station platform: a locomotive and carriages arrive in steam while far down the line a small crowd gathers round a covered shape.",
      fig={"caption": "The Moscow station", "caption_ru": "Московский вокзал"}, art_part=False),
 dict(name="p1_anna_dolly", fn=anna_dolly, part="1.XIX", para=16, alt="Anna in dark dress sits on the sofa beside Dolly, holding her hand, while children peek from the doorway.",
      fig={"caption": "Anna comforts Dolly", "caption_ru": "Анна у Долли"}, art_part=False),
 dict(name="p1_ball", fn=ball, part="1.XXIII", para=20, alt="A great ballroom under chandeliers: Anna in black velvet leads the mazurka, Kitty in lilac watches and Vronsky stands close by.",
      fig={"caption": "The ball", "caption_ru": "Бал"}, art_part=False),
 dict(name="p1_levin_home", fn=levin_home, part="1.XXVI", para=1, alt="At dusk a sledge with a horse crosses the snow toward the old manor house, every window lit.",
      fig={"caption": "Levin returns to the village", "caption_ru": "Левин возвращается в деревню"}, art_part=False),
 dict(name="p1_blizzard", fn=blizzard, part="1.XXX", para=1, alt="A blizzard at night on a station platform: Anna wrapped in black steps from the carriage and Vronsky appears out of the snow.",
      fig={"caption": "The blizzard at the station", "caption_ru": "Метель на станции"}, art_part=False),
 dict(name="p1_karenin_station", fn=karenin_station, part="1.XXXI", para=8, alt="At the Petersburg platform tall, stooped Karenin in black and a top hat greets Anna while Vronsky bows a little way behind.",
      fig={"caption": "Karenin meets Anna", "caption_ru": "Каренин встречает Анну"}, art_part=False),
]

if __name__ == "__main__":
    os.makedirs("art", exist_ok=True)
    meta = []
    for it in ITEMS:
        artlib._ids[0] = 0
        open(f"art/{it['name']}.svg", "w").write(svg(it["fn"]()))
        meta.append({k: it[k] for k in ("name", "part", "para", "alt", "fig", "art_part")})
    json.dump(meta, open("art_meta_p1.json", "w"), ensure_ascii=False, indent=1)
    print(len(meta), "pictures")

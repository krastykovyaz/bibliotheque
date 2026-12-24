#!/usr/bin/env python3
"""The illustrations of She Who Runs on the Waves: art/*.svg (1600x900) and the two covers (3000x3000). Harvey is dark-haired in a
light flannel suit, Biche wears a cambric hat, sailor blouse and blue silk skirt (a striped costume in Gel-Gyu), Daisy a yellow dress
with a brown fringe, Frezi Grant an ivory lace dress with pearl combs in her black hair. Run in this folder, then render.py."""
import math, os
from art_base import *
from art_base import _ids

FLANNEL, IVORY, NIGHT = "#d8d0bd", "#f3ecd8", "#0c1530"


def person(x, y, s=1.0, flip=1, coat="#2f3d55", legs="#26262c", hair="#3a2618", hat=None, long_hair=False, dress=None, arm="down", sit=False, beard=None, top=None):
    """Feet at (x, y), facing right."""
    b, drop = "", 62 if sit else 0
    if dress:
        if sit:
            b += path(f"M-28 {-92} L26 {-92} C62 -86 78 -76 74 -52 L82 0 L-30 0 C-40 -40 -40 -70 -28 -92 Z", dress)
        else:
            b += path("M-28 -152 L28 -152 C44 -96 54 -46 62 0 L-58 0 C-52 -60 -42 -112 -28 -152 Z", dress)
        b += path(f"M-25 {-222+drop} C-10 {-236+drop} 14 {-236+drop} 27 {-220+drop} L28 {-148+drop} L-28 {-148+drop} Z", top or dress)
    else:
        if sit:
            b += path("M-14 -62 L52 -66 L60 -8", "none", legs, 32) + path("M48 -14 L68 -14 L90 0 L46 0 Z", "#17161a")
        else:
            b += line(-12, -110, -20, -8, legs, 24) + line(12, -110, 20, -8, legs, 24) + path("M-34 -14 L-10 -14 L4 0 L-34 0 Z M8 -14 L32 -14 L48 0 L8 0 Z", "#17161a")
        b += path(f"M-32 {-212+drop} C-20 {-236+drop} 22 {-236+drop} 34 {-212+drop} L36 {-96+drop*.6} L-36 {-96+drop*.6} Z", coat)
    hy = -256 + drop
    if long_hair:
        b += path(f"M-4 {hy-22} C-44 {hy-18} -34 {hy+30} -50 {hy+80} C-20 {hy+74} -4 {hy+52} 0 {hy+22} Z", hair)
    b += circ(2, hy, 24, SKIN) + circ(25, hy + 3, 4, SKIN) + circ(14, hy - 5, 2.6, INK) + path(f"M13 {hy+12} q6 3 11 -1", "none", "#a0503e", 3)
    b += path(f"M-23 {hy+4} C-29 {hy-36} 28 {hy-38} 26 {hy-12} C8 {hy-14} -8 {hy-6} -10 {hy+14} Z", hair)
    if beard:
        b += path(f"M-6 {hy+8} C4 {hy+20} 18 {hy+12} 26 {hy+8} C30 {hy+34} 16 {hy+48} 2 {hy+44} C-8 {hy+34} -10 {hy+20} -6 {hy+8} Z", beard)
    if hat == "cap":
        b += path(f"M-27 {hy-12} C-24 {hy-46} 24 {hy-48} 28 {hy-16} L46 {hy-12} L-27 {hy-12} Z", "#1f2740") + rect(-8, hy - 30, 16, 5, GOLD)
    elif hat == "cambric":
        b += ell(2, hy - 17, 44, 10, "#e9e4d6") + path(f"M-22 {hy-18} C-22 {hy-50} 24 {hy-50} 26 {hy-18} Z", "#f4f0e4") + rect(-22, hy - 25, 48, 6, "#3d5a8a")
    col = top or dress or coat
    sy = -206 + drop
    d, hx, hhy = {"down": (f"M0 {sy} C12 {sy+28} 18 {sy+50} 16 {sy+80}", 16, sy + 82),
                  "front": (f"M0 {sy} L30 {sy+48} L76 {sy+36}", 78, sy + 36),
                  "up": (f"M0 {sy} L44 {sy+8} L74 {sy-44}", 76, sy - 46),
                  "out": (f"M0 {sy} L46 {sy+20} L94 {sy}", 96, sy)}[arm]
    b += path(d, "none", INK, 21, op(.22)) + path(d, "none", col, 17) + circ(hx, hhy + 2, 10, SKIN)
    return g(b, x, y, s, flip)


def sea(y, seed, cols=("#2c5a78", "#1d415e"), h=H, w=W, glint="#d8eaf0", n=140, k=1.0):
    r = R(seed)
    b = vgrad(0, y, w, h - y, *cols)
    for _ in range(n):
        yy, x = r.uniform(y + 6, h), r.uniform(-40, w)
        L = (20 + 90 * (yy - y) / (h - y)) * k
        b += path(f"M{x:.0f} {yy:.0f} q{L/2:.0f} {-7*k:.0f} {L:.0f} 0", "none", glint, 2.4 * k, op(f"{r.uniform(.12, .4):.2f}"))
    return b


def stars(seed, n, y1, w=W, k=1.0):
    r = R(seed)
    return "".join(circ(r.uniform(0, w), r.uniform(0, y1), r.uniform(.8, 2.4) * k, "#fdf3d0", op(f"{r.uniform(.3, .95):.2f}")) for _ in range(n))


def moon(x, y, r):
    return glow(x, y, r * 6, "#cfe0ff", .55) + circ(x, y, r, "#f4f1de")


def ship(x, y, s=1.0, sails="#e9e0c8", hull="#1d1413", furled=False, lantern=False):
    b = ""
    for mx, mh in ((-130, 330), (20, 400), (160, 300)):
        b += line(mx, -40, mx, -mh - 40, "#2e2118", 9)
        yy = -mh - 28
        for wd, ht in ((78, .2), (104, .26), (128, .3)):
            h_ = mh * ht
            b += line(mx - wd / 2 - 6, yy, mx + wd / 2 + 6, yy, "#2e2118", 5)
            if furled:
                b += path(f"M{mx-wd/2} {yy+3} q{wd/4} 16 {wd/2} 2 q{wd/4} 16 {wd/2} -2 z", sails)
            else:
                b += path(f"M{mx-wd/2} {yy+2} L{mx+wd/2} {yy+2} C{mx+wd/2+34} {yy+h_*.45} {mx+wd/2+26} {yy+h_*.8} {mx+wd/2+6} {yy+h_-4} "
                          f"Q{mx+16} {yy+h_-20} {mx-wd/2+4} {yy+h_-4} C{mx-wd/2+28} {yy+h_*.6} {mx-wd/2+28} {yy+h_*.3} {mx-wd/2} {yy+2} Z", sails)
            yy += h_ + 8
    b += line(210, -52, 326, -82, "#2e2118", 9) + line(20, -440, 326, -82, "#2e2118", 2) + line(-130, -370, -236, -86, "#2e2118", 2)
    b += path("M-236 -86 L-150 -60 L200 -52 L252 -62 C236 -30 208 -6 180 6 L-176 6 C-208 -14 -228 -46 -236 -86 Z", hull)
    b += path("M-222 -56 L-150 -36 L230 -34", "none", GOLD, 5) + "".join(circ(a, -20, 6, "#e8c77a") for a in range(-150, 180, 56))
    if lantern:
        b += glow(20, -250, 150, "#ffd27a", .8) + circ(20, -250, 8, "#ffe9b0")
    return g(b, x, y, s)


def cranes(x, y, s, col):
    b = line(0, 0, 0, -260, col, 12) + line(0, -250, 150, -330, col, 9) + line(0, -300, 150, -330, col, 3) + line(0, -300, -60, -240, col, 6)
    b += line(150, -330, 150, -190, col, 2.5) + rect(134, -190, 32, 26, col)
    return g(b, x, y, s)


def gables(x0, x1, base, seed, cols, lit=.4, hmin=60, hmax=190):
    r = R(seed)
    out, x = "", x0
    while x < x1:
        w, h = r.uniform(60, 120), r.uniform(hmin, hmax)
        c = r.choice(cols)
        out += rect(x, base - h, w, h, c) + poly([(x - 6, base - h), (x + w / 2, base - h - r.uniform(20, 55)), (x + w + 6, base - h)], c)
        for i in range(int(w // 30)):
            for j in range(int(h // 40)):
                if r.random() < lit:
                    out += rect(x + 10 + i * 30, base - h + 14 + j * 40, 12, 18, r.choice(("#ffd07a", "#ffe6a8", "#f7b45a")))
        x += w + r.uniform(2, 10)
    return out


def p01_harbour():
    b = vgrad(0, 0, W, 560, "#243456", "#8a6a86", "#f2b27a") + glow(1120, 530, 520, "#ffd08a", .8)
    b += gables(-30, 640, 560, 3, ("#2a2a44", "#33304a", "#27253c"), .25) + cranes(760, 560, 1.0, "#2a2438") + cranes(960, 560, .8, "#3a2f46")
    b += sea(556, 5, ("#8a6a7c", "#1d2c4c"), glint="#ffd8a0")
    b += ship(1220, 640, .9) + ship(360, 610, .42, furled=True)
    b += path("M0 900 L0 740 L560 760 L640 900 Z", "#2a201c") + "".join(rect(a, 726, 28, 36, "#4a3628", 6) for a in (90, 260, 430))
    b += person(330, 866, 1.05, 1, coat=FLANNEL, legs="#c9c0ac", hair="#2c1d14")
    return b


def p02_suitcases():
    b = vgrad(0, 0, W, 520, "#7fb0d0", "#d8e6e4", "#f4e6c4") + clouds(11, 12, 30, 200, cols=("#f6f2e8", "#e8e6e0"))
    b += rect(60, 200, 700, 260, "#2a2d36") + rect(60, 370, 760, 110, "#7a2f28") + "".join(circ(a, 420, 13, "#e8dcc0") for a in range(120, 760, 72))
    b += rect(150, 150, 440, 60, "#e9e4d6") + rect(240, 40, 80, 120, "#8a3a2a") + rect(400, 56, 80, 104, "#8a3a2a") + rect(240, 40, 80, 24, INK) + rect(400, 56, 80, 24, INK)
    b += sea(470, 7, ("#4f86a0", "#2d5670"))
    b += rect(0, 620, W, 280, "#b39a78") + "".join(line(a, 620, a - 190, 900, "#8c755a", 4) for a in range(0, 2000, 130)) + line(0, 620, W, 620, "#6a5844", 10)
    b += path("M560 500 L720 630 L760 610 L610 492 Z", "#5a4332")
    for x, y, w, h, c in ((900, 700, 230, 130, "#7a4a2c"), (1090, 752, 190, 90, "#5a3a26"), (860, 790, 200, 66, "#8a5a34")):
        b += rect(x, y, w, h, c, 14) + line(x + w * .25, y, x + w * .25, y + h, "#c79a4a", 9) + line(x + w * .75, y, x + w * .75, y + h, "#c79a4a", 9)
    b += person(995, 800, 1.45, -1, dress="#2f5c9e", top="#f4f0e4", hair="#2a1a12", hat="cambric", sit=True, arm="front")
    b += person(1330, 830, 1.2, -1, coat="#4a5a3c", hat="cap", arm="out") + person(1470, 800, 1.1, -1, coat="#7a5a40", arm="front")
    b += person(330, 790, 1.05, 1, coat="#8a2f2a", hat="cap")
    return b


def p03_cards():
    b = rect(0, 0, W, H, "#3a2a26") + rect(0, 0, W, 660, "#4f3a32") + "".join(line(a, 0, a, 660, "#453229", 16) for a in range(40, W, 110))
    b += window(1120, 90, 300, 390, vgrad(1120, 90, 300, 390, "#0b1330", "#2a3a60") + stars(2, 40, 420) + gables(1110, 1440, 480, 8, ("#141c34",), .25, 40, 110), curtain="#6a2630")
    b += floor(660) + lamp(800, 560, 1.5)
    b += person(430, 800, 1.55, 1, coat=FLANNEL, legs="#c9c0ac", hair="#2c1d14", sit=True, arm="front")
    b += person(1180, 800, 1.55, -1, coat="#2f3d55", hair="#7a6a58", sit=True, arm="front", beard="#8a7a68")
    b += person(800, 640, 1.45, -1, coat="#4a3a2a", hair="#a89a80", sit=True)
    b += ell(805, 660, 420, 62, "#2f5a44") + path("M385 660 L400 724 Q805 800 1210 724 L1225 660 Q805 760 385 660 Z", "#244636") + line(805, 750, 805, 880, "#2a1a10", 40)
    b += lamp(800, 650, 1.15, halo=False)
    for x, y, a in ((620, 668, -18), (652, 672, 4), (688, 668, 24), (920, 690, -8), (975, 660, 30), (700, 708, 70)):
        b += f'<g transform="translate({x} {y}) rotate({a})"><rect x="-17" y="-25" width="34" height="50" rx="4" fill="#f4efe0"/><path d="M0 -9 L8 1 L0 11 L-8 1 Z" fill="#a8252a"/></g>'
    return b


def p04_stern():
    b = vgrad(0, 0, W, H, "#070d22", "#172a4e", "#24406a") + stars(14, 150, 420) + moon(1330, 170, 56)
    b += sea(640, 21, ("#1c3356", "#070d1e"), glint="#8fb0d8")
    b += line(520, 0, 520, 330, "#140c0a", 22) + line(330, 110, 720, 110, "#140c0a", 9) + line(360, 230, 690, 230, "#140c0a", 7) + line(520, 30, 1010, 330, "#2e2118", 3) + line(520, 0, 80, 360, "#2e2118", 3)
    b += path("M80 320 L1010 330 C1040 500 960 640 860 720 L200 730 C130 640 90 470 80 320 Z", "#1d1210") + path("M80 320 L1010 330 L1006 372 L86 362 Z", "#3a2418")
    b += "".join(line(a, 278, a, 322, "#3a2418", 9) for a in range(100, 1010, 60)) + line(80, 278, 1010, 286, "#5a3a22", 14)
    b += path("M170 470 Q540 420 920 478", "none", GOLD, 4) + path("M200 580 Q540 540 880 590", "none", GOLD, 4)
    r = R(9)
    x = 230
    while x < 860:          # gilt lettering, seen as ornament: the same plate serves both editions
        yy = 520 - 16 * math.sin((x - 230) / 630 * math.pi)
        b += path(f"M{x} {yy+22} C{x+4} {yy-30} {x+26} {yy-28} {x+18} {yy} C{x+10} {yy+24} {x+32} {yy+28} {x+36} {yy+8}", "none", "#e8c77a", 6)
        x += r.choice((38, 40, 44, 62))
    b += glow(150, 250, 190, "#ffc06a", .8) + rect(136, 232, 30, 40, "#ffe0a0", 8) + rect(132, 224, 38, 10, "#7a5a26")
    b += path("M960 640 C1100 700 1220 724 1360 730", "none", "#8a7a60", 9)
    b += path("M0 900 L900 900 L900 880 L0 880 Z", "#2a201c") + rect(1150, 730, 450, 170, "#2a201c") + rect(1330, 694, 40, 44, "#4a3628", 8)
    b += person(1240, 736, 1.25, -1, coat=FLANNEL, legs="#c9c0ac", hair="#2c1d14", arm="out")
    b += "".join(line(540 - r.uniform(40, 380), y, 540 + r.uniform(40, 380), y, "#c79a4a", 5, op(f"{r.uniform(.2, .5):.2f}")) for y in range(750, 880, 30))
    return b


def p05_violin():
    b = rect(0, 0, W, H, "#3c2618") + "".join(line(a, 0, a, H, "#2e1c11", 6) for a in range(0, W, 120))
    for cx in (260, 1340):
        b += circ(cx, 250, 112, "#b4883c") + circ(cx, 250, 92, "#46708a") + path(f"M{cx-92} 262 Q{cx} 236 {cx+92} 262 L{cx+80} 300 Q{cx} 352 {cx-80} 300 Z", "#2b4c66")
    b += rect(520, 90, 560, 16, "#5a3a1c") + rect(600, 40, 90, 52, "#7a2f28") + rect(700, 50, 40, 42, "#2f4a5a") + ell(960, 66, 50, 24, "#c9b58a")
    b += floor(730) + lamp(560, 590, 1.3) + table(560, 830, 2.3, "#7a5a3a", 260)
    b += rect(440, 566, 46, 66, "#2f5a44", 8) + rect(454, 538, 18, 34, "#2f5a44") + rect(650, 604, 40, 40, "#cfdbe0", 6, op(.8))
    b += person(960, 860, 2.5, -1, coat="#f0ead8", legs="#e4ddc8", hair="#1d1410", arm="front")
    v = path("M-10 -16 C-60 -44 -96 -26 -80 0 C-96 26 -60 46 -10 18 C10 30 40 36 58 18 C46 2 46 -4 60 -20 C40 -36 10 -30 -10 -16 Z", "#9a4f1e") + line(-30, 0, -170, -6, INK, 12) + circ(-176, -6, 10, "#7a3a18") + line(-160, -8, 40, 2, "#f4efe0", 2)
    b += f'<g transform="translate(838 372) rotate(18) scale(1.15)">{v}</g>' + line(720, 250, 930, 510, "#e8dcc0", 6) + line(720, 250, 934, 500, "#3a2418", 3)
    b += path("M945 345 L880 420 L760 366", "none", "#d8d0bd", 34) + circ(752, 364, 24, SKIN)
    b += person(1360, 880, 1.7, -1, coat=FLANNEL, legs="#c9c0ac", hair="#2c1d14", sit=True)
    return b


def p06_frezi():
    b = vgrad(0, 0, W, 470, "#050a1c", "#13264a", "#2f4e7a") + stars(31, 170, 430) + moon(1140, 150, 62)
    b += sea(455, 33, ("#2a4a74", "#050b1c"), glint="#bcd4f4", n=170)
    r = R(34)
    b += "".join(line(1140 - r.uniform(10, 90) - (y - 470) * .2, y, 1140 + r.uniform(10, 90) + (y - 470) * .2, y, "#e8f0ff", 5, op(f"{r.uniform(.25, .65):.2f}")) for y in range(478, 900, 24))
    b += ship(210, 520, .62, sails="#8f97ab", lantern=True)
    boat_ = path("M-190 -52 C-150 14 130 14 205 -66 C120 -44 -90 -40 -190 -52 Z", "#4a2f20") + path("M-180 -46 C-90 -34 110 -36 190 -58", "none", "#8a6a48", 7)
    b += person(410, 790, 1.35, 1, coat=FLANNEL, hair="#2c1d14", sit=True, arm="out") + g(boat_, 450, 810, 1.35)
    b += glow(505, 750, 180, "#ffc06a", .75) + rect(490, 728, 30, 40, "#ffe0a0", 7)
    # Frezi Grant, running on the waves
    f = path("M-18 -190 C10 -200 30 -186 34 -160 C60 -100 30 -60 -20 -44 C-70 -30 -120 -46 -170 -30 C-120 -80 -70 -110 -40 -186 Z", IVORY)
    f += path("M-10 -60 C10 -40 34 -34 52 -10", "none", SKIN, 15) + path("M-34 -58 C-60 -40 -84 -44 -108 -62", "none", SKIN, 15)
    f += path("M-22 -240 C-4 -256 26 -250 30 -228 L36 -168 C10 -178 -14 -176 -30 -164 Z", IVORY)
    f += path("M6 -232 C40 -214 62 -230 86 -252", "none", SKIN, 12) + path("M-14 -228 C-46 -210 -68 -220 -92 -206", "none", SKIN, 12)
    f += path("M0 -292 C-40 -296 -52 -262 -96 -250 C-70 -244 -30 -250 -6 -252 Z", "#120c0a") + circ(10, -272, 23, SKIN) + path("M-13 -270 C-18 -308 34 -308 34 -282 C18 -288 2 -282 -2 -262 Z", "#120c0a")
    f += "".join(circ(a, c, 3.6, "#ffffff") for a, c in ((-8, -293), (2, -298), (13, -299))) + circ(20, -275, 2.6, INK) + path("M18 -262 q6 3 11 -2", "none", "#a0503e", 3)
    f += "".join(path(f"M{a} {c} q14 5 30 -4", "none", "#d8cfb4", 3) for a, c in ((-120, -52), (-80, -76), (-50, -110), (-30, -150)))
    b += glow(1050, 560, 260, "#dbe8ff", .55) + g(f, 1040, 730, 1.35)
    b += "".join(path(f"M{x} {y} q34 -16 76 0", "none", "#eef6ff", 4, op(.8)) for x, y in ((1070, 726), (880, 700), (760, 720), (640, 744)))
    for x, y in ((820, 790), (1270, 770), (1360, 860)):
        b += path(f"M{x} {y} q26 -8 34 -52 q14 36 40 52 Z", "#03060f")
    return b


def p07_diver():
    b = vgrad(0, 0, W, 560, "#35558a", "#c88a8a", "#f8cf92") + glow(330, 530, 520, "#ffe0a0", .85) + circ(330, 556, 66, "#fff0c4") + clouds(41, 12, 40, 220, cols=("#e8a890", "#b88aa0", "#f4c9a0"))
    b += sea(550, 43, ("#7a8aa8", "#1d3a5c"), glint="#ffe6b8", n=190)
    # the Diver's own mast, mainsail and rigging, seen from her deck
    b += line(760, -20, 760, 800, "#2e2118", 30) + line(760, 610, 1420, 570, "#2e2118", 18)
    b += path("M778 30 C1010 200 1230 380 1400 560 Q1090 540 778 596 Z", "#efe6d2") + path("M778 30 C900 220 950 400 930 562", "none", "#d8ccb0", 6)
    b += path("M742 60 C640 260 520 420 430 540 Q600 520 742 560 Z", "#d8ccb0", e=op(.95))
    b += line(760, -20, 1590, 720, "#2e2118", 4) + line(760, -20, 40, 720, "#2e2118", 4)
    b += rect(0, 790, W, 110, "#6a4a30") + "".join(line(a, 790, a - 60, 900, "#4e3522", 4) for a in range(60, W + 80, 120)) + rect(0, 764, W, 30, "#4a3020")
    b += "".join(line(a, 710, a, 770, "#4a3020", 16) for a in range(40, W, 190)) + line(0, 708, W, 708, "#5a3a24", 20)
    b += ell(1330, 858, 90, 30, "#c9a45c") + ell(1330, 848, 62, 20, "#6a4a30") + ell(1330, 844, 30, 10, "#c9a45c")
    b += person(1180, 884, 1.4, 1, dress="#c4573f", top="#efe6d2", hair="#6a3a1c", long_hair=True, arm="front")
    b += path("M1152 512 C1160 478 1212 478 1216 508 C1196 500 1176 504 1160 524 Z", "#f4efe4")
    b += person(300, 884, 1.4, 1, coat=FLANNEL, legs="#c9c0ac", hair="#2c1d14")
    return b


def p08_gelgyu():
    b = vgrad(0, 0, W, 560, "#0a0f2a", "#2c2a58", "#c07a48") + stars(51, 130, 300) + glow(800, 520, 800, "#ffcf6a", .75)
    b += path("M-20 560 L-20 380 C300 330 520 400 700 450 C900 400 1200 260 1620 330 L1620 560 Z", "#1a1a36")
    b += gables(-30, 1640, 560, 53, ("#241e38", "#2c2442", "#1d1a32"), .65, 40, 170)
    r = R(54)
    for cx, cy, rad, col in ((330, 170, 110, "#ff8a6a"), (1190, 130, 130, "#8ae0b0"), (870, 210, 80, "#ffd86a")):
        b += glow(cx, cy, rad * 1.5, col, .5)
        for k in range(18):
            a = k * math.pi / 9
            b += line(cx + math.cos(a) * rad * .25, cy + math.sin(a) * rad * .25, cx + math.cos(a) * rad, cy + math.sin(a) * rad, col, 3) + circ(cx + math.cos(a) * rad * 1.08, cy + math.sin(a) * rad * 1.08, 5, col)
    for x0, y0, x1, y1 in ((0, 390, 520, 450), (520, 450, 1080, 370), (1080, 370, 1600, 440)):
        b += path(f"M{x0} {y0} Q{(x0+x1)/2} {max(y0,y1)+70} {x1} {y1}", "none", "#c79a4a", 2)
        for k in range(1, 14):
            t = k / 14
            x = (1-t)**2*x0 + 2*(1-t)*t*(x0+x1)/2 + t*t*x1
            y = (1-t)**2*y0 + 2*(1-t)*t*(max(y0, y1)+70) + t*t*y1
            b += circ(x, y + 8, 8, r.choice(("#ff7a5a", "#ffe07a", "#8ad0ff", "#9ae88a", "#ffd0f0")))
    b += sea(556, 55, ("#5a3c48", "#0c1230"), glint="#ffd890", n=120)
    for x in range(40, W, 44):
        b += line(x, 566 + r.uniform(0, 20), x + r.uniform(-3, 3), 600 + r.uniform(20, 210), r.choice(("#ffd07a", "#ff9a6a", "#ffe6a8", "#8ad0c0")), 8, op(f"{r.uniform(.18, .48):.2f}"))
    for x, y, s in ((300, 700, 1.0), (1290, 660, .75), (850, 640, .5)):
        b += g(path("M-130 -24 C-90 24 90 24 140 -34 C70 -18 -60 -16 -130 -24 Z", "#120c14") + "".join(person(a, -18, .33, 1, coat="#1a1220", legs="#1a1220") for a in (-60, 0, 58))
               + line(110, -28, 110, -96, "#120c14", 5) + glow(110, -96, 60, "#ffc06a", .8) + circ(110, -96, 10, "#ffe0a0"), x, y, s)
    b += path("M0 900 L0 790 C240 780 420 820 560 900 Z", "#140e14") + path("M560 900 L590 870 L1600 850 L1600 900 Z", "#140e14")
    return b


def p09_statue():
    b = vgrad(0, 0, W, H, "#0d1230", "#2a2450", "#7a4a50") + stars(61, 90, 260) + gables(-30, 520, 640, 63, ("#2a2240", "#332846"), .6, 180, 380) + gables(1090, 1640, 640, 64, ("#2a2240", "#332846"), .6, 180, 380)
    b += glow(800, 330, 520, "#ffe6b0", .6) + rect(0, 640, W, 260, "#3a2c34")
    b += path("M700 800 L722 500 L878 500 L900 800 Z", "#b9b2a6") + rect(694, 480, 212, 30, "#d8d2c4") + rect(676, 786, 248, 34, "#d8d2c4")
    b += "".join(path(f"M{a} 560 q22 -20 44 0 q22 20 44 0", "none", "#8f897e", 7) for a in (740,)) + path("M730 620 q35 -30 70 0 q35 30 70 0", "none", "#8f897e", 7)
    M, S = "#efeade", "#cfc8b8"
    f = path("M-20 -188 C10 -198 28 -184 30 -160 C44 -100 20 -56 -14 -22 C-56 -30 -96 -16 -130 -30 C-90 -70 -52 -110 -36 -184 Z", M)
    f += path("M0 -56 L12 -2", "none", M, 16) + path("M-24 -50 C-40 -30 -66 -30 -84 -46", "none", M, 15)
    f += path("M-24 -236 C-4 -252 24 -246 28 -224 L32 -170 C10 -180 -16 -176 -32 -166 Z", M)
    f += path("M10 -230 C40 -236 62 -262 80 -296", "none", M, 13) + path("M-14 -228 C-42 -224 -66 -246 -80 -268", "none", M, 13) + circ(82, -300, 8, M) + circ(-82, -270, 8, M)
    f += circ(6, -272, 23, M) + path("M-18 -266 C-24 -306 30 -306 30 -282 C14 -288 0 -278 -10 -258 C-30 -250 -50 -256 -66 -246 C-44 -268 -34 -284 -18 -266 Z", S) + path("M14 -276 l9 -1 M14 -260 q6 3 11 -2", "none", "#8a8276", 3)
    f += "".join(path(f"M{a} {c} C{a+10} {c+40} {a-10} {c+60} {a-26} {c+84}", "none", S, 4) for a, c in ((8, -156), (-14, -150), (-34, -130)))
    b += g(f, 812, 484, 1.12)
    r = R(65)
    b += "".join(circ(r.uniform(640, 960), r.uniform(790, 850), r.uniform(9, 18), r.choice(("#f4f0e8", "#d8506a", "#f0a0b0", "#f7d070"))) for _ in range(90))
    cols = ("#8a2f36", "#2f4a78", "#3c6a4a", "#b07a2a", "#5a3a6a", "#c9b9a0")
    for i in range(34):
        x = r.uniform(0, W)
        if 560 < x < 1040:
            continue
        y = r.uniform(820, 935)
        b += person(x, y, r.uniform(.75, .95), 1 if x < 800 else -1, coat=r.choice(cols), legs="#1c1620", hair=r.choice(("#1d1410", "#6a3a1c", "#a89a80")), arm=r.choice(("down", "up", "front", "up")))
    b += "".join(circ(r.uniform(0, W), r.uniform(60, 880), r.uniform(3, 7), r.choice(("#ff7a5a", "#ffe07a", "#8ad0ff", "#9ae88a", "#ffd0f0")), op(.85)) for _ in range(170))
    return b


def p10_stair():
    b = vgrad(0, 0, W, 520, "#86b6d6", "#cfe2e6", "#f2ead2") + rect(280, 40, 1040, 780, "#e6dfcc") + path("M260 40 L800 -40 L1340 40 L1340 74 L260 74 Z", "#8a4a34")
    for y in (140, 390):
        for x in (370, 560, 1060):
            b += rect(x, y, 110, 150, "#4a5a66") + line(x + 55, y, x + 55, y + 150, "#d8cdb2", 7) + rect(x - 8, y + 150, 126, 14, "#b9ab8e")
    b += rect(800, 200, 150, 190, "#1d1a1e") + poly([(800, 200), (750, 218), (750, 400), (800, 390)], "#6a7a86") + poly([(950, 200), (1000, 218), (1000, 400), (950, 390)], "#6a7a86") + rect(786, 390, 180, 16, "#b9ab8e")
    b += path("M340 780 L760 470 L1080 470 L1320 290", "none", "#5a4332", 26) + "".join(line(x, y, x, y - 76, "#3a2a1e", 7) for x, y in ((420, 722), (520, 648), (620, 573), (720, 500), (840, 470), (980, 470), (1080, 470), (1180, 396), (1280, 320)))
    b += path("M340 704 L760 394 L1080 394 L1320 214", "none", "#3a2a1e", 9)
    b += person(930, 460, .88, -1, dress="#e9e2d0", top="#e9e2d0", hair="#2a1a12", hat="cambric", arm="out")
    b += "".join(line(905 + a, 335, 915 + a * 1.6, 455, "#7a8aa8", 4, op(.8)) for a in (-22, 0, 22))
    b += rect(0, 810, W, 90, "#a89478") + rect(1340, 560, 260, 260, "#8a7a68") + rect(1390, 620, 150, 200, "#3a2a1e")
    b += rect(70, 660, 150, 150, "#7a5a36", 8) + line(70, 660, 220, 810, "#5a4028", 9) + rect(150, 590, 110, 76, "#8a6a42", 6)
    b += person(1180, 872, 1.15, -1, coat="#5a5248", legs="#3a362f", arm="up") + person(200, 884, 1.15, 1, dress="#7a3a32", top="#cdbb9a", hair="#8a5a2a", arm="up")
    return b


def p11_deck():
    b = vgrad(0, 0, W, 520, "#070c22", "#1c2450", "#6a4060") + stars(71, 110, 300) + glow(1250, 480, 520, "#ffc06a", .7)
    b += gables(880, 1640, 505, 73, ("#1b1832", "#241d3a"), .7, 20, 100) + sea(500, 75, ("#3a2c4c", "#070b1c"), glint="#ffd090", n=130)
    b += line(420, 0, 420, 700, "#24160e", 30) + line(120, 120, 720, 120, "#24160e", 13) + line(160, 300, 680, 300, "#24160e", 10)
    b += "".join(line(420, 30, x, 700, "#3a2a1e", 4) for x in (60, 170, 690, 800)) + path("M135 128 q70 40 140 4 q70 40 140 4 q70 40 140 4 q60 36 150 -8 L700 120 L135 120 Z", "#8f8a7c")
    b += rect(0, 700, W, 200, "#4a3020") + "".join(line(800 + (x - 800) * .5, 700, x, 900, "#2e1d14", 4) for x in range(-500, 2200, 140))
    b += "".join(line(a, 600, a, 706, "#3a2418", 14) for a in range(20, W, 110)) + line(0, 598, W, 598, "#6a4428", 22)
    b += glow(880, 560, 420, "#ffc06a", .75) + rect(862, 700, 46, 60, "#ffe0a0", 8) + rect(856, 690, 58, 14, "#7a5a26") + rect(856, 758, 58, 12, "#7a5a26")
    b += person(720, 860, 1.45, 1, dress="#2f5c9e", top="#e9e2d0", hair="#2a1a12", hat="cambric")
    b += person(1080, 860, 1.5, -1, coat=FLANNEL, legs="#c9c0ac", hair="#2c1d14")
    b += person(1420, 850, 1.3, -1, coat="#2f3d55", hair="#6a3a1c")
    return b


def p12_caravel():
    b = rect(0, 0, W, H, "#b98f6a") + "".join(line(0, y, W, y, "#a67e5c", 4) for y in range(30, H, 46)) + rect(0, 800, W, 100, "#8a7a68")
    b += rect(390, 80, 920, 650, "#2f4a48") + rect(430, 190, 840, 500, "#1f2a30") + glow(850, 430, 460, "#ffd99a", .7) + rect(360, 690, 980, 50, "#5a3a22")
    b += rect(430, 110, 840, 60, "#3a5a56") + "".join(circ(a, 140, 8, GOLD) for a in range(480, 1240, 70))
    c = line(-90, -120, -90, -350, "#3a2a1e", 8) + line(40, -110, 40, -390, "#3a2a1e", 9) + line(160, -130, 210, -300, "#3a2a1e", 7)
    for mx, y0, wd, ht in ((-90, -330, 130, 120), (40, -370, 190, 180)):
        c += path(f"M{mx-wd/2} {y0} L{mx+wd/2} {y0} C{mx+wd/2+40} {y0+ht*.5} {mx+wd/2+20} {y0+ht*.8} {mx+wd/2} {y0+ht} Q{mx} {y0+ht-24} {mx-wd/2} {y0+ht} C{mx-wd/2+28} {y0+ht*.5} {mx-wd/2+28} {y0+ht*.3} {mx-wd/2} {y0} Z", "#f2e8cc")
        c += line(mx, y0 + 24, mx, y0 + ht - 30, "#a8252a", 14) + line(mx - 32, y0 + ht * .42, mx + 32, y0 + ht * .42, "#a8252a", 14)
    c += path("M160 -130 L225 -296 L250 -150 Z", "#e6dcc0") + path("M40 -390 l52 12 l-52 14 z M-90 -350 l44 10 l-44 12 z", "#a8252a")
    c += path("M-230 -180 L-150 -176 L-140 -110 L130 -104 L150 -140 L250 -150 C220 -60 180 -20 130 -10 L-140 -10 C-190 -40 -220 -100 -230 -180 Z", "#8a4f24") + path("M-205 -90 L195 -90", "none", GOLD, 9) + path("M-175 -50 L160 -50", "none", "#5a3218", 7)
    c += "".join(circ(a, -68, 9, "#3a2414") for a in (-110, -50, 10, 70)) + path("M-100 -10 L-130 26 L120 26 L90 -10 Z", "#3a2414")
    b += g(c, 845, 660, 1.08)
    b += line(850, 190, 850, 690, "#2f4a48", 10, op(.5)) + path("M460 660 L640 220 M560 670 L690 350", "none", "#ffffff", 10, op(.12))
    b += person(250, 870, 1.75, 1, coat=FLANNEL, legs="#c9c0ac", hair="#2c1d14")
    b += person(120, 880, 1.65, 1, dress="#2f5c9e", top="#2f5c9e", hair="#6a3a1c", arm="up")
    b += path("M62 436 C62 390 140 384 160 432 Z", "#6a3a24") + line(70, 428, 156, 424, "#7ab0e0", 9)
    d = ell(0, -80, 100, 50, "#7a5a3a") + "".join(line(a, -70, a + c_, 0, "#6a4c30", 22) for a, c_ in ((-70, -4), (-40, 4), (50, -2), (76, 4))) + circ(96, -140, 42, "#7a5a3a") + ell(134, -128, 30, 20, "#8a6a46") + circ(158, -132, 8, INK) + circ(108, -154, 5, INK)
    d += path("M70 -176 C40 -164 44 -116 62 -108 C76 -126 86 -150 70 -176 Z", "#4a3420") + path("M-96 -96 C-140 -120 -140 -170 -118 -190", "none", "#7a5a3a", 18)
    b += g(d, 1400, 862, 1.15, -1)
    b += path("M880 838 L1010 838 L990 896 L900 896 Z", "#b08a50") + path("M886 838 C900 786 990 786 1004 838", "none", "#8a6a3a", 9)
    return b


def p13_house():
    b = vgrad(0, 0, W, 560, "#14203f", "#5a4a70", "#e8a070") + stars(81, 80, 220) + sea(500, 83, ("#8a6a7c", "#2a3050"), h=640, glint="#ffd8a8", n=60)
    b += hill(620, "#24342a", 85) + poplar(150, 700, 1.25, 86) + poplar(280, 690, 1.0, 87) + poplar(1470, 700, 1.3, 88)
    b += rect(430, 430, 740, 250, "#ece4d0") + poly([(400, 434), (490, 340), (1110, 340), (1200, 434)], "#3f7058") + glow(800, 600, 430, "#ffcf7a", .55)
    for x in (500, 640, 900, 1040):
        b += rect(x, 490, 80, 130, "#ffd98a") + line(x + 40, 490, x + 40, 620, "#8a6a42", 6) + line(x, 536, x + 80, 536, "#8a6a42", 5)
    b += rect(766, 500, 68, 180, "#5a3a26", 6) + rect(430, 464, 740, 14, "#b9ab8e") + "".join(rect(a, 470, 14, 210, "#d8cfb8") for a in (444, 606, 746, 840, 990, 1142))
    b += rect(400, 680, 800, 22, "#b9ab8e") + rect(440, 702, 720, 20, "#a89a7e") + rect(0, 722, W, 178, "#1f3224")
    b += path("M720 722 L880 722 L990 900 L610 900 Z", "#8a7a60")
    b += flowers(89, 60, 560, 750, 890, 190) + flowers(90, 1040, 1540, 750, 890, 190)
    b += person(1010, 816, 1.1, -1, dress="#e8c648", top="#e8c648", hair="#6a3a1c", long_hair=True, arm="front") + "".join(line(a, 816, a - 3, 838, "#6a4020", 6) for a in range(948, 1076, 10))
    b += person(600, 820, 1.15, 1, coat=FLANNEL, legs="#c9c0ac", hair="#2c1d14")
    return b


def flowers(seed, x0, x1, y0, y1, n, cols=("#e8e27a", "#f2efe4", "#d8607a", "#8a90e0", "#e8804a")):
    r = R(seed)
    out = ""
    for _ in range(n):
        x, y = r.uniform(x0, x1), r.uniform(y0, y1)
        out += line(x, y, x + r.uniform(-4, 4), y + 24, "#3f6a36", 3) + circ(x, y, r.uniform(5, 11), r.choice(cols), op(.9))
    return out


PICTURES = {"01_harbour": p01_harbour, "02_suitcases": p02_suitcases, "03_cards": p03_cards, "04_stern": p04_stern, "05_violin": p05_violin,
            "06_frezi": p06_frezi, "07_diver": p07_diver, "08_gelgyu": p08_gelgyu, "09_statue": p09_statue, "10_stair": p10_stair,
            "11_deck": p11_deck, "12_caravel": p12_caravel, "13_house": p13_house}


def cover(lines, author, sub, size):
    """3000x3000: a girl in a lace dress running over a moonlit sea, the ship behind her."""
    b = vgrad(0, 0, 3000, 1900, "#171c3a", "#1f3562", "#5a7ab0") + stars(91, 260, 1500, 3000, 2.4) + moon(2230, 1330, 170)
    b += sea(1860, 93, ("#3c5c8a", "#141022"), 3000, 3000, "#cfe0ff", 300, 2.3)
    r = R(94)
    b += "".join(line(2230 - r.uniform(20, 160) - (y - 1900) * .2, y, 2230 + r.uniform(20, 160) + (y - 1900) * .2, y, "#eef4ff", 12, op(f"{r.uniform(.2, .6):.2f}")) for y in range(1900, 2900, 52))
    b += ship(800, 2130, 1.65, sails="#c9cde0", lantern=True)
    f = path("M-18 -190 C10 -200 30 -186 34 -160 C60 -100 30 -60 -20 -44 C-70 -30 -130 -46 -190 -26 C-130 -80 -70 -110 -40 -186 Z", IVORY)
    f += path("M-10 -60 C10 -40 34 -34 52 -8", "none", SKIN, 15) + path("M-34 -58 C-60 -40 -84 -44 -108 -66", "none", SKIN, 15)
    f += path("M-22 -240 C-4 -256 26 -250 30 -228 L36 -168 C10 -178 -14 -176 -30 -164 Z", IVORY)
    f += path("M6 -232 C40 -214 62 -230 90 -256", "none", SKIN, 12) + path("M-14 -228 C-46 -210 -68 -220 -96 -204", "none", SKIN, 12)
    f += path("M0 -292 C-44 -298 -56 -260 -110 -246 C-76 -240 -30 -250 -6 -252 Z", "#120c0a") + circ(10, -272, 23, SKIN) + path("M-13 -270 C-18 -308 34 -308 34 -282 C18 -288 2 -282 -2 -262 Z", "#120c0a")
    f += "".join(circ(a, c, 3.6, "#ffffff") for a, c in ((-8, -293), (2, -298), (13, -299))) + circ(20, -275, 2.6, INK) + path("M18 -262 q6 3 11 -2", "none", "#a0503e", 3)
    f += "".join(path(f"M{a} {c} q14 5 30 -4", "none", "#d8cfb4", 3) for a, c in ((-130, -48), (-80, -76), (-50, -110), (-30, -150)))
    b += glow(1920, 2150, 700, "#dbe8ff", .5) + g(f, 1900, 2600, 3.1)
    b += "".join(path(f"M{x} {y} q90 -42 200 0", "none", "#eef6ff", 11, op(.8)) for x, y in ((1980, 2590), (1430, 2540), (1140, 2600), (840, 2660)))
    txt = '<g font-family="Lora, Georgia, serif" text-anchor="middle">'
    txt += f'<text x="1500" y="260" font-size="96" letter-spacing="28" fill="#f0d08a">{author}</text>'
    y = 560 if len(lines) > 1 else 660
    for t in lines:
        txt += f'<text x="1500" y="{y}" font-size="{size}" font-weight="700" fill="{CREAM}">{t}</text>'
        y += int(size * 1.12)
    y += -size + 120
    txt += rect(1270, y, 460, 7, GOLD) + rect(1370, y + 32, 260, 3, GOLD) + f'<text x="1500" y="{y+150}" font-size="78" letter-spacing="16" fill="{CREAM}" opacity=".9">{sub}</text></g>'
    return svg(b + txt, 3000, 3000, vignette=False)


if __name__ == "__main__":
    os.makedirs("art", exist_ok=True)
    for name, f in PICTURES.items():
        _ids[0] = 0
        open(f"art/{name}.svg", "w", encoding="utf-8").write(svg(f()))
    for fn, a in (("cover", (("She Who Runs", "on the Waves"), "ALEXANDER GRIN", "A NOVEL · 1928", 290)), ("cover_ru", (("Бегущая", "по волнам"), "АЛЕКСАНДР ГРИН", "РОМАН · 1928", 320))):
        _ids[0] = 0
        open(f"art/{fn}.svg", "w", encoding="utf-8").write(cover(*a))
    print(len(PICTURES), "pictures + 2 covers")

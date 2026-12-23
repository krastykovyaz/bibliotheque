#!/usr/bin/env python3
"""Block 5: chapters XV (Nicholas I, the palace, the masquerade, Chernyshev, the study), XVI (the raid into Chechnya, Butler), XVII (the ruined aul)."""
import math
from hmlib import *


# ================================================================ local helpers
def hp(x, y, s, flip, dx, dy, tall=1.0):
    """World position of a point (dx, dy) given in the man's local frame (dy from the feet, negative up)."""
    return x + dx * s * flip, y + dy * s


def cocked_hat(tall=1.0, col="#1a1a22"):
    x, y = 6, -302 * tall
    return (path(f"M{x-42} {y-12} L{x-4} {y-50} L{x+40} {y-14} L{x+12} {y-4} L{x-26} {y-4} Z", col)
            + path(f"M{x-42} {y-12} Q{x} {y-34} {x+40} {y-14}", "none", "#e8e4dc", 5) + path(f"M{x-6} {y-50} Q{x+4} {y-70} {x+18} {y-62}", "none", "#f2f0ea", 6))


def coach_hat(tall=1.0, col="#2f6fb0"):
    x, y = 6, -302 * tall
    return path(f"M{x-28} {y-10} L{x-40} {y-54} L{x+2} {y-38} L{x+38} {y-56} L{x+30} {y-10} Z", col) + rect(x - 30, y - 18, 62, 12, "#2a2224", 4)


def guard_helmet(tall=1.0):
    x, y = 6, -302 * tall
    b = ell(x - 2, y - 16, 31, 26, "#cfd4dc") + rect(x - 33, y - 12, 66, 8, "#8e949e") + path(f"M{x-6} {y-40} L{x+14} {y-40} L{x+10} {y-30} L{x-2} {y-30} Z", "#8e949e")
    b += path(f"M{x-24} {y-48} L{x-10} {y-40} L{x} {y-62} L{x+10} {y-40} L{x+24} {y-48} L{x+18} {y-34} L{x-18} {y-34} Z", GOLD)
    return b


def nick_frock(x, y, s=1.0, flip=1, **k):
    """Nicholas I in a black frock coat without epaulettes."""
    return man(x, y, s, flip, **{**dict(coat="#1c1c22", trousers="#d8d4c8", hair="#b8a888", style="bald", moust="#8e7a5a", wide=1.12, tall=1.06, shirt="#f2eee4"), **k})


def nick_sash(x, y, s=1.0, flip=1, **k):
    """Nicholas in full uniform with the blue sash and orders."""
    b = nicholas(x, y, s, flip, **k)
    tall = 1.06
    sh = -262 * tall
    return b + g(path(f"M-30 {sh+8:.0f} L-16 {sh+4:.0f} L40 {-140*tall:.0f} L24 {-140*tall+10:.0f} Z", "#3a5aa8", e=op(.9)) + circ(-6, sh + 62, 7, "#e8e2d0") + circ(8, sh + 70, 6, GOLD), x, y, s, flip)


def closed_eye(x, y, s, flip, tall=1.0, sit=False):
    """Covers the eye of a man's head with a closed lid (head centre at local (6, sh-40))."""
    hip = -100 if sit else -140 * tall
    sh = hip - 122 * tall
    return g(circ(18, sh - 44, 5, SKIN) + path(f"M12 {sh-43:.0f} Q18 {sh-39:.0f} 24 {sh-43:.0f}", "none", "#5a3a2a", 2.5), x, y, s, flip)


def cherny(x, y, s=1.0, flip=1, hat=False, **k):
    b = officer(x, y, s, flip, **{**dict(coat="#2a4030", hair="#6a5646", moust="#6a5646", cap=False, wide=1.02, tall=1.0), **k})
    b += g(rect(-40, -262 + 2, 22, 10, GOLD) + rect(22, -262 + 2, 22, 10, GOLD) + circ(8, -262 + 50, 6, GOLD) + circ(-6, -262 + 62, 6, "#d8d0c0"), x, y, s, flip)
    return b + (g(cocked_hat(1.0), x, y, s, flip) if hat else "")


def crowd(seed, x0, x1, y, n, s, flip_to=None, women=.4, cols=None):
    r = R(seed)
    cols = cols or ["#2e4034", "#44505c", "#3a3a4a", "#5a3a3a", "#2a3a52", "#4a4a40"]
    out = ""
    xs = sorted(r.uniform(x0, x1) for _ in range(n))
    for i, xx in enumerate(xs):
        fl = flip_to if flip_to else r.choice([1, -1])
        if r.random() < women:
            out += woman(xx, y, s * r.uniform(.94, 1.04), fl, dress=r.choice(["#a9c0dc", "#c8a0a8", "#d8d0b8", "#8a7aa8", "#a8c0a0", "#d8b0b0", "#c05a5a"]), hair=r.choice(["#2a1c20", "#7a5636", "#c9a468", "#5a3a22"]), style="bun")
        else:
            out += man(xx, y, s * r.uniform(.96, 1.06), fl, coat=r.choice(cols), hair=r.choice(["#2a1c14", "#6a5646", "#9a9a96", "#5a3a22"]), style="short", wide=r.uniform(.92, 1.1))
    return out


def desk(x, top, w, floor, col="#3a2218", cloth="#2f5a44"):
    """A big writing desk: top surface front edge at y = top; x = centre."""
    b = rect(x - w / 2 - 12, top - 10, w + 24, 22, "#4a2c1e", 4) + rect(x - w / 2 + 6, top - 14, w - 12, 8, cloth, 2)
    b += rect(x - w / 2 + 8, top + 12, w - 16, floor - top - 12, col) + rect(x - w / 2 + 28, top + 26, w - 56, floor - top - 44, "#2a1810", 4)
    for k in range(4):
        b += rect(x - w / 2 + 40 + k * (w - 80) / 4, top + 36, (w - 80) / 4 - 14, 30, "#4a2c1e", 3) + circ(x - w / 2 + 40 + k * (w - 80) / 4 + (w - 80) / 8 - 7, top + 51, 4, GOLD)
    return b


def papers(x, y, n=3, w=70, seed=2):
    r = R(seed)
    out = ""
    for k in range(n):
        ang = r.uniform(-8, 8)
        out += f'<g transform="rotate({ang:.1f} {x+k*8} {y})">' + rect(x + k * 8 - w / 2, y - 6 - k * 2, w, 8, "#f4f1e6", 1) + "</g>"
    return out + rect(x + w * .7, y - 22, 14, 18, "#1c1c22", 3) + line(x + w * .7 + 7, y - 22, x + w * .7 + 18, y - 52, "#f2f0e8", 3)


def study_room(wall_col="#d9d2bc", curtain="#2f5a4a", win_sky=("#c6d0da", "#e6eaec"), floor_y=640, portrait=True, windows=((90, 260), (1250, 260)), sidelight=True):
    """A high room: tall windows, a portrait, two bureaus, parquet."""
    b = vgrad(0, 0, W, floor_y, wall_col, "#c8bfa4")
    b += rect(0, floor_y - 120, W, 120, "#00000014") + rect(0, floor_y - 126, W, 8, "#f2ede0") + rect(0, 0, W, 42, "#f4efe2") + rect(0, 42, W, 10, GOLD)
    for wx, ww in windows:
        b += window(wx, 110, ww, 380, win_sky, False, 3, curtain, False)
    if portrait:
        b += frame(640, 90, 320, 400, "#3a4a40") + ell(800, 230, 38, 46, "#e4b89a") + path("M730 400 C730 300 870 300 870 400 L870 470 L730 470 Z", "#2e3a2e") + rect(780, 296, 40, 90, "#c8a040") + rect(742, 322, 28, 10, GOLD) + rect(830, 322, 28, 10, GOLD)
    for bx in (360, 1040):
        b += rect(bx, 440, 190, 24, "#4a2c1e", 3) + rect(bx + 10, 464, 170, floor_y - 464, "#3a2218") + rect(bx + 24, 480, 142, 70, "#2a1810", 3) + circ(bx + 95, 515, 5, GOLD)
    b += vgrad(0, floor_y, W, H - floor_y, "#8a6a44", "#3c2a1e")
    for k in range(-8, 24):
        b += line(800 + (k * 120 - 800) * .35, floor_y, k * 120, H, "#00000030", 3)
    for k in range(1, 5):
        b += line(0, floor_y + k * k * 14, W, floor_y + k * k * 14, "#00000018", 3)
    if sidelight:
        b += glow(180, 300, 520, "#e8f0f8", .25) + glow(1380, 300, 520, "#e8f0f8", .22)
    return b


def chair_plain(x, y, s=1.0, col="#6a1f26"):
    return g(rect(-40, -90, 80, 14, col, 5) + rect(-40, -200, 14, 112, col, 5) + rect(-36, -76, 8, 76, "#2a1810") + rect(28, -76, 8, 76, "#2a1810"), x, y, s)


def goat(x, y, s=1.0, flip=1, col="#a89070", horn=True, leap=1.0):
    b = ""
    for dx, tx, ty in ((-34, -66, -34 * leap), (-20, -50, 8), (34, 66, -30 * leap), (46, 74, 6)):
        b += path(f"M{dx} -40 L{(dx+tx)/2:.0f} {-40 + (ty-40)/2:.0f} L{tx} {ty}", "none", col, 8)
    b += ell(0, -52, 52, 22, col) + ell(-6, -40, 40, 10, "#f4f0e6") + path("M-48 -56 L-60 -70 L-46 -62 Z", col)
    b += path("M40 -62 L66 -90 L84 -86 L90 -70 L74 -68 L56 -52 Z", col) + circ(78, -78, 2.5, INK)
    if horn:
        b += path("M66 -92 Q60 -112 74 -120", "none", "#4a3a2a", 4)
    b += ell(-52, -60, 8, 8, "#f4f0e6")
    return g(b, x, y, s, flip)


def dog_shaggy(x, y, s=1.0, flip=1, col="#9a9a98"):
    b = ""
    for dx in (-30, -16, 22, 36):
        b += rect(dx - 4, -34, 9, 34, col)
    b += ell(0, -48, 48, 24, col) + ell(-6, -52, 36, 14, "#b0b0ae") + path("M40 -60 L72 -64 L78 -50 L56 -40 L40 -42 Z", col) + circ(62, -56, 2.4, INK) + circ(76, -52, 3.4, INK)
    b += path("M-46 -56 C-70 -76 -52 -92 -36 -76", "none", col, 10) + path("M44 -66 L50 -82 L60 -66 Z", "#7a7a78")
    return g(b, x, y, s, flip)


def sleigh(x, y, s=1.0, flip=1, col="#2a2e3a", rug="#8a8f96"):
    b = path("M-130 -4 L112 -4 C150 -4 168 -22 160 -48", "none", "#14111a", 9) + rect(-90, -44, 8, 40, "#14111a") + rect(60, -44, 8, 40, "#14111a")
    b += path("M-112 -40 L-96 -104 L96 -100 L132 -60 L120 -38 Z", col) + path("M-112 -40 L-130 -64 L-100 -110 L-92 -104 Z", col)
    b += ell(10, -96, 82, 16, rug) + rect(-100, -76, 210, 6, "#c79a4a", 2)
    return g(b, x, y, s, flip)


def spire_city(y, col="#2a3048", lit="#ffd27a", seed=3, x0=0, x1=700):
    r = R(seed)
    b = rect(x0, y - 36, x1 - x0, 60, col)
    x = x0
    while x < x1:
        w = r.uniform(40, 90)
        h = r.uniform(30, 90)
        b += rect(x, y - 36 - h, w, h + 4, col)
        for k in range(int(w // 18)):
            for j in range(int(h // 24)):
                if r.random() < .5:
                    b += rect(x + 6 + k * 18, y - 30 - h + 6 + j * 24, 6, 9, lit)
        x += w + r.uniform(0, 12)
    # Admiralty spire, a dome and the fortress spire
    b += rect(x0 + 200, y - 230, 120, 200, col) + path(f"M{x0+246} {y-230} L{x0+260} {y-360} L{x0+274} {y-230} Z", GOLD, e=op(.9)) + circ(x0 + 260, y - 250, 6, GOLD)
    b += ell(x0 + 480, y - 120, 70, 54, col) + rect(x0 + 410, y - 120, 140, 90, col) + ell(x0 + 480, y - 176, 24, 26, "#c79a4a") + rect(x0 + 478, y - 208, 4, 24, "#c79a4a")
    return b


def sky_stars_moon(seed=5):
    return stars(seed, 70, 360)


# ================================================================ 501 the courier
def p501():
    b = sky("night") + stars(9, 80, 380)
    b += glow(300, 520, 560, "#ffb860", .35)
    b += hill(520, "#2a3250", 3, 14) + spire_city(540, "#1e2440", "#ffd27a", 4, 20, 700)
    b += vgrad(0, 520, W, 380, "#566488", "#8e9cba") + mist(540, 80, .35, 2)
    # the road: a trampled track, the dark post of a verst
    b += path("M1700 900 C1300 760 900 680 560 600 L520 604 C860 700 1180 820 1500 900 Z", "#6a7694", e=op(.7))
    for k in range(6):
        b += rect(380 + k * 44, 560 - k * 6, 5, 40 - k * 3, "#2a2a3a")
    b += rect(1450, 560, 14, 96, "#e8e6e0") + "".join(rect(1450, 566 + k * 24, 14, 12, "#2a2a3a") for k in range(3))
    # the sleigh with a pair of horses, going left toward the lights
    b += g(horse(0, 0, 1, 1, "#2c2420"), 600, 770, .88, -1) + g(horse(0, 0, 1, 1, "#3c2c24"), 690, 748, .82, -1)
    b += line(700, 640, 870, 700, "#14111a", 3) + line(780, 640, 880, 690, "#14111a", 3)
    b += man(1010, 742, 1.0, -1, coat="#5a4a3c", trousers="#2a2220", hair="#3a2a20", style="short", moust="#3a2a20", arm=[(30, 54), (62, 34)], arm2=[(24, 50), (60, 40)]) + g(fur_hat(1.0), 1010, 742, 1.0, -1)
    b += sleigh(1030, 774, 1.15, -1)
    b += rect(1010, 640, 0, 0, "#000")
    b += ell(580, 650, 30, 12, "#f4f6fa", op(.4)) + ell(560, 630, 40, 14, "#f4f6fa", op(.3)) + ell(780, 600, 18, 9, "#f4f6fa", op(.35))
    for k in range(5):
        b += ell(1180 + k * 70, 770 + k * 8, 60 + k * 14, 10, "#dce4f2", op(.35))
    b += snowfall(4, 70)
    return b


# ================================================================ 502 the palace in the frost
def p502():
    b = vgrad(0, 0, W, H, "#cdd4da", "#f0e8de")
    b += glow(1300, 190, 380, "#fff0d0", .5) + circ(1300, 190, 40, "#fff6e0", op(.8))
    # the Winter Palace façade
    wall_c, trim = "#cfd2a8", "#f6f2e6"
    b += rect(-20, 150, 1640, 430, wall_c) + rect(-20, 150, 1640, 18, trim) + rect(-20, 570, 1640, 18, "#9a9c78") + rect(-20, 190, 1640, 10, trim)
    for k in range(0, 40):
        b += rect(-20 + k * 44, 118, 18, 34, trim) + rect(-20 + k * 44, 128, 18, 10, "#c8c4b0")
    b += rect(-20, 148, 1640, 8, "#e8e2d2")
    for row, (yy, hh) in enumerate(((228, 78), (356, 92), (480, 70))):
        for k in range(0, 17):
            xx = 30 + k * 98
            lit = (k * 7 + row * 3) % 5 == 0
            b += rect(xx - 7, yy - 8, 58, hh + 14, trim, 3) + rect(xx, yy, 44, hh, "#ffd890" if lit else "#46566a") + rect(xx + 20, yy, 4, hh, trim)
            if row == 1:
                b += path(f"M{xx-10} {yy-8} L{xx+22} {yy-30} L{xx+54} {yy-8} Z", trim)
    for k in range(0, 17):
        b += rect(8 + k * 98, 200, 14, 380, "#f0ecdc", e=op(.55))
    # central porch
    b += rect(620, 380, 360, 210, "#e8e4d0") + path("M600 380 L800 296 L1000 380 Z", "#f4f0e0") + rect(716, 440, 168, 150, "#2a2230") + glow(800, 540, 190, "#ffd890", .8) + rect(724, 448, 152, 142, "#ffcf86")
    for cx in (640, 700, 900, 960):
        b += rect(cx - 12, 390, 24, 200, "#f6f2e6") + rect(cx - 18, 380, 36, 12, "#ddd8c4")
    b += rect(700, 590, 200, 20, "#cfc8b4") + rect(680, 606, 240, 20, "#bdb6a0") + rect(660, 622, 280, 20, "#aaa490")
    b += vgrad(0, 640, W, 260, "#e8ecf0", "#b8c2cc") + mist(620, 60, .5, 6)
    # lamps
    for lx in (330, 1260):
        b += rect(lx - 4, 460, 8, 190, "#1c1a22") + circ(lx, 452, 12, "#ffe6a0") + glow(lx, 452, 80, "#ffd890", .5)
    # sleighs and coachmen
    b += g(horse(0, 0, 1, 1, "#4a3a30"), 330, 780, .64, 1)
    b += sleigh(160, 786, .82, 1, "#2e3a4a")
    b += g(horse(0, 0, 1, 1, "#6a5240"), 1450, 760, .55, -1) + sleigh(1580, 766, .72, -1, "#3a2a2a")
    b += ell(520, 650, 24, 10, "#ffffff", op(.5)) + ell(500, 636, 28, 11, "#ffffff", op(.35))
    # the two coachmen, thick in their coats
    cw = dict(coat="#5a4a8a", trousers="#2a2420", hair="#6a5a46", style="short", beard=("#6a5a46", 40), wide=1.5, shirt="#8a8070")
    b += man(1060, 800, .78, 1, **{**cw, "arm": [(20, 60), (40, 100)], "arm2": [(8, 56), (34, 92)]}) + g(coach_hat(1.0), 1060, 800, .78, 1)
    b += man(1180, 800, .78, -1, **{**cw, "coat": "#3a5a7a", "beard": ("#3a2a20", 40), "arm": [(30, 40), (56, 8)], "arm2": [(8, 56), (34, 92)]}) + g(coach_hat(1.0, "#2f6fb0"), 1180, 800, .78, -1)
    # Chernyshev stepping out: grey greatcoat, fluffy beaver collar, cocked hat
    cx, cy, cs = 480, 810, 1.0
    b += cherny(cx, cy, cs, 1, coat="#6a7078", arm=[(18, 56), (30, 100)]) + g(ell(4, -258, 46, 20, "#d8d2c8") + ell(4, -246, 38, 12, "#c8c2b6"), cx, cy, cs, 1) + g(cocked_hat(1.0), cx, cy, cs, 1)
    b += g(rect(10, -210, 38, 70, "#8a2a2a", 3) + rect(10, -210, 38, 6, GOLD), cx, cy, cs, 1)
    b += snowfall(12, 40)
    return b


# ================================================================ 503 the study: Chernyshev comes in
def p503():
    b = study_room("#d9d2bc", "#2f5a4a")
    b += chair_plain(250, 700, 1.1, "#6a1f26") + chair_plain(1430, 700, 1.1, "#6a1f26")
    b += nick_frock(1080, 770, 1.12, -1, sit=True, seat="#6a1f26", arm=[(40, 34), (92, 70)], arm2=[(26, 50), (70, 78)])
    b += desk(1020, 625, 600, 790) + papers(930, 612, 3, 70, 3) + papers(1140, 614, 2, 60, 5)
    b += cherny(430, 800, 1.1, 1, arm=[(18, 60), (40, 96)], arm2=[(16, 50), (50, 60)])
    b += g(rect(20, -208, 40, 76, "#8a2a2a", 3) + rect(20, -208, 40, 6, GOLD), 430, 800, 1.1, 1)
    return b


# ================================================================ 504 the masquerade
def p504():
    b = vgrad(0, 0, W, H, "#3a2430", "#6a4a38")
    b += rect(0, 0, W, 60, "#2a1820") + rect(0, 60, W, 8, GOLD)
    for cx in (200, 800, 1400):
        b += glow(cx, 150, 360, "#ffd890", .6) + line(cx, 0, cx, 90, GOLD, 4) + path(f"M{cx-70} 110 L{cx+70} 110 L{cx+44} 150 L{cx-44} 150 Z", GOLD) + "".join(path(f"M{cx-60+k*30} 108 q0 -18 0 -22", "none", "#ffe9a0", 4) + circ(cx - 60 + k * 30, 84, 6, "#fff2b0") for k in range(5))
    # columns and gallery
    for cx in (110, 1490):
        b += rect(cx - 36, 70, 72, 600, "#e8dcc6") + rect(cx - 46, 70, 92, 20, GOLD) + rect(cx - 46, 650, 92, 20, GOLD) + "".join(rect(cx - 30 + k * 20, 90, 6, 560, "#00000012") for k in range(4))
    b += rect(0, 300, W, 20, "#2a1820") + rect(0, 320, W, 8, GOLD)
    # the box on the right: velvet curtains, a sofa, the lancer standing up and a fair woman
    b += rect(1060, 120, 420, 200, "#3a1420") + rect(1080, 140, 380, 180, "#5a2430") + path("M1050 110 L1130 110 C1110 190 1100 240 1090 320 L1050 320 Z", "#7a1c2a") + path("M1490 110 L1410 110 C1430 190 1440 240 1450 320 L1490 320 Z", "#7a1c2a") + rect(1040, 100, 460, 22, GOLD, 4)
    b += rect(1130, 250, 300, 74, "#8a2a38", 8)
    b += woman(1220, 322, .62, 1, dress="#e0b8c8", hair="#e0c070", style="bun", sit=True, arm=[(14, 50), (-6, -4)]) + g(ell(16, -296, 20, 8, "#1a1418"), 1220, 322, .62, 1)
    b += man(1350, 322, .6, -1, coat="#2a3a68", trousers="#2a2a3a", hair="#c9a468", style="short", moust="#c9a468", tilt=8) + g(path("M-20 -248 L20 -248 L14 -150 L-14 -150 Z", "#d8c040"), 1350, 322, .6, -1)
    # the dance floor
    b += vgrad(0, 640, W, 260, "#8a6446", "#3a2418") + glow(800, 700, 700, "#ffd890", .25)
    b += crowd(5, 190, 560, 690, 4, .55, 1, .55, ["#2a2a4a", "#5a2a4a", "#2e4034", "#3a3a3a"])
    b += crowd(8, 1000, 1450, 690, 4, .55, -1, .5)
    # masked guests in dominos, backs to us, far
    for k, (xx, col) in enumerate(((340, "#6a2a5a"), (470, "#2a3a6a"), (1160, "#2a6a5a"), (1300, "#7a3a2a"), (640, "#3a2a5a"))):
        b += g(path("M-30 0 C-34 -90 -24 -170 0 -190 C24 -170 34 -90 30 0 Z", col) + circ(0, -204, 20, "#e8dcc8") + rect(-14, -212, 28, 8, "#1a1418", 3), xx, 570 + (k % 2) * 40, .8)
    # Nicholas in the cavalier-guard helmet and a masked lady
    nx, ny, ns = 720, 790, 1.22
    b += nicholas(nx, ny, ns, 1, coat="#e8e4d8", trousers="#e8e4d8", arm=[(30, 54), (66, 96)], arm2=[(10, 56), (-10, 100)]) + g(guard_helmet(1.06), nx, ny, ns, 1)
    b += g(rect(-34, -250, 70, 14, "#cfd4dc") + path("M-30 -236 L34 -236 L30 -150 L-26 -150 Z", "#d8dce4", e=op(.75)), nx, ny, ns, 1)
    mx, my, ms = 910, 790, 1.12
    b += woman(mx, my, ms, -1, dress="#f6f4f2", hair="#f6f4f2", style="scarf", arm=[(-10, 56), (-46, 78)], arm2=[(0, 56), (10, 100)], tilt=-4) + g(ell(8, -292, 21, 8, "#1a1418") + circ(12, -292, 2, "#e8dcc8"), mx, my, ms, -1)
    return b


# ================================================================ 505 the embankment in the morning frost
def p505():
    b = vgrad(0, 0, W, H, "#9aa0c0", "#f4cfc0")
    b += glow(1180, 420, 420, "#ffe0b8", .7) + circ(1180, 430, 36, "#fff0d8", op(.9))
    b += rect(0, 400, W, 20, "#e0b8b8", e=op(.5))
    # the frozen river, the fortress and its spire on the far bank
    b += rect(0, 440, W, 200, "#c8d0e0") + vgrad(0, 440, W, 200, "#d4d8e8", "#eceaf0")
    b += rect(0, 420, W, 36, "#6a6a82") + "".join(rect(60 + k * 130, 400 + (k % 3) * 8, 90, 40, "#7a7a92") for k in range(12))
    b += rect(300, 340, 120, 80, "#8a8aa0") + rect(340, 270, 40, 80, "#8a8aa0") + path("M338 272 L360 140 L382 272 Z", GOLD, e=op(.85)) + path("M1100 420 L1180 380 L1260 420 Z", "#7a7a92")
    b += mist(450, 50, .45, 9)
    for k in range(5):
        b += line(100 + k * 300, 560 + k * 14, 300 + k * 300, 540 + k * 18, "#e8eaf2", 5, op(.7))
    # the granite parapet and the street
    b += rect(0, 620, W, 90, "#8a8c96") + rect(0, 610, W, 20, "#a4a6b0") + "".join(rect(40 + k * 180, 630, 120, 60, "#7a7c86") for k in range(9))
    b += vgrad(0, 710, W, 190, "#dfe3ec", "#b6bece")
    for lx in (240, 1180):
        b += rect(lx - 5, 440, 10, 230, "#1c1a22") + path(f"M{lx-16} 440 L{lx+16} 440 L{lx+10} 410 L{lx-10} 410 Z", "#2a2630") + circ(lx, 428, 5, "#ffe6a0")
    b += g(horse(0, 0, 1, 1, "#4a3a30"), 760, 676, .34, -1) + sleigh(840, 680, .42, -1)
    # the tsar in his greatcoat and cap, hands behind the back, and the tall pupil of the school of law
    b += nicholas(520, 800, 1.28, 1, coat="#6a6e76", trousers="#5a5c64", arm=[(-4, 70), (-24, 118)], arm2=[(-6, 70), (-30, 122)]) + g(forage_cap(1.06, "#4a5448", "#c8c4b8"), 520, 800, 1.28, 1)
    b += g(path("M-34 -256 C-50 -230 -52 -190 -42 -150 L40 -150 C52 -190 50 -230 36 -256 Z", "#6a6e76"), 520, 800, 1.28, 1)
    b += man(1010, 800, 1.3, -1, coat="#2e5a4a", trousers="#2a3a34", hair="#5a3a22", style="short", moust="#5a3a22", tall=1.04, wide=.95, arm=[(40, 20), (26, -52)], arm2=[(-4, 66), (8, 110)]) + g(cocked_hat(1.04), 1010, 800, 1.3, -1)
    b += g(path("M-20 -250 L26 -250 L26 -150 L-20 -150 Z", "#2e5a4a") + rect(-6, -250, 6, 100, GOLD), 1010, 800, 1.3, -1)
    b += snowfall(21, 36)
    return b


# ================================================================ 506 the report about the thieving clerks
def p506():
    b = study_room("#c9d0c4", "#6a2a34", ("#cdd6e0", "#eef0f0"), 640, True, ((60, 240), (1290, 240)))
    b += glow(1180, 300, 700, "#eef4fa", .32)
    b += desk(560, 640, 640, 800, "#3a2a22", "#3a5a4a")
    b += nick_frock(520, 790, 1.35, 1, sit=True, seat="#6a1f26", arm=[(44, 36), (96, 66)], arm2=[(24, 44), (70, 76)])
    b += papers(640, 622, 5, 90, 6) + papers(450, 624, 2, 60, 9)
    b += lamp(380, 632, .7, "#3a6a5a", False)
    b += cherny(1060, 800, 1.3, -1, arm=[(-20, 60), (-62, 56)], arm2=[(-4, 54), (-34, 40)])
    b += g(rect(-86, -216, 52, 82, "#8a2a2a", 3) + rect(-86, -216, 52, 7, GOLD), 1060, 800, 1.3, -1) if False else ""
    b += g(rect(18, -214, 56, 84, "#8a2a2a", 3) + rect(18, -214, 56, 7, GOLD), 1060, 800, 1.3, -1)
    b += chair_plain(1400, 740, 1.2, "#6a1f26")
    return b


# ================================================================ 507 the map of the Caucasus
def proj(u, v, y0=590, dy=200, w0=330, w1=520, cx=800):
    hw = w0 + v * (w1 - w0)
    return cx + (u - .5) * 2 * hw, y0 + v * dy


def p507():
    b = study_room("#d4cdb6", "#2f5a4a", ("#b8c4d0", "#dde2e6"), 640, False, ((80, 240), (1280, 240)))
    b += rect(560, 100, 480, 340, "#3a4a40", 4) + rect(574, 114, 452, 312, "#c8bfa0")
    # figures stand behind the table
    b += cherny(450, 760, 1.12, 1, arm=[(24, 60), (66, 92)], arm2=[(16, 60), (44, 90)], tilt=-5)
    b += nick_frock(1150, 760, 1.14, -1, arm=[(34, 60), (82, 110)], arm2=[(-6, 56), (-12, 100)])
    # the table and the map
    pts = [proj(0, 0), proj(1, 0), proj(1, 1), proj(0, 1)]
    b += path("M" + " L".join(f"{x:.0f} {y:.0f}" for x, y in pts) + " Z", "#e4d4a4")
    b += path("M" + " L".join(f"{x:.0f} {y+16:.0f}" for x, y in pts[2:]) + f" L{pts[1][0]+14:.0f} {pts[1][1]+20:.0f} L{pts[0][0]-14:.0f} {pts[0][1]+20:.0f}" + " Z", "#00000000")
    # seas, mountains, forests, rivers
    def poly(us, col, op_=1):
        return path("M" + " L".join(f"{proj(u, v)[0]:.0f} {proj(u, v)[1]:.0f}" for u, v in us) + " Z", col, e=op(op_))
    b += poly([(0, 0), (.22, 0), (.12, .5), (.2, 1), (0, 1)], "#9ab8cc") + poly([(.82, 0), (1, 0), (1, 1), (.9, 1), (.96, .5)], "#8aaabe")
    for k in range(9):
        u, v = .22 + k * .07, .22 + (k % 3) * .16
        x0, y0 = proj(u, v)
        b += path(f"M{x0-30:.0f} {y0+12:.0f} L{x0:.0f} {y0-20:.0f} L{x0+30:.0f} {y0+12:.0f} Z", "#8a6a44") + path(f"M{x0-8:.0f} {y0-8:.0f} L{x0:.0f} {y0-20:.0f} L{x0+8:.0f} {y0-8:.0f} Z", "#f2eee6")
    for (u, v) in ((.34, .72), (.5, .8), (.64, .66), (.44, .5), (.6, .4)):
        x0, y0 = proj(u, v)
        b += ell(x0, y0, 36, 10, "#5a7a4a", op(.8))
    b += path("M" + " ".join(f"{proj(*p)[0]:.0f} {proj(*p)[1]:.0f}" for p in [(.3, .05), (.34, .4), (.28, .7), (.36, 1)]), "none", "#6a96b8", 4)
    b += path("M" + " L".join(f"{proj(*p)[0]:.0f} {proj(*p)[1]:.0f}" for p in [(.24, .9), (.36, .8), (.46, .72), (.54, .6), (.62, .5)]), "none", "#b03a2a", 4)
    for p in [(.24, .9), (.36, .8), (.46, .72), (.54, .6)]:
        x0, y0 = proj(*p)
        b += rect(x0 - 7, y0 - 7, 14, 14, "#b03a2a")
    b += rect(pts[0][0] - 14, pts[0][1] - 4, pts[1][0] - pts[0][0] + 28, 10, "#6a4a30")
    b += path(f"M{pts[3][0]-14:.0f} {pts[3][1]-4:.0f} L{pts[2][0]+14:.0f} {pts[2][1]-4:.0f} L{pts[2][0]+14:.0f} {pts[2][1]+18:.0f} L{pts[3][0]-14:.0f} {pts[3][1]+18:.0f} Z", "#4a2c1e")
    b += hp_pointer(1150, 760, 1.14, -1)
    return b


def hp_pointer(x, y, s, flip):
    return ""


# ================================================================ 508 the tsar closes his eyes
def p508():
    b = vgrad(0, 0, W, H, "#2a3a34", "#46584c") + rect(0, 0, W, 40, "#1c2a24") + rect(0, 40, W, 8, GOLD)
    b += window(70, 100, 320, 400, ("#aebccc", "#dde4ea"), False, 3, "#6a2a34", False) + glow(230, 300, 480, "#dfe9f2", .35)
    b += rect(520, 120, 300, 400, "#c79a4a", 4) + rect(534, 134, 272, 372, "#2a3830") + ell(670, 262, 36, 44, "#e4b89a") + path("M600 460 C600 360 740 360 740 460 L740 500 L600 500 Z", "#cfc8b0") + rect(660, 360, 22, 80, "#c8a040")
    b += vgrad(0, 640, W, 260, "#6a4a30", "#2a1a14")
    b += cherny(1360, 790, 1.0, -1, arm=[(-14, 62), (-40, 66)], arm2=[(-6, 56), (-24, 100)], tilt=0)
    b += g(rect(-62, -218, 46, 72, "#8a2a2a", 3) + rect(-62, -218, 46, 6, GOLD), 1360, 790, 1.0, -1) if False else ""
    b += nick_frock(620, 880, 1.6, 1, sit=True, seat="#6a1f26", tilt=16, arm=[(44, 40), (92, 70)], arm2=[(30, 50), (64, 76)])
    b += closed_eye(620, 880, 1.6, 1, 1.06, True)
    b += desk(760, 678, 880, 900) + papers(660, 664, 3, 100, 4) + lamp(1040, 664, .8, "#c8603c", True)
    return b


# ================================================================ 509 "you think; I do not think"
def p509():
    b = study_room("#cfd6c4", "#8a2a34", ("#9aaabd", "#cfd8e0"), 640, False, ((60, 230), (700, 230), (1310, 230)), False)
    b += chair_plain(1430, 760, 1.1, "#2a3a52")
    b += nick_frock(1020, 780, 1.22, -1, arm=[(54, 30), (100, 8)], arm2=[(10, 60), (32, 108)])
    b += desk(920, 640, 640, 800) + papers(820, 626, 3, 80, 8)
    b += cherny(340, 800, 1.18, 1, tilt=8, arm=[(22, 60), (42, 96)], arm2=[(14, 56), (44, 84)])
    b += g(rect(20, -214, 40, 74, "#8a2a2a", 3) + rect(20, -214, 40, 6, GOLD), 340, 800, 1.18, 1)
    return b


# ================================================================ 510 the reception hall
def p510():
    b = vgrad(0, 0, W, 640, "#efe6d0", "#d6c8a8") + rect(0, 0, W, 50, "#f6f0e0") + rect(0, 50, W, 10, GOLD)
    for cx in (330, 800, 1270):
        b += glow(cx, 150, 300, "#ffe6a8", .7) + line(cx, 0, cx, 110, GOLD, 4) + path(f"M{cx-80} 130 L{cx+80} 130 L{cx+50} 176 L{cx-50} 176 Z", GOLD) + "".join(circ(cx - 70 + k * 35, 120, 7, "#fff4c0") for k in range(5))
    for k in range(8):
        cx = 100 + k * 200
        b += rect(cx - 28, 70, 56, 520, "#f2ecda") + rect(cx - 38, 70, 76, 18, GOLD) + rect(cx - 38, 570, 76, 20, GOLD) + "".join(rect(cx - 20 + j * 14, 88, 4, 482, "#00000010") for j in range(3))
    b += rect(0, 590, W, 60, "#a8864e") + vgrad(0, 640, W, 260, "#6a4a38", "#3a2418")
    b += rect(150, 700, 1300, 110, "#8a1c26") + rect(150, 700, 1300, 8, GOLD) + rect(150, 802, 1300, 8, GOLD)
    # the two rows of the waiting courtiers
    b += crowd(31, 70, 1530, 640, 20, .6, None, .45, ["#2e4034", "#2a3a52", "#44505c", "#5a2a2a", "#2a2a3a"])
    r = R(32)
    for k in range(14):
        xx = 60 + k * 112 + r.uniform(-12, 12)
        if k % 2:
            b += woman(xx, 700, .72, 1 if xx < 800 else -1, dress=r.choice(["#a9c0dc", "#c8a0a8", "#d8d0b8", "#8a7aa8", "#a8c0a0", "#c05a5a", "#e0c0a0"]), hair=r.choice(["#2a1c20", "#7a5636", "#c9a468"]), style="bun", tilt=r.choice([0, 6]))
        else:
            b += man(xx, 700, .72, 1 if xx < 800 else -1, coat=r.choice(["#2e4034", "#2a3a52", "#44505c", "#5a2a2a"]), hair=r.choice(["#2a1c14", "#9a9a96", "#5a3a22"]), style="short", tilt=r.choice([0, 6]))
    b += nick_sash(800, 810, 1.3, 1, arm=[(10, 70), (-6, 112)], arm2=[(-4, 70), (-34, 116)])
    return b


# ================================================================ 511 the dinner in the Pompeian Hall
def p511():
    b = vgrad(0, 0, W, 640, "#a2402c", "#8a3224") + rect(0, 0, W, 70, "#3a1a18") + rect(0, 70, W, 10, GOLD)
    for k in range(6):
        px = 40 + k * 270
        b += rect(px, 130, 190, 400, "#1c1416") + rect(px + 14, 144, 162, 372, "#2a1c1c") + path(f"M{px+95} 210 q36 24 0 70 q-36 -46 0 -70 Z", "#c8a050", e=op(.8)) + ell(px + 95, 400, 40, 14, "#c8a050", op(.5))
        b += rect(px + 190, 130, 80, 400, "#c4553a") + rect(px + 224, 100, 12, 460, GOLD, 0, op(.7))
    for cx in (360, 800, 1240):
        b += glow(cx, 190, 340, "#ffe0a0", .75) + line(cx, 0, cx, 120, GOLD, 4) + path(f"M{cx-76} 140 L{cx+76} 140 L{cx+48} 184 L{cx-48} 184 Z", GOLD) + "".join(circ(cx - 66 + k * 33, 128, 6, "#fff4c0") for k in range(5))
    b += vgrad(0, 640, W, 260, "#6a4a38", "#2a1812")
    # diners behind the long table
    ty = 700
    sit_y = 790
    b += man(240, sit_y, 1.0, 1, coat="#2a3a52", hair="#b8a888", style="bald", moust="#b8a888", wide=1.0, sit=True, seat="#7a2a2a", arm=[(40, 40), (86, 74)], arm2=[(24, 50), (64, 78)])
    b += man(480, sit_y, 1.0, -1, coat="#3a3a3a", hair="#6a5a48", style="short", moust="#6a5a48", sit=True, seat="#7a2a2a", wide=.95, arm=[(40, 40), (70, 16)], arm2=[(24, 50), (64, 78)])
    b += nick_sash(830, sit_y, 1.0, 1, sit=True, seat="#7a2a2a", arm=[(36, 44), (80, 12)], arm2=[(20, 52), (64, 82)])
    b += woman(1010, sit_y, 1.0, -1, dress="#5a4a8a", hair="#7a5a46", style="bun", sit=True, seat="#7a2a2a", tilt=6, arm=[(10, 56), (24, 98)], arm2=[(6, 56), (30, 96)])
    b += man(1250, sit_y, 1.0, -1, coat="#44505c", hair="#d8d8d0", style="bald", moust="#d8d8d0", sit=True, seat="#7a2a2a", wide=1.0, arm=[(34, 44), (74, 40)], arm2=[(24, 50), (64, 80)])
    b += man(1460, sit_y, 1.0, -1, coat="#2e4034", hair="#2a1c14", style="short", moust="#2a1c14", sit=True, seat="#7a2a2a", arm=[(40, 40), (70, 66)], arm2=[(24, 50), (64, 80)])
    b += rect(60, ty, 1480, 24, "#f4f0e4") + rect(60, ty + 24, 1480, 108, "#e8e2d2") + "".join(rect(60 + k * 70, ty + 24, 3, 108, "#00000012") for k in range(21)) + rect(60, ty + 128, 1480, 10, "#bdb6a2")
    for k in range(7):
        xx = 150 + k * 215
        b += plate(xx, ty + 8, "#b8602c" if k % 2 else "#c89048", .8) + cup(xx + 70, ty + 6, .7)
    b += candle(500, ty + 4, .8) + candle(1130, ty + 4, .8) + ell(800, ty - 6, 110, 20, "#cfd6e4") + rect(740, ty - 40, 120, 38, "#c79a4a", 4)
    return b


# ================================================================ 512 the column marches
def p512():
    b = vgrad(0, 0, W, H, "#8fb8dc", "#e0eaf0") + glow(1250, 160, 380, "#ffffff", .5)
    # the snowy range far away, black wooded hills, stubble fields
    b += mountains(430, ("#a0b0c8", "#8a9cb8", "#7488a8"), 5, True, 150)
    b += hill(470, "#2a3a34", 8, 20) + rect(0, 480, W, 20, "#2a3a34") + forest(500, 4, 26, False, 100)
    b += vgrad(0, 500, W, 400, "#c0b080", "#8a7a52")
    b += hill(560, "#a89c6e", 12, 20) + hill(640, "#98884e", 6, 24)
    b += path("M-40 640 C300 610 700 590 1100 540 L1180 540 C760 600 380 640 -40 700 Z", "#7a6a46", e=op(.7))
    # the swift clean river behind (left-bottom)
    b += path("M-40 790 C200 760 400 800 700 780 C500 840 200 860 -40 850 Z", "#9ac0d8")
    # the column on the road (tiny figures in a line), guns, skirmish chain along both flanks
    for k in range(22):
        xx = 1060 - k * 28
        yy = 548 + k * 3.2
        b += man(xx, yy, .2, 1, coat="#7a7a70", trousers="#5a5a52", hair="#6a4a2a", style="short") + rect(xx + 6, yy - 62, 2, 54, "#2a2a30")
    for k in range(4):
        b += cannon(1000 - k * 90, 560 + k * 8, .22, 1) if False else ""
    for k in range(18):
        xx = 80 + k * 80
        yy = 520 + (k % 5) * 30 + (k % 3) * 22
        b += man(xx, yy, .26, 1, coat="#9a8a6a", trousers="#6a5a44", hair="#4a3a22", style="short") + g(path("M-6 -250 L-4 -190", "none", INK, 4), xx, yy, .26, 1) + g(rect(14, -236, 4, 90, "#2a2a30"), xx, yy, .26, 1) + g(fur_hat(1.0, "#3a2e26"), xx, yy, .26, 1)
    # in the foreground: two goats bound away, soldiers laughing behind
    b += goat(520, 770, 1.15, 1, "#b09a78", True, 1.0) + goat(760, 790, .95, 1, "#a89270", True, 1.2)
    b += soldier(150, 800, .8, 1, arm=[(30, 40), (56, 60)]) + soldier(300, 820, .76, 1, arm=[(30, 20), (70, 8)])
    b += g(horse(0, 0, 1, 1, "#4a3a30"), 1400, 740, .5, -1)
    b += man(1400, 700, .6, -1, coat="#2c3650", trousers="#262a36", hair="#4a2e1a", style="short") + g(fur_hat(1.0), 1400, 700, .6, -1)
    return b


# ================================================================ 513 Butler before his company
def p513():
    b = vgrad(0, 0, W, H, "#7aa8d4", "#d8e6ee")
    b += mountains(440, ("#c0cce0", "#a0b0cc", "#8498b8"), 11, True, 140)
    b += hill(480, "#26362e", 2, 18) + forest(500, 6, 30, False, 130) + rect(0, 504, W, 30, "#26362e")
    # the Chechen horsemen come out of the forest with their banners; a puff of smoke from the ball
    b += ell(980, 420, 60, 30, "#f0eeea", op(.8)) + ell(940, 400, 40, 22, "#f0eeea", op(.6)) + ell(1020, 400, 30, 18, "#f0eeea", op(.5))
    b += path("M780 330 Q900 280 1040 380", "none", "#b8c0cc", 3, op(.5)) if False else ""
    for k in range(10):
        xx = 700 + k * 84
        yy = 530 + (k % 3) * 8
        b += g(horse(0, 0, 1, 1, "#3a2a22"), xx, yy, .2, -1) + man(xx - 6, yy - 30, .22, -1, coat="#3a3028", trousers="#2a2420", hair="#3a2a20", style="short", beard=("#2a1e16", 20)) + g(papakha(1.0, "#4a4642"), xx - 6, yy - 30, .22, -1)
        if k in (3, 6):
            b += rect(xx - 12, yy - 112, 2, 84, "#4a3a2a") + path(f"M{xx-12} {yy-112} L{xx+22} {yy-104} L{xx+20} {yy-84} L{xx-12} {yy-88} Z", "#3a9a4a" if k == 3 else "#d8d4c8")
    b += rect(1000, 460, 2, 80, "#4a3a2a") + path("M1002 460 L1070 470 L1066 510 L1002 500 Z", "#2a8a3a")
    b += vgrad(0, 540, W, 360, "#b4a678", "#7a6a46") + hill(600, "#a29268", 4, 16)
    b += path("M-40 700 C400 660 900 640 1300 600 L1360 606 C900 700 400 740 -40 800 Z", "#7a6a46", e=op(.7))
    # the company behind: soldiers in grey greatcoats marching with rifles, small
    for k in range(9):
        xx = 120 + k * 64
        yy = 690 - (k % 2) * 14
        b += soldier(xx, yy, .5, 1) + g(rect(14, -250, 5, 130, "#2a2a30"), xx, yy, .5, 1)
    # Butler, tall and bright, head thrown up, a sword over the shoulder; the old sergeant-major pointing
    b += butler(900, 800, 1.34, 1, coat="#1c1a20", hair="#c9a468", cap=False, arm=[(30, 20), (14, -40)], arm2=[(-6, 60), (14, 100)]) + g(papakha(1.0, "#5a5a5a"), 900, 800, 1.34, 1)
    b += g(path("M-30 -250 L50 -200 L74 -152", "none", "#cfd4d8", 4), 900, 800, 1.34, 1)
    b += soldier(1260, 800, 1.2, -1, hair="#9a9a96", moust="#9a9a96", arm=[(40, 20), (88, -10)], arm2=[(-4, 60), (6, 100)])
    return b


# ================================================================ 514 the burning aul and the officers' breakfast
def p514():
    b = vgrad(0, 0, W, H, "#8a9aae", "#d0cabc") + mountains(420, ("#a8b4c8", "#8a98b4", "#74829f"), 14, True, 130)
    b += hill(470, "#4a5a46", 5, 18) + vgrad(0, 480, W, 420, "#b8a878", "#7a6a46")
    b += aul(1000, 640, 1.0, False, 6, 5)
    # fires and smoke over the roofs
    for (fx, fy) in ((700, 520), (860, 470), (1000, 420), (1180, 500), (1120, 380), (1300, 460), (940, 560)):
        b += fire(fx, fy, .9) + smoke(fx, fy - 60, 7, int(fx), "#4a4644", .55)
    b += rect(0, 80, W, 380, "#5a5450", e=op(.18))
    b += ell(1000, 200, 520, 80, "#4a4644", op(.35)) + ell(780, 150, 300, 60, "#6a6460", op(.3))
    # soldiers in the village, tiny, carrying hens and hay
    for k in range(8):
        xx, yy = 800 + k * 70, 620 + (k % 3) * 20
        b += soldier(xx, yy, .26, 1 if k % 2 else -1)
    b += g(horse(0, 0, 1, 1, "#4a3a30"), 1400, 760, .4, -1)
    # foreground: the officers breakfast away from the smoke; the sergeant brings honey on a board
    b += rect(60, 780, 760, 14, "#00000024", e=op(.5))
    b += man(260, 790, 1.04, 1, coat="#1c1a20", hair="#c9a468", style="short", moust="#c9a468", sit=True, seat="#6a5038", arm=[(34, 40), (84, 64)], arm2=[(20, 50), (60, 76)]) + g(papakha(1.0, "#5a5a5a"), 260, 790, 1.04, 1)
    b += man(520, 790, 1.1, -1, coat="#44505c", hair="#8a8a86", style="short", moust="#8a8a86", wide=1.3, sit=True, seat="#6a5038", arm=[(34, 40), (66, 24)], arm2=[(20, 50), (60, 76)]) + g(papakha(1.0, "#6a6a66"), 520, 790, 1.1, -1)
    b += rect(340, 700, 130, 14, "#8a6a44") + rect(350, 714, 8, 70, "#6a5038") + rect(452, 714, 8, 70, "#6a5038")
    b += ell(390, 690, 38, 10, "#e8c860") + ell(440, 692, 24, 8, "#d8a840") + rect(414, 650, 10, 40, "#2a4a2a", 3)
    b += soldier(720, 800, 1.1, -1, hair="#9a9a96", moust="#9a9a96", arm=[(40, 50), (84, 66)], arm2=[(0, 60), (10, 104)])
    b += g(rect(-4, -144, 90, 8, "#8a6a44") + rect(10, -156, 40, 10, "#e8c860"), 720, 800, 1.1, -1) if False else ""
    return b


# ================================================================ 515 the song on the way back
def p515():
    b = vgrad(0, 0, W, H, "#7c8cc0", "#f4c8a0") + glow(1200, 360, 520, "#ffe0b0", .55)
    b += mountains(470, ("#f0c8c8", "#d4a8b8", "#a888a8"), 15, True, 160)
    b += hill(520, "#6a7a4a", 7, 20) + vgrad(0, 540, W, 360, "#a8985a", "#6a5a36")
    b += hill(620, "#8a7a46", 9, 18)
    b += path("M-40 800 C300 760 700 730 1100 690 L1160 696 C760 770 380 820 -40 880 Z", "#7a9ab4", e=op(.8))
    # the company marching home with the singers in front
    for k in range(12):
        xx = 80 + k * 56
        yy = 640 + (k % 2) * 10
        b += soldier(xx, yy, .42, 1) + g(rect(14, -250, 5, 130, "#2a2a30"), xx, yy, .42, 1)
    b += g(rect(-3, -200, 6, 200, "#4a3a2a") + path("M3 -200 L50 -190 L3 -170 Z", "#c8c4b8"), 420, 650, .42)
    # Butler and Major Petrov on horseback, the shaggy dog trotting ahead
    b += rider(520, 790, 1.12, 1, butler, "#5a3a26", coat="#1c1a20", cap=False, hair="#c9a468", arm=[(24, 50), (60, 60)]) + g(papakha(1.0, "#5a5a5a"), 520 + 0, 790, 1.12, 1) if False else ""
    b += rider(560, 800, 1.1, 1, butler, "#5a3a26", coat="#1c1a20", cap=False)
    b += rider(980, 800, 1.1, 1, officer, "#3a2a22", coat="#44505c", hair="#8a8a86", moust="#8a8a86", wide=1.5, cap=False)
    b += g(papakha(1.0, "#5a5a5a"), 560 - 6 * 1.1, 800 - 58 * 1.1, 1.1, 1) if False else ""
    b += dog_shaggy(1320, 800, 1.1, 1)
    return b


# ================================================================ 516 the ruined aul
def p516():
    b = vgrad(0, 0, W, H, "#9a9ea8", "#c8c4bc") + rect(0, 0, W, 380, "#6a6a72", e=op(.25))
    b += mountains(420, ("#9aa4b8", "#808ca4", "#6a7690"), 18, True, 120) + hill(480, "#5a6a4a", 3, 16)
    b += vgrad(0, 500, W, 400, "#a89a78", "#6a5c40")
    # the elders squatting in a ring on the square, the mosque and its minaret
    b += rect(1180, 220, 34, 270, "#cfc7b4") + path("M1174 220 L1197 166 L1220 220 Z", "#8a6a4a") + rect(1186, 270, 14, 26, "#2a2018") + sakli(1060, 520, 300, 120, "#a89a80", "#6a5a48")
    for k in range(5):
        xx = 1040 + k * 70
        b += g(path("M-26 0 C-30 -40 -20 -62 0 -66 C20 -62 30 -40 26 0 Z", ["#4a4238", "#5a4a3a", "#3a3a40", "#6a5a48", "#4a4a42"][k]) + circ(0, -78, 15, SKIN) + path("M-10 -86 Q0 -108 12 -86 Z", "#e8e6e0") + path("M-8 -70 Q2 -48 10 -70 Z", "#e0ded6"), xx, 720 + (k % 2) * 12, 1.0)
    # the burnt hut of Sado, roof fallen in, charred posts
    b += rect(60, 450, 560, 260, "#8a7c68") + path("M40 456 L120 420 L220 470 L330 440 L420 500 L520 450 L640 470 L640 500 L40 500 Z", "#3a2a22") + rect(120, 520, 90, 190, "#1c1410") + "".join(rect(250 + k * 100, 600 - k * 10, 14, 100 + k * 10, "#1c1410") for k in range(4))
    b += rect(70, 440, 540, 20, "#1c1410", e=op(.5)) + path("M360 560 L520 520 L560 700 L400 710 Z", "#2a2018", e=op(.7))
    b += smoke(210, 400, 5, 4, "#8a8680", .4)
    b += path("M0 700 L1600 720 L1600 900 L0 900 Z", "#7a6c52", e=op(.0))
    # the burnt beehives and the broken fruit trees on the right
    for k in range(4):
        b += rect(1260 + k * 70, 660 + (k % 2) * 16, 46, 50, "#2a2018", 4) + path(f"M{1254+k*70} {660+(k%2)*16} L{1283+k*70} {636+(k%2)*16} L{1312+k*70} {660+(k%2)*16} Z", "#1c1410")
    for tx in (1420, 1530):
        b += path(f"M{tx} 700 L{tx-10} 560 L{tx+14} 480 M{tx-10} 600 L{tx-60} 540", "none", "#2a2018", 10)
    # the old grandfather whittling by the wall, the mother with her head on her knees, Sado leaving with a pick and spade
    b += old_mountaineer(260, 790, 1.12, 1, sit=True, seat="#5a4a38", arm=[(34, 50), (66, 84)], arm2=[(20, 60), (52, 90)], tilt=6)
    b += g(line(60, -112, 100, -92, "#c8b890", 4), 260, 790, 1.12, 1)
    b += mountain_woman(560, 800, 1.04, 1, sit=True, tilt=22, arm=[(20, 40), (14, -34)], arm2=[(6, 56), (30, 96)])
    b += murid(820, 800, 1.08, 1, beard=("#3a2a1e", 30), coat="#4a3a2e", hatcol="#5a5448", arm=[(0, 56), (14, 24)], arm2=[(10, 58), (30, 14)])
    b += g(line(30, -330, 22, -150, "#6a4a2a", 7) + path("M12 -150 L40 -150 L34 -124 L8 -126 Z", "#6a6a70"), 820, 800, 1.08, 1)
    b += murid(960, 800, 1.0, 1, coat="#3a3028", hatcol="#4a4642", beard=("#16100c", 28))
    b += g(line(-14, -310, 4, -150, "#6a4a2a", 7) + path("M-30 -166 L16 -166 L14 -140 L-26 -142 Z", "#7a7a80"), 960, 800, 1.0, 1)
    return b


# ================================================================ the contract
SCENES = [
    ("XV", 1, "501_courier_night"), ("XV", 5, "502_palace_arrival"), ("XV", 12, "503_study_entrance"), ("XV", 14, "504_masquerade"),
    ("XV", 20, "505_embankment_morning"), ("XV", 30, "506_thieving_clerks_report"), ("XV", 42, "507_caucasus_map"), ("XV", 50, "508_tsar_closes_eyes"),
    ("XV", 67, "509_you_think_i_do_not"), ("XV", 80, "510_reception_hall"), ("XV", 85, "511_pompeian_dinner"),
    ("XVI", 1, "512_column_marches"), ("XVI", 5, "513_butler_before_company"), ("XVI", 9, "514_burning_aul_breakfast"), ("XVI", 13, "515_song_on_the_way_home"),
    ("XVII", 1, "516_ruined_aul"),
]

FUNCS = {"501_courier_night": p501, "502_palace_arrival": p502, "503_study_entrance": p503, "504_masquerade": p504, "505_embankment_morning": p505,
         "506_thieving_clerks_report": p506, "507_caucasus_map": p507, "508_tsar_closes_eyes": p508, "509_you_think_i_do_not": p509, "510_reception_hall": p510,
         "511_pompeian_dinner": p511, "512_column_marches": p512, "513_butler_before_company": p513, "514_burning_aul_breakfast": p514,
         "515_song_on_the_way_home": p515, "516_ruined_aul": p516}

ALT = {
    "501_courier_night": "A courier's sleigh with two horses races through a frozen night plain toward the lit towers of St Petersburg, snow swirling.",
    "502_palace_arrival": "In the morning frost a small sleigh stops before the long pale Winter Palace; the minister in a beaver collar steps out while coachmen chat.",
    "503_study_entrance": "In a tall palace study with a portrait on the wall, the tsar in a black frock coat sits at a huge desk as the minister enters.",
    "504_masquerade": "At a lavish masked ball under glowing chandeliers, the tall tsar in a plumed guard helmet walks with a masked lady while guests draw back.",
    "505_embankment_morning": "On the frozen Neva embankment at dawn the tsar in a grey greatcoat and cap meets a very tall law-school pupil who salutes stiffly.",
    "506_thieving_clerks_report": "The tsar sits at his desk stroking papers with large white hands while the minister reads from a red portfolio beside a bright window.",
    "507_caucasus_map": "The tsar and his minister stand over a big map of the Caucasus with mountains and a red line of advance, the minister smiling approvingly.",
    "508_tsar_closes_eyes": "Close on the tsar at his desk, eyes shut and head bowed in cold concentration, while the minister waits quietly at the edge of the room.",
    "509_you_think_i_do_not": "The tsar stands behind his desk, a finger raised in sharp reply, while the minister bows his head and avoids his gaze.",
    "510_reception_hall": "In a vast golden hall, rows of uniformed men and gowned women stand rigid as the tsar strides along a red carpet, chest out.",
    "511_pompeian_dinner": "At a long table in a red Pompeian-style hall, the tsar, the empress with her trembling head and foreign guests dine under chandeliers.",
    "512_column_marches": "A column of Russian troops crosses winter fields toward dark forested hills and snow peaks, as two startled goats leap past laughing soldiers.",
    "513_butler_before_company": "Young Butler in a black coat and papakha strides ahead of his company with head high as Chechen horsemen with banners emerge at the forest.",
    "514_burning_aul_breakfast": "Smoke and flames rise over a mountain village as soldiers move through it; officers breakfast on honey and wine on the grass nearby.",
    "515_song_on_the_way_home": "At sunset the company marches home singing across fields, the young officer and the stout major riding ahead and a shaggy dog trotting by.",
    "516_ruined_aul": "A ruined mountain village after the raid: a burnt hut, a grieving mother, an old man whittling, and fathers walking off with a pick and spade.",
}

FOCUS = {"503_study_entrance": [[.66, .62], [.28, .66], [.5, .35]], "504_masquerade": [[.52, .6], [.78, .22], [.3, .62]], "507_caucasus_map": [[.5, .7], [.72, .5], [.3, .5]],
         "508_tsar_closes_eyes": [[.4, .5], [.85, .75], [.55, .75]], "513_butler_before_company": [[.56, .55], [.62, .38], [.78, .7]], "516_ruined_aul": [[.2, .7], [.35, .8], [.52, .8]]}
FX = {"501_courier_night": "snow", "505_embankment_morning": "snow", "504_masquerade": "flicker", "511_pompeian_dinner": "flicker"}
PART_ART = {"XV": "503_study_entrance", "XVI": "513_butler_before_company", "XVII": "516_ruined_aul"}
FIGS = [
    ("504_masquerade", "The tsar at the masquerade", "Царь на маскараде"),
    ("507_caucasus_map", "The map of the Caucasus", "Карта Кавказа"),
    ("512_column_marches", "The column enters Chechnya", "Отряд идёт в Чечню"),
    ("514_burning_aul_breakfast", "The raid on the aul", "Набег на аул"),
]

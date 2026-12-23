#!/usr/bin/env python3
"""Pictures for chapters III and IV of The Enchanted Wanderer: the pigeons, the maid and the cat, the gypsy in the aspen copse, the stolen horses,
the clerk's release paper, the hiring in Nikolayev, the nursemaid with the goat, the dream by the estuary, the lady, the uhlan.
Run from the book folder:  ../pipeline/.venv/bin/python make_art_III-IV.py"""
import os
from art_common import *

# ---------------------------------------------------------------- small helpers of these two chapters
LADY_DRESS, LADY_HAIR = "#a68ab4", "#b88a52"


def mhand(x, y, s, flip, arm, tall=1.0, sit=False):
    hip = -100 if sit else -140 * tall
    sh = hip - 122 * tall
    return x + flip * s * arm[1][0], y + s * (sh + arm[1][1])


def mhead(x, y, s, flip, tall=1.0, sit=False):
    hip = -100 if sit else -140 * tall
    sh = hip - 122 * tall
    return x + flip * s * 6, y + s * (sh - 40)


def whand(x, y, s, flip, arm, sit=False):
    hip = -108 if sit else -140
    return x + flip * s * arm[1][0], y + s * (hip - 112 + arm[1][1])


def closed_eye(x, y, s, flip, tall=1.0, sit=False):
    """Covers the open eye of a man() with a lid: dozing."""
    hip = -100 if sit else -140 * tall
    sh = hip - 122 * tall
    ey = sh - 44
    return g(circ(18, ey, 4.5, SKIN) + path(f"M12 {ey:.0f} q6 4 12 0", "none", INK, 2.4), x, y, s, flip)


def pigeon(x, y, s=1.0, flip=1, col="#b89a74", wing="#977b58", fly=False):
    b = path("M-18 -18 L-50 -10 L-46 -28 Z", wing) + ell(0, -20, 26, 15, col) + circ(20, -36, 10, col)
    b += path("M28 -38 L39 -34 L28 -31 Z", "#d8a890") + circ(23, -38, 2.2, INK) + path("M13 -45 q-8 -12 3 -15 q3 7 -3 15 Z", wing)
    if fly:
        b += path("M-6 -26 C-30 -70 -10 -96 14 -100 C8 -70 10 -46 6 -26 Z", wing) + path("M0 -26 C10 -64 34 -80 50 -76 C34 -56 22 -40 10 -24 Z", col)
    else:
        b += ell(-4, -22, 18, 10, wing) + line(-2, -6, -4, 0, "#c8404c", 3) + line(6, -6, 8, 0, "#c8404c", 3)
    return g(b, x, y, s, flip)


def chick(x, y, s=1.0, flip=1):
    return g(ell(0, -10, 13, 11, "#e8c84a") + circ(9, -20, 8, "#ecd05a") + path("M14 -24 L28 -20 L14 -15 Z", "#7a6a4a") + circ(11, -22, 1.6, INK), x, y, s, flip)


def goat(x, y, s=1.0, flip=1, col="#f0ece2", bell=False, kid=False):
    b = ""
    for a, c in ((-56, -60), (-36, -34), (34, 30), (52, 56)):
        b += line(a, -70, c, -4, col if a > 0 else "#d8d2c4", 10) + rect(c - 6, -6, 12, 6, "#5a4a3a", 2)
    b += ell(0, -92, 72, 36, col) + path("M-66 -104 q-18 -18 -8 -30 q10 10 12 26 Z", col)
    if not kid:
        b += ell(-20, -60, 12, 9, "#e8b8a8")
    b += path("M50 -112 C60 -150 80 -166 100 -160 C114 -150 112 -128 96 -120 C84 -114 70 -104 62 -96 Z", col)
    b += path("M88 -162 C80 -196 60 -206 48 -204 C64 -194 72 -180 76 -160 Z", "#a89a80") + path("M78 -150 L54 -146 L70 -136 Z", "#e4ded0")
    b += circ(96, -146, 3, INK) + path("M102 -126 q-4 24 -12 30 q-4 -14 2 -28 Z", "#d8d2c4")
    if bell:
        b += path("M58 -114 Q76 -96 94 -118", "none", "#c42a30", 8) + path("M70 -104 L84 -104 L86 -88 L68 -88 Z", "#d8b040") + circ(77, -86, 3, "#8a6a20")
    return g(b, x, y, s, flip)


def baby(x, y, s=1.0, flip=1, wrap="#f2eee4"):
    """A small child held in the arms: (x, y) = middle of the bundle."""
    return g(ell(0, 0, 34, 24, wrap) + path("M-30 -6 q30 18 64 -2", "none", "#d8d2c4", 3) + circ(26, -24, 17, SKIN) + path("M14 -36 q12 -14 28 -2 q-12 -4 -26 6 Z", "#c89a5a")
             + circ(32, -26, 1.8, INK), x, y, s, flip)


def girl_in_sand(x, y, s=1.0, flip=1):
    """The little girl buried to the waist in the sand, with her little sticks and pebbles."""
    b = ell(0, 4, 70, 18, "#d8bc84") + path("M-24 0 C-26 -40 -18 -60 0 -62 C18 -60 26 -40 24 0 Z", "#e8e2d4") + path("M-20 -50 L-46 -28 L-52 -16", "none", "#e8e2d4", 11)
    b += path("M18 -50 L40 -30 L50 -20", "none", "#e8e2d4", 11) + circ(-52, -14, 7, SKIN) + circ(51, -18, 7, SKIN) + circ(2, -82, 20, SKIN) + circ(10, -86, 2, INK)
    b += path("M-18 -88 C-16 -110 22 -110 24 -90 C10 -100 -6 -98 -18 -88 Z", "#c89a5a") + line(58, -18, 74, -44, "#7a5a3a", 4) + circ(-74, 2, 7, "#8a8478") + circ(-62, 8, 5, "#a8a090")
    return g(b, x, y, s, flip)


def broom(x, y, s=1.0, rot=0):
    return f'<g transform="translate({x} {y}) rotate({rot}) scale({s})">' + line(0, 0, 0, -230, "#8a6a3a", 7) + path("M-6 -8 L6 -8 L26 70 L-26 70 Z", "#a8884a") + "".join(line(dx * .3, -4, dx, 70, "#7a5a2a", 2) for dx in (-20, -10, 0, 10, 20)) + "</g>"


def parasol(x, y, s=1.0, col="#f0d6dc"):
    """(x, y) = the hand holding it."""
    return g(line(0, 0, 0, -150, "#5a3a2a", 4) + path("M-90 -130 Q0 -210 90 -130 Q60 -140 45 -126 Q22 -144 0 -128 Q-22 -144 -45 -126 Q-60 -140 -90 -130 Z", col) + circ(0, -178, 5, "#5a3a2a"), x, y, s)


def stable_wall(x0, x1, y0, y1, col="#6a4a2e", dark="#4a321e"):
    return rect(x0, y0, x1 - x0, y1 - y0, col) + "".join(line(x, y0, x, y1, dark, 3, op(.7)) for x in range(int(x0) + 30, int(x1), 56))


def gallop_horse(x, y, s=1.0, flip=1, col="#6a3c24"):
    b = ""
    for (a, b1, c1, b2, c2) in ((-92, -150, -100, -214, -86), (-54, -112, -84, -162, -48), (52, 112, -112, 160, -84), (88, 150, -146, 198, -116)):
        b += path(f"M{a} -140 L{b1} {c1} L{b2} {c2}", "none", col, 20) + ell(b2, c2, 12, 7, INK)
    b += path("M-118 -180 C-96 -222 -40 -206 6 -204 C46 -206 64 -224 92 -256 L120 -282 L132 -306 L142 -278 L196 -228 L184 -204 L134 -226 C126 -200 126 -160 94 -136 C40 -114 -60 -114 -106 -136 Z", col)
    b += path("M-114 -186 C-170 -190 -196 -170 -230 -176", "none", INK, 18) + path("M126 -284 C108 -266 90 -250 66 -234", "none", INK, 14) + circ(148, -260, 4, INK)
    return g(b, x, y, s, flip)


def rider(hx, hy, hs, flip, who, ms, arm=None):
    """A rider sitting on gallop_horse / horse placed at (hx, hy, hs)."""
    rx, ry = hx + flip * hs * -18, hy + hs * -196 + 100 * ms
    return who(rx, ry, ms, flip, sit=True, arm=arm or [(40, 50), (80, 70)], arm2=[(30, 56), (70, 76)]), (rx, ry)


def czapka(x, y, s=1.0, flip=1, tall=1.0):
    top = -140 * tall - 122 * tall - 40 - 30
    return g(rect(-22, top - 4, 52, 16, "#1c2238") + path(f"M-12 {top-4:.0f} L-6 {top-30:.0f} L24 {top-30:.0f} L30 {top-4:.0f} Z", "#2a3a6a") + path(f"M-20 {top-30:.0f} L46 {top-30:.0f} L38 {top-44:.0f} L-12 {top-44:.0f} Z", "#c42a34")
             + path(f"M-12 {top-44:.0f} L38 {top-44:.0f}", "none", GOLD, 3) + path(f"M26 {top+12:.0f} L44 {top+16:.0f}", "none", INK, 5), x, y, s, flip)


def uhlan(x, y, s=1.0, flip=1, **k):
    """The remount officer of chapter IV: an uhlan, dark blue with red facings, the square-topped czapka, greatcoat thrown over his shoulders."""
    k.setdefault("arm", [(58, 54), (28, 112)]); k.setdefault("arm2", [(-56, 54), (-26, 110)])
    hip = -140 * 1.02
    sh = hip - 122 * 1.02
    cape = path(f"M-50 {sh-6:.0f} C-30 {sh-24:.0f} 40 {sh-24:.0f} 58 {sh-4:.0f} C100 {sh+70:.0f} 104 {hip+40:.0f} 96 {hip+80:.0f} L-96 {hip+86:.0f} C-104 {hip+30:.0f} -96 {sh+60:.0f} -50 {sh-6:.0f} Z", "#8a8e96")
    b = g(cape + path(f"M-60 {hip+40:.0f} L-140 {hip+140:.0f}", "none", "#c8c8d0", 6), x, y, s, flip)
    b += man(x, y, s, flip, coat="#24305a", trousers="#2a3a6a", hair="#4a3424", style="short", moust="#2a1c14", wide=.95, tall=1.02, shirt="#c42a34", **k)
    b += g(path(f"M-2 {sh+2:.0f} L24 {sh+2:.0f} L20 {hip-14:.0f} L2 {hip-14:.0f} Z", "#c42a34") + rect(-34, hip - 16, 72, 10, GOLD, 3)
           + path(f"M-46 {sh-4:.0f} C-20 {sh-20:.0f} 34 {sh-20:.0f} 52 {sh-2:.0f}", "none", "#6a6e76", 10), x, y, s, flip)
    return b + czapka(x, y, s, flip, 1.02)


def lady(x, y, s=1.0, flip=1, **k):
    k.setdefault("dress", LADY_DRESS)
    return woman(x, y, s, flip, hair=LADY_HAIR, style="bun", **k)


def maid(x, y, s=1.0, flip=1, **k):
    k.setdefault("dress", "#c86a7a")
    return woman(x, y, s, flip, hair="#3a2418", style="bun", collar="#f6f2ea", **k)


def official(x, y, s=1.0, flip=1, **k):
    k.setdefault("coat", "#3c4a3a")
    return man(x, y, s, flip, hair="#b08a5a", style="short", moust="#8a6a40", wide=1.55, tall=1.16, **k)


def clerk(x, y, s=1.0, flip=1, **k):
    k.setdefault("coat", "#5a5440")
    return man(x, y, s, flip, hair="#6a5a48", style="bald", moust=None, wide=.8, tall=.98, **k)


def estuary(sky=("#8ec0e0", "#e6eee4"), water=("#6aa0b8", "#4a8098"), sand=("#e2c890", "#b89a62"), far="#9aa88a"):
    b = vgrad(0, 0, W, 470, *sky) + path("M0 430 C300 410 600 420 900 412 C1200 404 1400 416 1600 410 L1600 480 L0 480 Z", far)
    b += vgrad(0, 460, W, 160, *water) + "".join(path(f"M{x} {y} q20 -6 40 0 t40 0", "none", "#eaf4f6", 3, op(.6)) for x, y in ((140, 500), (520, 540), (860, 492), (1220, 520), (1420, 580), (300, 590)))
    b += path("M0 600 C400 570 900 586 1600 560 L1600 900 L0 900 Z", sand[0]) + vgrad(0, 700, W, 200, sand[0], sand[1]) + tufts(31, 610, 680, 18, "#8a9a5a")
    return b


def clouds(seed, n, y0, y1, col="#ffffff", o=.7):
    r = R(seed)
    out = ""
    for _ in range(n):
        x, y = r.uniform(0, W), r.uniform(y0, y1)
        out += "".join(ell(x + dx, y + dy, rx, rx * .45, col, op(o)) for dx, dy, rx in ((0, 0, 90), (70, -20, 70), (-70, -10, 60), (130, 6, 50)))
    return out


def wolf_teeth(x, y, s=1.0):
    return g(path("M-24 0 Q0 18 24 0", "none", "#5a4a3a", 2) + "".join(path(f"M{dx} {abs(dx)*-.3+10:.0f} l4 14 l4 -14 Z", "#f4f0e0") for dx in (-18, -8, 2, 12)), x, y, s)


def little_cross(x, y, s=1.0, col="#d8dce4"):
    return g(path("M0 -90 Q-30 -50 -6 -10", "none", "#c8ccd4", 2) + rect(-4, -10, 8, 30, col) + rect(-12, -4, 24, 7, col), x, y, s)


# ---------------------------------------------------------------- the pictures
def pigeons_stable():
    b = stable_wall(0, W, 0, 720) + rect(0, 80, W, 34, "#3a2618") + "".join(path(f"M{x} 114 L{x+120} 0", "none", "#3a2618", 18) for x in (120, 620, 1120))
    b += rect(1170, 150, 230, 180, "#2a1a10", 4) + vgrad(1182, 162, 206, 156, "#bfe0f0", "#f4ecd0") + line(1285, 162, 1285, 318, "#2a1a10", 8) + line(1182, 236, 1388, 236, "#2a1a10", 7)
    b += path("M1182 318 L1388 318 L1160 900 L700 900 Z", "#ffe8a8", e=op(.16)) + vgrad(0, 700, W, 200, "#8a6a3a", "#3e2a18")
    # stalls with the horses
    for i, (hx, col, fl) in enumerate(((180, "#5a3420", 1), (520, "#8a5a34", -1), (840, "#3a2a24", 1))):
        b += horse(hx, 760, 1.05, fl, col) + rect(hx - 170, 560, 340, 160, "#5a3c22") + "".join(line(hx - 170, 580 + j * 34, hx + 170, 580 + j * 34, "#3e2a18", 3) for j in range(4))
        b += rect(hx - 186, 400, 22, 330, "#3e2a18") + rect(hx + 164, 400, 22, 330, "#3e2a18") + rect(hx - 120, 540, 160, 30, "#4a321e") + tufts(40 + i, 528, 540, 4, "#d8b860")
    b += tufts(41, 720, 890, 50, "#d8b860") + tufts(42, 760, 890, 30, "#b8983e")
    # the shelf with the pigeons' nest above the plank bed
    b += rect(1030, 470, 420, 60, "#5a3a26", 6) + rect(1030, 520, 420, 40, "#6a6a72", 8) + rect(1040, 560, 14, 160, "#3e2a18") + rect(1426, 560, 14, 160, "#3e2a18")
    b += rect(1100, 380, 280, 14, "#3e2a18") + ell(1240, 372, 70, 16, "#c8a050") + pigeon(1150, 378, 1.0, 1) + pigeon(1310, 378, 1.0, -1, "#f2efe8", "#dcd8d0") + chick(1236, 372, .9, 1)
    fx, fy, fs = 900, 880, 1.48
    arm = [(30, 30), (64, -20)]
    b += flyagin_young(fx, fy, fs, 1, arm=arm, arm2=[(26, 60), (52, 92)], coat="#b8a888")
    hx, hy = mhand(fx, fy, fs, 1, arm, 1.05)
    b += chick(hx + 6, hy - 6, 1.2, -1) + pigeon(hx + 96, hy + 20, 1.1, -1, fly=True)
    return b


def maid_parasol():
    b = vgrad(0, 0, W, 560, "#8ec4ea", "#e8f0e6") + glow(300, 100, 360, "#fff4c8", .45) + clouds(5, 3, 60, 200)
    b += hill(500, "#9aae7a", 7, 16) + house(260, 520, .8, wall_="#efe6d0", roof="#6a8a6a") + "".join(tree(x, 520, h, seed=10 + i) for i, (x, h) in enumerate(((40, 240), (520, 220), (620, 180))))
    b += vgrad(0, 520, W, 380, "#b8a070", "#7a6440") + tufts(12, 540, 880, 40, "#8a9a5a")
    # the stable: log wall, wide door, little window with the nailed tail
    b += rect(760, 220, 840, 520, "#7a5432") + "".join(line(760, y, 1600, y, "#5a3c22", 4) for y in range(250, 740, 34))
    b += path("M720 230 L1180 90 L1640 230 Z", "#5a4a3a") + rect(1180, 430, 260, 310, "#3a2616") + rect(1196, 446, 110, 294, "#5a3c22") + rect(1316, 446, 110, 294, "#5a3c22")
    b += rect(880, 360, 150, 120, "#2a1a10", 4) + vgrad(892, 372, 126, 96, "#3a3028", "#1e1814") + line(955, 372, 955, 468, "#2a1a10", 6)
    b += path("M940 336 C960 330 990 322 1010 300 C996 326 976 340 948 344 Z", "#f4f0ea") + circ(944, 340, 4, "#6a6a70")
    b += broom(1150, 744, 1.0, -12) + rect(760, 732, 840, 20, "#5a3c22")
    arm = [(40, 40), (90, 20)]
    b += maid(560, 880, 1.45, 1, arm=arm, arm2=[(-30, 30), (-44, -24)], tilt=-6)
    px, py = whand(560, 880, 1.45, 1, [(-30, 30), (-44, -24)])
    b += parasol(px, py, 1.25)
    b += flyagin_young(1000, 890, 1.5, -1, arm=[(30, 60), (40, 114)], arm2=[(-20, 60), (-10, 110)], coat="#b8a888")
    return b


def gypsy_copse():
    b = vgrad(0, 0, W, 640, "#0c1430", "#24345e", "#3e507a") + glow(1260, 150, 260, "#e8eef8", .45) + circ(1260, 150, 52, "#eef0f0")
    b += "".join(circ(x, y, 2, "#e8ecf4", op(.8)) for x, y in ((120, 60), (380, 140), (640, 70), (900, 120), (520, 240), (1460, 300), (60, 260)))
    b += path("M0 560 L0 470 L220 470 L300 400 L460 400 L540 470 L700 470 L700 560 Z", "#18203a") + vgrad(0, 540, W, 360, "#2a3a4a", "#121a26")
    r = R(21)
    for i in range(16):
        x = r.uniform(-20, W + 20)
        base = r.uniform(560, 640)
        if 520 < x < 1150 and base > 600:
            continue
        b += path(f"M{x-7:.0f} {base:.0f} L{x-3:.0f} {base-380:.0f} L{x+5:.0f} {base-380:.0f} L{x+9:.0f} {base:.0f} Z", "#b8c0c8", e=op(.75))
        b += "".join(ell(x + r.uniform(-70, 70), base - 380 + r.uniform(-60, 80), r.uniform(30, 60), r.uniform(20, 36), r.choice(["#2e4252", "#384e5e", "#24384a"]), op(.95)) for _ in range(6))
    # the big aspen with the bough and the cut end of the cord
    b += path("M300 900 L322 260 L352 260 L380 900 Z", "#c4ccd2") + "".join(ell(x, y, 22, 6, "#3a3e44") for x, y in ((336, 420), (346, 560), (330, 700)))
    b += path("M340 330 C440 300 600 290 760 310", "none", "#a8b0b8", 22) + "".join(ell(300 + r.uniform(-260, 520), r.uniform(120, 330), r.uniform(50, 90), r.uniform(26, 44), r.choice(["#2e4252", "#384e5e", "#24384a"])) for _ in range(24))
    b += path("M640 300 L644 372", "none", "#c8b88a", 5) + path("M644 372 l-6 10 M644 372 l6 9", "none", "#c8b88a", 3)
    b += tufts(22, 660, 890, 40, "#3a5060")
    b += flyagin_young(600, 1010, 1.45, 1, sit=True, arm=[(30, 40), (60, 20)], arm2=[(-30, 70), (-40, 120)], shirt="#e8e2d0", coat="#e8e2d0", trousers="#2a2a34")
    gx, gy, gs = 1060, 880, 1.45
    arm = [(30, 56), (70, 60)]
    b += gypsy(gx, gy, gs, -1, arm=arm, arm2=[(-10, 60), (-30, 100)])
    kx, ky = mhand(gx, gy, gs, -1, arm)
    b += path(f"M{kx-6:.0f} {ky-6:.0f} L{kx-64:.0f} {ky-22:.0f} L{kx-8:.0f} {ky+6:.0f} Z", "#d8e0ea")
    hx, hy = mhead(gx, gy, gs, -1)
    b += ell(hx - 13 * gs, hy + 15 * gs, 6 * gs, 3 * gs, "#f8f8f4")
    b += rect(0, 0, W, H, "#1a2a5a", 0, op(.18))
    return b


def horse_thieves():
    b = vgrad(0, 0, W, 520, "#5a6a98", "#d89a8a", "#f6d6a0") + glow(1350, 470, 420, "#ffe0a0", .6) + circ(1350, 470, 60, "#fff0c8", op(.9))
    b += hill(470, "#7a7a8a", 3, 14) + "".join(g(rect(-14, -60, 28, 60, "#6a6a7a") + ell(0, -66, 16, 18, "#6a6a7a") + line(0, -84, 0, -100, "#6a6a7a", 3), x, 480, s) for x, s in ((1180, .9), (1260, 1.2), (1320, .8)))
    b += vgrad(0, 480, W, 420, "#9a8a5a", "#5a4a30") + path("M0 640 C300 600 600 650 900 620 C1200 590 1400 640 1600 620 L1600 660 C1300 680 1000 650 700 690 C400 720 200 680 0 700 Z", "#8ab0c0", e=op(.8))
    b += tufts(3, 700, 890, 50, "#b8a060") + "".join(ell(x, y, rx, rx * .4, "#d8c0a0", op(.22)) for x, y, rx in ((240, 800, 90), (330, 780, 60), (140, 820, 70)))
    for hx, hy, hs, col, who, coat in ((560, 860, 1.25, "#5a3420", gypsy, "#7a2430"), (1000, 830, 1.15, "#c8b8a0", flyagin_young, "#38465a")):
        b += gallop_horse(hx, hy, hs, 1, col)
        rr, (rx, ry) = rider(hx, hy, hs, 1, who, 1.12)
        b += rr
        b += wolf_teeth(hx + hs * 120, hy - hs * 226, hs * .9)
        b += line(rx + 1.12 * 80, ry + 1.12 * (-100 - 122 * 1.05 + 70), hx + hs * 140, hy - hs * 250, "#2a1a14", 3)
    return b


def clerk_office():
    b = wall("#c8b890", "#bcab80", "#4a3020", 640) + rect(980, 110, 280, 300, "#2a1a10", 4) + vgrad(994, 124, 252, 272, "#bcd4e2", "#e8ecdc") + line(1120, 124, 1120, 396, "#2a1a10", 8) + line(994, 230, 1246, 230, "#2a1a10", 6)
    b += rect(140, 100, 330, 560, "#5a3c26", 4) + "".join(rect(160, 120 + i * 90, 290, 70, "#7a5a3a") + "".join(rect(170 + j * 22, 130 + i * 90, 16, 54, r_) for j, r_ in enumerate(("#e8e0c8", "#d8ccb0", "#c8b898", "#e8e0c8", "#b8a880", "#d8ccb0", "#e8e0c8", "#c8b898", "#d8ccb0", "#e8e0c8", "#b8a880", "#d8ccb0"))) for i in range(6))
    b += rect(1360, 160, 200, 520, "#e8e0d0") + rect(1352, 150, 216, 24, "#d8d0c0") + rect(1400, 560, 120, 80, "#3a2a24")
    b += glow(1120, 260, 520, "#fff0c0", .25)
    # the desk
    b += rect(560, 600, 560, 30, "#5a3820", 4) + rect(580, 630, 520, 150, "#4a2e1a") + rect(600, 650, 220, 110, "#5a3820") + rect(860, 650, 220, 110, "#5a3820")
    b += paper(640, 566, 150, 40, -4) + paper(820, 574, 120, 30, 6) + rect(980, 572, 30, 28, "#2a2a30", 4) + line(996, 572, 1020, 520, "#e8e0c8", 3) + g(rect(-10, -40, 20, 40, "#6a4a2a") + ell(0, 0, 22, 8, "#8a2a24"), 920, 600, 1)
    arm = [(30, 30), (66, -6)]
    b += clerk(780, 880, 1.4, 1, sit=True, seat="#3a2416", arm=arm, arm2=[(30, 60), (70, 80)])
    hx, hy = mhand(780, 880, 1.4, 1, arm, .98, True)
    b += little_cross(hx + 4, hy + 30, 1.1) + circ(hx + 26, hy - 2, 7, "none", 'stroke="#d8dce4" stroke-width="3"')
    b += flyagin_young(1340, 890, 1.5, -1, arm=[(10, 60), (-30, 100)], arm2=[(-20, 60), (-36, 100)], coat="#b8a888")
    return b


def nikolayev_hire():
    b = vgrad(0, 0, W, 520, "#7ab8e6", "#eef2e4") + glow(1300, 90, 360, "#fff6d0", .5)
    b += "".join(line(x, 470, x, 260 + (x % 7) * 10, "#4a3a2e", 5) + line(x - 50, 330, x + 50, 330, "#4a3a2e", 3) for x in (260, 360, 470))
    b += vgrad(0, 440, 640, 40, "#6aa8c8", "#4a88a8")
    for i, (x, w, h, col) in enumerate(((560, 220, 150, "#f2eadc"), (800, 260, 180, "#ece0c8"), (1080, 200, 140, "#f4ecde"), (1300, 300, 200, "#e8dcc4"))):
        b += rect(x, 480 - h, w, h, col) + path(f"M{x-14} {480-h} L{x+w/2} {480-h-60} L{x+w+14} {480-h} Z", "#b86a4a") + "".join(rect(x + 24 + j * 56, 480 - h + 40, 28, 44, "#5a6a80") for j in range(int((w - 30) / 56)))
    b += "".join(cypress(x, 480, h, "#4a6a40") for x, h in ((700, 220), (1040, 260), (1560, 240)))
    b += vgrad(0, 470, W, 430, "#d8c49a", "#9a8458") + "".join(ell(x, y, 40, 8, "#b8a478", op(.5)) for x, y in ((200, 600), (500, 640), (900, 580), (1300, 620)))
    # the hirers and the half-vagrants
    for i, (x, sc, fl, col, hair) in enumerate(((140, 1.0, 1, "#6a4a3a", "#3a2a1c"), (300, 1.05, 1, "#4a5a6a", "#7a5a3a"), (1280, 1.0, -1, "#5a4a5a", "#2a2018"), (1440, 1.05, -1, "#7a6a4a", "#9a8a7a"), (1120, .9, -1, "#8a6a4a", "#4a3a2a"))):
        b += man(x, 740 + i % 2 * 30, sc, fl, coat=col, hair=hair, style="short", beard=(hair, 34) if i % 2 else None, arm=[(30, 40), (70, 30)])
    fx, fy, fs = 620, 890, 1.42
    b += flyagin_young(fx, fy, fs, 1, arm=[(40, 40), (110, 60)], arm2=[(10, 60), (20, 110)], coat="#8a7a62", tilt=6)
    b += official(980, 890, 1.55, -1, arm=[(50, 50), (110, 54)], arm2=[(30, 40), (100, -30)])
    hx, hy = mhead(980, 890, 1.55, -1, 1.16)
    b += path(f"M{hx-18:.0f} {hy:.0f} q-4 14 2 22", "none", "#9ad0ee", 4)
    return b


def nurse_goat():
    b = estuary() + glow(1200, 120, 360, "#fff4c8", .5) + clouds(8, 3, 60, 220)
    b += g(rect(-140, -150, 280, 150, "#f2ece0") + path("M-170 -146 L0 -230 L170 -146 Z", "#c8a868") + rect(-30, -90, 50, 90, "#5a3c26") + rect(60, -110, 50, 44, "#5a6a80"), 1340, 640, 1.0)
    b += line(1180, 560, 1500, 520, "#5a4a3a", 3) + "".join(rect(1210 + i * 60, 548 - i * 7, 34, 46, c_) for i, c_ in enumerate(("#f2f0e8", "#d8e0ea", "#f2f0e8", "#e8d8c8", "#f2f0e8")))
    b += g(ell(0, 0, 110, 26, "#8a6a42") + ell(0, -6, 96, 18, "#a8c0cc") + path("M-60 -10 q30 -12 70 -2", "none", "#f2f0e8", 8), 420, 760, 1.0)
    arm = [(34, 54), (60, 90)]
    fx, fy, fs = 700, 880, 1.48
    b += flyagin_young(fx, fy, fs, 1, arm=arm, arm2=[(20, 56), (50, 96)], coat="#e8e2d0", trousers="#38465a")
    hx, hy = mhand(fx, fy, fs, 1, arm, 1.05)
    b += baby(hx - 8, hy - 18, 1.2, 1)
    b += goat(1020, 880, 1.15, -1)
    return b


def estuary_dream():
    b = vgrad(0, 0, W, 620, "#5a3a6a", "#c85a5a", "#f0a070", "#f8d8a8") + glow(1150, 380, 520, "#ffd8b0", .45)
    # the monastery on the hill in the sea, angels on its walls
    b += ell(1175, 462, 440, 64, "#9aa4c8", op(.9)) + ell(1175, 452, 360, 40, "#b0b4d0", op(.6)) + "".join(path(f"M{x} {y} q14 -8 28 0", "none", "#f4e8e8", 3, op(.7)) for x, y in ((860, 450), (980, 480), (1420, 470), (1520, 440), (900, 500)))
    b += path("M900 440 C1000 330 1300 320 1450 440 Z", "#c8a8a0")
    m = rect(-200, -110, 400, 110, "#f8f2ec") + "".join(rect(x - 30, -190, 60, 190, "#f8f2ec") + path(f"M{x-34} -190 C{x-34} -240 {x+34} -240 {x+34} -190 Z", "#e8b850") + line(x, -240, x, -272, "#e8b850", 4) for x in (-190, 190))
    m += rect(-70, -230, 140, 230, "#fbf6f0") + path("M-76 -230 C-76 -320 76 -320 76 -230 Z", "#f0c050") + line(0, -320, 0, -370, "#f0c050", 5) + line(-16, -352, 16, -352, "#f0c050", 4)
    m += "".join(rect(x, -80, 18, 34, "#c8b8c0") for x in (-160, -110, 90, 140))
    for x in (-150, -60, 60, 150):
        m += g(path("M0 -14 C-16 -40 -30 -36 -36 -20 C-20 -24 -10 -16 -4 -6 Z M4 -14 C20 -40 34 -36 40 -20 C24 -24 14 -16 6 -6 Z", "#fff8e8") + rect(-5, -24, 10, 26, "#fff8e8") + circ(0, -30, 6, "#ffe0c0") + line(10, 2, 14, -46, "#e8b850", 2), x, -110, 1)
    b += g(m, 1175, 380, .95)
    # the steppe riders in shaggy caps, half dissolved
    for i, x in enumerate((180, 330, 470)):
        b += g(horse(0, 0, 1, 1, "#3a2a3a") + g(path("M-20 -200 L-10 -290 L30 -290 L40 -200 Z", "#3a2a3a") + ell(10, -310, 34, 26, "#2a1a2a") + line(-10, -260, 60, -320, "#3a2a3a", 4) + path("M60 -320 q-30 30 -20 60", "none", "#3a2a3a", 3), 0, 0, 1), x, 420 - i * 8, .6 - i * .05, e=op(.55))
    b += "".join(path(f"M{x} {y} q80 -40 160 0 q-60 30 -120 10", "none", "#f8e0c0", 6, op(.35)) for x, y in ((80, 300), (300, 250), (520, 330)))
    # the monk in the light little cloud
    b += f'<g opacity=".5">{monk(720, 470, 1.0, -1, arm=[(30, 40), (70, 0)])}</g>' + clouds(9, 2, 430, 470, "#fff4ec", .6)
    # the real estuary in front, the sleeper, the child in the sand, the goat
    b += vgrad(0, 600, W, 90, "#8a7aa0", "#b89aa0") + path("M0 680 C400 650 900 670 1600 640 L1600 900 L0 900 Z", "#e2c08c") + vgrad(0, 760, W, 140, "#d8b07c", "#a8804e")
    b += tufts(51, 690, 760, 14, "#8a8a5a")
    fx, fy, fs = 420, 880, 1.3
    b += rect(fx - 80, fy - 120 * fs * .9, 160, 30, "#7a5a3a", 10)
    b += flyagin_young(fx, fy - 20, fs, 1, sit=True, arm=[(50, 50), (100, 90)], arm2=[(40, 60), (96, 96)], coat="#e8e2d0", trousers="#38465a") + closed_eye(fx, fy - 20, fs, 1, 1.05, True)
    b += girl_in_sand(780, 840, 1.15) + goat(1250, 880, .9, -1)
    return b


def lady_digs():
    b = estuary(sky=("#9cc8e6", "#f0eedc")) + glow(300, 100, 360, "#fff4c8", .5) + clouds(14, 3, 60, 220)
    b += ell(760, 820, 160, 30, "#c8a870") + ell(760, 812, 110, 20, "#b8985c")
    arm = [(30, 40), (50, 60)]
    lx, ly, ls = 780, 860, 1.4
    b += lady(lx, ly, ls, -1, sit=True, arm=arm, arm2=[(20, 40), (40, 56)], tilt=-10)
    hx, hy = whand(lx, ly, ls, -1, arm, True)
    b += baby(hx + 12, hy - 10, 1.15, -1, "#e8e2d4")
    b += path(f"M{lx - 17 * ls:.0f} {ly - 254 * ls:.0f} q4 10 0 18", "none", "#9ad0ee", 4)
    b += flyagin_young(330, 890, 1.5, 1, arm=[(30, 50), (40, 108)], arm2=[(-14, 60), (-6, 112)], coat="#e8e2d0", trousers="#38465a")
    b += goat(1290, 860, 1.0, -1) + path("M1020 700 C1080 690 1140 700 1180 720", "none", "#b8985c", 0)
    return b


def estuary_meetings():
    b = estuary(sky=("#e8b080", "#f6e6c4"), water=("#c8a8a0", "#8a90a8"), sand=("#e8c88c", "#b08a58")) + glow(1300, 380, 420, "#ffe0a0", .55)
    lx, ly, ls = 620, 860, 1.4
    arm = [(30, 50), (56, 76)]
    b += lady(lx, ly, ls, 1, sit=True, arm=arm, arm2=[(20, 60), (46, 80)])
    hx, hy = whand(lx, ly, ls, 1, arm, True)
    b += baby(hx, hy - 6, 1.1, 1, "#f2eee4") + g(circ(0, 0, 12, "#d84a3a") + circ(0, 0, 5, "#f8d850"), hx + 70, hy - 40, 1) + g(rect(-8, -26, 16, 26, "#5a8ad0", 4) + circ(0, -30, 9, "#f8d850"), hx - 70, hy + 30, 1)
    fx, fy, fs = 1060, 880, 1.45
    b += rect(fx - 90, fy - 110, 180, 30, "#6a4a2e", 10)
    parm = [(44, 54), (64, 8)]
    b += flyagin_young(fx, fy, fs, -1, sit=True, arm=parm, arm2=[(30, 60), (80, 90)], coat="#e8e2d0", trousers="#38465a")
    px, py = mhand(fx, fy, fs, -1, parm, 1.05, True)
    mx, my = mhead(fx, fy, fs, -1, 1.05, True)
    mx, my = mx - 16 * fs, my + 20 * fs
    b += line(mx, my, px - 4, py - 8, "#4a2e1c", 6) + path(f"M{px-14:.0f} {py-22:.0f} l18 0 l-2 22 l-14 0 Z", "#4a2e1c")
    b += "".join(path(f"M{px-6+i*6:.0f} {py-30-i*34:.0f} q-16 -14 0 -28", "none", "#f4f0ea", 4, op(f"{.6 - i * .12:.2f}")) for i in range(4))
    b += goat(1360, 860, 1.05, -1, bell=True)
    return b


def uhlan_approaches():
    b = vgrad(0, 0, W, 520, "#88bce6", "#f2ecd4") + glow(1300, 120, 360, "#fff4c8", .5) + clouds(22, 3, 60, 200)
    b += path("M0 470 C400 450 800 470 1200 440 C1400 430 1500 444 1600 440 L1600 520 L0 520 Z", "#a8b48a") + vgrad(0, 500, W, 400, "#c8b880", "#8a7444") + tufts(23, 520, 880, 50, "#9a8a4a")
    b += path("M0 468 L460 466 C560 470 600 500 520 520 C400 540 200 536 0 540 Z", "#5a90a8")
    b += lady(300, 880, 1.4, 1, arm=[(10, 40), (14, -40)], arm2=[(10, 40), (6, -36)], tilt=12)
    fx, fy, fs = 720, 890, 1.5
    arm = [(14, 60), (2, 96)]
    b += flyagin_young(fx, fy, fs, 1, arm=[(40, 50), (90, 30)], arm2=arm, coat="#e8e2d0", trousers="#38465a")
    hx, hy = mhand(fx, fy, fs, 1, arm, 1.05)
    b += baby(hx - 10, hy - 16, 1.15, -1)
    b += goat(470, 880, .9, 1, bell=True)
    b += uhlan(1240, 860, 1.35, -1)
    return b


PICS = [
    ("03a_pigeons_in_the_stable", pigeons_stable), ("03b_the_maid_with_the_parasol", maid_parasol), ("03c_the_gypsy_in_the_aspen_copse", gypsy_copse),
    ("04a_the_stolen_horses", horse_thieves), ("04b_the_clerks_release_paper", clerk_office), ("04c_hired_in_nikolayev", nikolayev_hire),
    ("04d_the_nursemaid_and_the_goat", nurse_goat), ("04e_the_dream_by_the_estuary", estuary_dream), ("04f_the_lady_digs_out_the_child", lady_digs),
    ("04g_meetings_over_the_estuary", estuary_meetings), ("04h_the_uhlan_comes", uhlan_approaches),
]

if __name__ == "__main__":
    os.makedirs("art", exist_ok=True)
    for n, f in PICS:
        artlib._ids[0] = 0
        open(f"art/{n}.svg", "w").write(svg(f()))
    print(len(PICS), "pictures")

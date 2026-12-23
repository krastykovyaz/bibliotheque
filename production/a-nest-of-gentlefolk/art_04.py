#!/usr/bin/env python3
"""art_04.py: pictures of block 04 (chapters XVII-XXIII) of A Nest of Gentlefolk."""
from artbase import *
import math


# ------------------------------------------------------------------ helpers
def lean(inner, x, y, deg):
    """rotate a drawn figure about its feet (x, y)."""
    return f'<g transform="rotate({deg} {x} {y})">{inner}</g>'


def clip(inner, x, y, w, h):
    i = artlib._id()
    return f'<defs><clipPath id="{i}"><rect x="{x}" y="{y}" width="{w}" height="{h}"/></clipPath></defs><g clip-path="url(#{i})">{inner}</g>'


def local(inner, x, y, s=1.0, flip=1):
    return g(inner, x, y, s, flip)


def bonnet(x, y, s, flip=1, col="#e8dcc8", rib="#8c8aa0"):
    b = ell(3, -322, 34, 17, col) + path("M-26 -308 C-38 -292 -34 -262 -22 -248 L-8 -270 Z", col) + path("M-14 -262 L-8 -240 M-4 -258 L4 -236", "none", rib, 5)
    return g(b, x, y, s, flip)


def tophat(x, y, s, flip=1, col="#1c1a1e"):
    return g(rect(-18, -392, 48, 56, col, 3) + ell(6, -334, 38, 8, col) + rect(-18, -346, 48, 9, "#4a4a56"), x, y, s, flip)


def cap(x, y, s, flip=1, col="#3a3a48"):
    return g(path("M-20 -322 C-18 -352 26 -352 30 -322 Z", col) + rect(-24, -326, 64, 8, "#17121a", 3), x, y, s, flip)


def tealeaf(x, y, w):
    return ""


def dog(x, y, s=1.0, flip=1, col="#a89878"):
    b = ell(0, -34, 36, 18, col) + ell(34, -52, 15, 13, col) + path("M44 -60 l14 6 l-12 4 Z", "#2a2018") + circ(40, -55, 2.5, INK)
    b += path("M-8 -22 L-8 0 M22 -22 L22 0 M-26 -26 L-28 0", "none", col, 8) + path("M-34 -40 q-16 -6 -18 -24", "none", col, 6) + path("M32 -66 l-6 -14 l12 6 Z", col)
    return g(b, x, y, s, flip)


def cat(x, y, s=1.0, flip=1, col="#4a4a50"):
    b = ell(0, -34, 34, 24, col) + circ(30, -62, 16, col) + path("M20 -72 l-4 -16 l14 8 Z M36 -74 l8 -14 l2 16 Z", col) + path("M-30 -26 C-62 -20 -58 -62 -40 -70", "none", col, 8)
    b += circ(26, -64, 2.5, "#e8d070") + circ(36, -63, 2.5, "#e8d070") + path("M-10 -10 L-10 0 M18 -10 L18 0", "none", col, 9)
    return g(b, x, y, s, flip)


def cage(x, y, s=1.0, bird=True):
    b = line(0, -70, 0, -40, "#3a2a1c", 4) + ell(0, 0, 38, 12, "#b58a42") + path("M-36 0 C-40 -50 -26 -80 0 -88 C26 -80 40 -50 36 0", "none", "#b58a42", 4)
    b += "".join(path(f"M{d} 0 C{d*1.15:.0f} -40 {d*.7:.0f} -70 {d*.3:.0f} -86", "none", "#b58a42", 2) for d in (-24, -12, 12, 24))
    if bird:
        b += ell(0, -14, 14, 10, "#6a6a72") + circ(10, -22, 7, "#17121a") + ell(6, -10, 8, 6, "#c8382c") + path("M16 -22 l8 3 l-8 2 Z", "#d8a040")
    return g(b, x, y, s)


def icon_corner(x, y, s=1.0, lit=True):
    b = path("M-70 -60 L70 -60 L70 120 L-70 120 Z", "#3a2410") + rect(-60, -50, 120, 150, "#8a5a2a") + circ(0, 0, 26, "#c8a050") + path("M-14 70 Q0 20 14 70 Z", "#2a3a5a") + circ(0, 8, 14, "#e8c8a0")
    b += rect(-70, 126, 140, 10, "#6a4a22") + ell(0, 98, 8, 8, "#c82a2a") + (glow(0, 40, 160, "#ffc873", .32) if lit else "")
    return g(b, x, y, s)


def tile_stove(x, y, s=1.0):
    b = rect(-120, -330, 240, 330, "#e8e4d6", 6) + rect(-130, -344, 260, 24, "#cfc9b8", 4)
    b += "".join(rect(-112 + i * 56, -316 + j * 56, 52, 52, "#dfe2e8", 3, 'stroke="#8aa0c0" stroke-width="3"') for i in range(4) for j in range(5))
    return g(b, x, y, s)


def armchair(x, y, s=1.0, col="#6a3a34", flip=1):
    return g(rect(-70, -108, 140, 28, col, 12) + rect(-76, -180, 18, 100, col, 8) + rect(58, -180, 18, 100, col, 8) + rect(-70, -250, 140, 120, col, 24) + rect(-62, -80, 14, 80, "#2a1a14") + rect(48, -80, 14, 80, "#2a1a14"), x, y, s, flip)


def stool(x, y, s=1.0, col="#6a4a2a"):
    return g(rect(-46, -100, 92, 14, col, 5) + rect(-36, -86, 10, 86, col) + rect(26, -86, 10, 86, col), x, y, s)


def sunbeams(pts, o=.22, col="#fff4c8"):
    return "".join(path(p, col, e=op(o)) for p in pts)


def dust(seed, n, x0, y0, x1, y1, o=.7):
    r = R(seed)
    return "".join(circ(r.uniform(x0, x1), r.uniform(y0, y1), r.uniform(1.5, 3.5), "#fff6d8", op(f"{r.uniform(.2, o):.2f}")) for _ in range(n))


def nettles(seed, y0, y1, n=60, w=W, x0=0):
    r = R(seed)
    out = ""
    for _ in range(n):
        x, y = r.uniform(x0, w), r.uniform(y0, y1)
        hh = r.uniform(40, 90) * (0.5 + (y - y0) / max(1, (y1 - y0)))
        c = r.choice(["#3e5a2c", "#4e6e34", "#34502a", "#5a7a3a"])
        out += path(f"M{x:.0f} {y:.0f} q{r.uniform(-14, 14):.0f} {-hh*.6:.0f} {r.uniform(-18, 18):.0f} {-hh:.0f}", "none", c, 5)
        out += ell(x + r.uniform(-8, 8), y - hh * .6, 16, 8, c) + ell(x + r.uniform(-12, 12), y - hh * .85, 13, 7, c)
    return out


def swallow(x, y, s=1.0, flip=1):
    return g(path("M-20 -6 Q-8 -16 0 0 Q8 -16 20 -6 Q8 -4 0 6 Q-8 -4 -20 -6 Z", "#1c1a22"), x, y, s, flip)


def rook(x, y, s=1.0):
    return g(path("M-16 0 Q-8 -14 0 -2 Q8 -14 16 0 Q8 -5 0 4 Q-8 -5 -16 0 Z", "#1a1618"), x, y, s)


def carriage(x, y, s=1.0, flip=1, col="#5a4630", hood=True, wheel="#7a5a34", cushion="#7a3a3a"):
    """returns (back, front) strings for the carriage: draw back, then the people (sitting: man(sit=True) origin at (x + .., y-96*s)), then front."""
    back = ""
    if hood:
        back += path("M-176 -118 C-196 -226 -130 -292 -34 -282 L-20 -126 Z", "#2a2218") + path("M-150 -128 C-160 -210 -120 -262 -50 -262", "none", "#4a3a28", 6)
    back += rect(-160, -150, 300, 56, col, 8) + rect(-150, -140, 280, 30, cushion, 10) + rect(116, -168, 80, 70, "#3a2a1c", 6)
    front = path("M-182 -130 L-168 -84 Q0 -62 178 -84 L206 -130 Z", col) + line(-176, -112, 196, -112, GOLD, 3)
    front += carriage_wheel(-112, -56, 56, wheel) + carriage_wheel(126, -48, 48, wheel) + line(190, -100, 280, -78, "#17121a", 8)
    return g(back, x, y, s, flip), g(front, x, y, s, flip)


def far_church(x, y, s=1.0, col="#e8e0d0"):
    b = rect(-50, -120, 100, 120, col) + path("M-60 -120 L0 -170 L60 -120 Z", "#5a6a50") + rect(-12, -240, 24, 80, col) + path("M-18 -240 Q0 -290 18 -240 Z", "#c8a040") + line(0, -290, 0, -314, "#c8a040", 4)
    return g(b, x, y, s)


# ------------------------------------------------------------------ chapter XVII
def kalitin_porch_morning():
    b = vgrad(0, 0, W, 520, "#8cc0ec", "#f0f4f0") + clouds(41, 4, 60, 220, "#ffffff", .7) + hill(500, "#86a070", 42, 16)
    b += grass(520, ("#78a050", "#4a7438"), 43, 60) + tree(110, 640, 520, seed=44) + tree(520, 600, 300, seed=45)
    # house facade on the right
    b += rect(820, 160, 900, 520, "#ecdfbe") + rect(800, 140, 940, 30, "#c9b890") + rect(820, 640, 900, 40, "#cfc4a4")
    for wx_ in (880, 1480):
        b += rect(wx_, 250, 120, 190, "#2a3448") + rect(wx_ - 10, 240, 140, 14, "#fffaf0") + rect(wx_ + 56, 250, 8, 190, "#fffaf0") + rect(wx_, 336, 120, 8, "#fffaf0") + glow(wx_ + 60, 340, 200, "#fff0c0", .15)
    b += "".join(rect(x_, 200, 38, 440, "#fff8e8") + rect(x_ - 6, 190, 50, 18, "#e8dcc0") for x_ in (1090, 1330)) + rect(1070, 150, 330, 50, "#d8c9a4") + path("M1060 150 L1235 96 L1410 150 Z", "#d8c9a4")
    b += rect(1130, 290, 160, 350, "#3a2418") + rect(1140, 300, 140, 340, "#120c0e") + glow(1210, 520, 160, "#ffc873", .25)
    # steps
    b += rect(1040, 640, 400, 22, "#d6ccb4") + rect(1000, 662, 480, 24, "#c8bea4") + rect(960, 686, 560, 26, "#bcb298") + rect(920, 712, 640, 28, "#b0a68c")
    b += path("M700 740 L1600 740 L1600 900 L520 900 Z", "#cdbb90") + tufts(46, 730, 890, 22, "#8aaa5a")
    # figures in the doorway
    b += lenochka(1250, 640, .95, 1) + maid(1325, 640, .95, 1)
    b += liza(1130, 640, .98, -1, arm=[(10, 70), (-4, 104)], arm2=[(-6, 58), (16, 96)]) + bonnet(1130, 640, .94, -1)
    b += lavretsky(820, 880, 1.2, 1, arm=[(18, 66), (40, 110)], arm2=[(10, 58), (60, 24)])
    return b


def drawing_room_marya():
    b = wallroom("#a39a78", "#938a68", lit=False, night=False, seed=51, rugcol="#5a2a3c", wx=1130)
    b += sofa(1000, 700, 280, "#5a2e34")
    b += armchair(420, 760, 1.3, "#8a4a52") + g(table(0, 0, 200, 110, "#7a5a3a"), 640, 700, 1)
    b += marya(420, 760, 1.2, 1, sit=True, seat="#8a4a52", arm=[(34, 34), (52, -8)], arm2=[(-6, 62), (16, 100)])
    b += cup(660, 704, 1.0) + ell(600, 696, 22, 6, "#e8e0d0")
    b += lavretsky(1010, 850, 1.28, -1, arm=[(14, 66), (-26, 112)], arm2=[(0, 60), (-34, 104)])
    b += g(ell(0, 0, 38, 10, "#2a2a30") + rect(-24, -20, 48, 20, "#2a2a30", 6), 1010 + 0, 850 - 142 * 1.28 * 1.0, 1.28)
    b += g(ell(0, 0, 14, 22, "#cfd8e8") + rect(-5, -34, 10, 14, "#c8a040"), 420 + 70, 760 - 244 * 1.2 + 56, 1.0)
    return b


def marfa_room_household():
    b = wall("#8a7650", "#7a6640", "#4a3020", 620) + rug(780, 800, 620, "#4a3a54")
    b += icon_corner(250, 330, 1.6) + tile_stove(1330, 620, 1.35)
    b += frame(560, 130, 160, 120, "#6a5a40") + frame(790, 150, 120, 150, "#5a4a60")
    b += cage(1000, 220, 1.3) + line(1000, 0, 1000, 130, "#3a2a1c", 3)
    b += window(1050, 260, 150, 220, ("#aebcc8", "#dce0dc"), rain=False, seed=61, curtain="#b8a888")
    # chest with cat
    b += rect(1180, 600, 280, 120, "#5a3a22", 6) + rect(1180, 600, 280, 18, "#7a5a36", 4) + cat(1330, 600, 1.1, -1)
    # table and Marfa
    b += marfa(640, 790, 1.2, 1, sit=True, seat="#5a3a2a", arm=[(30, 56), (84, 90)], arm2=[(-6, 62), (30, 104)])
    b += g(table(0, 0, 420, 150, "#e9e2d0"), 800, 650, 1.0)
    b += samovar(900, 654, .9) + cup(720, 658) + cup(780, 662, .9)
    b += dog(500, 840, 1.1, 1) + nastasya(1100, 800, 1.15, -1, arm=[(10, 56), (-30, 90)], arm2=[(-4, 60), (20, 94)])
    b += ada(1420, 830, 1.3, -1)
    return b


def marfa_lavretsky_talk():
    b = wall("#907a52", "#806a42", "#4a3020", 640) + tile_stove(1400, 640, 1.5) + icon_corner(250, 300, 1.7)
    b += rect(0, 0, W, H, "#ffcf80", e=op(.07)) + rug(780, 840, 760, "#4a3a54")
    b += nastasya(1130, 780, 1.1, -1, sit=True, seat="#5a3a2a", arm=[(30, 50), (-10, 84)], arm2=[(0, 60), (30, 86)])
    b += g(ell(0, 0, 26, 18, "#e8e4d8") + line(-20, 0, 24, -10, "#8a6a3a", 4), 1100, 650, 1) if False else ""
    b += armchair(430, 860, 1.5, "#6a3a34") + marfa(430, 860, 1.5, 1, sit=True, seat=None, arm=[(30, 56), (90, 70)], arm2=[(-6, 62), (36, 96)])
    b += stool(820, 880, 1.45) + lavretsky(800, 880, 1.45, -1, sit=True, arm=[(20, 70), (-50, 90)], arm2=[(10, 56), (-20, 116)])
    return b


def snuffbox_tease():
    b = wall("#8a7650", "#7a6640", "#4a3020", 640) + rug(780, 840, 700, "#5a3a4a") + tile_stove(150, 640, 1.2)
    b += rect(1160, 250, 250, 400, "#3a2616") + rect(1180, 270, 210, 360, "#d8cfb8", e=op(.35)) + glow(1290, 420, 280, "#ffe8b8", .22)
    b += armchair(560, 840, 1.4, "#6a3a34") + marfa(560, 840, 1.4, 1, sit=True, seat=None, tilt=-8, arm=[(40, 20), (120, -40)], arm2=[(-6, 62), (30, 96)])
    b += g(rect(-22, -12, 44, 26, "#c8a040", 6) + ell(0, -12, 22, 8, "#e8c860") + path("M-8 -22 l8 -14 l8 14 Z", "#c82a2a"), 560 + 120 * 1.4 * .96 * 1, 840 - 252 * 1.4 * .86 - 40 * 1.4 + 20 + 0, 1.0)
    b += nastasya(1000, 860, 1.25, -1, arm=[(0, 40), (-14, -10)], arm2=[(12, 44), (-26, -14)])
    b += ell(1000 - 14, 860 - 306 * 1.25 * .86 + 30, 14, 8, "#e88a8a", op(.45))
    b += stool(1390, 870, 1.3) + lavretsky(1400, 870, 1.3, -1, sit=True, arm=[(20, 70), (-40, 104)], arm2=[(8, 58), (-6, 112)])
    b += kid(180, 880, 1.15, 1, "#f0d6de")
    b += circ(1380, 160, 120, "#2a1c14") + circ(1380, 160, 106, "#d8b040") + circ(1380, 160, 92, "#efe6c8") + g(rect(-18, -30, 36, 70, "#2a4a8a", 6) + circ(0, -44, 16, SKIN) + rect(-14, -64, 28, 18, "#2a4a8a") + rect(-24, 6, 14, 40, "#8a2a2a") + rect(10, 6, 14, 40, "#8a2a2a") + line(-24, -10, -48, 20, "#c82a2a", 6), 1380, 160, 1.15)
    return b


def marfa_farewell():
    b = wall("#8a7650", "#7a6640", "#4a3020", 660) + icon_corner(260, 300, 1.4)
    # open door to the sunny outside
    b += rect(1100, 90, 360, 640, "#2a1a10")
    out = vgrad(1116, 106, 328, 624, "#b8d8f0", "#e8f0e0") + hill(480, "#7a9a64", 71, 10) + rect(1116, 560, 328, 170, "#cdbb90") + tree(1180, 600, 380, seed=72)
    bk_, fr_ = carriage(1330, 700, .8, -1)
    out += bk_ + fr_ + horse(1250, 700, .55, -1) if False else bk_ + fr_
    b += clip(out, 1116, 106, 328, 624) + rect(1100, 730, 360, 24, "#6a5030")
    b += rug(700, 840, 640, "#4a3a54")
    b += marfa(700, 860, 1.5, 1, arm=[(34, 20), (60, -40)], arm2=[(-10, 20), (60, 20)])
    b += lean(lavretsky(870, 880, 1.2, -1, arm=[(-6, 40), (-70, 20)], arm2=[(8, 60), (-34, 30)]), 870, 880, -9)
    # the rouble
    b += circ(740, 700, 11, "#d8dce0") + circ(740, 700, 8, "none", 'stroke="#9aa0a8" stroke-width="2"')
    b += nastasya(1010, 800, 1.0, -1) if False else ""
    return b


# ------------------------------------------------------------------ chapter XVIII
def tarantass_steppe():
    b = vgrad(0, 0, W, 520, "#a8c0d8", "#e8ecec") + vgrad(0, 300, W, 240, "#ffffff", "#e8e4cc") .replace('fill="url', 'opacity=".4" fill="url')
    b += clouds(81, 6, 70, 260, "#7a7e8a", .55) + hill(430, "#9aaa88", 82, 12) + hill(480, "#a8b070", 83, 12)
    b += rect(0, 470, W, 200, "#b8b45a") + "".join(path(f"M{x} 520 L{x+500} 680", "none", c, 40, op(.35)) for x, c in ((-200, "#98a448"), (200, "#c8c070"), (700, "#a8aa50"), (1200, "#7a9a48")))
    b += tree(160, 560, 200, seed=84, leaf=("#6a8a5a", "#7a9a68", "#5a7a4a")) + tree(1380, 540, 180, seed=85, leaf=("#6a8a5a", "#7a9a68", "#5a7a4a"))
    b += "".join(rook(300 + i * 130 + (i % 3) * 20, 200 + (i * 53) % 120, 1 + (i % 2) * .4) for i in range(7))
    b += vgrad(0, 660, W, 240, "#b09468", "#8a7048") + path("M0 700 C500 690 1100 706 1600 690", "none", "#6a5438", 8, op(.4)) + tufts(86, 680, 720, 14, "#7a8a48") + tufts(87, 860, 890, 10, "#6a7a40")
    bk, fr = carriage(520, 780, 1.45, 1)
    b += bk + man(520 + 20 * 1.45, 780 - 96 * 1.45, 1.1, 1, coat="#44503f", hair="#4a3020", wide=1.25, sit=True, arm=[(20, 66), (-14, 52)], arm2=[(-6, 60), (30, 56)]) + fr
    b += horse(1180, 800, .95, 1, "#5a3420") + horse(1380, 790, .9, 1, "#7a5a3a")
    b += line(520 + 280 * 1.45 - 6, 780 - 78 * 1.45, 1100, 780 - 100, "#17121a", 4)
    b += man(520 + 160 * 1.45, 780 - 96 * 1.45 - 54, .9, 1, coat="#3a3a48", hair="#5a4a38", sit=True, wide=.9)
    b += tufts(88, 840, 890, 14, "#8a9a50")
    return b


def steppe_thought_liza():
    b = vgrad(0, 0, W, 600, "#9ab4d0", "#e8ecea") + clouds(91, 6, 40, 340, "#6a6e7a", .35) + clouds(92, 4, 100, 360, "#ffffff", .5) + hill(560, "#9aaa88", 93, 14) + rect(0, 590, W, 310, "#b8b060")
    b += rook(700, 150, 1.2) + rook(780, 200, 1.0) + rook(1300, 120, 1.0)
    # faint Liza in the clouds
    liz = glow(1180, 400, 360, "#ffffff", .6) + g(path("M-50 40 C-30 28 30 28 50 40 C86 70 74 150 74 150 L-74 150 C-74 150 -86 70 -50 40 Z", "#8c8aa0") + head(0, 0, "#2e1c12", "bun") + path("M-34 -12 C-34 -50 38 -50 38 -14 Z", "#e8dcc8") + path("M-8 30 L-4 60 M6 30 L12 56", "none", "#8c8aa0", 4), 1180, 380, 2.4)
    b += f'<g opacity=".6">{liz}</g>'
    # big head and shoulders of Lavretsky
    b += path("M180 900 C240 660 400 600 560 580 C720 600 900 660 940 900 Z", "#44503f") + path("M500 590 L580 585 L640 760 L520 780 Z", "#efe9dc") + path("M180 900 C200 800 260 740 330 700 L420 900 Z", "#3a4636", e=op(.6))
    b += g(head(0, 0, "#4a3020", "short"), 560, 400, 4.2)
    return b


# ------------------------------------------------------------------ props for XVIII-XXIII
def old_house(x, y, s=1.0, shutters=True):
    """small grey wooden manor, crooked porch, closed shutters; (x,y) = ground under its middle."""
    b = rect(-250, -190, 500, 190, "#b8a888") + "".join(rect(-250, -190 + k * 24, 500, 3, "#8a7a5a", 0, op(.5)) for k in range(8))
    b += path("M-280 -186 L-190 -300 L190 -300 L280 -186 Z", "#6a6648") + path("M-280 -186 L280 -186", "none", "#4a4630", 8)
    b += path("M-190 -300 L190 -300", "none", "#8a8a62", 6)
    for dx in (-200, -120, 90, 170):
        b += rect(dx, -150, 56, 80, "#4a4a58") if not shutters else rect(dx, -150, 56, 80, "#6a5a3a") + rect(dx + 26, -150, 4, 80, "#3a2a1a") + "".join(line(dx + 2, -140 + k * 16, dx + 24, -140 + k * 16, "#4a3a22", 3) for k in range(5))
    b += rect(-50, -230, 100, 60, "#6a5a3a") if shutters else ""
    # crooked porch
    b += path("M-60 -120 L60 -126 L64 0 L-62 0 Z", "#8a7a5a") + path("M-76 -118 L76 -130 L76 -122 L-76 -112 Z", "#4a3a22") + rect(-52, -112, 8, 112, "#cfc4a0") + rect(46, -116, 8, 116, "#cfc4a0")
    b += path("M-34 -100 L34 -102 L34 0 L-34 0 Z", "#3a2a1a") + path("M-80 0 L80 0 L96 16 L-96 16 Z", "#9a8a68") + path("M-60 16 L60 16 L70 32 L-70 32 Z", "#8a7a5a")
    return g(b, x, y, s)


def portrait(x, y, w, h, wreath=True):
    b = rect(x, y, w, h, GOLD, 4) + rect(x + 10, y + 10, w - 20, h - 20, "#2a2018")
    cx = x + w / 2
    b += path(f"M{x+16} {y+h-10} C{x+26} {y+h*.62:.0f} {x+w-26} {y+h*.62:.0f} {x+w-16} {y+h-10} Z", "#3a2a32") + path(f"M{cx-14:.0f} {y+h*.62:.0f} L{cx+14:.0f} {y+h*.62:.0f} L{cx:.0f} {y+h*.76:.0f} Z", "#d8d0c0")
    b += ell(cx, y + h * .42, w * .2, h * .2, "#c8a888") + path(f"M{cx-w*.22:.0f} {y+h*.34:.0f} Q{cx:.0f} {y+h*.2:.0f} {cx+w*.22:.0f} {y+h*.34:.0f}", "none", "#bdb4a8", 8)
    b += line(cx - w * .16, y + h * .37, cx - w * .04, y + h * .39, "#2a1c14", 5) + line(cx + w * .04, y + h * .39, cx + w * .16, y + h * .37, "#2a1c14", 5) + line(cx, y + h * .44, cx - 4, y + h * .5, "#8a6a58", 3) + line(cx - w * .08, y + h * .54, cx + w * .08, y + h * .54, "#6a3a30", 4)
    if wreath:
        r = R(int(x))
        for k in range(14):
            a = k / 14 * math.pi * 1.5 + .4
            b += circ(x + w - 6 + 26 * math.cos(a), y + 8 + 26 * math.sin(a), 6, r.choice(["#b89a6a", "#a8a0a0", "#c8b080"]))
    return b


def smallsofa(x, y, w=250, col="#8a8c92"):
    b = rect(-w / 2, -150, w, 70, col, 14) + rect(-w / 2 - 14, -112, 32, 60, col, 12) + rect(w / 2 - 18, -112, 32, 60, col, 12) + rect(-w / 2 + 8, -90, w - 16, 28, "#9a9ca2", 8)
    b += "".join(rect(sx, -70, 8, 70, "#6a4a2a") for sx in (-w / 2 + 8, w / 2 - 16))
    b += "".join(circ(-w / 2 + 40 + k * 44, -120, 4, "#7a7c82") for k in range(int(w / 44) - 1))
    return g(b, x, y)


def open_window(x, y, w, h, inner, frame="#3a2618", leaf=True):
    b = rect(x - 16, y - 16, w + 32, h + 32, frame, 4) + clip(inner, x, y, w, h)
    b += rect(x + w / 2 - 5, y, 10, h, frame) + rect(x, y + h * .4, w, 8, frame) + rect(x - 28, y + h + 6, w + 56, 20, "#4a3222")
    if leaf:
        b += path(f"M{x} {y} L{x-130} {y+30} L{x-130} {y+h-10} L{x} {y+h} Z", "#5a4026", e=op(.95)) + path(f"M{x-118} {y+44} L{x-12} {y+22} L{x-12} {y+h-26} L{x-118} {y+h-34} Z", "#cfd8dc", e=op(.35))
    return b


def smoke(x, y, n=5, o=.5):
    return "".join(ell(x + math.sin(k) * 14 + k * 4, y - k * 22, 10 + k * 3, 8 + k * 2, "#d8d8d8", op(f"{o*(1-k/(n+1)):.2f}")) for k in range(n))


def bee(x, y):
    return ell(x, y, 12, 8, "#e8b830") + path(f"M{x-4} {y-8} L{x+4} {y+8}", "none", "#17121a", 4) + ell(x - 4, y - 14, 10, 5, "#dfe8f0", op(.7)) + path(f"M{x-30} {y+10} q14 -26 26 -6", "none", "#8a8a80", 2, op(.5))


# ------------------------------------------------------------------ chapter XVIII-XIX
def arrival_vasilyevskoye():
    b = vgrad(0, 0, W, 520, "#74aee0", "#e8f2f4") + glow(1300, 80, 240, "#fff8d8", .7) + clouds(101, 3, 60, 200, "#ffffff", .5) + hill(470, "#7a9a68", 102, 14)
    b += grass(500, ("#7a9a50", "#4a6a32"), 103, 30) + tree(90, 600, 520, seed=104, leaf=("#3a5a30", "#486a3a", "#2e4a28")) + tree(1500, 620, 500, seed=105, leaf=("#3a5a30", "#486a3a", "#2e4a28")) + tree(330, 560, 330, seed=106)
    b += old_house(780, 640, 1.45) + rect(0, 640, W, 8, "#00000020")
    b += path("M600 640 L960 640 L1300 900 L260 900 Z", "#c8b488", e=op(.75)) + nettles(107, 650, 740, 70) + nettles(108, 800, 900, 40, 600) + nettles(109, 800, 900, 30, 1600, 1100)
    # gate posts with crooked bar
    b += "".join(rect(px, 560, 44, 260, "#d8d0bc") + rect(px - 8, 548, 60, 18, "#b8b09c") for px in (340, 880))
    b += line(360, 600, 700, 626, "#6a5236", 12) if False else ""
    bk, fr = carriage(1230, 810, .95, -1)
    b += horse(780, 840, .8, -1, "#5a3420") + horse(640, 830, .75, -1, "#7a5a3a") if False else ""
    b += bk + man(1230 - 20 * .95, 810 - 96 * .95, .72, -1, coat="#44503f", hair="#4a3020", wide=1.25, sit=True, arm=[(18, 60), (30, 80)]) + fr
    b += horse(850, 830, .82, -1, "#5a3420") + line(1230 - 250 * .95, 810 - 80 * .95, 780, 760, "#17121a", 4)
    b += man(1230 - 150 * .95, 810 - 96 * .95 - 52, .72, -1, coat="#3a3a48", hair="#5a4a38", sit=True, wide=.9)
    b += nettles(110, 860, 900, 20)
    return b


def anton_greets():
    b = vgrad(0, 0, W, 520, "#80b4e2", "#eaf2f2") + hill(470, "#7a9a68", 111, 14) + grass(500, ("#7a9a50", "#4a6a32"), 112, 20)
    b += tree(1480, 640, 560, seed=113, leaf=("#3a5a30", "#486a3a", "#2e4a28")) + old_house(520, 600, 1.7) + rect(0, 600, W, 14, "#00000018")
    b += path("M300 610 L760 610 L1100 900 L100 900 Z", "#c8b488", e=op(.7)) + nettles(114, 620, 740, 60)
    bk, fr = carriage(1380, 740, .62, -1)
    b += bk + fr + horse(1180, 746, .5, -1) + nettles(115, 880, 900, 60, 1600, 1000)
    b += lean(anton(690, 860, 1.45, 1, arm=[(34, 70), (74, 96)], arm2=[(-4, 60), (-8, 110)]), 690, 860, 16)
    b += lavretsky(960, 880, 1.32, -1, arm=[(22, 70), (62, 108)], arm2=[(0, 60), (4, 110)])
    b += g(ell(0, 0, 40, 10, "#3a3a48") + rect(-24, -18, 48, 18, "#3a3a48", 5), 690 + 76 * 1.45 * .92 * 1.0 - 4, 860 - 130 * 1.45 * .92 + 20, 1.0) if False else ""
    b += nettles(116, 870, 900, 50, 800)
    return b


def house_opened():
    b = wall("#6a5a44", "#5a4a36", "#3a2818", 650) + rect(0, 0, W, 70, "#2a1c12") + rect(0, 60, W, 12, "#4a3622")
    for wx_ in (190, 620):
        out = vgrad(wx_, 130, 230, 330, "#9ac8ec", "#dcecf0") + tree(wx_ + 60, 440, 200, seed=wx_) + nettles(wx_, 420, 470, 20, wx_ + 230, wx_)
        b += open_window(wx_, 130, 230, 330, out, "#3a2618", leaf=True)
    b += sunbeams(["M190 440 L420 440 L760 900 L330 900 Z", "M620 440 L850 440 L1180 900 L760 900 Z"], .2)
    b += dust(117, 40, 250, 300, 1000, 800)
    # open door at the right
    b += rect(1160, 130, 330, 540, "#2a1a10") + vgrad(1176, 146, 298, 524, "#c8e4f8", "#f4f4e0") + tree(1380, 640, 440, seed=118) + path("M1176 560 L1474 560 L1474 670 L1176 670 Z", "#cdbb90") + glow(1330, 400, 520, "#fff4d0", .45)
    b += sunbeams(["M1176 600 L1474 600 L1600 900 L900 900 Z"], .22)
    b += anton(450, 830, 1.15, -1, arm=[(30, 20), (50, -66)], arm2=[(0, 24), (30, -26)]) if False else ""
    b += anton(610, 830, 1.2, -1, arm=[(26, 16), (74, -60)], arm2=[(0, 60), (-6, 110)])
    b += lavretsky(1180, 860, 1.4, -1, arm=[(10, 66), (-4, 112)], arm2=[(8, 58), (24, 106)])
    return b


def glafira_house_rooms():
    b = wall("#a89c80", "#988c70", "#4a3424", 650) + rect(0, 0, W, 60, "#7a6a50")
    b += portrait(700, 110, 260, 340) + rect(700, 460, 260, 14, "#4a3622")
    b += smallsofa(300, 700, 280) + smallsofa(520, 780, 250, "#9a9a9e")
    b += rug(420, 830, 560, "#6a4a3a")
    # window with afternoon light
    out = vgrad(1050, 140, 220, 300, "#b8d8f0", "#f0f4ea") + tree(1130, 420, 260, seed=121)
    b += open_window(1050, 140, 220, 300, out, "#3a2618", leaf=False) + sunbeams(["M1050 440 L1270 440 L1560 900 L1150 900 Z"], .2) + dust(122, 24, 1050, 300, 1500, 800)
    # arch to the bedroom with bed and icon
    b += rect(1320, 190, 240, 470, "#2a1e16") + rect(1334, 204, 212, 456, "#7a6a50") + icon_corner(1440, 330, .5) if False else ""
    b += rect(1360, 200, 240, 460, "#2a1e16") + rect(1374, 214, 212, 446, "#8a7a5e") + icon_corner(1480, 350, .55) + g(bed(0, 0, .5, "#8a8a6a"), 1480, 650, 1) + path("M1380 230 L1580 230 L1580 270 L1380 270 Z", "#8a6a3a") + line(1380, 270, 1380, 440, "#8a6a3a", 5) + line(1580, 270, 1580, 440, "#8a6a3a", 5)
    b += apraksey(1300, 790, 1.15)
    b += anton(1080, 830, 1.28, -1, arm=[(10, 62), (-6, 106)], arm2=[(6, 60), (30, 78)])
    b += lavretsky(800, 850, 1.3, 1, arm=[(22, 60), (46, 20)], arm2=[(0, 60), (4, 110)])
    return b


def apraksey(x, y, s=1.0):
    return lean(peasantwoman(x, y, s, -1, dress="#6a5a4a", hair="#9a9488", arm=[(10, 60), (-4, 100)], arm2=[(0, 60), (-16, 96)]), x, y, 8)


# ------------------------------------------------------------------ chapters XX-XXIII
def window_stillness():
    b = wall("#b0a484", "#a09474", "#4a3424", 660) + rect(0, 0, W, 90, "#6a5a44") + rect(0, 82, W, 12, "#4a3a28") + rect(500, 0, 30, 82, "#4a3a28")
    out = vgrad(760, 150, 640, 420, "#6eaee4", "#e8f2ee") + clouds(131, 3, 160, 260, "#ffffff", .6) + hill(380, "#7a9a64", 132, 10) + rect(760, 460, 640, 120, "#6a8a48") + tree(1300, 470, 260, seed=133)
    out += nettles(134, 480, 580, 36, 1400, 760) + "".join(swallow(900 + k * 150, 250 + (k * 71) % 130, 1.3, 1 if k % 2 else -1) for k in range(4)) + rect(760, 470, 640, 14, "#7a6a50", e=op(.3))
    b += open_window(760, 150, 640, 420, out, "#3a2618", leaf=True) + glow(1080, 360, 700, "#fff4d0", .18)
    b += chair(520, 800, 1.5, "#4a2e1c")
    b += lavretsky(480, 800, 1.5, 1, sit=True, seat=None, arm=[(50, 50), (84, 6)], arm2=[(10, 60), (40, 100)])
    b += bee(300, 130) + path("M200 150 q60 -30 100 -20", "none", "#8a7a5a", 2, op(.4))
    b += rug(900, 840, 520, "#6a4a3a")
    return b


def anton_tales():
    b = wall("#6a5238", "#5a4228", "#3a2616", 650) + rug(780, 840, 760, "#5a3a3a")
    out = vgrad(120, 130, 240, 340, "#2a2c58", "#e0a070") + tree(200, 440, 240, seed=141, leaf=("#1e2a24", "#2a3a2e", "#1a241e"))
    b += open_window(120, 130, 240, 340, out, "#3a2618", leaf=False) + portrait(720, 120, 190, 250, wreath=True)
    b += g(table(0, 0, 250, 120, "#7a5a3a"), 640, 640, 1.0) + candle(640, 646, 1.1) + cup(560, 650) + g(path("M0 0 C14 -4 26 -14 34 -22", "none", "#4a2a18", 8) + circ(38, -26, 10, "#4a2a18"), 700, 646, 1.0)
    b += glow(640, 560, 700, "#ffc873", .34)
    b += chair(440, 780, 1.4, "#4a2e1c") + lavretsky(420, 780, 1.4, 1, sit=True, arm=[(30, 40), (62, 14)], arm2=[(10, 60), (40, 100)])
    b += line(420 + 70 * 1.4 * 1.04, 780 - 232 * 1.4 * 1.04 + 20, 420 + 90 * 1.4 * 1.04, 780 - 232 * 1.4 * 1.04 + 26, "#2a1a10", 5) + smoke(500, 780 - 232 * 1.4 * 1.04 + 10, 5)
    b += rect(1290, 190, 230, 470, "#2a1a10") + rect(1302, 202, 206, 458, "#4a3220")
    b += anton(1180, 830, 1.4, -1, arm=[(-8, 62), (-18, 112)], arm2=[(-10, 62), (-24, 108)])
    return b


def anton_divorce():
    b = rect(0, 0, W, H, "#2a1c16") + wall("#4a3426", "#3e2a1e", "#2a1a12", 680) + glow(800, 560, 900, "#ffc873", .3)
    out = vgrad(1260, 120, 220, 340, "#0e1230", "#2a2c58") + "".join(circ(1280 + k * 41 % 190, 150 + (k * 67) % 200, 2.2, "#f4efe0") for k in range(7))
    b += open_window(1260, 120, 220, 340, out, "#2a1a10", leaf=False)
    b += g(table(0, 0, 190, 150, "#7a5a3a"), 800, 640, 1.2) + candle(800, 646, 1.5)
    b += armchair(1140, 900, 1.6, "#5a3a34", -1) + lavretsky(1100, 900, 1.6, -1, sit=True, arm=[(30, 56), (84, 40)], arm2=[(10, 60), (30, 100)])
    b += anton(420, 890, 1.55, 1, tilt=18, arm=[(10, 60), (-14, 22)], arm2=[(-4, 60), (-10, 40)])
    b += g(ell(0, 0, 36, 9, "#5a4a3a") + rect(-24, -16, 48, 16, "#5a4a3a", 5), 420 + 6, 890 - 132 * 1.55 * .92 - 4, 1.0) if False else ""
    return b


def lemm_night_walk():
    b = starsky(151, 90, 560, "#0a0e2c", "#2e3060") + moon(1320, 140, 54) + hill(500, "#141a2c", 152, 14)
    b += rect(0, 540, W, 360, "#1a2030") + path("M0 700 L1600 700 L1600 900 L0 900 Z", "#2a2c3a") + tufts(153, 560, 690, 20, "#2a3a30")
    b += tree(1100, 700, 460, seed=154, leaf=("#1e2e28", "#243a2e", "#18261e")) + tree(60, 700, 520, seed=155, leaf=("#1e2e28", "#243a2e", "#18261e"))
    b += house(400, 700, 1.6, wall_="#6a6a78", roof="#2a3a3a", lit=True) + glow(420, 560, 420, "#ffc873", .25)
    b += fence(150, 760, 760, "#3a3a46") + rect(0, 790, W, 110, "#322e34")
    b += rect(0, 0, W, H, "#0a1030", e=op(.18))
    b += lemm(980, 860, 1.5, 1, coat="#7a6448", arm=[(-4, 62), (-8, 108)], arm2=[(10, 64), (22, 100)]) + lean(lemm(980, 860, 0, 1), 980, 860, 0) if False else ""
    b += lean(lemm(930, 860, 1.5, 1, coat="#7a6448", arm=[(10, 64), (26, 100)], arm2=[(-4, 62), (-8, 108)]), 930, 860, 6)
    b += lavretsky(1150, 870, 1.4, 1, coat="#5a6a55", arm=[(16, 66), (22, 112)], arm2=[(-6, 60), (-2, 110)])
    bk, fr = carriage(1420, 760, .5, -1)
    b += bk + fr + horse(1330, 764, .4, -1)
    return b


def calash_stars():
    b = starsky(161, 170, 700, "#080c26", "#2a2e60")
    r = R(162)
    b += "".join(ell(r.uniform(300, 1300), r.uniform(60, 340), r.uniform(60, 160), r.uniform(8, 20), "#c8cce8", op(.07)) for _ in range(14))
    b += hill(620, "#10162a", 163, 16) + tree(90, 760, 520, seed=164, leaf=("#18241e", "#1e2e26", "#121c18")) + tree(1520, 760, 460, seed=165, leaf=("#18241e", "#1e2e26", "#121c18"))
    b += rect(0, 720, W, 180, "#1c2030") + path("M0 800 C500 780 1100 800 1600 770", "none", "#2e3040", 90) + tufts(166, 730, 770, 20, "#2a3a2e")
    bk, fr = carriage(650, 840, 1.65, 1, hood=True, cushion="#4a3a5a")
    b += bk + lemm(650 + 60 * 1.65, 840 - 96 * 1.65, 1.35, 1, sit=True, tilt=-14, coat="#7a6448", arm=[(10, 50), (20, 80)], arm2=[(-6, 56), (14, 90)])
    b += lavretsky(650 - 70 * 1.65, 840 - 96 * 1.65, 1.35, 1, sit=True, arm=[(20, 60), (50, 90)], arm2=[(8, 56), (30, 100)]) + fr
    b += horse(1250, 850, 1.05, 1, "#3a2418") + line(650 + 290 * 1.65, 840 - 78 * 1.65, 1250, 840 - 150, "#0a0a10", 4)
    b += man(650 + 160 * 1.65, 840 - 96 * 1.65 - 70, 1.0, 1, coat="#2a2a34", hair="#3a2a1a", sit=True, wide=.9)
    b += glow(650 + 190 * 1.65, 840 - 140 * 1.65, 160, "#ffc873", .25) + rect(0, 0, W, H, "#0a1030", e=op(.14))
    return b


def study_nightingale():
    b = rect(0, 0, W, H, "#241a18") + wall("#4a3a30", "#3e2e26", "#241810", 690)
    out = vgrad(500, 80, 620, 520, "#8a86b0", "#f4c8a0", "#fbe3bc") + "".join(circ(520 + (k * 97) % 580, 100 + (k * 53) % 140, 2, "#f4efe0", op(.6)) for k in range(7))
    out += hill(430, "#8a96a0", 171, 10) + tree(620, 520, 360, seed=172, leaf=("#6a7a78", "#7a8a84", "#5a6a68")) + tree(960, 540, 420, seed=173, leaf=("#6a7a78", "#7a8a84", "#5a6a68")) + rect(500, 500, 620, 100, "#6a7a70", e=op(.8))
    out += g(ell(0, 0, 18, 12, "#6a5a4a") + circ(14, -8, 8, "#6a5a4a") + path("M20 -8 l12 -2 l-10 6 Z", "#8a6a3a") + path("M-14 0 L-40 14", "none", "#6a5a4a", 7), 830, 330, 1.3)
    out += "".join(path(f"M{860 + k * 34} {290 - k * 24} q8 -24 22 -14 q4 8 -8 12", "#2a1a30", "#2a1a30", 3, op(.6)) for k in range(3))
    b += open_window(500, 80, 620, 520, out, "#2a1a10", leaf=True) + glow(810, 330, 620, "#ffe0b0", .25)
    b += rect(80, 560, 330, 130, "#3a2616") + rect(100, 690, 20, 150, "#3a2616") + rect(370, 690, 20, 150, "#3a2616") + paper_sheet(260, 552, 150, 100, -4) + candle(150, 560, .6)
    b += chair(1200, 820, 1.6, "#4a2e1c", -1) if False else ""
    b += chair(1270, 820, 1.6, "#4a2e1c", -1) + lavretsky(1260, 820, 1.55, -1, sit=True, arm=[(30, 40), (60, 90)], arm2=[(50, 36), (86, 16)])
    b += rect(0, 0, W, H, "#10101c", e=op(.18))
    return b


def lemm_bedside():
    b = wall("#8a8c8c", "#7c7e7e", "#4a3a2a", 700) + rect(0, 0, W, H, "#7a86a0", e=op(.16))
    b += rect(1020, 180, 280, 300, "#4a3a2a") + vgrad(1036, 196, 248, 268, "#aab4c4", "#d8d8d0") + line(1160, 196, 1160, 464, "#4a3a2a", 8) + line(1036, 300, 1284, 300, "#4a3a2a", 8) + glow(1160, 340, 520, "#dcdcd0", .22)
    b += sunbeams(["M1036 464 L1284 464 L1500 900 L900 900 Z"], .12, "#d8dce8")
    b += rect(70, 180, 150, 360, "#5a3a22", 4) + ell(145, 420, 60, 80, "#a87a3a") + rect(138, 180, 14, 150, "#5a3a22") + path("M120 380 L170 380", "none", "#3a2616", 4)
    b += bed(560, 830, 1.5, "#5a5a6a", "#d8d4c8", -1) if False else ""
    b += bed(1230, 830, 1.35, "#5a5a6a", "#d8d4c8")
    b += lemm(860, 805, 1.55, 1, sit=True, tilt=6, coat="#7a6a58", arm=[(30, 50), (84, 70)], arm2=[(0, 60), (44, 78)])
    b += stool(1010, 820, 1.2) + candle(1010, 722, .7) if False else ""
    b += g(rect(-60, -20, 120, 20, "#4a3a2a") + rect(-50, 0, 10, 130, "#4a3a2a") + rect(40, 0, 10, 130, "#4a3a2a"), 330, 690, 1.0) + candle(330, 670, .8) + glow(330, 620, 220, "#ffc873", .14)
    # music book on his knees
    b += paper_sheet(860 + 90 * 1.55 * .9 + 20, 805 - 138 * 1.55 + 10, 140, 90, -10, "#e8e0cc") + "".join(line(860 + 80 + k * 12, 805 - 205 + k * 2 + 6, 860 + 150 + k * 12, 805 - 205 + k * 2 + 6, "#2a2018", 2) for k in range(3)) if False else ""
    b += rug(760, 860, 560, "#4a3a3a")
    return b


def tea_under_linden():
    b = vgrad(0, 0, W, 560, "#9ccaf0", "#f4f6ee") + clouds(181, 3, 40, 180, "#ffffff", .5) + hill(470, "#80a068", 182, 14) + grass(500, ("#82aa56", "#4a7436"), 183, 60)
    # lime-tree
    b += path("M840 780 C860 640 820 520 850 330 L1010 330 C1040 520 1000 660 1040 780 Z", "#3a2a1e")
    r = R(184)
    for _ in range(40):
        b += ell(930 + r.uniform(-520, 520) * (1 - abs(r.uniform(-1, 1)) * .3), 220 + r.uniform(-150, 160), r.uniform(90, 170), r.uniform(60, 110), r.choice(["#3a6a2e", "#4a7a36", "#2e5a28", "#58883e"]))
    b += tree(120, 640, 400, seed=185) + tree(1520, 650, 380, seed=186)
    b += "".join(ell(500 + r.uniform(0, 900), 720 + r.uniform(0, 160), r.uniform(26, 70), r.uniform(8, 16), "#f4f0a0", op(.22)) for _ in range(14))
    b += g(table(0, 0, 230, 120, "#7a5a3a"), 640, 700, 1.2) + samovar(660, 704, .8) + cup(580, 708, 1.1) + cup(740, 712, 1.0)
    b += g(rect(-100, -60, 200, 14, "#6a4a2a") + rect(-100, -150, 200, 10, "#6a4a2a") + rect(-92, -140, 10, 90, "#6a4a2a") + rect(82, -140, 10, 90, "#6a4a2a") + rect(-90, -46, 10, 46, "#6a4a2a") + rect(80, -46, 10, 46, "#6a4a2a"), 440, 840, 1.1)
    b += lavretsky(430, 835, 1.35, 1, sit=True, arm=[(30, 50), (70, 80)], arm2=[(10, 60), (40, 100)])
    b += lemm(1150, 860, 1.5, -1, arm=[(30, 20), (70, -60)], arm2=[(10, 24), (40, -30)], coat="#6a5440")
    return b


def dinner_invitation():
    b = wall("#9a8a68", "#8a7a58", "#4a3424", 650) + rug(800, 850, 700, "#5a3a3a")
    out = vgrad(100, 130, 260, 350, "#aed2f0", "#eef4ea") + tree(240, 460, 260, seed=191)
    b += open_window(100, 130, 260, 350, out, "#3a2618", leaf=False) + frame(1150, 150, 220, 170, "#5a5a68") + frame(1420, 200, 120, 160, "#4a5a50")
    b += chair(520, 840, 1.4, "#4a2e1c") + lavretsky(510, 840, 1.45, 1, sit=True, seat=None, arm=[(30, 40), (70, 70)], arm2=[(10, 60), (40, 100)])
    b += chair(1090, 840, 1.4, "#4a2e1c", -1) + lemm(1080, 840, 1.55, -1, sit=True, tilt=22, coat="#6a5440", arm=[(40, 50), (70, 76)], arm2=[(10, 60), (34, 90)])
    b += g(table(0, 0, 560, 190, "#ece4d0"), 800, 600, 1.0)
    b += plate(640, 632, "#b8602c", 1.0) + plate(960, 636, "#c89048", .95) + g(rect(-12, -70, 24, 70, "#2a3a2a", 4) + rect(-8, -92, 16, 28, "#2a3a2a"), 800, 624, 1.0) + cup(740, 634, .9) + cup(860, 636, .9)
    b += glow(800, 500, 500, "#ffe8b8", .16)
    return b


def road_to_town():
    b = vgrad(0, 0, W, 520, "#6eaee6", "#f2f6ee") + glow(1330, 110, 260, "#fff8d8", .65) + clouds(201, 5, 70, 260, "#ffffff", .75) + hill(470, "#8aaa72", 202, 12)
    b += rect(0, 480, W, 420, "#8ab45a") + "".join(path(f"M{x} 560 L{x+600} 900", "none", c, 70, op(.4)) for x, c in ((-300, "#a8c85a"), (100, "#7ab050"), (700, "#c8c868")))
    # distant town
    b += "".join(rect(980 + k * 56, 440 - (k * 37) % 40, 44, 40 + (k * 37) % 40, c) for k, c in zip(range(8), ["#e8dcc0", "#d8c8a8", "#f0e4c8", "#c8b898", "#e8dcc0", "#d8c8a8", "#f0e4c8", "#e0d0b0"])) + far_church(1180, 442, .6) + far_church(1000, 450, .4, "#d8d0c0")
    # old house with blossoming garden at left
    b += old_house(240, 560, .62, shutters=False)
    r = R(203)
    for gx in (70, 160, 330, 420):
        b += path(f"M{gx-6} 580 L{gx+4} 520 L{gx+10} 580 Z", "#3a2a1e") + "".join(ell(gx + r.uniform(-40, 40), 500 + r.uniform(-24, 20), r.uniform(18, 34), r.uniform(14, 24), r.choice(["#f8e8f0", "#f0d0dc", "#ffffff", "#e8f0d8"])) for _ in range(9))
    b += path("M520 540 C700 620 520 700 700 780 C820 830 700 880 560 900 L1460 900 C1180 840 1260 780 1120 700 C1000 640 1060 580 900 540 Z", "#d2bc8a") + path("M600 560 C700 620 560 700 740 780", "none", "#b8a070", 6, op(.4))
    b += "".join(ell(1000 + k * 22, 830 - k * 4, 60 - k * 6, 18, "#e0cfa4", op(.4)) for k in range(0))
    b += dust(204, 0, 0, 0, 1, 1)
    bk, fr = carriage(520, 830, 1.1, 1)
    b += bk + man(520 + 14, 830 - 96 * 1.1, .85, 1, coat="#44503f", hair="#4a3020", wide=1.25, sit=True, arm=[(20, 60), (40, 80)], arm2=[(6, 60), (26, 96)]) + fr
    b += horse(930, 842, .86, 1, "#5a3420") + horse(1100, 836, .82, 1, "#8a6a44") + line(520 + 290 * 1.1, 830 - 78 * 1.1, 900, 760, "#17121a", 4)
    b += man(520 + 160 * 1.1, 830 - 96 * 1.1 - 56, .78, 1, coat="#3a3a48", hair="#5a4a38", sit=True, wide=.9)
    b += "".join(ell(300 - k * 34, 850 - k * 2, 70 - k * 4, 26 - k, "#e0d0a4", op(.35 - k * .05)) for k in range(5))
    return b

PICS = {}
PICS.update({"04_"+n: globals()[n] for n in "kalitin_porch_morning drawing_room_marya marfa_room_household marfa_lavretsky_talk snuffbox_tease marfa_farewell tarantass_steppe steppe_thought_liza arrival_vasilyevskoye anton_greets house_opened glafira_house_rooms window_stillness anton_tales anton_divorce lemm_night_walk calash_stars study_nightingale lemm_bedside tea_under_linden dinner_invitation road_to_town".split()})

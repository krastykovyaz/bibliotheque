from cast import *


# ------------------------------------------------------------------ shared helpers
def darken(inner, o=.6, col="#05060f"):
    return inner + rect(0, 0, W, H, col, 0, op(o))


def lying(x, y, s=1.0, flip=1, coat="#5a5a60", hair="#201a1c", beard=("#3a3234", 26), shirt=None, length=250):
    """A figure lying on his back, head at the left (x,y = the head); face up."""
    b = path(f"M30 -26 C90 -40 {length-40} -36 {length} -22 L{length} 16 C{length-60} 24 80 24 30 14 Z", shirt or coat)
    b += g(head(0, 0, hair, "long", beard), 0, 0, 1) .replace("<g ", '<g ', 1)
    b = path(f"M30 -26 C90 -40 {length-40} -36 {length} -22 L{length} 16 C{length-60} 24 80 24 30 14 Z", shirt or coat)
    b += f'<g transform="rotate(-90 0 0)">{head(0, 0, hair, "long", beard)}</g>'
    b += limb(f"M60 -10 L130 6 L190 -4", coat, 18) + hand(190, -4)
    return g(b, x, y, s, flip)


def reeds(seed, x0, x1, yb, h0, h1, n, cols=("#4a6a34", "#5a7a3a", "#3a5a2c", "#6a8a44"), lean=18, w=(3, 6)):
    r = R(seed)
    out = ""
    for _ in range(n):
        x = r.uniform(x0, x1)
        h = r.uniform(h0, h1)
        b = r.uniform(-lean, lean)
        wd = r.uniform(*w)
        out += path(f"M{x:.0f} {yb} Q{x+b*.3:.0f} {yb-h*.55:.0f} {x+b:.0f} {yb-h:.0f}", "none", r.choice(cols), wd)
        if r.random() < .35:
            out += ell(x + b, yb - h, 4, 14, "#6a4a30")
        if r.random() < .3:
            out += path(f"M{x+b*.4:.0f} {yb-h*.5:.0f} q{r.choice([-1,1])*30} -18 {r.choice([-1,1])*44} -6", "none", r.choice(cols), 3)
    return out


def gulls(pts, col="#f4f0e8"):
    return "".join(path(f"M{x} {y} q{s*.5:.0f} {-s*.45:.0f} {s} 0 q{s*.5:.0f} {-s*.45:.0f} {s} 0", "none", col, 3) for x, y, s in pts)


def ripples(seed, y0, y1, n, col="#ffffff", o=.18, wmax=160):
    r = R(seed)
    out = ""
    for _ in range(n):
        y = r.uniform(y0, y1)
        k = (y - y0) / (y1 - y0 + 1) + .3
        x = r.uniform(0, W)
        out += line(x, y, x + r.uniform(30, wmax) * k, y, col, r.uniform(1.5, 3) * k, op(f"{r.uniform(.4, 1)*o:.2f}"))
    return out


def lilies(seed, n, y0, y1, x0=0, x1=W):
    r = R(seed)
    out = ""
    for _ in range(n):
        x, y = r.uniform(x0, x1), r.uniform(y0, y1)
        k = .5 + (y - y0) / (y1 - y0 + 1)
        out += ell(x, y, 34 * k, 9 * k, "#2f4a30") + ell(x + 6 * k, y - 2 * k, 30 * k, 7 * k, "#3d5a3a")
        if r.random() < .4:
            out += ell(x - 4 * k, y - 8 * k, 10 * k, 7 * k, "#f6f2ea") + ell(x + 6 * k, y - 9 * k, 8 * k, 6 * k, "#fbf8f0")
    return out


def boat(x, y, s=1.0, figs="", oars=None, hull="#4a3022", cover=""):
    """Rowing boat, bow to the right, waterline at y; figs drawn inside it (feet at -14), stern at the left."""
    inner = ell(0, 22, 300, 14, "#000", op(.25))
    inner += figs
    inner += path("M-270 -44 C-250 10 -150 26 0 26 C150 26 250 12 300 -64 C250 -22 150 -30 0 -32 C-150 -32 -250 -38 -270 -44 Z", hull)
    inner += path("M-270 -44 C-150 -32 150 -30 300 -64 L300 -58 C150 -24 -150 -26 -270 -38 Z", "#8a5a38")
    if cover:
        inner += cover
    if oars == "row":
        inner += line(40, -150, -40, 50, "#6a4a30", 6) + path("M-34 36 L-56 70 L-30 66 Z", "#6a4a30") + line(10, -150, 110, 56, "#6a4a30", 6)
    elif oars == "shipped":
        inner += line(-120, -52, 180, -62, "#6a4a30", 6) + line(-120, -46, 180, -54, "#5a3a26", 5)
    return g(inner, x, y, s)


def sunglow_water(h, col, o=.5):
    return glow(W * .5, h + 40, 900, col, o)


# ------------------------------------------------------------------ chapter XX: the Club
def p20a():
    b = rect(0, 0, W, 640, "#d8cdb2") + rect(0, 560, W, 80, "#00000014") + rect(0, 556, W, 8, "#a89878")
    b += vgrad(0, 640, W, 260, "#a8825a", "#5a3e2a")
    b += "".join(line(800 + (x - 800) * .5, 640, x, H, "#3a2416", 3, op(.3)) for x in range(-500, 2200, 150))
    # window, strong light
    b += rect(150, 110, 380, 400, "#5a4430", 6) + vgrad(166, 126, 348, 368, "#e8f0f6", "#fbf6dc") + line(340, 126, 340, 494, "#5a4430", 10) + line(166, 270, 514, 270, "#5a4430", 8)
    b += tree(260, 494, 170, seed=3) + tree(420, 494, 130, seed=4)
    b += path("M150 510 L620 640 L1020 900 L330 900 L120 640 Z", "#fff4c8", op(.28))
    b += glow(340, 300, 600, "#fff4d0", .4)
    # shelf and picture on wall
    b += frame(760, 130, 220, 150, "#6a6048") + frame(1060, 150, 160, 120, "#5a6a58") + rect(1300, 80, 120, 440, "#bdb298") + rect(1310, 90, 100, 420, "#cdc3a8")
    # other tables with officers
    for tx, col in ((1190, "#e6dfcc"), (1440, "#e6dfcc")):
        b += table(tx, 600, 190, 150, col)
    b += cup(1160, 600, .8) + cup(1230, 598, .8) + plate(1440, 598, "#b8602c", .7)
    b += officer(1130, 590, .6, 1, hair="#4a3624", moust="#4a3624", sit=True, seat="#5a3a26") + officer(1250, 590, .6, -1, hair="#241a14", moust="#241a14", sit=True, seat="#5a3a26")
    b += table(1190, 600, 190, 150, "#e6dfcc") + cup(1160, 600, .8) + cup(1230, 598, .8)
    b += sliva(1480, 590, .6, -1, sit=True, seat="#5a3a26") + table(1440, 600, 190, 150, "#e6dfcc") + plate(1440, 598, "#b8602c", .7)
    # romashov at the window table
    b += table(640, 640, 280, 220, "#ece5d2") + cup(740, 640, 1.0)
    b += romashov(560, 800, 1.0, 1, hat=False, sit=True, seat="#5a3a26", arm=[(40, 80), (100, 40)], arm2=[(30, 90), (110, 56)])
    b += table(640, 640, 280, 220, "#ece5d2") + cup(740, 640, 1.0)
    b += path("M600 575 L704 560 L728 624 L630 640 Z", "#e8e4d6") + "".join(line(614 + i * 4, 584 + i * 10, 700 + i * 4, 574 + i * 10, "#9a9a92", 2) for i in range(4))
    b += rect(0, 0, W, H, "#fff4c8", op(.05))
    return svg(b)


def hall(evening=False, dust=True):
    wallc = "#a89c82" if not evening else "#a08868"
    b = rect(0, 0, W, 560, wallc) + rect(0, 520, W, 40, "#00000030") + vgrad(0, 560, W, 340, "#8a6a48" if not evening else "#7a5a3a", "#3a281c")
    b += "".join(line(800 + (x - 800) * .45, 560, x, H, "#2a1a10", 3, op(.3)) for x in range(-700, 2400, 140))
    # tall windows high on the far wall (backs of judges to the light)
    sk = ("#eef4f8", "#fff6d8") if not evening else ("#f0a868", "#fbd490")
    for wx in (260, 620, 980, 1340):
        b += rect(wx - 6, 60, 212, 330, "#4a3a2a", 4) + vgrad(wx, 70, 200, 310, *sk) + line(wx + 100, 70, wx + 100, 380, "#4a3a2a", 8) + line(wx, 200, wx + 200, 200, "#4a3a2a", 6)
    b += glow(800, 230, 900, "#fff0c0" if not evening else "#ffb060", .3)
    # light slanting on the floor
    if dust:
        for wx in (260, 980):
            b += path(f"M{wx} 400 L{wx+200} 400 L{wx+520} 900 L{wx+120} 900 Z", "#fff4c8" if not evening else "#ffb468", op(.16))
    return b


def judges(y=470, n=True):
    tc = "#2a5a34"
    b = ""
    seats = [(300, lekh), (520, None), (760, "mig"), (1010, None), (1240, None), (1440, None)]
    cast = [
        lambda x: lekh(x, y, .52, 1, hat=False, sit=True, seat="#3a2a20"),
        lambda x: officer(x, y, .52, 1, hair="#241a14", moust="#241a14", sit=True, seat="#3a2a20"),
        lambda x: officer(x, y, .56, 1, hair="#b8b4aa", moust="#b8b4aa", wide=1.45, tall=.9, sit=True, seat="#3a2a20"),
        lambda x: osadchy(x, y, .52, 1, sit=True, seat="#3a2a20"),
        lambda x: peterson(x, y, .52, 1, sit=True, seat="#3a2a20"),
        lambda x: officer(x, y, .52, 1, hair="#5a4632", moust="#5a4632", sit=True, seat="#3a2a20"),
    ]
    for (x, _), f in zip(seats, cast):
        b += f(x)
    return b


def judges_table(y=470):
    return rect(150, y - 28, 1300, 70, "#2f6038") + rect(150, y - 32, 1300, 8, "#3f7a48") + rect(150, y + 38, 1300, 14, "#1f4226") + rect(190, y + 50, 16, 80, "#2a1a10") + rect(1394, y + 50, 16, 80, "#2a1a10")


def p20b():
    b = hall()
    b += darken("", .0)
    b += judges() + judges_table()
    b += rect(150, 470 - 60, 1300, 30, "#000", op(.0))
    # shadow over judges (backlit)
    b += rect(140, 330, 1320, 230, "#0a0c10", op(.22))
    b += cap(1000, 880, 1.0, 1) * 0
    b += romashov(800, 860, 1.25, -1, hat=False, arm=[(-10, 70), (-4, 112)], arm2=[(-4, 70), (6, 112)])
    b += rect(0, 0, W, H, "#10141c", op(.12))
    return svg(b)


def p20d():
    b = vgrad(0, 0, W, 520, "#a8c8e0", "#f2e8c8") + glow(1250, 160, 500, "#fff2c0", .5)
    # houses behind
    b += house(330, 500, .9, "#e2d8c0", "#7a4a3a") + house(1250, 500, .75, "#d8cdb0", "#3f6a4a")
    b += tree(700, 560, 340, seed=6) + tree(900, 560, 280, seed=8) + tree(1500, 520, 300, seed=2)
    b += vgrad(0, 520, W, 380, "#d8c090", "#a88858")
    b += tufts(4, 560, 640, 14, "#6a7a3a")
    # garden ground behind the fence and street
    b += rect(520, 520, 780, 140, "#5a7a3a", 0, op(.55))
    # townspeople peeping
    b += rect(60, 330, 70, 90, "#2a2630") + circ(95, 375, 20, SKIN, op(.9)) + path("M72 372 C72 346 118 346 118 372 Z", "#4a3a30")
    b += rect(1360, 430, 70, 24, "#00000000")
    # Katya behind the fence
    b += lady(1030, 740, 1.12, -1, hair="#5a3a28", dress="#f2e6d6", arm=[(-30, 60), (-62, 24)], arm2=[(-14, 70), (-34, 60)])
    b += rect(990, 725, 80, 16, "#7a5a3a")
    b += circ(902, 478, 8, "#3a5aa8") + path("M902 484 Q930 520 1000 520", "none", "#3a5aa8", 3)
    # fence in front of her legs
    b += rect(700, 700, 800, 16, "#6a5238") + rect(700, 770, 800, 14, "#6a5238")
    for x in range(700, 1500, 40):
        b += rect(x, 650, 24, 200, "#8a6c48") + path(f"M{x} 650 L{x+12} 632 L{x+24} 650 Z", "#8a6c48")
    b += romashov(610, 860, 1.12, 1, arm=[(30, 40), (80, 32)], arm2=[(14, 70), (24, 112)])
    # gate post left of fence
    b += rect(670, 600, 36, 260, "#6a5238")
    return svg(b)


def p20e():
    b = hall(evening=True)
    b += judges() + judges_table() + rect(140, 330, 1320, 230, "#2a1008", op(.22))
    # paper in Migunov's hands and spectacles case
    b += rect(740, 420, 70, 48, "#f2eddc") + rect(776, 480, 26, 12, "#2a1a10")
    b += nikolaev(690, 860, 1.2, 1, hat=False) + g(ell(16, -306, 9, 7, "#7a4a6a", op(.75)), 690, 860, 1.2)
    b += romashov(900, 860, 1.2, -1, hat=False)
    b += rect(0, 0, W, H, "#ff9a50", op(.07))
    return svg(b)


# ------------------------------------------------------------------ chapter XXI: Nazansky
def p21a():
    b = wall("#8a7a5a", "#7a6a4c", "#4a3424", 640)
    b += rect(0, 0, W, 640, "#000", op(.12))
    b += window(1050, 110, 280, 330, ("#c8b898", "#e8c890"), rain=False, curtain="#5a4a3a", garden=False)
    b += path("M1030 450 L1380 450 L1560 900 L700 900 Z", "#ffcf88", op(.14))
    # open cupboard with bottles
    b += rect(150, 250, 260, 400, "#4a2e1c", 4) + rect(166, 266, 228, 368, "#241810") + rect(166, 380, 228, 8, "#4a2e1c") + rect(166, 500, 228, 8, "#4a2e1c")
    for i, x in enumerate((190, 240, 290, 340)):
        b += rect(x, 320, 22, 60, "#2e5a3a" if i % 2 else "#5a3a22", 4) + rect(x + 6, 300, 10, 22, "#2e5a3a" if i % 2 else "#5a3a22")
    b += rect(200, 450, 24, 50, "#cfd6e4", op(.8), "") if False else rect(200, 442, 24, 58, "#6a7a8a", 4) + rect(260, 452, 20, 48, "#cfd6e4", 4) + rect(300, 468, 40, 32, "#4a5a6a", 6)
    b += rect(140, 240, 20, 420, "#3a2416") + path("M160 250 L40 330 L40 600 L160 640 Z", "#4a2e1c")
    b += frame(560, 190, 150, 120, "#5a5040")
    b += bed(820, 780, 1.15, "#4a4a4c", "#cfc8b4")
    b += lying(700, 662, 1.0, 1, coat="#c8c2b2", shirt="#d6d0c0", length=300)
    b += rect(640, 720, 400, 18, "#000", op(.0))
    b += romashov(1000, 830, 1.0, -1, hat=False, sit=True, seat="#5a3a26", arm=[(-30, 80), (-70, 60)], tilt=-6)
    b += rect(1180, 760, 150, 18, "#5a3a26") + rect(1190, 778, 14, 80, "#5a3a26") + rect(1306, 778, 14, 80, "#5a3a26")
    b += rect(0, 0, W, H, "#241810", op(.14))
    return svg(b)


def water_scene(top, mid, bot, wtop, wbot, horizon=430):
    b = vgrad(0, 0, W, horizon, top, mid, bot) + vgrad(0, horizon, W, H - horizon, wtop, wbot)
    return b


def p21b():
    b = water_scene("#8aa8d0", "#e8c8a0", "#f6dcb0", "#9ab8c8", "#4a6a70", 400)
    b += glow(900, 380, 700, "#ffe0a0", .45)
    b += hill(396, "#5a7a48", 31, 8) + rect(0, 396, W, 12, "#4a6a3a")
    # mill on the left bank: huge red turbine mill
    b += rect(60, 180, 520, 228, "#a8432e") + path("M40 184 L320 90 L600 184 Z", "#5a3228") + rect(130, 240, 36, 60, "#2a2428") + rect(230, 240, 36, 60, "#2a2428") + rect(330, 240, 36, 60, "#2a2428") + rect(430, 240, 36, 60, "#2a2428")
    b += rect(110, 320, 36, 60, "#2a2428") + rect(230, 320, 36, 60, "#2a2428") + rect(330, 320, 36, 60, "#2a2428") + rect(520, 130, 40, 280, "#7a3226") + rect(510, 120, 60, 16, "#4a2a22")
    b += rect(40, 396, 570, 16, "#5a5a5a")  # dam
    b += ell(320, 420, 300, 10, "#000", op(.18))
    # right bank: bathing-houses
    b += rect(1180, 330, 130, 74, "#8a6a4a") + path("M1170 332 L1245 290 L1320 332 Z", "#5a4a3a") + rect(1360, 340, 110, 64, "#7a5a3c") + path("M1350 342 L1415 304 L1480 342 Z", "#4a3a30")
    b += rect(1130, 402, 400, 8, "#5a4a38") + "".join(rect(1140 + i * 44, 410, 8, 30, "#4a3a2c") for i in range(9))
    b += hill(430, "#4a6a3a", 5, 6)
    b += ripples(4, 440, 880, 40, "#ffffff", .28)
    b += reeds(7, 0, 240, 760, 100, 220, 40) + reeds(8, 1380, 1600, 740, 80, 200, 40)
    b += lilies(9, 22, 600, 880, 0, W)
    b += boat(1000, 700, .52, romashov(40, -14, 1.0, -1, hat=False, sit=True, arm=[(30, 70), (60, 110)], arm2=[(30, 70), (60, 110)]) + nazansky(-200, -14, 1.0, 1, sit=True), oars="row", cover=path("M-250 -50 C-200 -90 -120 -70 -80 -48 Z", "#6a6a5a"))
    b += ripples(11, 700, 780, 8, "#ffffff", .3, 220)
    return svg(b)


def p21d():
    b = water_scene("#5a7ac0", "#f0a888", "#f8d098", "#e89898", "#3a4a78", 400)
    b += glow(700, 396, 800, "#ffd8a0", .5)
    b += hill(398, "#4a5a60", 41, 6)
    for mx, ms in ((250, .7), (560, .5), (1120, .6), (1420, .8)):
        b += g(rect(-9, -70, 18, 70, "#2a2630") + path("M-14 -70 L14 -70 L0 -100 Z", "#2a2630") + "".join(line(0, -80, 52 * c, -80 + 52 * d, "#2a2630", 4) for c, d in ((1, -1), (-1, 1), (1, 1), (-1, -1))), mx, 402, ms)
    b += ripples(12, 410, 880, 50, "#ffe0d0", .3)
    b += rect(0, 440, W, 40, "#f4a0a0", op(.25))
    b += reeds(13, 0, 130, 820, 90, 190, 24, cols=("#3a4a38", "#4a5a40")) + reeds(14, 1470, 1600, 820, 90, 190, 24, cols=("#3a4a38", "#4a5a40"))
    b += boat(780, 780, .85, romashov(40, -14, 1.0, -1, hat=False, sit=True, arm=[(30, 70), (60, 110)], arm2=[(30, 70), (60, 110)]) + nazansky(-200, -14, 1.0, 1, sit=True, arm=[(14, -4), (30, -60)], arm2=[(20, -30), (36, -80)], tilt=0), oars="row", hull="#3a2a24")
    b += ell(800, 790, 280, 14, "#2a2a50", op(.35))
    return svg(b)


def p21f():
    b = vgrad(0, 0, W, 900, "#7a9a58", "#3a5a30", "#1a2a1c")
    b += rect(560, 0, 420, 260, "#c8d0d6", 0, op(.0)) + vgrad(540, 0, 520, 300, "#bcc6d0", "#d8d4c8")
    b += rect(0, 620, W, 280, "#2a3a34") + vgrad(0, 560, W, 340, "#4a5a4a", "#1a2a26")
    b += reeds(21, 0, 560, 640, 500, 800, 90, cols=("#3a5a2c", "#4a6a34", "#2e4a26")) + reeds(22, 1000, 1600, 640, 500, 800, 90, cols=("#3a5a2c", "#4a6a34", "#2e4a26"))
    b += reeds(23, 420, 1180, 600, 80, 220, 40, cols=("#4a6a34", "#5a7a3a"))
    b += ripples(24, 640, 880, 24, "#cfe0d0", .18)
    b += boat(820, 760, .78, romashov(40, -14, 1.0, -1, hat=False, sit=True, arm=[(20, 40), (4, 70)], arm2=[(20, 40), (4, 70)], tilt=8) + nazansky(-200, -14, 1.0, 1, sit=True, arm=[(30, -20), (30, -90)], arm2=[(20, -30), (36, -86)]), oars="shipped", hull="#3a2a20")
    b += reeds(25, 0, 360, 900, 260, 520, 24, cols=("#2a4422", "#34522a")) + reeds(26, 1250, 1600, 900, 260, 520, 24, cols=("#2a4422", "#34522a"))
    b += rect(0, 0, W, H, "#0a1a14", op(.18))
    return svg(b)


def p21e():
    b = vgrad(0, 0, W, 900, "#a8c878", "#4a6a38", "#223a2a")
    b += vgrad(0, 400, W, 500, "#4a6a50", "#1e2e28")
    b += reeds(31, 0, W, 560, 160, 360, 140, cols=("#5a7a3a", "#6a8a44", "#4a6a30"))
    b += rect(0, 560, W, 340, "#2e4a40", 0, op(.8)) + ripples(32, 580, 880, 24, "#cfe0d0", .2)
    b += boat(760, 740, .85, romashov(40, -14, 1.0, -1, hat=False, sit=True, arm=[(30, 70), (60, 110)], arm2=[(30, 70), (60, 110)], tilt=6) + nazansky(-200, -14, 1.0, 1, sit=True, arm=[(30, -10), (50, -60)]), oars="row", hull="#3a2a20")
    b += reeds(33, 0, 600, 900, 300, 640, 50, cols=("#3a5a2c", "#4a6a34")) + reeds(34, 900, 1600, 900, 300, 640, 50, cols=("#3a5a2c", "#4a6a34"))
    b += rect(0, 0, W, H, "#0a2018", op(.15))
    return svg(b)


def clearing(top, mid, bot, water, wb, glowcol, reedc, birds=True, figs="lie", fire=False):
    b = vgrad(0, 0, W, 460, top, mid, bot)
    # clouds
    r = R(5)
    for _ in range(9):
        cx, cy = r.uniform(100, 1500), r.uniform(60, 280)
        b += ell(cx, cy, r.uniform(120, 260), r.uniform(14, 28), glowcol, op(.55)) + ell(cx + 40, cy + 14, r.uniform(80, 180), 10, "#ffffff", op(.15))
    b += glow(800, 400, 900, glowcol, .4)
    b += vgrad(0, 450, W, 450, water, wb)
    b += ripples(6, 470, 880, 30, "#ffffff", .22)
    # ring of reeds around
    b += reeds(41, 0, W, 470, 40, 130, 190, cols=reedc, lean=8) + rect(0, 462, W, 14, reedc[0], 0, op(.6))
    b += reeds(42, 0, W, 900, 120, 220, 0, cols=reedc)
    if birds:
        b += gulls([(300, 190, 40), (520, 130, 34), (980, 220, 46), (1200, 150, 30), (1340, 260, 38)], "#fffaf0")
    return b


def p21h():
    b = clearing("#6a90d0", "#f0d0a0", "#fae8b8", "#c8b8a0", "#4a5a6a", "#ffd890", ("#6a7a44", "#7a8a4a", "#5a6a3a"))
    b += boat(820, 740, .8, romashov(60, -14, 1.0, 1, hat=False, sit=True, arm=[(10, 70), (-30, 110)], arm2=[(10, 70), (-30, 110)]) + lying(-250, -62, 1.0, 1, length=330), oars="shipped")
    b += ell(820, 770, 260, 16, "#3a3a50", op(.3))
    return svg(b)


def p21j():
    b = clearing("#b84a58", "#f08850", "#ffc070", "#e8a078", "#4a3a58", "#ff9a50", ("#5a4a34", "#6a5a3a", "#4a3a2c"), birds=False)
    b += rect(0, 0, W, 460, "#ff6a3a", op(.1))
    b += boat(820, 740, .85, romashov(60, -14, 1.0, 1, hat=False, sit=True, arm=[(10, 70), (-30, 100)], arm2=[(10, 70), (-30, 100)]) + nazansky(-200, -14, 1.0, 1, sit=True, arm=[(20, -30), (36, -120)], arm2=[(14, -40), (44, -150)]), oars="shipped", hull="#3a2420")
    return svg(b)


def p21k():
    b = clearing("#4a5a88", "#8a8ea0", "#b8b0b0", "#7a8aa0", "#2a3a58", "#a8a8b8", ("#3a4a44", "#4a5a4a", "#34443c"), birds=False)
    b += rect(0, 0, W, H, "#1a2a50", op(.22))
    b += boat(820, 740, .85, romashov(60, -14, 1.0, 1, hat=False, sit=True, arm=[(30, 60), (60, 100)], arm2=[(30, 60), (60, 100)], tilt=-6) + nazansky(-200, -14, 1.0, 1, sit=True, arm=[(10, 30), (30, -40)], arm2=[(12, 40), (24, -30)], tilt=10), oars="shipped", hull="#2a2430", cover=path("M-250 -80 C-190 -140 -110 -120 -60 -60 Z", "#5a5a56"))
    return svg(b)


def p21l():
    b = vgrad(0, 0, W, 420, "#2a3a78", "#c85a58", "#f08840") + glow(800, 440, 900, "#ff8a40", .45)
    b += rect(0, 400, W, 20, "#d8603a", op(.6))
    # town roofs black
    b += rect(0, 380, W, 40, "#1a1418")
    r = R(8)
    x = 0
    while x < W:
        w_ = r.randint(50, 130)
        h_ = r.randint(30, 70)
        b += rect(x, 380 - h_, w_, h_ + 6, "#1a1418") + path(f"M{x-6} {380-h_} L{x+w_/2:.0f} {380-h_-r.randint(18, 36)} L{x+w_+6} {380-h_} Z", "#1a1418")
        if r.random() < .5:
            b += rect(x + w_ * .3, 380 - h_ * .6, 12, 14, "#ffc060")
        x += w_ + r.randint(0, 20)
    b += rect(980, 240, 18, 150, "#1a1418") + path("M960 240 L1018 240 L989 190 Z", "#1a1418")
    b += vgrad(0, 420, W, 480, "#e08a80", "#3a4a80")
    b += ripples(9, 430, 880, 44, "#ffd8b8", .3)
    b += ripples(10, 600, 880, 30, "#8aa8e0", .25)
    # reeds left foreground, boat leaving
    b += reeds(51, 0, 340, 900, 300, 600, 60, cols=("#3a4a30", "#4a5a38", "#2a3a28")) + reeds(52, 0, 240, 600, 100, 200, 20, cols=("#4a5a38",))
    b += boat(820, 760, .85, romashov(40, -14, 1.0, -1, hat=False, sit=True, arm=[(30, 70), (60, 110)], arm2=[(30, 70), (60, 110)]) + nazansky(-200, -14, 1.0, 1, sit=True, arm=[(4, 40), (30, 6)], arm2=[(10, 50), (24, 10)]), oars="row", hull="#3a2a24", cover=path("M-250 -60 C-190 -120 -110 -100 -60 -50 Z", "#5a5a56"))
    b += rect(0, 0, W, H, "#ff6a3a", op(.04))
    return svg(b)


def p21m():
    b = wall("#6a5a44", "#5a4c38", "#3a281c", 640)
    b += window(1090, 100, 280, 340, ("#080a1c", "#161a3a"), rain=False, curtain="#3a2a2a", garden=False)
    b += rect(0, 0, W, H, "#080814", op(.0))
    b += bed(760, 790, 1.2, "#4a4a4c", "#b8b2a4")
    # pile of greatcoat and a curled shape
    b += ell(780, 640, 200, 58, "#5a5a50") + ell(700, 628, 70, 40, "#6a6a5c") + circ(570, 650, 32, "#201a1c") + path("M560 640 C600 620 640 640 650 670", "#3a3a34", None, 0)
    b += ell(880, 628, 120, 30, "#4a4a42", op(.6))
    b += romashov(1130, 850, 1.05, -1, hat=False, sit=True, seat="#4a3220", arm=[(-30, 60), (-70, 70)], tilt=-4)
    b += rect(1300, 740, 130, 14, "#3a2a1e") + rect(1310, 754, 12, 100, "#3a2a1e") + rect(1408, 754, 12, 100, "#3a2a1e")
    b += candle(1360, 740, 1.0)
    b = darken(b, .55, "#04050e")
    b += glow(1360, 700, 520, "#ffb860", .35) + glow(780, 640, 460, "#ffb860", .08)
    # door at the end
    b += rect(80, 230, 150, 420, "#2a1c14", 0, op(.8))
    return svg(b)


# ------------------------------------------------------------------ chapter XXII: the night
def p22a():
    b = starsky(7, 90, 560, "#080a22", "#1c2048")
    b += rect(0, 560, W, 340, "#14141c") + vgrad(0, 560, W, 340, "#1c1c28", "#0a0a10")
    b += hill(560, "#10141a", 3, 14)
    b += tree(180, 640, 380, "#0a0808", ("#0e1a14", "#122018", "#0a1410"), seed=3) + tree(1500, 620, 340, "#0a0808", ("#0e1a14", "#122018"), seed=4)
    # low house
    b += rect(520, 360, 640, 290, "#2e2a30") + path("M490 366 L640 270 L1040 270 L1190 366 Z", "#1e1c22")
    b += rect(980, 440, 110, 120, "#ffc060") + line(1035, 440, 1035, 560, "#3a2a1e", 6) + line(980, 500, 1090, 500, "#3a2a1e", 6)
    b += glow(1035, 500, 360, "#ffc060", .5)
    b += rect(580, 470, 110, 180, "#12100e") + rect(720, 440, 90, 100, "#1e1c28")
    b += path("M620 650 L1160 650 L1400 900 L400 900 Z", "#2a2630", op(.5))
    b += path("M1020 560 L1060 560 L1200 900 L900 900 Z", "#ffc060", op(.1))
    b += gaynan(640, 660, 1.0, 1) + rect(0, 0, W, H, "#050616", op(.0))
    b += romashov(1100, 860, 1.1, -1, hat=True, arm=[(-30, 60), (-60, 100)], arm2=[(30, 60), (60, 90)])
    b = darken(b, .28)
    return svg(b)


def dark_room(seed=3, grey=True):
    b = rect(0, 0, W, 640, "#2a2a34") + vgrad(0, 640, W, 260, "#241a1a", "#0e0a0c")
    b += "".join(line(800 + (x - 800) * .5, 640, x, H, "#000", 3, op(.3)) for x in range(-500, 2200, 150))
    b += rect(1090, 110, 280, 340, "#161a2e") + vgrad(1100, 120, 260, 320, "#2a3050", "#3a4060") + line(1230, 120, 1230, 440, "#0a0a12", 10) + line(1100, 270, 1360, 270, "#0a0a12", 8)
    return b


def p22b():
    b = dark_room()
    b += bed(700, 800, 1.25, "#2a2630", "#9a96a0")
    b += romashov(640, 770, .98, 1, hat=False, sit=True, arm=[(30, 90), (50, 140)], tilt=14)
    b += shurochka(790, 770, .96, -1, sit=True, dress="#aab4c8", arm=[(20, 70), (40, 40)], arm2=[(-10, 70), (-30, 60)])
    # table with clock and smoking lamp
    b += rect(1090, 700, 260, 16, "#3a2a1e") + rect(1110, 716, 14, 130, "#3a2a1e") + rect(1316, 716, 14, 130, "#3a2a1e")
    b += circ(1260, 678, 24, "#c8c0a8") + circ(1260, 678, 18, "#e8e2cc") + line(1260, 678, 1260, 664, INK, 3) + line(1260, 678, 1270, 678, INK, 3) + rect(1250, 652, 20, 8, "#8a7a5a") + line(1244, 706, 1240, 714, "#8a7a5a", 4) + line(1276, 706, 1280, 714, "#8a7a5a", 4)
    b += rect(1150, 680, 50, 22, "#6a5a38") + path("M1160 680 L1170 630 L1190 630 L1200 680 Z", "#c8a060", op(.5)) + path("M1180 628 q-14 -30 4 -60 q10 -20 -6 -40", "none", "#9a9aa4", 5, op(.35))
    b += glow(1175, 650, 220, "#ff9a40", .35)
    b = darken(b, .5, "#05050c")
    return svg(b)


def p22d():
    b = dark_room()
    b += bed(800, 800, 1.3, "#1c1a20", "#4a4850")
    pair = romashov(700, 770, 1.0, 1, hat=False, sit=True, arm=[(30, 90), (50, 140)], tilt=14) + shurochka(840, 770, .98, -1, sit=True, dress="#6a7288", arm=[(10, 70), (40, 30)], arm2=[(-10, 70), (-30, 60)])
    b += pair
    b += rect(1090, 700, 260, 16, "#2a1e16") + rect(1110, 716, 14, 130, "#2a1e16") + rect(1316, 716, 14, 130, "#2a1e16")
    b += circ(1260, 678, 24, "#6a6658") + circ(1260, 678, 17, "#8a8678") + rect(1250, 652, 20, 8, "#4a4430")
    b = darken(b, .72, "#03030a")
    b += rect(1100, 120, 260, 320, "#6a7298", 0, op(.14)) + line(1230, 120, 1230, 440, "#0a0a12", 10, op(.5))
    return svg(b)


def p22f():
    b = starsky(11, 70, 560, "#090b24", "#1e2248")
    b += rect(0, 560, W, 340, "#15151c") + vgrad(0, 560, W, 340, "#1a1a24", "#08080e")
    b += rect(0, 500, W, 70, "#201e26") + "".join(rect(x, 420, 22, 150, "#14121a") for x in range(1060, 1600, 70)) + rect(1060, 470, 540, 14, "#14121a") + rect(1060, 530, 540, 14, "#14121a")
    # gate
    b += rect(1220, 380, 30, 200, "#1a1620") + rect(1380, 380, 30, 200, "#1a1620") + rect(1220, 400, 190, 12, "#1a1620")
    # lodging with door ajar
    b += rect(100, 260, 700, 320, "#2a262e") + path("M70 266 L240 170 L660 170 L830 266 Z", "#1a181e")
    b += rect(420, 340, 130, 240, "#1a1410") + path("M550 340 L586 350 L586 570 L550 580 Z", "#2a1c14") + rect(420, 340, 130, 240, "#ffc060", op(.28))
    b += glow(480, 460, 300, "#ffc060", .35)
    b += rect(180, 400, 100, 110, "#1e1c2a") + rect(620, 400, 100, 110, "#1e1c2a")
    b += path("M420 580 L550 580 L760 900 L300 900 Z", "#ffc060", op(.12))
    b += shurochka(500, 720, 1.05, 1, dress="#aab4c8", arm=[(10, 70), (-10, 100)])
    b += shurochka(1130, 680, .78, 1, dress="#aab4c8") * 1
    b += romashov(250, 840, 1.1, 1, hat=False, arm=[(-10, 70), (-4, 112)])
    b = darken(b, .35, "#05060f")
    return svg(b)


# ------------------------------------------------------------------ chapter XXIII: the report
def p23a():
    b = rect(0, 0, W, 600, "#b8b2a2") + rect(0, 560, W, 40, "#00000025") + vgrad(0, 600, W, 300, "#6a4a30", "#2a1c14")
    b += "".join(line(800 + (x - 800) * .4, 600, x, H, "#1a1008", 3, op(.3)) for x in range(-700, 2400, 140))
    # shuttered window, pale light through slats
    b += rect(540, 80, 520, 420, "#4a4034", 6) + vgrad(556, 96, 488, 388, "#dce4ea", "#eef0ea") + "".join(rect(556, 96 + i * 34, 488, 6, "#4a4034", 0, op(.55)) for i in range(11))
    b += line(800, 96, 800, 484, "#4a4034", 12) + rect(520, 500, 560, 16, "#5a4a3a")
    b += path("M580 520 L1020 520 L1260 900 L360 900 Z", "#e8ecf0", op(.14))
    b += glow(800, 300, 700, "#dfe8f0", .25)
    # wall items: a regiment chart and a portrait frame, a clock
    b += frame(170, 150, 220, 160, "#4a5048") + frame(1200, 130, 170, 210, "#5a4a46") + circ(1480, 220, 54, "#d8d2c0") + circ(1480, 220, 44, "#efe9d8") + line(1480, 220, 1480, 186, INK, 4) + line(1480, 220, 1504, 232, INK, 4)
    # desk
    b += path("M300 640 L1300 640 L1400 760 L200 760 Z", "#6a4428") + rect(200, 760, 1200, 70, "#4a2e1a") + rect(230, 830, 40, 70, "#3a2412") + rect(1330, 830, 40, 70, "#3a2412")
    b += rect(300, 636, 1000, 8, "#8a5a38")
    # the report
    b += path("M620 664 L980 664 L1020 740 L580 740 Z", "#f4f0e2") + path("M580 740 L1020 740 L1020 748 L580 748 Z", "#c8c2b0")
    b += "".join(line(660 + i * 4, 690 + i * 11, 940 - i * 6, 690 + i * 11, "#8a867a", 2, op(.6)) for i in range(1, 5))
    b += rect(740, 672, 120, 5, "#2a2a30") + rect(760, 680, 80, 4, "#5a5a60", 0, op(.6))
    b += path("M1060 690 L1180 690 L1210 748 L1040 748 Z", "#e6e0cc") + line(1120, 690, 1120, 748, "#b8b2a0", 2)
    # inkwell and pen
    b += ell(500, 740, 40, 12, "#00000050") + rect(476, 700, 48, 40, "#2a2a34", 8) + rect(486, 690, 28, 14, "#3a3a46") + line(504, 694, 560, 640, "#e8e2cc", 5) + path("M504 694 L496 680 L512 684 Z", "#e8e2cc")
    b = rect(0, 0, W, H, "#000", op(0)) + b
    b += rect(0, 0, W, H, "#2a3850", op(.16))
    return svg(b)


PIC = {
    "20a_club_dining_room": p20a, "20b_court_hall": p20b, "20d_street_to_club": p20d, "20e_verdict_hall": p20e,
    "21a_nazansky_bed": p21a, "21b_mill_dam_river": p21b, "21d_sunset_water": p21d, "21e_reed_entrance": p21e, "21f_reed_channel_talk": p21f,
    "21h_reed_clearing": p21h, "21j_reed_clearing_god": p21j, "21k_reed_clearing_monster": p21k, "21l_sunset_return": p21l, "21m_nazansky_night": p21m,
    "22a_dark_doorway": p22a, "22b_whispers_in_dark": p22b, "22d_bed_in_dark": p22d, "22f_yard_night_gate": p22f,
    "23a_report_paper": p23a,
}
ALIAS = {
    "20c_court_questions": "20b_court_hall",
    "21c_open_water_evening": "21b_mill_dam_river",
    "21g_reed_channel_officers": "21f_reed_channel_talk",
    "21i_reed_clearing_faith": "21h_reed_clearing",
    "22c_hand_on_hair": "22b_whispers_in_dark",
    "22e_secret_between_them": "22d_bed_in_dark",
}

if __name__ == "__main__":
    import os, sys
    out = sys.argv[1] if len(sys.argv) > 1 else "art"
    os.makedirs(out, exist_ok=True)
    for k, f in PIC.items(): open(f"{out}/{k}.svg", "w", encoding="utf-8").write(f())

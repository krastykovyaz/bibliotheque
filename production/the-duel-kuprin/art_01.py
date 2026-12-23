"""Illustrations of The Duel, chapters I-III (module art_01)."""
from cast import *
import random, math

# ------------------------------------------------------------------ shared pieces
def poplar(x, base, h, seed=1, cols=("#4e5a34", "#5f6b3a", "#3f4a2c")):
    r = R(seed)
    b = rect(x - 4, base - h * .3, 8, h * .3, "#3a2c20")
    for i in range(9):
        t = i / 8
        b += ell(x + r.uniform(-5, 5), base - h * (.3 + .68 * t), h * (.075 - .03 * t) + r.uniform(0, 5), h * .1, r.choice(cols))
    b += ell(x - h * .02, base - h * .6, h * .04, h * .25, "#00000022")
    return b


def poplar_row(y, x0, x1, step, h, seed=1, cols=("#4e5a34", "#5f6b3a", "#3f4a2c")):
    r = R(seed)
    return "".join(poplar(x, y + r.uniform(-6, 6), h * r.uniform(.85, 1.15), seed + i, cols) for i, x in enumerate(range(x0, x1, step)))


def dust_ground(y0, c0="#b99a6a", c1="#8a6c48", seed=2):
    r = R(seed)
    b = vgrad(0, y0, W, H - y0, c0, c1)
    for _ in range(60):
        b += ell(r.uniform(0, W), r.uniform(y0 + 20, H), r.uniform(30, 120), r.uniform(3, 9), "#d8bf90", op(f"{r.uniform(.08, .2):.2f}"))
    b += tufts(seed, y0 + 10, y0 + 120, 22, "#6f7a42")
    return b


def long_shadow(x, y, s, dx=170, o=.22):
    return path(f"M{x-14*s:.0f} {y} L{x+14*s:.0f} {y} L{x+dx*s+30:.0f} {y+26*s:.0f} L{x+dx*s-10:.0f} {y+30*s:.0f} Z", "#2a1c10", op(o))


def lowbuild(x, y, w, h, wall_="#d8cdb0", roof="#8a4a38", lit=False, s=1):
    b = rect(x, y - h, w, h, wall_) + path(f"M{x-10} {y-h} L{x+w*.12:.0f} {y-h-h*.4:.0f} L{x+w*.88:.0f} {y-h-h*.4:.0f} L{x+w+10} {y-h} Z", roof)
    n = max(2, int(w / 70))
    for i in range(n):
        wx = x + 20 + i * (w - 40) / n
        b += rect(wx, y - h * .7, 22, h * .4, "#ffc873" if lit and i % 2 == 0 else "#4a4450")
    return b


def town_band(y, seed=1, tone="#c8bba0", roof="#8a5a44", n=9, x0=0, x1=W):
    r = R(seed)
    b = ""
    x = x0
    while x < x1:
        w = r.uniform(90, 190)
        h = r.uniform(40, 70)
        b += lowbuild(x, y, w, h, tone, roof)
        x += w + r.uniform(10, 60)
    return b


def gym(x, y, s=1.0):
    b = line(0, 0, 0, -150, "#4a3424", 10) + line(180, 0, 180, -150, "#4a3424", 10) + line(0, -145, 180, -145, "#2a2a2a", 6)
    b += line(220, 0, 230, -170, "#4a3424", 8) + line(260, 0, 232, -170, "#4a3424", 8)
    for i in range(6):
        b += line(224 + i * 1.5 - 1, -26 * i, 252 - i * 3, -26 * i, "#4a3424", 5)
    b += rect(320, -60, 160, 12, "#4a3424") + rect(330, -60, 8, 60, "#3a2a1c") + rect(462, -60, 8, 60, "#3a2a1c")
    return g(b, x, y, s)


def aim_stand(x, y, s=1.0):
    return g(line(-30, 0, 0, -60, "#4a3424", 6) + line(30, 0, 0, -60, "#4a3424", 6) + rect(-34, -72, 68, 14, "#5a4430"), x, y, s)


def clay_dummy(x, y, s=1.0, cut=False):
    b = rect(-8, -170, 16, 170, "#4a3424")
    if cut:
        b = rect(-8, -120, 16, 120, "#4a3424") + path("M-34 -200 C-34 -180 -30 -150 -24 -134 L26 -134 C30 -150 34 -180 34 -200 Z", "#8a8780") + ell(0, -134, 24, 6, "#a8a59d")
        return g(b, x, y, s)
    b += path("M-30 -150 C-34 -210 -28 -250 -10 -270 C-6 -300 14 -300 14 -272 C30 -250 34 -210 30 -150 Z", "#8d8a84")
    b += path("M-10 -266 C-6 -250 -4 -200 -14 -160", "none", "#6f6c66", 5) + ell(-8, -230, 8, 30, "#a8a59d", op(.5))
    return g(b, x, y, s)


def sky_warm(h=470):
    return vgrad(0, 0, W, h, "#8fa6bc", "#e8d2a0", "#f4c88a")


def greyer(h=470):
    return vgrad(0, 0, W, h, "#7a86a0", "#b8a8a0", "#d89c78")


def parade(sky=None, shadow=True, seed=3, hy=420, tone=1):
    b = (sky or sky_warm()) + glow(1500, 340, 520, "#ffd890", .5)
    b += rect(0, hy - 30, W, 40, "#9a9c7a") + town_band(hy - 6, seed, "#cfc3a8", "#8a5a44", x0=-40, x1=1700)
    b += poplar_row(hy + 20, 40, 1700, 120, 330, seed)
    b += dust_ground(hy + 20, seed=seed)
    b += rect(0, hy + 20, W, 70, "#a08a64", op(.5))  # highway
    b += line(0, hy + 60, W, hy + 60, "#c4ae84", 3, op(.4))
    return b


def nco_row(xs, y, s, seed=1, flip=1):
    r = R(seed)
    return "".join(soldier(x, y + r.uniform(-4, 4), s, flip if r.random() > .3 else -flip, hair=r.choice(["#7a5a3a", "#3a2a1c", "#b89a68", "#1c1410"])) for x in xs)


def tatar(x, y, s, flip=1):
    return man(x, y, s * .96, flip, coat=COAT, trousers="#4a4a42", hair="#14100e", style="short", wide=1.1, shirt=BLOBSE) + cap(x, y, s * .96, flip, 1.0, col="#4a4a40", soldier=True) + line(x + 20 * s * flip, y - 260 * s, x + 20 * s * flip, y - 20 * s, "#2a2018", 5)

BLOBSE = BLOUSE


# ------------------------------------------------------------------ chapter I
def p01a():
    b = parade(seed=3)
    b += gym(60, 560, .75) + aim_stand(880, 520, .8) + aim_stand(1010, 500, .7) + aim_stand(1180, 530, .8)
    b += lowbuild(1130, 470, 420, 90, "#e0d6bc", "#8a4a38", s=1)
    r = R(4)
    for x, y, s in ((120, 700, .5), (330, 650, .42), (560, 610, .36), (760, 570, .3), (1230, 600, .36), (1420, 680, .5), (240, 800, .62)):
        b += long_shadow(x, y, s) + soldier(x, y, s, flip=r.choice((1, -1)), hair=r.choice(["#7a5a3a", "#3a2a1c", "#b89a68"]))
    for x, y in ((450, 690), (1080, 660)):
        b += long_shadow(x, y, .55) + officer(x, y, .55, hair="#3a2a1c", moust="#3a2a1c", flip=r.choice((1, -1)), coat=GREEN)
    # knot around the Tatar
    for x, y, s, fl in ((830, 670, .56, 1), (990, 665, .55, -1), (905, 640, .5, 1)):
        b += long_shadow(x, y, s) + soldier(x, y, s, fl)
    b += long_shadow(910, 690, .6) + tatar(910, 690, .6, 1)
    b += long_shadow(1210, 740, .66) + sliva(1210, 740, .66, -1, arm=[(10, 66), (4, 118)])
    return svg(b)


def p01b():
    b = parade(seed=5, hy=380)
    for x, y, s in ((320, 560, .35), (520, 520, .3), (1150, 540, .3), (1320, 570, .34)):
        b += soldier(x, y, s, flip=-1)
    b += glow(800, 500, 520, "#ffd890", .25)
    y = 860
    b += long_shadow(520, y, 1.0) + long_shadow(800, y, 1.05) + long_shadow(1080, y, 1.0)
    b += vetkin(520, y, 1.0, 1, arm=[(30, 40), (50, 10)], arm2=[(-8, 70), (0, 120)])
    b += romashov(800, y, 1.05, 1, arm=[(30, 40), (46, 0)], arm2=[(-8, 70), (0, 120)])
    b += lbov(1080, y, 1.0, -1, arm=[(30, 50), (30, 10)])
    b += ell(878, y - 292, 4, 4, "#e8e0d0") + path("M878 -300", "none")
    for sx, sy in ((885, 580), (1005, 584)):
        b += path(f"M{sx-4+0} {sy+0} q-10 -20 6 -40 q10 -20 -4 -40", "none", "#e8e4dc", 4, op(.4))
    return svg(b)


def p01c():
    b = parade(seed=6, hy=400)
    b += rect(0, 530, W, 40, "#6f6a46") + rect(0, 560, W, 14, "#4a4430")  # ditch
    b += glow(1250, 560, 600, "#ffd890", .3)
    b += long_shadow(240, 760, .8) + vetkin(240, 760, .8, 1, arm=[(20, 60), (12, 112)])
    b += romashov(360, 790, .86, 1, arm2=[(-4, 70), (0, 118)])
    b += lbov(460, 770, .82, 1, arm=[(30, -40), (50, -90)])
    b += long_shadow(1000, 800, 1.0, 220)
    b += horse(1000, 800, .95, 1, "#c8963c")
    b += bek(1060, 600, 1.0, 1, arm=[(24, 50), (60, 90)], sit=False) if False else ""
    # rider: sitting figure on horse
    b += g(bek(0, 0, 1, 1, sit=True, arm=[(30, 50), (60, 80)]), 1038, 626, .78)
    b += "".join(ell(900 + i * 20, 806, 14 - i * 2, 4, "#d8bf90", op(.4)) for i in range(4))
    return svg(b)


def p01e():
    b = parade(sky=greyer(), seed=7, hy=400)
    b += glow(1400, 420, 520, "#e89a68", .35)
    b += clay_dummy(800, 600, 1.0)
    for x, y in ((220, 500), (470, 480), (1260, 490), (1420, 510)):
        b += soldier(x, y, .22, -1)
    b += nco_row((190, 260, 330, 400, 470), 530, .27, 3)
    y = 830
    b += long_shadow(560, y, .95) + vetkin(560, y, .95, 1, arm=[(24, 30), (40, 0)])
    b += long_shadow(1060, y, .95)
    b += horse(1210, y - 10, .95, -1, "#c8963c") + g(bek(0, 0, 1, -1, sit=True, arm=[(-30, 50), (-50, 90)]), 1176, y - 184, .78)
    b += lbov(380, y + 20, .95, 1) + romashov(930, y + 30, .98, -1)
    b += rect(0, 0, W, H, "#1a1030", op(.12))
    return svg(b)


def p01g():
    b = parade(seed=8, hy=400)
    b += glow(1300, 500, 600, "#ffc070", .4)
    b += clay_dummy(800, 560, 1.0, cut=True)
    b += ell(900, 640, 50, 14, "#8a8780") + path("M850 640 C860 590 940 590 950 640 Z", "#8d8a84") + ell(900, 600, 30, 8, "#a8a59d")
    y = 840
    b += long_shadow(660, y, 1.0, 220)
    b += bek(660, y, 1.0, 1, arm=[(-10, -60), (-12, -150)])
    b += path("M640 560 A60 22 0 1 0 700 560 A60 22 0 1 0 640 560", "none", "#f4f0e0", 4, op(.7)) + line(676, 556, 700, 470, "#e8ecf0", 5)
    b += romashov(1020, y + 20, 1.0, -1, arm=[(-12, 60), (-34, 52)]) + line(1000, y - 232, 1030, y - 10, "#e8ecf0", 5)
    b += circ(980, y - 120, 9, "#efe9dc")
    b += vetkin(250, y + 10, .95, 1) + lbov(1250, y, .95, -1)
    b += horse(1480, y - 40, .7, -1, "#c8963c")
    return svg(b)


def p01h():
    b = parade(sky=vgrad(0, 0, W, 470, "#6a7090", "#a89090", "#c88a70"), seed=9, hy=400)
    b += rect(0, 0, W, H, "#1a1030", op(.15))
    b += lowbuild(1120, 470, 420, 90, "#cfc4aa", "#6a4a40")
    # carriage
    b += g(rect(-120, -150, 240, 100, "#2a2430", 14) + rect(-100, -190, 180, 60, "#2a2430", 12) + rect(-80, -176, 60, 40, "#a8b0b8") + circ(-80, -30, 36, "#1a161c") + circ(80, -30, 36, "#1a161c") + circ(-80, -30, 14, "#7a6a50") + circ(80, -30, 14, "#7a6a50"), 220, 520, .8)
    b += horse(110, 520, .42, 1, "#4a3424")
    # ranks of motionless soldiers
    b += nco_row([x for x in range(520, 1250, 62)], 620, .5, 11, 1)
    b += nco_row([x for x in range(540, 1250, 62)], 670, .55, 12, 1)
    b += shulgovich(1420, 760, .98, -1, arm=[(10, 60), (4, 112)])
    b += tatar(1220, 820, .86, -1)
    b += officer(1400, 880, .1, hat=False) if False else ""
    b += officer(180, 760, .85, hair="#3a2a1c", moust="#3a2a1c", tall=1.08, flip=1)  # adjutant Fedorovsky
    b += long_shadow(180, 760, .85, 200)
    for x, y in ((420, 780), (330, 800)):
        b += officer(x, y, .82, hair="#4a3624", moust="#4a3624", flip=1)
    b += gym(1200, 560, .5)
    return svg(b)


# ------------------------------------------------------------------ chapter II
def p02a():
    b = vgrad(0, 0, W, 460, "#59607c", "#8a8896", "#b8a8a0")
    b += rect(0, 380, W, 60, "#7a7480") + town_band(430, 11, "#b8b0a4", "#6a4a44", x0=-30, x1=1700)
    b += poplar_row(450, 60, 1700, 150, 360, 12, ("#3a4430", "#4a5436", "#2e3828"))
    b += vgrad(0, 440, W, 460, "#7a6e5c", "#4a4034")
    b += ell(800, 760, 700, 40, "#5a4e40", op(.5)) + ell(500, 840, 220, 18, "#3a3228", op(.5)) + ell(1200, 700, 200, 14, "#8a7a64", op(.4))
    b += lowbuild(1180, 520, 360, 70, "#a8a094", "#5a4440", lit=True)
    b += rect(0, 505, W, 8, "#6a6258", op(.5))
    b += long_shadow(760, 820, 1.0, 60, .2)
    b += romashov(760, 820, 1.0, 1, hat=True, coat="#5a5a52", arm=[(10, 50), (14, 100)], arm2=[(-6, 62), (0, 112)])
    b += ell(738, 818, 34, 12, "#2a2018") + ell(780, 818, 34, 12, "#2a2018")
    return svg(b)


def train_car(x, y, w, h=170):
    b = rect(x, y, w, h, "#1f3a46", 10) + rect(x, y + h - 30, w, 30, "#16262e") + rect(x, y + 8, w, 6, "#c79a4a", 0, op(.7))
    n = 5
    for i in range(n):
        wx = x + 24 + i * (w - 40) / n
        b += glow(wx + 24, y + 66, 90, "#ffd890", .55) + rect(wx, y + 36, 48, 62, "#ffdc90", 3)
    return b


def p02b():
    b = starsky(21, 80, 520, "#080a22", "#1c2048")
    b += hill(470, "#0e1224", 5, 14)
    # shed and lamp posts
    b += rect(0, 540, W, 40, "#2a2c3a") + vgrad(0, 580, W, 320, "#26242c", "#100e14")
    for i in range(5):
        b += train_car(30 + i * 310, 300, 296)
    b += "".join(circ(40 + i * 62, 480, 22, "#0e0c12") for i in range(25))
    for cx, cy, rx in ((180, 330, 120), (420, 280, 150), (880, 300, 160), (1250, 280, 130), (1480, 320, 110)):
        b += ell(cx, cy, rx, 70, "#e8e4ee", op(.35)) + ell(cx + 30, cy + 30, rx * .7, 40, "#f4f0f6", op(.3))
    for x in (260, 760, 1260):
        b += glow(x, 520, 260, "#ffd890", .45) + rect(x - 4, 520, 8, 280, "#14121a") + rect(x - 24, 500, 48, 26, "#ffe0a0", 4)
    b += rect(0, 760, W, 8, "#3a3844")
    r = R(5)
    pairs = [(520, "#8a4a64"), (700, "#4a6a8a"), (940, "#6a4a7a"), (1130, "#7a6a4a"), (1370, "#4a7a6a")]
    for x, c in pairs:
        b += lady(x, 820, .62, r.choice((1, -1)), dress=c, hair=r.choice(["#4a3224", "#241a18", "#7a5a38"])) + ell(x + 8, 820 - 205, 30, 8, c)
    for x in (610, 1040, 1250):
        b += officer(x, 826, .62, hair="#2a2018", moust="#2a2018", coat="#2a2c3c", hat=False, flip=r.choice((1, -1)))
    b += glow(300, 800, 400, "#2a1a30", .0)
    b += rect(0, 0, 330, H, "#050310", op(.55))
    b += romashov(150, 850, .72, 1, hat=True, coat="#4a4a48", arm=[(10, 50), (14, 100)])
    return svg(b)


def cloud(x, y, w, cols):
    r = R(int(x + y))
    b = ""
    for i in range(7):
        b += ell(x + (i - 3) * w / 7 + r.uniform(-14, 14), y + r.uniform(-12, 12), w / 5, w / 14 + r.uniform(0, 8), cols[i % len(cols)])
    return b


def p02c():
    b = vgrad(0, 0, W, 520, "#2a5a64", "#3a9a98", "#d8a050")
    b += glow(560, 470, 700, "#ffb830", .9) + glow(560, 480, 380, "#ffe090", .8)
    for x, y, w, cols in ((220, 280, 560, ["#3a3a68", "#4a3a62"]), (940, 250, 700, ["#40406e", "#52406a"]), (1280, 380, 440, ["#3a3a60", "#4a3a5c"]), (140, 410, 360, ["#4a3a58", "#5a3a50"])):
        b += cloud(x, y, w, cols)
        b += path(f"M{x-w/2} {y+16} Q{x} {y+30} {x+w/2} {y+14}", "none", "#e8643c", 5, op(.55))
    # the fairy city on the glow
    b += glow(560, 360, 260, "#ffe8a0", .5)
    for i, (dx, hh) in enumerate(((-90, 40), (-50, 74), (-14, 100), (24, 64), (62, 86), (98, 40))):
        b += rect(560 + dx - 12, 380 - hh, 24, hh, "#b06a98", op(.8)) + path(f"M{560+dx-16} {380-hh} L{560+dx} {380-hh-34} L{560+dx+16} {380-hh} Z", "#7a3a9a", op(.9))
    b += line(560 - 110, 380, 560 + 110, 380, "#ffd860", 5)
    b += "".join(line(560 + dx, 380 - hh - 34, 560 + dx + 14, 380 - hh - 42, "#ffd860", 2) for dx, hh in ((-14, 100), (62, 86)))
    b += hill(540, "#1c2a2c", 3, 10) + poplar_row(560, -60, 1700, 160, 360, 13, ("#1c2a26", "#24362c", "#16221e"))
    b += lowbuild(1060, 600, 360, 80, "#6a6060", "#3a2c34", lit=True) + lowbuild(80, 610, 300, 70, "#6a6060", "#3a2c34")
    b += vgrad(0, 560, W, 340, "#3a3438", "#16141a")
    b += path("M620 560 L1020 900 L240 900 Z", "#2a262c", op(.6)) + ell(560, 640, 500, 22, "#c88a40", op(.28))
    b += poplar(1450, 900, 520, 4, ("#141c1a", "#1c2622", "#101816")) + poplar(150, 900, 460, 7, ("#141c1a", "#1c2622", "#101816"))
    b += romashov(600, 760, .5, 1, hat=True, coat="#2a2a2c", arm=[(8, 50), (6, 100)]) + ell(590, 758, 18, 7, "#0a0808") + ell(618, 758, 18, 7, "#0a0808")
    return svg(b)


def road_night(seed=1, top="#1a1c3c", bot="#4a4258"):
    b = vgrad(0, 0, W, 560, top, bot, "#8a6a70") + glow(1300, 560, 520, "#e8906c", .3)
    b += hill(560, "#14121e", seed, 10) + poplar_row(600, -40, 1700, 150, 330, seed + 5, ("#12141c", "#181c24", "#0e1018"))
    b += lowbuild(40, 640, 280, 70, "#4a4650", "#241c24") + lowbuild(1180, 640, 330, 70, "#4a4650", "#241c24", lit=True)
    b += vgrad(0, 600, W, 300, "#2a2630", "#120f16") + path("M700 600 L1000 600 L1500 900 L100 900 Z", "#3a3238", op(.6))
    return b


def dream_bubble(cx, cy, rx, ry, inner, o=.55):
    return glow(cx, cy, rx * 1.5, "#ffe0a0", .22) + f'<g opacity="{o}">' + ell(cx, cy, rx, ry, "#e8d8b8", op(.18)) + inner + "</g>"


def p02d():
    b = road_night(3)
    # dream 1: golden board
    inner = rect(210, 160, 230, 140, "#3a2a18", 6) + rect(220, 170, 210, 120, "#c79a4a", 4) + "".join(line(236, 192 + i * 22, 236 + 110 + (i % 3) * 30, 192 + i * 22, "#4a3010", 5) for i in range(5)) + "".join(line(236, 192 + i * 22, 410, 192 + i * 22, "#8a6a28", 2, op(.6)) for i in range(5))
    b += dream_bubble(325, 230, 170, 110, inner, .7)
    # dream 2: staff officer on horse, colonel bows
    inner2 = horse(1130, 320, .5, 1, "#a8783c") + g(officer(0, 0, 1, 1, hair="#3a2a1c", moust="#3a2a1c", sit=True, arm=[(30, 50), (50, 80)]), 1110, 214, .42)
    inner2 += shulgovich(1330, 330, .52, -1, tilt=0, arm=[(10, 60), (4, 112)])
    b += dream_bubble(1180, 220, 260, 130, inner2, .6)
    b += long_shadow(800, 830, 1.1, 40, .15)
    b += romashov(800, 830, 1.1, 1, hat=True, coat="#4a4a44", arm=[(10, 40), (20, 60)], arm2=[(-6, 62), (4, 112)])
    b += ell(778, 828, 36, 13, "#0a0808") + ell(824, 828, 36, 13, "#0a0808")
    return svg(b)


def p02f():
    b = starsky(31, 60, 560, "#0a0c28", "#2a2448")
    b += glow(800, 300, 700, "#e8a070", .22)
    b += f'<g opacity=".7">'
    b += hill(330, "#2a2c40", 4, 30) + hill(380, "#1c2034", 6, 26)
    r = R(9)
    for i in range(10):
        b += ell(r.uniform(150, 1450), r.uniform(190, 330), r.uniform(70, 150), r.uniform(26, 50), r.choice(["#8a7a88", "#6a6678", "#a8908a"]), op(".32"))
    for i in range(18):
        x = 120 + i * 78 + r.uniform(-10, 10)
        yb = 400 + r.uniform(-10, 8)
        b += line(x, yb, x, yb - 60, "#c8c0b0", 2, op(.7)) + path(f"M{x} {yb-60} l34 8 l-34 14 Z", r.choice(["#b04a44", "#d8c890", "#4a6a9a"]))
        b += line(x + 8, yb, x + 12, yb - 26, "#e8ecf4", 2, op(.8))
    b += "</g>"
    b += vgrad(0, 620, W, 280, "#1a1620", "#0a080c") + path("M500 620 L1000 620 L1500 900 L40 900 Z", "#2a262c", op(.6))
    b += poplar(1500, 900, 560, 5, ("#0e1216", "#141a20", "#0a0e12")) + poplar(80, 900, 480, 8, ("#0e1216", "#141a20", "#0a0e12"))
    b += long_shadow(640, 840, 1.1, 20, .1)
    b += romashov(640, 840, 1.1, 1, hat=True, coat="#4a4a44", arm=[(20, -30), (42, -80)], arm2=[(-24, 20), (-34, -40)])
    b += ell(618, 838, 36, 13, "#0a0808") + ell(664, 838, 36, 13, "#0a0808")
    return svg(b)


def p02g():
    b = starsky(41, 110, 560, "#0a0e2c", "#2a3060")
    b += circ(300, 150, 40, "#f4efe0", op(.85)) + glow(300, 150, 200, "#f4efe0", .25)
    b += hill(560, "#10162a", 7, 14)
    # garden: thin fruit trees
    r = R(3)
    for i in range(10):
        x = 150 + i * 130 + r.uniform(-30, 30)
        b += tree(x, 640 + r.uniform(-10, 14), 190 + r.uniform(0, 70), "#1a141a", ("#2a3a40", "#34484c", "#20303a"), 50 + i)
        b += "".join(circ(x + r.uniform(-60, 60), 490 + r.uniform(-60, 40), r.uniform(3, 5), "#e8e0ec", op(.6)) for _ in range(8))
    # lodge
    b += rect(980, 520, 220, 120, "#aaa8b8") + path("M960 524 L1090 440 L1220 524 Z", "#2a2438") + rect(1060, 560, 40, 52, "#0a0814") + glow(1080, 585, 90, "#1a1830", .0)
    b += vgrad(0, 640, W, 260, "#2a2830", "#0e0c12")
    # fence and gate
    b += rect(0, 600, W, 14, "#2a1e1a", 0, op(.9)) + "".join(rect(x, 570, 14, 120, "#3a2a22") for x in range(0, W, 46) if not (640 < x < 940))
    b += rect(630, 440, 30, 260, "#4a3a2c") + rect(930, 440, 30, 260, "#4a3a2c") + rect(630, 430, 330, 26, "#3a2c22") + path("M660 456 Q795 380 930 456", "none", "#4a3a2c", 10)
    b += rect(670, 520, 110, 170, "#2a2018", 0, op(.8)) + rect(790, 520, 110, 170, "#2a2018", 0, op(.8)) + glow(795, 600, 240, "#ffd890", .08)
    b += long_shadow(420, 840, 1.1, -60, .1)
    b += romashov(420, 850, 1.1, 1, hat=True, coat="#4a4a44", arm=[(2, 60), (4, 110)], arm2=[(-6, 62), (4, 112)], tilt=3)
    return svg(b)


# ------------------------------------------------------------------ chapter III
def desk(x, y, w=300):
    return rect(x - w / 2, y, w, 14, "#4a3020") + rect(x - w / 2 + 12, y + 14, 16, 130, "#3a2418") + rect(x + w / 2 - 28, y + 14, 16, 130, "#3a2418") + rect(x - w / 2 + 12, y + 40, w - 24, 40, "#3a2418")


def alarm_clock(x, y, s=1.0):
    return g(circ(0, -22, 22, "#d8d0b8", 'stroke="#3a3228" stroke-width="4"') + line(0, -22, 0, -34, "#17121a", 3) + line(0, -22, 8, -18, "#17121a", 3) + circ(-14, -46, 6, "#8a6a30") + circ(14, -46, 6, "#8a6a30"), x, y, s)


def cot(x, y, s=1.0, quilt="#5a4a50"):
    return g(rect(-190, -100, 380, 24, "#6a5a48", 6) + rect(-190, -110, 380, 18, "#a8a090", 8) + path("M-160 -110 C-100 -140 100 -140 160 -110 Z", quilt) + rect(-196, -110, 14, 110, "#3a281c") + rect(184, -110, 14, 110, "#3a281c"), x, y, s)


def tint(col, o):
    return rect(0, 0, W, H, col, op(o))


def p03a():
    b = room("#8c8a6e", "#7e7c62", win=False, rugcol="#4a2a38")
    b += window(1090, 110, 300, 360, ("#7aa090", "#bcc8b0"), rain=False, seed=5, curtain=None, garden=True)
    b += rug(760, 840, 700, "#4a2a38")
    b += desk(310, 560, 300) + alarm_clock(430, 560) + lamp(290, 560, .65, "#c8a050", halo=False)
    b += cot(800, 800, 1.2)
    b += g(romashov(0, 0, .8, 1, hat=False), 960, 640, 1) if False else ""
    fig = romashov(0, 0, .78, 1, hat=False, tall=.98)
    b += f'<g transform="translate(1000 666) rotate(-90)">{fig}</g>'
    b += line(900, 650, 760, 668, "#c8c8c8", 5) + ell(870, 654, 48, 7, "#6a4a30", op(.0))
    b += ell(860, 700, 30, 10, "#17121a")
    b += tint("#4a7a6a", .16) + tint("#101828", .25)
    b += glow(1240, 300, 420, "#a8d0b0", .18)
    return svg(b)


def p03b():
    b = room("#8a7452", "#7a6648", win=False, lit=True, rugcol="#5a2a2c")
    b += window(1160, 120, 240, 300, ("#0e1230", "#2a2c58"), rain=False, curtain=None, garden=False)
    b += table(520, 580, 360, 190, "#5a4028")
    b += samovar(450, 575, .7) + cup(560, 580, .7)
    b += lamp(640, 570, .9, "#c8603c")
    b += glow(800, 400, 560, "#ffc873", .3)
    # officer holding a sabre with bread
    b += officer(1000, 800, 1.0, hair="#4a3624", moust="#4a3624", hat=False, coat="#34443a", arm=[(40, 20), (90, 6)], arm2=[(-8, 62), (4, 112)])
    b += line(1088, 800 - 244, 1230, 800 - 232, "#d8dce0", 5) + ell(1215, 800 - 240, 16, 11, "#c89048")
    b += gaynan(1290, 820, 1.0, -1, arm=[(-4, 60), (4, 110)]) + soldier(1470, 830, .86, -1, summer=True, hat=False)
    b += lbov(250, 820, 1.0, 1, hat=False, arm=[(20, 60), (30, 110)])
    b += soldier(150, 840, .82, 1, summer=True, hat=False)
    b += tint("#241408", .1)
    return svg(b)


def p03c():
    b = room("#6c6a58", "#5e5c4c", win=False, rugcol="#3a2a34")
    b += window(1040, 120, 300, 360, ("#2a2c50", "#6a5a70"), rain=False, curtain=None, garden=False)
    b += rect(1180, 290, 14, 20, "#ffd890") + glow(1187, 300, 40, "#ffd890", .6)
    b += rect(1400, 80, 12, 600, "#0a0808")
    # door right
    b += rect(1360, 200, 240, 470, "#2a1e1a") + rect(1380, 220, 200, 450, "#1a1214") + glow(1480, 440, 280, "#ffc873", .12)
    b += desk(260, 560, 300) + alarm_clock(360, 560)
    b += cot(640, 790, 1.15, "#4a3a44")
    b += romashov(620, 790, 1.05, 1, hat=False, sit=True, arm=[(14, 50), (50, 100)], arm2=[(10, 60), (60, 100)])
    b += gaynan(1480, 840, 1.1, -1, arm=[(-20, 40), (-60, 20)]) + line(1380, 840 - 250, 1380, 840 - 160, "#8a8a90", 8) + path("M1380 580 q-20 -20 -40 0", "none", "#8a8a90", 8)
    b += tint("#101028", .32) + glow(1187, 300, 220, "#ffd890", .08)
    return svg(b)


def p03e():
    b = room("#6a5a4c", "#5c4e42", win=False, lit=False, rugcol="#4a2a38")
    b += window(160, 120, 240, 320, ("#0e1230", "#2a2c58"), rain=False, curtain=None, garden=False)
    b += desk(800, 560, 440) + lamp(960, 560, 1.0, "#e49aa8") + glow(900, 560, 480, "#ffb8a8", .35)
    b += rect(700, 536, 90, 24, "#f4efe2", 2) + path("M700 536 L745 548 L790 536", "none", "#c8bca8", 2)
    # torn scraps
    r = R(8)
    for _ in range(18):
        x, y = r.uniform(620, 1000), r.uniform(770, 860)
        b += path(f"M{x:.0f} {y:.0f} l{r.uniform(10,22):.0f} {r.uniform(-6,6):.0f} l{r.uniform(-6,4):.0f} {r.uniform(8,14):.0f} Z", "#f2d4dc", op(".9"))
    b += romashov(620, 820, 1.15, 1, hat=False, sit=True, seat="#3a2418", arm=[(30, 60), (70, 60)], arm2=[(30, 80), (76, 56)])
    b += rect(700, 450, 20, 90, "#f2bcc8", 2, 'transform="rotate(12 710 495)"') if False else ""
    b += g(rect(-14, -50, 28, 110, "#f4b8c6", 2) + circ(0, -20, 6, "#fff"), 726, 436, 1, 1, 'transform="rotate(10)"') if False else ""
    b += g(rect(-12, -56, 24, 112, "#f4b8c6", 2) + path("M-6 -20 q6 -8 12 0 q-6 6 -12 0", "#f8f4f4"), 760, 430)
    b += gaynan(1280, 830, 1.1, -1, arm=[(-14, 60), (-20, 100)])
    b += rect(1180, 200, 260, 280, "#2a1e22", 4) + rect(1200, 220, 220, 240, "#3a2a30")
    b += tint("#1a1020", .18)
    return svg(b)


PIC = {
    "01a_drill_parade_ground": p01a, "01b_officers_smoking": p01b, "01c_bek_golden_horse": p01c,
    "01e_officers_debate": p01e, "01g_sabre_lesson": p01g, "01h_colonels_carriage": p01h,
    "02a_empty_parade_ground": p02a, "02b_station_express": p02b, "02c_sunset_road": p02c,
    "02d_dream_staff_officer": p02d, "02f_dream_battle_banners": p02f, "02g_gate_and_garden": p02g,
    "03a_romashov_dusk": p03a, "03b_orderlies_games": p03b, "03c_gaynan_doorway": p03c, "03e_pink_letter": p03e,
}
ALIAS = {
    "01d_bek_among_officers": "01c_bek_golden_horse", "01f_romashov_speaks_up": "01e_officers_debate",
    "01i_colonel_rebukes": "01h_colonels_carriage", "02e_dream_of_heroism": "02d_dream_staff_officer",
    "03d_room_belongings": "03c_gaynan_doorway", "03f_pushkin_bust": "03e_pink_letter",
}

if __name__ == "__main__":
    import os, sys
    out = sys.argv[1] if len(sys.argv) > 1 else "art"
    os.makedirs(out, exist_ok=True)
    for k, f in PIC.items():
        open(f"{out}/{k}.svg", "w", encoding="utf-8").write(f())

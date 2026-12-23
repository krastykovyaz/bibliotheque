#!/usr/bin/env python3
"""The Cossacks, pictures 21-40: the cordon on the Terek, the night watch, the body, the infantry in the stanitsa."""
from chars import *
import artlib

DK = ["#2e241e", "#3a2a22", "#262a30", "#3a3028", "#2a2622"]
HK = ["#1c1612", "#2a2018", "#3a3028"]


# ---------------------------------------------------------------- helpers
def p2_cox(x, y, s=1.0, flip=1, i=0, **k):
    k.setdefault("sword", "#c9c2b0")
    return COS(x, y, s, flip, coat=DK[i % 5], hat_col=HK[i % 3], **k)


def p2_hp(x, y, s, flip, a, tall=1.0):
    return x + flip * a[1][0] * s, y + (-262 * tall + a[1][1]) * s


def p2_gun(x, y, s=1.0, flip=1, tall=1.0, col="#3a2a1c"):
    return g(line(-30, -300 * tall, 22, -96 * tall, col, 7) + line(-30, -300 * tall, -24, -330 * tall, "#666", 5), x, y, s, flip)


def p2_log(x, y, w, r=42, col="#6a4a30"):
    return rect(x - w / 2, y - 2 * r, w, 2 * r, col, r * .5) + ell(x - w / 2 + 3, y - r, r * .4, r * .95, "#8a6a48") + ell(x + w / 2 - 3, y - r, r * .4, r * .95, "#8a6a48")


def p2_sh(x, y, w, o=.25):
    return ell(x, y, w, w * .1, "#000", op(o))


def p2_burka_cloak(x, y, s=1.0, flip=1, col="#14151b", tall=1.0, wide=1.0, sit=False):
    t, w = tall, wide
    if sit:
        d = f"M{-46*w} -222 C{-70*w} -170 {-74*w} -120 {-64*w} -88 L{56*w} -88 C{66*w} -140 {58*w} -190 {44*w} -222 Z"
    else:
        d = f"M{-50*w} {-258*t} C{-78*w} {-170*t} {-86*w} {-80*t} {-80*w} -24 L{72*w} -24 C{84*w} {-90*t} {72*w} {-180*t} {46*w} {-258*t} Z"
    return g(path(d, col) + line(-10, -250 * t if not sit else -216, -14, -40 if not sit else -92, "#ffffff", 3, op(.08)), x, y, s, flip)


def p2_bur(fn, x, y, s, flip, col="#14151b", wide=1.0, tall=1.0, **k):
    return fn(x, y, s, flip, coat=col, **k) + p2_burka_cloak(x, y, s, flip, col, tall, wide)


def p2_sil(x, y, s=.8, flip=1, col="#0a0b12", **k):
    old = (artlib.SKIN, artlib.SKIN2, artlib.INK)
    artlib.SKIN = artlib.SKIN2 = artlib.INK = col
    try:
        r = man(x, y, s, flip, coat=col, trousers=col, hair=col, shirt=col, hat=papakha(col), **k)
    finally:
        artlib.SKIN, artlib.SKIN2, artlib.INK = old
    return r


def p2_back(x, y, s=1.0, flip=1, hair="#2a1d16", **k):
    t = k.get("tall", 1.0)
    return man(x, y, s, flip, hair=hair, **k) + g(ell(8, -262 * t - 40, 33, 32, hair) + (k["hat"](6, -262 * t - 40) if k.get("hat") else ""), x, y, s, flip)


def p2_lump(x, y, w, h, col="#0c0e18", hat="#1a1410", flip=1, rim=None):
    d = f"M{-w/2} 0 C{-w/2} {-h*.55} {-w*.25} {-h} {-w*.05} {-h} C{w*.25} {-h} {w/2} {-h*.5} {w/2} 0 Z"
    b = path(d, col) + ell(w / 2 - 28, -h * .5, 34, 28, hat)
    if rim:
        b += path(f"M{-w*.4} {-h*.55} C{-w*.25} {-h*.95} {-w*.1} {-h-2} {w*.05} {-h-2}", "none", rim, 3, op(.8))
    return g(b, x, y, 1, flip)


def p2_sitgr(x, y, s, flip, col, hair="#3a2a1c", hat="#1c1612"):
    b = path("M-70 0 C-70 -90 -52 -170 -26 -196 L26 -196 C52 -170 80 -100 110 0 Z", col)
    b += head(0, -236, hair, "short", moust=hair) + papakha(hat)(0, -236)
    b += line(70, -60, 24, -300, "#2a1c14", 7) + line(24, -300, 18, -330, "#777", 5) + circ(58, -130, 10, SKIN)
    return g(b, x, y, s, flip)


def p2_dog(x, y, s=1.0, flip=1, col="#8a6a44"):
    b = ""
    for a, c, d in ((-40, -78, -20), (-30, -50, -26), (36, 80, -22), (44, 96, -10)):
        b += path(f"M{a} -58 L{(a+c)/2:.0f} {d-20} L{c} {d}", "none", col, 13)
    b += ell(0, -66, 56, 26, col) + ell(34, -76, 26, 24, "#a68458") + path("M-50 -74 C-76 -90 -84 -112 -76 -132", "none", col, 11)
    b += ell(70, -92, 22, 18, col) + ell(92, -86, 16, 10, "#a68458") + circ(104, -89, 4.5, INK) + path("M58 -104 C54 -134 76 -126 74 -108 Z", "#5a4028") + circ(76, -96, 3, INK)
    b += path("M84 -78 Q98 -66 90 -62", "none", "#d46a6a", 4)
    return g(b, x, y, s, flip)


def p2_pheasant(x, y, s=1.0, flip=1):
    b = path("M-28 0 C-70 6 -110 18 -150 40 C-112 12 -80 -4 -30 -10 Z", "#c0883a") + path("M-26 -4 C-60 -2 -100 8 -130 22 C-96 2 -60 -10 -26 -12 Z", "#8a4a22")
    b += ell(0, 0, 36, 17, "#a8582a") + ell(14, 2, 18, 12, "#7a3a22") + ell(-6, -5, 24, 9, "#c9a050") + circ(40, -10, 10, "#1e6a58") + ell(44, -7, 6, 5, "#c0282a") + path("M49 -10 l10 3 l-9 3 Z", "#d8c060") + circ(44, -12, 2, INK)
    b += line(4, 14, 0, 30, "#6a4a2c", 3) + line(18, 14, 18, 30, "#6a4a2c", 3)
    return g(b, x, y, s, flip)


def p2_hay(x, y, s=1.0):
    b = ell(0, 0, 130, 14, "#000", op(.2)) + path("M-112 0 C-112 -90 -50 -150 0 -160 C50 -150 112 -90 112 0 Z", "#caa650")
    b += "".join(path(f"M{a} -8 q{b_} -70 {c} -130", "none", "#a88a38", 4) for a, b_, c in ((-70, 10, 30), (-20, 4, 10), (30, -4, -6), (76, -12, -40)))
    return g(b + line(0, -160, 0, -208, "#5a4028", 8), x, y, s)


def p2_tower(x, y, s=1.0, col="#6a4a2c", roof="#a8923c"):
    b = ell(0, 0, 130, 14, "#000", op(.22))
    wd = lambda yy: 90 - 34 * (-yy) / 262
    for a, c in ((-1, -1), (1, 1)):
        b += line(a * 90, 0, c * 56, -262, col, 13)
    for y0, y1 in ((0, -130), (-130, -262)):
        b += line(-wd(y0), y0, wd(y1), y1, col, 6) + line(wd(y0), y0, -wd(y1), y1, col, 6) + line(-wd(y1), y1, wd(y1), y1, col, 8)
    b += line(66, -262, 112, 0, "#5a3e24", 5) + line(86, -262, 126, 0, "#5a3e24", 5) + "".join(line(70 + (112 - 66) * k / 6 * 0 + 40 * k / 6, -262 + 262 * k / 6, 90 + 40 * k / 6, -262 + 262 * k / 6, "#5a3e24", 4) for k in range(1, 6))
    b += rect(-104, -280, 208, 18, "#5a3e24") + rect(-98, -330, 8, 52, col) + rect(90, -330, 8, 52, col) + line(-98, -322, 98, -322, col, 7) + line(-98, -296, 98, -296, col, 5)
    b += rect(-92, -392, 9, 114, col) + rect(83, -392, 9, 114, col) + path("M-120 -386 L0 -446 L120 -386 Z", roof) + line(-110, -388, 110, -388, "#6a5a24", 6)
    return g(b, x, y, s)


def p2_aul(x, y, s=1.0):
    b = ""
    for dx, dy, w in ((-130, 0, 70), (-50, 10, 62), (40, -4, 78), (136, 8, 64), (-12, -26, 50)):
        b += rect(dx - w / 2, dy - 34, w, 34, "#9a8a6a") + path(f"M{dx-w/2-6} {dy-34} L{dx-w/2+10} {dy-54} L{dx+w/2-10} {dy-54} L{dx+w/2+6} {dy-34} Z", "#6a5a40") + rect(dx - 6, dy - 22, 12, 22, "#3a2e22")
    for dx, h in ((-70, 120), (86, 150), (20, 90)):
        b += path(f"M{dx} -50 C{dx-20} {-50-h*.4:.0f} {dx+26} {-50-h*.7:.0f} {dx-4} {-50-h:.0f}", "none", "#cfc6b4", 12, op(.55))
    for dx, dy in ((-96, 18), (-20, 22), (70, 20), (110, 24), (-150, 16)):
        b += rect(dx - 3, dy - 16, 6, 16, "#3a2e22") + circ(dx, dy - 20, 4, "#3a2e22")
    return g(b, x, y, s)


def p2_river_day(hz=470, y1=620, sky=("#8fb6d8", "#e8dcc0", "#f3d9a0"), sun=None, ground="#b69a68", seed=3, far=("#7f9bbf", "#98a9bd")):
    b = vgrad(0, 0, W, hz + 20, *sky)
    if sun:
        b += glow(*sun)
    b += hill(hz - 40, far[0], seed, 30) + hill(hz - 6, far[1], seed + 1, 10) + rect(0, hz, W, 50, "#a9a89a")
    b += river(hz + 50, y1, ("#8a6a46", "#a58056"), seed) + reeds(seed, 0, W, hz + 56, 50, "#8a8a50", 24, 54)
    b += reeds(seed + 2, 0, W, y1 - 14, 70, "#7a8a4a", 50, 110)
    b += path(f"M0 {y1-6} C400 {y1-34} 900 {y1-6} 1600 {y1-28} L1600 {H} L0 {H} Z", "#7a6040") + path(f"M0 {y1+10} C400 {y1-18} 900 {y1+10} 1600 {y1-12} L1600 {H} L0 {H} Z", ground)
    return b


def p2_horse(x, y, s=1.0, flip=1, col="#6a3c24", hob=True):
    sd = rect(-44, -212, 96, 30, "#8a2a2a", 8) + path("M-34 -214 C-20 -236 30 -236 44 -214 Z", "#2e1c12") + line(-40, -182, -44, -140, "#2e1c12", 6)
    return horse(x, y, s, flip, col) + g(sd + (line(46, -26, 102, -26, "#e0d0a0", 4) if hob else ""), x, y, s, flip)


def p2_dark(cx, cy, r, o=.6, col="#080a22"):
    i = artlib._id()
    return (f'<defs><radialGradient id="{i}" gradientUnits="userSpaceOnUse" cx="{cx}" cy="{cy}" r="{r}"><stop offset="0" stop-color="{col}" stop-opacity="0"/>'
            f'<stop offset="1" stop-color="{col}" stop-opacity="{o}"/></radialGradient></defs><rect width="{W}" height="{H}" fill="url(#{i})"/>')


def p2_sbox(seed, n, x0, x1, y1):
    r = R(seed)
    return "".join(circ(r.uniform(x0, x1), r.uniform(0, y1), r.uniform(1, 2.4), "#fffbe6", op(f"{r.uniform(.5, 1):.2f}")) for _ in range(n))


def p2_poplar(x, base, h, col="#4a6a34"):
    return rect(x - 4, base - 40, 8, 40, "#3a2a1c") + path(f"M{x} {base-h} C{x+h*.14:.0f} {base-h*.6:.0f} {x+h*.12:.0f} {base-30} {x} {base-30} C{x-h*.12:.0f} {base-30} {x-h*.14:.0f} {base-h*.6:.0f} {x} {base-h} Z", col)


# ---------------------------------------------------------------- 21
def p2_21():
    b = p2_river_day(470, 620, sun=(1250, 450, 520, "#ffd890", .5))
    b += hut(250, 745, .85, stilts=False) + hut(1330, 730, .75, stilts=False, wall_="#c4b48c") + hut(560, 700, .5, stilts=False, wall_="#bfae88")
    b += tree(1530, 745, 270, "#2e2018", ("#4a6a34", "#5a7a3a", "#3a5a2c"), 7)
    b += p2_tower(800, 750, 1.25) + p2_hay(1070, 775, 1.0)
    b += fence(1380, 1580, 790, 60) + fence(60, 330, 800, 56, seed=5)
    for hx, hy, hs, fl in ((960, 805, .55, -1), (1190, 800, .5, 1), (610, 815, .55, 1)):
        b += p2_sh(hx, hy, 80) + p2_horse(hx, hy, hs, fl)
    for i, (cx, cy, fl) in enumerate(((520, 790, 1), (700, 840, -1), (900, 850, 1), (1260, 835, -1), (350, 810, 1))):
        b += p2_sh(cx, cy, 36, .3) + p2_cox(cx, cy, .5, fl, i)
    b += tufts(4, 770, 890, 36, "#8a7a40")
    return svg(b)


# ---------------------------------------------------------------- 22
def p2_22():
    b = p2_river_day(420, 540, sky=("#a9c6dc", "#f4d8a0", "#f0b878"), sun=(900, 470, 560, "#ffc070", .55), ground="#b8a070")
    b += hut(230, 705, 1.25, stilts=False, roof="#9a8434") + p2_tower(1440, 700, 1.4)
    b += rect(0, 700, W, 200, "#b8a070", 0, op(.0))
    b += p2_hay(700, 700, .7) + fence(1000, 1250, 720, 70)
    b += p2_sh(1300, 830, 110) + p2_horse(1290, 830, .9, -1, "#5a3420") + p2_sh(1470, 810, 100) + p2_horse(1450, 810, .72, -1, "#3a2a20")
    b += p2_cox(1170, 820, 1.05, 1, 1, arm=[(34, 54), (84, 84)], arm2=[(0, 70), (6, 112)]) + p2_sh(1170, 820, 50)
    b += samovar(500, 800, .75) + ell(500, 705, 14, 30, "#ffffff", op(.15))
    b += p2_cox(400, 790, 1.05, 1, 2, arm=[(34, 82), (0, 66)], arm2=[(-6, 70), (36, 60)]) + p2_sh(400, 795, 50)
    b += p2_log(750, 805, 290, 42) + p2_cox(690, 805, 1.0, 1, 0, sit=True, arm=[(26, 64), (60, 20)])
    b += circ(748, 551 + 0, 0, "#fff")
    # pipe and smoke
    b += line(722, 559, 748, 566, "#3a2a1c", 5) + circ(750, 564, 6, "#5a3a24") + "".join(circ(756 + 14 * k, 535 - 34 * k, 12 + 5 * k, "#ddd8d0", op(.45 - .08 * k)) for k in range(4))
    b += rect(930, 718, 110, 90, "#6a4a2c") + p2_cox(1000, 808, 1.0, -1, 3, sit=True, arm=[(30, 60), (70, 105)], arm2=[(10, 70), (50, 108)])
    b += g(line(-30, -112, 150, -128, "#3a2a1c", 8) + line(110, -126, 190, -131, "#777", 6), 1000, 808, 1, -1)
    b += tufts(8, 780, 890, 30, "#8a7a40")
    return svg(b)


# ---------------------------------------------------------------- 23
def p2_23():
    b = vgrad(0, 0, W, 600, "#e8d49a", "#f2e0b0", "#f6ecd2") + glow(1200, 420, 520, "#fff0c0", .5)
    b += hill(470, "#bdb39a", 4, 20) + rect(0, 520, W, 60, "#b4a888") + river(560, 720, ("#8a6e4c", "#a88a60"), 3) + reeds(5, 0, W, 566, 50, "#8a8a50", 20, 46)
    b += p2_aul(1140, 548, 1.05)
    b += rect(0, 700, W, 200, "#3a2e22")
    b += "".join(rect(x, 700, 70, 200, "#2e251c", 0, op(.5)) for x in range(0, 1600, 160))
    b += rect(240, 742, 1320, 60, "#3a2a1c") + path("M240 742 L1560 742 L1600 800 L200 800 Z", "#2a1e14")
    b += line(240, 487, 1560, 487, "#6a4a2c", 12) + line(240, 580, 1560, 580, "#6a4a2c", 8)
    b += "".join(rect(x, 487, 10, 224, "#5a3e24") for x in (250, 700, 1150, 1540))
    b += LUK(620, 705, 1.45, 1, arm=[(34, 80), (80, 122)], arm2=[(10, 72), (52, 122)])
    b += rect(240, 700, 1320, 44, "#7a5a36") + "".join(line(x, 700, x, 744, "#4a3220", 3) for x in range(280, 1560, 90)) + rect(240, 698, 1320, 6, "#9a7a4a")
    b += rect(296, 0, 16, 700, "#5a3e24") + rect(1488, 0, 16, 700, "#5a3e24")
    b += "".join(line(300, 800 + 0, 330 + 30 * k, 900, "#5a3e24", 12) for k in (0,)) + line(1500, 800, 1470, 900, "#5a3e24", 12) + line(300, 800, 1470, 900, "#4a3220", 8) + line(1500, 800, 330, 900, "#4a3220", 8)
    return svg(b)


# ---------------------------------------------------------------- 24
def p2_24():
    b = p2_river_day(440, 600, sky=("#7fb2de", "#cfe0e6", "#f6e2b0"), sun=(1300, 380, 520, "#fff0b0", .5), ground="#bda46c")
    b += p2_tower(250, 740, 1.2) + hut(640, 700, .75, stilts=False, wall_="#c6b68e") + tufts(3, 700, 760, 10, "#7a8a40")
    b += path("M1600 800 C1300 820 1000 850 700 900 L1100 900 C1300 880 1500 860 1600 850 Z", "#d8c590")
    b += reeds(9, 1380, 1600, 790, 24, "#7a8a4a", 120, 200)
    for i, cx in enumerate((500, 600, 710)):
        up = i == 1
        b += p2_sh(cx, 800, 46) + p2_cox(cx, 800, .98, 1, i + 1, arm=[(30, 30), (54, -34)] if up else None)
    b += p2_sh(1180, 830, 70) + ERO(1180, 830, 1.18, -1, arm=[(10, 70), (-10, 100)]) + p2_gun(1180, 830, 1.18, -1, 1.05, "#2a1c14")
    b += p2_sh(930, 835, 70) + p2_dog(930, 835, 1.1, -1)
    b += tufts(5, 800, 890, 40, "#8a7a40")
    return svg(b)


# ---------------------------------------------------------------- 25
def p2_25():
    b = p2_river_day(400, 520, sky=("#c8b68a", "#f0cc88", "#f4b868"), sun=(1000, 420, 600, "#ffb860", .6), ground="#b89a60", far=("#8a8aa0", "#a49a90"))
    b += hut(250, 680, 1.15, stilts=False, wall_="#d4b878", roof="#9a8030") + hut(1290, 670, 1.05, stilts=False, wall_="#d4b878", roof="#9a8030") + hut(780, 650, .8, stilts=False, wall_="#c8aa6c", roof="#8a7228")
    b += rect(0, 660, W, 240, "#b89a60", 0, op(.0)) + ell(800, 600, 700, 40, "#ffb040", op(.1))
    b += p2_log(780, 700, 170, 34) + p2_sh(790, 700, 70, .2) + p2_cox(800, 700, .8, 1, 2, sit=True, tilt=22, arm=[(20, 60), (40, 70)])
    b += p2_log(330, 820, 330, 50, "#6a4a30") + p2_sh(330, 822, 200)
    b += ERO(280, 820, 1.2, 1, sit=True, tilt=-10, arm=[(30, 60), (70, 100)], arm2=[(10, 70), (50, 102)]) + g(line(-10, -114, 150, -140, "#3a2a1c", 8) + line(110, -134, 190, -144, "#888", 6), 280, 820, 1.2, 1)
    b += p2_sh(1060, 830, 56) + LUK(1060, 830, 1.2, -1, arm=[(34, 82), (0, 66)], arm2=[(-6, 70), (36, 60)])
    b += tufts(7, 790, 890, 36, "#8a7a40") + glow(800, 600, 600, "#ffb860", .18)
    return svg(b)


# ---------------------------------------------------------------- 26
def p2_26():
    b = vgrad(0, 0, W, 560, "#2a3a6e", "#6a6a90", "#e8905a", "#f4b868") + p2_sbox(3, 3, 1000, 1300, 150)
    b += hill(520, "#4a4a68", 3, 20) + rect(0, 590, W, 310, "#8a7452") + vgrad(0, 590, W, 310, "#8a7452", "#5a4a38")
    b += hut(300, 660, 1.1, stilts=False, lit=True, wall_="#b8a47c", roof="#6a5a28") + hut(1290, 650, 1.0, stilts=False, lit=True, wall_="#b8a47c", roof="#6a5a28") + hut(800, 625, .6, stilts=False, wall_="#a89470", roof="#5a4a24")
    for i, (cx, cy, fl, s) in enumerate(((470, 800, 1, 1.05), (620, 815, 1, 1.0), (1000, 815, -1, 1.0), (1160, 800, -1, 1.05), (900, 770, -1, .85))):
        b += p2_sh(cx, cy, 44) + p2_cox(cx, cy, s, fl, i, tilt=-8 if i % 2 else 6, arm=[(20, 62), (40, 20)] if i == 3 else None)
    b += p2_sh(800, 835, 50) + NAZ(800, 835, 1.15, 1, tilt=-6, arm=[(40, 56), (96, 84)], arm2=[(10, 70), (50, 100)])
    b += p2_pheasant(800 + 40, 835 - 160, .85, 1)
    b += tufts(2, 800, 890, 30, "#4a4a30") + rect(0, 0, W, H, "#2a2050", 0, op(.2))
    return svg(b)


# ---------------------------------------------------------------- 27
def p2_27():
    b = vgrad(0, 0, W, 700, "#05081a", "#101a3a") + stars(5, 90, 400)
    b += hill(560, "#10162a", 6, 18) + rect(0, 620, W, 280, "#2a2218") + vgrad(0, 620, W, 280, "#34281c", "#140e0c")
    b += hut(250, 680, 1.15, stilts=False, wall_="#3a3430", roof="#262218") + hut(740, 640, .8, stilts=False, wall_="#34302c", roof="#221e16") + p2_tower(1430, 700, 1.4, "#241a12", "#2a2418")
    # log seats and people
    b += p2_log(1060, 820, 200, 40, "#3a2a1c") + p2_cox(1040, 820, 1.0, -1, 0, sit=True)
    b += p2_log(1330, 800, 200, 40, "#3a2a1c") + p2_cox(1330, 800, .95, -1, 3, sit=True)
    b += p2_cox(800, 700, .8, 1, 4, sit=False) if False else ""
    b += p2_log(900, 700, 150, 30, "#3a2a1c") + p2_cox(900, 700, .72, -1, 4, sit=True)
    b += p2_log(450, 820, 250, 42, "#3a2a1c") + p2_cox(430, 820, 1.0, 1, 1, sit=True, arm=[(30, 60), (64, 100)], arm2=[(10, 70), (44, 106)])
    b += p2_pheasant(520, 700, .8, 1) + "".join(path(f"M{410+30*k} 830 q10 -6 20 0", "none", "#c9a050", 3) for k in range(5))
    b += p2_cox(620, 815, 1.1, 1, 2, arm=[(36, 60), (100, 80)], arm2=[(12, 70), (60, 96)])
    b += g(line(60, -180, 200, -80, "#3a3a3a", 6), 620, 815, 1.1, 1)
    # fire, tripod, pot
    b += ell(800, 790, 200, 26, "#000", op(.35)) + line(800, 560, 710, 790, "#3a2a1c", 9) + line(800, 560, 890, 790, "#3a2a1c", 9) + line(800, 560, 800, 800, "#3a2a1c", 8)
    b += campfire(800, 792, 1.6) + line(800, 560, 800, 620, "#555", 4)
    b += path("M738 640 L862 640 C876 690 856 726 800 730 C744 726 724 690 738 640 Z", "#1c1c20") + ell(800, 640, 62, 12, "#55555a") + ell(800, 641, 52, 8, "#d8b06a") + path("M740 650 C750 700 760 716 800 718", "none", "#ffffff", 3, op(.12))
    b += path("M772 612 C760 580 790 560 780 520", "none", "#ddd", 12, op(.3)) + path("M826 616 C840 580 810 556 826 516", "none", "#ddd", 12, op(.25))
    b += p2_dark(800, 740, 760, .7) + glow(800, 700, 480, "#ff9a3c", .35)
    r = R(9)
    b += "".join(circ(800 + r.uniform(-90, 90), r.uniform(330, 610), r.uniform(2, 4), "#ffb040", op(f"{r.uniform(.5, 1):.2f}")) for _ in range(34))
    return svg(b)


# ---------------------------------------------------------------- 28
def p2_28():
    b = vgrad(0, 0, W, 700, "#02030a", "#0a1226", "#1a2442") + stars(7, 70, 400)
    b += rect(0, 470, W, 130, "#10182c") + vgrad(0, 470, W, 130, "#0e1628", "#1a2642") + "".join(path(f"M{x} {500+k*18} q40 -6 80 0", "none", "#6a7aa0", 2, op(.35)) for k, x in enumerate(range(80, 1500, 230)))
    b += reeds(3, 0, W, 640, 120, "#1a2a20", 80, 190) + reeds(4, 0, W, 650, 70, "#2a3a28", 60, 130)
    b += rect(0, 660, W, 240, "#1a1612") + vgrad(0, 660, W, 240, "#1e1814", "#0a0808")
    b += fence(0, 1600, 780, 100, "#3a2e22", 4)
    b += ell(800, 820, 340, 50, "#ffd27a", op(.22)) + rect(793, 560, 14, 240, "#3a2a1c") + rect(776, 530, 48, 40, "#d8b050", 4) + rect(784, 538, 32, 24, "#fff0b0") + glow(800, 548, 300, "#ffd27a", .6)
    b += p2_sh(560, 840, 56, .3) + LUK(560, 840, 1.2, 1, arm=[(14, 66), (22, 116)])
    # whistling mouth hint
    b += circ(560 + 1.2 * 38, 840 - 1.2 * 280, 3.2, "#3a1a1a")
    b += p2_sh(1030, 840, 56, .3) + NAZ(1030, 840, 1.12, -1, tilt=-8, arm=[(40, 20), (80, -30)], arm2=[(10, 70), (30, 108)])
    b += p2_dark(800, 780, 900, .45, "#000010") + glow(800, 790, 320, "#ffd27a", .18)
    return svg(b)


# ---------------------------------------------------------------- 29
def p2_29():
    b = vgrad(0, 0, W, 760, "#06091a", "#101a38", "#2a3a5c") + stars(4, 80, 380)
    b += path("M0 560 C500 540 900 560 1100 600 C1300 650 1450 700 1600 720 L1600 760 L0 700 Z", "#0c1020")
    b += rect(980, 740, 620, 160, "#10182c") + vgrad(1000, 744, 600, 60, "#2a3a5a", "#1c2a46") + path("M1000 770 q60 -8 120 0 M1250 790 q60 -8 120 0", "none", "#7a8ab0", 2, op(.5))
    b += reeds(5, 900, 1600, 760, 60, "#05080e", 120, 260) + reeds(6, 850, 1500, 740, 50, "#080c14", 90, 200)
    b += path("M0 640 C300 620 700 628 1000 660 C1200 690 1400 780 1600 800 L1600 900 L0 900 Z", "#0a0d16")
    b += path("M0 640 C300 620 700 628 1000 660", "none", "#2a3a5c", 3, op(.7))
    for i, (cx, cy, fn) in enumerate(((670, 665, ERO), (520, 656, COS), (380, 648, COS), (250, 640, COS))):
        col = ["#15161c", "#101218", "#14151b", "#0e1016"][i]
        b += (p2_bur(fn, cx, cy, .82, 1, col, 1.3, 1.05) if fn is ERO else p2_sil(cx, cy, .82, 1, "#0b0d15") + p2_burka_cloak(cx, cy, .82, 1, col)) + p2_gun(cx, cy, .82, 1, 1.0, "#2a2a30")
    b += reeds(8, 0, 700, 900, 50, "#04060a", 120, 240)
    return svg(b)


# ---------------------------------------------------------------- 30
def p2_30():
    b = vgrad(0, 0, W, 420, "#030616", "#0c1838", "#26385e") + stars(2, 110, 330)
    b += rect(0, 400, W, 14, "#070a14") + vgrad(0, 414, W, 260, "#1a2a4c", "#0a1224") + glow(800, 470, 500, "#6a82b0", .25)
    b += "".join(path(f"M{x} {430+k*22} q50 -6 100 0", "none", "#8a9ac4", 2, op(.3)) for k, x in enumerate(range(60, 1500, 170)))
    b += rect(0, 660, W, 240, "#0e1620") + vgrad(0, 640, W, 260, "#132030", "#070b12")
    b += path("M0 660 C400 640 900 650 1600 640 L1600 680 L0 690 Z", "#08101a")
    b += reeds(3, 0, W, 690, 90, "#050c12", 100, 200)
    # driftwood heap
    r = R(5)
    for k in range(14):
        x0 = r.uniform(430, 1130)
        b += line(x0, 735, x0 + r.uniform(-130, 130), 735 - r.uniform(20, 70), "#2a2a30", r.uniform(8, 16))
    b += rect(400, 730, 780, 18, "#12161e")
    b += p2_lump(560, 830, 330, 110, "#0a0c14", "#161210", 1, "#3a4a78") + line(660, 800, 820, 700, "#1a1a20", 7)
    b += p2_lump(1030, 835, 340, 115, "#0a0c14", "#161210", 1, "#3a4a78") + line(1140, 804, 1330, 706, "#1a1a20", 7)
    b += reeds(11, 0, 400, 900, 60, "#04080e", 160, 340) + reeds(12, 1250, 1600, 900, 60, "#04080e", 160, 340) + reeds(13, 380, 1250, 900, 40, "#070c14", 60, 120)
    b += reeds(14, 100, 1500, 700, 30, "#0c1a24", 120, 220, ) if False else ""
    return svg(b)


# ---------------------------------------------------------------- 31
def p2_31():
    b = vgrad(0, 0, W, 660, "#05081a", "#0a1230", "#16224a") + p2_sbox(4, 130, 0, 840, 430)
    b += path("M780 0 L1600 0 L1600 560 L1000 560 C900 400 880 200 780 0 Z", "#04050c", "", 0) if False else ""
    b += path("M760 0 L1600 0 L1600 540 L900 540 C870 380 860 200 760 0 Z", "#05060f") + path("M760 0 C860 200 870 380 900 540", "none", "#1a2444", 18, op(.5))
    b += rect(0, 470, W, 8, "#04060c") + vgrad(0, 478, W, 130, "#0e1830", "#070c18") + p2_sbox(5, 40, 0, 800, 90).replace('cy="', 'cy="0').replace('cy="0', 'cy="') if False else ""
    b += "".join(circ(r_[0], 480 + r_[1], 1.6, "#cfd8f0", op(.35)) for r_ in ((120, 20), (260, 50), (400, 30), (560, 70), (700, 40), (90, 90)))
    b += reeds(3, 0, W, 612, 70, "#060d10", 40, 80)
    b += path("M0 612 C500 596 1000 600 1600 590 L1600 900 L0 900 Z", "#0a0f16") + path("M0 612 C500 596 1000 600 1400 592", "none", "#243258", 3, op(.7))
    b += vgrad(0, 700, W, 200, "#0a0f16", "#05070c") + reeds(5, 0, W, 900, 80, "#04070b", 80, 220)
    for cx in (330, 480):
        b += p2_lump(cx, 625, 130, 52, "#0c0e18", "#16120e", 1, "#2a3a66")
    b += p2_log(1100, 625, 220, 30, "#161a22") + p2_sh(1100, 625, 120, .3)
    b += man(1060, 625, .75, 1, coat="#101218", trousers="#0e1016", hat=papakha("#14110e"), sit=True, hair="#3a2a1c", arm=[(30, 60), (60, 104)], arm2=[(10, 70), (44, 106)])
    b += p2_burka_cloak(1060, 625, .75, 1, "#14151b", 1.0, 1.0, True) + g(line(-10, -112, 150, -118, "#2a1c14", 8) + line(120, -117, 180, -119, "#777", 5), 1060, 625, .75, 1)
    return svg(b)


# ---------------------------------------------------------------- 32
def p2_32():
    b = vgrad(0, 0, W, 540, "#0a0d18", "#1c2234", "#3a4256")
    b += path("M0 0 L1600 0 L1600 230 C1400 270 1100 360 800 420 C500 470 250 500 0 515 Z", "#07080f")
    r = R(8)
    for k in range(16):
        x = r.uniform(-100, 1700)
        b += ell(x, r.uniform(20, 300) * (1 - x / 3600), r.uniform(200, 340), r.uniform(70, 120), r.choice(["#05060c", "#0a0c14", "#0d101a"]), op(".8"))
    b += path("M0 515 C250 500 500 470 800 420 C1100 360 1400 270 1600 230", "none", "#161a28", 10, op(.6))
    b += rect(0, 520, W, 30, "#0a0c14") + vgrad(0, 550, W, 150, "#4a5468", "#7a849a") + ell(1000, 610, 24, 6, "#10131c")
    b += "".join(path(f"M{x} {566+k*16} q50 -7 100 0", "none", "#c8d0e0", 2, op(.35)) for k, x in enumerate(range(60, 1500, 180)))
    b += rect(0, 700, W, 200, "#0a0c12") + vgrad(0, 690, W, 210, "#10131c", "#05060a") + path("M0 700 C500 690 1000 696 1600 690", "none", "#3a4258", 3, op(.7))
    b += reeds(3, 300, W, 710, 60, "#05070b", 60, 140)
    b += p2_sil(220, 730, .55, 1, hat=None) if False else p2_sil(220, 735, .55, 1, gaz=None) + g(line(20, -150, 34, -330, "#05060a", 5), 220, 735, .55, 1)
    b += reeds(6, 0, 160, 900, 20, "#04050a", 60, 160)
    return svg(b)


# ---------------------------------------------------------------- 33
def p2_33():
    b = vgrad(0, 0, W, 560, "#16223e", "#3a4c76", "#8a98b4") + p2_sbox(6, 18, 0, 1600, 160)
    b += rect(0, 470, W, 12, "#2a3550") + vgrad(0, 480, W, 220, "#44587e", "#2a3a5a") + "".join(path(f"M{x} {500+k*20} q50 -6 100 0", "none", "#a8b8d8", 2, op(.4)) for k, x in enumerate(range(40, 1500, 200)))
    b += ell(1150, 560, 46, 9, "#1a2030") + ell(1180, 556, 24, 6, "#2a3040")
    b += rect(0, 690, W, 210, "#6a6a78") + vgrad(0, 690, W, 210, "#6a7088", "#3a4056") + path("M0 700 C500 686 1000 696 1600 684", "none", "#9aa6c0", 3, op(.6))
    b += reeds(3, 0, 400, 720, 30, "#2a3a34", 100, 200) + reeds(4, 1250, 1600, 720, 30, "#2a3a34", 100, 200)
    # Nazarka lying waking
    b += p2_lump(330, 790, 320, 80, "#1e2230", "#241c16", 1, "#5a6a96") + g(head(0, 0, "#8a6a44", "short") + papakha("#241c16")(0, 0), 470, 710, 1, 1)
    # Ergushov sits up at right
    b += p2_sitgr(1030, 800, 1.1, 1, "#1c2030", "#3a2a1c", "#1c1612")
    # Lukashka crouches
    b += man(770, 800, 1.25, 1, coat=CHERK, trousers="#241c18", hair="#15100d", moust="#15100d", hat=papakha(PAPA, "#a62a2a"), gaz="#d4d0c4", wide=.88, tall=.62, arm=[(70, -8), (150, 4)], arm2=[(10, 40), (50, 60)])
    b += g(line(-20, -60, 90, -150, "#2a1c14", 7), 770, 800, 1.25, 1) + glow(800, 600, 700, "#8a98c0", .15)
    return svg(b)


# ---------------------------------------------------------------- 34
def p2_34():
    b = vgrad(0, 0, W, 460, "#04081a", "#0e1838", "#34466e") + stars(9, 100, 330)
    b += rect(0, 430, W, 10, "#0a0e1c") + vgrad(0, 440, W, 270, "#2a3a60", "#0c1426") + glow(1000, 500, 420, "#8aa0d0", .25)
    b += "".join(path(f"M{x} {462+k*22} q60 -7 120 0", "none", "#9aaad0", 2, op(.3)) for k, x in enumerate(range(30, 1500, 200)))
    b += ell(980, 548, 34, 7, "#05070e") + ell(930, 590, 10, 4, "#05070e") + ell(1050, 574, 9, 4, "#05070e") + ell(1010, 612, 8, 3, "#05070e")
    b += "".join(path(f"M{x-18} {y} q18 6 36 0", "none", "#aab8d8", 2, op(.5)) for x, y in ((930, 594), (1050, 578), (1010, 616), (980, 556)))
    b += path("M0 700 C500 680 900 700 1600 690 L1600 900 L0 900 Z", "#090c14") + path("M0 700 C500 680 900 700 1000 700", "none", "#3a4a70", 3, op(.7))
    b += reeds(3, 0, W, 705, 50, "#04060b", 60, 140)
    b += p2_sil(230, 760, .8, 1, arm=[(55, 22), (115, 2)]) + p2_sil(360, 765, .8, 1) + g(line(40, -250, 170, -230, "#05060a", 6) + line(20, -240, 60, -220, "#05060a", 6), 360, 765, .8, 1)
    b += p2_sil(500, 770, .8, 1, arm=[(50, 20), (100, 6)], arm2=[(40, 30), (70, 14)]) + g(line(-10, -237, 150, -255, "#05060a", 6), 500, 770, .8, 1)
    fx, fy = 500 + 150 * .8, 770 - 255 * .8
    b += glow(fx, fy, 70, "#fff2b0", .95) + circ(fx, fy, 7, "#ffffff") + path(f"M{fx} {fy-8} C{fx+30} {fy-60} {fx-10} {fy-110} {fx+40} {fy-170} C{fx+70} {fy-200} {fx+120} {fy-220} {fx+190} {fy-240}", "none", "#8a96b0", 14, op(.4))
    b += reeds(6, 0, W, 900, 40, "#03050a", 80, 200)
    return svg(b)


# ---------------------------------------------------------------- 35
def p2_35():
    b = vgrad(0, 0, W, 520, "#8a8a9c", "#b4b0b8", "#d4cec8") + glow(900, 470, 700, "#ffffff", .3)
    b += hill(470, "#a09aa4", 5, 14) + rect(0, 500, W, 40, "#8e8a86") + vgrad(0, 530, W, 190, "#8a7658", "#a89674")
    b += "".join(path(f"M{x} {560+k*22} q60 -7 120 0", "none", "#d8d0c0", 2, op(.4)) for k, x in enumerate(range(30, 1500, 190)))
    b += ell(1060, 610, 190, 15, "#b8a67c") + ell(1070, 604, 74, 10, "#2c2a30") + ell(1030, 599, 30, 7, "#3a3640")
    b += rect(0, 718, W, 182, "#b4a484") + vgrad(0, 718, W, 182, "#b8a888", "#8e8068") + path("M0 650 C150 660 300 690 440 722 L0 740 Z", "#c4b290") + ell(200, 780, 300, 40, "#d4c4a0", op(.5))
    b += ell(150, 740, 60, 14, "#2a2420") + papakha("#1c1612")(150, 724) + line(100, 746, 230, 726, "#c9c2b0", 4)
    wm = man(430, 650, .7, 1, coat="#e6e2d6", trousers="#4a4036", hair="#15100d", arm=[(24, 70), (40, 108)], arm2=[(-6, 70), (-4, 112)])
    b += wm + g(ell(8, -262 - 40, 33, 32, "#15100d"), 430, 650, .7, 1)
    b += ell(430, 650 - 18, 100, 16, "#8e7e60", op(.82)) + path("M345 632 q40 -7 90 0 q40 -8 70 0", "none", "#e8e0d0", 2, op(.6)) + ell(430, 652, 90, 14, "none", 'stroke="#e8e0d0" stroke-width="2" opacity=".5"')
    b += "".join(path(f"M{x} {620+k*10} l60 0", "none", "#8e7e60", 3, op(.5)) for k, x in enumerate((470, 540, 620)))
    b += vgrad(0, 440, W, 120, "#ffffff00", "#ffffff44", "#ffffff00")
    b += reeds(3, 1180, 1600, 800, 40, "#4a5a3a", 150, 280) + p2_cox(1360, 790, .8, -1, 1) + p2_cox(1450, 800, .8, -1, 3, tilt=6)
    b += reeds(4, 1250, 1600, 900, 40, "#5a6a40", 130, 260) + reeds(5, 0, 120, 900, 12, "#5a6a40", 100, 180)
    b += rect(0, 0, W, H, "#a8a0b0", 0, op(.12))
    return svg(b)


# ---------------------------------------------------------------- 36
def p2_36():
    b = vgrad(0, 0, W, 500, "#a0a8c8", "#e6b8c0", "#f6d6c4") + glow(800, 470, 700, "#ffe0d0", .5)
    b += hill(450, "#c0aab8", 6, 16) + rect(0, 490, W, 40, "#c8b4b8") + vgrad(0, 520, W, 220, "#c8aeb4", "#a8949c")
    b += "".join(path(f"M{x} {570+k*20} q60 -7 120 0", "none", "#ffffff", 2, op(.45)) for k, x in enumerate(range(30, 1500, 190)))
    b += reeds(3, 0, W, 530, 60, "#8a9a78", 24, 50)
    # haul in the water
    b += ell(850, 650, 130, 20, "#8a7a82") + f'<g transform="rotate(-8 850 640)">' + g(path("M-150 0 C-150 -24 -60 -34 0 -32 C70 -32 150 -26 150 0 C100 14 -100 14 -150 0 Z", "#3e3a44") + path("M-120 -10 L120 -10", "none", "#b8b0a4", 5, op(.6)) + path("M-60 -26 L-50 8 M30 -28 L40 8", "none", "#b8b0a4", 4, op(.5)), 850, 640) + '</g>'
    for cx, cy in ((720, 655), (990, 640)):
        b += p2_sil(cx, cy, .5, 1, col="#3a3040") + ell(cx, cy - 12, 56, 9, "#b4a0a8", op(.8))
    ropes = ""
    for hx, hy in ((470, 560), (560, 575)):
        ropes += line(hx, hy, 730, 625, "#4a3a2c", 3)
    b += ropes
    b += rect(0, 700, W, 200, "#d4bcb0") + vgrad(0, 700, W, 200, "#d8c0b4", "#a8909a") + path("M0 700 C400 690 800 704 1600 692", "none", "#ffffff", 3, op(.4))
    for cx, cy, i in ((400, 790, 1), (500, 810, 3)):
        a = [(40, 40), (96, 60)]
        b += p2_sh(cx, cy, 40, .2) + p2_cox(cx, cy, .9, 1, i, arm=a, arm2=[(30, 50), (80, 66)])
    b += line(*p2_hp(400, 790, .9, 1, [(40, 40), (96, 60)]), 730, 628, "#4a3a2c", 3) + line(*p2_hp(500, 810, .9, 1, [(40, 40), (96, 60)]), 735, 632, "#4a3a2c", 3)
    b += p2_sh(1280, 830, 70, .2) + ERO(1280, 830, 1.1, -1) + p2_gun(1280, 830, 1.1, -1, 1.05) + p2_dog(1080, 835, 1.0, -1, "#6a5a4a")
    b += reeds(7, 1380, 1600, 780, 30, "#7a8a68", 120, 230) + reeds(8, 0, 160, 790, 18, "#7a8a68", 110, 200)
    b += vgrad(0, 480, W, 180, "#ffffff00", "#ffffff2a", "#ffffff00")
    return svg(b)


# ---------------------------------------------------------------- 37
def p2_37():
    b = vgrad(0, 0, W, 500, "#bcc0c6", "#d6d8da", "#e4e0d8") + hill(450, "#a8aeb4", 3, 12) + rect(0, 480, W, 40, "#98a094") + vgrad(0, 510, W, 130, "#8a8a7c", "#9a9a8c")
    b += reeds(3, 0, W, 520, 60, "#8a9468", 24, 50) + reeds(4, 0, W, 640, 60, "#7a8860", 70, 130)
    b += rect(0, 620, W, 280, "#cbb98f") + vgrad(0, 620, W, 280, "#d2c09a", "#b8a47c") + tufts(5, 700, 890, 20, "#9a9060")
    b += path("M0 622 C400 612 800 628 1600 616", "none", "#a89870", 4)
    # far ring figures
    for cx, fl, i in ((570, 1, 0), (1030, -1, 2)):
        b += p2_sh(cx, 745, 40, .2) + p2_cox(cx, 745, .8, fl, i)
    # the body
    b += ell(800, 815, 260, 26, "#000", op(.2)) + path("M640 810 C650 740 740 724 800 726 C880 726 960 744 970 812 Z", "#7a7c80") + path("M700 800 C720 760 760 744 800 742 M820 744 C870 750 900 770 920 800", "none", "#5a5c60", 4, op(.7))
    b += path("M966 806 l30 -14 l10 14 l-6 14 l-30 0 Z", "#1a1412") + path("M978 826 l34 -6 l8 14 l-30 12 Z", "#1a1412")
    b += p2_sh(330, 810, 50, .2) + LUK(330, 810, 1.2, 1, arm=[(4, 70), (6, 118)], arm2=[(-6, 70), (-4, 116)])
    b += p2_sh(1300, 810, 60, .2) + ERO(1300, 810, 1.2, -1, tilt=10, arm=[(10, 70), (4, 114)])
    b += p2_back(450, 885, 1.0, 1, hat=papakha("#241a14"), coat="#3a2a22", trousers="#241c18") + p2_back(1160, 885, 1.05, 1, hat=papakha("#2a2018"), coat="#2e2a2e", trousers="#241c18")
    return svg(b)


# ---------------------------------------------------------------- 38
def p2_38():
    b = vgrad(0, 0, W, 520, "#a8b8d8", "#f2d0b8", "#fbe0a0") + glow(1350, 480, 600, "#ffe8a0", .55)
    b += hill(470, "#b0a8b8", 4, 14)
    b += rect(0, 490, W, 20, "#98a084") + vgrad(0, 500, W, 120, "#8e9a74", "#7a8a60")
    # stanitsa far right
    for hx, hs in ((1340, .32), (1430, .26), (1510, .3)):
        b += hut(hx, 560, hs, stilts=False, wall_="#d4c4a0", roof="#8a7a34")
    b += p2_poplar(1280, 560, 90) + p2_poplar(1560, 560, 100)
    b += reeds(3, 0, W, 580, 80, "#8a9a50", 50, 110)
    b += path("M0 700 C300 640 700 690 1000 640 C1250 600 1450 590 1600 580 L1600 640 C1400 650 1250 680 1000 720 C700 760 300 740 0 800 Z", "#d8c490")
    b += rect(0, 760, W, 140, "#c8b078", 0, op(.0)) + reeds(5, 0, W, 900, 70, "#7a8a40", 120, 260) + reeds(6, 0, 300, 700, 20, "#8a9a50", 90, 150)
    # leader with horse
    b += p2_sh(1000, 650, 80, .2) + p2_horse(1000, 650, .5, 1, "#5a3420", False) + p2_sh(1150, 665, 36, .2) + p2_cox(1150, 665, .58, 1, 2)
    hx, hy = p2_hp(1150, 665, .58, 1, [(14, 66), (22, 116)])
    b += line(hx, hy, 1000 + 190 * .5, 650 - 216 * .5, "#3a2a1c", 3)
    # stretcher and bearers
    b += p2_sh(640, 650, 250, .18)
    for cx in (560, 910):
        b += p2_cox(cx, 640, .55, 1, 1, arm=[(10, 68), (20, 112)])
    sy = 650 - 88 * .58
    b += line(500, sy + 6, 980, sy + 6, "#4a3a2c", 5) + line(500, sy + 12, 980, sy + 12, "#3a2a1c", 5) + path(f"M520 {sy+2} L960 {sy+2} L950 {sy-4} L530 {sy-4} Z", "#8a6a48")
    b += path(f"M530 {sy-4} C530 {sy-34} 640 {sy-44} 740 {sy-42} C860 {sy-42} 950 {sy-30} 954 {sy-4} Z", "#5a5a5c") + path(f"M600 {sy-6} C610 {sy-30} 700 {sy-38} 780 {sy-36}", "none", "#3a3a3c", 3)
    for cx in (600, 950):
        b += p2_cox(cx, 665, .6, 1, 3, arm=[(10, 68), (20, 110)]) + p2_sh(cx, 665, 36, .2)
    b += reeds(7, 0, W, 905, 60, "#6a7a3a", 100, 220)
    return svg(b)


# ---------------------------------------------------------------- 39
def p2_39():
    b = mountains(470, 21, "#e8b8c0", "#c890a8", "#fff2e0", ("#f6c890", "#f8e4c8", "#ffd8a0"))
    b += glow(1000, 330, 520, "#fff0b0", .7) + circ(1000, 330, 60, "#fff8d8", op(.0))
    b += rect(0, 480, W, 20, "#9a9a80") + vgrad(0, 490, W, 200, "#f6c08a", "#e8b0a8", "#b89488") + ell(1000, 560, 150, 60, "#ffe8b0", op(.35))
    b += "".join(path(f"M{x} {520+k*18} q50 -7 100 0", "none", "#fff4d0", 3, op(.7)) for k, x in enumerate(range(40, 1560, 160)))
    b += reeds(3, 0, W, 700, 60, "#6a8a40", 60, 140)
    b += rect(0, 690, W, 210, "#d8c08e") + vgrad(0, 690, W, 210, "#e0c898", "#b8a070") + path("M0 692 C400 680 800 696 1600 684", "none", "#b8a070", 4)
    b += p2_sh(490, 860, 90, .25) + ERO(490, 860, 1.3, 1, arm=[(8, 70), (6, 116)]) + p2_gun(490, 860, 1.3, 1, 1.05, "#2a1c14")
    b += p2_sh(710, 860, 60, .25) + LUK(710, 860, 1.3, 1, arm=[(14, 66), (22, 116)])
    b += reeds(5, 0, 300, 900, 40, "#5a8a38", 160, 300) + reeds(6, 1200, 1600, 900, 50, "#5a8a38", 160, 300)
    r = R(2)
    b += "".join(circ(r.uniform(0, 300) if k % 2 else r.uniform(1250, 1580), r.uniform(640, 860), r.uniform(1.8, 3.2), "#ffffff", op(.9)) for k in range(34))
    b += glow(1000, 400, 800, "#ffd890", .18)
    return svg(b)


# ---------------------------------------------------------------- 40
def p2_40():
    b = vgrad(0, 0, W, 560, "#c8b888", "#ecd8a0", "#f4dca4") + glow(1100, 300, 600, "#fff0c0", .5) + hill(520, "#b0a888", 3, 10)
    for x, h in ((330, 400), (760, 440), (1180, 420), (1520, 380)):
        b += p2_poplar(x, 640, h, "#5a7a3a")
    for x in (150, 600, 1040, 1470):
        b += hut(x, 650, .95, stilts=True, wall_="#d4c4a0", roof="#9a8434")
    b += fence(0, 1600, 660, 70, "#8a7a54", 3) + rect(0, 650, W, 250, "#c9ad78") + vgrad(0, 650, W, 250, "#d6bc88", "#b09460")
    b += path("M0 650 L1600 650", "none", "#8a7048", 3)
    for cx, cy, s in ((400, 700, .8), (1170, 705, .8)):
        b += GIRL(cx, cy, s, 1, dress="#8a4a5a") + child(cx + 70, cy + 4, .9, -1, "#4a6a8a") if False else GIRL(cx, cy, s, 1, dress="#8a4a5a") + child(cx + 66, cy + 4, 1.0, -1, "#4a6a8a")
    b += GIRL(690, 700, .78, 1, dress="#4a6a5a", kerchief="#c0392b") + GIRL(790, 702, .74, 1, dress="#8a7a3a") + GIRL(960, 700, .78, -1, dress="#6a4a7a")
    b += ell(800, 800, 800, 60, "#d8c090", op(.5))
    soldier = dict(coat="#6a7460", trousers="#3a3a40", hat=cap("#efece0", "#3a4a3a"), shirt="#d8d4c4")
    for k in range(6):
        b += p2_sh(190 + k * 150, 780, 38, .25) + man(190 + k * 150, 780, .8, 1, hair="#4a3a2c", **soldier) + p2_gun(190 + k * 150, 780, .8, 1)
    for k in range(6):
        x = 110 + k * 150
        b += p2_sh(x, 840, 42, .28) + man(x, 840, .92, 1, hair="#4a3a2c", **soldier) + p2_gun(x, 840, .92, 1)
    # drummer
    dx, dy = 1060, 835
    b += man(dx, dy, .95, 1, hair="#7a5a3a", arm=[(40, 60), (74, 40)], arm2=[(30, 70), (66, 46)], **soldier)
    b += g(rect(20, -178, 70, 56, "#a8402c", 6) + rect(20, -178, 70, 8, "#e0d0a0", 3) + rect(20, -130, 70, 8, "#e0d0a0", 3) + line(60, -230, 80, -190, "#e8dcc0", 4) + line(90, -224, 96, -188, "#e8dcc0", 4), dx, dy, .95, 1)
    # officers on horses
    for ox, oy, col, i in ((1280, 815, "#6a3c24", 0), (1470, 830, "#2a2420", 1)):
        b += p2_sh(ox, oy, 120, .25) + man(ox - 10, oy - 52, .98, 1, coat="#3e4a5c", trousers="#26222a", hair="#7a5a3a", moust="#7a5a3a", hat=cap("#3e4a5c", "#a62a2a"), arm=[(30, 70), (70, 80)])
        b += p2_horse(ox, oy, .76, 1, col, False) + g(ell(22, -112, 12, 22, "#26222a") + ell(26, -88, 18, 8, INK), ox - 6, oy - 52, .98, 1)
    b += "".join(ell(60 + k * 90, 850 + (k % 3) * 12, 90, 20, "#d8c090", op(.35)) for k in range(18)) + rect(0, 0, W, H, "#e8c880", 0, op(.1))
    return svg(b)


PICS = {
    "21_cordon_tower_terek_wide": p2_21,
    "22_cossacks_cordon_yard_horses": p2_22,
    "23_lukashka_on_tower": p2_23,
    "24_eroshka_arrives_with_dog": p2_24,
    "25_eroshka_lukashka_cordon_talk": p2_25,
    "26_cordon_dusk_nazarka_pheasant": p2_26,
    "27_pilaf_fire_cordon": p2_27,
    "28_lukashka_nazarka_banter_walk": p2_28,
    "29_night_bank_patrol": p2_29,
    "30_reeds_ambush_burkas": p2_30,
    "31_starry_night_terek_watch": p2_31,
    "32_black_cloud_dark_river": p2_32,
    "33_lukashka_wakes_friends": p2_33,
    "34_shots_over_dark_river": p2_34,
    "35_lukashka_wades_in_silhouette": p2_35,
    "36_dawn_mist_bank_cossacks_haul": p2_36,
    "37_circle_round_covered_body": p2_37,
    "38_body_carried_on_burka": p2_38,
    "39_sunrise_terek_eroshka_lukashka": p2_39,
    "40_infantry_enters_stanitsa": p2_40,
}

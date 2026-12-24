#!/usr/bin/env python3
"""The illustrations of Tyutchev's Selected Poems: art/*.svg (1600x900), one for each poem, and the two covers (3000x3000). Run in this folder."""
from art_base import *
from art_base import _ids

BIRCH = ("#7f9a52", "#95ad62", "#6b8646")
SPRING = ("#9fc05a", "#b4d070", "#86ac4a")
GOLDEN = ("#c9982f", "#d9b04a", "#b07a28")
CRIMSON = ("#9c2f2a", "#b8452e", "#7c2430", "#c96a2e")
SNOW = "#eef2f6"


def sky(*c): return vgrad(0, 0, W, H, *c)


def moon(x, y, r=46):
    return glow(x, y, r * 7, "#f0dca0", .5) + circ(x, y, r, "#f6e6a8") + circ(x - r * .26, y - r * .17, r * .2, "#e4d290") + circ(x + r * .3, y + r * .26, r * .14, "#e4d290")


def sun(x, y, r=56, col="#ffe9a8"):
    return glow(x, y, r * 7, "#ffd87a", .7) + circ(x, y, r, col)


def stars(seed, n=90, h=420, w=W):
    r = R(seed)
    return "".join(circ(r.uniform(0, w), r.uniform(0, h), r.uniform(1, 2.8), "#f3ecd0", op(f"{r.uniform(.35, .95):.2f}")) for _ in range(n))


def birch(x, y, s=1.0, seed=1, cols=BIRCH, bare=False, buds=True):
    r = R(seed)
    b = path("M-11 0 L-5 -300 L6 -300 L13 0 Z", "#e8e4d8")
    b += "".join(line(-8, (a := -r.uniform(14, 280)), r.uniform(-1, 7), a - 2, "#3a3630", 3) for _ in range(16))
    if bare:
        for k in range(9):
            y0, d = -130 - k * 22, (-1) ** k
            b += path(f"M0 {y0} q{d*40} -20 {d*r.uniform(60, 96):.0f} {-r.uniform(46, 90):.0f}", "none", "#5a4a40", 5)
            b += "".join(circ(d * r.uniform(20, 90), y0 - r.uniform(10, 70), 4, "#b8c86a") for _ in range(4 if buds else 0))
        b += path("M0 -296 q-6 -40 2 -80", "none", "#5a4a40", 5)
    else:
        b += crown(0, -330, 88, 120, cols, seed, 80) + crown(-40, -240, 40, 50, cols, seed + 3, 18)
    return g(b, x, y, s)


def meadow(seed, y0, y1, n=260, w=W, k=1.0, x0=0, flowers=("#f4efdc", "#f0d060", "#c8647a", "#8aa0d8")):
    r = R(seed)
    out = ""
    for _ in range(n):
        x, y = r.uniform(x0, w), r.uniform(y0, y1)
        out += line(x, y, x + r.uniform(-5, 5), y - r.uniform(8, 18) * k, "#4f6c3a", 2 * k) + circ(x, y - 16 * k, r.uniform(2, 4) * k, r.choice(flowers))
    return out


def grain(seed, y0, y1, n, cols, x0=0, x1=W, lean=18):
    """Ears of rye, bigger towards the front."""
    r = R(seed)
    out = ""
    for y in sorted(r.uniform(y0, y1) for _ in range(n)):
        x, k = r.uniform(x0, x1), .35 + .9 * (y - y0) / max(1, y1 - y0)
        c, h, dx = r.choice(cols), r.uniform(60, 105) * k, r.uniform(lean * .3, lean) * k
        out += path(f"M{x:.0f} {y:.0f} q{dx*.2:.0f} {-h*.6:.0f} {dx:.0f} {-h:.0f}", "none", c, 3 * k)
        out += ell(x + dx + 3 * k, y - h - 9 * k, 4.6 * k, 15 * k, c, f'transform="rotate({dx/k*1.3:.0f} {x+dx:.0f} {y-h:.0f})"')
    return out


def bird(x, y, s=1.0, col="#2e2c34"):
    return g(path("M-30 -4 Q-13 -22 0 0 Q13 -22 30 -4 Q13 -11 0 8 Q-13 -11 -30 -4 Z", col), x, y, s)


def leaf(x, y, s, a, col):
    return f'<g transform="translate({x:.0f} {y:.0f}) rotate({a:.0f}) scale({s:.2f})">' + path("M-20 0 C-8 -15 10 -13 22 0 C10 13 -8 15 -20 0 Z", col) + line(-28, 0, 16, 0, "#6a4a2a", 2) + "</g>"


def leaves(seed, n, x0, x1, y0, y1, cols=GOLDEN + CRIMSON, s=(.5, 1.2)):
    r = R(seed)
    return "".join(leaf(r.uniform(x0, x1), r.uniform(y0, y1), r.uniform(*s), r.uniform(0, 360), r.choice(cols)) for _ in range(n))


def bolt(x, y, s=1.0, col="#f4f8ff"):
    d = "M0 0 L-26 92 L4 86 L-34 190 L-6 180 L-44 290"
    return g(path(d, "none", "#9cc0ff", 22, op(.35)) + path(d, "none", col, 7), x, y, s)


def snowfir(x, y, s=1.0, col="#2c4650"):
    b = rect(-8, -34, 16, 34, "#3a2e28")
    for k in range(4):
        w, yy = 96 - k * 17, -26 - k * 50
        b += poly([(-w, yy), (0, yy - 96), (w, yy)], col)
        b += path(f"M{-w*.5:.0f} {yy-48} L0 {yy-96} L{w*.5:.0f} {yy-48} q{-w*.12:.0f} 14 {-w*.25:.0f} 2 q{-w*.12:.0f} 16 {-w*.26:.0f} 2 q{-w*.13:.0f} 15 {-w*.25:.0f} 0 q{-w*.12:.0f} 10 {-w*.24:.0f} -4 Z", SNOW)
        b += "".join(ell(a, yy - 3, 16, 6, SNOW, op(.9)) for a in (-w + 16, w - 16))
    return g(b, x, y, s)


def sparkle(seed, n, x0, x1, y0, y1, col="#fff6d0"):
    r = R(seed)
    out = ""
    for _ in range(n):
        x, y, k = r.uniform(x0, x1), r.uniform(y0, y1), r.uniform(4, 13)
        out += path(f"M{x-k:.0f} {y:.0f} L{x+k:.0f} {y:.0f} M{x:.0f} {y-k:.0f} L{x:.0f} {y+k:.0f}", "none", col, 2, op(f"{r.uniform(.4, 1):.2f}"))
    return out


def water(y, h, col, seed, n=80, x0=0, w=W, glint="#ffffff"):
    r = R(seed)
    b = rect(x0, y, w, h, col)
    for _ in range(n):
        xx, yy, ln = r.uniform(x0, x0 + w - 90), r.uniform(y + 8, y + h - 8), r.uniform(26, 90)
        b += line(xx, yy, xx + ln, yy, glint, 3, op(f"{r.uniform(.12, .45):.2f}"))
    return b


def fence(x0, x1, y, h=70, col="#6a5034", gap=26):
    b = "".join(rect(x, y - h, 11, h, col) + poly([(x, y - h), (x + 5.5, y - h - 14), (x + 11, y - h)], col) for x in range(x0, x1, gap))
    return b + rect(x0, y - h * .78, x1 - x0, 7, col) + rect(x0, y - h * .3, x1 - x0, 7, col)


def hut(x, y, s=1.0, lit=False, wall="#7a5a40", roof="#8e7c54"):
    b = rect(-200, -170, 400, 170, wall) + "".join(line(-200, a, 200, a, "#4c3626", 5) for a in range(-146, 0, 26))
    b += poly([(-236, -162), (-20, -322), (236, -168)], roof) + "".join(line(a, -180 - (236 - abs(a)) * .45, a * 1.12, -168, "#665638", 4) for a in range(-180, 200, 30))
    for wx in (-130, 40):
        b += rect(wx, -120, 74, 62, "#ffd58a" if lit else "#2a2c34", e='stroke="#b8b0a0" stroke-width="8"') + line(wx + 37, -120, wx + 37, -58, "#b8b0a0", 5)
    return g(b, x, y, s, e='')


def church(x, y, s=1.0, col="#e6e0d0", dome="#c79a4a"):
    b = rect(-44, -90, 88, 90, col) + rect(-18, -140, 36, 52, col) + path("M-24 -140 C-30 -176 -4 -178 0 -200 C4 -178 30 -176 24 -140 Z", dome) + line(0, -200, 0, -226, dome, 4) + line(-9, -215, 9, -215, dome, 4)
    b += rect(56, -150, 34, 150, col) + poly([(52, -148), (73, -206), (94, -148)], "#6a7a72") + line(73, -206, 73, -228, dome, 4) + line(65, -218, 81, -218, dome, 4)
    return g(b, x, y, s)


def poet(x, y, s=1.0, flip=1, arm="down", coat="#34343e", walk=False, hat=None):
    """The poet: thin grey hair, spectacles, a high white collar."""
    b = man(0, 0, 1.0, 1, "tyutchev", coat, "#26262c", "#161418", arm, None, None, True, walk, "open", "#f0ece0")
    if hat:
        hy = -(BUILD["tyutchev"]["leg"] + BUILD["tyutchev"]["torso"]) - 22
        b += ell(5, hy - 17, 42, 8, "#222028") + rect(-17, hy - 60, 44, 44, "#222028", 4)
    return g(b, x, y, s, flip)


def rainbow(cx, cy, r, o=.4, w=13):
    return "".join(path(f"M{cx-(r-k*w)} {cy} A{r-k*w} {r-k*w} 0 0 1 {cx+(r-k*w)} {cy}", "none", c, w, op(o)) for k, c in enumerate(("#d8584a", "#e8904a", "#f0d060", "#86b860", "#5aa0c8", "#6a72b0", "#8a66a8")))


# ---------------------------------------------------------------- the pictures
def storm():
    b = sky("#3e4a68", "#6f8cae", "#cfe0e4") + clouds(11, 20, -20, 240, 1100, ("#454e66", "#5a647c", "#6e788c")) + clouds(12, 8, 40, 200, cols=("#c8d2da", "#aab8c6"))
    b += sun(1370, 190, 60) + rainbow(1080, 660, 500, .5) + bolt(430, 160, 1.25) + hill(580, "#5c8250", 13, 30) + hill(670, "#6f9a48", 14, 22)
    b += birch(1280, 760, 1.25, 15, SPRING) + birch(1420, 790, 1.0, 16, SPRING) + birch(180, 740, 1.05, 17, SPRING)
    b += path("M640 660 C780 690 640 740 790 770 C950 800 760 850 900 900 L1180 900 C1040 830 1100 790 940 762 C830 740 880 690 690 660 Z", "#8ab4cc")
    b += "".join(path(f"M{x} {y} q40 14 90 2", "none", "#e8f4fa", 5, op(.8)) for x, y in ((700, 700), (780, 752), (860, 800), (920, 852), (990, 878)))
    b += meadow(18, 720, 900, 200, 640, 1.3) + meadow(19, 700, 900, 160, W, 1.3, 1160)
    return b + rain(20, 260, col="#eef6fc", slant=20, o=(.2, .6))


def waters():
    b = sky("#7fb0dc", "#bcd8ea", "#f4e8cc") + sun(250, 180, 52) + clouds(21, 9, 60, 260, cols=("#ffffff", "#e8eef4"))
    b += hill(540, "#b8ccd8", 22, 24) + "".join(fir(x, 570 + k % 3 * 8, .5, "#4a6660") for k, x in enumerate(range(880, 1600, 58)))
    b += hill(600, SNOW, 23, 18) + hill(700, "#dfe8f0", 24, 14)
    b += path("M760 600 C900 640 640 690 760 740 C880 790 520 830 480 900 L1120 900 C1200 820 960 790 980 730 C1000 680 820 640 800 600 Z", "#4f86b4")
    r = R(25)
    b += "".join(path(f"M{(x := r.uniform(640, 960)):.0f} {(y := r.uniform(640, 890)):.0f} q24 {-r.uniform(8, 16):.0f} 52 0 t52 0", "none", "#e6f4ff", 4, op(f"{r.uniform(.4, .9):.2f}")) for _ in range(30))
    b += "".join(ell(x, y, rx, rx * .26, "#ffffff") for x, y, rx in ((690, 648, 50), (1010, 760, 76), (600, 840, 90), (900, 612, 34), (1120, 868, 60)))
    b += "".join(ell(x, y, rx, rx * .3, "#7a6a4a") + "".join(line(x + d, y, x + d * 1.3, y - 26, "#8a7a4a", 3) for d in range(-30, 31, 9)) for x, y, rx in ((270, 790, 70), (1380, 760, 80), (420, 870, 56)))
    b += birch(180, 780, 1.5, 26, bare=True) + birch(350, 720, 1.05, 27, bare=True) + birch(1340, 740, 1.3, 28, bare=True)
    return b + "".join(bird(x, y, s) for x, y, s in ((640, 190, 1.0), (730, 150, .8), (810, 215, .9), (1180, 140, .7)))


def maiden(x, y, s=1.0):
    """Spring: a laughing girl in a pale green dress with a wreath of flowers."""
    b = woman(0, 0, 1.0, -1, "#a8c878", "#f4f0e0", None, "#c89048", "down")
    r = R(5)
    b += "".join(circ(-2 + 27 * math.cos(a), -263 + 22 * math.sin(a), 8, r.choice(("#f4efdc", "#f0d060", "#e88aa0", "#8aa0d8"))) for a in [3.14 + k * .35 for k in range(10)])
    return g(b, x, y, s)


def winter_witch(x, y, s=1.0):
    """Winter as the old woman of the poem, running off and flinging snow back over her shoulder; comic, not frightening."""
    b = path("M-70 0 C-60 -90 -40 -170 -6 -196 L40 -176 C70 -120 96 -60 150 -20 C90 -4 0 6 -70 0 Z", "#6a7690")
    b += path("M-30 -172 C-4 -200 40 -190 52 -150 L20 -100 C0 -130 -20 -140 -44 -130 Z", "#8c98b0")
    b += circ(-14, -212, 26, "#e0c0a8") + path("M-36 -214 l-24 12 l24 6 Z", "#d8a890") + circ(-26, -220, 3, INK) + path("M-30 -198 q8 6 16 0", "none", "#8a4a40", 3)
    b += path("M-34 -232 C-20 -264 34 -256 40 -218 C58 -206 74 -186 108 -184 C80 -166 46 -176 30 -196 C32 -218 8 -236 -34 -232 Z", "#e8ecf4")
    b += path("M16 -160 L84 -196 L130 -232", "none", "#8c98b0", 17) + circ(134, -236, 12, "#e0c0a8") + line(-40, 0, -96, 34, "#3a3a46", 16) + line(30, -4, 62, 34, "#3a3a46", 16)
    r = R(6)
    b += "".join(circ(r.uniform(140, 330), r.uniform(-300, -150), r.uniform(5, 16), SNOW, op(f"{r.uniform(.6, 1):.2f}")) for _ in range(34))
    return g(b, x, y, s)


def winter_spring():
    b = sky("#8aa8c8", "#c4dcec", "#f6e4c4") + sun(1330, 190, 58) + clouds(31, 14, -20, 200, 700, ("#8a96ac", "#a8b2c4"))
    b += hill(560, "#c8d6e0", 32, 24) + path("M-100 900 L-100 620 C200 590 520 640 760 900 Z", SNOW) + path("M500 900 C700 660 1100 600 1700 620 L1700 900 Z", "#86ac52")
    b += hut(1180, 650, .72, False) + snowfir(130, 640, .9) + birch(1450, 730, 1.2, 33, SPRING) + meadow(34, 700, 900, 320, W, 1.4, 760)
    b += winter_witch(330, 790, 1.4) + maiden(1010, 850, 1.75)
    return b + bird(760, 190, 1.1) + bird(860, 250, .8) + bird(690, 280, .7)


def mountains():
    b = sky("#4a86c4", "#8cc0e8", "#f8e6c0") + sun(1300, 160, 56)
    b += poly([(-60, 640), (260, 170), (430, 340), (560, 230), (860, 640)], "#6a7a9c") + poly([(186, 280), (260, 170), (338, 250), (296, 244), (268, 282), (232, 250)], SNOW)
    b += poly([(700, 640), (1080, 190), (1240, 360), (1380, 290), (1700, 640)], "#5e6e90") + poly([(1004, 280), (1080, 190), (1158, 274), (1118, 264), (1086, 306), (1050, 262)], SNOW)
    r = R(41)
    b += "".join(ell(r.uniform(-60, 1660), r.uniform(440, 540), r.uniform(150, 280), r.uniform(26, 50), r.choice(("#f4f4f4", "#e2e8f0", "#ffffff")), op(f"{r.uniform(.5, .85):.2f}")) for _ in range(30))
    b += hill(600, "#6a8a5c", 44, 14)
    b += path("M-100 900 L-100 520 C200 560 480 660 640 900 Z", "#3f6a44") + path("M1700 900 L1700 500 C1360 560 1080 680 960 900 Z", "#355c40") + path("M300 900 C520 640 1080 620 1260 900 Z", "#8cbc5c")
    b += path("M790 678 C880 710 700 750 800 790 C900 830 700 860 690 900 L900 900 C900 860 1020 830 900 780 C820 748 960 712 820 678 Z", "#a8d8ec")
    b += "".join(fir(x, y, s, "#2f4a38") for x, y, s in ((90, 700, 1.0), (170, 750, 1.2), (290, 820, 1.4), (1330, 720, 1.1), (1440, 690, .9), (1500, 790, 1.4)))
    return b + meadow(42, 790, 900, 200, 1200, 1.2, 420) + sparkle(43, 40, 450, 1150, 740, 890, "#ffffff") + bird(720, 200) + bird(800, 160, .7)


def road_storm():
    b = sky("#343c58", "#5c6884", "#d8cc9c") + clouds(51, 30, -20, 300, cols=("#3c4460", "#4c566e", "#6a7288", "#8a8c94"))
    b += glow(1350, 330, 330, "#ffe090", .75) + circ(1350, 330, 40, "#ffe9a8") + clouds(52, 6, 290, 330, 500, ("#565e76",), .55)
    b += bolt(560, 190, 1.35, "#dce8ff") + bolt(720, 230, .6) + hill(540, "#5a7458", 53, 18) + church(1180, 560, .5)
    b += rect(0, 590, W, 310, "#5f8044") + grain(54, 610, 900, 800, ("#86a84a", "#9ab452", "#6f9440"), lean=60)
    b += path("M760 590 L800 590 C860 700 980 790 1120 900 L560 900 C700 790 760 690 760 590 Z", "#a08a68")
    r = R(55)
    b += "".join(ell(r.uniform(620, 1080), r.uniform(640, 880), r.uniform(20, 70), r.uniform(8, 24), "#cbb890", op(f"{r.uniform(.3, .6):.2f}")) for _ in range(20))
    return b + willow(220, 720, 1.3, 56) + rain(57, 130, col="#e4eef6", slant=40, o=(.25, .6))


def summer_evening():
    b = sky("#1c2450", "#4a4a80", "#c86a58", "#f0a858") + stars(61, 110, 300) + clouds(62, 8, 300, 420, cols=("#8a4a68", "#b0586a"), k=.8)
    b += glow(1040, 560, 460, "#ffb05a", .8) + path("M930 560 A110 110 0 0 1 1150 560 Z", "#ff8a3a")
    b += water(560, 340, "#3a3c68", 63, 120, glint="#f0b070")
    r = R(64)
    b += "".join(line(1040 - (w := r.uniform(10, 120) * (1 - k / 40)), 568 + k * 9, 1040 + w, 568 + k * 9, "#ffbe6a", 5, op(f"{.9 - k*.02:.2f}")) for k in range(34))
    b += path("M-100 900 L-100 650 C160 640 430 720 660 900 Z", "#1f2436") + willow(180, 700, 1.25, 65) + poet(400, 800, 1.2, 1, "down", "#141622")
    return b + meadow(66, 790, 900, 90, 380, 1.3, flowers=("#c8a8b8", "#a890c0"))


def night_fields():
    b = sky("#070d28", "#1a2a5c", "#4a5484") + stars(71, 260, 520) + moon(1240, 170, 62)
    r = R(72)
    b += "".join(circ(r.uniform(60, 1540), r.uniform(40, 420), r.uniform(3, 4.5), "#ff9a7a") for _ in range(16))
    b += hill(550, "#1e2a44", 73, 16) + church(330, 566, .42, "#8a92b0", "#b0a070") + rect(0, 590, W, 310, "#3c4458")
    for k, (y, c) in enumerate(((610, "#5a6480"), (660, "#6c7488"), (720, "#848a90"), (800, "#a0a090"))):
        b += grain(74 + k, y, y + 90, 420, (c, "#b8b49a" if k > 1 else c), lean=26)
    for y, o in ((650, .09), (745, .06)):
        b += path(f"M-50 {y} C300 {y-40} 500 {y+40} 800 {y} S1350 {y-30} 1650 {y}", "none", "#e8ecc8", 26, op(o))
    return b


def sheaf(x, y, s=1.0, seed=1):
    r = R(seed)
    b = "".join(path(f"M{r.uniform(-16, 16):.0f} -60 L{(a := r.uniform(-56, 56)):.0f} 0", "none", "#c9a24a", 5) for _ in range(22))
    for _ in range(26):
        a = r.uniform(-52, 52)
        b += path(f"M{a*.2:.0f} -60 Q{a*.5:.0f} -100 {a:.0f} {-r.uniform(110, 150):.0f}", "none", "#dcb85a", 4) + ell(a, -140 + abs(a) * .2, 5, 16, "#e8c868", f'transform="rotate({a*.6:.0f} {a:.0f} {-140+abs(a)*.2:.0f})"')
    return g(b + rect(-22, -68, 44, 12, "#8a6428", 5), x, y, s)


def early_autumn():
    b = sky("#5c9cd4", "#a8d0ec", "#fbeec8") + sun(1290, 210, 56) + hill(520, "#98a878", 81, 22)
    b += birch(150, 590, .7, 82, GOLDEN) + birch(250, 580, .55, 83, GOLDEN) + birch(1460, 600, .8, 84, GOLDEN) + church(820, 540, .45)
    b += hill(580, "#d8b860", 85, 10) + rect(0, 640, W, 260, "#c9a250") + stubble(86, 640, 900, 620, "#e8ca74")
    b += "".join(path(f"M{800+(x-800)*.2:.0f} 620 L{x} 900", "none", "#8a6a34", 6, op(.55)) for x in range(-500, 2200, 260))
    b += "".join(sheaf(x, y, s, x) for x, y, s in ((400, 690, .7), (560, 670, .55), (1050, 680, .6), (240, 790, 1.25), (1330, 800, 1.35)))
    b += path("M780 900 C800 860 850 840 930 842", "none", "#6a4a2a", 14) + path("M925 842 C1040 838 1050 742 940 724", "none", "#cfd6dc", 11)
    hub = (520, 760)
    b += path("M420 900 Q430 780 446 690 M610 900 Q604 790 590 700", "none", "#a8842e", 7)
    for k in range(10):
        a = k * .628
        b += line(hub[0], hub[1], hub[0] + 76 * math.cos(a), hub[1] + 60 * math.sin(a), "#ffffff", 1.8, op(.85))
    for q in (.3, .55, .8, 1.0):
        b += path("M" + " L".join(f"{hub[0]+76*q*math.cos(k*.628):.0f} {hub[1]+60*q*math.sin(k*.628):.0f}" for k in range(11)), "none", "#ffffff", 1.6, op(.85))
    for y in (350, 430, 300):
        b += path(f"M{y} {y} q260 -50 520 20 t480 -30", "none", "#ffffff", 1.6, op(.65))
    return b


def maple(x, y, s=1.0, seed=1, cols=CRIMSON):
    b = path("M-20 0 C-8 -80 -14 -170 -6 -240 L10 -240 C14 -160 10 -80 24 0 Z", "#3a2a26") + path("M-4 -170 L-74 -270 M4 -200 L70 -290", "none", "#3a2a26", 11)
    return g(b + crown(0, -320, 150, 130, cols, seed, 130) + crown(-90, -250, 70, 55, cols, seed + 1, 34) + crown(94, -270, 70, 60, cols, seed + 2, 34), x, y, s)


def autumn_evening():
    b = sky("#6a84a8", "#b8c0c8", "#f0c890") + glow(820, 560, 520, "#ffc878", .85) + clouds(91, 9, 120, 320, cols=("#8a7c94", "#b89098", "#d8b0a0"), k=.8)
    b += hill(550, "#6a5a68", 92, 20) + hill(610, "#7a5440", 93, 12) + water(640, 90, "#a8a0a8", 94, 40, glint="#ffe0b0") + hill(725, "#6c4a30", 95, 8)
    b += maple(220, 800, 1.45, 96) + maple(1380, 810, 1.55, 97, GOLDEN + ("#a84a2a",)) + maple(470, 700, .75, 98, GOLDEN) + maple(1150, 690, .7, 99)
    b += path("M700 725 C760 780 620 830 560 900 L960 900 C900 820 800 790 770 725 Z", "#b89470")
    return b + leaves(100, 90, 0, 1600, 730, 900) + leaves(101, 28, 100, 1500, 180, 700) + poet(760, 830, 1.0, 1, "down", "#2c2630", True, True)


def falling_leaves():
    b = sky("#5a6a86", "#8c9aac", "#d4cec0") + clouds(111, 22, 0, 330, cols=("#6c7890", "#8894a6", "#b4bac0")) + hill(560, "#7a7058", 112, 18) + hill(680, "#8a6c3c", 113, 12)
    b += "".join(fir(x, y, s, c) for x, y, s, c in ((1180, 720, 2.0, "#23403a"), (1320, 760, 2.6, "#2c4c40"), (1480, 740, 2.2, "#1f3a34"), (1070, 660, 1.2, "#3a5a4a"), (90, 680, 1.4, "#2c4c40")))
    b += path("M-60 250 C130 230 260 290 470 260 C540 250 580 270 640 252 M200 262 C270 220 300 190 380 180 M330 270 C380 320 440 340 500 345", "none", "#3f3028", 13)
    b += leaves(114, 46, 40, 640, 150, 360, s=(.8, 1.4))
    b += "".join(path(f"M{x} {y} q260 -70 520 0 t440 -30", "none", "#ffffff", 4, op(.45)) for x, y in ((250, 380), (480, 480), (60, 580)))
    r = R(115)
    b += "".join(leaf(560 + k * 9 + r.uniform(-80, 80), 250 + k * 3.4 + 110 * math.sin(k / 13) + r.uniform(-70, 70), r.uniform(.6, 1.5), r.uniform(0, 360), r.choice(GOLDEN + CRIMSON)) for k in range(90))
    return b + leaves(116, 130, 0, 1600, 730, 900) + bird(820, 130, .8) + bird(900, 160, .65) + bird(980, 120, .55)


def enchanted_forest():
    b = sky("#3c5a8c", "#8aa8cc", "#f4d4b4") + glow(1180, 330, 420, "#ffe2a0", .75) + circ(1180, 330, 48, "#fff0c0")
    b += hill(540, "#aabcd4", 121, 20) + "".join(snowfir(x, 590 + k % 3 * 12, .6 + (k % 4) * .06, "#56728a") for k, x in enumerate(range(20, 1620, 92)))
    b += hill(650, "#dbe6f2", 122, 16) + path("M760 650 L850 650 L1100 900 L520 900 Z", "#f6f4ee")
    b += "".join(snowfir(x, y, s) for x, y, s in ((420, 700, 1.3), (1190, 710, 1.35), (130, 810, 2.0), (330, 860, 1.5), (1470, 830, 2.1), (1280, 870, 1.45)))
    r = R(123)
    b += "".join(circ(r.uniform(0, W), r.uniform(0, H), r.uniform(1.5, 4.5), "#ffffff", op(f"{r.uniform(.5, 1):.2f}")) for _ in range(180))
    return b + sparkle(124, 90, 60, 1540, 180, 890)


def fountain():
    b = sky("#5a90cc", "#a4cce8", "#f6ead0") + sun(1320, 160, 52) + clouds(131, 7, 80, 260, cols=("#ffffff", "#e8eef4"))
    b += "".join(crown(x, 500, 150, 120, ("#4f7a44", "#3f6638", "#65904e"), x, 90) for x in range(0, 1700, 190)) + rect(0, 540, W, 80, "#4a7040") + rect(0, 600, W, 300, "#d8c8a0")
    b += rainbow(980, 620, 340, .42, 10)
    b += ell(800, 760, 400, 92, "#b8ac94") + ell(800, 744, 400, 86, "#e4dcc8") + ell(800, 742, 360, 70, "#5c96bc") + rect(770, 600, 60, 140, "#d8d0bc") + ell(800, 600, 90, 22, "#e4dcc8")
    r = R(132)
    b += path("M800 600 C792 440 794 250 800 130", "none", "#eef8ff", 26, op(.9))
    for k in range(9):
        d = (k - 4) * 50 + 14
        b += path(f"M800 {150+abs(k-4)*16} C{800+d*.7:.0f} {60+abs(k-4)*22} {800+d*1.5:.0f} {200+abs(k-4)*20} {800+d*1.6:.0f} {600+r.uniform(40, 140):.0f}", "none", "#e4f4ff", 6, op(.75))
    b += "".join(circ(800 + r.gauss(0, 140), r.uniform(100, 700), r.uniform(2, 7), "#ffffff", op(f"{r.uniform(.4, .95):.2f}")) for _ in range(220))
    b += "".join(ell(800, 748, rx, rx * .17, "none", f'stroke="#d8f0fc" stroke-width="3" opacity=".6"') for rx in (90, 180, 280))
    return b + bush(200, 850, 1.6, 133, 0) + bush(1400, 850, 1.6, 134, 0) + meadow(135, 830, 900, 70, 420, 1.3) + meadow(136, 830, 900, 70, W, 1.3, 1200)


def silence():
    stars_out = sky("#0a1234", "#223466", "#4c4e7c") + stars(141, 200, 560) + moon(560, 220, 40) + hill(560, "#1a2440", 142, 14)
    b = rect(0, 0, W, H, "#241c22") + window(320, 90, 660, 520, stars_out, "#8a7458", "#3c2a34") + floor(700, "#3a2618", "#20140e")
    b += glow(1240, 540, 480, "#ffb45a", .5) + table(1240, 830, 1.9, "#5a3a26", 240) + rect(1232, 560, 14, 80, "#efe6d2") + path("M1239 522 C1216 548 1226 562 1239 562 C1252 562 1262 548 1239 522 Z", "#ffd27a") + rect(1214, 636, 50, 10, "#c79a4a", 4)
    b += rect(1140, 624, 70, 16, "#6a2630") + armchair(690, 850, 1.55, 1, "#4a3a52") + seated(720, 860, 1.6, 1, "tyutchev", "#2e2a38", "#22202a", "down", "closed")
    return b


def living_nature():
    b = sky("#22346c", "#5c84b4", "#e8c89c") + stars(151, 90, 200) + moon(230, 170, 46) + sun(1360, 250, 58) + clouds(152, 16, 40, 260, 1100, ("#6a7490", "#8a94ac", "#b4bccc"), .8)
    b += bolt(720, 180, .9) + hill(520, "#4a6a5c", 153, 30) + water(560, 340, "#3c6a8c", 154, 140)
    b += path("M-100 900 L-100 600 C200 590 420 660 520 900 Z", "#4c7a40") + path("M1700 900 L1700 600 C1400 590 1180 660 1060 900 Z", "#44703a")
    b += "".join(fir(x, y, s, "#2f4a38") for x, y, s in ((70, 660, 1.2), (160, 700, 1.0), (1500, 650, 1.3), (1400, 690, 1.0)))
    b += path("M760 790 C780 660 770 560 750 480 L850 480 C836 570 830 660 868 790 Z", "#4a3626") + path("M780 560 C710 500 680 470 620 450 M830 540 C900 470 930 450 990 430", "none", "#4a3626", 20)
    b += crown(800, 340, 260, 180, ("#5a8c48", "#72a454", "#487838", "#8cb85c"), 155, 220) + ell(808, 800, 250, 50, "#5c8444")
    r = R(156)
    b += "".join(path(f"M{(x := r.uniform(530, 940)):.0f} {r.uniform(600, 760):.0f} q30 -18 60 0 t60 0", "none", "#d8ecf4", 3, op(.55)) for _ in range(16) if True)
    b += ell(808, 800, 250, 50, "#5c8444") + path("M760 800 C782 720 778 640 766 600 L846 600 C834 660 836 740 868 800 Z", "#4a3626") + meadow(157, 780, 830, 80, 1030, 1.0, 590)
    return b + bird(560, 210) + bird(1010, 190, .8) + bird(1100, 240, .6)


def pilgrim(x, y, s=1.0):
    """The Heavenly King in the form of a servant: a bowed figure in a plain robe carrying a wooden cross, a soft light round the head."""
    b = glow(14, -224, 130, "#ffe6a8", .9) + line(64, -262, -140, -70, "#5a3c24", 22) + line(-52, -234, 20, -156, "#5a3c24", 20)
    b += path("M-46 0 C-40 -80 -30 -150 -4 -200 C16 -212 44 -200 48 -176 C40 -110 46 -50 54 0 Z", "#b4a48c")
    b += path("M-4 -200 C-20 -150 -24 -80 -18 0 L-46 0 C-40 -80 -30 -150 -4 -200 Z", "#9a8a74") + circ(30, -216, 24, "#d4a882")
    b += path("M8 -226 C12 -250 50 -248 54 -222 C40 -232 30 -228 28 -214 C24 -196 18 -188 2 -190 C10 -204 6 -214 8 -226 Z", "#6a4830") + path("M40 -198 q10 8 14 -8 l0 16 q-8 10 -18 4 Z", "#6a4830")
    b += path("M50 -212 q4 4 10 2", "none", INK, 2.4)
    b += path("M10 -170 L44 -150 L58 -200", "none", "#b4a48c", 18) + circ(58, -206, 10, "#d4a882") + line(-20, 0, -28, 6, "#5a3c24", 14) + line(34, 0, 46, 6, "#5a3c24", 14)
    return g(b, x, y, s)


def poor_villages():
    b = sky("#646c80", "#9a9ca4", "#e0c8a0") + clouds(161, 22, 0, 300, cols=("#6c7488", "#868c9a", "#aaa8a8")) + glow(1000, 480, 340, "#ffe0a0", .65)
    b += hill(520, "#7c745c", 162, 16) + church(1010, 535, .62) + hill(600, "#8a7a4a", 163, 10) + rect(0, 650, W, 250, "#6c5a3c") + stubble(164, 650, 900, 380, "#8c7a4c")
    b += hut(330, 690, .9) + hut(120, 660, .55) + hut(1360, 700, .8) + hut(1180, 650, .4) + fence(520, 700, 690, 46, "#4a3c2c") + willow(590, 670, .8, 165) + birch(1530, 790, 1.1, 166, bare=True)
    b += path("M900 600 L925 600 C960 700 1010 790 1100 900 L520 900 C720 800 880 700 900 600 Z", "#8e7658")
    b += "".join(ell(x, y, rx, rx * .18, "#b8c0cc", op(.7)) for x, y, rx in ((760, 860, 70), (900, 760, 40), (950, 690, 22)))
    return b + pilgrim(850, 850, 1.3) + bird(420, 200, .8) + bird(500, 170, .6)


def russia():
    b = sky("#4c7cb8", "#9cc0e0", "#f4e4c4") + clouds(171, 18, 60, 340, cols=("#ffffff", "#f0ece8", "#d8dce8")) + hill(580, "#7a9484", 172, 8)
    b += "".join(fir(x, 590, .32, "#4a6660") for x in range(60, 620, 34)) + hill(610, "#8aa060", 173, 8) + church(1150, 610, .5)
    b += rect(0, 660, W, 240, "#a8a84c") + path("M1600 650 C1200 660 1320 700 960 710 C620 722 900 780 500 800 C240 814 260 870 60 900 L520 900 C560 850 840 850 900 800 C960 750 1280 750 1600 700 Z", "#7ab0d0")
    b += grain(174, 740, 900, 520, ("#d4b44c", "#e4c860", "#b89c40"), 900, 1600, 30) + meadow(175, 820, 900, 160, 520, 1.2)
    b += birch(190, 830, 1.45, 176) + birch(300, 780, 1.05, 177)
    b += path("M640 900 C690 850 760 820 800 800", "none", "#b89870", 30)
    return b + bird(760, 180, .9) + bird(860, 220, .7)


def word():
    night = sky("#1c2a58", "#46589a", "#c89080") + stars(181, 90, 300) + hill(520, "#202a44", 182, 14) + church(700, 540, .5, "#8a8ca8", "#c0a060")
    b = rect(0, 0, W, H, "#2e2228") + window(760, 80, 620, 500, night, "#a08860", "#6a2630") + floor(690, "#3e2a1a", "#20140e")
    b += glow(560, 470, 500, "#ffb860", .55) + armchair(340, 850, 1.5, 1, "#3c4a48") + seated(370, 860, 1.55, 1, "tyutchev", "#2e2a38", "#22202a", "up")
    b += rect(470, 650, 420, 26, "#5a3a26", 6) + line(500, 676, 500, 880, "#4a2c1a", 24) + line(860, 676, 860, 880, "#4a2c1a", 24)
    b += poly([(560, 650), (700, 644), (712, 662), (572, 668)], "#f4eedc") + lamp(800, 650, 1.1, False) + path("M506 610 C540 570 566 560 600 548 C580 580 560 600 516 614 Z", "#f4eedc") + line(500, 622, 560, 580, "#c8bca0", 3)
    r = R(183)
    for k in range(17):
        x, y = 700 + k * 40 + r.uniform(-20, 20), 590 - k * 27 - 50 * math.sin(k / 3) + r.uniform(-16, 16)
        if k < 7:
            b += f'<g transform="translate({x:.0f} {y:.0f}) rotate({r.uniform(-28, 18):.0f})">' + rect(-22, -15, 44, 30, "#f4eedc", 3) + line(-13, -5, 13, -5, "#8a7458", 3) + line(-13, 5, 7, 5, "#8a7458", 3) + "</g>"
        else:
            b += bird(x, max(y, 110), .55 + .03 * (k % 4), "#f4eedc")
    return b


def rose(x, y, s=1.0, a=0, col="#9c2f3a"):
    b = path("M0 0 C-4 60 8 100 2 150", "none", "#4a6a3a", 7) + leaf(-18, 80, .9, 200, "#5a7a42") + leaf(20, 110, .8, -20, "#5a7a42")
    b += circ(0, -4, 26, col) + circ(-12, -12, 15, "#b8404a") + circ(12, -10, 14, "#8a2430") + circ(0, 2, 13, "#b8404a") + path("M-8 -6 q8 -10 16 0 q-6 8 -12 2", "none", "#6a1c28", 3)
    return f'<g transform="translate({x} {y}) rotate({a}) scale({s})">' + b + "</g>"


def bitter_love():
    out = sky("#3c4266", "#7a6a86", "#d8906a") + hill(520, "#3a3448", 191, 14) + birch(560, 640, .9, 192, bare=True, buds=False) + birch(720, 610, .6, 193, bare=True, buds=False) + leaves(194, 30, 430, 1000, 140, 600, s=(.4, .9)) + rain(195, 90, col="#e0e4f0", slant=16, o=(.2, .5))
    b = rect(0, 0, W, H, "#4a3a48") + "".join(line(x, 0, x, 700, "#564456", 10) for x in range(40, W, 90)) + window(430, 80, 560, 540, out, "#c8b8a0", "#2c2434") + floor(700, "#4a3020")
    b += woman(1140, 860, 2.15, -1, "#54486a", None, None, "#3a2418", "down")
    b += table(380, 840, 1.6, "#d8ccb8", 220) + path("M330 680 C320 650 330 620 342 600 L378 600 C390 620 400 650 390 680 Z", "#8aa0b4", e=op(.85)) + rose(348, 560, 1.0, -68)
    b += "".join(ell(x, y, 17, 9, "#8a2430", f'transform="rotate({a} {x} {y})"') for x, y, a in ((262, 668, 20), (300, 680, -30), (450, 676, 50), (520, 872, 15), (610, 852, -40), (480, 846, 70)))
    return b + rose(700, 854, 1.05, 82)


def bench(x, y, s=1.0):
    b = "".join(rect(-190, yy, 380, 20, "#7a5434", 6) for yy in (-178, -142, -82)) + "".join(line(a, -180, a, 0, "#2e2620", 14) for a in (-166, 166))
    return g(b, x, y, s)


def last_love():
    b = sky("#141c44", "#3a3a70", "#8a5a84") + stars(201, 80, 300, 800)
    b += glow(1500, 520, 900, "#ffb060", .95) + clouds(202, 10, 260, 440, cols=("#c86a5a", "#e08a58", "#8a4a70"), k=.8) + path("M1180 570 A130 130 0 0 1 1440 570 Z", "#ffc668")
    b += hill(550, "#4a3658", 203, 20) + water(600, 110, "#8a5a78", 204, 46, glint="#ffd090") + hill(700, "#3a2c3c", 205, 8)
    b += maple(150, 760, 1.35, 206, ("#4c6038", "#6a7038", "#3c5030")) + birch(1520, 790, 1.2, 207, GOLDEN)
    b += bench(820, 830, 1.35)
    b += seated(700, 840, 1.45, 1, "tyutchev", "#26222e", "#1c1a22", "down", "open")
    b += woman(960, 838, 1.4, -1, "#d8c0a0", None, None, "#4a2c1a", "down")
    return b + leaves(208, 40, 0, 1600, 830, 900) + path("M0 850 L1600 850", "none", "#2a2030", 4)


def meeting():
    b = sky("#8ab0d0", "#d8d8cc", "#f8dca0") + glow(800, 430, 560, "#ffe0a0", .85) + clouds(211, 8, 60, 220, cols=("#ffffff", "#f0e4d0"))
    b += hill(550, "#a89858", 212, 16) + hill(640, "#b08840", 213, 10)
    b += "".join(maple(x, y, s, x, GOLDEN) for x, y, s in ((360, 660, .7), (1230, 660, .75))) + maple(130, 790, 1.5, 214) + maple(1470, 800, 1.55, 215, GOLDEN + ("#b8602a",))
    b += path("M760 640 L840 640 L1120 900 L480 900 Z", "#d8bc88") + leaves(216, 130, 0, 1600, 760, 900)
    b += poet(640, 855, 1.55, 1, "front", "#2e2a34") + woman(960, 855, 1.62, -1, "#6a3c58", None, None, "#3a2418", "down")
    r = R(217)
    for x0, d in ((180, 1), (1420, -1)):          # a branch of each near tree has broken into blossom
        b += path(f"M{x0} 420 q{d*190} -90 {d*430} -150", "none", "#4a3028", 12)
        for k in range(16):
            t = r.uniform(.25, 1.0)
            cx, cy = x0 + d * (380 * t + 50 * t * t), 420 - 180 * t + 30 * t * t + r.uniform(-22, 16)
            b += "".join(circ(cx + 9 * math.cos(a * 1.256), cy + 9 * math.sin(a * 1.256), 7.5, "#fbf4ee") for a in range(5)) + circ(cx, cy, 5, "#e8a860")
    return b + leaves(218, 24, 200, 1400, 150, 600, GOLDEN)


PICTURES = {"01_storm": storm, "02_waters": waters, "03_winter_spring": winter_spring, "04_mountains": mountains, "05_road_storm": road_storm,
            "06_evening": summer_evening, "07_night_fields": night_fields, "08_early_autumn": early_autumn, "09_autumn_evening": autumn_evening,
            "10_leaves": falling_leaves, "11_forest": enchanted_forest, "12_fountain": fountain, "13_silence": silence, "14_nature": living_nature,
            "15_villages": poor_villages, "16_russia": russia, "17_word": word, "18_rose": bitter_love, "19_last_love": last_love, "20_meeting": meeting}


def cover(title, author, sub, size):
    """3000x3000: the first spring thunder over the fields, a rainbow and birches."""
    b = vgrad(0, 0, 3000, 3000, "#161e40", "#2e4272", "#7a9ac0", "#e8d4b0") + clouds(301, 24, 1150, 1600, 3000, ("#3c466a", "#5a6486", "#7c86a2"), 1.7)
    b += glow(2350, 1700, 800, "#ffe09a", .8) + circ(2350, 1700, 130, "#ffe9a8") + rainbow(1500, 2420, 1150, .55, 34) + bolt(1180, 1350, 2.4)
    b += hill(2250, "#48684c", 302, 40, 3000, 3000) + hill(2450, "#587e40", 303, 30, 3000, 3000)
    b += birch(420, 2760, 3.2, 304, SPRING) + birch(700, 2620, 2.2, 305, SPRING) + birch(2640, 2740, 3.0, 306, SPRING)
    b += path("M1350 2440 C1600 2540 1250 2680 1500 2780 C1700 2860 1350 2940 1400 3000 L2050 3000 C1900 2860 2000 2800 1700 2720 C1500 2650 1700 2540 1420 2440 Z", "#8ab4cc")
    b += meadow(308, 2620, 2990, 420, 1300, 2.6) + meadow(309, 2650, 2990, 380, 3000, 2.6, 1950)
    b += rain(310, 420, 3000, 2900, "#eef6fc", 18, (.12, .4))
    txt = '<g font-family="Lora, Georgia, serif" text-anchor="middle">'
    txt += f'<text x="1500" y="320" font-size="100" letter-spacing="30" fill="#e3c27a">{author}</text>'
    txt += f'<text x="1500" y="720" font-size="{size}" font-weight="700" fill="{CREAM}">{title}</text>'
    txt += rect(1270, 830, 460, 7, GOLD) + rect(1370, 862, 260, 3, GOLD) + f'<text x="1500" y="1000" font-size="88" letter-spacing="18" fill="{CREAM}" opacity=".9">{sub}</text></g>'
    return svg(b + txt, 3000, 3000, vignette=False)


if __name__ == "__main__":
    os.makedirs("art", exist_ok=True)
    for name, f in PICTURES.items():
        _ids[0] = 0
        open(f"art/{name}.svg", "w", encoding="utf-8").write(svg(f()))
    for fn, a in (("cover", ("Selected Poems", "FYODOR TYUTCHEV", "LYRICS · 1828–1870", 320)), ("cover_ru", ("Избранные стихи", "ФЁДОР ТЮТЧЕВ", "ЛИРИКА · 1828–1870", 300))):
        _ids[0] = 0
        open(f"art/{fn}.svg", "w", encoding="utf-8").write(cover(*a))
    print(len(PICTURES), "pictures + 2 covers")

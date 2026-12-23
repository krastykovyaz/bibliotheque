#!/usr/bin/env python3
"""Cathedral Folk, block 10 (III.14 - IV.3): the illustrations. People scenes are drawn here; no-people scenes come from art_10h (Haiku)."""
from leskov_common import *

try:
    import art_10h as HK
except ImportError:
    HK = None


# ---------------------------------------------------------------- helpers (b10_)
def b10_clip(inner, x, y, w, h):
    i = artlib._id()
    return f'<defs><clipPath id="{i}"><rect x="{x}" y="{y}" width="{w}" height="{h}"/></clipPath></defs><g clip-path="url(#{i})">{inner}</g>'


def b10_lean(inner, px, py, deg):
    return f'<g transform="rotate({deg} {px:.0f} {py:.0f})">{inner}</g>'


def b10_supine(fn, x, y, s=1.0, **k):
    """A man lying on his back, head to the left, feet at (x, y)."""
    return f'<g transform="translate({x:.0f} {y:.0f}) rotate(-90) scale({s})">' + fn(0, 0, 1, 1, **k) + "</g>"


def b10_inn(night=True, lamp_x=None):
    """The inn room at night: planked wall, locked door on the left, black window."""
    b = wall("#5e5240", "#52462e", "#2a1c12", 640)
    b += rect(110, 150, 210, 490, "#3a2616", 6) + rect(130, 170, 170, 200, "#4a3220") + rect(130, 390, 170, 230, "#4a3220") + circ(280, 420, 12, GOLD) + rect(266, 436, 6, 22, GOLD)
    b += window(1180, 120, 250, 320, ("#0a0e26", "#22264a"), rain=False, curtain="#4a3a3a", garden=False)
    b += glow(800, 480, 560, "#ffc873", .3)
    return b


def b10_kibitka(x, y, s=1.0, flip=1):
    b = path("M-120 -150 C-110 -250 90 -250 120 -150 Z", "#3a2a1e") + rect(-130, -150, 260, 30, "#5a4430", 6) + rect(-120, -122, 240, 50, "#6a5238", 6)
    b += carriage_wheel(-70, -50, 50, "#6a4a2a") + carriage_wheel(80, -50, 50, "#6a4a2a") + line(120, -100, 220, -70, "#17121a", 8)
    return g(b, x, y, s, flip)


def b10_staff(x, ytop, ybot):
    return line(x, ytop, x + 6, ybot, "#4a3420", 8)


def b10_paper(x, y, w=70, h=90, rot=0):
    return paper_sheet(x, y, w, h, rot)


def b10_banknotes(x, y, s=1.0):
    b = ""
    for i in range(4):
        b += rect(-50 + i * 4, -10 - i * 8, 100, 46, ["#7aa070", "#8ab080", "#9a9a60", "#7a9a8a"][i], 3) + rect(-42 + i * 4, -4 - i * 8, 84, 34, "none", 3, 'stroke="#2e4a2e" stroke-width="2"')
    return g(b, x, y, s)


def b10_ground(y0, cols=("#5a7a44", "#2e4a28"), seed=3):
    return vgrad(0, y0, W, H - y0, *cols) + tufts(seed, y0 + 20, H, 50, "#8aaa5a")


def b10_rye_front(seed=4, y0=800, col="#c8a040"):
    """Foreground rye blades to hide the legs of a kneeling figure."""
    r = R(seed)
    out = rect(0, y0 + 20, W, H - y0, col)
    for _ in range(90):
        x = r.uniform(-20, W + 20)
        out += path(f"M{x:.0f} {H} Q{x + r.uniform(-30, 30):.0f} {y0 + 40} {x + r.uniform(-50, 50):.0f} {y0 - r.uniform(0, 70):.0f}", "none", r.choice([col, "#a07a28", "#e0c060"]), 6)
    return out


# ---------------------------------------------------------------- 1001  Termosesov laughs, the copy of the letter
def locked_room_laugh():
    b = b10_inn()
    b += g(table(0, 0, 440, 170, "#7a5a3a"), 830, 600, 1.0) + lamp(760, 598, .8, "#d89a40") + b10_paper(930, 590, 90, 56, -6) + g(ell(0, 0, 50, 12, "#2a1c12"), 130, 640)
    # Termosesov: arm up with the copy of the letter, head back laughing
    t = termosesov(560, 820, 1.2, 1, arm=[(46, -6), (74, -92)], tilt=-6)
    b += t + b10_paper(560 + 74 * 1.2 + 6, 820 - (272 - 92) * 1.2 * 1.04 - 34, 76, 100, 8)
    # Bornovolokov leaps up: both hands up, chair thrown back
    b += g(chair(0, 0, 1.0, "#4a2e1c"), 1240, 800, 1.0, -1) + b10_lean(chair(1300, 800, 1.0, "#4a2e1c"), 1300, 800, -35)
    b += bornovolokov(1060, 830, 1.12, -1, arm=[(26, 14), (44, -44)], arm2=[(-22, 26), (-8, -50)])
    b += rect(0, 880, W, 20, "#000", e=op(.0))
    return b


# ---------------------------------------------------------------- 1002  the dictation
def dictated_confession():
    b = b10_inn()
    b += g(table(0, 0, 460, 170, "#7a5a3a"), 960, 630, 1.0) + b10_paper(990, 628, 130, 84, -3)
    b += candle(1120, 618, .9) + g(rect(-9, -40, 18, 40, "#2a2a30", 3) + path("M0 -40 L8 -90", "none", "#e8e0c8", 4), 880, 624) + b10_banknotes(1090, 624, .0)
    # Termosesov standing behind, bending over the sitter's shoulder
    b += termosesov(560, 830, 1.22, 1, arm=[(54, 4), (130, 44)], arm2=[(-14, 60), (2, 112)], tilt=12)
    # Bornovolokov seated, writing
    b += bornovolokov(690, 850, 1.1, 1, sit=True, seat="#4a2e1c", arm=[(34, 34), (112, 56)], tilt=6)
    return b


# ---------------------------------------------------------------- 1003  the promissory note (close)
def promissory_note():
    b = wall("#5a4c38", "#4e4030", "#2a1c12", 600) + glow(800, 520, 700, "#ffc873", .35)
    b += g(table(0, 0, 760, 200, "#6a4a30"), 800, 700, 1.0)
    b += candle(800, 692, 1.3) + b10_banknotes(660, 702, 1.4) + b10_paper(930, 700, 150, 100, 4)
    b += bornovolokov(380, 1060, 1.7, 1, sit=True, seat="#4a2e1c", arm=[(30, 40), (70, 30)], arm2=[(40, 50), (96, 4)], tilt=-4)
    b += termosesov(1230, 1060, 1.7, -1, arm=[(34, -4), (60, -80)], tilt=4)
    b += b10_paper(1230 - 60 * 1.7 * 1.0 - 10, 1060 - (272 + 80) * 1.7 + 0, 100, 130, -8)
    return b


# ---------------------------------------------------------------- 1004  Termosesov in the tarantass, morning
def tarantass_morning():
    b = rect(0, 0, W, 900, "#3a2c20") + "".join(rect(x, 0, 92, 900, "#4a382a" if (x // 92) % 2 else "#42322a") for x in range(0, W, 92))
    b += "".join(rect(x + 80, 0, 8, 900, "#000", e=op(.5)) for x in range(0, W, 92))
    for x, w in ((300, 60), (700, 40), (1150, 70), (1400, 30)):
        b += path(f"M{x} 0 L{x + w} 0 L{x + w + 420} 900 L{x + 380} 900 Z", "#ffe6a8", e=op(.14))
    b += vgrad(0, 640, W, 260, "#4a382a", "#241a12") + "".join(path(f"M{x} 700 q20 -20 40 0 M{x+14} 700 q6 -30 16 -50", "none", "#d8b858", 5) for x in range(60, 1500, 90))
    b += b10_hay()
    # tarantass seen from the side, large
    b += tarantass(820, 800, 2.3, 1)
    b += b10_supine(termosesov, 990, 574, 1.1, arm=[(-40, -30), (-62, -80)], arm2=[(-30, -34), (-56, -70)], coat="#22222a")
    b += b10_hay_front()
    return b


def b10_hay():
    r = R(8)
    return "".join(ell(r.uniform(0, W), r.uniform(700, 900), r.uniform(60, 130), r.uniform(14, 30), r.choice(["#d0aa4a", "#b88c34", "#e0c060"])) for _ in range(34))


def b10_hay_front():
    r = R(9)
    return "".join(path(f"M{x:.0f} 900 q{r.uniform(-10, 10):.0f} -60 {r.uniform(-30, 30):.0f} -{r.uniform(70, 140):.0f}", "none", r.choice(["#d0aa4a", "#e0c060", "#b88c34"]), 7) for x in [r.uniform(0, W) for _ in range(70)])


# ---------------------------------------------------------------- 1005  Tuberozov walking the forest road
def forest_road_walk():
    b = sky("day") + clouds(5, 3, 60, 220, "#ffffff", .5) + hill(430, "#9ab088", 3, 20) + hill(480, "#6a8a58", 5, 22) + b10_ground(520, ("#78a050", "#3a5a30"), 6)
    b += tree(120, 520, 480, seed=11) + tree(300, 580, 420, seed=12) + tree(1380, 560, 520, seed=13) + tree(1520, 520, 460, seed=14)
    b += path("M700 520 L900 520 L1250 900 L100 900 Z", "#c8b48a", e=op(.9)) + path("M780 520 L830 520 L1000 900 L560 900 Z", "#d6c49c", e=op(.6))
    # far kibitka and ponies resting in a meadow
    b += b10_kibitka(1160, 580, .42, -1) + horse(1010, 580, .22, 1, "#7a4a2a") + horse(960, 580, .22, 1, "#7a4a2a")
    b += tuberozov(620, 860, 1.55, 1, arm=[(34, 70), (62, 122)])
    x0 = 620 + 62 * 1.06 * 1.55
    b += b10_staff(x0 + 4, 860 - (275 - 124) * 1.55 * 1.06 - 60, 860)
    return b


# ---------------------------------------------------------------- 1007  asleep by the spring
def sleep_by_spring():
    b = vgrad(0, 0, W, 900, "#16301e", "#2e5030") + "".join(ell(x, y, r, r * .8, c) for x, y, r, c in ((150, 140, 170, "#1e3c26"), (500, 90, 190, "#244a2c"), (900, 130, 170, "#1e3c26"), (1300, 100, 200, "#244a2c"), (1560, 200, 150, "#1e3c26")))
    b += glow(700, 200, 600, "#f4ec9a", .35) + "".join(path(f"M{x} 0 L{x + 60} 0 L{x + 400} 800 L{x + 260} 800 Z", "#f8f0b0", e=op(.07)) for x in (300, 650, 1000, 1300))
    # oak trunks in the dark
    for x, w in ((60, 120), (1400, 150), (1560, 100)):
        b += rect(x, 0, w, 760, "#2a2018") + rect(x + 14, 0, 22, 760, "#3a2c20")
    b += vgrad(0, 640, W, 260, "#3a5a30", "#1e3a22") + tufts(7, 660, 900, 70, "#8ab060")
    # ferns and wolfsbane
    for i in range(14):
        x = 120 + i * 105
        b += "".join(path(f"M{x} 780 Q{x + a * .6:.0f} {700 - (i % 3) * 20} {x + a:.0f} {730}", "none", "#4a7a3a", 7) for a in (-90, -50, 50, 90)) + circ(x + 10, 770, 8, "#c0302c")
    # the spring: crystal bowl, a thread of water bubbling
    b += ell(1100, 800, 260, 62, "#2a4a50") + ell(1100, 796, 236, 50, "#9ad0d8") + ell(1100, 794, 190, 36, "#c8f0f0", e=op(.5)) + "".join(ell(1100 + dx, 794 + dy, w, w * .22, "none", 'stroke="#ffffff" stroke-width="3" opacity=".6"') for dx, dy, w in ((0, 0, 60), (30, 6, 110), (-40, 4, 150)))
    b += path("M1330 790 Q1480 820 1600 860 L1600 900 L1330 880 Z", "#8ac8d0", e=op(.8))
    # Tuberozov sleeping on the little rug
    b += rect(250, 805, 700, 40, "#8a3a3a", 8) + "".join(rect(260 + i * 60, 810, 30, 30, "#d8a850", 4, op(.7)) for i in range(11)) + ell(310, 800, 60, 22, "#e8dcc8")
    b += b10_supine(tuberozov, 920, 806, 1.12, arm=[(-30, 66), (-34, 108)], arm2=[(-8, 60), (-14, 110)])
    # Pavlyukan asleep under the cart, behind
    b += b10_kibitka(420, 640, .72, 1)
    b += b10_supine(lambda x, y, s, f, **k: man(x, y, s, f, coat="#6a5a44", hair="#7a5a2a", style="short", wide=.9), 650, 650, .52)
    b += rect(560, 612, 36, 12, "#6a5a44", 5)
    return b


# ---------------------------------------------------------------- 1008  the legend: the knight and the lightning arrow
def knight_legend():
    b = vgrad(0, 0, W, 560, "#161c3a", "#5a4a6a", "#d89a6a") + clouds(21, 6, 80, 340, "#3a3a5a", .55) + hill(520, "#4a4a58", 5, 20)
    b += vgrad(0, 540, W, 360, "#6a7048", "#2e3a24") + tufts(5, 580, 900, 60, "#9aaa68")
    # the arrow of lightning
    b += path("M800 0 L778 110 L824 200 L780 330 L812 440 L800 560", "none", "#fffbe0", 12) + path("M800 0 L778 110 L824 200 L780 330 L812 440 L800 560", "none", "#ffe890", 28, op(.4))
    b += glow(800, 600, 520, "#fff0b0", .9) + glow(800, 760, 360, "#ffffff", .7)
    # fountain bursting up
    b += path("M780 760 C770 620 790 520 800 430 C812 520 836 620 826 760 Z", "#f0fcff", e=op(.9)) + "".join(path(f"M{800 + dx} 760 Q{800 + dx * 1.8:.0f} {560 + abs(dx)} {800 + dx * 2.6:.0f} 700", "none", "#dcf4fa", 6, op(.8)) for dx in (-60, -34, 34, 60))
    b += "".join(circ(800 + dx, 480 + dy, 6, "#ffffff", op(.9)) for dx, dy in ((-50, 40), (60, 20), (-20, -10), (30, 70), (-80, 110), (90, 100)))
    b += ell(800, 780, 150, 26, "#8ad0e0") + ell(800, 776, 120, 18, "#d8f4f8")
    # the knight, a pale vanishing figure, arms to heaven
    b += man(700, 790, 1.0, 1, coat="#9a9aa8", trousers="#6a6a78", hair="#6a4a2a", style="short", beard=("#6a4a2a", 36), arm=[(20, -10), (40, -90)], arm2=[(-20, 0), (-6, -100)], e="") if False else \
        f'<g opacity=".62">' + man(690, 790, 1.0, 1, coat="#b0b0c0", trousers="#8a8a98", hair="#7a5a30", style="short", beard=("#7a5a30", 34), arm=[(18, -14), (44, -96)], arm2=[(-16, -4), (-4, -104)]) + '</g>'
    # Tatar riders thrown, kneeling horses
    for x, y, fl, c in ((300, 800, 1, "#2a2420"), (520, 850, 1, "#3a2c24"), (1080, 820, -1, "#2a2420"), (1320, 860, -1, "#3a2c24")):
        b += b10_lean(horse(x, y, 1.0, fl, c), x, y, 14 * fl * -1)
        b += g(ell(0, 0, 22, 34, "#18141a") + circ(0, -48, 17, "#18141a") + path("M-20 -36 L-34 -78 L-10 -66", "#18141a"), x + 40 * fl, y - 280, 1, fl)
    b += "".join(ell(x, 880 - i % 3 * 8, 40, 9, "#18141a", op(.55)) for i, x in enumerate((220, 640, 960, 1200, 1480)))
    return b


# ---------------------------------------------------------------- 1010  lightning strikes the spring, Tuberozov kneeling
def lightning_spring():
    b = vgrad(0, 0, W, 700, "#10122a", "#3a3e60", "#6a6a88") + clouds(31, 8, 40, 420, "#14162e", .8)
    b += hill(560, "#1c2a24", 4, 24) + vgrad(0, 600, W, 300, "#1e3a2a", "#0e1c16")
    b += "".join(path(f"M{x} 640 q10 -80 {d} -{h}", "none", "#2e5a3a", 6) for x, d, h in ((100, -30, 120), (300, 40, 90), (1250, 30, 130), (1450, -20, 100)))
    # the oak behind
    b += rect(1260, 160, 80, 560, "#1a120e") + ell(1300, 130, 190, 130, "#0e2418") + ell(1190, 200, 110, 80, "#12281c")
    # the spring pool
    b += ell(800, 760, 330, 74, "#141c30") + ell(800, 752, 300, 58, "#3a4a6a") + ell(800, 752, 230, 38, "#5a6a8a", e=op(.6))
    # double zigzag of light
    bolt = "M760 0 L720 140 L790 220 L710 400 L800 520 L760 700"
    b += path(bolt, "none", "#ffffff", 10) + path(bolt, "none", "#ffd0a0", 30, op(.35)) + path("M760 700 L840 640 L800 520 L880 410", "none", "#ffe8c0", 8, op(.9)) + glow(780, 740, 340, "#ffd8a0", .9)
    b += "".join(path(f"M{780 + dx} 740 q{dx * .6:.0f} -{120 + abs(dx)} {dx * 1.4:.0f} -{200 + abs(dx)}", "none", "#e8f4ff", 5, op(.8)) for dx in (-90, -50, 0, 60, 100))
    # Tuberozov on one knee, face in his hands (the grass hides his legs)
    kn = tuberozov(430, 900, 1.5, 1, arm=[(36, 8), (26, -44)], arm2=[(30, 24), (14, -38)], tilt=10)
    b += b10_lean(kn, 430, 900, 8)
    b += rect(0, 840, 760, 70, "#0e1c16") + "".join(path(f"M{x} 900 q{(x % 7) * 3 - 8} -50 {(x % 11) - 5} -{70 + x % 40}", "none", "#2e5a3a", 6) for x in range(0, 780, 22))
    return b


# ---------------------------------------------------------------- 1013  the yard, Natalya runs to him
def yard_return():
    b = sky("dusk") + hill(420, "#7a6a7a", 3, 22) + b10_ground(500, ("#7a8a50", "#3e5a30"), 4)
    b += house(560, 640, 1.5, "#d9cdb0", "#7a4a3a", True) + fence(0, 420, 640) + fence(1180, 1600, 640)
    b += tree(110, 560, 440, seed=21) + tree(1480, 570, 480, seed=22)
    b += path("M440 640 L720 640 L1100 900 L100 900 Z", "#c8b48a", e=op(.6)) + rect(0, 640, W, 8, "#00000030")
    b += b10_kibitka(1230, 800, 1.4, -1) + horse(1500, 800, 1.15, -1, "#6a3c24")
    b += man(1160, 600, .9, -1, coat="#5a4a3a", hair="#6a4a2a", style="short", wide=1.0) if False else ""
    b += tuberozov(930, 850, 1.28, 1, arm=[(24, 70), (40, 118)], arm2=[(30, 30), (60, 20)])
    b += natalya(640, 850, 1.28, 1, arm=[(30, 40), (60, 20)], arm2=[(30, 30), (66, 14)])
    return b


# ---------------------------------------------------------------- 1014  night: the notes
def night_notes():
    b = wall("#4a4236", "#3e382c", "#2a1c12", 640) + window(1160, 120, 240, 330, ("#08102a", "#1c2650"), rain=False, curtain="#3a3a44", garden=False) + moon(1280, 220, 40)
    b += glow(760, 520, 640, "#ffc873", .38)
    # icon corner with a red lamp
    b += rect(190, 170, 130, 190, "#3a2416", 6) + rect(204, 184, 102, 162, "#c8a050", 4) + ell(255, 270, 34, 46, "#6a2a2a") + circ(255, 232, 20, "#d8b890") + circ(255, 395, 7, "#e03a2a") + glow(255, 395, 70, "#ff5a3a", .6)
    b += rug(760, 840, 640, "#4a2a30")
    b += g(table(0, 0, 440, 170, "#6a4a30"), 800, 590, 1.0) + candle(900, 584, 1.0) + b10_paper(780, 586, 150, 90, -2) + g(ell(0, 0, 20, 5, "#2a2018") + path("M0 0 L14 -40", "none", "#e8e0c8", 4), 700, 584)
    b += tuberozov(540, 820, 1.2, 1, sit=True, seat="#4a2e1c", arm=[(40, 44), (118, 32)], tilt=6)
    b += specs(540, 820, 1.2 * 1.06, 1, hy=-298, hx=18) if False else ""
    b += path("M300 900 Q420 700 540 640", "none", "#000", 90, op(.0))
    return b


# ---------------------------------------------------------------- 1015  the sermon in the cathedral
def sermon():
    b = vgrad(0, 0, W, 640, "#3a3228", "#6a5a44") + rect(0, 0, W, 640, "#d8b050", e=op(.06))
    # arches and columns
    for x in (0, 340, 1000, 1360):
        b += rect(x, 0, 120, 700, "#a89a7a") + rect(x - 20, 0, 160, 40, "#c8ba98") + rect(x - 14, 640, 148, 40, "#c8ba98")
    b += path("M120 0 Q230 220 340 0 Z", "#8a7e60") + path("M1120 0 Q1230 220 1360 0 Z", "#8a7e60")
    # iconostasis at the right, gold
    b += rect(1010, 110, 560, 560, "#7a5a22") + "".join(rect(1030 + i * 90, 130 + j * 140, 70, 120, "#c8a040" if (i + j) % 2 else "#a88228", 6) for i in range(6) for j in range(4))
    b += "".join(glow(1060 + i * 90, 640, 70, "#ffd27a", .5) for i in range(6)) + "".join(rect(1054 + i * 90, 620, 12, 30, "#f4efe2") for i in range(6))
    b += vgrad(0, 660, W, 240, "#8a7a5a", "#4a3e2c") + "".join(line(x, 660, x + (x - 800) * .7, 900, "#00000030", 3) for x in range(0, W + 1, 120))
    b += glow(1120, 380, 500, "#ffe0a0", .35)
    # the officials, backs to us, facing the preacher on the right
    cols = ("#3a4a3a", "#2e3a50", "#4a3a3a", "#3a3a3a")
    row2 = [(110, "#3a4a3a"), (260, "#2e3a50"), (410, "#3a3a3a"), (560, "#4a3a3a")]
    for x, c in row2:
        b += man(x, 780, .86, 1, coat=c, hair="#6a5a4a", style="short", wide=1.0, chain=(x % 3 == 0))
    b += man(700, 810, 1.0, 1, coat="#3a4a3a", hair="#8a8a88", style="short", chain=True)
    b += termosesov(250, 860, 1.12, 1, arm=[(-6, 62), (8, 100)], arm2=[(10, 70), (24, 90)])
    b += bornovolokov(430, 870, 1.12, 1)
    b += porokhontsev(600, 880, 1.15, 1, arm=[(10, 70), (18, 120)])
    # the pulpit and Tuberozov preaching
    b += rect(1040, 560, 220, 20, "#5a3a22") + rect(1050, 580, 200, 100, "#6a4a2a")
    b += tuberozov(1150, 700, 1.4, -1, coat="#c8a448", arm=[(-20, 30), (-92, -20)], arm2=[(-10, 50), (-40, 40)])
    b += rect(1040, 642, 220, 60, "#6a4a2a") + rect(1030, 636, 240, 14, "#8a6a3a")
    return b


# ---------------------------------------------------------------- 1016  the parting
def parting():
    b = sky("grey") + clouds(33, 4, 40, 200, "#ffffff", .5) + hill(430, "#7a8a6a", 3, 18) + b10_ground(480, ("#7a8a58", "#4a5a3a"), 3)
    b += house(250, 560, 1.35, "#d9cdb0", "#5a6a4a", False) + fence(430, 700, 600) + tree(1500, 560, 440, seed=31)
    b += rect(0, 590, W, 310, "#bcae88") + vgrad(0, 590, W, 310, "#bcae88", "#8a7c5a")
    # the post cart with three horses at the right
    b += horse(1330, 780, .8, -1, "#5a3a24") + horse(1450, 800, .8, -1, "#3a2a20") + horse(1560, 780, .8, -1, "#6a4a30")
    b += b10_kibitka(1180, 830, 1.3, -1)
    # the crowd, bowed heads
    cr = ((90, 780, "m"), (210, 800, "w"), (330, 770, "m"), (450, 810, "w"), (880, 790, "m"), (1000, 800, "w"), (130, 880, "w"), (300, 890, "m"), (1060, 880, "m"))
    for i, (x, y, k) in enumerate(cr):
        s = .78 + (y - 770) / 400
        b += (townsman(x, y, s, 1, coat=["#5a4a3a", "#4a5a6a", "#6a4a3a"][i % 3]) if k == "m" else peasantwoman(x, y, s, 1, dress=["#7a5a6a", "#6a7a5a", "#8a6a4a"][i % 3]))
    # the two messengers
    b += man(1020, 850, 1.1, -1, coat="#3a4a6a", hair="#6a4a2a", style="short", wide=.7, tall=1.08, moust="#6a4a2a")
    b += man(1130, 850, .95, -1, coat="#3a3a3a", trousers="#2a2a2a", hair="#6a5a4a", style="short", wide=1.7)
    # Tuberozov bowing low, Natalya at his elbow
    b += natalya(560, 860, 1.25, 1, arm=[(10, 60), (30, 90)])
    t = tuberozov(740, 880, 1.3, 1, arm=[(20, 70), (40, 120)], arm2=[(6, 70), (22, 120)])
    b += b10_lean(t, 740, 880 - 140 * 1.3, 26)
    b += ell(850, 880, 28, 10, "#20181a") if False else ""
    return b


# ---------------------------------------------------------------- 1017  Akhilla moves in, moonlit yard
def akhilla_moves_in():
    b = starsky(41, 80, 560, "#0a0e2a", "#26305a") + moon(1300, 150, 64) + hill(480, "#14201c", 3, 20) + vgrad(0, 540, W, 360, "#2a3a34", "#101c18")
    b += house(430, 640, 1.55, "#6a6a70", "#2e3a40", False) + rect(300, 560, 40, 70, "#f0c070") + glow(320, 596, 120, "#ffc873", .5)
    b += rect(240, 640, 400, 22, "#4a3a2a") + rect(250, 662, 380, 16, "#3a2c20") + rect(260, 678, 360, 12, "#2c2018")
    b += tree(1500, 640, 500, seed=51, leaf=("#1c2c24", "#24382c", "#162420")) + fence(900, 1260, 700, "#3a2c20") + fence(1340, 1600, 700, "#3a2c20")
    b += rect(1260, 640, 8, 80, "#3a2c20") if False else ""
    # Natalya on the porch step
    b += natalya(430, 790, 1.15, 1, sit=True, seat=None, dress="#6a5a78", arm=[(20, 30), (4, -26)], tilt=-8) if False else ""
    b += natalya(470, 760, 1.2, 1, arm=[(16, 40), (30, 6)], arm2=[(10, 40), (26, 0)])
    # the horses with big packs
    for x, c in ((1020, "#4a3a2a"), (1180, "#2a2220")):
        b += horse(x, 830, .86, -1, c) + rect(x - 90, 560, 160, 110, "#8a7048", 24) + rect(x - 70, 530, 120, 60, "#6a5a3a", 22)
    # Akhilla at the gate, key into his trousers
    b += akhilla(720, 880, 1.15, 1, arm=[(30, 60), (46, 106)], arm2=[(40, 60), (58, 82)])
    b += rect(690, 930, 1, 1, "#000") if False else ""
    return b


# ---------------------------------------------------------------- 1018  Akhilla at the water tub, the dwarf
def dwarf_at_tub():
    b = sky("dawn") + hill(420, "#8aa078", 5, 20) + b10_ground(470, ("#8aa860", "#4a6a38"), 5)
    b += house(300, 560, 1.4, "#d9cdb0", "#6a4a3a", False) + tree(1500, 560, 450, seed=61) + rect(0, 560, W, 340, "#bfae84") + vgrad(0, 560, W, 340, "#bfae84", "#8a7a56")
    b += rect(900, 520, 14, 70, "#5a3a22") + rect(940, 700, 12, 12, "#000", e=op(0))
    # the tub (ushat) with an iron ladle
    b += rect(980, 660, 230, 190, "#6a4a2c", 14) + ell(1095, 662, 115, 26, "#5a8a96") + "".join(rect(982 + i * 58, 662, 5, 188, "#3a2a1c") for i in range(4)) + rect(980, 700, 230, 14, "#3a2a1c") + rect(980, 790, 230, 14, "#3a2a1c")
    b += path("M1060 650 q40 -30 90 -10", "none", "#6a6a74", 8) + ell(1170, 640, 22, 12, "#8a8a94")
    # wet Akhilla, leaning over the tub, drinking
    b += akhilla(1000, 860, 1.25, 1, arm=[(30, 20), (80, -2)], arm2=[(40, 40), (90, 20)], tilt=18)
    # drops
    b += "".join(circ(1180 + i * 14, 700 + (i % 3) * 18, 4, "#c8e0ee", op(.8)) for i in range(6))
    # the dwarf scolds him
    b += dwarf(600, 880, 2.1, 1, arm=[(26, 8), (40, -44)], arm2=[(-14, 40), (-8, 80)])
    return b


# ---------------------------------------------------------------- 1019  the night rider at Zakhary's window
def night_rider():
    b = starsky(71, 90, 600, "#080c26", "#222850") + moon(1380, 130, 50) + hill(560, "#10182c", 4, 14)
    b += vgrad(0, 640, W, 260, "#1e2a40", "#0a1020") + "".join(line(100 + x, 700 + (x * 5) % 120, 220 + x, 700 + (x * 5) % 120, "#8a98c0", 3, op(.4)) for x in range(0, 1500, 170))
    # Zakhary's small house with a lit window (left)
    b += rect(0, 300, 560, 400, "#4a4a56") + path("M-30 310 L120 200 L560 200 L620 310 Z", "#2a2a36") + rect(0, 660, 560, 40, "#2a2a30")
    b += rect(130, 370, 230, 200, "#2a1a14", 4) + rect(142, 382, 206, 176, "#f0c070") + glow(245, 470, 320, "#ffc873", .45)
    zak = b10_clip(zakhary(245, 700, 2.0, 1, arm=[(10, 60), (22, 90)]), 142, 382, 206, 176)
    b += zak + line(245, 382, 245, 558, "#2a1a14", 8) + line(142, 470, 348, 470, "#2a1a14", 6)
    b += rect(120, 560, 250, 14, "#3a261c")
    # huge black horse with the deacon
    b += horse(1010, 860, 1.5, -1, "#14121a")
    b += akhilla(1020, 860 - 291 + 118, 1.0, -1, sit=True, coat="#9a8a4a", trousers="#2a2420", arm=[(40, 40), (80, 70)], arm2=[(30, 50), (60, 90)])
    return b


# ---------------------------------------------------------------- 1020  Akhilla tells
def akhilla_tells():
    b = wall("#6a5a44", "#5a4a34", "#2a1c12", 640) + window(1160, 110, 250, 330, ("#9aa4ac", "#c8ccc8"), rain=True, curtain="#4a3a3a", garden=False)
    b += glow(760, 500, 620, "#ffc873", .25) + rug(700, 840, 640, "#4a2a30") + stove_corner()
    b += g(table(0, 0, 420, 170, "#7a5a3a"), 760, 610, 1.0) + samovar(690, 604, .9) + cup(850, 606, 1.0) + lamp(880, 604, .9, "#d89a40")
    # Akhilla telling, standing, hands wide
    b += akhilla(380, 870, 1.18, 1, arm=[(50, 20), (96, -10)], arm2=[(-50, 20), (-70, -30)])
    # Zakhary: ears covered, head shaking
    b += zakhary(1150, 880, 1.45, -1, sit=True, seat="#4a2e1c", arm=[(10, 6), (6, -34)], arm2=[(6, 10), (10, -38)], tilt=-8)
    # Natalya weeping into a handkerchief
    b += natalya(1010, 880, 1.2, -1, sit=True, seat="#4a2e1c", arm=[(16, 34), (22, -4)], arm2=[(10, 40), (20, 2)], tilt=10)
    return b


def stove_corner():
    return rect(40, 160, 220, 480, "#e0d8c8", 8) + rect(80, 330, 130, 120, "#2a1c18", 8) + glow(145, 390, 200, "#ffb050", .3)


# ---------------------------------------------------------------- 1021  the old hare
def old_hare():
    b = rect(0, 0, W, 900, "#4a3a2a") + "".join(rect(x, 0, 100, 900, "#5a4630" if (x // 100) % 2 else "#4e3c2a") for x in range(0, W, 100)) + "".join(rect(x + 92, 0, 8, 900, "#000", e=op(.4)) for x in range(0, W, 100))
    # morning light from a stable door
    b += path("M1020 0 L1420 0 L1100 900 L400 900 Z", "#ffe6a8", e=op(.13)) + rect(1100, 90, 360, 520, "#f6e8c0") + glow(1280, 340, 520, "#fff0c0", .5) + rect(1080, 70, 400, 30, "#2a1a10") + rect(1080, 600, 400, 30, "#2a1a10") + rect(1080, 70, 30, 560, "#2a1a10") + rect(1450, 70, 30, 560, "#2a1a10")
    b += vgrad(0, 640, W, 260, "#4a3a28", "#241a10") + b10_hay()
    # the drooping horse in his stall
    b += rect(1350, 420, 230, 280, "#2a2018", e=op(.0)) + horse(430, 700, .95, -1, "#4a3a30")
    # a bundle of hay, the dwarf sits on it
    b += ell(780, 770, 190, 76, "#c8a040") + "".join(path(f"M{600 + i * 18} 780 q{i % 5 * 5 - 10} -60 {i % 3 * 12 - 12} -80", "none", "#e0c060", 5) for i in range(20)) + ell(780, 700, 190, 40, "#d8b450")
    b += dwarf(780, 730, 2.5, 1, sit=True, arm=[(20, 20), (60, 6)], arm2=[(10, 30), (30, 60)])
    # Akhilla, ashamed, on a bench
    b += rect(1000, 780, 360, 28, "#5a3a22") + rect(1020, 808, 22, 90, "#4a2e1c") + rect(1320, 808, 22, 90, "#4a2e1c")
    b += akhilla(1190, 790, 1.12, -1, sit=True, arm=[(20, 50), (34, 100)], arm2=[(14, 56), (34, 92)], tilt=18)
    return b


SCENES_10 = [
    ("III.14", 1, "1001_locked_room_laugh", locked_room_laugh),
    ("III.15", 1, "1002_dictated_confession", dictated_confession),
    ("III.15", 18, "1003_promissory_note", promissory_note),
    ("III.16", 1, "1004_tarantass_morning", tarantass_morning),
    ("III.16", 4, "1005_forest_road_walk", forest_road_walk),
    ("III.17", 1, "1006_korolkov_verkh", getattr(HK, "korolkov_verkh", None)),
    ("III.17", 5, "1007_sleep_by_spring", sleep_by_spring),
    ("III.17", 11, "1008_knight_legend", knight_legend),
    ("III.17", 18, "1009_storm_gathers", getattr(HK, "storm_gathers", None)),
    ("III.18", 1, "1010_lightning_spring", lightning_spring),
    ("III.18", 5, "1011_felled_oak_raven", getattr(HK, "felled_oak_raven", None)),
    ("III.19", 1, "1012_after_the_storm", getattr(HK, "after_the_storm", None)),
    ("III.20", 1, "1013_yard_return", yard_return),
    ("III.21", 1, "1014_night_notes", night_notes),
    ("III.22", 1, "1015_sermon", sermon),
    ("III.23", 1, "1016_parting", parting),
    ("IV.1", 1, "1017_akhilla_moves_in", akhilla_moves_in),
    ("IV.1", 10, "1018_dwarf_at_tub", dwarf_at_tub),
    ("IV.1", 26, "1019_night_rider", night_rider),
    ("IV.2", 1, "1020_akhilla_tells", akhilla_tells),
    ("IV.2", 18, "1021_old_hare", old_hare),
    ("IV.3", 1, "1022_estate_mordokonaki", getattr(HK, "estate_mordokonaki", None)),
]
if HK is None:
    SCENES_10 = [s for s in SCENES_10 if s[3] is not None]
else:
    SCENES_10 = [s if s[3] is not None else (_ for _ in ()).throw(ImportError("art_10h is missing " + s[2])) for s in SCENES_10]

PART_ART_10 = {"III.14": "1001_locked_room_laugh", "III.15": "1002_dictated_confession", "III.16": "1004_tarantass_morning", "III.17": "1008_knight_legend",
               "III.18": "1010_lightning_spring", "III.19": "1012_after_the_storm", "III.20": "1013_yard_return", "III.21": "1014_night_notes",
               "III.22": "1015_sermon", "III.23": "1016_parting", "IV.1": "1019_night_rider", "IV.2": "1021_old_hare", "IV.3": "1022_estate_mordokonaki"}

FIGURES_10 = [
    {"part": "III.15", "after": 5, "art": "1002_dictated_confession", "caption": "“Scoundrel Termosesov”: the dictated note", "caption_ru": "«Подлец Термосесов»: продиктованная записка"},
    {"part": "III.17", "after": 12, "art": "1008_knight_legend", "caption": "The legend of the Thundering Spring", "caption_ru": "Предание о Гремучем ключе"},
    {"part": "III.18", "after": 4, "art": "1010_lightning_spring", "caption": "The lightning over the spring", "caption_ru": "Молния над родником"},
    {"part": "III.23", "after": 8, "art": "1016_parting", "caption": "Tuberozov bows to the people", "caption_ru": "Туберозов кланяется народу"},
    {"part": "IV.1", "after": 39, "art": "1019_night_rider", "caption": "The deacon rides by night", "caption_ru": "Дьякон скачет ночью"},
]

"""art_05.py: pictures for chapters XXIV-XXVIII of A Nest of Gentlefolk."""
from artbase import *
import artlib


# ------------------------------------------------------------------ helpers
def smoke(seed, x0, x1, y0, y1, n=16, o=.13, col="#cfc8c0"):
    r = R(seed)
    return "".join(ell(r.uniform(x0, x1), r.uniform(y0, y1), r.uniform(70, 170), r.uniform(18, 40), col, op(f"{r.uniform(o*.5, o):.2f}")) for _ in range(n))


def steam(x, y, s=1.0, col="#ffffff"):
    return g("".join(path(f"M{dx} 0 C{dx-14} -22 {dx+14} -40 {dx} -62", "none", col, 5, op(.45)) for dx in (-12, 0, 12)), x, y, s)


def clip(cid, x, y, w, h, inner):
    return f'<defs><clipPath id="{cid}"><rect x="{x}" y="{y}" width="{w}" height="{h}"/></clipPath></defs><g clip-path="url(#{cid})">{inner}</g>'


def vase_lilac(x, y, s=1.0):
    b = path("M-18 0 L-26 -60 L26 -60 L18 0 Z", "#9ab0c8") + rect(-6, -90, 12, 34, "#4a6a3a")
    r = R(41)
    for _ in range(14):
        b += ell(r.uniform(-34, 34), r.uniform(-130, -86), r.uniform(12, 20), r.uniform(10, 16), r.choice(["#a07ac0", "#b896d4", "#8a64ae"]))
    return g(b, x, y, s)


def door(x, y, w, h, col="#4a3024"):
    return rect(x - 14, y - 14, w + 28, h + 14, "#2a1a14") + rect(x, y, w, h, col) + rect(x + 14, y + 16, w - 28, h * .38, "#00000026") + rect(x + 14, y + h * .5, w - 28, h * .4, "#00000026") + circ(x + w - 18, y + h * .55, 7, GOLD)


def newspaper(x, y, w, h, rot=0):
    r = R(int(x + y))
    b = rect(-w / 2, -h / 2, w, h, "#e6dec8", 2)
    b += rect(-w / 2 + 10, -h / 2 + 8, w - 20, 12, "#3a342a")
    for i in range(int(h / 11) - 3):
        b += line(-w / 2 + 10, -h / 2 + 30 + i * 11, w / 2 - 10 - r.uniform(0, 30), -h / 2 + 30 + i * 11, "#8a7e68", 2)
    b += rect(-w / 2 + 10, -h / 2 + 52, w - 20, 8, "#c8553a", 0, op(.6))
    return f'<g transform="translate({x} {y}) rotate({rot})">{b}</g>'


def reeds(seed, x0, x1, base, hmin=140, hmax=260, col=("#a8553a", "#8a4430", "#b8683c")):
    r = R(seed)
    b = ""
    for _ in range(int((x1 - x0) / 11)):
        x = r.uniform(x0, x1)
        h = r.uniform(hmin, hmax)
        lean = r.uniform(-30, 30)
        c = r.choice(col)
        b += path(f"M{x:.0f} {base} Q{x + lean * .4:.0f} {base - h * .5:.0f} {x + lean:.0f} {base - h:.0f}", "none", c, 4)
        if r.random() < .5:
            b += ell(x + lean, base - h - 8, 5, 16, "#5a3a24")
    return b


def white_gloves_hand(x, y):
    return circ(x, y, 11, "#f6f4ee")


def clock(x, y, r=46, t=(2, 10)):
    h, m = t
    ang = lambda v, n: math.radians(v / n * 360 - 90)
    b = circ(x, y, r, "#e8e0cc", 'stroke="#4a2e1c" stroke-width="7"')
    b += line(x, y, x + r * .5 * math.cos(ang(h + m / 60, 12)), y + r * .5 * math.sin(ang(h + m / 60, 12)), INK, 5)
    b += line(x, y, x + r * .78 * math.cos(ang(m, 60)), y + r * .78 * math.sin(ang(m, 60)), INK, 3)
    return b


def old_room(night=False, win=True, wx=1150, seed=3, col="#7c7456", stripe="#6e664a", rain_=False):
    """The old plain rooms of Vasilyevskoye."""
    b = wall(col, stripe, "#33231a", 640)
    if win:
        b += window(wx, 110, 280, 340, ("#0e1230", "#2a2c58") if night else ("#aebcc8", "#dce0dc"), rain=rain_, seed=seed, curtain="#5a4a3a", garden=not night)
    b += rug(700, 840, 760, "#5a3430")
    return b


def dim(o=.35, col="#0a0614"):
    return rect(0, 0, W, H, col, 0, op(o))


def armchair(x, y, s=1.0, col="#6a3a2a", flip=1):
    b = rect(-70, -110, 140, 30, col, 10) + rect(-80, -190, 28, 120, col, 12) + rect(52, -150, 28, 80, col, 12) + rect(-62, -80, 8, 80, "#2a1a14") + rect(54, -80, 8, 80, "#2a1a14") + rect(-80, -250, 62, 70, col, 18)
    return g(b, x, y, s, flip)


# ------------------------------------------------------------------ XXIV
def kalitin_drawing_room():
    b = drawing_room(False, seed=12)
    b += vase_lilac(1010, 585, 1.0)
    b += liza(800, 748, 1.45, -1, sit=True, tilt=-4, arm=[(14, 78), (46, 112)], arm2=[(0, 78), (40, 112)])
    b += lavretsky(500, 850, 1.5, 1, arm=[(20, 62), (60, 90)], arm2=[(-4, 66), (6, 112)], tilt=0)
    return b


def forgive_outburst():
    b = wallroom("#a09474", "#8e8262", lit=False, night=False, seed=14, rugcol="#5a2a3c", curtain="#6a3040", wx=1180)
    b += chair(300, 840, 1.3, "#4a2e1c", -1)
    b += lavretsky(640, 880, 2.0, 1, tilt=-4, arm=[(30, 20), (74, -30)], arm2=[(-20, 70), (-4, 120)])
    b += liza(1130, 880, 1.85, -1, tilt=-9, arm=[(10, 70), (30, 110)], arm2=[(-10, 72), (20, 108)])
    b += g(path("M-4 -3 q6 -10 12 0 M10 4 q6 -10 12 0", "none", "#fff", 3, op(.7)), 1060, 560, 1.4)
    return b


def invitation():
    b = wallroom("#9a8e70", "#8a7e60", lit=False, night=False, seed=16, rugcol="#5a2a3c", curtain="#6a3040", wx=720)
    b += door(1300, 190, 200, 450, "#5a3a28")
    b += sofa(940, 750, 420, "#5a2e34")
    b += marya(1000, 760, 1.5, -1, sit=True, tilt=-7, arm=[(10, 64), (20, 96)], arm2=[(0, 66), (24, 104)])
    b += lavretsky(590, 860, 1.55, 1, tilt=22, arm=[(50, 52), (130, 88)], arm2=[(30, 56), (100, 96)])
    b += liza(1400, 850, 1.5, -1, tilt=-5, arm=[(6, 70), (30, 104)], arm2=[(2, 70), (24, 102)])
    b += ell(1400, 480, 14, 8, "#e8a0a0", op(.5))
    return b


def marfa_declines():
    b = wallroom("#8a8660", "#7a7650", lit=False, night=False, seed=18, rugcol="#4a3a2a", curtain="#4a5a40", wx=1120)
    b += armchair(700, 800, 1.9, "#6a3a2a")
    b += marfa(700, 800, 1.75, 1, sit=True, arm=[(10, 70), (30, 100)], arm2=[(0, 66), (26, 98)])
    b += g(ell(0, -18, 34, 18, "#4a4a50") + circ(26, -34, 14, "#4a4a50") + path("M20 -44 l4 -14 l8 10 M32 -44 l6 -12 l4 14", "#4a4a50"), 790, 612, 1.3)
    b += marya(1180, 880, 1.5, -1, arm=[(20, 50), (60, 36)], arm2=[(-6, 62), (0, 104)], tilt=3)
    b += g(table(0, 0, 220, 140, "#7a5a3a"), 330, 760, 1.0) + books(250, 620, 4)
    return b


# ------------------------------------------------------------------ XXV
def mikhalevich_arrives():
    b = old_room(False, True, 1180, 22)
    b += g(table(0, 0, 340, 150, "#e9e2d0"), 330, 700, 1.1) + samovar(280, 700, .9) + cup(380, 700, 1.0) + cup(430, 704, 1.0) + steam(280, 520, 1.0) + steam(382, 650, .8)
    b += lavretsky(760, 870, 1.55, 1, arm=[(40, 40), (74, 20)], arm2=[(30, 60), (60, 40)])
    b += mikhalevich(1030, 880, 1.55, -1, coat="#34466a", wide=.78, tall=1.13, tilt=-5, arm=[(50, 36), (86, 6)], arm2=[(40, 70), (30, 108)])
    b += line(978, 590, 1030, 548, "#3a2a1c", 8) + ell(1036, 543, 12, 9, "#3a2a1c") + steam(1038, 520, .5, "#bbb")
    return b


def poem_reading():
    b = old_room(True, True, 1200, 24) + dim(.28)
    b += glow(560, 470, 560, "#ffc873", .38)
    b += g(table(0, 0, 360, 150, "#6a4a2a"), 640, 690, 1.0) + lamp(600, 690, .8, "#c8603c") + cup(740, 690, .9)
    b += mikhalevich(330, 880, 1.65, 1, coat="#34466a", wide=.78, tall=1.13, tilt=3, arm=[(40, 30), (64, -30)], arm2=[(30, 50), (80, 20)])
    b += newspaper(430, 400, 74, 100, -8)
    b += lavretsky(1010, 810, 1.45, -1, sit=True, seat="#4a2e1c", tilt=6, arm=[(10, 70), (-4, 36)], arm2=[(0, 66), (24, 104)])
    return b


def night_argument():
    b = wall("#3a3040", "#30283a", "#241a18", 640) + window(1150, 130, 240, 310, ("#080a20", "#1a1c40"), rain=False, seed=26, curtain="#2a2030", garden=False)
    b += door(120, 230, 170, 410, "#2a1c18")
    b += rect(120, 244, 70, 396, "#0a0608")
    b += lemm(190, 640, 1.2, 1, tilt=8, arm=[(10, 70), (30, 40)], arm2=[(10, 60), (36, 34)])
    b += rect(110, 230, 78, 410, "#2a1c18") + circ(170, 450, 6, GOLD)
    b += g(table(0, 0, 520, 160, "#5a4030"), 800, 690, 1.15)
    b += candle(800, 690, 1.1) + candle(960, 692, 1.0) + glow(800, 520, 700, "#ffc873", .3)
    b += lavretsky(560, 850, 1.55, 1, sit=True, seat="#3a2418", tilt=-3, arm=[(40, 70), (90, 100)], arm2=[(10, 70), (30, 110)])
    b += mikhalevich(1160, 880, 1.7, -1, coat="#34466a", wide=.78, tall=1.13, tilt=-6, arm=[(60, 10), (120, -40)], arm2=[(50, 30), (110, -10)])
    b += smoke(5, 300, 1300, 200, 520, 12, .09) + dim(.22)
    return b


def voltairean():
    b = wall("#3a3040", "#30283a", "#241a18", 640) + rect(100, 100, 360, 540, "#2e2028") + "".join(rect(120 + (i % 4) * 82, 120 + (i // 4) * 96, 66, 80, ["#6a2a2a", "#2a4a5a", "#8a6a2a", "#3a3a5a"][i % 4]) for i in range(20))
    b += clock(900, 200, 56, (2, 10)) + rect(660, 330, 560, 20, "#4a2e1c") + rect(690, 350, 14, 290, "#3a261c") + rect(1180, 350, 14, 290, "#3a261c")
    b += rect(740, 282, 14, 48, "#e8e0cc") + path("M747 262 C757 276 753 280 747 282 C741 280 737 276 747 262 Z", "#ffd04a") + glow(747, 280, 160, "#ffc873", .4)
    b += rect(1040, 296, 12, 34, "#e8e0cc") + glow(1046, 290, 110, "#ffc873", .3)
    b += lavretsky(520, 880, 1.7, 1, tilt=-4, arm=[(30, 80), (70, 60)], arm2=[(10, 70), (60, 60)])
    b += mikhalevich(1160, 880, 1.7, -1, coat="#34466a", wide=.78, tall=1.13, tilt=-4, arm=[(70, 20), (140, -4)], arm2=[(-10, 70), (-14, 108)])
    b += smoke(6, 200, 1400, 150, 460, 12, .1) + dim(.2)
    return b


def sluggard():
    b = wall("#3a3448", "#302a3e", "#241a18", 640) + window(1150, 120, 240, 320, ("#2a3050", "#5a6280"), rain=False, seed=28, curtain="#2a2030", garden=False)
    b += rect(60, 440, 360, 200, "#2a1c18") + books(100, 640, 8) + books(180, 640, 6)
    b += sofa(620, 760, 460, "#4a3040")
    b += lavretsky(640, 770, 1.5, 1, sit=True, tilt=-10, arm=[(-30, 20), (-40, -20)], arm2=[(10, 70), (30, 90)])
    b += mikhalevich(1060, 880, 1.8, -1, coat="#34466a", wide=.78, tall=1.13, tilt=-12, arm=[(70, 20), (130, 50)], arm2=[(40, 70), (10, 108)])
    b += books(1330, 880, 5) + books(1380, 880, 4) + g(table(0, 0, 200, 120, "#5a4030"), 1400, 760, 1.0) + candle(1400, 760, .9) + dim(.2)
    return b


def cockcrow_dawn():
    b = wall("#4a4258", "#40384e", "#241a18", 640)
    b += window(480, 70, 640, 430, ("#8a98b8", "#f0c8a8"), rain=False, seed=30, curtain="#3a3040", garden=True)
    # a cock on the fence beyond the glass
    b += g(fence(0, 560, 0, "#6a5236"), 520, 450, 1.0, 1)
    b += g(ell(0, -30, 34, 24, "#a0402a") + circ(30, -62, 16, "#a0402a") + path("M44 -66 L66 -62 L46 -56 Z", "#e0a030") + path("M26 -78 q4 -16 10 -2 q4 -14 8 2 Z", "#d03030") + path("M-30 -36 C-70 -50 -66 -90 -50 -86 C-52 -70 -36 -56 -30 -36 Z", "#2a5a4a") + line(-8, -8, -8, 20, "#d0a030", 4) + line(8, -8, 8, 20, "#d0a030", 4), 760, 430, 1.4)
    b += rect(0, 640, W, 8, "#00000030")
    b += g(table(0, 0, 600, 140, "#5a4030"), 800, 740, 1.1) + candle(790, 735, .8) + cup(930, 735, .9) + cup(640, 740, .9)
    b += lavretsky(330, 880, 1.45, 1, sit=True, seat="#3a2418", tilt=10, arm=[(20, 70), (40, 108)], arm2=[(10, 70), (30, 100)])
    b += mikhalevich(1290, 880, 1.45, -1, sit=True, seat="#3a2418", coat="#34466a", wide=.78, tall=1.13, tilt=-8, arm=[(20, 60), (-20, 70)], arm2=[(10, 70), (30, 100)])
    b += g(rect(-26, -14, 52, 36, "#6a5a3a", 8) + path("M-20 -14 q20 -26 40 0", "none", "#6a5a3a", 6), 1020, 700, 1.1) + smoke(8, 400, 1300, 560, 700, 10, .12)
    return b


def poor_mikhalevich():
    b = old_room(True, True, 1200, 32) + dim(.18) + glow(800, 520, 560, "#ffc873", .3)
    b += g(table(0, 0, 640, 160, "#e9e2d0"), 800, 640, 1.2) + plate(700, 636, "#8a3a2a", 1.1) + plate(980, 642, "#c89048", .9) + cup(1120, 640, 1.0)
    b += mikhalevich(480, 880, 1.8, 1, sit=True, seat="#3a2418", coat="#34466a", wide=.78, tall=1.13, tilt=8, arm=[(60, 80), (120, 70)], arm2=[(30, 90), (110, 96)])
    b += door(1380, 200, 160, 440, "#3a281e") + rect(1394, 214, 132, 426, "#0a0608")
    b += lemm(1450, 640, 1.3, -1, tilt=6, arm=[(10, 66), (30, 50)], arm2=[(10, 60), (26, 44)])
    b += lavretsky(1180, 860, 1.4, -1, tilt=-2, arm=[(10, 70), (20, 110)], arm2=[(-8, 66), (0, 108)])
    return b


def parting_talk():
    b = garden_alley("day", seed=34, bench=False)
    b += tarantass(830, 540, .42, 1) + horse(900, 538, .27, 1, "#6a3c24")
    b += lavretsky(560, 860, 1.5, 1, tilt=3, arm=[(-10, 70), (-30, 108)], arm2=[(-20, 70), (-34, 108)])
    b += mikhalevich(930, 880, 1.6, -1, coat="#34466a", wide=.78, tall=1.13, tilt=-3, arm=[(60, 10), (100, -30)], arm2=[(30, 70), (20, 108)])
    return b


def mikhalevich_departs():
    b = sky("day") + clouds(36, 4) + hill(480, "#8a9a68", 36, 22) + grass(560, ("#7a9a50", "#4a6a38"), 37, 60)
    b += house(300, 700, 1.9, wall_="#d9cdb0", roof="#5a6a4a")
    b += rect(150, 700, 340, 24, "#cfc6b0") + rect(190, 724, 260, 24, "#c0b8a2")
    b += path("M560 700 L900 700 L1500 900 L300 900 Z", "#cdbb90", e=op(.8))
    b += horse(1480, 840, 1.0, 1, "#7a4a2a") + horse(1380, 850, 1.0, 1, "#3a2a22") + line(1000, 720, 1480, 700, "#17121a", 6)
    b += tarantass(1040, 840, 1.45, 1)
    b += mikhalevich(1060, 600, 1.35, -1, coat="#5a4a40", wide=1.1, tall=1.13, tilt=-8, arm=[(40, -30), (110, -90)], arm2=[(30, 50), (10, 70)])
    b += lavretsky(330, 724, 1.4, 1, arm=[(0, 70), (10, 110)], arm2=[(10, 66), (10, 108)])
    return b


# ------------------------------------------------------------------ XXVI
def vasilyevskoye_visit():
    b = old_room(False, True, 1180, 40)
    b += g(piano(0, 0, 1.0), 450, 660, 1.15)
    b += liza(210, 800, 1.35, 1, sit=True, seat="#3a2418", arm=[(30, 50), (80, 70)], arm2=[(20, 56), (66, 76)], tilt=-3)
    b += lemm(110, 880, 1.3, 1, tilt=10, arm=[(6, 70), (16, 110)], arm2=[(-6, 70), (10, 110)], coat="#7a5a30")
    b += armchair(1000, 800, 1.7, "#7a3a40")
    b += marya(1000, 800, 1.5, -1, sit=True, tilt=-6, arm=[(10, 60), (-30, 80)], arm2=[(0, 66), (24, 104)])
    b += anton(1380, 880, 1.5, -1, arm=[(-30, 60), (-80, 72)], arm2=[(0, 66), (-40, 70)], coat="#2e2e3a")
    b += white_gloves_hand(1490, 631)
    return b


def fishing_pond():
    b = pond_bg("dusk", 44)
    b += armchair(400, 760, 1.7, "#6a3a2a")
    b += marya(390, 760, 1.4, 1, sit=True, arm=[(50, 30), (110, 20)], arm2=[(0, 66), (24, 104)], tilt=-2)
    b += line(520, 620, 760, 540, "#6a4a2a", 5) + line(760, 540, 800, 700, "#e8eef6", 1.5)
    b += anton(640, 800, 1.35, 1, tilt=14, arm=[(40, 40), (90, 60)], arm2=[(30, 60), (70, 80)])
    b += lenochka(1130, 800, 1.1, 1, arm=[(30, 30), (66, 10)]) + ada(1260, 800, 1.15, 1, arm=[(20, 40), (50, 20)])
    b += line(1160, 540, 1320, 450, "#6a4a2a", 4) + line(1320, 450, 1330, 600, "#e8eef6", 1.5) + line(1290, 560, 1420, 470, "#6a4a2a", 4)
    b += g(ell(0, 0, 22, 8, "#e8f0f8") + path("M-22 0 L-34 -8 L-34 8 Z", "#e8f0f8"), 1360, 380, 1.0)
    b += g(ell(0, 0, 18, 7, "#f0d890"), 1000, 300, 1.0) + g(lemm(0, 0, .6, -1), 1440, 710)
    return b


def liza_raft():
    b = sky("day") + hill(300, "#7a9a6a", 46, 16)
    b += vgrad(0, 330, W, H - 330, "#9cb0b0", "#5a7a78") + "".join(line(100 + x, 400 + (x * 11) % 400, 260 + x, 400 + (x * 11) % 400, "#d8e4e0", 3, op(.4)) for x in range(0, 1500, 180))
    b += reeds(47, 0, 500, 900, 200, 380) + reeds(48, 1150, 1600, 900, 200, 360)
    b += path("M-40 640 C80 600 300 560 520 520 L540 560 C300 610 120 650 -40 700 Z", "#4a3a2c") + path("M400 530 C440 480 470 500 520 520", "none", "#4a3a2c", 22)
    b += g(rect(-170, -20, 340, 24, "#7a5a34") + rect(-170, 4, 340, 14, "#5a4228"), 960, 790, 1.0) + ell(960, 810, 220, 18, "#00000030")
    b += ell(1000, 560, 380, 60, "#1e3a2a", op(.18))
    b += lavretsky(420, 640, 1.2, 1, sit=True, tilt=4, arm=[(10, 70), (30, 100)], arm2=[(0, 66), (20, 104)])
    b += liza(930, 790, 1.7, 1, tilt=-2, dress="#f2f0e8", arm=[(60, 10), (150, -40)], arm2=[(-10, 50), (-40, 60)], collar="#fff")
    b += path("M1090 480 Q1230 440 1290 560", "none", "#4a3a2c", 5) + line(1290, 560, 1286, 700, "#e8eef6", 1.5) + ell(1286, 706, 8, 6, "#d03a2a")
    b += "".join(ell(300 + i * 230, 40 + (i % 2) * 20, 200, 90, "#2e5a30", op(.8)) for i in range(7))
    return b


def willow_talk():
    b = sky("day") + hill(360, "#7a9a6a", 48, 16)
    b += vgrad(0, 380, W, H - 380, "#a8bcbc", "#5a7a78") + "".join(line(200 + x, 450 + (x * 13) % 360, 400 + x, 450 + (x * 13) % 360, "#e0ece8", 3, op(.4)) for x in range(0, 1400, 210))
    b += path("M-60 800 C100 740 300 700 520 640 L560 700 C340 780 120 840 -60 900 Z", "#3e2e22")
    b += lavretsky(430, 790, 1.75, 1, sit=True, tilt=4, arm=[(40, 90), (90, 70)], arm2=[(10, 70), (30, 100)])
    b += liza(1060, 880, 1.85, -1, dress="#f2f0e8", collar="#fff", arm=[(30, 80), (70, 40)], arm2=[(-10, 40), (-60, 60)], tilt=3)
    b += reeds(49, 1300, 1600, 900, 300, 480) + reeds(50, 0, 150, 900, 240, 400)
    b += "".join(ell(100 + i * 200, 20 + (i % 2) * 30, 190, 80, "#2e5a30", op(.85)) for i in range(9))
    return b


def reeds_water():
    b = vgrad(0, 0, W, 330, "#c8dce8", "#e8f0f0") + hill(300, "#8aa88a", 51, 12)
    b += vgrad(0, 330, W, H - 330, "#9cb4b8", "#4e6e72")
    r = R(52)
    for i in range(34):
        y = r.uniform(380, 860)
        w = 40 + (y - 380) * .35
        b += ell(r.uniform(0, W), y, w, 4 + (y - 380) * .01, "#e8f2f0", op(.35))
    b += ell(900, 460, 140, 16, "#f8f8f0", op(.25))
    b += reeds(53, 0, 520, 900, 280, 500) + reeds(54, 1150, 1600, 900, 260, 480)
    for fx, fy in ((620, 700), (1010, 660)):
        b += ell(fx, fy + 6, 56, 11, "#00000020") + ellipse_ring(fx, fy + 4)
        b += ell(fx, fy, 14, 22, "#d83a2a") + rect(fx - 3, fy - 52, 6, 30, "#f4efe2") + path(f"M{fx} {fy-52} Q{fx + 200} {fy-300} {fx + 520} {fy-640}", "none", "#e8e0d0", 2)
    b += g(raft_hem(), 1200, 880, 1.0)
    b += g(ell(0, 0, 8, 4, "#3a6a4a") + path("M-6 0 l-22 -10 l16 14 M6 0 l22 -10 l-16 14", "#cfe6e4", None, 0, op(.6)), 800, 540, 1.2)
    return b


def ellipse_ring(x, y):
    return ell(x, y, 48, 9, "none", 'stroke="#f0f6f4" stroke-width="2" opacity=".6"') + ell(x, y, 26, 5, "none", 'stroke="#f0f6f4" stroke-width="2" opacity=".6"')


def raft_hem():
    return rect(-220, -30, 440, 36, "#7a5a34") + rect(-220, 6, 440, 18, "#5a4228")


def hat_on_branch():
    b = sky("day") + hill(380, "#7a9a6a", 55, 16)
    b += vgrad(0, 400, W, H - 400, "#a8bcbc", "#5a7a78")
    b += path("M-40 0 L1600 0 L1600 100 C1200 90 700 150 300 70 C100 60 0 100 -40 120 Z", "#1e3a22")
    b += "".join(ell(60 + i * 160, 40 + (i % 3) * 30, 150, 70, "#2e5a30") for i in range(11))
    b += path("M1500 0 C1400 220 1000 220 620 330 L560 300 C960 190 1330 190 1380 0 Z", "#3a2a1e")
    # hat
    hx, hy = 620, 360
    b += line(hx, hy - 30, hx, hy + 6, "#3a2a1e", 8)
    b += g(ell(0, 0, 150, 34, "#e0c680") + ell(0, -16, 80, 40, "#d8b868") + path("M-72 -16 Q0 -10 72 -16 L72 -4 Q0 4 -72 -4 Z", "#f2f0e8"), hx, hy + 60, 1.0, 1, 'transform-origin="0 0"')
    b += path(f"M{hx+60} {hy+56} C{hx+80} {hy+130} {hx+40} {hy+200} {hx+70} {hy+300}", "none", "#f2f0e8", 16) + path(f"M{hx+30} {hy+70} C{hx+20} {hy+150} {hx+60} {hy+190} {hx+20} {hy+270}", "none", "#e6e2d6", 14)
    b += ell(1450, 650, 230, 36, "#5a7a44") + rect(1230, 660, 400, 240, "#5a7a44")
    b += path("M700 730 L1400 690 L1400 740 L700 780 Z", "#4a3426")
    b += lavretsky(1050, 880, 1.8, -1, sit=True, tilt=6, arm=[(10, 70), (30, 100)], arm2=[(0, 66), (20, 104)])
    b += marya(1500, 600, .5, -1, sit=True) + liza(1380, 640, .5, 1, dress="#f2f0e8", collar="#fff")
    b += reeds(56, 0, 300, 900, 260, 440)
    return b


# ------------------------------------------------------------------ XXVII
def night_carriage():
    b = starsky(61, 90, 640, "#0a0e2a", "#2a3a5a") + moon(1220, 190, 56)
    b += hill(560, "#14203a", 62, 30) + hill(640, "#0e1a2c", 63, 20) + vgrad(0, 680, W, 220, "#2a2e3a", "#12141c")
    b += tree(120, 700, 420, seed=64, leaf=("#16282a", "#1c3430", "#122220")) + tree(1500, 700, 380, seed=65, leaf=("#16282a", "#1c3430", "#122220"))
    cx, cy = 680, 760
    body = rect(-230, -250, 460, 190, "#2a2a40", 18) + rect(-250, -80, 500, 30, "#1c1c2c", 8) + path("M-200 -250 C-190 -330 190 -330 200 -250 Z", "#20202e")
    body += carriage_wheel(-150, -52, 62, "#4a3a2a") + carriage_wheel(160, -52, 62, "#4a3a2a")
    body += rect(-90, -230, 190, 126, "#0a0c18", 10) + rect(-150, -230, 40, 126, "#0a0c18", 8) + rect(122, -230, 60, 126, "#0a0c18", 8)
    b += g(body, cx, cy, 1.5)
    inner = rect(cx - 140, cy - 380, 300, 200, "#0a0c18") + marya(cx - 100, cy - 190, .8, 1, sit=True, tilt=12) + liza(cx + 30, cy - 130, 1.0, 1, sit=True, tilt=3, arm=[(40, 50), (50, 90)]) + glow(cx + 50, cy - 300, 150, "#e8e8f0", .3)
    b += clip("cc61", cx - 140, cy - 380, 160 * 1.9, 200, inner)
    b += horse(1180, 830, 1.15, 1, "#2a1e1a") + horse(1020, 835, 1.1, 1, "#3a2a22") + line(940, 700, 1200, 690, "#0a0a10", 6)
    b += horse(560, 900, 1.05, 1, "#6a3c24")
    b += lavretsky(570, 700, 1.15, 1, sit=True, arm=[(20, 70), (60, 60)], arm2=[(0, 60), (14, 92)])
    return b


def night_ride_home():
    b = starsky(66, 110, 620, "#0a0e2a", "#26305a") + moon(260, 170, 44)
    b += hill(520, "#18243a", 67, 30) + hill(600, "#101a2c", 68, 26) + vgrad(0, 640, W, 260, "#223020", "#101810") + tufts(69, 680, 900, 40, "#3a5a3a")
    b += g(rect(-180, -130, 360, 130, "#cfc2a4") + path("M-204 -128 L-130 -200 L130 -200 L204 -128 Z", "#2e3a32") + rect(-150, -100, 36, 56, "#ffc873") + rect(-80, -100, 36, 56, "#ffc873") + rect(60, -100, 36, 56, "#ffc873") + rect(-14, -64, 28, 64, "#4a3024"), 1220, 700, 1.5)
    b += glow(1100, 640, 340, "#ffc873", .3) + rect(1070, 700, 180, 30, "#9a9078") + rect(1050, 730, 220, 26, "#8a8070")
    b += horse(560, 860, 1.2, 1, "#4a2a1c")
    b += lavretsky(930, 880, 1.7, 1, tilt=-6, arm=[(10, 70), (40, 52)], arm2=[(0, 70), (10, 112)])
    b += g(path("M10 -4 q8 8 16 0", "none", INK, 3), 930 + 26, 880 - 340, 1.0)
    return b


def newspaper_scene():
    b = wall("#3e3036", "#34282e", "#241a18", 640) + window(150, 110, 240, 330, ("#0a0e24", "#1c2240"), rain=True, seed=71, curtain="#3a2a30", garden=False)
    b += g(table(0, 0, 200, 120, "#5a4030"), 460, 700, 1.0) + candle(460, 700, 1.3) + glow(520, 560, 620, "#ffc873", .38)
    b += bed(1090, 800, 1.7, "#5a2c34", "#e6dfcf", -1)
    b += lavretsky(820, 800, 1.6, -1, sit=True, tilt=10, arm=[(60, 80), (80, 20)], arm2=[(40, 80), (66, 8)], coat="#e6e0d0", trousers="#d8d2c0", shirt="#e6e0d0")
    b += newspaper(716, 520, 150, 200, -6) + dim(.2)
    return b


def garden_alley_night():
    b = vgrad(0, 0, W, 900, "#08102a", "#2a3a58")
    b += vgrad(560, 260, 480, 260, "#2a3458", "#8a9ab4", "#b8c4cc") + glow(800, 360, 360, "#cfd8e0", .4)
    b += path("M700 480 L900 480 L1500 900 L100 900 Z", "#3e4a50")
    b += path("M760 470 L840 470 L1000 900 L600 900 Z", "#566066", e=op(.6))
    r = R(73)
    for k in range(7):
        t = k / 6.0
        for side in (-1, 1):
            x = 800 + side * (110 + 600 * (t ** 1.6))
            base = 480 + 420 * (t ** 1.6)
            h = 140 + 760 * (t ** 1.4)
            wd = 12 + 40 * t
            b += path(f"M{x - wd:.0f} {base:.0f} L{x - wd * .6:.0f} {base - h * .6:.0f} L{x + wd * .6:.0f} {base - h * .6:.0f} L{x + wd:.0f} {base:.0f} Z", "#0c1218")
            for _ in range(9):
                b += ell(x + r.uniform(-.5, .5) * h * .6 - side * 20 * t, base - h * r.uniform(.55, .95), h * r.uniform(.12, .2), h * r.uniform(.06, .11), r.choice(["#0e1c22", "#14262a", "#0a161c"]))
    b += lavretsky(780, 800, 1.1, 1, tilt=10, arm=[(-18, 70), (-40, 104)], arm2=[(-24, 70), (-44, 108)], coat="#2c3a3a")
    b += ell(780, 802, 80, 8, "#00000040") + dim(.1, "#050818")
    return b


# ------------------------------------------------------------------ XXVIII
def lemm_parting():
    b = sky("grey") + clouds(81, 5, 60, 240, "#ffffff", .4) + hill(500, "#6a7a64", 82, 18) + grass(600, ("#6a7a58", "#44563a"), 83, 20)
    b += path("M0 700 L1600 700 L1600 900 L0 900 Z", "#b8a888") + rect(0, 690, W, 16, "#8a7a5c")
    b += house(330, 690, 1.15, wall_="#c8b898", roof="#5a4a3a") + fence(60, 120, 700) + tree(1500, 720, 420, seed=84)
    b += lemm(620, 860, 1.7, -1, tilt=0, arm=[(40, 70), (70, 110)], arm2=[(30, 70), (60, 100)], coat="#5a4630")
    b += rect(560, 620, 150, 90, "#a8742a", 6) + rect(560, 650, 150, 8, "#6a4a1a") + circ(635, 665, 8, GOLD)
    b += tarantass(1180, 860, 1.5, -1)
    b += lavretsky(1210, 700, 1.3, 1, sit=True, tilt=5, arm=[(20, 70), (40, 90)], arm2=[(0, 66), (24, 100)])
    return b


def teapot_note():
    b = wall("#9a8e70", "#8a7e60", "#3a251c", 640) + window(130, 100, 260, 340, ("#aebcc8", "#dce0dc"), rain=False, seed=85, curtain="#6a3040", garden=True)
    b += door(1250, 180, 190, 460, "#5a3a28") + rect(1264, 194, 162, 446, "#2a1a14")
    b += panshin(1380, 640, 1.0, 1, arm=[(10, 70), (20, 110)])
    b += g(table(0, 0, 640, 170, "#e9e2d0"), 800, 700, 1.25) + samovar(980, 700, 1.6) + cup(660, 696, 1.1) + cup(740, 700, 1.1) + steam(980, 440, 1.2)
    b += g(rect(-34, -78, 68, 14, "#e8dcc0", 6) + rect(-14, -64, 28, 14, "#e8dcc0") + path("M-34 -72 L-52 -90 L-34 -84 Z", "#e8dcc0") + path("M34 -72 q26 4 14 28", "none", "#e8dcc0", 7), 820, 700, 1.0)
    b += liza(1080, 880, 1.55, -1, tilt=-6, arm=[(-20, 60), (-50, 100)], arm2=[(-6, 60), (-20, 88)])
    b += lavretsky(520, 880, 1.6, 1, tilt=18, arm=[(60, 60), (130, 100)], arm2=[(30, 70), (70, 112)])
    b += newspaper(655, 598, 100, 70, -12)
    return b


def cards_parting():
    b = wallroom("#8e8264", "#7e7254", lit=True, night=True, seed=86, rugcol="#5a2a3c", curtain="#5a3040", wx=1280)
    b += sofa(1380, 760, 360, "#4a3040")
    b += g(table(0, 0, 520, 160, "#2e5a3a"), 760, 700, 1.2) + lamp(760, 690, .9, "#d89a40")
    b += "".join(rect(640 + i * 26, 678 + (i % 2) * 4, 22, 32, "#f4efe2", 3, f'transform="rotate({-12 + i * 6} {650 + i * 26} 700)"') for i in range(5))
    b += marfa(540, 880, 1.7, 1, sit=True, seat="#4a2e1c", tilt=-4, arm=[(40, 40), (90, 30)], arm2=[(10, 66), (40, 100)])
    b += ell(560, 470, 24, 10, "#c8503a", op(.5))
    b += gedeon(1000, 880, 1.45, -1, sit=True, seat="#4a2e1c", tilt=8, arm=[(20, 70), (10, 20)], arm2=[(20, 70), (30, 110)])
    b += marya(780, 700, .95, -1, sit=True, seat="#4a2e1c", tilt=-2)
    b += liza(1390, 780, 1.4, -1, sit=True, tilt=3, arm=[(8, 70), (30, 104)], arm2=[(2, 70), (24, 100)])
    b += lavretsky(180, 880, 1.5, 1, tilt=-2, arm=[(0, 66), (10, 110)], arm2=[(-8, 66), (4, 108)])
    b += glow(800, 480, 500, "#ffc873", .25)
    return b


def sleepless_night():
    b = wall("#2e2630", "#262028", "#1a1214", 660) + window(130, 150, 220, 300, ("#05081a", "#10163a"), rain=False, seed=88, curtain="#2a1e28", garden=False)
    b += moon(240, 230, 26, .6) + dim(.0)
    b += g(table(0, 0, 560, 160, "#4a3426"), 1060, 700, 1.2)
    b += g(rect(-5, -30, 10, 34, "#d8d0bc") + path("M0 -48 C6 -40 4 -34 0 -32 C-4 -34 -6 -40 0 -48 Z", "#ffd04a"), 1180, 690, 1.2) + glow(1180, 640, 380, "#ffb050", .38)
    b += g(chair(0, 0, 1.2, "#3a2418", 1), 560, 880, 1.2)
    b += lavretsky(520, 880, 2.0, 1, sit=True, tilt=16, coat="#3a463a", arm=[(40, 60), (60, 10)], arm2=[(30, 70), (70, 90)])
    b += g(newspaper(0, 0, 100, 70, 8), 900, 680, 1.0)
    b += rect(0, 0, W, H, "#06040c", 0, op(.28))
    b += glow(1180, 600, 420, "#ffb050", .22)
    return b


PICS = {
    "05_kalitin_drawing_room": kalitin_drawing_room,
    "05_forgive_outburst": forgive_outburst,
    "05_invitation": invitation,
    "05_marfa_declines": marfa_declines,
    "05_mikhalevich_arrives": mikhalevich_arrives,
    "05_poem_reading": poem_reading,
    "05_night_argument": night_argument,
    "05_voltairean": voltairean,
    "05_sluggard": sluggard,
    "05_cockcrow_dawn": cockcrow_dawn,
    "05_poor_mikhalevich": poor_mikhalevich,
    "05_parting_talk": parting_talk,
    "05_mikhalevich_departs": mikhalevich_departs,
    "05_vasilyevskoye_visit": vasilyevskoye_visit,
    "05_fishing_pond": fishing_pond,
    "05_liza_raft": liza_raft,
    "05_willow_talk": willow_talk,
    "05_reeds_water": reeds_water,
    "05_hat_on_branch": hat_on_branch,
    "05_night_carriage": night_carriage,
    "05_night_ride_home": night_ride_home,
    "05_newspaper": newspaper_scene,
    "05_garden_alley": garden_alley_night,
    "05_lemm_parting": lemm_parting,
    "05_teapot_note": teapot_note,
    "05_cards_parting": cards_parting,
    "05_sleepless_night": sleepless_night,
}

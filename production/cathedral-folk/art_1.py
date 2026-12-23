#!/usr/bin/env python3
"""Cathedral Folk, block 1 (I.1-I.4): the illustrations with people (the no-people ones are in art_1h.py)."""
from leskov_common import *

try:
    import art_1h as HK   # (not H: H is the picture height of artlib)
except ImportError:
    HK = None

OAK = "#4a2e1c"


# ---------------------------------------------------------------- helpers
def b1_dome(x, y, r, col="#3f7a58", cross=True):
    d = f"M{x-r} {y} C{x-r*1.15} {y-r*1.1} {x-r*.25} {y-r*1.5} {x} {y-r*2.1} C{x+r*.25} {y-r*1.5} {x+r*1.15} {y-r*1.1} {x+r} {y} Z"
    b = path(d, col) + ell(x - r * .3, y - r * .9, r * .16, r * .5, "#ffffff", op(.18))
    if cross:
        b += line(x, y - r * 2.1, x, y - r * 2.9, GOLD, 5) + line(x - r * .22, y - r * 2.55, x + r * .22, y - r * 2.55, GOLD, 4)
    return b


def b1_cathedral(x, y, s=1.0, wall_="#f0e8d8", dome="#3f7a58", shade="#d8cdb8"):
    b = rect(-200, -250, 400, 250, wall_) + rect(-200, -250, 80, 250, shade, 0, op(.35)) + rect(-60, -380, 120, 140, wall_) + rect(-60, -380, 30, 140, shade, 0, op(.35))
    for dx in (-140, 140):
        b += rect(dx - 34, -330, 68, 90, wall_) + b1_dome(dx, -330, 36, dome)
    b += b1_dome(0, -380, 62, dome)
    for dx in (-150, -70, 70, 150):
        b += path(f"M{dx-14} -40 L{dx-14} -150 Q{dx} -176 {dx+14} -150 L{dx+14} -40 Z", "#3a3a4a")
    b += path("M-40 0 L-40 -110 Q0 -150 40 -110 L40 0 Z", "#5a3a28") + rect(-210, -10, 420, 14, "#cfc6b0")
    b += rect(250, -520, 90, 520, wall_) + rect(250, -520, 24, 520, shade, 0, op(.35))
    b += path("M250 -520 L295 -580 L340 -520 Z", dome) + b1_dome(295, -580, 22, dome)
    b += path("M274 -440 L274 -380 Q295 -410 316 -380 L316 -440 Q295 -470 274 -440 Z", "#3a3a4a")
    return g(b, x, y, s)


def b1_staff(x1, y1, x2, y2, w=8):
    return line(x1, y1, x2, y2, "#4a2e1c", w) + circ(x2, y2, w * .9, GOLD)


def b1_ground(y0, c1="#6a8a48", c2="#3e5a30", seed=3):
    return grass(y0, (c1, c2), seed, 40)


def b1_river(y0=600, y1=720, top="#8aa8c0", bot="#4e6e88", seed=2):
    b = vgrad(0, y0, W, y1 - y0, top, bot)
    r = R(seed)
    for _ in range(18):
        x = r.uniform(0, W)
        yy = r.uniform(y0 + 8, y1 - 8)
        b += line(x, yy, x + r.uniform(50, 130), yy, "#e8f0f6", 3, op(".35"))
    return b


def b1_bench(x, y, w=300):
    return rect(x - w / 2, y - 100, w, 16, OAK, 4) + rect(x - w / 2 + 14, y - 84, 14, 84, OAK) + rect(x + w / 2 - 28, y - 84, 14, 84, OAK) + rect(x - w / 2, y - 190, w, 12, OAK, 4) + rect(x - w / 2 + 14, y - 178, 10, 80, OAK) + rect(x + w / 2 - 24, y - 178, 10, 80, OAK)


def b1_window_night(x, y, w, h, lit=True):
    b = rect(x - 12, y - 12, w + 24, h + 24, "#e6dcc8", 4) + rect(x, y, w, h, "#ffc873" if lit else "#101838")
    if lit:
        b += glow(x + w / 2, y + h / 2, w * 1.6, "#ffc873", .45)
    b += line(x + w / 2, y, x + w / 2, y + h, "#6a4a30", 8) + line(x, y + h * .4, x + w, y + h * .4, "#6a4a30", 7)
    return b


def b1_wardrobe(x, y, s=1.0):
    b = rect(-120, -400, 240, 400, "#5a3420", 6) + rect(-130, -416, 260, 26, "#3e2414", 4) + rect(-130, -20, 260, 20, "#3e2414")
    b += rect(-104, -372, 94, 300, "#6a4228", 4) + rect(2, -372, 94, 300, "#6a4228", 4) + rect(-92, -356, 70, 130, "#7a5034", 3) + rect(14, -356, 70, 130, "#7a5034", 3)
    b += circ(-14, -200, 7, GOLD) + circ(14, -200, 7, GOLD)
    return g(b, x, y, s)


def b1_cart(x, y, s=1.0, flip=1):
    b = path("M-150 -200 C-150 -330 -40 -380 60 -330 L100 -200 Z", "#1c1618") + rect(-170, -150, 330, 56, "#3a2a1c", 10) + rect(-170, -170, 330, 26, "#2a2018", 6)
    b += carriage_wheel(-100, -56, 56, "#6a4a2a") + carriage_wheel(100, -56, 56, "#6a4a2a") + path("M160 -130 L330 -100", "none", "#17121a", 10)
    return g(b, x, y, s, flip)


def b1_rider(x, y, s=1.0, flip=1, col="#5a3c24", rot=-5):
    """Akhilla on a horse: the man first (hip hidden in the horse), then the horse, then the near leg and boot."""
    r = akhilla(0, 0, 1.0, 1, arm=[(30, -20), (58, -76)], arm2=[(-18, 40), (-52, 90)])
    hs = 1.15
    b = g(r, 10, -60, 1.0) + g(horse(0, 0, 1, 1, col), 0, 0, hs)
    b += limb("M20 -230 L40 -150 L26 -118", "#1e1c22", 30) + ell(48, -112, 22, 9, INK)
    return f'<g transform="translate({x:.0f} {y:.0f}) scale({s*flip:.3f} {s:.3f}) rotate({rot})">{b}</g>'


def b1_hen(x, y, s=1.0, flip=1, col="#a86a3a"):
    return g(ell(0, -22, 26, 18, col) + circ(24, -42, 11, col) + path("M32 -44 l12 4 l-12 4 Z", "#e0a030") + path("M22 -52 l4 -10 l4 10 Z", "#c02a2a") + path("M-24 -26 l-18 -20 l4 28 Z", "#6a4020") + line(-4, -6, -4, 6, "#c8902a", 3) + line(8, -6, 8, 6, "#c8902a", 3), x, y, s, flip)


def b1_room(night=False, seed=3, lit=True):
    return wallroom("#8e8264", "#7e7254", lit=lit, night=night, seed=seed, rugcol="#5a2a3c", curtain="#6a3040", wx=1180)


def b1_icon(x, y, s=1.0, lamp_on=True):
    b = rect(-50, -70, 100, 140, "#4a3220", 6) + rect(-40, -60, 80, 120, "#c89a3a", 4) + ell(0, -22, 22, 26, "#e4b88a") + path("M-30 60 L-30 10 Q0 -6 30 10 L30 60 Z", "#8a2a2a") + circ(0, -22, 34, "none", f'stroke="{GOLD}" stroke-width="3"')
    if lamp_on:
        b += glow(0, 100, 130, "#ff9a4a", .5) + line(0, 70, 0, 100, "#6a5030", 3) + ell(0, 108, 10, 12, "#d4402a")
    return g(b, x, y, s)


def b1_town_row(y=580, seed=4, n=7, tint=None):
    r = R(seed)
    out = ""
    cols = ["#d8cdb0", "#c8d4b8", "#d8bfa4", "#b8c8d0", "#e0d4a8"]
    roofs = ["#6a4a3a", "#3f6a4a", "#5a4a5a", "#7a4a3a"]
    for i in range(n):
        out += house(120 + i * 230 + r.uniform(-30, 30), y + r.uniform(-12, 12), r.uniform(.55, .8), r.choice(cols), r.choice(roofs), lit=False)
    return out


def b1_dust(x, y, n=6, seed=1, col="#d8c8a0"):
    r = R(seed)
    return "".join(ell(x + r.uniform(-120, 120), y + r.uniform(-30, 30), r.uniform(30, 70), r.uniform(14, 28), col, op(f"{r.uniform(.25, .5):.2f}")) for _ in range(n))


def b1_scarf_red(x, y, s=1.0):
    return g(path("M-34 0 C-14 28 18 28 38 0 L30 -14 C10 8 -10 8 -28 -14 Z", "#a82838") + path("M10 14 L26 48 L8 44 Z", "#a82838"), x, y, s)


def b1_stars_night(seed=7):
    return starsky(seed, 90, 560, "#0a0e2c", "#2a2c58") + moon(1260, 150, 54)


def b1_moonlit_ground(y0=640):
    return vgrad(0, y0, W, H - y0, "#2a3a42", "#10181e")


# ---------------------------------------------------------------- 101 .. 105: the three clergymen
def tuberozov_portrait():
    b = sky("dawn") + glow(1250, 300, 560, "#ffe0a0", .45) + hill(540, "#9aa890", 6, 20) + b1_cathedral(1180, 720, 1.25) + grass(700, ("#7a9858", "#3e5a30"), 5, 50)
    b += tree(120, 760, 520, seed=5, leaf=("#4a6a34", "#587a3c", "#3a5a2c")) + path("M560 700 L760 700 L1100 900 L260 900 Z", "#d2bf92", e=op(.9))
    b += tuberozov(620, 890, 1.75, 1, arm=[(30, 70), (60, 110)])
    b += b1_staff(722, 640, 748, 890, 11)
    return b


def zakhary_portrait():
    b = sky("day") + hill(500, "#8aa070", 9, 20) + grass(560, ("#7a9a58", "#4a6a38"), 6, 50)
    b += house(1180, 640, 1.4, "#a8a49c", "#4a3a34") + fence(60, 900, 700) + "".join(b1_hen(x, 740 + (x % 7) * 6, .9, f) for x, f in ((1000, 1), (1320, -1), (1100, 1)))
    b += "".join(ell(x, 380, 38, 38, "#e0b830") + circ(x, 380, 14, "#5a3a1a") + rect(x - 3, 410, 6, 260, "#4a7a3a") for x in (80, 150))
    b += zakhary(600, 880, 2.2, 1, arm=[(0, 50), (18, 32)], arm2=[(-4, 50), (14, 30)])
    return b


def akhilla_expelled():
    b = wall("#8a8a6a", "#7a7a5a", "#4a3a28", 640)
    b += rect(980, 140, 440, 240, "#2e3e32", 6) + rect(970, 130, 460, 14, OAK) + rect(970, 380, 460, 14, OAK)
    b += path("M1020 260 q50 -50 100 0 t100 0", "none", "#e8e8e0", 4, op(.7)) + line(1040, 320, 1300, 320, "#e8e8e0", 3, op(.6)) + window(120, 130, 260, 300, ("#aebcc8", "#dce0dc"), rain=False, curtain=None, garden=False)
    # benches
    b += rect(700, 640, 520, 20, OAK) + rect(720, 660, 16, 120, OAK) + rect(1180, 660, 16, 120, OAK)
    b += akhilla(780, 880, 1.2, 1, arm=[(40, 30), (60, -20)], arm2=[(-10, 60), (0, 110)], coat="#3a3a4a", hair="#2a1c14", beard=None)
    b += townsman(380, 880, 1.0, 1, coat="#1e1c22", hair="#a8a8a0", arm=[(40, 20), (80, -90)])
    b += specs(380, 880, 1.0, 1, hy=-312, hx=22)
    for i, (x, f) in enumerate(((1080, -1), (1180, -1), (1280, 1), (560, 1))):
        b += child(x, 900 - (i % 2) * 20, 1.5 + (i % 3) * .1, f, col=["#6a6a8a", "#8a5a4a", "#5a7a5a", "#7a6a4a"][i], hair=["#4a3a22", "#8a6a3a", "#2a2018", "#a88a4a"][i])
    return b


def choir_wounded():
    b = rect(0, 0, W, H, "#2a1a14") + vgrad(0, 0, W, 560, "#3a2218", "#5a3220")
    # iconostasis
    for row, (y, hh) in enumerate(((60, 110), (190, 130), (340, 150))):
        for i in range(9):
            x = 90 + i * 168
            b += rect(x, y, 140, hh, "#c89a3a", 4) + rect(x + 10, y + 10, 120, hh - 20, ["#6a2a2a", "#2a3a5a", "#2a5a4a", "#6a4a2a"][(i + row) % 4]) + ell(x + 70, y + hh * .42, 20, 26, "#e4b88a") + circ(x + 70, y + hh * .42, 32, "none", f'stroke="{GOLD}" stroke-width="3"')
    b += rect(640, 340, 320, 220, "#d4aa44", 6) + rect(660, 360, 130, 180, "#7a2a2a") + rect(810, 360, 130, 180, "#7a2a2a") + glow(800, 400, 500, "#ffc873", .35)
    b += rect(0, 560, W, 340, "#3a2418") + vgrad(0, 560, W, 340, "#4a2c1c", "#1e1210")
    b += rect(560, 520, 480, 28, "#2a1a14")
    for x in (180, 1420, 380, 1220):
        b += candle(x, 640, 1.3)
    singers = [(250, 1.0, "#2a2a4a", "#6a4a2a", None), (420, .96, "#2a2a4a", "#2a2018", None), (1170, .98, "#2a2a4a", "#b8a070", None), (1340, 1.0, "#2a2a4a", "#4a3a2a", None)]
    for x, s, c, hr, bd in singers:
        b += man(x, 900, s * 1.0, 1, coat=c, hair=hr, style="short", wide=.95, arm=[(24, 50), (60, 20)], arm2=[(-6, 56), (14, 96)])
    b += man(560, 900, .96, 1, coat="#3a3a2a", hair="#8a8a88", style="short", beard=None, wide=1.05, arm=[(40, 10), (84, -90)], arm2=[(-8, 56), (14, 100)], tilt=0)
    b += line(640, 590, 640, 610, "#c8c8d0", 4)
    b += akhilla(860, 940, 1.05, 1, coat="#2a2a4a", arm=[(34, 28), (70, 36)], arm2=[(-4, 54), (24, 56)], tilt=-10)
    b += paper_sheet(930, 560, 90, 120, -8)
    b += glow(860, 330, 300, "#ffe6a0", .3)
    return b


def porch_wounded():
    b = rect(0, 0, W, H, "#cfc4a8") + "".join(rect(x, 0, 6, 700, "#b8ad90", 0, op(.5)) for x in range(0, W, 120))
    b += path("M440 900 L440 260 Q800 40 1160 260 L1160 900 Z", "#2a1c18") + path("M520 900 L520 300 Q800 130 1080 300 L1080 900 Z", "#ffc873") + glow(800, 600, 600, "#ffd890", .5)
    b += rect(520, 300, 560, 600, "#ffd890", 0, op(.5)) + "".join(candle(x, 760, 1.2) for x in (600, 1000))
    b += rect(300, 840, 1000, 60, "#a89c80") + rect(260, 880, 1080, 40, "#8a7e64")
    b += akhilla(780, 860, 1.18, 1, arm=[(30, 40), (30, 80)], arm2=[(-8, 40), (30, 34)])
    b += prosvirnya(440, 890, 1.4, 1, arm=[(24, 50), (50, 20)])
    b += peasantwoman(1180, 890, 1.45, -1, dress="#6a4a54", arm=[(20, 50), (40, 18)])
    b += peasant(1320, 900, 1.3, -1, arm=[(30, 40), (66, 10)])
    return b


# ---------------------------------------------------------------- 107, 109 .. 113: houses and the sticks
def hen_house():
    b = sky("day") + hill(480, "#8aa070", 12, 20) + grass(560, ("#7a9a58", "#4a6a38"), 8, 50) + rect(0, 580, W, 18, "#c4b490", 0, op(.5))
    h = rect(-300, -300, 600, 300, "#9a9690") + path("M-330 -296 L-250 -420 L250 -420 L330 -296 Z", "#4a3a34") + rect(-300, -26, 600, 26, "#7a766e")
    r = R(7)
    for i, wx in enumerate((-250, -150, -50, 130, 230)):
        h += rect(wx - 44, -240, 88, 130, "#3f6a4a", 4) + rect(wx - 36, -232, 72, 114, "#3a3030") + line(wx, -232, wx, -118, "#3f6a4a", 5) + line(wx - 36, -176, wx + 36, -176, "#3f6a4a", 4)
    h += rect(-30, -150, 70, 150, "#4a3024") + circ(26, -76, 5, GOLD)
    hh = ""
    for i, wx in enumerate((-250, -150, -50, 130, 230)):
        for k in range(2):
            hh += ell(wx - 18 + k * 36, -170 - (k % 2) * 8, 15, 18, SKIN, "") + path(f"M{wx-34+k*36} -178 q16 -26 32 0 Z", ["#d8a848", "#6a4a2a", "#a86a3a", "#2a1c14"][(i + k) % 4]) + circ(wx - 13 + k * 36, -172, 2.5, INK)
    b += f'<g transform="translate(800 640) rotate(-1.4) scale(1.55 1.55)">{h + hh}</g>'
    b += tree(110, 700, 480, seed=11) + tree(1500, 720, 520, seed=12)
    b += peasantwoman(560, 890, 1.5, 1, dress="#4a5a7a", arm=[(30, -10), (50, -100)], arm2=[(-30, -10), (-50, -100)])
    for x, f, c in ((380, 1, "#8a5a4a"), (720, -1, "#5a7a5a"), (1040, -1, "#7a6a4a"), (1230, -1, "#6a5a8a")):
        b += child(x, 900 - (x % 3) * 12, 1.5, f, col=c, hair=["#d8a848", "#4a3a22", "#a86a3a", "#2a2018"][x % 4])
    b += zakhary(1380, 880, 1.7, -1)
    b += b1_hen(240, 780, 1.1) + b1_hen(980, 800, 1, -1)
    return b


def esperansa_roof():
    b = sky("day") + hill(430, "#8aa070", 5, 20) + grass(520, ("#9ab070", "#6a8a48"), 9, 40) + "".join(circ(x, 850, 6, "#e0d8a0") for x in (100, 400))
    b += thatch_hut(780, 700, 1.7, 1) + "".join(rect(1160 + i * 70, 560, 12, 160, "#6a5236") for i in range(5)) + rect(1160, 600, 290, 10, "#6a5236") + rect(1160, 650, 290, 10, "#6a5236")
    b += g(horse(0, 0, 1, 1, "#e0d8c8") + ell(-40, -170, 40, 30, "#8a5a3a") + ell(60, -180, 30, 24, "#8a5a3a"), 1350, 790, .66, -1)
    b += woman(780, 400, .72, 1, dress="#4a3a46", hair="#c8c4bc", style="scarf", sit=True, arm=[(30, 30), (60, -60)], arm2=[(-30, 30), (-60, -50)], tilt=-6)
    b += rect(380, 380, 12, 330, "#6a5236") + rect(440, 380, 12, 330, "#6a5236") + "".join(rect(380, 410 + i * 56, 72, 8, "#6a5236") for i in range(5))
    b += akhilla(220, 890, 1.35, 1, arm=[(30, 40), (60, -70)], arm2=[(-10, 60), (20, 130)])
    b += b1_hen(980, 880, 1.2)
    return b


def doubtfulness():
    b = sky("day") + hill(430, "#8aa070", 6, 20) + b1_town_row(560, 5, 8) + rect(0, 560, W, 340, "#cbb88e") + vgrad(0, 560, W, 340, "#cdbb90", "#a8946a")
    b += tufts(3, 600, 900, 30, "#7a8a4a")
    b += akhilla(520, 900, 1.5, 1, arm=[(50, 20), (70, -110)], arm2=[(-10, 50), (10, 110)])
    b += b1_staff(610, 740, 640, 900, 10)
    b += peasant(1020, 880, 1.2, -1, arm=[(30, 40), (50, 20)], coat="#5a5a6a", beard=("#5a4a3a", 50))
    b += townswoman(1220, 890, 1.25, -1, dress="#6a5a7a", arm=[(30, 60), (50, 40)], arm2=[(-10, 60), (10, 100)])
    b += danilka(1380, 900, 1.5, -1) + b1_hen(840, 860, 1, -1)
    return b


def cart_staff():
    b = sky("day") + hill(430, "#8aa070", 8, 20) + grass(520, ("#9ab070", "#6a8a48"), 4, 40) + rect(0, 640, W, 260, "#cbb88e", 0, op(.8)) + fence(0, 560, 640)
    b += house(240, 640, 1.3, "#a8a49c", "#4a3a34")
    b += g(horse(0, 0, 1, 1, "#2a2220"), 1380, 800, .85, -1)
    b += b1_cart(1050, 810, 1.45, -1)
    b += tuberozov(1030, 800, 1.0, -1, sit=True, arm=[(-20, 60), (-60, 80)], arm2=[(10, 60), (10, 104)])
    b += zakhary(660, 900, 1.5, 1, arm=[(40, 40), (90, 20)]) + b1_staff(760, 760, 760, 860, 8)
    b += akhilla(420, 900, 1.2, 1, arm=[(30, 40), (80, -20)], arm2=[(-10, 60), (10, 110)])
    b += child(800, 900, 1.5, -1, col="#6a7a9a", hair="#8a6a3a")
    return b


def galloping_deacon():
    b = sky("day") + b1_town_row(520, 11, 9) + rect(0, 520, W, 380, "#cbb88e") + vgrad(0, 520, W, 380, "#d0be92", "#a8946a") + b1_dust(420, 840, 8, 3)
    for x, f in ((250, 1), (900, -1), (1340, -1)):
        b += man(x, 470, .5, f, coat="#5a5a6a", hair="#6a4a2a", style="short", arm=[(30, -20), (50, -70)]) if x == 900 else ""
    b += b1_rider(980, 860, 1.5, 1, "#8a6a3a", -4) + b1_dust(560, 830, 6, 5)
    b += woman(250, 560, .55, 1, dress="#6a5a8a", hair="#d8a848") + rect(150, 560, 190, 14, "#4a3a2a")
    return b


def tea_guests():
    b = b1_room(False, 5, True)
    b += man(540, 700, .98, 1, coat="#6a6a70", hair="#e6c878", style="short", wide=1.3) + man(1060, 700, .98, -1, coat="#3a3a4a", hair="#6a5a4a", style="short", beard=("#6a5a4a", 40), chain=True)
    b += man(1250, 700, .9, -1, coat="#4a4a52", hair="#4a3a2a", style="short") + specs(1250, 700, .9, -1, hy=-300, hx=12)
    b += zakhary(430, 700, 1.15, 1) + akhilla(1400, 720, 1.1, -1)
    b += tuberozov(820, 710, 1.12, 1, arm=[(40, 40), (90, 10)])
    b += g(table(0, 0, 900, 130, "#e9e2d0"), 820, 640, 1.0) + samovar(660, 646, 1.0) + cup(900, 646) + cup(960, 650) + cup(560, 650) + plate(1100, 650, "#b8602c", .8) + lamp(1160, 650, .7, "#e0a04a", halo=False)
    return b


def akhilla_laughs():
    b = b1_room(False, 6, True)
    b += f'<g transform="translate(600 880) rotate(34)">' + akhilla(0, 0, 1.2, 1, coat="#1e1c22", arm=[(40, 30), (70, 50)], arm2=[(-10, 50), (30, 90)]) + '</g>'
    b += pugovkin(920, 890, 1.28, -1, arm=[(30, 30), (70, 60)], arm2=[(-10, 60), (10, 110)])
    b += zakhary(320, 890, 1.9, 1, arm=[(50, 30), (70, 10)])
    b += tuberozov(1360, 880, 1.2, -1, arm=[(30, 40), (60, 20)]) + townsman(1160, 880, 1.0, -1, coat="#3a3a4a")
    b += b1_staff(1255, 700, 1290, 890, 8)
    return b


def stick_locked():
    b = b1_room(False, 7, True)
    b += b1_wardrobe(1220, 700, 1.45)
    b += tuberozov(930, 890, 1.35, 1, arm=[(50, 10), (100, -30)], arm2=[(-4, 60), (14, 110)])
    b += b1_staff(1090, 600, 1130, 480, 10) + circ(1124, 440, 8, GOLD)
    b += akhilla(380, 900, 1.3, 1, tilt=-12, arm=[(10, 60), (40, 40)], arm2=[(-10, 70), (10, 120)])
    b += zakhary(190, 900, 1.5, 1) + townsman(640, 880, 1.0, 1, coat="#3a3a4a")
    return b


# ---------------------------------------------------------------- 117 .. 120: Akhilla's repentance
def akhilla_weeps():
    b = sky("dusk") + hill(430, "#6a7a68", 7, 20) + b1_cathedral(1050, 500, .95, "#e0d4c0", "#3a6a58") + grass(560, ("#6a8a58", "#3e5a30"), 3, 40) + b1_river(430, 560, "#d8b898", "#8a8aa0")
    b += grass(580, ("#5a7a48", "#2e4a28"), 4, 40)
    b += b1_bench(660, 840, 560)
    b += akhilla(540, 740, 1.4, 1, sit=True, coat="#1e1c22", arm=[(40, 30), (50, -50)], arm2=[(-10, 50), (28, 70)], tilt=8)
    b += zakhary(870, 740, 1.7, -1, sit=True, arm=[(-30, 40), (-60, 20)])
    b += tree(160, 700, 560, seed=3) + b1_dust(1200, 880, 0)
    return b


def cain_window():
    b = b1_stars_night(7) + hill(560, "#1a2a28", 4, 20) + b1_moonlit_ground(660)
    b += tree(120, 700, 560, seed=2, leaf=("#16242a", "#1e2e34", "#10181e"))
    w = rect(560, 120, 1040, 640, "#7a8aa0") + "".join(rect(560, 120 + i * 40, 1040, 3, "#6a7a90") for i in range(16))
    w += rect(560, 700, 1040, 70, "#5a6a80") + rect(560, 740, 1040, 40, "#3a4a5a")
    w += rect(880, 240, 360, 400, "#e6dcc8", 4) + rect(900, 260, 320, 360, "#ffc873") + glow(1060, 440, 600, "#ffc873", .4)
    b += w
    b += tuberozov(1060, 760, 1.18, -1, coat="#efe9dc", arm=[(30, 40), (-20, -90)], arm2=[(-10, 50), (20, 100)])
    b += path("M900 260 L840 300 L840 620 L900 600 Z", "#6a8aa0") + path("M1220 260 L1280 300 L1280 620 L1220 600 Z", "#6a8aa0") + rect(860, 640, 400, 22, "#e6dcc8", 4)
    b += rect(560, 650, 1040, 120, "#7a8aa0") + rect(540, 660, 1100, 28, "#9aa8ba") + "".join(rect(560, 690 + i * 40, 1040, 3, "#6a7a90") for i in range(3))
    b += akhilla(380, 890, 1.45, 1, arm=[(60, 40), (30, 110)], arm2=[(-60, 40), (-30, 110)], tilt=-6, coat="#1e1c28")
    b += glow(600, 700, 400, "#8aa0c0", .12)
    return b


def lament():
    b = sky("dusk") + hill(440, "#4a5a64", 4, 20) + b1_river(470, 620, "#c89a88", "#4a4a68") + grass(620, ("#4a6a44", "#26402a"), 6, 40)
    b += house(1330, 500, .75, "#8aa0c0", "#4a5a6a", lit=True) + glow(1330, 440, 200, "#ffc873", .3) + tree(110, 700, 520, seed=8, leaf=("#2a4a30", "#365a3a", "#203a28"))
    b += akhilla(740, 880, 1.55, 1, arm=[(70, -10), (110, -100)], arm2=[(40, 20), (80, -80)], tilt=-6)
    b += zakhary(480, 880, 1.7, 1, arm=[(40, 30), (80, 0)])
    return b


def threat():
    b = sky("grey") + hill(430, "#7a8a70", 12, 20) + b1_town_row(560, 4, 7) + rect(0, 580, W, 320, "#bda980") + vgrad(0, 580, W, 320, "#c0ac82", "#8a7a58") + tufts(9, 640, 900, 30, "#6a7a44")
    b += varnava(1230, 700, .6, -1, arm=[(10, 60), (20, 100)])
    b += g(rect(-14, -30, 28, 30, "#6a2a2a") + rect(-12, -34, 24, 6, "#e6dcc8"), 1280, 570, 1.2)
    b += akhilla(520, 900, 1.6, 1, arm=[(50, 20), (86, -20)], arm2=[(30, 50), (84, 6)], tilt=-4)
    b += b1_dust(380, 880, 5, 2)
    return b


# ---------------------------------------------------------------- 123 .. 127: the archpriest's house at night
def window_peace():
    b = wall("#6a6a50", "#5a5a42", "#3a2a1c", 640) + rect(0, 0, W, H, "#0a0e1c", e=op(.12))
    b += rect(780, 70, 520, 560, "#2a1a14", 6) + rect(800, 90, 480, 520, "#101838") + starsky(5, 40, 520, "#0a0e2c", "#2a2c58") if False else ""
    b += rect(760, 60, 560, 580, "#e6dcc8", 6) + rect(790, 90, 500, 520, "#10183a") + "".join(circ(800 + (i * 97) % 480, 100 + (i * 53) % 400, 2, "#f4efe0") for i in range(14)) + moon(1190, 190, 36)
    b += b1_stars_night(3) if False else ""
    b += akhilla(1040, 1080, 1.55, -1, arm=[(30, 40), (-40, -60)], arm2=[(-20, 60), (-80, 40)], tilt=4)
    b += rect(730, 590, 620, 40, "#d8ccb4", 4) + rect(760, 630, 560, 270, "#6a6a50")
    b += rect(0, 636, W, 264, "#3a2a1c", e=op(0)) + lamp(300, 640, 1.0, "#c8603c", halo=False) + glow(400, 450, 700, "#ffc873", .38)
    b += rect(150, 560, 340, 80, OAK) + rect(170, 640, 300, 160, "#5a3a24")
    b += natalya(580, 860, 1.5, 1, arm=[(20, -40), (40, -110)], arm2=[(-10, -40), (-30, -110)], tilt=-6)
    b += candle(340, 570, 1.2)
    return b


def returns():
    b = b1_stars_night(8) + hill(430, "#18242a", 5, 20) + b1_moonlit_ground(620)
    b += path("M1080 620 L1260 620 L1500 900 L760 900 Z", "#34402e", e=op(.85))
    b += rect(60, 300, 640, 480, "#7a8aa0") + "".join(rect(60, 300 + i * 40, 640, 3, "#6a7a90") for i in range(12)) + path("M30 300 L180 180 L580 180 L730 300 Z", "#3a4a5a")
    b += rect(240, 440, 260, 200, "#e6dcc8", 4) + rect(256, 456, 228, 168, "#ffc873") + glow(370, 540, 400, "#ffc873", .45) + line(370, 456, 370, 624, "#6a4a30", 6)
    b += rect(30, 700, 700, 110, "#6a6a5a") + rect(30, 690, 700, 20, "#8a8a78")
    b += natalya(280, 640, .7, 1, dress="#2a2a38") if False else ""
    b += akhilla(860, 880, 1.45, 1, arm=[(40, 40), (70, 20)], arm2=[(-10, 50), (10, 100)], tilt=-6)
    b += tuberozov(1300, 650, .62, -1, arm=[(30, 60), (60, 30)]) + b1_staff(1280, 540, 1288, 650, 5)
    b += rect(1255, 305, 50, 18, "#17121a")
    return b


def blessing():
    b = wall("#6e6248", "#5e5238", "#3a2a1c", 640) + glow(800, 420, 700, "#ffc873", .3)
    b += b1_icon(380, 280, 1.9, True) + rect(1000, 560, 380, 22, OAK) + rect(1020, 582, 16, 160, OAK) + rect(1340, 582, 16, 160, OAK) + candle(1200, 560, 1.2)
    b += tuberozov(660, 890, 1.55, 1, coat="#f0ece4", arm=[(60, 20), (96, -50)], arm2=[(-10, 60), (10, 110)])
    b += natalya(1010, 890, 1.55, -1, arm=[(46, 10), (60, -60)], arm2=[(-4, 40), (10, 90)])
    return b


def pacing():
    b = b1_room(True, 9, True)
    b += rect(40, 260, 360, 380, "#2a1a14") + rect(70, 290, 300, 330, "#ffe6a0", 0, op(.15)) + rect(70, 290, 300, 330, "#6a5a3a")
    b += rect(70, 290, 140, 330, "#2a1a14") + glow(140, 470, 220, "#ffc873", .4)
    b += natalya(150, 650, 1.0, 1, arm=[(20, -40), (40, -80)], tilt=0) if False else ""
    b += sofa(1300, 800, 420, "#8a7a5a") + rect(1100, 690, 400, 40, "#e6dcc8", 12) + ell(1180, 710, 56, 22, "#f4efe2") + candle(1000, 700, 1.0)
    b += tuberozov(720, 900, 1.5, 1, coat="#efe9dc", arm=[(30, 70), (30, 120)], arm2=[(-10, 60), (10, 110)], tilt=3)
    b += b1_scarf_red(738, 524, 1.2)
    return b


def blue_book():
    b = wall("#4a3a2a", "#3e2e20", "#2a1c12", 640) + glow(760, 400, 640, "#ffc873", .5) + rect(80, 120, 380, 520, "#3a2616") + "".join(rect(100 + (i % 5) * 70, 140 + (i // 5) * 100, 56, 84, ["#6a2a2a", "#2a4a5a", "#8a6a2a", "#3a3a5a", "#5a3a2a"][(i * 3) % 5]) for i in range(20))
    b += rect(700, 480, 700, 30, "#4a2e1c") + rect(740, 510, 24, 400, "#4a2e1c") + rect(1340, 510, 24, 400, "#4a2e1c")
    b += tuberozov(660, 900, 1.45, 1, sit=True, seat=OAK, arm=[(50, 70), (150, 120)], arm2=[(10, 70), (130, 128)], tilt=12)
    b += rect(780, 470, 220, 20, "#2a4a8a", 3) + path("M800 466 L1000 466 L990 490 L810 490 Z", "#f1ead6") + candle(1180, 480, 1.4)
    b += circ(760, 330, 16, "none", 'stroke="#c8c8d0" stroke-width="4"') + circ(790, 330, 16, "none", 'stroke="#c8c8d0" stroke-width="4"')
    return b


# ---------------------------------------------------------------- the master lists
SCENES_1 = [
    ("I.1", 1, "101_tuberozov_portrait", tuberozov_portrait),
    ("I.1", 2, "102_zakhary_portrait", zakhary_portrait),
    ("I.1", 3, "103_akhilla_expelled", akhilla_expelled),
    ("I.1", 12, "104_choir_wounded", choir_wounded),
    ("I.1", 13, "105_porch_wounded", porch_wounded),
    ("I.2", 1, "106_blue_house", HK.blue_house if HK else None),
    ("I.2", 3, "107_hen_house", hen_house),
    ("I.2", 5, "108_akhilla_cottage", HK.akhilla_cottage if HK else None),
    ("I.2", 6, "109_esperansa_roof", esperansa_roof),
    ("I.2", 13, "110_doubtfulness", doubtfulness),
    ("I.2", 17, "111_cart_staff", cart_staff),
    ("I.2", 41, "112_galloping_deacon", galloping_deacon),
    ("I.2", 56, "113_tea_guests", tea_guests),
    ("I.2", 59, "114_knob_eye", HK.knob_eye if HK else None),
    ("I.2", 68, "115_akhilla_laughs", akhilla_laughs),
    ("I.2", 81, "116_stick_locked", stick_locked),
    ("I.3", 1, "117_akhilla_weeps", akhilla_weeps),
    ("I.3", 5, "118_cain_window", cain_window),
    ("I.3", 7, "119_lament", lament),
    ("I.3", 13, "120_threat", threat),
    ("I.4", 1, "121_bridge_night", HK.bridge_night if HK else None),
    ("I.4", 7, "122_bed_made", HK.bed_made if HK else None),
    ("I.4", 15, "123_window_peace", window_peace),
    ("I.4", 34, "124_returns", returns),
    ("I.4", 36, "125_blessing", blessing),
    ("I.4", 43, "126_pacing", pacing),
    ("I.4", 47, "127_blue_book", blue_book),
]
if HK is None:
    SCENES_1 = [s for s in SCENES_1 if s[3] is not None]

PART_ART_1 = {"I.1": "101_tuberozov_portrait", "I.2": "106_blue_house", "I.3": "118_cain_window", "I.4": "121_bridge_night"}

FIGURES_1 = [
    {"part": "I.1", "after": 2, "art": "101_tuberozov_portrait", "caption": "Archpriest Savely Tuberozov", "caption_ru": "Протопоп Савелий Туберозов"},
    {"part": "I.1", "after": 12, "art": "104_choir_wounded", "caption": "Akhilla sings his 'wounded' in the bishop's choir", "caption_ru": "Ахилла поет «уязвлен» в архиерейском хоре"},
    {"part": "I.2", "after": 4, "art": "107_hen_house", "caption": "The house of Father Zakhary", "caption_ru": "Дом отца Захарии"},
    {"part": "I.2", "after": 9, "art": "109_esperansa_roof", "caption": "Esperansa on the roof", "caption_ru": "Эсперанса на крыше"},
    {"part": "I.2", "after": 56, "art": "113_tea_guests", "caption": "Tea at the archpriest's", "caption_ru": "Чай у протопопа"},
    {"part": "I.2", "after": 83, "art": "116_stick_locked", "caption": "The deacon's stick is locked in the wardrobe", "caption_ru": "Дьяконова палка заперта в шкаф"},
    {"part": "I.3", "after": 6, "art": "118_cain_window", "caption": "'Go to sleep, you raving Cain!'", "caption_ru": "«Спи, неистовый Каин!»"},
    {"part": "I.4", "after": 14, "art": "123_window_peace", "caption": "Peace at the window", "caption_ru": "Мир у окна"},
    {"part": "I.4", "after": 37, "art": "125_blessing", "caption": "The old couple bless each other", "caption_ru": "Супруги благословляют друг друга"},
]

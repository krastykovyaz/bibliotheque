from artlib import *
from scenelib import *
from cast import *

# ---------------------------------------------------------------- helpers (prefix b_)
_SC = {"grinyov": .98, "savelich": .95, "masha": .94, "mironov": 1.0, "vasilisa": .98, "shvabrin": .94, "ivan": .88}


def b_pt(x, y, s, flip, px, py):
    """world point of a local point (px, py) of a figure drawn at x, y, effective scale s."""
    return x + flip * s * px, y + s * py


def b_snowcap_roof(x, y, w):
    return snow_cap(x, y, w, 20)


def b_diploma(x, y, w=170, h=120):
    b = rect(x, y, w, h, "#5a3a22", 4) + rect(x + 10, y + 10, w - 20, h - 20, "#efe6d2")
    b += "".join(line(x + 24, y + 28 + i * 14, x + w - 24 - (i % 3) * 18, y + 28 + i * 14, "#8a7a5a", 3) for i in range(5))
    b += circ(x + w - 34, y + h - 26, 11, "#b0282a") + path(f"M{x+w-40} {y+h-18} l-4 18 l8 -6 l8 6 l-4 -18", "#b0282a")
    b += path(f"M{x+w/2-30} {y+16} q30 -14 60 0", "none", GOLD, 4)
    return b


def b_sabre(x, y, rot=-20):
    return f'<g transform="translate({x} {y}) rotate({rot})">' + rect(-4, -90, 8, 150, "#9aa4ae", 3) + rect(-16, 56, 32, 8, GOLD, 3) + rect(-5, 62, 10, 34, "#4a2e1c", 3) + "</g>"


def b_mushrooms(x0, x1, y):
    b = path(f"M{x0} {y} Q{(x0+x1)/2:.0f} {y+50} {x1} {y}", "none", "#b8a070", 3)
    n = int((x1 - x0) / 26)
    for i in range(n):
        t = (i + .5) / n
        px = x0 + (x1 - x0) * t
        py = y + 100 * t * (1 - t) * 1.0 * 2 * .25 * 2
        b += ell(px, py + 10, 11, 8, "#c89a5a") + rect(px - 3, py + 14, 6, 10, "#e8dcb8")
    return b


def b_shelf(x, y, w=200):
    return rect(x, y, w, 14, "#4a3220", 3) + rect(x + 14, y + 14, 12, 26, "#4a3220") + rect(x + w - 26, y + 14, 12, 26, "#4a3220")


def b_commandant_room(night=False, win_x=1020, win_y=110, stove_x=190, door=False, diploma=True, mushrooms=False, sabre=True, lamp_on=True, win=True):
    """The commandant's cottage inside: log walls, frost window, stove, icon corner, the officer's diploma, a sabre."""
    b = planked_room(night=night)
    if win:
        b += window_frost(win_x, win_y, 250, 300, night)
        b += rect(win_x - 26, win_y + 312, 302, 16, "#3a2616", 3)
        b += path(f"M{win_x-34} {win_y-16} L{win_x-6} {win_y-16} C{win_x-6} {win_y+120} {win_x-20} {win_y+200} {win_x-30} {win_y+330} L{win_x-62} {win_y+330} Z", "#b8a888") + \
            path(f"M{win_x+284} {win_y-16} L{win_x+256} {win_y-16} C{win_x+256} {win_y+120} {win_x+270} {win_y+200} {win_x+280} {win_y+330} L{win_x+312} {win_y+330} Z", "#b8a888")
    b += stove(stove_x, 664, 1.5)
    b += b_shelf(stove_x + 220, 250, 190) + icon_corner(stove_x + 290, 245, 1.0, lamp_on=True)
    if diploma:
        b += b_diploma(500 if win_x > 700 else 1150, 130)
    if sabre:
        b += b_sabre(760 if win_x > 700 else 700, 220, -14)
    if mushrooms:
        b += b_mushrooms(80, 520, 150) + b_mushrooms(80, 520, 190)
    if door:
        b += rect(1330, 160, 190, 506, "#2a1c12", 4) + rect(1346, 176, 158, 490, "#dfe8ee") + vgrad(1346, 176, 158, 490, "#eef3f6", "#c8d4de")
    b += rug(800, 840, 760, "#6a3a30")
    if night:
        b += rect(0, 0, W, H, "#0c1030", e=op(.38))
    return b


def b_blush(x, y, s, flip, tall=1.0, sit=False, o=.55):
    hy = (-100 - 122 * tall - 40) if sit else (-262 * tall - 40)
    return g(ell(16, hy + 10, 11, 8, "#e0605a", op(o)), x, y, s, flip)


def b_bench(x, y, w=420, col="#5a3c22"):
    return rect(x - w / 2, y - 100, w, 18, col, 5) + rect(x - w / 2 + 18, y - 82, 14, 82, col) + rect(x + w / 2 - 32, y - 82, 14, 82, col)


def b_armchair(x, y, s=1.0, flip=1, col="#6a3a30"):
    return g(rect(-70, -110, 140, 24, col, 8) + rect(-80, -230, 26, 150, col, 10) + rect(-82, -130, 40, 50, "#7a4a40", 14) + rect(60, -150, 24, 70, col, 8) + rect(-64, -86, 12, 86, "#3a241a") + rect(52, -86, 12, 86, "#3a241a"), x, y, s, flip)


def b_snow_trail(x0, x1, y, seed=3):
    r = R(seed)
    out = ""
    n = int(abs(x1 - x0) / 38)
    for i in range(n):
        xx = x0 + (x1 - x0) * i / n
        yy = y + (i % 2) * 12 - 6 + r.uniform(-3, 3)
        out += ell(xx, yy, 12, 4.5, "#9fb0c4", op(.8))
    return out


def b_haystack(x, y, s=1.0, snow=True):
    b = ell(0, -10, 150, 40, "#00000022") + path("M-130 0 C-130 -120 -70 -190 0 -200 C70 -190 130 -120 130 0 Z", "#c9a95e")
    for k in range(9):
        b += line(-100 + k * 25, -30 - (k % 3) * 20, -90 + k * 25, -70 - (k % 4) * 18, "#a8863a", 3, op(.7))
    if snow:
        b += path("M-120 -60 C-100 -150 -60 -190 0 -202 C60 -190 100 -150 120 -60 C90 -90 60 -80 30 -110 C0 -80 -40 -90 -70 -100 C-90 -80 -110 -70 -120 -60 Z", "#f4f8fa")
    return g(b, x, y, s)


def b_windmill(x, y, s=1.0, rot=20):
    b = path("M-50 0 L-34 -150 L34 -150 L50 0 Z", "#7a5a3a") + path("M-44 -150 L0 -200 L44 -150 Z", "#5a3e26") + rect(-14, -60, 28, 60, "#2a1c12")
    for k in range(4):
        a = rot + k * 90
        b += f'<g transform="translate(0 -156) rotate({a})">' + rect(-3, -6, 6, -150, "#3a2a1c") + rect(8, -150, 38, 100, "#e4dccb", 0, op(.9)) + "</g>"
    b += circ(0, -156, 9, "#3a2a1c")
    return g(b, x, y, s)


def b_smoke(x, y, n=5, seed=1):
    r = R(seed)
    out = ""
    for i in range(n):
        out += circ(x + i * 8 + r.uniform(-6, 6), y - i * 26, 12 + i * 4, "#eef2f6", op(f"{.6 - i * .09:.2f}"))
    return out


def b_candlelit(x, y, r=520, o=.4):
    return glow(x, y, r, "#ffc873", o)


def b_quill(x, y, rot=0):
    return f'<g transform="translate({x} {y}) rotate({rot})">' + path("M0 0 L60 -90", "none", "#efe6d2", 4) + path("M60 -90 Q70 -130 40 -140 Q40 -110 56 -96 Z", "#efe6d2") + "</g>"


# ================================================================ 16
def p16():
    b = snow_sky("pale") + sky_birds(5, 4, 90, 200)
    b += hills_far(3, 470) + snow_ground(520, 4, n=30)
    # far bank: fortress village behind a log fence
    b += log_wall(860, 1500, 560, 80, "#6e4e30")
    b += g(snow_cap(0, 0, 640, 18), 860, 478, 1) if False else ""
    for x, s_, seed in ((930, .55, 1), (1090, .5, 2), (1300, .55, 3), (1440, .5, 4)):
        b += isba(x, 540, s_, 1 if seed % 2 else -1, lit=True)
    b += church(1180, 540, .5)
    b += fortress_gate(1010, 580, .8)
    b += cannon(910, 584, 1.0, 1)
    b += b_smoke(940, 380, 5, 1) + b_smoke(1300, 400, 5, 2) + b_smoke(1090, 395, 4, 3)
    b += b_windmill(520, 560, 1.15, 25)
    # frozen Yaik: pale ice band with ripples, snowy banks
    b += path("M0 600 C300 580 700 640 1100 610 C1300 596 1500 620 1600 604 L1600 700 C1300 716 900 676 500 706 C300 720 100 700 0 710 Z", "#b8cbdc") + \
        "".join(path(f"M{x} {y} q50 -6 110 0", "none", "#e8f0f6", 3, op(.7)) for x, y in ((120, 660), (380, 650), (700, 670), (1000, 640), (1300, 650), (1450, 640)))
    b += path("M0 710 C400 700 900 690 1600 712 L1600 H L0 H Z".replace("H", str(H)), "#e6eef4")
    b += "".join(path(f"M{x} {y} q70 -10 150 0", "none", "#ffffff", 4, op(.6)) for x, y in ((60, 780), (500, 840), (900, 800), (1300, 860), (200, 880)))
    b += snowy_fir(110, 640, 260, 3) + bare_tree(1520, 600, 220, 4)
    # the road with the kibitka and its horse, going right
    b += path("M0 780 C400 760 900 780 1600 750 L1600 850 C900 880 400 870 0 860 Z", "#d4dce4", e=op(.9))
    b += b_snow_trail(0, 360, 850, 2)
    hx, hy = 1010, 832
    b += horse(hx, hy, .95, 1, "#6a3c24")
    b += line(hx - 150, hy - 120, 560, hy - 100, "#17121a", 4) + line(hx - 150, hy - 70, 560, hy - 80, "#17121a", 4)
    b += sledge(380, 846, 1.3, 1)
    # the passengers in the hood: Grinyov in fur and Savelich
    b += g(savelich(0, 0, 1.0, 1, sit=True, coat="#6a4a34"), 330, 810, 1.25) 
    b += g(grinyov_fur(0, 0, 1.0, 1, sit=True), 430, 812, 1.25) + hat("fur", 430, 812, 1.25 * .98, 1, "#3a2a1c", sit=True)
    b += sledge(380, 846, 1.3, 1, rug="#7a3a2a", hood=False)
    b += g(peasant(0, 0, 1.0, 1, sit=True, arm=[(30, 40), (80, 20)]), 650, 790, 1.15) + hat("fur", 650, 790, 1.15, 1, "#4a3a2c", sit=True)
    b += snowfall(9, 70, .6)
    return b


# ================================================================ 17
def p17():
    b = b_commandant_room(win_x=1000, door=False, diploma=True)
    b += b_diploma(540, 120, 190, 130) if False else ""
    # the door at the right with Grinyov in it
    b += rect(1370, 200, 180, 466, "#2a1c12", 4) + rect(1384, 214, 152, 452, "#dbe5ec") + vgrad(1384, 214, 152, 452, "#eef3f6", "#c4d2de") + snowfall(4, 20, .7, 220, 660)
    b += g(grinyov_fur(0, 0, 1.0, -1, arm=[(10, 70), (20, 118)], arm2=[(-4, 62), (4, 108)]), 1470, 800, 1.35) + hat("fur", 1470, 800, 1.35 * .98, -1, "#3a2a1c")
    # Vasilisa on a stool winding yarn, Ivan Ignatyich holds the skein
    b += b_candlelit(700, 560, 400, .15)
    b += g(vasilisa(0, 0, 1, 1, sit=True, seat="#4a2e1c", arm=[(40, 40), (86, 70)], arm2=[(30, 56), (84, 86)]), 470, 800, 1.45)
    ex, ey = 690, 560
    b += g(ivan_ignatyich(0, 0, 1, -1, arm=[(34, 34), (84, 12)], arm2=[(30, 60), (84, 52)]), 980, 800, 1.45)
    # skein between Ivan's hands and the thread to Vasilisa's ball
    hx1, hy1 = b_pt(980, 800, 1.45 * .88, -1, 84, -262 * .9 + 12)
    hx2, hy2 = b_pt(980, 800, 1.45 * .88, -1, 84, -262 * .9 + 52)
    b += path(f"M{hx1:.0f} {hy1:.0f} C{hx1-50:.0f} {hy1+10:.0f} {hx2-50:.0f} {hy2-10:.0f} {hx2:.0f} {hy2:.0f}", "none", "#b04a4a", 9) + path(f"M{hx1:.0f} {hy1:.0f} L{hx2:.0f} {hy2:.0f}", "none", "#8a2a2a", 5)
    wx, wy = b_pt(470, 800, 1.45 * .98, 1, 86, -222 + 70)
    b += circ(wx + 4, wy + 6, 24, "#b04a4a") + path(f"M{wx-14:.0f} {wy:.0f} q20 12 36 -2 M{wx-16:.0f} {wy+10:.0f} q22 12 38 0", "none", "#8a2a2a", 4)
    b += path(f"M{wx+16:.0f} {wy-6:.0f} Q{(wx+hx2)/2:.0f} {wy-40:.0f} {hx1:.0f} {hy1:.0f}", "none", "#b04a4a", 3)
    return b


# ================================================================ 18
def p18():
    b = planked_room() + window_frost(1050, 140, 220, 260) + rect(1024, 420, 272, 14, "#3a2616", 3)
    b += stove(1470, 664, 1.1, -1) if False else ""
    b += rect(60, 340, 300, 30, "#4a3220") + path("M70 640 L70 520 M350 640 L350 520", "none", "#4a3220", 14)   # bare shelf
    b += icon_corner(200, 330, .8) + rug(780, 850, 620, "#5a3a2c")
    b += g(rect(-210, -70, 420, 70, "#6a4a2a", 6) + rect(-200, -112, 400, 46, "#8a6a42", 6) + rect(-30, -90, 60, 10, GOLD), 760, 700, 1.0)   # the open trunk (lid up)
    b += g(path("M-210 -70 L-190 -190 L190 -190 L210 -70 Z", "#7a5a34") + rect(-186, -184, 372, 24, "#5a3c22"), 760, 640, 1.0)
    # linen and things in the trunk
    b += ell(740, 620, 120, 28, "#e8e0cc") + ell(840, 616, 80, 24, "#9a3a3a") + ell(660, 618, 60, 20, "#3f5e3c")
    b += b_bench(1000, 800, 420) if False else ""
    b += g(b_bench(0, 0, 440), 1160, 760, 1.2)
    # Savelich bending over the trunk, unpacking
    b += g(savelich(0, 0, 1.0, 1, arm=[(50, 60), (90, 130)], arm2=[(40, 70), (80, 140)], tilt=0), 500, 800, 1.5)
    # Grinyov sits on the bench
    b += g(grinyov(0, 0, 1.0, 1, sit=True, arm=[(14, 60), (40, 90)]), 1160, 800, 1.5) if False else ""
    b += g(grinyov(0, 0, 1.0, -1, sit=True, seat=None, arm=[(30, 56), (70, 72)]), 1240, 800, 1.5)
    b += g(shvabrin(0, 0, 1.0, 1, arm=[(50, 40), (110, 20)], arm2=[(-10, 66), (10, 110)], tilt=-3), 820, 810, 1.5)
    b += g(ell(0, -4, 200, 12, "#00000030"), 1160, 804, 1.0)
    return b


# ================================================================ 19
def p19():
    b = b_commandant_room(win_x=1130, door=False, diploma=True, sabre=False, lamp_on=True)
    b += b_candlelit(800, 560, 700, .22)
    # people sit behind the table (table cloth hides their legs)
    s = 1.3
    Y = 800
    b += g(vasilisa(0, 0, 1, 1, sit=True, arm=[(40, 50), (90, 90)], arm2=[(30, 56), (80, 100)]), 360, Y, s)
    b += g(mironov(0, 0, 1, 1, sit=True, arm=[(30, 50), (80, 80)], arm2=[(20, 60), (70, 100)]), 600, Y, s)
    b += g(masha(0, 0, 1, -1, sit=True, tilt=12, arm=[(20, 50), (40, 90)], arm2=[(10, 60), (30, 100)]), 1160, Y, s)
    b += g(shvabrin(0, 0, 1, -1, sit=True, arm=[(30, 50), (70, 90)]), 970, Y, s)
    b += g(grinyov(0, 0, 1, -1, sit=True, arm=[(20, 60), (50, 90)]), 1380, Y, s)
    b += table(800, 610, 1060, 180, "#f0e8d4")
    b += plate(480, 640, "#b8602c", .8) + plate(700, 650, "#a85a2a", .8) + plate(900, 650, "#b8602c", .8) + plate(1090, 640, "#c89048", .8) + plate(1290, 646, "#b8602c", .8)
    b += g(samovar(0, 0, 1.0), 800, 618, .85) + cup(620, 626, .9) + cup(1000, 626, .9)
    b += g(rect(-9, -72, 18, 72, "#2a3a2a", 4) + rect(-6, -90, 12, 24, "#2a3a2a"), 560, 628, 1.0)
    b += candle(780, 610, .8) if False else ""
    return b


# ================================================================ 20
def p20():
    b = snow_sky("pale") + hills_far(5, 430) + snow_ground(480, 6, n=40)
    b += log_wall(0, 1600, 470, 140, "#6e4e30") + "".join(snow_cap(x, 340, 340, 20) for x in range(0, 1600, 340))
    b += fortress_gate(240, 480, 1.1)
    b += isba(820, 470, 1.0, 1, lit=True) + isba(1060, 470, .9, -1, lit=True) + church(1330, 470, .9) + b_smoke(780, 250, 5, 2)
    b += snow_ground(560, 8, ("#eef3f7", "#c4d0dc"), 30)
    b += path("M0 700 C500 690 1100 700 1600 690 L1600 900 L0 900 Z", "#e2eaf1", e=op(.9)) + b_snow_trail(120, 700, 880, 3)
    b += cannon(1440, 740, 1.5, -1) + gallows(1000, 560, .0) if False else cannon(1430, 760, 1.6, -1)
    # captain with sabre facing the line of old soldiers
    b += g(mironov(0, 0, 1, 1, arm=[(40, 20), (110, -6)], arm2=[(-10, 70), (0, 116)]), 330, 840, 1.55) + hat("tricorn", 330, 840, 1.55, 1, "#2a2a2e")
    hx, hy = b_pt(330, 840, 1.55, 1, 110, -262 * .96 - 6 + 0)
    b += line(hx, hy, hx + 130, hy - 40, "#9aa4ae", 6)
    xs = [660, 820, 980, 1140]
    for i, x in enumerate(xs):
        yy = 790 + (i % 2) * 24
        sz = 1.3 + (i % 2) * .05
        if i == 3:
            b += g(ivan_ignatyich(0, 0, 1, -1, arm=[(30, 40), (34, -40)], arm2=[(20, 60), (30, 20)]), x, yy, sz)
        else:
            b += g(soldier(0, 0, 1, -1, arm=[(26, 40), (30, -50)], arm2=[(20, 60), (28, 20)]), x, yy, sz) + hat("tricorn", x, yy, sz * .96, -1, "#2a2a2e")
        # musket held upright
        mx, my = b_pt(x, yy, sz, -1, 34, -262 * .96 - 50 + (50 if i == 3 else 0))
        b += line(x - 38 * sz * 1.0, yy - 34, x - 34 * sz, yy - 400 * sz * .8, "#4a3220", 7) if False else line(mx, my + 20, mx - 4, my - 380 * sz * .62 + 120, "#4a3220", 7) if False else ""
        b += line(x - 30 * sz, yy - 20, x - 36 * sz, yy - 330 * sz, "#4a3220", 7) + line(x - 36 * sz, yy - 330 * sz, x - 36 * sz, yy - 365 * sz, "#aab4be", 4)
    b += snowfall(12, 60, .6)
    return b


# ================================================================ 21
def p21():
    b = b_commandant_room(night=True, win_x=1100, door=False, diploma=False, sabre=False)
    b += b_candlelit(780, 600, 650, .45)
    b += table(800, 640, 520, 150, "#6a4a30") 
    b += paper_sheet(700, 628, 60, 40, -10) + candle(930, 640, 1.0) + candle(690, 640, .8)
    # Shvabrin on the left, notebook in hand, mocking; Grinyov on the right, flushed
    b += g(shvabrin(0, 0, 1, 1, arm=[(46, 30), (92, -2)], arm2=[(30, 60), (60, 70)], tilt=-6), 420, 820, 1.5) if False else ""
    b += g(shvabrin(0, 0, 1, 1, arm=[(40, 20), (96, -10)], arm2=[(-4, 66), (6, 112)], tilt=-5), 440, 830, 1.55)
    nx, ny = b_pt(440, 830, 1.55 * .94, 1, 96, -256 - 10 + 0)
    b += g(rect(-4, -44, 70, 52, "#e8dcc0", 3) + rect(-4, -44, 8, 52, "#7a3a2a") + "".join(line(10, -34 + i * 10, 56, -34 + i * 10, "#8a7a5a", 2) for i in range(4)), nx, ny, 1.0, 1, 'transform-origin="0 0"') if False else \
        f'<g transform="translate({nx:.0f} {ny:.0f}) rotate(-12)">' + rect(-6, -52, 74, 60, "#e8dcc0", 3) + rect(-6, -52, 9, 60, "#7a3a2a") + "".join(line(14, -42 + i * 11, 58, -42 + i * 11, "#8a7a5a", 2) for i in range(5)) + "</g>"
    b += g(grinyov(0, 0, 1, -1, arm=[(22, 66), (40, 30)], arm2=[(-4, 62), (14, 22)], tilt=-4), 1200, 830, 1.55) + b_blush(1200, 830, 1.55 * .98, -1)
    b += g(mironov(0, 0, 1, -1, sit=True, seat="#4a2e1c", tilt=14), 1480, 820, .0001) if False else ""
    return b


# ================================================================ 22
def p22():
    b = b_commandant_room(win_x=1060, mushrooms=True, diploma=True, sabre=False)
    b += g(b_bench(0, 0, 520, "#4a3220"), 760, 800, 1.2)
    # Ivan Ignatyich sits on the bench by the wall, a coat on his knee, needle raised
    b += g(ivan_ignatyich(0, 0, 1, 1, sit=True, arm=[(30, 80), (70, 96)], arm2=[(40, 60), (78, 60)]), 820, 806, 1.5)
    cx, cy = b_pt(820, 806, 1.5 * .88, 1, 70, -216 + 90)
    b += path(f"M{cx-20:.0f} {cy+22:.0f} L{cx+120:.0f} {cy+34:.0f} L{cx+130:.0f} {cy+86:.0f} L{cx-16:.0f} {cy+90:.0f} Z", "#566a4a") + ell(cx + 60, cy + 56, 24, 16, "#7a5a3a")
    nx, ny = b_pt(820, 806, 1.5 * .88, 1, 78, -216 + 60)
    b += line(nx, ny, nx + 30, ny - 40, "#cfd6e0", 3) + path(f"M{nx+30:.0f} {ny-40:.0f} q60 -20 40 40 T{cx+60:.0f} {cy+50:.0f}", "none", "#8a2a2a", 2)
    # Grinyov, standing at left, asking
    b += g(grinyov(0, 0, 1, 1, arm=[(30, 56), (84, 40)], arm2=[(-6, 64), (6, 110)]), 430, 840, 1.55)
    b += g(ell(0, 0, 80, 10, "#00000030"), 430, 842, 1.0)
    return b


# ================================================================ 23
def p23():
    b = b_commandant_room(night=True, win_x=1130, door=False, diploma=True, sabre=False)
    b += b_candlelit(760, 600, 700, .5)
    # old captain dozing in an armchair beside the stove
    b += b_armchair(340, 800, 1.5, 1)
    b += g(mironov(0, 0, 1, 1, sit=True, tilt=16, arm=[(20, 70), (60, 70)], arm2=[(10, 60), (50, 80)]), 330, 800, 1.35) + hat("nightcap", 330, 800, 1.35, 1, "#cfc8d8", sit=True)
    # the table with a candle and the laid-out cards
    b += table(790, 660, 440, 160, "#6a4a30") + candle(790, 664, 1.0) 
    b += "".join(f'<g transform="translate({x} {y}) rotate({r})">' + rect(-16, -22, 32, 44, "#f4efe2", 3) + circ(0, 0, 7, "#b0282a" if k % 2 else "#17121a") + "</g>" for k, (x, y, r) in enumerate(((650, 650, -8), (700, 656, 6), (860, 654, -4), (910, 648, 10), (760, 640, 3))))
    b += g(vasilisa(0, 0, 1, 1, sit=True, seat="#4a2e1c", arm=[(40, 60), (100, 70)], arm2=[(30, 70), (88, 80)]), 560, 806, 1.4)
    b += g(masha(0, 0, 1, -1, sit=True, seat="#4a2e1c", tilt=10, arm=[(20, 58), (40, 80)], arm2=[(10, 64), (30, 84)]), 1020, 806, 1.4)
    ex, ey = b_pt(1020, 806, 1.4 * .94, -1, 40, -220 + 82)
    b += embroidery_frame(ex - 22, ey + 10) if False else ""
    b += g(rect(-34, -4, 68, 44, "#efe6d2", 4) + path("M-22 10 q10 -14 20 0 q10 14 20 0", "none", "#c04050", 4), ex - 16, ey, 1.0)
    # the two young men sit apart on a bench at the right
    b += g(b_bench(0, 0, 340, "#4a3220"), 1360, 800, 1.2)
    b += g(shvabrin(0, 0, 1, -1, sit=True, arm=[(20, 60), (50, 90)]), 1470, 808, 1.3)
    b += g(grinyov(0, 0, 1, -1, sit=True, arm=[(20, 70), (40, 100)], tilt=6), 1290, 808, 1.3) if False else ""
    b += g(grinyov(0, 0, 1, 1, sit=True, arm=[(20, 70), (40, 100)], tilt=6), 1230, 808, 1.3) if False else ""
    return b


# ================================================================ 24
def p24():
    b = snow_sky("dawn") + glow(1180, 470, 560, "#ffe0a0", .55) + circ(1180, 478, 54, "#fff0c8", op(.9)) + hills_far(7, 450, ("#c8b4c8", "#b0a4bc"))
    b += snow_ground(480, 9, ("#f2eef0", "#bcc8d8"), 50)
    # the haystacks
    b += b_haystack(1340, 640, 1.0) + b_haystack(160, 600, .8) + b_haystack(900, 560, .55) + bare_tree(700, 540, 200, 3) + snowy_fir(1500, 560, 240, 2)
    b += b_snow_trail(1150, 760, 640, 5) if False else ""
    # Shvabrin comes from the right across the snow, footprints behind him
    b += b_snow_trail(1560, 1000, 735, 4)
    b += g(shvabrin(0, 0, 1, -1, arm=[(10, 70), (20, 118)], arm2=[(-6, 70), (4, 110)]), 1000, 740, 1.05) if False else ""
    b += g(shvabrin(0, 0, 1, -1, arm=[(10, 64), (22, 110)]), 1040, 750, 1.05) + hat("tricorn", 1040, 750, 1.05 * .94, -1, "#2a2a2e")
    sx, sy = b_pt(1040, 750, 1.05 * .94, -1, -14, -256 + 126)
    b += rect(sx - 4, sy - 4, 8, 8, "none") if False else f'<g transform="translate({1040-22} {750-110}) rotate(60)">' + rect(-3, -64, 6, 86, "#9aa4ae", 2) + "</g>"
    # Grinyov and Ivan Ignatyich wait in the foreground, looking right
    b += g(grinyov(0, 0, 1, 1, arm=[(10, 70), (18, 118)], arm2=[(-4, 62), (6, 108)]), 360, 850, 1.55) + hat("tricorn", 360, 850, 1.55 * .98, 1, "#2a2a2e")
    b += g(ivan_ignatyich(0, 0, 1, 1, arm=[(10, 70), (18, 116)], arm2=[(-4, 62), (6, 108)]), 590, 850, 1.55) + hat("fur", 590, 850, 1.55 * .88, 1, "#4a3a2c")
    gx, gy = b_pt(360, 850, 1.55 * .98, 1, -8, -262 + 70)
    b += f'<g transform="translate({gx-8:.0f} {gy+40:.0f}) rotate(60)">' + rect(-3, -10, 6, 96, "#9aa4ae", 2) + rect(-12, -12, 24, 6, GOLD) + "</g>" if False else ""
    b += b_snow_trail(120, 330, 880, 6) if False else ""
    b += snowfall(15, 30, .5, 0, 600)
    return b


# ================================================================ 25
def p25():
    b = b_commandant_room(night=True, win_x=1030, door=False, diploma=True, sabre=False)
    b += b_candlelit(720, 560, 600, .42)
    # Ivan Kuzmich nodding in an armchair at the right
    b += b_armchair(1380, 800, 1.5, -1)
    b += g(mironov(0, 0, 1, -1, sit=True, tilt=14, arm=[(20, 70), (60, 70)], arm2=[(10, 60), (50, 80)]), 1390, 800, 1.35) + hat("nightcap", 1390, 800, 1.35, -1, "#cfc8d8", sit=True)
    # Grinyov and Masha side by side on the bench, turned to each other
    b += g(b_bench(0, 0, 560, "#4a3220"), 660, 800, 1.2)
    b += g(grinyov(0, 0, 1, 1, sit=True, arm=[(20, 70), (50, 100)], tilt=3), 510, 806, 1.5)
    b += g(masha(0, 0, 1, -1, sit=True, tilt=6, arm=[(20, 60), (36, 96)], arm2=[(10, 70), (28, 100)]), 830, 806, 1.5)
    b += table(1090, 620, 200, 120, "#6a4a30") + candle(1090, 624, .9) if False else candle(1090, 640, 1.0) + rect(1030, 640, 120, 160, "#5a3c22", 4)
    return b


# ================================================================ 26
def p26():
    b = snow_sky("grey") + hills_far(11, 470, ("#aebccc", "#9aaabc"))
    b += snow_ground(480, 3, ("#eef3f7", "#c4d0dc"), 20)
    # far bank with trees, frozen river
    b += snowy_fir(180, 520, 260, 1) + snowy_fir(300, 520, 200, 2) + bare_tree(980, 520, 220, 5) + bare_tree(1240, 520, 260, 6)
    b += path("M0 540 C400 530 900 556 1600 536 L1600 700 C1000 716 400 690 0 706 Z", "#b6c8da") + "".join(path(f"M{x} {y} q60 -8 130 0", "none", "#ecf3f8", 4, op(.7)) for x, y in ((100, 600), (500, 640), (900, 590), (1300, 640)))
    # snowy slope on the right, descending to the river bank
    b += path("M1600 330 C1400 380 1200 480 1000 600 C900 660 840 720 800 H L1600 H Z".replace("H", str(H)), "#f1f5f8") + path("M1600 360 C1400 410 1220 500 1040 620", "none", "#c4d0dc", 6)
    b += path("M0 710 C400 700 900 720 1600 740 L1600 900 L0 900 Z", "#e4ecf3") + b_snow_trail(120, 520, 860, 2)
    # duellists, face to face
    gy, sy = 840, 840
    b += g(grinyov(0, 0, 1, 1, arm=[(46, 30), (104, 6)], arm2=[(-10, 66), (-14, 104)], tilt=0), 560, gy, 1.6)
    b += g(shvabrin(0, 0, 1, -1, arm=[(46, 30), (104, 6)], arm2=[(-10, 66), (-14, 104)], tilt=0), 980, sy, 1.6)
    gx1, gy1 = b_pt(560, gy, 1.6 * .98, 1, 104, -262 + 6)
    sx1, sy1 = b_pt(980, sy, 1.6 * .94, -1, 104, -256 + 6)
    b += line(gx1, gy1, gx1 + 150, gy1 - 18, "#cfd6e0", 6) + line(sx1, sy1, sx1 - 150, sy1 - 18, "#cfd6e0", 6)
    b += circ(gx1 + 4, gy1 + 2, 9, GOLD) + circ(sx1 - 4, sy1 + 2, 9, GOLD)
    # Savelich running down the slope, arms up
    b += g(savelich(0, 0, 1, -1, arm=[(-40, -20), (-50, -70)], arm2=[(-30, -10), (-40, -60)], tilt=-8), 1330, 560, 1.1) if False else ""
    b += g(savelich(0, 0, 1, -1, arm=[(30, -10), (50, -70)], arm2=[(20, 0), (30, -60)], tilt=-10), 1230, 640, 1.05)
    b += b_snow_trail(1500, 1280, 560, 3) if False else ""
    b += snowfall(21, 40, .5)
    return b


# ================================================================ 27
def p27():
    b = b_commandant_room(win_x=190, win_y=130, stove_x=1450, door=False, diploma=False, sabre=False, lamp_on=True)
    b += b_candlelit(900, 560, 700, .15)
    # the bed, head at the right
    bx, by, bs = 980, 760, 1.9
    b += bed(bx, by, bs, "#8a3a3a", "#ece4d2", -1)
    hx, hy = bx + 120 * bs, by - 156 * bs
    b += path(f"M{hx-120:.0f} {hy+40:.0f} C{hx-100:.0f} {hy+10:.0f} {hx+60:.0f} {hy+10:.0f} {hx+80:.0f} {hy+50:.0f} L{hx+80:.0f} {hy+80:.0f} L{hx-120:.0f} {hy+80:.0f} Z", "#f4efe2")
    b += g(head(0, 0, "#8a6238", "short"), hx - 10, hy + 16, 1.55, 1) 
    b += path(f"M{hx-70:.0f} {hy+10:.0f} q40 -50 100 -8 l0 22 q-50 -34 -100 20 Z", "#f0ece4") 
    b += path(f"M{hx-60:.0f} {hy+60:.0f} C{hx-30:.0f} {hy+30:.0f} {hx+20:.0f} {hy+60:.0f} {hx+60:.0f} {hy+120:.0f} L{hx-60:.0f} {hy+130:.0f} Z", "#f4efe2") + line(hx - 40, hy + 70, hx + 40, hy + 120, "#d8cfc0", 8)
    b += ell(hx - 16, hy - 26, 18, 8, "#f4efe2", op(.0))
    # re-draw the quilt over the body so the bed reads
    b += path(f"M{bx-60*bs:.0f} {by-70*bs:.0f} C{bx-20*bs:.0f} {by-95*bs:.0f} {bx-200*bs:.0f} {by-95*bs:.0f} {bx-330*bs:.0f} {by-72*bs:.0f} L{bx-330*bs:.0f} {by-40*bs:.0f} L{bx-60*bs:.0f} {by-40*bs:.0f} Z", "#8a3a3a") if False else ""
    # Masha at the bedside with a cup, leaning over
    b += g(masha(0, 0, 1, 1, tilt=8, arm=[(40, 60), (88, 78)], arm2=[(30, 70), (84, 86)]), hx - 340, 880, 1.5)
    cx, cy = b_pt(hx - 340, 880, 1.5 * .94, 1, 90, -252 + 78)
    b += cup(cx + 6, cy + 8, 1.3)
    # Savelich anxious, standing behind her
    b += g(savelich(0, 0, 1, 1, arm=[(10, 70), (38, 40)], arm2=[(20, 66), (50, 36)], tilt=5), 470, 840, 1.55)
    return b


# ================================================================ 28
def p28():
    b = b_commandant_room(win_x=640, win_y=110, stove_x=1380, door=False, diploma=False, sabre=False, win=True)
    b += rect(560, 460, 360, 26, "#3a2616", 4) + g(ell(0, 0, 40, 10, "#6a3a2a") + path("M-30 0 L-22 -50 L22 -50 L30 0 Z", "#8a4a32") + path("M0 -50 C-16 -90 -30 -86 -30 -110 C-10 -100 0 -104 0 -50 C0 -100 10 -104 30 -110 C30 -86 16 -90 0 -50 Z", "#4e7a3a"), 620, 460, 1.0)
    b += snowfall(3, 30, .8, 120, 400) if False else ""
    # Masha at the window, eyes lowered; Grinyov faces her and speaks
    b += g(masha(0, 0, 1, 1, tilt=14, arm=[(20, 70), (40, 90)], arm2=[(10, 70), (30, 98)]), 740, 850, 1.6)
    b += g(grinyov(0, 0, 1, -1, arm=[(30, 60), (6, 30)], arm2=[(-6, 64), (14, 108)], tilt=-2), 1130, 850, 1.6)
    return b


# ================================================================ 29
def p29():
    b = b_commandant_room(night=True, win_x=1130, door=False, diploma=False, sabre=False)
    b += b_candlelit(760, 580, 760, .5)
    b += table(850, 620, 520, 170, "#6a4a30") + candle(1010, 626, 1.0) + g(rect(-12, -40, 24, 40, "#17121a", 3) + rect(-3, -66, 6, 28, "#efe6d2"), 700, 630, 1.0)
    # Grinyov seated, reading the letter, pale
    b += g(grinyov(0, 0, 1, 1, sit=True, seat="#4a2e1c", arm=[(40, 60), (112, 40)], arm2=[(30, 70), (100, 60)], tilt=8), 560, 806, 1.5)
    px, py = b_pt(560, 806, 1.5 * .98, 1, 112, -222 + 40)
    b += f'<g transform="translate({px+10:.0f} {py-20:.0f}) rotate(-10)">' + rect(-4, -62, 82, 100, "#f1ead6", 3) + "".join(line(8, -48 + i * 12, 66 - (i % 3) * 14, -48 + i * 12, "#8a7a5a", 2) for i in range(7)) + circ(36, 32, 7, "#b0282a") + "</g>"
    b += g(ell(14, -262 * .98 - 24, 20, 14, "#f4efe2", op(.25)), 560, 806, 1.5 * 1.0) if False else ""
    # Savelich stands at the left, holding out an envelope
    b += g(savelich(0, 0, 1, 1, arm=[(36, 50), (92, 44)], arm2=[(-6, 66), (6, 112)]), 250, 830, 1.5) if False else ""
    b += g(savelich(0, 0, 1, 1, arm=[(34, 40), (96, 20)], arm2=[(-6, 66), (6, 112)], tilt=4), 1010, 830, 1.5) if False else ""
    b += g(savelich(0, 0, 1, -1, arm=[(34, 40), (96, 22)], arm2=[(-6, 66), (6, 112)], tilt=4), 1190, 850, 1.55)
    ex, ey = b_pt(1190, 850, 1.55 * .95, -1, 96, -262 * .95 + 22)
    b += f'<g transform="translate({ex:.0f} {ey:.0f}) rotate(-8)">' + rect(-52, -20, 70, 48, "#f1ead6", 3) + path("M-52 -20 L-17 8 L18 -20", "none", "#b8a888", 3) + circ(-17, 10, 6, "#b0282a") + "</g>"
    return b


# ================================================================ 30
def p30():
    b = b_commandant_room(night=True, win_x=1130, door=False, diploma=False, sabre=False)
    b += b_candlelit(720, 580, 760, .5)
    sx, sy, ss = 540, 806, 1.5
    b += table(870, 640, 560, 170, "#6a4a30") 
    b += g(savelich(0, 0, 1, 1, sit=True, seat="#4a2e1c", arm=[(40, 60), (100, 62)], arm2=[(30, 70), (86, 76)], tilt=10), sx, sy, ss)
    # spectacles and the tongue between the teeth
    k = ss * .95
    b += g(circ(20, -262 + 2, 11, "#d8e4f0", op(.35)) + circ(20, -260, 11, "none", 'stroke="#c8c8d0" stroke-width="3"') + line(-10, -262, 9, -262, "#c8c8d0", 3) + ell(28, -242, 9, 4, "#d8607a"), sx, sy, k, 1)
    b += paper_sheet(900, 628, 190, 110, 0, "#f1ead6") + g(rect(-12, -36, 24, 36, "#17121a", 3), 1050, 636, 1.0) + candle(1180, 640, 1.0)
    qx, qy = b_pt(sx, sy, k, 1, 100, -222 + 62)
    b += b_quill(qx, qy + 6, 8) if False else f'<g transform="translate({qx+6:.0f} {qy+4:.0f})">' + path("M0 0 L50 -86", "none", "#efe6d2", 4) + path("M50 -86 Q60 -126 30 -136 Q30 -106 46 -92 Z", "#efe6d2") + "</g>"
    # Grinyov stands behind, watching over his shoulder
    b += g(grinyov(0, 0, 1, -1, arm=[(10, 70), (22, 112)], arm2=[(-4, 62), (6, 108)], tilt=4), 1400, 850, 1.6)
    return b


# ================================================================ 31
def p31():
    b = b_commandant_room(win_x=380, win_y=110, stove_x=1300, door=True, diploma=False, sabre=False, win=True)
    b += rect(340, 440, 330, 24, "#3a2616", 4)
    # Masha at the window, turned away from the door (facing left, toward the glass)
    b += g(masha(0, 0, 1, -1, tilt=-8, arm=[(20, 60), (30, 90)], arm2=[(10, 70), (30, 100)]), 560, 850, 1.6) if False else ""
    b += g(masha(0, 0, 1, -1, tilt=10, arm=[(22, 62), (36, 96)], arm2=[(10, 70), (30, 100)]), 640, 850, 1.6)
    # Grinyov in the doorway, downcast, cap in his hand
    b += g(grinyov_fur(0, 0, 1, -1, arm=[(10, 70), (18, 118)], arm2=[(-6, 62), (8, 108)], tilt=14), 1450, 810, 1.35)
    b += g(circ(22, 108 - 262, 1, "none"), 1450, 810, 1.0)
    return b


PICS = {"16_road_to_fortress": p16, "17_commandants_room": p17, "18_shvabrin_visit": p18, "19_masha_dinner": p19, "20_fortress_drill": p20, "21_poem_shvabrin": p21,
        "22_ivan_ignatyich_needle": p22, "23_cards_evening": p23, "24_haystack_dawn": p24, "25_masha_bench": p25, "26_duel_river": p26, "27_wounded_bed": p27,
        "28_masha_love": p28, "29_father_letter": p29, "30_savelich_writes": p30, "31_masha_cold": p31}

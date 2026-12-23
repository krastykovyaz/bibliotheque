from artlib import *
from scenelib import *
from cast import *


# ---------------------------------------------------------------- helpers (prefix _c)
def _cpt(x, y, s, flip, lx, ly):
    """Point in figure-local coordinates -> picture coordinates (s already includes the cast multiplier)."""
    return x + flip * lx * s, y + ly * s


def _csh(x, y, s, w=60):
    return ell(x, y, w * s, 9 * s, "#00000038")


def _cdefs_stripe():
    return ('<defs><pattern id="cstripe" width="24" height="24" patternUnits="userSpaceOnUse">'
            '<rect width="24" height="24" fill="#c8a24a"/><rect width="10" height="24" fill="#6a3a2a"/><rect x="10" width="3" height="24" fill="#2a3a5a"/></pattern></defs>')


def _cknee(fn, x, y, s, flip, mult, hem, **k):
    """A kneeling man: seated figure plus a long coat hem on the ground that hides the legs."""
    skirt = path("M-38 -122 L34 -122 C70 -112 104 -80 116 -14 L116 0 L-52 0 L-60 -40 Z", hem) + path("M-52 -2 L116 -2", "none", "#00000030", 6)
    return fn(x, y, s, flip, sit=True, **k) + g(skirt, x, y, s * mult, flip)


def _csabre(x, y, s, flip, ang=-60, L=150, col="#cfd4dc"):
    a = math.radians(ang)
    ex, ey = x + flip * math.cos(a) * L * s, y + math.sin(a) * L * s
    return line(x, y, ex, ey, col, 5 * s) + circ(x, y, 6 * s, "#3a2a1e")


def _cyard(sky_kind="grey", seed=3, wall=True, isbas=True):
    b = snow_sky(sky_kind) + hills_far(seed, 470) + snow_ground(540, seed)
    if wall:
        b += log_wall(0, W, 560, 96, "#6a4e32") + rect(0, 556, W, 10, "#f4f8fa")
    if isbas:
        b += isba(1380, 600, 1.2, -1, lit=True) + isba(180, 610, 1.0, 1, lit=False)
    return b


def _croom(night=True, win=(1180, 110), icon=(740, 330), stove_x=None, door=False):
    b = planked_room(night)
    if win:
        b += window_frost(win[0], win[1], 220, 280, night)
    if icon:
        b += icon_corner(icon[0], icon[1], 1.7, True)
    if stove_x:
        b += stove(stove_x, 665, 1.4)
    if door:
        b += rect(40, 90, 250, 580, "#2a1a10") + rect(56, 106, 218, 560, "#c8d8e8") + path("M56 106 L150 126 L150 650 L56 666 Z", "#5a3c22") + glow(165, 560, 420, "#e8f0f8", .35)
        b += path("M56 660 L274 660 L330 760 L10 760 Z", "#e4ecf4", e=op(.8))
    if night:
        b += rect(0, 0, W, H, "#0c1030", e=op(.30))
    return b


# ================================================================ 32
def _cyurt(x, y, s=1.0):
    b = path("M-120 0 C-122 -90 -70 -150 0 -158 C70 -150 122 -90 120 0 Z", "#ddd2b8") + path("M-121 -30 C-120 -34 120 -34 121 -30 L120 0 L-120 0 Z", "#b9a98a")
    b += path("M-30 -150 C-20 -160 20 -160 30 -150 L30 -140 L-30 -140 Z", "#4a3a28") + line(-100, -75, 100, -75, "#a8683a", 7) + rect(-26, -80, 52, 80, "#6a2a22", 6) + rect(-20, -74, 40, 74, "#8a3a2c", 4)
    b += path("M-60 -110 q60 -26 120 0", "none", "#c04a3a", 5) + path("M8 -164 q-14 -30 10 -56 q22 -26 -4 -52", "none", "#cfd4dc", 12, op(.5))
    return _csh(x, y, s, 140) + g(b, x, y, s)


def c32():
    b = snow_sky("pale") + hills_far(31, 480) + snow_ground(530, 32, n=90)
    # distant fortress
    b += glow(1300, 520, 300, "#fff4d0", .25)
    b += g(log_wall(-190, 190, 0, 62, "#6a4e32"), 1290, 560, 1.0) + g(isba(0, 0, 1, 1, lit=True), 1250, 552, .34) + g(church(0, 0, 1), 1350, 553, .32)
    b += g(fortress_gate(0, 0, 1), 1120, 560, .3)
    # sheep / horses herd
    for i, (hx, hy, hs, fl, hc) in enumerate(((1000, 585, .22, 1, "#6a3c24"), (1060, 595, .2, -1, "#4a3020"), (900, 600, .24, 1, "#8a6a4a"), (560, 570, .2, -1, "#5a3a22"), (1430, 600, .22, 1, "#3a2a20"))):
        b += horse(hx, hy, hs, fl, hc)
    b += _cyurt(260, 640, 1.5) + _cyurt(560, 600, 1.0) + _cyurt(120, 590, .8) + _cyurt(700, 580, .65)
    # riders
    cols = ["#4a3020", "#2a2220", "#6a4028", "#3a2a22", "#7a5a3a"]
    b += horseman(900, 660, .55, -1, cols[0], "#8a5a3a") + horseman(1130, 640, .5, 1, cols[1], "#4a6a8a") + horseman(1020, 620, .42, -1, cols[2], "#7a3a2a")
    b += horseman(1430, 700, .62, -1, cols[3], "#9a7a3a") + horseman(820, 790, .95, 1, cols[4], "#3a5a6a") + horseman(1130, 840, 1.15, -1, cols[0], "#8a3a2a")
    b += g(line(0, 0, 0, -300, "#4a3a28", 5) + path("M0 -300 l50 14 l-50 20 Z", "#b02a2a"), 1250, 790, 1.0)
    b += snowfall(32, 80, .6, 0, 520, False) + tufts(33, 650, 890, 30, "#e8eef6")
    return b


# ================================================================ 33
def c33():
    b = _croom(True, win=(1180, 110), icon=(700, 300), stove_x=190)
    b += glow(780, 600, 520, "#ffc873", .45)
    b += mironov(440, 850, 1.5, 1, sit=True, seat="#4a2e1c", arm=[(40, 40), (78, 18)], arm2=[(30, 60), (50, 100)]) + specs(440, 850, 1.5, 1, hy=-257, hx=17)
    b += paper_sheet(445 + 118, 850 - 217 * 1.5 + 30, 70, 92, -6)
    b += table(780, 640, 480, 190, "#e9e2d0") + candle(700, 650, 1.3) + candle(870, 655, 1.2) + cup(620, 646, 1.0)
    b += paper_sheet(780, 640, 60, 38, 6, "#e4dcc4")
    for (fx, fn, k) in ((1080, ivan_ignatyich, {}), (1240, shvabrin, {}), (1400, grinyov, {})):
        b += _csh(fx, 858, 1.45) + fn(fx, 858, 1.45, -1, **k)
    return b


# ================================================================ 34
def c34():
    b = _cyard("grey", 34) + snowfall(34, 60, .6)
    b += _csh(560, 830, 2.4, 70) + cannon(560, 830, 2.4, 1)
    # things pulled out onto the snow
    b += path("M690 812 q30 -22 70 -6 q24 10 50 -2 l4 12 q-30 14 -60 2 q-34 -14 -62 8 Z", "#d8d0b8") + path("M700 826 q40 10 80 0 l-2 10 q-40 10 -78 0 Z", "#b8a888")
    for px, py, pr in ((830, 842, 8), (850, 850, 6), (812, 856, 7), (880, 840, 5)):
        b += circ(px, py, pr, "#8a8a90")
    b += g(ell(0, 0, 9, 6, "#efe6cf") + circ(-10, -3, 6, "#efe6cf") + circ(10, 3, 6, "#efe6cf") + circ(-7, 4, 5, "#efe6cf"), 770, 868, 1.4)
    b += ivan_ignatyich(980, 860, 1.5, -1, arm=[(42, 92), (82, 168)], arm2=[(30, 70), (58, 130)])
    b += path("M770 706 q-40 20 -20 54 q8 12 -4 24", "none", "#d8d0b8", 14)  # rag drawn out of the muzzle
    b += _csh(1220, 862, 1.5) + vasilisa(1220, 862, 1.5, -1, arm=[(10, 70), (-8, 100)], arm2=[(14, 66), (-6, 94)], wide=1.25)
    b += snowfall(35, 40, .8, 300, 900)
    return b


# ================================================================ 35
def c35():
    b = _croom(True, win=(1250, 110), icon=(900, 300), stove_x=190)
    b += glow(700, 560, 520, "#ffc873", .3) + candle(520, 660, 1.2)
    b += table(520, 660, 300, 150, "#e9e2d0") + candle(470, 650, 1.2)
    b += _csh(300, 850, 1.5) + ivan_ignatyich(300, 850, 1.5, 1) + _csh(150, 850, 1.45) + shvabrin(150, 850, 1.45, 1)
    # captain reads
    b += _csh(740, 860, 1.6) + mironov(740, 860, 1.6, 1, arm=[(34, 50), (66, 20)], arm2=[(30, 60), (60, 14)]) + specs(740, 860, 1.6, 1, hy=-292, hx=17)
    b += paper_sheet(740 + 66 * 1.6 + 30, 860 - 242 * 1.6 + 20 * 1.6 - 20, 80, 110, -4)
    # Vasilisa, indignant: fist raised
    b += _csh(1010, 860, 1.6) + vasilisa(1010, 860, 1.6, -1, arm=[(30, 40), (46, -30)], arm2=[(10, 64), (6, 96)])
    b += _csh(1230, 850, 1.5) + masha(1230, 850, 1.5, -1, tilt=3, arm=[(10, 54), (22, 84)], arm2=[(8, 56), (20, 88)])
    b += _csh(1420, 850, 1.45) + grinyov(1420, 850, 1.45, -1)
    return b


# ================================================================ 36
def c36():
    b = _croom(False, win=(660, 100), icon=(1000, 330), stove_x=None, door=True)
    b += g(planked_room()[0:0], 0, 0, 1)
    # commandant's table and the captain
    b += table(1120, 650, 320, 160, "#e9e2d0") + paper_sheet(1100, 650, 70, 44, 4, "#e4dcc4") + candle(1200, 656, 1.0)
    b += _csh(1350, 860, 1.55) + mironov(1350, 860, 1.55, -1, sit=True, seat="#4a2e1c", arm=[(34, 60), (70, 84)])
    # veterans at the door
    for vx in (130, 250):
        b += _csh(vx, 790, 1.3) + soldier(vx, 790, 1.3, 1, arm=[(10, 70), (16, 110)]) + line(vx + 40, 790, vx + 40, 790 - 400, "#4a3a2a", 5) + path(f"M{vx+40} {790-400} l8 -22 l8 22 Z", "#cfd4dc")
    # prisoner (striped robe, shackles)
    px, py, ps = 760, 860, 1.6
    b += _cdefs_stripe() + _csh(px, py, ps) + bashkir(px, py, ps, 1, coat="url(#cstripe)", arm=[(26, 64), (54, 92)], arm2=[(20, 70), (48, 98)])
    hx1, hy1 = _cpt(px, py, ps * .96, 1, 51, -262 + 95)
    b += ell(hx1, hy1, 22, 14, "none", 'stroke="#2a2a2e" stroke-width="7"') + path(f"M{hx1:.0f} {hy1+12:.0f} q-20 40 -40 74", "none", "#3a3a40", 4)
    b += ell(px - 20 * ps, py - 6 * ps, 30, 12, "none", 'stroke="#2a2a2e" stroke-width="7"') + ell(px + 40 * ps, py - 6 * ps, 30, 12, "none", 'stroke="#2a2a2e" stroke-width="7"')
    b += path(f"M{px-6*ps:.0f} {py-6*ps:.0f} q{12*ps:.0f} 14 {26*ps:.0f} 0", "none", "#3a3a40", 4)
    # interpreter
    b += _csh(540, 860, 1.55) + yulai(540, 860, 1.55, 1, arm=[(40, 50), (70, 40)])
    return b


# ================================================================ 37
def c37():
    b = _croom(True, win=(1220, 110), icon=(820, 300), stove_x=None, door=True)
    b += glow(900, 560, 500, "#ffc873", .3)
    b += table(900, 650, 340, 150, "#e9e2d0") + candle(860, 652, 1.2) + cup(980, 652, 1.0)
    b += _csh(390, 870, 1.65) + vasilisa(390, 870, 1.65, 1, arm=[(30, -30), (46, -100)], arm2=[(30, -10), (60, -70)], tilt=-4)
    # breath puffs
    b += circ(300, 470, 10, "#ffffff", op(.5)) + circ(280, 480, 7, "#ffffff", op(.4))
    # officers starting up
    b += _csh(700, 850, 1.5) + mironov(700, 850, 1.5, -1, arm=[(24, 20), (46, -40)], arm2=[(16, 60), (28, 100)], tall=1.0)
    b += _csh(1180, 850, 1.45) + grinyov(1180, 850, 1.45, -1, arm=[(20, 30), (44, -30)])
    b += _csh(1340, 850, 1.45) + shvabrin(1340, 850, 1.45, -1, arm=[(18, 50), (36, 80)])
    b += _csh(1470, 860, 1.4) + ivan_ignatyich(1470, 860, 1.4, -1, arm=[(18, 50), (30, 90)])
    return b


# ================================================================ 38
def c38():
    b = _croom(True, win=(1210, 110), icon=(700, 310), stove_x=190)
    b += glow(800, 520, 560, "#ffc873", .28) + candle(620, 640, 1.2)
    b += table(620, 640, 280, 140, "#e9e2d0") + candle(580, 636, 1.2)
    b += _csh(420, 860, 1.6) + mironov(420, 860, 1.6, 1, arm=[(34, 60), (70, 40)]) + _csh(780, 860, 1.6) + vasilisa(780, 860, 1.6, -1, arm=[(30, 50), (60, 60)], arm2=[(10, 70), (8, 100)])
    # Masha with a bundle
    mx, my, ms = 1080, 860, 1.65
    b += _csh(mx, my, ms) + masha(mx, my, ms, -1, tilt=6, arm=[(18, 40), (28, -6)], arm2=[(6, 62), (16, 108)])
    bx, by = _cpt(mx, my, ms * .94, -1, 16, -252 + 108)
    b += g(path("M-44 0 C-60 -50 -14 -86 22 -70 C58 -60 56 -10 36 0 Z", "#cfc4a8") + path("M-20 -66 q20 -16 40 0", "none", "#a89878", 6) + line(-44, -34, 40, -34, "#a8484a", 6), bx, by + 40, ms * .7)
    b += _csh(1370, 850, 1.5) + grinyov(1370, 850, 1.5, -1, arm=[(10, 60), (20, 100)])
    return b


# ================================================================ 39
def c39():
    b = snow_sky("dawn") + glow(520, 560, 700, "#ffd8a0", .5) + hills_far(39, 470, ("#d8c0c0", "#b8a8b8")) + snow_ground(540, 39, ("#f2eaf0", "#c8c4d8"), 70)
    # the earth rampart at the right with a palisade, a street of cottages at the left
    b += path("M880 560 C1000 520 1300 500 1600 520 L1600 700 L840 700 Z", "#e8eef4") + g(log_wall(0, 700, 0, 70, "#6a4e32"), 900, 560, .0) if False else ""
    b += path("M900 600 C1000 500 1300 470 1600 490 L1600 720 L820 720 Z", "#eef2f8") + path("M900 600 C1000 500 1300 470 1600 490", "none", "#c0c8dc", 6)
    b += log_wall(960, 1600, 500, 74, "#6a4e32")
    b += isba(180, 640, 1.25, 1, lit=True) + isba(520, 600, 1.0, -1, lit=False) + g(church(0, 0, 1), 760, 560, .55)
    b += _csh(1280, 548, 1.0) + ivan_ignatyich(1280, 548, 1.0, -1, arm=[(34, -30), (60, -90)], arm2=[(10, 60), (14, 100)])
    # Grinyov running
    gx, gy, gs = 640, 850, 1.75
    b += path("M300 860 q120 -14 240 -6 M360 884 q120 -10 200 0", "none", "#aab4cc", 5, op(.6))
    b += _csh(gx, gy, gs) + f'<g transform="rotate(7 {gx} {gy})">' + grinyov(gx, gy, gs, 1, arm=[(20, 40), (52, 20)], arm2=[(-28, 40), (-50, 70)]) + "</g>"
    b += snowfall(39, 40, .6, 0, 900, False)
    return b


# ================================================================ 40
def c40():
    b = snow_sky("grey") + hills_far(40, 470) + snow_ground(500, 41, n=40)
    # the gathering crowd of mounted men on the steppe (right)
    r = R(44)
    for i in range(26):
        hx, hy = r.uniform(840, 1500), r.uniform(500, 590)
        b += horseman(hx, hy, r.uniform(.26, .4), r.choice((1, -1)), r.choice(["#4a3020", "#2a2220", "#6a4028", "#3a2a22", "#7a5a3a"]), r.choice(["#8a5a3a", "#4a6a8a", "#7a3a2a", "#9a7a3a", "#3a5a6a"]))
    b += g(line(0, 0, 0, -320, "#4a3a28", 5) + path("M0 -320 l50 12 l-50 22 Z", "#b02a2a"), 1180, 580, 1.0) + g(line(0, 0, 0, -280, "#4a3a28", 5) + path("M0 -280 l-40 10 l40 20 Z", "#222"), 1000, 560, 1.0)
    # the rampart and palisade
    b += path("M0 700 C400 640 900 650 1600 620 L1600 900 L0 900 Z", "#e8eef4") + path("M0 700 C400 640 900 650 1600 620", "none", "#b8c4d8", 6)
    b += log_wall(0, 1600, 690, 88, "#6a4e32") + rect(0, 686, W, 8, "#f4f8fa")
    b += rect(0, 700, W, 200, "#dfe6ee") + snow_ground(716, 5, ("#e6ecf4", "#c4d0dc"), 30)
    b += _csh(1300, 850, 2.0, 80) + cannon(1300, 850, 2.1, 1) + g(rect(0, 0, 10, 60, "#3a2a1e") + circ(5, -4, 9, "#ff9a30"), 1230, 800, 1.0) if False else ""
    b += _csh(1330, 850, 2.1, 80) + cannon(1330, 850, 2.1, 1)
    b += path("M1250 826 q-36 -2 -60 20", "none", "#3a2a1e", 6) + circ(1186, 848, 6, "#ff9a30") + glow(1186, 848, 40, "#ff9a30", .6)
    b += _csh(300, 860, 1.65) + ivan_ignatyich(300, 860, 1.65, 1, arm=[(24, 40), (64, 20)])
    b += _csh(600, 870, 1.7) + mironov(600, 870, 1.7, 1, arm=[(34, 40), (80, 4)])
    b += _csh(900, 865, 1.7) + grinyov(900, 865, 1.7, 1, arm=[(20, 50), (30, 94)])
    b += snowfall(40, 60, .6)
    return b


# ================================================================ 41
def c41():
    b = _croom(True, win=(220, 110), icon=(1050, 300), stove_x=None)
    b += glow(1050, 380, 480, "#ffb050", .35) + rug(800, 840, 640, "#6e2a2c")
    b += _csh(1000, 870, 1.65) + mironov(1000, 870, 1.65, -1, arm=[(30, 50), (64, -10)], arm2=[(24, 56), (60, -4)])
    ix, iy = _cpt(1000, 870, 1.65, -1, 62, -217 - 8 + 0)
    ix, iy = 1000 - 62 * 1.65, 870 - 262 * 1.65 + 60 * 1.65 - 30
    b += g(rect(-26, -40, 52, 78, "#6a4a2c", 4) + rect(-20, -34, 40, 66, "#d8b858") + circ(0, -14, 12, "#e4b896") + path("M-16 6 Q0 -4 16 6 L16 30 L-16 30 Z", "#8a2a2a") + circ(0, -14, 20, "none", f'stroke="{GOLD}" stroke-width="3"'), ix, iy, 1.3)
    b += _csh(660, 870, 1.5) + masha(660, 870, 1.6, 1, sit=True, tilt=8, arm=[(20, 40), (40, 76)], arm2=[(12, 56), (24, 92)])
    b += _csh(1300, 860, 1.6) + vasilisa(1300, 860, 1.6, -1, tilt=4, arm=[(12, 40), (22, -8)], arm2=[(8, 60), (14, 96)])
    b += circ(1262, 492, 4, "#8ac8f0", op(.8)) + circ(1258, 520, 4, "#8ac8f0", op(.7))
    return b


# ================================================================ 42
def c42():
    b = snow_sky("storm") + hills_far(42, 470, ("#aab4c0", "#98a4b4")) + snow_ground(520, 42, n=40)
    b += log_wall(0, 620, 560, 100, "#6a4e32") + log_wall(1300, 1600, 560, 100, "#6a4e32")
    b += _csh(900, 640, 1.9, 160) + g(fortress_gate(0, 0, 1), 900, 640, 1.9)
    b += flag(1000, 330, .0) if False else ""
    b += g(line(0, 0, 0, -300, "#4a3a28", 6) + path("M0 -300 C60 -320 100 -270 150 -290 L150 -230 C100 -210 60 -260 0 -240 Z", "#b02a2a"), 760, 570, 1.0)
    # rebels pouring through the gate
    b += horseman(920, 720, .9, -1, "#3a2a22", "#8a2a2a") + horseman(1060, 780, 1.05, -1, "#5a3a22", "#2a4a7a") + horseman(780, 700, .78, -1, "#2a2220", "#9a7a3a")
    for (cx, cy, cs, fl) in ((1100, 860, 1.5, -1), (1300, 840, 1.5, -1), (700, 800, 1.4, -1)):
        b += _csh(cx, cy, cs) + cossack(cx, cy, cs, fl, arm=[(30, -30), (56, -90)], arm2=[(20, 50), (30, 90)])
        hx, hy = _cpt(cx, cy, cs, fl, 56, -262 - 90 + 0)
        hx, hy = cx + fl * 56 * cs, cy + (-262 + (-90)) * cs * 1.0 + 0
        b += _csabre(cx + fl * 56 * cs, cy + (-262 - 90 + 262 - 262 + 262) * cs * 0 + (cy - cy) + (-352) * cs + 0, cs, fl, -70, 120)
    # defenders falling back
    b += _csh(300, 850, 1.6) + soldier(300, 850, 1.6, 1, arm=[(20, 50), (40, 90)], tilt=-3) + _csh(180, 840, 1.5) + ivan_ignatyich(180, 840, 1.5, 1, arm=[(18, 50), (30, 90)])
    b += _csh(470, 870, 1.7) + mironov(470, 870, 1.7, 1, arm=[(34, 20), (56, -30)])
    b += cannon(110, 700, 1.4, -1)
    # smoke and snow
    for sx, sy, sr in ((620, 560, 120), (700, 480, 150), (820, 430, 110), (500, 640, 100), (1180, 520, 120), (260, 540, 90)):
        b += ell(sx, sy, sr, sr * .6, "#d0d4da", op(.45)) + ell(sx + 40, sy - 30, sr * .8, sr * .5, "#e6e8ec", op(.4))
    b += snowfall(42, 90, .7) + blizzard(42, 24)
    return b


# ================================================================ porch (43, 45)
def _cporch(x, y):
    """The commandant's cottage with a porch: platform at floor y; seen frontally; x = centre of the porch."""
    b = rect(x - 330, y - 360, 660, 360, "#8a6a44") + "".join(line(x - 330, y - 360 + k * 40, x + 330, y - 360 + k * 40, "#5a4228", 3) for k in range(1, 9))
    b += path(f"M{x-380} {y-350} L{x-300} {y-470} L{x+300} {y-470} L{x+380} {y-350} Z", "#a88a50") + path(f"M{x-376} {y-354} L{x-298} {y-466} L{x+298} {y-466} L{x+376} {y-354} L{x+300} {y-358} L{x} {y-440} L{x-300} {y-358} Z", "#f0f6f8")
    b += rect(x + 170, y - 260, 100, 110, "#ffd28a") + rect(x + 164, y - 266, 112, 8, "#5a4228") + line(x + 220, y - 260, x + 220, y - 150, "#5a4228", 5)
    b += rect(x - 270, y - 260, 100, 110, "#3a4048") + rect(x - 276, y - 266, 112, 8, "#5a4228")
    b += rect(x - 120, y - 330, 240, 330, "#4a3220") + rect(x - 100, y - 310, 200, 300, "#2a1c12")
    b += rect(x - 250, y - 14, 500, 14, "#5a4228") + rect(x - 220, y - 30, 440, 18, "#7a5a38") + rect(x - 190, y - 46, 380, 18, "#8a6a44")
    b += rect(x - 262, y - 330, 20, 330, "#5a3c22") + rect(x + 242, y - 330, 20, 330, "#5a3c22") + rect(x - 276, y - 346, 552, 22, "#5a3c22")
    return b


def c43():
    b = snow_sky("grey") + hills_far(43, 470) + snow_ground(560, 43, n=50)
    b += g(gallows(0, 0, 1), 250, 660, 1.2) + g(gallows(0, 0, 1), 420, 640, .8)
    b += isba(1460, 640, 1.0, -1, lit=False) + snowy_fir(80, 760, 340, 3) + snowy_fir(1530, 560, 260, 5)
    b += _cporch(800, 700)
    # Pugachev in an armchair on the porch
    b += _csh(800, 690, 1.7, 90) + pugachev(800, 690, 1.7, -1, sit=True, seat="#7a3a2a", arm=[(40, 60), (74, 50)], arm2=[(30, 70), (60, 104)])
    b += hat("kolpak", 800, 690, 1.7 * 1.04, -1, "#2a2a2e", sit=True)
    # Cossacks around
    for cx, cy, fl, cs in ((440, 860, 1, 1.6), (590, 840, 1, 1.5), (1150, 860, -1, 1.6), (1300, 840, -1, 1.5)):
        b += _csh(cx, cy, cs) + cossack(cx, cy, cs, fl, arm=[(12, 60), (18, 100)])
    b += cossack(300, 800, 1.5, 1, arm=[(30, 40), (40, 20)])
    b += snowfall(43, 50, .6)
    return b


# ================================================================ 44
def c44():
    b = snow_sky("grey") + hills_far(44, 470) + snow_ground(560, 44, n=50)
    b += isba(1480, 640, 1.0, -1, lit=False) + snowy_fir(60, 620, 300, 2)
    b += g(gallows(0, 0, 1), 1260, 800, 1.7)
    # Pugachev seated at left, Shvabrin whispering behind
    px, py, ps = 400, 800, 1.6
    b += _csh(px, py, ps, 90) + pugachev(px, py, ps, 1, sit=True, seat="#7a3a2a", arm=[(40, 60), (74, 50)], arm2=[(30, 70), (60, 104)]) + hat("kolpak", px, py, ps * 1.04, 1, "#2a2a2e", sit=True)
    b += _csh(250, 810, 1.5) + shvabrin(250, 810, 1.5, 1, tilt=10, arm=[(14, 60), (22, 100)])
    b += _csh(60, 800, 1.4) + cossack(60, 800, 1.4, 1)
    # Savelich kneeling, pleading
    sx, sy = 840, 850
    b += _csh(sx, sy, 1.7, 80) + _cknee(savelich, sx, sy, 1.7, -1, .95, "#6a4a34", arm=[(40, 50), (74, 20)], arm2=[(30, 60), (64, 36)], tilt=-4)
    # Grinyov by the gallows
    gx, gy = 1130, 850
    b += _csh(gx, gy, 1.65) + grinyov(gx, gy, 1.65, -1, arm=[(8, 60), (14, 100)], arm2=[(4, 60), (8, 100)])
    b += _csh(1000, 780, 1.5) + cossack(1000, 780, 1.5, 1, arm=[(10, 60), (14, 100)])
    b += _csh(1420, 790, 1.5) + cossack(1420, 790, 1.5, -1, arm=[(10, 60), (14, 100)])
    b += snowfall(44, 50, .6)
    return b


# ================================================================ 45
def c45():
    b = snow_sky("pale") + hills_far(45, 470) + snow_ground(560, 45, n=50)
    b += g(church(0, 0, 1), 160, 600, .9) + isba(560, 600, .9, 1, lit=False) + snowy_fir(1560, 620, 280, 3)
    b += _cporch(1220, 640)
    px, py, ps = 1220, 630, 1.55
    b += _csh(px, py, ps, 90) + pugachev(px, py, ps, -1, sit=True, seat="#7a3a2a", arm=[(40, 60), (74, 50)], arm2=[(30, 70), (60, 104)]) + hat("kolpak", px, py, ps * 1.04, -1, "#2a2a2e", sit=True)
    b += cossack(1020, 830, 1.5, -1, arm=[(12, 60), (18, 100)]) + cossack(1420, 830, 1.5, -1, arm=[(12, 60), (18, 100)])
    # the priest with the cross, the first townsman kneeling to kiss it
    b += _csh(820, 860, 1.7) + gerasim(820, 860, 1.7, -1, arm=[(34, 40), (60, -20)], arm2=[(20, 60), (26, 100)])
    cx_, cy_ = 820 - 60 * 1.7 * .98, 860 - 262 * 1.7 * .98 - 20 * 1.7 * .98
    b += rect(cx_ - 4, cy_ - 36, 8, 62, GOLD) + rect(cx_ - 18, cy_ - 22, 36, 8, GOLD)
    b += _cknee(peasant, 600, 860, 1.6, 1, 1.0, "#7a6a54", tilt=6, arm=[(20, 50), (36, 90)], arm2=[(10, 60), (20, 100)])
    # the queue of townsfolk
    q = ((340, 850, 1.5, peasant, {"arm": [(10, 60), (14, 100)]}), (180, 835, 1.45, soldier, {}), (60, 820, 1.4, akulina, {}), (470, 790, 1.2, clerk, {}), (270, 780, 1.1, palashka, {}))
    for (qx, qy, qs, fn, kk) in q[3:] + q[:3]:
        b += _csh(qx, qy, qs) + fn(qx, qy, qs, 1, **kk)
    b += snowfall(45, 50, .6)
    return b


PICS = {"32_steppe_peoples": c32, "33_secret_letter": c33, "34_cannon_cleaning": c34, "35_proclamation": c35, "36_bashkir_prisoner": c36,
        "37_vasilisa_news": c37, "38_masha_must_go": c38, "39_sleepless_dawn": c39, "40_rampart_defence": c40, "41_masha_blessing": c41,
        "42_assault_gate": c42, "43_pugachev_porch": c43, "44_savelich_pleads": c44, "45_oath_cross": c45}

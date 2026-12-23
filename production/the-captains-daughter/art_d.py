from artlib import *
from scenelib import *
from cast import *


# ---------------------------------------------------------------- private helpers (prefix d_)
def d_hp(x, y, s, flip, dx, dy, sh=-262):
    """World position of a hand given as arm=(dx, dy) of a figure at (x, y) with scale s."""
    return x + flip * s * dx, y + s * (sh + dy)


def d_pipe(hx, hy, flip=1, s=1.0):
    return (line(hx, hy, hx + flip * 46 * s, hy - 16 * s, "#3a2a1e", 6 * s) + ell(hx + flip * 54 * s, hy - 24 * s, 13 * s, 15 * s, "#f0ead8")
            + ell(hx + flip * 54 * s, hy - 36 * s, 11 * s, 4 * s, "#8a7a5a")
            + path(f"M{hx+flip*54*s:.0f} {hy-48*s:.0f} q{flip*14*s:.0f} {-20*s:.0f} 0 {-40*s:.0f} q{-flip*14*s:.0f} {-18*s:.0f} {flip*6*s:.0f} {-36*s:.0f}", "none", "#e8e4e0", 5, op(.5)))


def d_shadow(x, y, rx, o=.28):
    return ell(x, y, rx, rx * .12, "#1a2038", op(o))


def d_hut(night=False, seed=2, wx=1040, stove_x=230):
    b = planked_room(night, seed)
    b += window_frost(wx, 120, 300, 300, night) + snow_cap(wx - 12, 108, 324, 14)
    b += stove(stove_x, 660, 1.35) + icon_corner(wx - 150, 250, 1.1)
    b += rect(0, 640, W, 16, "#00000040") + glow(stove_x, 560, 420, "#ff9a30", .22)
    return b


def d_window_dusk(x, y, w, h, with_gallows=True):
    b = rect(x - 14, y - 14, w + 28, h + 28, "#3a2616", 4) + vgrad(x, y, w, h, "#4a5078", "#d0907a", "#f2d09a")
    b += rect(x, y + h * .78, w, h * .22, "#c8d0e0")
    if with_gallows:
        b += gallows(x + w * .5, y + h * .84, .62)
    b += line(x + w / 2, y, x + w / 2, y + h, "#3a2616", 9) + line(x, y + h * .5, x + w, y + h * .5, "#3a2616", 9) + rect(x - 24, y + h + 12, w + 48, 16, "#4a3220")
    return b


def d_rider(x, y, s=1.0, flip=1, col="#4a3020", who=cossack, coat="#2a4a7a", hatk="kolpak", hcol="#2a2a2e", lance=False, arm=None):
    kw = {}
    if who is not pugachev:
        kw["coat"] = coat
    f = who(14, -118, .9, 1, sit=True, arm=arm or [(30, 40), (70, 30)], **kw) if who not in (cossack,) else hussar(14, -118, .9, 1, sit=True, arm=arm or [(30, 40), (70, 30)], coat=coat)
    k = 1.04 if who is pugachev else 1.0
    b = horse(0, 0, 1, 1, col) + f + hat(hatk, 14, -118, .9 * k * (1.02 if who is hussar else 1), 1, hcol, sit=True)
    if lance:
        b += line(60, -150, 230, -330, "#5a4028", 6) + path("M230 -330 l12 -22 l8 24 Z", "#b8c0c8")
    return g(b, x, y, s, flip)


def d_crowd(x0, x1, y, seed, n, sc=(.8, 1.0), kinds=("peasant", "cossack")):
    r = R(seed)
    out = ""
    for i in range(n):
        x = x0 + (x1 - x0) * i / max(1, n - 1) + r.uniform(-20, 20)
        s = r.uniform(*sc)
        yy = y + r.uniform(-14, 14)
        fl = r.choice([1, -1])
        if r.random() < .6:
            out += cossack(x, yy, s * 1.3, fl)
        else:
            out += peasant(x, yy, s * 1.3, fl, coat=r.choice(["#7a6a54", "#5a4a3a", "#8a7a64"])) + hat("fur", x, yy, s * 1.3, fl, "#4a3a2c")
    return out


def d_square(sky_kind="dusk", lit_n=1, gal_x=1250, gal_s=1.3, night=False, seed=3):
    b = snow_sky(sky_kind) + hills_far(seed, 500) + snow_ground(540, seed + 4, ("#d8dcec", "#8a96b8") if sky_kind == "dusk" else ("#e8eef4", "#c4d0dc"))
    b += log_wall(0, 1600, 580, 110, "#5a4430") + rect(0, 580, W, 14, "#e6ecf2")
    b += isba(200, 660, 1.1, 1, lit_n > 0) + isba(520, 640, .85, -1, False) + isba(1420, 660, 1.15, -1, lit_n > 1) + church(900, 640, .9)
    b += gallows(gal_x, 670, gal_s)
    return b


# ---------------------------------------------------------------- 46
def d46():
    b = d_square("dusk", 1, 1180, 1.4)
    b += rect(0, 0, W, H, "#2a2a5a", op(.16))
    b += "".join(ell(300 + k * 70, 760 + (k % 2) * 16, 14, 5, "#8a96b8", op(.6)) for k in range(6))
    b += d_shadow(640, 836, 150) + grinyov(640, 830, 1.8, 1, arm=[(6, 70), (10, 122)], tilt=5)
    b += snowfall(46, 70, .6)
    return b


# ---------------------------------------------------------------- 47
def d47():
    b = d_hut(False, 2, 640, 230)
    b += rect(1280, 90, 400, 590, "#6a4a2c") + "".join(line(1280, 90 + k * 60, 1600, 90 + k * 60, "#4a3220", 3) for k in range(10))
    b += path("M1330 100 L1500 100 L1470 650 L1350 650 Z", "#0e0a08") + path("M1330 100 L1420 100 C1400 300 1450 500 1390 650 L1330 650 Z", "#9a5a4a")
    b += g(table(0, 0, 360, 150, "#e9e2d0"), 1000, 620, 1) + samovar(1000, 616, .9) + cup(1100, 620, .8)
    b += glow(1000, 480, 360, "#ffc873", .3)
    b += akulina(430, 840, 1.6, 1, arm=[(30, 50), (80, 10)]) + grinyov(790, 840, 1.6, -1, arm=[(10, 70), (16, 120)])
    return b


# ---------------------------------------------------------------- 48
def d48():
    b = snow_sky("grey") + hills_far(8, 480) + snow_ground(520, 9)
    b += isba(180, 640, 1.3, 1, False) + isba(1450, 600, 1.1, -1, True) + isba(620, 570, .8, 1, False)
    b += "".join(bare_tree(x, 600, 300, seed=x) for x in (900,))
    b += path("M600 900 L1100 900 L900 600 L860 600 Z", "#ffffff", e=op(.25))
    # Pugachev passing with his Cossacks (behind, on the right)
    b += cossack(1180, 700, 1.15, -1) + cossack(1330, 706, 1.15, -1) + cossack(1480, 712, 1.2, -1)
    b += pugachev(1030, 740, 1.5, -1, arm=[(18, 50), (50, 40)]) + hat("fur", 1030, 740, 1.5 * 1.04, -1, "#2a2a2e")
    b += savelich(640, 850, 1.7, -1, arm=[(30, 40), (46, -20)]) + grinyov(320, 850, 1.7, 1, arm=[(10, 70), (14, 120)], tilt=-3)
    b += snowfall(48, 60, .6)
    return b


# ---------------------------------------------------------------- 49
def d49():
    b = d_hut(False, 3, 0, 1480)
    b = planked_room(False, 3) + d_window_dusk(110, 130, 300, 300) + stove(1480, 660, 1.35) + icon_corner(1010, 250, 1.1) + rect(0, 640, W, 16, "#00000040")
    b += glow(800, 470, 700, "#ffc873", .28)
    b += beloborodov(470, 750, 1.45, 1, sit=True, seat="#4a3220") + cossack(660, 750, 1.45, 1, sit=True, seat="#4a3220")
    b += cossack(1340, 750, 1.45, -1, sit=True, seat="#4a3220") + khlopusha(1150, 750, 1.45, -1, sit=True, seat="#4a3220")
    hx, hy = d_hp(880, 750, 1.45 * 1.04, 1, 70, -10, -222)
    b += pugachev(880, 750, 1.45, 1, sit=True, seat="#4a3220", arm=[(30, 20), (70, -10)]) + cup(hx, hy + 10, 1.0)
    b += g(table(0, 0, 1100, 170, "#e9e2d0"), 800, 612, 1)
    for x in (480, 880, 1120):
        b += cup(x, 622, .9)
    b += "".join(rect(x - 12, 560, 24, 60, "#cfe0d0", 5) + rect(x - 5, 540, 10, 24, "#cfe0d0") for x in (720, 1000)) + plate(800, 640, "#b8602c", .8) + plate(560, 640, "#c89048", .7)
    b += candle(940, 626, 1.0) + candle(650, 628, .9)
    return b


# ---------------------------------------------------------------- 50
def d50():
    b = d_hut(True, 4, 1030, 230)
    b = planked_room(True, 4) + window_frost(1100, 120, 300, 300, True) + stove(230, 660, 1.35) + icon_corner(700, 200, 1.1) + rect(0, 0, W, H, "#10102a", op(.25))
    b += glow(800, 520, 650, "#ffc873", .45)
    hx, hy = d_hp(480, 800, 1.7 * 1.04, 1, 36, -4, -222)
    b += pugachev(480, 800, 1.7, 1, sit=True, seat="#4a3220", arm=[(34, 56), (30, -4)])
    b += grinyov(1130, 800, 1.7, -1, sit=True, seat="#4a3220", arm=[(14, 66), (30, 96)])
    b += g(table(0, 0, 520, 170, "#e9e2d0"), 800, 640, 1) + candle(800, 646, 1.4)
    b += cup(690, 650, .9) + cup(920, 650, .9) + paper_sheet(880, 640, 70, 40, 6)
    return b


# ---------------------------------------------------------------- 51
def d51():
    b = snow_sky("night") + moon(1180, 170, 66)
    b += hills_far(5, 500, ("#3a4a78", "#2a3866")) + snow_ground(540, 12, ("#8a9cc4", "#3a4a78"))
    b += log_wall(0, 1600, 580, 100, "#2a2230") + rect(0, 580, W, 12, "#9aaace")
    b += isba(210, 650, 1.2, 1, True) + isba(1400, 650, 1.0, -1, False) + isba(620, 610, .8, 1, False) + church(900, 630, .8)
    b += rect(0, 540, W, 380, "#0a1030", op(.2))
    b += gallows(1120, 700, 1.9)
    b += "".join(ell(300 + k * 75, 800 + (k % 2) * 14, 16, 5, "#2a3866", op(.8)) for k in range(5))
    b += d_shadow(640, 846, 150, .35) + grinyov(640, 840, 1.8, 1, arm=[(20, 60), (50, 106)], arm2=[(-14, 64), (-24, 116)])
    b += "".join(circ(x, y, 2, "#ffffff", op(".8")) for x, y in ((100, 700), (320, 800), (780, 690), (990, 830), (1450, 760), (1520, 840)))
    return b


# ---------------------------------------------------------------- 52
def d52():
    b = snow_sky("grey") + hills_far(6, 470) + snow_ground(520, 14)
    b += log_wall(0, 1600, 560, 100, "#7a5a3a") + rect(0, 560, W, 12, "#f0f4f8")
    b += isba(1440, 600, 1.0, -1, False) + gallows(250, 620, 1.7)
    b += d_crowd(380, 1550, 700, 5, 9, (.8, 1.0))
    b += d_rider(520, 760, 1.0, 1, "#3a2a20", hussar, "#2a4a7a", "kolpak", "#2a2a2e", True) + d_rider(1480, 770, .95, -1, "#6a5a4a", hussar, "#2a4a7a", "kolpak", "#2a2a2e", True)
    b += d_rider(1000, 860, 1.65, -1, "#5a3a24", pugachev, hatk="fur", hcol="#2a2a2e", arm=[(30, 40), (70, 20)])
    px, py = d_hp(560, 850, 1.7 * .95, 1, 64, -26)
    b += savelich(560, 850, 1.7, 1, arm=[(30, 20), (70, -20)]) + paper_sheet(px + 8, py - 20, 56, 76, -8)
    b += snowfall(52, 50, .5)
    return b


# ---------------------------------------------------------------- 53
def d53():
    b = snow_sky("pale") + hills_far(9, 480) + snow_ground(530, 15)
    b += isba(260, 640, 1.5, 1, False) + path("M120 590 L260 520 L400 590", "none", "#5a4228", 8) + isba(1400, 620, 1.2, -1, False) + bare_tree(760, 600, 330, seed=7)
    b += d_crowd(900, 1560, 700, 21, 6, (.8, 1.0))
    b += d_rider(1160, 870, 1.65, -1, "#5a3a24", pugachev, hatk="fur", hcol="#2a2a2e", arm=[(24, 50), (56, 36)])
    b += cossack(380, 850, 1.65, 1, arm=[(30, 30), (66, -20)]) + paper_sheet(*(lambda p: (p[0] + 4, p[1] - 28))(d_hp(380, 850, 1.65, 1, 66, -20)), 60, 120, -4)
    b += savelich(760, 850, 1.7, 1, arm=[(30, 60), (22, 30)], arm2=[(14, 50), (20, 22)])
    return b


# ---------------------------------------------------------------- 54
def d54():
    b = planked_room(False, 5) + window_frost(120, 130, 300, 300, False) + snow_cap(108, 118, 324, 14) + rect(0, 640, W, 16, "#00000040")
    b += stove(1470, 660, 1.35) + icon_corner(640, 240, 1.1)
    b += rect(1000, 300, 12, 360, "#4a3220") + path("M1010 310 L1260 310 L1260 640 L1010 640 Z", "#9a5a4a", e=op(.9))
    b += bed(1250, 760, 1.15, "#6a2c34") + ell(1250 - 120 * 1.15, 760 - 154 * 1.15, 32, 20, "#b8905a")
    b += path("M1010 310 L1090 310 C1070 420 1100 560 1050 640 L1010 640 Z", "#7a4034")
    b += glow(760, 480, 600, "#ffc873", .25)
    b += akulina(440, 850, 1.7, 1, arm=[(20, 60), (76, 20)], arm2=[(-6, 56), (12, 100)]) + grinyov(800, 850, 1.7, -1, arm=[(14, 66), (30, 100)])
    return b


# ---------------------------------------------------------------- 55
def d55():
    b = snow_sky("pale") + hills_far(10, 480) + snow_ground(520, 16)
    b += log_wall(0, 1600, 570, 100, "#7a5a3a") + rect(0, 570, W, 12, "#f0f4f8") + isba(1450, 640, 1.2, -1, False) + fortress_gate(180, 650, 1.0)
    cx, cy = d_hp(560, 850, 1.65, -1, 90, 0)
    b += grinyov(290, 850, 1.65, 1, arm=[(40, 50), (100, 10)])
    b += horse(920, 850, 1.3, -1, "#6a3c24") + path("M-120 -250 Q-180 -210 -170 -150 L-120 -170 Z", "#a8281c", e=f'transform="translate(920 850) scale(-1.3 1.3)"')
    b += cossack(570, 850, 1.65, -1, arm=[(40, 50), (100, 20)], arm2=[(40, 60), (110, 10)])
    # fur coat held out
    fx, fy = cx, cy
    b += path(f"M{fx-30} {fy-10} C{fx-60} {fy+80} {fx-70} {fy+200} {fx-50} {fy+250} L{fx+76} {fy+250} C{fx+96} {fy+180} {fx+70} {fy+70} {fx+50} {fy-10} Z", "#7a5030")
    b += path(f"M{fx-30} {fy-10} Q{fx+10} {fy+10} {fx+50} {fy-10}", "none", "#f0e8d8", 14) + path(f"M{fx-50} {fy+250} L{fx+76} {fy+250}", "none", "#f0e8d8", 12)
    b += sledge(1440, 830, .8, 1, "#7a3a2a")
    b += savelich(1250, 850, 1.55, 1, tilt=8, arm=[(30, 40), (56, 30)], arm2=[(20, 40), (46, 30)])
    return b


# ---------------------------------------------------------------- 56
def d56():
    b = snow_sky("pale") + hills_far(11, 440, ("#ccd6e0", "#b8c6d4")) + snow_ground(480, 17)
    # the ramparts and city
    b += path("M0 480 L0 400 Q400 380 800 400 Q1200 410 1600 380 L1600 480 Z", "#c8d0da") + rect(0, 380, W, 14, "#f4f8fa") + "".join(rect(x, 360, 18, 26, "#8a7a68") for x in range(0, 1600, 70))
    b += "".join(rect(x, 300, 90, 80, "#8a7a68") + path(f"M{x-8} 300 L{x+45} 250 L{x+98} 300 Z", "#7a4a3a") + rect(x, 292, 90, 8, "#f4f8fa") for x in (200, 680, 1250))
    b += church(980, 396, 1.0) + church(420, 396, .75)
    for x, y, r in ((980, 24, 0), ):
        pass
    for x, y, r in ((860, 320, 24), (1090, 340, 20), (520, 350, 18)):
        b += path(f"M{x-r} {y} Q{x-r*1.1} {y-r*1.5} {x} {y-r*2.4} Q{x+r*1.1} {y-r*1.5} {x+r} {y} Z", GOLD) + line(x, y - r * 2.4, x, y - r * 3.1, GOLD, 3)
    b += rect(560, 390, 80, 90, "#6a4a30") + path("M570 480 L570 420 Q600 396 630 420 L630 480 Z", "#2a1e16")
    # road
    b += path("M760 480 L860 480 L1300 900 L300 900 Z", "#e0e6ee", e=op(.9)) + path("M790 480 L830 480 L760 900 L560 900 Z", "#b8c4d0", e=op(.5))
    b += "".join(path(f"M{x} {y} q60 -10 130 0", "none", "#9aa8ba", 4, op(.6)) for x, y in ((420, 800), (1060, 760), (1190, 860), (260, 700)))
    b += bare_tree(180, 640, 300, seed=2) + bare_tree(1450, 610, 260, seed=4)
    # file of convicts
    for i in range(6):
        x = 560 + i * 140
        y = 640 + i * 38 + (i % 2) * 6
        s = .95 + i * .09
        b += peasant(x, y, s * 1.2, 1, coat="#7a7a72", trousers="#3a3a3a", hair="#4a3422") + hat("fur", x, y, s * 1.2, 1, "#5a5448")
    b += path("M560 560 Q760 600 960 640 Q1160 680 1250 720", "none", "#2a2a2e", 5)
    b += soldier(1130, 650, 1.05, -1, arm=[(30, 30), (30, -50)]) + line(1140, 560, 1140, 380 + 190, "#3a2a1e", 6)
    b += soldier(400, 730, 1.4, 1, arm=[(30, 30), (30, -50)]) + line(430, 600, 430, 760, "#3a2a1e", 6)
    b += snowfall(56, 60, .5)
    return b


# ---------------------------------------------------------------- 57
def d57():
    b = vgrad(0, 0, W, 540, "#a8a6b0", "#ddd2c0") + hill(470, "#9a8a70", 3, 20)
    b += house(1260, 520, 1.2, "#e0d4b4", "#7a4a3a") + path("M0 520 L1600 520 L1600 900 L0 900 Z", "#9a8a58")
    b += vgrad(0, 520, W, 380, "#8a8458", "#5a5a3a") + tufts(31, 560, 900, 40, "#b0a468")
    b += path("M0 900 L0 740 C500 700 1100 740 1600 720 L1600 900 Z", "#7a6a3c", e=op(.5))
    b += fence(0, 1600, 620, "#6a5236")
    leaf = ["#c8a040", "#a8602a", "#8a4a22", "#d8b050"]
    r = R(41)
    for x, base, h in ((330, 700, 380), (860, 720, 420), (1500, 700, 360)):
        b += bare_tree(x, base, h, seed=x) + "".join(line(x, base - h * r.uniform(.4, .8), x + r.uniform(-120, 120), base - h * r.uniform(.8, 1.05), "#3a2c26", 4) for _ in range(5))
        b += "".join(circ(x + r.uniform(-120, 120), base - h * r.uniform(.6, 1.0), 9, "#c0382a") for _ in range(4))
    b += "".join(ell(r.uniform(0, W), r.uniform(700, 890), r.uniform(8, 16), 5, r.choice(leaf), op(.9)) for _ in range(90))
    # gardener wrapping a trunk with straw
    b += rect(838, 560, 44, 110, "#c8a050", 10) + "".join(line(842 + k * 8, 566, 842 + k * 8, 664, "#a07830", 2) for k in range(5))
    b += peasant(1060, 860, 1.7, -1, arm=[(40, 30), (60, -30)], coat="#7a6a54") + hat("fur", 1060, 860, 1.7, -1, "#4a3a2c")
    b += rect(1180, 760, 60, 50, "#c8a050", 8) + line(1190, 760, 1230, 810, "#a07830", 3)
    hx, hy = d_hp(540, 860, 1.7 * 1.06, 1, 80, 10)
    b += general(540, 860, 1.7, 1, arm=[(30, 50), (80, 10)]) + hat("tricorn", 540, 860, 1.7 * 1.06, 1, "#2a2a30", tall=1.08) + d_pipe(hx, hy, 1, 1.4)
    return b


# ---------------------------------------------------------------- 58
def d58():
    b = wallroom("#8a8460", "#7c7656", lit=True, night=False, win=False)
    b += window(120, 110, 260, 340, ("#aebcc8", "#dce0dc"), rain=False, curtain="#3a4a3a", garden=False)
    b += icon_corner(1300, 230, 1.2) + glow(800, 460, 800, "#ffc873", .2)
    ys = 760
    b += clerk(330, ys, 1.4, 1, sit=True, seat="#4a3220") + clerk(1370, ys, 1.4, -1, sit=True, seat="#4a3220")
    b += judge_old(560, ys, 1.4, 1, sit=True, seat="#4a3220", wide=1.5, coat="#2e4a6a")
    b += general(820, ys, 1.5, 1, sit=True, seat="#4a3220", arm=[(30, 40), (70, 20)])
    cx, cy = d_hp(1090, ys, 1.2, -1, 56, -10, -222)
    b += judge_young(1230, ys, 1.4, -1, sit=True, seat="#4a3220", coat="#5a3a6a")
    b += footman(1090, ys, 1.2, -1, sit=True, seat="#4a3220", coat="#c0a050", arm=[(30, 20), (56, -10)]) + hat("wig", 1090, ys, 1.2, -1, "#f0ece4", sit=True)
    b += g(table(0, 0, 1150, 170, "#2e5a3e"), 800, 620, 1) + cup(cx, cy + 18, .9)
    b += paper_sheet(520, 628, 110, 60, -5) + paper_sheet(700, 640, 90, 50, 4) + paper_sheet(1000, 636, 100, 56, -3) + candle(860, 628, 1.0) + books(1060, 626, 3)
    return b


# ---------------------------------------------------------------- 59
def d59():
    b = snow_sky("grey") + hills_far(12, 420, ("#c8d2dc", "#b0bccc")) + snow_ground(440, 18)
    b += path("M0 480 L0 330 Q300 300 600 320 Q900 340 1200 310 L1600 320 L1600 440 Z", "#b0a898") + rect(0, 316, W, 14, "#f4f8fa") + "".join(rect(x, 296, 22, 28, "#7a6a58") for x in range(10, 1600, 74))
    b += fortress_gate(240, 440, 1.0) + church(1340, 330, .9)
    for x in (620, 940, 1140):
        b += cannon(x, 320, 1.1, -1)
    b += "".join(circ(x, 250 - k * 10, 20 + k * 6, "#e8e8ea", op(.55)) for x, k in ((560, 0), (584, 1), (610, 2), (1060, 0), (1090, 1)))
    b += d_crowd(560, 1500, 520, 33, 6, (.45, .55))
    for i, (x, y, s, f, c) in enumerate(((1400, 640, .95, -1, "#5a3a24"), (1100, 700, 1.1, -1, "#3a2a20"), (780, 770, 1.3, -1, "#6a5a4a"), (500, 640, .85, -1, "#4a3020"), (1260, 800, 1.45, -1, "#7a5030"), (260, 770, 1.2, -1, "#5a3a24"))):
        b += d_rider(x, y, s, f, c, hussar, ("#2a4a7a", "#8a2a2a")[i % 2], "kolpak", "#2a2a2e", True)
    b += "".join(path(f"M{x} {y} q-80 -10 -140 6", "none", "#ffffff", 8, op(".6")) for x, y in ((1520, 700), (1200, 770), (900, 840), (1380, 870)))
    b += "".join(ell(x, y, 40, 6, "#b8c4d4", op(.5)) for x, y in ((1250, 840), (820, 810), (540, 700)))
    b += snowfall(59, 70, .6)
    return b


# ---------------------------------------------------------------- 60
def d60():
    b = planked_room(True, 6) + window_frost(1180, 130, 280, 280, True) + stove(240, 660, 1.35) + rect(0, 0, W, H, "#10102a", op(.22))
    b += glow(900, 520, 700, "#ffc873", .42) + rect(0, 640, W, 16, "#00000040")
    b += g(table(0, 0, 440, 170, "#e9e2d0"), 900, 640, 1) + candle(900, 646, 1.4) + cup(1010, 650, .9)
    px, py = d_hp(1150, 800, 1.7 * .98, -1, 60, 10, -222)
    b += grinyov(1150, 800, 1.7, -1, sit=True, seat="#4a3220", arm=[(30, 70), (60, 10)], arm2=[(30, 70), (50, 20)]) + paper_sheet(px - 6, py - 30, 70, 90, 6)
    cx, cy = d_hp(420, 860, 1.7, 1, 14, 120)
    b += maksimych(420, 860, 1.7, 1, arm=[(10, 60), (14, 120)]) + g(rect(-28, -4, 56, 18, "#2a2a2e", 8) + rect(-28, -14, 56, 6, "#a8281c"), cx + 4, cy + 14, 1)
    return b


# ---------------------------------------------------------------- 61
def d61():
    b = study(False, 7)
    b += rect(560, 150, 160, 120, "#d8c8a0", 4) + path("M570 180 q40 -30 70 10 t70 -6", "none", "#6a8a6a", 5) + path("M575 235 q60 -20 130 10", "none", "#8a5a3a", 4) + rect(556, 146, 168, 6, "#3a2616")
    b += glow(840, 500, 600, "#ffc873", .15)
    gx, gy = d_hp(1000, 850, 1.75 * 1.06, -1, 70, 10)
    b += d_shadow(1000, 856, 160, .3) + d_shadow(520, 856, 140, .3)
    b += general(1000, 850, 1.75, -1, arm=[(30, 50), (70, 10)], arm2=[(-8, 60), (-24, 110)]) + hat("tricorn", 1000, 850, 1.75 * 1.06, -1, "#2a2a30", tall=1.08) + d_pipe(gx, gy, -1, 1.4)
    b += grinyov(560, 850, 1.75, 1, arm=[(40, 40), (90, 10)], arm2=[(30, 50), (84, 24)], tilt=-3)
    return b


PICS = {"46_empty_square": d46, "47_priests_house": d47, "48_savelich_recognises": d48, "49_pugachev_feast": d49, "50_pugachev_talk": d50,
        "51_frosty_night": d51, "52_gallows_muster": d52, "53_register_read": d53, "54_priest_wife_news": d54, "55_horse_and_coat": d55,
        "56_orenburg_approach": d56, "57_general_apple_trees": d57, "58_orenburg_council": d58, "59_siege_orenburg": d59, "60_masha_letter": d60,
        "61_general_refuses": d61}

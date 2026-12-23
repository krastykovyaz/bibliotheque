"""Spring Torrents, block 8: chapters XLI-XLIV (the ride, the forest, the fall, the old Sanin, Frankfurt, the letter)."""
from make_art_base import *

HABIT = "#24305e"
CHEST = "#b4622c"


# ------------------------------------------------------------------ helpers
def b8_hat_f(hx=5, top=-287):
    return ell(hx, top + 2, 36, 8, INK) + rect(hx - 17, top - 32, 34, 34, INK, 4)


def b8_cross(x, y, s=1.0, rot=0):
    b = rect(-9, -40, 18, 80, "#9a6a28", 3) + rect(-30, -18, 60, 18, "#9a6a28", 3)
    b += rect(-5, -36, 10, 72, "#a8222c", 2) + rect(-26, -14, 52, 10, "#a8222c", 2) + circ(0, -14, 7, "#d9a850")
    return f'<g transform="translate({x} {y}) rotate({rot}) scale({s})">{b}</g>'


def b8_rider(x, y, who, hs=1.5, flip=1, hcol="#6a3c24", rot=0, hat=True, arm=None, arm2=None, tilt=0):
    ms = hs * .68
    rx, ry = 6 * hs, -185 * hs + 100 * ms
    if who == "maria":
        ry = -185 * hs + 108 * ms
        r = maria(rx, ry, ms, 1, dress=HABIT, sit=True, arm=arm or [(30, 40), (70, 70)], arm2=arm2 or [(20, 50), (60, 80)], tilt=tilt)
        if hat:
            r += g(b8_hat_f(), rx, ry, ms)
    elif who == "groom":
        r = servant(rx, ry, ms, 1, coat="#3a5a3a", sit=True, arm=arm or [(30, 50), (60, 80)], tilt=tilt) + g(rect(-14, -330, 36, 22, "#2a2a2a", 5) + rect(-20, -312, 56, 7, "#2a2a2a"), rx, ry, ms)
    else:
        r = sanin(rx, ry, ms, 1, sit=True, arm=arm or [(30, 50), (70, 80)], tilt=tilt) + g(ell(8, -318, 34, 8, "#2a2a30") + rect(-8, -352, 32, 36, "#2a2a30", 4), rx, ry, ms)
    inner = horse(0, 0, hs, 1, hcol) + r
    return g(inner, x, y, 1, flip) if not rot else f'<g transform="rotate({rot} {x} {y})">' + g(inner, x, y, 1, flip) + "</g>"


def b8_mountains(y=520, seed=3):
    r = R(seed)
    b = path(f"M0 {y} L180 {y-120} L380 {y-40} L620 {y-190} L860 {y-60} L1100 {y-170} L1360 {y-50} L1600 {y-140} L1600 {y+80} L0 {y+80} Z", "#6a7aa0")
    b += path(f"M0 {y+30} L260 {y-60} L520 {y+10} L800 {y-90} L1060 {y} L1340 {y-80} L1600 {y-10} L1600 {y+100} L0 {y+100} Z", "#3f6a4a")
    for _ in range(60):
        x, yy = r.uniform(0, 1600), r.uniform(y - 40, y + 80)
        b += path(f"M{x:.0f} {yy:.0f} l7 -22 l7 22 Z", "#2e4e38")
    return b


def b8_plain(time="day", y0=520, seed=5):
    return sky(time) + b8_mountains(y0 - 60, seed) + vgrad(0, y0, W, H - y0, "#8aa65a", "#587a3a") + tufts(seed, y0 + 30, H, 60, "#a8c070")


def b8_road(y0=700, y1=860, col="#d2bc8c"):
    return rect(0, y0, W, y1 - y0, col) + "".join(ell(40 + i * 150, y0 + 30 + (i * 37) % 100, 40 + (i % 3) * 14, 5, "#b8a070", op(.6)) for i in range(11))


def b8_dust(x, y, s=1.0, o=.5):
    return "".join(ell(x + dx * s, y + dy * s, 40 * s, 22 * s, "#e8dcc0", op(o)) for dx, dy in ((0, 0), (-50, -10), (-90, 4), (-130, -8)))


def b8_forest(seed=8, light=True, dark=False):
    b = vgrad(0, 0, W, H, "#2e4a34" if not dark else "#1e2e28", "#4a6a40" if not dark else "#2a3e32", "#3a5232" if not dark else "#1a2a22")
    r = R(seed)
    for i in range(9):
        x = 40 + i * 190 + r.uniform(-30, 30)
        w = r.uniform(46, 80)
        b += rect(x, 0, w, 760, r.choice(["#4a3426", "#3e2c20", "#523a2a"])) + "".join(path(f"M{x + w * .3:.0f} {y} l{w * .3:.0f} 8", "none", "#2a1c14", 3) for y in range(60, 700, 90))
    b += "".join(ell(r.uniform(0, W), r.uniform(0, 330), r.uniform(120, 220), r.uniform(50, 100), r.choice(["#2e5a34", "#3a6a3a", "#24482c"]), op(.8)) for _ in range(16))
    if light:
        b += "".join(path(f"M{x} 0 L{x + 120} 0 L{x + 40} 800 L{x - 240} 800 Z", "#f8f0b0", e=op(.09)) for x in (500, 900, 1200))
    # rocks and mossy floor
    b += path("M0 600 C300 560 500 640 800 600 C1100 560 1300 620 1600 590 L1600 900 L0 900 Z", "#566a3a") + vgrad(0, 700, W, 200, "#4a6a34", "#2a4026")
    b += "".join(ell(x, y, rw, rh, c) for x, y, rw, rh, c in ((130, 640, 150, 70, "#7a6a58"), (1480, 630, 170, 80, "#6a5a4a"), (300, 610, 90, 40, "#8a7a68")))
    b += "".join(path(f"M{x} {y} q-20 -60 -50 -90 M{x} {y} q10 -70 -10 -110 M{x} {y} q30 -50 60 -80", "none", "#6a9a48", 6) for x, y in ((60, 760), (420, 800), (1000, 830), (1380, 780), (1560, 850)))
    return b


def b8_mound(x, y, rw=170, rh=64):
    return ell(x, y, rw, rh, "#6a8a3e") + ell(x - 20, y - 10, rw * .8, rh * .6, "#86aa50") + "".join(path(f"M{x - rw * .6 + i * 30:.0f} {y - 20 + (i % 2) * 8} q4 -14 8 -18", "none", "#a4c468", 3) for i in range(8))


def b8_red_cross(x, y, s=1.0):
    return g(rect(-9, -190, 18, 190, "#a42a28") + rect(-48, -150, 96, 18, "#a42a28") + rect(-60, -200, 120, 8, "#6a3a22") , x, y, s)


def b8_streetfront(time="day"):
    b = sky(time) + hill(500, "#7a8a6a", 5, 20) + rect(0, 560, W, 340, "#bdb7a6") + rect(0, 560, W, 60, "#d4cebc")
    return b


def b8_facade(x, y, w, h, wall_="#e2d4b4", n=4, roof="#8a4a3a", lit=False, ws=70):
    b = rect(x, y - h, w, h, wall_) + rect(x - 14, y - h - 22, w + 28, 26, roof)
    gap = w / n
    for i in range(n):
        wx = x + gap * i + gap / 2 - ws / 2
        for row in range(int(h // 190)):
            wy = y - h + 50 + row * 190
            b += rect(wx, wy, ws, 110, "#ffc873" if lit else "#56627a") + line(wx + ws / 2, wy, wx + ws / 2, wy + 110, wall_, 5) + rect(wx - 8, wy + 110, ws + 16, 12, "#cbbd9a")
    return b


def b8_carriage(x, y, s=1.0, flip=1):
    b = rect(-200, -250, 400, 170, "#2c3a58", 20) + rect(-180, -240, 360, 40, "#34466e", 10) + rect(-150, -380, 300, 140, "#2c3a58", 20)
    b += rect(-120, -350, 100, 90, "#14182a", 6) + rect(10, -350, 100, 90, "#14182a", 6) + carriage_wheel(-120, -50, 62, "#a07a40") + carriage_wheel(130, -50, 62, "#a07a40")
    b += rect(-210, -90, 420, 24, "#17121a", 8)
    return g(b, x, y, s, flip)


def b8_necklace(x, y, s=1.0):
    r = R(4)
    b = path("M-120 -40 C-100 60 100 60 120 -40", "none", "#f2eee4", 8)
    b += "".join(circ(-114 + i * 21, -34 + 90 * math.sin(math.pi * i / 11) * .62 + 0, 9, "#f6f2ea", 'stroke="#c8c2b6" stroke-width="2"') for i in range(12))
    return g(b + b8_cross(0, 48, .9), x, y, s)


def b8_box(x, y, s=1.0, col="#2a2a4a"):
    return g(rect(-170, -70, 340, 70, col, 8) + rect(-176, -92, 352, 26, "#3a3a60", 8) + rect(-150, -60, 300, 50, "#e8d8b8", 4), x, y, s)


# ------------------------------------------------------------------ scenes
def b8_s1():
    b = wallroom("#d8c8a0", "#c8b88e", lit=False, night=False, win=True, seed=21, rugcol="#8a4a3a", curtain="#a0525a", wx=1060)
    b += rect(70, 150, 270, 500, "#4a2e1c", 4) + rect(90, 170, 230, 480, "#2a1c16") + rect(70, 140, 270, 22, "#6a4a2c")
    b += table(1000, 700, 320, 150, "#5a4a3a") + g(rect(-12, -34, 24, 34, "#2a3a2a", 4), 1060, 700, 1) + chair(1250, 830, 1.3)
    # Maria in the doorway
    b += maria(250, 880, 2.0, 1, dress=HABIT, arm=[(20, 50), (-30, 100)], arm2=[(40, 14), (84, -30)])
    b += g(ell(5, -287, 36, 8, INK) + rect(-12, -318, 34, 34, INK, 4), 250, 880, 2.0)
    b += g(path("M-40 -290 C-60 -270 -80 -200 -60 -160", "none", "#4a2810", 7), 250, 880, 2.0)   # hair
    b += g(line(84, -282, 150, -380, "#3a2a1e", 5) + line(84, -282, 100, -300, "#d8604a", 9) + path("M150 -380 q20 -30 8 -60", "none", "#3a2a1e", 3), 250, 880, 2.0)
    # Sanin buttoning his coat
    b += sanin(760, 880, 1.9, -1, arm=[(30, 60), (6, 20)], arm2=[(14, 56), (30, 100)])
    b += g(ell(0, 0, 40, 9, "#2a2a30") + rect(-20, -34, 40, 34, "#2a2a30", 4), 930, 706, 1)
    return b


def b8_s2():
    b = b8_streetfront("day") + b8_facade(40, 640, 760, 480, "#dccba8", 4, "#7a4a3a", lit=False, ws=80)
    b += rect(260, 540, 160, 100, "#8a5a3a") + rect(236, 640, 208, 24, "#cbbd9a") + rect(230, 664, 220, 22, "#bdae8a") + rect(330, 520, 20, 20, "#3a2a1c")
    b += tree(1420, 640, 380, seed=4) + rect(0, 700, W, 200, "#cbbe9c")
    b += horse(1150, 800, 1.55, 1, CHEST) + horse(840, 860, 1.5, 1, "#1e1a1e") + horse(1450, 880, 1.2, -1, "#7a4a2a")
    b += maria(590, 870, 1.8, 1, dress=HABIT, arm=[(30, 40), (60, 70)], arm2=[(40, 14), (84, -30)]) + g(b8_hat_f(), 590, 870, 1.8)
    b += g(line(84, -282, 140, -360, "#3a2a1e", 5), 590, 870, 1.8)
    b += sanin(460, 890, 1.8, 1) + servant(1320, 870, 1.5, -1, coat="#3a5a3a")
    return b


def b8_s3():
    b = sky("day") + clouds(5, 5, 60, 240) + hill(470, "#7a8aa0", 7, 22) + vgrad(0, 500, W, 400, "#a0b868", "#6a8a44") + tufts(6, 540, 700, 40, "#b8d080")
    b += "".join(rect(60 + i * 320, 330, 18, 240, "#4a3a2a") + ell(69 + i * 320, 320, 36, 120, "#3a6a3a") for i in range(5))
    b += b8_road(690, 880) + b8_dust(520, 835, 1.4, .55) + b8_dust(160, 790, 1.0, .4)
    for i in range(7):
        b += line(1100 + i * 30, 170 + i * 56, 1190 + i * 30, 170 + i * 56, "#ffffff", 4, op(.5))
    b += b8_rider(1020, 840, "sanin", 1.5, 1, "#1e1a1e") + b8_rider(1320, 760, "maria", 1.35, 1, CHEST, arm=[(30, 40), (60, 70)])
    b += b8_rider(300, 760, "groom", 1.0, 1, "#7a4a2a")
    return b


def b8_s4():
    b = b8_plain("day", 540, 9) + b8_road(760, 900, "#d8c498")
    # the inn
    b += rect(30, 330, 560, 330, "#d8c8a4") + path("M-10 340 L130 220 L490 220 L630 340 Z", "#7a3a30") + rect(250, 460, 120, 200, "#5a3a22") + rect(80, 430, 110, 90, "#6a7a96") + rect(430, 430, 110, 90, "#6a7a96") + rect(30, 640, 560, 30, "#b4a480")
    b += line(300, 340, 300, 400, "#3a2a1c", 6) + rect(250, 390, 100, 56, "#e8d8a8", 4, 'stroke="#3a2a1c" stroke-width="4"') + rect(270, 400, 34, 34, "#e0a830", 6) + rect(304, 410, 12, 16, "#e0a830")
    b += rect(60, 700, 220, 14, "#6a4a2a") + rect(80, 714, 12, 60, "#6a4a2a") + rect(250, 714, 12, 60, "#6a4a2a") + g(rect(-12, -34, 24, 34, "#e0a830", 4) + rect(-12, -42, 24, 8, "#f6f2ea"), 180, 700)
    b += horse(380, 860, 1.3, 1, "#7a4a2a") + servant(520, 880, 1.7, 1, coat="#3a5a3a", arm=[(30, 40), (60, 20)]) + g(rect(-14, -330, 36, 22, "#2a2a2a", 5), 520, 880, 1.7)
    b += b8_rider(940, 840, "maria", 1.5, 1, CHEST, arm=[(40, 20), (90, -10)]) + b8_rider(1280, 880, "sanin", 1.55, 1, "#1e1a1e")
    b += g(line(84, -282, 160, -280, "#3a2a1e", 5), 940, 840, 1) if False else ""
    return b


def b8_s5():
    b = sky("day") + clouds(3, 4, 50, 200) + vgrad(0, 450, W, 450, "#7aa05a", "#4a6e36") + "".join(
        ell(120 + i * 210 + (i % 3) * 40, 600 + (i * 53) % 200, 80, 9, "#6a8a9a", op(.55)) for i in range(7))
    b += path("M0 540 L200 380 L420 470 L700 300 L1000 450 L1300 280 L1600 420 L1600 560 L0 560 Z", "#6a7aa0") + path("M0 560 L260 440 L560 520 L900 400 L1250 500 L1600 460 L1600 600 L0 600 Z", "#3a5e44")
    b += "".join(path(f"M{x} {y} l9 -30 l9 30 Z", "#24402e") for x, y in ((120, 520), (200, 540), (340, 500), (600, 480), (760, 500), (880, 450), (1180, 480), (1400, 470), (1500, 490)))
    b += "".join(ell(60 + i * 140 + (i * 31) % 70, 770 + (i * 47) % 100, 70, 10, "#7a6a48", op(.4)) for i in range(11))
    b += b8_rider(480, 880, "sanin", 1.7, 1, "#1e1a1e", rot=-2) + b8_rider(1000, 760, "maria", 1.7, 1, CHEST, arm=[(50, 0), (130, -40)])
    b += g(line(0, 0, 0, 0, "#000", 1), 0, 0) + b8_dust(260, 860, 1.5, .45)
    return b


def b8_s6():
    b = sky("day") + hill(430, "#6a7a9a", 4, 20) + vgrad(0, 440, W, 460, "#7a9a54", "#4a6a38")
    b += "".join(ell(x, y, rw, rw * .1, "#a8c4d4", op(.8)) for x, y, rw in ((200, 600, 160), (520, 700, 200), (1000, 640, 180), (1380, 740, 220), (800, 820, 240), (140, 840, 160)))
    b += rect(0, 590, W, 28, "#5a4a30") + rect(0, 600, W, 8, "#8aa4b4")           # the ditch
    b += b8_rider(800, 640, "maria", 1.8, 1, CHEST, rot=-14, hat=False, arm=[(60, 10), (110, 40)])
    b += g(ell(0, 0, 40, 9, INK) + rect(-18, -34, 36, 34, INK, 4), 540, 420, 1, 1, 'transform-origin="540 420"') if False else ""
    b += g(ell(0, 0, 44, 10, INK) + rect(-20, -36, 40, 36, INK, 4), 560, 360, 1) + line(500, 455, 520, 400, "#8a7a60", 3, op(.5))
    b += b8_rider(300, 790, "sanin", 1.6, 1, "#1e1a1e", rot=-4)
    b += "".join(circ(560 + i * 70 + (i * 17) % 40, 840 - (i * 29) % 90, 5 + i % 3 * 2, "#cfe6ee", op(.8)) for i in range(18))
    b += "".join(circ(100 + i * 90, 700 + (i * 41) % 140, 4, "#9ac4d4", op(.7)) for i in range(14))
    return b


def b8_s7():
    b = b8_forest(8, True)
    b += b8_mound(760, 760) + b8_mound(1250, 800, 150, 54)
    b += horse(1330, 850, 1.45, -1, CHEST) + horse(1530, 820, 1.2, -1, "#1e1a1e")
    b += maria(780, 790, 1.85, 1, dress=HABIT, sit=True, arm=[(20, 70), (50, 100)], arm2=[(10, 80), (40, 110)]) 
    b += g(path("M-30 -250 C-60 -210 -50 -150 -40 -110", "none", "#8a4a28", 12), 780, 790, 1.85)
    b += b8_mound(640, 840, 120, 40)
    b += sanin(480, 880, 1.8, 1, arm=[(30, 60), (80, 90)], arm2=[(20, 70), (70, 100)])
    b += line(560, 640, 600, 720, "#5a3a22", 3) + line(560, 640, 1260, 640 + 120, "#5a3a22", 3, op(.0))
    return b


def b8_s8():
    b = b8_forest(12, True)
    b += rect(0, 0, 1, 1, "none") + g(tree(0, 0, 600, "#3a2a1c", ("#3f6a3a", "#4e7a40", "#33582c"), 3) + "".join(ell(dx, -430 + dy, 150, 90, "#3a6a3a") for dx, dy in ((-80, 0), (90, 20), (0, -70))), 1080, 760, 1)
    b += rect(1020, 350, 120, 410, "#3a2a1c") + b8_red_cross(1330, 700, 1.5) + b8_mound(640, 790, 170, 60)
    # woodcutter far away
    b += sanin(1420, 640, .52, -1, coat="#5a4a3a", hair="#6a5a40", arm=[(40, -30), (50, -80)]) + g(line(0, 0, 40, -70, "#5a3a22", 4) + path("M34 -76 L52 -60 L40 -64 Z", "#888", ), 1400, 600, 1)
    b += maria(640, 770, 1.85, 1, dress=HABIT, sit=True, arm=[(-30, -40), (10, -90)], arm2=[(30, -30), (-10, -70)])
    b += g(path("M-30 -260 C-50 -210 -44 -170 -40 -130", "none", "#8a4a28", 14) + path("M-6 -230 C-20 -190 -20 -150 -26 -110", "none", "#8a4a28", 12), 640, 770, 1.85)
    b += g(ell(0, 0, 44, 10, INK) + rect(-18, -34, 36, 34, INK, 4), 470, 800, 1) + horse(250, 860, 1.4, 1, CHEST)
    b += sanin(870, 890, 1.8, -1, arm=[(30, 60), (60, 50)]) + horse(1200, 900, 1.2, -1, "#1e1a1e")
    return b


def b8_s9():
    b = vgrad(0, 0, W, 560, "#2a2e3e", "#4a525e", "#6a6a6a") + b8_forest(15, False, True) if False else ""
    b = b8_forest(21, False, True)
    b += rect(0, 0, W, 330, "#2a2e3e", 0, op(.55)) + ell(300, 120, 320, 70, "#1a1c28", op(.8)) + ell(900, 70, 380, 90, "#22242e", op(.85)) + ell(1400, 150, 300, 70, "#1a1c28", op(.8))
    b += path("M0 740 C400 700 700 780 1100 730 C1300 710 1500 750 1600 740 L1600 900 L0 900 Z", "#2e3e2a") + path("M560 900 L720 640 L780 640 L1000 900 Z", "#6a6048", e=op(.5))
    b += b8_rider(1040, 790, "maria", 1.9, 1, CHEST, arm=[(60, 0), (130, 10)])
    b += b8_rider(520, 830, "sanin", 1.8, 1, "#1e1a1e", tilt=-4)
    b += b8_red_cross(180, 780, .9)
    b += "".join(line(1100 + i * 90, 60, 1070 + i * 90, 160, "#fff3a0", 3, op(.6)) for i in range(0)) + path("M1250 40 L1210 150 L1260 150 L1190 270", "none", "#f6ecb0", 7, op(.75))
    return b


def b8_s10():
    b = sky("dusk") + hill(500, "#7a7a80", 3, 20) + vgrad(0, 540, W, 360, "#7a8a60", "#4a5a3a") + tufts(3, 600, 880, 40, "#9ab070")
    b += b8_facade(840, 640, 700, 440, "#e6d8b8", 4, "#6a4a3a", lit=True, ws=70) + rect(1080, 540, 200, 100, "#6a4a3a") + rect(1110, 560, 70, 80, "#3a2a1c") + rect(1000, 640, 360, 36, "#cbbd9a") + rect(1020, 676, 320, 26, "#bdae8a")
    b += tree(120, 700, 440, seed=5) + rect(0, 760, W, 140, "#cbbe9c")
    b += b8_rider(300, 860, "groom", 1.2, 1, "#7a4a2a", tilt=14)
    b += b8_rider(620, 830, "sanin", 1.5, 1, "#1e1a1e", tilt=6) + b8_rider(880, 800, "maria", 1.5, 1, CHEST, hat=True)
    b += polozov(1250, 760, 1.5, -1, coat="#7a3a3c", arm=[(-20, 50), (-60, 30)]) + g(rect(-20, -20, 40, 24, "#f6f2e4", 2) + line(-14, -14, 14, -14, "#9a8a6a", 2), 1170, 800 - 190 * 1.0, 1)
    return b


def b8_s11():
    b = hotel_room(False, True, 23)
    b += rect(0, 0, W, H, "#1a0a10", 0, op(.15))
    b += sanin(640, 900, 1.7, 1, sit=True, arm=[(70, 90), (130, 70)], arm2=[(50, 100), (120, 80)], tilt=22)
    b += maria(900, 900, 1.85, -1, dress=HABIT, arm=[(30, 60), (70, -10)], arm2=[(10, 40), (50, 10)])
    b += g(path("M-30 -250 C-60 -210 -54 -160 -44 -110", "none", "#8a4a28", 12), 900, 900, 1.85, -1)
    return b


def b8_s12():
    b = study(True, 4) + glow(560, 560, 420, "#ffc873", .25)
    b += chair(520, 880, 1.7, "#4a2e1c") + sanin_old(540, 880, 1.7, 1, sit=True, tilt=8, arm=[(40, 60), (110, 10)], arm2=[(30, 70), (90, 100)])
    b += g(rect(0, 0, 0, 0, "none"), 0, 0)
    b += b8_cross(540 + 110 * 1.7 + 4, 880 + 1.7 * (-222 + 10) - 30, 1.2)
    b += glow(540 + 110 * 1.7, 880 + 1.7 * (-222 + 10), 120, "#ffd27a", .45)
    b += paper_sheet(900, 640, 150, 100, -6) + paper_sheet(990, 646, 130, 90, 5, "#e4dcc4") + books(1100, 632, 3)
    b += paper_sheet(300, 860, 1, 1)
    return b


def b8_s13():
    b = b8_streetfront("grey") + b8_facade(0, 640, 480, 460, "#d4c4a4", 3, "#7a5a4a", ws=70) + b8_facade(1180, 640, 480, 500, "#cbb890", 3, "#6a4a3a", ws=70)
    b += rect(0, 640, W, 260, "#a8a294") + "".join(rect(i * 150, 700 + (i * 31) % 140, 100, 8, "#8e887a") for i in range(11)) + rect(0, 640, W, 20, "#c4beae")
    b += b8_carriage(1120, 840, 1.0, 1) if False else ""
    b += horse(1480, 850, 1.3, -1, "#1e1a1e") + b8_carriage(980, 870, 1.0, -1)
    b += maria(930, 700 + 0, 1.0, -1, dress="#2f7a62", arm=[(40, 30), (90, -10)]) if False else ""
    b += g(maria(0, 0, 1, 1, dress="#2f7a62", arm=[(30, 50), (60, 20)]), 900, 770, 1.1, -1)
    b += g(rect(-100, -50, 200, 130, "#2c3a58"), 900, 775, 1.0, 1)
    b += g(rect(-150, -150, 300, 60, "#34466e", 10), 980, 775, 1.0, -1)
    b += pantaleone(350, 880, 1.9, 1, arm=[(30, 20), (90, -20)], arm2=[(-8, 62), (4, 112)]) + emilio(560, 890, 1.9, 1, arm=[(10, 70), (30, 40)], arm2=[(6, 70), (26, 40)])
    b += poodle(740, 880, 1.2, 1)
    return b


def b8_s14():
    b = drawing_room(False, 5) + rect(0, 0, W, H, "#2a1020", 0, op(.12))
    b += g(rect(-60, -10, 120, 10, "#cdbf9a") , 800, 400, 0)
    b += maria(780, 900, 1.9, 1, dress="#7a2a4a", sit=True, seat=None, arm=[(30, 60), (70, 40)], arm2=[(10, 70), (40, 100)])
    b += donhof(1130, 900, 1.9, -1, arm=[(-20, 60), (-50, 30)]) 
    b += sanin(450, 900, 1.9, 1, tilt=18, arm=[(14, 70), (30, 112)], arm2=[(6, 70), (14, 118)])
    return b


def b8_s15():
    b = sky("grey") + hill(420, "#8a8a8a", 5, 15) + vgrad(0, 380, W, 520, "#c8c4b4", "#a8a496")
    b += b8_facade(-20, 620, 420, 480, "#d8ccb0", 3, "#5a5a68", ws=64) + b8_facade(1200, 620, 420, 500, "#dccfae", 3, "#5a5a68", ws=64) + b8_facade(420, 600, 330, 400, "#cdbf9c", 2, "#5a5a68", ws=64)
    b += rect(0, 620, W, 280, "#9a968a") + rect(0, 620, W, 22, "#b4b0a0")
    b += "".join(rect(40 + i * 190, 360, 12, 270, "#2a2a30") + circ(46 + i * 190, 350, 20, "#ffe9a0") for i in range(0, 8, 2))
    b += rect(1000, 540, 340, 100, "#f2f2ec", 'stroke="#3a3a3a"') if False else ""
    b += rect(900, 330, 240, 110, "#f4eedc", 6, 'stroke="#3a2a1c" stroke-width="6"') + circ(985, 385, 34, "#f8f8f4") + path("M960 395 C970 360 1000 360 1010 380 C1020 400 1000 416 985 412", "none", "#f8f8f4", 18) + circ(1012, 360, 8, "#f8f8f4") + path("M1018 358 L1040 366 L1018 372 Z", "#e08a28") + rect(1060, 360, 60, 30, "none")
    b += sanin_old(560, 880, 2.0, 1, arm=[(20, 70), (40, 110)], tilt=-6) + dress_coat_hat(560, 880, 2.0)
    b += lady(1300, 880, 1.7, -1) + donhof(1440, 870, 1.6, -1, coat="#4a3a3a", trousers="#3a3032") if False else lady(1300, 880, 1.7, -1)
    return b


def b8_s16():
    b = wallroom("#c8bca0", "#b8ac90", lit=False, night=False, win=True, seed=25, rugcol="#6a3a30", curtain="#6a5a4a", wx=1130)
    b += chair(1180, 880, 1.6, "#5a3a24") + donhof(820, 890, 1.9, -1, hair="#b8b8b2", moust="#b8b8b2", coat="#4a4a58", trousers="#8a8a88", arm=[(-30, 40), (-90, 20)])
    b += g(rect(-40, -26, 80, 52, "#f4efe0", 3) + line(-26, -8, 26, -8, "#6a5a3a", 3) + line(-26, 6, 14, 6, "#6a5a3a", 3), 820 - 90 * 1.9 * 1.02 - 6, 890 - 1.9 * 1.02 * (252 - 20), 1.2)
    b += sanin_old(400, 890, 1.95, 1, arm=[(30, 40), (60, 10)], arm2=[(6, 60), (14, 110)])
    b += g(table(0, 0, 220, 100, "#6a4a30"), 1020, 680, 1) if False else ""
    return b


def b8_s17():
    b = hotel_room(False, True, 26)
    b += rect(0, 0, W, H, "#102040", 0, op(.12))
    b += chair(600, 900, 1.9, "#4a2e1c") + sanin_old(620, 900, 1.9, 1, sit=True, tilt=12, arm=[(50, 70), (110, 90)], arm2=[(40, 80), (100, 110)])
    b += paper_sheet(780, 676, 110, 80, -4) + g(line(0, 0, 40, -40, "#f4efe2", 4) + rect(40, -46, 6, 10, "#2a2a2a"), 740, 676)
    return b


def b8_s18():
    b = wallroom("#8a8460", "#7c7656", lit=False, night=False, win=True, seed=27, rugcol="#4a3028", curtain="#4a3a3a", wx=1100)
    b += "".join(books(300 + i * 12, 700 - i * 56, 4) for i in range(0)) 
    # stacks of books on the floor and table
    for x, h in ((300, 5), (1040, 6), (1280, 4)):
        for k in range(h):
            b += rect(x + (k % 2) * 10, 800 - k * 34, 150 - (k % 3) * 14, 32, ["#6a2a2a", "#2a4a5a", "#8a6a2a", "#3a3a5a", "#5a3a2a"][k % 5], 3) + rect(x + (k % 2) * 10 + 8, 806 - k * 34, 130 - (k % 3) * 14, 6, "#e8dcc0")
    b += chair(760, 890, 2.0, "#5a3a24") + sanin_old(780, 890, 1.95, 1, sit=True, tilt=6, arm=[(40, 80), (110, 40)], arm2=[(40, 70), (120, 30)])
    b += g(rect(-4, -4, 100, 70, "#6a2a2a", 4) + rect(0, 0, 90, 60, "#f1ead6", 2) + line(46, -4, 46, 66, "#6a2a2a", 3), 780 + 112 * 1.95 - 40, 890 - 1.95 * (222 - 38) - 52, 1.3, 1) if False else ""
    b += g(rect(-8, -70, 110, 76, "#6a2a2a", 4) + rect(-2, -64, 98, 64, "#f1ead6", 2) + line(47, -64, 47, 0, "#6a2a2a", 3), 780 + 115 * 1.95 - 20, 890 - 1.95 * (222 - 40), 1)
    b += window(1100, 100, 300, 360, ("#aebcc8", "#dce0dc"), rain=True, seed=9, curtain="#4a3a3a", garden=False) if False else ""
    return b


def b8_s19():
    b = wallroom("#d8c8a0", "#c8b88e", lit=False, night=False, win=True, seed=28, rugcol="#8a4a3a", curtain="#a0525a", wx=1060)
    b += glow(1200, 300, 500, "#fff4c8", .3)
    b += table(520, 690, 360, 150, "#7a5a3a") + g(rect(-40, -60, 80, 60, "#cdb88a", 4), 600, 690) + g(rect(-100, 12, 200, 8, "#f1ead6"), 520, 690)
    b += sanin_old(1000, 890, 2.0, -1, arm=[(30, 40), (60, -30)], arm2=[(40, 30), (56, -20)], tilt=-6)
    # the letter and photograph held up
    hx, hy = 1000 - 2.0 * 56, 890 + 2.0 * (-252 + 0 + -20)
    b += g(rect(-60, -80, 120, 160, "#9ab6d8", 3) + "".join(line(-44, -56 + i * 16, 44 - (i % 3) * 14, -56 + i * 16, "#4a6a9a", 2) for i in range(9)), 1000 - 2.0 * 70 - 60, 890 - 2.0 * 170 + 20, 1)
    b += g(rect(-44, -58, 88, 116, "#f6f0e0", 3) + rect(-36, -50, 72, 100, "#8a7a68") + circ(0, -14, 20, SKIN) + path("M-22 -22 C-26 22 -14 36 -8 40 L-6 -20 Z M22 -22 C26 22 14 36 8 40 L6 -20 Z", "#15101a") + path("M-22 10 C-30 -52 30 -52 22 10 C14 -22 -14 -22 -22 10 Z", "#15101a") + path("M-30 50 C-20 20 20 20 30 50 Z", "#e6dcc4"), 1000 - 2.0 * 66, 890 - 2.0 * 190, 1.3, 1, 'transform-origin="0 0"')
    b += "".join(circ(1000 - 2.0 * 30 + dx, 890 - 2.0 * 285 + dy, 6, "#bcd8f0", op(.85)) for dx, dy in ((-18, 40), (-26, 70)))
    return b


def b8_s20():
    b = study(False, 6) + rect(0, 0, W, H, "#ffb060", 0, op(.1))
    b += g(rect(-150, -90, 300, 90, "#5a3a22", 6) + rect(-150, -110, 300, 24, "#7a5a32", 6) + rect(-8, -80, 16, 40, "#d9a850"), 320, 880, 1.2)
    b += g(circ(0, -80, 70, "#3a7a8a") + path("M-60 -70 C-30 -110 -10 -70 0 -90 C20 -110 50 -80 40 -50 C10 -40 -20 -50 -60 -70 Z", "#8aaa5a") + rect(-8, -14, 16, 28, "#4a3a22") + ell(0, 20, 40, 8, "#4a3a22"), 520, 760, 1.1)
    b += b8_box(1000, 686, 1.1, "#2a2a4a") + b8_necklace(1000, 668, 1.0)
    b += glow(1000, 620, 260, "#fff0c8", .35)
    b += sanin_old(740, 890, 2.0, 1, tilt=8, arm=[(30, 60), (110, 100)], arm2=[(10, 80), (60, 120)])
    return b


SCENES = [
    ("XLI", 1, "b8_01_riding_habit", b8_s1),
    ("XLI", 4, "b8_02_horses_at_the_porch", b8_s2),
    ("XLI", 8, "b8_03_trot_on_the_highway", b8_s3),
    ("XLI", 15, "b8_04_the_groom_at_the_inn", b8_s4),
    ("XLI", 22, "b8_05_free_birds", b8_s5),
    ("XLII", 1, "b8_06_hunting_by_the_splashes", b8_s6),
    ("XLII", 29, "b8_07_moss_in_the_gorge", b8_s7),
    ("XLII", 50, "b8_08_red_cross_and_braids", b8_s8),
    ("XLII", 53, "b8_09_thunder_in_the_forest", b8_s9),
    ("XLII", 61, "b8_10_back_to_wiesbaden", b8_s10),
    ("XLII", 64, "b8_11_at_her_feet", b8_s11),
    ("XLIII", 1, "b8_12_the_garnet_cross", b8_s12),
    ("XLIII", 2, "b8_13_pantaleone_and_emilio", b8_s13),
    ("XLIII", 3, "b8_14_a_slave_in_paris", b8_s14),
    ("XLIV", 1, "b8_15_frankfurt_changed", b8_s15),
    ("XLIV", 2, "b8_16_donhofs_address", b8_s16),
    ("XLIV", 6, "b8_17_the_letter_to_gemma", b8_s17),
    ("XLIV", 7, "b8_18_six_weeks_of_waiting", b8_s18),
    ("XLIV", 8, "b8_19_gemmas_answer", b8_s19),
    ("XLIV", 10, "b8_20_pearls_and_the_cross", b8_s20),
]

ALT = {
    "b8_01_riding_habit": "Maria Nikolaevna in a dark-blue riding habit and little hat stands in the doorway with her whip; Sanin buttons his coat.",
    "b8_02_horses_at_the_porch": "Three horses wait before the hotel porch: a golden chestnut mare, a heavy black horse and the groom's; Maria and Sanin stand ready.",
    "b8_03_trot_on_the_highway": "Maria and Sanin trot side by side along a sunny highway, wind in their faces, the groom following far behind.",
    "b8_04_the_groom_at_the_inn": "The English groom stays by a country inn with a mug of beer while Maria and Sanin ride off toward the mountains.",
    "b8_05_free_birds": "Maria points her whip toward the distant forested mountains; she and Sanin gallop off the highway across the open meadow.",
    "b8_06_hunting_by_the_splashes": "Maria's horse leaps a ditch across a wet meadow, spray flying, her hat falling and curls loose; Sanin gallops behind.",
    "b8_07_moss_in_the_gorge": "In a cool forest gorge Maria sits on a mossy mound looking up at Sanin, who holds the horses' reins.",
    "b8_08_red_cross_and_braids": "Maria braids her long hair on a mossy mound while Sanin watches; a red wooden cross stands behind an oak and a woodcutter works far off.",
    "b8_09_thunder_in_the_forest": "Under dark clouds and distant thunder Maria leads Sanin on horseback deeper into the forest, past the red cross.",
    "b8_10_back_to_wiesbaden": "Dusk at the Wiesbaden hotel: Maria and Sanin return, the groom dozing in his saddle, while Polozov waits on the steps with a letter.",
    "b8_11_at_her_feet": "In his room Sanin, broken, bows his head over Maria's hands as she stands over him and grips his hair.",
    "b8_12_the_garnet_cross": "Years later, in his night study, grey-haired Sanin holds the garnet cross found among his old papers.",
    "b8_13_pantaleone_and_emilio": "On a street corner Pantaleone points angrily at the passing carriage, Emilio glares with contempt and Tartaglia barks, as Maria leans from the window.",
    "b8_14_a_slave_in_paris": "In a Paris salon Maria lounges on a sofa with Dönhof while Sanin stands behind, bowed and servile, holding her shawl.",
    "b8_15_frankfurt_changed": "Old Sanin in a top hat wanders bewildered down a Frankfurt street of new tall houses, searching for the vanished places of his youth.",
    "b8_16_donhofs_address": "Grey-haired Major von Dönhof gives old Sanin a slip of paper with the New York address of Gemma's husband.",
    "b8_17_the_letter_to_gemma": "By lamplight in the White Swan hotel, old Sanin writes his letter to Gemma in New York.",
    "b8_18_six_weeks_of_waiting": "Old Sanin sits reading in his hotel room among stacks of history books, waiting weeks for an answer.",
    "b8_19_gemmas_answer": "Sanin, tears on his face, reads Gemma's letter from New York and holds a photograph of her young daughter Marianna.",
    "b8_20_pearls_and_the_cross": "Back in his Petersburg study Sanin looks at the garnet cross set in a pearl necklace, a globe beside him, ready to go to America.",
}

FX = {"b8_12_the_garnet_cross": "flicker", "b8_17_the_letter_to_gemma": "flicker", "b8_11_at_her_feet": "flicker"}

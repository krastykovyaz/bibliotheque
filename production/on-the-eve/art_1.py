#!/usr/bin/env python3
"""On the Eve, block 1 (chapters I-V): the illustrations."""
from eve_common import *

LIME = ("#3f6a34", "#4e7a3a", "#33582c")
NIGHT_LEAF = ("#1c2a2a", "#243434", "#162222")


# ---------------------------------------------------------------- helpers
def b1_supine(fn, x, y, s=1.0, **k):
    """A man lying on his back, head to the left, feet at (x, y)."""
    return f'<g transform="translate({x:.0f} {y:.0f}) rotate(-90) scale({s})">' + fn(0, 0, 1, 1, **k) + "</g>"


def b1_prone(x, y, s=1.0, coat="#e8e2d0", hair="#b08a52", flip=1):
    """Shubin lying on his chest, head propped on his hands, looking right."""
    tr = "#9a8a68"
    b = limb("M-230 -44 L-336 -40", tr, 36) + limb("M-224 -52 L-300 -34 L-338 -128", tr, 32) + ell(-352, -38, 26, 12, INK) + ell(-344, -140, 12, 26, INK)
    b += f'<g transform="rotate(-6 -30 -52)">' + ell(-30, -52, 140, 44, coat) + "</g>"
    b += limb("M70 -60 L108 -12 L138 -84", coat, 24) + hand(138, -84)
    b += ell(112, -84, 20, 10, "#3a5a9a") + head(150, -140, hair, "long") + hand(128, -78)
    return g(b, x, y, s, flip)


def b1_hat(x, y, s=1.0, col="#e2cf8c"):
    return g(ell(0, -4, 64, 14, col) + path("M-34 -6 Q0 -60 34 -6 Z", col) + rect(-34, -14, 68, 8, "#a8884a"), x, y, s)


def b1_tall_grass(gy, seed=8, cols=("#6a9648", "#3a6430")):
    r = R(seed)
    d = f"M-20 {H} L-20 {gy}"
    x = -20
    while x < W + 40:
        x += 50
        d += f" Q{x-25} {gy-r.uniform(4, 22):.0f} {x} {gy + r.uniform(-4, 6):.0f}"
    d += f" L{W + 40} {H} Z"
    return path(d, cols[0]) + vgrad(0, gy + 20, W, H - gy - 20, cols[0], cols[1]) + tufts(seed, gy + 10, H, 26, "#8aba5a")


def b1_sit(fn, x, gy, s=1.0, **k):
    """A man sitting on the ground: legs sink into the tall grass drawn over them."""
    return fn(x, gy + 78 * s, s, sit=True, **k)


def b1_bank_bg(sun=True, horizon=430):
    b = sky("noon") + (glow(1250, 150, 520, "#fff6cc", .55) if sun else "") + clouds(4, 3, 60, 200, "#ffffff", .35)
    b += hill(horizon - 40, "#a4b88a", 12, 18) + ryefield(horizon, 14, ("#e8d890", "#cdb458"), waves=False)
    b += "".join(path(f"M{x} {horizon + 20 + (x * 7) % 60} q60 -10 130 0", "none", "#f6e8a0", 4, op(.5)) for x in range(-60, W, 190))
    b += vgrad(0, 520, W, 80, "#aed2e6", "#6ea4cc") + "".join(line(100 + x, 540 + (x * 3) % 50, 220 + x, 540 + (x * 3) % 50, "#ffffff", 3, op(.6)) for x in range(0, 1500, 210))
    b += grass(590, ("#78a24c", "#3e6a30"), 4, 40)
    return b


def b1_goat(x, y, s=1.0, flip=1):
    b = ""
    for lx in (-44, -26, 30, 48):
        b += limb(f"M{lx} -60 L{lx + 2} -6", "#d8d2c4", 11) + ell(lx + 3, -4, 8, 5, INK)
    b += ell(0, -78, 66, 34, "#efe9dc") + path("M52 -92 C84 -118 96 -126 112 -120 C128 -112 124 -92 106 -84 C90 -76 70 -66 56 -54 Z", "#efe9dc")
    b += path("M104 -122 C100 -150 112 -156 112 -156 C108 -140 118 -136 116 -122 Z", "#7a6a50") + path("M-62 -92 C-80 -104 -84 -96 -84 -92", "none", "#efe9dc", 9)
    b += path("M110 -90 C112 -64 120 -60 116 -58", "none", "#c8c0b0", 6) + circ(112, -104, 3.5, INK)
    return g(b, x, y, s, flip)


def b1_grassband_blades(seed, x0, x1, y):
    r = R(seed)
    return "".join(path(f"M{x:.0f} {y} q{r.uniform(-14, 14):.0f} -50 {r.uniform(-30, 30):.0f} -{r.uniform(70, 120):.0f}", "none", r.choice(["#5a8a3a", "#78a248", "#4a7a30"]), 5) for x in [r.uniform(x0, x1) for _ in range(30)])


def b1_night_tint(o=.3):
    return rect(0, 0, W, H, "#0c1444", e=op(o))


def b1_moonroad(seed=3, moon_xy=(1230, 140)):
    b = vgrad(0, 0, W, 560, "#0c1030", "#2a3260") + "".join(circ(R(seed + i).uniform(0, W), R(seed + i + 50).uniform(0, 420), R(seed + i + 9).uniform(1.2, 2.6), "#f4efe0", op(f"{R(seed + i + 3).uniform(.4, 1):.2f}")) for i in range(70))
    b += ell(800, 150, 700, 60, "#c8d0f0", 'opacity=".12" transform="rotate(-14 800 150)"') + moon(*moon_xy, 52)
    b += hill(470, "#101a2a", seed, 18) + vgrad(0, 520, W, H - 520, "#2c3a4a", "#0e1620")
    b += path("M660 520 L900 520 L1500 H L150 H Z".replace("H", str(H)), "#58687a", e=op(.55))
    b += tufts(seed, 560, 900, 30, "#3a5a4a")
    return b


def b1_arbour_bg(seed=5, warm=False):
    r = R(seed)
    b = vgrad(0, 0, W, H, "#6a9a58", "#3a6034") if not warm else vgrad(0, 0, W, H, "#7a8a48", "#3a4a28")
    for _ in range(90):
        b += ell(r.uniform(0, W), r.uniform(0, 640), r.uniform(40, 90), r.uniform(18, 36), r.choice(["#4a7a40", "#5e8e4a", "#3a6232", "#76a05a"]), op(".8"))
    b += "".join(rect(x, 0, 26, 700, "#6a4a2e") for x in (60, 1500)) + rect(0, 70, W, 30, "#6a4a2e")
    for x in range(120, 1500, 120):
        b += line(x, 70, x - 30, 700, "#7a5a3a", 8, op(.6))
    b += spots(seed, 40, 100, 620, ["#fff3b0", "#f4e8a0"], 3, 8)
    b += rect(0, 700, W, 200, "#bba982") + tufts(seed, 720, 900, 12, "#8aaa5a")
    return b


def b1_arbour_table(x, y, w=460):
    return rect(x - w / 2, y, w, 18, "#8a6a42", 3) + rect(x - w / 2 + 16, y + 18, 16, 110, "#5a3e24") + rect(x + w / 2 - 32, y + 18, 16, 110, "#5a3e24")


def b1_clay_head(x, y, s=1.0, col="#c07a52"):
    return g(ell(0, -30, 30, 38, col) + rect(-8, -2, 16, 14, col) + path("M-22 -32 q10 -26 28 -18", "none", "#a8603c", 4) + rect(-30, 8, 60, 14, "#8a5a3a", 3), x, y, s)


# ---------------------------------------------------------------- chapter I
def lime_tree():
    b = b1_bank_bg() + tree(250, 690, 860, seed=3, leaf=LIME) + tree(520, 700, 640, seed=5, leaf=LIME)
    b += ell(480, 790, 620, 90, "#1f3a22", op(.3)) + b1_tall_grass(800, 21)
    b += b1_supine(bersenev, 960, 775, 1.05) + b1_prone(640, 855, 1.25) + b1_hat(1020, 835, 1.0)
    b += spots(2, 18, 640, 700, ["#f0d860"], 3, 5)
    return b


def shubin_talks():
    b = sky("noon") + glow(300, 200, 500, "#fff6cc", .5) + hill(450, "#a4b88a", 7, 14) + ryefield(500, 9, ("#e8d890", "#cdb458"), waves=False)
    b += vgrad(0, 590, W, 60, "#aed2e6", "#6ea4cc") + grass(640, ("#78a24c", "#3e6a30"), 6, 30)
    b += tree(1380, 900, 1180, seed=6, leaf=LIME) + ell(1000, 800, 700, 100, "#1f3a22", op(.3))
    b += b1_tall_grass(780, 22) + b1_supine(bersenev, 1480, 730, 1.15) + b1_prone(560, 870, 1.9)
    # a beetle climbing a blade
    b += path("M1010 900 Q1030 800 990 700", "none", "#4a8a38", 9) + path("M1030 900 Q1060 820 1090 740", "none", "#5a9a42", 8)
    b += g(ell(0, 0, 18, 12, "#1c2a2a") + circ(16, -4, 6, "#1c2a2a") + line(-6, 8, -14, 18, INK, 3) + line(6, 8, 14, 18, INK, 3) + ell(-2, -4, 10, 5, "#4a6a8a", op(.6)), 1012, 760, 1.3, 1)
    return b


def child_goat():
    b = sky("day") + clouds(2, 3, 80, 220) + hill(480, "#9aa86a", 31, 20) + ryefield(500, 5)
    b += grass(620, ("#7a9a50", "#4a6a38"), 33, 40) + path("M560 620 L740 620 L1300 H L200 H Z".replace("H", str(H)), "#d2bf94", e=op(.9))
    b += thatch_hut(1260, 560, .6) + fence(1020, 1600, 600) + tree(150, 640, 520, seed=34)
    b += g(path("M-60 0 C-40 -50 40 -50 60 0 Z", "#d8c070") + path("M-50 -4 C-30 -40 30 -40 50 -4", "none", "#b89a48", 5), 1000, 640, 1.1)
    b += line(660, 790, 930, 800, "#6a4a2a", 5) + b1_goat(1040, 860, 1.9, -1) + kid(620, 880, 2.3, 1, col="#8a5a4a")
    return b


def studio_bust():
    b = wall("#8a7a60", "#7a6a50", "#3a2a1c", 640) + window(1000, 70, 380, 330, ("#cfe0ea", "#f2efe0"), rain=False, seed=4, curtain=None, garden=False) + glow(1190, 280, 520, "#fff6d8", .35)
    # shelf with plaster casts
    b += rect(80, 230, 520, 14, "#4a2e1c") + rect(80, 410, 520, 14, "#4a2e1c")
    for i, x in enumerate((130, 230, 330, 440, 540)):
        b += ell(x, 190, 28, 36, "#ece6d6") + rect(x - 12, 218, 24, 14, "#ece6d6") + ell(x, 366, 26, 34, "#e2dccb") + rect(x - 12, 392, 24, 16, "#e2dccb") if i % 2 == 0 else \
            path(f"M{x-24} 230 L{x-10} 160 L{x+14} 160 L{x+26} 230 Z", "#ece6d6") + path(f"M{x-30} 410 L{x-14} 350 L{x+14} 350 L{x+30} 410 Z", "#e2dccb")
    # pedestal with an unfinished bust
    b += rect(840, 480, 150, 170, "#5a4430") + rect(820, 470, 190, 16, "#7a5a3a")
    b += path("M845 470 C850 400 880 380 915 380 C950 380 980 400 985 470 Z", "#c88a5a") + rect(900, 330, 30, 56, "#c88a5a") + ell(915, 290, 50, 62, "#cf9566")
    b += path("M868 262 C880 220 960 220 966 270 C950 250 900 244 868 262 Z", "#b07a4e") + "".join(path(f"M{x} {y} l16 6", "none", "#a8603c", 4) for x, y in ((880, 330), (930, 410), (870, 430)))
    b += g(rect(-40, -60, 80, 60, "#7a5a3a", 6) + ell(0, -60, 40, 10, "#3a2a1c") + path("M-34 -66 L34 -66 L24 -100 L-24 -100 Z", "#c88a5a"), 1250, 800, 1.2)
    b += shubin(520, 890, 1.8, 1, arm=[(26, 4), (8, -50)], arm2=[(-8, 62), (4, 112)])
    b += rect(1400, 600, 120, 60, "#6a4a2e") + ell(1460, 600, 60, 14, "#8a6a3a")
    return b


def lime_bees():
    b = b1_bank_bg()
    b += rect(980, 0, 90, 700, "#2c2018", 0, op(".9"))
    r = R(15)
    for _ in range(80):
        b += ell(r.uniform(-40, W + 40), r.uniform(-30, 250), r.uniform(60, 130), r.uniform(26, 48), r.choice(LIME))
    for i in range(24):
        x, y = r.uniform(60, W - 60), r.uniform(210, 330)
        b += line(x, y - 50, x, y, "#3a5a2a", 3) + "".join(circ(x + dx, y + dy, 8, "#f0d860") + circ(x + dx, y + dy, 3, "#fff6b0") for dx, dy in ((0, 0), (-12, 14), (12, 12), (0, 26)))
    b += ell(700, 820, 700, 70, "#1f3a22", op(.3)) + b1_tall_grass(800, 23)
    b += b1_supine(bersenev, 760, 820, 1.1) + b1_hat(1100, 850, .9)
    for x, y in ((340, 420), (560, 360), (880, 450), (1240, 390), (1420, 500), (260, 600)):
        b += g(ell(0, 0, 12, 8, "#3a2a14") + rect(-3, -8, 5, 16, "#f0c840") + ell(-4, -10, 9, 5, "#e8f0f6", op(.7)) + ell(6, -10, 9, 5, "#e8f0f6", op(.7)), x, y, 1.4)
    return b


def love_talk():
    b = b1_bank_bg() + tree(260, 690, 820, seed=9, leaf=LIME) + ell(560, 790, 640, 80, "#1f3a22", op(.3))
    b += b1_sit(bersenev, 600, 780, 1.55, arm=[(36, 50), (40, 0)]) + b1_sit(shubin, 1120, 790, 1.5, flip=-1, coat="#e8e2d0", arm=[(-44, 36), (-90, -4)])
    b += b1_tall_grass(800, 24)
    return b


def shubin_pacing():
    b = b1_bank_bg(horizon=450) + tree(1300, 700, 840, seed=10, leaf=LIME) + ell(1250, 800, 520, 80, "#1f3a22", op(.3))
    b += b1_sit(bersenev, 1150, 790, 1.4, flip=-1, arm=[(-36, 50), (-34, 0)]) + b1_tall_grass(810, 25)
    b += shubin(560, 880, 1.8, 1, coat="#e8e2d0", arm=[(40, 24), (92, -10)], arm2=[(-30, 50), (-50, 20)]) + b1_hat(300, 860, 1.0)
    return b


def shubin_sky():
    b = vgrad(0, 0, W, 760, "#5a96d6", "#cfe4f2") + glow(1300, 120, 600, "#ffffff", .5) + clouds(7, 6, 60, 380, "#ffffff", .8)
    b += hill(700, "#a4b88a", 17, 10) + ryefield(730, 18, ("#e8d890", "#cdb458"), waves=False) + grass(800, ("#78a24c", "#3e6a30"), 8, 20)
    b += path("M1300 -20 C1400 80 1560 120 1640 90 L1640 -20 Z", "#33582c") + "".join(ell(x, y, 80, 30, c) for x, y, c in ((1400, 60, "#3f6a34"), (1520, 120, "#4e7a3a"), (1280, 20, "#33582c")))
    b += shubin(720, 900, 2.15, 1, coat="#e8e2d0", tilt=-18, arm=[(46, -14), (96, -76)], arm2=[(-52, -4), (-96, -64)])
    b += b1_sit(bersenev, 1180, 840, 1.1, flip=-1, arm=[(-30, 40), (-30, 0)]) + b1_tall_grass(850, 26)
    return b


def insarov_room():
    b = wall("#5a4a3a", "#4e3e2e", "#2e2018", 640) + window(1130, 110, 260, 340, ("#0e1230", "#2a2c58"), rain=False, seed=3, curtain=None, garden=False) + moon(1260, 220, 30)
    # a wall map and a shelf of books
    b += rect(230, 150, 340, 250, "#d8caa0", 3) + path("M270 250 C320 190 380 200 420 240 C470 270 520 250 530 300 C500 340 420 330 380 350 C330 360 290 330 270 250 Z", "#9ab08a") + path("M300 280 L500 300", "none", "#8a2a2a", 3)
    b += rect(40, 450, 160, 190, "#3a2616") + books(52, 520, 4) + books(52, 600, 4)
    b += b1_arbour_table(840, 640, 560)[0:0] + rect(560, 630, 560, 22, "#6a4a2e") + rect(580, 652, 20, 190, "#4a2e1c") + rect(1060, 652, 20, 190, "#4a2e1c")
    b += glow(840, 540, 520, "#ffc873", .38) + lamp(900, 630, .9, "#3a8a5a", halo=False) + paper_sheet(760, 622, 110, 14, 0) + books(1000, 630, 3)
    b += insarov(620, 880, 1.65, 1, sit=True, seat="#4a2e1c", arm=[(52, 56), (110, 72)])
    return b


def leaving_lime():
    b = b1_bank_bg() + tree(210, 640, 700, seed=11, leaf=LIME) + ell(300, 700, 380, 50, "#1f3a22", op(.3))
    b += path("M300 640 L420 640 L1250 H L350 H Z".replace("H", str(H)), "#d2bf94", e=op(.9)) + b1_hat(300, 760, .8)
    b += shubin(700, 870, 1.6, 1, coat="#e8e2d0") + bersenev(1020, 880, 1.65, 1, arm=[(10, 60), (20, 100)])
    return b


# ---------------------------------------------------------------- chapter II
def river_walk():
    b = sky("day") + clouds(6, 4, 60, 240, "#ffffff", .5) + hill(400, "#6a8a5a", 41, 20)
    b += vgrad(0, 440, W, 250, "#9cc4dc", "#5a90b8") + "".join(path(f"M{100 + x} {470 + (x * 5) % 190} q30 -10 60 0 q30 10 60 0", "none", "#e8f4fa", 3, op(.6)) for x in range(0, 1500, 150))
    b += g(path("M-90 -30 C-60 0 60 0 90 -30 L70 -50 L-70 -50 Z", "#6a4a2a") + line(-90, -30, -120, -80, "#6a4a2a", 6), 1100, 560, 1.2)
    b += grass(660, ("#6a9448", "#3e6a30"), 41, 40) + path("M0 760 C400 700 1200 700 1600 760 L1600 900 L0 900 Z", "#cdbb90")
    b += tree(140, 660, 560, seed=42, leaf=("#5a8a5a", "#6a9a68", "#4a7a4c")) + tree(1500, 660, 520, seed=43, leaf=("#5a8a5a", "#6a9a68", "#4a7a4c"))
    b += shubin(620, 860, 1.55, 1, coat="#e8e2d0", arm=[(30, 40), (60, 20)]) + bersenev(930, 870, 1.55, 1) + b1_hat(780, 880, .7)
    return b


def zoya_path():
    b = sky("day") + clouds(8, 4, 60, 220, "#ffffff", .5) + hill(480, "#7a9a64", 44, 20) + grass(560, ("#6a9448", "#3e6a30"), 44, 40)
    b += tree(160, 640, 600, seed=45, leaf=("#4e7a3a", "#5e8a46", "#3a6a30")) + tree(1480, 660, 560, seed=46, leaf=("#4e7a3a", "#5e8a46", "#3a6a30"))
    b += path("M640 560 L860 560 L1300 H L200 H Z".replace("H", str(H)), "#d2bf94", e=op(.9))
    b += bersenev(280, 880, 1.5, 1) + shubin(640, 890, 1.65, 1, arm=[(26, 36), (10, 8)], arm2=[(-16, 40), (16, 6)])
    zx, zy, zs = 1180, 890, 1.6
    b += zoya(zx, zy, zs, -1, arm=[(-16, 30), (-30, 44)])
    k = zs * .86
    b += g(path("M-2 -214 L-34 -418", "none", "#8a6a4a", 5) + path("M-120 -388 Q-30 -490 70 -388 Q20 -404 -34 -392 Q-84 -404 -120 -388 Z", "#e88aa8") + path("M-34 -392 L-34 -420", "none", "#8a6a4a", 4), zx + 20 * zs, zy, k, -1)
    b += g(ell(5, -330, 66, 13, "#e8d8a0") + path("M-30 -332 Q5 -388 40 -332 Z", "#e8d8a0") + rect(-30, -342, 70, 8, "#e88aa8"), zx, zy, k, -1)
    return b


def pink_dacha():
    b = sky("day") + clouds(9, 3, 60, 200, "#ffffff", .5) + hill(470, "#7a9a64", 47, 18) + grass(560, ("#6a9448", "#3e6a30"), 47, 40)
    b += tree(120, 660, 620, seed=48, leaf=("#4e7a3a", "#5e8a46", "#3a6a30")) + tree(1500, 680, 600, seed=49, leaf=("#4e7a3a", "#5e8a46", "#3a6a30")) + tree(560, 560, 400, seed=50, leaf=("#4e7a3a", "#5e8a46", "#3a6a30"))
    h = rect(-230, -190, 460, 190, "#e8b0b8") + rect(-120, -330, 240, 150, "#eeb8c0") + path("M-150 -326 L0 -430 L150 -326 Z", "#7a4a3a") + path("M-260 -186 L-160 -250 L160 -250 L260 -186 Z", "#7a4a3a")
    h += "".join(rect(x, -150, 56, 70, "#fbf4e4") + rect(x + 6, -144, 44, 58, "#9ab0c0") for x in (-190, 130)) + rect(-30, -296, 60, 80, "#fbf4e4") + rect(-24, -290, 48, 68, "#9ab0c0")
    h += rect(-36, -130, 72, 130, "#fbf4e4") + rect(-28, -122, 56, 122, "#6a4630") + rect(-60, 0, 120, 14, "#cfc0a0")
    b += g(h, 1000, 700, 1.15) + fence(130, 560, 770) + rect(560, 700, 14, 70, "#6a5236") + rect(700, 700, 14, 70, "#6a5236")
    b += rect(250, 650, 200, 12, "#6a4a2e") + rect(262, 662, 10, 56, "#6a4a2e") + rect(428, 662, 10, 56, "#6a4a2e")
    b += elena(340, 702, 1.2, 1, sit=True, arm=[(18, 60), (30, 82)])
    b += path("M640 700 L1000 700 L1200 H L400 H Z".replace("H", str(H)), "#d2bf94", e=op(.9))
    b += zoya(640, 860, 1.4, 1, arm=[(30, 30), (60, -20)]) + anna(1010, 840, 1.6, 1, arm=[(26, -26), (18, -96)])
    b += g(ell(0, 0, 36, 20, "#fbf8ee") + path("M-30 6 q30 10 60 0", "none", "#c8c0b0", 3), 1030, 840 - 440 * 1.6 * .98 + 24, 1.0)
    return b


# ---------------------------------------------------------------- chapter III
def ball():
    b = wall("#d8c8a0", "#c8b88a", "#8a6a3a", 640)
    b += "".join(rect(x, 0, 60, 640, "#f2ead2") + rect(x - 10, 0, 80, 26, "#e0d3b0") + rect(x - 10, 620, 80, 22, "#e0d3b0") for x in (60, 520, 1020, 1480))
    b += vgrad(0, 640, W, 260, "#a8803c", "#6a4a24") + "".join(line(800 + (x - 800) * .5, 640, x, H, "#5a3a1a", 3, op(.3)) for x in range(-600, 2300, 150))
    b += "".join(glow(x, 130, 330, "#ffe6a0", .65) + line(x, 0, x, 90, "#4a3a22", 4) + ell(x, 100, 52, 14, "#d9a850") for x in (280, 800, 1320))
    for i, (xx, c1, c2) in enumerate(((220, "#6a3a3a", "#8ab0a0"), (480, "#3a4a6a", "#d8a0a0"), (1130, "#4a3a2a", "#b0a0d0"), (1400, "#2a2a3a", "#e0c890"))):
        b += man(xx, 740, .95, 1 if i % 2 == 0 else -1, coat=c1, hair="#4a3020", arm=[(30, 20), (70, 10)]) + woman(xx + (60 if i % 2 == 0 else -60), 745, .9, -1 if i % 2 == 0 else 1, dress=c2, hair="#7a5a30", arm=[(-30, 20), (-60, 10)])
    b += nikolai(660, 880, 1.6, 1, tall=1.0, arm=[(36, 24), (84, 8)], arm2=[(40, 20), (120, 0)]) + anna(900, 880, 1.6, -1, arm=[(-30, 24), (-70, 14)])
    return b


def cards_widow():
    b = wallroom("#8a8460", "#7c7656", lit=True, night=True, seed=61, rugcol="#4a2a2c", curtain="#4a3a3a", wx=1200)
    b += lamp(800, 650, 1.0, "#c86a3c") + g(table(0, 0, 560, 160, "#2e5a40"), 800, 660, 1.0)
    b += nikolai(300, 840, 1.55, 1, sit=True, seat="#4a2e1c", arm=[(36, 54), (84, 46)])
    b += woman(1300, 850, 1.45, -1, sit=True, seat="#4a2e1c", dress="#5a6a4a", hair="#a8885a", style="bun", wide=1.3, arm=[(-30, 50), (-80, 46)])
    b += "".join(rect(x, 650, 28, 16, "#f4efe2", 2) for x in (700, 744, 790, 840, 884, 930))
    b += g(rect(-12, -70, 24, 70, "#2a3a2a", 4), 1000, 676, 1.0)
    return b


def anna_alone():
    b = drawing_room(False, 62)
    b += anna(560, 840, 1.6, 1, sit=True, seat="#5a2e34", tilt=6, arm=[(26, 8), (18, -34)])
    b += g(ell(0, 0, 26, 18, "#fbf8ee"), 560 + 24 * 1.6, 840 - (108 + 112 + 70) * 1.6 * .98, 1.0)
    b += elena(900, 890, 1.65, -1, arm=[(-20, 40), (-120, 8)])
    return b


def shubin_youth():
    b = sky("day") + clouds(10, 4, 60, 240, "#ffffff", .5) + hill(470, "#7a9a64", 51, 20) + grass(560, ("#6a9448", "#3e6a30"), 51, 50)
    b += tree(130, 660, 600, seed=52, leaf=("#4e7a3a", "#5e8a46", "#3a6a30")) + tree(1480, 680, 560, seed=53, leaf=("#4e7a3a", "#5e8a46", "#3a6a30"))
    b += thatch_hut(1180, 640, .7) + fence(1000, 1600, 700)
    b += g(rect(-40, -80, 80, 80, "#5a4430") + ell(0, -80, 40, 10, "#3a2a1c") + ell(0, -150, 46, 58, "#ece6d6") + path("M-30 -130 C-34 -90 34 -90 30 -130 Z", "#d8d0bc") + rect(-12, -100, 24, 24, "#ece6d6") + ell(-14, -158, 8, 5, "#8a8478") + ell(14, -158, 8, 5, "#8a8478"), 380, 780, 1.3)
    b += rect(560, 740, 200, 36, "#6a4a2e", 14) + shubin(660, 790, 1.4, 1, sit=True, arm=[(40, 40), (86, 56)])
    b += paper_sheet(768, 670, 90, 120, -14)
    b += peasantwoman(1100, 880, 1.6, -1, arm=[(-10, 70), (0, 110)])
    b += b1_hat(900, 860, .8, "#d8c890")
    return b


# ---------------------------------------------------------------- chapter IV
def dinner_table():
    b = wallroom("#9a8e70", "#8a7e60", lit=True, night=False, seed=71, wx=1180)
    ppl = ((200, anna, 1, {}), (440, zoya, 1, {}), (690, shubin, -1, dict(arm=[(-30, 40), (-60, 20)])), (990, elena, 1, {}), (1240, bersenev, -1, {}))
    for x, fn, fl, kw in ppl:
        b += fn(x, 800, 1.2, fl, sit=True, seat="#5a3a2a", **kw)
    b += g(table(0, 0, 1300, 200, "#f0e8d8"), 800, 650, 1.0)
    b += "".join(plate(x, 668, "#b8602c", .75) for x in (300, 520, 740, 950, 1150, 1330)) + candle(800, 650, 1.0) + g(ell(0, -10, 40, 22, "#e8e2d0") + rect(-30, -50, 60, 26, "#cfc8b4"), 620, 660, 1.0)
    return b


def arbour():
    b = b1_arbour_bg(5) + b1_arbour_table(800, 600)
    b += elena(380, 830, 1.5, 1, sit=True, seat="#6a4a2a", arm=[(18, 60), (40, 70)]) + bersenev(620, 830, 1.4, 1, sit=True, seat="#6a4a2a", arm=[(30, 60), (50, 72)], arm2=[(10, 70), (40, 80)])
    b += b1_arbour_table(800, 600)[0:0] + shubin(1190, 880, 1.6, -1, arm=[(-34, 54), (-76, 100)])
    b += g(ell(0, -22, 26, 34, "#c07a52") + rect(-10, 0, 20, 12, "#c07a52") + path("M-24 -34 q16 -36 40 -4", "#a8603c"), 880, 600, 1.0)
    return b


def father_schelling():
    b = b1_arbour_bg(6)
    b += rect(520, 640, 560, 20, "#8a6a42", 3) + rect(550, 660, 18, 120, "#5a3e24") + rect(1030, 660, 18, 120, "#5a3e24")
    b += elena(390, 860, 1.85, 1, sit=True, seat="#6a4a2a", tilt=-4, arm=[(30, 56), (62, 40)]) + bersenev(1160, 860, 1.8, -1, sit=True, seat="#6a4a2a", tilt=6, arm=[(-30, 70), (-30, 140)], arm2=[(-20, 70), (-20, 140)])
    b += shubin(1480, 810, 1.0, -1, sit=True, seat="#6a4a2a", arm=[(-10, 70), (-30, 60)], coat="#7a4a2c") + paper_sheet(780, 626, 80, 18, 0) + books(720, 640, 2)
    b += g(circ(0, 0, 1, "none"), 0, 0)
    return b


def quarrel():
    b = b1_arbour_bg(7, warm=True) + rect(0, 0, W, H, "#e08a3a", e=op(.18))
    b += rect(560, 620, 560, 20, "#8a6a42", 3) + rect(590, 640, 18, 130, "#5a3e24") + rect(1070, 640, 18, 130, "#5a3e24")
    b += elena(1220, 870, 1.65, -1, sit=True, seat="#6a4a2a", arm=[(-18, 56), (-50, 70)])
    b += b1_clay_head(840, 622, 1.4)
    b += shubin(560, 890, 1.85, 1, arm=[(26, -14), (46, -92)]) + bersenev(1470, 890, 1.5, -1, tilt=-3)
    return b


def garden_walk():
    b = garden_alley("day", 63) + spots(63, 36, 560, 880, ["#fff3b0", "#f4e8a0"], 4, 9)
    b += bersenev(640, 900, 1.65, 1, arm=[(30, 56), (62, 60)]) + elena(900, 890, 1.6, 1, tilt=-3, arm=[(-18, 56), (-60, 70)])
    return b


# ---------------------------------------------------------------- chapter V
def locked_door():
    b = vgrad(0, 0, W, 560, "#0c1030", "#2a3260") + "".join(circ(R(80 + i).uniform(0, W), R(130 + i).uniform(0, 300), R(90 + i).uniform(1.2, 2.6), "#f4efe0", op(f"{R(40 + i).uniform(.4, 1):.2f}")) for i in range(60))
    b += ell(800, 120, 760, 50, "#c8d0f0", 'opacity=".14" transform="rotate(-8 800 120)"') + moon(1380, 130, 44)
    b += tree(120, 700, 640, seed=81, leaf=NIGHT_LEAF) + tree(1500, 720, 600, seed=82, leaf=NIGHT_LEAF)
    b += rect(260, 190, 1000, 540, "#5a3a44") + path("M230 196 L330 100 L1190 100 L1290 196 Z", "#2e2028") + rect(0, 730, W, 170, "#1a2a2a") + tufts(8, 740, 900, 24, "#3a5a4a")
    b += rect(940, 300, 160, 190, "#1a1418") + line(1020, 300, 1020, 490, "#5a3a44", 8) + rect(930, 490, 180, 14, "#7a5a50") + rect(1000, 240, 12, 0, "#000")
    b += rect(560, 380, 150, 350, "#3a2418") + rect(580, 400, 110, 130, "#2e1c12") + circ(676, 560, 8, GOLD) + rect(540, 720, 190, 22, "#8a7a68") + moon(0, 0, 0, 0)
    b += rect(260, 190, 1000, 540, "#3a4a8a", e=op(.18)) + path("M1100 600 L1500 900 L760 900 Z", "#c8d0f0", e=op(.07))
    b += bersenev(450, 880, 1.7, 1, arm=[(34, 30), (86, 4)]) + b1_night_tint(.18)
    return b


def night_road():
    b = b1_moonroad(3) + tree(1330, 760, 760, seed=83, leaf=NIGHT_LEAF) + ell(1330, 780, 280, 38, "#04060e", op(.88)) + tree(160, 700, 580, seed=84, leaf=NIGHT_LEAF)
    b += bersenev(620, 870, 1.65, 1, tilt=8, arm=[(14, 70), (24, 112)]) + shubin(1180, 840, 1.55, -1, coat="#e8e2d0", arm=[(-30, 50), (-60, 20)], arm2=[(30, 50), (50, 20)])
    return b + b1_night_tint(.12)


def in_love():
    b = b1_moonroad(5, (1380, 150)) + tree(800, 800, 900, seed=85, leaf=NIGHT_LEAF) + rect(0, 0, 0, 0, "#000")
    b += bersenev(560, 890, 1.95, 1, tilt=-6, arm=[(8, 60), (16, 100)], arm2=[(-14, 60), (-4, 100)]) + shubin(1020, 880, 1.8, -1, coat="#e8e2d0", arm=[(-40, 36), (-100, 20)], arm2=[(-14, 62), (-6, 112)])
    return b + b1_night_tint(.1)


def shubin_weeps():
    b = b1_moonroad(7, (1180, 120)) + tree(1470, 740, 720, seed=86, leaf=NIGHT_LEAF) + tree(120, 720, 640, seed=87, leaf=NIGHT_LEAF)
    b += b1_sit(shubin, 980, 800, 1.8, coat="#e8e2d0", arm=[(26, 10), (6, -50)], arm2=[(-16, 10), (-4, -46)], tilt=14)
    b += b1_tall_grass(830, 27, ("#2c4a3a", "#14281e")) + bersenev(520, 890, 1.8, 1, tilt=8, arm=[(14, 70), (24, 112)])
    return b + b1_night_tint(.14)


def shop_light():
    b = vgrad(0, 0, W, 560, "#0a0e2a", "#222a50") + "".join(circ(R(90 + i).uniform(0, W), R(190 + i).uniform(0, 350), R(99 + i).uniform(1.2, 2.4), "#f4efe0", op(f"{R(30 + i).uniform(.4, 1):.2f}")) for i in range(50))
    b += hill(470, "#0e1a22", 88, 14) + vgrad(0, 560, W, H - 560, "#26323a", "#0c141a")
    b += rect(260, 280, 560, 380, "#4a3a30") + path("M230 286 L330 190 L750 190 L850 286 Z", "#2a2220") + rect(300, 330, 150, 220, "#1c1814") + rect(640, 330, 130, 220, "#1c1814") + rect(500, 380, 90, 280, "#ffcf70")
    b += path("M540 600 L1500 640 L1500 900 L420 900 Z", "#e8c070", e=op(.5)) + path("M520 400 L1000 120 L1600 120 L1600 420 Z", "#ffd88a", e=op(.1)) + glow(545, 520, 260, "#ffc873", .6)
    b += rect(480, 660, 130, 22, "#6a5a48") + "".join(path(f"M{x} 670 l0 -0", "none", INK, 1) for x in (0,))
    for tx, sd in ((230, 91), (960, 92)):
        b += rect(tx - 12, 360, 24, 400, "#d8d8cc") + "".join(rect(tx - 12, 400 + k * 90, 24, 8, "#3a3a38") for k in range(4))
        r = R(sd)
        for _ in range(26):
            b += ell(tx + r.uniform(-130, 150), r.uniform(120, 360), r.uniform(40, 86), r.uniform(24, 44), r.choice(["#c8e0a0", "#a8c880", "#e0f0c0", "#7a9a60"]), op(".85"))
    b += peasant(545, 700, 1.6, 1, wide=1.75, apron=True, coat="#8a7a5a", beard=None, arm=[(0, 60), (0, 100)])
    b += maid(930, 880, 1.65, -1, hair="#b83a30", arm=[(-20, 50), (-30, 90)])
    b += shubin(1220, 890, 1.6, -1, coat="#e8e2d0", arm=[(-40, 40), (-90, 8)]) + bersenev(1470, 900, 1.65, -1)
    return b + b1_night_tint(.14)


def bersenev_piano():
    b = wall("#4a3e34", "#3e3228", "#241810", 640) + window(180, 110, 240, 320, ("#0e1230", "#2a2c58"), rain=False, seed=5, curtain="#3a2a2a", garden=False) + moon(300, 210, 28)
    b += rect(980, 140, 480, 14, "#4a2e1c") + books(1020, 154, 4) + books(1180, 154, 4) + rect(980, 330, 480, 14, "#4a2e1c") + books(1010, 344, 4) + books(1300, 344, 3)
    b += piano(1000, 700, 1.5) + g(rect(-30, -50, 60, 50, "#4a2e1c", 4) + ell(0, -50, 30, 8, "#6a4a2a"), 700, 740, 1.2)
    b += bersenev(640, 790, 1.5, 1, sit=True, seat="#4a2e1c", tilt=6, arm=[(50, 40), (100, 66)], coat="#26282e")
    b += g(rect(-40, -60, 80, 60, "#5a4430", 4), 1380, 860, 1.4) + candle(1380, 800, 1.2) + g(rect(-24, -8, 48, 8, "#8a2a2a") + rect(-22, -16, 44, 8, "#2a4a5a"), 1380, 780 - 20, 1.2)
    b += glow(1380, 720, 520, "#ffc873", .3)
    return b


# ---------------------------------------------------------------- the lists
SCENES_1 = [
    ("I", 1, "101_lime_tree", lime_tree),
    ("I", 3, "102_shubin_talks", shubin_talks),
    ("I", 16, "103_child_goat", child_goat),
    ("I", 22, "104_studio_bust", studio_bust),
    ("I", 29, "105_lime_bees", lime_bees),
    ("I", 31, "106_love_talk", love_talk),
    ("I", 38, "107_shubin_pacing", shubin_pacing),
    ("I", 43, "108_shubin_sky", shubin_sky),
    ("I", 60, "109_insarov_room", insarov_room),
    ("I", 68, "110_leaving_lime", leaving_lime),
    ("II", 1, "111_river_walk", river_walk),
    ("II", 11, "112_zoya_path", zoya_path),
    ("II", 24, "113_pink_dacha", pink_dacha),
    ("III", 1, "114_ball", ball),
    ("III", 2, "115_cards_widow", cards_widow),
    ("III", 3, "116_anna_alone", anna_alone),
    ("III", 4, "117_shubin_youth", shubin_youth),
    ("IV", 1, "118_dinner_table", dinner_table),
    ("IV", 6, "119_arbour", arbour),
    ("IV", 20, "120_father_schelling", father_schelling),
    ("IV", 39, "121_quarrel", quarrel),
    ("IV", 50, "122_garden_walk", garden_walk),
    ("V", 1, "123_locked_door", locked_door),
    ("V", 11, "124_night_road", night_road),
    ("V", 18, "125_in_love", in_love),
    ("V", 35, "126_shubin_weeps", shubin_weeps),
    ("V", 44, "127_shop_light", shop_light),
    ("V", 46, "128_bersenev_piano", bersenev_piano),
]

PART_ART_1 = {"I": "101_lime_tree", "II": "113_pink_dacha", "III": "114_ball", "IV": "119_arbour", "V": "124_night_road"}

FIGURES_1 = [
    {"part": "I", "after": 15, "art": "103_child_goat", "caption": "The child with the goat", "caption_ru": "Ребёнок с козой"},
    {"part": "I", "after": 43, "art": "108_shubin_sky", "caption": "Shubin and the thirst for happiness", "caption_ru": "Шубин и жажда счастья"},
    {"part": "II", "after": 23, "art": "112_zoya_path", "caption": "Zoya with her pink parasol", "caption_ru": "Зоя с розовым зонтиком"},
    {"part": "III", "after": 3, "art": "116_anna_alone", "caption": "Anna Vasilyevna and her daughter", "caption_ru": "Анна Васильевна и её дочь"},
    {"part": "IV", "after": 19, "art": "118_dinner_table", "caption": "The Stakhovs' dinner at Kuntsevo", "caption_ru": "Обед у Стаховых в Кунцеве"},
    {"part": "IV", "after": 45, "art": "121_quarrel", "caption": "Shubin loses his temper", "caption_ru": "Шубин вспылил"},
    {"part": "V", "after": 20, "art": "125_in_love", "caption": "“With you!”", "caption_ru": "«В вас!»"},
    {"part": "V", "after": 44, "art": "127_shop_light", "caption": "Anushka at the little shop", "caption_ru": "Анушка у лавочки"},
]

#!/usr/bin/env python3
"""The illustrations of The Diary of a Superfluous Man: art/*.svg (1600x900) and the two covers (3000x3000). Flat colour figures; the same few people look the same
everywhere: Chulkaturin thin and pale in a dark frock coat; Liza slender, light-brown hair, in white or soft blue; Prince N. tall, in a dark blue uniform with a small
moustache; Ozhogin stout and bald, in a brown coat; his wife small and grey, in plum; Bizmyonkov small and fair; Koloberdyaev a lancer with black moustaches;
Terentyevna the old nurse in a dark kerchief. Run in this folder: it writes art/*.svg (render.py makes the PNGs)."""
import math, os
from artlib import *

PEOPLE_SEED = 7


# ---------------------------------------------------------------- the people
def chulk(x, y, s=1.0, flip=1, **k):
    k.setdefault("coat", "#3a3640")
    return man(x, y, s, flip, hair=BROWN, style="short", wide=.9, **k)


def prince(x, y, s=1.0, flip=1, **k):
    k.setdefault("coat", "#26365a")
    return man(x, y, s, flip, hair="#3a2618", style="short", moust="#3a2618", tall=1.08, wide=1.0, shirt="#f4efe2", **k)


def ozhogin(x, y, s=1.0, flip=1, **k):
    k.setdefault("coat", "#6a4a3a")
    return man(x, y, s, flip, hair=GREY, style="bald", wide=1.32, tall=.95, **k)


def mme(x, y, s=1.0, flip=1, **k):
    k.setdefault("dress", "#6a4a5a")
    return woman(x, y, s, flip, hair=GREY, style="bun", wide=1.25, **k)


def bizm(x, y, s=1.0, flip=1, **k):
    k.setdefault("coat", "#5c5a46")
    return man(x, y, s, flip, hair="#ead29a", style="short", tall=.9, wide=.88, **k)


def kolo(x, y, s=1.0, flip=1, **k):
    k.setdefault("coat", "#2f4a6a")
    return man(x, y, s, flip, hair=DARK, style="short", moust=DARK, wide=1.15, **k)


def liza(x, y, s=1.0, flip=1, dress="#d6deea", **k):
    return woman(x, y, s, flip, dress=dress, hair="#a8743c", style="long", **k)


def nurse(x, y, s=1.0, flip=1, **k):
    k.setdefault("dress", "#4a3a3a")
    return woman(x, y, s, flip, hair="#6a5a7a", style="scarf", wide=1.1, **k)


def boy(x, y, s=1.0, flip=1, **k):
    return child(x, y, s, flip, col="#5a7aa8", hair=BROWN, **k)


# ---------------------------------------------------------------- things
def chair(x, y, s=1.0, col="#4a2e1c", flip=1):
    return g(rect(-40, -90, 80, 14, col, 5) + rect(-38, -76, 10, 76, col) + rect(28, -76, 10, 76, col) + rect(-42, -200, 12, 118, col, 5), x, y, s, flip)


def desk(x, y, w=520, top="#4a2e1c"):
    """y = the top surface."""
    b = rect(x - w / 2, y, w, 22, top, 4) + rect(x - w / 2 + 20, y + 22, 26, 150, top) + rect(x + w / 2 - 46, y + 22, 26, 150, top) + rect(x - w / 2 + 46, y + 22, w - 92, 60, "#3a2216")
    b += rect(x - w / 2 + 60, y - 6, 120, 8, "#efe6d2", 2) + rect(x - w / 2 + 66, y - 12, 112, 8, "#e0d4b8", 2) + line(x + 40, y - 4, x + 120, y - 40, "#e8e0cc", 4)
    return b


def notebook(x, y, s=1.0, torn=False):
    b = path("M-44 0 L0 -10 L44 0 L44 -24 L0 -34 L-44 -24 Z", "#efe6d2") + line(0, -34, 0, -10, "#a89878", 3)
    b += "".join(line(-36, -20 + i * 5, -6, -26 + i * 5, "#6a5a48", 1.5) + line(6, -26 + i * 5, 36, -20 + i * 5, "#6a5a48", 1.5) for i in range(3))
    if torn:
        b += path("M30 -30 L56 -52 L60 -36 L44 -26 Z", "#e6dcc0")
    return g(b, x, y, s)


def icons(x, y, s=1.0):
    return g(rect(-46, -76, 92, 118, "#3a2216", 4) + rect(-36, -66, 72, 98, "#a8802a") + circ(0, -46, 15, "#e4b89a") + rect(-18, -30, 36, 54, "#6e2a2c") + rect(-30, 56, 60, 6, "#6a4a2a")
             + glow(0, 70, 60, "#ffc873", .7) + path("M0 70 C6 62 4 58 0 56 C-4 58 -6 62 0 70 Z", "#ffd04a"), x, y, s)


def stove(x, y, s=1.0, fire=False):
    b = rect(-90, -330, 180, 330, "#d8cfba") + rect(-98, -340, 196, 18, "#c4b8a0", 3) + "".join(line(-90, -330 + i * 66, 90, -330 + i * 66, "#bfb39a", 3) for i in range(1, 5))
    b += rect(-34, -90, 68, 56, "#2a1a14", 5)
    if fire:
        b += glow(0, -60, 160, "#ff9a3a", .6) + path("M-18 -36 C-24 -60 -4 -66 0 -86 C14 -66 22 -52 14 -36 Z", "#ffb040")
    return g(b, x, y, s)


def bed(x, y, s=1.0, quilt="#6a2c34", sheet="#e6dfcf", flip=1):
    return g(rect(-180, -120, 360, 34, "#4a2e1c", 6) + rect(-190, -190, 16, 190, "#4a2e1c") + rect(174, -150, 16, 150, "#4a2e1c") + rect(-170, -150, 340, 70, sheet, 14)
             + path("M-60 -140 C-20 -170 140 -170 170 -140 L170 -86 L-60 -86 Z", quilt) + ell(-120, -154, 52, 20, "#f4efe2"), x, y, s, flip)


def snowfall(seed, n=140, o=.85, x0=0, x1=W, y0=0, y1=H):
    r = R(seed)
    return "".join(circ(r.uniform(x0, x1), r.uniform(y0, y1), r.uniform(2, 5.5), "#fff", op(f"{r.uniform(.4, o):.2f}")) for _ in range(n))


def bird(x, y, s=1.0, flip=1, breast="#c4503c", back="#3a3a44"):
    return g(ell(0, 0, 22, 14, back) + ell(6, 6, 14, 9, breast) + circ(20, -9, 10, back) + path("M28 -10 L38 -7 L28 -4 Z", "#d9a23a") + path("M-18 -2 L-42 6 L-38 -6 Z", back) + circ(23, -11, 2, "#fff"), x, y, s, flip)


def dog(x, y, s=1.0, flip=1, col="#9a7a52"):
    b = ell(0, -48, 62, 30, col) + ell(-52, -52, 18, 11, col, 'transform="rotate(-20 -52 -52)"') + circ(56, -76, 26, col) + path("M70 -92 L96 -72 L74 -64 Z", "#6a4a2c") + path("M44 -98 L40 -72 L58 -96 Z", "#6a4a2c")
    b += circ(66, -80, 3.5, INK) + circ(86, -72, 4, INK) + "".join(rect(a, -34, 14, 36, col, 5) for a in (-42, -18, 22, 44))
    return g(b, x, y, s, flip)


def pistol(x, y, s=1.0, flip=1):
    return g(path("M0 0 L60 -8 L64 0 L18 14 L16 30 L2 28 Z", "#3a2e28") + rect(46, -10, 70, 8, "#9a9aa6", 2), x, y, s, flip)


def mirror(x, y, w, h):
    return rect(x - 18, y - 18, w + 36, h + 36, GOLD, 10) + rect(x - 6, y - 6, w + 12, h + 12, "#8a6a2a", 6) + vgrad(x, y, w, h, "#8da0a8", "#4d5e64")


def sofa(x, y, w=380, col="#5a2e34", flip=1):
    return g(rect(-w / 2, -150, w, 120, col, 22) + rect(-w / 2 - 22, -118, 52, 118, col, 18) + rect(w / 2 - 30, -118, 52, 118, col, 18) + rect(-w / 2 + 20, -60, w - 40, 56, "#6e3a40", 14), x, y, 1, flip)


def lion(x, y, s=1.0):
    b = rect(-48, -40, 96, 40, "#bdb09a", 3) + path("M-34 -40 C-40 -88 -20 -118 0 -118 C26 -118 40 -90 34 -40 Z", "#d4c8b0") + circ(2, -120, 28, "#d4c8b0") + circ(2, -120, 40, "none", 'stroke="#bdb09a" stroke-width="12"')
    b += path("M14 -120 L46 -112 L36 -100 Z", "#d4c8b0") + circ(10, -128, 3, INK) + path("M-18 -40 L-18 -70 M18 -40 L18 -70", "none", "#bdb09a", 14)
    return g(b, x, y, s)


def drawing_room(seed=1, warm=False, lamp_on=False):
    b = wall("#8a8460" if not warm else "#8c6a4c", "#7c7656" if not warm else "#7e5e42", "#3a251c", 640)
    b += window(1090, 100, 300, 360, ("#aebcc8", "#dce0dc"), rain=False, seed=seed, curtain="#6a3040", garden=False) + frame(160, 150, 210, 160, "#5a4a60") + frame(430, 170, 150, 120, "#4a5a50")
    b += rug(760, 830, 700, "#5a2a3c")
    if lamp_on:
        b += glow(800, 420, 560, "#ffc873", .35)
    return b


def study_base(sky=("#9aa2aa", "#c8ccd0"), snow=False, rain_=False, warm=False, curtain="#4a3a50", seed=2, fire=True):
    b = wall("#6a5c48" if not warm else "#7a6040", "#5e5040" if not warm else "#6c5236", "#33211a", 650)
    b += window(520, 90, 460, 400, sky, rain=rain_, seed=seed, curtain=curtain, garden=False)
    b += rect(520, 380, 460, 110, "#d8d8d4" if sky[0] != "#6a88b0" else "#7a8a6a") if snow else ""
    if snow:
        b += snowfall(seed, 90, .9, 530, 970, 100, 480)
    b += stove(190, 700, 1.15, fire) + icons(1290, 330, 1.2) + bookshelf(1430, 700)
    return b


def bookshelf(x, y):
    b = rect(-90, -420, 180, 420, "#3a2216", 4)
    r = R(int(x))
    for k in range(5):
        b += rect(-80, -410 + k * 82, 160, 6, "#2a180e")
        cx = -78
        while cx < 70:
            w = r.uniform(12, 24)
            b += rect(cx, -405 + k * 82 + r.uniform(0, 10), w - 3, 70, r.choice(["#7a2c34", "#3a4a6a", "#5a5a3a", "#8a6a3a", "#4a3a5a"]))
            cx += w
    return g(b, x, y, 1)


# ---------------------------------------------------------------- the pictures
def study_doctor():
    b = study_base(("#9aa2aa", "#c8ccd0"), seed=11)
    b += rug(760, 840, 560, "#4a3040")
    b += desk(760, 590, 520) + chair(690, 780, 1.15, flip=1)
    b += chulk(730, 800, 1.3, -1, sit=True, arm=[(30, 70), (60, 50)], arm2=[(20, 80), (50, 70)]) + notebook(780, 592, 1.0) + candle(930, 590, .8)
    b += kolo(1130, 840, 1.0, 1, coat="#20202a", hair="#8a8a8a", moust=None, style="bald", wide=1.1) if False else ""
    doc = man(0, 0, 1.0, 1, coat="#1e1e28", hair=GREY, style="bald", beard=(GREY, 44), wide=1.15, arm=[(30, 60), (40, 110)])
    b += g(doc, 1180, 850, 1.28, -1) + rect(1090, 705, 62, 44, "#2a1a14", 6) + line(1100, 706, 1140, 706, GOLD, 4)
    return b


def parents():
    b = wall("#7a5c48", "#6c4e3c", "#3a251c", 640) + window(130, 110, 260, 340, ("#b8c0c8", "#dcdcd4"), rain=False, seed=21, curtain="#5a3a4a", garden=False)
    b += rug(800, 830, 640, "#4a3040") + glow(1200, 380, 460, "#ffc873", .3)
    b += lamp(1260, 560, 1.1, "#c8603c") + desk(1260, 560, 260)[0:0]
    b += rect(1130, 560, 260, 18, "#4a2e1c", 4) + rect(1150, 578, 20, 120, "#4a2e1c") + rect(1350, 578, 20, 120, "#4a2e1c")
    b += man(480, 850, 1.45, 1, coat="#5a5040", hair=BROWN, style="short", sit=True, seat="#3a2216", arm=[(60, 70), (96, 60)], arm2=[(40, 80), (80, 76)], tilt=-8)
    b += boy(580, 850, 1.7, 1, arm=[(10, 40), (-8, 70)])
    b += woman(1010, 868, 1.6, -1, dress="#2a2430", hair="#5a4a40", style="bun", arm=[(18, 60), (-10, 96)], arm2=[(-4, 62), (-24, 92)])
    b += path("M780 470 C790 420 860 420 870 470 L862 600 L788 600 Z", "none")
    return b


def sparrow_window():
    b = wall("#8c7a5c", "#7c6a50", "#3a251c", 660)
    b += window(300, 80, 700, 520, ("#7eb4e2", "#d8ecf4"), rain=False, seed=31, curtain="#8a6a3a", garden=False)
    b += rect(314, 440, 672, 150, "#f0f2f4") + "".join(ell(340 + i * 90, 470 + (i % 3) * 30, 56, 18, "#c9d6dc") for i in range(7))
    b += "".join(rect(330 + i * 82, 330, 8, 130, "#7a5a3a") for i in range(8)) + rect(314, 360, 672, 8, "#7a5a3a") + rect(314, 408, 672, 8, "#7a5a3a")
    b += "".join(line(360 + i * 88, 480, 360 + i * 88, 570, "#9ab4c4", 3, op(.8)) + circ(360 + i * 88, 580, 4, "#9ab4c4") for i in range(0, 7, 2))
    b += bird(520, 332, 1.0, 1, breast="#a89878", back="#6a5a48") + bird(640, 330, .9, -1, breast="#a89878", back="#6a5a48") + bird(770, 332, 1.1, 1, breast="#b8a888", back="#5a4a3a")
    b += glow(650, 330, 600, "#fff2c8", .45)
    b += desk(1180, 600, 380) + chulk(1130, 800, 1.35, -1, sit=True, arm=[(30, 70), (56, 62)], arm2=[(24, 80), (46, 78)]) + chair(1150, 790, 1.15, flip=-1)
    b += samovar(190, 640, 1.0) + notebook(1180, 600, .9)
    return b


def rickman_hall():
    b = rect(0, 0, W, H, "#4a3626") + "".join(rect(0, y, W, 6, "#3a281a") for y in range(40, 700, 70)) + rect(0, 700, W, 200, "#2e1e14")
    b += rect(780, 0, 40, 700, "#3a281a") + "".join(rect(820, 0 + k * 9, 780, 5, "#4e3a28") for k in range(0, 80, 3))   # the plank partition
    b += stove(240, 720, 1.4, True) + glow(260, 560, 520, "#ff9a3a", .35)
    b += rect(330, 640, 360, 20, "#5a3a22", 4) + rect(350, 660, 20, 100, "#5a3a22") + rect(650, 660, 20, 100, "#5a3a22")
    b += man(430, 760, 1.2, 1, coat="#3a5a8a", hair=DARK, style="short", beard=(DARK, 40), sit=True, seat="#3a281a", arm=[(60, 70), (96, 56)], wide=1.1)
    b += man(660, 760, 1.2, -1, coat="#e8e2cf", hair="#8a6a3a", style="short", beard=("#8a6a3a", 20), sit=True, seat="#3a281a", arm=[(60, 70), (96, 56)], wide=1.3)
    b += "".join(rect(520 + i * 40, 630 + i * 3, 28, 40, "#efe6d2", 3, f'transform="rotate({i * 7 - 10} {534 + i * 40} 650)"') for i in range(3))
    b += man(1180, 800, 1.5, -1, coat="#2a2a3a", hair="#d8b868", style="short", tall=1.12, wide=.78, arm=[(24, 60), (60, 20)], tilt=-8)
    for i, (x, y) in enumerate(((960, 330), (1010, 270), (1060, 340), (1010, 410))):
        b += ell(x, y, 13, 10, CREAM, op(.8)) + path(f"M{x+12} {y} L{x+12} {y-54} q18 6 20 22", "none", CREAM, 4, op(.8))
    b += rect(260, 260, 120, 160, "#2a180e", 4) + rect(270, 270, 100, 140, "#8aa0b0") + line(320, 270, 320, 410, "#2a180e", 6)
    return b


def father_night():
    b = rect(0, 0, W, H, "#1a2038") + wall("#2a3050", "#222846", "#1c1418", 640)
    b += glow(420, 740, 480, "#ffc873", .6) + candle(420, 780, 1.1)
    b += bed(820, 720, 1.5, quilt="#5a2a34")
    b += man(740, 640, 1.0, 1, coat="#e6dfcf", hair=BROWN, tilt=-12, arm=[(30, 40), (60, 70)]) if False else ""
    b += ell(700, 540, 52, 56, "#d4705a") + path("M650 540 C640 500 700 470 750 500 L750 540 Z", BROWN)             # the father's red face, head thrown back
    b += boy(1130, 860, 1.9, -1, arm=[(10, 40), (-30, 70)])
    b += woman(1300, 880, 1.6, -1, dress="#3a2a3a", hair="#6a5a50", style="bun", tilt=16, arm=[(-30, 40), (-60, 20)], arm2=[(-20, 60), (-40, 44)])
    b += rect(1450, 120, 150, 560, "#120c14") + rect(1458, 130, 134, 540, "#241a2a") + man(1530, 880, 1.15, -1, coat="#4a3a2a", hair=DARK, style="short")
    b += glow(1000, 200, 400, "#8aa0d0", .2)
    return b


def old_garden():
    b = vgrad(0, 0, W, 520, "#ecc888", "#f2dca8", "#c9d8d8") + circ(1150, 290, 70, "#fff0c0") + glow(1150, 290, 380, "#ffe0a0", .7)
    b += hill(470, "#8a9a60", 41, 18) + vgrad(0, 500, W, 400, "#5a7a3a", "#2e4426")
    b += path("M0 640 C300 590 600 610 800 600 C1000 592 1300 640 1600 610 L1600 720 C1300 740 1000 700 800 705 C500 715 300 740 0 740 Z", "#4a6e8a") + "".join(line(x, 650 + (x % 5) * 8, x + 80, 650 + (x % 5) * 8, "#a8c4d8", 3, op(.6)) for x in range(80, 1500, 160))
    b += rect(0, 700, 200, 120, "#6a5030") + path("M-20 560 L1620 560", "none", "#4a3a28", 4)
    b += "".join(tree(x, 560, h, trunk="#e8e4da", leaf=("#6a9a4a", "#7ab05a", "#4e8038"), seed=60 + i) for i, (x, h) in enumerate(((120, 420), (260, 360), (1420, 440), (1540, 390), (980, 300))))
    b += "".join(line(x, 540, x - 20, 640, "#7a6a50", 4) for x in range(40, 1600, 70))                  # the old wattle fence
    b += tufts(61, 760, 890, 90, "#2e4426")
    b += boy(620, 860, 2.2, 1, arm=[(30, 20), (50, 50)]) + "".join(circ(690 + i * 22, 836 + (i % 2) * 8, 11, "#c4402c") for i in range(4))
    b += dog(380, 850, 1.1, 1) + rect(255, 760, 18, 70, "#6a4a2c") + rect(240, 770, 48, 12, "#6a4a2c")
    b += liza(1100, 880, .0001) if False else ""
    b += woman(1050, 870, 1.2, -1, dress="#8a8aa8", hair="#6a4a30", style="scarf", arm=[(10, 40), (30, 20)]) + ell(1090, 830, 44, 20, "#e8dcc0")
    return b


def cold_morning():
    b = study_base(("#8c949c", "#b8bcc0"), seed=51)
    b += rug(760, 840, 560, "#4a3040") + desk(760, 590, 520) + chair(690, 780, 1.15)
    b += chulk(730, 800, 1.3, -1, sit=True, arm=[(30, 70), (60, 50)], arm2=[(20, 80), (50, 70)]) + notebook(780, 592) + candle(930, 590, .8)
    b += nurse(1120, 860, 1.5, -1, arm=[(-30, 60), (-50, 50)]) + g(rect(-30, -4, 60, 8, "#c79a4a") + path("M-8 -4 L-10 -50 L10 -50 L8 -4 Z", "#e6e0d0") + ell(0, -50, 10, 4, "#9a5a28"), 1070, 800, 1.2)
    return b


def snow_window():
    b = study_base(("#aeb4bc", "#e4e6e8"), snow=True, seed=61)
    b += rug(760, 840, 560, "#4a3040") + snowfall(62, 120, .9) + ""
    b += chair(740, 800, 1.3, "#5a3a24", 1) + chulk(740, 830, 1.35, -1, sit=True, coat="#5a5040", arm=[(30, 70), (64, 56)], arm2=[(24, 80), (50, 78)])
    b += desk(980, 650, 300) + notebook(960, 652, .9) + candle(1070, 650, .8) + path("M620 830 C640 760 800 760 840 830 Z", "#7a2c34", e=op(.8))
    return b


def road_bg():
    b = vgrad(0, 0, W, 520, "#a8c0d4", "#e6e2cc") + hill(480, "#8a9a6a", 71, 20) + vgrad(0, 520, W, 380, "#7a6a4a", "#3a2c1c")
    b += path("M0 780 C400 700 900 660 1600 640 L1600 760 C1000 790 500 850 0 900 Z", "#9a8a68") + tufts(72, 560, 700, 60, "#4a5a30")
    b += "".join(tree(x, 560, h, trunk="#e8e4da", leaf=("#6a9a4a", "#7ab05a", "#4e8038"), seed=73 + i) for i, (x, h) in enumerate(((100, 420), (230, 330), (1480, 400), (1360, 320))))
    return b


def fifth_horse():
    b = road_bg()
    for k, (hx, hy, sc) in enumerate(((180, 770, .62), (320, 780, .62), (460, 790, .62), (600, 800, .62))):
        b += horse(hx + 100, hy, sc, 1, col="#5a3a24" if k % 2 else "#7a4a2c")
    # the fifth: an outrigger on a short rope, bent like a comma
    b += horse(560, 860, .52, 1, col="#8a6a44") + line(600, 780, 900, 740, "#2a1a10", 6)
    b += rect(900, 560, 330, 170, "#2e5a4a", 14) + rect(910, 574, 310, 54, "#e8dcb8", 4) + rect(1230, 580, 150, 130, "#2e5a4a", 14) + path("M900 560 L1230 560 L1250 520 L920 520 Z", "#244a3c")
    b += "".join(circ(x, 760, 66, "#2a1a10") + circ(x, 760, 52, "#9a7a44") + circ(x, 760, 10, "#2a1a10") for x in (980, 1300))
    b += chulk(1010, 580, .9, -1, sit=True, arm=[(20, 50), (40, 40)]) + man(1330, 574, .8, -1, coat="#4a3a2a", hair="#5a4a3a", style="short", beard=("#5a4a3a", 30), sit=True, arm=[(50, 20), (120, -30)], wide=1.15)
    b += path("M1330 460 C1380 420 1470 430 1480 480", "none", "#2a1a10", 3)
    return b


def town_o():
    b = vgrad(0, 0, W, 420, "#c8d4dc", "#eadfc4")
    b += hill(300, "#9aa070", 81, 24) + vgrad(0, 340, W, 560, "#8a7a58", "#4a3a2a")
    for k, (x, y, sc, c) in enumerate(((140, 420, .7, "#cdb98a"), (330, 470, .75, "#b8a67a"), (1320, 430, .75, "#cdb98a"), (1500, 480, .8, "#a89a74"), (760, 380, .55, "#b8a67a"))):
        b += g(rect(-90, -120, 180, 120, c) + path("M-104 -118 L0 -190 L104 -118 Z", "#6a4a34") + rect(-18, -70, 36, 70, "#4a3428") + rect(40, -96, 34, 34, "#4a4450") + rect(-74, -96, 34, 34, "#4a4450"), x, y, sc)
    b += path("M300 900 C500 760 700 620 830 540 L1010 540 C1100 640 1200 760 1380 900 Z", "#a89a78") + "".join(rect(380 + k * 110, 800 - k * 34 + (k % 2) * 20, 70, 24, "#c9c2ae", 3) for k in range(8))
    b += rect(700, 470, 200, 90, "#d9b84a", 4) + path("M690 472 L800 420 L910 472 Z", "#8a6a34") + "".join(rect(722 + k * 50, 500, 30, 50, "#2a1a14") for k in range(4))
    b += "".join(man(740 + k * 50, 560, .22, 1, coat="#5a4a3a", hair=DARK) for k in range(4))
    b += rect(990, 380, 12, 200, "#d4503c") + "".join(rect(990, 400 + k * 40, 12, 20, "#f4efe2") for k in range(4))
    b += rect(980, 540, 220, 60, "#e0c060", 6) + "".join(line(990 + k * 20, 540, 985 + k * 20, 520, "#d4a830", 3) for k in range(10))
    b += g(ell(0, -22, 26, 18, "#f0ece0") + circ(26, -34, 12, "#f0ece0") + path("M34 -36 L48 -32 L34 -28 Z", "#d4a03a") + path("M30 -44 l4 -10 l4 10 Z", "#d4503c"), 1040, 640, 1.2)
    b += chulk(1380, 880, 1.2, -1, arm=[(20, 70), (30, 40)])
    return b


def nurse_dialogue():
    b = wall("#6a5848", "#5c4a3c", "#33211a", 640) + icons(1380, 300, 1.4) + window(150, 100, 300, 360, ("#4a5a78", "#8a98b0"), rain=False, seed=91, curtain="#4a3a50", garden=False)
    b += bed(560, 780, 1.55, quilt="#5a3a4a") + chulk(620, 640, .0001, 1) if False else bed(560, 780, 1.55, quilt="#5a3a4a")
    b += chulk(560, 770, 1.1, 1, sit=True, coat="#e6dfcf", seat=None, arm=[(30, 70), (60, 60)], arm2=[(30, 70), (60, 70)]) + notebook(640, 700, .9)
    b += nurse(1100, 880, 1.65, -1, arm=[(-34, 56), (-56, 24)], arm2=[(-20, 70), (-30, 100)])
    b += samovar(1300, 700, 1.1) + rect(1200, 700, 220, 18, "#4a2e1c", 4) + rect(1220, 718, 18, 140, "#4a2e1c") + rect(1380, 718, 18, 140, "#4a2e1c") + candle(1210, 698, .8)
    return b


def ozhogin_house():
    b = vgrad(0, 0, W, 520, "#a8c0d8", "#e8e4d0") + hill(470, "#8aa070", 101, 20) + vgrad(0, 500, W, 400, "#8a7a5a", "#4a3a28")
    b += path("M0 700 C500 640 1000 640 1600 690 L1600 900 L0 900 Z", "#9a8a6a")
    b += rect(260, 280, 780, 300, "#e0d4b4") + path("M230 284 L330 190 L970 190 L1070 284 Z", "#3f7a52") + rect(520, 130, 240, 110, "#e0d4b4") + path("M500 134 L640 70 L780 134 Z", "#3f7a52")
    b += "".join(rect(300 + k * 120, 340, 64, 110, "#4a4a5a") + line(332 + k * 120, 340, 332 + k * 120, 450, "#e0d4b4", 5) for k in range(6) if k != 3) + rect(600, 410, 100, 170, "#5a3a28") + rect(560, 150, 60, 70, "#4a4a5a") + rect(680, 150, 60, 70, "#4a4a5a")
    b += rect(1070, 560, 14, 100, "#6a5a40") + lion(540, 640, 1.5) + lion(780, 640, 1.5) + rect(470, 640, 380, 10, "#6a5a40")
    b += g(horse(0, 0, 1, 1, col="#b8602c") + rect(-20, -250, 240, 14, "#2a1a10"), 1270, 840, .85, -1)
    b += g(rect(-60, -330, 150, 90, "#2e2430", 10) + rect(-70, -240, 170, 20, "#2a1a10"), 1030, 840, .7)
    b += man(1130, 760, 1.05, -1, coat="#2a3a4a", hair=DARK, style="bald", wide=1.6, tall=1.1, sit=True, arm=[(30, 40), (60, 20)])
    b += chulk(180, 880, 1.15, 1, arm=[(20, 70), (30, 40)]) + bizm(360, 880, 1.0, 1) + man(1440, 880, 1.0, -1, coat="#6a5a3a", hair=GREY, style="bald", wide=1.1)
    return b


def bullfinch():
    b = drawing_room(31)
    b = b.replace('"#aebcc8", "#dce0dc"', '"#aebcc8", "#dce0dc"')
    b += g(liza(0, 0, 1, 1, dress="#f4f0e8", arm=[(30, 20), (60, 24)], arm2=[(10, 56), (50, 40)], tilt=-4), 560, 860, 1.7, 1)
    b += g(rect(-44, -40, 88, 70, "none", 6, f'stroke="{GOLD}" stroke-width="5"') + "".join(line(-44 + k * 18, -40, -44 + k * 18, 30, GOLD, 3) for k in range(5)) + path("M-44 -40 Q0 -90 44 -40", "none", GOLD, 5) + bird(0, -2, .9, 1), 728, 640, 1.2)
    b += chulk(1010, 880, 1.7, -1, tilt=-6, arm=[(40, 50), (90, 30)], arm2=[(30, 70), (70, 100)])
    b += rect(440, 700, 300, 14, "#4a2e1c", 4) + rect(460, 714, 16, 120, "#4a2e1c") + rect(700, 714, 16, 120, "#4a2e1c")
    return b


def happy_morning():
    b = vgrad(0, 0, W, 560, "#f4c88a", "#f6e4b8", "#b8d4e4") + circ(1180, 330, 86, "#fff4c8") + glow(1180, 330, 460, "#ffe8a0", .8)
    b += hill(520, "#a8b074", 111, 18) + vgrad(0, 540, W, 360, "#8a7a56", "#3e3022")
    b += path("M0 880 C300 760 700 640 1000 600 L1160 600 C900 660 700 800 420 900 Z", "#a89874")
    b += rect(900, 380, 360, 150, "#e0d4b4") + path("M880 384 L960 310 L1200 310 L1280 384 Z", "#3f7a52") + lion(940, 560, .6) + lion(1100, 560, .6)
    b += "".join(tree(x, 590, h, trunk="#e8e4da", leaf=("#7ab05a", "#8ac068", "#5a9040"), seed=120 + i) for i, (x, h) in enumerate(((100, 400), (240, 330), (1420, 380), (1530, 300))))
    b += tufts(112, 760, 890, 50, "#3e5a28")
    # he skips down the road; a pair of little golden wings behind his shoulders
    b += glow(640, 640, 240, "#ffe08a", .55)
    b += path("M600 620 C540 560 480 570 470 520 C520 520 560 540 610 590 Z", "#fff0c0", e=op(.9)) + path("M610 610 C560 540 540 500 560 470 C600 500 630 550 630 600 Z", "#fff0c0", e=op(.9))
    b += chulk(660, 860, 1.65, 1, tilt=-6, arm=[(20, 50), (40, 10)], arm2=[(-10, 70), (-20, 40)])
    return b


def grove_walk():
    b = vgrad(0, 0, W, 520, "#a8d0e8", "#e0ecd8") + glow(1200, 120, 500, "#fff4c8", .6)
    b += vgrad(0, 460, W, 440, "#6a9a4a", "#2e5a2a") + tufts(131, 560, 880, 130, "#3e6a2e")
    for k, x in enumerate((80, 260, 460, 700, 920, 1180, 1380, 1520)):
        h = 560 + (k % 3) * 70
        b += path(f"M{x-16} 700 L{x-9} 40 L{x+9} 40 L{x+16} 700 Z", "#ece8de") + "".join(rect(x - 12, 100 + j * 90, 24, 6, "#3a3a40") for j in range(6))
        b += "".join(ell(x + (j % 3 - 1) * 70, 90 + (j // 3) * 50, 110, 46, ["#6aa04a", "#7ab458", "#4a8a3c"][j % 3], op(.9)) for j in range(6))
    b += g(samovar(0, 0, 1) + rect(-110, -6, 260, 12, "#e8e0cc") + circ(120, -22, 20, "#2e8a4a") + circ(150, -18, 16, "#c4503c"), 1330, 790, .9)
    b += liza(560, 880, 1.8, 1, dress="#e8eef4", arm=[(40, 30), (80, 40)], arm2=[(30, 60), (60, 90)]) + chulk(440, 880, 1.8, 1, arm=[(30, 50), (60, 40)], arm2=[(14, 70), (30, 100)])
    b += mme(1010, 780, 1.05, 1, arm=[(20, 60), (50, 50)]) + bizm(1110, 780, 1.1, 1, arm=[(30, 60), (46, 40)])
    return b


def sunset_cliff():
    b = vgrad(0, 0, W, 560, "#f0c070", "#e8603c", "#9a3a4a") + circ(800, 470, 190, "#ff7a3a") + circ(800, 470, 150, "#ffa850") + glow(800, 470, 700, "#ff9a4a", .6)
    b += vgrad(0, 540, W, 360, "#7a4a3a", "#2a1a24")
    b += path("M0 560 C300 520 500 560 800 540 C1100 520 1300 560 1600 540 L1600 640 C1300 660 1000 620 800 650 C500 680 300 640 0 660 Z", "#e88a4a", e=op(.8))
    b += path("M300 620 C500 600 700 640 900 620 C1100 600 1300 640 1500 625 L1500 660 C1300 680 1100 650 900 662 C700 676 500 650 300 660 Z", "#ffb060", e=op(.8)) + hill(640, "#6a3a3a", 141, 14) + hill(700, "#3e2430", 142, 12)
    b += path("M0 700 L0 900 L1600 900 L1600 760 C1200 740 700 720 0 700 Z", "#1e1620")
    b += path("M0 640 C220 650 460 700 620 760 L700 900 L0 900 Z", "#2a1c26") + path("M1600 600 C1380 640 1240 700 1180 780 L1160 900 L1600 900 Z", "#2a1c26")
    b += "".join(tree(x, 780, h, trunk="#17121a", leaf=("#1c2a22", "#243428", "#16221c"), seed=150 + i) for i, (x, h) in enumerate(((120, 380), (260, 300), (1480, 340), (1380, 260))))
    b += liza(900, 870, 1.5, 1, dress="#3a3a4a", arm=[(30, 30), (50, 10)], tilt=-4) + chulk(780, 870, 1.5, 1, coat="#17121a", arm=[(30, 40), (70, 20)])
    b += mme(1300, 880, .7, -1, dress="#2a2230") + bizm(1380, 880, .75, -1, coat="#2a2a2e")
    return b


def carriage_dusk():
    b = vgrad(0, 0, W, 560, "#2a2c50", "#6a5470", "#d4805a") + hill(540, "#2e2a44", 161, 18) + vgrad(0, 560, W, 340, "#3e3640", "#14101a")
    b += path("M0 800 C400 740 1000 700 1600 690 L1600 800 C1000 810 400 850 0 900 Z", "#5a4a44")
    b += "".join(circ(x, y, 3, "#f4e8c8") for x, y in ((200, 90), (480, 60), (900, 100), (1300, 70), (1500, 140), (700, 150)))
    b += horse(290, 840, .9, 1, col="#4a3224") + horse(470, 850, .9, 1, col="#3a2a20") + line(560, 700, 760, 700, "#17121a", 8)
    b += rect(740, 560, 520, 220, "#1c1a2a", 24) + path("M720 560 L1280 560 L1220 480 L780 480 Z", "#24202e") + rect(770, 590, 460, 120, "#e8b86a", 10) + glow(1000, 650, 320, "#ffd890", .5)
    b += g(chulk(0, 0, 1, 1, arm=[(20, 50), (40, 40)]), 880, 710, .62) + g(liza(0, 0, 1, 1, dress="#dde4ee", tilt=-10), 1060, 710, .64, -1) + g(mme(0, 0, 1, -1), 1150, 710, .56, -1) + g(bizm(0, 0, 1, 1), 960, 710, .52)
    b += "".join(circ(x, 790, 62, "#17121a") + circ(x, 790, 48, "#5a4a34") + circ(x, 790, 9, "#17121a") for x in (820, 1180))
    b += g(man(0, 0, 1, -1, coat="#3a2a2a", hair=DARK, style="short", beard=(DARK, 24)), 760, 580, .75) + glow(1260, 700, 160, "#ffd890", .6)
    return b


def desk_morning():
    b = study_base(("#c8d0d6", "#f0f2f2"), snow=True, seed=181)
    b += rug(760, 840, 560, "#4a3040") + desk(760, 590, 520) + chair(690, 780, 1.15)
    b += chulk(730, 800, 1.3, -1, sit=True, arm=[(30, 40), (60, 20)], arm2=[(24, 60), (50, 30)]) + notebook(790, 590, 1.1, torn=True)
    b += "".join(path(f"M{860 + k * 40} {560 + (k % 2) * 40} l30 -14 l12 24 l-30 14 Z", "#efe6d2", e=op(.9)) for k in range(5)) + candle(930, 590, .8)
    return b


def hall_prince():
    b = wall("#7a6a54", "#6c5c48", "#3a251c", 640) + rect(1260, 120, 200, 520, "#4a3022") + rect(1270, 130, 180, 510, "#b89a64")
    b += rect(80, 560, 340, 30, "#5a3a22", 4) + rect(110, 590, 20, 120, "#5a3a22") + rect(370, 590, 20, 120, "#5a3a22") + path("M130 560 C160 500 340 500 380 560 Z", "#3a4a3a")
    b += rect(700, 50, 200, 200, "#3a2216", 6) + circ(800, 150, 70, "#c8b888") + line(800, 150, 800, 100, INK, 4) + line(800, 150, 830, 160, INK, 4)
    b += rug(780, 840, 520, "#5a2a3c") + glow(1360, 400, 300, "#ffd890", .4)
    b += prince(860, 880, 1.5, 1, coat="#3a3a48", arm=[(30, 50), (50, 30)]) + ozhogin(1140, 880, 1.45, -1, tilt=8, arm=[(30, 50), (60, 60)])
    b += chulk(1480, 880, 1.45, -1, arm=[(20, 70), (30, 40)])
    b += man(250, 740, 1.05, 1, coat="#6a3a3a", hair=DARK, sit=True, seat="#3a2216", tilt=18, arm=[(10, 60), (-10, 80)])
    b += "".join(path(f"M{980 + k * 18} 880 l12 -8 l-4 14 Z", "#c8c8d0") for k in range(3))
    return b


def mirror_scene():
    b = drawing_room(201)
    b = b.replace("", "")
    b += mirror(560, 120, 480, 600)
    # the reflection: a room, the door, and Liza peeking round it
    b += rect(560, 120, 480, 600, "#7a8488") + rect(600, 160, 400, 560, "#6a7478") + rect(700, 260, 200, 420, "#5a4a44") + rect(712, 272, 176, 408, "#9aa4a8")
    b += g(liza(0, 0, 1, -1, dress="#cfd8e8", tilt=10), 830, 680, .85, -1) + rect(688, 260, 40, 420, "#5a4a44")
    b += chulk(400, 880, 1.6, 1, tilt=4, arm=[(40, 70), (80, 30)]) + g(rect(0, -2, 40, 5, "#2a1a10") + "".join(line(k * 5, -2, k * 5, 8, "#2a1a10", 1.5) for k in range(8)), 520, 480)
    b += g(chulk(0, 0, 1, -1, arm=[(30, 70), (40, 100)]), 800, 700, .55, -1) if False else ""
    b += g(man(0, 0, 1, -1, coat="#3a3640", hair=BROWN, style="short", wide=.9, arm=[(30, 70), (60, 30)]), 960, 700, .42, -1)
    return b


def drawing_room_people(seed, stiff_at=(1380, 880)):
    b = drawing_room(seed, warm=True)
    b += sofa(720, 700, 420, "#5a2a3c")
    b += ozhogin(610, 810, 1.35, 1, sit=True, seat=None, arm=[(30, 60), (60, 70)], arm2=[(20, 70), (50, 80)]) + mme(790, 810, 1.3, 1, sit=True, arm=[(30, 50), (56, 60)])
    return b


def drawing_room_scene():
    b = drawing_room_people(211)
    b += liza(1000, 870, 1.55, -1, dress="#6a8ab4", arm=[(-20, 70), (-40, 60)]) + bizm(160, 880, 1.3, 1, arm=[(20, 70), (30, 90)]) + chair(1300, 880, 1.2)
    b += chulk(1290, 860, 1.6, -1, tilt=6, arm=[(-30, 40), (-50, 80)], arm2=[(-20, 60), (-40, 90)]) + g(rect(-50, -8, 100, 14, "#2a1a14", 6), 760, 800, 0.001)
    return b


def prince_enters():
    b = drawing_room_people(221)
    b += rect(1180, 300, 200, 420, "#4a3022") + rect(1190, 310, 180, 410, "#b89a64") + glow(1280, 500, 300, "#ffe2a0", .3)
    b += prince(1380, 880, 1.7, -1, arm=[(30, 60), (50, 40)], arm2=[(10, 80), (20, 120)]) + liza(1020, 870, 1.55, 1, dress="#6a8ab4", tilt=-6, arm=[(40, 40), (70, 20)])
    b += ozhogin(1180, 870, 1.35, 1, tilt=-10, arm=[(50, 40), (90, 30)]) + chulk(360, 870, 1.55, 1, arm=[(30, 60), (60, 50)], arm2=[(20, 70), (40, 90)])
    b += "".join(path(f"M{1350 + k * 14} {430 - k * 30} c10 -14 -6 -20 4 -34", "none", "#e8d4a0", 3, op(.7)) for k in range(3))
    return b


def first_evening():
    b = drawing_room(231, warm=True, lamp_on=True)
    b += table(800, 600, 420, 180, "#6a3a40") + lamp(800, 598, 1.2, "#e0a04a") + cup(660, 596) + cup(930, 596)
    b += sofa(480, 770, 380, "#3a4a6a") + liza(450, 860, 1.5, 1, sit=True, dress="#6a8ab4", tilt=6, arm=[(40, 40), (70, 30)]) + prince(570, 870, 1.6, -1, sit=True, arm=[(40, 50), (80, 40)], arm2=[(20, 70), (60, 70)])
    b += chair(1230, 880, 1.2) + chulk(1220, 880, 1.7, -1, sit=True, arm=[(30, 40), (46, 76)], arm2=[(20, 60), (40, 80)])
    # a fox peeping out of the coat, like the Spartan boy's
    b += g(ell(0, 0, 34, 22, "#d4703a") + path("M10 -10 L48 -4 L12 12 Z", "#e8b070") + path("M-8 -18 L-14 -46 L8 -22 Z", "#b85a2c") + path("M14 -20 L26 -44 L26 -14 Z", "#b85a2c") + circ(30, -4, 3, INK), 1140, 700, 1.1)
    b += mme(1000, 780, 0.9, -1, sit=True) if False else ""
    b += ozhogin(960, 880, 1.2, -1, sit=True, arm=[(30, 60), (60, 70)])
    return b


def liza_listens():
    b = drawing_room(241, warm=True, lamp_on=True)
    b += piano(1050, 800, 1.5) + candle(1060, 520, 1.0) + candle(1220, 520, 1.0)
    b += prince(880, 860, 1.5, 1, sit=True, seat="#3a2014", arm=[(50, 40), (100, 66)], arm2=[(40, 50), (90, 70)]) + liza(700, 880, 1.6, 1, dress="#6a8ab4", tilt=-12, arm=[(30, 30), (60, 10)])
    b += chulk(200, 880, 1.5, 1, arm=[(30, 70), (40, 100)]) + ozhogin(400, 880, 1.2, 1, sit=True, arm=[(30, 60), (50, 70)])
    for x, y in ((800, 360), (880, 300), (940, 340), (990, 270)):
        b += ell(x, y, 13, 10, CREAM, op(.75)) + path(f"M{x+12} {y} L{x+12} {y-54} q20 6 22 24", "none", CREAM, 4, op(.75))
    return b


def corner_watchman():
    b = vgrad(0, 0, W, 560, "#141a34", "#2a3254", "#4a4058") + circ(1200, 160, 60, "#f0ecd8") + glow(1200, 160, 300, "#d8e0ff", .35)
    b += vgrad(0, 560, W, 340, "#2a2430", "#100c14")
    b += rect(0, 360, 720, 22, "#4a3828") + "".join(rect(10 + k * 60, 380, 40, 320, "#5a4430") + path(f"M{10 + k * 60} 380 l20 -26 l20 26 Z", "#5a4430") for k in range(12))
    b += rect(740, 300, 14, 420, "#1a1418") + rect(716, 280, 62, 40, "#2a2024", 4) + glow(748, 300, 260, "#ffc873", .6) + rect(724, 288, 46, 24, "#ffd890")
    b += path("M0 760 L1600 700 L1600 900 L0 900 Z", "#1e1820")
    b += g(rect(-12, -100, 24, 100, "#4a4440", 3) + circ(0, -112, 14, "#d9b49a") + rect(-22, -122, 44, 10, "#2a2024") + line(24, -130, 24, 0, "#9a9aa6", 5) + path("M24 -130 L40 -112 L24 -112 Z", "#9a9aa6"), 1180, 640, 1.0)
    b += rect(1110, 560, 80, 90, "#3a2a22", 6) + rect(1120, 570, 60, 60, "#5a4a3a")
    # Chulkaturin in a cloak like a Spaniard, at the corner, with a knife
    cloak = path("M-50 -270 C-80 -200 -90 -100 -70 0 L70 0 C90 -100 80 -200 50 -270 Z", "#241a2c") + path("M-70 0 L-10 -260 L40 -260 L10 0 Z", "#3a2a48") + circ(0, -310, 34, SKIN) + path("M-52 -318 L52 -318 L28 -392 L-28 -392 Z", "#17121a") + rect(-66, -322, 132, 12, "#17121a") + circ(10, -312, 3, INK)
    b += g(cloak + path("M40 -180 L120 -230 L126 -222 L52 -164 Z", "#a8a8b4"), 540, 880, 1.7)
    return b


def ozhogin_hint():
    b = wall("#6a5a48", "#5c4c3c", "#33211a", 640) + window(1100, 100, 300, 340, ("#a8b4c0", "#d8dcd8"), rain=False, seed=251, curtain="#4a3a50", garden=False) + icons(300, 330, 1.2)
    b += rug(760, 830, 600, "#4a3040") + desk(1000, 600, 340)
    b += ozhogin(760, 880, 1.7, 1, coat="#7a3a4a", tilt=-6, arm=[(60, 10), (60, -40)], arm2=[(10, 80), (20, 120)]) + g(rect(0, 0, 0.01, 0.01, "#000"), 0, 0)
    b += chulk(400, 880, 1.7, 1, tilt=8, arm=[(40, 60), (90, 30)], arm2=[(30, 70), (60, 90)])
    b += "".join(path(f"M{960 + k * 30} {330 - k * 12} c14 -20 -10 -30 10 -46", "none", "#d8d0c0", 5, op(.5)) for k in range(2))
    return b


def prince_charm():
    b = drawing_room(261, warm=True, lamp_on=True)
    b += table(1180, 640, 400, 170, "#e9e2d0") + plate(1060, 642) + plate(1200, 650, "#c0342c", .9) + plate(1320, 642, "#d9a050", .9) + samovar(1180, 636, .8)
    b += prince(640, 880, 1.75, 1, arm=[(40, 60), (90, 20)], arm2=[(20, 80), (50, 110)])
    for k, (x, c) in enumerate(((330, "#8a4a5a"), (440, "#4a6a8a"), (900, "#6a8a5a"), (1000, "#8a6a4a"))):
        b += woman(x, 880, 1.45, 1 if x < 640 else -1, dress=c, hair=["#8a5a3a", "#d8b868", "#5a4a40", "#b8a8a0"][k], style=["bun", "long", "bun", "long"][k], tilt=-6, arm=[(20, 50), (40, 70)])
    b += ozhogin(180, 880, 1.3, 1, arm=[(30, 60), (60, 60)]) + bizm(1480, 880, 1.2, -1)
    return b


def street_bg(sky=("#b8c4d0", "#e4e0d0"), ground="#8a8a7a", snow=False):
    b = vgrad(0, 0, W, 480, *sky) + hill(430, "#9aa088" if not snow else "#c8ccd0", 301, 16) + vgrad(0, 460, W, 440, ground, "#3a3a34")
    for k, (x, c) in enumerate(((100, "#cdb98a"), (420, "#b8a67a"), (1180, "#cdb98a"), (1480, "#a89a74"))):
        b += g(rect(-100, -150, 200, 150, c) + path("M-114 -148 L0 -230 L114 -148 Z", "#6a4a34") + rect(-20, -90, 40, 90, "#4a3428") + rect(40, -120, 40, 40, "#4a4450") + rect(-84, -120, 40, 40, "#4a4450"), x, 520 + (k % 2) * 30, 1.0)
    return b


def pomade_shop():
    b = street_bg(("#9aa4b0", "#d8d8d0"), "#7a7a6e", True) + snowfall(311, 60, .7)
    b += rect(620, 320, 380, 360, "#d9c9a0") + path("M600 324 L810 220 L1020 324 Z", "#7a3a34") + rect(660, 380, 150, 180, "#2a3a4a") + rect(840, 400, 120, 280, "#5a3a28")
    b += rect(670, 560, 130, 14, "#6a4a2a") + "".join(rect(690 + k * 34, 520, 22, 40, c, 3) for k, c in enumerate(("#c0504c", "#e0b040", "#5a8ac0"))) + rect(700, 270, 220, 40, "#efe6d2", 4)
    b += path("M0 780 C400 740 1000 740 1600 780 L1600 900 L0 900 Z", "#c8ccd0")
    b += chulk(480, 880, 1.45, 1, coat="#3a3640", arm=[(20, 70), (30, 40)]) + man(1130, 880, 1.3, -1, coat="#6a4a3a", hair=DARK, style="short", beard=(DARK, 20), arm=[(30, 60), (60, 40)])
    return b


def ball_hall():
    b = rect(0, 0, W, H, "#5a4a3a") + rect(0, 0, W, 620, "#d8ccb0") + "".join(rect(60 + k * 220, 80, 120, 360, "#8aa0b8") + rect(54 + k * 220, 70, 132, 14, "#efe6d2") for k in range(7))
    b += rect(0, 620, W, 280, "#a88a5a") + "".join(line(0, 640 + k * 40, W, 640 + k * 40, "#8a6e44", 2) for k in range(7))
    for x in (400, 800, 1200):
        b += glow(x, 100, 260, "#ffe2a0", .55) + line(x, 0, x, 80, "#6a5a3a", 4) + "".join(circ(x + (k - 2) * 20, 90, 7, "#ffd890") for k in range(5))
    r = R(321)
    for k in range(14):
        x = r.uniform(60, 1540); y = r.uniform(700, 880); sc = 1.1 + (y - 700) / 400
        b += woman(x, y, sc * .8, 1, dress=r.choice(["#c0607a", "#6a8ab4", "#e0c070", "#7ab08a", "#a080b8"]), hair=r.choice(["#5a3a24", "#e2b45c", "#2a1a14"]), style="bun") if k % 2 else man(x, y, sc * .8, 1, coat=r.choice(["#2a2a3a", "#26365a", "#5a2a2a"]), hair=r.choice([DARK, BROWN]), style="short")
    b += chulk(260, 890, 1.35, 1, arm=[(20, 70), (30, 40)])
    return b


def mazurka_lady():
    b = ball_hall()
    b += g(rect(0, 0, W, H, "#1a1218", 0, op(.35)), 0, 0)
    b += woman(1000, 890, 1.9, -1, dress="#e8e0f0", hair="#6a4a30", style="bun", arm=[(-40, 40), (-70, 20)]) + man(800, 890, 1.9, 1, coat="#26365a", hair="#3a2618", moust="#3a2618", style="short", arm=[(40, 40), (80, 20)])
    b += chulk(250, 890, 1.55, 1, tilt=8, arm=[(20, 70), (30, 100)])
    return b


def confidente():
    b = ball_hall()
    for k in range(4):
        b += woman(560 + k * 150, 890, 1.5, 1, dress=["#c0607a", "#6a8ab4", "#e0c070", "#7ab08a"][k], hair=["#5a3a24", "#e2b45c", "#2a1a14", "#a8743c"][k], style="bun", arm=[(30, 50), (60, 40)])
    b += chulk(1320, 890, 1.6, -1, arm=[(-30, 60), (-60, 30)]) + man(1160, 890, 1.5, -1, coat="#2a2a3a", hair=DARK, style="short", arm=[(-30, 60), (-50, 40)])
    return b


def challenge():
    b = ball_hall() + rect(0, 0, W, H, "#0e0a14", 0, op(.3))
    b += kolo(560, 890, 1.9, 1, tilt=-6, arm=[(60, 40), (90, 10)]) + chulk(1020, 890, 1.9, -1, tilt=6, arm=[(-40, 50), (-70, 20)])
    b += "".join(path(f"M{790 + k * 12} {500 + k * 8} l30 0 l-12 14 Z", "#efe6d2") for k in range(2))
    return b


def colonel_room():
    b = study_base(("#8c949c", "#b8bcc0"), seed=331, warm=True)
    b += rug(760, 840, 560, "#5a2a34") + desk(760, 590, 520, "#3a2216")
    b += kolo(1000, 860, 1.6, -1, coat="#2f4a6a", arm=[(-30, 60), (-50, 40)]) + chulk(480, 860, 1.55, 1, arm=[(20, 60), (50, 50)])
    b += g(rect(-4, -70, 8, 80, "#c8c8d0") + rect(-30, -20, 60, 8, GOLD), 760, 580, 1.2)
    return b


def duel_grove():
    b = vgrad(0, 0, W, 520, "#a8b8c8", "#e8e4d0") + vgrad(0, 460, W, 440, "#8a9a6a", "#3a4a2a") + tufts(341, 560, 880, 80, "#3e5a28")
    b += "".join(tree(x, 560, h, trunk="#e8e4da", leaf=("#6a9a4a", "#7ab05a", "#4e8038"), seed=350 + i) for i, (x, h) in enumerate(((100, 460), (260, 380), (1400, 460), (1520, 380), (980, 300), (640, 300))))
    b += g(path("M0 0 L500 0 L500 8 L0 8 Z", "#d8d0c0"), 550, 760, 1) if False else ""
    b += chulk(420, 860, 1.5, 1, coat="#e8e2d0", arm=[(40, 20), (80, 10)]) + prince(1180, 860, 1.5, -1, coat="#e8e2d0", arm=[(-40, 20), (-80, 10)])
    b += man(160, 880, 1.1, 1, coat="#2f4a6a", hair=DARK, style="short") + man(1470, 880, 1.1, -1, coat="#3a3a4a", hair=GREY, style="bald") + kolo(800, 900, 1.0, 1)
    return b


def pistol_shot():
    b = duel_grove()
    b += glow(1000, 650, 200, "#fff0b0", .7) + path("M980 650 l60 -30 l-10 40 l50 10 l-60 20 Z", "#ffd04a") + "".join(circ(1060 + k * 30, 640 - k * 14, 14 + k * 6, "#d8d4cc", op(.5)) for k in range(4))
    return b


def town_turns():
    b = street_bg(("#a8b8c8", "#e4e0d0"), "#7a7a6a")
    b += "".join(man(300 + k * 190, 860 - (k % 2) * 30, 1.0, -1 if k % 2 else 1, coat=["#5a4a3a", "#3a3a4a", "#6a3a3a"][k % 3], hair=DARK, style="short") for k in range(7))
    b += chulk(1400, 890, 1.5, -1, tilt=-4, arm=[(20, 70), (30, 40)]) + "".join(path(f"M{1220 + k * 30} {640 - k * 14} q20 -10 40 0", "none", "#efe6d2", 3) for k in range(3))
    return b


def carriage_meeting():
    b = road_bg()
    b += horse(520, 840, .95, 1, col="#4a3224") + rect(600, 700, 220, 8, "#17121a") + rect(800, 560, 420, 210, "#26365a", 20) + path("M780 560 L1240 560 L1190 470 L830 470 Z", "#1a2640")
    b += "".join(circ(x, 790, 60, "#17121a") + circ(x, 790, 46, "#9a7a44") for x in (880, 1170))
    b += g(prince(0, 0, 1, 1), 960, 610, .6) + g(liza(0, 0, 1, 1, dress="#e0e8f4"), 1100, 610, .62, -1)
    b += chulk(260, 890, 1.6, 1, tilt=6, arm=[(30, 60), (50, 40)])
    return b


def church_liza():
    b = rect(0, 0, W, H, "#4a3a2e") + rect(0, 0, W, 640, "#7a6a52") + "".join(rect(100 + k * 300, 100, 120, 380, "#8aa4c0") + path(f"M{100 + k * 300} 100 Q{160 + k * 300} 20 {220 + k * 300} 100", "#8aa4c0") for k in range(5))
    b += rect(0, 640, W, 260, "#6a5a48") + rect(600, 330, 400, 310, "#a8802a") + icons(800, 460, 2.2) + "".join(glow(x, 600, 90, "#ffc873", .6) + candle(x, 640, 1.0) for x in (560, 1040))
    b += liza(1130, 890, 1.8, -1, dress="#e8e4f0", tilt=-6, arm=[(-20, 60), (-30, 20)]) + chulk(330, 890, 1.6, 1, arm=[(20, 70), (30, 60)])
    b += woman(1330, 890, 1.0, -1, dress="#4a3a3a", hair="#6a5a7a", style="scarf") + woman(240, 880, 1.0, 1, dress="#4a4a3a", hair="#6a5a7a", style="scarf")
    return b


def pandopipoulo():
    b = street_bg(("#a8b0bc", "#e0dcd0"), "#8a7a6a")
    b += rect(560, 300, 440, 340, "#c8a870") + path("M540 304 L780 200 L1020 304 Z", "#6a3a34") + rect(600, 380, 120, 130, "#2a3a4a") + rect(820, 380, 140, 260, "#5a3a28") + rect(660, 250, 220, 36, "#efe6d2", 4)
    b += man(1240, 880, 1.55, -1, coat="#2e2a3a", hair=DARK, style="short", moust=DARK, wide=1.0, arm=[(-40, 40), (-70, 20)], tilt=6)
    b += g(rect(-14, -170, 28, 170, "#5a4a3a", 5) + circ(0, -184, 16, SKIN2) + path("M-24 -184 Q0 -230 24 -184 Z", DARK), 800, 700, 1.1)
    b += chulk(440, 890, 1.55, 1, arm=[(30, 60), (50, 40)])
    return b


def ozhogin_study():
    b = wall("#5a4a3a", "#4c3c2e", "#33211a", 650) + window(150, 100, 280, 340, ("#a8b4c0", "#d8dcd8"), rain=False, seed=391, curtain="#3a3a50", garden=False) + bookshelf(1440, 700) + icons(1220, 330, 1.1)
    b += rug(760, 830, 560, "#3a2a40") + desk(800, 600, 460, "#3a2216") + glow(800, 520, 400, "#ffc873", .3) + candle(900, 598, .9)
    b += ozhogin(960, 870, 1.65, -1, coat="#5a3a3a", sit=True, arm=[(-40, 40), (-60, 30)]) + chulk(520, 880, 1.6, 1, arm=[(30, 60), (40, 40)])
    return b


def liza_cold():
    b = drawing_room(401, lamp_on=False)
    b += liza(1010, 880, 1.7, -1, dress="#6a8ab4", tilt=4, arm=[(-20, 60), (-30, 90)], arm2=[(-10, 70), (-24, 100)]) + chulk(480, 880, 1.7, 1, tilt=-6, arm=[(30, 40), (70, 30)]) + chair(1300, 880, 1.2)
    b += rect(740, 640, 40, 6, "#efe6d2")
    return b


def dinner_silence():
    b = drawing_room(411, warm=True, lamp_on=True)
    b += table(800, 600, 640, 170, "#e9e2d0") + lamp(800, 598, 1.1, "#c8603c") + plate(560, 598) + plate(680, 602) + plate(920, 602) + plate(1040, 598)
    b += ozhogin(400, 810, 1.25, 1, sit=True, seat=None) + mme(1190, 810, 1.2, -1, sit=True) + liza(740, 800, 1.3, 1, sit=True, dress="#6a8ab4", tilt=6) + chulk(1000, 800, 1.3, -1, sit=True, tilt=8) + bizm(860, 800, .001, 1) if False else ""
    b += ozhogin(420, 830, 1.25, 1, sit=True) + mme(1190, 830, 1.2, -1, sit=True) + liza(740, 830, 1.3, 1, sit=True, dress="#6a8ab4", tilt=8) + chulk(1010, 830, 1.3, -1, sit=True, tilt=8)
    return b


def garden_path():
    b = vgrad(0, 0, W, 520, "#b0c8d8", "#e8e4cc") + vgrad(0, 480, W, 420, "#5a7a3a", "#2a3e22") + tufts(421, 560, 880, 120, "#3e5a28")
    b += path("M600 900 C660 760 760 640 820 540 L880 540 C940 640 1040 760 1180 900 Z", "#a89874")
    b += "".join(tree(x, 560, h, trunk="#e8e4da", leaf=("#6a9a4a", "#7ab05a", "#4e8038"), seed=430 + i) for i, (x, h) in enumerate(((120, 440), (260, 360), (440, 300), (1180, 300), (1380, 420), (1520, 360))))
    b += "".join(circ(x, y, 7, c) for x, y, c in ((80, 800, "#e8d048"), (200, 840, "#d86a7a"), (1400, 820, "#e8d048"), (1500, 780, "#f0f0f0")))
    b += liza(760, 880, 1.6, 1, dress="#6a8ab4", arm=[(30, 40), (60, 40)]) + chulk(1000, 880, 1.6, -1, arm=[(-20, 60), (-40, 40)])
    return b


def summerhouse():
    b = vgrad(0, 0, W, 560, "#7a8ca0", "#c0c8c0") + vgrad(0, 540, W, 360, "#4a6a3a", "#1e2e1a") + tufts(441, 600, 880, 100, "#2e4a24")
    b += "".join(tree(x, 600, h, trunk="#3a2a20", leaf=("#3a5a34", "#46683c", "#2e4a2c"), seed=450 + i) for i, (x, h) in enumerate(((100, 460), (240, 380), (1400, 460), (1520, 400))))
    b += rect(520, 400, 560, 340, "#8a6a44") + path("M480 404 L800 250 L1120 404 Z", "#5a3a28") + rect(560, 440, 480, 220, "#c8b080") + "".join(rect(560 + k * 120, 440, 12, 220, "#6a4a2a") for k in range(5)) + rect(560, 660, 480, 80, "#6a4a2a")
    b += g(rect(0, 0, 0.01, 0.01, "#000"), 0, 0) + liza(760, 750, 1.15, 1, dress="#6a8ab4", sit=True, tilt=8) + chulk(930, 750, 1.15, -1, sit=True, tilt=-4)
    b += "".join(line(x, 0, x - 40, 900, "#c8d4e0", 2, op(.35)) for x in range(0, 1600, 60))
    return b


def liza_accepts():
    b = summerhouse()
    b += glow(850, 560, 300, "#fff0c8", .35)
    return b


def thaw_room():
    b = study_base(("#9aa8b4", "#d0d8dc"), seed=461)
    b += rug(760, 840, 560, "#4a3040") + desk(760, 590, 520) + chair(690, 780, 1.15)
    b += chulk(730, 800, 1.3, -1, sit=True, coat="#e6dfcf", arm=[(30, 70), (60, 50)], arm2=[(20, 80), (50, 70)]) + notebook(780, 592)
    b += "".join(path(f"M{560 + k * 70} 470 q-4 30 0 50", "none", "#7aa4c8", 4, op(.7)) + circ(560 + k * 70, 530, 4, "#7aa4c8") for k in range(4))
    return b


def dog_trezor():
    b = study_base(("#8c94a0", "#c0c4c8"), seed=471, fire=True)
    b += rug(760, 840, 560, "#4a3040") + dog(700, 880, 1.7, 1) + chulk(1090, 880, 1.6, -1, sit=False, coat="#e6dfcf", tilt=-6, arm=[(-40, 60), (-70, 90)])
    b += rect(980, 720, 90, 12, "#4a2e1c", 3)
    return b


def last_sun():
    b = vgrad(0, 0, W, 600, "#f4d890", "#f8ecc8", "#c8dcec")
    b += circ(1160, 200, 80, "#fff8d8") + glow(1160, 200, 520, "#ffe8a0", .8) + hill(600, "#a8b078", 481, 18) + vgrad(0, 580, W, 320, "#7a8a58", "#3a4a2a")
    b += rect(0, 560, W, 20, "#6a5a40")
    b += g(rect(-200, -260, 400, 260, "#d8cdb0") + rect(-150, -200, 100, 90, "#8aa0b8") + rect(50, -200, 100, 90, "#8aa0b8") + glow(0, -150, 360, "#fff2c8", .4), 800, 640, 1.0) + glow(800, 480, 400, "#fff2c8", .25)
    b += chulk(800, 890, 1.55, 1, coat="#e6dfcf", sit=False, arm=[(30, 60), (50, 40)]) + "".join(path(f"M{1300 + k * 40} {300 - k * 20} q10 -14 20 0 q10 -14 20 0", "none", "#3a3a40", 3) for k in range(3))
    return b


# ---------------------------------------------------------------- covers (3000x3000)
def cover(lang="en"):
    S = 3000
    b = f'<rect width="{S}" height="{S}" fill="#17121a"/>' + vgrad(0, 0, S, 2000, "#2a2438", "#4a3a52", "#8a6a5a")
    b += circ(2350, 1500, 200, "#f0e4c8") + glow(2350, 1500, 800, "#f0d8a0", .3) + snowfall(9, 90, .9, 0, S, 0, 2400).replace("r=\"", "r=\"") if False else ""
    b += circ(2350, 1500, 200, "#f0e4c8") + glow(2350, 1500, 800, "#f0d8a0", .3)
    b += rect(0, 2150, S, 850, "#1a141c") + path("M0 2200 C600 2120 1200 2170 1800 2110 C2300 2070 2700 2130 3000 2100 L3000 3000 L0 3000 Z", "#241c28")
    b += g(window(0, 0, 420, 520, ("#d8dce0", "#f0f0f0"), rain=False, seed=7, curtain="#6a3040", garden=False), 330, 1650, 2.2)
    b += g(chulk(0, 0, 1, 1, tilt=-6, arm=[(30, 70), (60, 60)]), 1250, 2900, 3.0)
    b += g(liza(0, 0, 1, -1, dress="#d6deea"), 1850, 2900, 2.8)
    b += g(candle(0, 0, 1.0), 1560, 2420, 3.0) + glow(1560, 2300, 500, "#ffc873", .45)
    if lang == "ru":
        a, t, sub = "ИВАН ТУРГЕНЕВ", [("Дневник", 330), ("лишнего человека", 270)], ["ПОВЕСТЬ · 1850"]
    else:
        a, t, sub = "IVAN TURGENEV", [("The Diary of a", 250), ("Superfluous Man", 290)], ["A STORY · 1850"]
    txt = f'<g font-family="Lora, Georgia, serif" text-anchor="middle"><text x="1500" y="250" font-size="96" letter-spacing="30" fill="{GOLD}">{a}</text>'
    y = 600
    for w, fs in t:
        txt += f'<text x="1500" y="{y}" font-size="{fs}" font-weight="700" fill="{CREAM}">{w}</text>'; y += fs + 20
    txt += f'<rect x="1270" y="{y}" width="460" height="6" fill="{GOLD}"/>'
    for k, w in enumerate(sub):
        txt += f'<text x="1500" y="{y + 130 + k * 120}" font-size="78" letter-spacing="14" fill="{CREAM}" opacity=".88">{w}</text>'
    return svg(b + txt + "</g>", S, S, False)


NAMES = {"01_study_doctor": study_doctor, "02_parents": parents, "03_sparrow_window": sparrow_window, "04_rickman_hall": rickman_hall, "05_father_night": father_night,
         "06_old_garden": old_garden, "07_cold_morning": cold_morning, "08_snow_window": snow_window, "09_fifth_horse": fifth_horse, "10_town_o": town_o,
         "11_nurse_dialogue": nurse_dialogue, "12_ozhogin_house": ozhogin_house, "13_bullfinch": bullfinch, "14_happy_morning": happy_morning, "15_grove_walk": grove_walk,
         "16_sunset_cliff": sunset_cliff, "17_carriage_dusk": carriage_dusk, "18_desk_morning": desk_morning, "19_hall_prince": hall_prince, "20_mirror": mirror_scene,
         "21_drawing_room": drawing_room_scene, "22_prince_enters": prince_enters, "23_first_evening": first_evening, "23b_liza_listens": liza_listens,
         "24_corner_watchman": corner_watchman, "24b_ozhogin_hint": ozhogin_hint, "25_prince_charm": prince_charm, "26_pomade_shop": pomade_shop, "27_ball_hall": ball_hall,
         "28_mazurka_lady": mazurka_lady, "29_confidente": confidente, "30_challenge": challenge, "31_colonel_room": colonel_room, "32_duel_grove": duel_grove,
         "33_pistol_shot": pistol_shot, "35_town_turns": town_turns, "36_carriage_meeting": carriage_meeting, "37_church_liza": church_liza, "38_pandopipoulo": pandopipoulo,
         "39_ozhogin_study": ozhogin_study, "40_liza_cold": liza_cold, "40b_dinner_silence": dinner_silence, "41_garden_path": garden_path, "42_summerhouse": summerhouse,
         "43_liza_accepts": liza_accepts, "44_thaw_room": thaw_room, "45_dog_trezor": dog_trezor, "46_last_sun": last_sun}

if __name__ == "__main__":
    import artlib
    os.makedirs("art", exist_ok=True)
    for n, fn in NAMES.items():
        artlib._ids[0] = 0
        open(f"art/{n}.svg", "w").write(svg(fn()))
    artlib._ids[0] = 0
    open("art/cover.svg", "w").write(cover("en"))
    artlib._ids[0] = 0
    open("art/cover_ru.svg", "w").write(cover("ru"))
    print(len(NAMES), "pictures + cover")

#!/usr/bin/env python3
"""The illustrations of First Love: art/*.svg (1600x900) and the two covers (3000x3000). Flat colour figures after the helpers of The Garnet Bracelet (artlib.py).
The same people look the same everywhere: Vladimir, a slim boy of sixteen in a blue-grey jacket; Zinaida, golden-haired, in pink (white scarf in the garden); the old Princess
Zasyekina, stout, plain, in green with a worsted kerchief; the father, tall, dark, in a dark frock coat and grey hat; the mother, in plum and a cap; Lushin (black cropped hair,
dark coat), Count Malevsky (slim, dark moustache), Maidanov (long black hair), Belovzorov (red hussar), Nirmatsky (curly, pockmarked, open coat), old Boniface.
The whip is never shown and the father's affair is only suggested. Run in this folder: it writes art/*.svg (render.py makes the PNGs)."""
import math, os
import artlib


def write(path_, text):
    """Writes the file only when its content changed, so that render.py redraws only the changed pictures."""
    if not os.path.exists(path_) or open(path_).read() != text:
        open(path_, "w").write(text)

from artlib import *

def paper(x, y, w, h, rot=0, text=True, col="#f1ead6"):
    b = rect(0, 0, w, h, col, 3, 'stroke="#c8bc9c" stroke-width="2"')
    if text:
        b += "".join(line(12, 16 + i * 12, w - 12 - (i % 3) * 14, 16 + i * 12, "#5a4a3a", 2, op(.6)) for i in range(int((h - 20) / 12)))
    return f'<g transform="translate({x} {y}) rotate({rot})">{b}</g>'

def flowers(seed, x0, x1, y0, y1, n=60, cols=("#c8404c", "#e8a0c0", "#f4d870", "#a050a0", "#f0f0e8")):
    r = R(seed)
    return "".join(circ(r.uniform(x0, x1), r.uniform(y0, y1), r.uniform(7, 14), r.choice(cols)) for _ in range(n))

def starsky(seed, n=70, h=520, top="#0d1030", bot="#2a2c58"):
    r = R(seed)
    return vgrad(0, 0, W, h, top, bot) + "".join(circ(r.uniform(0, W), r.uniform(0, h - 60), r.uniform(1.2, 3), "#f4efe0", op(f"{r.uniform(.4, 1):.2f}")) for _ in range(n))

# ---------------------------------------------------------------- the people
def vlad(x, y, s=1.0, flip=1, **k):
    k.setdefault("coat", "#4a5a7a")
    return man(x, y, s * .93, flip, hair="#8a5a34", style="short", wide=.8, **k)

def vlad40(x, y, s=1.0, flip=1, **k):
    k.setdefault("coat", "#2c2c38")
    return man(x, y, s, flip, hair="#1c1418", style="short", wide=.95, **k)

def zina(x, y, s=1.0, flip=1, **k):
    k.setdefault("dress", "#e49ab0")
    return woman(x, y, s * .98, flip, hair="#e0b050", style="long", **k)

def princ(x, y, s=1.0, flip=1, **k):
    k.setdefault("dress", "#5a7a52")
    return woman(x, y, s * .95, flip, hair="#8a8a84", style="bun", wide=1.4, tilt=3, **k)

def father(x, y, s=1.0, flip=1, **k):
    k.setdefault("coat", "#2e2e3c")
    return man(x, y, s, flip, hair="#4a3426", style="short", tall=1.07, wide=.88, **k)

def mother(x, y, s=1.0, flip=1, **k):
    k.setdefault("dress", "#5a3a5a")
    return woman(x, y, s, flip, hair="#6a5a4a", style="bun", wide=1.1, **k)

def lushin(x, y, s=1.0, flip=1, **k):
    k.setdefault("coat", "#26262c")
    return man(x, y, s, flip, hair="#17121a", style="short", moust="#17121a", wide=.9, **k)

def malev(x, y, s=1.0, flip=1, **k):
    k.setdefault("coat", "#3c3050")
    return man(x, y, s, flip, hair="#1c1418", style="short", moust="#1c1418", wide=.78, tall=1.04, **k)

def maid(x, y, s=1.0, flip=1, **k):
    k.setdefault("coat", "#2a2a36")
    return man(x, y, s, flip, hair="#17121a", style="long", wide=.72, tall=1.08, **k)

def belov(x, y, s=1.0, flip=1, **k):
    k.setdefault("coat", "#a02830")
    return man(x, y, s, flip, hair="#e4c476", style="short", wide=1.28, tall=1.04, trousers="#2a3a6a", **k)

def nirm(x, y, s=1.0, flip=1, **k):
    k.setdefault("coat", "#4e4a3c")
    return man(x, y, s, flip, hair="#1c1418", style="short", wide=.92, tall=.94, **k)

def bonif(x, y, s=1.0, flip=1, **k):
    k.setdefault("coat", "#44503e")
    return man(x, y, s, flip, hair="#cfcfc8", style="short", wide=.85, tall=.98, **k)

def philip(x, y, s=1.0, flip=1, **k):
    k.setdefault("coat", "#5a4a3a")
    return man(x, y, s, flip, hair="#6a4a2a", style="short", wide=.85, **k)

def cadet(x, y, s=1.0, flip=1, **k):
    k.setdefault("coat", "#26365a")
    return man(x, y, s * .62, flip, hair="#d8b060", style="short", wide=.9, **k)

def hat(x, y, s=1.0, tall=1.0, flip=1, col="#8a8a90", sit=False):
    hx = x + 6 * s * flip
    hy = y + ((-222 if sit else -262) * tall - 52) * s
    return ell(hx, hy + 14 * s, 38 * s, 9 * s, col) + rect(hx - 24 * s, hy - 14 * s, 48 * s, 28 * s, col, 5 * s)

def parasol(x, y, s=1.0, col="#e88aa4"):
    return g(line(0, 0, 0, -150, "#3a2a1c", 5) + path("M-110 -150 C-90 -230 90 -230 110 -150 C60 -170 -60 -170 -110 -150 Z", col), x, y, s)

def chair2(x, y, s=1.0, col="#5a3a24", flip=1):
    return chair(x, y, s, col, flip)

def kitten(x, y, s=1.0):
    return g(ell(0, -14, 24, 14, "#c8b088") + circ(22, -26, 13, "#c8b088") + path("M16 -36 L20 -48 L26 -36 Z M26 -36 L32 -46 L34 -34 Z", "#c8b088") + "".join(line(-14 + i * 14, -22, -14 + i * 14, -22 + 10, "#8a6a40", 3) for i in range(3)) + path("M-24 -16 q-14 -10 -6 -24", "none", "#8a6a40", 5), x, y, s)

def sofa2(x, y, w=380, col="#5a2e34", flip=1):
    return g(rect(-w / 2, -150, w, 120, col, 22) + rect(-w / 2 - 22, -118, 52, 118, col, 18) + rect(w / 2 - 30, -118, 52, 118, col, 18) + rect(-w / 2 + 20, -60, w - 40, 56, "#6e3a40", 14), x, y, 1, flip)

def desk(x, y, w=460, s=1.0):
    return g(rect(-w / 2, 0, w, 22, "#4a2e1c", 4) + rect(-w / 2 + 20, 22, 24, 170, "#4a2e1c") + rect(w / 2 - 44, 22, 24, 170, "#4a2e1c"), x, y, s)

def papers(x, y, s=1.0, rot=0):
    return paper(x, y, 90 * s, 60 * s, rot, True)

def book(x, y, col="#7a3a30", s=1.0):
    return g(rect(0, -26, 70, 26, col, 3) + rect(4, -22, 62, 18, "#efe6d2"), x, y, s)

def sparrows(seed, n, y0, y1, col="#1c1c20"):
    r = R(seed)
    return "".join(g(path("M-10 0 q6 -12 12 0 q6 -12 12 0 L8 8 Z", col), r.uniform(100, 1500), r.uniform(y0, y1), r.uniform(.8, 1.3)) for _ in range(n))

# ---------------------------------------------------------------- backgrounds
def day_sky(top="#86c0e6", bot="#f4ecd4", h=560, sun=True):
    return vgrad(0, 0, W, h, top, bot) + (glow(1250, 110, 360, "#fff4c8", .5) if sun else "")

def meadow(y=560, seed=3, c1="#8aa858", c2="#4a6a30"):
    return hill(y - 20, "#7a9a5a", seed, 24) + vgrad(0, y, W, H - y, c1, c2) + tufts(seed, y + 30, H - 30, 40, "#b8c070")

def leafy(x, base, h, seed, autumn=False):
    return tree(x, base, h, seed=seed, leaf=("#5a8a3c", "#6a9a44", "#467a34") if not autumn else ("#c8982c", "#d8b040", "#7a9a4a"))

def fence(y=600, x0=0, x1=W, col="#8a6a44", h=150):
    return rect(x0, y - 20, x1 - x0, 14, col) + rect(x0, y + 50, x1 - x0, 14, col) + "".join(rect(x, y - h + 60, 18, h, col) + path(f"M{x} {y-h+60} l9 -14 l9 14 Z", col) for x in range(int(x0), int(x1), 64))

def manor(x, y, s=1.0, lit=False):
    b = rect(-300, -200, 600, 200, "#e6d6a0") + path("M-330 -196 L-220 -300 L220 -300 L330 -196 Z", "#4a7a52") + path("M-130 -200 L0 -330 L130 -200 Z", "#e6d6a0") + path("M-120 -204 L0 -318 L120 -204 Z", "none", "#d8c88a", 4)
    b += "".join(rect(cx - 8, -200, 16, 200, "#f4efe0") + rect(cx - 14, -208, 28, 10, "#f4efe0") for cx in (-120, -60, 0, 60, 120))
    for dx in (-250, -190, 190, 250):
        b += rect(dx - 20, -150, 40, 80, "#ffcf7e" if lit else "#5a6a82") + line(dx, -150, dx, -70, "#e6d6a0", 4)
    b += rect(-30, -90, 60, 90, "#4a3024")
    return g(b, x, y, s)

def wing(x, y, s=1.0, lit=False, open_shutters=True):
    b = rect(-170, -150, 340, 150, "#d8c8a0") + path("M-196 -148 L-120 -214 L120 -214 L196 -148 Z", "#7a4a3a") + rect(-22, -96, 44, 96, "#4a3024")
    for dx in (-120, 100):
        b += rect(dx - 30, -128, 60, 60, "#ffcf7e" if lit else "#5a6a82") + line(dx, -128, dx, -68, "#d8c8a0", 4)
        if open_shutters:
            b += rect(dx - 52, -128, 20, 60, "#3a6a4a") + rect(dx + 32, -128, 20, 60, "#3a6a4a")
    return g(b, x, y, s)

def room(col="#8a8460", stripe="#7c7656", lit=False, night=False, win=True, seed=1, rugcol="#5a2a3c", curtain="#6a3040", fy=640, shabby=False):
    b = wall(col, stripe, "#3a251c", fy)
    if win:
        b += window(1090, 100, 300, 360, ("#0e1230", "#2a2c58") if night else ("#aebcc8", "#dce0dc"), rain=False, seed=seed, curtain=curtain, garden=not night)
    if not shabby:
        b += frame(160, 150, 210, 160, "#5a4a60") + frame(430, 170, 150, 120, "#4a5a50")
    b += rug(760, 830, 700, rugcol)
    if lit:
        b += glow(800, 420, 620, "#ffc873", .35)
    return b

def night_garden(seed=1, moon=True):
    b = starsky(seed, 80, 560, "#0a0e2a", "#222a52") + (circ(1300, 140, 44, "#f4ecd0") + glow(1300, 140, 220, "#f4ecd0", .25) if moon else "")
    b += hill(560, "#1c2a2a", seed + 3, 20) + vgrad(0, 580, W, 320, "#1e2a24", "#0e1612")
    return b

def lightning(x, y, s=1.0, col="#f4f0ff"):
    return g(path("M0 0 L-30 120 L10 110 L-40 260 L50 90 L8 100 L40 0 Z", col) + glow(0, 120, 200, "#c8d0ff", .4), x, y, s)

def bell_tower(x, y, s=1.0, col="#e8e0cc"):
    return g(rect(-30, -220, 60, 220, col) + path("M-36 -220 L0 -290 L36 -220 Z", "#4a7a52") + rect(-14, -200, 28, 50, "#4a4450") + circ(0, -310, 8, GOLD), x, y, s)

# ---------------------------------------------------------------- the pictures
def frame_room():
    b = room("#6a5240", "#5a4434", lit=True, night=True, seed=1, rugcol="#3a2438", curtain="#4a2430")
    b += table(800, 640, 560, 150, "#d8d0b8") + candle(640, 628, 1.3) + candle(960, 628, 1.3)
    b += g(ell(0, 0, 22, 10, "#cfd6e4") + path("M-12 0 L-8 -50 L8 -50 L12 0 Z", "#cfd6e4"), 780, 636, 1.2) + g(ell(0, 0, 18, 8, "#cfd6e4") + path("M-10 0 L-6 -44 L6 -44 L10 0 Z", "#cfd6e4"), 840, 640, 1.1)
    b += man(430, 820, 1.55, 1, coat="#3a2a34", hair="#6a5a4a", style="short", wide=1.2, sit=True, seat="#5a2e34", arm=[(30, 60), (70, 20)])
    b += man(1180, 820, 1.55, -1, coat="#34384a", hair="#d8c8a0", style="short", wide=1.5, sit=True, seat="#5a2e34", arm=[(30, 60), (60, 70)])
    b += vlad40(800, 900, 1.7, 1, tilt=-3, arm=[(40, 60), (100, 70)])
    b += g(path("M0 0 c14 -26 -12 -40 6 -70", "none", "#d8d0c0", 4, op(.4)), 470, 520, 1.0) + glow(470, 560, 90, "#ff9a3a", .35)
    return b

def dacha_meadow():
    b = day_sky() + sparrows(11, 9, 90, 300) + hill(520, "#8aa07a", 5, 26) + meadow(580, 6) + bell_tower(1380, 560, 1.1) + leafy(1500, 640, 330, 12) + leafy(130, 700, 380, 13)
    b += horse(1000, 810, 1.05, -1, col="#7a4a2a") + vlad(560, 880, 1.65, 1, arm=[(30, 50), (50, 20)], arm2=[(20, 60), (40, 90)], tilt=-10) + book(480, 880, "#7a3a30", 1.0)
    b += "".join(path(f"M{x} {y} q8 -10 18 0 q-8 12 -18 0 Z", "#f4f0e0", e=op(.9)) for x, y in ((300, 400), (800, 360), (1150, 300)))
    return b

def wallpaper_wing():
    b = day_sky("#9ccbe6", "#f2ecd2") + meadow(600, 14) + manor(800, 740, 1.5) + wing(250, 760, 1.2) + wing(1350, 760, 1.2)
    b += g(rect(-34, -90, 68, 90, "#c8b890") + rect(-26, -80, 52, 60, "#8a7a5a") + "".join(rect(-22 + i * 14, -78, 8, 50, "#d8c8a0") for i in range(3)), 250, 640, 1.0)
    b += "".join(g(ell(0, 0, 11, 14, SKIN) + path("M-12 -4 C-12 -22 12 -22 12 -4 Z", c), x, y, 1.0) for x, y, c in ((1230, 668, "#8a5a40"), (1450, 668, "#d8b050")))
    b += vlad(980, 900, 1.55, -1, arm=[(10, 70), (20, 100)], arm2=[(-10, 70), (0, 100)]) + tufts(15, 800, 880, 30, "#a8b868")
    return b

def raspberry_girl():
    b = day_sky() + meadow(520, 21) + leafy(1420, 640, 420, 22) + leafy(100, 660, 440, 23)
    r = R(24)
    for gx in (300, 600, 1000, 1300):
        b += "".join(ell(gx + r.uniform(-120, 120), 640 + r.uniform(-40, 60), r.uniform(34, 56), r.uniform(26, 44), r.choice(["#4a7a3c", "#5a8a44", "#3a6a34"])) for _ in range(9)) + "".join(circ(gx + r.uniform(-110, 110), 640 + r.uniform(-30, 60), 6, "#b8283a") for _ in range(6))
    b += zina(800, 840, 1.45, 1, dress="#e8a0b4", arm=[(50, 40), (110, 10)], arm2=[(30, 50), (70, 30)]) + g(path("M-34 -40 C-30 -66 30 -66 34 -40 Z", "#f4f0e8") , 800 + 8, 840 - 400, 1.3)
    for x, f, fn, tl in ((520, 1, belov, -8), (640, 1, malev, -10), (1010, -1, maid, -10), (1130, -1, nirm, -8)):
        b += fn(x, 860, 1.35, f, tilt=tl, arm=[(10, 70), (20, 100)])
    b += rect(0, 700, 380, 14, "#9a7a50") + rect(0, 780, 380, 14, "#9a7a50") + "".join(rect(x, 650, 16, 250, "#9a7a50") for x in (30, 130, 230, 330)) + vlad(160, 900, 1.5, -1, arm=[(10, 70), (20, 100)]) + lushin(310, 900, 1.5, -1, arm=[(10, 70), (20, 100)])
    b += g(line(0, 0, 90, 12, "#3a2a1c", 8) + rect(60, 4, 44, 12, "#8a6a40", 3), 430, 870, 1.0)
    return b

def mothers_letter():
    b = room("#8a7a64", "#7a6a54", lit=False, seed=31, rugcol="#5a3a3c", curtain="#4a5a6a")
    b += desk(700, 640, 520, 1.0) + papers(560, 586, 1.4, -5) + g(rect(0, -20, 110, 80, "#9a9890", 3) + circ(55, 36, 14, "#6a3a24"), 760, 600, 1.0) + lamp(900, 640, .8, "#5a7a5a", False)
    b += mother(520, 900, 1.65, 1, sit=True, seat="#5a3a24", arm=[(40, 60), (70, 80)], arm2=[(20, 70), (40, 90)], tilt=4) + vlad(1090, 900, 1.55, -1, arm=[(-10, 70), (-20, 100)], arm2=[(-10, 80), (-20, 110)], coat="#4a5a7a")
    return b

def princess_parlour():
    b = room("#7a6a50", "#6c5c44", seed=41, rugcol="#4a3a30", curtain="#5a5a52", shabby=True) + rect(160, 180, 180, 130, "#5a4a3a", 4) + rect(172, 192, 156, 106, "#8a8a7a")
    b += g(rect(-40, -90, 80, 14, "#7a5a3a", 5) + rect(-38, -76, 10, 76, "#7a5a3a") + rect(28, -76, 10, 76, "#7a5a3a") + rect(-42, -200, 12, 118, "#7a5a3a", 5) + rect(-70, -150, 36, 10, "#7a5a3a"), 600, 840, 1.7)
    b += princ(600, 842, 1.5, 1, sit=True, arm=[(30, 50), (60, 70)], arm2=[(10, 60), (20, 90)])
    b += bonif(1290, 880, 1.5, -1, arm=[(-10, 80), (-50, 90)]) + g(ell(0, 0, 34, 8, "#dfe3ea") + path("M-20 -4 L20 -4 L26 -12 L-24 -12 Z", "#c8c0b0"), 1210, 760, 1.0)
    b += vlad(980, 900, 1.6, -1, tilt=6, arm=[(20, 70), (40, 100)], arm2=[(10, 80), (10, 110)])
    return b

def wool_winding():
    b = room("#9a9070", "#8a8060", seed=42, rugcol="#5a3a40", curtain="#d8d4c8", win=False) + rect(1040, 120, 360, 460, "#e8e4d8") + glow(1200, 340, 520, "#fff4c8", .65) + rect(1030, 110, 380, 14, "#c8c0a8") + rect(1030, 575, 380, 14, "#c8c0a8")
    b += zina(520, 890, 1.65, 1, sit=True, seat="#5a3a24", dress="#6a5a60", arm=[(60, 40), (130, 40)], arm2=[(40, 60), (110, 70)], tilt=-4) + vlad(1000, 890, 1.6, -1, sit=True, seat="#5a3a24", arm=[(-50, 40), (-120, 40)], arm2=[(-30, 70), (-100, 60)], tilt=8)
    b += path("M700 600 Q780 620 860 590 L880 640 Q790 670 690 650 Z", "#c8283a") + "".join(line(700 + i * 8, 596 + i * 3, 704 + i * 8, 650 + i * 2, "#e8505a", 2) for i in range(22))
    b += g(rect(0, 0, 50, 70, "#efe6d2", 3) + circ(25, 35, 22, "#c8283a"), 600, 600, 1.0)
    return b

def kitten_hussar():
    b = room("#8a7a60", "#7a6a50", seed=43, rugcol="#5a3a40", curtain="#5a5a52", shabby=True)
    b += g(rect(-40, -90, 80, 14, "#7a5a3a", 5) + rect(-38, -76, 10, 76, "#7a5a3a") + rect(28, -76, 10, 76, "#7a5a3a") + rect(-42, -200, 12, 118, "#7a5a3a", 5), 330, 830, 1.6) + princ(330, 832, 1.45, 1, sit=True, arm=[(30, 50), (60, 70)], arm2=[(10, 60), (20, 90)])
    b += kitten(760, 870, 1.9) + zina(900, 890, 1.6, -1, dress="#e8c8c0", tilt=24, arm=[(-30, 80), (-70, 120)], arm2=[(-10, 80), (-30, 120)]) + belov(1180, 900, 1.65, -1, arm=[(-30, 70), (-70, 50)], arm2=[(-10, 80), (-20, 110)])
    b += vlad(1470, 900, 1.45, -1, arm=[(10, 70), (20, 100)], tilt=6) + rect(1380, 160, 160, 520, "#3a2a1c") + rect(1390, 170, 140, 510, "#7a5a40", 3)
    return b

def parents_table():
    b = room("#7a5a48", "#6a4a3a", lit=True, seed=44, rugcol="#4a2230", curtain="#4a3a50")
    b += father(260, 780, 1.45, 1, sit=True, seat="#4a2e1c", arm=[(40, 60), (70, 70)]) + mother(1330, 780, 1.45, -1, sit=True, seat="#4a2e1c", arm=[(30, 60), (60, 70)], arm2=[(10, 70), (20, 80)])
    b += vlad(800, 830, 1.35, 1, sit=True, seat="#4a2e1c", tilt=34, arm=[(30, 60), (60, 70)])
    b += table(800, 600, 1000, 190, "#efe8d6") + "".join(plate(x, 612, c, .85) for x, c in ((420, "#b8602c"), (800, "#c89048"), (1180, "#a84a3a"))) + candle(620, 590, 1.1) + candle(980, 590, 1.1)
    return b

def father_bows():
    b = day_sky("#9ccbe6", "#f2ecd2") + meadow(560, 51) + leafy(1450, 660, 440, 52) + leafy(120, 700, 420, 53)
    b += path("M0 840 C500 780 1000 800 1600 770 L1600 900 L0 900 Z", "#b8a888") + fence(660, 0, 700, "#9a7a50", 140)
    b += zina(1020, 880, 1.6, -1, dress="#f0c8d0", arm=[(-20, 70), (-10, 90)], arm2=[(-30, 80), (-40, 90)]) + g(ell(0, 0, 60, 16, "#e8d4a0") + path("M-30 -6 C-26 -40 26 -40 30 -6 Z", "#e8d4a0") + path("M-58 0 q-8 30 -2 54", "none", "#7ab0e0", 8), 1010, 398, 1.0)
    b += father(560, 880, 1.7, 1, tilt=12, arm=[(30, 50), (60, 60)]) + hat(560, 880, 1.7, 1.07, 1)
    b += vlad(250, 640, 1.0, 1, arm=[(10, 70), (20, 100)])
    return b

def the_dinner():
    b = room("#7a6a50", "#6a5a42", lit=True, seed=61, rugcol="#4a2a30", curtain="#5a4a50")
    b += princ(300, 790, 1.4, 1, sit=True, seat="#4a2e1c", dress="#5a7a52", arm=[(40, 60), (80, 40)]) + father(560, 790, 1.4, 1, sit=True, seat="#4a2e1c") + zina(760, 790, 1.4, -1, sit=True, seat="#4a2e1c", dress="#a8b4d8", tilt=3)
    b += mother(1180, 790, 1.4, -1, sit=True, seat="#4a2e1c", arm=[(30, 60), (60, 70)]) + vlad(1400, 790, 1.4, -1, sit=True, seat="#4a2e1c", tilt=10)
    b += table(850, 610, 1250, 190, "#f0ece0") + "".join(plate(x, 620, c, .85) for x, c in ((340, "#b8602c"), (580, "#c89048"), (760, "#a84a3a"), (1180, "#b8602c"), (1400, "#c89048"))) + samovar(950, 612, .7) + candle(660, 600, 1.1)
    return b

def forfeits_game():
    b = room("#8a7a5a", "#7a6a4a", lit=True, night=True, seed=71, rugcol="#5a2a3c", curtain="#6a3040")
    b += g(rect(-40, -90, 80, 14, "#7a5a3a", 5) + rect(-38, -76, 10, 76, "#7a5a3a") + rect(28, -76, 10, 76, "#7a5a3a"), 800, 840, 1.5)
    b += zina(800, 722, 1.45, 1, dress="#e8a0b4", arm=[(20, -80), (30, -150)], arm2=[(10, -60), (24, -120)]) + g(ell(0, 0, 54, 14, "#3a3a44") + path("M-34 -4 C-30 -44 30 -44 34 -4 Z", "#3a3a44"), 830, 330, 1.2)
    for x, f, fn in ((400, 1, belov), (520, 1, malev), (640, 1, nirm), (1000, -1, maid), (1130, -1, lushin)):
        b += fn(x, 890, 1.45, f, arm=[(30, 60), (60, 20)], arm2=[(10, 70), (20, 100)])
    b += vlad(1380, 900, 1.5, -1, tilt=-6, arm=[(-10, 70), (-20, 100)])
    return b

def evening_games():
    b = room("#6a5a48", "#5a4a38", lit=True, night=True, seed=81, rugcol="#4a2a36", curtain="#5a3040")
    b += f'<g transform="translate(760 850) rotate(-90) scale(1.3)">{nirm(0, 0, 1.0, 1)}</g>'
    b += zina(900, 770, 1.4, 1, dress="#e8a0b4", arm=[(20, -70), (30, -140)], arm2=[(-10, 20), (-20, 60)], tilt=-8)
    b += maid(260, 900, 1.5, 1, arm=[(40, -40), (60, -120)], arm2=[(10, 70), (20, 100)]) + malev(1150, 900, 1.5, -1, arm=[(-30, 60), (-60, 40)]) + belov(1330, 900, 1.5, -1) + lushin(480, 900, 1.5, 1, arm=[(30, 60), (60, 20)])
    b += f'<g opacity=".95">{paper(1010, 560, 120, 90, 10, False, "#f0b0c0")}</g>' + vlad(1500, 900, 1.35, -1, tilt=-4)
    b += "".join(path(f"M{x} {y} q10 -16 22 -6 q-10 -22 -22 6", "none", "#f4e8d8", 3, op(.7)) for x, y in ((600, 450), (1080, 430), (1200, 480)))
    return b

def night_clouds():
    b = night_garden(91) + "".join(ell(x, y, rx, ry, c, op(.85)) for x, y, rx, ry, c in ((300, 120, 340, 70, "#14141e"), (800, 200, 420, 90, "#1c1c28"), (1300, 100, 380, 80, "#14141e"), (500, 320, 300, 60, "#242434"), (1100, 340, 360, 70, "#1c1c28")))
    b += manor(380, 760, 1.2, lit=False) + wing(1180, 780, 1.1, lit=True) + tree(120, 820, 380, trunk="#14100c", leaf=("#142018", "#1c2c20", "#101a14"), seed=92)
    b += path("M0 880 C400 840 900 850 1600 830", "none", "#2e2a24", 70, op(.6)) + vlad(820, 890, 1.6, 1, tilt=-8, arm=[(20, 70), (30, 100)]) + glow(1180, 700, 360, "#ffc873", .3)
    return b

def lightning_window():
    b = rect(0, 0, W, H, "#06070e") + vgrad(0, 0, W, 560, "#0a0c1e", "#2a2c58") + lightning(560, 60, 1.6, "#e8ecff") + lightning(1040, 120, 1.0, "#d8e0ff") + glow(800, 260, 800, "#8090d0", .3)
    b += hill(600, "#0e1220", 95, 14) + vgrad(0, 620, W, 280, "#101626", "#06080e") + rect(300, 560, 160, 90, "#1a2038") + rect(1180, 560, 100, 80, "#1a2038")
    b += rect(0, 0, 160, H, "#1a120e") + rect(1440, 0, 160, H, "#1a120e") + rect(0, 760, W, 140, "#1a120e") + rect(0, 0, W, 60, "#1a120e") + line(800, 60, 800, 760, "#2a1c14", 22) + line(160, 330, 1440, 330, "#2a1c14", 18)
    b += g(vlad(0, 0, 1.0, -1, coat="#0c0c14", arm=[(-10, 70), (-24, 90)]), 1160, 900, 1.75) + g(rect(0, 0, 220, 20, "#2a1c14", 4), 1000, 740, 1.0)
    return b

def father_bench():
    b = day_sky("#9ccbe6", "#f2ecd2") + meadow(560, 101) + leafy(1450, 680, 460, 102) + leafy(1120, 640, 360, 103) + leafy(120, 700, 400, 104)
    b += path("M0 860 C500 820 1000 830 1600 810 L1600 900 L0 900 Z", "#b8a888")
    b += g(rect(-170, -70, 340, 18, "#5a3a24", 4) + rect(-160, -52, 14, 52, "#3a2a1c") + rect(146, -52, 14, 52, "#3a2a1c") + rect(-170, -140, 340, 14, "#5a3a24", 4) + rect(-150, -126, 10, 60, "#3a2a1c") + rect(140, -126, 10, 60, "#3a2a1c"), 620, 840, 1.6)
    b += father(600, 842, 1.5, 1, sit=True, arm=[(30, 70), (80, 100)], arm2=[(30, 60), (70, 80)], tilt=-3) + line(700, 740, 800, 840, "#3a2a1c", 5) + vlad(1000, 890, 1.6, -1, arm=[(-30, 60), (-60, 50)], tilt=-4)
    return b

def hat_fence():
    b = day_sky("#9ccbe6", "#f2ecd2") + meadow(560, 111) + leafy(1450, 700, 420, 112) + wing(1100, 640, 1.0) + fence(740, 0, W, "#9a7a50", 170)
    b += g(ell(0, 14, 38, 9, "#8a8a90") + rect(-24, -14, 48, 28, "#8a8a90", 5), 600, 640, 1.6) + path("M600 640 l80 0", "none", "#e8e4d8", 6, op(.0)) + vlad(220, 900, 1.9, 1, arm=[(30, 40), (60, 20)], tilt=-4)
    b += "".join(path(f"M{x} {y} q10 -10 22 0", "none", "#4a4a44", 3) for x, y in ((700, 600), (760, 580), (820, 600)))
    return b

def petition_door():
    b = room("#7a6a50", "#6c5c44", seed=121, rugcol="#4a3a30", curtain="#5a5a52", shabby=True)
    b += rect(1180, 150, 220, 500, "#3a2a1c") + rect(1190, 160, 130, 490, "#2a1e16") + g(ell(0, 0, 40, 48, "#e4cfc0") + path("M-40 -10 C-40 -60 40 -60 40 -10 C40 10 20 -10 0 -10 C-20 -10 -40 10 -40 -10 Z", "#e0b050") + circ(14, -4, 4, INK) + circ(-14, -4, 4, INK), 1250, 300, 1.2)
    b += desk(540, 700, 440, 1.0) + papers(430, 640, 1.8, -3) + candle(660, 690, 1.0) + vlad(520, 880, 1.6, 1, sit=True, seat="#5a3a24", tilt=14, arm=[(40, 50), (90, 60)], arm2=[(30, 60), (70, 70)])
    b += g(rect(-40, -90, 80, 14, "#7a5a3a", 5) + rect(-38, -76, 10, 76, "#7a5a3a") + rect(28, -76, 10, 76, "#7a5a3a"), 960, 880, 1.5) + princ(960, 880, 1.5, -1, sit=True, arm=[(-30, 50), (-50, 70)], arm2=[(-10, 60), (-20, 90)])
    return b

def zinaida_circle():
    b = room("#7a6a50", "#6c5c44", lit=True, seed=131, rugcol="#5a2a3c", curtain="#5a4a50", shabby=True)
    b += sofa2(800, 800, 460, "#7a4a50") + zina(800, 800, 1.6, 1, sit=True, dress="#e8a0b4", arm=[(40, 50), (90, 40)], arm2=[(20, 60), (60, 50)])
    b += belov(330, 890, 1.55, 1, arm=[(30, 60), (50, 70)]) + maid(520, 890, 1.55, 1, arm=[(30, 40), (60, 0)]) + malev(1130, 890, 1.55, -1, arm=[(-30, 60), (-60, 40)]) + lushin(1320, 890, 1.55, -1, arm=[(-30, 60), (-60, 80)])
    b += vlad(1000, 900, 1.45, -1, tilt=-8, arm=[(-30, 60), (-60, 50)])
    return b

def malevsky_chair():
    b = room("#7a6a50", "#6c5c44", lit=True, seed=141, rugcol="#5a2a3c", curtain="#5a4a50", shabby=True)
    b += zina(760, 840, 1.7, 1, sit=True, seat="#5a3a24", dress="#e8a0b4", arm=[(20, 70), (80, 60)], arm2=[(40, 60), (90, 50)], tilt=-4) + malev(560, 890, 1.7, 1, tilt=14, arm=[(20, 60), (90, 10)], arm2=[(10, 80), (20, 110)])
    b += vlad(1260, 900, 1.6, -1, tilt=10, arm=[(-10, 70), (-30, 60)])
    return b

def ruined_greenhouse():
    b = day_sky() + sparrows(151, 5, 100, 300) + hill(480, "#8aa07a", 15, 20) + meadow(560, 16) + bell_tower(250, 570, 1.2)
    b += g(rect(-380, -280, 760, 280, "#a89a84") + "".join(path(f"M{-330 + i * 130} 0 L{-330 + i * 130} -150 Q{-265 + i * 130} -220 {-200 + i * 130} -150 L{-200 + i * 130} 0 Z", "#6a5a48") for i in range(5)) + path("M-380 -280 L-300 -300 L-220 -270 L-100 -296 L40 -272 L200 -300 L380 -276 L380 -280 Z", "#8a7a64") + "".join(rect(-380 + i * 90, -296, 60, 18, "#b8a894") for i in range(0, 8, 2)), 900, 800, 1.5)
    b += vlad(980, 530, 1.5, -1, sit=True, arm=[(-40, 40), (-100, 60)], arm2=[(-20, 60), (-60, 80)], tilt=8)
    b += "".join(g(ell(0, 0, 14, 8, "#f4f4ee") + ell(-8, -6, 12, 8, "#e8e8e0"), x, y, 1.0) for x, y in ((420, 720), (560, 640), (1300, 760), (1400, 690))) + g(ell(0, 0, 18, 12, "#8a6a44") + circ(16, -8, 8, "#8a6a44") + path("M-18 2 L-34 10", "none", "#6a4a2a", 4), 1180, 482, 1.0)
    b += path("M1280 900 l-10 -160 M1300 900 l10 -200", "none", "#2a1e16", 14) + "".join(ell(1280 + dx, 700 - dy, 60, 30, "#8aa858") for dx, dy in ((0, 0), (40, 60), (-50, 40)))
    return b

def grass_fence():
    b = day_sky() + meadow(520, 161) + leafy(1450, 680, 440, 162) + leafy(150, 720, 380, 163)
    r = R(164)
    for gx in (300, 1000, 1350):
        b += "".join(ell(gx + r.uniform(-120, 120), 610 + r.uniform(-30, 60), r.uniform(34, 56), r.uniform(26, 44), r.choice(["#4a7a3c", "#5a8a44", "#3a6a34"])) for _ in range(8))
    b += vgrad(0, 700, W, 200, "#8aa858", "#5a7a38") + tufts(165, 720, 880, 50, "#c0c870") + rect(0, 590, 330, 12, "#9a7a50") + rect(0, 650, 330, 12, "#9a7a50") + "".join(rect(x, 540, 14, 150, "#9a7a50") for x in (30, 130, 230))
    b += zina(740, 880, 1.6, 1, sit=True, dress="#e8c4c8", tilt=12, arm=[(30, 50), (50, 80)], arm2=[(10, 60), (30, 90)]) + vlad(1180, 900, 1.5, -1, arm=[(-30, 80), (-60, 100)], arm2=[(-10, 60), (-30, 100)], tilt=-8)
    b += g(path("M0 0 L6 -40 M0 0 L-6 -30", "none", "#4a7a34", 4), 980, 880, 1.0)
    return b

def lushin_warns():
    b = room("#7a6a50", "#6c5c44", seed=171, rugcol="#5a3a40", curtain="#5a5a52", shabby=True)
    b += lushin(480, 900, 1.7, 1, arm=[(40, 60), (110, 20)], arm2=[(10, 70), (20, 110)], tilt=6) + vlad(1060, 840, 1.55, -1, sit=True, seat="#5a3a24", tilt=10, arm=[(-30, 50), (-60, 60)], arm2=[(-10, 60), (-40, 70)])
    return b

def iced_water():
    b = room("#7a6a50", "#6c5c44", seed=181, rugcol="#5a3a40", curtain="#5a5a52", shabby=True)
    b += zina(900, 890, 1.7, -1, dress="#e8a0b4", arm=[(-30, 60), (-80, 40)], arm2=[(-10, 70), (-20, 100)]) + g(path("M-14 0 L-18 -60 L18 -60 L14 0 Z", "#d8ecf4", e=op(.8)) + rect(-14, -40, 28, 30, "#bcd8e8", 0, op(.9)) + rect(-8, -52, 12, 10, "#f4f8fc", 3), 780, 820, 1.4)
    b += lushin(430, 900, 1.7, 1, arm=[(40, 60), (90, 40)], arm2=[(10, 70), (20, 110)]) + g(rect(-40, -90, 80, 14, "#7a5a3a", 5) + rect(-38, -76, 10, 76, "#7a5a3a") + rect(28, -76, 10, 76, "#7a5a3a"), 1330, 880, 1.5) + princ(1330, 880, 1.5, -1, sit=True, arm=[(-30, 50), (-50, 60)], arm2=[(-10, 60), (-20, 90)])
    return b

def bacchantes_tale():
    b = room("#6a5a48", "#5a4a38", lit=True, night=True, seed=191, rugcol="#4a2a36", curtain="#5a3040")
    b += sofa2(560, 820, 420, "#5a2e44") + zina(560, 820, 1.6, 1, sit=True, dress="#e8a0b4", arm=[(40, 50), (80, 60)], arm2=[(20, 60), (60, 70)], tilt=-6)
    b += maid(260, 900, 1.5, 1, arm=[(30, 60), (60, 20)]) + malev(1140, 900, 1.5, -1, arm=[(-30, 60), (-60, 40)]) + lushin(1290, 900, 1.5, -1) + belov(1450, 900, 1.5, -1)
    # the vision: a boat of girls in white on a moonlit river with torches on the bank
    v = vgrad(0, 0, 420, 260, "#0c1030", "#2a3a6a") + circ(330, 60, 26, "#f4ecd0") + rect(0, 150, 420, 110, "#1a2a52") + "".join(line(20 + i * 30, 170 + (i % 3) * 20, 50 + i * 30, 170 + (i % 3) * 20, "#6a7aaa", 2) for i in range(12))
    v += path("M90 190 L300 190 L270 214 L120 214 Z", "#4a3a2a") + "".join(g(ell(0, 0, 10, 22, "#f4f0e8") + circ(0, -30, 9, "#f0d0b0"), 120 + i * 36, 180, 1.0) for i in range(5))
    v += "".join(g(glow(0, -30, 60, "#ff7a2a", .7) + line(0, 0, 0, -40, "#3a2a1c", 5) + path("M0 -40 C10 -64 -6 -70 0 -90 C14 -66 14 -52 0 -40 Z", "#ff9a30"), x, 250, 1.0) for x in (20, 60, 380))
    b += f'<g transform="translate(900 120)"><clipPath id="vc"><rect width="420" height="260" rx="20"/></clipPath><g clip-path="url(#vc)">{v}</g><rect width="420" height="260" rx="20" fill="none" stroke="{GOLD}" stroke-width="6"/></g>'
    return b

def tears_and_hair():
    b = room("#7a6a50", "#6c5c44", seed=201, rugcol="#5a3a40", curtain="#5a5a52", shabby=True)
    b += g(rect(-4, 0, 330, 20, "#6a4a30", 4) + rect(6, 20, 20, 150, "#6a4a30") + rect(290, 20, 20, 150, "#6a4a30"), 440, 700, 1.3)
    b += zina(560, 890, 1.7, -1, sit=True, seat="#c8a050", dress="#8a8a9a", tilt=34, arm=[(-30, 60), (-90, 40)], arm2=[(-30, 80), (-60, 40)])
    b += vlad(1000, 900, 1.65, -1, tilt=-6, arm=[(-30, 60), (-60, 50)])
    b += g(path("M0 0 q20 -16 40 0 q-20 18 -40 0 Z", "none", "#d8a840", 6), 800, 700, 1.0)
    b += "".join(path(f"M{x} {y} q-6 14 0 24 q6 -10 0 -24 Z", "#a8d0f0", e=op(.8)) for x, y in ((630, 560), (650, 600)))
    return b

def greenhouse_leap():
    b = day_sky() + meadow(600, 211) + path("M0 760 C500 740 1000 750 1600 740 L1600 900 L0 900 Z", "#b8a888")
    b += g(rect(-300, -520, 600, 520, "#a89a84") + path("M-300 -520 L-200 -540 L-100 -510 L60 -540 L200 -510 L300 -526 L300 -520 Z", "#8a7a64") + "".join(rect(-280 + i * 100, -430 + (i % 2) * 40, 60, 90, "#6a5a48") for i in range(5)), 560, 780, 1.1)
    b += f'<g transform="rotate(-24 900 360)">{vlad(900, 480, 1.5, 1, arm=[(-30, -40), (-70, -80)], arm2=[(30, -30), (70, -80)])}</g>'
    b += zina(1160, 880, 1.65, -1, dress="#b0b4c0", arm=[(-30, 50), (-20, 20)], arm2=[(-10, 70), (-20, 100)]) + parasol(1110, 650, 1.3, "#e88aa4") + g(ell(0, 0, 60, 14, "#e8d4a0") + path("M-30 -6 C-26 -40 26 -40 30 -6 Z", "#e8d4a0"), 1170, 450, 1.0)
    b += "".join(ell(x, 780, 36, 20, "#4a7a3c") for x in (200, 300, 420)) + "".join(line(x, 780, x - 6, 740, "#3a6a2c", 5) for x in (190, 290, 410))
    return b

def horse_plans():
    b = room("#7a6a50", "#6c5c44", seed=221, rugcol="#5a3a40", curtain="#5a5a52", shabby=True)
    b += zina(520, 900, 1.7, 1, dress="#e8a0b4", arm=[(40, 50), (70, 30)], arm2=[(20, 60), (50, 70)]) + belov(1000, 900, 1.7, -1, arm=[(-40, 60), (-60, 80)], arm2=[(-10, 80), (-20, 110)])
    b += g(rect(-40, -90, 80, 14, "#7a5a3a", 5) + rect(-38, -76, 10, 76, "#7a5a3a") + rect(28, -76, 10, 76, "#7a5a3a") + rect(-42, -200, 12, 118, "#7a5a3a", 5), 1360, 880, 1.5) + princ(1360, 880, 1.45, -1, sit=True, arm=[(-30, 50), (-50, 70)], arm2=[(-10, 60), (-20, 90)])
    b += vlad(170, 900, 1.4, 1, tilt=10, arm=[(10, 70), (20, 100)])
    return b

def walk_meadow():
    b = day_sky() + sparrows(231, 6, 100, 260) + hill(430, "#8aa07a", 23, 40) + hill(520, "#7a9a5a", 24, 30) + meadow(600, 25) + leafy(1300, 620, 420, 26) + leafy(1500, 640, 340, 27)
    b += g(rect(-12, -300, 24, 300, "#e8e4d8") + "".join(rect(-12, -300 + i * 40, 24, 6, "#3a3a38") for i in range(1, 7)), 1000, 720, 1.5) + g(ell(0, 0, 18, 10, "#2a2a30") + circ(18, -6, 8, "#2a2a30") + circ(24, -12, 5, "#c8283a") + path("M-18 4 L-34 14", "none", "#1c1c20", 5), 1000, 440, 1.0)
    b += vlad(560, 880, 1.6, 1, arm=[(30, 50), (80, 60)], arm2=[(10, 70), (20, 110)], tilt=-12) + line(660, 780, 700, 880, "#6a4a2a", 8)
    return b

def riders_on_road():
    b = day_sky("#8ec4e8", "#f2ecd2") + hill(430, "#8aa07a", 29, 30) + meadow(560, 30) + path("M0 760 C300 700 900 720 1600 660 L1600 740 C1000 800 400 840 0 900 Z", "#c8b890") + leafy(1450, 640, 380, 31) + leafy(120, 700, 340, 32)
    b += horse(780, 800, 1.2, 1, col="#6a3c24") + horse(1100, 770, 1.1, 1, col="#2a2022") + father(700, 640, 1.0, 1, sit=True, arm=[(20, 50), (60, 60)], tilt=12) + hat(700, 640, 1.0, 1.07, 1, sit=True) + zina(1010, 610, .95, 1, sit=True, dress="#7a8aa8", arm=[(20, 50), (60, 60)])
    b += vlad(260, 900, 1.6, 1, arm=[(30, 40), (50, 20)], arm2=[(10, 70), (20, 110)], tilt=-4)
    return b

def lushin_walk():
    b = day_sky() + meadow(540, 33) + leafy(1450, 700, 500, 34) + leafy(1140, 640, 380, 35) + leafy(150, 700, 460, 36) + leafy(420, 640, 340, 37)
    b += path("M0 840 C500 790 1000 800 1600 770 L1600 900 L0 900 Z", "#b8a888") + flowers(38, 200, 1500, 800, 880, 40, ("#f4d870", "#e8a0c0", "#f0f0e8", "#a050a0"))
    b += lushin(640, 880, 1.65, 1, arm=[(40, 60), (80, 40)], arm2=[(10, 70), (20, 110)]) + vlad(1010, 890, 1.5, -1, arm=[(-30, 60), (-50, 80)], tilt=6)
    b += g(line(0, 0, 4, -50, "#4a7a34", 4) + circ(4, -56, 12, "#e8a0c0") + circ(10, -52, 6, "#f4d870"), 770, 780, 1.0)
    return b

def window_white():
    b = night_garden(241, False) + vgrad(0, 0, W, 560, "#2a3258", "#7a5a6a", "#d8a878") + hill(560, "#1c2a2a", 244, 20) + vgrad(0, 580, W, 320, "#2a3a2a", "#101a14")
    b += rect(980, 120, 460, 560, "#4a4a58", 4) + rect(1020, 160, 380, 480, "#ffd890") + glow(1210, 400, 520, "#ffd890", .5) + line(1210, 160, 1210, 640, "#4a4a58", 12) + rect(980, 640, 500, 24, "#5a5a68")
    b += zina(1180, 920, 1.5, 1, dress="#f4efe6", arm=[(20, 50), (30, 10)], arm2=[(10, 60), (20, 10)], tilt=0)
    b += "".join(ell(x, y, rx, ry, "#2c4a2c") for x, y, rx, ry in ((380, 720, 160, 120), (500, 760, 140, 100), (300, 780, 120, 90))) + "".join(circ(300 + i * 20, 700 + (i % 3) * 20, 8, "#e8e4d0") for i in range(10))
    b += g(rect(-120, -50, 240, 14, "#5a3a24", 4) + rect(-110, -36, 12, 36, "#3a2a1c") + rect(98, -36, 12, 36, "#3a2a1c"), 420, 880, 1.2) + vlad(420, 830, 1.5, 1, sit=True, arm=[(30, 40), (60, 60)], tilt=-8)
    b += g(ell(0, -20, 40, 20, "#6a6a70") + circ(40, -34, 16, "#6a6a70") + path("M-40 -22 q-30 -10 -24 -44", "none", "#5a5a60", 8), 700, 890, 1.0)
    return b

def rose_page():
    b = day_sky() + meadow(540, 251) + leafy(1450, 700, 460, 252) + leafy(120, 700, 420, 253)
    b += path("M0 840 C500 790 1000 800 1600 770 L1600 900 L0 900 Z", "#b8a888")
    r = R(254)
    b += "".join(ell(x + r.uniform(-40, 40), 700 + r.uniform(-20, 50), r.uniform(34, 54), r.uniform(26, 40), "#3a6a34") + circ(x + r.uniform(-30, 30), 690 + r.uniform(-20, 40), 11, "#c8283a") for x in (240, 420, 1180, 1340, 1500))
    b += zina(720, 900, 1.7, 1, dress="#f0c8d0", arm=[(60, 70), (120, 50)], arm2=[(20, 60), (50, 30)]) + vlad(1080, 900, 1.6, -1, arm=[(-20, 80), (-30, 110)], tilt=-8)
    b += g(circ(0, 0, 18, "#c8283a") + circ(-4, -4, 9, "#e8505a") + line(0, 14, 0, 70, "#3a6a2c", 5) + ell(12, 40, 20, 9, "#3a6a2c"), 880, 560, 1.2) + glow(880, 560, 80, "#ff8a96", .4)
    return b

def game_of_dreams():
    b = room("#6a5a48", "#5a4a38", lit=True, night=True, seed=261, rugcol="#4a2a36", curtain="#5a3040")
    b += zina(520, 840, 1.55, 1, sit=True, seat="#5a3a24", dress="#e8a0b4", arm=[(40, 50), (80, 60)], arm2=[(20, 60), (60, 70)]) + belov(900, 900, 1.7, -1, tilt=-6, arm=[(-30, 70), (-50, 90)], arm2=[(-10, 80), (-20, 110)])
    b += maid(200, 900, 1.45, 1) + malev(1160, 900, 1.5, -1) + lushin(1320, 900, 1.5, -1) + nirm(1470, 900, 1.5, -1) + vlad(720, 900, 1.35, 1, tilt=-6)
    b += g(path("M-90 0 C-70 -50 70 -50 90 0 C60 20 -60 20 -90 0 Z", "#8aa8c8") + path("M90 0 L130 -26 L130 24 Z", "#7a98b8") + circ(-50, -12, 5, INK) + line(-66, -34, -66, -60, "#c8283a", 4), 900, 500, 1.0) + glow(900, 480, 200, "#ffe8a0", .25)
    return b

def queen_tale():
    b = room("#5a4a3a", "#4a3a2c", lit=True, night=True, seed=271, rugcol="#3a2036", curtain="#4a2a3a", win=False)
    v = vgrad(0, 0, 640, 400, "#080c28", "#1a2a5a") + "".join(circ(40 + i * 53 % 600, 20 + i * 41 % 200, 2.4, "#f4efe0") for i in range(30))
    v += rect(0, 300, 640, 100, "#0a1a14") + g(path("M-30 0 L0 -90 L30 0 Z M-18 -60 L18 -60", "#cfd8e4") + ell(0, 0, 60, 12, "#aab8d0") + "".join(path(f"M{dx} -60 q{dx*.4} -50 {dx*.8} -70", "none", "#e8f0ff", 3, op(.8)) for dx in (-20, 0, 20)), 320, 360, 1.5)
    v += "".join(rect(40 + i * 200, 40, 120, 240, "#2a1a40", 6) + rect(50 + i * 200, 50, 100, 220, "#0e1640") for i in range(3)) + g(path("M0 0 L0 -140 M-30 -140 L30 -140", "none", GOLD, 6), 320, 300, 0.0001)
    v += glow(320, 200, 300, "#f4ecc8", .2) + g(woman(0, 0, 1, 1, dress="#2a2038", hair="#17121a", style="bun") + path("M-18 -246 L18 -246 L12 -262 L-12 -262 Z", GOLD), 160, 330, .8)
    b += f'<g transform="translate(160 90)"><clipPath id="vq"><rect width="640" height="400" rx="24"/></clipPath><g clip-path="url(#vq)">{v}</g><rect width="640" height="400" rx="24" fill="none" stroke="{GOLD}" stroke-width="6"/></g>'
    b += sofa2(1080, 830, 400, "#5a2e44") + zina(1080, 830, 1.6, -1, sit=True, dress="#e8a0b4", arm=[(-30, 50), (-70, 40)], arm2=[(-10, 60), (-30, 80)], tilt=-6)
    b += lushin(520, 900, 1.5, 1, arm=[(30, 60), (60, 40)]) + maid(740, 900, 1.5, 1, arm=[(30, 40), (60, 0)]) + malev(1420, 900, 1.45, -1, arm=[(-30, 60), (-60, 40)])
    return b

def shown_the_door():
    b = room("#7a6a50", "#6c5c44", lit=True, seed=281, rugcol="#5a2a3c", curtain="#5a4a50", shabby=True)
    b += rect(1240, 130, 220, 520, "#3a2a1c") + rect(1250, 140, 200, 510, "#7a5a40", 3) + circ(1290, 400, 10, GOLD)
    b += zina(640, 900, 1.8, -1, dress="#e8a0b4", arm=[(-50, 50), (-200, 20)], arm2=[(-10, 70), (-20, 100)], tilt=0) + malev(1070, 900, 1.6, -1, tilt=-10, arm=[(-30, 70), (-60, 90)], arm2=[(-10, 80), (-20, 110)])
    b += belov(240, 900, 1.65, 1, arm=[(20, 50), (40, 70)]) + vlad(850, 900, 1.35, 1, tilt=-4)
    return b

def night_garden_search():
    b = night_garden(291) + path("M0 0 L260 160 L220 170", "none", "#fff4d0", 3, op(.0)) + g(line(0, 0, 90, 40, "#f8f4e0", 4) + circ(90, 40, 5, "#fff"), 380, 120, 1.0)
    b += "".join(rect(x, 620, 14, 200, "#2a2018") for x in range(0, 700, 60)) + rect(0, 660, 700, 12, "#2a2018") + rect(0, 740, 700, 12, "#2a2018")
    b += leafy(1200, 700, 440, 292).replace("#5a8a3c", "#14241a").replace("#6a9a44", "#1a2c20").replace("#467a34", "#101e14") + "".join(ell(x, y, rx, 24, "#16241a") for x, y, rx in ((900, 780, 120), (1400, 800, 160), (760, 830, 100)))
    b += vlad(900, 900, 1.7, -1, coat="#2a3450", tilt=-8, arm=[(-20, 70), (-60, 60)], arm2=[(-10, 80), (-20, 110)]) + glow(900, 520, 220, "#c8d0ff", .12)
    b += g(path("M0 0 C-20 -60 -16 -120 0 -170 C20 -120 22 -60 0 0 Z", "#e8e8f0", e=op(.35)) + circ(0, -180, 18, "#e8e8f0", op(.35)), 520, 800, 1.0)
    return b

def malevsky_warns():
    b = day_sky("#9ccbe6", "#f2ecd2") + meadow(540, 301) + leafy(1450, 700, 460, 302) + leafy(150, 700, 420, 303) + path("M0 840 C500 790 1000 800 1600 770 L1600 900 L0 900 Z", "#b8a888")
    b += malev(1090, 900, 1.7, 1, tilt=8, arm=[(-20, 60), (-50, 80)], arm2=[(10, 80), (20, 110)]) + vlad(560, 900, 1.65, 1, tilt=-4, arm=[(30, 60), (60, 70)], arm2=[(10, 70), (20, 110)])
    b += glow(560, 540, 160, "#ff5a3a", .15)
    return b

def knife_in_pocket():
    b = room("#4a4048", "#3e343c", night=True, win=True, seed=311, rugcol="#3a2430", curtain="#3a2a3a") + glow(560, 480, 560, "#ffc873", .3)
    b += desk(560, 640, 520, 1.0) + lamp(540, 640, 1.0, "#c8603c") + book(660, 640, "#3a5a7a", 1.0) + book(640, 614, "#7a3a30", .9)
    b += vlad(1000, 900, 1.8, -1, coat="#4a5a7a", tilt=-4, arm=[(-30, 60), (-40, 120)], arm2=[(-10, 80), (-20, 110)])
    return b

def fir_tree_watch():
    b = night_garden(321)
    b += rect(0, 640, 520, 12, "#2a2018") + "".join(rect(x, 560, 14, 260, "#2a2018") for x in range(0, 520, 70)) + g("".join(path(f"M0 {-i*80} L{-120+i*18} {-i*80+90} L{120-i*18} {-i*80+90} Z", c) for i, c in enumerate(("#0e2018", "#12281c", "#163020", "#1a3824"))) + rect(-14, 0, 28, 80, "#1a1008"), 520, 860, 1.5)
    b += "".join(ell(1100 + dx, 700 - dy, 70, 34, "#142418") for dx, dy in ((0, 0), (70, 50), (-70, 40), (30, 100))) + path("M920 860 C1000 800 1100 820 1200 780", "none", "#2e2a24", 40, op(.6))
    b += vlad(660, 900, 1.8, 1, coat="#2a3450", tilt=6, arm=[(30, 60), (40, 100)], arm2=[(10, 70), (20, 110)]) + glow(660, 520, 220, "#c8d0ff", .1)
    return b

def father_in_cloak():
    b = night_garden(331) + "".join(ell(x, y, rx, 24, "#16241a") for x, y, rx in ((300, 780, 160), (1300, 800, 180), (900, 840, 120)))
    b += f'<g transform="translate(900 900) scale(1.8)">{man(0, 0, 1.0, 1, coat="#14141c", trousers="#14141c", hair="#4a3426", style="short", tall=1.07, wide=1.1, arm=[(0, 60), (-4, 110)])}</g>' + hat(900, 900, 1.8, 1.07, 1, "#1c1c24")
    b += f'<g transform="translate(360 900) scale(1.0 .62)">{vlad(0, 0, 1.0, 1, coat="#2a3450")}</g>'
    b += g(path("M0 0 L40 -8 L40 8 Z", "#8a909a") + rect(-30, -6, 34, 12, "#3a2a1c", 4), 520, 900, 1.0)
    return b

def cadet_swing():
    b = day_sky() + meadow(540, 341) + leafy(1450, 700, 460, 342) + leafy(160, 700, 420, 343)
    b += g(rect(-190, -400, 16, 400, "#5a3a24") + rect(174, -400, 16, 400, "#5a3a24") + rect(-190, -410, 380, 16, "#5a3a24") + line(-60, -400, -60, -90, "#8a6a44", 5) + line(60, -400, 60, -90, "#8a6a44", 5) + rect(-84, -96, 168, 14, "#7a5a3a", 4), 800, 860, 1.6)
    b += cadet(800, 770, 1.5, 1, sit=True, arm=[(30, 20), (50, -40)], arm2=[(20, 30), (40, -30)]) + vlad(1180, 900, 1.6, -1, arm=[(-30, 60), (-80, 40)], arm2=[(-10, 70), (-20, 110)], tilt=-4)
    b += zina(330, 900, 1.5, 1, dress="#f0c8d0", arm=[(30, 60), (60, 70)], arm2=[(10, 70), (20, 100)])
    return b

def tears_zinaida():
    b = day_sky("#7a8ab0", "#e8c8a8") + meadow(560, 351, "#7a9a58", "#3a5a2c") + leafy(1450, 700, 480, 352) + leafy(130, 720, 440, 353)
    b += g(rect(-170, -70, 340, 18, "#5a3a24", 4) + rect(-160, -52, 14, 52, "#3a2a1c") + rect(146, -52, 14, 52, "#3a2a1c"), 760, 900, 1.4)
    b += vlad(700, 840, 1.6, 1, sit=True, tilt=30, arm=[(30, 40), (80, 20)], arm2=[(20, 60), (60, 40)]) + zina(940, 900, 1.65, -1, dress="#f0c8d0", tilt=-6, arm=[(-30, 60), (-80, 60)], arm2=[(-10, 70), (-30, 90)])
    b += "".join(path(f"M{x} {y} q-6 14 0 24 q6 -10 0 -24 Z", "#a8d0f0", e=op(.8)) for x, y in ((650, 640), (670, 680))) + g(path("M0 0 q40 -20 70 10 q-30 30 -70 -10 Z", "#e8505a"), 740, 640, 1.0)
    return b

def philip_pantry():
    b = rect(0, 0, W, H, "#4a3a2c") + "".join(rect(x, 0, 12, 640, "#3e3024", 0, op(.7)) for x in range(20, W, 100)) + vgrad(0, 640, W, 260, "#3a2a1c", "#160e08")
    b += "".join(rect(60, 180 + i * 150, 560, 14, "#2a1c12") + "".join(g(ell(0, 0, 24, 8, "#cfc8b8") + path("M-18 0 L-14 -30 L14 -30 L18 0 Z", "#d8d2c4"), 100 + k * 76, 180 + i * 150 - 4, 1.0) for k in range(7)) for i in range(3))
    b += rect(1160, 160, 260, 420, "#3a2a1c") + rect(1170, 170, 240, 400, "#2a1c14") + glow(800, 500, 640, "#ffc873", .4) + desk(760, 660, 520, 1.0) + candle(700, 650, 1.4) + g(ell(0, 0, 40, 10, "#cfd6e4"), 880, 654, 1.0)
    b += philip(520, 900, 1.7, 1, arm=[(50, 60), (130, 50)], arm2=[(30, 70), (70, 60)], tilt=-4)
    b += vlad(1060, 900, 1.6, -1, tilt=10, arm=[(-10, 70), (-20, 100)])
    b += g(ell(0, 0, 50, 70, "#8a5a2a") + circ(0, 0, 16, "#2a1a10") + rect(-9, -210, 18, 170, "#6a4a24") + line(-20, -10, 20, -10, "#d8b878", 3), 360, 760, 1.0)
    return b

def father_malevsky():
    b = room("#7a6a58", "#6a5a48", lit=True, win=False, seed=361, rugcol="#4a2a30") + rect(1150, 130, 260, 530, "#3a2a1c") + rect(1162, 142, 236, 516, "#6a4a38", 3) + circ(1370, 420, 10, GOLD)
    b += father(560, 900, 1.75, 1, arm=[(70, 60), (130, 70)], arm2=[(20, 70), (60, 90)], tilt=-4) + malev(850, 900, 1.6, 1, tilt=16, arm=[(10, 70), (20, 100)], arm2=[(-10, 70), (-30, 100)], coat="#3c3050")
    b += bonif(1050, 900, 1.45, -1, arm=[(-10, 80), (-20, 110)])
    return b

def farewell_kiss():
    b = room("#6a5a52", "#5a4a42", seed=371, rugcol="#3a2a32", curtain="#4a4a52", shabby=True) + rect(1010, 100, 360, 480, "#e0dcd0") + glow(1190, 340, 480, "#fff4c8", .5) + rect(1000, 590, 380, 22, "#c8c0a8")
    b += zina(850, 900, 1.8, -1, dress="#2a2630", arm=[(-30, 50), (-70, -10)], arm2=[(-10, 60), (-30, 20)], tilt=6) + vlad(560, 900, 1.65, 1, arm=[(30, 70), (60, 100)], arm2=[(10, 80), (20, 110)], tilt=0)
    return b

def boulevard_lushin():
    b = day_sky("#a8cce8", "#f2ecd2", 560) + vgrad(0, 540, W, 360, "#b8a888", "#8a7a60") + "".join(tree(x, 760, 520, seed=380 + i, leaf=("#6a9a44", "#7aaa50", "#4a8a38")) for i, x in enumerate((140, 520, 1080, 1460)))
    b += rect(0, 760, W, 20, "#6a5a48", 0, op(.5)) + "".join(g(rect(-26, -80, 52, 8, "#5a3a24") + rect(-22, -72, 6, 72, "#3a2a1c") + rect(16, -72, 6, 72, "#3a2a1c"), x, 880, 1.0) for x in (330, 1260))
    b += lushin(660, 900, 1.7, 1, arm=[(40, 60), (90, 50)], arm2=[(10, 70), (20, 110)]) + hat(660, 900, 1.7, 1.0, 1, "#26262c") + vlad(1020, 900, 1.6, -1, coat="#3a4a6a", arm=[(-30, 70), (-50, 90)], arm2=[(-10, 80), (-20, 110)])
    b += woman(1450, 900, 1.2, -1, dress="#8a6a5a", hair="#6a4a2a", style="bun") + man(240, 900, 1.2, 1, coat="#5a4a3a", hair="#7a5a3a", style="short")
    return b

def ride_with_father():
    b = day_sky("#9ccbe6", "#f2ecd2") + hill(430, "#8aa07a", 391, 30) + vgrad(0, 520, W, 380, "#7a9a58", "#4a6a30") + rect(0, 560, W, 160, "#5a8ab0") + "".join(line(40 + i * 80, 600 + (i % 4) * 30, 100 + i * 80, 600 + (i % 4) * 30, "#e8f0f8", 3, op(.6)) for i in range(20))
    b += path("M0 700 C500 680 1000 700 1600 680 L1600 900 L0 900 Z", "#9a8a68") + bell_tower(1420, 560, 1.0) + g(rect(-40, -140, 80, 140, "#d8d0b8") + path("M-46 -140 L0 -190 L46 -140 Z", "#7a4a3a"), 1250, 600, 1.0)
    b += horse(1000, 860, 1.45, 1, col="#b0683a") + horse(520, 880, 1.0, 1, col="#17121a") + vlad(430, 640, 1.0, 1, sit=True, arm=[(30, 50), (80, 70)], arm2=[(20, 60), (60, 80)]) + father(930, 600, 1.2, 1, sit=True, arm=[(30, 50), (80, 70)], arm2=[(20, 60), (60, 80)]) + hat(930, 600, 1.2, 1.07, 1, sit=True)
    return b

def cottage_window():
    b = vgrad(0, 0, W, 560, "#8aa0b8", "#d8d8cc") + vgrad(0, 560, W, 340, "#8a7a60", "#5a4a38") + path("M0 640 C600 620 1000 640 1600 620 L1600 700 L0 700 Z", "#6a5a48")
    b += g(rect(-300, -300, 600, 300, "#8a6a44") + "".join(rect(-300, -300 + i * 30, 600, 3, "#6a4a2c") for i in range(1, 10)) + path("M-340 -296 L-240 -400 L240 -400 L340 -296 Z", "#5a3a2c")
           + rect(-120, -240, 240, 150, "#2a2420") + rect(-100, -220, 200, 110, "#3a3a44") + path("M-100 -220 C-60 -150 -40 -112 -30 -110 L-100 -110 Z", "#d8d0c0") + rect(-140, -100, 280, 14, "#6a4a2c"), 620, 780, 1.5)
    b += g(path("M-30 0 C-34 -70 -20 -130 0 -150 C20 -130 34 -70 30 0 Z", "#16161e") + ell(0, -170, 22, 26, "#dcc8b8") + path("M-24 -180 C-24 -212 24 -212 24 -180 C16 -196 -16 -196 -24 -180 Z", "#e0b050"), 620, 640, 1.3)
    b += father(980, 900, 1.8, -1, tilt=6, arm=[(-60, 40), (-110, 30)], arm2=[(-10, 70), (-20, 100)]) + hat(980, 900, 1.8, 1.07, -1)
    b += "".join(rect(1160 + (i % 2) * 30, 830 - i * 34, 260, 30, "#7a6a5a", 5) for i in range(3)) + vlad(1480, 900, 1.3, -1, tilt=10, arm=[(-10, 70), (-20, 100)])
    b += rect(1500, 400, 20, 360, "#2a2018", 0, op(.0))
    return b


def river_logs():
    b = vgrad(0, 0, W, 520, "#8a98a6", "#c8cdc8") + rect(0, 440, W, 140, "#6a7e8e") + "".join(line(30 + i * 90, 470 + (i % 4) * 28, 100 + i * 90, 470 + (i % 4) * 28, "#cfd8dc", 3, op(.6)) for i in range(18))
    b += vgrad(0, 560, W, 340, "#8a8670", "#4a4638") + path("M0 560 C500 540 1000 560 1600 540 L1600 580 L0 590 Z", "#7a7260")
    b += "".join(rect(60 + i * 10, 640 + j * 40 - i * 4, 400, 36, "#8a8a84", 18) + circ(60 + i * 10, 658 + j * 40 - i * 4, 18, "#a8a8a0") for j in range(3) for i in (0,)) + "".join(rect(120 + (j % 2) * 30, 600 + j * 36, 380, 34, "#8a8a84", 17) for j in range(2))
    b += g(rect(-4, -240, 8, 240, "#4a3a2c") + path("M-14 -240 L0 -290 L14 -240 Z", "#8a8a90") + rect(-18, -400, 36, 100, "#6a6a70", 8) + ell(0, -420, 26, 30, "#b8b4a8") + path("M-34 -446 L34 -446 L28 -490 L-28 -490 Z", "#5a5a60"), 1480, 700, 0.8)
    b += horse(1060, 900, 1.35, -1, col="#a05a30") + horse(1360, 900, 1.05, -1, col="#17121a") + vlad(700, 900, 1.65, 1, tilt=22, arm=[(30, 40), (70, 20)], arm2=[(20, 50), (50, 30)])
    b += rain(401, 260, .45, "#e6eef4") + "".join(path(f"M{x} {y} q-6 14 0 24 q6 -10 0 -24 Z", "#a8d0f0", e=op(.8)) for x, y in ((720, 620), (736, 660)))
    return b

def desk_and_dream():
    b = room("#3a3438", "#2e2830", night=True, win=True, seed=411, rugcol="#2a1c28", curtain="#2a2a3a") + glow(620, 560, 640, "#ffc873", .38)
    b += desk(620, 640, 600, 1.0) + lamp(520, 640, 1.2, "#c8603c") + book(660, 640, "#3a5a7a", 1.1) + book(650, 612, "#7a3a30", 1.0) + papers(780, 590, 1.2, -4)
    b += vlad(1040, 900, 1.75, -1, tilt=-8, arm=[(-50, 70), (-90, 70)], arm2=[(-20, 80), (-30, 110)])
    # the dream: a low dark room, a tall dark figure, a woman huddled in a corner (shadows only)
    d = rect(0, 0, 360, 240, "#14101a") + glow(180, 120, 220, "#8a2a3a", .35) + g(path("M-30 0 C-34 -100 -20 -170 0 -190 C20 -170 34 -100 30 0 Z", "#05040a") + ell(0, -206, 20, 24, "#05040a"), 110, 230, .9) + g(path("M-30 0 C-34 -50 34 -50 30 0 Z", "#1a1620") + ell(0, -56, 14, 16, "#1a1620"), 280, 230, 1.0)
    b += f'<g transform="translate(1100 120)"><clipPath id="dr"><rect width="360" height="240" rx="120"/></clipPath><g clip-path="url(#dr)" opacity=".85">{d}</g><rect width="360" height="240" rx="120" fill="none" stroke="#6a5a8a" stroke-width="4" stroke-dasharray="12 10"/></g>'
    b += "".join(circ(1060 - i * 26, 470 - i * 30, 6 + i * 4, "#e8e4f0", op(.5)) for i in range(4))
    return b

def theatre_maidanov():
    b = vgrad(0, 0, W, 640, "#5a1a2a", "#3a0e1c") + vgrad(0, 640, W, 260, "#3a2418", "#1a0e0a") + "".join(rect(x, 0, 30, 640, "#7a2a3a", 0, op(.6)) for x in range(40, W, 140))
    b += g("".join(line(0, 0, dx, 90, GOLD, 3) for dx in (-80, -40, 0, 40, 80)) + "".join(g(glow(0, 0, 50, "#ffe8a0", .7) + circ(0, 0, 10, "#fff2c0"), dx, 100, 1.0) for dx in (-80, -40, 0, 40, 80)) + rect(-6, -140, 12, 140, GOLD), 800, 340, 1.6)
    b += rect(60, 300, 260, 340, "#2a1218", 6) + rect(70, 310, 240, 320, "#7a3a4a") + rect(1280, 300, 260, 340, "#2a1218", 6) + rect(1290, 310, 240, 320, "#7a3a4a")
    b += maid(560, 900, 1.7, 1, tilt=6, arm=[(40, 40), (100, 0)], arm2=[(10, 70), (20, 110)]) + vlad40(1060, 900, 1.7, -1, arm=[(-30, 70), (-50, 80)], arm2=[(-10, 80), (-20, 110)])
    b += woman(1450, 900, 1.35, -1, dress="#3a4a7a", hair="#8a6a3a", style="bun") + man(220, 900, 1.35, 1, coat="#2a2a32", hair="#8a8a86", style="short", moust="#8a8a86")
    return b

def demut_hotel():
    b = vgrad(0, 0, W, 560, "#9aa4b4", "#d8d8d4") + rect(0, 560, W, 340, "#6a6a66") + "".join(rect(x, 560, 80, 6, "#8a8a84") for x in range(0, W, 120))
    b += rect(300, 120, 1000, 460, "#d8cfb8") + rect(280, 100, 1040, 40, "#8a6a52") + "".join(rect(340 + i * 150, 190 + j * 110, 70, 80, "#5a6a82") + rect(336 + i * 150, 184 + j * 110, 78, 8, "#b8ae98") for i in range(6) for j in range(3))
    b += rect(700, 400, 200, 190, "#3a2a1c") + rect(716, 416, 80, 174, "#2a1c12") + rect(804, 416, 80, 174, "#2a1c12") + rect(680, 384, 240, 22, "#6a4a2c") + "".join(rect(x, 590, 30, 20, "#9a9a92") for x in (690, 730, 770, 810, 850, 890))
    b += man(620, 700, 1.0, 1, coat="#3a3a42", hair="#8a8a86", style="short", moust="#8a8a86", wide=1.1) + vlad40(1000, 900, 1.8, -1, coat="#34343e", tilt=10, arm=[(-30, 70), (-50, 80)], arm2=[(-10, 80), (-20, 110)]) + hat(1000, 900, 1.8, 1.0, -1, "#26262c")
    b += "".join(line(x, y, x - 30, y + 20, "#cfd8dc", 3, op(.4)) for x, y in ((100, 100), (400, 60), (900, 30), (1300, 90), (1500, 40)))
    return b

def old_woman_death():
    b = wall("#4a3c34", "#3e3028", "#2a1e18", 660) + glow(800, 480, 900, "#ffc873", .25)
    b += g(rect(-60, -100, 120, 150, "#2a1a14", 3) + rect(-48, -88, 96, 126, "#c8a050") + circ(0, -40, 26, "#e4b89a") + path("M-30 24 C-20 -10 20 -10 30 24 Z", "#6e2a2c") + glow(0, 60, 70, "#ffc873", .6) + circ(0, 54, 5, "#ffd04a"), 400, 340, 1.5)
    b += g(rect(-330, 0, 660, 20, "#6a5a48", 4) + rect(-320, 20, 20, 110, "#4a3a2c") + rect(300, 20, 20, 110, "#4a3a2c") + path("M-320 0 C-300 -50 -260 -50 -240 -30 L260 -30 C290 -30 310 -20 320 0 Z", "#8a8478") + ell(-260, -50, 50, 26, "#9a9488") + g(circ(0, 0, 28, "#d8bca4") + path("M-26 -8 C-22 -34 24 -34 26 -8 C16 -22 -14 -22 -26 -8 Z", "#c8c8c0"), -240, -66, 1.0), 900, 660, 1.5)
    b += candle(1260, 660, 1.5) + g(rect(-80, 0, 160, 16, "#4a3a2c") + rect(-70, 16, 14, 120, "#3a2a1c") + rect(56, 16, 14, 120, "#3a2a1c"), 1260, 660, 1.0)
    b += vlad(520, 900, 1.7, 1, tilt=14, arm=[(30, 60), (50, 90)], arm2=[(10, 70), (20, 100)], coat="#34384a") + "".join(path(f"M{x} {y} c8 -22 -8 -34 4 -50", "none", "#d8d0c0", 3, op(.4)) for x, y in ((1260, 560), (1280, 520)))
    return b

# ---------------------------------------------------------------- covers (3000x3000)
def cover(lang="en"):
    S = 3000
    b = f'<rect width="{S}" height="{S}" fill="#2a1226"/>' + vgrad(0, 0, S, 2300, "#30163a", "#a04a6a", "#f0b890")
    r = R(501)
    b += glow(1500, 1700, 1400, "#ffd8a8", .35) + "".join(circ(r.uniform(0, S), r.uniform(0, 1100), r.uniform(2, 5), "#f8e8d8", op(f"{r.uniform(.3, .9):.2f}")) for _ in range(70))
    b += path("M0 2050 C500 1980 1000 2040 1500 2000 C2000 1960 2500 2020 3000 1990 L3000 3000 L0 3000 Z", "#3a2a3a") + vgrad(0, 2200, S, 800, "#4a3040", "#1a0c18")
    # the fence and raspberry bushes, the manor wing behind
    b += "".join(rect(x, 1860, 40, 440, "#2a1a24") + path(f"M{x} 1860 l20 -34 l20 34 Z", "#2a1a24") for x in range(0, S, 170)) + rect(0, 2000, S, 36, "#2a1a24") + rect(0, 2160, S, 36, "#2a1a24")
    b += g(wing(0, 0, 1.0), 2380, 1990, 3.0).replace("#ffcf7e", "#ffb860") + "".join(ell(300 + i * 140, 2200 + (i % 3) * 30, 150, 100, "#2a4a34") + circ(280 + i * 140, 2180 + (i % 3) * 30, 14, "#b8283a") for i in range(7))
    b += g(circ(0, 0, 70, "#c8283a") + circ(-14, -14, 30, "#e8505a") + line(0, 60, 0, 360, "#2a5a34", 18) + ell(46, 220, 74, 30, "#2a5a34") + ell(-46, 160, 70, 28, "#2a5a34"), 1500, 1760, 2.4) + glow(1500, 1760, 700, "#ff8a96", .3)
    b += g(zina(0, 0, 1, 1, dress="#f0b4c4", arm=[(60, 70), (110, 60)], arm2=[(20, 60), (50, 40)]), 760, 3000, 3.7) + g(vlad(0, 0, 1, -1, coat="#4a5a7a", tilt=-6, arm=[(-30, 60), (-60, 70)]), 2240, 3000, 3.4)
    if lang == "ru":
        a, t, sub = "ИВАН ТУРГЕНЕВ", [("Первая", 380), ("любовь", 380)], ["ПОВЕСТЬ · 1860"]
    else:
        a, t, sub = "IVAN TURGENEV", [("First", 400), ("Love", 400)], ["A NOVELLA · 1860"]
    txt = f'<g font-family="Lora, Georgia, serif" text-anchor="middle"><text x="1500" y="250" font-size="100" letter-spacing="30" fill="{GOLD}">{a}</text>'
    y = 620
    for w, fs in t:
        txt += f'<text x="1500" y="{y}" font-size="{fs}" font-weight="700" fill="{CREAM}">{w}</text>'; y += fs + 10
    txt += f'<rect x="1270" y="{y}" width="460" height="6" fill="{GOLD}"/>'
    for k, w in enumerate(sub):
        txt += f'<text x="1500" y="{y + 130 + k * 120}" font-size="78" letter-spacing="14" fill="{CREAM}" opacity=".9">{w}</text>'
    return svg(b + txt + "</g>", S, S, False)


NAMES = {"01_frame_room": frame_room, "02_dacha_meadow": dacha_meadow, "03_wallpaper_wing": wallpaper_wing, "04_raspberry_girl": raspberry_girl, "05_mothers_letter": mothers_letter,
         "06_princess_parlour": princess_parlour, "07_wool_winding": wool_winding, "08_kitten_hussar": kitten_hussar, "09_parents_table": parents_table, "10_father_bows": father_bows,
         "11_the_dinner": the_dinner, "12_forfeits_game": forfeits_game, "13_evening_games": evening_games, "14_night_clouds": night_clouds, "15_lightning_window": lightning_window,
         "16_father_bench": father_bench, "16b_hat_fence": hat_fence, "17_petition_door": petition_door, "18_zinaida_circle": zinaida_circle, "18b_malevsky_chair": malevsky_chair,
         "19_ruined_greenhouse": ruined_greenhouse, "20_grass_by_fence": grass_fence, "22_lushin_warns": lushin_warns, "22b_iced_water": iced_water, "23_bacchantes_tale": bacchantes_tale,
         "25_tears_and_hair": tears_and_hair, "26_greenhouse_leap": greenhouse_leap, "27_horse_plans": horse_plans, "28_walk_meadow": walk_meadow, "29_riders_on_road": riders_on_road,
         "30_lushin_walk": lushin_walk, "31_window_white": window_white, "32_rose_page": rose_page, "33_game_of_dreams": game_of_dreams, "34_queen_tale": queen_tale,
         "34b_shown_the_door": shown_the_door, "35_night_garden_search": night_garden_search, "36_malevsky_warns": malevsky_warns, "37_knife_in_pocket": knife_in_pocket,
         "38_fir_tree_watch": fir_tree_watch, "39_father_in_cloak": father_in_cloak, "40_cadet_swing": cadet_swing, "41_tears_zinaida": tears_zinaida, "42_philip_pantry": philip_pantry,
         "43_father_malevsky": father_malevsky, "44_farewell_kiss": farewell_kiss, "45_boulevard_lushin": boulevard_lushin, "46_ride_with_father": ride_with_father,
         "47_cottage_window": cottage_window, "48_river_logs": river_logs, "49_desk_and_dream": desk_and_dream, "50_theatre_maidanov": theatre_maidanov, "51_demut_hotel": demut_hotel,
         "52_old_woman_death": old_woman_death}

if __name__ == "__main__":
    import sys
    os.makedirs("art", exist_ok=True)
    for n, fn in NAMES.items():
        if len(sys.argv) > 1 and n not in sys.argv[1:] and "all" not in sys.argv[1:]:
            continue
        artlib._ids[0] = 0
        write(f"art/{n}.svg", svg(fn()))
    if len(sys.argv) == 1 or "covers" in sys.argv or "all" in sys.argv:
        artlib._ids[0] = 0
        write("art/cover.svg", cover("en"))
        artlib._ids[0] = 0
        write("art/cover_ru.svg", cover("ru"))
    print(len(NAMES), "pictures + covers")

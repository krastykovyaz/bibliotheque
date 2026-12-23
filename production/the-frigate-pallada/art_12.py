#!/usr/bin/env python3
"""The Frigate Pallada, block 12 (IV.177-221: Wellington, Mr Ben, the mountain pass): illustrations with people (the no-people ones are in art_12h.py)."""
from fp_common import *

try:
    import art_12h as H12
except ImportError:
    H12 = None


def _h(name):
    f = getattr(H12, name, None)
    if f is None:
        def f():
            raise NotImplementedError(name)
    return f


# ---------------------------------------------------------------- helpers
def b12_ridge(y, col, seed, amp=60, step=90, x0=-60, x1=W + 60, base=H):
    r = R(seed)
    pts = []
    x = x0
    while x <= x1:
        pts.append((x, y - r.uniform(0, amp)))
        x += step * r.uniform(.6, 1.3)
    d = f"M{x0} {base} " + " ".join(f"L{px:.0f} {py:.0f}" for px, py in pts) + f" L{x1} {base} Z"
    return path(d, col)


def b12_wheel(x, y, r, s=1.0):
    b = circ(0, 0, r, "none", 'stroke="#3a2a1c" stroke-width="9"') + circ(0, 0, 9, "#3a2a1c")
    b += "".join(line(0, 0, math.cos(a * .5236) * r, math.sin(a * .5236) * r, "#4a3524", 4) for a in range(12))
    return g(b, x, y, s)


def b12_cart(x, y, s=1.0, flip=1, people=""):
    """A Cape cart (karto): open body with a canvas hood, a big wheel; bow to the right; (x, y) = ground under the wheel. people in cart-local coordinates (seat at y -92)."""
    b = ell(0, 4, 190, 12, "#000", op(.22))
    b += path("M-150 -110 L-160 -250 Q-30 -310 70 -230 L70 -150 Z", "#d3c8aa") + path("M-160 -250 Q-30 -310 70 -230", "none", "#9a8c6a", 4)
    b += rect(-150, -100, 300, 10, "#4a3220")
    b += people
    b += path("M-150 -92 L150 -92 L170 -50 L-160 -50 Z", "#6a4a2c") + rect(-150, -96, 300, 8, "#4a3220")
    b += line(150, -70, 260, -80, "#3a2a1c", 8)
    b += b12_wheel(-10, -62, 62)
    return g(b, x, y, s, flip)


def b12_vandyk_sit(x, y, s=1.0, flip=1, **k):
    b = tint(man(0, 0, 1.0, 1, **{**dict(coat="#8a7a5a", trousers="#4a4036", hair="#1c1410", style="short", wide=1.0, shirt="#d8d0b8", sit=True), **k}))
    sh = -222
    b += ell(8, sh - 60, 56, 9, "#5a4a38") + ell(8, sh - 74, 26, 14, "#4a3c2c")
    return g(b, x, y, s * .96, flip)


def b12_piebald(x, y, s=1.0, flip=1):
    b = horse(0, 0, 1.0, 1, "#ede2cc")
    b += ell(-30, -170, 40, 24, "#8a5a38") + ell(40, -150, 32, 22, "#6a4a30") + ell(-80, -150, 24, 20, "#6a4a30") + ell(110, -240, 20, 24, "#8a5a38")
    return g(b, x, y, s, flip)


def b12_dark(b, tone=0):
    tones = [("#6a4228", "#563420"), ("#3a2418", "#2c1a12"), ("#8a5a3c", "#744a30"), ("#a87a50", "#8a6040")]
    return tint(b, *tones[tone % 4])


def b12_convict(x, y, s=1.0, flip=1, tone=0, coat="#8a8478", sit=False, **k):
    b = b12_dark(man(0, 0, 1.0, 1, **{**dict(coat=coat, trousers="#6a665c", hair="#14100c", style="short", wide=.95, sit=sit), **k}), tone)
    if not sit:
        b += path("M-18 -12 Q2 6 22 -12", "none", "#2a2a30", 5)
    return g(b, x, y, s, flip)


def b12_girl(x, y, s=1.0, flip=1, dress="#f1e8dc", hair="#8a5a30", style="bun", **k):
    """Daughter of the guesthouse: muslin spencer and light skirt."""
    return woman(x, y, s, flip, dress=dress, hair=hair, style=style, wide=1.15, collar="#fffaf0", **k)


def b12_blaze(x, y, s=1.0, col="#ffc873"):
    return glow(x, y, 160 * s, col, .5)


def b12_stones(seed, y0, y1, n, col="#6a5a4a"):
    r = R(seed)
    return "".join(ell(r.uniform(0, W), r.uniform(y0, y1), r.uniform(8, 26), r.uniform(5, 12), col, op(.8)) for _ in range(n))


# ================================================================ 1202
def b12_daughters_at_window():
    b = wall("#d9ccaa", "#cbbd98", floor="#6a4a30", fy=650)
    b += window(160, 150, 560, 340, sky=("#ffe7b0", "#fbf1d0"), rain=False, garden=True, curtain="#d9c9a0")
    # slanting light from the shutters
    for i in range(6):
        b += path(f"M{190+i*92} 160 L{250+i*92} 160 L{420+i*110} 720 L{330+i*110} 720 Z", "#fff2c0", e=op(.12))
    b += frame(960, 160, 190, 130, "#4a5a50") + frame(1200, 180, 150, 110, "#5a6a58") + frame(1380, 160, 130, 150, "#3a4a50")
    b += piano(1340, 650, .8) if False else ""
    b += rug(800, 780, 520, "#7a3a3a")
    seat = "#6a4430"
    b += table(560, 560, 520, 150, "#b79a6a")
    b += g(rect(-8, -26, 16, 26, "#c0392b") + rect(-40, -30, 80, 8, "#d8d0b8"), 520, 560, 1.0) if False else ""
    b += g(ell(0, 0, 30, 8, "#e8e0d0") + circ(-8, -10, 10, "#b3281f") + circ(10, -10, 10, "#b3281f"), 660, 560, 1.0)
    # the girls by the window: elder sits, sister sits, little tomboy stands
    b += b12_girl(300, 700, 1.0, 1, sit=True, seat=seat, hair="#6a4a2a", arm=[(20, 60), (60, 70)])
    b += b12_girl(520, 700, 1.0, 1, sit=True, seat=seat, hair="#a87a40", dress="#e6dccb", arm=[(20, 60), (50, 76)])
    b += child(420, 700, 1.7, 1, col="#d8cfbf", hair="#8a5a30")
    # the guests, seated, eyes lowered, to the right
    b += goncharov(1010, 740, 1.0, -1, kind="white", sit=True, seat=seat, arm=[(20, 60), (40, 76)])
    b += baron(1300, 740, 1.0, -1, sit=True, seat=seat, arm=[(20, 60), (36, 78)])
    return b


# ================================================================ 1203
def b12_baron_sings():
    b = wall("#d6c8a4", "#c6b890", floor="#6a4a30", fy=640)
    b += window(1180, 130, 280, 330, sky=("#ffe7b0", "#fbf1d0"), rain=False, curtain="#d9c9a0")
    b += frame(150, 160, 190, 130, "#4a5a50") + frame(380, 180, 150, 110, "#5a6a58")
    b += rug(700, 800, 560, "#7a3a3a")
    seat = "#6a4430"
    b += piano(900, 640, 1.15)
    # the singer on a stool at the keyboard
    b += baron(560, 720, 1.05, 1, sit=True, seat=None, arm=[(30, 50), (70, 20)], hair="#d8b868") + rect(480, 660, 100, 18, "#4a3220", 5)
    b += b12_girl(300, 700, 1.0, 1, arm=[(10, 60), (20, 98)])
    # head of a black servant in the doorway
    dh = b12_dark(head(0, 0, "#14100c", "short") + path("M-8 12 Q10 24 28 12 L26 18 Q10 30 -8 18 Z", "#fafafa"), 2)
    b += rect(1090, 230, 110, 400, "#2a1a14") + g(dh, 1160, 380, 1.0, -1)
    b += zelyony(1330, 740, .95, -1, sit=True, seat=seat, arm=[(26, 50), (42, 40)])
    b += goncharov(1000, 780, .85, -1, kind="white", sit=True, seat=seat, arm=[(20, 60), (40, 76)]) if False else ""
    # notes: music drifting
    b += "".join(circ(700 + i * 50, 380 - (i % 3) * 40, 9, "#6a4a30", op(.6)) + line(709 + i * 50, 380 - (i % 3) * 40, 709 + i * 50, 340 - (i % 3) * 40, "#6a4a30", 3, op(.6)) for i in range(5))
    return b


# ================================================================ 1205
def b12_ford():
    b = sky_day("#8fb4d8", "#f0ead0", 520)
    b += cloud(300, 130, 1.2, o=.8) + cloud(1200, 90, 1.0, o=.7)
    b += b12_ridge(420, "#8a96a8", 3, 90, 140) + b12_ridge(480, "#6c7a7c", 5, 50, 120)
    b += rect(0, 500, W, 400, "#9a8a58") + tufts(4, 510, 640, 28, "#7a8a48") + tufts(5, 500, 570, 14, "#a8a090")
    # the river across the foreground
    b += vgrad(0, 600, W, 230, "#8a7a52", "#6a6a4a") + rect(0, 610, W, 6, "#6a5a3c")
    for i in range(20):
        yy = 640 + i * 9
        b += path(f"M{(i*131)%1500} {yy} q40 -10 90 0", "none", "#e8e0c0", 3, op(.4))
    b += b12_stones(6, 770, 880, 26, "#5a4a3a")
    # cart on the left (coming out of the bushes), horses in the water to the right
    b += b12_cart(380, 700, 1.0, 1, people=zelyony(-60, -92, .9, 1, sit=True, arm=[(30, 60), (60, 20)]) + goncharov(30, -92, .9, 1, kind="white", sit=True) + b12_vandyk_sit(110, -92, .9, 1, arm=[(30, 40), (70, 10)]))
    b += line(540, 450, 640, 560, "#3a2a1c", 3)
    b += b12_piebald(790, 720, .85, 1) + horse(960, 720, .85, 1, "#6a3c24") + horse(1120, 720, .85, 1, "#4a3020")
    b += rect(560, 700, 800, 40, "#7e7a52", 0, op(.5))
    # the Hottentot boy in the water pulls the leading horse
    b += hottentot(1330, 770, .85, -1, arm=[(30, 40), (60, 20)], arm2=[(20, 40), (50, 60)])
    b += line(1290, 520, 1230, 600, "#3a2a1c", 3)
    b += path("M600 722 q30 -12 60 0 t60 0 t60 0 t60 0 t60 0 t60 0 t60 0 t60 0 t60 0 t60 0", "none", "#f0e8c8", 4, op(.55))
    b += ell(0, 0, 0, 0, "none")
    return b


# ================================================================ 1207
def b12_inn_parlour():
    b = wall("#b5a07a", "#a58f68", floor="#4a3220", fy=640)
    b += frame(260, 130, 180, 250, "#6a4a3a") + frame(1080, 130, 200, 250, "#5a4a5a")
    b += path("M300 190 q40 -40 80 0 l-8 70 l-64 0 Z", "#f0d0b0") + path("M1130 190 q50 -30 100 0 l-10 90 l-80 0 Z", "#d8b090")
    b += rect(320, 140, 40, 14, GOLD) + rect(1140, 140, 70, 14, "#c8c0e0")
    b += rug(800, 790, 520, "#5a3a2a")
    b += table(800, 560, 440, 150, "#b79a6a") + lamp(800, 556, .8, "#c8603c")
    b += plate(660, 560, "#b8602c", .7) + plate(960, 560, "#c8a050", .7)
    seat = "#4a3220"
    b += goncharov(560, 750, 1.0, 1, kind="white", sit=True, seat=seat, arm=[(20, 60), (50, 70)])
    b += baron(1090, 750, 1.0, -1, sit=True, seat=seat, arm=[(20, 60), (40, 66)])
    # the landlord bursts in at the door on the right: unshaven, apron, he stamps
    b += rect(1320, 190, 200, 460, "#2a1a14", 4) + rect(1330, 200, 180, 440, "#d8c8a0", 2)
    b += man(1430, 700, 1.0, -1, coat="#8a7a66", trousers="#4a4036", hair="#8a6a44", style="short", beard=("#7a6a56", 16), apron=True, wide=1.15,
             arm=[(30, 20), (70, -20)], arm2=[(-10, 60), (-6, 112)])
    return b


# ================================================================ 1208
def b12_ben_map():
    b = wall("#b5a07a", "#a58f68", floor="#4a3220", fy=640)
    b += rug(800, 790, 560, "#5a3a2a")
    b += table(780, 540, 760, 170, "#b79a6a")
    # the big map covering the table
    mp = path("M470 520 L1100 520 L1160 590 L420 590 Z", "#efe6c8")
    patches = (("#c86a4a", 520, 540, 120), ("#8aa860", 680, 548, 140), ("#d8b858", 840, 540, 120), ("#7a8ab0", 980, 552, 110), ("#a87aa0", 600, 566, 90), ("#b8d070", 900, 568, 100))
    for c, px, py, rr in patches:
        mp += ell(px, py, rr, 16, c, op(.8))
    mp += path("M470 520 L1100 520", "none", "#6a5a40", 3) + path("M440 560 C640 536 900 580 1140 556", "none", "#5a3a2a", 3)
    b += mp + lamp(1180, 534, .8, "#c8603c")
    # fossil skeleton pieces on the side
    b += path("M300 560 q40 -30 80 0 q-20 -10 -40 0 z M330 548 l-8 -22 M350 546 l-4 -24", "none", "#ece4cc", 5)
    seat = "#4a3220"
    b += mr_ben(500, 740, 1.05, 1, arm=[(26, 80), (60, 128)], arm2=[(14, 70), (30, 120)])
    b += posyet(1030, 760, 1.0, -1, arm=[(30, 80), (60, 124)])
    b += goncharov(900, 770, 1.0, -1, kind="white", arm=[(30, 80), (60, 124)]) if False else ""
    b += goncharov(1260, 770, 1.0, -1, kind="white", arm=[(30, 80), (70, 126)])
    b += baron(190, 780, .95, 1, sit=False)
    return b


# ================================================================ 1210
def b12_night_dance():
    b = sky_night(520, 12, 90) + hill(470, "#16203a", 8, 20)
    b += rect(0, 500, W, 400, "#2a2218") + vgrad(0, 500, W, 400, "#3a2c20", "#1a120c")
    # a low drinking house with lantern light
    b += rect(980, 250, 560, 330, "#4a3a2c") + path("M960 260 L1260 170 L1560 260 Z", "#2e2018") + rect(1180, 360, 110, 220, "#1a120c")
    for x in (1020, 1360):
        b += rect(x, 340, 80, 80, "#ffc873") + line(x + 40, 340, x + 40, 420, "#4a3a2c", 4)
    for lx in (260, 640, 1235):
        b += lantern(lx, 400 if lx < 1000 else 380, 1.3 if lx > 1000 else 1.0)
    b += glow(800, 700, 640, "#ffbf60", .22)
    # the crowd: Negroes and Hottentots dancing, men and women; the baron stands in the middle
    crowd = [
        (360, 720, 1.0, 1, 0, "man"), (470, 740, .95, -1, 2, "woman"), (590, 730, 1.0, 1, 1, "woman"), (700, 750, 1.0, -1, 0, "man"),
        (910, 750, 1.0, 1, 3, "woman"), (1030, 735, .95, -1, 1, "man"), (1130, 770, 1.0, 1, 2, "woman"), (230, 760, 1.0, 1, 1, "man"),
    ]
    cols = ["#c85a48", "#3f5f9a", "#d8b858", "#7a3a6a", "#4f7a4a", "#efe6d0"]
    for i, (x, y, s, f, tone, kind) in enumerate(crowd):
        if kind == "man":
            b += b12_convict(x, y, s, f, tone, coat=cols[i % 6], arm=[(16, 60), (40, 20)], arm2=[(-10, 50), (-30, 10)])
        else:
            b += b12_dark(woman(x, y, s, f, dress=cols[(i + 2) % 6], hair="#14100c", style="scarf", arm=[(16, 56), (40, 14)], arm2=[(-6, 56), (-24, 16)], wide=1.2), tone)
    for i, (x, f, tone) in enumerate(((300, -1, 3), (520, 1, 1), (760, -1, 2), (960, 1, 0), (1120, -1, 3))):
        b += b12_convict(x, 640, .72, f, tone, coat=cols[(i + 3) % 6], arm=[(16, 60), (40, 20)], arm2=[(-10, 50), (-30, 10)])
    # musicians in front of the door: violin and a wind player
    b += b12_convict(1200, 700, 1.0, -1, 2, coat="#8a5a3c", arm=[(28, 50), (46, 38)], arm2=[(30, 20), (52, 32)]) + line(1160, 530, 1190, 560, "#3a2418", 5)
    b += b12_convict(1330, 700, 1.0, -1, 1, coat="#4a6a4a", arm=[(30, 40), (60, 20)])
    b += baron(810, 760, 1.05, 1, arm=[(10, 60), (20, 100)], arm2=[(12, 66), (30, 104)])
    b += goncharov(130, 800, 1.0, 1, kind="white", arm=[(20, 70), (30, 112)])
    return b


# ================================================================ 1211
def b12_morning_departure():
    b = sky_day("#a8c4dc", "#fbe8c8", 520) + sun(260, 360, 60, "#fff0c0") + cloud(1100, 130, 1.1, o=.6)
    b += b12_ridge(400, "#a8aeb8", 7, 100, 130) + b12_ridge(470, "#85928e", 9, 40, 120)
    b += rect(0, 540, W, 360, "#b89868") + vgrad(0, 540, W, 360, "#c2a070", "#8a6a44") + tufts(3, 560, 700, 20, "#8a8a50")
    # the inn with its veranda at the left
    b += rect(-20, 280, 460, 290, "#e8dcc0") + path("M-40 290 L220 190 L460 290 Z", "#8a5a40") + rect(-20, 440, 460, 20, "#6a4a30")
    b += "".join(rect(x, 460, 14, 110, "#6a4a30") for x in (0, 130, 260, 400)) + rect(-20, 450, 460, 8, "#5a3a24")
    b += rect(80, 330, 60, 80, "#4a5a60") + rect(280, 330, 60, 80, "#4a5a60")
    b += tree(1450, 640, 320, seed=4) + tree(1180, 620, 240, seed=5)
    b += b12_cart(800, 760, 1.15, 1, people=b12_vandyk_sit(120, -92, .9, 1, arm=[(30, 40), (70, 10)]) + zelyony(-60, -92, .85, 1, sit=True))
    b += b12_piebald(1180, 760, .95, 1) + horse(1370, 760, .95, 1, "#6a3c24")
    # Mr Ben in green coat and a broad straw hat steps up into the cart, the learned party already in
    b += mr_ben(560, 770, 1.0, 1, arm=[(30, 50), (62, 20)], arm2=[(14, 60), (40, 100)])
    b += goncharov(300, 780, 1.0, 1, kind="white", arm=[(20, 70), (30, 112)]) + posyet(180, 780, 1.0, 1)
    return b


# ================================================================ 1213
def b12_lookout():
    b = vgrad(0, 0, W, 520, "#7eb0dc", "#d8ecf4", "#f6efd8")
    b += cloud(300, 120, 1.3, o=.8) + cloud(1200, 180, 1.0, o=.7)
    # the valley far below, layered
    b += b12_ridge(400, "#9aa8b0", 3, 50, 150) + b12_ridge(450, "#a8b488", 4, 20, 100)
    b += rect(0, 450, W, 220, "#a8b880") + vgrad(0, 450, W, 220, "#b6c48c", "#8aa064")
    b += path("M0 470 L900 470 L1200 620 L0 620 Z", "#3a4a46", e=op(.45))      # the huge shadow of the mountain
    # small white farms and Wellington, oaks like bushes
    r = R(2)
    for i in range(22):
        x, y = r.uniform(80, 1500), r.uniform(480, 640)
        b += rect(x, y, 14, 8, "#f4efe0") + ell(x + 20, y + 2, 8, 5, "#2f4a2c")
    b += rect(1000, 520, 40, 14, "#fff8e8") + rect(1040, 524, 30, 10, "#fff8e8")
    # foreground rock platform
    b += path("M0 900 L0 680 Q300 640 700 700 Q1100 650 1600 690 L1600 900 Z", "#7a6652") + path("M0 720 Q400 700 800 740 L1600 720 L1600 760 Q800 780 0 770 Z", "#5e4c3c", e=op(.5))
    b += b12_stones(8, 760, 880, 18, "#4a3c30")
    # soaring eagle
    b += g(path("M-70 0 Q-30 -26 0 -2 Q30 -26 70 0 Q30 -12 0 8 Q-30 -12 -70 0 Z", "#2a2420"), 1180, 190, 1.0)
    # the party, silent, looking at the valley (right)
    b += mr_ben(1040, 800, 1.0, 1, arm=[(20, 70), (60, 20)], arm2=[(14, 70), (32, 118)])
    b += goncharov(840, 790, 1.0, 1, kind="white") + zelyony(670, 790, .97, 1, arm=[(20, 60), (50, 20)]) + baron(500, 790, 1.0, 1)
    b += posyet(280, 800, 1.0, 1)
    # Goshkevich with a camera on a tripod on the left
    b += line(110, 800, 140, 640, "#3a2a1c", 6) + line(190, 800, 140, 640, "#3a2a1c", 6) + line(150, 800, 140, 640, "#3a2a1c", 6) + rect(110, 590, 62, 52, "#6a4a2c", 4) + rect(170, 606, 24, 20, "#1a1a20", 3)
    b += man(60, 810, 1.0, 1, coat="#3a3a4a", trousers="#2a2a34", hair="#2a1c14", style="short", moust="#2a1c14", arm=[(20, 70), (50, 52)])
    return b


# ================================================================ 1214
def b12_prison_yard():
    b = vgrad(0, 0, W, 560, "#86b4dc", "#e0eef0") + cloud(1200, 120, 1.2, o=.7)
    b += b12_ridge(360, "#7a7a82", 3, 160, 150) + b12_ridge(420, "#a8785a", 5, 70, 150)
    b += path("M0 900 L0 560 L1600 560 L1600 900 Z", "#b79266") + vgrad(0, 560, W, 340, "#bc986a", "#7a5a3e")
    # the rock the road turns round, and the earth rampart
    b += path("M-40 600 L-40 150 Q80 110 200 170 L300 600 Z", "#8a6a50") + path("M-40 150 Q80 110 200 170", "none", "#6a4a38", 6)
    b += path("M330 560 L1560 560 L1600 610 L300 610 Z", "#9a7a56")
    # low buildings behind the lattice fence
    for x, w in ((520, 280), (840, 240), (1120, 300)):
        b += rect(x, 440, w, 120, "#e0d4b8") + path(f"M{x-14} 444 L{x+w/2} 390 L{x+w+14} 444 Z", "#6a5a48") + rect(x + 30, 480, 36, 50, "#3a3a44") + rect(x + w - 80, 480, 36, 50, "#3a3a44")
    b += "".join(line(x, 560, x, 610, "#4a3a2c", 3) for x in range(330, 1580, 24)) + line(330, 580, 1590, 580, "#4a3a2c", 4)
    # sentries on the rampart with loaded rifles
    for x in (500, 960, 1380):
        b += sailor(x, 610, .7, 1, coat="#7a8a6a", trousers="#6a6a50", arm=[(18, 50), (36, 20)], arm2=[(-4, 60), (10, 24)]) + line(x + 30, 600, x + 40, 380, "#2a1a14", 5) if False else ""
        b += man(x, 612, .72, -1 if x > 900 else 1, coat="#7a3a30", trousers="#3a3a40", hair="#4a3322", style="short", arm=[(18, 50), (36, 20)], arm2=[(-4, 60), (10, 24)])
        b += line(x - 8, 600, x - 8, 396, "#2a1a14", 4)
    # groups of convicts with chained ankles, sitting and standing before the prison
    grp = [(430, 730, 1.0, 1, 0, False), (560, 760, 1.0, -1, 2, True), (700, 740, 1.05, 1, 1, False), (830, 780, 1.0, -1, 3, True), (990, 750, 1.0, 1, 0, False),
           (1110, 790, 1.0, -1, 2, True), (1250, 750, 1.0, -1, 1, False), (1380, 770, 1.0, 1, 3, False)]
    cc = ["#8a8478", "#7a7468", "#9a8f6c", "#6e6a62"]
    for i, (x, y, s, f, tone, sit) in enumerate(grp):
        b += b12_convict(x, y, s * .92, f, tone, coat=cc[i % 4], sit=sit)
    # the cart has just stopped, our party arrives at the left
    b += goncharov(250, 840, 1.0, 1, kind="white") + mr_ben(120, 850, 1.05, 1)
    return b


# ================================================================ 1215
def b12_bushman():
    b = vgrad(0, 0, W, 520, "#8cb8dc", "#e6f0ee") + b12_ridge(380, "#7a7a82", 3, 120, 140)
    b += rect(0, 520, W, 380, "#b99468") + vgrad(0, 520, W, 380, "#c09c6e", "#80603f")
    # the lattice fence and the long barrack behind
    b += rect(60, 340, 700, 190, "#e0d4b8") + path("M44 346 L410 270 L776 346 Z", "#6a5a48") + rect(120, 400, 40, 60, "#3a3a44") + rect(600, 400, 40, 60, "#3a3a44")
    b += "".join(line(x, 520, x, 590, "#4a3a2c", 3) for x in range(0, W, 24)) + line(0, 545, W, 545, "#4a3a2c", 4)
    # the convicts behind, a ring of them, laughing and pushing, seen in the background
    for i, x in enumerate((900, 1010, 1100, 1210, 1320, 1430)):
        b += b12_convict(x, 700 + (i % 2) * 20, .82, 1, i, coat=["#8a8478", "#7a7468", "#9a8f6c"][i % 3], arm=[(14, 60), (20, 100)])
    # the little old bushman in the middle: bald, small as a monkey-sized man, bent head, shackled
    old = b12_dark(man(0, 0, 1.0, 1, coat="#8a7a5a", trousers="#6a5c44", hair="#b0a888", style="bald", wide=.8, tall=.72, arm=[(0, 60), (4, 100)], arm2=[(-4, 60), (-2, 96)], tilt=10), 3)
    old += path("M-24 -12 Q2 8 30 -12", "none", "#2a2a30", 6)
    b += g(old, 650, 810, .92, 1)
    b += b12_convict(780, 830, .95, -1, 1, coat="#7a7468", arm=[(-20, 60), (-30, 20)]) if False else ""
    # the warder in a peaked cap and green coat, calling the question
    b += man(470, 830, 1.05, 1, coat="#5a6a48", trousers="#3a3a40", hair="#8a6a44", style="short", moust="#8a6a44", arm=[(28, 60), (70, 40)], arm2=[(10, 60), (14, 108)])
    b += goncharov(1050, 850, 1.05, -1, kind="white", arm=[(20, 70), (30, 112)]) + posyet(1220, 860, 1.05, -1, arm=[(10, 70), (16, 112)])
    return b


# ================================================================ 1217
def b12_abyss_cart():
    b = vgrad(0, 0, W, 900, "#c2d6e6", "#8aa0b4", "#4a5666")
    # far mountains seen across the abyss, in haze
    b += b12_ridge(360, "#7a8aa0", 2, 160, 130, base=900) + b12_ridge(480, "#5a6a80", 4, 120, 150, base=900) + b12_ridge(600, "#3a4a5c", 6, 100, 120, base=900)
    b += rect(0, 700, W, 200, "#222c38", 0, op(.7))
    # the rock face above and the narrow ledge road
    b += path("M0 0 L1600 0 L1600 140 Q1200 220 700 150 Q300 90 0 230 Z", "#4a3a34") + path("M0 230 Q300 90 700 150 Q1200 220 1600 140", "none", "#2a1a18", 8)
    b += path("M0 540 Q400 520 800 535 Q1200 550 1600 520 L1600 900 L0 900 Z", "#2a2420", e=op(.0))
    b += path("M-20 760 Q400 650 900 650 Q1300 650 1620 600 L1620 900 L-20 900 Z", "#5a4a3c")
    b += path("M-20 640 L1620 560 L1620 610 Q1200 660 900 664 Q400 664 -20 700 Z", "#c8b890")           # the narrow road
    b += path("M-20 700 Q400 664 900 664 Q1200 660 1620 610 L1620 640 Q1200 690 900 696 Q400 696 -20 740 Z", "#7a6652")
    b += "".join(rect(60 + i * 140, 640 - i * 6, 10, 10, "#3a3028") for i in range(0, 0))
    # the cart drives along the very edge; the left cliff above
    cart_people = zelyony(-70, -92, .92, 1, sit=True, arm=[(30, 40), (46, 20)], tilt=0) + goncharov(30, -92, .92, 1, kind="white", sit=True) + b12_vandyk_sit(120, -92, .92, 1, arm=[(30, 40), (70, 10)])
    b += b12_cart(560, 640, 1.0, 1, people=cart_people)
    b += b12_piebald(910, 636, .85, 1) + horse(1090, 628, .85, 1, "#5a3a26")
    # Zelyony's hand over his face is a small arc; add Ben behind on foot, pointing
    b += mr_ben(250, 690, 1.0, 1, arm=[(20, 60), (60, 10)], arm2=[(14, 70), (30, 118)])
    # abyss mist below
    b += ell(900, 830, 700, 60, "#c8d4e0", op(.35)) + ell(300, 860, 500, 40, "#c8d4e0", op(.3))
    return b


# ================================================================ 1219
def b12_second_prison_breakfast():
    b = vgrad(0, 0, W, 520, "#86b8e0", "#e4f0e8") + cloud(1000, 110, 1.2, o=.7)
    # rocks on tiptoe round the site, green slopes
    b += path("M0 520 L0 100 Q60 60 140 140 L200 90 Q300 40 380 160 L430 520 Z", "#7a7a76") + path("M1600 540 L1600 60 Q1500 30 1420 120 L1360 70 Q1260 20 1180 140 L1140 540 Z", "#8a7a70")
    b += path("M300 520 L360 330 L520 520 Z", "#8a8a80", e=op(.8)) + path("M1000 540 L1100 360 L1220 540 Z", "#8a8a80", e=op(.8))
    b += rect(0, 500, W, 400, "#8aa860") + vgrad(0, 500, W, 400, "#98b068", "#587a40") + tufts(3, 540, 840, 24, "#3f6a30")
    b += path("M0 860 Q600 820 1600 880 L1600 900 L0 900 Z", "#4a6a38")
    # earth rampart with a few low buildings and Ben's son's little house
    b += path("M300 520 L1300 520 L1360 560 L240 560 Z", "#a07a58")
    for x, w in ((460, 220), (700, 200)):
        b += rect(x, 430, w, 90, "#e0d4b8") + path(f"M{x-12} 434 L{x+w/2} 384 L{x+w+12} 434 Z", "#6a5a48") + rect(x + 20, 460, 30, 40, "#3a3a44")
    b += rect(1000, 420, 150, 100, "#f1e8d0") + path("M986 424 L1075 360 L1164 424 Z", "#a85a3c") + rect(1030, 460, 30, 60, "#5a3a24") + rect(1090, 450, 34, 36, "#4a5a60")
    # the table under a tree with breakfast: cold meat, bread, bottles, glasses
    b += tree(1400, 760, 360, seed=3)
    b += table(800, 640, 640, 170, "#f0ead8")
    b += plate(600, 640, "#b8602c", .8) + plate(780, 640, "#c8a050", .8) + plate(960, 640, "#6a8a3a", .8)
    for x in (680, 860, 1020):
        b += g(path("M-12 0 L-14 -50 Q0 -58 14 -50 L12 0 Z", "#8a1830") + rect(-3, -88, 6, 38, "#8a1830"), x, 630, 1.0)
    # a cart is unharnessed at the right
    b += b12_cart(1370, 860, .7, -1) + horse(150, 850, .75, 1, "#6a3c24") + vandyk(260, 870, .8, 1, arm=[(30, 50), (50, 50)])
    # Ben smiles, his son (fair, rosy) and the missionary pastor in black welcome the guests
    b += mr_ben(420, 790, 1.0, 1, arm=[(26, 60), (70, 20)], arm2=[(14, 70), (30, 118)])
    b += man(560, 790, 1.0, 1, coat="#6a6a58", trousers="#4a4a40", hair="#e8d088", style="short", wide=.95, arm=[(26, 60), (60, 50)])
    b += man(1100, 800, 1.0, -1, coat="#1a1a20", trousers="#1a1a20", shirt="#fbf8ef", hair="#4a3322", style="short", beard=("#4a3322", 24), wide=1.0, arm=[(30, 60), (70, 40)])
    b += goncharov(1230, 810, 1.0, -1, kind="white") + zelyony(900, 800, .97, -1, arm=[(20, 60), (50, 20)])
    return b


SCENES_12 = [
    ("IV", 177, "1201_hunter_guesthouse_rooms", _h("b12_guesthouse_rooms")),
    ("IV", 178, "1202_daughters_at_window", b12_daughters_at_window),
    ("IV", 180, "1203_baron_sings_before_dinner", b12_baron_sings),
    ("IV", 185, "1204_valley_without_villages", _h("b12_valley_farms")),
    ("IV", 186, "1205_ford_of_the_river", b12_ford),
    ("IV", 187, "1206_wellington_at_sunset", _h("b12_wellington_sunset")),
    ("IV", 189, "1207_inn_parlour_portraits", b12_inn_parlour),
    ("IV", 191, "1208_bens_geological_map", b12_ben_map),
    ("IV", 193, "1209_lions_watch_the_rhino", _h("b12_lions_rhino")),
    ("IV", 196, "1210_night_dance_wellington", b12_night_dance),
    ("IV", 198, "1211_morning_departure_with_ben", b12_morning_departure),
    ("IV", 199, "1212_wall_of_mountains", _h("b12_mountain_wall")),
    ("IV", 202, "1213_lookout_over_paarl_valley", b12_lookout),
    ("IV", 205, "1214_mountain_prison", b12_prison_yard),
    ("IV", 208, "1215_old_bushman_and_warder", b12_bushman),
    ("IV", 213, "1216_the_gorge_closes_in", _h("b12_gorge")),
    ("IV", 216, "1217_zelyony_afraid_of_abyss", b12_abyss_cart),
    ("IV", 219, "1218_stone_bridge_and_cascade", _h("b12_stone_bridge")),
    ("IV", 221, "1219_ben_son_and_missionary_breakfast", b12_second_prison_breakfast),
]

PART_ART_12 = {}

FIGURES_12 = [
    {"part": "IV", "after": 181, "art": "1203_baron_sings_before_dinner", "caption": "The baron sings before dinner, in Africa", "caption_ru": "Барон поет перед обедом, и притом в Африке"},
    {"part": "IV", "after": 195, "art": "1208_bens_geological_map", "caption": "Mr Ben shows his geological map", "caption_ru": "Мистер Бен показывает свою геологическую карту"},
    {"part": "IV", "after": 203, "art": "1213_lookout_over_paarl_valley", "caption": "The Paarl valley from the mountain road", "caption_ru": "Паарльская долина с горной дороги"},
    {"part": "IV", "after": 217, "art": "1217_zelyony_afraid_of_abyss", "caption": "The road along the abyss", "caption_ru": "Дорога над пропастью"},
]

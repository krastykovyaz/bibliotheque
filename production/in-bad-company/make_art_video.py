#!/usr/bin/env python3
"""Extra pictures for the video only (make_art.py draws the ones of the book): the other places and times of the story, one for every
2-4 minutes of the three videos (book.json "scenes"). Run in this folder."""
import os, math, importlib.util
_s = importlib.util.spec_from_file_location("base", os.path.join(os.path.dirname(os.path.abspath(__file__)), "make_art.py")); base = importlib.util.module_from_spec(_s); _s.loader.exec_module(base)
globals().update({k: v for k, v in vars(base).items() if not k.startswith("__")})


# ---------------------------------------------------------------- the people who are not in the book's own helpers
def janusz(x, y, h=330, **k):
    f = k.pop("f", stand)
    if f is stand:
        k.setdefault("long", True); k.setdefault("stoop", 26)
    return f(x, y, h, "#5b4a52", hair="crop", hc="#d8d5cc", beard="#e4e1d8", **k)


def father(x, y, h=430, **k):
    f = k.pop("f", stand)
    if f is stand:
        k.setdefault("long", True)
    k.setdefault("mood", "stern")
    return f(x, y, h, "#242432", legs="#1c1c26", hc="#3f322a", beard="#3f322a", **k)


def turkevich(x, y, h=390, **k):
    return stand(x, y, h, "#566048", legs="#34383c", hc="#6a5a48", hat="cap", nose="#c4503e", beard="#6a5a48", long=True, **k)


def lavrovsky(x, y, h=370, **k):
    f = k.pop("f", stand)
    if f is stand:
        k.setdefault("ragged", True); k.setdefault("long", True)
    return f(x, y, h, "#4f5b63", hair="shaggy", hc="#6f675c", **k)


def sonya(x, y, h=220, **k):
    f = k.pop("f", stand)
    return f(x, y, h, "#d8798a", legs="#f0e6da", hair="girl", hc="#b9772f", dress=True, **k)


def woman(x, y, h=330, coat="#7a4a54", scarf="#d9ccb0", **k):
    f = k.pop("f", stand)
    r = h * (.105 if h < 260 else .085)
    b = f(0, 0, h, coat, dress=True, long=True, hair="girl", hc=scarf, **k) if f is stand else f(0, 0, h, coat, dress=True, hair="girl", hc=scarf, **k)
    return g(b, x, y)


def bun(x, y, s=1.0):
    return g(ell(0, 0, 20, 14, "#c98a3c") + path("M-10 -4 q10 -8 20 0", "none", "#f0c47a", 4), x, y, s)


def lamp(x, y, s=1.0):
    return g(rect(-8, -6, 16, 46, GOLD) + path("M-40 -6 q40 -52 80 0 Z", "#3f7a52") + glow(0, 10, 230, "#ffd484", .65), x, y, s)


def night_sky(h=600, seed=1, moon=True):
    b = vgrad(0, 0, W, h, "#141a36", "#2d3660", "#59597a")
    r = R(seed)
    b += "".join(circ(r.uniform(0, W), r.uniform(0, h * .6), r.uniform(1, 2.6), "#f4ecd0", op(f"{r.uniform(.3, .9):.2f}")) for _ in range(90))
    if moon:
        b += glow(1280, 150, 220, "#f4ecd0", .45) + circ(1280, 150, 40, "#f6f0d8")
    return b


def day_sky(seed, h=600, cols=("#8ea8bc", "#ccd6cc", "#ecdfbc")):
    return vgrad(0, 0, W, h, *cols) + clouds(seed, 10, 20, 220, cols=("#f4efe2", "#dde3e2"), k=.8)


def town(y, seed, lit=False, walls=("#c0ab86", "#a9a392", "#bda078", "#9d9482"), s=1.6):
    r = R(seed)
    return "".join(house(x, y + r.uniform(-8, 8), s, r.choice(walls), r.choice(("#6d4a3a", "#56605c", "#7a4438", "#4c525c")), win=3, wdt=170, lit=lit and r.random() < .6)
                   for x in range(130, 1700, 310))


def ground(y, col, seed, cols):
    return rect(0, y, W, H - y, col) + tufts(seed, y + 10, 890, 150, cols)


def hill_top(seed, sky="day"):
    """The hill with the chapel and the graves seen from close by."""
    if sky == "evening":
        b = vgrad(0, 0, W, 660, "#46517c", "#b47a78", "#f0b878") + clouds(seed, 10, 20, 240, cols=("#8a6a86", "#d09484"), k=.8)
        col = "#5a6040"
    else:
        b = day_sky(seed, 660)
        col = "#7f9350"
    b += hill(640, col, seed + 1, 16) + rect(0, 690, W, 210, col) + tufts(seed + 2, 690, 890, 180, ("#97ab5c", "#56683a"))
    return b


def interior_wall(seed, col="#8a7a64"):
    return rect(0, 0, W, 680, col) + "".join(rect(x, 0, 6, 680, shade(col), e=op(.35)) for x in range(60, W, 110)) + rect(0, 680, W, 220, "#6a4c34") + "".join(line(0, y, W, y, "#553b27", 4) for y in (720, 782, 858))


def window(x, y, w, h, sky="#bfe0e4"):
    return rect(x - 14, y - 14, w + 28, h + 28, "#5c4434", 4) + rect(x, y, w, h, sky) + line(x + w / 2, y, x + w / 2, y + h, "#5c4434", 10) + line(x, y + h * .42, x + w, y + h * .42, "#5c4434", 10)


# ---------------------------------------------------------------- Part I
def s_town():
    b = day_sky(201) + hill(450, "#8a9678", 202, 22)
    # the prison, "the best building in the town"
    b += rect(1150, 250, 300, 250, "#c9c0ac") + poly([(1130, 252), (1300, 180), (1470, 252)], "#6a6e74") + "".join(rect(x, y, 30, 44, "#2a2a32") + line(x + 15, y, x + 15, y + 44, "#9a9690", 3) for x in (1180, 1250, 1320, 1390) for y in (290, 370))
    b += town(560, 203, s=1.1) + rect(0, 556, W, 80, "#8d9a62")
    b += vgrad(0, 620, W, 280, "#a9bcae", "#5f7466") + reeds(204, 640, 0, 380, 90) + reeds(205, 660, 1180, 1600, 100)
    b += path("M420 900 C640 760 640 700 820 620 L900 624 C820 720 900 780 1000 900 Z", "#b39a74")
    # the striped barrier and the sleepy old soldier
    b += "".join(rect(760 + k * 44, 726, 44, 22, "#efe6d2" if k % 2 else "#2a2628") for k in range(8)) + rect(742, 700, 24, 130, "#4a3426")
    b += shadow(700, 830, 60) + sit(690, 760, 330, "#6a6a5a", flip=1, hc="#cfcac0", beard="#cfcac0", hat="cap", mood="closed", arm=(90, -40))
    return b


def s_storm():
    b = vgrad(0, 0, W, 620, "#0e1228", "#2a3050", "#4a4a68") + clouds(211, 22, 10, 340, cols=("#2a2c44", "#3a3a56", "#1c2038"), k=1.1)
    b += path("M1100 0 L1040 190 L1090 190 L1010 390", "none", "#f4ecc8", 9)
    b += vgrad(0, 540, W, 360, "#3a3e5e", "#141828") + ell(760, 620, 450, 70, "#161c1a") + castle(750, 604, 1.2, "#39344a")
    for k, (px, lean) in enumerate(((300, 12), (420, 16), (1110, 14), (1220, 10))):
        b += f'<g transform="rotate({lean} {px} 620)">' + poplar(px, 620, 1.15, k + 30, ("#141e1e", "#1a2624", "#0e1616")) + "</g>"
    r = R(212)
    b += "".join(line((x := r.uniform(0, W)), (y := r.uniform(660, 880)), x + r.uniform(30, 110), y - 6, "#9aa0c0", 3, op(f"{r.uniform(.2, .5):.2f}")) for _ in range(90))
    b += "".join(line((x := r.uniform(0, W + 200)), (y := r.uniform(0, 860)), x - 26, y + 52, "#c4cce4", 2, op(".35")) for _ in range(260))
    # the boy at his window on the shore
    b += rect(30, 470, 300, 430, "#241c22") + rect(80, 540, 190, 190, "#e8b860") + line(175, 540, 175, 730, "#3a2a20", 10) + glow(175, 640, 260, "#ffca70", .4)
    b += g(face(0, 0, 36, "short", "#4a3020") + path("M-40 90 C-40 30 40 30 40 90 Z", "#2a2630"), 140, 640)
    return b


def s_count():
    b = day_sky(221, cols=("#8a94a8", "#c4bcb4", "#e2cfac")) + town(580, 222) + rect(0, 578, W, 322, "#9a8666")
    b += path("M0 900 L0 760 C500 700 1100 700 1600 760 L1600 900 Z", "#877256")
    # the old count in his carriage, a tall thin figure sitting very straight
    b += shadow(760, 812, 320) + sit(690, 640, 420, "#3a2e3a", hc="#d8d5cc", beard="#d8d5cc", mood="stern", arm=(130, -90))
    b += path("M560 640 L890 640 L860 740 L590 740 Z", "#3c2a22") + path("M560 640 C520 570 520 520 580 500", "none", "#3c2a22", 22)
    for cx, rr in ((620, 78), (860, 62)):
        b += circ(cx, 812 - rr, rr, "none", 'stroke="#231812" stroke-width="12"') + "".join(line(cx, 812 - rr, cx + rr * math.cos(k * math.pi / 5), 812 - rr + rr * math.sin(k * math.pi / 5), "#231812", 6) for k in range(10))
    b += line(890, 690, 1080, 690, "#3c2a22", 14) + horse(1210, 812, 1.15, 1, "#6a625a")
    b += shadow(240, 830) + stand(240, 830, 330, "#6a5a40", hat="straw", hc="#4a3422", arm=(30, -300), stoop=30) + shadow(1480, 840) + vasya(1480, 840, h=260, flip=-1)
    return b


def s_hill_chapel():
    b = day_sky(231, 640, ("#7d94b4", "#c2c8c4", "#ecd8b0"))
    # the town and the island seen from above, far below
    b += vgrad(0, 470, W, 200, "#b4b29a", "#8a9a8a") + "".join(house(x, 560 + (x % 3) * 14, .5, "#d2c4a0", "#8d4a3a") for x in range(80, 620, 120))
    b += ell(380, 640, 260, 34, "#9cb4bc") + ell(380, 636, 130, 20, "#4a5a3e") + castle(380, 636, .42) + "".join(poplar(x, 650, .36, x) for x in (270, 300, 470, 500))
    b += rect(0, 668, W, 232, "#56683a")
    b += path("M560 900 C700 700 900 560 1150 540 C1360 530 1500 580 1600 590 L1600 900 Z", "#63743e") + path("M0 900 L0 720 C300 700 600 800 800 900 Z", "#56683a")
    b += chapel(1180, 570, 1.15, "#a99c8c", "#5a3e3a")
    for x, y, s, t in ((830, 720, 1.0, -16), (940, 660, .8, 8), (1400, 640, .9, 14), (1500, 720, 1.2, -8), (1040, 780, 1.3, 20), (1330, 790, 1.1, -22)):
        b += ell(x, y, 66 * s, 18 * s, "#4a4a30") + cross(x, y, s, t)
    b += tufts(232, 760, 890, 80, ("#8d9c58", "#3f5230"))
    return b


def s_refuge():
    b = vgrad(0, 0, W, 660, "#2a2634", "#3e3440") + stone_wall(241, 0, 0, W, 660, "#4a444c", ("#585058", "#625a60", "#4c464e"))
    for x in (150, 660, 1170):
        b += path(f"M{x} 660 L{x} 330 q140 -200 280 0 L{x+280} 660 Z", "#211a22")
    b += rect(0, 658, W, 242, "#4e4038") + glow(800, 700, 560, "#ffb050", .75)
    b += line(740, 800, 880, 770, "#4a3020", 22) + line(750, 766, 870, 806, "#5a3a24", 22)
    b += "".join(path(f"M{x-32} 772 C{x-48} 712 {x} 700 {x-6} {y} C{x+30} 700 {x+46} 730 {x+32} 772 Z", c) for x, y, c in ((790, 650, "#e8662a"), (846, 670, "#e8662a"), (818, 700, "#ffc24a")))
    b += shadow(560, 840) + sit(540, 770, 370, "#6a5040", hc="#8a8278", beard="#8a8278", arm=(150, -90))
    b += shadow(1090, 840) + sit(1100, 770, 340, "#5c5a68", flip=-1, hc="#cfcac0", mood="closed", arm=(120, -60))
    b += woman(320, 840, 360, "#6a4a58", "#8a7a68", arm=(90, -200))
    b += shadow(1340, 830) + lavrovsky(1340, 830, 410, flip=-1, stoop=30, arm=(80, -190))
    b += marusia(1230, 830, h=190, flip=-1, coat="#8a7a68")
    return b


def s_expulsion():
    b = night_sky(660, 251) + castle(330, 640, 1.5, "#3e3848")
    b += rect(0, 636, W, 264, "#38343e") + glow(590, 520, 330, "#ffca70", .5)
    b += path("M300 640 v-70 q40 -56 80 0 v70 Z", "#e8a850")
    # Janusz at the gate with a lantern, the others going off with their bundles
    b += shadow(590, 830, 70) + janusz(590, 830, 380, arm=(110, -300)) + rect(690, 530, 36, 48, "#f4d27a", 6) + line(708, 500, 708, 530, "#2a2226", 5)
    for x, hh, c in ((960, 380, "#4a5268"), (1170, 400, "#5c5348"), (1400, 340, "#55505a")):
        b += shadow(x, 840) + stand(x, 840, hh, c, stoop=50, ragged=True, long=True, hc="#8a8278", mood="sad", arm=(-60, -hh * .72))
        b += circ(x - 58, 840 - hh * .8, 46, "#7a6a54") + path(f"M{x-64} {840-hh*.8-40} l8 -26 l18 22", "none", "#7a6a54", 8)
    b += woman(1060, 870, 300, "#5a3e48", "#8a7a68", flip=-1, mood="sad")
    return b


def s_janusz():
    b = day_sky(261, cols=("#9aa8b8", "#d4ccc0", "#ecd8b4")) + town(590, 262) + rect(0, 588, W, 312, "#a08a68")
    b += castle(1420, 560, .7, "#6a6270")
    b += shadow(610, 840, 80) + janusz(610, 840, 460, arm=(160, -390), mood="stern")
    b += shadow(940, 840) + vasya(940, 840, h=320, flip=-1, mood="stern", arm=(40, -130))
    return b


# ---------------------------------------------------------------- Part II
def s_night_rain():
    b = night_sky(600, 271, moon=False) + clouds(272, 16, 0, 260, cols=("#262a46", "#343858"), k=1.0) + town(590, 273, lit=True, walls=("#5a5460", "#4c4c5c", "#645a58"), s=1.8)
    b += rect(0, 588, W, 312, "#2c2a38")
    r = R(274)
    b += "".join(ell(r.uniform(0, W), r.uniform(650, 880), r.uniform(30, 120), r.uniform(5, 16), "#4a4c6a", op(".8")) for _ in range(40))
    for x, hh, c, fl in ((520, 380, "#3e4658", 1), (750, 340, "#4a4248", 1), (940, 390, "#353c48", 1)):
        b += shadow(x, 840) + stand(x, 840, hh, c, flip=fl, stoop=48, ragged=True, long=True, mood="sad", hat="cap", arm=(20, -hh * .42))
    b += rect(1400, 390, 14, 450, "#201c24") + glow(1406, 380, 200, "#ffd07a", .7) + rect(1388, 360, 36, 44, "#f4d27a", 6)
    b += "".join(line((x := r.uniform(0, W + 200)), (y := r.uniform(0, 870)), x - 22, y + 48, "#c4cce4", 2, op(".35")) for _ in range(300))
    return b


def s_lavrovsky():
    b = day_sky(281, cols=("#7a7e9a", "#c0a8a0", "#e4c498")) + town(520, 282, s=1.2) + rect(0, 518, W, 382, "#927e5e")
    b += "".join(rect(x, 420 + (x % 5) * 3, 46, 300, "#6a5440") + poly([(x, 422 + (x % 5) * 3), (x + 23, 392), (x + 46, 422 + (x % 5) * 3)], "#6a5440") for x in range(40, 1600, 56))
    b += line(0, 500, W, 500, "#553f2e", 16) + line(0, 660, W, 660, "#553f2e", 16)
    b += ell(720, 830, 420, 50, "#5f5a52") + ell(720, 826, 320, 30, "#7d8088")
    # asleep against the fence
    b += limb([(700, 780), (880, 800), (1010, 830)], "#3b3a40", 46) + limb([(700, 800), (860, 836), (1000, 846)], "#34343a", 46) + ell(1030, 836, 36, 18, INK)
    b += path("M520 810 C500 660 590 570 660 590 C720 610 740 720 740 810 Z", "#4f5b63")
    b += g(face(0, 0, 54, "shaggy", "#6f675c", mood="closed", nose="#b8564a"), 640, 560, e="") + limb([(650, 660), (700, 750), (790, 770)], "#4f5b63", 34) + circ(800, 772, 20, SKIN)
    for x, hh, c, fl in ((1220, 270, "#8a5a48", -1), (1350, 300, "#5a6a58", -1), (300, 260, "#3f6390", 1)):
        b += shadow(x, 850) + stand(x, 850, hh, c, flip=fl, hc="#8a5a30", mood="calm", arm=(60, -hh * .55))
    return b


def s_general():
    b = day_sky(291) + town(600, 292, s=2.0) + rect(0, 598, W, 302, "#b09a74")
    b += shadow(800, 850, 130) + turkevich(800, 850, 560, arm=(160, -520), arm2=(-90, -270), mood="stern")
    for x, hh, c, fl, hat in ((230, 360, "#8a5a48", 1, "straw"), (420, 330, "#d8ccae", 1, "cap"), (1190, 350, "#5a6a58", -1, "straw"), (1390, 370, "#6a5a7a", -1, "cap")):
        b += shadow(x, 850) + stand(x, 850, hh, c, flip=fl, hat=hat, hc="#4a3422", mood="smile", arm=(50, -hh * .5))
    return b


def s_windows():
    b = night_sky(740, 301) + rect(820, 170, 700, 560, "#8a8070") + poly([(780, 180), (1170, 30), (1560, 180)], "#4a3a3a")
    for x in (880, 1090, 1300):
        for y in (240, 470):
            lit = (x + y) % 3 != 0
            b += rect(x, y, 140, 160, "#f0c468" if lit else "#2a2a36", 4) + line(x + 70, y, x + 70, y + 160, "#4a3426", 8) + line(x, y + 70, x + 140, y + 70, "#4a3426", 8)
    b += g(face(0, 0, 36, "bald", "#c9c7bd", mood="stern") + path("M-44 100 C-44 30 44 30 44 100 Z", "#3a3a48"), 1158, 292, 1, -1)
    b += rect(0, 726, W, 174, "#3a3440") + shadow(470, 850, 110) + turkevich(470, 850, 520, arm=(190, -500), mood="stern")
    for x, hh, c in ((110, 340, "#4a4250"), (240, 300, "#3e4a48"), (690, 320, "#504038")):
        b += shadow(x, 860) + stand(x, 860, hh, c, hat="cap", hc="#3a2a1e", arm=(40, -hh * .5))
    return b


def s_town_children():
    b = day_sky(311, cols=("#96aac0", "#cfd4c8", "#ead9b4")) + town(580, 312, s=1.9) + rect(0, 578, W, 322, "#b29c76")
    b += cart(300, 660, 1.4) + horse(1310, 660, .75, -1)
    r = R(313)
    b += "".join(circ(x, r.uniform(636, 660), 17, r.choice(("#c8423a", "#d8b04a", "#7a9a4a"))) for x in range(210, 400, 34))
    b += shadow(700, 840, 70) + valek(700, 840, h=420, arm=(90, -200), mood="stern")
    b += shadow(900, 838) + marusia(900, 838, h=250, arm=(-90, -170), arm2=(40, -100), mood="sad")
    b += woman(1130, 830, 420, "#5a6a70", "#c8a86a", flip=-1, mood="stern", arm=(100, -210))
    return b


# ---------------------------------------------------------------- Part III
def s_mother():
    b = vgrad(0, 0, W, 680, "#1a1e3a", "#2c3054") + window(1130, 110, 300, 380, "#24305a") + circ(1330, 210, 40, "#f4ecd0") + glow(1330, 210, 260, "#c4ccf0", .35)
    b += rect(0, 680, W, 220, "#2a2432") + beam(1130, 1430, 620, 1000, 880, .08)
    b += rect(300, 560, 760, 190, "#5a4638", 14) + rect(300, 470, 60, 280, "#4a382c", 10) + ell(460, 560, 100, 44, "#d8d4c8") + path("M520 570 C700 540 940 560 1060 600 L1060 700 L520 700 Z", "#6a6e96")
    b += g(face(0, 0, 58, "short", "#9a6a38", mood="sad"), 470, 516)
    # the memory of the mother, pale light beside the bed
    b += glow(850, 330, 340, "#ffe9c0", .55)
    b += g(path("M-110 330 C-90 100 -60 40 0 40 C60 40 90 100 120 330 Z", "#f4e6d0") + face(10, 0, 56, "girl", "#c9a25c", mood="smile") + limb([(20, 90), (-90, 180), (-200, 200)], "#f4e6d0", 30) + circ(-204, 200, 18, SKIN), 850, 280, 1.0, -1 if False else 1, op(".72"))
    b += rect(150, 690, 90, 70, "#3a2c22") + rect(186, 640, 18, 50, "#efe6d2") + glow(195, 630, 130, "#ffc870", .7) + ell(195, 626, 8, 16, "#ffd860")
    return b


def s_sister():
    b = interior_wall(331, "#b8a080") + window(120, 110, 280, 360) + rect(1180, 200, 280, 480, "#6b4a32", 8) + rect(1204, 224, 232, 456, "#8a6444")
    b += ell(760, 800, 420, 60, "#8a3a3a") + ell(760, 798, 330, 44, "#b8605a")
    b += shadow(690, 830, 100) + sonya(660, 780, f=sit, h=330, mood="smile", arm=(120, -100))
    b += doll(800, 706, 1.6, 8)
    b += shadow(1000, 840) + vasya(1000, 810, f=sit, h=360, flip=-1, mood="smile", arm=(110, -110))
    b += woman(1370, 830, 440, "#4a4a5a", "#e8e2d4", flip=-1, mood="stern", arm=(130, -240))
    return b


def s_boys():
    b = day_sky(341) + hill(560, "#8a8f68", 342, 20) + path("M620 900 C800 560 1050 300 1300 280 C1450 270 1530 320 1600 330 L1600 900 Z", "#7a6a48")
    r = R(343)
    b += "".join(ell(r.uniform(900, 1560), r.uniform(420, 860), r.uniform(20, 80), r.uniform(8, 24), r.choice(("#8d7a54", "#66583c", "#a08c62"))) for _ in range(60))
    b += chapel(1330, 300, .7) + cross(1180, 318, .6, -12) + cross(1470, 326, .55, 9)
    b += rect(0, 760, W, 140, "#8a9452") + tufts(344, 770, 890, 90, ("#a0ac62", "#5c6a36"))
    b += shadow(420, 840) + vasya(420, 840, h=350, arm=(170, -290), mood="smile", stoop=10)
    b += shadow(700, 810) + stand(700, 810, 310, "#8a4a3a", hc="#4a3422", arm=(70, -150), stoop=26)
    b += shadow(230, 870) + stand(230, 870, 330, "#5c6a48", hc="#c8a058", arm=(50, -160), mood="sad")
    return b


# ---------------------------------------------------------------- Part IV
def s_belt():
    b = vgrad(0, 0, W, 660, "#7c7262", "#a49880") + stone_wall(351, 0, 0, W, 660, "#8f8676", ("#a59a86", "#9a907e", "#aea38e"))
    b += path("M620 430 v-260 q110 -150 220 0 v260 Z", "#bfe0e4") + line(730, 60, 730, 430, "#5c5044", 9) + line(620, 270, 840, 270, "#5c5044", 9)
    b += beam(640, 830, 560, 1100, 830, .22) + rect(0, 656, W, 244, "#7d6e5a") + "".join(line(0, y, W, y, "#655845", 4) for y in (690, 744, 818))
    # the friend at the window, Vasya sliding down on the belt
    b += g(face(0, 0, 40, "short", "#4a3422", mood="sad") + path("M-52 100 C-52 30 52 30 52 100 Z", "#8a4a3a"), 790, 320)
    b += line(720, 420, 690, 560, "#4a2a16", 10) + circ(690, 560, 13, SKIN) + vasya(680, 780, h=250, arm=(14, -258), arm2=(4, -250))
    b += rect(1080, 530, 320, 40, "#6b4a34", 6) + rect(1108, 568, 264, 170, "#5a3c2a") + path("M1110 560 C1170 600 1240 590 1270 560 L1270 650 C1230 620 1160 650 1110 620 Z", "#8a5a58")
    r = R(352)
    b += "".join(poly([((x := r.uniform(100, 1500)), (y := r.uniform(760, 880))), (x + 24, y - 14), (x + 40, y + 6)], r.choice(("#b9ae9a", "#98907e"))) for _ in range(40))
    return b


def s_sunset():
    b = vgrad(0, 0, W, 620, "#3c4478", "#a86e86", "#f2aa70") + circ(1150, 500, 70, "#ffd890") + glow(1150, 500, 460, "#ffca80", .65) + clouds(361, 10, 40, 260, cols=("#7a5a86", "#c8808a"), k=.8)
    b += hill(520, "#6a5470", 362, 20) + vgrad(0, 540, W, 160, "#8a6a86", "#54486a")
    b += "".join(house(x, 560 + (x % 4) * 9, .55, "#6a5468", "#40304a", lit=True) for x in range(100, 700, 115)) + "".join(poplar(x, 610, .55, x, ("#2a2c44", "#342c48")) for x in (880, 940, 1360, 1430))
    b += path("M0 900 L0 620 C400 560 700 720 1100 760 C1350 790 1500 760 1600 740 L1600 900 Z", "#3c3a2c") + cross(120, 640, 1.2, -12) + cross(240, 650, .9, 9)
    b += shadow(560, 800) + valek(560, 800, h=330, arm=(50, -140), mood="sad")
    b += shadow(690, 820) + marusia(690, 820, h=210, arm=(70, -90))
    b += shadow(850, 820) + vasya(850, 820, h=320, mood="smile", arm=(60, -200))
    return b


# ---------------------------------------------------------------- Part V
def s_marusia():
    b = vgrad(0, 0, W, 560, "#8aaabc", "#d0d8cc", "#ece0bc") + hill(500, "#8ea07c", 371, 24) + rect(0, 520, W, 90, "#8ea07c") + chapel(1300, 540, .8)
    b += rect(0, 600, W, 300, "#7f9350") + tufts(372, 600, 890, 260, ("#97ab5c", "#607438"))
    b += path("M180 760 C160 620 320 570 480 640 C560 680 560 760 520 780 Z", "#8c8e90") + path("M230 670 q80 -60 190 -20", "none", "#b4b6b4", 8)
    b += shadow(790, 830, 130) + marusia(760, 780, f=sit, h=430, mood="sad", arm=(120, -60), coat="#9a948a")
    b += flowers(373, 850, 960, 760, 800, 9, ("#f4f0e4", "#9a7ac0"))
    b += shadow(1190, 830) + valek(1210, 790, f=sit, h=380, flip=-1, mood="sad", arm=(150, -100))
    return b


def s_grey_stone():
    b = vgrad(0, 0, W, 560, "#6a7088", "#a8a6a4", "#d4c4a4") + clouds(381, 10, 20, 240, cols=("#8a8a98", "#b4b0ac"), k=.8) + hill(540, "#66704c", 382, 20)
    b += rect(0, 640, W, 260, "#66704c") + tufts(383, 650, 890, 200, ("#808c56", "#48542e"))
    for x, y, rx, ry in ((980, 760, 330, 250), (1420, 700, 150, 120), (160, 720, 150, 100)):
        b += path(f"M{x-rx} {y} C{x-rx} {y-ry*1.2} {x-rx*.2} {y-ry*1.4} {x+rx*.4} {y-ry} C{x+rx*1.1} {y-ry*.6} {x+rx} {y} {x+rx*.8} {y+20} Z", "#85868a") + path(f"M{x-rx*.6} {y-ry*.8} q{rx*.4} -{ry*.4} {rx*.9} -{ry*.1} M{x} {y-ry*.6} l30 70 l-20 50", "none", "#5e6064", 6)
    b += shadow(640, 830) + marusia(640, 784, f=sit, h=350, mood="sad", arm=(80, -90))
    b += shadow(330, 830) + vasya(330, 790, f=sit, h=380, mood="calm", arm=(130, -100))
    b += g(cross(0, 0, 1.3, -10), 1500, 850)
    return b


def s_friends():
    b = hill_top(391, "evening") + chapel(1340, 700, 1.0, "#9a8a80", "#503434")
    b += cross(1120, 730, 1.1, -14) + cross(1500, 760, 1.2, 10) + cross(120, 740, 1.0, 12)
    b += shadow(560, 840, 140) + vasya(530, 790, f=sit, h=440, mood="sad", arm=(150, -100))
    b += shadow(900, 840, 140) + valek(940, 790, f=sit, h=460, flip=-1, mood="calm", arm=(190, -210))
    return b


def s_court():
    b = interior_wall(401, "#5a6a60") + window(120, 100, 250, 360) + window(1240, 100, 250, 360)
    b += rect(740, 110, 130, 170, GOLD) + rect(754, 124, 102, 142, "#35404a") + circ(805, 176, 26, SKIN) + path("M765 266 q40 -70 80 0 Z", "#2a2a3a")
    b += rect(560, 560, 500, 40, "#6a2e2a", 6)
    b += sit(780, 640, 500, "#242432", legs="#1c1c26", hc="#3f322a", beard="#3f322a", mood="stern", arm=(170, -130))
    b += rect(580, 598, 460, 170, "#5e3e28") + rect(640, 538, 90, 22, "#efe6d2") + rect(880, 546, 60, 14, "#dcd0b4")
    b += shadow(330, 840, 100) + stand(330, 840, 540, "#6a2a44", legs="#2e2630", hc="#8a8278", beard="#8a8278", mood="stern", long=True, stoop=-6, arm=(190, -440))
    b += shadow(1330, 840) + woman(1330, 840, 400, "#4a4250", "#6a6a72", flip=-1, mood="sad", stoop=30, arm=(80, -250))
    return b


# ---------------------------------------------------------------- Part VI
def s_market():
    b = day_sky(411) + town(560, 412, s=1.8) + rect(0, 558, W, 342, "#ac9670")
    # a stall with buns, the old woman looks the other way
    b += line(860, 470, 860, 800, "#5c3f28", 16) + line(1340, 470, 1340, 800, "#5c3f28", 16) + poly([(820, 480), (880, 380), (1320, 380), (1380, 480)], "#8a4a3a") + "".join(poly([(x, 480), (x + 35, 510), (x + 70, 480)], "#8a4a3a") for x in range(820, 1370, 70))
    b += woman(1210, 760, 400, "#4e5a48", "#c8b48a", arm=(110, -250))
    b += rect(850, 660, 500, 34, "#7a5636", 6) + rect(874, 692, 450, 110, "#63472e")
    b += "".join(bun(x, y) for x, y in ((900, 648), (944, 646), (988, 650), (1032, 646), (922, 626), (966, 624), (1010, 628), (1076, 648), (1120, 646)))
    b += shadow(720, 840) + valek(720, 840, h=420, stoop=30, arm=(196, -200), mood="stern") + bun(924, 638, 1.2)
    b += shadow(260, 830) + vasya(260, 830, h=300, arm=(60, -150))
    return b


def s_tomb():
    b = hill_top(421) + chapel(360, 720, 1.5)
    b += cross(720, 760, 1.2, -14) + cross(1520, 740, 1.0, 12) + cross(900, 700, .8, 8)
    b += poly([(980, 830), (980, 640), (1140, 540), (1300, 640), (1300, 830)], "#b4ac9c") + poly([(960, 646), (1140, 532), (1320, 646), (1300, 660), (1140, 560), (980, 660)], "#7a6e60") + path("M1100 760 v-60 q40 -50 80 0 v60 Z", "#1d1820") + line(1140, 532, 1140, 470, "#4a3b30", 9) + line(1120, 490, 1160, 490, "#4a3b30", 8)
    r = R(422)
    b += "".join(ell(r.uniform(40, 620), r.uniform(740, 790), r.uniform(30, 60), r.uniform(24, 46), r.choice(("#3f5a32", "#4c6a3a", "#8a6aa0"))) for _ in range(26))
    b += shadow(800, 850) + vasya(800, 850, h=350, arm=(120, -220))
    b += shadow(1450, 850) + valek(1450, 850, h=380, flip=-1, arm=(120, -290), mood="smile")
    return b


def s_confession():
    b = vgrad(0, 0, W, 620, "#86b0cc", "#d4e2d4", "#f2e6c0") + clouds(431, 12, 40, 300, cols=("#f8f4e8", "#e2e8e6")) + hill(600, "#7f9350", 432, 16) + rect(0, 660, W, 240, "#7f9350") + tufts(433, 660, 890, 240, ("#97ab5c", "#607438"))
    # Valek lies on his back, hands under his head; Vasya sits up beside him
    b += shadow(560, 850, 260) + limb([(600, 812), (760, 740), (860, 830)], "#4a4238", 40) + limb([(600, 832), (840, 846)], "#4a4238", 40) + ell(868, 838, 20, 26, SKIN)
    b += path("M320 846 C310 776 420 760 620 798 L620 848 Z", "#7d6a50") + g('<g transform="rotate(-90)">' + face(0, 0, 54, "shaggy", "#1f1a18", mood="sad") + "</g>", 278, 796)
    b += limb([(390, 800), (300, 720), (240, 780)], "#7d6a50", 30)
    b += shadow(1140, 840, 130) + vasya(1180, 790, f=sit, h=440, flip=-1, mood="sad", arm=(150, -90))
    b += marusia(1440, 790, f=sit, h=280, flip=-1, mood="sad", arm=(60, -110)) + flowers(434, 1300, 1400, 780, 830, 12)
    return b


# ---------------------------------------------------------------- Part VII
def s_blind_man():
    b = vault(441)
    b += rect(0, 0, W, 660, "#101426", e=op(.3))
    r = R(442)
    b += "".join(line(x, y, x - 8, y + 28, "#d8e4f4", 2, op(".7")) for wx in (250, 1320) for _ in range(18) for x, y in [(wx + r.uniform(8, 84), r.uniform(70, 160))])
    b += shadow(700, 830, 100) + vasya(700, 830, h=400, arm=(170, -270), arm2=(110, -250), mood="smile") + rect(668, 462, 66, 24, "#efe6d2", 6)
    b += shadow(1100, 820) + marusia(1100, 820, h=280, flip=-1, mood="smile", arm=(100, -200))
    b += shadow(340, 840) + valek(340, 840, h=390, arm=(110, -190), mood="smile", stoop=30)
    return b


def s_judges():
    b = vault(451, floor="#524c48")
    b += shadow(900, 820, 150) + rect(810, 730, 190, 70, "#4e4038", 10) + tyburtsy(880, 736, f=sit, h=560, flip=-1, mood="calm", arm=(230, -130))
    b += shadow(640, 830) + marusia(680, 826, h=250, mood="smile", arm=(100, -150))
    b += shadow(330, 840, 100) + vasya(330, 840, h=380, mood="stern", arm=(50, -170))
    b += shadow(1330, 850) + valek(1330, 850, h=390, flip=-1, mood="sad", arm=(40, -200))
    return b


def s_cooking():
    b = vault(461, light=False)
    b += rect(0, 0, 420, 660, "#08060a", e=op(.6))
    b += rect(520, 280, 420, 440, "#3a3034", 8) + path("M560 720 v-260 q170 -180 340 0 v260 Z", "#171013") + rect(500, 260, 460, 40, "#8a827c", 6) + glow(730, 640, 620, "#ffb050", .8)
    b += "".join(path(f"M{x-40} 718 C{x-60} 640 {x} 630 {x-8} {y} C{x+36} 630 {x+56} 650 {x+40} 718 Z", c) for x, y, c in ((660, 540, "#e8662a"), (770, 520, "#e8662a"), (720, 590, "#ffc24a")))
    b += path("M660 590 q70 56 150 0 q-10 -70 -75 -70 q-66 0 -75 70 Z", "#2a2628") + line(736, 300, 736, 524, "#57524e", 6)
    b += shadow(400, 840) + valek(420, 800, f=sit, h=380, arm=(180, -130), mood="calm") + line(590, 686, 700, 650, "#8a5a30", 12)
    b += shadow(1110, 830) + vasya(1090, 830, h=360, flip=-1, stoop=50, arm=(150, -170))
    b += shadow(1400, 810, 90) + tyburtsy(1420, 780, f=sit, h=440, flip=-1, mood="closed", arm=(100, -60)) + rect(1290, 780, 290, 34, "#6a4a30", 8)
    return b


def s_alley():
    b = vgrad(0, 0, W, 620, "#2a3260", "#6a5478", "#c8806e")
    for k in range(10):
        b += crown(40 + k * 170, 330 + (k % 2) * 40, 150, 190, ("#22342e", "#2c4036", "#1a2a24"), 470 + k, 70)
    b += rect(0, 560, W, 340, "#34462e") + path("M430 900 L750 540 L870 540 L1220 900 Z", "#8a745c") + tufts(481, 590, 890, 180, ("#4a6236", "#283c24"))
    for x, y, s in ((520, 640, .9), (300, 760, 1.3), (1080, 640, .9), (1320, 770, 1.3)):
        b += rect(x - 12 * s, y - 250 * s, 24 * s, 260 * s, "#2a221e") + crown(x, y - 280 * s, 120 * s, 100 * s, ("#2a4232", "#365040"), x, 70)
    b += shadow(880, 850, 100) + father(880, 850, 540, flip=-1, stoop=26, mood="sad", arm=(40, -250))
    b += shadow(600, 850) + vasya(600, 850, h=340, mood="sad", arm=(30, -130))
    return b


# ---------------------------------------------------------------- Part VIII
def s_company():
    b = vault(491)
    b += shadow(330, 840) + turkevich(330, 840, 470, arm=(130, -250), mood="smile")
    b += shadow(640, 840) + vasya(640, 840, h=330, arm=(110, -210), mood="smile")
    # a bow of elm
    b += path("M760 560 q90 90 0 200", "none", "#8a5a30", 12) + line(760, 560, 760, 760, "#efe6d2", 3) + line(712, 660, 860, 660, "#6a4a30", 7)
    b += shadow(970, 830, 100) + sit(1000, 760, 420, "#5c5348", flip=-1, hc="#4a3422", nose="#c4503e", mood="smile", arm=(200, -110))
    b += shadow(1300, 850) + stand(1300, 850, 500, "#4a5268", flip=-1, hc="#2a221e", hair="shaggy", beard="#2a221e", ragged=True, long=True, arm=(100, -260))
    b += professor(1480, 800, h=360, flip=-1, mood="closed")
    return b


def s_autumn_path():
    b = vgrad(0, 0, W, 620, "#5a6070", "#8a8a8c", "#b0a48c") + clouds(501, 20, 0, 300, cols=("#6a6e7a", "#8a8c94", "#565a68"), k=1.0)
    b += path("M780 620 C900 420 1100 330 1300 320 C1450 320 1540 370 1600 380 L1600 640 Z", "#6a5e3e") + chapel(1290, 340, .7, "#8a8274", "#4a3632") + cross(1130, 366, .6, -12)
    b += rect(0, 610, W, 290, "#6e603e") + path("M260 900 C500 760 800 720 860 610 L950 612 C920 740 700 800 640 900 Z", "#8a7450")
    for x, y, s in ((180, 700, 1.0), (1150, 760, 1.2), (1440, 690, .8)):
        b += birch(x, y, s, x, ("#b9802a", "#d8a83a", "#9a5a22"))
    r = R(502)
    b += "".join(ell(r.uniform(0, W), r.uniform(100, 890), 10, 5, r.choice(("#d8a83a", "#b9702a"))) for _ in range(150))
    b += shadow(640, 830) + vasya(640, 830, h=380, stoop=40, arm=(60, -170), mood="stern")
    b += "".join(line((x := r.uniform(0, W + 200)), (y := r.uniform(0, 870)), x - 22, y + 48, "#dce4ec", 2, op(".3")) for _ in range(280))
    return b


def s_gossip():
    b = day_sky(511, cols=("#8a9ab4", "#c8ccc4", "#e4d8b8"))
    for k in range(10):
        b += crown(40 + k * 170, 420 + (k % 2) * 40, 140, 170, ("#8a7a2e", "#a8903a", "#6a6a2e"), 520 + k, 60)
    b += rect(0, 560, W, 340, "#7a7a40") + path("M300 900 L700 560 L900 560 L1300 900 Z", "#b09a74") + tufts(531, 590, 890, 150, ("#9a9a52", "#5a5a2e"))
    b += shadow(640, 850, 100) + father(640, 850, 560, arm=(180, -330))
    b += shadow(940, 850, 90) + janusz(940, 850, 450, flip=-1, stoop=60, mood="sad", arm=(70, -240)) + ell(880, 626, 40, 14, "#343842")
    b += crown(1430, 800, 200, 130, ("#56662e", "#6a7a38"), 532, 110) + vasya(1400, 850, h=260, flip=-1, mood="sad")
    return b


def s_candle():
    b = vault(541, light=False)
    b += rect(0, 0, W, 900, "#0c0a14", e=op(.25)) + rect(740, 690, 200, 24, "#6b4a32", 6) + line(766, 712, 752, 840, "#3f2e22", 16) + line(914, 712, 928, 840, "#3f2e22", 16)
    b += rect(826, 624, 22, 68, "#efe6d2") + ell(837, 604, 10, 22, "#ffd860") + glow(837, 610, 480, "#ffc060", .75)
    b += shadow(1130, 830, 130) + rect(1070, 740, 160, 70, "#4e4038", 10) + tyburtsy(1140, 744, f=sit, h=520, flip=-1, mood="sad", arm=(230, -200))
    b += shadow(530, 840) + vasya(510, 800, f=sit, h=420, mood="calm", arm=(140, -100))
    b += ell(1420, 720, 130, 34, "#8a7a60") + marusia(1400, 710, f=sit, h=240, flip=-1, mood="closed", arm=(50, -40))
    return b


# ---------------------------------------------------------------- Part IX
def sickbed(seed, mood):
    b = vault(seed)
    b += rect(470, 700, 620, 60, "#5a4432", 8) + line(500, 756, 500, 830, "#3f2e22", 18) + line(1060, 756, 1060, 830, "#3f2e22", 18) + ell(580, 680, 92, 40, "#d9d2c0")
    b += g(face(0, 0, 58, "girl", "#e3c47a", mood=mood), 640, 640) + path("M680 650 C800 610 1010 640 1090 710 L660 716 C640 700 650 670 680 650 Z", "#6a6a82")
    return b


def s_fever():
    b = sickbed(551, "closed") + circ(662, 658, 16, "#d86a5a", op(".75")) + doll(830, 652, 1.5, -20) + limb([(700, 672), (770, 694), (826, 660)], "#a9a08c", 26) + circ(830, 656, 15, SKIN)
    b += shadow(1210, 830) + vasya(1220, 830, h=390, flip=-1, stoop=40, mood="sad", arm=(120, -230))
    b += shadow(300, 830) + valek(300, 830, h=390, mood="sad", arm=(70, -190))
    b += shadow(1450, 830, 100) + tyburtsy(1450, 790, f=sit, h=440, flip=-1, mood="sad", stoop=40, arm=(100, -80))
    return b


def s_nanny():
    b = interior_wall(561, "#a89474") + window(130, 110, 260, 340, "#8a96a8") + rect(1220, 190, 280, 490, "#6b4a32", 8) + rect(1244, 214, 232, 466, "#8a6444")
    b += rect(520, 610, 300, 24, "#7a5232", 6) + rect(540, 634, 260, 120, "#5e3e28")
    b += shadow(940, 840, 100) + woman(940, 840, 500, "#4a4a5a", "#e8e2d4", flip=-1, mood="stern", arm=(200, -330))
    b += shadow(660, 840) + sonya(660, 840, h=270, mood="sad", arm=(30, -190), arm2=(10, -180))
    b += shadow(330, 840) + vasya(330, 840, h=350, mood="sad", arm=(40, -140))
    return b


def s_anger():
    b = vgrad(0, 0, W, 680, "#2c3836", "#222c2c") + window(1150, 120, 260, 360, "#8a94a4") + "".join(line((x := 1160 + (k * 37) % 240), 130 + (k * 53) % 300, x - 6, 160 + (k * 53) % 300, "#e4edf2", 2, op(".6")) for k in range(40))
    b += rect(60, 90, 300, 600, "#4a3022", 6) + "".join(rect(82 + i * 30, 120 + row * 140, 25, 108, ("#7a3a32", "#35556a", "#8a7440", "#4a5a3a")[(i + row) % 4]) for row in range(4) for i in range(8))
    b += rect(0, 680, W, 220, "#4c3022") + "".join(line(0, y, W, y, "#3c261a", 4) for y in (716, 776, 852))
    b += rect(400, 600, 230, 28, "#7a5232", 6) + rect(418, 626, 194, 150, "#5e3e28") + lamp(512, 560, 1.1)
    b += shadow(830, 840, 110) + father(830, 840, 590, stoop=30, arm=(196, -372))
    b += shadow(1060, 840) + vasya(1060, 840, h=350, flip=-1, mood="stern", arm=(30, -150), arm2=(-40, -150))
    return b


def s_reconcile():
    b = vgrad(0, 0, W, 680, "#4a5a52", "#35443e") + window(1080, 100, 320, 400, "#d4dccc") + beam(1080, 1400, 480, 1000, 860, .14)
    b += rect(0, 680, W, 220, "#5c3c2a") + "".join(line(0, y, W, y, "#4a2f20", 4) for y in (716, 776, 852))
    b += rect(560, 640, 250, 40, "#6a2e2a", 8) + rect(540, 450, 50, 340, "#5e3e28", 8) + line(790, 676, 790, 830, "#3f2e22", 20)
    b += sit(650, 646, 500, "#242432", legs="#1c1c26", hc="#3f322a", beard="#3f322a", mood="sad", arm=(236, -110))
    b += shadow(960, 840) + vasya(960, 840, h=360, flip=-1, mood="smile", arm=(80, -200))
    b += doll(250, 640, 1.4, 0) + rect(150, 640, 200, 22, "#7a5232", 6) + line(170, 660, 170, 830, "#3f2e22", 14) + line(330, 660, 330, 830, "#3f2e22", 14)
    return b


def s_farewell():
    b = vault(571)
    b += rect(0, 0, W, 900, "#10101c", e=op(.22))
    b += rect(520, 690, 560, 50, "#5a4432", 8) + line(550, 736, 550, 830, "#3f2e22", 18) + line(1050, 736, 1050, 830, "#3f2e22", 18) + ell(610, 672, 80, 34, "#d9d2c0")
    b += g(face(0, 0, 50, "girl", "#e3c47a", mood="closed"), 660, 638) + path("M700 646 C820 610 980 630 1070 690 L690 694 C670 680 675 660 700 646 Z", "#e8e2d4")
    b += flowers(572, 720, 1040, 646, 672, 22, ("#f4f0e4", "#e8c14a", "#9a7ac0"))
    b += rect(430, 620, 16, 90, "#efe6d2") + ell(438, 600, 8, 18, "#ffd860") + glow(438, 600, 300, "#ffc870", .7)
    b += shadow(280, 840) + vasya(280, 840, h=380, stoop=30, mood="sad", arm=(70, -190))
    b += shadow(1230, 840) + tyburtsy(1230, 840, h=520, flip=-1, stoop=60, mood="sad", arm=(90, -250))
    b += shadow(1450, 830) + professor(1450, 830, h=380, flip=-1, mood="closed")
    return b


def s_clerk():
    b = interior_wall(581, "#77705e") + window(1120, 130, 250, 330, "#2c3664") + circ(1300, 210, 28, "#f4ecd0")
    b += rect(80, 130, 260, 550, "#4a3022", 6) + "".join(rect(100 + i * 36, 160 + row * 130, 30, 96, ("#8a7a5a", "#6a5a44", "#9a8a68")[(i + row) % 3]) for row in range(4) for i in range(6))
    # Lavrovsky in his better days, a clerk bent over his papers
    b += sit(640, 700, 480, "#34503e", legs="#2e2e36", hc="#6f4a2a", mood="sad", stoop=60, arm=(250, -100))
    b += rect(690, 610, 500, 36, "#7a5232", 6) + rect(718, 644, 440, 170, "#5e3e28") + rect(800, 588, 130, 22, "#efe6d2") + rect(950, 594, 100, 16, "#dcd0b4")
    b += rect(1090, 540, 18, 70, "#efe6d2") + ell(1099, 522, 9, 18, "#ffd860") + glow(1099, 530, 330, "#ffc870", .7) + line(880, 586, 930, 500, "#efe6d2", 6)
    return b


def s_apples():
    b = vgrad(0, 0, W, 660, "#8c8270", "#b3a68c") + stone_wall(591, 0, 0, W, 660, "#8f8676", ("#a59a86", "#9a907e", "#aea38e"))
    b += window(690, 90, 220, 300, "#f0d8a0") + beam(690, 910, 560, 1120, 830, .2) + rect(0, 656, W, 244, "#7d6e5a") + "".join(line(0, y, W, y, "#655845", 4) for y in (690, 744, 818))
    b += shadow(470, 840) + vasya(470, 800, f=sit, h=430, mood="smile", arm=(200, -140))
    b += circ(664, 650, 24, "#c8423a") + line(664, 626, 670, 614, "#5a3a20", 4)
    b += shadow(1130, 840) + valek(1140, 800, f=sit, h=440, flip=-1, mood="calm", arm=(150, -120))
    b += marusia(860, 790, f=sit, h=300, mood="smile", arm=(60, -110)) + circ(930, 700, 20, "#c8423a") + shadow(860, 840, 90)
    return b


def s_tears():
    b = vgrad(0, 0, W, 680, "#222c2e", "#182022") + window(1180, 120, 250, 340, "#6a7488") + rect(0, 680, W, 220, "#3e271c")
    b += glow(420, 520, 420, "#ffcf80", .4)
    # the boy close by, the heavy hand on his shoulder
    b += path("M520 900 C520 680 620 590 760 590 C900 590 1000 680 1000 900 Z", "#3f6390") + g(face(0, 0, 160, "short", "#9a6a38", mood="stern"), 760, 450)
    b += ell(848, 462, 10, 16, "#bfe0f0") + ell(856, 512, 8, 13, "#bfe0f0")
    b += limb([(1500, 330), (1150, 560), (920, 640)], "#242432", 120) + ell(900, 646, 80, 46, SKIN) + "".join(limb([(880, 630 + k * 24), (820, 650 + k * 26)], SKIN, 20) for k in range(3))
    return b


PICTURES = {"2h_clerk": s_clerk, "4c_apples": s_apples, "9g_tears": s_tears, "1b_town": s_town, "1c_storm": s_storm, "1d_count": s_count, "1e_hill_chapel": s_hill_chapel, "1f_refuge": s_refuge,
            "1g_expulsion": s_expulsion, "1h_janusz": s_janusz, "2c_night_rain": s_night_rain, "2d_lavrovsky": s_lavrovsky,
            "2e_general": s_general, "2f_windows": s_windows, "2g_children": s_town_children, "3b_mother": s_mother, "3c_sister": s_sister,
            "3d_boys": s_boys, "4b_belt": s_belt, "4d_sunset": s_sunset, "5b_marusia": s_marusia, "5c_grey_stone": s_grey_stone,
            "5d_friends": s_friends, "5e_court": s_court, "6a_market": s_market, "6b_tomb": s_tomb, "6c_confession": s_confession,
            "7a_blind_man": s_blind_man, "7b_judges": s_judges, "7c_cooking": s_cooking, "7d_alley": s_alley, "8b_company": s_company,
            "8c_path": s_autumn_path, "8d_gossip": s_gossip, "8e_candle": s_candle, "9b_fever": s_fever, "9c_nanny": s_nanny,
            "9d_anger": s_anger, "9e_reconcile": s_reconcile, "9f_farewell": s_farewell}

if __name__ == "__main__":
    for name, f in PICTURES.items():
        gb._ids[0] = 0
        open(f"art/{name}.svg", "w", encoding="utf-8").write(svg(f()))
    print(len(PICTURES), "extra pictures")

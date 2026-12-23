#!/usr/bin/env python3
"""The Frigate Pallada, block 9 (IV.56-103: Dr Wederhead, the club, the departure, the essay on the Cape Colony): the pictures with people (the no-people ones are in art_9h.py)."""
from fp_common import *

try:
    import art_9h as H9
except ImportError:
    H9 = None


def _h(name):
    f = getattr(H9, name, None)
    if f is None:
        def f():
            raise NotImplementedError(name)
    return f


# ---------------------------------------------------------------- helpers
def b9_gable_house(x, y, s=1.0, wall_="#f6f0e0", thatch="#9a8458", shutters="#3f5f4a"):
    """Cape-Dutch homestead, front view: long white wall, thatch, curved central gable; (x,y)=ground, middle."""
    b = rect(-230, -112, 460, 112, wall_) + rect(-230, -112, 460, 112, "#000", 0, op(.04))
    b += path("M-250 -108 L-196 -176 L196 -176 L250 -108 Z", thatch) + path("M-250 -108 L250 -108", "none", "#6a5a38", 5)
    b += path("M-64 -112 L-64 -196 Q-64 -226 -34 -226 Q-18 -250 0 -236 Q18 -250 34 -226 Q64 -226 64 -196 L64 -112 Z", wall_)
    b += path("M-64 -112 L-64 -196 Q-64 -226 -34 -226", "none", "#d8cdb2", 4) + rect(-14, -196, 28, 36, "#3a3a44") + rect(-18, -160, 36, 6, "#d8cdb2")
    for dx in (-190, -130, 100, 160):
        b += rect(dx, -92, 34, 52, "#3a3a44") + rect(dx - 16, -92, 14, 52, shutters) + rect(dx + 36, -92, 14, 52, shutters) + line(dx + 17, -92, dx + 17, -40, wall_, 3)
    b += rect(-22, -84, 44, 84, "#5a4a30") + rect(-14, -76, 28, 30, "#7a6240")
    return g(b, x, y, s)


def b9_oak(x, base, h, seed=1):
    return tree(x, base, h, trunk="#3a2a1c", leaf=("#3a5a30", "#486a38", "#2f4a28"), seed=seed)


def b9_mountains(y, cols, seed, amp=60):
    b = ""
    for i, c in enumerate(cols):
        b += hill(y - i * 40, c, seed + i, amp)
    return b


def b9_ox(x, y, s=1.0, flip=1, col="#7a4a2c", spot="#e8dcc4"):
    b = ""
    for a in (-60, -34, 44, 66):
        b += path(f"M{a} -70 L{a+4} -34 L{a} 0", "none", col, 15) + ell(a, 0, 11, 5, INK)
    b += ell(0, -86, 82, 40, col) + ell(-6, -82, 40, 24, spot, op(.9)) + ell(52, -118, 36, 22, col)
    b += path("M80 -106 Q112 -104 124 -82 Q126 -64 108 -64 Q90 -66 76 -78 Z", col) + path("M92 -108 Q110 -148 140 -140", "none", "#e8dcc4", 8) + path("M82 -110 Q82 -150 56 -150", "none", "#e8dcc4", 8)
    b += circ(100, -90, 3.5, INK) + path("M-80 -96 Q-110 -80 -100 -40", "none", INK, 6)
    return g(b, x, y, s, flip)


def b9_wagon(x, y, s=1.0, flip=1, canvas="#efe6d0", wood="#6a4a2a"):
    """Boer ox-wagon: canvas tilt, big wheels, long pole to the right."""
    b = ""
    b += path("M-150 -108 L150 -108 L160 -84 L-160 -84 Z", wood)
    b += path("M-140 -108 Q-148 -210 -40 -226 Q80 -230 146 -170 L150 -108 Z", canvas) + path("M-140 -108 Q-148 -210 -40 -226", "none", "#bfae88", 4)
    for xx in (-90, -30, 30, 90):
        b += path(f"M{xx} -108 Q{xx-6} -190 {xx+10} -222", "none", "#bfae88", 3, op(.7))
    b += path("M-140 -108 L-148 -170", "none", "#4a3a22", 4)
    b += line(150, -96, 340, -72, wood, 9)
    for wx, r in ((-82, 56), (88, 46)):
        b += circ(wx, -r + 6, r, "none", f'stroke="{wood}" stroke-width="9"') + circ(wx, -r + 6, 9, wood)
        for k in range(8):
            a = math.radians(k * 45)
            b += line(wx, -r + 6, wx + math.cos(a) * r, -r + 6 + math.sin(a) * r, wood, 5)
    return g(b, x, y, s, flip)


def b9_coach(x, y, s=1.0, flip=1, body="#3a4a6a", wheel="#c8a040"):
    """Cape stage-coach, facing right: box with windows, roof rack with luggage, a driver's box."""
    b = ""
    b += path("M-150 -90 L-150 -230 Q-150 -250 -128 -250 L90 -250 Q114 -250 120 -228 L130 -90 Z", body) + rect(-150, -150, 280, 14, "#e8d8a0", 0, op(.5))
    for wx in (-120, -30, 60):
        b += rect(wx, -226, 70, 62, "#9fb4c8", 5) + rect(wx, -226, 70, 62, "none", 0, 'stroke="#1c2230" stroke-width="5"')
    b += rect(-170, -262, 330, 12, "#2a2a30") + rect(-130, -300, 100, 40, "#6a4a2a", 4) + rect(-10, -290, 80, 30, "#7a5a38", 4) + line(-130, -270, 70, -270, "#2a2a30", 3)
    b += rect(120, -190, 70, 14, "#3a2a1c") + rect(150, -176, 40, 90, body)
    b += line(120, -100, 260, -72, "#4a3220", 8)
    for wx, r in ((-100, 58), (80, 46)):
        b += circ(wx, -r + 6, r, "none", f'stroke="{wheel}" stroke-width="9"') + circ(wx, -r + 6, 8, wheel)
        for k in range(8):
            a = math.radians(k * 45)
            b += line(wx, -r + 6, wx + math.cos(a) * r, -r + 6 + math.sin(a) * r, wheel, 4)
    return g(b, x, y, s, flip)


def b9_xhosa(x, y, s=1.0, flip=1, cloak="#a8683a", **k):
    """A Xhosa man (traders, at the fair): dark skin, a leather cloak, beads, a headband; dignified."""
    b = tint(man(0, 0, 1.0, 1, **{**dict(coat=cloak, trousers="#5a3822", hair="#100c08", style="short", wide=.95, shirt="#d8b878"), **k}), "#6a4028", "#58321e")
    b += path("M-20 -258 Q8 -236 34 -258", "none", "#e8d8a0", 5) + rect(-24, -318, 56, 8, "#c8452c", 3)
    return g(b, x, y, s, flip)


def b9_warrior(x, y, s=1.0, flip=1, col="#14121c"):
    """Silhouette of a Xhosa warrior with spear and oval shield."""
    b = path("M-12 -130 L-22 0", "none", col, 18) + path("M12 -130 L26 0", "none", col, 18)
    b += ell(0, -190, 26, 66, col) + circ(6, -276, 20, col) + path("M-14 -274 Q6 -310 26 -276", "none", col, 6)
    b += path("M26 -230 L86 -300", "none", col, 8) + line(100, -330, 108, -20, col, 5) + path("M96 -330 L110 -372 L118 -326 Z", col)
    b += ell(-38, -196, 20, 62, col) + line(-52, -250, -52, -140, "#3a3040", 3, op(.7))
    return g(b, x, y, s, flip)


def b9_bottle(x, y, s=1.0, col="#2e4a2a"):
    return g(path("M-12 0 L-12 -64 Q-12 -80 -5 -92 L-5 -120 L5 -120 L5 -92 Q12 -80 12 -64 L12 0 Z", col) + rect(-12, -44, 24, 24, "#e8d8a0"), x, y, s)


def b9_steam(x, y):
    return path(f"M{x} {y} q-12 -22 0 -40 q12 -20 0 -40", "none", "#fff", 5, op(.5))


def b9_hotel_front(wall_="#f1e8d2"):
    b = rect(0, 230, 760, 470, wall_) + rect(0, 230, 760, 470, "#000", 0, op(.04)) + path("M-20 238 L400 150 L780 238 Z", "#6a4a3a")
    for i, wx in enumerate((60, 190, 480, 610)):
        b += rect(wx, 330, 90, 130, "#3a3a48") + rect(wx - 14, 330, 14, 130, "#3f5f4a") + rect(wx + 90, 330, 14, 130, "#3f5f4a") + line(wx + 45, 330, wx + 45, 460, wall_, 4)
        b += rect(wx, 330, 90, 130, "#ffc873", 0, op(.5 if i % 2 == 0 else 0))
    b += rect(320, 380, 120, 320, "#5a3a24") + rect(300, 700, 160, 20, "#b8aa8a") + rect(280, 720, 200, 18, "#a89a7a")
    return b


# ================================================================ 901
def b9_vandyk_at_hotel():
    b = vgrad(0, 0, W, 560, "#4a5f8a", "#e8a070", "#f6d49a") + b9_mountains(430, ("#6a6a8a", "#5a5a78"), 3, 40)
    b += rect(0, 560, W, 340, "#b8a47e") + path("M0 620 L1600 600 L1600 900 L0 900 Z", "#a89870")
    b += b9_hotel_front() + glow(500, 420, 260, "#ffc873", .25)
    b += b9_oak(1450, 640, 440, 5) + b9_oak(1180, 610, 300, 9)
    # Vandyk with the very long whip, bowing with a permanent smile; Goncharov and Posyet listening
    wh = path("M1030 690 C1160 770 1230 640 1330 760 C1390 830 1440 790 1500 850", "none", "#2a1c10", 5) + path("M1030 690 L1060 640", "none", "#5a3a20", 8)
    b += wh + vandyk(1000, 830, 1.2, 1, arm=[(20, 60), (60, 90)], coat="#6f8fb0")
    b += goncharov(620, 840, 1.2, 1, kind="blue", arm=[(14, 60), (30, 100)]) + posyet(420, 820, 1.1, 1)
    b += lantern(760, 560, .6)
    return b


# ================================================================ 902
def b9_dinner_doctor():
    b = wall("#d6c4a0", "#c8b38c", floor="#5a3a28", fy=620)
    b += window(1180, 130, 280, 300, sky=("#4a5a80", "#d89a70"), rain=False, curtain="#6a2a34", garden=False)
    b += piano(230, 640, .95) + frame(440, 140, 200, 150, "#5a6a58")
    seatc = "#6a4a30"
    # the doctor at the head of the table (a pale, sober, quiet foreigner), his sickly wife, the officers
    b += englishman(560, 660, 1.0, 1, hat=False, coat="#2a2a32", hair="#7a6048", beard=None, sit=True, seat=seatc, arm=[(30, 50), (70, 50)])
    b += woman(740, 660, 1.0, -1, dress="#8a8aa0", hair="#8a6a4a", sit=True, seat=seatc, style="bun", tilt=-6, arm=[(20, 50), (40, 70)])
    b += goncharov(940, 660, 1.0, -1, kind="blue", sit=True, seat=seatc, arm=[(30, 50), (60, 60)])
    b += posyet(1130, 660, 1.0, -1, sit=True, seat=seatc) + baron(1300, 660, 1.0, -1, sit=True, seat=seatc)
    b += path("M360 560 L1460 560 L1500 740 L320 740 Z", "#f1ead8") + path("M360 560 L1460 560", "none", "#cfc4a8", 4)
    for x in (520, 780, 1000, 1200):
        b += plate(x, 572, "#a8603a", .9)
    b += b9_bottle(670, 568, .8, "#3a2a1a") + b9_bottle(1080, 568, .8, "#2e4a2a")
    for x in (610, 900, 1260):
        b += g(path("M-12 0 L-14 -50 Q0 -58 14 -50 L12 0 Z", "#cfd8e0", e=op(.8)) + rect(-2, 0, 4, 22, "#d8d8e0") + ell(0, 22, 16, 4, "#d8d8e0"), x, 556, .9)
    b += g(candle(0, 0, 1.0), 880, 560)
    return b


# ================================================================ 904
def b9_club_billiards():
    b = wall("#3a4a3c", "#34423a", floor="#4a3220", fy=640)
    b += frame(150, 130, 230, 170, "#4a5a50") + frame(1250, 140, 210, 160, "#4a5a50") + window(660, 150, 220, 230, sky=("#2a3250", "#6a7aa0"), rain=False, curtain="#6e2a34", garden=False)
    # the billiard table with a green cloth and a lamp above
    b += path("M300 640 L1300 640 L1360 760 L240 760 Z", "#5a3a22") + path("M330 646 L1270 646 L1320 744 L282 744 Z", "#2e7a48") + path("M330 646 L1270 646", "none", "#8a5a30", 8)
    b += "".join(rect(x, 758, 22, 100, "#3a2414") for x in (270, 1308)) + circ(700, 696, 11, "#f4efe0") + circ(790, 702, 11, "#c8302a") + circ(880, 690, 11, "#e8d060")
    b += line(560, 0, 560, 130, "#2a1a14", 3) + line(1040, 0, 1040, 130, "#2a1a14", 3)
    b += path("M470 130 L650 130 L620 70 L500 70 Z", "#2e5a3a") + path("M950 130 L1130 130 L1100 70 L980 70 Z", "#2e5a3a") + glow(560, 210, 380, "#ffc873", .35) + glow(1040, 210, 380, "#ffc873", .35)
    # the players in waistcoats and shirt-sleeves, the man in the red jacket in the middle, the onlookers
    cue = lambda x1, y1, x2, y2: line(x1, y1, x2, y2, "#c8a060", 6)
    b += man(430, 840, 1.05, 1, coat="#a8946a", trousers="#3a3a48", hair="#5a3c26", moust="#5a3c26", arm=[(10, 70), (60, 90)], arm2=[(40, 40), (110, 80)])
    b += cue(380, 770, 760, 700)
    b += man(780, 790, 1.05, -1, coat="#b83a2c", trousers="#2a3a8a", hair="#9a9a9a", shirt="#b83a2c", arm=[(40, 20), (110, 50)], arm2=[(20, 40), (90, 20)])
    b += cue(840, 690, 980, 770)
    b += man(1180, 830, 1.05, -1, coat="#7a6a58", trousers="#3a3a48", hair="#3a2a1c", beard=("#3a2a1c", 24), arm=[(20, 60), (50, 90)])
    b += englishman(1300, 860, 1.05, -1, hat=False, coat="#2a2a32", hair="#8a7a60", beard=None, arm=[(10, 60), (20, 100)])
    b += goncharov(190, 870, 1.15, 1, kind="blue", arm=[(20, 60), (30, 100)]) + posyet(1480, 870, 1.15, -1, arm=[(14, 60), (30, 100)])
    return b


# ================================================================ 905
def b9_night_room():
    b = rect(0, 0, W, 660, "#4a3a2c") + "".join(rect(0, y, W, 6, "#3a2a1e", 0, op(.7)) for y in range(60, 660, 80)) + vgrad(0, 660, W, 240, "#3a2616", "#150c08")
    b += rect(0, 650, W, 12, "#251710") + window(1220, 130, 240, 300, sky=("#0b1030", "#2a3a6a"), rain=False, curtain="#4a2a30", garden=False)
    # the bed with sleeping young Zelyony under a blanket
    b += rect(130, 560, 520, 120, "#6a4a30", 8) + rect(110, 500, 40, 220, "#5a3a24") + rect(130, 548, 520, 56, "#e8e0cc", 14)
    b += path("M170 560 Q300 470 460 540 L640 560 L640 650 L170 650 Z", "#6f8f58") + head(216, 536, "#8a6a40", "short", None, "#8a6a40", 70)
    b += g(path("M0 0 q10 -20 0 -40 M16 -10 q10 -20 0 -40", "none", "#c8d8f0", 5, op(.5)), 220, 450)
    # the naturalist with slugs, crabs and beetles under the lamp; Goncharov, bored in the corner
    b += table(900, 640, 520, 190, "#6a4a30") + lamp(780, 636, .9, "#e0a050")
    for x, c in ((960, "#c8d4c0"), (1050, "#d0b890"), (1130, "#b8a890")):
        b += rect(x, 596, 52, 44, c, 6, op(.75))
    b += ell(900, 630, 40, 8, "#8a6a58") + path("M830 628 q12 -22 36 -4", "none", "#8a5a48", 6)
    b += man(1020, 860, 1.05, -1, coat="#5a5a48", trousers="#2a2a30", hair="#9a8a6a", beard=("#9a8a6a", 22), sit=True, seat="#6a4a30", tilt=8, arm=[(40, 60), (80, 70)])
    b += goncharov(540, 880, 1.15, 1, kind="blue", sit=True, seat="#6a4a30", arm=[(30, 40), (50, 20)], tilt=10)
    return b


# ================================================================ 906
def b9_tea_hostesses():
    b = wall("#d8c8a8", "#cdb890", floor="#5a3a28", fy=620)
    b += window(100, 130, 260, 300, sky=("#3a4a70", "#8a7a90"), rain=False, curtain="#a8483a", garden=False) + frame(1250, 150, 210, 150, "#5a6a58")
    seatc = "#6a4a30"
    b += table(800, 560, 760, 190, "#e9e2d0")
    # old Mrs Welch pouring tea, Caroline beside her, Posyet and the baron fighting yawns
    b += woman(470, 700, 1.05, 1, dress="#3a3a4a", hair="#bfbfbf", sit=True, seat=seatc, style="bun", arm=[(30, 40), (60, 50)])
    b += woman(640, 700, 1.0, 1, dress="#6a8aa8", hair="#9a6a40", sit=True, seat=seatc, style="bun", arm=[(20, 50), (40, 60)])
    b += posyet(1010, 700, 1.05, -1, sit=True, seat=seatc, arm=[(30, 40), (60, 30)], tilt=-6) + baron(1190, 700, 1.05, -1, sit=True, seat=seatc, tilt=8, arm=[(20, 40), (40, 10)])
    b += circ(1180, 466, 11, "#4a2a20", op(.9))
    b += path("M360 560 L1240 560 L1280 740 L320 740 Z", "#f1ead8") + path("M360 560 L1240 560", "none", "#cfc4a8", 4)
    b += samovar(800, 565, .9) + b9_steam(795, 400)
    for x in (560, 700, 960, 1100):
        b += cup(x, 574, 1.0)
    b += plate(860, 590, "#d8b070", .8)
    b += g(lamp(0, 0, .7, "#c8603c"), 1230, 560)
    return b


# ================================================================ 907
def b9_carriages_leave():
    b = sky_day("#8a9aa8", "#cfd8d8", 520) + b9_mountains(430, ("#7a8a86", "#6a7a78"), 8, 40) + rain(11, 220, .35)
    b += rect(0, 520, W, 380, "#b49872") + path("M0 640 L1600 610 L1600 900 L0 900 Z", "#a48a64") + ell(900, 740, 220, 14, "#8aa0b0", op(.5)) + ell(300, 800, 160, 10, "#8aa0b0", op(.5))
    b += g(b9_hotel_front(), -60, 20, 1.0) if False else b9_hotel_front()
    # the second coach is farther away
    b += b9_coach(1160, 700, .7, 1) + "".join(horse(1300 + i * 75, 700, .3, 1, col=c) for i, c in enumerate(("#6a3c24", "#3a2a22", "#8a6040", "#2e2a2a")))
    # the near coach: four horses, Vandyk on the box
    b += b9_coach(900, 880, 1.0, 1, body="#355a4a") + "".join(horse(1050 + i * 135, 880, .5, 1, col=c) for i, c in enumerate(("#6a3c24", "#2e2a2a", "#8a6040", "#3a2a22")))
    b += tint(man(1010, 690, .78, 1, coat="#6f8fb0", trousers="#4a4036", hair="#1c1410", sit=True, arm=[(20, 50), (60, 70)])) + ell(1016, 690 - 282 * .78, 44, 8, "#5a4a38") + ell(1016, 690 - 298 * .78, 20, 12, "#4a3c2c")
    # on the porch: Mrs Welch, Caroline, the Malay Richard, the black servant, the half-blind Englishman
    b += woman(360, 800, 1.0, 1, dress="#3a3a4a", hair="#bfbfbf", arm2=[(-6, 50), (40, 30)]) + woman(470, 800, .98, 1, dress="#6a8aa8", hair="#9a6a40", arm=[(30, 40), (60, -20)])
    b += malay(160, 830, 1.0, 1) + tint(man(250, 840, .98, 1, coat="#3a4a6a", trousers="#2a2a34", hair="#100c08", style="short"), "#4a3020", "#3a2418") + englishman(40, 840, .98, 1, hat=False, coat="#6a5a48", hair="#bfbfbf", beard=None)
    b += goncharov(600, 870, 1.1, 1, kind="blue", arm=[(14, 60), (60, 40)]) + posyet(660, 880, 1.05, 1, arm=[(14, 60), (50, 40)])
    return b


# ================================================================ 911
def b9_warriors_ridge():
    b = vgrad(0, 0, W, 560, "#2a2450", "#c8584a", "#f6b060") + glow(1050, 480, 340, "#ffd890", .6) + circ(1050, 480, 74, "#ffe2a0")
    b += cloud(300, 220, 1.4, "#e89080", .5) + cloud(1300, 170, 1.2, "#e8a080", .45)
    b += hill(430, "#6a4a58", 7, 40) + hill(500, "#4a3446", 12, 36)
    b += b9_mountains(560, ("#3a2a3e",), 5, 30)
    b += path("M0 640 Q400 560 900 600 Q1300 630 1600 570 L1600 900 L0 900 Z", "#1c1620") + tufts(4, 640, 860, 40, "#2a2030")
    # a line of warriors on the ridge, small to large
    for x, y, sc, fl in ((260, 700, .85, 1), (520, 690, .8, 1), (760, 720, .9, -1), (1120, 700, .9, 1), (1380, 690, .8, -1)):
        b += b9_warrior(x, y, sc, fl)
    b += b9_warrior(900, 880, 1.25, 1)
    b += b9_warrior(1300, 900, 1.3, -1)
    return b


# ================================================================ 912
def b9_colony_workers():
    b = sky_day("#78aad8", "#f4ecd6", 480) + b9_mountains(400, ("#8aa0a8", "#6f8a8a"), 5, 40)
    b += b9_gable_house(560, 560, 1.15) + b9_oak(140, 600, 420, 3) + b9_oak(1480, 590, 380, 6)
    b += rect(0, 540, W, 360, "#c4a47a") + path("M0 640 Q700 590 1600 640 L1600 900 L0 900 Z", "#b89868") + tufts(2, 700, 880, 20, "#8a7a4a")
    b += rect(0, 590, W, 14, "#e8dcc4") + "".join(rect(x, 560, 8, 40, "#6a5a3a") for x in range(40, W, 140))
    # hired hands of the colony: a Hottentot coachman, a Malay with a basket, labourers with a sack and a spade, a Malay woman, a child
    b += hottentot(250, 830, 1.15, 1, arm=[(14, 50), (60, 20)], coat="#6f8fb0") + line(330, 760, 560, 840, "#2a1c10", 4) + path("M330 760 q60 -40 120 20", "none", "#2a1c10", 3)
    b += malay(560, 870, 1.15, -1, arm2=[(-10, 60), (10, 100)], arm=[(-20, 40), (-30, 20)]) + g(ell(0, 0, 44, 12, "#c8a85a") + path("M-40 0 Q0 -50 40 0 Z", "#d6b868"), 520, 640, 1.0) if False else ""
    b += malay(640, 880, 1.15, -1, arm=[(20, 60), (50, 70)]) + g(ell(0, 0, 44, 12, "#a8803a") + path("M-40 0 Q0 -56 40 0 Z", "#c89c48"), 760, 720, 1.0)
    b += tint(woman(900, 860, 1.1, 1, dress="#c8584a", hair="#2a1c14", style="bun", arm=[(20, 50), (40, 30)]), "#a8704a", "#8a5a3c") + path("M860 540 L920 540 L924 560 L858 560 Z", "#f0d878") if False else ""
    b += tint(woman(900, 860, 1.1, 1, dress="#c8584a", hair="#2a1c14", style="bun", arm=[(20, 50), (40, 30)]), "#a8704a", "#8a5a3c")
    b += hottentot(1120, 850, 1.1, -1, coat="#8a7a5a", arm=[(30, 60), (70, 100)], arm2=[(40, 40), (90, 70)]) + line(1030, 700, 1030, 860, "#5a4a30", 8) + path("M1010 862 L1056 862 L1048 836 L1018 836 Z", "#8a8a8a")
    b += hottentot(1330, 870, 1.15, -1, coat="#7a8a6a", arm=[(10, 70), (30, 100)]) + ell(1240, 800, 70, 40, "#d8c8a0") + ell(1240, 780, 50, 24, "#e8d8b0")
    b += child(1050, 830, 1.1, 1, col="#d8a84a", hair="#14100c") if False else ""
    b += tint(child(1480, 880, 1.2, -1, col="#4a8a6a", hair="#14100c"), "#b88a5a", "#9a7048")
    return b


# ================================================================ 915
def b9_ox_wagon():
    b = vgrad(0, 0, W, 560, "#5a82b0", "#f6d9a0", "#fbe8b8") + cloud(300, 150, 1.5) + cloud(1200, 230, 1.2, "#fff4e0", .7) + sun(1380, 470, 56)
    b += b9_mountains(470, ("#b89a6a", "#8a7a6a"), 12, 30) + path("M0 540 Q500 500 1000 530 Q1400 550 1600 520 L1600 900 L0 900 Z", "#c8a864")
    b += tufts(8, 560, 880, 60, "#8a7a3a") + path("M0 760 Q600 720 1200 800 Q1450 840 1600 800", "none", "#a88850", 40, op(.5))
    b += b9_oak(110, 620, 340, 4)
    # a team of oxen in two pairs, the long wagon behind them, Boers walking alongside
    b += b9_wagon(330, 800, 1.35, 1)
    for i, x in enumerate((1360, 1190, 1020, 850)):
        b += b9_ox(x, 800, .78, 1, col=("#7a4a2c", "#4a3a30", "#a07848", "#6a3c24")[i % 4])
    b += line(850, 706, 1440, 706, "#4a3220", 6) + line(1440, 706, 1500, 780, "#2a1c10", 3)
    b += hottentot(1500, 880, 1.1, -1, arm=[(14, 60), (60, 40)]) + line(1450, 780, 1300, 850, "#2a1c10", 3)
    b += dutch_farmer(660, 905, 1.15, 1, arm=[(14, 60), (60, 100)], arm2=[(40, 30), (70, 60)])
    b += woman(250, 640, .7, 1, dress="#4a4a6a", hair="#8a6a44", style="bun", sit=True)
    return b


# ================================================================ 916
def b9_homestead():
    b = sky_day("#6a9ad0", "#f1ead0", 500) + b9_mountains(400, ("#8aa0a8", "#6f8a7a"), 6, 40)
    b += rect(0, 500, W, 400, "#a8a860") + path("M0 560 Q800 520 1600 570 L1600 900 L0 900 Z", "#9aa05a") + tufts(3, 640, 880, 30, "#6a7a3a")
    b += b9_oak(160, 640, 480, 2) + b9_oak(1470, 620, 460, 7)
    b += b9_gable_house(800, 650, 1.55)
    b += rect(400, 640, 800, 14, "#d8cdb0") + rect(420, 654, 760, 80, "#cfc4a8", 0, op(.5))
    # the stoep: the stout farmer smoking a long pipe, his wife knitting, children playing, a dog
    seat = "#6a4a30"
    b += man(560, 770, 1.0, 1, coat="#5a4a3a", trousers="#6a5c48", hair="#8a6a44", beard=("#8a6a44", 28), wide=1.3, shirt="#e8dfc8", sit=True, seat=seat, arm=[(30, 50), (70, 40)]) + ell(568, 482, 58, 10, "#6a5a44") + ell(568, 466, 26, 16, "#5a4a38") + path("M650 536 q40 -10 80 4 l8 -14", "none", "#5a4a30", 6) + b9_steam(740, 520)
    b += woman(900, 770, 1.0, -1, dress="#4a4a6a", hair="#8a6a44", sit=True, seat=seat, style="bun", arm=[(30, 40), (60, 60)])
    b += child(1130, 890, 1.15, -1, col="#c8584a", hair="#d8b868") + child(1230, 900, 1.05, 1, col="#4a7a9a", hair="#9a6a30")
    b += ell(390, 890, 44, 16, "#8a6a40") + ell(430, 872, 24, 18, "#8a6a40") + ell(412, 856, 10, 8, "#8a6a40")
    b += goncharov(1380, 900, 1.15, -1, kind="white", arm=[(14, 60), (30, 100)])
    return b


# ================================================================ 917
def b9_huguenots_vines():
    b = vgrad(0, 0, W, 520, "#7aa6d4", "#f6ead0") + b9_mountains(400, ("#9aa8c0", "#7a8aa8"), 9, 50)
    b += path("M0 470 Q500 420 1000 450 Q1400 470 1600 430 L1600 900 L0 900 Z", "#b0603c")
    for i in range(9):
        yy = 520 + i * 45
        b += path(f"M-20 {yy} Q800 {yy-26+i*3} 1620 {yy+8}", "none", "#7a3e24", 4)
        for xx in range(40 + (i % 2) * 40, 1600, 90):
            b += path(f"M{xx} {yy+4+i*3} l0 -{18+i*4}", "none", "#4a3220", 3 + i * .3) + ell(xx, yy - 14 - i * 3, 9 + i, 6 + i * .5, "#6a9a3a")
    b += b9_gable_house(1330, 560, .55, wall_="#efe4cc") + b9_oak(1090, 560, 200, 5)
    suit = lambda c, h: dict(coat=c, trousers="#3a2a22", hair=h, style="short", shirt="#f4efe2", moust=h)
    hat = lambda x, y, s: ell(x + 8 * s, y - 322 * s, 56 * s, 9 * s, "#2a2018") + ell(x + 8 * s, y - 338 * s, 26 * s, 16 * s, "#2a2018")
    for x, y, sc, c, fl in ((330, 800, 1.1, "#4a3a5a", 1), (620, 740, .95, "#5a4a3a", -1), (1130, 770, 1.0, "#3a4a5a", 1)):
        b += man(x, y, sc, fl, **suit(c, "#4a3322"), arm=[(30, 70), (60, 110)], arm2=[(20, 70), (40, 112)]) + hat(x, y, sc)
        b += line(x + 70 * fl * sc, y - 30, x + 90 * fl * sc, y, "#5a4a30", 6)
    b += woman(480, 860, 1.1, 1, dress="#6a5a7a", hair="#6a4a30", arm=[(20, 60), (40, 100)]) + ell(486, 859 - 322 * 1.1, 32, 15, "#f4efe2")
    b += woman(920, 810, 1.0, -1, dress="#3a3a4a", hair="#9a9a9a", arm=[(20, 70), (30, 100)]) + ell(926, 810 - 322, 32, 15, "#f4efe2")
    b += child(780, 840, 1.0, 1, col="#d8584a", hair="#4a3322")
    b += g(rect(-60, -50, 120, 56, "#7a5a38", 6) + circ(-22, 6, 24, "#4a3220") + circ(34, 6, 24, "#4a3220") + "".join(ell(x, -52, 18, 8, "#8a1a3a") for x in (-30, 0, 30)), 1450, 880, 1.0)
    return b


# ================================================================ 918
def b9_great_trek():
    b = vgrad(0, 0, W, 600, "#2a2850", "#b8584a", "#f6a860") + glow(240, 480, 330, "#ffd890", .6) + circ(240, 470, 54, "#ffe2a0")
    b += "".join(path(f"M{x} 560 L{x+60} {y} L{x+110} 560 Z", "#3a2e48") for x, y in ((520, 330), (760, 290), (1000, 350), (1250, 300), (1440, 360)))
    b += "".join(path(f"M{x} 600 L{x+90} {y} L{x+190} 600 Z", "#2a2236") for x, y in ((380, 410), (860, 380), (1130, 420)))
    b += path("M0 520 Q300 470 560 520 L560 900 L0 900 Z", "#2a2030") if False else ""
    # the winding pass with the wagons in silhouette, then the near ridge
    b += path("M0 600 Q500 560 900 620 Q1300 660 1600 600 L1600 900 L0 900 Z", "#241c2c")
    b += path("M180 640 C400 600 640 680 860 640 S1250 600 1500 660", "none", "#4a3a44", 36, op(.8))
    for x, y, sc in ((60, 640, .5), (330, 668, .55), (610, 650, .6), (880, 626, .55)):
        b += b9_wagon(x, y, sc, 1, canvas="#2a2030", wood="#14101a") + b9_ox(x + 190 * sc, y, sc * .7, 1, col="#14101a", spot="#14101a") + b9_ox(x + 260 * sc, y, sc * .7, 1, col="#14101a", spot="#14101a")
    b += rect(0, 760, W, 140, "#150f1a") + tufts(6, 780, 880, 30, "#241c2c")
    b += tint(b9_warrior(0, 0, 1.0, 1, "#150f1a"), "#150f1a", "#150f1a") if False else ""
    # the near figures look back at the coast: a Boer with a long gun, his wife with a child, silhouettes against the glow
    dk = lambda t: tint(t, "#3a2a34", "#2e2028")
    b += dk(dutch_farmer(1200, 890, 1.35, -1, coat="#1a1420", trousers="#1a1420", shirt="#1a1420", arm=[(30, 40), (80, 30)], arm2=[(20, 70), (36, 112)]))
    b += dk(woman(1360, 900, 1.3, -1, dress="#1c1624", hair="#14101a", arm=[(30, 50), (50, 70)])) + dk(child(1470, 905, 1.2, -1, col="#1c1624", hair="#14101a"))
    b += line(1290, 700, 1300, 890, "#1a1420", 7)
    return b


# ================================================================ 919
def b9_trade_fair():
    b = sky_day("#78aad8", "#f6efd8", 480) + b9_mountains(420, ("#8aa08a", "#6f8a6f"), 4, 50)
    b += rect(0, 470, W, 430, "#b8a870") + path("M0 560 Q500 520 1000 550 Q1400 560 1600 540 L1600 900 L0 900 Z", "#b49a68")
    b += path("M0 600 Q500 570 1000 590 Q1400 590 1600 580 L1600 640 Q1000 660 500 640 L0 650 Z", "#6a98b8") + path("M0 612 Q500 590 1000 606", "none", "#cfe0ec", 4, op(.6))
    b += tufts(5, 700, 880, 40, "#8a7a3a") + b9_oak(1470, 650, 360, 8) + b9_oak(130, 650, 320, 3)
    # canvas booths of the English traders
    b += path("M1000 560 L1100 460 L1360 460 L1440 560 Z", "#efe6d0") + rect(1010, 560, 420, 70, "#c8b890") + path("M1030 560 L1110 470", "none", "#bfae88", 3)
    b += path("M200 600 L280 520 L470 520 L540 600 Z", "#efe6d0") + path("M250 600 L300 530", "none", "#bfae88", 3)
    # Xhosa traders with ivory tusks, ostrich plumes, hides
    tusk = lambda x, y, fl=1: g(path("M0 0 Q70 -100 150 -160 Q100 -80 40 20 Z", "#f1ead4") + path("M0 0 Q70 -100 150 -160", "none", "#d8cdb2", 3), x, y, 1.0, fl)
    b += b9_xhosa(430, 870, 1.15, 1, arm=[(30, 40), (80, 20)], arm2=[(10, 70), (30, 112)]) + tusk(480, 740) + tusk(504, 760)
    b += b9_xhosa(700, 890, 1.2, 1, cloak="#8a4a2a", arm=[(20, 50), (60, 70)])
    b += g(path("M0 0 q-24 -70 -6 -130 M0 0 q6 -80 30 -120 M0 0 q30 -60 60 -90", "none", "#f6f2e8", 14), 760, 720, 1.0)
    b += b9_xhosa(560, 840, 1.0, 1, cloak="#6a3a22", arm2=[(0, 50), (30, 60)]) + ell(640, 850, 80, 22, "#b8884a") + ell(640, 840, 60, 14, "#c89858")
    # the Englishmen (hats, frock coats) at the booths with cloth, tools, kegs, a gun
    b += englishman(1030, 850, 1.15, -1, hat=False, coat="#6a5a48", hair="#8a7a60", beard=None, arm=[(30, 50), (80, 40)], arm2=[(20, 70), (40, 112)]) + ell(1038, 850 - 322 * 1.15, 60, 10, "#d6c488") + ell(1038, 850 - 340 * 1.15, 27, 16, "#c8b274")
    b += englishman(1330, 870, 1.15, -1, hat=False, coat="#2a3a4a", hair="#3a2a1c", beard=None) + ell(1338, 870 - 322 * 1.15, 60, 10, "#d6c488") + ell(1338, 870 - 340 * 1.15, 27, 16, "#c8b274")
    b += "".join(g(rect(-28, -50, 56, 56, "#8a5a30", 8) + rect(-28, -34, 56, 6, "#4a2e18") + rect(-28, -14, 56, 6, "#4a2e18"), x, y, 1.0) for x, y in ((1180, 700), (1240, 706), (1210, 654)))
    b += b9_xhosa(250, 640, .55, 1) + b9_xhosa(330, 650, .5, 1, cloak="#8a4a2a")
    b += g(path("M0 0 l40 -26 l40 26 Z", "#c84a3a") + path("M0 0 l40 -20 l40 20 Z", "#3a5a8a", e=op(.8)), 1100, 640, 1.0)
    return b


SCENES_9 = [
    ("IV", 56, "901_vandyk_at_the_hotel", b9_vandyk_at_hotel),
    ("IV", 57, "902_dinner_with_the_doctor", b9_dinner_doctor),
    ("IV", 59, "903_indian_hunt_noon", _h("b9_indian_hunt_noon")),
    ("IV", 61, "904_club_billiard_room", b9_club_billiards),
    ("IV", 63, "905_night_room_naturalist", b9_night_room),
    ("IV", 64, "906_tea_with_the_hostesses", b9_tea_hostesses),
    ("IV", 65, "907_carriages_leave_the_hotel", b9_carriages_leave),
    ("IV", 66, "908_road_round_table_mountain", _h("b9_road_table_mountain")),
    ("IV", 68, "909_the_cape_colony_panorama", _h("b9_colony_panorama")),
    ("IV", 70, "910_burnt_veld_and_lonely_farm", _h("b9_burnt_veld")),
    ("IV", 71, "911_warriors_on_the_ridge", b9_warriors_ridge),
    ("IV", 75, "912_workers_of_the_colony", b9_colony_workers),
    ("IV", 78, "913_diaz_cape_of_storms", _h("b9_diaz_caravel")),
    ("IV", 80, "914_dutch_ship_and_first_fort", _h("b9_dutch_fort_1652")),
    ("IV", 82, "915_ox_wagon_on_the_plain", b9_ox_wagon),
    ("IV", 87, "916_dutch_homestead_stoep", b9_homestead),
    ("IV", 88, "917_huguenots_plant_vines", b9_huguenots_vines),
    ("IV", 93, "918_the_boers_trek", b9_great_trek),
    ("IV", 99, "919_the_fair_on_the_keiskamma", b9_trade_fair),
    ("IV", 101, "920_frontier_outpost_dusk", _h("b9_frontier_outpost")),
]

PART_ART_9 = {}

FIGURES_9 = [
    {"part": "IV", "after": 65, "art": "907_carriages_leave_the_hotel", "caption": "Two coaches with four horses each leave for the interior", "caption_ru": "Две кареты четвернями отправляются вглубь колонии"},
    {"part": "IV", "after": 85, "art": "915_ox_wagon_on_the_plain", "caption": "The Dutch farmers and their ox-wagon", "caption_ru": "Голландские фермеры и их волы с фурой"},
    {"part": "IV", "after": 91, "art": "917_huguenots_plant_vines", "caption": "The Huguenots bring the vine to the Cape", "caption_ru": "Французские эмигранты сажают виноград на Мысе"},
    {"part": "IV", "after": 97, "art": "918_the_boers_trek", "caption": "The Boers leave the colony for the interior", "caption_ru": "Буры уходят из колонии вглубь страны"},
]

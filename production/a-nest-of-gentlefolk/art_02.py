#!/usr/bin/env python3
"""art_02.py: pictures for block 02 (chapters VII-X) of A Nest of Gentlefolk."""
from artbase import *

# ------------------------------------------------------------------ small helpers


def hand_at(x, y, s, flip, a, sc=1.0, sh=-262):
    """screen position of a hand, arm a = [(dx,dy),(dx,dy)], figure scale s*sc, shoulder height sh."""
    return x + flip * s * sc * a[1][0], y + s * sc * (sh + a[1][1])


def door(x, y, w, h, col="#3a2418", inner="#120c0a", e=""):
    """y = floor."""
    return rect(x - 14, y - h - 14, w + 28, h + 14, col) + rect(x, y - h, w, h, inner)


def dog(x, y, s=1.0, flip=1, col="#e8e4dc", ear="#8a6a4a"):
    b = ell(0, -34, 40, 18, col) + path("M-34 -40 q-30 -10 -34 -34", "none", col, 8) + circ(46, -52, 15, col) + path("M56 -50 L84 -42 L58 -38 Z", col)
    b += path("M34 -64 q-6 22 4 30 q12 -6 8 -30 Z", ear) + circ(54, -56, 2.5, INK) + circ(86, -42, 3.5, INK)
    for a in (-26, -10, 20, 34):
        b += line(a, -24, a - 2, 0, col, 8)
    return g(b, x, y, s, flip)


def parrot(x, y, s=1.0):
    b = line(-70, -6, 70, -6, "#6a4a2a", 8) + line(0, -6, 0, 160, "#6a4a2a", 10) + ell(0, 160, 40, 8, "#6a4a2a")
    b += path("M-14 -12 C-34 -60 -24 -110 4 -118 C30 -110 30 -60 14 -12 Z", "#3a9a52") + path("M-6 -10 C-10 20 -16 36 -22 48 L-4 34 Z", "#c8402a") + circ(8, -124, 16, "#3a9a52")
    b += path("M20 -128 q22 4 12 24 q-8 -8 -12 -10 Z", "#e8c040") + circ(12, -128, 3, INK)
    return g(b, x, y, s)


def baby(x, y, s=1.0, flip=1, wrap="#efe9dc", arms=True):
    """swaddled infant seen from the side, (x,y) = bottom centre."""
    b = path("M-30 0 C-40 -30 -26 -62 4 -64 C34 -62 40 -26 30 0 Z", wrap) + circ(10, -78, 22, SKIN) + path("M-6 -86 C-4 -108 28 -108 30 -86 C20 -94 4 -92 -6 -86 Z", "#c8a070") + circ(18, -78, 2.5, INK)
    if arms:
        b += limb("M16 -48 L48 -66 L68 -78", SKIN, 10)
    return g(b, x, y, s, flip)


def glafira_h(x, y, s=1.0, flip=1, **k):
    """Glafira Petrovna with the hunchback."""
    dress = k.get("dress", "#1e1c22")
    hump = g(ell(-30, -262, 40, 36, dress) + ell(-22, -236, 34, 40, dress), x, y, s * .92, flip)
    return hump + glafira(x, y, s, flip, tilt=k.pop("tilt", -6), **k)


def anna(x, y, s=1.0, flip=1, **k):
    """Anna Pavlovna: meek, powdered hair, pale lilac silk, old-fashioned."""
    return woman(x, y, s * .94, flip, **{**dict(dress="#9a86a8", hair="#f2f0f2", style="bun", wide=1.1, collar="#ffffff"), **k})


def malanya(x, y, s=1.0, flip=1, **k):
    """Malanya (Sergeyevna): young, gentle, light kerchief, plain grey-rose dress."""
    return woman(x, y, s * .9, flip, **{**dict(dress="#a28a90", hair="#e6dfd0", style="scarf", wide=.86, collar="#ffffff"), **k})


def pyotr(x, y, s=1.0, flip=1, **k):
    return peter_andreich(x, y, s, flip, **k)


def ivan_young(x, y, s=1.0, flip=1, **k):
    return ivan_petrovich(x, y, s, flip, **{**dict(coat="#3e5c92", hair="#c8b890", trousers="#d6c8a0", wide=.9), **k})


def tassels(x, y, s=1.0, flip=1):
    return g(circ(-6, -34, 4, GOLD) + circ(34, -34, 4, GOLD) + line(-6, -34, -6, -22, GOLD, 2) + line(34, -34, 34, -22, GOLD, 2), x, y, s, flip)


def kneel(x, y, s=1.0, flip=1, coat="#44503f", trousers="#2a2a34", hair="#c8b890", bow=1.0):
    """a man on his knees bowing forward to the floor, feet behind (left)."""
    b = limb("M-86 -16 L8 -16", trousers, 28) + ell(-96, -14, 14, 10, INK) + limb("M8 -16 L-8 -100", trousers, 34)
    sx, sy = 70 * bow + 20, -50 - 30 * (1 - bow)
    b += limb(f"M-8 -108 L{sx} {sy}", coat, 52) + limb(f"M{sx-8} {sy-10} L{sx+50} -16 L{sx+86} -10", coat, 20) + circ(sx + 86, -10, 9, SKIN)
    b += head(sx + 34, sy + 10, hair, "short", tilt=60)
    return g(b, x, y, s, flip)


def paper(x, y, w=70, h=96, rot=0):
    return paper_sheet(x, y, w, h, rot)


def mound(x, y, w, h, col="#5a4430"):
    return path(f"M{x-w/2} {y} C{x-w*.3} {y-h} {x+w*.3} {y-h} {x+w/2} {y} Z", col)


def cross_grave(x, y, s=1.0, col="#6a5236"):
    return g(rect(-5, -90, 10, 90, col) + rect(-26, -72, 52, 9, col) + path("M-18 -98 L0 -118 L18 -98 Z", col), x, y, s)


def jar(x, y, col="#8a2a3a", s=1.0):
    return g(rect(-16, -34, 32, 34, col, 5) + rect(-18, -42, 36, 10, "#e8e0c8", 3) + ell(0, -34, 14, 4, "#c0405a"), x, y, s)


def bottle(x, y, col="#4a1a2a", s=1.0):
    return g(path("M-12 0 L-12 -60 L-6 -90 L-6 -118 L6 -118 L6 -90 L12 -60 L12 0 Z", col) + rect(-7, -124, 14, 8, "#8a6a3a"), x, y, s)


def glass(x, y, col="#7a1a30", s=1.0):
    return g(path("M-14 -40 L14 -40 L10 -14 L-10 -14 Z", "#e8eef4", e=op(.8)) + path("M-12 -34 L12 -34 L9 -16 L-9 -16 Z", col) + rect(-2, -14, 4, 12, "#e8eef4") + ell(0, 0, 11, 3, "#e8eef4"), x, y, s)


def icon_corner(x, y, s=1.0, lamp_col="#e0402a"):
    """icons on the wall and a small red lamp; (x, y) = top-left of the shelf."""
    b = rect(0, 0, 150, 12, "#5a3a22") + g(rect(-24, -110, 64, 92, GOLD, 4) + rect(-16, -102, 48, 76, "#6a3a22") + circ(8, -76, 14, "#e8c88a") + rect(52, -98, 56, 80, GOLD, 4) + rect(60, -90, 40, 64, "#2a4a5a") + circ(80, -66, 12, "#e8c88a"), 20, 0, 1)
    b += line(30, 12, 30, 44, "#6a5a3a", 3) + g(path("M-10 0 L10 0 L6 16 L-6 16 Z", "#b58a42") + path("M0 -14 C8 -4 4 0 0 0 C-4 0 -6 -4 0 -14 Z", lamp_col), 30, 54, 1)
    return glow(x + 30, y + 54, 150 * s, "#ff6a40", .4) + g(b, x, y, s)


def round_table_cards(x, y, s=1.0):
    b = ell(0, 0, 130, 26, "#2e5a3a") + rect(-8, 0, 16, 90, "#3a2418") + ell(0, 92, 56, 10, "#3a2418") + ell(0, -2, 118, 20, "#3a6a48")
    for dx, dy, r in ((-60, 0, -10), (-20, 4, 6), (30, -4, -4), (70, 2, 12)):
        b += g(rect(-12, -16, 24, 32, "#f6f2e4", 2) + circ(0, 0, 4, "#b02a2a"), dx, dy, 1, 1, f'transform="rotate({r})"') if False else f'<g transform="translate({dx} {dy}) rotate({r})">' + rect(-12, -16, 24, 32, "#f6f2e4", 2) + circ(0, 0, 4, "#b02a2a") + "</g>"
    b += "".join(circ(-90 + i * 8, -6 - (i % 2) * 5, 6, GOLD) for i in range(4))
    return g(b, x, y, s)


def dining_set(x, y, w=900, s=1.0):
    """long laid table; (x, y) = middle of the table top."""
    b = table(0, 0, w, 210, "#f2ecdc")
    b += "".join(plate(-w * .36 + i * (w * .18), 6, "#b8602c", .8) for i in range(5))
    return g(b, x, y, s)


# ------------------------------------------------------------------ VII
def porch_meeting():
    b = sky("day") + clouds(21, 4, 40, 200) + hill(470, "#8a9a72", 211, 18) + grass(560, ("#6a8a48", "#3e5a30"), 212, 60)
    b += tree(150, 660, 520, seed=213) + tree(470, 560, 330, seed=214)
    # house with a porch
    b += rect(820, 180, 780, 480, "#e6d8b6") + path("M790 190 L1000 90 L1600 90 L1600 190 Z", "#7a4a3a")
    for i, dx in enumerate((900, 1380)):
        b += rect(dx, 290, 90, 170, "#4a5060") + line(dx + 45, 290, dx + 45, 460, "#e6d8b6", 5) + line(dx, 375, dx + 90, 375, "#e6d8b6", 5)
    b += rect(980, 240, 340, 22, "#f2ecdc") + "".join(rect(x, 262, 28, 380, "#f6f0e0") + rect(x - 6, 636, 40, 16, "#cfc6b0") for x in (990, 1140, 1290))
    b += rect(960, 640, 380, 28, "#cfc6b0") + rect(940, 668, 420, 28, "#bfb59c") + rect(920, 696, 460, 28, "#afa58c") + rect(1090, 380, 80, 260, "#4a3024")
    b += pathway(560, 760, 724, "#cdbb90")
    b += liza(1075, 640, 1.18, -1, arm=[(-10, 70), (-14, 108)], arm2=[(-6, 64), (-10, 104)])
    ax, ay = 40, 40
    b += lavretsky(640, 880, 1.6, 1, arm=[(40, 56), (80, 40)], arm2=[(16, 70), (30, 118)])
    hx, hy = hand_at(640, 880, 1.6, 1, [(40, 56), (80, 40)], 1.04)
    b += ell(hx + 6, hy - 18, 36, 8, "#2a2a30") + path(f"M{hx-22} {hy-18} Q{hx+6} {hy-58} {hx+34} {hy-18} Z", "#2a2a30")
    return b


def drawing_room_arrival():
    b = drawing_room(False, 221)
    b += lavretsky(560, 900, 1.62, 1, arm=[(46, 50), (96, 40)], arm2=[(10, 70), (16, 116)])
    b += marya(960, 900, 1.5, -1, arm=[(-40, 50), (-96, 36)], arm2=[(-30, 54), (-80, 70)], tilt=-4)
    b += panshin(330, 900, 1.4, 1, arm=[(10, 70), (20, 116)])
    b += gedeon(1390, 870, 1.35, -1, sit=True, seat="#4a2e1c", arm=[(-10, 60), (-30, 90)])
    return b


def awkward_talk():
    b = wallroom("#8a8460", "#7c7656", lit=False, seed=231, curtain="#4a5a6a", wx=1090)
    b += lamp(1340, 700, .8, "#d89a40", halo=False) + g(table(0, 0, 220, 130, "#7a5a3a"), 1340, 700, 1.0)
    b += gedeon(250, 890, 1.4, 1, sit=True, seat="#4a2e1c", arm=[(10, 60), (20, 100)])
    b += lavretsky(540, 890, 1.55, 1, sit=True, seat="#5a2e34", arm=[(40, 60), (60, 90)])
    b += panshin(820, 890, 1.5, -1, sit=True, seat="#5a2e34", tilt=-6, arm=[(-40, 60), (-80, 40)])
    b += marya(1050, 892, 1.55, -1, sit=True, seat="#6e3a40", wide=1.2, arm=[(-30, 40), (-50, 10)])
    b += cup(1330, 676, 1.2)
    return b


def marya_sighs():
    b = wall("#6e6a50", "#625e46", "#3a251c", 660) + window(1150, 90, 260, 400, ("#aebcc8", "#dce0dc"), rain=False, seed=241, curtain="#6a3040")
    b += rug(800, 840, 640, "#5a2a3c") + frame(160, 150, 210, 160, "#5a4a60") + glow(560, 480, 520, "#ffe0a8", .22)
    b += marya(520, 904, 1.95, 1, sit=True, seat="#6e3a40", wide=1.25, tilt=6, arm=[(30, 30), (36, -34)], arm2=[(-10, 60), (20, 96)])
    b += lavretsky(1210, 904, 1.8, -1, sit=True, seat="#5a2e34", tilt=-2, arm=[(-34, 54), (-70, 60)])
    b += sofa(800, 760, 0, "#000") if False else ""
    return b


def lavretsky_portrait():
    b = wall("#7a7050", "#6c6244", "#3a251c", 660) + window(300, 90, 380, 460, ("#9ec0e0", "#e8f0f0"), rain=False, seed=251, curtain="#6a3040")
    b += glow(520, 460, 560, "#fff0c8", .35) + rug(900, 840, 700, "#5a2a3c")
    b += door(1380, 700, 180, 480, "#4a3024", "#2a1c14")
    b += panshin(1180, 880, 1.15, 1, arm=[(30, 40), (70, 24)], arm2=[(10, 60), (30, 50)]) + paper(1270, 646, 60, 78, -8)
    b += lavretsky(700, 905, 2.05, 1, arm=[(10, 70), (16, 120)], arm2=[(-8, 66), (6, 116)])
    return b


def marfa_embraces():
    b = wallroom("#8a8460", "#7c7656", lit=True, seed=261, curtain="#4a5a6a", wx=300)
    b += door(1180, 700, 200, 520, "#4a3024", "#1c1210")
    b += rect(1180, 180, 90, 520, "#c8b88a")  # half-open door leaf
    b += lavretsky(640, 910, 1.62, 1, sit=True, seat="#5a2e34", arm=[(30, 70), (40, 80)])
    b += marfa(850, 910, 1.95, -1, arm=[(30, 30), (66, -18)], arm2=[(24, 46), (60, 0)])
    b += panshin(1090, 905, 1.4, -1, tilt=10, arm=[(14, 70), (20, 112)])
    return b


def terrace_tea():
    b = terrace_bg("dusk", 271) + rect(0, 0, W, H, "#ffb060", e=op(.12))
    b += g(table(0, 0, 340, 150, "#f2ecdc"), 1150, 740, 1.0) + samovar(1100, 736, 1.2) + cup(1230, 722, 1.1) + cup(1290, 728, 1.1)
    b += marfa(640, 900, 1.8, 1, arm=[(40, 50), (70, 40)])
    b += lavretsky(820, 900, 1.65, 1, arm=[(-6, 60), (-16, 50)], arm2=[(10, 70), (22, 110)])
    b += gedeon(250, 840, 1.2, 1, arm=[(-8, 64), (-6, 108)], tilt=-6)
    return b


def night_two_rooms():
    b = starsky(281, 70, 900, "#0a0e2c", "#1a2048") + moon(1470, 110, 46)
    b += tree(40, 880, 700, seed=282, leaf=("#1a2a22", "#223428", "#162420")) + tree(1580, 880, 640, seed=283, leaf=("#1a2a22", "#223428", "#162420"))
    # the house in section
    b += rect(150, 70, 1300, 790, "#2a2018") + path("M120 80 L800 10 L1480 80 Z", "#1e1612")
    b += rect(170, 100, 1260, 340, "#6e5a44") + rect(170, 470, 1260, 370, "#8a7a5c")
    b += rect(170, 440, 1260, 30, "#3a2a1e")
    # upper room: icon lamp, Marfa Timofeevna's room
    b += rect(170, 100, 1260, 340, "#4a3a2e", e=op(.5)) + "".join(rect(x, 100, 12, 340, "#5a4838", 0, op(.5)) for x in range(190, 1430, 100)) + rect(170, 400, 1260, 40, "#2e2018")
    b += glow(830, 220, 420, "#ff5a30", .45) + icon_corner(780, 150, 1.0) + rect(1080, 250, 240, 150, "#3a2a1e") + rect(1100, 280, 200, 120, "#4a3828")
    b += lavretsky(520, 430, 1.1, 1, sit=True, seat="#5a3a2e", arm=[(40, 56), (30, -32)], arm2=[(30, 66), (24, -30)])
    b += marfa(640, 430, 1.25, -1, arm=[(-30, 10), (-66, -30)], arm2=[(-8, 60), (-10, 96)])
    # lower room: drawing room at the threshold
    b += rect(170, 470, 1260, 20, "#5a4a30") + rect(170, 800, 1260, 40, "#3a251c") + glow(1000, 640, 360, "#ffc873", .35)
    b += door(1180, 840, 140, 300, "#4a3024", "#c8a060") + rect(1180, 540, 140, 300, "#c8a060") + glow(1250, 700, 160, "#ffd890", .5)
    b += piano(330, 840, .8) + lamp(640, 790, .7, "#e0a04a", halo=False) + g(table(0, 0, 220, 60, "#7a5a3a"), 640, 790, 1.0)
    b += panshin(900, 842, 1.05, 1, arm=[(40, 50), (96, 56)], tilt=0) + liza(1040, 842, 1.02, -1, tilt=-10, arm=[(-30, 60), (-74, 66)])
    return b


# ------------------------------------------------------------------ VIII
def _portrait(x, y, w, h, fig, bg="#2a1a14"):
    i = artlib._id()
    return (rect(x - 16, y - 16, w + 32, h + 32, GOLD, 6) + f'<defs><clipPath id="{i}"><rect x="{x}" y="{y}" width="{w}" height="{h}"/></clipPath></defs>'
            + f'<g clip-path="url(#{i})">' + rect(x, y, w, h, bg) + glow(x + w / 2, y + h * .4, w * .6, "#a8782a", .25) + fig + "</g>")


def ancestors():
    b = wall("#5a3c30", "#4e3228", "#2a1a12", 680) + rect(0, 0, W, 120, "#2a1a12")
    b += _portrait(130, 150, 360, 460, man(250, 900, 1.9, 1, coat="#6a2a2a", hair="#1c141a", style="short", wide=1.5, tall=1.0, trousers="#3a2a2a", shirt="#d8cfa8"), "#3a2a22")
    b += _portrait(580, 150, 360, 460, woman(770, 920, 1.9, -1, dress="#8a2a4a", hair="#1c141a", style="scarf", wide=1.0, collar="#e8c040"), "#2e2830")
    b += glow(530, 380, 520, "#e0a050", .22) + g(path("M-60 0 L-30 -50 L-60 -90 M60 0 L30 -50 L60 -90 M-30 -50 L-10 -110 M30 -50 L10 -110", "none", "#c8b890", 8), 1250, 330, 1.5)
    b += rect(1090, 200, 300, 40, "#3a2418") + g(ell(0, 0, 70, 54, "#d8c8a0") + path("M-60 -10 C-40 -80 40 -80 60 -10", "none", "#8a6a3a", 10), 1240, 360, 1.1)
    b += rug(1200, 850, 520, "#4a2a2a")
    b += pyotr(1180, 900, 1.6, -1, coat="#4a5a3a", hair="#3a2a1c", moust="#3a2a1c", wide=1.2, arm=[(-30, 60), (-50, 40)])
    b += dog(880, 900, 1.5, 1, "#e8e0d0", "#8a5a2a") + dog(1020, 906, 1.3, 1, "#8a5a2a", "#3a2418") + dog(1400, 900, 1.4, -1, "#d8d0c0", "#6a4a2a")
    return b


def old_family_house():
    b = lawn_house(lit=True, time="dusk", seed=291) + rect(0, 0, W, H, "#ff9a50", e=op(.1))
    b += rect(0, 700, W, 200, "#b8a47a", e=op(.35))
    b += g(round_table_cards(0, 0, 1.0), 1080, 790, 1.1) + candle(1070, 760, .9)
    b += anna(1260, 900, 1.5, -1, sit=True, seat="#5a3a2a", arm=[(-30, 50), (-80, 60)])
    b += pyotr(420, 900, 1.8, 1, arm=[(50, 20), (96, -40)], arm2=[(-10, 70), (0, 110)])
    # hangers-on carrying things off
    for x, c, t in ((1040, "#6a5a40", 8), (1480, "#4a4a3a", -6)):
        b += oldman(x, 650 if x < 1400 else 640, 1.0, -1, coat=c, tilt=t)
    b += g(ell(0, 0, 24, 16, "#e8e0d0") + circ(22, -14, 8, "#e8e0d0"), 1000, 600, 1.3)
    return b


def princess_kubensky():
    b = wall("#d0b4b8", "#c4a4a8", "#5a3a3a", 660) + "".join(rect(x, 80, 120, 420, "#e8d8c0", 4, op(.5)) + rect(x + 10, 90, 100, 400, "#d8b8a8", 4, op(.5)) for x in (60, 300, 880))
    b += frame(560, 100, 240, 300, "#7a5a4a") + glow(600, 300, 600, "#ffd8a0", .25) + rug(700, 840, 620, "#7a4a5a")
    b += sofa(620, 780, 500, "#7a8a5a")
    b += woman(580, 788, 1.5, 1, sit=True, dress="#e8c0d0", hair="#ece8ee", style="bun", wide=1.3, tilt=14, arm=[(30, 56), (56, 90)], arm2=[(0, 60), (16, 96)])
    b += circ(618, 394, 12, "#e08a8a", op(.5)) + ell(730, 590, 18, 12, "#e8d8a0")
    b += dog(380, 868, 1.2, 1, "#f4efe6", "#c8b890") + dog(900, 880, 1.0, -1, "#e8e0d0", "#a89a7a") + parrot(1010, 300, 1.4)
    b += door(1250, 780, 180, 560, "#5a3a2a", "#1c1220") + rect(1250, 220, 180, 560, "#1c1220")
    b += g(ell(0, -30, 44, 34, "#c9a23a") + path("M-20 -60 q20 -30 40 0", "none", "#8a6a2a", 6), 1130, 888, 1.0)
    b += man(1190, 900, 1.6, -1, coat="#1c1a22", trousers="#1c1a22", hair="#7a7a82", style="short", wide=.85, arm=[(-30, 60), (-52, 100)], arm2=[(-10, 70), (-30, 120)], shirt="#ffffff")
    return b


def ivan_and_father():
    b = wall("#7a5a3c", "#6c4e34", "#3a2418", 640) + window(1180, 100, 280, 340, ("#aab8c0", "#dce0d8"), rain=False, seed=301, curtain=None) + glow(800, 400, 600, "#ffc873", .25)
    b += frame(280, 150, 220, 170, "#5a4a3a") + lamp(800, 700, .8, "#c8602c", halo=False)
    for x, c, t, fl in ((360, "#6a5a40", 8, 1), (560, "#4a4a56", -8, 1), (1010, "#7a5a3a", 6, -1), (1210, "#5a4a3a", -4, -1)):
        b += oldman(x, 760, 1.15, fl, coat=c, sit=True, seat="#4a2e1c", tilt=t, arm=[(20 * fl, 60), (50 * fl, 40)])
    b += dining_set(780, 700, 1000)
    b += bottle(560, 700, "#3a5a2a", 1.0) + bottle(900, 704, "#4a2a1a", 1.0) + glass(680, 706) + glass(1030, 706)
    b += pyotr(260, 910, 1.9, 1, arm=[(50, 20), (96, -40)], arm2=[(-10, 70), (0, 110)])
    b += ivan_young(1420, 910, 1.55, -1, arm=[(-34, 40), (-70, 30)], arm2=[(-10, 70), (-20, 110)], tilt=-4)
    fx, fy = hand_at(1420, 910, 1.55, -1, [(-34, 40), (-70, 30)], 1.0)
    b += line(fx + 40, fy, fx - 90, fy - 8, "#d8d0c0", 8)
    return b


def ivan_and_mother():
    b = wall("#8a7a58", "#7c6c4c", "#3a2418", 660) + rect(0, 0, W, 130, "#3a2a1c") + "".join(rect(x, 0, 36, 130, "#2a1c12") for x in range(100, W, 320))
    b += window(1160, 190, 220, 230, ("#aab8c0", "#dce0d8"), rain=False, seed=311, curtain="#8a4a4a") + rug(760, 850, 640, "#6a2a2c") + icon_corner(180, 260, 1.0)
    b += door(1480, 700, 110, 400, "#4a3024", "#0e0a08") + g(path("M0 0 C-10 -100 20 -250 50 -300 C80 -240 70 -100 60 0 Z", "#1e1c22"), 1520, 700, .9) + circ(1530, 400, 24, SKIN2) + glow(1500, 430, 120, "#ff9060", .15)
    b += g(table(0, 0, 420, 130, "#d8cfa8"), 760, 700, 1.0) + jar(660, 696, "#8a2a3a", 1.4) + jar(740, 700, "#e0a030", 1.3) + jar(850, 696, "#6a2a5a", 1.2) + cup(930, 698, 1.1)
    b += anna(1000, 900, 1.7, -1, sit=True, seat="#5a3a2a", wide=1.1, arm=[(-30, 54), (-80, 40)], arm2=[(-10, 60), (-20, 96)])
    b += ivan_young(480, 900, 1.6, 1, sit=True, seat="#5a3a2a", tilt=-4, arm=[(30, 50), (52, 4)], arm2=[(20, 60), (60, 30)])
    return b


def ivan_and_malanya():
    b = vgrad(0, 0, W, 640, "#2a2018", "#4a3a2c") + rect(0, 0, 300, H, "#2a1e16") + rect(1300, 0, 300, H, "#2a1e16")
    b += rect(520, 220, 560, 420, "#3a2c20") + door(700, 640, 200, 360, "#3a2418", "#8a9ab8") + glow(800, 440, 260, "#9ab0d8", .4)
    b += vgrad(0, 640, W, 260, "#4a3626", "#1c1410") + line(300, H, 520, 640, "#00000066", 6) + line(1300, H, 1080, 640, "#00000066", 6)
    b += g(rect(-8, 0, 16, 60, "#6a4a2a") + ell(0, 0, 30, 14, "#6a4a2a"), 1180, 400, 1) + candle(1180, 400, 1.0)
    b += glow(1000, 600, 700, "#ffc873", .3)
    b += ivan_young(520, 900, 1.85, 1, arm=[(40, 56), (72, 40)], arm2=[(10, 70), (18, 118)])
    b += malanya(1000, 900, 1.8, -1, tilt=12, arm=[(-20, 70), (-50, 90)], arm2=[(-10, 70), (-30, 96)])
    b += g(ell(0, 0, 70, 10, "#b58a42") + ell(0, -6, 60, 8, "#d8b062"), 920, 650, 1.0) if False else ""
    tx, ty = hand_at(1000, 900, 1.8, -1, [(-20, 70), (-50, 90)], .9, -252)
    b += ell(tx - 20, ty + 4, 70, 12, "#b58a42") + candle(tx - 20, ty, .9)
    return b


def father_fury():
    b = wall("#8a7a58", "#7c6c4c", "#3a2418", 650) + window(1180, 100, 280, 340, ("#aab8c0", "#dce0d8"), rain=False, seed=321, curtain="#6a3040")
    b += rug(820, 850, 760, "#5a2a2c") + frame(260, 130, 220, 170, "#5a4a3a") + frame(560, 160, 150, 120, "#4a5a50")
    b += chair(1050, 780, 1.1, "#4a2e1c", -1) + rect(0, 0, 0, 0, "#000")
    b += anna(240, 905, 1.45, 1, arm=[(0, 40), (10, -40)], arm2=[(-4, 50), (16, -34)], tilt=-8)
    b += pyotr(700, 905, 1.75, 1, coat="#7a5a3a", trousers="#e0dccc", wide=1.25, arm=[(56, 24), (118, 6)], arm2=[(40, 50), (104, 36)])
    b += ivan_young(1160, 905, 1.65, -1, tilt=-8, arm=[(-30, 54), (-60, 44)], arm2=[(-4, 70), (-6, 100)])
    b += tassels(1160, 905, 1.65, -1)
    # motion strokes
    b += "".join(line(520 - i * 30, 620 + i * 26, 600 - i * 30, 620 + i * 26, "#ffffff", 4, op(.35)) for i in range(4))
    return b


def night_abduction():
    b = starsky(331, 80, 560, "#0a0e2c", "#222850") + moon(1180, 140, 56) + hill(500, "#1a2430", 332, 20) + vgrad(0, 540, W, 360, "#1e2a30", "#0e1418")
    b += path("M640 540 L800 540 L1500 900 L0 900 Z", "#3a3a40", e=op(.8)) + tree(120, 640, 560, seed=333, leaf=("#16221c", "#1e2e24", "#121c18")) + tree(1500, 700, 400, seed=334, leaf=("#16221c", "#1e2e24", "#121c18"))
    b += horse(300, 840, .9, 1, col="#3a2a24")
    b += droshky(860, 840, 1.5, 1) + line(1000, 770, 1190, 748, "#0e0a0a", 10)
    b += horse(1360, 810, 1.0, 1, col="#2a1c18") + man(1030, 790, 1.2, 1, coat="#6a5a42", trousers="#3a3228", hair="#3a2a1c", sit=True, wide=.9, beard=("#3a2a1c", 40), tilt=-14, arm=[(30, -20), (46, -60)], arm2=[(-10, 60), (-20, 80)])
    b += malanya(790, 800, 1.5, 1, sit=True, dress="#9a8490", arm=[(40, 20), (100, 20)], arm2=[(30, 40), (86, 40)], tilt=-8)
    b += ivan_young(470, 905, 1.75, 1, arm=[(54, 50), (122, 44)], arm2=[(40, 70), (112, 80)], hair="#b8a888")
    b += rect(0, 0, W, H, "#0a1038", e=op(.28))
    return b


def ivan_bows_pestovs():
    b = wall("#7a6a4a", "#6c5c3c", "#3a2a1c", 650) + window(1160, 120, 240, 300, ("#aab8c0", "#dce0d8"), rain=False, seed=341, curtain="#7a4a4a") + icon_corner(220, 250, 1.1)
    b += rug(760, 850, 700, "#6a3a2c") + glow(800, 420, 560, "#ffd890", .2) + rect(80, 480, 220, 170, "#d8d0c0") + ell(190, 480, 110, 14, "#ece6d8")
    b += kneel(470, 890, 1.5, 1, coat="#3e5c92", hair="#c8b890")
    b += marfa(980, 900, 1.95, -1, arm=[(-30, 60), (-64, 100)], arm2=[(-10, 60), (0, 96)], tilt=8)
    b += oldman(1320, 905, 1.65, -1, coat="#5a5648", beard=None, hair="#8a8a86", wide=1.0, tilt=6, arm=[(-30, 60), (-52, 96)])
    return b


def ivan_departs():
    b = vgrad(0, 0, W, 520, "#a8b8d0", "#f0d0a8", "#f8e4c0") + clouds(351, 5, 40, 240, "#ffffff", .5)
    b += vgrad(0, 520, W, 380, "#6a8aa8", "#2a4a68") + "".join(path(f"M{x} {y} q40 -14 80 0", "none", "#d8e4ee", 4, op(.5)) for x, y in ((100, 580), (500, 620), (900, 560), (1250, 640), (300, 700), (700, 690)))
    # receding coast
    b += path("M0 520 L60 500 L140 520 L180 510 L260 524 L0 540 Z", "#6a7a72") + rect(150, 470, 10, 40, "#8a8a82") + path("M140 472 L155 440 L170 472 Z", "#8a6a4a")
    # ship: masts and sails
    for mx, mh in ((1050, 640), (1340, 560)):
        b += rect(mx - 8, 120, 16, mh, "#3a2418") + path(f"M{mx-170} 160 L{mx+10} 140 L{mx+10} 420 L{mx-170} 400 Z", "#f4efe2") + path(f"M{mx+10} 140 L{mx+170} 170 L{mx+170} 400 L{mx+10} 420 Z", "#e6dfcc")
        b += line(mx, 120, mx - 280, 780, "#3a2418", 3) + line(mx, 120, mx + 280, 780, "#3a2418", 3)
    # deck and rail
    b += rect(0, 700, W, 200, "#6a4a2c") + "".join(line(0, y, W, y, "#3a2814", 3) for y in (740, 790, 850)) + rect(0, 600, W, 16, "#4a2e18") + "".join(rect(x, 616, 14, 90, "#4a2e18") for x in range(40, W, 160))
    b += rect(0, 604, W, 40, "#3a2418", e=op(.0))
    b += ivan_young(620, 880, 1.8, -1, coat="#5a4a3a", hair="#c8b890", arm=[(-40, 50), (-76, 14)], arm2=[(0, 70), (20, 110)], trousers="#3a3a40")
    b += g(circ(0, 0, 10, GOLD) + path("M0 0 L0 -60 M0 0 L20 -40", "none", GOLD, 3), 560, 640, 1.0) if False else ""
    b += g(line(0, 0, 40, 40, GOLD, 4) + circ(44, 44, 9, GOLD), 596, 730, 1.0)
    b += man(1180, 880, 1.5, 1, coat="#2a3a5a", trousers="#e8e4d8", hair="#6a4a2a", wide=.95, arm=[(40, 40), (80, -50)], arm2=[(20, 60), (50, 30)])
    return b


def london_beauty():
    b = wall("#5a3a40", "#4e3036", "#2a1a1c", 650) + window(1200, 110, 240, 360, ("#2a3248", "#58607a"), rain=False, seed=361, curtain="#3a2630", garden=False)
    b += "".join(rect(x, 330 + (x % 5) * 8, 40, 140, "#1a1e30") + rect(x + 6, 300 + (x % 5) * 8, 10, 40, "#1a1e30") for x in (1220, 1280, 1340, 1390))
    b += glow(1150, 440, 600, "#ffc873", .3) + rug(700, 850, 700, "#3a2a4a")
    b += g(round_table_cards(0, 0, 1.0), 280, 780, 1.4) + candle(260, 724, 1.1)
    b += ivan_young(700, 905, 1.75, 1, coat="#1e2438", trousers="#e8e4d8", hair="#c8b890", wide=.92, arm=[(30, 70), (40, 110)], arm2=[(10, 80), (20, 120)])
    lx, ly = hand_at(700, 905, 1.75, 1, [(30, 70), (40, 110)], 1.0)
    b += paper(lx + 24, ly - 20, 56, 76, -14)
    b += woman(1040, 905, 1.7, -1, dress="#a8202e", hair="#1a1214", style="bun", wide=1.05, collar="#f6e0d0", arm=[(-30, 50), (-80, 40)], arm2=[(-8, 60), (-16, 104)])
    return b


# ------------------------------------------------------------------ IX
def pyotr_wrath():
    b = study(False, 371)
    b += pyotr(560, 905, 1.8, -1, coat="#6a3a2a", arm=[(-40, 50), (-70, 80)], arm2=[(-10, 70), (-30, 100)])
    hx, hy = hand_at(560, 905, 1.8, -1, [(-40, 50), (-70, 80)], 1.0, -249)
    b += line(hx, hy + 6, hx - 10, 900, "#3a2418", 12)
    b += anna(1150, 905, 1.5, -1, arm=[(-10, 54), (-8, 30)], arm2=[(-24, 50), (-30, 24)])
    b += g(rect(-30, -20, 60, 8, "#3a2418"), 1000, 640, 1.0) if False else ""
    return b


def malanya_study():
    b = study(False, 381)
    b += pyotr(1000, 840, 1.7, -1, sit=True, seat="#5a3a2a", coat="#5a2e2a", arm=[(-30, 60), (-60, 80)], arm2=[(-10, 60), (-20, 80)])
    b += malanya(620, 905, 1.8, 1, tilt=22, arm=[(40, 70), (96, 100)], arm2=[(14, 66), (30, 100)])
    b += woman(330, 905, 1.55, 1, dress="#7a6a58", hair="#d8d0c0", style="scarf", wide=1.0, arm=[(30, 60), (50, 70)], arm2=[(20, 60), (40, 66)]) + baby(420, 760, 1.2, 1)
    b += marfa(1370, 905, 1.7, -1, arm=[(-20, 64), (-6, 90)], arm2=[(-14, 64), (-30, 90)])
    return b


def old_man_and_child():
    b = wall("#6a4a38", "#5e4230", "#2e2018", 650) + window(1230, 120, 220, 300, ("#aab8c0", "#dce0d8"), rain=False, seed=391, curtain="#6a3040") + glow(800, 420, 640, "#ffc873", .3)
    b += rug(800, 850, 700, "#5a2a2c")
    b += pyotr(560, 910, 2.1, 1, tilt=16, arm=[(40, 60), (90, 90)], arm2=[(10, 70), (20, 100)])
    b += malanya(1030, 910, 1.95, -1, tilt=6, arm=[(-30, 70), (-70, 60)], arm2=[(-30, 70), (-76, 70)])
    b += baby(850, 640, 2.2, 1) + line(830, 534, 740, 580, SKIN, 12)
    b += circ(1060, 482, 5, "#a8d0e8", op(.9)) + path("M1062 480 q4 40 -2 70", "none", "#a8d0e8", 3, op(.7))
    return b


def _bed_scene(seed, head_col="#f0eef0"):
    b = wall("#6a5a58", "#5e4e4c", "#2e1e1a", 650) + rect(0, 0, W, H, "#0e0a14", e=op(.25))
    b += window(1240, 120, 200, 300, ("#1c2040", "#3a4068"), rain=False, seed=seed, curtain="#4a3040", garden=False)
    b += glow(400, 470, 500, "#ffc873", .3)
    return b


def deathbed_anna():
    b = _bed_scene(401)
    b += bed(760, 800, 2.1, "#5a3a5a") + head(528, 486, "#f0eef0", "bun", tilt=-6)
    b += path("M560 520 C600 500 640 520 640 560 L640 640 L560 640 Z", "#e6dfcf")
    b += limb("M660 590 L730 580 L790 560", SKIN, 12) + hand(790, 560)
    b += candle(1100, 760, 1.4) + g(table(0, 0, 160, 80, "#5a3a2a"), 1100, 770, 1.0)
    b += malanya(1000, 910, 1.55, -1, sit=True, arm=[(-40, 40), (-90, 30)], tilt=18) + baby(930, 770, 1.0, -1)
    b += pyotr(1400, 910, 1.8, -1, coat="#4a2a22", tilt=10, arm=[(-4, 60), (-16, 96)], arm2=[(-8, 64), (-24, 100)])
    return b


def mezzanine_rooms():
    b = vgrad(0, 0, W, 640, "#7a6a4c", "#8a7a5a") + rect(0, 0, W, 90, "#4a3624") + path("M0 90 L W 90 L W 220 L0 90 Z".replace("W", str(W)), "#5a4430", e=op(.0))
    b += rect(0, 90, 160, 560, "#6a5a3c", e=op(.6)) + window(1000, 220, 240, 260, ("#aab8c0", "#dce0d8"), rain=False, seed=411, curtain="#9a5a5a") + vgrad(0, 640, W, 260, "#4a3626", "#1c1410")
    b += rug(760, 840, 620, "#7a3a3a") + icon_corner(240, 250, 1.0) + glow(700, 440, 500, "#ffe0a8", .25)
    b += g(table(0, 0, 300, 120, "#e0d8c0"), 760, 700, 1.0) + cup(740, 690, 1.1) + samovar(840, 690, .8)
    b += malanya(520, 900, 1.75, 1, sit=True, seat="#7a5a3a", dress="#8a7a8a", arm=[(30, 56), (50, 70)], arm2=[(20, 66), (40, 80)], tilt=6)
    b += maid(1000, 905, 1.55, -1, arm=[(-20, 60), (-30, 100)], arm2=[(-16, 60), (-22, 100)]) + maid(1160, 905, 1.5, -1, dress="#6a7a6a", arm=[(-10, 60), (-14, 100)])
    b += page(1320, 905, 1.6, -1)
    b += door(60, 700, 160, 440, "#4a3024", "#1c1210") + marfa(250, 905, 1.85, -1, arm=[(-30, 54), (-70, 70)], arm2=[(-10, 60), (0, 96)])
    return b


def glafira_rules():
    b = wall("#3e3a3c", "#34303a", "#1e1618", 650) + rect(0, 0, W, H, "#0e0a10", e=op(.15))
    b += rect(1050, 130, 360, 560, "#4a3424") + rect(1070, 150, 150, 250, "#5a4430") + rect(1230, 150, 160, 250, "#5a4430") + rect(1070, 420, 150, 250, "#5a4430") + rect(1230, 420, 160, 250, "#5a4430") + circ(1216, 410, 8, GOLD)
    b += g(rect(-60, -70, 120, 70, "#e8e4da", 6) + rect(-50, -90, 100, 24, "#d8d4ca", 5), 1230, 400, 1.0)
    b += window(300, 140, 220, 300, ("#4a5068", "#7a8090"), rain=True, seed=421, curtain=None, garden=False) + rug(700, 860, 620, "#3a2430")
    b += door(120, 700, 180, 480, "#2a1a14", "#0c0808") + rect(0, 0, 0, 0, "#000")
    b += glafira_h(760, 905, 1.85, 1, tilt=-4, arm=[(40, 40), (72, 4)], arm2=[(-4, 60), (6, 96)])
    kx, ky = hand_at(760, 905, 1.85, 1, [(40, 40), (72, 4)], .92, -252)
    b += circ(kx + 10, ky - 14, 12, GOLD, 'fill-opacity="1"') + line(kx + 10, ky - 14, kx + 40, ky + 60, GOLD, 5) + rect(kx + 34, ky + 52, 20, 8, GOLD)
    b += kid(980, 905, 1.1, 1, col="#4a5a7a")
    b += malanya(250, 905, 1.7, 1, arm=[(10, 70), (20, 80)], arm2=[(10, 70), (16, 84)], tilt=6, dress="#8a7e86")
    return b


def return_1812():
    b = wall("#8a7a58", "#7c6c4c", "#3a2418", 650) + rect(0, 0, W, H, "#ffe0a0", e=op(.05))
    b += rect(560, 120, 480, 530, "#c8d8e8") + vgrad(570, 130, 460, 400, "#9ac0e0", "#d8e8e0") + rect(570, 520, 460, 130, "#7a8a5a") + line(800, 130, 800, 650, "#3a2418", 12)
    for i, x in enumerate((620, 700, 880, 960)):
        b += man(x, 590, .55, 1 if i % 2 else -1, coat="#6a5a42", trousers="#3a3228", hair="#3a2a1c", wide=.9, arm=[(20, 60), (30, 20)], arm2=[(0, 70), (4, 110)])
    b += line(740, 440, 740, 590, "#5a3a22", 6) + path("M732 440 L768 456 L732 474 Z", "#b02a2a")
    b += rug(800, 860, 720, "#5a2a2c")
    b += pyotr(760, 910, 1.75, 1, wide=1.25, arm=[(40, 20), (86, -10)], arm2=[(30, 50), (80, 20)])
    b += ivan_young(940, 910, 1.7, -1, coat="#c8c0a8", hair="#a8a090", arm=[(-40, 20), (-90, -10)], arm2=[(-30, 50), (-80, 20)])
    b += malanya(1340, 910, 1.65, -1, arm=[(-14, 64), (-24, 90)], arm2=[(-4, 64), (-6, 84)], dress="#9a8490") + kid(1210, 910, 1.15, -1, col="#4a5a7a")
    b += glafira_h(250, 910, 1.7, 1)
    return b


def malanya_dying():
    b = _bed_scene(431)
    b += bed(740, 800, 2.1, "#5a4a52") + head(508, 486, "#d8d0c0", "scarf", tilt=-4)
    b += path("M540 520 C580 500 620 520 620 560 L620 640 L540 640 Z", "#e6dfcf")
    b += limb("M700 590 L800 580 L890 540", SKIN, 12) + hand(890, 540)
    b += candle(180, 760, 1.4) + g(table(0, 0, 160, 80, "#5a3a2a"), 180, 770, 1.0)
    b += glafira_h(1020, 910, 1.95, -1, tilt=14, arm=[(-30, 40), (-72, -20)], arm2=[(-6, 60), (-10, 96)])
    b += maid(1290, 910, 1.5, -1, arm=[(-4, 70), (-10, 56)], tilt=10) + maid(1450, 910, 1.45, -1, dress="#6a7a6a", arm=[(-4, 70), (-12, 54)], tilt=10)
    b += kid(1190, 910, 1.0, -1, col="#4a5a7a")
    return b


def funeral_malanya():
    b = vgrad(0, 0, W, 560, "#8a909a", "#c8ccd0") + clouds(441, 6, 40, 280, "#e8ecef", .6) + hill(480, "#5a6a5a", 442, 18) + vgrad(0, 540, W, 360, "#6a7060", "#3a4034")
    for x, hh, s in ((120, 560, 443), (330, 500, 444), (1400, 600, 445), (1520, 480, 446)):
        b += rect(x - 6, 560 - hh * .1, 12, hh * .1, "#d8d4cc") + tree(x, 660, hh, trunk="#d8d4cc", leaf=("#7a7a52", "#8a8a5a", "#6a6a4a"), seed=s)
    b += "".join(cross_grave(x, y, s) for x, y, s in ((300, 650, .8), (460, 620, .6), (1180, 640, .7), (1330, 610, .5), (640, 600, .5)))
    b += mound(1250, 860, 520, 120) + ell(760, 780, 280, 52, "#1a1210") + rect(480, 780, 560, 130, "#2a1c14", e=op(0)) + path("M480 780 C700 840 840 840 1040 780 L1040 900 L480 900 Z", "#1a1210")
    b += ell(760, 800, 170, 30, "#8a6a42") + path("M590 800 L930 800 L880 830 L640 830 Z", "#6a4a2a")
    b += pyotr(420, 900, 1.9, 1, coat="#1e1c22", tilt=14, arm=[(40, 90), (60, 160)], arm2=[(10, 70), (20, 100)], hair="#c0c0bc")
    b += circ(520 + 20, 900 - 262 * 1.9 + 160 * 1.9 + 4, 10, "#5a4430")
    b += oldman(1070, 900, 1.85, -1, coat="#2a2a34", hair="#a0a0a0", arm=[(-30, 54), (-50, 40)], arm2=[(0, 70), (6, 100)])
    b += rect(1034, 566, 76, 38, "#2a2a34", 4) + rect(1052, 600, 40, 6, "#2a2a34")
    b += glafira_h(1260, 900, 1.8, -1, arm=[(-4, 60), (-8, 100)]) + kid(1400, 900, 1.15, -1, col="#1e1c22") + maid(1500, 900, 1.5, -1, dress="#2a2a34")
    return b


def pyotr_last_days():
    b = wall("#8a7a62", "#7c6c54", "#3a2a1e", 650) + window(240, 90, 520, 400, ("#c8d4e0", "#e8ecec"), rain=False, seed=451, curtain="#7a3a3a", garden=False)
    # Moscow skyline in the window
    sk = rect(262, 380, 476, 90, "#8a8a94") + "".join(rect(x, 370 + (x % 4) * 6, 36, 100, "#7a7a86") for x in (280, 360, 440, 600, 680))
    for x in (500, 560):
        sk += rect(x, 350, 36, 110, "#9a9aa4") + path(f"M{x-6} 350 Q{x+18} 290 {x+42} 350 Z", "#c8a030") + line(x + 18, 296, x + 18, 270, GOLD, 3)
    b += sk + rug(900, 850, 760, "#5a3a3a") + glow(480, 420, 500, "#fff0c8", .3)
    b += man(980, 900, 1.8, -1, sit=True, seat="#5a3a2a", coat="#6a4a3a", hair="#d0d0cc", moust="#d0d0cc", wide=1.1, tilt=8, arm=[(-24, 60), (-40, 90)], arm2=[(-4, 60), (-20, 80)])
    b += path("M840 770 L1130 770 L1180 900 L800 900 Z", "#7a5a6a") + path("M860 770 L1110 770", "none", "#a88a9a", 8)
    b += glafira_h(1360, 905, 1.85, -1, arm=[(-40, 50), (-84, 30)], arm2=[(-10, 70), (-20, 100)]) + paper(1170, 680, 100, 130, -6)
    b += kid(420, 905, 1.7, 1, col="#1e1c22")
    return b


# ------------------------------------------------------------------ X
def anglomaniac_return():
    b = wall("#6a7a60", "#5e6e54", "#3a2a1e", 650) + window(1180, 120, 260, 340, ("#aab8c0", "#dce0d8"), rain=False, seed=461, curtain="#5a2e34") + frame(240, 160, 280, 190, "#5a4a3a")
    b += rug(800, 860, 760, "#4a2a2c") + glow(760, 460, 560, "#ffd8a0", .2)
    b += footman(1000, 700, 1.15, -1, coat="#3a5a3a", arm=[(-10, 60), (-12, 100)])
    b += ivan_young(1200, 900, 1.65, -1, sit=True, seat="#5a3a2a", coat="#7a8a48", hair="#8a8a86", trousers="#c8c0a8", tilt=-3, arm=[(-34, 50), (-70, 40)], arm2=[(-4, 60), (-14, 80)])
    b += dining_set(760, 700, 800)
    b += ell(740, 676, 140, 26, "#6a2a1a") + ell(740, 668, 120, 22, "#a8482a") + ell(700, 662, 40, 12, "#c8704a") + bottle(1020, 700, "#3a1a2a", 1.1) + glass(1100, 704, "#7a1a30", 1.1)
    b += glafira_h(330, 910, 1.9, 1, tilt=-3, arm=[(4, 70), (18, 52)], arm2=[(6, 66), (20, 54)])
    return b


def ivan_reforms():
    b = wall("#8a7a58", "#7c6c4c", "#3a2418", 650) + window(480, 120, 260, 340, ("#aab8c0", "#dce0d8"), rain=False, seed=471, curtain="#5a2e34") + rug(780, 860, 760, "#4a2a2c")
    b += door(1250, 700, 220, 500, "#4a3024", "#a8b8a0") + rect(1250, 200, 220, 500, "#a8b8a0")
    b += peasantwoman(1330, 880, 1.2, -1, dress="#5a5048", arm=[(-20, 60), (-50, 80)]) + peasantwoman(1480, 880, 1.1, -1, dress="#6a5a54", arm=[(-4, 70), (-14, 80)])
    b += oldman(1240, 700, 1.0, -1, coat="#4a5a3a", beard=None, hair="#8a8a86", tilt=4) + g(rect(-22, -20, 44, 34, "#c8b888") + line(0, -20, 0, -34, "#7a5a3a", 4), 1400, 890, 1.0)
    b += footman(1120, 905, 1.5, 1, arm=[(30, 54), (70, 60)])
    b += ivan_young(420, 905, 1.8, 1, coat="#7a8a48", hair="#8a8a86", arm=[(44, 40), (96, 10)], arm2=[(10, 60), (36, 40)])
    px, py = hand_at(420, 905, 1.8, 1, [(10, 60), (36, 40)], 1.0)
    b += paper(px + 20, py - 4, 90, 120, -10) + paper(px + 40, py + 6, 90, 120, 6)
    b += glafira_h(820, 905, 1.9, -1, tilt=-4, arm=[(-4, 66), (-18, 54)], arm2=[(-6, 62), (-22, 56)])
    b += g(circ(0, 0, 14, "none", 'stroke="#c9a23a" stroke-width="5"') + line(10, 8, 30, 40, "#c9a23a", 5), 830, 640, 1.0) if False else ""
    return b


def new_household():
    b = wall("#7a8a6a", "#6c7c5c", "#4a3626", 650) + rug(780, 860, 780, "#2a4a3a")
    b += g(path("M-90 -130 L90 -130 L90 0 C90 60 30 100 0 120 C-30 100 -90 60 -90 0 Z", "#2a3a5a") + path("M-70 -112 L70 -112 L70 0 C70 44 24 80 0 96 C-24 80 -70 44 -70 0 Z", "#c9a23a") + circ(0, -20, 26, "#8a2a2a") + path("M-22 40 L0 70 L22 40", "none", "#2a3a5a", 8), 800, 260, 1.4)
    b += rect(560, 380, 480, 56, "#e8dcc0", 8) + '<text x="800" y="418" font-family="Georgia, serif" font-size="34" font-style="italic" text-anchor="middle" fill="#3a2a1c">In recto virtus</text>'
    b += g(rect(-120, -150, 240, 24, "#5a3a22") + rect(-110, -126, 20, 126, "#5a3a22") + rect(90, -126, 20, 126, "#5a3a22") + ell(0, -170, 60, 16, "#e8eef4") + path("M-50 -170 Q0 -130 50 -170", "none", "#c8d0dc", 6), 300, 700, 1.2) + line(1300, 120, 1300, 340, "#c9a23a", 6) + circ(1300, 350, 18, "#c9a23a")
    b += g(rect(-170, -100, 340, 20, "#6a4a2a") + rect(-160, -80, 24, 80, "#6a4a2a") + rect(136, -80, 24, 80, "#6a4a2a") + rect(-130, -160, 260, 60, "#6a4a2a", 8), 1180, 700, 1.0)
    b += footman(560, 905, 1.5, 1, coat="#2a6a4a", arm=[(10, 60), (14, 100)]) + footman(1020, 905, 1.5, -1, coat="#2a6a4a", arm=[(-10, 60), (-14, 100)])
    b += man(230, 905, 1.55, -1, coat="#4a3a2a", trousers="#2a2a30", hair="#2a1c14", wide=.95, arm=[(-30, 80), (-50, 130)], arm2=[(-10, 70), (-30, 120)], tilt=6) + g(rect(-60, -70, 120, 70, "#6a4a2a", 6) + rect(-60, -50, 120, 8, "#3a2a1a"), 360, 905, 1.2)
    b += glafira_h(1320, 905, 1.95, 1, arm=[(6, 70), (20, 100)], arm2=[(4, 70), (-10, 102)])
    b += g(circ(0, 0, 12, "none", 'stroke="#c9a23a" stroke-width="5"') + line(8, 8, 28, 36, "#c9a23a", 5), 1360, 760, 1.0)
    return b


PICS = {
    "02_porch_meeting": porch_meeting, "02_drawing_room_arrival": drawing_room_arrival, "02_awkward_talk": awkward_talk, "02_marya_sighs": marya_sighs,
    "02_lavretsky_portrait": lavretsky_portrait, "02_marfa_embraces": marfa_embraces, "02_terrace_tea": terrace_tea, "02_night_two_rooms": night_two_rooms,
    "02_ancestors": ancestors, "02_old_family_house": old_family_house, "02_princess_kubensky": princess_kubensky, "02_ivan_and_father": ivan_and_father,
    "02_ivan_and_mother": ivan_and_mother, "02_ivan_and_malanya": ivan_and_malanya, "02_father_fury": father_fury, "02_night_abduction": night_abduction,
    "02_ivan_bows_pestovs": ivan_bows_pestovs, "02_ivan_departs": ivan_departs, "02_london_beauty": london_beauty,
    "02_pyotr_wrath": pyotr_wrath, "02_malanya_study": malanya_study, "02_old_man_and_child": old_man_and_child, "02_deathbed_anna": deathbed_anna,
    "02_mezzanine_rooms": mezzanine_rooms, "02_glafira_rules": glafira_rules, "02_return_1812": return_1812, "02_malanya_dying": malanya_dying,
    "02_funeral_malanya": funeral_malanya, "02_pyotr_last_days": pyotr_last_days,
    "02_anglomaniac_return": anglomaniac_return, "02_ivan_reforms": ivan_reforms, "02_new_household": new_household,
}

#!/usr/bin/env python3
"""The Frigate Pallada, block 5 (II.47-86: Madeira): the illustrations with people (the no-people ones are in art_5h.py)."""
from fp_common import *

try:
    import art_5h as H5      # (not H: H is the picture height of artlib)
except ImportError:
    H5 = None


def _h(name):
    f = getattr(H5, name, None)
    if f is None:
        def f():
            raise NotImplementedError(name)
    return f


# ---------------------------------------------------------------- helpers
def b5_terraces(y0, y1, seed, cols=("#5d8a3c", "#6f9a44", "#4c7a34", "#86a84c"), x0=-50, x1=W + 50, lean=0.0):
    """Terraced vineyard slope: a hill-shaped crest at y0 down to y1, bands of green with dark terrace lines, clipped to the slope."""
    r = R(seed)
    cid = artlib._id()
    xs = list(range(int(x0), int(x1) + 200, 200))
    ys = [y0 + r.uniform(-18, 18) for _ in xs]
    d = f"M{xs[0]} {y1+40} L{xs[0]} {ys[0]:.0f} " + " ".join(f"Q{(xs[i]+xs[i+1])/2:.0f} {min(ys[i], ys[i+1]) - 20:.0f} {xs[i+1]} {ys[i+1]:.0f}" for i in range(len(xs) - 1)) + f" L{xs[-1]} {y1+40} Z"
    b = f'<defs><clipPath id="{cid}"><path d="{d}"/></clipPath></defs><g clip-path="url(#{cid})">'
    n = int((y1 - y0) / 24) + 3
    for i in range(n):
        yy = y0 - 30 + i * 24
        b += path(f"M{x0-50} {yy} Q{(x0+x1)/2 + r.uniform(-60, 60):.0f} {yy - r.uniform(6, 20):.0f} {x1+50} {yy + r.uniform(-6, 8):.0f} L{x1+50} {yy+30} L{x0-50} {yy+30} Z", r.choice(cols))
        b += path(f"M{x0-50} {yy+24} Q{(x0+x1)/2:.0f} {yy+14} {x1+50} {yy+24}", "none", "#34502a", 3, op(.5))
    for _ in range(int((x1 - x0) / 60)):
        b += ell(r.uniform(x0, x1), r.uniform(y0, y1), r.uniform(8, 16), r.uniform(10, 20), "#2f5a2a", op(.6))
    return b + "</g>"


def b5_villa(x, y, s=1.0, wall_="#f1e6cc", roof="#b45a3c"):
    b = rect(-70, -70, 140, 70, wall_) + rect(-70, -70, 30, 70, "#000", 0, op(.08)) + path("M-82 -68 L-50 -112 L50 -112 L82 -68 Z", roof)
    b += rect(-48, -52, 22, 30, "#4a5a48") + rect(24, -52, 22, 30, "#4a5a48") + rect(-10, -44, 22, 44, "#6a4a30")
    return g(b, x, y, s)


def b5_palm(x, y, h=200, s=1.0):
    b = path(f"M-8 0 Q4 {-h*.5:.0f} 0 {-h}", "none", "#6a5238", 14)
    for ang in (-160, -125, -90, -55, -20, 15):
        a = math.radians(ang)
        b += path(f"M0 {-h} Q{math.cos(a)*h*.35:.0f} {-h + math.sin(a)*h*.35 - 30:.0f} {math.cos(a)*h*.6:.0f} {-h + math.sin(a)*h*.4 + 40:.0f}", "none", "#3f7a3a", 9)
    return g(b, x, y, s)


def b5_boat(x, y, s=1.0, flip=1, people="", hull="#c8d4dc", band="#b8483a", oars=True):
    """Rowing boat, bow right; people are drawn inside (boat-local coordinates, feet at y 0..-30), the hull covers their legs."""
    b = ell(0, 26, 230, 14, "#0a2a4a", op(.28))
    if oars:
        b += line(-60, -46, -150, 30, "#7a5a38", 7) + line(70, -46, 150, 30, "#7a5a38", 7)
    b += people
    b += path("M-210 -48 Q-170 18 -20 26 Q150 24 230 -66 L212 -46 Z", hull) + path("M-210 -48 Q-170 18 -20 26 Q150 24 230 -66 L226 -52 Q130 -30 -20 -22 Q-160 -24 -204 -38 Z", band)
    b += path("M-210 -48 L226 -62", "none", "#7a5a38", 7)
    return g(b, x, y, s, flip)


def b5_port(x, y, s=1.0, flip=1, sit=False, **k):
    """portuguese() that also puts the hat right on a seated man."""
    if not sit:
        return portuguese(x, y, s, flip, **k)
    b = man(0, 0, 1.0, 1, **{**dict(coat="#f0ebe0", trousers="#d8d2c0", hair="#2a1c14", style="short", moust="#2a1c14", shirt="#ffffff", wide=.95), **k, "sit": True})
    sh = -222
    b += ell(8, sh - 66, 56, 10, "#d8c07a") + ell(8, sh - 80, 26, 16, "#c9ad62")
    return g(b, x, y, s, flip)


def b5_basket(x, y, s=1.0, fruit="#f0902a"):
    b = path("M-30 0 L-36 -34 L36 -34 L30 0 Z", "#a87a40") + "".join(circ(dx, -40 - (abs(dx) < 10) * 8, 11, fruit) for dx in (-22, -6, 12, 26))
    return g(b, x, y, s)


def b5_bananas(x, y, s=1.0):
    return g("".join(path(f"M{i*8} 0 Q{i*8+16} -26 {i*8+4} -50", "none", "#e0c040", 9) for i in range(5)) + line(0, 0, 0, -4, "#6a5a20", 6), x, y, s)


def b5_umbrella(hx, hy, s):
    """a closed umbrella held in a hand at (hx, hy) (absolute), vertical, s = person scale."""
    return line(hx, hy - 20 * s, hx - 6 * s, hy + 150 * s, "#1a1a20", 7 * s) + path(f"M{hx-6*s:.0f} {hy-20*s:.0f} q{3*s:.0f} {-34*s:.0f} {6*s:.0f} {-8*s:.0f}", "none", "#7a5a38", 6 * s)


def b5_hammock(x, y, s=1.0, flip=1, rider=True, cloth="#e8d4a0", stripe="#b8483a", rs=.8):
    """Palanquin (a hammock hung from a long pole), seen from the side. (x, y) = the floor under it; the pole is at -300; the rider sits low in the cloth."""
    back = path("M-150 -300 L150 -300 L120 -90 Q0 -40 -120 -90 Z", cloth) + "".join(path(f"M{k} -300 L{k*.8:.0f} -70", "none", stripe, 8, op(.8)) for k in (-110, -50, 10, 70, 130))
    front = path("M-130 -150 Q0 -100 130 -150 L120 -80 Q0 -26 -120 -80 Z", cloth) + path("M-130 -150 Q0 -100 130 -150", "none", stripe, 8) + path("M-120 -80 Q0 -26 120 -80", "none", stripe, 8)
    me = goncharov(0, -34, rs, 1, kind="white", sit=True, arm=[(20, 50), (70, 70)], arm2=[(6, 50), (40, 80)]) if rider else ""
    b = back + me + front + line(-250, -300, 250, -300, "#6a4a2a", 12) + circ(-250, -300, 9, "#4a3220") + circ(250, -300, 9, "#4a3220")
    return g(b, x, y, s, flip)


def b5_mountain_panorama():
    b = vgrad(0, 0, W, 560, "#6aa0d4", "#cfe4f0", "#f6efd8")
    b += sun(1180, 150, 56)
    b += cloud(300, 150, 1.4, o=.8) + cloud(820, 100, 1.0, o=.7)
    b += hill(430, "#8aa0c0", 3, 40) + hill(500, "#6a8aa8", 5, 50)
    return b


def b5_sea_far(y=470):
    return sea(y, "#3d78b0", "#245a90", seed=11, waves=22, h=H - y)


# ================================================================ 501
def b5_faddeev_wakes():
    b = cabin(wall_col="#9a7a50", floor="#4a3220")
    # sunlit doorway at the right to the deck
    b += rect(1400, 150, 190, 490, "#5a3a22") + rect(1414, 164, 162, 476, "#bfe0f0") + rect(1414, 164, 162, 160, "#8ec4e8") + circ(1500, 250, 36, "#fff2c0") + glow(1500, 250, 160, "#fff2c0", .5)
    b += path("M1400 640 L1180 900 L1590 900 L1590 640 Z", "#d9b87a", e=op(.35))
    # bunk with pillows
    b += rect(40, 470, 520, 190, "#5a3a22", 8) + rect(60, 500, 480, 70, "#d8d2c4", 12) + ell(150, 480, 90, 34, "#f4efe2") + ell(290, 490, 80, 30, "#e8e3d4") + rect(40, 560, 520, 100, "#6e3a3a", 6)
    b += path("M60 560 Q300 520 540 560 L540 600 Q300 570 60 600 Z", "#8a4a4a", e=op(.8))
    # Goncharov sitting up in bed, tousled, in a nightshirt, fighting pillows
    b += goncharov(300, 640, 1.05, 1, kind="white", sit=True, arm=[(30, 40), (86, 20)], arm2=[(10, 50), (60, 80)], tilt=-4)
    b += ell(370, 470, 54, 30, "#f4efe2") + ell(250, 450, 50, 28, "#ece6d6")
    # Faddeev standing, deadpan, with a basin of water and a boot
    b += rect(760, 520, 6, 120, "#3a2a1c") + ell(764, 520, 60, 14, "#c9ced6") + ell(764, 524, 50, 10, "#9ec8e0")
    b += faddeev(960, 760, 1.12, -1, arm=[(30, 56), (-30, 70)], arm2=[(-4, 62), (-34, 92)])
    b += path("M1010 570 q-30 -10 -26 -36 l22 4 l6 30 Z", "#1a1a1e") + rect(968, 520, 38, 20, "#1a1a1e", 3)
    b += rect(1160, 620, 150, 18, "#3a2a1c") + rect(1180, 638, 10, 70, "#3a2a1c") + rect(1280, 638, 10, 70, "#3a2a1c")
    b += g(path("M-30 0 L-24 -34 L24 -34 L30 0 Z", "#c9ced6") + ell(0, -34, 24, 6, "#f0f0f0"), 1250, 620)
    b += g(line(0, 0, 0, -50, "#bba070", 5) + path("M-6 -50 L26 -50 L22 -30 L-6 -30 Z", "#f2ece0"), 1180, 618, .9)
    return b


# ================================================================ 505
def b5_boats_and_vendors():
    b = sky_day("#6aa0d4", "#e6f0f4", 520) + cloud(300, 120, 1.3, o=.8) + cloud(1100, 80, 1.0, o=.7)
    b += hill(380, "#7a9a78", 2, 40) + b5_terraces(380, 520, 4, x0=-50, x1=W + 50)
    b += quay_houses(0, 1600, 520, 5)
    b += sea(520, "#3d88b8", "#1e5a8a", seed=9, waves=40)
    # the frigate's hull at the left, a dark wall of the ship with gun ports
    b += path("M-40 120 L520 160 L560 520 L-40 540 Z", "#1c1c22") + path("M-40 300 L540 320 L546 334 L-40 316 Z", "#e6d9a0") + "".join(rect(40 + i * 120, 380, 58, 40, "#0a0a0e") for i in range(4))
    b += rect(-40, 90, 620, 30, "#3a2a1c") + "".join(rect(i * 70, 40, 8, 60, "#3a2a1c") for i in range(-1, 9))
    b += line(300, 0, 300, 100, "#8a7a60", 4) + line(200, 0, 390, 110, "#8a7a60", 3)
    # far boat
    po = lambda x, y, **k: b5_port(x, y, **k)
    b += b5_boat(900, 560, .5, 1, po(-60, -14, s=1.0, sit=True) + po(70, -14, sit=True, s=1.0), hull="#e0d8c0", band="#3a7a5a")
    b += b5_basket(840, 536, .5)
    # middle boat: fruit vendor standing, holding up oranges
    b += b5_boat(1260, 650, .8, -1, b5_port(0, -18, 1.0, arm=[(40, 20), (64, -34)]) + b5_port(-120, -18, 1.0, 1, sit=True, shirt="#d8483a") + b5_basket(100, -18, 1.2) + b5_bananas(150, -20, 1.2), hull="#d8c8a0", band="#2a5a8a")
    # the harbour captain's boat: black coat, cocked hat, dignified, with rowers
    cap = man(0, -16, 1.0, 1, coat="#1c1c26", trousers="#1c1c26", hair="#3a2a20", moust="#3a2a20", wide=1.1) + path("M-34 -300 L42 -300 L20 -330 L-12 -330 Z", "#15151a") + rect(-38, -302, 82, 8, "#15151a") + circ(0, -298, 5, GOLD)
    b += b5_boat(560, 770, 1.0, 1, b5_port(-130, -16, sit=True, coat="#d8483a") + b5_port(120, -16, 1.0, -1, sit=True) + cap, hull="#d8d4c8", band="#a8383a")
    # a small boat with a boy and lemons near the right front
    b += b5_boat(1330, 840, .75, 1, b5_port(0, -14, .9, 1, sit=True, shirt="#f0d060") + b5_basket(110, -14, 1.3, "#f0d040"), hull="#c4b28c", band="#3a7a5a")
    return b


# ================================================================ 506
def b5_landing_surf():
    b = sky_day("#78aad8", "#f2ead2", 470) + cloud(1200, 110, 1.3, o=.8) + cloud(300, 170, .9, o=.6)
    b += hill(250, "#7a9a9a", 2, 30) + hill(330, "#5f8a56", 8, 40) + b5_terraces(330, 500, 3, x0=700, x1=W + 50)
    b += quay_houses(780, 1620, 500, 6)
    b += b5_palm(1420, 520, 230) + b5_palm(1180, 510, 170)
    b += sea(470, "#4a98c0", "#2a6a98", seed=13, waves=24, h=250)
    b += frigate(300, 520, .34, 1, sails=False)
    # the surf and the dark shingle beach in a diagonal
    b += path("M0 640 Q500 560 1100 620 Q1400 640 1600 600 L1600 900 L0 900 Z", "#5a5048")
    b += path("M0 700 Q500 640 1100 690 Q1400 710 1600 680 L1600 900 L0 900 Z", "#6e6256")
    r = R(5)
    b += "".join(ell(r.uniform(0, W), r.uniform(720, 890), r.uniform(8, 20), r.uniform(4, 8), r.choice(["#8a7e70", "#4a423a", "#7a6e60"])) for _ in range(90))
    b += path("M0 640 Q500 560 1100 620 Q1400 640 1600 600", "none", "#ffffff", 14, op(.85)) + path("M0 660 Q500 584 1100 646 Q1400 666 1600 626", "none", "#ffffff", 6, op(.5))
    b += path("M0 640 Q500 560 1100 620 Q1400 640 1600 600 L1600 560 L0 560 Z", "#3d88b8", e=op(.0))
    # the boat jumped up onto the shingle, bow raised; two bare-legged boatmen push it
    boat = b5_boat(0, 0, 1.0, 1, "", hull="#d8d0b8", band="#2a5a8a", oars=False)
    b += f'<g transform="rotate(-8 520 790)">{g(boat, 520, 790, 1.3)}</g>'
    b += b5_port(250, 830, 1.1, 1, arm=[(26, 40), (60, 60)], arm2=[(16, 50), (50, 60)], coat="#e8e0cc", trousers="#c8c0a8")
    b += b5_port(830, 760, .9, -1, arm=[(26, 40), (60, 60)], arm2=[(16, 50), (50, 60)], coat="#d8483a")
    # the party stepping ashore: the baron gives a hand, Goncharov (white jacket) walks unsteadily, an officer behind
    b += baron(1050, 800, .95, -1, arm=[(30, 40), (70, 70)])
    b += goncharov(1250, 860, 1.1, -1, kind="white", arm=[(40, 20), (84, 6)], arm2=[(-36, 20), (-62, 8)], tilt=4)
    b += officer(1450, 830, 1.0, -1, arm=[(20, 50), (36, 90)])
    return b


# ================================================================ 507
def b5_idle_street():
    b = sky_day("#78aad8", "#f4ecd6", 520) + hill(260, "#7a9aa0", 4, 30) + b5_terraces(260, 400, 6)
    b += quay_houses(0, 1640, 560, 7, cols=("#f2e4c4", "#e8c8a0", "#d8e0c8", "#ecd2b0", "#f0d8d0"), roofs=("#b45a3c", "#a24a38", "#c26a46"))
    b += rect(0, 556, W, 344, "#c8b896") + path("M0 640 L1600 620 L1600 900 L0 900 Z", "#b8a888") + "".join(line(0, 680 + i * 50, W, 664 + i * 50, "#9a8a6a", 2, op(.5)) for i in range(5))
    # plane trees and oleanders along the boulevard
    b += tree(120, 640, 460, trunk="#6a5a48", leaf=("#5a8a40", "#6a9a4a", "#4a7a36"), seed=3) + tree(1500, 640, 440, trunk="#6a5a48", leaf=("#5a8a40", "#6a9a4a", "#4a7a36"), seed=8)
    b += "".join(circ(x, 650, 16, c) for x, c in ((60, "#e86a8a"), (200, "#f0a0b0"), (1440, "#e86a8a"), (1560, "#f0a0b0")))
    # three Englishmen frozen with umbrellas, staring
    for x, y, sc in ((360, 760, 1.0), (470, 790, 1.04), (580, 760, 1.0)):
        b += englishman(x, y, sc, 1, beard=("#9a7a50", 18), arm=[(10, 50), (14, 100)])
        b += b5_umbrella(x + 14 * sc, y - 262 * sc + 100 * sc, sc)
    # the idle colourful Portuguese crowd at the right
    for x, y, sc, fl, col in ((900, 770, .96, -1, "#d8483a"), (1010, 790, 1.0, 1, "#3a7a5a"), (1130, 770, .96, -1, "#f0d060"), (1250, 800, 1.04, 1, "#3a5a9a"), (1350, 770, .94, -1, "#e8e0cc")):
        b += b5_port(x, y, sc, fl, coat=col)
    # Goncharov and a naval officer walking and staring left at the Englishmen
    b += goncharov(740, 870, 1.15, -1, kind="white", arm=[(20, 60), (30, 96)])
    b += officer(1220, 880, 1.15, -1)
    return b


# ================================================================ 509
def b5_guides_and_palanquin():
    b = sky_day("#78aad8", "#f6efd8", 520) + hill(300, "#6f9a6a", 4, 40) + b5_terraces(300, 520, 6, x0=800, x1=W + 50)
    b += rect(0, 520, W, 380, "#d8cdb2") + "".join(rect(i * 120, 640 + (i % 2) * 10, 118, 6, "#b8aa8a", 0, op(.6)) for i in range(14))
    # the consul's stone wall with an open arched gate and a big tree
    b += rect(0, 250, 780, 400, "#b8ab94") + "".join(rect(20 + (i % 6) * 120, 270 + (i // 6) * 60, 110, 52, "#a89c84", 0, op(.5)) for i in range(18))
    b += path("M230 640 L230 420 Q330 330 430 420 L430 640 Z", "#2a2218") + path("M230 640 L230 420 Q330 330 430 420", "none", "#6a5a48", 14) + path("M250 620 L250 440 Q330 370 410 440 L410 620 Z", "#4a6a3a")
    b += tree(120, 640, 520, trunk="#5a4a38", seed=5) + tree(660, 640, 420, trunk="#5a4a38", seed=9)
    # the consul at the gate: dark coat, kind face, pointing the way
    b += englishman(340, 810, 1.1, 1, hat=False, coat="#3a3a48", hair="#1c1c20", beard=None, arm=[(30, 40), (86, 20)])
    b += goncharov(560, 860, 1.12, -1, kind="white", arm=[(20, 50), (20, 90)])
    # the palanquin is brought; bearers; the guides with saddle horses
    b += b5_hammock(900, 850, .75, 1, rider=False)
    b += b5_port(1150, 860, 1.05, -1, coat="#d8483a", arm=[(30, 40), (70, 20)])
    b += horse(1480, 720, .62, -1, "#6a3c24") + b5_port(1330, 780, .9, -1, coat="#3a7a5a", arm=[(30, 40), (60, 20)])
    b += officer(1000, 560, .55, -1) + horse(1250, 560, .4, -1, "#8a5a38")
    return b


# ================================================================ 510
def b5_palanquin_up_the_hill():
    b = sky_day("#78aad8", "#f2ecd4", 480) + cloud(1200, 150, 1.4, o=.8) + cloud(300, 90, 1.0, o=.7)
    b += hill(300, "#7a9aa8", 3, 30) + b5_terraces(280, 520, 4, x0=-50, x1=W + 50) + b5_sea_far(420)[0:0]
    b += b5_villa(260, 400, .8) + b5_villa(1280, 430, .9, "#f6d8c0") + b5_palm(1450, 470, 210) + b5_palm(1520, 450, 160)
    # steep paved road climbing to the right, walls and vines on both sides
    b += path("M-40 900 L-40 700 L1700 330 L1700 900 Z", "#8a8472") + path("M-40 780 L1700 410 L1700 440 L-40 810 Z", "#a89e86") + "".join(line(-40 + i * 160, 900 - i * 40, 60 + i * 160, 700 - i * 40, "#6a6454", 3, op(.4)) for i in range(11))
    b += path("M-40 640 L1700 300 L1700 330 L-40 700 Z", "#e8dcc0") + path("M-40 640 L1700 300 L1700 280 L-40 620 Z", "#c8b890")
    for i in range(7):
        b += g(tree(0, 0, 150, trunk="#5a4a38", leaf=("#4a7a36", "#5a8a40", "#3a6a2e"), seed=i), 100 + i * 230, 640 - i * 48, 1.0)
    # the carriers: two tall bearers with the pole on their shoulders, Goncharov lying in the hammock between
    inner = b5_hammock(0, 0, 1.08, 1, rider=True, rs=.85)
    carr = b5_port(-270, 0, 1.2, 1, coat="#e8e0cc", arm=[(30, 30), (60, 10)], arm2=[(10, 40), (50, 30)]) + b5_port(270, 0, 1.2, 1, coat="#d8483a", arm=[(30, 30), (60, 10)], arm2=[(10, 40), (50, 30)])
    b += f'<g transform="rotate(-11 800 820)">{g(inner + carr, 800, 820, 1.0)}</g>'
    # a boy runs beside, asking
    b += b5_port(1230, 800, .62, -1, coat="#d8483a", moust=None)
    return b


# ================================================================ 512
def b5_bella_vista():
    b = b5_mountain_panorama()
    b += path("M-40 470 L120 330 L230 400 L360 250 L520 410 L640 330 L800 450 L800 480 L-40 480 Z", "#6a7aa8") + path("M800 480 L930 380 L1050 440 L1200 310 L1340 420 L1480 360 L1640 440 L1640 480 Z", "#7a8ab4") + cloud(380, 280, .7, o=.7) + cloud(1220, 330, .6, o=.6)
    b += hill(450, "#5a8a5a", 9, 40) + b5_terraces(440, 600, 3, x0=-50, x1=W + 50, cols=("#4c7a34", "#5d8a3c"))
    b += b5_villa(1250, 560, .6) + b5_villa(1380, 590, .5, "#f6d8c0")
    b += path("M0 620 Q300 560 700 600 Q1100 640 1600 580 L1600 900 L0 900 Z", "#4c7a3a") + tufts(5, 640, 880, 70, "#2f5a2a")
    b += path("M0 700 Q400 660 900 700 Q1300 730 1600 690 L1600 900 L0 900 Z", "#5d8a42")
    b += g(sea(0, "#3d78b0", "#6aa0d0", seed=3, waves=0, h=60), 0, 410, 1) + frigate(1000, 470, .14, 1, sails=True)
    b += "".join(circ(x, 760 + (i % 3) * 20, 5, c) for i, (x, c) in enumerate(((100, "#e86a8a"), (180, "#f0d060"), (260, "#fff"), (1340, "#e86a8a"), (1420, "#f0d060"), (1500, "#fff"))))
    # the empty palanquin on the grass; Goncharov standing at the edge, hat in hand, enchanted; bearers bowing
    b += path("M120 880 L560 880", "none", "#6a4a2a", 12, op(.0))
    b += goncharov(840, 860, 1.25, 1, kind="white", arm=[(30, 40), (80, 10)], arm2=[(20, 60), (40, 100)])
    b += b5_port(1120, 880, 1.15, -1, coat="#e8e0cc", arm=[(10, 60), (-10, 100)], tilt=10) + b5_port(1260, 880, 1.15, -1, coat="#d8483a", arm=[(10, 60), (-10, 100)], tilt=10)
    return b


# ================================================================ 513
def b5_tavern_madeira():
    b = rect(0, 0, W, 640, "#d8c6a0") + rect(0, 0, W, 90, "#6a4a2c")
    b += "".join(rect(i * 150, 90, 14, 550, "#6a4a2c") for i in range(11)) + rect(0, 640, W, 260, "#7a5c3c") + "".join(line(0, 700 + i * 50, W, 700 + i * 50, "#5a3c24", 3, op(.5)) for i in range(5))
    # the open door at the right: sunlit vineyard
    b += rect(1180, 160, 340, 480, "#4a3220") + vgrad(1200, 180, 300, 460, "#9ec8e8", "#e6f0d0") + path("M1200 640 L1200 470 Q1350 420 1500 470 L1500 640 Z", "#5d8a3c") + path("M1200 520 Q1350 480 1500 540 L1500 640 L1200 640 Z", "#6f9a44") + path("M1200 570 Q1350 540 1500 590 L1500 640 L1200 640 Z", "#4c7a34") + path("M1200 520 Q1350 480 1500 540", "none", "#34502a", 3)
    b += rect(1380, 140, 6, 30, "#4a3220")
    # shelves with jugs, barrels
    b += rect(100, 240, 520, 14, "#4a3220") + "".join(path(f"M{x} 240 Q{x-24} 190 {x-14} 150 L{x+14} 150 Q{x+24} 190 {x} 240 Z", c) for x, c in ((160, "#a8603a"), (240, "#c89048"), (330, "#a8603a"), (420, "#6a4a30"), (520, "#c89048")))
    for x in (130, 330):
        b += g(ell(0, 0, 90, 118, "#8a5a30") + "".join(path(f"M-82 {y} Q0 {y+12} 82 {y}", "none", "#4a3220", 8) for y in (-60, -10, 40)) + circ(0, -10, 16, "#3a2a1c"), x + 20, 640, 1.0) if False else ""
    b += g(ell(0, -110, 100, 120, "#8a5a30") + "".join(path(f"M-92 {y} Q0 {y+14} 92 {y}", "none", "#4a3220", 9) for y in (-190, -130, -70, -20)) + circ(0, -100, 14, "#3a2a1c"), 150, 700, 1.0)
    # the bench and table: bearers drink at the left, Goncharov sits on the bench
    b += rect(430, 590, 520, 30, "#8a5a30") + rect(470, 620, 24, 70, "#6a4a2c") + rect(880, 620, 24, 70, "#6a4a2c")
    b += b5_port(560, 700, 1.1, 1, sit=True, coat="#e8e0cc", arm=[(30, 40), (66, 10)], seat="#8a5a30") + b5_port(710, 700, 1.1, 1, sit=True, coat="#d8483a", arm=[(30, 40), (66, 10)], seat="#8a5a30")
    b += cup(660, 560, .9)
    b += goncharov(830, 720, 1.1, 1, kind="white", sit=True, arm=[(30, 40), (70, 30)], seat="#8a5a30")
    # the host with a better jug, proud; and the beautiful Portuguese woman, smiling
    b += b5_port(1090, 880, 1.2, -1, coat="#f0ebe0", arm=[(40, 40), (70, 0)])
    b += g(path("M-14 0 L-18 -40 L18 -40 L14 0 Z", "#8a4a30") + path("M18 -30 q16 4 4 16", "none", "#8a4a30", 5) + ell(0, -40, 18, 5, "#6a2a18"), 1070, 600, 1.1)
    b += woman(1000, 880, 1.2, 1, dress="#b8483a", hair="#241810", style="bun", arm=[(30, 40), (60, 40)], arm2=[(10, 50), (20, 90)], tilt=-6)
    return b


# ================================================================ 514
def b5_consul_dinner():
    b = wall("#d9c8a4", "#cdb88c", floor="#6a4a30", fy=600)
    # tall window with the garden and evening light, a coloured tablecloth
    b += window(1160, 120, 300, 320, sky=("#9fc2e0", "#f6d8a0"), rain=False, curtain="#a8483a", garden=True)
    b += frame(180, 150, 220, 170, "#5a6a58") + frame(460, 170, 140, 110, "#6a5a48")
    b += lamp(800, 200 + 4, .0, halo=False) if False else ""
    b += rect(150, 524, 1300, 18, "#f6f1e4")
    # diners behind the table (seated; the table hides their legs): consul, wife in black, her mother in black, son, Butakov, Goncharov
    seatc = "#6a4a30"
    b += man(300, 650, 1.0, 1, coat="#3a3a48", trousers="#2a2a34", hair="#1c1c20", moust="#1c1c20", sit=True, seat=seatc, arm=[(30, 50), (80, 60)])
    b += woman(480, 650, 1.0, 1, dress="#24202a", hair="#2a1c14", sit=True, seat=seatc)
    b += woman(640, 650, .95, 1, dress="#1c1a20", hair="#9a9a9a", sit=True, seat=seatc, style="bun")
    b += man(1160, 650, 1.0, -1, coat="#4a4a58", trousers="#2a2a34", hair="#2a1c14", sit=True, seat=seatc)
    b += officer(1000, 650, 1.0, -1, sit=True, seat=seatc, arm=[(30, 50), (60, 40)])
    b += goncharov(860, 650, 1.05, -1, kind="blue", sit=True, seat=seatc, arm=[(30, 50), (70, 40)])
    # the table in front: roast beef, cutlets, greens, a bottle and glasses of red tinto
    b += path("M150 540 L1450 540 L1475 700 L125 700 Z", "#ebe4d0") + path("M150 540 L1450 540", "none", "#c8bea4", 4)
    b += plate(520, 536, "#8a3a2a", 1.0) + plate(760, 536, "#8a3a2a", 1.0) + plate(1000, 536, "#b8602c", 1.0) + plate(1260, 536, "#6a8a3a", 1.0) + plate(350, 536, "#6a8a3a", 1.0)
    b += g(ell(0, 0, 100, 22, "#e8e0d0") + path("M-80 0 Q-70 -50 0 -54 Q70 -50 80 0 Z", "#7a3a22") + path("M-50 -30 Q0 -44 50 -30", "none", "#b8603a", 4), 640, 536, 1.0)
    b += g(path("M-14 0 L-14 -80 Q-14 -96 -6 -110 L-6 -146 L6 -146 L6 -110 Q14 -96 14 -80 L14 0 Z", "#2a1020") + rect(-14, -62, 28, 40, "#d8c8a0"), 880, 540, 1.0)
    b += g(path("M-12 0 L-14 -60 Q0 -70 14 -60 L12 0 Z", "#8a1830", e=op(.9)) + rect(-2, 0, 4, 20, "#d8d8e0") + ell(0, 22, 16, 4, "#d8d8e0"), 430, 570, .9) if False else ""
    for x in (580, 940, 1120, 400):
        b += g(path("M-12 0 L-14 -50 Q0 -58 14 -50 L12 0 Z", "#8a1830") + rect(-2, 0, 4, 22, "#d8d8e0") + ell(0, 22, 16, 4, "#d8d8e0"), x, 520, .9)
    # fruit bowl: bananas and oranges
    b += g(ell(0, 0, 60, 14, "#d8c8a0") + "".join(circ(dx, -10, 14, "#f0902a") for dx in (-30, -8, 16)) + path("M20 -10 Q40 -40 56 -20", "none", "#e0c040", 10), 700, 540, 1.0)
    return b


# ================================================================ 515
def b5_farewell_boat_dusk():
    b = vgrad(0, 0, W, 520, "#33375e", "#b8607c", "#f4b06a") + path("M0 330 Q200 250 380 300 L560 240 L700 320 L900 350 L1150 470 L1150 520 L0 520 Z", "#3a3458") + glow(300, 330, 200, "#ffcf70", .3)
    b += "".join(circ(x, y, 4, "#ffd27a") for x, y in ((80, 380), (140, 400), (230, 372), (310, 392), (420, 360)))
    b += sea(520, "#3a4a80", "#161e40", seed=21, waves=34, foam="#e8c0b0")
    b += path("M600 530 Q900 560 1200 530", "none", "#ffd8a0", 5, op(.45)) + path("M820 570 Q1000 590 1300 560", "none", "#ffd8a0", 4, op(.35))
    # the frigate lit up far ahead at the right
    b += frigate(1300, 560, .3, 1, sails=False) + lantern(1300, 470, .5)
    # the longboat with the party rowing out; sailors at the oars, Goncharov looks back at the island
    rowers = sailor(-120, -14, 1.0, 1, sit=True, arm=[(40, 10), (30, 50)]) + sailor(-10, -14, 1.0, 1, sit=True, arm=[(40, 10), (30, 50)])
    pas = goncharov(100, -14, 1.0, -1, kind="blue", sit=True, arm=[(20, 50), (50, 70)]) + officer(210, -14, 1.0, 1, sit=True) + baron(0, -14, 1.0, 1, sit=True) if False else ""
    pas = baron(100, -14, 1.0, 1, sit=True) + goncharov(200, -14, 1.0, -1, kind="blue", sit=True, arm=[(20, 50), (50, 70)]) + officer(-250, -14, 1.0, 1, sit=True) + line(260, -40, 260, -300, '#3a2a1c', 6) + lantern(260, -300, .6)
    b += b5_boat(620, 790, 1.0, 1, rowers + pas, hull="#d8d0b8", band="#2a5a8a")
    return b


SCENES_5 = [
    ("II", 47, "501_faddeev_wakes", b5_faddeev_wakes),
    ("II", 48, "502_madeira_rises", _h("b5_madeira_rises")),
    ("II", 50, "503_funchal_from_sea", _h("b5_funchal_from_sea")),
    ("II", 52, "504_roadstead_anchor", _h("b5_roadstead_anchor")),
    ("II", 53, "505_boats_and_vendors", b5_boats_and_vendors),
    ("II", 55, "506_landing_surf", b5_landing_surf),
    ("II", 58, "507_idle_street", b5_idle_street),
    ("II", 60, "508_consul_house_garden", _h("b5_consul_house_garden")),
    ("II", 61, "509_guides_and_palanquin", b5_guides_and_palanquin),
    ("II", 63, "510_palanquin_up_the_hill", b5_palanquin_up_the_hill),
    ("II", 66, "511_english_gardens_road", _h("b5_english_gardens_road")),
    ("II", 68, "512_bella_vista", b5_bella_vista),
    ("II", 72, "513_tavern_madeira", b5_tavern_madeira),
    ("II", 76, "514_consul_dinner", b5_consul_dinner),
    ("II", 79, "515_farewell_boat_dusk", b5_farewell_boat_dusk),
    ("II", 82, "516_island_astern", _h("b5_island_astern")),
]

PART_ART_5 = {}

FIGURES_5 = [
    {"part": "II", "after": 51, "art": "503_funchal_from_sea", "caption": "Funchal rising out of the sea", "caption_ru": "Фунчал, поднимающийся из моря"},
    {"part": "II", "after": 63, "art": "510_palanquin_up_the_hill", "caption": "Carried up the mountain in a palanquin", "caption_ru": "В паланкине на гору"},
    {"part": "II", "after": 69, "art": "512_bella_vista", "caption": "Bella vischta!", "caption_ru": "Bella vischta!"},
    {"part": "II", "after": 77, "art": "514_consul_dinner", "caption": "Dinner at the consul's, with red Madeira", "caption_ru": "Обед у консула, красная мадера"},
]

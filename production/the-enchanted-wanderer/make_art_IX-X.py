#!/usr/bin/env python3
"""Pictures for chapters IX and X of The Enchanted Wanderer: the Khivans and the fireworks of 'Talafa', the christening at the ice-hole, the escape over the steppe,
the Chuvash, the fishermen's fire, Father Ilya, freedom with a passport; the gypsy at the fair, the prince and his connoisseur, the stable, the goings-out.
Run from the book folder:  ../pipeline/.venv/bin/python make_art_IX-X.py"""
import math
import artlib
from art_common import *

SNOW, SNOW2 = "#e8edf2", "#c9d3de"
SHEEP = "#6a5440"          # Flyagin's sheepskin coat in his Tatar years


# ---------------------------------------------------------------- own helpers
def snow_ground(y, seed, top=SNOW, bot="#b9c6d4", grass="#8a7a5a", n=30):
    r = R(seed)
    b = vgrad(0, y, W, H - y, top, bot)
    for _ in range(14):
        x, yy = r.uniform(-100, W), r.uniform(y + 20, H)
        L = r.uniform(120, 340) * (1 + (yy - y) / 300)
        b += path(f"M{x:.0f} {yy:.0f} q{L/2:.0f} -{r.uniform(8, 18):.0f} {L:.0f} 0", "none", "#ffffff", 4, op(.55))
    b += tufts(seed + 1, y + 10, H - 20, n, grass)
    return b


def yurt(x, y, s=1.0, felt="#cdbb98", dark="#8a7658", lit=False, snow=True):
    """A Tatar felt tent; (x, y) = ground under its middle."""
    b = path("M-150 0 L-150 -110 C-150 -190 -60 -230 0 -232 C60 -230 150 -190 150 -110 L150 0 Z", felt)
    b += path("M-150 -110 C-80 -122 80 -122 150 -110", "none", dark, 6) + path("M-150 -60 C-80 -70 80 -70 150 -60", "none", dark, 5)
    b += path("M-120 -170 C-60 -196 60 -196 120 -170", "none", dark, 5) + rect(-14, -246, 28, 16, dark, 4)
    b += rect(-34, -112, 68, 112, "#ffbe5a" if lit else "#3a2a20", 4) + rect(-40, -118, 80, 10, dark, 3)
    if snow:
        b += path("M-112 -186 C-60 -222 60 -222 112 -186 C60 -206 -60 -206 -112 -186 Z", "#f2f5f8")
    return g(b, x, y, s)


def rider(x, y, s=1.0, flip=1, col="#6a3c24", who=None):
    """A horse with a rider; who(x, y, s, flip) draws the man (standing pose: legs hang down the flank)."""
    out = horse(x, y, s, flip, col)
    out += who(x - 14 * s * flip, y - 98 * s, s * .92, flip)
    return out


def khivan(x, y, s=1.0, flip=1, **k):
    """The black-bearded Khivan in the red robe and the pointed Persian cap."""
    k.setdefault("coat", "#a82424")
    top = (-100 if k.get("sit") else -140) - 122 - 40 - 30
    cap = g(path(f"M-26 {top+12} L4 {top-70} L36 {top+12} Z", "#3a1a1a") + rect(-28, top + 6, 66, 12, "#c8a040", 4), x, y, s, flip)
    return man(x, y, s, flip, hair="#16121a", style="bald", beard=("#16121a", 58), trousers="#3a2a2a", **k) + cap


def redhead(x, y, s=1.0, flip=1, **k):
    """The red-haired Khivan with his little boxes."""
    k.setdefault("coat", "#6a6448")
    b = man(x, y, s, flip, hair="#c0562a", style="short", moust="#c0562a", trousers="#3a3428", wide=.9, **k)
    return b


def chuvash(x, y, s=1.0, flip=1, **k):
    k.setdefault("coat", "#d8ceb4")
    top = (-100 if k.get("sit") else -140) - 122 - 40 - 32
    hat = g(path(f"M-30 {top+20} L-24 {top-22} L36 {top-22} L42 {top+20} Z", "#5a4a3a") + rect(-38, top + 14, 88, 10, "#4a3a2c", 4), x, y, s, flip)
    return man(x, y, s, flip, hair="#b8945a", style="short", beard=("#b8945a", 36), trousers="#4a4a52", **k) + hat


def peasant(x, y, s=1.0, flip=1, beard="#8a6a3a", **k):
    k.setdefault("coat", "#7a6a50")
    return man(x, y, s, flip, hair=beard, style="short", beard=(beard, 44), trousers="#5a5a62", **k)


def kneeler(x, y, s=1.0, flip=1, coat="#2b2a3a", trousers="#201d28", hair=BROWN, style="short", beard=None, moust=None, bow=0, arm=None, arm2=None,
            wide=1.0, shirt="#efe9dc", cap=None, low=False, cross=False):
    """A man kneeling (low=True: sitting back on his heels, for a deep bow); (x, y) = the ground under the knee; faces right. bow = degrees the body leans forward."""
    hip = -64 if low else -122
    sh = hip - 122
    if low:
        legs = limb(f"M-14 {hip} L46 -16 L-70 -12", trousers, 32) + ell(-78, -8, 22, 9, INK)
    else:
        legs = limb(f"M-8 {hip} L8 -16 L-96 -12", trousers, 32) + ell(-104, -8, 22, 9, INK)
    a2 = arm2 or [(-8, 62), (4, 112)]
    pts = lambda a: f"M0 {sh+16:.0f} L{a[0][0]} {sh+a[0][1]:.0f} L{a[1][0]} {sh+a[1][1]:.0f}"
    u = limb(pts(a2), coat, 23) + hand(a2[1][0], sh + a2[1][1])
    ww = 40 * wide
    u += path(f"M{-ww*.8:.0f} {sh+6:.0f} C{-ww*.4:.0f} {sh-16:.0f} {ww*.4:.0f} {sh-16:.0f} {ww*.85:.0f} {sh+8:.0f} C{ww*1.1:.0f} {sh+60:.0f} {ww*.9:.0f} {hip-30:.0f} {ww*.9:.0f} {hip+20:.0f} L{-ww:.0f} {hip+20:.0f} C{-ww:.0f} {hip-40:.0f} {-ww:.0f} {sh+40:.0f} {-ww*.8:.0f} {sh+6:.0f} Z", coat)
    u += path(f"M-4 {sh-8:.0f} L22 {sh-6:.0f} L15 {sh+46:.0f} Z", shirt)
    if cross:
        u += line(10, sh + 10, 10, sh + 40, GOLD, 2) + line(10, sh + 40, 10, sh + 62, GOLD, 5) + line(3, sh + 48, 17, sh + 48, GOLD, 5)
    hy = sh - 40
    u += head(6, hy, hair, style, beard, moust)
    if cap == "tatar":
        u += path(f"M-18 {hy-18} Q10 {hy-48} 40 {hy-18} Z", "#2a1c16") + rect(-18, hy - 22, 58, 7, "#c8a040")
    a = arm or [(14, 66), (22, 116)]
    u += limb(pts(a), coat, 24) + hand(a[1][0], sh + a[1][1])
    return g(legs + f'<g transform="rotate({bow} 0 {hip})">{u}</g>', x, y, s, flip)


def prostrate(x, y, s=1.0, flip=1, coat="#a8442c", seed=0):
    """An old Tatar lying on his face (bowed to the ground, knees under him)."""
    return kneeler(x, y, s, flip, coat=coat, trousers="#3a4a3a", hair="#d8d4c8", style="bald", beard=("#d8d4c8", 34), bow=58, cap="tatar",
                   arm=[(80, 25), (163, 38)], arm2=[(70, 30), (150, 50)])


def burst(x, y, r, col, seed, n=28, core="#fff6d8"):
    rr = R(seed)
    b = glow(x, y, r * 2.2, col, .55)
    for i in range(n):
        a = 2 * math.pi * i / n + rr.uniform(-.08, .08)
        L = r * rr.uniform(.6, 1.0)
        x2, y2 = x + L * math.cos(a), y + L * math.sin(a) + L * .12
        b += path(f"M{x + r*.15*math.cos(a):.0f} {y + r*.15*math.sin(a):.0f} Q{x + L*.7*math.cos(a):.0f} {y + L*.7*math.sin(a):.0f} {x2:.0f} {y2:.0f}", "none", col, 3, op(.85))
        b += circ(x2, y2, rr.uniform(3, 6), core)
    return b + circ(x, y, r * .12, core, op(.9))


def trail(d, col="#ff7a3a", w=6):
    return path(d, "none", col, w * 3, op(.18)) + path(d, "none", col, w, op(.85)) + path(d, "none", "#fff2c8", w / 3)


def fire_wheel(x, y, r, seed=3):
    rr = R(seed)
    b = glow(x, y, r * 3, "#ffb050", .7) + circ(x, y, r, "none", f'stroke="#ffd070" stroke-width="5"')
    for i in range(18):
        a = 2 * math.pi * i / 18
        px, py = x + r * math.cos(a), y + r * math.sin(a)
        L = rr.uniform(.6, 1.4) * r
        tx, ty = -math.sin(a), math.cos(a)
        b += path(f"M{px:.0f} {py:.0f} q{tx*L*.5 + math.cos(a)*L*.3:.0f} {ty*L*.5 + math.sin(a)*L*.3:.0f} {tx*L + math.cos(a)*L*.5:.0f} {ty*L + math.sin(a)*L*.5:.0f}", "none", "#ffcc66", 3, op(.85))
    return b + circ(x, y, 8, "#fff6d8")


def campfire(x, y, s=1.0, big=True):
    out = glow(x, y - 40 * s, 360 * s, "#ff9a3a", .6) if big else ""
    b = line(-60, -6, 60, 6, "#4a2e1c", 16) + line(-60, 8, 56, -8, "#3a2416", 16)
    b += path("M-40 -6 C-50 -60 -14 -80 -6 -140 C10 -96 30 -90 22 -60 C40 -80 46 -50 40 -6 Z", "#e8642a")
    b += path("M-24 -8 C-28 -46 -6 -60 0 -96 C12 -64 26 -50 22 -8 Z", "#ffb03a") + path("M-10 -8 C-12 -30 0 -40 4 -58 C10 -40 14 -24 10 -8 Z", "#fff0a0")
    return out + g(b, x, y, s)


def cart(x, y, s=1.0, load="sacks", seed=1, flip=1):
    """A peasant cart; (x, y) = ground under the middle; shafts point right."""
    r = R(seed)
    b = path("M-130 -120 L130 -120 L118 -70 L-118 -70 Z", "#7a5434") + line(-130, -120, 130, -120, "#5a3a22", 6)
    b += line(110, -96, 280, -150, "#5a3a22", 9) + line(100, -84, 280, -118, "#4a2e1c", 9)
    if load == "sacks":
        for i, dx in enumerate((-90, -30, 30, 90)):
            b += path(f"M{dx-34} -118 C{dx-40} -180 {dx+40} -180 {dx+34} -118 Z", r.choice(["#d8c490", "#cdb47c", "#e2d0a0"])) + path(f"M{dx-10} -176 l10 -16 l10 16", "none", "#a08858", 4)
    else:
        b += path("M-120 -118 C-100 -190 100 -190 120 -118 Z", "#8a6a3a")
        for _ in range(46):
            ax, ay = r.uniform(-104, 104), r.uniform(-170, -126)
            if abs(ax) < 110 - (ay + 170) * 0 and ay > -120 - (1 - (ax / 120) ** 2) * 60:
                b += circ(ax, ay, 12, r.choice(["#c8302c", "#d8482c", "#b82a30", "#e0a030", "#a8b83a"])) + circ(ax - 4, ay - 4, 3, "#ffffff", op(.4))
    for wx in (-80, 80):
        b += circ(wx, -46, 46, "none", 'stroke="#3a2618" stroke-width="10"') + circ(wx, -46, 9, "#3a2618")
        b += "".join(line(wx, -46, wx + 44 * math.cos(a), -46 + 44 * math.sin(a), "#3a2618", 5) for a in [k * math.pi / 4 for k in range(8)])
    return g(b, x, y, s, flip)


def booth(x, y, s=1.0, c1="#c84a3a", c2="#efe2c4"):
    b = rect(-110, -150, 220, 150, c2) + "".join(rect(-110 + i * 44, -150, 22, 150, c1, 0, op(.85)) for i in range(5))
    b += path("M-130 -146 L0 -230 L130 -146 Z", c1) + rect(-60, -80, 120, 80, "#3a2a24") + line(0, -230, 0, -262, "#3a2a24", 5) + path("M0 -262 L30 -252 L0 -242 Z", "#e8c050")
    return g(b, x, y, s)


def church(x, y, s=1.0, wall_="#ece6d8", dome="#3f6a7a"):
    b = rect(-120, -170, 240, 170, wall_) + rect(-60, -260, 120, 92, wall_) + path("M-70 -258 L0 -290 L70 -258 Z", "#7a8a90")
    b += path("M-40 -290 C-60 -330 -20 -360 0 -390 C20 -360 60 -330 40 -290 Z", dome) + line(0, -390, 0, -430, GOLD, 5) + line(-14, -416, 14, -416, GOLD, 5)
    b += path("M-140 -168 L0 -214 L140 -168 Z", "#7a8a90") + rect(-26, -90, 52, 90, "#5a4030", 20) + rect(-90, -130, 26, 46, "#4a4450", 10) + rect(64, -130, 26, 46, "#4a4450", 10)
    b += rect(130, -360, 70, 360, wall_) + path("M124 -358 L165 -420 L206 -358 Z", dome) + line(165, -420, 165, -456, GOLD, 4) + line(154, -444, 176, -444, GOLD, 4)
    return g(b, x, y, s)


def reeds(seed, x0, x1, base, n, col="#8a8a4a", hmin=80, hmax=200):
    r = R(seed)
    out = ""
    for _ in range(n):
        x = r.uniform(x0, x1)
        h = r.uniform(hmin, hmax)
        bend = r.uniform(-30, 30)
        out += path(f"M{x:.0f} {base} Q{x+bend*.3:.0f} {base-h*.6:.0f} {x+bend:.0f} {base-h:.0f}", "none", r.choice([col, "#6a6a36", "#a09a5a"]), 4)
        if r.random() < .35:
            out += ell(x + bend, base - h + 10, 6, 20, "#6a4a2a")
    return out


def icon(x, y, w=90, h=120, face="#e4b89a"):
    """A small icon: gilded board, a dark robe and a halo (no lettering)."""
    b = rect(x, y, w, h, "#b8862e", 4) + rect(x + 8, y + 8, w - 16, h - 16, "#3a2a24")
    b += circ(x + w / 2, y + h * .34, w * .26, "#e8c050") + ell(x + w / 2, y + h * .36, w * .13, h * .1, face)
    b += path(f"M{x+w*.2:.0f} {y+h-8:.0f} C{x+w*.22:.0f} {y+h*.55:.0f} {x+w*.78:.0f} {y+h*.55:.0f} {x+w*.8:.0f} {y+h-8:.0f} Z", "#8a2a2a")
    return b


def lectern(x, y, s=1.0):
    b = path("M-40 -150 L40 -150 L56 -190 L-56 -170 Z", "#6a2a2a") + rect(-10, -150, 20, 150, "#4a2e1c") + rect(-40, -8, 80, 10, "#4a2e1c")
    b += path("M-30 -176 L36 -190 L40 -180 L-26 -166 Z", "#e8dcc0") + line(-2, -178, 6, -180, GOLD, 10) + line(2, -192, 2, -168, GOLD, 4)
    return g(b, x, y, s)


def planks(x0, y0, x1, y1, col="#6a4a30", seed=1):
    r = R(seed)
    b = rect(x0, y0, x1 - x0, y1 - y0, col)
    for x in range(int(x0), int(x1), 60):
        b += line(x, y0, x, y1, "#00000040", 3) + rect(x + 4, y0, 50, y1 - y0, "#ffffff", 0, op(f"{r.uniform(0, .06):.2f}"))
    return b


def paper_sheet(x, y, rot, w=60, h=80):
    return f'<g transform="translate({x} {y}) rotate({rot})">' + rect(-w / 2, -h / 2, w, h, "#f4eedc", 3, 'stroke="#b8a888" stroke-width="2"') + circ(0, h / 2 - 16, 9, "#a83a3a") + "</g>"


def snowfall(seed, n=120, o=.8):
    r = R(seed)
    return "".join(circ(r.uniform(0, W), r.uniform(0, H), r.uniform(1.5, 4), "#ffffff", op(f"{r.uniform(.3, o):.2f}")) for _ in range(n))


# ---------------------------------------------------------------- chapter IX
def khivans_arrive():
    b = vgrad(0, 0, W, 560, "#5a6a88", "#b88a8a", "#e8b890") + glow(1300, 470, 300, "#ffd8a0", .55)
    b += hill(470, "#9aa4b8", 3, 18) + hill(520, "#b4bccc", 4, 14)
    b += snow_ground(540, 5)
    b += yurt(200, 600, .9, lit=True) + yurt(450, 570, .6) + yurt(640, 560, .45) + yurt(90, 640, 1.0, felt="#bba888")
    b += "".join(horse(x, y, s, f, c) for x, y, s, f, c in ((820, 590, .32, 1, "#5a3a26"), (900, 600, .3, -1, "#8a6a4a"), (760, 610, .28, 1, "#3a2a22"), (980, 586, .27, 1, "#6a4a30")))
    # Tatars and Flyagin watching on the left
    b += tatar(420, 830, .95, 1, arm=[(30, 50), (44, 100)]) + khan(560, 800, .9, 1, arm=[(24, 60), (60, 70)])
    b += flyagin_young(300, 880, 1.25, 1, coat=SHEEP)
    # the two strangers riding in from the right
    b += rider(1290, 800, 1.0, -1, "#3a2a22", lambda x, y, s, f: khivan(x, y, s, f, sit=True, arm=[(-10, 60), (30, 80)]))
    b += rider(1500, 760, .85, -1, "#a8783a", lambda x, y, s, f: redhead(x, y, s, f, sit=True))
    b += "".join(rect(1490 + i * 26, 594 - i * 4, 24, 20, "#7a5a3a", 3, 'stroke="#3a2a1c" stroke-width="2"') for i in range(3))
    return b + snowfall(9, 70, .6)


def talafa_night():
    b = starsky(11, 90, 640, "#05060f", "#161a34")
    b += trail("M300 640 C340 460 420 320 520 220", "#ff5a3a", 6) + burst(540, 200, 150, "#ff3a3a", 12, 34)
    b += trail("M1000 640 C1040 480 1120 360 1180 290", "#ffc040") + burst(1190, 270, 120, "#ffd84a", 13) + burst(900, 140, 90, "#6aa8ff", 14, 22, "#e8f4ff")
    b += glow(800, 520, 700, "#ff9a5a", .25)
    b += hill(600, "#1a1c2c", 21, 16) + path("M0 640 L1600 640 L1600 900 L0 900 Z", "#2a3044") + snow_ground(650, 22, "#4a5068", "#1c2030", "#3a3428", 18).replace(SNOW, "#4a5068")
    b += yurt(260, 730, .9, felt="#4a4038", dark="#2a221c") + yurt(560, 700, .6, felt="#3e3630", dark="#241c18") + yurt(1380, 760, 1.05, felt="#4a4038", dark="#2a221c", lit=True)
    # the herd bolting off into the dark
    for i, (x, y, s, c) in enumerate(((820, 760, .55, "#1a1416"), (930, 740, .5, "#2a1e18"), (1040, 770, .6, "#140f12"), (720, 720, .42, "#241a16"), (1120, 730, .44, "#2a201a"))):
        b += f'<g transform="rotate(-8 {x} {y})">' + horse(x, y, s, 1, c) + "</g>"
        b += "".join(circ(x - 80 * s - k * 22 * s, y - 10 - k * 6, 10 * s + k * 3, "#c8d0e0", op(.3)) for k in range(4))
    # a frightened face at the lit tent door
    b += g(head(0, 0, "#2c2018", "short", moust="#2c2018"), 1376, 650, .9, -1)
    return b


def fireworks_flyagin():
    b = starsky(31, 80, 600, "#080814", "#1c2240") + burst(1150, 170, 170, "#ffcc4a", 32, 40) + burst(420, 130, 90, "#ff5a6a", 33, 24)
    b += trail("M1020 600 C1040 420 1080 280 1140 190", "#ffcc4a")
    b += hill(560, "#1c2032", 34, 12) + snow_ground(600, 35, "#7a8098", "#2a3044", "#4a4030", 20)
    b += glow(760, 400, 560, "#ffb860", .3)
    b += yurt(150, 640, .8, felt="#5a5048", dark="#332a24") + yurt(1460, 640, .8, felt="#5a5048", dark="#332a24") + yurt(1260, 610, .5, felt="#4a4038", dark="#2a221c")
    # the old Tatars lying on their faces
    for x, y, s, c, f in ((260, 770, .75, "#a8442c", 1), (420, 860, .95, "#2c6a4c", 1), (1140, 800, .85, "#8a6a2a", -1), (1330, 870, 1.0, "#a8442c", -1), (1420, 740, .65, "#5a3a6a", -1)):
        b += prostrate(x, y, s, f, c)
    # Flyagin with the spinning fire wheel on a stick
    b += flyagin_young(760, 870, 1.45, 1, coat=SHEEP, arm=[(70, -10), (120, -100)], arm2=[(-40, 50), (-60, 100)])
    b += line(934, 330, 972, 250, "#3a2a1c", 8) + fire_wheel(980, 226, 52, 36)
    return b


def ice_hole():
    b = vgrad(0, 0, W, 520, "#8aa4c8", "#d8d8e0", "#f4dcc0") + glow(1350, 360, 260, "#fff0d0", .6)
    b += hill(430, "#b8c4d4", 41, 16) + hill(470, "#cdd6e2", 42, 12) + snow_ground(480, 43, n=24)
    # the frozen little river
    b += path("M0 640 C300 600 700 660 1000 620 C1250 590 1450 620 1600 600 L1600 700 C1400 720 1200 690 1000 720 C700 760 300 700 0 740 Z", "#a8c4dc")
    b += path("M0 660 C400 640 800 690 1200 650", "none", "#dfeaf4", 5, op(.7))
    b += ell(760, 690, 90, 24, "#1c3448") + ell(760, 686, 80, 18, "#2a4a64")
    # the missionary's little grave with its cross
    b += path("M1290 520 C1310 500 1390 500 1410 520 Z", "#d8dee6") + line(1350, 512, 1350, 430, "#5a3a24", 9) + line(1324, 452, 1376, 452, "#5a3a24", 8)
    b += yurt(160, 500, .55) + yurt(330, 486, .4)
    # the kneeling Tatars, a line of them
    for x, y, s, c, cr in ((1100, 830, .95, "#2c6a4c", True), (1250, 850, 1.0, "#8a6a2a", True), (1420, 870, 1.05, "#5a3a6a", False), (980, 790, .8, "#a8442c", True)):
        b += kneeler(x, y, s, -1, coat=c, trousers="#3a4a3a", hair="#2a1c16", style="bald", moust="#2a1c16", cap="tatar", bow=8, cross=cr,
                     arm=[(14, 50), (-2, 96)], arm2=[(-8, 50), (6, 96)])
    b += kneeler(850, 740, 1.0, -1, coat="#a8442c", trousers="#3a4a3a", hair="#2a1c16", style="bald", moust="#2a1c16", bow=24, arm=[(18, 50), (4, 96)])
    # Flyagin pouring water from a wooden ladle
    b += flyagin_young(560, 800, 1.35, 1, coat=SHEEP, arm=[(60, 30), (130, 10)], arm2=[(-10, 60), (10, 110)])
    b += path("M738 434 L790 440 Q800 470 780 476 L752 472 Q738 460 738 434 Z", "#8a5a30") + path("M770 476 q6 30 0 60 M786 474 q8 24 4 50", "none", "#cfe4f4", 4, op(.8))
    return b + snowfall(44, 40, .5)


def chuvash_horses():
    b = vgrad(0, 0, W, 560, "#8a9ab0", "#c8c8c0", "#e0d4b4")
    b += hill(480, "#a8a690", 51, 14) + hill(520, "#b8b294", 52, 10)
    b += vgrad(0, 540, W, 360, "#b8ac80", "#8a7a54") + "".join(ell(x, y, rx, 10, "#e8ecf0", op(.8)) for x, y, rx in ((200, 620, 90), (520, 700, 140), (1240, 660, 120), (900, 820, 160), (1450, 780, 80)))
    b += tufts(53, 560, 880, 60, "#6a5a3a")
    # the Chuvash on horseback with his five horses
    b += "".join(horse(x, y, s, 1, c) for x, y, s, c in ((520, 640, .5, "#8a5a30"), (380, 650, .48, "#3a2a22"), (640, 660, .52, "#c8b8a0"), (300, 680, .55, "#6a3c24")))
    b += rider(700, 780, .9, 1, "#5a3a26", lambda x, y, s, f: chuvash(x, y, s, f, sit=True, arm=[(40, 20), (90, -10)]))
    # Flyagin striding off on foot, with a staff, turning his back on him
    b += flyagin_young(1220, 860, 1.35, -1, coat=SHEEP, arm=[(30, 50), (50, 100)], arm2=[(-30, 40), (-60, 20)])
    b += line(1180, 520, 1150, 870, "#5a3a24", 9)
    b += path("M1600 860 C1500 800 1400 770 1260 760", "none", "#a89a70", 26, op(.35))
    return b


def fishermen_fire():
    b = vgrad(0, 0, W, 520, "#141a34", "#3a3a5a", "#8a5a5a") + "".join(circ(x, y, 2, "#f4efe0", op(.7)) for x, y in R(61).sample([(a * 37 % 1600, a * 53 % 300) for a in range(80)], 40))
    b += sea(470, 640, ("#3a3a58", "#1a1e30"), 62, .3)
    b += path("M1180 520 L1440 520 L1400 548 L1210 548 Z", "#2a1e1a") + line(1310, 520, 1310, 380, "#2a1e1a", 5)
    b += "".join(line(x, 460, x, 600, "#2a1e1a", 5) for x in (180, 330, 480)) + "".join(path(f"M{a} 470 Q{(a+150//1)+0} {540} {a+150} 470", "none", "#4a4030", 3) for a in (180, 330))
    b += "".join(line(180 + i * 15, 470 + (i % 2) * 6, 180 + i * 15, 560, "#4a4030", 1.5, op(.6)) for i in range(20))
    b += path("M0 620 C400 590 1100 610 1600 600 L1600 900 L0 900 Z", "#3a2e22") + reeds(63, 0, 300, 640, 50, "#4a4a2a") + reeds(64, 1350, 1600, 650, 40, "#4a4a2a")
    b += campfire(800, 790, 1.2)
    # the gang round the fire, Flyagin telling his story
    def log(x, y, w=150): return rect(x - w / 2, y - 100, w, 40, "#4a3220", 18)
    b += log(470, 840) + peasant(470, 840, 1.0, 1, beard="#3a2a1c", coat="#5a6a8a", sit=True, arm=[(40, 50), (80, 70)])
    b += log(1110, 850) + peasant(1110, 850, 1.0, -1, beard="#8a6a3a", coat="#8a3a2a", sit=True, arm=[(30, 60), (60, 80)])
    b += log(1290, 780, 130) + peasant(1290, 780, .85, -1, beard="#5a4a3a", coat="#4a5a4a", sit=True, arm=[(20, 70), (40, 110)])
    b += log(330, 770, 130) + peasant(330, 770, .82, 1, beard="#c8a060", coat="#6a5a40", sit=True)
    b += log(800, 700, 220) + flyagin_young(800, 700, 1.05, 1, coat=SHEEP, sit=True, arm=[(50, 10), (90, -40)], arm2=[(30, 50), (60, 70)])
    return b


def father_ilya():
    b = wall("#5a4a3a", "#4e3e30", "#3a281c", 640)
    b += glow(1000, 300, 500, "#ffc873", .35)
    b += icon(860, 120, 110, 150) + icon(1000, 100, 140, 190) + icon(1170, 120, 110, 150) + line(1060, 60, 1060, 96, "#2a1a14", 3) + glow(1070, 330, 60, "#ff8a4a", .8)
    b += path("M1050 300 L1090 300 L1080 330 L1060 330 Z", "#a82a2a") + circ(1070, 296, 5, "#ffd86a")
    b += window(160, 140, 260, 320, ("#8aa0c0", "#c8d0e0"), rain=False, seed=71, curtain=None)
    b += lectern(980, 720, 1.4)
    b += candle(1180, 470, 1.0) + rect(1160, 470, 40, 260, "#3a2818")
    # Father Ilya, old and stern, the stole over the penitent's head
    b += priest(820, 860, 1.35, 1, arm=[(50, 30), (120, 40)])
    b += kneeler(1020, 860, 1.3, -1, coat="#38465a", hair="#2c2018", style="short", moust="#2c2018", wide=1.3, bow=22, arm=[(14, 50), (40, 80)], arm2=[(10, 56), (30, 90)])
    b += path("M880 470 C920 470 950 480 976 500 L996 600 L960 610 L930 520 C910 506 896 500 880 500 Z", "#c8a040")
    return b


def free_with_passport():
    b = vgrad(0, 0, W, 560, "#8ec0e4", "#d4e8f0", "#f4ecd0") + glow(300, 160, 260, "#fff6d0", .6)
    b += hill(470, "#9ab07a", 81, 20) + hill(520, "#86a066", 82, 16)
    b += house(470, 540, .55, wall_="#e0d4b4", roof="#6a4a3a") + church(180, 540, .4) + "".join(tree(x, 560, h, seed=83 + i) for i, (x, h) in enumerate(((620, 150), (700, 120), (80, 140))))
    b += vgrad(0, 540, W, 360, "#7a9a4a", "#4e6a30") + tufts(84, 560, 880, 50, "#a8b860")
    b += path("M560 560 C620 620 820 700 1000 760 C1180 820 1360 860 1600 900 L1380 900 C1200 860 1020 820 860 770 C720 720 600 640 540 560 Z", "#c8b48a")
    # Flyagin, free, the passport in his hand, a bundle on a stick over his shoulder
    b += flyagin_young(1120, 860, 1.45, 1, arm=[(40, -40), (90, -110)], arm2=[(-30, 40), (-40, -20)])
    b += line(1076, 490, 960, 360, "#5a3a24", 8) + circ(950, 350, 30, "#a8442c") + path("M930 340 L970 340 L950 372 Z", "#8a3424")
    b += paper_sheet(1262, 346, -12, 70, 90)
    return b


# ---------------------------------------------------------------- chapter X
def gypsy_fair():
    b = vgrad(0, 0, W, 520, "#9cc4e4", "#e4ecf0", "#f4e8cc")
    b += hill(420, "#a4b48a", 91, 14) + church(1380, 470, .55) + "".join(booth(x, y, s, c) for x, y, s, c in ((260, 470, .7, "#c84a3a"), (520, 470, .6, "#3a6a8a"), (780, 470, .66, "#c8a03a"), (1080, 470, .6, "#5a8a4a")))
    b += vgrad(0, 460, W, 440, "#c8b888", "#8a7448")
    r = R(92)
    b += "".join(g(man(0, 0, 1, r.choice((1, -1)), coat=r.choice(["#6a4a3a", "#3a4a6a", "#8a3a2a", "#5a5a4a"]), hair=r.choice([BROWN, "#3a2a1c", "#a8844a"]), beard=(r.choice(["#5a4a3a", "#8a6a3a"]), 36)), x, 520, .3) for x in range(60, 1560, 95))
    # two carts side by side: millet behind, apples in front
    b += cart(560, 620, .8, "sacks", 93) + horse(840, 620, .62, 1, "#7a5a3a")
    b += cart(470, 820, 1.0, "apples", 94) + horse(820, 820, .85, 1, "#9a6a40")
    b += ell(948, 594, 9, 7, "#f4efe6")      # the fire-mark on the gypsy horse's forehead
    # the gypsy, the peasant, and Flyagin pointing at the forehead
    b += gypsy(1080, 700, 1.0, -1, arm=[(30, 40), (70, 20)], arm2=[(-20, 50), (-10, 100)])
    b += peasant(1240, 860, 1.05, -1, beard="#a8844a", coat="#8a7a5a", arm=[(10, 60), (20, 110)])
    b += flyagin_young(1430, 890, 1.35, -1, arm=[(50, 0), (120, -50)])
    return b


def prince_offer():
    b = vgrad(0, 0, W, 520, "#a8c8e0", "#e4ecf0", "#f0e4c8")
    b += hill(430, "#a8b48a", 101, 14) + church(240, 460, .45) + booth(560, 470, .55, "#3a6a8a") + booth(1450, 470, .6, "#c84a3a")
    b += vgrad(0, 460, W, 440, "#c4b080", "#8a7044") + tufts(102, 480, 880, 30, "#8a7a4a")
    # the horse line along a rail
    b += line(500, 560, 1400, 560, "#5a3a24", 8) + "".join(line(x, 556, x, 640, "#5a3a24", 8) for x in (520, 900, 1380))
    b += "".join(horse(x, 650, .55, 1 if i % 2 else -1, c) for i, (x, c) in enumerate(((640, "#6a3c24"), (800, "#3a2a22"), (980, "#a8783a"), (1160, "#5a3a26"), (1300, "#c8b8a0"))))
    # the prince holding out a banknote
    b += prince(560, 880, 1.25, 1, arm=[(50, 30), (120, 20)])
    b += f'<g transform="translate(714 520) rotate(-10)">' + rect(-34, -20, 68, 40, "#c8d4e8", 3, 'stroke="#6a7a9a" stroke-width="2"') + "</g>"
    b += flyagin_young(1000, 890, 1.45, -1, arm=[(20, 60), (10, 110)], arm2=[(-10, 60), (10, 110)])
    return b


def horse_lesson():
    b = vgrad(0, 0, W, 520, "#b0cce0", "#e6ecee", "#efe2c4")
    b += hill(420, "#a8b48a", 111, 14) + booth(260, 460, .55, "#c8a03a") + booth(1320, 460, .5, "#5a8a4a") + tree(1500, 480, 200, seed=112)
    b += vgrad(0, 450, W, 450, "#c8b484", "#8a7044")
    # a dealer in the distance twirling a horse for an officer
    b += horse(420, 560, .4, -1, "#5a3a26") + gypsy(330, 560, .4, 1, arm=[(30, 10), (60, -20)]) + prince(520, 570, .42, -1, coat="#5a6a7a")
    # the big lesson: Flyagin's hand on the horse's head, the prince listening
    b += horse(700, 880, 1.3, 1, "#8a5030")
    b += flyagin_young(1080, 890, 1.45, -1, arm=[(40, 20), (90, 0)], arm2=[(20, 40), (40, 80)])
    b += prince(1380, 880, 1.2, -1, arm=[(20, 40), (40, 80)], arm2=[(10, 50), (30, 70)])
    return b


def bad_horses():
    b = vgrad(0, 0, W, 520, "#c0d4e4", "#ecf0ec", "#f0e4c4")
    b += hill(440, "#a0ac80", 121, 14) + house(1300, 500, .5, wall_="#e2d8bc", roof="#5a6a4a") + tree(1050, 500, 160, seed=122)
    b += vgrad(0, 470, W, 430, "#b4a070", "#7a6440") + tufts(123, 490, 880, 26, "#6a5a3a")
    # the paddock fence
    b += line(0, 600, 1600, 590, "#6a4a30", 8) + line(0, 640, 1600, 630, "#6a4a30", 8) + "".join(line(x, 580, x, 660, "#5a3a24", 10) for x in range(40, 1600, 220))
    # the prince's sorry purchase: three drooping jades
    for x, y, s, c in ((300, 760, .78, "#8a7a6a"), (620, 740, .7, "#6a5a4a"), (180, 880, .9, "#a89070")):
        b += f'<g transform="rotate(4 {x} {y})">' + horse(x, y, s, 1, c) + "</g>"
    b += prince(1010, 880, 1.25, -1, arm=[(-60, 10), (-130, -20)])
    b += flyagin_young(1330, 890, 1.45, -1, arm=[(10, 40), (-10, 70)], arm2=[(10, 50), (30, 70)], tilt=-10)
    return b


def prince_stable():
    b = planks(0, 0, W, 660, "#7a5636", 131) + rect(0, 0, W, 60, "#4a3220")
    b += window(700, 110, 200, 160, ("#f4dcb0", "#fff0d0"), rain=False, seed=132, curtain=None, garden=False) + glow(800, 190, 300, "#fff0c8", .4)
    b += vgrad(0, 640, W, 260, "#8a6a40", "#4a3420") + "".join(path(f"M{x} {y} l{d} -14", "none", "#d8b860", 3) for x, y, d in zip(range(20, 1600, 37), [700 + (i * 53) % 180 for i in range(44)], [(-1) ** i * 18 for i in range(44)]))
    # stalls with horse heads looking out
    for x, c in ((120, "#6a3c24"), (420, "#2a1e18"), (1180, "#a8783a"), (1460, "#5a3a26")):
        b += rect(x - 120, 360, 240, 300, "#5a3e26") + rect(x - 120, 360, 240, 14, "#3a2818") + "".join(line(x - 120, 400 + k * 60, x + 120, 400 + k * 60, "#3a2818", 4) for k in range(4))
        b += g(path("M-30 0 L-20 -90 C-10 -130 40 -150 80 -130 L110 -90 L100 -70 L60 -80 L40 -40 L30 0 Z", c) + circ(40, -110, 5, INK) + path("M-20 -100 L-10 -150 L6 -110 Z", c), x, 380, 1.0)
    b += rect(560, 600, 120, 60, "#c8a860", 6) + path("M560 600 q60 -40 120 0", "#d8b870")
    # the prince in his little quilted coat, Flyagin by the oat bins
    coat = "#7a2a3a"
    b += prince(640, 890, 1.3, 1, coat=coat, arm=[(40, 30), (80, 10)], arm2=[(-10, 60), (0, 100)])
    b += "".join(line(615 + dx, 572, 612 + dx, 700, "#5a1a28", 3, op(.6)) for dx in (0, 25, 50))
    b += flyagin_young(1000, 890, 1.45, -1, arm=[(20, 50), (10, 100)], arm2=[(-20, 40), (-50, 20)])
    b += g(rect(-30, -24, 60, 40, "#5a3a24", 4) + rect(-30, -30, 60, 10, "#4a2e1c", 3) + circ(0, -6, 5, GOLD), 1086, 610, 1.0)
    return b


def goings_out():
    b = vgrad(0, 0, W, 560, "#2a2a4a", "#8a5a5a", "#e8a070") + glow(300, 500, 400, "#ffc080", .5)
    b += hill(480, "#4a4a5a", 141, 16) + hill(530, "#3a3a48", 142, 12)
    b += vgrad(0, 540, W, 360, "#5a4a3a", "#2a2018")
    b += path("M0 700 C300 640 600 600 900 590 C1100 584 1300 590 1600 600 L1600 640 C1300 630 1100 630 900 640 C600 660 300 720 0 780 Z", "#8a7454", e=op(.7))
    # the handsome horse being led away by its new owner, small on the road
    b += horse(300, 650, .5, -1, "#e8e0d4") + peasant(200, 660, .5, -1, beard="#5a4a3a", coat="#3a3a4a", arm=[(30, 20), (60, 10)])
    # the tavern with lit windows
    b += g(rect(-200, -200, 400, 200, "#4a3424") + path("M-230 -196 L0 -290 L230 -196 Z", "#2a1c14") + "".join(rect(dx, -150, 50, 60, "#ffc060") for dx in (-160, -60, 110)) + rect(10, -120, 70, 120, "#ffb050"), 1350, 640, 1.0)
    b += glow(1350, 540, 300, "#ffb860", .45) + line(1500, 460, 1560, 460, "#2a1c14", 5) + g(path("M0 0 L-20 50 L20 50 Z", "#3a3a3a") + rect(-24, 50, 48, 6, "#3a3a3a"), 1540, 462, .8)
    # Flyagin by the fence, pining after the horse
    b += line(500, 760, 1100, 750, "#3a2818", 9) + "".join(line(x, 720, x, 840, "#2a1c14", 10) for x in (540, 820, 1080))
    b += flyagin_young(760, 890, 1.45, -1, arm=[(-10, 50), (-40, 70)], arm2=[(-20, 50), (-50, 80)], tilt=6)
    return b


PICS = {
    "09a_khivans_arrive": khivans_arrive, "09b_talafa_night": talafa_night, "09c_fireworks": fireworks_flyagin, "09d_ice_hole": ice_hole,
    "09e_chuvash": chuvash_horses, "09f_fishermen_fire": fishermen_fire, "09g_father_ilya": father_ilya, "09h_free_with_passport": free_with_passport,
    "10a_gypsy_fair": gypsy_fair, "10b_prince_offer": prince_offer, "10c_horse_lesson": horse_lesson, "10d_bad_horses": bad_horses,
    "10e_prince_stable": prince_stable, "10f_goings_out": goings_out,
}

if __name__ == "__main__":
    import os
    os.makedirs("art", exist_ok=True)
    for n, f in PICS.items():
        artlib._ids[0] = 0
        open(f"art/{n}.svg", "w").write(svg(f()))
    print(len(PICS), "svg")

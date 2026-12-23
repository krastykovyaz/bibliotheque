#!/usr/bin/env python3
"""The Frigate Pallada, block 7 (III 41-69 + IV 1-17: the tropical calms, the Southern Cross, the arrival at the Cape, Simon's Bay).
People scenes here; the no-people scenes (Haiku) are in art_7h.py."""
from fp_common import *

try:
    import art_7h as H7      # (not H: H is the picture height of artlib)
except ImportError:
    H7 = None


def _h(name):
    f = getattr(H7, name, None)
    if f is None:
        def f():
            raise NotImplementedError(name)
    return f


# ---------------------------------------------------------------- helpers (prefix b7_)
def b7_hp(x, y, s, flip, dx, dy, tall=1.0):
    """absolute position of a hand given as arm=[.., (dx, dy)] of a standing figure."""
    return x + flip * dx * s, y + (-262 * tall + dy) * s


def b7_tilt(body, deg, sc=1.12, cx=800, cy=450):
    return f'<g transform="translate({cx} {cy}) rotate({deg}) scale({sc}) translate({-cx} {-cy})">{body}</g>'


def b7_bulwark(top, col="#6a4a2c", cap="#8a6a40"):
    b = rect(-10, top, W + 20, H - top + 10, col) + rect(-10, top - 14, W + 20, 20, cap, 4)
    b += "".join(line(-10, top + 40 + k * 56, W + 10, top + 40 + k * 56, "#3a2a1c", 3, op(.45)) for k in range(7))
    b += "".join(rect(60 + k * 260, top - 14, 10, 6, "#2a1c10") for k in range(6))
    return b


def b7_mast(x, top, bot, w=34, col="#4a3322", yards=((70, 360), (260, 300))):
    b = rect(x - w / 2, top, w, bot - top, col) + rect(x - w / 2, top, w * .3, bot - top, "#000", 0, op(.18))
    for yy, ln in yards:
        b += rect(x - ln / 2, top + yy, ln, 12, col) + rect(x - ln / 2, top + yy, ln, 4, "#000", 0, op(.15))
    b += rect(x - w * .9, bot - 36, w * 1.8, 36, "#3a2a1c")
    return b


def b7_sail(x, y, w, h, col="#efe6d0", sag=22, o=1.0):
    return path(f"M{x-w/2:.0f} {y} Q{x:.0f} {y+8:.0f} {x+w/2:.0f} {y} L{x+w/2-8:.0f} {y+h} Q{x:.0f} {y+h+sag:.0f} {x-w/2+8:.0f} {y+h} Z", col, e=op(o)) + \
        path(f"M{x-w/2:.0f} {y} Q{x:.0f} {y+8:.0f} {x+w/2:.0f} {y}", "none", "#9a8f78", 3) + \
        "".join(path(f"M{x+k*w/6:.0f} {y+4} L{x+k*w/6*.96:.0f} {y+h}", "none", "#bfb49a", 2, op(.6)) for k in (-2, -1, 0, 1, 2))


def b7_scale(y, y0=560, y1=880, s0=.7, s1=1.25):
    return s0 + (s1 - s0) * (y - y0) / (y1 - y0)


def b7_cap(x, y, s=1.0, flip=1, tall=1.0, col="#f4f4ec"):
    """a white naval cap (the captain's) on a standing figure."""
    sh = -262 * tall
    return g(ell(6, sh - 66, 31, 11, col) + ell(8, sh - 60, 27, 13, col) + rect(-23, sh - 54, 58, 6, "#1c1c22") + circ(10, sh - 56, 3, GOLD), x, y, s, flip)


def b7_flush(x, y, s=1.0, flip=1, tall=1.0, drops=True):
    """a hot red face and drops of sweat on a standing figure."""
    sh = -262 * tall
    b = ell(8, sh - 36, 22, 25, "#d0563e", op(.34))
    if drops:
        b += "".join(path(f"M{dx} {dy} q4 8 0 12 q-4 -4 0 -12 Z", "#bfe4f4", e=op(.9)) for dx, dy in ((-24, sh - 44), (-28, sh - 18), (30, sh - 52)))
    return g(b, x, y, s, flip)


def b7_smile(x, y, s=1.0, flip=1, tall=1.0):
    sh = (-140 - 112) * tall
    return g(path("M13 {a} Q22 {b} 31 {a} Z".format(a=int(sh - 38 + 14), b=int(sh - 38 + 26)), "#f8f4ec", "#3a1c16", 2), x, y, s, flip)


def b7_scope(x, y, s, flip, dx, dy, ln=84, up=-16):
    """a spyglass held at the hand (dx, dy) of a standing figure, pointing forward and up."""
    hx, hy = dx, -262 + dy
    return g(line(hx - 10, hy + 3, hx + ln, hy + up, "#5a3a1c", 11) + line(hx + ln - 2, hy + up, hx + ln + 20, hy + up - 3, "#c9a24c", 14) + line(hx - 14, hy + 4, hx - 6, hy + 2, "#c9a24c", 10), x, y, s, flip)


def b7_cock(x, y, s=1.0, flip=1):
    b = ell(0, -30, 24, 17, "#a8481c") + path("M-22 -34 Q-44 -64 -34 -78 Q-20 -54 -12 -40 Z", "#2a4a3a") + path("M18 -40 Q30 -62 28 -76", "none", "#a8481c", 10) + circ(30, -80, 10, "#a8481c")
    b += path("M26 -90 q6 -10 12 -2 q4 -8 8 0 q-2 8 -14 6 Z", "#c8281c") + path("M38 -80 l14 4 l-12 6 Z", "#e8b030") + circ(34, -82, 2, "#111") + line(-4, -14, -6, 0, "#d89a30", 4) + line(8, -14, 10, 0, "#d89a30", 4)
    return g(b, x, y, s, flip)


def b7_barrel(x, y, s=1.0, col="#7a5230"):
    return g(ell(0, -50, 46, 56, col) + "".join(path(f"M-44 {yy} Q0 {yy+12} 44 {yy}", "none", "#3a2412", 6) for yy in (-86, -50, -14)) + ell(0, -104, 36, 9, "#9a7048"), x, y, s)


def b7_gun(x, y, s=1.0, flip=1):
    b = path("M-60 0 L60 0 L52 -34 L-52 -34 Z", "#5a3c22") + circ(-36, 4, 18, "#3a2412") + circ(36, 4, 18, "#3a2412")
    b += path("M-70 -50 L90 -64 L96 -40 L-70 -22 Z", "#202026") + ell(96, -52, 10, 14, "#16161a") + rect(-72, -56, 16, 40, "#16161a", 4)
    return g(b, x, y, s, flip)


def b7_fish(x, y, s=1.0, rot=0, col="#c8d4e0"):
    b = ell(0, 0, 26, 7, col) + ell(6, 2, 18, 4, "#f0f4f8") + path("M-24 0 L-38 -8 L-36 8 Z", "#8aa0b8")
    b += path("M-2 -3 L-22 -26 Q-8 -22 6 -4 Z", "#dfe8f0", e=op(.75)) + path("M-2 3 L-20 26 Q-6 20 6 4 Z", "#dfe8f0", e=op(.6))
    return f'<g transform="translate({x:.0f} {y:.0f}) rotate({rot}) scale({s})">{b}</g>'


def b7_boat(x, y, s=1.0, flip=1, people="", hull="#c8d4dc", band="#b8483a", oars=True):
    b = ell(0, 26, 230, 14, "#0a2a4a", op(.28))
    if oars:
        b += line(-60, -46, -150, 30, "#7a5a38", 7) + line(70, -46, 150, 30, "#7a5a38", 7)
    b += people
    b += path("M-210 -48 Q-170 18 -20 26 Q150 24 230 -66 L212 -46 Z", hull) + path("M-210 -48 Q-170 18 -20 26 Q150 24 230 -66 L226 -52 Q130 -30 -20 -22 Q-160 -24 -204 -38 Z", band)
    b += path("M-210 -48 L226 -62", "none", "#7a5a38", 7)
    return g(b, x, y, s, flip)


def b7_tikhmenev(x, y, s=1.0, flip=1, **k):
    """Pyotr Alexandrovich Tikhmenev: plump, kind (as in block 2)."""
    return officer(x, y, s, flip, **{**dict(wide=1.2, hair="#8a6a44", moust=None), **k})


def b7_kridner(x, y, s=1.0, flip=1, **k):
    """Baron Kridner: fair, slim, a small moustache."""
    return baron(x, y, s, flip, **{**dict(hair="#c8a860", moust="#c8a860", wide=.92), **k})


def b7_straw(x, y, s=1.0, flip=1, tall=1.0, sit=False, ribbon="#3a6ac0"):
    sh = (-222 if sit else -262) * tall
    return g(ell(8, sh - 58, 62, 11, "#e2cf8c") + ell(8, sh - 72, 28, 18, "#d6c078") + rect(-20, sh - 70, 56, 8, ribbon), x, y, s, flip)


def b7_sea_day(y=420, c1="#3d88b8", c2="#1e5a8a", seed=9, waves=30):
    return sea(y, c1, c2, seed=seed, waves=waves)


def b7_mountains(y, seed=3):
    return hill(y, "#8a8a7a", seed, 50) + hill(y + 50, "#6e6a58", seed + 1, 40)


def b7_cactus(x, y, s=1.0):
    b = rect(-14, -110, 28, 110, "#4a7a3a", 12) + path("M14 -70 Q46 -70 46 -104", "none", "#4a7a3a", 20) + path("M-14 -54 Q-44 -54 -44 -86", "none", "#4a7a3a", 20)
    b += "".join(line(dx, dy, dx + 6, dy - 8, "#d8d0a0", 2) for dx, dy in ((-6, -90), (6, -70), (-4, -40), (8, -100), (44, -90), (-42, -72)))
    return g(b, x, y, s)


def b7_aloe(x, y, s=1.0):
    b = "".join(path(f"M0 0 Q{a*.4:.0f} -50 {a:.0f} -96", "none", "#6a8a5a", 14) for a in (-70, -40, -14, 14, 40, 70))
    return g(b, x, y, s)


# ================================================================ 701
def b7_trepak_on_deck():
    b = sky_dusk(430) + glow(1180, 430, 380, "#ffcf80", .65) + circ(1180, 418, 44, "#ffe3a0")
    b += deck(430, wood="#8a6440", sea_col=("#7a5a72", "#2c2850"))
    b += distant_ship(300, 392, .5, "#f0d8c0")
    b += rect(0, 0, W, 900, "#ff9a50", 0, op(.06))
    # the mast, shrouds, a lantern
    b += b7_mast(800, 0, 480, 36, yards=((90, 420),)) + "".join(line(800, 90 + k * 30, 800 + sg * (260 + k * 40), 440, "#2a1c10", 2, op(.6)) for sg in (-1, 1) for k in range(5))
    b += lantern(1100, 250, .8)
    crowd = []
    # the circle of men: (x, y, flip, kind)
    for x, y, f, k in ((340, 640, 1, "clap"), (470, 650, 1, "arms"), (1130, 645, -1, "clap"), (1280, 640, -1, "arms"), (240, 700, 1, "clap"), (1370, 700, -1, "clap")):
        crowd.append((y, x, f, k, b7_scale(y)))
    for x, y, f, k in ((480, 760, 1, "arms"), (330, 800, 1, "clap"), (1140, 770, -1, "clap"), (1290, 810, -1, "arms"), (640, 700, 1, "clap"), (980, 705, -1, "arms")):
        crowd.append((y, x, f, k, b7_scale(y)))
    for y, x, f, k, s in sorted(crowd):
        arm = [(30, 60), (56, 44)] if k == "clap" else [(36, -6), (70, -52)]
        arm2 = [(24, 66), (50, 56)] if k == "clap" else [(24, 70), (20, 104)]
        b += sailor(x, y, s * 1.02, f, arm=arm, arm2=arm2, coat=("#e8e8ec", "#b8c4d8", "#dcd4c0", "#e8e8ec")[int(x // 3) % 4], shirt=("#3f5f9a", "#4a7a5a", "#8a4a4a", "#3f5f9a")[int(x) % 4], hair=("#6a4a30", "#2a1c14", "#a88a58", "#5a3a22")[int(x // 7) % 4])
    # the accordion player on a barrel at the left
    b += b7_barrel(180, 790, 1.0)
    b += sailor(190, 700, 1.15, 1, sit=False, arm=[(40, 50), (70, 60)], arm2=[(30, 56), (60, 70)]) + g(rect(0, 0, 44, 30, "#5a2a1c", 3) + rect(4, 4, 36, 6, "#d8c890"), 250, 540, 1)
    # the dancer in the middle, whirling, arms thrown out, cap flying
    b += sailor(800, 850, 1.6, 1, arm=[(46, -14), (96, -56)], arm2=[(-40, -10), (-84, -60)], tilt=-8, shirt="#c8483a")
    b += g(ell(0, 0, 30, 10, "#e8e8ec") + rect(-26, -8, 52, 8, "#2a2a3a"), 890, 330, 1, 1)
    b += "".join(path(f"M{x} {y} l{dx} {dy}", "none", "#fff0c8", 4, op(.5)) for x, y, dx, dy in ((690, 820, -40, 8), (700, 850, -50, 6), (930, 840, 44, 6), (940, 870, 52, 4)))
    # the officers on the quarterdeck at the far right watching with a smile
    b += unkovsky(1490, 600, .62, -1) + b7_cap(1490, 600, .62, -1)
    return b


# ================================================================ 702
def b7_ded_and_flying_fish():
    b = sky_day("#6a9cd0", "#e6f0f4", 400) + sun(1250, 120, 54) + cloud(380, 150, 1.0, o=.7)
    b += b7_sea_day(400, "#3a8cc0", "#14507e", seed=5, waves=44)
    # flying fish flocks over the water, bonitos below
    r = R(11)
    for i in range(16):
        x = 700 + i * 54 + r.uniform(-20, 20)
        b += b7_fish(x, 470 + r.uniform(-60, 80) - i * 5, r.uniform(.8, 1.2), r.uniform(-16, 8))
    for x, y in ((1180, 650), (1260, 610), (1330, 680), (1390, 640)):
        b += ell(x, y, 46, 12, "#4a3a8a", op(.75)) + path(f"M{x-40} {y} l-22 -10 l4 14 Z", "#4a3a8a", e=op(.7)) + ell(x + 8, y + 5, 30, 5, "#d8dce8", op(.5))
    b += path("M1500 560 l22 -34 l8 34 Z", "#2a3042") + path("M1480 566 q30 -6 62 0", "none", "#e8f0f8", 4, op(.7))
    # the two men at the rail
    b += ded(430, 900, 1.8, 1, arm=[(40, -4), (100, -64)], arm2=[(-4, 62), (4, 112)], tilt=-8)
    b += b7_flush(430, 900, 1.8, 1)
    b += goncharov(960, 900, 1.7, -1, kind="white", arm=[(30, 56), (40, 20)], arm2=[(10, 70), (20, 100)], tilt=4)
    b += b7_bulwark(716)
    b += g(rect(-22, -44, 44, 44, "#6a4a2c") + ell(0, -44, 28, 8, "#8a6a40"), 700, 716, 1.0) if False else ""
    return b


# ================================================================ 704
def b7_piggy(x, y, s, flip, shirt="#3f5f9a", rider_shirt="#c8483a"):
    b = sailor(x - flip * 30 * s, y - 70 * s, s, flip, arm=[(30, -6), (64, -56)], arm2=[(-20, 0), (-50, -50)], shirt=rider_shirt, hair="#8a6a40")
    b += sailor(x, y, s, flip, arm=[(16, 70), (34, 96)], arm2=[(10, 76), (26, 104)], shirt=shirt)
    b += line(x - flip * 6 * s, y - 214 * s, x + flip * 30 * s, y - 120 * s, "#ece7d8", 26 * s) + line(x + flip * 30 * s, y - 120 * s, x + flip * 34 * s, y - 70 * s, "#ece7d8", 22 * s) + ell(x + flip * 46 * s, y - 64 * s, 22 * s, 8 * s, INK)
    return b


def b7_maslenitsa_piggyback():
    b = sky_day("#6a9cd0", "#e4f0f4", 430) + cloud(260, 130, 1.1, o=.75) + cloud(1350, 90, .9, o=.7)
    b += deck(430, wood="#a07a4c", sea_col=("#3a8cc0", "#14507e"))
    b += b7_mast(800, 0, 460, 36, yards=((60, 440),)) + b7_sail(800, 70, 380, 260, o=.95) + b7_sail(800, 200, 300, 200, o=.9)
    b += "".join(line(800, 120 + k * 30, 800 + sg * (300 + k * 40), 440, "#2a1c10", 2, op(.6)) for sg in (-1, 1) for k in range(5))
    # pairs circle the mast
    for x, y, f, sh, rs in ((420, 650, 1, "#3f5f9a", "#c8483a"), (1230, 640, -1, "#4a7a5a", "#3f5f9a"), (600, 800, 1, "#3f5f9a", "#d8a030"), (1050, 820, -1, "#7a4a8a", "#4a7a5a")):
        b += b7_piggy(x, y, b7_scale(y, 640, 820, .74, 1.1), f, sh, rs)
    b += sailor(190, 720, .95, 1, arm=[(30, 40), (66, 20)], arm2=[(10, 60), (40, 40)]) + sailor(1420, 720, .95, -1, arm=[(30, 40), (66, 20)], arm2=[(10, 60), (40, 40)])
    # Tikhmenev with the pancakes on a barrel, Goncharov amused on the quarterdeck stair at the right
    b += b7_barrel(1360, 900, 1.05) + g(ell(0, 0, 70, 16, "#e8e0d0") + "".join(ell(0, -8 - 6 * k, 56 - k * 2, 7, "#d09a48") for k in range(5)), 1360, 790, 1)
    b += b7_tikhmenev(1250, 900, 1.25, -1, arm=[(30, 60), (60, 70)], arm2=[(10, 76), (40, 100)])
    b += goncharov(170, 900, 1.35, 1, kind="white", arm=[(30, 20), (50, -30)], arm2=[(10, 60), (20, 90)], tilt=-6)
    return b


# ================================================================ 705
def b7_frigate_like_a_village():
    b = vgrad(0, 0, W, 900, "#f6efd8", "#fff8e4")
    # the white-hot sea and sky seen through the open side at the right
    b += rect(1020, 150, 600, 330, "#f4fbff") + rect(1020, 330, 600, 150, "#bfe0f0") + sun(1400, 200, 40, "#fff8d8")
    b += path("M1020 400 Q1300 380 1620 410", "none", "#ffffff", 3, op(.8))
    b += rect(0, 470, W, 430, "#e8d4a8")
    for k in range(9):
        b += line(0, 500 + k * k * 6, W, 500 + k * k * 6, "#c8ae7e", 2, op(.5))
    # the awning above: ridge and scallops, ropes
    b += path("M-20 -10 L1620 -10 L1620 150 Q1500 190 1400 150 Q1300 190 1200 150 Q1100 190 1000 150 Q900 190 800 150 Q700 190 600 150 Q500 190 400 150 Q300 190 200 150 Q100 190 0 150 L-20 150 Z", "#efe8d4")
    b += path("M-20 -10 L1620 -10 L1620 40 L-20 40 Z", "#d8cfb4") + "".join(line(k * 160, 40, k * 160 - 20, 160, "#bfb494", 3, op(.6)) for k in range(11))
    b += rect(1000, 30, 20, 500, "#6a4a2c", 0, op(.0))
    # guns along the left bulwark, the sailors resting between them
    b += rect(0, 400, 360, 90, "#c8ad7c", 0, op(.0))
    for i, (gx, gy, gs) in enumerate(((260, 620, .9), (110, 700, 1.1), (520, 590, .8))):
        b += b7_gun(gx, gy, gs, 1)
    for i, (x, y) in enumerate(((330, 700), (60, 790))):
        b += g(sailor(0, 0, 1.0, 1), x, y, 1.0 + i * .2) if False else ""
    # a man lying asleep with a cap over the face
    b += f'<g transform="rotate(-90 760 800)">{sailor(760, 800, 1.1, 1, arm=[(4, 66), (4, 112)])}</g>'
    # sewing men on stools
    b += sailor(470, 770, 1.15, 1, sit=True, seat="#7a5a38", arm=[(40, 70), (92, 96)], arm2=[(30, 80), (84, 106)], tilt=14) + path("M580 700 l40 40 l-52 -6 Z", "#f4f0e4")
    b += sailor(940, 830, 1.2, -1, sit=True, seat="#7a5a38", arm=[(40, 70), (92, 96)], arm2=[(30, 80), (84, 106)], tilt=14, shirt="#8a8a98") + path("M820 760 l-40 36 l52 0 Z", "#6a8aa8")
    # the smith forward at the anvil (small), the cock on deck
    b += g(rect(-22, -20, 44, 20, "#3a3a42") + rect(-8, 0, 16, 24, "#3a3a42") + path("M-30 -24 L50 -24 L40 -34 L-20 -34 Z", "#2a2a30"), 1220, 520, 1) + sailor(1170, 520, .6, 1, arm=[(30, 20), (70, -20)], shirt="#8a3a2a")
    b += b7_cock(1120, 760, 1.2, -1) + b7_cock(1230, 840, .9, 1)
    # Goncharov in white on a cane chair under the awning, a book on his knee, dozing
    b += goncharov(1380, 880, 1.45, -1, kind="white", sit=True, seat="#b89a60", arm=[(10, 90), (-40, 110)], arm2=[(0, 90), (-30, 120)], tilt=12)
    b += g(rect(-30, -8, 60, 12, "#6a2a2a") + rect(-26, -14, 52, 8, "#efe6d0"), 1330, 735, 1)
    b += b7_barrel(680, 640, .7)
    return b


# ================================================================ 706
def b7_menu_whispered_on_watch():
    b = sky_day("#6a9cd0", "#e6f0f4", 420) + cloud(260, 140, 1.1, o=.75) + cloud(1280, 100, 1.0, o=.7)
    b += deck(420, wood="#a07a4c", sea_col=("#3a8cc0", "#14507e"))
    # the fore-and-aft view: studding sails and the foremast far ahead
    b += b7_mast(800, 0, 430, 34, yards=((60, 400), (210, 330))) + b7_sail(800, 70, 360, 130, o=.97) + b7_sail(800, 224, 300, 120, o=.97)
    b += b7_sail(560, 60, 160, 280, "#f2ead6", 12, .92) + b7_sail(1040, 60, 160, 280, "#f2ead6", 12, .92) + line(640, 60, 640, 340, "#3a2a1c", 3)
    # sailors at the halyards (far)
    for x, y in ((420, 520), (480, 540), (1150, 520), (1210, 545)):
        b += sailor(x, y, .55, 1 if x < 800 else -1, arm=[(30, 40), (60, 20)])
    b += line(440, 440, 590, 360, "#4a3322", 4) + line(1190, 440, 1050, 360, "#4a3322", 4)
    # the captain in a white cap coming along the deck
    b += unkovsky(1290, 690, .95, -1, arm=[(14, 66), (22, 112)]) + b7_cap(1290, 690, .95, -1)
    # Tikhmenev whispering, Goncharov leaning to listen
    b += b7_tikhmenev(560, 900, 1.65, 1, arm=[(40, 20), (56, -22)], arm2=[(-4, 60), (4, 110)], tilt=6)
    b += goncharov(930, 900, 1.6, -1, kind="white", arm=[(30, 56), (44, 20)], arm2=[(10, 70), (20, 100)], tilt=-4)
    b += path("M610 486 q10 -16 24 -6", "none", "#fff", 0)
    return b


# ================================================================ 707
def b7_floating_chicken_coop():
    b = sky_day("#7aa8d8", "#f2ecd8", 420) + sun(1280, 150, 50) + cloud(500, 110, 1.2, o=.7)
    b += sea(420, "#4a98c8", "#1e6090", seed=6, waves=36)
    b += path("M1330 420 Q1340 520 1350 650", "none", "#fff2c0", 5, op(.3))
    # the coop afloat far to the right: a slatted crate with a sloping roof
    b += g(ell(0, 12, 70, 8, "#1e4a70", op(.5)) + rect(-40, -34, 80, 40, "#9a7a4a") + "".join(line(-40 + k * 14, -34, -40 + k * 14, 6, "#4a3a22", 3) for k in range(6)) + path("M-46 -34 L0 -56 L46 -34 Z", "#7a5a34"), 1160, 520, 1.25)
    # fish: flying fish and bonito
    r = R(4)
    for i in range(8):
        b += b7_fish(1330 + r.uniform(-120, 200), 470 + r.uniform(-30, 130), .8, r.uniform(-14, 6))
    b += ell(980, 640, 40, 11, "#4a3a8a", op(.7)) + ell(1050, 670, 40, 11, "#4a3a8a", op(.7))
    # the watchers at the rail: Goncharov, an officer with a glass, the Grandfather, the baron
    b += goncharov(190, 900, 1.5, 1, kind="white", arm=[(30, 56), (44, 20)], arm2=[(10, 70), (24, 96)])
    b += officer(420, 900, 1.55, 1, arm=[(40, 8), (64, -30)], arm2=[(4, 60), (14, 106)]) + b7_scope(420, 900, 1.55, 1, 64, -30)
    b += ded(660, 900, 1.5, 1, arm=[(40, 34), (84, 6)], arm2=[(0, 66), (10, 110)])
    b += b7_kridner(870, 900, 1.5, 1, arm=[(40, 8), (64, -34)], arm2=[(20, 40), (50, 20)]) + b7_scope(870, 900, 1.5, 1, 64, -34)
    b += b7_bulwark(716)
    return b


# ================================================================ 708
def b7_bathing_in_the_sail():
    b = sky_day("#6a9cd0", "#e8f2f6", 420) + cloud(300, 100, 1.0, o=.7)
    b += sea(470, "#2f88b8", "#12507c", seed=12, waves=56)
    # the lowered sail as a floating pool, a ring of tarred ropes
    b += path("M430 560 L1090 560 L1210 800 L330 800 Z", "#8ab8c8", e=op(.6)) + path("M430 560 L1090 560 L1210 800 L330 800 Z", "none", "#efe6d0", 10) + path("M430 560 L1090 560 L1210 800 L330 800 Z", "none", "#8a7a5a", 3)
    r = R(8)
    for x, y, f in ((520, 650, 1), (610, 700, -1), (700, 640, 1), (800, 720, -1), (900, 650, 1), (990, 710, -1), (1080, 760, 1), (460, 760, 1), (720, 770, 1), (860, 780, -1)):
        sc = .72 + (y - 640) / 240 * .26
        b += ell(x, y + 24, 50 * sc, 14 * sc, "#ffffff", op(.4))
        b += g(ell(0, 34, 44, 26, "#e8b896") + head(0, 0, r.choice(["#5a3a22", "#8a6a40", "#3a2a1c"]), "short"), x, y, sc * .9, f)
        if r.random() < .6:
            b += line(x + f * 30 * sc, y + 20, x + f * 56 * sc, y - 24 * sc, "#e8b896", 12 * sc) + ell(x + f * 62 * sc, y - 34 * sc, 18 * sc, 6, "#ffffff", op(.6))
    # the shark fin outside the sail and the pilot fish, a gap of safe water
    b += path("M1330 650 L1356 582 L1384 654 Z", "#2a3042") + path("M1300 664 q50 -14 110 0", "none", "#f0f6fa", 5, op(.8)) + "".join(path(f"M{x} {y} l22 5 l-22 5 Z", "#4a6a8a") for x, y in ((1288, 664), (1432, 674)))
    # the ship's side: sailors jump from the bulwark, the officer urges
    b += sailor(300, 330, .62, 1, arm=[(30, 40), (66, 20)]) + sailor(400, 330, .62, -1, arm=[(30, 40), (66, 20)]) + sailor(520, 330, .62, 1, arm=[(30, 40), (66, -30)]) + b7_tikhmenev(1250, 330, .66, -1, arm=[(40, 10), (76, -44)], arm2=[(0, 60), (10, 100)])
    b += path("M-20 230 L1620 230 L1620 480 Q800 540 -20 510 Z", "#1c1c22") + path("M-20 430 L1620 434 L1620 450 L-20 446 Z", "#e6d9a0")
    for k in range(8):
        b += rect(60 + k * 210, 350, 66, 40, "#0a0a0e")
    b += rect(-20, 220, W + 40, 18, "#8a6a40") + rect(-20, 238, W + 40, 18, "#6a4a2c")
    b += f'<g transform="rotate(150 700 570)">{sailor(700, 570, .85, 1, arm=[(30, -20), (60, -70)], arm2=[(-20, -20), (-50, -70)])}</g>'
    return b


# ================================================================ 710
def b7_southern_cross_rises():
    b = vgrad(0, 0, W, 560, "#0a0e30", "#26306a", "#8a5a7a") + path("M0 380 Q500 300 760 420 L760 560 L0 560 Z", "#c8707a", e=op(.35)) + path("M0 470 Q400 400 700 480 L700 560 L0 560 Z", "#f4a860", e=op(.4))
    r = R(3)
    b += "".join(circ(r.uniform(300, W), r.uniform(0, 330), r.uniform(1, 2.6), "#f4efe0", op(f"{r.uniform(.4, 1):.2f}")) for _ in range(90))
    # the Southern Cross (tilted) and the two pointers of Centaurus
    cx, cy = 1180, 190
    for dx, dy, rr in ((0, -100, 7), (0, 100, 8), (-62, 12, 6), (60, -18, 5)):
        b += glow(cx + dx, cy + dy, 46, "#fff6d8", .6) + circ(cx + dx, cy + dy, rr, "#fffbea")
    b += line(cx, cy - 100, cx, cy + 100, "#fff6d8", 1, op(.25)) + line(cx - 62, cy + 12, cx + 60, cy - 18, "#fff6d8", 1, op(.25))
    b += glow(1380, 330, 40, "#e8f0ff", .6) + circ(1380, 330, 6, "#fff") + glow(1450, 390, 36, "#e8f0ff", .6) + circ(1450, 390, 5, "#fff")
    b += sea(560, "#1a2a5a", "#080c24", seed=15, waves=26, foam="#9ad0e0")
    b += "".join(circ(r.uniform(0, W), r.uniform(580, 700), r.uniform(1.5, 3.5), c, op(f"{r.uniform(.4, .9):.2f}")) for c in ("#7af0c0", "#c8ffe8") for _ in range(30))
    # the rail, the lantern, two men looking up at the stars
    b += goncharov(400, 900, 1.6, 1, kind="white", arm=[(40, -4), (96, -60)], arm2=[(10, 70), (20, 100)], tilt=-16)
    b += officer(720, 900, 1.55, 1, arm=[(14, 66), (22, 112)], arm2=[(10, 70), (20, 100)], tilt=-14)
    b += b7_bulwark(724, "#4a3220", "#6a4a2c")
    b += lantern(1200, 640, .9)
    return b


# ================================================================ 712
def b7_letter_to_the_friend():
    b = rect(0, 0, W, 900, "#5a4026") + "".join(rect(0, y, W, 6, "#3a2814", 0, op(.7)) for y in range(60, 640, 80)) + rect(0, 640, W, 260, "#2e1e12") + rect(0, 636, W, 10, "#1c1208")
    # the porthole with the starry sky and the Cross
    cid = "ph7"
    b += circ(1180, 270, 140, "#6a4a24") + f'<defs><clipPath id="{cid}"><circle cx="1180" cy="270" r="124"/></clipPath></defs>'
    inn = rect(1050, 140, 260, 260, "#0c1238") + rect(1050, 290, 260, 110, "#16224a")
    r = R(2)
    inn += "".join(circ(r.uniform(1060, 1300), r.uniform(150, 290), r.uniform(1, 2.2), "#f4efe0") for _ in range(26))
    for dx, dy in ((0, -48), (0, 48), (-30, 6), (28, -8)):
        inn += glow(1190 + dx, 220 + dy, 26, "#fff6d8", .6) + circ(1190 + dx, 220 + dy, 4.5, "#fffbea")
    b += f'<g clip-path="url(#{cid})">{inn}</g>' + circ(1180, 270, 124, "none", 'stroke="#c79a4a" stroke-width="12"') + circ(1180, 270, 140, "none", 'stroke="#2a1c0c" stroke-width="5"')
    # the table, the lamp, the letter, a globe
    b += rect(330, 520, 640, 24, "#5a3a20") + rect(370, 544, 30, 270, "#3a2414") + rect(900, 544, 30, 270, "#3a2414") + rect(330, 546, 640, 40, "#2e1c10")
    b += lamp(800, 520, 1.1, "#c8603c") + rect(480, 508, 170, 14, "#efe6d0", 2) + line(500, 512, 630, 512, "#8a7a68", 2)
    b += g(ell(0, 0, 14, 5, "#2a2018") + rect(-8, -26, 16, 26, "#1a1a20") + path("M2 -26 L28 -88 L24 -90 Z", "#efe6d0"), 920, 520)
    b += g(circ(0, -60, 42, "#3a6a98") + path("M-20 -80 q14 -14 26 4 q-6 24 -16 22 Z", "#6a8a4a") + path("M10 -50 q18 -6 22 14 q-14 12 -22 -4 Z", "#8a9a5a") + ell(0, -60, 42, 10, "#000", op(.12)) + path("M-30 -6 Q0 14 30 -6", "none", "#c79a4a", 6) + rect(-3, -20, 6, 20, "#c79a4a") + ell(0, 0, 24, 6, "#6a4a24"), 1005, 518, .9)
    b += goncharov(560, 790, 1.35, 1, kind="white", sit=True, seat="#4a3220", arm=[(40, 74), (96, 100)], arm2=[(30, 80), (84, 110)], tilt=12)
    b += glow(800, 400, 620, "#ffc873", .22)
    return b


# ================================================================ 713
def b7_boredom_and_the_gale():
    b = rect(0, 0, W, 640, "#8a6a44") + "".join(rect(0, y, W, 6, "#6a4a2c", 0, op(.7)) for y in range(60, 640, 80)) + rect(0, 640, W, 260, "#4a3220") + rect(0, 636, W, 10, "#2e1e12")
    for cx in (200, 1400):
        b += circ(cx, 230, 104, "#6a4a24") + circ(cx, 230, 84, "#8a9aa4") + path(f"M{cx-84} 230 q40 -50 84 0 t84 0 L{cx+84} 314 L{cx-84} 314 Z", "#3f6a80", e=op(.75)) + circ(cx, 230, 84, "none", 'stroke="#c79a4a" stroke-width="9"')
    b += rect(200, 560, 1200, 30, "#6a4a2c") + rect(260, 590, 26, 200, "#3a2414") + rect(1310, 590, 26, 200, "#3a2414") + rect(180, 548, 1240, 18, "#efe6d0")
    # a hanging lamp swinging, a mug sliding, crumbs, a plate
    b += line(800, 0, 780, 130, "#2a1c10", 4) + lantern(780, 160, .9)
    b += cup(1010, 548, 1.0) + plate(620, 548, "#b8602c", .9) + g(path("M-16 0 L-12 -40 L12 -40 L16 0 Z", "#4a6a8a") + rect(-5, -58, 10, 20, "#4a6a8a"), 1200, 548, 1)
    # three glum men, each looking his own way
    b += ded(520, 800, 1.35, 1, sit=True, seat="#6a4a30", arm=[(10, 70), (60, 100)], arm2=[(0, 80), (40, 108)], tilt=8)
    b += goncharov(800, 800, 1.35, -1, kind="blue", sit=True, seat="#6a4a30", arm=[(30, 74), (60, 60)], arm2=[(10, 80), (30, 100)], tilt=12)
    b += officer(1100, 800, 1.35, -1, sit=True, seat="#6a4a30", arm=[(20, 70), (50, 50)], arm2=[(10, 80), (30, 100)], tilt=-6)
    b += rect(0, 548, W, 0, "#000")
    return b7_tilt(b, 4, 1.1)


# ================================================================ 714
def b7_red_roe_and_faddeev_bucket():
    b = sky_day("#8aa8c0", "#e0e8ec", 410) + cloud(300, 120, 1.2, "#f4f6f8", .8) + cloud(1200, 90, 1.0, "#f4f6f8", .7)
    b += sea(410, "#4a8aa0", "#1e5a78", seed=17, waves=34)
    # big patches of red roe
    r = R(6)
    for x, y, rx in ((1100, 480, 160), (1360, 560, 190), (880, 620, 130), (1230, 690, 150)):
        b += ell(x, y, rx, rx * .16, "#c8483a", op(.7)) + "".join(circ(x + r.uniform(-rx, rx) * .9, y + r.uniform(-8, 8), 2.4, "#e8644a") for _ in range(40))
    # a distant frigate with sails full
    b += frigate(1400, 470, .26, -1) if False else ""
    # a sailor at the back hauls up a bucket of the red roe
    b += sailor(1120, 760, 1.2, -1, arm=[(30, 40), (70, 20)], arm2=[(10, 70), (30, 100)])
    b += g(path("M0 0 L-8 -50 L48 -50 L40 0 Z", "#8a6038") + ell(20, -50, 28, 7, "#c8483a") + path("M-6 -50 Q20 -100 50 -50", "none", "#5a3a1c", 4), 1030, 860, 1.0)
    # Goncharov in a sheet-like robe being doused, shivering; Faddeev laughing, bucket high
    b += goncharov(540, 900, 1.7, 1, kind="white", arm=[(10, 70), (60, 86)], arm2=[(0, 76), (40, 100)], tilt=6, coat="#ece6d4")
    b += faddeev(790, 900, 1.65, -1, arm=[(50, -20), (100, -100)], arm2=[(30, 10), (84, -84)], tilt=-8)
    b += g(path("M-34 0 L-26 -60 L26 -60 L34 0 Z", "#8a6a44") + path("M-30 -52 Q0 -100 30 -52", "none", "#3a2a1c", 5), 618, 330, 1.1, 1, 'transform-origin="618 330"') if False else ""
    b += f'<g transform="rotate(-48 618 320)">' + g(path("M-34 0 L-26 -60 L26 -60 L34 0 Z", "#8a6a44") + path("M-30 -52 Q0 -100 30 -52", "none", "#3a2a1c", 5), 618, 330, 1.1) + '</g>'
    b += "".join(path(f"M{x} 330 Q{x+dx} 440 {x+dx*1.4:.0f} 600", "none", "#bfe4f4", 7, op(.7)) for x, dx in ((580, -6), (562, -4), (544, -2), (528, 0), (600, -8)))
    b += "".join(circ(540 + k * 14, 560 + (k % 3) * 20, 4, "#cfe8f6", op(.8)) for k in range(-4, 6))
    b += b7_smile(820, 900, 1.65, -1, 1.0)
    b += b7_bulwark(780, "#6a4a2c", "#8a6a40")
    return b


# ================================================================ 715
def b7_anchoring_under_the_mountain():
    b = vgrad(0, 0, W, 560, "#2c3258", "#b0607a", "#f4b06a")
    # the black mountain filling the right and top: "it climbs on us"
    b += path("M360 560 L420 380 L560 300 L660 120 L820 0 L1620 0 L1620 560 Z", "#2a2a34") + path("M660 120 L820 0 L1000 0 L900 160 L1000 300 L860 470 L760 560 L420 560 L520 340 L600 250 Z", "#3a3a46", e=op(.7))
    b += path("M1000 0 L1180 120 L1060 260 L1240 410 L1120 560 L1620 560 L1620 0 Z", "#1a1a22", e=op(.55))
    r = R(5)
    b += "".join(line(r.uniform(500, 1600), r.uniform(20, 480), r.uniform(500, 1600), r.uniform(20, 480), "#4a4a58", 3, op(.4)) for _ in range(14))
    b += path("M520 580 L1620 580 L1620 520 Q1100 480 620 520 Z", "#3a3a46")
    b += "".join(rect(640 + k * 80, 520 + (k % 2) * 6, 22, 14, "#ffd27a") for k in range(7))
    b += sea(560, "#3a4a80", "#161e40", seed=21, waves=22, foam="#e8c0b0")
    b += rect(0, 560, W, 340, "#8a6440")
    for k in range(14):
        b += line(800 + (k - 5) * 30, 560, 800 + (k - 5) * 160, 900, "#5a3c20", 3, op(.5))
    # forward: the anchor party at the cathead, the chain
    b += rect(1120, 560, 400, 22, "#5a3c20") + line(1180, 580, 1100, 660, "#2a2a30", 8) + path("M1100 660 q-10 30 -18 70", "none", "#2a2a30", 8)
    b += sailor(1250, 700, .7, 1, arm=[(30, 40), (60, 20)]) + sailor(1350, 700, .7, -1, arm=[(30, 40), (60, 20)]) + sailor(1440, 720, .72, -1, arm=[(30, 40), (60, 20)])
    # Goncharov (frock coat) stares up at the mountain, the Grandfather reassures him
    b += goncharov(560, 900, 1.6, 1, kind="blue", arm=[(10, 70), (30, 100)], arm2=[(0, 70), (10, 110)], tilt=-14)
    b += ded(930, 900, 1.55, -1, arm=[(40, 20), (84, -10)], arm2=[(0, 70), (10, 110)])
    b += rect(250, 700, 56, 200, "#4a3220") + rect(240, 690, 76, 16, "#6a4a2c")
    return b


# ================================================================ 717
def b7_tikhmenev_and_the_provisions_boat():
    b = sky_day("#78aad8", "#f2ead2", 440) + cloud(1200, 110, 1.2, o=.8)
    b += hill(300, "#9a9078", 4, 40) + hill(380, "#7a7260", 7, 36) + b7_mountains(300)[0:0]
    b += sea(440, "#4a98c0", "#2a6a98", seed=13, waves=34)
    # the stripped frigate: bare lower masts, yards on deck, rigging hauled down
    b += frigate(1150, 500, .55, 1, sails=False, flag=False)
    b += "".join(line(1150 + dx, 500, 1150 + dx, 500 - h, "#3a2a1c", 5) for dx, h in ((-82, 100), (6, 130), (96, 92)))
    # the pier with the old Russian soldier in a worn grey coat
    b += rect(0, 470, 520, 36, "#6a5a48") + rect(30, 506, 14, 90, "#4a3a2c") + rect(200, 506, 14, 90, "#4a3a2c") + rect(380, 506, 14, 90, "#4a3a2c")
    b += man(210, 470, 1.0, 1, coat="#6a6a6a", trousers="#3a3a3a", hair="#d8d4cc", style="short", beard=("#d8d4cc", 34), arm=[(30, 40), (70, 14)], arm2=[(0, 70), (10, 110)])
    b += g(ell(8, -66, 30, 9, "#2a2a30") + rect(-22, -76, 60, 10, "#2a2a30"), 210, 470 - 262 * 1.0 + 0, 1) if False else ""
    b += man(80, 470, .85, 1, coat="#c85a48", trousers="#efe6d0", hair="#14100c", style="short", wide=.9) if False else ""
    # the boat: oarsmen, Tikhmenev amidships among beef, greens, melons
    prov = path("M-20 -30 q-10 -40 30 -50 q40 -2 50 16 l30 -6 l6 12 l-30 10 q-20 40 -60 30 Z", "#b83a3a") + ell(70, -66, 12, 10, "#f0e8d0")
    prov = g(prov, 80, -62, 1.0)
    prov += "".join(circ(x, -62, 26, c) + path(f"M{x-14} -76 q14 14 28 0", "none", "#2a5a2a", 4) for x, c in ((-110, "#4a8a3a"), (-60, "#5a9a40"), (170, "#4a8a3a"))) + "".join(path(f"M{x} -20 q14 -50 30 -10 q-20 -24 -30 10 Z", "#4a8a3a") for x in (120, 150))
    me = b7_tikhmenev(20, -16, 1.05, 1, sit=True, coat="#e8c850", trousers="#e8e0d0", arm=[(30, 80), (70, 60)], arm2=[(20, 90), (50, 100)]) + b7_straw(20, -16, 1.05, 1, sit=True)
    row = sailor(-150, -16, 1.0, 1, sit=True, arm=[(50, 30), (30, 70)]) + sailor(150, -16, 1.0, -1, sit=True, arm=[(50, 30), (30, 70)])
    b += b7_boat(820, 800, 1.35, 1, row + prov + me, hull="#d8d0b8", band="#2a5a8a")
    return b


# ================================================================ 718
def b7_faddeev_geography_lesson():
    b = cabin("#8a6a44", "#4a3220", True).replace('fill="#9fc2e0"', 'fill="#8cb4d0"')
    # the wall map: blue ocean with continents (no text)
    b += rect(160, 100, 520, 380, "#5a3a22", 8) + rect(176, 116, 488, 348, "#7fb0d0") + path("M240 160 Q300 130 360 170 Q400 200 380 250 Q320 270 300 240 Q250 220 240 160 Z", "#b8c890") + path("M360 280 Q440 270 470 330 Q470 400 420 440 Q380 420 370 360 Z", "#d8c07a") + path("M470 160 Q560 140 620 180 Q640 240 580 270 Q520 250 470 200 Z", "#b8c890") + path("M560 330 Q620 320 640 360 Q620 400 580 390 Z", "#d8c07a")
    b += path("M300 190 Q380 230 440 330", "none", "#c8283a", 4) + circ(300, 190, 7, "#c8283a") + circ(440, 330, 9, "#c8283a")
    # a table with a globe and the lamp
    b += rect(1000, 540, 460, 20, "#5a3a22") + rect(1030, 560, 20, 140, "#3a2414") + rect(1410, 560, 20, 140, "#3a2414")
    b += g(circ(0, -60, 50, "#3a6a98") + path("M-24 -86 q16 -14 30 4 q-8 28 -18 26 Z", "#6a8a4a") + path("M10 -56 q22 -6 26 18 q-16 14 -26 -4 Z", "#d8c07a") + path("M-36 -4 Q0 20 36 -4", "none", "#c79a4a", 7) + rect(-4, -14, 8, 14, "#c79a4a") + ell(0, 0, 28, 7, "#6a4a24"), 1100, 540, 1.0)
    # Goncharov points at the map, Faddeev squints at him
    b += goncharov(420, 900, 1.6, -1 if False else 1, kind="blue", arm=[(40, 10), (110, -64)], arm2=[(0, 70), (10, 110)], tilt=-4)
    b += line(*b7_hp(420, 900, 1.6, 1, 110, -64), 520, 300, "#3a2a1c", 5) if False else ""
    b += faddeev(850, 900, 1.6, -1, arm=[(10, 70), (20, 112)], arm2=[(0, 76), (8, 110)], tilt=10)
    b += path("M780 590 q22 -10 44 0", "none", "#3a2a1c", 5, op(.6)) if False else ""
    return b


# ================================================================ 719
def b7_the_poisonous_fish():
    b = sky_day("#78aad8", "#f2ead2", 400) + cloud(400, 110, 1.2, o=.8)
    b += hill(240, "#9a9078", 4, 40) + hill(330, "#7a7260", 6, 36) + sea(400, "#4a98c0", "#2a6a98", seed=3, waves=14, h=110)
    b += b7_mast(180, 0, 600, 36, yards=((60, 340),)) if False else ""
    b += rect(0, 440, W, 460, "#a07a4c")
    for k in range(7):
        b += line(0, 480 + k * k * 8, W, 480 + k * k * 8, "#7a5a34", 2, op(.5))
    # yards, spars, coils of rope, a block lying about: "no way through"
    b += path("M-40 700 L760 540 L770 566 L-40 740 Z", "#5a4028") + path("M900 560 L1660 700 L1650 730 L900 590 Z", "#5a4028") + path("M300 860 L1200 800 L1200 826 L300 890 Z", "#4a3220")
    for x, y in ((260, 640), (1420, 620), (1000, 880)):
        b += g("".join(ell(0, -k * 7, 56 - k * 3, 20, "#a89060", "stroke='#6a5a3a' stroke-width='3' fill-opacity='.9'") for k in range(4)), x, y)
    # the tub with the spotted fish
    b += g(path("M-90 0 L-100 -120 L100 -120 L90 0 Z", "#8a5a30") + ell(0, -120, 100, 24, "#3a6a8a") + "".join(path(f"M-98 {y} Q0 {y+16} 98 {y}", "none", "#3a2412", 8) for y in (-100, -60, -20)), 800, 760, 1.3)
    b += g(ell(0, 0, 60, 24, "#c8b058") + ell(10, 14, 44, 10, "#f0d870") + "".join(circ(dx, dy, 6, "#6a4a22") for dx, dy in ((-30, -8), (-6, -12), (18, -8), (38, -2), (-14, 6), (10, 4))) + circ(50, -4, 7, "#f4f0e0") + circ(52, -4, 3, "#111") + path("M-58 0 L-84 -16 L-84 16 Z", "#a89040"), 800, 602, 1.2)
    # the English visitor warns; Goncharov and a sailor look
    b += englishman(380, 900, 1.5, 1, arm=[(40, -4), (92, -50)], arm2=[(0, 70), (10, 110)], beard=("#c0a070", 20))
    b += goncharov(1160, 900, 1.5, -1, kind="blue", arm=[(30, 60), (56, 30)], arm2=[(10, 70), (20, 100)], tilt=8)
    b += sailor(1380, 880, 1.4, -1, arm=[(20, 64), (30, 100)], arm2=[(0, 70), (10, 110)], tilt=6)
    return b


# ================================================================ 720
def b7_landing_among_the_crowd():
    b = sky_day("#78aad8", "#f6eed6", 360) + cloud(400, 110, 1.2, o=.75) + sun(1380, 100, 40)
    b += hill(250, "#a49a82", 5, 36) + hill(320, "#7a705a", 8, 40)
    # low stone houses of the little town and the cactus hedge
    b += quay_houses(780, 1600, 470, 4, cols=("#e8dcc0", "#d8c8a8", "#f0e6d0"), roofs=("#6a4a3a", "#5a4a40", "#7a5a48"))
    b += rect(0, 470, W, 430, "#d8c49a") + path("M0 700 Q600 640 1600 690 L1600 900 L0 900 Z", "#c8b080") + "".join(ell(r_x, r_y, 14, 4, "#a8946a", op(.5)) for r_x, r_y in ((120, 760), (480, 840), (900, 800), (1300, 880), (300, 700), (1100, 720)))
    b += "".join(b7_cactus(x, 520, .9 + (x % 3) * .1) for x in (60, 150, 240, 330)) + "".join(b7_aloe(x, 530, .8) for x in (420, 1560))
    # the bay with the boat behind at the left (sea strip)
    b += rect(0, 470, 700, 6, "#7a6a50", 0, op(.0))
    cr = []
    # the crowd: Malays, black boys, women, Africanders
    cr.append((620, 520, 1.0, 1, "malay"))
    cr.append((700, 560, 1.0, -1, "malay_b"))
    cr.append((1330, 640, 1.05, -1, "boy"))
    cr.append((1400, 600, 1.0, -1, "woman"))
    cr.append((300, 640, 1.0, 1, "malay"))
    for x, y, sc, f, kind in cr:
        sc = b7_scale(y, 520, 880, .8, 1.3) * sc
        if kind == "malay":
            b += malay(x, y, sc * 1.0, f, arm=[(20, 60), (30, 100)])
        elif kind == "malay_b":
            b += malay(x, y, sc * 1.0, f, coat="#4a7aa8", arm=[(30, 40), (66, 20)])
        elif kind == "boy":
            b += tint(child(x, y, sc * 1.2, f, col="#c8a040", hair="#14100c"), "#5a3a28", "#4a2e20")
        else:
            b += tint(woman(x, y, sc * .95, f, dress="#b8483a", hair="#c8483a", style="scarf", arm=[(14, 60), (30, 100)]), "#5a3a28", "#4a2e20")
    # our party: Goncharov, the baron, two doctors, servants with a gun and a net and a hammer, Faddeev
    b += goncharov(520, 840, 1.45, 1, kind="blue", arm=[(26, 50), (60, 20)], arm2=[(10, 70), (20, 108)])
    b += b7_kridner(710, 860, 1.5, 1, arm=[(30, 40), (66, 20)], arm2=[(10, 70), (20, 108)])
    b += officer(900, 870, 1.5, 1, coat="#3a4a3a", moust=None, hair="#6a4a30", beard=("#6a4a30", 30), arm=[(20, 64), (30, 100)]) + officer(1070, 860, 1.5, -1, coat="#4a3a2a", moust=None, hair="#9a8a70", arm=[(20, 64), (30, 100)])
    b += sailor(300, 850, 1.35, 1, arm=[(10, 70), (16, 110)], arm2=[(10, 60), (40, 40)]) + line(330, 650, 396, 480, "#4a3a2a", 7) + path("M396 480 L404 470 L412 480", "none", "#8a8a98", 5)
    b += sailor(1260, 850, 1.3, -1, arm=[(26, 50), (60, -30)], arm2=[(10, 70), (20, 108)]) + circ(1190, 440, 34, "none", 'stroke="#6a5a48" stroke-width="3"') + line(1190, 474, 1214, 560, "#6a5a48", 5)
    b += faddeev(1470, 900, 1.5, -1, arm=[(30, 20), (60, -50)], arm2=[(0, 70), (10, 110)])
    return b


# ================================================================ 721
def b7_women_laugh_on_the_road():
    b = sky_day("#78aad8", "#f6eed6", 380) + sun(1300, 110, 44) + cloud(380, 140, 1.1, o=.7)
    b += hill(300, "#9a9078", 4, 40) + hill(380, "#7a7260", 9, 40)
    b += sea(430, "#4a98c0", "#2a6a98", seed=8, waves=10, h=60) if False else ""
    b += rect(0, 430, W, 470, "#d8c8a0")
    b += path("M300 900 L700 430 L900 430 L1500 900 Z", "#e8d6a8") + path("M520 900 L780 430 L800 430 L820 900 Z", "#d0bc88", e=op(.5))
    # thorn scrub on both sides, a grey-green mimosa
    r = R(2)
    for side in (0, 1):
        for k in range(14):
            x = (60 + k * 52 + r.uniform(-14, 14)) if side == 0 else (1540 - k * 50 + r.uniform(-14, 14))
            y = 520 + r.uniform(-30, 160) + k * 16
            b += ell(x, y, r.uniform(36, 70), r.uniform(20, 36), r.choice(["#6a7a4a", "#7a8a58", "#586a3c"])) + "".join(line(x + r.uniform(-30, 30), y - 4, x + r.uniform(-40, 40), y - r.uniform(24, 50), "#4a3a22", 2) for _ in range(5))
    # a small green lizard scuttling away
    b += g(ell(0, 0, 22, 6, "#5a9a40") + path("M20 0 q22 -10 30 0 q-10 6 -30 4 Z", "#5a9a40") + path("M-20 0 q-30 -4 -44 10", "none", "#5a9a40", 5) + "".join(line(dx, 4, dx - 4, 14, "#5a9a40", 3) for dx in (-10, 8)), 1000, 760, 1.0)
    # three laughing women in headscarves, one brown and two darker
    sk = [("#8a5a3c", "#744a30"), ("#5a3a28", "#4a2e20"), ("#a07048", "#8a5a3c")]
    for (x, y, sc, f, dr, hc), (s1, s2) in zip(((1010, 880, 1.5, -1, "#c8483a", "#e8e0c8"), (1230, 870, 1.48, -1, "#4a6aa8", "#c8483a"), (820, 900, 1.5, -1, "#e8d0a0", "#2a6a4a")), sk):
        b += tint(woman(x, y, sc, f, dress=dr, hair=hc, style="scarf", wide=1.2, arm=[(24, 60), (48, 56)], arm2=[(10, 56), (36, 70)]), s1, s2)
        b += b7_smile(x, y, sc, f)
    # our two: Goncharov with a stick, the baron
    b += goncharov(300, 900, 1.5, 1, kind="white", arm=[(30, 40), (56, 60)], arm2=[(10, 70), (20, 100)]) + line(358, 560, 380, 890, "#4a3322", 7)
    b += b7_kridner(560, 880, 1.5, 1, arm=[(30, 40), (60, 20)], arm2=[(10, 70), (20, 108)], coat="#e8e0cc", trousers="#d8d0b8")
    return b


# ================================================================ 723
def b7_fountain_hotel_veranda():
    b = rect(0, 0, W, 560, "#d8c8a4") + rect(0, 0, W, 90, "#3a2616") + "".join(rect(k * 230 + 30, 90, 22, 470, "#3a2616", 0, op(.0)) for k in range(7))
    b += rect(0, 560, W, 340, "#6a3a20") + "".join(line(0, 620 + k * 40, W, 620 + k * 40, "#8a5a38", 3, op(.5)) for k in range(7)) + path("M0 560 L1600 560 L1600 600 L0 600 Z", "#a07048", e=op(.5))
    # the shuttered window at the right looking onto the bay with the frigate
    b += rect(1020, 130, 440, 360, "#4a3220") + rect(1040, 150, 400, 320, "#9ec8e8") + rect(1040, 330, 400, 140, "#4a8aa8") + frigate(1250, 400, .24, 1, sails=False) + hill(330, "#8a7a62", 4, 20, h=140)[0:0]
    b += "".join(rect(1040, 150 + k * 28, 400, 10, "#6a5038", 0, op(.55)) for k in range(12)) + rect(1030, 140, 420, 14, "#3a2616") + rect(1030, 478, 420, 14, "#3a2616")
    # the mantelpiece with shells, minerals, stuffed birds
    b += rect(100, 330, 640, 26, "#4a3220") + rect(120, 356, 22, 210, "#4a3220") + rect(700, 356, 22, 210, "#4a3220") + rect(150, 370, 540, 200, "#1a1410") + "".join(path(f"M{300+k*40} 560 q10 -44 24 -6 q4 -24 14 6 Z", "#d8c8a0") for k in range(6))
    shells = ((160, "#e8c8b0"), (230, "#f4e8d0"), (330, "#e0a888"), (470, "#c8d0e0"), (560, "#f0d890"), (640, "#d8e8e0"))
    b += "".join(path(f"M{x} 330 q4 -36 22 -30 q14 4 6 30 Z", c) + path(f"M{x+6} 330 l4 -26", "none", "#8a6a4a", 2) for x, c in shells)
    b += g(ell(0, -22, 26, 18, "#5a8a4a") + circ(22, -40, 12, "#5a8a4a") + path("M32 -40 l16 4 l-14 4 Z", "#e8a030") + path("M-24 -20 l-30 14 l30 0 Z", "#3a5a3a") + rect(-6, -6, 12, 6, "#4a3220"), 420, 330, 1.2)
    # funny pictures on the wall: jumping horses, a hunter with a leopard
    b += frame(180, 130, 190, 150, "#6a5a48") + frame(430, 140, 140, 120, "#6a5a48")
    b += path("M200 250 q40 -60 80 -10 l30 -40 l20 30", "none", "#5a3a22", 6) + path("M450 220 q30 -40 60 -4", "none", "#5a3a22", 6)
    # the table with ginger beer and Constantia wine, the glasses
    b += table(800, 640, 420, 200, "#efe8d4") if False else rect(560, 640, 440, 22, "#5a3a20") + rect(590, 662, 22, 190, "#3a2414") + rect(950, 662, 22, 190, "#3a2414")
    b += g(path("M-14 0 L-12 -70 L12 -70 L14 0 Z", "#2a5a32") + rect(-5, -96, 10, 28, "#2a5a32"), 680, 640, 1.0) + g(path("M-14 0 L-12 -70 L12 -70 L14 0 Z", "#8a1830") + rect(-5, -96, 10, 28, "#8a1830"), 830, 640, 1.0)
    b += cup(760, 640, .9) + cup(890, 640, .9)
    # Goncharov at ease smoking and watching, the baron doused with beer by the boy
    b += goncharov(660, 800, 1.35, 1, kind="white", sit=True, seat="#4a3220", arm=[(40, 74), (86, 56)], arm2=[(30, 80), (60, 100)], tilt=2)
    b += b7_kridner(960, 800, 1.35, -1, sit=True, seat="#4a3220", arm=[(20, 40), (50, -20)], arm2=[(10, 50), (30, 0)], tilt=-8)
    b += tint(child(1150, 800, 2.0, -1, col="#4a6a9a", hair="#14100c", arm=[(30, 40), (56, 8)]), "#8a5a3c", "#744a30")
    b += g(path("M-14 0 L-12 -60 L12 -60 L14 0 Z", "#8a5a30") + rect(-5, -84, 10, 26, "#8a5a30"), 1040, 560, 1.0, -1) if False else ""
    bx, by = 1040, 470
    b += g(path("M-14 0 L-12 -60 L12 -60 L14 0 Z", "#c8a050") + rect(-5, -84, 10, 26, "#c8a050"), bx, by, 1.0, 1) if False else ""
    b += path("M1066 560 Q1010 540 990 470 Q980 440 960 420", "none", "#e8d890", 8, op(.9)) + path("M990 470 q-10 40 6 100", "none", "#e8d890", 6, op(.6))
    b += g(path("M-14 0 L-12 -50 L12 -50 L14 0 Z", "#8a5a30") + rect(-5, -72, 10, 24, "#8a5a30"), 1074, 580, 1.0, 1)
    b += g(rect(0, 0, 4, 4, "#000", 0, op(0)), 0, 0)
    return b


SCENES_7 = [
    ("III", 41, "701_trepak_on_deck", b7_trepak_on_deck),
    ("III", 42, "702_ded_and_flying_fish", b7_ded_and_flying_fish),
    ("III", 44, "703_calm_under_hanging_sails", _h("b7_calm_under_hanging_sails")),
    ("III", 46, "704_maslenitsa_piggyback", b7_maslenitsa_piggyback),
    ("III", 48, "705_frigate_like_a_village", b7_frigate_like_a_village),
    ("III", 49, "706_menu_whispered_on_watch", b7_menu_whispered_on_watch),
    ("III", 51, "707_floating_chicken_coop", b7_floating_chicken_coop),
    ("III", 52, "708_bathing_in_the_sail", b7_bathing_in_the_sail),
    ("III", 53, "709_clouds_like_golden_castles", _h("b7_clouds_like_golden_castles")),
    ("III", 57, "710_southern_cross_rises", b7_southern_cross_rises),
    ("III", 58, "711_moon_and_fire_in_the_sea", _h("b7_moon_and_fire_in_the_sea")),
    ("III", 60, "712_letter_to_the_friend", b7_letter_to_the_friend),
    ("IV", 1, "713_boredom_and_the_gale", b7_boredom_and_the_gale),
    ("IV", 3, "714_red_roe_and_faddeev_bucket", b7_red_roe_and_faddeev_bucket),
    ("IV", 4, "715_anchoring_under_the_mountain", b7_anchoring_under_the_mountain),
    ("IV", 5, "716_simons_bay_with_the_cloud_wig", _h("b7_simons_bay_with_the_cloud_wig")),
    ("IV", 8, "717_tikhmenev_and_the_provisions_boat", b7_tikhmenev_and_the_provisions_boat),
    ("IV", 9, "718_faddeev_geography_lesson", b7_faddeev_geography_lesson),
    ("IV", 10, "719_the_poisonous_fish", b7_the_poisonous_fish),
    ("IV", 11, "720_landing_among_the_crowd", b7_landing_among_the_crowd),
    ("IV", 13, "721_women_laugh_on_the_road", b7_women_laugh_on_the_road),
    ("IV", 14, "722_tide_pool_museum", _h("b7_tide_pool_museum")),
    ("IV", 15, "723_fountain_hotel_veranda", b7_fountain_hotel_veranda),
    ("IV", 17, "724_mountain_tulip_in_the_cabin", _h("b7_mountain_tulip_in_the_cabin")),
]

PART_ART_7 = {"IV": "715_anchoring_under_the_mountain"}

FIGURES_7 = [
    {"part": "III", "after": 46, "art": "704_maslenitsa_piggyback", "caption": "Shrovetide at sea: the sailors ride one another round the mast", "caption_ru": "Масленица на море: матросы катаются друг на друге вокруг мачты"},
    {"part": "III", "after": 56, "art": "709_clouds_like_golden_castles", "caption": "Cloud castles over the golden ocean", "caption_ru": "Облачные замки над золотым океаном"},
    {"part": "IV", "after": 7, "art": "716_simons_bay_with_the_cloud_wig", "caption": "Simon's Bay under its cloud wig", "caption_ru": "Саймонсбей в облачном парике"},
    {"part": "IV", "after": 12, "art": "720_landing_among_the_crowd", "caption": "Landing at Simonstown: nothing here is ours", "caption_ru": "На берегу в Саймонстоуне: здесь нет ничего нашего"},
]

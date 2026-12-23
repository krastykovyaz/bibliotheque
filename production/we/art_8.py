#!/usr/bin/env python3
"""We, block 8 (records 35-40): the illustrations (people scenes here, no-people scenes in art_8h.py by the Haiku helper)."""
from we_common import *

try:
    import art_8h as H
except ImportError:
    H = None


# ---------------------------------------------------------------- helpers
def b8_placeholder():
    return rect(0, 0, W, H_ if False else 900, "#5fa6e6")


H_ = 900


def b8_dim(col="#0a1430", o=.5):
    return rect(0, 0, W, 900, col, 0, op(o))


def b8_band(on=True):
    """a white bandage round D-503's head (local figure coordinates) plus a faint steel hoop."""
    if not on:
        return ""
    return (path("M-31 -301 Q0 -322 31 -301 L32 -286 Q0 -306 -32 -286 Z", "#f4f1ea") + path("M-6 -318 L6 -318 L10 -300 L-10 -300 Z", "#f4f1ea") +
            path("M-31 -293 Q0 -313 31 -293", "none", "#d6d0c4", 2) + ell(0, -296, 36, 40, "none", 'stroke="#9fb8d0" stroke-width="3" opacity=".7"'))


def b8_roll(x=44, y=-133, rod=True):
    """the rolled notes with the broken piston rod in them, in the right hand of D (local coords, drawn as 'over')."""
    b = f'<g transform="translate({x} {y}) rotate(-28)">' + rect(-9, -60, 18, 86, "#f4f1ea", 4) + ell(0, -60, 9, 4, "#d8d2c4")
    if rod:
        b += rect(-6, -92, 12, 40, "#6e7884", 3) + rect(-7, -96, 14, 6, "#3a424c", 2)
    return b + "</g>"


def b8_dd(x, y, s=1.0, flip=1, pose="stand", mood="anx", band=False, roll=False, **k):
    """D-503 with a mood: anx | calm | laugh | blank."""
    hd = dict(rx=27, ry=28, ear=11, skin=SK, hs="crop", hc="#3a2a20", eyes="dot", brows="anx", mouth="frown",
              wrinkles=[lambda cx, cy: f"M{cx-12} {cy-19} Q{cx} {cy-23} {cx+12} {cy-19}"])
    if mood == "calm":
        hd.update(brows="flat", mouth="smallsmile", wrinkles=[])
    elif mood == "laugh":
        hd.update(mouth="open", brows="anx")
    elif mood == "blank":
        hd.update(mouth="line", eyes="tired")
    elif mood == "shout":
        hd.update(mouth="open")
    over = b8_band(band) + (b8_roll() if roll else "") + k.pop("over", "")
    return d503(x, y, s, flip, pose, head=hd, over=over, **k)


def b8_lying(fn, x, y, s=1.0, flip=1, **k):
    """a figure lying on its back, head to the left (flip=1) with the feet at (x, y) (a point on the bed)."""
    return f'<g transform="translate({x:.0f} {y:.0f}) scale({flip} 1) rotate(-90) scale({s})">' + fn(0, 0, 1, 1, **k) + "</g>"


def b8_rod(x, y, ang=0, s=1.0):
    """the cracked heavy piston rod (steel)."""
    return (f'<g transform="translate({x} {y}) rotate({ang}) scale({s})">' + rect(-70, -9, 140, 18, "#7e8a98", 4) + rect(-70, -9, 140, 5, "#c0ccd8", 2) +
            rect(60, -13, 18, 26, "#4a525e", 3) + path("M-70 -9 L-80 -2 L-72 4 L-80 9 L-70 9 Z", "#3a424c") + "</g>")


def b8_roll_prop(x, y, ang=-8, s=1.0):
    return f'<g transform="translate({x} {y}) rotate({ang}) scale({s})">' + rect(-70, -11, 140, 22, "#f4f1ea", 8) + ell(70, 0, 7, 11, "#d8d2c4") + ell(-70, 0, 7, 11, "#e8e2d4") + "</g>"


def b8_flare(x, y, r=70, col="#fff6d0", o=.5):
    return glow(x, y, r * 2, col, o * .6) + glow(x, y, r, col, o)


def b8_smoke_curl(x, y, h=200, o=.55, col="#8ab0e8", seed=1):
    r = R(seed)
    d = f"M{x} {y}"
    px = x
    for k in range(1, 9):
        px = x + math.sin(k * 1.2 + seed) * 26 * (k / 3)
        d += f" Q{px + r.uniform(-30, 30):.0f} {y - k * h / 8 + 10:.0f} {px:.0f} {y - k * h / 8:.0f}"
    return path(d, "none", col, 9, op(o)) + path(d, "none", "#d0e0fa", 3, op(o * .8))


def b8_wall_noise(x, y, w, h, col="#ffffff", o=.1):
    return rect(x, y, w, h, col, 0, op(o))


def b8_sy(y, s_far=.42, y_far=600, y_near=880):
    """a figure scale for a position y on the avenue: smaller higher."""
    return s_far + (1.0 - s_far) * (y - y_far) / (y_near - y_far)


def b8_hall_tiles():
    return ""


# ---------------------------------------------------------------- 35
def room_hoop():
    b = glass_room() + b8_dim("#ff9a6a", .10) + b8_dim("#3a2a50", .12)
    b += glow(1100, 330, 380, "#ffd6a0", .35)
    b += b8_dd(540, 872, 1.55, 1, "stand", "anx", band=True, roll=True, num="D-503")
    # the piston rod peeping from the cupboard side: a few papers on the table
    b += b8_roll_prop(800, 575, -6, .5) + b8_rod(890, 574, 4, .5)
    return b


def street_scattered():
    b = avenue("dusk") + b8_dim("#3a4254", .45) + clouds_of(7, 8, 40, 300, "#2a2e3a", .6) + wind(3, 40, "#e8eef6", .35, 0, 700)
    # the glass cage on the second floor: a couple kissing
    cx, cy = 230, 360
    b += glass_cube(cx - 80, cy + 150, 220, 200, .3)
    b += number_woman(cx + 30, cy + 140, .46, 1, "stand", 4, lean=-14, num="") + number_man(cx - 12, cy + 140, .46, -1, "stand", 9, lean=10, num="")
    # shards of the world hanging in the air
    r = R(12)
    for k in range(16):
        x, y = r.uniform(80, 1520), r.uniform(60, 420)
        a = r.uniform(0, 360)
        b += f'<g transform="translate({x:.0f} {y:.0f}) rotate({a:.0f})">' + path("M0 -18 L10 6 L-8 14 Z", "#e4f4ff", e=op(.55)) + "</g>"
    # scattered crowd, not in rows
    pos = [(1080, 640, 1), (1330, 720, 2), (1160, 800, 3), (610, 700, 4), (430, 780, 5), (900, 880, 6), (700, 880, 7), (1450, 860, 8), (320, 890, 9), (1010, 720, 10)]
    for i, (x, y, sd) in enumerate(pos):
        s = b8_sy(y)
        fn = number_woman if i % 3 == 0 else number_man
        b += fn(x, y, s, 1 if sd % 2 else -1, "walk" if sd % 3 else "arm_up", sd)
    # the banner over the little bush of heads (no letters): a long red cloth on two poles
    bx, by = 810, 560
    b += "".join(number_man(bx - 90 + k * 60, 690 + (k % 2) * 16, .5, 1, "stand", 30 + k) for k in range(4))
    b += line(bx - 110, by - 80, bx - 110, 660, "#3a424c", 5) + line(bx + 110, by - 80, bx + 110, 660, "#3a424c", 5)
    b += path(f"M{bx-110} {by-80} Q{bx} {by-60} {bx+110} {by-86} L{bx+110} {by-14} Q{bx} {by+6} {bx-110} {by-8} Z", "#e8e4d8") + path(f"M{bx-90} {by-60} L{bx+90} {by-60} M{bx-90} {by-40} L{bx+70} {by-42} M{bx-90} {by-22} L{bx+84} {by-24}", "none", "#c8302a", 6)
    # D running, small and urgent, in the foreground
    b += b8_dd(560, 880, .62, 1, "walk", "anx", band=True, roll=True)
    return b


def platform_voice():
    fy = 760
    b = rect(0, 0, W, 900, "#1c2234") + vgrad(0, 0, W, 520, "#2a3350", "#161c2c")
    # vault ribs and faceted crystal lamps
    b += "".join(path(f"M{x} 0 Q{x+60} 220 {x+10} 520", "none", "#3a4568", 14) for x in range(-100, 1700, 240))
    for lx, ly in ((220, 130), (640, 100), (1060, 120), (1440, 150), (840, 210)):
        b += glow(lx, ly, 150, "#ffe9b0", .6) + path(f"M{lx} {ly-26} L{lx+24} {ly} L{lx} {ly+26} L{lx-24} {ly} Z", "#fff6d8") + "".join(line(lx, ly, lx + math.cos(a) * 52, ly + math.sin(a) * 52, "#ffffff", 2, op(.8)) for a in [k * math.pi / 4 for k in range(8)])
    # the platform floor and the still train
    b += vgrad(0, 520, W, 380, "#3a4260", "#232a40") + rect(0, 515, W, 14, "#8e9aa8")
    b += train_car(1180, 520, 1.0, -1) + train_car(630, 520, .95, 1)
    # the crowd from behind: a wall of heads
    b += crowd(800, 900, cols=11, rows=5, s=1.05, back=True, gap=150, row_gap=70, shrink=.9, seed=21, stagger=True)
    # I-330 on the roof of the train, hand raised, in a pool of light
    b += glow(960, 330, 280, "#ffe9b0", .35) + i330(960, 470, 1.15, 1, "arm_up", "unif")
    # D held by pincers: two men grip him
    b += number_man(300, 880, 1.15, 1, "point", 5) + number_man(640, 880, 1.15, -1, "point", 8)
    b += b8_dd(470, 890, 1.2, 1, "arms_up", "shout", band=True)
    return b


def u_with_rod():
    b = glass_room() + b8_dim("#08132e", .62)
    b += glow(780, 520, 340, "#fff0c0", .35) + glow(1130, 330, 260, "#e9c24e", .25)
    b += b8_roll_prop(740, 570, -6, .55) + b8_rod(860, 560, 3, .62)
    # D standing, breathing loudly, looking at her
    b += b8_dd(1150, 880, 1.5, -1, "arm_up", "shout", band=True, over=b8_rod(-30, -300, 70, .55)) if False else b8_dd(1150, 880, 1.5, -1, "clasp", "shout", band=True)
    # U, who came herself: sits smoothing her unif over her knees
    b += folding_chair(430, 800, 1.2, 1) + u_monitor(410, 800, 1.3, 1, "sit")
    # the neighbour behind the wall on the right: a yellow, wrinkled face seen faintly through the glass
    b += ell(1520, 420, 44, 56, "#c9a440", op(.28)) + path("M1496 400 Q1520 392 1544 400 M1498 424 Q1520 432 1542 424", "none", "#6a5a20", 3, op(.4))
    return b


def laughing_rod():
    b = glass_room() + b8_dim("#08132e", .55)
    b += glow(780, 520, 340, "#fff0c0", .3)
    # U lying still on the bed, face turned away, unif thrown over her
    b += glass_bed(250, 730, 1.15)
    b += b8_lying(u_monitor, 330, 612, .78, 1)
    b += path("M170 596 Q260 560 360 590 L370 626 L170 626 Z", UNIF_L, e=op(.92))
    # D at the table laughing, rod fallen to the floor with the clang
    b += glass_table(780, 700, 1.4) + b8_roll_prop(760, 570, -4, .5)
    b += folding_chair(1170, 800, 1.2, -1) + b8_dd(1150, 800, 1.3, 1, "sit", "laugh")
    b += b8_rod(980, 850, -14, .8)
    b += "".join(path(f"M{x1} {y1} L{x2} {y2}", "none", "#fff6d0", 4, op(.8)) for x1, y1, x2, y2 in ((830, 800, 800, 780), (840, 830, 802, 830), (848, 856, 810, 872)))
    return b


# ---------------------------------------------------------------- 36
def benefactor_hands():
    fy = 700
    b = rect(0, 0, W, 900, "#2c3648") + vgrad(0, 0, W, fy, "#3b4860", "#1c2536")
    # a tall bright slit window behind the throne
    b += rect(640, 40, 320, 540, "#f2f8ff", 6) + rect(640, 40, 320, 540, "none", 0, 'stroke="#8e9aa8" stroke-width="12"') + "".join(line(640 + k * 80, 40, 640 + k * 80, 580, "#9aa8b8", 6) for k in (1, 2, 3)) + glow(800, 330, 520, "#dff0ff", .45)
    b += "".join(rect(x - 14, 0, 28, fy, "#4a5870") for x in (120, 1480)) + "".join(rect(x - 14, 0, 28, fy, "#586a86", 0, op(.6)) for x in (400, 1200))
    b += vgrad(0, fy, W, 200, "#6a7c96", "#242e44") + path(f"M0 {fy} L1600 {fy}", "none", "#8a9cb4", 3) + ell(800, 820, 520, 60, "#ffffff", op(.07))
    # the great seat
    b += rect(650, 320, 300, 300, "#9ba7b6", 12) + rect(630, 600, 340, 90, "#7e8a9a", 10)
    b += benefactor(800, 690, 1.5, 1, "sit")
    # tiny D standing before Him with downcast eyes, seen from behind
    b += b8_dd(560, 880, .78, 1, "stand", "blank", back=True, num=None) if False else d503(560, 884, .8, 1, "stand", back=True)
    return b


def benefactor_hammer():
    b = rect(0, 0, W, 900, "#1a1f2c") + vgrad(0, 0, W, 900, "#242c40", "#10141e")
    b += glow(380, 640, 420, "#ff7a3a", .5) + glow(1000, 120, 520, "#c8d6ea", .25)
    # the Benefactor from below, only the upper body in the frame, one iron hand raised like a hammer
    b += benefactor(1000, 1300, 2.2, -1, "arm_up")
    # D: a red-hot ingot on the anvil
    b += rect(560, 760, 270, 70, "#2a2f38", 6) + rect(610, 830, 170, 70, "#20242c", 4)
    b += glow(700, 640, 360, "#ff7a3a", .4)
    b += d503(695, 770, 1.15, 1, "stand", unif="#d86a4a", skin="#e08a6a", head=dict(rx=27, ry=28, ear=11, skin="#e07a5a", hs="crop", hc="#3a2a20", eyes="dot", brows="anx", mouth="frown"))
    b += "".join(circ(610 + k * 54, 560 - (k % 3) * 30, 4, "#ffb060", op(.8)) for k in range(5))
    return b


# ---------------------------------------------------------------- 37
def dining_hall_tremor():
    fy = 600
    b = vgrad(0, 0, W, 900, "#dce9f4", "#a8c0d8") + "".join(rect(x, 0, 14, fy + 20, "#9aa8b8") for x in (0, 520, 1080, 1586))
    b += vgrad(0, fy, W, 300, "#c8d8ea", "#8aa4c0") + "".join(line(800 + (x - 800) * .3, fy, x, 900, "#ffffff", 2, op(.35)) for x in range(-600, 2200, 220))
    b += b8_dim("#9ab4d0", .1)
    # rows of tables with frozen numbers behind them
    rows = [(330, .46, 7), (440, .6, 5), (560, .78, 4)]
    r = R(4)
    for j, (ty, sc, n) in enumerate(rows):
        for k in range(n):
            px = 110 + k * (1380 / max(1, n - 1)) if n > 1 else 800
            fn = number_woman if (k + j) % 3 == 0 else number_man
            b += fn(px, ty + 150 * sc, sc * 1.0, 1, "arm_up" if (k + j) % 2 else "stand", j * 10 + k + 40)
        b += rect(40, ty + 70 * sc, 1520, 18 * sc + 8, "#f0f6fb", 4) + rect(40, ty + 70 * sc + 18 * sc + 8, 1520, 8, "#8aa4c0")
        b += "".join(rect(70 + k * (1480 / 18) + (j % 2) * 20, ty + 60 * sc, 22 * sc + 6, 12 * sc + 4, "#f0c850") for k in range(18))
    # foreground: D and his frightened left neighbour, tables shuddering
    b += d503(980, 880, 1.45, 1, "sit", num=None) if False else ""
    b += rect(0, 700, W, 200, "#e8f2fa") + rect(0, 700, W, 14, "#8aa4c0")
    b += b8_dd(1010, 700, 1.3, 1, "stand", "anx", unif=UNIF)
    b += number_man(570, 700, 1.3, -1, "stand", 77)
    b += rect(0, 700, W, 200, "#f4f9fd") + rect(0, 700, W, 10, "#9ec0dc")
    b += "".join(rect(380 + k * 82, 722, 60, 36, "#f0c850") for k in range(5)) + "".join(rect(940 + k * 82, 722, 60, 36, "#f0c850") for k in range(3)) + rect(0, 780, W, 120, "#dce9f4", 0, op(.6))
    # tremor: wavy lines, a fork flying, a spilled glass
    b += "".join(path(f"M{40} {y} Q{400} {y-14} {800} {y} T{1560} {y}", "none", "#ffffff", 3, op(.5)) for y in (640, 690))
    b += line(1130, 600, 1156, 560, "#d6dee8", 4) + line(1156, 560, 1150, 540, "#d6dee8", 3) + b8_flare(1010, 480, 30, "#ffffff", .1)
    return b


def smoke_at_table():
    b = glass_room() + b8_dim("#e8f4ff", .22)
    b += glow(780, 200, 520, "#ffffff", .5)
    b += glass_table(780, 700, 1.4)
    # I-330 sits at the table, chin on her hand
    b += folding_chair(930, 790, 1.15, -1) + i330(910, 790, 1.18, -1, "sit")
    b += circ(842, 560, 5, "#ffd8a0") + b8_smoke_curl(842, 556, 280, .6, "#7aa0e0", 2) + b8_smoke_curl(836, 560, 230, .4, "#9ab8f0", 5)
    # D leaping up from the bed, waking
    b += glass_bed(250, 730, 1.15)
    b += b8_dd(450, 800, 1.25, 1, "arm_up", "shout")
    return b


def white_pillow_blinds():
    b = glass_room() + b8_dim("#fff6ee", .08)
    # the blinds come down over the glass walls: opaque pale slats
    for x0, x1 in ((0, 790), (800, 1594)):
        b += rect(x0, 0, x1 - x0, 560, "#f0eee8", 0, op(.94)) + "".join(line(x0, 20 + k * 28, x1, 20 + k * 28, "#d6d2c8", 4) for k in range(20))
    b += rect(0, 0, W, 26, "#9aa8b8") + "".join(rect(x - 6, 0, 12, 640, "#9aa8b8") for x in (380, 790, 1200))
    b += glass_bed(640, 760, 1.5)
    b += ell(520, 592, 70, 18, "#ffffff", op(.95))
    b += b8_lying(i330, 850, 628, .85, 1)
    # D sits on the edge, bent toward her
    b += folding_chair(1150, 830, 1.2, -1) + b8_dd(1130, 830, 1.3, -1, "sit", "anx")
    return b


# ---------------------------------------------------------------- 39
def night_storm_room():
    b = glass_room() + b8_dim("#050c26", .74)
    # the west sky flashes blue: a pale blue convulsion on the left horizon
    b += glow(60, 430, 520, "#7ab8ff", .55) + glow(200, 400, 260, "#cfe6ff", .5) + path("M0 200 L180 330 L120 340 L260 480", "none", "#cfe6ff", 5, op(.6))
    b += glow(1170, 260, 230, "#e9c24e", .22)
    b += glow(760, 540, 260, "#ffe8b0", .45)
    # D at the table, awake all night, head burning
    b += glass_table(780, 700, 1.4) + b8_roll_prop(700, 578, -4, .5)
    b += rect(840, 520, 80, 56, "#f2f2ea", 2) + circ(900, 504, 9, "#fff6c0")
    b += folding_chair(1160, 810, 1.3, -1) + b8_dd(1140, 810, 1.4, 1, "sit", "blank")
    b += b8_dim("#6a9ae8", .04)
    return b


def b8_office():
    fy = 650
    b = rect(0, 0, W, fy, "#c9d6e4") + vgrad(0, 0, W, fy, "#d0dcea", "#b4c4d6")
    b += "".join(rect(x - 6, 0, 12, fy, "#9aa8b8") for x in (0, 1594)) + rect(0, 0, W, 26, "#8a98a8")
    # frosted door at the back with a brass plaque (no text)
    b += rect(1060, 160, 240, 490, "#e4eef8", 4, op(.9)) + rect(1060, 160, 240, 490, "none", 4, 'stroke="#7a8898" stroke-width="8"') + rect(1100, 220, 160, 190, "#b8d0ec", 0, op(.7)) + rect(1270, 400, 10, 50, "#8e9aa8", 3)
    b += rect(1120, 90, 120, 40, "#e9c24e", 4) + rect(1130, 98, 100, 24, "#a07a18", 3, op(.3))
    b += rect(80, 90, 340, 400, "#9fc4e8", 0, op(.6)) + rect(80, 90, 340, 400, "none", 0, 'stroke="#8a98a8" stroke-width="10"') + line(250, 90, 250, 490, "#8a98a8", 8)
    b += vgrad(0, fy, W, 250, "#a8bcd2", "#667a96") + "".join(line(800 + (x - 800) * .4, fy, x, 900, "#ffffff", 2, op(.3)) for x in range(-800, 2400, 220))
    return b


def office_confession():
    b = b8_office() + b8_dim("#1a2440", .2)
    b += glass_table(680, 790, 1.7)
    b += s4711(1000, 850, 1.25, -1, "stand", back=False)
    # D clinging to him
    b += b8_dd(790, 870, 1.3, 1, "point", "shout")
    # the paper scrap near the door
    b += path("M1090 872 L1130 862 L1124 880 Z", "#f4f1ea") + path("M1086 868 q-10 -20 12 -22", "none", "#ffffff", 3, op(.6))
    b += b8_dim("#ffffff", .0)
    return b


def smirk_backing():
    b = b8_office() + b8_dim("#0c1220", .5)
    b += glow(1050, 520, 360, "#e8d8a0", .28)
    # S-4711 at his desk: crooked smirk, a lamp
    b += rect(820, 560, 640, 24, "#4a5262", 6) + rect(840, 584, 24, 200, "#3a424e") + rect(1420, 584, 24, 200, "#3a424e") + rect(960, 520, 30, 40, "#2a2f38") + path("M940 520 L1010 520 L990 470 Z", "#e9c24e")
    b += glass_chair(1240, 790, 1.5, 1) + s4711(1180, 784, 1.35, -1, "sit", head=dict(rx=19, ry=31, ear=6, skin="#dcbfa0", hs="crop", hc="#4a4038", eyes="slant", brows="thin", mouth="half", handles=True))
    b += folding_chair(1200, 792, 1.2, -1) if False else ""
    # D backing away, hands braced behind him against the desk edge
    b += b8_dd(560, 880, 1.35, 1, "stand", "shout", lean=-9)
    return b


def lavatory_neighbour():
    b = rect(0, 0, W, 900, "#dfe8ee") + "".join(line(0, y, W, y, "#c4d0d8", 2) for y in range(60, 700, 60)) + "".join(line(x, 0, x, 700, "#c4d0d8", 2) for x in range(0, W, 80))
    b += vgrad(0, 700, W, 200, "#a8b8c4", "#68788a") + rect(0, 696, W, 10, "#8a9aa8")
    # stairs going up to the right: stamping boots on the top step
    for k in range(9):
        b += rect(1060 + k * 56, 700 - k * 60, 600, 60, mix("#8a9aa8", "#c4d0d8", k / 10)) + rect(1060 + k * 56, 700 - k * 60, 600, 6, "#e8f0f6")
    b += rect(1500, 120, 100, 140, "#1a1e28") + "".join(rect(1510 + k * 40, 220, 26, 70, "#1a1e28") + rect(1500 + k * 40, 286, 44, 14, "#0e1016") for k in range(2))
    b += glow(1560, 160, 160, "#fff0c0", .25)
    # sinks along the wall
    for k in range(3):
        b += rect(80 + k * 220, 400, 150, 80, "#f6fafc", 10) + rect(80 + k * 220 + 70, 340, 10, 60, "#8a9aa8") + ell(155 + k * 220, 430, 60, 18, "#c4d0d8")
    # D on a bench, groaning, head in his hand; the bald neighbour stroking his shoulder
    b += rect(540, 716, 420, 28, "#a8b8c8", 6) + rect(560, 744, 24, 86, "#7a8a9a") + rect(910, 744, 24, 86, "#7a8a9a")
    b += b8_dd(740, 830, 1.4, 1, "sit", "blank", lean=8)
    bald = dict(rx=24, ry=34, ear=6, skin="#e6c8a6", hair=False, eyes="dot", brows="flat", mouth="smile", wrinkles=[lambda cx, cy: f"M{cx-16} {cy-24} Q{cx} {cy-30} {cx+16} {cy-24}", lambda cx, cy: f"M{cx-14} {cy-16} Q{cx} {cy-21} {cx+14} {cy-16}"])
    b += number_man(980, 880, 1.45, -1, "point", 3, head=bald)
    b += glow(1500, 200, 200, "#fff0c0", .3)
    return b


def clean_morning():
    b = glass_room() + b8_dim("#fff8e0", .12) + glow(300, 120, 420, "#fff6c0", .35)
    # the barometer on the wall
    b += circ(470, 290, 54, "#f2f2ea") + circ(470, 290, 54, "none", 'stroke="#8e9aa8" stroke-width="6"') + "".join(line(470 + math.cos(a) * 40, 290 + math.sin(a) * 40, 470 + math.cos(a) * 50, 290 + math.sin(a) * 50, "#4a525e", 3) for a in [k * .5 for k in range(-2, 11)]) + line(470, 290, 500, 262, "#c8302a", 4)
    b += glass_table(780, 700, 1.4) + rect(640, 540, 150, 14, "#f6f6ee", 2) + rect(660, 524, 120, 14, "#f2f2ea", 2) + rect(700, 514, 100, 12, "#f6f6ee", 2)
    b += folding_chair(1160, 810, 1.3, -1) + b8_dd(1140, 810, 1.4, 1, "sit", "calm")
    return b


# ---------------------------------------------------------------- no-people placeholders
if H is None:
    def _ph():
        return rect(0, 0, 1600, 900, "#5fa6e6")
    empty_square_machine = sky_swarm_birds = room_overturned = empty_city_morning = gas_bell_chamber = _ph
else:
    empty_square_machine, sky_swarm_birds, room_overturned, empty_city_morning, gas_bell_chamber = (
        H.empty_square_machine, H.sky_swarm_birds, H.room_overturned, H.empty_city_morning, H.gas_bell_chamber)


SCENES_8 = [
    ("35", 1, "801_room_hoop", room_hoop),
    ("35", 6, "802_street_scattered", street_scattered),
    ("35", 14, "803_platform_voice", platform_voice),
    ("35", 27, "804_u_with_rod", u_with_rod),
    ("35", 38, "805_laughing_rod", laughing_rod),
    ("36", 1, "806_benefactor_hands", benefactor_hands),
    ("36", 9, "807_benefactor_hammer", benefactor_hammer),
    ("36", 23, "808_empty_square_machine", empty_square_machine),
    ("37", 1, "809_dining_hall_tremor", dining_hall_tremor),
    ("37", 10, "810_sky_swarm_birds", sky_swarm_birds),
    ("37", 21, "811_room_overturned", room_overturned),
    ("38", 1, "812_smoke_at_table", smoke_at_table),
    ("38", 17, "813_white_pillow_blinds", white_pillow_blinds),
    ("39", 1, "814_night_storm_room", night_storm_room),
    ("39", 4, "815_empty_city_morning", empty_city_morning),
    ("39", 17, "816_office_confession", office_confession),
    ("39", 32, "817_smirk_backing", smirk_backing),
    ("39", 36, "818_lavatory_neighbour", lavatory_neighbour),
    ("40", 1, "819_clean_morning", clean_morning),
    ("40", 6, "820_gas_bell_chamber", gas_bell_chamber),
]

PART_ART_8 = {
    "35": "803_platform_voice",
    "36": "806_benefactor_hands",
    "37": "810_sky_swarm_birds",
    "38": "812_smoke_at_table",
    "39": "815_empty_city_morning",
    "40": "820_gas_bell_chamber",
}

FIGURES_8 = [
    {"part": "35", "after": 5, "art": "802_street_scattered", "caption": "Outside. Wind. A scattered crowd, and a banner above the heads.", "caption_ru": "На улице ветер, рассыпанная толпа, над головами транспарант."},
    {"part": "35", "after": 24, "art": "804_u_with_rod", "caption": "U came herself; the rod lay on the table.", "caption_ru": "Пришла сама Ю; шток лежал на столе."},
    {"part": "36", "after": 8, "art": "807_benefactor_hammer", "caption": "The hammer hung over me in silence.", "caption_ru": "Молот молча повис надо мной."},
    {"part": "37", "after": 5, "art": "809_dining_hall_tremor", "caption": "The tables shuddered; forks froze in the air.", "caption_ru": "Столы вздрогнули; вилки замерли в воздухе."},
    {"part": "38", "after": 4, "art": "813_white_pillow_blinds", "caption": "Those ten or fifteen minutes.", "caption_ru": "Эти десять, пятнадцать минут."},
    {"part": "39", "after": 25, "art": "817_smirk_backing", "caption": "The smirk grew ever more crooked.", "caption_ru": "Усмешка всё кривее."},
    {"part": "39", "after": 38, "art": "818_lavatory_neighbour", "caption": "A neighbour with an enormous bald brow.", "caption_ru": "Сосед с огромным лысым лбом."},
]

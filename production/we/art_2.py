#!/usr/bin/env python3
"""We (Zamyatin), block 2 (records 7-11): the illustrations. People scenes are drawn here; the no-people scenes come from art_2h (Haiku module, written later)."""
from we_common import *
from we_common import _bldgs, _id

try:
    import art_2h as H
except ImportError:
    H = None

HH = 900
CURT, CURT_D = "#8497b3", "#6a7d99"
HEAD_D = dict(rx=27, ry=28, ear=11, skin=SK, hs="crop", hc="#3a2a20", eyes="dot", brows="heavy", mouth="line")


# ---------------------------------------------------------------- helpers
def b2_wash(col, o=.2, y0=0, y1=HH):
    return rect(0, y0, W, y1 - y0, col, 0, op(o))


def b2_curtain(x0, x1, drop, col=CURT):
    """a lowered curtain over a strip of glass wall, from the ceiling to y = drop."""
    b = rect(x0, 0, x1 - x0, drop, col, 0, op(.96)) + rect(x0, drop - 14, x1 - x0, 14, CURT_D)
    b += "".join(line(x, 0, x, drop - 14, CURT_D, 3, op(.55)) for x in range(int(x0) + 24, int(x1), 48))
    b += path(f"M{x0} 0 L{x0+(x1-x0)*.5:.0f} 0 L{x0} {drop*.6:.0f} Z", "#ffffff", e=op(.12))
    return b


def b2_lilies(x, y, s=1.0, rot=0):
    """a sprig of lilies of the valley; (x, y) = the bottom of the stem."""
    b = path("M0 0 C4 -50 -6 -100 6 -150", "none", "#3f8a4a", 4)
    b += path("M0 -2 C-30 -20 -34 -70 -12 -96 C-8 -60 -4 -30 0 -2 Z", "#58a85a") + path("M4 -2 C30 -24 36 -64 22 -92 C12 -60 6 -30 4 -2 Z", "#4a9a52")
    for k in range(6):
        t = k / 5
        px, py = 6 - 8 * t + (14 if k % 2 else -4), -150 + 8 + k * 14
        b += path(f"M{6-4*t:.0f} {-150+k*14} Q{px:.0f} {py-12:.0f} {px:.0f} {py:.0f}", "none", "#4a9a52", 2) + circ(px, py + 4, 7, "#fdfdf6") + circ(px, py + 8, 4, "#e8ecd8")
    return f'<g transform="translate({x} {y}) rotate({rot}) scale({s})">{b}</g>'


def b2_cord(x0, y0, x1, y1, col="#2a2f38"):
    return path(f"M{x0} {y0} C{x0+60} {y0+80} {x1-60} {y1+60} {x1} {y1}", "none", col, 5)


def b2_hall_bg(wall="#dbe9f4", floor0="#e6f0f8", floor1="#8aa8c6", fy=640, windows=True, sun=True):
    b = rect(0, 0, W, fy, wall)
    if windows:
        for x in (120, 640, 1160):
            b += rect(x, 70, 320, 420, "#7cbcf0") + vgrad(x, 70, 320, 420, "#4a98e6", "#cfe8f8") + rect(x, 70, 320, 420, "none", 0, 'stroke="#9aa8b8" stroke-width="10"') + line(x + 160, 70, x + 160, 490, "#9aa8b8", 6)
            b += path(f"M{x+10} 80 L{x+120} 80 L{x+10} 300 Z", "#ffffff", e=op(.3))
    b += rect(0, fy - 20, W, 20, "#8a98a8") + vgrad(0, fy, W, HH - fy, floor0, floor1)
    b += "".join(line(800 + (x - 800) * .4, fy, x, HH, "#ffffff", 2, op(.35)) for x in range(-800, 2400, 220)) + "".join(line(0, fy + (HH - fy) * (k / 5) ** 2, W, fy + (HH - fy) * (k / 5) ** 2, "#ffffff", 2, op(.3)) for k in range(1, 6))
    if sun:
        b += sunrays(1500, -40, .3)
    return b


def b2_armchair(x, y, s=1.0, flip=1, col="#6a4a72"):
    """a low armchair, front view; y = floor; seat top at 70*s."""
    return g(rect(-70, -150, 140, 86, shade(col, .1), 16) + rect(-86, -90, 28, 90, col, 12) + rect(58, -90, 28, 90, col, 12) + rect(-62, -76, 124, 40, tint(col, .12), 10) +
             rect(-74, -36, 148, 34, col, 8) + rect(-70, -6, 14, 10, "#2a1c2a") + rect(56, -6, 14, 10, "#2a1c2a"), x, y, s, flip)


def b2_bench(x0, x1, seat_y):
    """a long glass-and-steel bench in the train: seat at seat_y, back cushion above."""
    b = rect(x0, seat_y - 130, x1 - x0, 110, "#b6c6da", 14) + rect(x0, seat_y - 130, x1 - x0, 24, "#d4e0ee", 12) + rect(x0 - 6, seat_y - 24, x1 - x0 + 12, 28, "#7e91ab", 8)
    b += rect(x0 + 10, seat_y + 4, 14, 90, "#566a86") + rect(x1 - 24, seat_y + 4, 14, 90, "#566a86")
    return b


def b2_drops(seed, x0, x1, y0, y1, n=20, col="#ffffff", o=.8):
    r = R(seed)
    return "".join(ell(r.uniform(x0, x1), r.uniform(y0, y1), r.uniform(2, 4.5), r.uniform(3, 6), col, op(o)) for _ in range(n))


def b2_spray(x, y, dirx=1, n=14, seed=2, s=1.0):
    """spittle of the speaking poet: tiny drops flying out of the mouth."""
    r = R(seed)
    return "".join(circ(x + dirx * r.uniform(10, 90) * s, y + r.uniform(-20, 26) * s, r.uniform(1.6, 3.6) * s, "#ffffff", op(f"{r.uniform(.5, .9):.2f}")) for _ in range(n))


def b2_book(x, y, s=1.0, rot=0, col="#2a4a6a"):
    return f'<g transform="translate({x} {y}) rotate({rot}) scale({s})">' + rect(-34, -8, 68, 12, col, 2) + rect(-32, -14, 64, 8, "#f2f0e6", 2) + rect(-34, -14, 4, 18, shade(col, .2)) + "</g>"


# ---------------------------------------------------------------- 202: S-4711 on the train
def s4711_train():
    b = train_interior()
    b += rect(0, 440, W, 262, "#8a9aae") + rect(0, 676, W, 26, "#556478")  # hide the high benches
    b += b2_bench(300, 1250, 655) + b2_bench(1330, 1600, 655)
    b += number_man(1470, 790, 1.5, -1, "sit", 41, num="M-12") + number_woman(1380, 790, 1.5, -1, "sit", 17)
    b += number_man(120, 790, 1.6, 1, "sit", 52) + number_woman(210, 790, 1.6, 1, "sit", 23)
    b += d503(560, 800, 1.85, 1, "sit") + s4711(910, 800, 1.85, -1, "sit")
    # the gimlets: thin rays from S-4711's eyes to D's face
    b += path("M846 392 L640 380", "none", "#ffe88a", 3, op(.55)) + path("M846 402 L640 394", "none", "#ffe88a", 2, op(.45))
    b += "".join(path(f"M{560+dx} {300+dy} q14 -14 28 0 q14 14 28 0", "none", "#ffffff", 3, op(.4)) for dx, dy in ((-70, -70), (0, -110), (-10, -26)))
    b += b2_wash("#0e1a30", .1)
    return b


# ---------------------------------------------------------------- 203: lilies of the valley
def lilies_avenue():
    b = avenue("day")
    b += column(560, 590, 4, .5, -1, dx=-40, gap=96, seed=8) + number_man(1200, 640, .75, -1, "walk", 5) + number_woman(1330, 650, .8, -1, "walk", 6) + number_man(300, 650, .8, 1, "walk", 9)
    b += o90(520, 880, 2.0, 1, "stand", **dict(head=dict(rx=27, ry=28, ear=4, skin="#f4d4c0", hs="fringe", hc="#f0d070", eyes="round", iris="#4f90e0", brows="anx", bc="#c8a050", mouth="frown", lip=PINK_D, blush=True)))
    b += d503(1080, 880, 2.0, -1, "arm_up")
    b += b2_lilies(960, 246, 1.0, 8)
    b += glow(520, 400, 240, "#ffd4e2", .25)
    return b


# ---------------------------------------------------------------- 204: problem-book evening
def problem_book():
    b = glass_room(True)
    b += b2_wash("#2a2a6a", .38, 0, 640) + b2_wash("#2a2a6a", .22, 640, 900)
    b += glass_chair(760, 740, 1.75, 1) + o90(760, 740, 2.0, 1, "sit", lean=-8)
    b += glass_table(780, 700, 1.4)
    b += d503(1150, 850, 1.95, -1, "stand")
    b += rect(660, 494, 190, 10, "#f2f0e6", 2) + rect(670, 486, 170, 10, "#fffdf2", 2) + line(685, 491, 810, 491, "#7e91ab", 2)
    b += glow(900, 470, 160, "#ffe6a8", .3) + circ(900, 460, 14, "#fff6c0", op(.8))
    return b


# ---------------------------------------------------------------- 205: Plapa at school
def plapa_school():
    b = b2_hall_bg()
    b += rect(1000, 600, 520, 50, "#c0ccd8", 6) + rect(1000, 600, 520, 14, "#e8f0f8", 6)
    b += plapa(1260, 604, 1.42, -1)
    # the cord from his back to the duty boy
    b += b2_cord(1330, 330, 1620, 520) + number_man(1540, 650, 1.0, -1, "arms_up" if False else "stand", 77, num="B-1")
    # sound: Plya-plya-plya
    b += "".join(path(f"M{1130-k*44} {188-k*26} Q{1100-k*58} {188} {1130-k*44} {188+k*26}", "none", "#7e91ab", 5, op(.7 - k * .14)) for k in range(1, 5))
    # rows of boys from behind
    b += crowd(820, 960, cols=6, rows=4, s=.88, back=True, gap=150, row_gap=62, shrink=.92, seed=15, women=0, vp_x=1100)
    # a boy howling at the front: "Take root of minus one out of me!"
    b += d503(250, 900, 1.15, 1, "arms_up", num="D-503", head=dict(rx=26, ry=28, ear=11, skin=SK, hs="crop", hc="#3a2a20", eyes="dot", brows="anx", mouth="open"))
    b += "".join(path(f"M{232+k*34} {600-abs(k)*6} l{k*8} -24", "none", "#4a98e6", 4, op(.8)) for k in (-2, -1, 0, 1, 2))
    return b


# ---------------------------------------------------------------- 206: the Bureau of Guardians
def bureau_queue():
    fy = 600
    b = sky("day") + _bldgs(fy - 40, 4, 60, 160, 60, 120, "#cfe4f4", 22) + pavement(fy, "#e4f2fb", "#8fb4d6")
    # the glass wall of the Bureau with a golden sign band (abstract letters)
    b += rect(180, 120, 1240, 480, "#cfe6f6", 0, op(.5)) + rect(180, 120, 1240, 480, "none", 0, 'stroke="#8e9aa8" stroke-width="10"')
    # queue inside
    b += crowd(800, 560, cols=8, rows=5, s=.52, back=False, gap=130, row_gap=48, shrink=.93, seed=9, women=.4)
    b += rect(180, 120, 1240, 480, "#eaf6ff", 0, op(.32)) + path("M190 130 L700 130 L190 480 Z", "#ffffff", e=op(.28)) + path("M900 130 L1160 130 L900 600 L640 600 Z", "#ffffff", e=op(.12))
    b += rect(180, 120, 1240, 100, "#e9c24e", 0, op(.95)) + "".join(rect(240 + i * 54, 142, 30, 56, "#fff2b0", 4) for i in range(21)) + "".join(rect(247 + i * 54, 150, 10, 40, "#a07a18", 2) for i in range(21) if i % 3 != 1)
    b += glow(800, 170, 520, "#fff2b0", .3)
    b += "".join(line(x, 220, x, 600, "#8e9aa8", 5) for x in (480, 800, 1120))
    b += rect(150, 596, 1300, 30, "#aab6c4", 0, op(.9))
    # the three of them in front
    b += d503(560, 880, 2.0, 1, "stand", back=True)
    b += r13(1000, 860, 1.8, -1, "arm_up") + o90(1160, 870, 1.8, -1, "stand")
    b += b2_spray(950, 560, -1, 12, 3)
    return b


# ---------------------------------------------------------------- 207: R-13's room in the sun
def r13_room():
    b = glass_room(True)
    b += rect(0, 0, W, 640, "#fff4c0", 0, op(.16)) + sunrays(1300, -30, .32) + "".join(path(f"M{x} 0 L{x+180} 0 L{x-300} 900 L{x-480} 900 Z", "#fff4c0", e=op(.07)) for x in (500, 900, 1300))
    # the planes are shifted: crooked chairs
    b += f'<g transform="rotate(9 1200 700)">' + glass_chair(1200, 720, 1.2, -1) + "</g>" + f'<g transform="rotate(-7 300 800)">' + glass_chair(300, 800, 1.2) + "</g>"
    b += glass_chair(760, 790, 1.85, 1)
    b += r13(760, 790, 1.8, 1, "sit") + o90(868, 742, 1.6, 1, "sit")
    b += d503(400, 840, 2.0, 1, "stand")
    b += b2_spray(800, 345, 1, 12, 5, 1.0)
    return b


# ---------------------------------------------------------------- 208: R-13 turns away
def r13_silence():
    b = glass_room(True)
    b += b2_wash("#5a6c90", .22, 0, 900) + glow(300, 120, 420, "#dfe8f4", .25)
    b += glass_table(500, 720, 1.5) + glass_chair(300, 760, 1.4, 1)
    b += d503(330, 776, 1.8, 1, "sit") + o90(660, 790, 1.7, -1, "stand")
    b += r13(1140, 900, 2.5, 1, "stand", back=True)
    return b


# ---------------------------------------------------------------- 210: Cube Square
def cube_square_day():
    b = cube_square(True)
    b += "".join(path(f"M{x} 250 L{x+90} 250 L{x+40} 20 Z", "#ffffff", e=op(.06)) for x in (200, 700, 1200))
    # the Benefactor on top of the Cube, the Machine beside him
    b += rect(850, 490, 60, 34, "#9aa8b8", 3) + rect(860, 470, 8, 22, "#6e7884") + rect(890, 466, 8, 26, "#6e7884")
    b += benefactor(800, 535, .62, 1, "stand")
    # the condemned on the steps of the Cube, hands bound with purple ribbon
    b += number_man(704, 652, .42, 1, "stand", 31, num=None, skin="#e6ece8", unif="#d8e2e8") + rect(699, 586, 12, 4, "#8a4a9a") + rect(672, 640, 66, 10, "#ffffff", 3, op(.7))
    # the front rows of the tribunes: children and women with red lips, from behind
    b += crowd(800, 1040, cols=9, rows=2, s=1.05, back=True, gap=190, row_gap=70, seed=12, women=.4, vp_x=800)
    b += glow(800, 520, 260, "#fff6d0", .35)
    return b


# ---------------------------------------------------------------- 211: the Machine, the ray
def machine_ray():
    b = f'<g transform="translate({1030-800*1.7:.0f} {640-620*1.7:.0f}) scale(1.7)">' + cube_square(True) + "</g>"
    b += rect(0, 0, W, HH, "#0e1630", 0, op(.2))
    # machine on the Cube with the lever
    b += rect(930, 410, 220, 120, "#aab6c4", 8) + rect(930, 410, 220, 18, "#dfe8f2", 8) + "".join(circ(962 + k * 52, 470, 16, "#2a3a60") + circ(962 + k * 52, 470, 16, "none", 'stroke="#e8f0f8" stroke-width="4"') for k in range(4))
    b += path("M1150 450 L1240 380", "none", "#6e7884", 10) + circ(1240, 380, 12, "#d84a3a")
    b += benefactor(1010, 414, .76, 1, "stand")
    # the ray and the glowing haze on the steps
    b += path("M1070 440 L770 640 L728 622 L1050 410 Z", "#e8faff", e=op(.8)) + path("M1060 428 L744 632", "none", "#ffffff", 6, op(.95))
    b += glow(740, 620, 230, "#dff8ff", .8) + ell(740, 640, 110, 26, "#ffffff", op(.6)) + path("M700 640 C690 520 770 520 780 640 Z", "#eefcff", e=op(.55))
    b += "".join(line(740, 640, 740 + math.cos(a) * 200, 640 + math.sin(a) * 90, "#ffffff", 3, op(.4)) for a in (3.4, 3.8, 4.4, 5.2, 5.9, 6.2))
    # R-13 pale on the tribune in the foreground, looking at nobody
    b += rect(0, 700, 640, 40, "#cddcea") + rect(0, 740, 640, 160, "#a9c1d8") + line(0, 740, 640, 740, "#ffffff", 4)
    b += r13(260, 800, 2.0, 1, "sit", skin="#a8907c", head=dict(rx=30, ry=29, ear=7, skin="#a8907c", hs="curly", hc="#17100e", eyes="round", iris="#2a1a14", brows="anx", bc="#17100e", mouth="line", lip="#a04a3a")) + number_man(650, 800, 1.7, 1, "sit", 61, back=True)
    b += crowd(1200, 1000, cols=7, rows=2, s=1.0, back=True, gap=200, row_gap=66, seed=14, women=.5)
    return b


# ---------------------------------------------------------------- 212: the controller U
def vestibule_letter():
    fy = 620
    b = rect(0, 0, W, fy, "#e1edf7") + rect(0, 0, W, fy, "#ffffff", 0, op(.2))
    b += rect(60, 60, 360, 560, "#9ad0f4") + vgrad(60, 60, 360, 560, "#5aa8ea", "#d8ecf8") + rect(60, 60, 360, 560, "none", 0, 'stroke="#9aa8b8" stroke-width="10"') + line(240, 60, 240, 620, "#9aa8b8", 6)
    b += circ(1260, 210, 78, "#f6f6f0") + circ(1260, 210, 78, "none", 'stroke="#8e9aa8" stroke-width="8"') + "".join(line(1260 + math.cos(a) * 62, 210 + math.sin(a) * 62, 1260 + math.cos(a) * 72, 210 + math.sin(a) * 72, "#3a4252", 4) for a in [k * math.pi / 6 for k in range(12)])
    b += line(1260, 210, 1260, 160, "#3a4252", 5) + line(1260, 210, 1292, 224, "#3a4252", 4)
    b += rect(0, fy - 20, W, 20, "#8a98a8") + vgrad(0, fy, W, HH - fy, "#e8f2fa", "#8aa8c6") + "".join(line(800 + (x - 800) * .4, fy, x, HH, "#ffffff", 2, op(.35)) for x in range(-800, 2400, 220))
    b += rect(560, 560, 540, 16, "#e8f4fc", 4, op(.9)) + rect(572, 576, 14, 190, "#d6ecf8", 0, op(.7)) + rect(1074, 576, 14, 190, "#d6ecf8", 0, op(.7))
    b += glass_chair(820, 770, 1.9, 1) + u_monitor(820, 770, 1.95, 1, "sit")
    b += rect(600, 540, 300, 14, "#f6f4ea", 2) + rect(620, 534, 250, 8, "#fffdf6", 2) + circ(740, 538, 7, "#1a2a5a") + path("M742 536 q10 -6 26 -2", "none", "#1a2a5a", 3)
    b += rect(980, 540, 70, 24, "#fff3f6", 2) + path("M980 540 L1015 556 L1050 540", "none", "#d9628a", 2)
    b += d503(350, 880, 2.0, 1, "stand") + number_woman(1380, 880, 1.9, -1, "stand", 14)
    b += b2_wash("#fff6d0", .06)
    return b


# ---------------------------------------------------------------- 214: at I-330's table
def office_ticket():
    b = glass_room(True)
    b += b2_curtain(0, 370, 520) + b2_curtain(1210, 1600, 400)
    b += i330(830, 700, 1.5, 1, "sit")
    b += glass_table(800, 720, 1.5)
    b += d503(440, 860, 2.05, 1, "arm_up" if False else "point")
    b += pink_ticket(600, 520, .9, -8) + rect(800, 504, 120, 8, "#f4f0e0", 2)
    b += glow(800, 400, 360, "#fff2c0", .25)
    return b


# ---------------------------------------------------------------- 215: saffron dress, green flask
def yellow_dress_scene():
    b = glass_room(True)
    b += b2_curtain(0, 400, 640) + b2_curtain(400, 800, 640) + b2_curtain(800, 1200, 640) + b2_curtain(1200, 1600, 640)
    b += b2_wash("#2a1a3a", .28, 0, 900) + glow(1100, 420, 600, "#ffcf70", .4)
    b += b2_armchair(1130, 800, 2.1, -1) + i330(1120, 810, 1.85, -1, "sit", "yellow")
    # smoke of the thin paper tube
    b += smoke(1000, 380, .5, "#bfc4d0") + rect(996, 386, 40, 4, "#f4f0e0", 2) + circ(994, 388, 4, "#ff7a30")
    # little square table, green flask, two tiny glasses, pink ticket with ash
    b += rect(560, 700, 250, 18, "#d8ecf8", 4, op(.85)) + rect(580, 718, 14, 130, "#d6ecf8", 0, op(.7)) + rect(776, 718, 14, 130, "#d6ecf8", 0, op(.7))
    b += path("M640 700 L640 620 Q640 596 662 592 L662 560 L676 560 L676 592 Q698 596 698 620 L698 700 Z", "#6adf48", e=op(.85)) + glow(669, 650, 90, "#7aff58", .45)
    b += "".join(path(f"M{x} 700 L{x-4} 668 L{x+22} 668 L{x+18} 700 Z", "#b8f09a", e=op(.8)) + rect(x + 6, 698, 6, 8, "#e8f4fc") for x in (726, 760))
    b += pink_ticket(588, 690, .5, -4) + circ(598, 686, 5, "#7a7a80", op(.8))
    b += folding_chair(420, 866, 2.0, 1) + d503(420, 866, 2.1, 1, "sit")
    return b


# ---------------------------------------------------------------- 216: the kiss (silhouette)
def kiss_chair():
    b = vgrad(0, 0, W, HH, "#2a1a44", "#6a2a4a", "#c8602a")
    b += glow(1250, 560, 620, "#ffb040", .5) + glow(300, 700, 380, "#6adf48", .35)
    b += "".join(rect(x, 0, 150, 720, "#4a3a6a", 0, op(.5)) + line(x + 75, 0, x + 75, 720, "#2a1a44", 3, op(.6)) for x in (60, 360, 660, 960, 1260))
    # a glass of green poison in the foreground
    b += rect(150, 800, 200, 14, "#cfe8d0", 4, op(.6)) + path("M220 800 L212 726 L290 726 L282 800 Z", "#7aef58", e=op(.8)) + path("M250 800 L250 836", "none", "#cfe8d0", 6) + glow(250, 770, 150, "#7aff58", .5)
    # the chair back
    b += path("M560 900 L560 520 C560 470 620 450 680 450 L760 450 L760 900 Z", "#3a2a48")
    # D-503: shoulders and head in profile, looking right
    b += path("M470 900 C470 760 520 690 640 680 C760 676 860 700 880 790 L890 900 Z", UNIF_D) + circ(640, 800, 20, BADGE, op(.9))
    b += rect(700, 600, 56, 100, "#c79a7c") + ell(742, 520, 74, 84, "#d4a888")
    b += path("M668 500 C664 430 740 420 800 450 C770 470 720 466 690 500 Z", "#3a2a20") + ell(690, 536, 20, 32, "#c79a7c") + ell(690, 536, 9, 18, "#a87a5e")
    b += path("M806 520 L840 556 L806 568 Z", "#d4a888") + circ(786, 516, 9, "#ffffff") + circ(790, 516, 4.5, "#2a1c14") + path("M762 494 L806 484", "none", "#2a1c14", 6)
    # I-330 leaning over him from the right, in yellow; her arm round his neck
    b += path("M1250 900 C1220 740 1180 660 1060 620 C960 590 900 640 900 720 C900 800 960 860 1000 900 Z", "#f0c020") + path("M1250 900 C1220 740 1180 660 1060 620", "none", "#ffe880", 6, op(.8))
    b += path("M1020 640 C900 640 760 640 690 612", "none", "#f0c020", 34) + path("M1020 640 C900 640 760 640 690 612", "none", "#d89a10", 3, op(.5)) + circ(694, 606, 17, "#f0dcc8")
    b += rect(940, 560, 56, 100, "#e8cdb8") + ell(940, 474, 70, 82, "#f0dcc8")
    b += path("M1010 520 C1030 400 930 360 880 410 C860 430 872 456 876 480 C900 450 950 450 960 520 C970 590 1000 610 1010 560 Z", "#120c10")
    b += path("M894 470 C910 486 920 484 932 472", "none", "#120c10", 5) + path("M880 454 L934 440", "none", "#120c10", 5)
    b += path("M880 500 L850 536 L884 546 Z", "#f0dcc8") + path("M832 548 C842 556 852 556 862 548", "none", "#a82030", 6)
    b += glow(846, 552, 60, "#ff90a8", .8)
    return b


# ---------------------------------------------------------------- 219: the mirror
def mirror_morning():
    b = glass_room(True)
    b += b2_wash("#d8c488", .3, 0, 640) + rect(0, 0, W, 640, "#fff0c0", 0, op(.18)) + b2_wash("#5a6a90", .22, 640, 900)
    # the mirror
    mx, my, mw, mh = 520, 90, 560, 640
    b += rect(mx - 22, my - 22, mw + 44, mh + 44, "#b8923a", 14) + rect(mx - 10, my - 10, mw + 20, mh + 20, "#8a6a22", 8) + rect(mx, my, mw, mh, "#cbd4de")
    cid = _id()
    inner = rect(mx, my, mw, mh, "#aeb6c4") + vgrad(mx, my, mw, mh, "#b8c0ce", "#8a94a8") + rect(mx, my + 460, mw, 180, "#8a96aa")
    inner += d503(mx + 300, my + mh - 24, 1.78, 1, "stand", head=dict(HEAD_D, brows="heavy", wrinkles=[lambda cx, cy: f"M{cx} {cy-26} L{cx} {cy-12}"]))
    inner += path(f"M{mx+30} {my+30} L{mx+210} {my+30} L{mx+30} {my+330} Z", "#ffffff", e=op(.28))
    b += f'<defs><clipPath id="{cid}"><rect x="{mx}" y="{my}" width="{mw}" height="{mh}"/></clipPath></defs><g clip-path="url(#{cid})">{inner}</g>'
    b += glass_table(1330, 760, 1.2) + b2_book(1340, 618, 1.2, -4, "#2a4a6a")
    b += d503(300, 900, 2.3, 1, "stand", back=True)
    return b


# ---------------------------------------------------------------- 220: R-13 reciting the paradise poem
def paradise_poem():
    b = glass_room(True)
    b += b2_wash("#4a4a8a", .16, 0, 900)
    # the thought of the poem: a tree, the serpent under a boot
    bub = circ(1180, 230, 190, "#ffffff", op(.55)) + circ(1180, 230, 190, "none", 'stroke="#ffffff" stroke-width="4" opacity=".8"')
    bub += rect(1170, 240, 20, 130, "#6a4a2e") + "".join(circ(1180 + dx, 200 + dy, 52, c) for dx, dy, c in ((0, 0, "#3f8a4a"), (-50, 20, "#2f7a3a"), (50, 20, "#4a9a52"), (0, -40, "#58a85a"))) + circ(1160, 190, 9, "#d8301c") + circ(1214, 218, 9, "#d8301c")
    bub += path("M1060 372 C1100 340 1130 390 1170 360 C1210 330 1240 390 1290 360", "none", "#2a6a3a", 14) + circ(1296, 356, 10, "#2a6a3a")
    bub += path("M1180 300 L1200 300 L1210 336 C1250 340 1252 372 1224 380 L1168 380 L1174 336 Z", UNIF_L) + rect(1166, 376, 66, 14, "#2a2f38", 4)
    b += f'<g transform="translate(500 175) scale(.78) translate(-1180 -230)">{bub}</g>'
    # the room, the armchair, D-503 and R-13
    b += glass_table(560, 720, 1.4) + b2_armchair(400, 840, 1.9) + d503(400, 840, 1.9, 1, "sit", head=dict(HEAD_D, brows="anx", mouth="frown"))
    b += r13(930, 860, 2.2, -1, "arm_up")
    b += b2_spray(840, 475, -1, 22, 9, 1.8)
    return b


# ---------------------------------------------------------------- 221: R-13 leaves, D-503 alone
def r13_leaves():
    b = glass_room(True)
    b += b2_wash("#caa86a", .22, 0, 640) + b2_wash("#2a2a5a", .2, 640, 900) + rect(0, 0, W, 640, "#f6e6b0", 0, op(.15))
    b += glass_table(760, 710, 1.4) + b2_book(820, 512, 1.5, 6, "#7a2a3a")
    b += glass_door(1470, 690, 1.15)
    b += r13(1370, 780, 1.9, -1, "walk")
    b += b2_armchair(330, 840, 2.0) + d503(330, 840, 2.0, 1, "sit", head=dict(HEAD_D, brows="anx", mouth="frown"))
    # the other self: a pale translucent double writhing on the bed
    b += f'<g opacity=".38">' + d503(130, 706, 1.5, 1, "arms_up", unif="#e8f0f8") + "</g>"
    return b


# ---------------------------------------------------------------- fallbacks for the Haiku pictures
def _ph(note):
    def f():
        return rect(0, 0, W, HH, "#5a7aa8")
    f.__name__ = note
    return f


def _h(name):
    return getattr(H, name) if H is not None and hasattr(H, name) else _ph(name)


SCENES_2 = [
    ("7", 1, "201_dream_juice", _h("dream_juice")),
    ("7", 8, "202_s4711_train", s4711_train),
    ("7", 23, "203_lilies_avenue", lilies_avenue),
    ("7", 41, "204_problem_book", problem_book),
    ("8", 1, "205_plapa_school", plapa_school),
    ("8", 3, "206_bureau_queue", bureau_queue),
    ("8", 19, "207_r13_room", r13_room),
    ("8", 31, "208_r13_silence", r13_silence),
    ("8", 39, "209_curtained_houses", _h("curtained_houses")),
    ("9", 1, "210_cube_square", cube_square_day),
    ("9", 12, "211_machine_ray", machine_ray),
    ("10", 1, "212_vestibule_letter", vestibule_letter),
    ("10", 8, "213_white_night", _h("white_night")),
    ("10", 13, "214_office_ticket", office_ticket),
    ("10", 29, "215_yellow_dress", yellow_dress_scene),
    ("10", 46, "216_kiss_chair", kiss_chair),
    ("10", 52, "217_crimson_glass", _h("crimson_glass")),
    ("10", 67, "218_badge_pavement", _h("badge_pavement")),
    ("11", 1, "219_mirror_morning", mirror_morning),
    ("11", 7, "220_paradise_poem", paradise_poem),
    ("11", 20, "221_r13_leaves", r13_leaves),
]

PART_ART_2 = {"7": "201_dream_juice", "8": "206_bureau_queue", "9": "210_cube_square", "10": "215_yellow_dress", "11": "219_mirror_morning"}

FIGURES_2 = [
    {"part": "7", "after": 17, "art": "202_s4711_train", "caption": "S-4711 sits down beside D-503", "caption_ru": "S-4711 садится рядом с D-503"},
    {"part": "8", "after": 30, "art": "207_r13_room", "caption": "In R-13's room", "caption_ru": "В комнате у R-13"},
    {"part": "9", "after": 16, "art": "211_machine_ray", "caption": "The Machine of the Benefactor", "caption_ru": "Машина Благодетеля"},
    {"part": "10", "after": 44, "art": "215_yellow_dress", "caption": "The saffron dress and the green liqueur", "caption_ru": "Шафранное платье и зелёный ликёр"},
    {"part": "11", "after": 16, "art": "220_paradise_poem", "caption": "R-13 reads his poem about paradise", "caption_ru": "R-13 читает поэму о рае"},
]

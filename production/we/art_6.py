#!/usr/bin/env python3
"""We, block 6 (records 26-30): the illustrations with people (the no-people ones come from art_6h, written later by the Haiku helper)."""
from we_common import *
from we_common import _fig

try:
    import art_6h as HK   # (not named H: that is the picture height constant)
except ImportError:
    HK = None


# ---------------------------------------------------------------- helpers
def b6_placeholder():
    return rect(0, 0, W, 900, "#5fa6e6")


def b6_dim(o=.3, col="#2a3550"):
    return rect(0, 0, W, 900, col, 0, op(o))


def b6_fur(x, y, s=1.0, flip=1, seed=0, pose="stand", back=False):
    """A furred person of the wild beyond the Wall: glossy fur (old ivory, red-brown, tawny, grey), shaggy head, no badge."""
    r = R(seed * 5 + 1)
    fur = r.choice(["#b8864a", "#d8c8a4", "#8a5a3a", "#a89070", "#c49a5a", "#6a5a4a", "#e0d0b0"])
    hd = dict(rx=r.choice([24, 26, 28]), ry=r.choice([27, 29, 30]), ear=r.choice([6, 9]), skin=shade(fur, .1), hs="curly", hc=shade(fur, .35), eyes="dot",
              brows="heavy", bc=shade(fur, .5), mouth=r.choice(["line", "open", "smile"]), lip="#6a3a2a")
    dk, lt = shade(fur, .3), tint(fur, .3)
    ticks = "".join(path(f"M{px} {py} l{r.uniform(-4, 4):.0f} {r.uniform(9, 16):.0f}", "none", dk if k % 2 else lt, 2.2)
                    for k, (px, py) in enumerate((r.uniform(-34, 34), r.uniform(-250, -130)) for _ in range(46)))
    ticks += "".join(path(f"M{sd*30} {-250 + k*14} l{sd*9} 6 l{-sd*4} 6", "none", dk, 2.6) for sd in (-1, 1) for k in range(7))
    return _fig(x, y, s * r.uniform(.95, 1.08), flip, pose, back, None, over=ticks, head=hd, build=r.uniform(1.0, 1.25), tall=r.uniform(.94, 1.04), unif=fur, skin=shade(fur, .08),
                sleeve=fur, hands=11, collar=shade(fur, .2), shoe=shade(fur, .4))


def b6_sheet(x, y, w=300, h=190, rot=0):
    """a white paper sheet with blue abstract marks (no letters)."""
    b = rect(0, 0, w, h, "#f8f6ee", 3) + rect(0, 0, w, h, "none", 3, 'stroke="#c8c4b4" stroke-width="3"')
    b += "".join(path(f"M{w*.14+i*w*.1:.0f} {h*.3:.0f} L{w*.14+i*w*.1:.0f} {h*.74:.0f} L{w*.14+i*w*.1+w*.06:.0f} {h*.3:.0f} L{w*.14+i*w*.1+w*.06:.0f} {h*.74:.0f}", "none", "#3a5aa8", 11) for i in range(7))
    return f'<g transform="translate({x} {y}) rotate({rot})">{b}</g>'


def b6_newspaper(x, y, s=1.0, rot=-8):
    b = rect(-90, -120, 180, 130, "#eceae0", 3) + line(0, -120, 0, 10, "#b8b4a4", 3)
    b += "".join(line(-80, -104 + k * 15, -10, -104 + k * 15, "#8a8a88", 3) + line(10, -104 + k * 15, 80, -104 + k * 15, "#8a8a88", 3) for k in range(7))
    b += rect(-80, -112, 60, 14, "#3a5aa8")
    return f'<g transform="translate({x} {y}) rotate({rot}) scale({s})">{b}</g>'


def b6_concrete_corridor(door=True, warm=True):
    """a grey concrete corridor in perspective, vanishing point (800, 430), a heavy door on the right wall with light behind."""
    vx, vy = 800, 430
    b = rect(0, 0, W, H, "#4a4e56")
    for i in range(12):
        f = .76 ** i
        wd, hh = 1700 * f, 1100 * f
        b += rect(vx - wd / 2, vy - hh * .55, wd, hh, mix("#8a8e94", "#2a2c32", min(1, i / 10)), 0, 'stroke="#2c2e34" stroke-width="3"')
    b += path(f"M0 0 L{vx-60} {vy-70} L{vx+60} {vy-70} L{W} 0 Z", "#6a6e76") + path(f"M0 {H} L{vx-60} {vy+60} L{vx+60} {vy+60} L{W} {H} Z", "#5c6068")
    b += "".join(line(vx + (x - vx) * .06, vy + 60, x, H, "#3c3e44", 3, op(.7)) for x in range(-400, 2000, 200))
    for i in range(1, 8):
        f = .76 ** i
        yy = vy - 550 * f * 1.0
        b += glow(vx, yy + 24 * f, 150 * f + 30, "#ffe8a0", .5) + rect(vx - 40 * f, yy - 4, 80 * f, 12 * f + 3, "#fff2c0")
    if door:
        b += path("M1180 120 L1420 40 L1420 700 L1180 600 Z", "#3a3c42") + path("M1210 180 L1390 120 L1390 650 L1210 590 Z", "#6a4a38")
        if warm:
            b += path("M1210 180 L1390 120 L1390 650 L1210 590 Z", "#ffc060", e=op(.35)) + glow(1300, 400, 360, "#ffb040", .55)
    b += "".join(ell(vx + dx, vy + 190 + k * 70, 150 - k * 20, 12, "#8a9aaa", op(.5)) for k, dx in ((0, -300), (1, 260), (2, -60)))
    return b


def b6_cloud(x, y, s=1.0, col="#ffffff", o=.9):
    return g(ell(0, 0, 150, 46, col, op(o)) + ell(-70, -24, 80, 46, col, op(o)) + ell(40, -42, 90, 56, col, op(o)) + ell(110, -10, 70, 38, col, op(o)), x, y, s)


def b6_rays(x, y, n=14, col="#fff6c8", o=.16, rot0=0, L=1600):
    out = ""
    for k in range(n):
        a = math.radians(rot0 + k * 360 / n)
        a2 = a + math.radians(5)
        out += path(f"M{x} {y} L{x+L*math.cos(a):.0f} {y+L*math.sin(a):.0f} L{x+L*math.cos(a2):.0f} {y+L*math.sin(a2):.0f} Z", col, e=op(o))
    return out


# ---------------------------------------------------------------- the scenes with people
def morning_gazette():
    b = glass_room()
    b += glow(1300, 80, 600, "#fff6d0", .35)
    b += folding_chair(980, 840, 1.45)
    b += d503(980, 840, 1.5, pose="sit")
    b += b6_newspaper(978, 706, 1.05, 0)
    return b


def avenue_mephi_crowd():
    b = avenue()
    # a glass wall on the left with the white sheet
    b += path("M0 60 L420 150 L420 680 L0 800 Z", "#cfe4f4", e=op(.75)) + path("M0 60 L420 150 L420 680 L0 800 Z", "none", "#ffffff", 4)
    b += b6_sheet(40, 300, 280, 180, 8)
    b += glow(180, 400, 280, "#ffffff", .35)
    # crowd of backs gathered under the sheet
    for i, (x, y, s) in enumerate(((330, 880, 1.2), (520, 850, 1.1), (700, 820, .98), (250, 810, 1.0), (880, 790, .86), (440, 770, .9), (1010, 760, .74), (610, 740, .78))):
        fn = number_woman if i % 3 == 1 else number_man
        b += fn(x, y, s, 1, "stand", i + 3, True)
    b += s4711(300, 640, .8, 1, "arm_up", back=True)
    # a few walkers elsewhere, hurrying on
    b += "".join(number_man(1180 + 130 * k, 700 - 6 * k, .62 - .04 * k, -1, "walk", 30 + k) for k in range(3))
    b += d503(1300, 880, 1.15, -1, "stand")
    return b


def dock_second_builder():
    b = dock()
    b += d503(520, 872, 1.35, 1, "point")
    b += second_builder(1020, 872, 1.4, -1, "stand")
    b += glow(800, 300, 500, "#fff6d0", .25)
    return b


def corridor_kiss():
    b = b6_concrete_corridor()
    b += glow(800, 560, 380, "#ffe8a0", .25)
    b += d503(725, 880, 1.75, 1, "stand", lean=8)
    b += i330(880, 880, 1.7, -1, "stand", lean=8)
    # her arms round his neck
    b += path("M850 512 Q790 486 700 512", "none", UNIF, 24) + hand(708, 514, 12)
    return b


def clearing_stone():
    b = sky("noon") + clouds_of(6, 3, 60, 200, "#ffffff", .5) + b6_rays(1200, -80, 12, "#fff6c8", .14, 30)
    b += wild_forest(380)
    b += vgrad(0, 560, W, 340, "#78b85c", "#3f8a4a") + tufts(9, 580, 900, 80, "#a8d878")
    # the skull-like stone
    sk = path("M780 700 C700 520 800 360 1000 350 C1200 345 1310 500 1240 700 Z", "#dccb8a") + path("M830 560 C850 480 920 440 1000 436", "none", "#b4a462", 9) + path("M780 700 L1240 700 L1200 670 L820 670 Z", "#b4a462")
    sk += ell(920, 520, 44, 56, "#5a4a28") + ell(1090, 520, 44, 56, "#5a4a28") + path("M1005 590 L1040 650 L970 650 Z", "#5a4a28") + "".join(rect(930 + k * 24, 665, 12, 30, "#f0e6b0") for k in range(6))
    b += sk
    # the furred crowd around it
    pts = [(560, 700, .9, 1), (690, 735, 1.0, 1), (770, 690, .85, 1), (1300, 700, .9, -1), (1400, 750, 1.05, -1), (1500, 690, .88, -1), (1230, 705, .8, -1),
           (900, 880, 1.25, 1), (1130, 890, 1.25, -1), (500, 820, 1.15, 1), (1320, 880, 1.3, -1), (690, 890, 1.3, 1)]
    for i, (x, y, s, f) in enumerate(sorted(pts, key=lambda p: p[1])):
        b += b6_fur(x, y, s, f, i + 2, "arm_up" if i % 4 == 1 else "stand")
    b += d503(250, 860, 1.35, 1, "stand")
    b += i330(120, 800, 1.2, 1, "stand")
    return b


def i_speaks_on_stone():
    b = sky("noon") + b6_rays(900, 300, 16, "#fff6c8", .2, 10) + glow(900, 300, 500, "#fffbe0", .8)
    b += wild_forest(380)
    b += rect(0, 640, W, 260, "#3f8a4a") + vgrad(0, 640, W, 260, "#4f9a48", "#26603a")
    b += path("M640 700 C620 580 700 470 900 460 C1100 450 1180 580 1160 700 Z", "#c8b878") + path("M700 600 C730 540 800 510 900 508", "none", "#9a8a50", 7)
    b += i330(900, 500, 1.15, 1, "arm_up")
    # the crowd from behind, dark against the glow
    for i, (x, y, s) in enumerate(sorted([(160, 860, 1.5), (420, 900, 1.65), (700, 880, 1.7), (980, 900, 1.7), (1240, 890, 1.6), (1500, 880, 1.5), (300, 790, 1.2), (560, 780, 1.15), (860, 770, 1.1), (1130, 780, 1.15), (1400, 790, 1.2)], key=lambda p: p[1])):
        b += b6_fur(x, y, s, 1 if i % 2 else -1, i + 11, "arm_up" if i % 3 == 0 else "stand", back=True)
    b += d503(800, 900, 1.85, 1, "stand", back=True)
    return b


def room_u_and_i():
    b = glass_room() + glow(500, 120, 700, "#fff6d0", .22)
    b += folding_chair(640, 836, 1.45) + d503(640, 836, 1.5, 1, "sit")
    b += i330(510, 850, 1.55, 1, "stand", lean=-3)
    b += u_monitor(1060, 870, 1.55, -1, "clasp")
    return b


def i_cloud():
    b = glass_room() + b6_cloud(1050, 200, 1.5, "#ffffff", .85) + b6_cloud(500, 130, 1.0, "#f6f2ea", .7)
    b += glass_chair(660, 830, 1.5, -1) + d503(660, 830, 1.55, 1, "sit")
    b += i330(470, 860, 1.65, 1, "stand")
    return b


def hairy_hand():
    b = rect(0, 0, W, 900, "#f0e2c8") + vgrad(0, 0, W, 900, "#fbeed0", "#e8c890") + glow(1300, 160, 700, "#fff8d8", .8)
    b += b6_rays(1400, -60, 12, "#fffbe0", .18, 70)
    b += rect(0, 700, W, 200, "#c8a870")
    b += d503(600, 1010, 1.9, 1, "arm_up")
    b += i330(860, 1135, 1.9, -1, "arm_up")
    # his hairy hand, held up to the light in hers
    b += glow(745, 400, 190, "#ffffff", .8) + hand(745, 402, 40, SK, True) + circ(745, 402, 40, "none", 'stroke="#b88a68" stroke-width="2"') + circ(768, 428, 15, SK_P) + path("M758 440 L776 440", "none", "#d8b898", 3)
    return b


def hiding_notes():
    b = glass_room() + glow(800, 100, 700, "#fff6d0", .2)
    # guards in the next room seen through the glass
    for k, x in enumerate((1180, 1300, 1420)):
        b += g(guard(x, 636, 1.0, -1, "walk", num=None), 0, 0, .55) if False else guard(x, 640, .5, -1, "walk")
    b += glass_table(800, 800, 1.45) + folding_chair(960, 856, 1.5)
    b += d503(960, 856, 1.55, 1, "sit")
    b += path("M1010 790 L1084 770 L1090 790 L1020 806 Z", "#f2f2ea") + path("M1030 780 L1090 764 L1094 776 Z", "#e6e4da")
    return b


def s_over_shoulder():
    b = glass_room() + glow(800, 100, 700, "#fff6d0", .2)
    b += glass_table(780, 820, 1.4) + folding_chair(700, 860, 1.5) + d503(700, 860, 1.55, 1, "sit")
    b += s4711(1010, 900, 1.5, -1, "stand", lean=14)
    b += u_monitor(1330, 880, 1.35, -1, "clasp")
    b += rect(700, 655, 150, 8, "#f2f2ea", 2)
    return b


def o90_at_wall():
    b = green_wall_scene() + b6_dim(.16, "#3a4660")
    b += ancient_house_facade(1180, 660, .85)
    b += d503(1000, 880, 1.5, -1, "stand")
    b += o90(560, 880, 1.6, 1, "stand")
    b += "".join(path(f"M{x} {y} q30 -16 60 -2 q30 10 50 -6", "none", "#ffffff", 2, op(.55)) for x, y in ((120, 360), (300, 280), (900, 300), (1250, 350)))
    return b


def o90_clutches():
    b = sky("storm") + b6_cloud(400, 200, 1.6, "#6a7690", .8) + b6_cloud(1100, 140, 1.8, "#556078", .8)
    b += wild_forest(450) + b6_dim(.45, "#2a3550") + green_wall(660, 240, 0, 1600) + b6_dim(.18, "#2a3550") + ancient_house_facade(1230, 700, .95) + pavement(660, "#d2dce4", "#8a9cb0")
    b += "".join(path(f"M{x} {y} l24 -30 l24 70 l-30 40 Z", "#9ec8f0", e=op(.9)) for x, y in ((820, 140), (1000, 60), (640, 220)))
    b += d503(870, 890, 1.65, 1, "stand")
    b += o90(1030, 890, 1.7, -1, "stand", lean=7)
    b += hand(938, 640, 12, "#f4d4c0") + hand(930, 690, 12, "#f4d4c0")
    return b


def ancient_room_plan():
    b = ancient_room() + glow(1000, 300, 600, "#ffb860", .15)
    b += i330(980, 880, 1.65, -1, "stand", variant="yellow")
    b += d503(560, 890, 1.6, 1, "stand")
    return b


def last_number():
    b = g(ancient_room(), -700, -330, 1.65) + glow(900, 300, 500, "#ffb860", .2)
    b += i330(1020, 900, 1.9, -1, "stand", variant="black")
    b += d503(480, 900, 1.8, 1, "arm_up")
    return b


# ---------------------------------------------------------------- lists for the master
def _h(name):
    return getattr(HK, name) if HK is not None and hasattr(HK, name) else b6_placeholder


SCENES_6 = [
    ("26", 1, "601_morning_gazette", morning_gazette),
    ("26", 8, "602_avenue_mephi_crowd", avenue_mephi_crowd),
    ("26", 18, "603_dock_second_builder", dock_second_builder),
    ("27", 1, "604_corridor_kiss", corridor_kiss),
    ("27", 11, "605_beyond_the_wall", _h("beyond_the_wall")),
    ("27", 22, "606_clearing_stone", clearing_stone),
    ("27", 29, "607_i_speaks_on_stone", i_speaks_on_stone),
    ("27", 43, "608_bird_in_leaves", _h("bird_in_leaves")),
    ("28", 3, "609_room_u_and_i", room_u_and_i),
    ("28", 15, "610_i_cloud", i_cloud),
    ("28", 32, "611_hairy_hand", hairy_hand),
    ("28", 37, "612_war_smoke", _h("war_smoke")),
    ("28", 57, "613_hiding_notes", hiding_notes),
    ("28", 65, "614_s_over_shoulder", s_over_shoulder),
    ("29", 1, "615_storm_threads", _h("storm_threads")),
    ("29", 4, "616_o90_at_wall", o90_at_wall),
    ("29", 15, "617_o90_clutches", o90_clutches),
    ("30", 1, "618_ancient_room_plan", ancient_room_plan),
    ("30", 14, "619_last_number", last_number),
    ("30", 37, "620_sunset_auditorium", _h("sunset_auditorium")),
]

PART_ART_6 = {
    "26": "602_avenue_mephi_crowd",
    "27": "606_clearing_stone",
    "28": "611_hairy_hand",
    "29": "616_o90_at_wall",
    "30": "618_ancient_room_plan",
}

FIGURES_6 = [
    {"part": "26", "after": 12, "art": "602_avenue_mephi_crowd", "caption": "A crowd under the white sheet on the wall", "caption_ru": "Толпа под белым листом на стене"},
    {"part": "27", "after": 27, "art": "606_clearing_stone", "caption": "The clearing beyond the Wall, round the yellow stone", "caption_ru": "Поляна за Стеной, вокруг жёлтого камня"},
    {"part": "28", "after": 34, "art": "611_hairy_hand", "caption": "\"Your hand...\"", "caption_ru": "«Твоя рука…»"},
    {"part": "29", "after": 9, "art": "616_o90_at_wall", "caption": "O-90 by the Green Wall", "caption_ru": "О-90 у Зелёной Стены"},
    {"part": "30", "after": 13, "art": "619_last_number", "caption": "\"Name me the last number\"", "caption_ru": "«Назови мне последнее число»"},
]

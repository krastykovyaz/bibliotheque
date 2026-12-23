#!/usr/bin/env python3
"""We, block 4 (records 17-20): the illustrations with people (the no-people scenes come from art_4h.py, written later from plan_4.json)."""
from we_common import *

try:
    import art_4h as Hk     # the Haiku module (named Hk here, because H is the picture height constant)
except ImportError:
    Hk = None


def b4_placeholder():
    return rect(0, 0, W, H, "#5f8fc8")


# ---------------------------------------------------------------- helpers
def b4_tint(col, o):
    return rect(0, 0, W, H, col, 0, op(o))


def b4_beast(x, y, s=1.0):
    """a wild beast's muzzle pressed to the glass: brown fur, wide yellow eyes, black nose."""
    fur, fd = "#8a6a3e", "#5e4426"
    b = ell(0, 0, 150, 120, fd) + path("M-110 -60 L-130 -150 L-60 -100 Z M110 -60 L130 -150 L60 -100 Z", fd) + ell(0, 0, 134, 106, fur)
    b += "".join(path(f"M{k*16-90} -90 q8 24 0 40", "none", fd, 4, op(.5)) for k in range(12))
    b += path("M-56 20 Q0 -10 56 20 L40 110 Q0 130 -40 110 Z", "#c9a878") + ell(0, 100, 30, 14, "#2a1a14") + path("M0 112 L0 128", "none", "#2a1a14", 4)
    for sd in (-1, 1):
        b += ell(sd * 62, -28, 26, 20, "#f2d84a") + ell(sd * 62, -28, 8, 18, INK) + circ(sd * 66, -36, 4, "#fff")
        b += path(f"M{sd*92} -52 Q{sd*62} -64 {sd*34} -48", "none", fd, 8)
    return g(b, x, y, s)


def b4_wormwood(x, y, s=1.0):
    b = ""
    r = R(5)
    for k in range(34):
        a = r.uniform(-1.2, 1.2)
        L = r.uniform(70, 150)
        ex, ey = math.sin(a) * L, -math.cos(a) * L * .9
        b += path(f"M0 0 Q{ex*.4:.0f} {ey*.6:.0f} {ex:.0f} {ey:.0f}", "none", r.choice(["#9fb8a4", "#b4c8b4", "#86a08c", "#c8d6c4"]), r.uniform(4, 9))
        b += ell(ex, ey, 11, 5, "#d4e0d4", f'transform="rotate({a*57:.0f} {ex:.0f} {ey:.0f})"')
    return g(b, x, y, s)


def b4_envelope(x, y, s=1.0, rot=0, col="#f4eee4"):
    b = rect(-34, -22, 68, 44, col, 3) + path("M-34 -22 L0 4 L34 -22", "none", shade(col, .25), 2.5)
    return f'<g transform="translate({x} {y}) rotate({rot}) scale({s})">{b}</g>'


def b4_ash(seed=3, n=70, col="#e4799c", o=.7, y0=0, y1=900):
    r = R(seed)
    return "".join(ell(r.uniform(0, W), r.uniform(y0, y1), r.uniform(2, 5), r.uniform(1.5, 3), col, op(f"{r.uniform(.25, o):.2f}")) for _ in range(n))


def b4_manuscript(x, y, s=1.0, rot=0):
    b = rect(-60, -8, 120, 12, "#e8e4d8", 2) + rect(-56, -14, 116, 10, "#f6f2e6", 2) + rect(-52, -20, 112, 10, "#fffdf4", 2)
    b += "".join(line(-40, -16 - k * 0, 40 - k * 6, -16, "#b8b4a8", 1.4) for k in range(1)) + "".join(line(-40, -24 + k * 0, 40, -24, "#c4c0b4", 1.2) for k in range(1))
    return f'<g transform="translate({x} {y}) rotate({rot}) scale({s})">{b}</g>'


# ---------------------------------------------------------------- scenes with people
def wall_and_beast():
    b = green_wall_scene("day")
    b += ell(1180, 560, 250, 120, "#1f3f26") + "".join(ell(1180 + dx, 520 + dy, 70, 26, c, f'transform="rotate({rt} {1180+dx} {520+dy})"') for dx, dy, c, rt in ((-190, 20, "#2a5a32", -20), (170, 10, "#2a5a32", 25), (-90, -80, "#3a7a42", 10), (110, -70, "#1f4a2a", -15)))
    b += b4_beast(1180, 556, .8) + rect(960, 430, 440, 210, "#bfe6d0", 0, op(.30)) + path("M1010 440 L1090 440 L990 640 L930 640 Z", "#ffffff", e=op(.2))
    b += b4_tint("#f6f2d0", .06) + sunrays(1500, 0, .12)
    b += d503(740, 860, 1.3, 1, "stand", back=True)
    return b


def old_woman_wormwood():
    b = ancient_house_scene("day")
    b += b4_wormwood(640, 830, 1.2) + old_woman(760, 836, 1.25, flip=-1, pose="point")
    b += d503(1330, 880, 1.15, -1, "walk")
    b += b4_tint("#f6e0a0", .07)
    return b


def stair_shadow():
    b = rect(0, 0, W, H, "#1c1418")
    # stairwell seen from above: nested rectangles go down
    cx, cy = 940, 520
    cols = ["#6a4838", "#5a3c30", "#4c3228", "#3e2a24", "#322220", "#281c1c"]
    for i in range(14):
        k = 1 - i * .066
        w, h = 1500 * k, 1000 * k
        b += rect(cx - w / 2, cy - h / 2, w, h, mix("#7a5440", "#1e1618", i / 14), 0, 'stroke="#2a1a18" stroke-width="3"')
    # rails of the flights
    for i in range(0, 13):
        k = 1 - i * .066
        w, h = 1500 * k, 1000 * k
        b += line(cx - w / 2, cy - h / 2, cx + w / 2, cy - h / 2, "#9a6a50", max(2, 7 * k), op(.5))
        b += line(cx - w / 2, cy - h / 2, cx - w / 2, cy + h / 2, "#8a5a44", max(2, 7 * k), op(.5))
    # the floor with the shadow of a window frame
    b += rect(cx - 150, cy - 100, 300, 220, "#d8cba0", 0, op(.85)) + rect(cx - 150, cy - 100, 300, 220, "none", 0, 'stroke="#2a1a18" stroke-width="2"')
    b += rect(cx - 6, cy - 100, 12, 220, "#2a1a18") + rect(cx - 150, cy + 5, 300, 12, "#2a1a18") + rect(cx - 150, cy - 100, 300, 10, "#2a1a18")
    b += glow(cx, cy, 300, "#fff0b0", .35)
    # S-4711 below, seen from above: head with pink translucent ears
    b += ell(cx + 70, cy + 40, 90, 30, "#2a1a18", op(.5))
    b += s4711(cx + 70, cy + 95, .55, 1, "stand")
    b += ell(cx + 70 - 21, cy - 65, 10, 17, "#ff9ab8", op(.8)) + ell(cx + 70 + 21, cy - 65, 10, 17, "#ff9ab8", op(.8))
    # D leaning over the banister, foreground
    b += rect(0, 700, W, 40, "#1a1214", 0, op(.0))
    b += path("M-40 760 L520 640 L560 660 L0 790 Z", "#2c1e1c") + path("M-40 735 L520 618 L526 634 L-40 752 Z", "#b88a60")
    b += d503(250, 1010, 1.55, 1, "stand", back=True, lean=-18)
    b += rect(0, 0, W, H, "#000", 0, op(.12))
    return b


def i330_saffron():
    b = tunnel(True) + b4_tint("#ffcf70", .06)
    b += doctor(1450, 700, .62, -1, "stand", back=False) * 0
    b += glow(1000, 480, 360, "#ffd870", .35)
    b += i330(1010, 880, 1.3, 1, "stand", variant="yellow", cap=None, head=dict(rx=22, ry=28, ear=5, skin=SK_P, hs="bob", hc="#16101a", eyes="narrow", iris="#2a2a30", brows="x", mouth="half", lip="#a82030", bc="#120c10"))
    b += d503(640, 880, 1.2, 1, "stand")
    b += doctor(1470, 760, .66, -1, "stand")
    b += rect(1380, 280, 40, 500, "#120e10", 0, op(.0))
    return b


def green_morning_bed():
    b = glass_room(True) + b4_tint("#4aa860", .22)
    b += path("M1440 120 L1470 120 L1330 640 L1296 640 Z", "#fff6b0", e=op(.5))
    b += path("M1500 300 L1512 300 L1500 640 L1488 640 Z", "#fff6c0", e=op(.9))
    b += glow(1500, 330, 120, "#fff6b0", .5)
    b += d503(215, 712, 1.15, 1, "sit")
    b += b4_tint("#ffffff", .05)
    return b


def b4_curve_body(x, y, s=1.0, col="#7a3ab8", seed=1):
    r = R(seed)
    b = ""
    for k in range(9):
        a = k * .35
        b += path(f"M{-120} {-30 + k*8} C{-60} {-150 - k*6} {60} {130 + k*5} {120} {-20 + k*10}", "none", col, 3, op(.55))
    for k in range(6):
        b += ell(0, -10, 130 - k * 18, 40 + k * 10, "none", f'stroke="{col}" stroke-width="2.4" opacity=".5" transform="rotate({-30 + k * 12})"')
    return g(b, x, y, s)


def wild_logic():
    b = glass_room(True) + b4_tint("#4a7a6a", .16)
    # wild jungle shapes pressing through the glass
    r = R(9)
    for k in range(26):
        lx, ly = r.uniform(0, W), r.uniform(60, 600)
        b += ell(lx, ly, r.uniform(30, 70), r.uniform(10, 20), GREEN_D, f'opacity=".28" transform="rotate({r.uniform(-60, 60):.0f} {lx:.0f} {ly:.0f})"')
    b += "".join(path(f"M{x0} 0 C{x0+80} 160 {x0-60} 320 {x0+30} 640", "none", "#2a5a34", 14, op(.28)) for x0 in (120, 560, 1020))
    b += b4_curve_body(430, 330, 1.2, "#8a3ac8", 1) + b4_curve_body(1000, 300, 1.0, "#d83a8a", 2) + b4_curve_body(800, 480, .8, "#f0c030", 3)
    b += glass_table(780, 700, 1.4) * 0
    b += d503(900, 810, 1.2, -1, "walk")
    b += b4_tint("#2a1a4a", .1)
    return b


def b4_vestibule(col_time="dusk"):
    b = glass_city(560, "dusk") + b4_tint("#f6a8c0", .16)
    for x in (0, 460, 1140, 1600):
        b += rect(x - 14, 0, 28, 700, "#9aa8b8")
    b += rect(0, 0, W, 44, "#9aa8b8") + vgrad(0, 700, W, H - 700, "#e8c8d4", "#a8889c")
    b += "".join(line(800 + (x - 800) * .35, 700, x, H, "#ffffff", 2, op(.3)) for x in range(-800, 2400, 240))
    return b


def controller_letter():
    b = b4_vestibule()
    # the controller's table with a heap of envelopes
    b += rect(980, 640, 420, 18, "#d6ecf8", 3, op(.85)) + rect(1000, 658, 14, 150, "#c6dcec", 0, op(.7)) + rect(1380, 658, 14, 150, "#c6dcec", 0, op(.7))
    b += "".join(b4_envelope(1030 + (k * 41) % 200 + k * 6, 626 - (k % 3) * 8, .6, (k * 23) % 40 - 20, "#f0e4e4") for k in range(9))
    b += u_monitor(1180, 860, 1.25, -1, "point")
    b += d503(600, 880, 1.25, 1, "walk")
    b += b4_envelope(880, 640, 1.2, -12, "#fff4f4") + b4_ash(4, 120)
    return b


def o_letter_ash():
    b = glass_room(True) + b4_tint("#f08a7a", .30) + glow(160, 400, 560, "#ff9a70", .45)
    b += d503(720, 880, 1.6, -1, "clasp")
    b += b4_envelope(640, 590, 1.6, -8, "#fbefe8") + rect(610, 574, 60, 4, "#c8b8b0", 1) + circ(668, 604, 5, "#7a8eb8", op(.7))
    b += b4_ash(7, 160, "#c85a80", .8, 0, 900)
    return b


def lift_and_letter():
    b = rect(0, 0, W, H, "#8a9eb8") + rect(0, 0, W, H, "#dbeaf6")
    # glass cabin: frame, slit view of the stair beyond, floor, the numerator panel
    b += rect(260, 60, 1080, 760, "#f2f8fc") + rect(300, 90, 1000, 700, "#d6e6f2") + rect(300, 90, 1000, 700, "none", 0, 'stroke="#9aa8b8" stroke-width="8"')
    b += path("M300 90 L1300 90 L1300 280 L300 420 Z", "#ffffff", e=op(.35))
    b += "".join(line(800 + (x - 800) * .5, 790, x, 900, "#ffffff", 2, op(.4)) for x in range(-200, 2000, 200))
    b += rect(0, 790, W, 110, "#a8c2da") + rect(300, 770, 1000, 24, "#8aa0b8")
    b += rect(1180, 160, 70, 120, "#8e9aa8", 6) + circ(1215, 200, 22, "#e9c24e") + circ(1215, 200, 15, "#2a2f78") + "".join(rect(1196, 240 + k * 12, 38, 6, "#f4f4f0", 2) for k in range(3))
    b += rect(340, 120, 18, 640, "#ffffff", 0, op(.5))
    b += d503(560, 800, 1.35, 1, "stand")
    mm = number_man(1060, 800, 1.35, -1, "point", seed=41, num="M-?", head=dict(rx=25, ry=29, ear=8, skin="#d8b090", hs="crop", hc="#2a2022", eyes="slant", brows="heavy", mouth="line", wrinkles=[lambda cx, cy: f"M{cx-14} {cy-20} Q{cx} {cy-26} {cx+14} {cy-24}"]))
    b += mm + b4_envelope(842, 592, 1.3, 10, "#fff1f4") + rect(822, 586, 24, 10, "#ef8fae", 2)
    return b


def lecture_child():
    b = auditorium()
    b += b4_tint("#f6e8d0", .06)
    # the platform: table, the child, the woman in a unif with her transparent wings
    b += glass_table(800, 800, .8) + ell(800, 692, 30, 20, "#fbd9c8") + circ(800, 676, 14, "#f6d2c0") + circ(800, 673, 2, INK) * 0
    b += path("M776 696 L824 696 L818 718 L782 718 Z", "#f6c0d0") + circ(840, 690, 8, "#f6d2c0") + path("M826 696 L840 690", "none", "#f6d2c0", 7)
    b += number_woman(640, 818, .78, 1, "arm_up", seed=14)
    b += d503(330, 905, 1.28, 1, "stand", back=True) + i330(190, 870, 1.15, 1, "stand", back=False, variant="unif")
    return b


def o_at_the_table():
    b = glass_room(True) + b4_tint("#2a2a5a", .42) + glow(800, 520, 420, "#ffe8a0", .25)
    b += glass_table(780, 700, 1.4)
    b += pink_ticket(850, 492, .6, 14, "D-503") + b4_manuscript(800, 510, 1.3, -3)
    b += o90(430, 830, 1.45, 1, "stand", lean=-7, head=dict(rx=27, ry=28, ear=4, skin="#f4d4c0", hs="fringe", hc="#f0d070", eyes="round", iris="#4f90e0", brows="anx", bc="#c8a050", mouth="frown", lip=PINK_D, blush=True))
    b += "".join(ell(405 + sd * 18 + k * 2, 505 + k * 16, 3.2, 5, "#7ab0f0", op(.85)) for sd in (-1, 1) for k in range(3))
    b += d503(1120, 850, 1.35, -1, "stand")
    return b


def the_quiet_after():
    b = glass_room(True) + b4_tint("#1a2650", .55) + glass_table(780, 700, 1.4)
    # night through the glass: lights of the city
    r = R(4)
    b += "".join(rect(x, y, 5, 4, "#ffe9a0", 0, op(.8)) for x, y in ((r.uniform(40, 1560), r.uniform(400, 600)) for _ in range(90)))
    b += glow(780, 560, 300, "#bcd8f0", .22)
    b += folding_chair(640, 720, 1.2, 1) + d503(700, 735, 1.22, 1, "sit")
    b += "".join(circ(560 + k * 40, 330 - (k % 2) * 8, 4, "#e9c24e", op(.8)) for k in range(7))
    b += rect(808, 556, 90, 6, "#e9c24e", 2) + b4_manuscript(860, 566, .9, 3)
    return b


def _pick(name, fn):
    return fn if fn else b4_placeholder


def _h(name):
    return getattr(Hk, name, b4_placeholder) if Hk else b4_placeholder


SCENES_4 = [
    ("17", 1, "401_wall_and_beast", wall_and_beast),
    ("17", 8, "402_old_woman_wormwood", old_woman_wormwood),
    ("17", 18, "403_ancient_bedroom", _h("ancient_bedroom")),
    ("17", 26, "404_stair_shadow", stair_shadow),
    ("17", 33, "405_mephi_corridor", _h("mephi_corridor")),
    ("17", 42, "406_i330_saffron", i330_saffron),
    ("18", 1, "407_green_morning_bed", green_morning_bed),
    ("18", 7, "408_wild_logic", wild_logic),
    ("18", 14, "409_empty_avenue", _h("empty_avenue")),
    ("18", 16, "410_controller_letter", controller_letter),
    ("18", 27, "411_o_letter_ash", o_letter_ash),
    ("19", 1, "412_integral_engine_test", _h("integral_engine_test")),
    ("19", 6, "413_lift_and_the_letter", lift_and_letter),
    ("19", 15, "414_lecture_old_woman", lecture_child),
    ("19", 22, "415_o_at_the_table", o_at_the_table),
    ("19", 38, "416_accumulator_parapet", _h("accumulator_parapet")),
    ("20", 1, "417_the_quiet_after", the_quiet_after),
    ("20", 6, "418_scales_in_the_blue", _h("scales_in_the_blue")),
    ("20", 9, "419_zero_cliff", _h("zero_cliff")),
]

PART_ART_4 = {
    "17": "406_i330_saffron",
    "18": "410_controller_letter",
    "19": "412_integral_engine_test",
    "20": "418_scales_in_the_blue",
}

FIGURES_4 = [
    {"part": "17", "after": 7, "art": "401_wall_and_beast", "caption": "Through the glass of the Green Wall, the yellow eyes of a beast.", "caption_ru": "За стеклом Зелёной Стены жёлтые глаза зверя."},
    {"part": "17", "after": 44, "art": "406_i330_saffron", "caption": "In the ancient corridor: the saffron-yellow silk, the eyes drawn shut like a blind.", "caption_ru": "В древнем коридоре: шафранно-жёлтый шёлк, глаза, закрытые, как штора."},
    {"part": "18", "after": 18, "art": "410_controller_letter", "caption": "U, the controller, hands over a letter in the pink ash of the evening.", "caption_ru": "Контролёрша У. вручает письмо в розовом пепле вечера."},
    {"part": "19", "after": 20, "art": "414_lecture_old_woman", "caption": "Three points: she, I, and the child on the table of the platform.", "caption_ru": "Три точки: она, я и ребёнок на столе платформы."},
    {"part": "20", "after": 8, "art": "418_scales_in_the_blue", "caption": "A gram on one pan, a ton on the other: right is a function of might.", "caption_ru": "На одной чаше грамм, на другой тонна: право есть функция силы."},
]

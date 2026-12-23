#!/usr/bin/env python3
"""We, block 5 (records 21-25): the illustrations (people scenes here; the no-people scenes come from art_5h when it exists)."""
from we_common import *
import we_common as _C

# one extra pose each for the old woman (hand over her eyes) and for the telephone; harmless dict entries
_C._POSES.setdefault("b5_brow", ([(34, -30), (-10, -60)], [(-8, 52), (-10, 104)]))
_C._POSES.setdefault("b5_phone", ([(26, -20), (-6, -58)], [(-8, 52), (-10, 104)]))


# ---------------------------------------------------------------- helpers
def b5_dusk(top="#3a4478", o=.5, y1=640):
    """a cool, windy dusk laid over the glass walls of a room."""
    return rect(0, 0, W, y1, top, 0, op(o)) + wind(3, 18, "#dfe6ff", .35, 40, 600)


def b5_seat(x, y, s=1.0, flip=1, col="#8a9ab4"):
    """a solid seat under a sitting figure (hip 92 px above y): the figure's legs go to the right when flip=1."""
    return g(rect(-46, -94, 118, 16, col, 5) + rect(-46, -94, 118, 5, tint(col, .4), 3) + rect(-44, -78, 10, 78, shade(col, .1)) + rect(54, -78, 10, 78, shade(col, .1)) + rect(-46, -200, 10, 110, shade(col, .06), 4), x, y, s, flip)


def b5_twilight_storm(o=.7):
    """dark slanted storm clouds and a last pink-orange gleam laid over the upper part of a glass room."""
    b = rect(0, 0, W, 640, "#1c2048", 0, op(o)) + glow(1200, 600, 500, "#ff8a70", .45) + glow(250, 620, 420, "#ff9ec0", .3)
    for x, y in ((100, 90), (560, 40), (1000, 120), (1420, 60), (300, 300), (820, 330), (1300, 360)):
        b += ell(x, y + 40, 260, 46, "#2a2658", op(.55)) + ell(x + 60, y + 20, 190, 38, "#3a3470", op(.5)) + ell(x - 90, y + 62, 150, 30, "#221e4a", op(.5))
    return b + wind(3, 26, "#cfd6f4", .4, 30, 600)


def b5_storm_sky():
    b = sky("storm") + "".join(path(f"M{x-160} {y} Q{x} {y-60} {x+240} {y+70} L{x+240} {y+120} Q{x} {y+20} {x-160} {y+60} Z", "#4a4468", e=op(.55)) for x, y in ((200, 120), (700, 60), (1180, 150), (1500, 40), (460, 300), (1000, 330)))
    return b


def b5_chair_arm(x, y, s=1.0):
    """a big soft armchair of glass-blue upholstery (the 'calyx'), (x, y) = floor under the centre."""
    b = ell(0, -4, 150, 18, "#000000", op(.18))
    b += path("M-130 -40 C-150 -150 -140 -250 -90 -270 C-30 -300 30 -300 90 -270 C140 -250 150 -150 130 -40 Z", "#6c80a0")
    b += path("M-100 -60 C-120 -140 -112 -226 -72 -248 C-30 -270 30 -270 72 -248 C112 -226 120 -140 100 -60 Z", "#8296b6")
    b += rect(-150, -120, 60, 100, "#5c7090", 24) + rect(90, -120, 60, 100, "#5c7090", 24) + rect(-124, -92, 248, 56, "#9aaed0", 22)
    return g(b, x, y, s)


def b5_aero(x, y, s=1.0, col="#ffffff"):
    return g(ell(0, 0, 60, 16, col) + ell(8, -10, 28, 12, "#bcd8ec") + path("M-60 0 L-86 -14 L-86 14 Z", col) + line(-40, -22, 40, -22, "#8e9aa8", 3) + line(0, -16, 0, -22, "#8e9aa8", 3), x, y, s)


def b5_bolt(x, y, s=1.0, col="#fff3a0"):
    return g(path("M0 0 L-16 40 L6 36 L-12 84 L22 28 L2 32 Z", col, "#e8b830", 2), x, y, s) + glow(x, y + 40 * s, 40 * s, "#fff3a0", .5)


def b5_lay(fig, x, y, deg, s=1.0):
    """a figure turned about its feet at (x, y) (deg < 0 leans it to the left... pass the figure drawn at 0,0)."""
    return f'<g transform="translate({x:.0f} {y:.0f}) rotate({deg}) scale({s})">{fig}</g>'


# ---------------------------------------------------------------- scenes with people
def old_woman_birds():
    b = b5_storm_sky() + clouds_of(2, 3, 40, 180, "#8a86a8", .5) + wild_forest(430) + green_wall(640, 220) + pavement(640, "#cfe0ee", "#7f9ec0")
    b += birds(5, 16, 90, 400, INK, 260, 1500, 1.6) + birds(9, 8, 200, 470, INK, 600, 1300, 1.1) + wind(2, 22, "#ffffff", .35, 100, 640)
    # the courtyard grass under the wall
    b += rect(0, 700, W, 200, "#7a7a62", 0, op(.5)) + tufts(6, 700, 900, 40, "#9aa070")
    b += old_woman(1060, 870, 1.55, -1, "b5_brow")
    b += d503(430, 880, 1.2, 1, "walk")
    return b


def u_gills_evening():
    b = glass_room() + b5_dusk("#2a3064", .6)
    b += glow(300, 380, 520, "#ff9ec0", .4)
    b += b5_seat(560, 810, 1.3) + u_monitor(560, 810, 1.3, 1, "sit")
    b += b5_seat(1000, 810, 1.3, -1) + d503(1000, 810, 1.35, -1, "sit")
    return b


def wind_twilight_u():
    b = glass_room() + b5_twilight_storm()
    b += "".join(path(f"M{x} {y} q120 -26 260 12", "none", "#cfd6f4", 3, op(.4)) for x, y in ((80, 120), (300, 250), (900, 160), (1180, 330), (1380, 90)))
    b += d503(720, 850, 1.45, 1, "stand")
    b += u_monitor(890, 846, 1.3, -1, "point")
    return b


def column_tower():
    b = avenue() + rect(740, 90, 120, 330, "#9aa8bb") + rect(748, 100, 24, 320, "#c4d0e0", 0, op(.7)) + "".join(rect(736, 200 + k * 38, 128, 7, "#6e7884") for k in range(6))
    b += circ(800, 95, 78, "#f4f0e0") + circ(800, 95, 78, "none", 'stroke="#6e7884" stroke-width="7"') + "".join(line(800 + math.cos(k * math.pi / 6) * 62, 95 + math.sin(k * math.pi / 6) * 62, 800 + math.cos(k * math.pi / 6) * 72, 95 + math.sin(k * math.pi / 6) * 72, "#6e7884", 4) for k in range(12))
    b += line(800, 95, 800, 46, INK, 6) + line(800, 95, 838, 118, INK, 5) + glow(800, 95, 130, "#ffffff", .3)
    b += crowd(800, 880, 5, 5, .96, False, 116, 78, .86, True, 4, .35, 800, "walk")
    return b


def woman_runs():
    b = avenue() + rect(0, 560, W, 40, "#ffffff", 0, op(.15))
    b += crowd(330, 760, 3, 4, .85, False, 100, 60, .9, True, 8, .3, 800, "walk")
    b += b5_bolt(1060, 360, 1.0) + b5_bolt(1230, 410, .8)
    b += guard(1130, 660, .8, -1, "walk", lean=-9)
    b += guard(1330, 830, 1.2, -1, "walk", lean=-9)
    b += number_woman(930, 800, 1.2, 1, "arms_up", 3, lean=6)
    b += d503(600, 884, 1.3, 1, "walk", lean=10)
    return b


def s_testifies():
    b = avenue() + wind(4, 10, "#ffffff", .25, 100, 560)
    b += column(1300, 650, 5, .55, False, -70, 60, 3)
    b += guard(380, 850, 1.3, 1, "stand") + guard(740, 850, 1.3, -1, "stand") + d503(560, 862, 1.4, 1, "stand")
    b += s4711(1070, 850, 1.35, -1, "stand")
    b += rect(1098, 600, 44, 30, "#f6f2e4", 2) + path("M1104 610 h30 M1104 618 h22", "none", "#8e9aa8", 2)
    return b


def moon_ticket():
    b = sky("night") + stars(2, 120, 520)
    b += circ(1010, 200, 110, "#cfe6ff") + glow(1010, 200, 340, "#9ec4ff", .35) + circ(984, 178, 20, "#b4cfee", op(.5)) + circ(1040, 232, 30, "#b4cfee", op(.4))
    b += "".join(rect(x - 6, 0, 12, 640, "#9aa8b8") for x in (0, 800, 1594)) + rect(0, 0, W, 26, "#9aa8b8") + rect(0, 620, W, 20, "#8a98a8")
    b += vgrad(0, 640, W, 260, "#a9c0da", "#5a7494") + "".join(line(800 + (x - 800) * .4, 640, x, H, "#ffffff", 2, op(.25)) for x in range(-800, 2400, 220))
    # U behind the duty desk (the desk is drawn over her legs)
    b += u_monitor(1060, 720, 1.5, -1, "clasp")
    b += rect(780, 560, 600, 190, "#d6e6f4", 8) + rect(780, 560, 600, 14, "#ffffff", 4) + rect(780, 574, 600, 176, "#8aa6c4", 0, op(.5))
    b += pink_ticket(960, 548, .6, -5, "I-330") + circ(1200, 552, 14, "#ffe9a0", op(.9))
    b += d503(430, 860, 1.5, 1, "arm_up")
    return b


def armchair_crystal():
    b = glass_room() + b5_dusk("#2a2858", .38) + glow(800, 700, 420, "#ff9ec0", .12)
    b += b5_chair_arm(800, 830, 1.35)
    b += i330(800, 770, 1.25, 1, "sit")
    b += d503(690, 868, 1.05, -1, "sit", lean=-14)
    return b


def cross_brows():
    b = glass_room() + rect(0, 0, W, H, "#241636", 0, op(.5)) + birds(11, 7, 80, 300, "#6a5a8a", 120, 1500, 1.4) + wind(6, 24, "#cfc6ff", .3, 0, 640)
    b += i330(650, 1180, 2.7, 1, "stand", "unif", head=dict(rx=22, ry=28, ear=5, skin=SK_P, hs="bob", hc="#16101a", eyes="narrow", iris="#2a2a30", brows="x", mouth="half", lip="#a82030", bc="#120c10"))
    b += d503(1260, 870, 1.15, -1, "stand")
    return b


def telephone():
    b = glass_room() + b5_dusk("#3a3278", .45) + glow(1200, 300, 420, "#ff9ec0", .25)
    b += glass_table(780, 700, 1.4) + yellow_lamp(1320, 760, .6)
    over = path("M60 -326 L60 -266", "none", INK, 15) + path("M64 -330 Q96 -340 94 -290", "none", INK, 6) + path("M50 -326 L70 -326 M50 -266 L70 -266", "none", "#3a3a44", 7)
    b += d503(560, 850, 1.5, 1, "b5_phone", over=over)
    return b


def anthem_square():
    b = cube_square(True)
    b += b5_aero(1130, 150, 1.0) + sunrays(1130, 160, .22)
    b += crowd(800, 910, 9, 3, 1.15, True, 170, 90, .88, True, 12, .35, 800, "arms_up")
    return b


def s_stops_row():
    b = glass_city(300, "day") + "".join(rect(0, 300 + k * 90, W, 90, mix("#b6cce2", "#8aa4c4", k / 6)) + rect(0, 300 + k * 90, W, 5, "#ffffff", 0, op(.6)) for k in range(7))
    b += crowd(800, 520, 14, 2, .55, False, 130, 60, .95, False, 7, .35)
    b += rect(250, 684, 1250, 16, "#e4f4fc", 4, op(.9)) + rect(250, 684, 1250, 16, "none", 4, 'stroke="#9ec0dc" stroke-width="2"')
    b += s4711(900, 690, 1.35, -1, "stand", lean=14)
    b += i330(820, 780, 1.2, 1, "sit") + r13(1000, 780, 1.1, -1, "sit")
    b += d503(380, 800, 1.3, 1, "sit")
    return b


def hands_against():
    b = sky("noon") + rect(0, 250, W, 650, "#bfd2e6") + "".join(ell(800, 520, 120 + k * 150, 40 + k * 28, "none", 'stroke="#ffffff" stroke-width="3" opacity=".6"') for k in range(1, 9))
    b += rect(700, 270, 200, 120, "#e8f2fb", 6) + rect(700, 270, 200, 12, "#ffffff", 4) + benefactor(800, 395, .55, 1, "stand")
    b += crowd(800, 930, 10, 5, 1.1, True, 150, 100, .84, True, 20, .35, 800, "arms_up")
    b += d503(1330, 910, 1.1, -1, "stand")
    return b


def r13_i_rescue():
    b = cube_square(True) + rect(0, 500, W, 400, "#cfe0ee", 0, op(.55))
    b += column(240, 740, 4, .6, False, 90, 80, 5, women=.4) + "".join(path(f"M{x} {y} q40 -50 90 -20 q-30 40 -90 20", "none", "#dfe9f6", 4, op(.55)) for x, y in ((120, 300), (460, 380), (1180, 320), (1420, 420)))
    b += guard(260, 820, 1.0, 1, "walk", lean=10) + guard(1450, 800, 1.0, -1, "walk", lean=-10)
    b += number_woman(1380, 900, 1.0, 1, "arms_up", 9)
    b += r13(940, 880, 1.45, -1, "stand")
    b += b5_lay(i330(0, 0, 1.2, 1, "stand", "unif", back=False), 880, 710, 78)
    b += d503(480, 890, 1.45, 1, "arms_up", lean=-10)
    return b


def bench_evening():
    b = glass_city(560, "dusk") + glow(300, 420, 700, "#ffb060", .45) + wind(8, 20, "#ffe2b0", .3, 0, 600)
    b += rect(0, 700, W, 200, "#e4f2fb", 0, op(.6)) + "".join(line(0, 700 + k * 50, W, 700 + k * 50, "#ffffff", 3, op(.6)) for k in range(5))
    b += rect(280, 630, 1000, 20, "#fbe2c0", 6, op(.95)) + rect(280, 630, 1000, 20, "none", 6, 'stroke="#d8b080" stroke-width="2"') + rect(300, 650, 18, 150, "#e8d0b0", 0, op(.8)) + rect(1240, 650, 18, 150, "#e8d0b0", 0, op(.8))
    b += i330(760, 802, 1.8, 1, "sit")
    b += path("M683 486 q23 18 18 51", "none", "#c8283c", 5)
    b += d503(1190, 890, 1.65, -1, "stand")
    return b


# ---------------------------------------------------------------- the no-people scenes (art_5h)
try:
    import art_5h as _HM      # the Haiku module (named _HM here because H is the picture height from artlib)
except ImportError:
    _HM = None


def _ph(name):
    def f():
        return rect(0, 0, W, H, "#5fa6e6")
    f.__name__ = name
    return f

_NP = ["ticket_room", "stone_wasteland", "stockings_page", "desk_sunset_unif", "night_election"]
_np = {n: (getattr(_HM, n) if _HM is not None and hasattr(_HM, n) else _ph(n)) for n in _NP}

SCENES_5 = [
    ("21", 1, "501_ticket_room", _np["ticket_room"]),
    ("21", 3, "502_old_woman_birds", old_woman_birds),
    ("21", 8, "503_stone_wasteland", _np["stone_wasteland"]),
    ("21", 26, "504_u_gills_evening", u_gills_evening),
    ("21", 37, "505_wind_twilight_u", wind_twilight_u),
    ("22", 1, "506_column_tower", column_tower),
    ("22", 5, "507_woman_runs", woman_runs),
    ("22", 13, "508_s_testifies", s_testifies),
    ("23", 1, "509_moon_ticket", moon_ticket),
    ("23", 8, "510_armchair_crystal", armchair_crystal),
    ("23", 23, "511_cross_brows", cross_brows),
    ("23", 30, "512_stockings_page", _np["stockings_page"]),
    ("24", 1, "513_desk_sunset_unif", _np["desk_sunset_unif"]),
    ("24", 14, "514_night_election", _np["night_election"]),
    ("24", 16, "515_telephone", telephone),
    ("25", 1, "516_anthem_square", anthem_square),
    ("25", 8, "517_s_stops_row", s_stops_row),
    ("25", 13, "518_hands_against", hands_against),
    ("25", 23, "519_r13_i_rescue", r13_i_rescue),
    ("25", 33, "520_bench_evening", bench_evening),
]

PART_ART_5 = {"21": "502_old_woman_birds", "22": "507_woman_runs", "23": "510_armchair_crystal", "24": "513_desk_sunset_unif", "25": "516_anthem_square"}

FIGURES_5 = [
    {"part": "21", "after": 7, "art": "502_old_woman_birds", "caption": "The old gatekeeper searches the sky above the Green Wall.", "caption_ru": "Старуха-привратница ищет глазами небо над Зелёной Стеной."},
    {"part": "21", "after": 27, "art": "504_u_gills_evening", "caption": "U comes to his glass room as the wind beats on the walls.", "caption_ru": "У приходит в стеклянную комнату, а ветер бьёт в стены."},
    {"part": "22", "after": 5, "art": "507_woman_runs", "caption": "A woman tears out of the ranks into the quadrangle.", "caption_ru": "Женщина вырывается из рядов на площадь."},
    {"part": "23", "after": 3, "art": "509_moon_ticket", "caption": "\"The moon, do you see?\"", "caption_ru": "«Луна, видите?»"},
    {"part": "23", "after": 19, "art": "510_armchair_crystal", "caption": "I am a crystal, and I dissolve in her.", "caption_ru": "Я — кристалл, и я растворяюсь в ней."},
    {"part": "23", "after": 41, "art": "512_stockings_page", "caption": "The stockings on the open page of the records.", "caption_ru": "Чулки на раскрытой странице записей."},
    {"part": "24", "after": 8, "art": "513_desk_sunset_unif", "caption": "The eve of the Day of Unanimity.", "caption_ru": "Накануне Дня Единогласия."},
    {"part": "24", "after": 14, "art": "514_night_election", "caption": "The ancients' secret elections: torches, cloaks, shadows.", "caption_ru": "Тайные выборы древних: факелы, плащи, тени."},
    {"part": "25", "after": 2, "art": "516_anthem_square", "caption": "The Day of Unanimity: the Benefactor descends.", "caption_ru": "День Единогласия: Благодетель спускается с небес."},
    {"part": "25", "after": 20, "art": "518_hands_against", "caption": "\"Who is against?\"", "caption_ru": "«Кто против?»"},
    {"part": "25", "after": 31, "art": "519_r13_i_rescue", "caption": "He carried her out of the tumult.", "caption_ru": "Я вынес её из свалки."},
    {"part": "25", "after": 41, "art": "520_bench_evening", "caption": "Evening on the highest tribune.", "caption_ru": "Вечер на самой верхней трибуне."},
]

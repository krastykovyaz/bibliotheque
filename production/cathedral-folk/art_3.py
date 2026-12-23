#!/usr/bin/env python3
"""Cathedral Folk, block 3 (the middle of Tuberozov's diary, I.5 paragraphs 129-208): the illustrations."""
from leskov_common import *
try:
    import art_3h as HM
except ImportError:
    HM = None

SNOWY = ("#dfe4ea", "#c4ccd6")


# ---------------------------------------------------------------- helpers
def b3_chapel(x, y, s=1.0, wall_="#ece6d6", dome="#3a6a5a"):
    b = rect(-90, -170, 180, 170, wall_) + rect(-40, -260, 80, 100, wall_) + path("M-52 -256 Q0 -330 52 -256 Z", dome) + line(0, -325, 0, -370, GOLD, 5) + line(-14, -352, 14, -352, GOLD, 5)
    b += rect(-14, -90, 28, 90, "#4a3024") + path("M-90 -170 L0 -226 L90 -170 Z", "#7a5a46") + rect(-62, -138, 20, 40, "#3a3a4a") + rect(42, -138, 20, 40, "#3a3a4a")
    return g(b, x, y, s)


def b3_winter_ground(y0=560, seed=3):
    return vgrad(0, y0, W, H - y0, "#e8ecf0", "#c2cad4") + "".join(path(f"M{(i * 211) % 1500} {y0 + 30 + (i * 97) % 280} q60 -14 130 0", "none", "#ffffff", 4, op(.6)) for i in range(14))


def b3_bare_tree(x, base, h, seed=1, col="#3a2e2a"):
    r = R(seed)
    b = path(f"M{x-10} {base} L{x-4} {base-h*.5:.0f} L{x+6} {base-h*.5:.0f} L{x+12} {base} Z", col)
    for _ in range(14):
        a = r.uniform(-1.1, 1.1)
        b += line(x, base - h * .45, x + math.sin(a) * h * .5, base - h * .45 - math.cos(a) * h * .55, col, 5, op(.9))
    return b


def b3_sack(x, y, s=1.0, col="#c8b484"):
    return g(path("M-40 0 C-52 -50 -34 -90 -14 -104 L14 -104 C34 -90 52 -50 40 0 Z", col) + path("M-14 -104 L14 -104 L10 -92 L-10 -92 Z", "#8a7a54"), x, y, s)


def b3_barrel(x, y, w=150, h=170, col="#7a5230"):
    b = rect(x - w / 2, y - h, w, h, col, 22) + "".join(rect(x - w / 2, y - h * f, w, 10, "#2a1c14") for f in (.2, .5, .8)) + "".join(line(x + dx, y - h + 6, x + dx, y - 6, "#5a3a22", 3) for dx in range(-60, 61, 30))
    return b


def b3_bottle(x, y, s=1.0, col="#2e4a30"):
    return g(path("M-12 0 L-12 -50 Q-12 -70 -5 -84 L-5 -110 L5 -110 L5 -84 Q12 -70 12 -50 L12 0 Z", col) + rect(-5, -116, 10, 8, "#c8b080"), x, y, s)


def b3_spur(x, y, s=1.0, rot=0):
    return f'<g transform="translate({x} {y}) rotate({rot}) scale({s})">' + path("M-26 0 Q-26 -26 0 -26 Q26 -26 26 0", "none", "#c9ced6", 6) + circ(34, 4, 10, "#c9ced6") + "".join(line(34, 4, 34 + 16 * math.cos(a), 4 + 16 * math.sin(a), "#c9ced6", 4) for a in (0, 1, 2, 3, 4, 5)) + "</g>"


def b3_chandelier(x, y, s=1.0):
    b = line(0, -200, 0, -40, "#7a5a2a", 5) + ell(0, -34, 70, 10, GOLD) + "".join(rect(dx - 4, -66, 8, 30, "#f4efe2") + path(f"M{dx} -84 C{dx+8} -74 {dx+4} -68 {dx} -66 C{dx-5} -68 {dx-8} -76 {dx} -84 Z", "#ffd04a") for dx in (-56, -28, 0, 28, 56))
    return glow(x, y - 60 * s, 260 * s, "#ffc873", .45) + g(b, x, y, s)


def b3_pew(x, y, w, col="#4a3424"):
    return rect(x, y, w, 20, col, 4) + rect(x + 10, y + 20, 14, 70, col) + rect(x + w - 24, y + 20, 14, 70, col) + rect(x, y - 70, w, 12, col, 4)


# ---------------------------------------------------------------- scenes with people
def dwarf_at_manor():
    b = sky("grey") + hill(470, "#8a948c", 31, 20) + b3_winter_ground(560) + b3_bare_tree(150, 640, 520, 2) + b3_bare_tree(1500, 650, 560, 4)
    b += manor(1060, 650, 1.35, False, "#ece2c6") + rect(760, 646, 660, 30, "#e8ecf0") + pathway(940, 1160, 650, "#c9c2b2")
    b += "".join(ell(x, 800 + (x % 60), 40, 8, "#b8c0cc", op(.5)) for x in (200, 500, 1300))
    b += tuberozov(480, 800, 1.18) + dwarf(760, 800, 1.55, -1, coat="#3a5a8a")
    b += path("M760 540 q-20 -30 -60 -34", "none", "#00000000", 1)
    return b


def ice_hole():
    b = sky("dawn") + vgrad(0, 0, W, 420, "#c8d4e4", "#f6e8d0") + hill(380, "#9aa4b0", 41, 20) + glow(1280, 300, 380, "#fff0c8", .5)
    b += b3_chapel(1280, 470, 1.1) + "".join(rect(1060 + i * 90, 440, 60, 56, "#a8a090") for i in range(3)) + b3_bare_tree(110, 470, 420, 8) + b3_bare_tree(1520, 480, 380, 9)
    b += vgrad(0, 470, W, 430, "#d6e2ee", "#9fb4cc") + "".join(path(f"M{(i * 197) % 1500} {500 + (i * 71) % 380} q70 -10 150 0", "none", "#ffffff", 3, op(.5)) for i in range(16))
    b += ell(800, 640, 190, 46, "#f0f6fb") + ell(800, 646, 150, 34, "#1c3446")
    b += '<defs><clipPath id="icehole"><rect x="560" y="300" width="500" height="352"/></clipPath></defs>'
    b += f'<g clip-path="url(#icehole)">' + marfa(800, 700, 1.15, 1, dress="#2e4a3e", arm=[(40, 20), (70, -20)], arm2=[(-40, 20), (-70, -20)]) + "</g>"
    b += ell(800, 650, 130, 20, "none", 'stroke="#d8ecf6" stroke-width="5" opacity=".7"') + ell(800, 656, 190, 34, "none", 'stroke="#f6fbff" stroke-width="4" opacity=".5"')
    b += g(line(0, 0, 0, -150, "#6a4a2a", 10) + line(-30, -110, 30, -110, "#6a4a2a", 10), 1000, 620, 1.0)
    b += g(path("M-50 0 L-50 -30 Q0 -50 50 -30 L50 0 Z", "#7a6a5a") , 560, 660, 1.0)
    # bystanders on the ice
    b += tuberozov(430, 800, 1.1, 1, arm=[(30, 20), (50, -50)], arm2=[(-10, 60), (-6, 106)]) + zakhary(300, 800, 1.1, 1)
    for x, k in ((1010, 0), (1140, 1), (1260, 0), (170, 1)):
        b += (peasant if k == 0 else peasantwoman)(x, 770 + (x % 3) * 20, 1.0, -1 if x > 700 else 1, **({"coat": "#8a6a46"} if k == 0 else {}))
    b += peasant(1100, 840, 1.1, -1, coat="#7a5a3a", style="short") + peasantwoman(1330, 850, 1.1, -1, dress="#8a3a3a")
    return b


def kvass_cellar():
    b = rect(0, 0, W, H, "#2c2824") + "".join(rect(x, 0, 160, 600, "#38322c", 0, e=op(.5)) for x in range(0, W, 320))
    b += path("M0 60 Q800 -80 1600 60 L1600 0 L0 0 Z", "#1e1a18") + rect(0, 640, W, 260, "#3a3028") + "".join(line(0, 640 + i * 40, W, 640 + i * 40, "#2a2218", 3, op(.5)) for i in range(7))
    b += b3_barrel(160, 680, 220, 270) + b3_barrel(420, 700, 190, 230) + b3_barrel(1450, 690, 220, 260) + b3_barrel(1220, 700, 180, 220)
    # window slit with light
    b += rect(1020, 80, 120, 160, "#9aa4b0") + path("M1020 80 Q1080 20 1140 80 Z", "#9aa4b0") + line(1080, 60, 1080, 240, "#1e1a18", 8) + path("M1020 240 L1140 240 L1300 700 L860 700 Z", "#e8e0c0", e=op(.14))
    # the vat
    b += rect(560, 520, 360, 210, "#6a4628", 30) + ell(740, 520, 180, 40, "#a8782e") + ell(740, 520, 150, 28, "#c9984a") + "".join(rect(560, 520 + dy, 360, 10, "#2a1c14") for dy in (50, 130))
    b += tuberozov(1000, 800, 1.18, -1, apron=True, coat="#5a4a3e", arm=[(-50, 60), (-110, 70)], arm2=[(-40, 70), (-100, 100)])
    b += line(760, 330, 900, 640, "#a8784a", 12) + line(800, 520, 740, 540, "#a8784a", 12)
    b += glow(600, 360, 300, "#ffc873", .3) + g(rect(-6, -30, 12, 30, "#cfc6a8") + path("M0 -56 C10 -42 6 -34 0 -32 C-6 -34 -10 -44 0 -56 Z", "#ffd04a"), 600, 520, 1.5)
    b += glow(600, 460, 220, "#ffc873", .5) + "".join(circ(1260 + dx, 640, 5, "#ffffff", op(.3)) for dx in range(0, 60, 20))
    b += townsman(330, 840, 1.0, 1, coat="#3a3a48", hair="#4a3a2a")
    return b


def governor_quarrel():
    b = wallroom("#c8bfa0", "#b8ae90", lit=True, night=True, win=False, rugcol="#7a2a34")
    b += b3_chandelier(800, 150, 1.5) + b3_chandelier(300, 130, 1.1) + b3_chandelier(1300, 130, 1.1)
    b += "".join(line(x, 0, x, 640, "#e8dcc0", 6, op(.5)) for x in (60, 1540))
    # guests, far back
    for x, c in ((150, "#7a3a4a"), (310, "#3a4a6a"), (1250, "#4a6a5a"), (1430, "#8a4a5a")):
        b += (townswoman if c in ("#7a3a4a", "#8a4a5a") else townsman)(x, 760, .8, 1 if x < 800 else -1, **({"dress": c} if c in ("#7a3a4a", "#8a4a5a") else {"coat": c}))
    b += tuganov(1420, 770, .9, -1) + bizyukina(1560, 780, .8, -1)
    b += tuberozov(560, 830, 1.28, 1, arm=[(26, 30), (70, 6)], arm2=[(-6, 60), (-2, 110)])
    b += man(1010, 830, 1.2, -1, coat="#2e4a3a", trousers="#2a2a30", hair="#a8a8a0", style="short", moust="#a8a8a0", wide=1.3, chain=True, arm=[(60, -20), (100, -80)], arm2=[(40, 30), (80, 40)])
    return b


def bizyukina_insult():
    b = drawing_room(night=False, seed=5)
    b += bizyukina(520, 840, 1.3, 1, arm=[(50, 20), (100, -20)], arm2=[(-4, 62), (4, 104)])
    b += tuberozov(1000, 850, 1.3, -1, arm=[(-4, 62), (10, 110)], arm2=[(-20, 60), (-26, 100)])
    b += pugovkin(1300, 760, 1.0, -1) + zakhary(200, 770, 1.0, 1) if False else ""
    b += townswoman(1420, 770, 1.0, -1, dress="#5a6a8a") + porokhontsev(250, 780, 1.0, 1)
    return b


def name_day_feast():
    b = wall("#8a7a58", "#7a6a48", "#3a2a1c", 640) + rect(60, 100, 150, 120, "#c8b890", 4) + rect(70, 110, 130, 100, "#4a5a50")
    b += glow(800, 400, 700, "#ffc873", .35) + g(table(0, 0, 760, 170, "#e9e2d0"), 800, 640, 1.0)
    b += g(path("M-110 0 L-90 -50 L90 -50 L110 0 Z", "#8a6a3a") + path("M-80 -50 Q0 -120 80 -50", "none", "#6a4a2a", 10) + "".join(b3_bottle(dx, -50, 1.0, c) for dx, c in ((-40, "#2e4a30"), (0, "#5a2a2a"), (40, "#2e4a30"))), 880, 660, 1.0)
    b += b3_bottle(960, 680, 1.0, "#2e4a30") + b3_bottle(1000, 684, 1.0, "#5a2a2a") + plate(800, 690, "#b8602c", 1.0) + samovar(1090, 676, .9) + candle(740, 680, 1.0) + candle(880, 686, 1.0)
    # the three men
    b += tuberozov(560, 860, 1.24, 1, arm=[(30, 40), (60, 30)], arm2=[(10, 60), (40, 40)])
    b += man(780, 870, 1.15, -1, coat="#4a2a4a", trousers="#2a2030", hair="#2a1a14", style="short", moust="#2a1a14", wide=.9, arm=[(40, 40), (60, 20)], arm2=[(10, 60), (0, 100)])
    b += porokhontsev(1180, 860, 1.2, -1, arm=[(20, 30), (30, -20)], arm2=[(-10, 60), (0, 104)]) + circ(1224, 590, 10, "#ffffff", op(.01))
    b += natalya(1440, 860, 1.1, -1, arm=[(20, 40), (36, 20)])
    b += rect(1400, 760, 60, 8, "#c9a050")
    return b


def akhilla_arrives():
    b = study(night=False, seed=6)
    b += akhilla(520, 850, 1.1, 1, arm=[(30, 70), (50, 30)], arm2=[(-6, 62), (2, 112)])
    b += paper_sheet(660, 690, 70, 90, -12) if False else ""
    b += tuberozov(1030, 790, 1.18, -1, arm=[(-30, 40), (-70, 20)], arm2=[(-14, 62), (-10, 110)])
    b += zakhary(1290, 790, 1.1, -1)
    b += paper_sheet(600, 640, 70, 90, 8)
    return b


def doctor_on_cupboard():
    b = wallroom("#9a8e70", "#8a7e60", lit=True, night=True, win=False, rugcol="#5a2a3c")
    b += rect(980, 290, 330, 430, "#4a2e1c", 6) + rect(996, 306, 140, 400, "#5a3a24", 4) + rect(1156, 306, 140, 400, "#5a3a24", 4) + circ(1130, 500, 8, GOLD) + circ(1162, 500, 8, GOLD) + rect(968, 278, 354, 24, "#3a2416", 4)
    b += pugovkin(1160, 396, 1.0, -1, sit=True, arm=[(-30, -10), (-60, -70)], arm2=[(30, -10), (60, -70)], coat="#6a6a70")
    b += chair(650, 800, 1.2, "#6a3a2a") if False else ""
    b += g(rect(-60, -100, 120, 20, "#6a3a2a", 8) + rect(-64, -230, 16, 150, "#6a3a2a", 8) + rect(-58, -80, 14, 80, "#6a3a2a") + rect(44, -80, 14, 80, "#6a3a2a"), 620, 810, 1.35)
    b += akhilla(640, 790, 1.15, 1, sit=True, arm=[(30, 50), (60, 40)], arm2=[(10, 60), (40, 70)])
    b += tuberozov(260, 800, 1.2, 1, arm=[(28, 30), (60, 0)], arm2=[(-6, 62), (-2, 110)]) + porokhontsev(110, 790, 1.0, 1) + bizyukina(1480, 800, .95, -1, arm=[(20, 20), (26, -40)])
    b += glow(700, 560, 520, "#ffc873", .25)
    return b


def spurs_broken():
    b = sky("day") + hill(400, "#8a9a84", 51, 22) + vgrad(0, 460, W, 440, "#9aaa6a", "#6a8248") + "".join(ell(x, 560 + (x * 3) % 180, 120, 18, "#eef2f4") for x in (140, 520, 1340))
    b += rect(0, 560, W, 20, "#c9bba0", e=op(.0)) + g(house(0, 0, 1.0), 300, 580, 1.3)
    b += tree(1470, 600, 460, seed=3, leaf=("#6a8a48", "#7a9a52", "#5a7a3c")) + rect(900, 690, 330, 16, "#4a2e1c") + rect(920, 704, 14, 90, "#4a2e1c") + rect(1200, 704, 14, 90, "#4a2e1c")
    b += akhilla(1000, 790, 1.15, 1, sit=True, arm=[(20, 70), (30, 120)], arm2=[(10, 50), (20, 90)], tilt=8)
    b += tuberozov(1330, 830, 1.25, -1, arm=[(-30, 40), (-70, 10)], arm2=[(-14, 62), (-10, 110)])
    b += b3_spur(1170, 830, 1.2, -20) + b3_spur(1010, 850, 1.0, 160) + ell(1090, 842, 130, 14, "#00000022")
    return b


def circus_wrestling():
    b = rect(0, 0, W, H, "#3a2a24") + "".join(rect(x, y, 100, 36, c, 0, e=op(.9)) for y in range(0, 560, 38) for x, c in [((i * 102 - (y // 38 % 2) * 50), ["#7a4a3a", "#6a3a2e", "#8a5a46"][(i + y // 38) % 3]) for i in range(-1, 17)])
    b += path("M0 0 L1600 0 L1600 120 Q800 40 0 120 Z", "#1e1612") + rect(0, 600, W, 300, "#6a5232") + "".join(line(0, 640 + i * 48, W, 640 + i * 48, "#5a4426", 3, op(.4)) for i in range(5))
    b += glow(300, 220, 420, "#ffc873", .55) + glow(1300, 220, 420, "#ffc873", .55)
    for x in (300, 1300):
        b += line(x, 0, x, 160, "#17121a", 4) + g(rect(-16, 0, 32, 50, "#3a3a3a") + rect(-12, 6, 24, 36, "#ffd27a"), x, 160, 1.0)
    # audience on benches
    for i, x in enumerate((140, 300, 470, 1130, 1300, 1470)):
        b += (townsman if i % 2 == 0 else peasantwoman)(x, 700, .9, 1 if x < 800 else -1)
    b += rect(80, 700, 460, 22, "#4a3420") + rect(1060, 700, 460, 22, "#4a3420")
    # dumbbells
    for x in (700, 900):
        b += rect(x - 60, 810, 120, 8, "#1c1c20") + circ(x - 60, 814, 22, "#2a2a30") + circ(x + 60, 814, 22, "#2a2a30")
    # wrestlers
    b += man(690, 810, 1.45, 1, coat="#b0905a", trousers="#6a5230", hair="#2a1c14", style="short", wide=1.7, arm=[(60, 40), (120, 10)], arm2=[(54, 56), (110, 40)]) + g(rect(-16, -300, 48, 26, "#a84a3a", 8) + rect(-26, -316, 20, 40, "#a84a3a", 6), 690, 810, 1.45)
    b += man(960, 810, 1.3, -1, coat="#d9a98a", trousers="#b83a3a", hair="#d8c080", style="short", moust="#d8c080", wide=1.5, arm=[(60, 40), (120, 10)], arm2=[(54, 56), (110, 40)], shirt="#d9a98a")
    # the gate with Tuberozov peeping
    b += rect(0, 0, 60, H, "#17110e") + rect(230, 0, 90, H, "#17110e") + rect(60, 0, 170, H, "#2a3a5a") + glow(125, 400, 140, "#ffc873", .15)
    b += tuberozov(130, 880, 1.12, 1, coat="#2a2220", arm=[(16, 50), (30, 10)])
    b += rect(0, 0, 60, H, "#17110e") + rect(230, 0, 90, H, "#17110e")
    return b


# ---------------------------------------------------------------- pictures of the Haiku module
def _missing(name):
    def f():
        raise NotImplementedError(name)
    return f


_NP = ["regulation_book", "cathedral_royal_day", "organ_and_siskin", "marfa_grave", "temperance_desk"]
_h = {n: (getattr(HM, n) if HM is not None and hasattr(HM, n) else None) for n in _NP}

SCENES_3 = [
    ("I.5", 129, "301_dwarf_at_manor", dwarf_at_manor),
    ("I.5", 136, "302_ice_hole", ice_hole),
    ("I.5", 138, "303_kvass_cellar", kvass_cellar),
    ("I.5", 139, "304_regulation_book", _h["regulation_book"]),
    ("I.5", 144, "305_cathedral_royal_day", _h["cathedral_royal_day"]),
    ("I.5", 163, "306_governor_quarrel", governor_quarrel),
    ("I.5", 165, "307_organ_and_siskin", _h["organ_and_siskin"]),
    ("I.5", 180, "308_bizyukina_insult", bizyukina_insult),
    ("I.5", 181, "309_marfa_grave", _h["marfa_grave"]),
    ("I.5", 187, "310_name_day_feast", name_day_feast),
    ("I.5", 191, "311_akhilla_arrives", akhilla_arrives),
    ("I.5", 196, "312_doctor_on_cupboard", doctor_on_cupboard),
    ("I.5", 198, "313_temperance_desk", _h["temperance_desk"]),
    ("I.5", 204, "314_spurs_broken", spurs_broken),
    ("I.5", 208, "315_circus_wrestling", circus_wrestling),
]
if HM is None:
    SCENES_3 = [s for s in SCENES_3 if s[3] is not None]
else:
    SCENES_3 = [(p, q, n, f if f is not None else _missing(n)) for p, q, n, f in SCENES_3]

PART_ART_3 = {}

FIGURES_3 = [
    {"part": "I.5", "after": 136, "art": "302_ice_hole", "caption": "Epiphany: Marfa Andrevna plunges into the ice-hole", "caption_ru": "Крещение: Марфа Андревна окунается в прорубь"},
    {"part": "I.5", "after": 163, "art": "306_governor_quarrel", "caption": "The archpriest answers the governor", "caption_ru": "Протопоп отвечает губернатору"},
    {"part": "I.5", "after": 196, "art": "312_doctor_on_cupboard", "caption": "The doctor on the cupboard, Akhilla in the armchair", "caption_ru": "Лекарь на шкафу, Ахилла в кресле"},
    {"part": "I.5", "after": 208, "art": "315_circus_wrestling", "caption": "Akhilla wrestles the circus strongman", "caption_ru": "Ахилла борется с силачом"},
]

#!/usr/bin/env python3
"""We, block 3 (records 12-16): the illustrations. People scenes are here; the no-people scenes come from art_3h (Haiku) when it exists."""
from we_common import *
from we_common import _city_layers, _fig
import artlib

try:
    import art_3h as H
except ImportError:
    H = None


# ---------------------------------------------------------------- helpers
def _ph():
    return rect(0, 0, 1600, 900, "#4f6f9c")



def b3_clip(inner, x, y, w, h):
    i = artlib._id()
    return f'<defs><clipPath id="{i}"><rect x="{x}" y="{y}" width="{w}" height="{h}"/></clipPath></defs><g clip-path="url(#{i})">{inner}</g>'


def b3_fog(o=.7, y0=0, y1=900, seed=4, col="#ffffff", n=26):
    """soft fog: a vertical wash plus big pale ellipses."""
    r = R(seed)
    b = vgrad(0, y0, W, y1 - y0, col, col, col).replace('fill="url(', f'opacity="{o*.55:.2f}" fill="url(')
    for _ in range(n):
        b += ell(r.uniform(-100, 1700), r.uniform(y0, y1), r.uniform(160, 380), r.uniform(40, 110), col, op(f"{o*r.uniform(.25, .5):.2f}"))
    return b


def b3_night_overlay(o=.55, col="#0c1430"):
    return rect(0, 0, W, 900, col, 0, op(o))


def b3_handset(x, y, s=1.0, rot=0):
    return f'<g transform="translate({x} {y}) rotate({rot}) scale({s})">' + rect(-9, -40, 18, 80, "#1c1e26", 8) + rect(-14, -48, 28, 20, "#1c1e26", 8) + rect(-14, 28, 28, 20, "#1c1e26", 8) + "</g>"


def b3_bureau():
    """the Medical Bureau: a glass room full of golden fog, bottles on the glass ceiling, wires, bluish sparks."""
    fy = 650
    b = vgrad(0, 0, W, fy, "#f0d58a", "#f8e8b0", "#fbf1d4")
    b += "".join(rect(x - 6, 0, 12, fy, "#c8b070") for x in (0, 520, 1060, 1594)) + rect(0, 0, W, 30, "#c8b070")
    r = R(8)
    cols = ["#d84a3a", "#3a8ad8", "#48a85a", "#a84ad8", "#e8a020", "#2ab0b0"]
    for i in range(22):  # bottles and jars hanging at the ceiling
        bx = 40 + i * 72 + r.uniform(-10, 10)
        hh = r.uniform(50, 120)
        b += line(bx, 30, bx, 30 + hh * .5, "#8a7a50", 3) + rect(bx - 15, 30 + hh * .5, 30, hh * .6, r.choice(cols), 6, op(.75)) + rect(bx - 6, 30 + hh * .5 - 12, 12, 14, "#8a7a50", 2)
    b += path("M0 150 C300 230 500 110 800 190 C1100 270 1300 140 1600 210", "none", "#6a5a30", 5) + path("M0 190 C300 270 500 150 800 230 C1100 310 1300 180 1600 250", "none", "#6a5a30", 3)
    for sx in (200, 700, 1250):  # tubes with bluish sparks
        b += rect(sx, 330, 28, 150, "#e6f2fa", 10, op(.75)) + rect(sx, 330, 28, 150, "none", 10, 'stroke="#8a9ab0" stroke-width="3"') + glow(sx + 14, 405, 50, "#7ab8ff", .9) + path(f"M{sx+4} 380 l8 18 l-8 10 l14 22", "none", "#d8ecff", 3)
    b += glow(800, 360, 700, "#fff0b0", .5)
    b += vgrad(0, fy, W, 250, "#e6d6a0", "#a89458") + "".join(line(800 + (x - 800) * .4, fy, x, 900, "#ffffff", 2, op(.35)) for x in range(-800, 2400, 220))
    b += rect(0, fy - 18, W, 18, "#b8a468")
    return b


def b3_wardrobe(x, y, s=1.0):
    """a tall wardrobe with an open mirror door and motley ancient dresses; the key with the ring hangs on the other door."""
    b = rect(-170, -560, 340, 560, "#6a3a1c", 8) + rect(-150, -540, 300, 520, "#2a1a14") + rect(-170, -580, 340, 26, "#8a4a22", 6)
    cols = ["#d8302a", "#2a4a9a", "#e8c050", "#2a8a6a", "#7a2a8a", "#ee7a22", "#c8a0d8"]
    for i in range(7):
        dx = -140 + i * 42
        b += path(f"M{dx} -520 L{dx+30} -520 L{dx+44} -60 L{dx+4} -60 Z", cols[i % 7]) + path(f"M{dx} -520 L{dx+16} -440", "none", "#00000030", 3)
    b += line(-150, -530, 150, -530, "#c8c8d0", 5)
    # the open mirror door (left, swung out)
    b += path("M-170 -560 L-290 -520 L-290 -40 L-170 -4 Z", "#b6d6e8") + path("M-170 -560 L-290 -520 L-290 -40 L-170 -4 Z", "none", "#6a3a1c", 10) + path("M-190 -520 L-270 -490 L-270 -300 Z", "#ffffff", e=op(.4))
    # the other door half-closed on the right with a key and a swinging ring
    b += path("M170 -560 L100 -552 L100 -8 L170 -4 Z", "#7a4622") + circ(112, -280, 7, "#d9a83a") + line(112, -280, 128, -250, "#d9a83a", 4)
    b += circ(130, -226, 22, "none", 'stroke="#d9a83a" stroke-width="6"') + path("M158 -246 q22 14 8 44", "none", "#d9a83a", 3, op(.6)) + path("M168 -236 q30 18 10 62", "none", "#d9a83a", 2, op(.35))
    return g(b, x, y, s)


def b3_hull_rib(cx, cy, rx, ry, col="#bcd8ec", w=14):
    return ell(cx, cy, rx, ry, "none", f'stroke="{col}" stroke-width="{w}" opacity=".85"') + ell(cx, cy, rx, ry, "none", f'stroke="#ffffff" stroke-width="3" opacity=".7"')


# ---------------------------------------------------------------- R-12
def train_guardian():
    b = train_interior()
    seat = 548
    b += rect(40, seat, 600, 16, "#d6ecf8", 4, op(.9)) + rect(40, seat, 600, 16, "none", 4, 'stroke="#9ec0dc" stroke-width="3"') + rect(70, seat + 16, 12, 150, "#aab6c4") + rect(600, seat + 16, 12, 150, "#aab6c4")
    b += rect(40, seat - 130, 600, 100, "#d6ecf8", 8, op(.4))
    b += number_man(1130, 700, 1.05, 1, "stand", seed=4, back=True) + number_woman(1300, 700, 1.05, 1, "stand", seed=9, back=True) + number_man(1470, 700, 1.05, 1, "stand", seed=17, back=True)
    b += "".join(path(f"M{x} 100 L{x} 330", "none", "#2a2f38", 4) + circ(x, 340, 12, "none", 'stroke="#2a2f38" stroke-width="5"') for x in (900, 1060, 1220, 1380))
    b += s4711(380, 800, 1.5, -1, "stand")
    b += d503(250, seat + 92 * .93 * 1.4 - 4, 1.4, 1, "sit")
    b += path("M300 470 L372 450 L396 494 L326 512 Z", "#f6f2ea") + line(350, 460, 362, 502, "#8a9aae", 2)
    return b


def table_poet():
    b = glass_room() + rect(0, 0, W, 900, "#ffe8c0", 0, op(.08))
    b += d503(1030, 706 - 6, 1.3, -1, "sit")
    b += r13(560, 860, 1.45, 1, "arm_up")
    b += path("M640 360 L720 340 L734 386 L656 404 Z", "#f6f2ea") + line(690, 350, 700, 396, "#8a9aae", 2)
    b += glow(560, 420, 220, "#ffe8a0", .25)
    return b


# ---------------------------------------------------------------- R-13
def fog_room():
    b = glass_room()
    b += b3_fog(.9, 0, 640, 3, "#f4f6f8", 30) + rect(0, 0, W, 640, "#f4f6f8", 0, op(.55))
    # the glass frames stay visible over the fog
    b += "".join(rect(x - 6, 0, 12, 640, "#9aa8b8") for x in (0, 380, 790, 1200, 1594)) + rect(0, 0, W, 26, "#9aa8b8")
    b += table_of_hours(1170, 260, 1.0)
    b += glass_table(780, 700, 1.4) + b3_handset(700, 505, .7, -20) + path("M700 545 C690 600 660 640 640 700", "none", "#1c1e26", 3)
    b += d503(560, 850, 1.45, 1, "stand", back=True)
    b += glow(800, 300, 500, "#ffffff", .35)
    return b


def fog_corner():
    b = avenue("day")
    b += rect(0, 0, W, 900, "#e8eef2", 0, op(.38))
    for k, (px, py, sc, sd) in enumerate(((220, 640, .55, 3), (1330, 620, .5, 8), (1500, 700, .62, 11), (120, 700, .6, 5), (700, 520, .3, 6), (900, 500, .26, 9))):
        b += (number_man if k % 2 == 0 else number_woman)(px, py, sc, 1, "walk", sd)
    b += b3_fog(.95, 250, 900, 6, "#f7f9fa", 40) + rect(0, 300, W, 600, "#f7f9fa", 0, op(.45))
    b += d503(620, 880, 1.5, 1, "stand")
    b += i330(960, 880, 1.52, -1, "stand")
    b += glow(960, 480, 140, "#ffffff", .25)
    return b


def medical_bureau():
    b = b3_bureau()
    b += glass_table(1020, 770, 1.5) + rect(850, 548, 180, 8, "#f6f2ea", 2)
    b += doctor(1010, 770, 1.3, -1, "stand")
    b += rect(780, 550, 180, 60, "#e4f4fc", 6, op(.7))  # keep the table front in front of the doctor's body
    b += path("M880 545 L960 538 L966 560 L890 568 Z", "#ffffff") + path("M900 552 L944 548", "none", "#9a9aa8", 2)
    b += i330(420, 870, 1.5, 1, "stand")
    b += d503(640, 880, 1.4, 1, "stand")
    return b


def wardrobe_ring():
    b = ancient_room() + rect(0, 0, W, 900, "#2a1430", 0, op(.35))
    b += glow(780, 380, 300, "#ffd070", .25)
    b += b3_wardrobe(1150, 760, 1.15)
    b += d503(720, 880, 1.55, 1, "point", back=True)
    return b


# ---------------------------------------------------------------- R-14
def duty_officer():
    b = sky("dusk") + _city_layers(430, 5, "dusk") + pavement(560, "#e8c8c0", "#8a7aa0", grid=False)
    b += rect(0, 0, W, 640, "#ffffff", 0, op(.18)) + "".join(rect(x - 7, 0, 14, 640, "#9aa8b8") for x in (0, 520, 1060, 1594)) + rect(0, 0, W, 26, "#9aa8b8") + rect(0, 620, W, 20, "#8a98a8")
    b += vgrad(0, 640, W, 260, "#dbeaf6", "#8aa8c6") + "".join(line(800 + (x - 800) * .4, 640, x, 900, "#ffffff", 2, op(.35)) for x in range(-800, 2400, 220))
    b += lamp_post(1520, 650, .8)
    b += u_monitor(1050, 790, 1.35, -1, "stand")
    b += rect(780, 560, 540, 230, "#cfe0ee", 6) + rect(780, 560, 540, 26, "#f2fafe", 4) + rect(780, 560, 540, 230, "none", 6, 'stroke="#9ec0dc" stroke-width="4"')
    b += rect(980, 540, 120, 18, "#f6f2ea", 2) + rect(1130, 520, 60, 40, "#7e91ab", 4)
    b += d503(480, 880, 1.45, 1, "point")
    b += rect(640, 535, 70, 44, "#ffffff", 2) + path("M646 543 L702 543 M646 553 L694 553 M646 563 L698 563", "none", "#9a8a9a", 2)
    return b


def ellipse_light():
    return ell(800, 12, 180, 22, "#fff6e0") + glow(800, 20, 260, "#fff0c0", .5)


def curtains_o():
    b = glass_room()
    b += b3_night_overlay(.4, "#101a3a")
    # lowered curtains: grey-blue drapes over the back wall panels
    for x0, x1 in ((6, 380), (380, 790), (790, 1200)):
        b += rect(x0, 26, x1 - x0, 560, "#6a7c97", 0, op(.96)) + "".join(line(x0 + k * (x1 - x0) / 9, 26, x0 + k * (x1 - x0) / 9, 586, "#56677f", 5, op(.7)) for k in range(1, 9))
    # right neighbour's wall: the curtain stops short of the floor, a crack of yellow light and a yellow hand
    b += rect(1200, 26, 394, 560, "#6a7c97") + "".join(line(1200 + k * 44, 26, 1200 + k * 44, 586, "#56677f", 5, op(.7)) for k in range(1, 9))
    b += rect(1200, 586, 394, 54, "#ffe88a", 0, op(.55)) + glow(1400, 610, 220, "#ffe070", .5)
    b += path("M1330 640 q40 -30 90 -10 l40 10 l-6 26 l-40 -2 l-70 6 Z", "#e8c850") + "".join(line(1440 + k * 9, 636 + k * 2, 1462 + k * 9, 626 + k * 3, "#c8a830", 5) for k in range(4))
    b += rect(1300, 700, 200, 12, "#f0e8d0", 3, op(.8))  # the fallen book
    b += glow(790, 420, 520, "#ffd8d0", .45) + ellipse_light()
    b += d503(700, 880, 1.45, 1, "stand")
    b += o90(870, 880, 1.45, -1, "arms_up")
    return b


# ---------------------------------------------------------------- R-15
def second_builder_dock():
    b = dock(True)
    b += second_builder(430, 880, 1.6, 1, "point")
    b += d503(1290, 880, 1.45, -1, "stand")
    return b


def dock_workers():
    b = vgrad(0, 0, W, 900, "#a9c3dc", "#6b86a2", "#3e566f")
    # big glass frames of the hull arching overhead
    for k in range(7):
        cx = 100 + k * 230
        b += path(f"M{cx-190} 900 C{cx-190} 250 {cx+190} 250 {cx+190} 900", "none", "#d8ecf8", 16, op(.55)) + path(f"M{cx-190} 900 C{cx-190} 250 {cx+190} 250 {cx+190} 900", "none", "#ffffff", 4, op(.7))
    b += "".join(line(0, 140 + k * 60, W, 190 + k * 60, "#e4f2fb", 6, op(.4)) for k in range(5))
    b += vgrad(0, 600, W, 300, "#9ab4cc", "#566e88") + "".join(line(0, 640 + k * 55, W, 640 + k * 55, "#ffffff", 3, op(.3)) for k in range(5))
    rows = ((590, .48, 8, 190, 70, 20), (700, .66, 6, 250, 130, 22), (860, .96, 5, 330, 150, 24))
    for ri, (yy, sc, n, gap, x0, lean) in enumerate(rows):
        for c in range(n):
            px = x0 + c * gap + (40 if ri % 2 else 0)
            b += number_man(px, yy, sc, 1 if c % 2 else -1, "point", seed=ri * 10 + c, lean=lean)
            th = math.radians(lean)
            fx = 117 * math.cos(th) + 89 * math.sin(th)
            fy = 117 * math.sin(th) - 89 * math.cos(th) - 144
            sdir = -1 if c % 2 == 0 else 1
            b += glow(px + sdir * fx * sc, yy + fy * sc, 55 * sc, "#ffb040", .85) + circ(px + sdir * fx * sc, yy + fy * sc, 6 * sc, "#fff6c8")
    return b + glow(800, 120, 600, "#ffffff", .25)


def deck_noon():
    hy = 740
    b = vgrad(0, 0, W, 520, "#cfd4d6", "#e2e0d4", "#f0ead6") + glow(520, 190, 160, "#fff0c0", .8) + circ(520, 190, 44, "#f4e8b8") + clouds_of(5, 3, 60, 300, "#ffffff", .4)
    b += _city_layers(500, 14, "day")
    b += rect(0, 500, W, 12, "#ffffff", 0, op(.3))
    b += path("M-60 900 L-60 640 C400 520 1200 520 1660 640 L1660 900 Z", "#a6b4c0") + path("M-60 900 L-60 640 C400 520 1200 520 1660 640", "none", "#d8e4ee", 8)
    b += "".join(path(f"M{x} 580 L{x*1.5-400:.0f} 900", "none", "#8e9ca8", 3, op(.7)) for x in range(100, 1600, 150))
    b += ell(1180, hy - 40, 190, 52, "#2a3240") + ell(1180, hy - 40, 190, 52, "none", 'stroke="#d8e4ee" stroke-width="8"')
    b += b3_clip(second_builder(1180, 876, 1.2, 1, "stand"), 900, 0, 560, 712)
    b += path(f"M990 {hy-40} A190 52 0 0 0 1370 {hy-40}", "none", "#d8e4ee", 8) + rect(990, hy - 40, 380, 150, "#a6b4c0", 0, op(0))
    b += d503(700, 880, 1.45, 1, "stand")
    b += rect(0, 0, W, 900, "#d8d8d0", 0, op(.12))
    return b


# ---------------------------------------------------------------- R-16
def yellow_road():
    b = glass_city(560, "dusk", 7)
    b += rect(0, 0, W, 900, "#e8a820", 0, op(.5)) + vgrad(0, 0, W, 900, "#f0b020", "#f8d860", "#f0c040").replace('fill="url(', 'opacity=".42" fill="url(')
    b += glow(1250, 200, 420, "#fff0a0", .6)
    b += "".join(path(f"M{x} 700 q40 -12 80 0", "none", "#fff0a0", 3, op(.5)) for x in range(-40, 1600, 190))
    b += ell(860, 842, 280, 18, "#a87a10", op(.55))
    b += d503(800, 840, .9, 1, "walk", back=True)
    return b


def shadow_s():
    b = avenue("day") + rect(0, 0, W, 900, "#e8d070", 0, op(.14))
    for k, (px, py, sc, sd) in enumerate(((760, 520, .3, 2), (860, 520, .3, 5), (980, 560, .38, 8), (640, 570, .38, 11), (1130, 640, .5, 14), (500, 650, .5, 17))):
        b += (number_man if k % 2 == 0 else number_woman)(px, py, sc, 1, "walk", sd)
    b += path("M820 880 L1180 880 L1060 840 L700 840 Z", "#56667e", e=op(.45))
    b += s4711(900, 790, 1.2, -1, "walk")
    b += d503(640, 880, 1.45, 1, "walk")
    return b


def doctor_soul():
    b = b3_bureau()
    b += rect(1180, 340, 220, 270, "#cfe4f2", 8) + rect(1180, 340, 220, 270, "none", 8, 'stroke="#8a7a50" stroke-width="10"') + path("M1200 360 L1300 360 L1200 520 Z", "#ffffff", e=op(.5))  # the mirror
    b += rect(290, 520, 90, 18, "#d8e4ee", 6) + rect(325, 538, 12, 120, "#aab6c4") + path("M345 520 q20 -30 50 -20", "none", "#aab6c4", 8) + circ(386, 566, 6, "#8ab8e8") + circ(386, 610, 5, "#8ab8e8", op(.7))  # tap and drops
    b += doctor(940, 880, 1.42, -1, "point")
    b += d503(560, 880, 1.45, 1, "point")
    b += glow(1000, 450, 200, "#ffffff", .2)
    return b


def big_doctor():
    b = b3_bureau()
    b += rect(80, 330, 120, 190, "#8a7a50", 4) + rect(90, 340, 100, 170, "#e8d8a0")  # his study door
    b += glass_chair(780, 800, 1.5, 1)
    b += d503(770, 800 - 6, 1.35, 1, "sit")
    b += number_man(540, 880, 1.45, 1, "stand", seed=3, build=1.9, tall=.9, unif="#f2f0ea", lean=14, num=None, head=dict(rx=30, ry=29, ear=7, skin=SK, hs="none", hair=False, eyes="dot", brows="heavy", mouth="wide"))
    # X-ray spectacles
    b += circ(572, 470, 23, "#1c2a44", op(.9)) + circ(626, 478, 23, "#1c2a44", op(.9)) + circ(572, 470, 23, "none", 'stroke="#222" stroke-width="6"') + circ(626, 478, 23, "none", 'stroke="#222" stroke-width="6"') + line(595, 473, 603, 475, "#222", 5) + glow(599, 474, 70, "#8ad0ff", .5)
    b += doctor(1150, 880, 1.4, -1, "stand")
    return b


# ---------------------------------------------------------------- no-people scenes (Haiku module art_3h; placeholders when it is missing)
def _hf(name):
    return getattr(H, name, _ph) if H is not None else _ph


SCENES_3 = [
    ("12", 1, "301_train_guardian", train_guardian),
    ("12", 10, "302_table_poet", table_poet),
    ("12", 12, "303_musical_factory", _hf("musical_factory_hall")),
    ("13", 1, "304_fog_room", fog_room),
    ("13", 8, "305_fog_corner", fog_corner),
    ("13", 25, "306_medical_bureau", medical_bureau),
    ("13", 36, "307_ancient_room_after", _hf("ancient_room_after")),
    ("13", 41, "308_wardrobe_ring", wardrobe_ring),
    ("14", 1, "309_duty_officer", duty_officer),
    ("14", 8, "310_curtains_O", curtains_o),
    ("15", 1, "311_second_builder", second_builder_dock),
    ("15", 5, "312_gas_bell", _hf("gas_bell_hall")),
    ("15", 15, "313_integral_sunrise", _hf("integral_sunrise")),
    ("15", 17, "314_dock_workers", dock_workers),
    ("15", 26, "315_deck_noon", deck_noon),
    ("16", 1, "316_yellow_road", yellow_road),
    ("16", 5, "317_shadow_S", shadow_s),
    ("16", 10, "318_glass_desert", _hf("glass_desert")),
    ("16", 29, "319_doctor_soul", doctor_soul),
    ("16", 34, "320_big_doctor", big_doctor),
]

PART_ART_3 = {"12": "301_train_guardian", "13": "305_fog_corner", "14": "310_curtains_O", "15": "311_second_builder", "16": "319_doctor_soul"}

FIGURES_3 = [
    {"part": "12", "after": 3, "art": "301_train_guardian", "caption": "In the underground train: the guardian angel behind D-503's shoulder", "caption_ru": "В подземке: ангел-хранитель за плечом Д-503"},
    {"part": "13", "after": 15, "art": "305_fog_corner", "caption": "On the corner, in the white fog", "caption_ru": "На углу, в белом тумане"},
    {"part": "13", "after": 41, "art": "308_wardrobe_ring", "caption": "The ring on the key is still swinging", "caption_ru": "Кольцо на ключе всё ещё качается"},
    {"part": "15", "after": 6, "art": "312_gas_bell", "caption": "The Gas Bell", "caption_ru": "Газовый колокол"},
    {"part": "16", "after": 30, "art": "319_doctor_soul", "caption": "“Apparently you have developed a soul.”", "caption_ru": "«У вас, по-видимому, образовалась душа»"},
]

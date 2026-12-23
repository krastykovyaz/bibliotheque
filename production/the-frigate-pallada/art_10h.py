#!/usr/bin/env python3
"""The Frigate Pallada, block 10 (IV, the Cape): the illustrations WITHOUT people (art_10.py imports this module as H10)."""
from fp_common import *
import math


# ---------------------------------------------------------------- common helpers
def _b10_ship(x, y, s=1.0, flip=1, sails=True, sail="#f4f0e4", hull="#2a2a32", flag=False):
    """Three-masted merchant ship in profile, bow to the right; (x, y) = the waterline at the middle."""
    b = path("M-104 -16 L104 -16 L76 14 L-82 14 Z", hull) + rect(-100, -12, 196, 6, "#e6d9a0")
    b += path("M92 -16 L118 -38 L104 -16 Z", hull)
    for mx, mh, sw in ((-46, 176, 44), (4, 214, 52), (54, 156, 42)):
        b += line(mx, -16, mx, -mh, "#3a2a1c", 3)
        if sails:
            for top, bot in ((-mh + 14, -mh + 84), (-mh + 96, -mh + 150)):
                bot = min(bot, -30)
                if bot - top > 20:
                    b += path(f"M{mx - sw} {top} Q{mx} {top + 8} {mx + sw} {top} L{mx + sw - 6} {bot} Q{mx} {bot + 8} {mx - sw + 6} {bot} Z", sail, "#8a7f68", 1.5)
    b += line(-46, -150, 110, -30, "#3a2a1c", 2)
    if flag:
        b += line(4, -214, 4, -246, "#3a2a1c", 3) + path("M4 -246 L40 -236 L4 -226 Z", "#b8282e") + path("M4 -226 L40 -236 L40 -228 L4 -220 Z", "#2a4a9a")
    return g(b, x, y, s, flip)


def _b10_sloop(x, y, s=1.0, flip=1, col="#e6dccb"):
    """A small distant sloop: dark hull, two sails."""
    b = path("M-22 0 L22 0 L14 8 L-14 8 Z", "#2a2a30") + line(0, 0, 0, -58, "#2a2a30", 2)
    b += path("M3 -54 L20 -6 L3 -6 Z", col) + path("M-3 -46 L-18 -6 L-3 -6 Z", col, e=op(.95))
    return g(b, x, y, s, flip)


def _b10_boat(x, y, s=1.0, flip=1):
    """A low rowing lighter with a pair of oars."""
    b = path("M-70 -10 L70 -10 L54 14 L-50 14 Z", "#5a3a22") + rect(-68, -14, 136, 6, "#8a6a40")
    b += line(-30, -10, -58, -54, "#8a6a40", 4) + line(10, -10, -20, -56, "#8a6a40", 4)
    b += line(-58, -54, -30, -54, "#c8b48a", 3) + line(-20, -56, 6, -56, "#c8b48a", 3)
    return g(b, x, y, s, flip)


def _b10_cask(x, y, s=1.0):
    """A wine pipe (cask) lying on its side, y = its base."""
    b = rect(-60, -92, 120, 92, "#8a5a2c", 22) + rect(-60, -80, 120, 5, "#3a2414") + rect(-60, -46, 120, 5, "#3a2414")
    b += ell(0, -46, 14, 40, "#9a6a36", op(.5)) + ell(-6, -46, 6, 38, "#c09060", op(.35))
    return g(b, x, y, s)


def _b10_bale(x, y, w=66, h=70, col="#b08a58"):
    """A bale or sack pile block with a rope, y = its base."""
    return rect(x, y - h, w, h, col, 4) + line(x, y - h * .5, x + w, y - h * .5, "#6a4a2a", 3, op(.7)) + line(x + w * .5, y - h, x + w * .5, y, "#6a4a2a", 3, op(.5))


def _b10_hut(x, y, s=1.0):
    """A small thatched hut with a pale wall, y = its base."""
    return g(rect(-30, -40, 60, 40, "#d8c8a0") + path("M-40 -38 L0 -68 L40 -38 Z", "#8a6a3a") + rect(-8, -26, 16, 26, "#4a3020"), x, y, s)


def _b10_aloe(x, base, s=1.0, col="#5f8a4a"):
    """An aloe rosette: pointed leaves fanned out from the base."""
    b = ""
    for a in (-62, -34, -10, 14, 40, 64):
        ar = math.radians(a)
        tx, ty = x + math.sin(ar) * 118 * s, base - math.cos(ar) * 118 * s
        mx, my = x + math.sin(ar) * 60 * s, base - math.cos(ar) * 60 * s - 14 * s
        b += path(f"M{x - 6 * s:.0f} {base:.0f} Q{mx - 10 * s:.0f} {my:.0f} {tx:.0f} {ty:.0f} Q{mx + 10 * s:.0f} {my + 8 * s:.0f} {x + 6 * s:.0f} {base:.0f} Z", col)
    return b


def _b10_thorn(x, base, w, h, seed, col="#2e4a34"):
    """A clump of thorn scrub: dark green domes with short thorn strokes."""
    r = R(seed)
    b = ""
    for _ in range(9):
        cx = x + r.uniform(-w / 2, w / 2)
        b += ell(cx, base - r.uniform(0, h * .4), r.uniform(w * .15, w * .26), r.uniform(h * .3, h * .5), col)
    for _ in range(int(w / 6)):
        tx = x + r.uniform(-w / 2, w / 2)
        ty = base - r.uniform(0, h)
        b += line(tx, ty, tx + 5, ty - 8, "#c8c0a0", 2, op(.6))
    return b


def _b10_euph(x, base, h, col="#5c7a4a", s=1.0):
    """A euphorbia (candelabra) cactus-like shrub."""
    b = line(x, base, x, base - h, col, 12 * s)
    for dy, dx, lh in ((.35, -1, .25), (.5, 1, .22), (.25, 1, .18)):
        yy = base - h * dy
        xx = x + dx * h * .22
        b += line(x, yy, xx, yy - h * .1, col, 9 * s) + line(xx, yy - h * .1, xx, yy - h * (.1 + lh), col, 8 * s)
    return b


def _b10_farmhouse(x, base, s=1.0):
    """A white Cape-Dutch farmhouse with a curved gable and a thatch roof, y = its base."""
    b = rect(-120, -60, 240, 60, "#f4efe2")
    b += path("M-136 -58 C-110 -62 -90 -96 -70 -116 C-50 -138 -20 -150 0 -150 C20 -150 50 -138 70 -116 C90 -96 110 -62 136 -58 Z", "#a88a58")
    b += path("M-30 -60 C-30 -100 -20 -120 0 -140 C20 -120 30 -100 30 -60 Z", "#f4efe2")
    b += rect(-90, -44, 30, 30, "#3a3a40") + rect(60, -44, 30, 30, "#3a3a40") + rect(-12, -40, 24, 40, "#4a2e1c", 3)
    return g(b, x, base, s)


def _b10_protea(x, base, s=1.0):
    """A protea in flower: a stem and a pink-and-orange head."""
    b = line(x, base, x - 6 * s, base - 120 * s, "#6a5a3a", 6 * s)
    hx, hy = x - 6 * s, base - 130 * s
    for k in range(9):
        a = math.radians(k * 40)
        b += ell(hx + math.cos(a) * 14 * s, hy + math.sin(a) * 10 * s, 14 * s, 8 * s, "#f08a3a" if k % 2 else "#e0608a", f'transform="rotate({k * 40} {hx + math.cos(a) * 14 * s:.0f} {hy + math.sin(a) * 10 * s:.0f})"')
    return b + circ(hx, hy, 10 * s, "#f4d0a0")


def _b10_table(x, y, w, h):
    """A massive dark table: y = the top, legs under the top, a dark cloth edge."""
    b = path(f"M{x - w / 2} {y} L{x + w / 2} {y} L{x + w / 2 + 10} {y + 14} L{x - w / 2 - 10} {y + 14} Z", "#5a3a24")
    b += rect(x - w / 2, y + 14, w, 12, "#3a2418", 3)
    b += rect(x - w * .42, y + 26, 22, h - 26, "#2a1a10") + rect(x + w * .42 - 22, y + 26, 22, h - 26, "#2a1a10")
    return b


def _b10_chair(x, base, s=1.0):
    """A plain dark wooden chair, base = the floor under its front legs."""
    b = rect(-30, -70, 60, 10, "#4a3020", 2) + rect(-26, -60, 8, 60, "#3a2418") + rect(18, -60, 8, 60, "#3a2418")
    b += rect(-28, -150, 56, 80, "#4a3020", 3) + rect(-20, -140, 40, 60, "#2e1e14", 2)
    return g(b, x, base, s)


def _b10_pot(x, y, s=1.0):
    """A coffee pot on its base, y = the surface it stands on."""
    b = ell(0, 0, 18, 5, "#2a1a10") + path("M-16 -2 C-24 -30 -14 -48 0 -50 C14 -48 24 -30 16 -2 Z", "#5a3a24")
    b += path("M16 -30 Q34 -36 28 -14 Q22 -8 16 -12", "none", "#5a3a24", 4) + ell(0, -50, 14, 4, "#3a2414")
    return g(b, x, y, s)


def _b10_bird(x, y, s=1.0, col="#8a6a4a"):
    """A stuffed bird on a shelf, y = the shelf."""
    b = ell(0, -14, 16, 10, col) + circ(14, -24, 7, col) + path("M20 -26 L28 -22 L20 -20 Z", "#c8a040") + line(-6, -4, -6, 0, "#2a1a10", 2)
    return g(b, x, y, s)


# ---------------------------------------------------------------- 1002: the customs quay of Cape Town
def b10_customs_quay():
    b = vgrad(0, 0, W, 560, "#8fbcdc", "#f2e4c4")
    b += sun(250, 170, 48) + cloud(980, 130, 0.8, o=.7)
    # Table Mountain with its white cloud tablecloth
    b += path("M470 520 L500 300 L540 244 L1240 244 L1290 300 L1330 520 Z", "#7d8a9c")
    b += path("M520 520 L560 320 L600 290 L1200 290 L1260 330 L1290 520 Z", "#8e9aac", None, 0, op(.6))
    b += path("M530 252 Q620 226 710 242 Q800 218 900 238 Q1010 220 1100 250 Q1060 270 980 264 Q880 276 780 262 Q660 272 560 262 Z", "#fbfcfe", None, 0, op(.95))
    # Lion's Head on the left
    b += path("M170 520 C180 440 214 380 246 352 C280 376 300 430 318 520 Z", "#6e7c6c")
    # the far shore: white town houses with gables
    r = R(5)
    for x in range(640, 1160, 36):
        hh = r.uniform(40, 74)
        b += rect(x, 520 - hh, 30, hh, "#f4efe4") + path(f"M{x - 4} {520 - hh} L{x + 15} {520 - hh - 16} L{x + 34} {520 - hh} Z", "#a8583a")
    b += rect(880, 360, 26, 160, "#f6f2ea") + path("M880 360 L893 326 L906 360 Z", "#6a7a8a")
    # the bay
    b += sea(520, "#9fd4dc", "#3f8aac", seed=3, waves=26, foam="#f2fbff", h=380)
    b += _b10_sloop(950, 556, 0.8, 1) + _b10_sloop(1080, 548, 0.6, -1)
    b += _b10_ship(440, 592, 0.72) + _b10_ship(752, 606, 0.58, flip=-1)
    # the stone quay
    b += rect(0, 640, W, 260, "#b9ab90") + rect(0, 640, W, 22, "#d8ccb0")
    for x in range(-40, W + 60, 120):
        b += line(x, 662, x - 26, 900, "#8f8068", 3, op(.5))
    for yy in (720, 800, 870):
        b += line(0, yy, W, yy, "#8f8068", 2, op(.45))
    b += _b10_boat(606, 634, 0.55)
    # the wooden crane
    b += rect(380, 630, 130, 14, "#5a4026") + rect(398, 330, 14, 300, "#5a4026") + rect(486, 350, 12, 280, "#5a4026")
    b += line(404, 336, 540, 296, "#5a4026", 10) + line(408, 380, 486, 350, "#5a4026", 6)
    b += line(530, 300, 530, 452, "#3a2a1c", 3) + path("M520 452 Q530 476 542 452 Z", "#4a4a50")
    # bales, casks and sacks on the quay
    for i, h in enumerate((72, 64)):
        b += _b10_bale(70 + i * 20, 744, 66, h)
    b += _b10_bale(150, 744, 70, 84) + _b10_bale(230, 744, 74, 60, "#a07a4a")
    b += _b10_cask(560, 746, 0.9) + _b10_cask(700, 752, 1.0) + _b10_cask(860, 740, 0.85)
    for x, y in ((980, 752), (1040, 762), (1098, 748)):
        b += ell(x, y - 24, 30, 22, "#d9c6a0") + path(f"M{x - 16} {y - 36} Q{x} {y - 46} {x + 16} {y - 36}", "none", "#8a7458", 3)
    # the customs house on the right, with its gable and flag
    b += path("M1170 472 Q1260 440 1330 360 Q1400 440 1490 472 Z", "#6b5240")
    b += rect(1180, 472, 300, 168, "#f2ecdf") + rect(1310, 578, 40, 62, "#4a3020", 4)
    b += rect(1206, 520, 44, 52, "#3a4a5a") + rect(1410, 520, 44, 52, "#3a4a5a")
    b += path("M1310 360 C1318 340 1326 336 1330 330 C1334 336 1342 340 1350 360 Z", "#f2ecdf")
    b += rect(1180, 640, 300, 24, "#c8b48e")
    b += line(1528, 642, 1528, 236, "#3a2a1c", 6)
    b += path("M1528 236 L1592 252 L1528 268 Z", "#b8282e") + path("M1528 268 L1592 252 L1592 262 L1528 282 Z", "#2a4a9a")
    return b


# ---------------------------------------------------------------- 1003: the frontier fort
def b10_frontier_fort():
    b = vgrad(0, 0, W, 560, "#7fa6cc", "#f6d49a")
    b += cloud(300, 150, 1.1, o=.8) + cloud(1020, 96, 1.0, o=.7) + cloud(760, 300, 0.7, o=.6)
    b += glow(160, 340, 340, "#ffd590", .6)
    b += hill(396, "#8496b2", 11, amp=34)
    # the far sea strip with a bay and two small new ships
    b += rect(0, 420, 430, 110, "#5a88ae")
    b += path("M0 440 Q180 420 420 450 Q300 486 120 470 Q40 466 0 480 Z", "#a6c8dc", None, 0, op(.5))
    b += _b10_ship(120, 500, 0.22, sail="#f6f0e0") + _b10_ship(280, 506, 0.18, sail="#f6f0e0", flag=True)
    b += hill(470, "#6a7ea0", 12, amp=26)
    b += hill(520, "#4f6488", 13, amp=20)
    # the fort on the rounded green-brown hill on the right
    b += ell(1220, 660, 430, 190, "#7c7448") + ell(1240, 520, 260, 80, "#8a8252", op(.8))
    b += ell(1450, 760, 210, 120, "#6a6238", op(.7))
    # the wagon road winding up to the gate
    b += path("M1270 900 Q1190 790 1236 680 Q1256 600 1214 480", "none", "#d8c49a", 14, op(.85))
    b += rect(1110, 430, 230, 58, "#c8b48e") + circ(1110, 430, 26, "#c8b48e") + circ(1340, 430, 26, "#c8b48e")
    b += "".join(rect(x, 412, 12, 20, "#c8b48e") for x in range(1112, 1340, 22))
    b += rect(1160, 380, 90, 40, "#b8a47e") + path("M1154 380 L1205 352 L1256 380 Z", "#7a5a3a")
    b += path("M1200 488 L1200 452 Q1220 436 1240 452 L1240 488 Z", "#3e3024")
    b += line(1205, 352, 1205, 236, "#3a2a1c", 4) + path("M1205 236 L1265 250 L1205 266 Z", "#b8282e") + rect(1205, 236, 22, 14, "#2a3a7a")
    b += _b10_hut(980, 560, 1.0) + _b10_hut(1010, 566, 0.8)
    # foreground: dry gold grass, aloes, thorn bushes, long shadows
    b += hill(700, "#c9a24a", 21, amp=18)
    b += vgrad(0, 700, W, 200, "#c8a050", "#8a6a30")
    for sx, sw in ((120, 220), (480, 180), (900, 160)):
        b += path(f"M{sx} 880 L{sx + sw} 860 L{sx + sw + 60} 880 L{sx + 10} 900 Z", "#3a2a18", None, 0, op(.22))
    b += _b10_thorn(420, 860, 170, 80, 4) + _b10_thorn(1420, 840, 140, 70, 9, "#3a4a2a")
    b += _b10_aloe(180, 900, 1.2) + _b10_aloe(390, 904, 0.9) + _b10_aloe(1530, 900, 1.25, "#6a9050")
    return b


# ---------------------------------------------------------------- 1008: the ambush valley before Christmas
def b10_ambush_valley():
    b = vgrad(0, 0, W, 560, "#b8c8d2", "#efeedb")
    b += cloud(260, 150, 1.2, col="#e8eef0", o=.8) + cloud(1200, 110, 1.0, col="#e8eef0", o=.7) + cloud(820, 210, 0.9, col="#eef2f0", o=.6)
    b += hill(430, "#6f87a0", 21, amp=36) + hill(500, "#55708a", 22, amp=24)
    # the far valley and the blue mountains into which the track vanishes
    b += path("M560 580 L700 470 L830 520 L960 460 L1100 580 Z", "#66809c")
    # smoke far away behind the ridge
    b += path("M520 440 C500 380 540 330 520 250", "none", "#9a9aa0", 14, op(.42)) + path("M1040 450 C1020 380 1060 330 1040 230", "none", "#9a9aa0", 12, op(.38))
    # the steep wooded walls of the gorge
    b += path("M-40 900 L-40 300 C120 200 260 260 330 380 C380 460 420 520 500 600 L560 900 Z", "#3e4a44")
    b += path("M1640 900 L1640 260 C1500 200 1380 280 1300 380 C1240 470 1180 560 1100 640 L1040 900 Z", "#4a5450")
    for x, y, rr in ((130, 360, 60), (240, 470, 52), (1420, 370, 62), (1330, 520, 50)):
        b += ell(x, y, rr * 1.5, rr * .6, "#2e3830", op(.6))
    # the valley floor and the red-brown track
    b += path("M560 900 L1040 900 L900 640 L700 640 Z", "#8a7a5a")
    b += path("M760 900 C820 820 700 760 790 700 C830 670 800 620 830 585", "none", "#8a5a3a", 22)
    b += path("M760 900 C820 820 700 760 790 700 C830 670 800 620 830 585", "none", "#b0805a", 6, op(.6))
    # thorn scrub and euphorbia on the slopes
    b += _b10_thorn(520, 720, 120, 110, 3, "#2e4a34") + _b10_thorn(1100, 760, 130, 120, 6, "#2a4030")
    b += _b10_euph(640, 790, 140, "#5c7a4a", 1.1) + _b10_euph(1060, 820, 110, "#5c7a4a", 1.0)
    # the overturned wagon wheel on the side of the track, a cairn, a dropped hat
    b += ell(640, 830, 58, 22, "none", 'stroke="#4a3424" stroke-width="10"')
    for k in range(6):
        a = math.radians(k * 30)
        b += line(640 + math.cos(a) * 56, 830 + math.sin(a) * 20, 640 - math.cos(a) * 56, 830 - math.sin(a) * 20, "#4a3424", 3, op(.8))
    b += ell(940, 800, 30, 12, "#7a7068") + ell(940, 782, 22, 10, "#8a8078") + ell(940, 766, 14, 8, "#6a625a")
    b += ell(720, 872, 30, 8, "#2e2420") + rect(702, 856, 36, 16, "#3a3028", 6)
    return b


# ---------------------------------------------------------------- 1010: Table Bay, the mail ship from England
def b10_table_bay_new_era():
    b = vgrad(0, 0, W, 540, "#8fc6ee", "#f8f0d8")
    b += glow(1400, 470, 360, "#ffe6a0", .55) + circ(1400, 470, 44, "#fff2c0")
    # Table Mountain with its tablecloth pouring over the edge, Devil's Peak right, Lion's Head left
    b += path("M430 520 L470 262 L520 236 L1080 236 L1130 262 L1170 520 Z", "#7d8ba0")
    b += path("M450 520 L480 330 L520 300 L1080 300 L1120 330 L1150 520 Z", "#94a2b4", None, 0, op(.55))
    b += path("M500 242 Q600 216 700 234 Q800 208 900 230 Q1010 210 1100 244 Q1040 264 960 258 Q860 270 760 256 Q640 264 540 252 Z", "#fbfcff", None, 0, op(.95))
    b += ell(468, 282, 26, 14, "#fbfcff", op(.8)) + ell(1124, 292, 28, 14, "#fbfcff", op(.8)) + ell(1108, 326, 16, 22, "#fbfcff", op(.5))
    b += path("M1100 520 L1190 330 L1260 300 L1320 340 L1380 520 Z", "#6f7d92")
    b += path("M250 520 C260 440 300 380 330 350 C360 380 380 430 390 520 Z", "#6a7a86")
    # the white town along the shore, with a church spire
    r = R(7)
    for x in range(410, 1080, 40):
        hh = r.uniform(46, 84)
        b += rect(x, 520 - hh, 34, hh, "#f4f0e6") + path(f"M{x - 4} {520 - hh} L{x + 17} {520 - hh - 18} L{x + 38} {520 - hh} Z", "#a85a3a")
    b += rect(700, 350, 26, 170, "#f6f2ea") + path("M700 350 L713 316 L726 350 Z", "#6a7a8a")
    # shore and bright water
    b += rect(0, 512, W, 22, "#e8d8b0")
    b += sea(534, "#5fd0d6", "#1f6aa8", seed=5, waves=40, foam="#f2fbff", h=366)
    r = R(9)
    for _ in range(120):
        b += circ(r.uniform(0, W), r.uniform(560, H), r.uniform(1.2, 2.8), "#ffffff", op(f"{r.uniform(.3, .9):.2f}"))
    # the small packet behind, and the big three-masted merchant from the right
    b += _b10_sloop(960, 600, 0.66, -1, col="#f2ece0") + _b10_sloop(1000, 580, 0.5, -1, col="#f2ece0")
    b += _b10_ship(1250, 680, 1.25, flip=-1, flag=True)
    return b


# ---------------------------------------------------------------- 1012: the dark roadside inn room
def b10_dutch_room():
    b = rect(0, 0, W, H, "#2b1d16")
    b += vgrad(0, 0, W, 600, "#34241a", "#1e140e")
    b += rect(0, 0, W, 40, "#1c120c") + "".join(line(x, 40, x, 110, "#120a06", 6) for x in range(60, W, 240))
    # the back wall with a fireplace, a gilt mirror and dark hunting pictures
    b += rect(680, 380, 260, 220, "#2a1c14", 4) + path("M730 600 L730 490 Q810 430 890 490 L890 600 Z", "#120a06")
    b += glow(810, 560, 280, "#ff9a3a", .6)
    b += path("M744 600 L744 506 Q810 452 876 506 L876 600 Z", "#ff7a2a", None, 0, op(.9))
    b += path("M780 600 Q770 540 800 520 Q792 560 812 560 Q826 530 836 600 Z", "#ffcc60") + path("M758 600 Q756 566 774 552 Q774 582 790 588 Z", "#ff6a20")
    b += rect(760, 586, 100, 14, "#3a2414", 6)
    b += rect(580, 120, 180, 240, "#8a6a2a", 10) + vgrad(600, 140, 140, 200, "#3a3026", "#120e0c")
    b += rect(430, 110, 150, 120, "#7a5c26", 8) + rect(448, 126, 114, 88, "#2b241e")
    b += ell(490, 180, 36, 12, "#17110c") + ell(530, 170, 22, 8, "#17110c") + line(470, 186, 470, 200, "#17110c", 4) + line(500, 186, 500, 200, "#17110c", 4)
    b += ell(1110, 170, 36, 12, "#17110c") + circ(1140, 160, 10, "#17110c") + line(1085, 180, 1088, 116, "#17110c", 3)
    b += rect(1040, 110, 150, 120, "#7a5c26", 8) + rect(1058, 126, 114, 88, "#2b241e")
    # the left cupboard with plates and cups, the right cabinet with stuffed birds
    b += rect(40, 250, 300, 360, "#3a2618", 6) + rect(60, 270, 116, 320, "#4a3020", 4) + rect(200, 270, 116, 320, "#4a3020", 4)
    b += rect(40, 236, 300, 20, "#2a1a10", 3)
    b += ell(110, 236, 26, 8, "#d8d0bc") + ell(230, 236, 26, 8, "#d8d0bc") + cup(160, 236, 0.8) + cup(280, 236, 0.8)
    b += rect(1180, 220, 320, 380, "#3a2618", 6) + rect(1200, 240, 280, 340, "#5a4430", 4)
    b += rect(1200, 320, 280, 6, "#2a1a10") + rect(1200, 420, 280, 6, "#2a1a10")
    for x, y in ((1230, 312), (1300, 312), (1380, 312), (1230, 412), (1320, 412), (1420, 412), (1250, 520), (1360, 520)):
        b += _b10_bird(x, y, 0.9, "#8a6a4a" if x % 3 else "#5a7a8a")
    # the dark plank floor (drawn before the furniture)
    b += vgrad(0, 600, W, 300, "#4a3322", "#1c120c")
    for x in range(-400, W + 400, 160):
        b += line(800 + (x - 800) * .5, 600, x, H, "#120a06", 3, op(.5))
    # panther skins on the floor
    for cx, cy, rx in ((560, 800, 190), (1000, 820, 150)):
        b += ell(cx, cy, rx, rx * .26, "#5a4a38") + ell(cx - 30, cy - 6, rx * .6, rx * .14, "#6a5a46", op(.6))
        r = R(int(cx))
        for _ in range(12):
            b += circ(cx + r.uniform(-rx * .8, rx * .8), cy + r.uniform(-rx * .16, rx * .16), 4, "#241a14")
    # the massive table with a coffee pot, cups and spice jars; the old chairs
    b += _b10_table(720, 640, 440, 170)
    b += _b10_pot(640, 600, 1.0) + cup(590, 600, 0.9) + cup(780, 600, 0.9) + cup(860, 600, 0.9)
    for x, col in ((700, "#a8482a"), (740, "#c8a040"), (760, "#6a4a2a")):
        b += rect(x, 582, 16, 18, col, 3)
    b += lamp(1010, 600, 0.45, shade="#5a3a24", halo=True)
    b += _b10_chair(430, 840, 1.1) + _b10_chair(1000, 860, 1.0)
    return b


# ---------------------------------------------------------------- 1017: the Cape vineyards in early autumn
def b10_autumn_vineyards():
    b = vgrad(0, 0, W, 470, "#a8cde6", "#f5eccc")
    b += sun(1320, 150, 50) + cloud(400, 120, 1.0, o=.7) + cloud(1000, 200, 0.8, o=.6)
    # bare grey-brown mountains in a soft blue haze
    b += hill(360, "#8d8674", 31, amp=38) + hill(420, "#7a7466", 32, amp=24)
    b += rect(0, 400, W, 70, "#e8eef4", 0, op(.35))
    # the vineyard slope with rows fanning down to the foreground
    b += hill(470, "#6e8a3e", 34, amp=22)
    b += vgrad(0, 470, W, 430, "#7a8a40", "#4a5a2a")
    for k in range(26):
        x0 = -200 + k * 80
        col = "#8aa04a" if k % 2 else "#c4863a"
        b += line(800 + (x0 - 800) * .24, 480, x0, H, col, 24, op(.9))
    for k in range(20):
        x0 = -160 + k * 90 + 40
        b += line(800 + (x0 - 800) * .24, 480, x0, H, "#3a4a22", 2, op(.35))
    # the white farmhouse among oaks that begin to yellow
    b += tree(600, 470, 150, "#4a3424", ("#b8a040", "#c8902e", "#a8803a"), seed=4)
    b += tree(1080, 470, 180, "#4a3424", ("#b8a040", "#c8902e", "#a8803a"), seed=8)
    b += _b10_farmhouse(830, 500, 1.0)
    # grape clusters on the foreground vines
    r = R(12)
    for x, y in ((420, 720), (560, 760), (1160, 700), (1270, 780), (330, 820)):
        for _ in range(9):
            b += circ(x + r.uniform(-18, 18), y + r.uniform(-14, 26), 9, "#4a1f4a")
        b += circ(x - 6, y - 6, 3, "#9a7aa0", op(.6))
    # pink and orange protea in bloom in the foreground
    b += _b10_protea(120, 900, 1.1) + _b10_protea(300, 900, 0.8) + _b10_protea(1440, 900, 1.2)
    b += _b10_aloe(1520, 900, 0.9, "#6a8a4a")
    return b

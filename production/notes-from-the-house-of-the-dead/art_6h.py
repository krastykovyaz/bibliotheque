#!/usr/bin/env python3
"""Notes from the House of the Dead, block 6 (I.6-I.7): the illustrations WITHOUT people (art_6.py imports this module).
Functions: gospel_money, frozen_barge, yard_after_snow, lavalliere_book, night_palisade. Each returns the svg body (no svg() wrapper)."""
from dead_common import *


def h6_stars(seed, n, ymax):
    r = R(seed)
    return "".join(circ(r.uniform(0, W), r.uniform(0, ymax), r.uniform(.8, 2.4), "#f4f6ff", op(f"{r.uniform(.25, .95):.2f}")) for _ in range(n))


def h6_wave(x0, x1, top, amp, n, bottom, fill, e=""):
    """a drift with a wavy top edge from x0 to x1, filled down to bottom"""
    seg = (x1 - x0) / n
    d = f"M{x0:.0f} {top:.0f}"
    for k in range(n):
        xa = x0 + seg * k
        xb = xa + seg
        up = -amp if k % 2 == 0 else amp * .4
        d += f" C{xa + seg * .4:.0f} {top + up:.0f} {xb - seg * .4:.0f} {top + up:.0f} {xb:.0f} {top:.0f}"
    d += f" L{x1:.0f} {bottom:.0f} L{x0:.0f} {bottom:.0f} Z"
    return path(d, fill, None, 0, e)


def h6_barrack(x0, x1, roof_y=430, base=670):
    """a long low timber barrack with a snowy roof, whitewashed corners and small barred windows"""
    w, mx, wy = x1 - x0, (x0 + x1) / 2, roof_y + 70
    b = rect(x0, wy, w, base - wy, "#7a5e44")
    b += path(f"M{x0 - 20} {wy} L{mx:.0f} {roof_y} L{x1 + 20} {wy} Z", "#4a3a2c")
    b += path(f"M{x0 - 20} {wy} L{mx:.0f} {roof_y} L{x1 + 20} {wy} L{x1 + 20} {wy - 8} L{mx:.0f} {roof_y - 8} L{x0 - 20} {wy - 8} Z", "#f4f8fc")
    b += rect(x0, wy, 36, base - wy, "#e8e2d4") + rect(x1 - 36, wy, 36, base - wy, "#e8e2d4")
    b += rect(x0 - 20, wy - 4, w + 40, 8, "#3a2c20")
    for x in range(x0 + 78, x1 - 60, 92):
        b += window_barred(x, roof_y + 90, 50, 36)
    return b


def gospel_money():
    """close-up: the Gospel on the plank shelf, banknotes and coins under its cover, the candle at right"""
    b = vgrad(0, 0, W, 600, "#2a1c14", "#150e0a")
    b += "".join(rect(x, 0, 102, 600, "#34251b" if (x // 110) % 2 else "#2c1f16") for x in range(0, W, 110))
    b += "".join(line(x, 0, x, 600, "#120b07", 4, op(.6)) for x in range(0, W, 110))
    b += glow(360, 170, 340, "#c9bca4", .10) + glow(1020, 240, 160, "#0a0504", .5)
    b += glow(1290, 480, 700, "#ffc873", .2)
    # the plank shelf (nary): front edge and boards
    b += rect(0, 590, W, 14, "#3a2818")
    b += vgrad(0, 604, W, 296, "#7a5232", "#432b18")
    b += "".join(line(0, y, W, y, "#24160c", 3, op(.55)) for y in (640, 700, 764, 830))
    b += ell(180, 690, 30, 8, "#2a1a10", op(.5)) + ell(1460, 790, 40, 9, "#2a1a10", op(.5))
    # the candle's long soft shadow across the boards
    b += path("M900 684 L120 812 L130 830 L910 700 Z", "#000", None, 0, op(.22))
    # convict jacket rolled as a pillow, far left
    b += rect(70, 610, 330, 96, "#6e6861", 48) + ell(88, 658, 30, 48, "#58524c") + ell(382, 658, 18, 48, "#8a847c")
    b += line(180, 618, 180, 700, "#4e4943", 5, op(.6)) + line(270, 618, 270, 700, "#4e4943", 4, op(.5))
    b += circ(120, 634, 5, "#3a3530") + circ(120, 682, 5, "#3a3530")
    # the Gospel book with its peeled back binding and gold tooling
    b += ell(720, 690, 250, 16, "#000", op(.4))
    b += rect(520, 508, 400, 154, "#1d1511", 10)
    b += rect(526, 656, 388, 22, "#e6dbc0", 4)
    b += "".join(line(536 + k * 9, 658, 536 + k * 9, 676, "#b8a888", 1.5, op(.6)) for k in range(42))
    b += rect(520, 508, 28, 154, "#4a3220", 4) + path("M548 508 L572 508 L566 530 L548 534 Z", "#7a5a3a")
    b += rect(548, 528, 344, 118, "none", 6, f'stroke="{GOLD}" stroke-width="3" opacity=".55"')
    b += line(720, 556, 720, 616, GOLD, 4, op(.6)) + line(690, 580, 750, 580, GOLD, 4, op(.6))
    # folded banknotes and silver coins between the leather and the board; a gold rouble glinting
    b += path("M850 650 L1000 606 L1012 642 L866 690 Z", "#d6d2b6") + path("M872 668 L1022 620 L1030 648 L884 690 Z", "#b8b498")
    b += line(900, 630, 960, 618, "#8a8670", 2, op(.8))
    b += circ(960, 676, 15, "#b8bcc4") + circ(960, 676, 10, "none", 'stroke="#8a9098" stroke-width="2"')
    b += glow(1004, 662, 90, "#ffd070", .6) + circ(1004, 660, 17, "#e0b048") + circ(1004, 660, 11, "none", 'stroke="#b8862a" stroke-width="2"')
    b += circ(999, 654, 5, "#fff4c8", op(.9))
    # the tallow candle in its tin dish, at right
    b += ell(1290, 702, 44, 12, "#7a7e86") + ell(1290, 698, 36, 8, "#a8acb4")
    b += tallow(1290, 700, 3.2)
    b += glow(1000, 720, 420, "#ffb860", .18)
    return b


def frozen_barge():
    """wide landscape: frozen river, old barge locked in the ice, steppe across the river, overcast late-autumn light"""
    r = R(11)
    b = vgrad(0, 0, W, 470, "#9eaab9", "#c9d2da", "#ece6d2")
    b += ell(340, 110, 420, 56, "#f6f8fa", op(.28)) + ell(1120, 60, 520, 60, "#f6f8fa", op(.22)) + ell(780, 250, 620, 46, "#eef2f6", op(.2))
    # pale yellowish horizon band, the flat blue-grey steppe, thin dark line of far forest
    b += rect(0, 410, W, 56, "#efe4c0", 0, op(.55))
    b += hill(452, "#8594a8", 4, amp=3)
    b += hill(440, "#6d7d94", 9, amp=2)
    b += "".join(ell(r.uniform(0, W), 438 + r.uniform(-3, 3), r.uniform(3, 6), r.uniform(6, 12), "#4e5e74", op(.6)) for _ in range(70))
    # the far bank, grey shingle
    b += path("M0 536 C300 526 700 540 1000 530 C1200 524 1400 532 1600 528 L1600 552 C1400 546 1200 556 1000 552 C700 560 300 548 0 556 Z", "#8d8a84")
    # the frozen river: ice with pale sheen and cracks
    b += vgrad(0, 548, W, 352, "#b4c6d6", "#dde7ef")
    b += "".join(ell(r.uniform(0, W), r.uniform(580, 880), r.uniform(60, 160), r.uniform(3, 6), "#ffffff", op(f"{r.uniform(.2, .4):.2f}")) for _ in range(26))
    b += "".join(path(f"M{x:.0f} {y:.0f} q{d * .5:.0f} -6 {d:.0f} {r.uniform(-6, 8):.0f}", "none", "#7c94a8", 2, op(".5")) for x, y, d in
                 ((60, 600, 90), (300, 640, 120), (640, 700, 110), (1380, 620, 130), (1450, 760, 110), (200, 820, 100), (1200, 880, 140)))
    # the old barge locked in the ice: hollow top with ribs (kokory), grey-brown hull
    b += ell(1030, 728, 250, 14, "#4e6478", op(.4))
    b += path("M820 660 L1240 660 L1206 724 L872 724 Z", "#5e5244")
    b += "".join(line(850, y, 1210, y, "#43392e", 3, op(.7)) for y in (680, 702))
    b += path("M836 644 L1224 644 L1208 662 L852 662 Z", "#2a2220")
    b += "".join(path(f"M{x} 662 C{x - 8} 630 {x + 4} 610 {x + 10} 590", "none", "#4a3c2e", 7) + ell(x + 10, 592, 6, 3, "#f4f8fc", op(.7))
                 for x in range(850, 1222, 34))
    b += line(830, 610, 1234, 610, "#4a3c2e", 6) + rect(826, 636, 412, 10, "#7a6a54", 4)
    b += path("M1240 668 L1262 660 L1266 690 L1244 700 Z", "#6e5e4a")
    b += f'<g transform="rotate(-16 1330 716)">{rect(1270, 708, 150, 14, "#8a7860", 3)}</g>'
    b += f'<g transform="rotate(10 760 738)">{rect(690, 730, 130, 12, "#7e6c56", 3)}</g>'
    b += "".join(line(x1, y1, x2, y2, "#6a8298", 2, op(.6)) for x1, y1, x2, y2 in ((836, 730, 700, 790), (1224, 724, 1380, 780), (1040, 732, 1020, 860), (1120, 736, 1160, 830)))
    # the steep near bank on the left, trampled snow, logs along its edge
    b += path("M0 430 C150 432 240 440 300 480 C380 530 420 616 462 716 C496 796 536 862 578 900 L0 900 Z", "#eef3f7")
    b += path("M300 480 C380 530 420 616 462 716 C496 796 536 862 578 900 L618 900 C574 852 540 790 506 716 C466 616 428 530 352 482 Z", "#8ea2b6")
    b += path("M0 560 C180 600 300 640 400 700 L0 720 Z", "#d4dee8", None, 0, op(.7))
    b += path("M20 520 C120 512 210 540 280 580", "none", "#b4c2d0", 8, op(.9)) + path("M40 600 C140 600 220 650 300 700", "none", "#b4c2d0", 6, op(.8))
    b += rect(24, 392, 250, 40, "#6e5a44", 20) + circ(266, 412, 20, "#b49474") + circ(266, 412, 10, "#8a6a4a") + rect(40, 396, 210, 5, "#f4f8fc", 2, op(.7))
    b += rect(90, 418, 220, 34, "#5a4a36", 17) + circ(306, 435, 16, "#a88a68") + line(90, 428, 300, 428, "#4a3a2a", 2, op(.6))
    return b


def yard_after_snow():
    """wide view of the convict yard after a blizzard: barracks with drifted windows, well, palisade and gate, church dome, spades in a drift"""
    b = vgrad(0, 0, W, 560, "#8fb8dc", "#c4dcee", "#f2f4ee")
    b += glow(1190, 420, 420, "#fff6d8", .7) + circ(1190, 430, 34, "#fffbe8")
    b += ell(420, 120, 340, 40, "#ffffff", op(.35)) + ell(1000, 70, 260, 30, "#ffffff", op(.3))
    # the church dome far behind the palisade
    b += rect(748, 236, 110, 110, "#e4ebf2") + path("M748 236 C748 180 780 170 803 130 C826 170 858 180 858 236 Z", "#c4d2e0")
    b += ell(700, 262, 26, 22, "#b8c8d8") + ell(906, 262, 26, 22, "#b8c8d8")
    b += line(803, 130, 803, 96, "#c8a040", 4) + line(795, 106, 811, 106, "#c8a040", 4) + rect(790, 270, 26, 40, "#5a6a80", 13)
    # the tall palisade across the back, the heavy gate with its sentry box
    b += palisade(0, W, 520, h=190, col="#5a4a3c", seed=2)
    b += gate(800, 520, 0.85)
    # the snow yard and the trampled path from the gate to the viewer
    b += rect(0, 520, W, 380, "#eef3f8")
    b += rect(0, 520, W, 22, "#9ab4cc", 0, op(.6))
    b += path("M740 520 L860 520 L1120 900 L470 900 Z", "#cbd8e6")
    b += "".join(ell(x, y, 9, 4, "#a8bcd0", op(.7)) for x, y in ((820, 560), (880, 600), (800, 640), (930, 700), (860, 760), (980, 820)))
    # long blue shadows on the snow
    b += path("M560 672 L780 690 L700 730 L540 700 Z", "#6f8fb8", None, 0, op(.28))
    b += path("M1230 672 L1110 700 L830 760 L860 728 L1200 664 Z", "#6f8fb8", None, 0, op(.25))
    # the two barracks with drifted lower windows and chimney smoke
    b += h6_barrack(0, 560)
    b += h6_barrack(1230, 1600, roof_y=430)
    b += rect(330, 376, 28, 80, "#5a4a3c") + rect(326, 370, 36, 8, "#f4f8fc")
    b += ell(340, 340, 22, 16, "#ffffff", op(.5)) + ell(322, 304, 30, 20, "#ffffff", op(.42)) + ell(300, 262, 38, 24, "#ffffff", op(.32))
    b += rect(1436, 370, 28, 80, "#5a4a3c") + rect(1432, 364, 36, 8, "#f4f8fc")
    b += ell(1450, 340, 22, 16, "#ffffff", op(.5)) + ell(1470, 304, 30, 20, "#ffffff", op(.42)) + ell(1494, 262, 38, 24, "#ffffff", op(.32))
    b += h6_wave(-20, 580, 548, 18, 5, 700, "#f4f8fc") + h6_wave(-20, 580, 566, 8, 5, 700, "#c4d4e4", op(.5))
    b += h6_wave(1220, 1620, 548, 18, 5, 700, "#f4f8fc") + h6_wave(1220, 1620, 566, 8, 5, 700, "#c4d4e4", op(.5))
    # the well with its sweep, mid-right
    b += rect(1040, 640, 80, 46, "#8a7a64", 6) + ell(1080, 640, 40, 12, "#5a4a3a")
    b += rect(1036, 560, 10, 84, "#4a3a2c") + rect(1114, 560, 10, 84, "#4a3a2c") + rect(1030, 548, 100, 12, "#3a2c20", 4)
    b += path("M1024 548 L1080 520 L1136 548 Z", "#4a3a2c") + path("M1024 548 L1080 520 L1136 548 L1136 542 L1080 514 L1024 542 Z", "#f4f8fc")
    b += line(1082, 554, 1230, 478, "#3a2c20", 9) + line(1230, 478, 1236, 566, "#3a2c20", 3) + rect(1226, 566, 22, 22, "#6a5a48", 3)
    # two spades stuck upright in a drift
    b += line(262, 640, 262, 840, "#7a5a36", 10) + rect(236, 628, 52, 12, "#4e3620", 5) + rect(240, 820, 44, 30, "#9a9ca4", 6)
    b += line(430, 660, 430, 840, "#7a5a36", 10) + rect(404, 648, 52, 12, "#4e3620", 5) + rect(408, 830, 44, 30, "#9a9ca4", 6)
    # the foreground drift in waves
    b += h6_wave(-20, 1620, 800, 26, 6, 900, "#f4f8fc") + h6_wave(-20, 1620, 824, 12, 6, 900, "#bccbdb", op(.6))
    return b


def lavalliere_book():
    """close detail: a worn paperback open on a plank bed by a tallow candle, a rolled grey jacket and a tin mug beside it, dark timber wall, barred window in night"""
    b = vgrad(0, 0, W, 560, "#1e150f", "#2a1d15")
    b += "".join(rect(x, 0, 104, 560, "#2d2016" if (x // 120) % 2 else "#24190f") for x in range(0, W, 120))
    b += "".join(line(x, 0, x, 560, "#110a06", 4, op(.6)) for x in range(0, W, 120))
    b += glow(1310, 110, 300, "#4a6aa8", .25) + window_barred(1190, 36, 240, 150, night=True)
    # the rough boards of the bed
    b += rect(0, 548, W, 14, "#4a3020")
    b += vgrad(0, 562, W, 338, "#7a5030", "#3a2414")
    b += "".join(line(0, y, W, y + ((y * 7) % 9) - 4, "#24160c", 3, op(.55)) for y in (610, 668, 730, 800, 860))
    b += ell(260, 700, 26, 8, "#2a1a10", op(.5)) + ell(1000, 620, 32, 9, "#2a1a10", op(.45)) + ell(1480, 760, 36, 10, "#24160c", op(.5))
    b += glow(1180, 700, 720, "#ffb860", .14)
    # the rolled grey convict jacket, left
    b += ell(190, 840, 170, 14, "#000", op(.4))
    b += rect(40, 716, 300, 120, "#6e6861", 58) + ell(60, 776, 30, 58, "#5a544e") + ell(340, 776, 30, 58, "#8a847c")
    b += line(150, 730, 150, 830, "#4e4943", 4, op(.6)) + line(250, 730, 250, 830, "#4e4943", 4, op(.5))
    b += circ(200, 790, 5, "#2e2a26") + circ(230, 760, 5, "#2e2a26")
    # the tin mug, right of the book
    b += ell(1046, 876, 50, 12, "#000", op(.35))
    b += path("M1000 770 L1094 770 L1086 880 L1008 880 Z", "#8f969c") + path("M1094 796 q34 8 6 50", "none", "#8f969c", 9)
    b += ell(1047, 770, 47, 12, "#c8ced4") + ell(1047, 772, 40, 8, "#2a2a2a") + line(1020, 790, 1028, 860, "#e8e0d0", 4, op(.5))
    # the paperback: faded cover, torn corner, page block, dog-eared pages
    b += ell(720, 856, 230, 16, "#000", op(.4))
    b += rect(536, 694, 368, 166, "#6a3a2a", 6)
    b += path("M880 694 L904 694 L904 720 L890 712 L878 728 Z", "#e6dcc4")
    b += rect(904, 704, 12, 146, "#e8dcc0", 2)
    b += rect(552, 706, 168, 142, "#eadfc4", 2) + rect(724, 706, 168, 142, "#f0e6cf", 2) + rect(716, 706, 16, 142, "#000", 0, op(.25))
    b += path("M892 706 L866 706 L892 732 Z", "#d4c8aa") + path("M552 848 L578 848 L552 822 Z", "#d4c8aa")
    b += "".join(line(744, 730 + k * 16, 872 - (k % 3) * 18, 730 + k * 16, "#8a7a60", 2, op(.45)) for k in range(7))
    # the faint old engraving on the left page: an ornamental frame, a feather plume, hatching (no figures)
    b += '<g opacity=".7">'
    b += rect(566, 722, 140, 110, "none", 2, 'stroke="#6a5030" stroke-width="2" opacity=".45"')
    b += ell(640, 786, 62, 42, "none", 'stroke="#6a5030" stroke-width="2" opacity=".4"')
    b += path("M636 812 C618 770 640 738 664 726 C662 752 656 780 648 812 Z", "#6a5030", None, 0, op(.4))
    b += line(649, 812, 649, 722, "#6a5030", 2, op(.5))
    b += "".join(line(649, 740 + k * 10, 620 + k, 722 + k * 10, "#6a5030", 1.6, op(.45)) for k in range(5))
    b += "".join(line(649, 740 + k * 10, 680 - k, 722 + k * 10, "#6a5030", 1.6, op(.45)) for k in range(4))
    b += "".join(line(600 + k * 12, 830, 620 + k * 12, 800, "#6a5030", 1.5, op(.35)) for k in range(6))
    b += '</g>'
    # the tallow candle in its tin dish, at right
    b += ell(1290, 878, 38, 10, "#7a7e86") + ell(1290, 876, 30, 7, "#b8bcc4")
    b += tallow(1290, 880, 2.4)
    b += glow(720, 760, 300, "#ffc873", .3)
    return b


def night_palisade():
    """night view of the prison: palisade silhouette, gate with a sentry box, an amber lantern, stars and a crescent moon, a footpath to a lit barrack"""
    b = vgrad(0, 0, W, 660, "#040a1e", "#0c1a40", "#24386a")
    b += h6_stars(21, 240, 520)
    b += glow(1280, 180, 260, "#c8d8ff", .22)
    b += path("M1279.7 240 A60 60 0 1 1 1332.1 150.2 A52 52 0 1 0 1279.7 240 Z", "#eef0e0")
    # the faint northern glow at the horizon and the far steppe
    b += ell(820, 560, 900, 70, "#4fc8b8", op(.13)) + ell(520, 540, 520, 46, "#8a7ad8", op(.09))
    b += hill(600, "#14244a", 5, amp=8)
    # the palisade and the gate
    b += palisade(0, W, 640, h=260, col="#07060c", seed=2)
    b += gate(800, 640, 1.0)
    # the lantern on its pole, left of the gate
    b += rect(656, 500, 8, 140, "#07060c") + rect(644, 468, 32, 36, "#140e08", 4) + path("M640 468 L660 448 L680 468 Z", "#07060c")
    b += circ(660, 486, 9, "#ffb040") + glow(660, 486, 170, "#ffab3a", .6)
    # the blue snow yard, glints, and the single line of footprints
    b += vgrad(0, 640, W, 260, "#2a4a80", "#0e1a36")
    r = R(31)
    b += "".join(circ(r.uniform(0, W), r.uniform(650, 890), r.uniform(1, 2.5), "#c8d8f0", op(f"{r.uniform(.1, .35):.2f}")) for _ in range(60))
    for i in range(14):
        t = i / 13
        x, y = 240 + 960 * t, 880 - 150 * t + (7 if i % 2 else -7)
        b += ell(x, y, 10, 5, "#0a1430", op(.85))
    # the barrack at the right edge with its tallow-gold window
    b += path("M1240 584 L1440 500 L1620 584 Z", "#07060c") + path("M1240 584 L1440 500 L1620 584 L1620 576 L1440 492 L1240 576 Z", "#c8d8ee", None, 0, op(.35))
    b += rect(1250, 584, 380, 186, "#0a0810")
    b += ell(1480, 760, 220, 30, "#ffb040", op(.15))
    b += rect(1436, 620, 150, 110, "#3a2414", 4) + rect(1446, 630, 130, 90, "#ffc060")
    b += "".join(rect(x, 630, 6, 90, "#1a120c") for x in (1479, 1511, 1543)) + rect(1446, 674, 130, 6, "#1a120c")
    b += glow(1511, 675, 300, "#ffb040", .5)
    return b

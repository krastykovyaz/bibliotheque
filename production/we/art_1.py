#!/usr/bin/env python3
"""We, block 1 (records 1-6): the illustrations with people (the no-people ones are in art_1h.py, written from plan_1.json)."""
from we_common import *
from we_common import _city_layers, _bldgs

_HT = 900  # the picture height (the name H is taken by the Haiku module below)


# ---------------------------------------------------------------- helpers
def b1_sheet(x, y, w=190, h=120, rot=0, lines=6, col="#f6f4ec"):
    """a sheet of paper with grey text lines (no real text)."""
    b = rect(-w / 2, -h / 2, w, h, col, 3) + rect(-w / 2, -h / 2, w, h, "none", 3, 'stroke="#b8b4a6" stroke-width="2"')
    b += "".join(line(-w / 2 + 14, -h / 2 + 16 + k * (h - 28) / max(1, lines - 1), w / 2 - 14 - (k % 3) * 20, -h / 2 + 16 + k * (h - 28) / max(1, lines - 1), "#9a96a8", 3) for k in range(lines))
    return f'<g transform="translate({x} {y}) rotate({rot})">{b}</g>'


def b1_flat(x, y, w=200, d=34, skew=18, lines=4, col="#f6f4ec"):
    """a sheet lying on a table top (parallelogram); (x, y) = front-left corner."""
    b = path(f"M{x} {y} L{x+w} {y} L{x+w+skew} {y-d} L{x+skew} {y-d} Z", col) + path(f"M{x} {y} L{x+w} {y} L{x+w+skew} {y-d} L{x+skew} {y-d} Z", "none", "#b8b4a6", 1.5)
    b += "".join(line(x + 14 + skew * (k + 1) / (lines + 1), y - 6 - (d - 12) * (k + 1) / (lines + 1) + 6, x + w - 20 + skew * (k + 1) / (lines + 1), y - 6 - (d - 12) * (k + 1) / (lines + 1) + 6, "#9a96a8", 2) for k in range(lines))
    return b


def b1_light(x0, x1, y0, y1, n=3, o=.14, skew=240):
    """slanted shafts of sun across a room."""
    return "".join(path(f"M{x0+k*(x1-x0)/n:.0f} {y0} L{x0+(k+.5)*(x1-x0)/n:.0f} {y0} L{x0+(k+.5)*(x1-x0)/n-skew:.0f} {y1} L{x0+k*(x1-x0)/n-skew:.0f} {y1} Z", "#fff6d0", e=op(o)) for k in range(n))


def b1_aero(x, y, s=1.0, flip=1, inner=""):
    """the golden aero, side view, nose to the right; (x, y) = middle of the keel; `inner` (people, local coords, feet near y=-30) is seen through the canopy."""
    b = path("M-250 -50 L-390 -92 L-392 -70 L-290 -14 Z", "#c8922a") + path("M-390 -92 L-420 -140 L-380 -130 L-372 -90 Z", "#c8922a")
    b += path("M-250 -20 C-240 -110 -140 -150 20 -150 C150 -150 250 -110 270 -40 C250 0 150 18 20 18 C-120 18 -230 10 -250 -20 Z", "#e9b43a")
    cid = artlib._id()
    b += f'<clipPath id="{cid}"><path d="M-70 -142 C40 -186 190 -150 244 -58 L-70 -58 Z"/></clipPath>' + path("M-70 -142 C40 -186 190 -150 244 -58 L-70 -58 Z", "#f4ecd0")
    b += f'<g clip-path="url(#{cid})">' + inner + "</g>"
    b += path("M-70 -142 C40 -186 190 -150 244 -58 L-70 -58 Z", "#bfe0f6", e=op(.28)) + path("M-70 -142 C40 -186 190 -150 244 -58", "none", "#8a6a18", 6) + line(-70, -142, -70, -58, "#8a6a18", 6) + line(100, -172, 100, -58, "#8a6a18", 5)
    b += path("M-250 -20 C-240 -110 -140 -150 -70 -142 L-70 -58 L244 -58 C262 -50 268 -44 268 -40 C250 0 150 18 20 18 C-120 18 -230 10 -250 -20 Z", "#e9b43a")
    b += path("M-250 -20 C-240 -80 -180 -120 -110 -138 C-150 -100 -210 -60 -250 -20 Z", "#f6d070", e=op(.9)) + line(-70, -58, 244, -58, "#a87a18", 4)
    b += rect(-8, -190, 16, 44, "#8a6a18") + ell(0, -192, 270, 7, "#2a2a34", op(.35)) + ell(0, -192, 250, 4, "#ffffff", op(.5))
    b += path("M-120 14 L-150 52 M110 14 L140 52", "none", "#6e7884", 8) + line(-190, 54, -90, 54, "#6e7884", 8) + line(60, 54, 190, 54, "#6e7884", 8)
    return g(b, x, y, s, flip)


def b1_mirror(x, y, w, h):
    """ornate gilded mirror, (x, y) = top-left; returns (frame_below, frame_above, clip-id)."""
    cid = artlib._id()
    inner = f'<clipPath id="{cid}"><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="14"/></clipPath>'
    fr = rect(x - 34, y - 34, w + 68, h + 68, "#b8862a", 26) + rect(x - 22, y - 22, w + 44, h + 44, "#e8c050", 20) + rect(x - 10, y - 10, w + 20, h + 20, "#8a5a1a", 12)
    fr += "".join(circ(x - 28 + k * (w + 56) / 8, y - 28, 9, "#f6dc88") + circ(x - 28 + k * (w + 56) / 8, y + h + 28, 9, "#f6dc88") for k in range(9))
    return inner, fr, cid


def b1_bust(x, y, s=1.0):
    """a plaster bust of a snub-nosed poet on a pedestal; y = floor."""
    b = rect(-50, -90, 100, 90, "#8a5a3a", 4) + rect(-60, -100, 120, 14, "#a8703a", 3)
    b += path("M-46 -100 C-52 -150 -30 -170 0 -170 C30 -170 52 -150 46 -100 Z", "#ece4d2") + ell(0, -230, 38, 46, "#f2ecdc") + ell(0, -250, 40, 28, "#d8cfba")
    b += path("M-6 -228 L-12 -208 L4 -206", "none", "#bfb6a0", 3) + path("M-16 -240 q6 -6 12 0 M6 -240 q6 -6 12 0", "none", "#9a9080", 3) + path("M-12 -194 q12 7 24 0", "none", "#9a9080", 3)
    b += path("M-38 -240 C-40 -276 40 -276 38 -240 C20 -262 -20 -262 -38 -240 Z", "#cfc6b0")
    return g(b, x, y, s)


# ---------------------------------------------------------------- scenes with people
def gazette():
    """101: D-503 at his glass table, copying the State Gazette."""
    b = glass_room() + rect(0, 0, W, 640, "#fff4d0", 0, op(.07))
    b += d503(600, 806, 1.2, 1, "sit") + folding_chair(610, 806, 1.2, -1)
    b += glass_table(840, 816, 1.12)
    ty = 816 - 140 * 1.12
    b += b1_flat(700, ty - 2, 190, 40, 24, 5) + b1_flat(930, ty - 4, 150, 34, 20, 4) + rect(930, ty - 14, 70, 7, "#e9c24e", 3) + path(f"M740 {ty-22} l12 -46 l60 0 l12 46 Z", "#ffffff", e=op(0))
    return b


def avenue_four_abreast():
    """104: the Avenue, four abreast: D-503, O-90 and two numbers in front, the column behind."""
    b = avenue() + glow(800, 400, 360, "#ffffff", .5)
    b += crowd(800, 800, cols=4, rows=6, s=.78, gap=118, row_gap=40, shrink=.9, seed=4, pose="walk")
    b += number_man(520, 888, 1.2, 1, "walk", 11) + o90(680, 888, 1.3, 1, "walk")
    b += d503(860, 890, 1.28, 1, "walk")
    b += number_woman(1060, 888, 1.2, 1, "walk", 17) + number_man(1260, 880, 1.2, 1, "walk", 23)
    return b


def i330_laughs():
    """105: I-330 laughs at D-503 on the Avenue; O-90 beside him."""
    b = avenue() + glow(800, 400, 300, "#ffffff", .4)
    b += column(900, 640, n=5, s=.5, dx=70, seed=9, women=.4)
    b += o90(300, 890, 1.5, 1, "stand") + d503(680, 890, 1.5, 1, "stand")
    b += i330(1180, 890, 1.45, -1, "stand")
    # laughter curves
    b += "".join(path(f"M{1060-k*34} {400-k*10} q-20 {40+k*8} 0 {90+k*10}", "none", "#e0b030", 5 - k, op(.8 - k * .15)) for k in range(3))
    b += "".join(path(f"M{1020+k*20} {330-k*14} q26 -10 40 8", "none", "#a82030", 4, op(.6)) for k in range(2))
    return b


def b1_big_hand(x, y, s=1.0):
    """a big hairy hand, back of the hand towards us, fingers up; (x, y) = centre of the palm."""
    b = path("M-70 120 L-60 40 L60 40 L70 120 Z", UNIF) + ell(0, 10, 78, 70, SK) + "".join(rect(-72 + k * 38, -120 + abs(k - 1.5) * 18, 32, 140 - abs(k - 1.5) * 18, SK, 16) for k in range(4))
    b += path("M-70 30 C-120 0 -140 -30 -118 -60 C-100 -74 -84 -52 -66 -24 Z", SK) + "".join(circ(-72 + k * 38 + 16, -108 + abs(k - 1.5) * 18, 3, "#d9b090") for k in range(4))
    b += "".join(path(f"M{-50 + (k % 7) * 15} {-20 + (k // 7) * 26} l{(k % 3 - 1) * 3} -13", "none", "#2a1c14", 3.2) for k in range(28))
    b += "".join(path(f"M{-66 + k * 38} {-70 + abs(k - 1.5) * 14} l3 -10 M{-58 + k * 38} {-60 + abs(k - 1.5) * 14} l-2 -10", "none", "#2a1c14", 3) for k in range(4))
    return g(b, x, y, s)


def hairy_hands():
    """106: D-503 and I-330 on the Avenue; a magnified inset of his hairy hand; O-90 far behind."""
    b = sky("day") + _bldgs(480, 5, 50, 130, 60, 110, "#d4e6f4", 20) + pavement(560, "#e4f2fb", "#86aed2", grid=False) + glow(800, 380, 380, "#ffffff", .5)
    b += o90(1440, 890, 1.0, -1, "stand")
    b += d503(330, 1000, 2.2, 1, "point") + i330(1250, 1010, 1.95, -1, "stand")
    b += circ(800, 320, 232, "#f6f2e6") + circ(800, 320, 232, "none", 'stroke="#e9c24e" stroke-width="12"') + circ(800, 320, 246, "none", 'stroke="#17121a" stroke-width="3" opacity=".5"')
    b += f'<clipPath id="b1lens"><circle cx="800" cy="320" r="222"/></clipPath><g clip-path="url(#b1lens)">' + rect(560, 80, 480, 480, "#cfe0ee") + "".join(path(f"M800 320 L{800+math.cos(a)*300:.0f} {320+math.sin(a)*300:.0f}", "none", "#ffffff", 14, op(.5)) for a in [k * math.pi / 8 for k in range(16)]) + b1_big_hand(800, 340, 2.0) + "</g>"
    b += path("M560 520 L520 570 M1040 520 L1090 580", "none", "#e9c24e", 5, op(.7))
    return b


def writing_reader():
    """107: D-503 seen from behind at his glass table, writing the records; afternoon."""
    b = glass_room() + rect(0, 0, W, 640, "#ffb060", 0, op(.14))
    b += b1_light(250, 1150, 26, 640, 3, .1, 260)
    b += glass_table(900, 826, 1.25)
    ty = 826 - 140 * 1.25
    b += d503(640, 816, 1.3, -1, "sit", back=True) + folding_chair(628, 816, 1.3, 1)
    b += glass_table(900, 826, 1.25)
    b += b1_flat(760, ty - 2, 200, 44, 28, 6) + b1_flat(1010, ty - 4, 120, 30, 16, 3) + b1_flat(850, ty - 40, 150, 30, 14, 3, "#ece8da") + rect(1030, ty - 16, 40, 14, "#1c2a4a", 4)
    return b


def auditorium_112():
    """110: Auditorium 112: the phonolecturer on the stage, D-503 and neighbours seen from behind."""
    b = auditorium() + sunrays(1250, 0, .22) + sunrays(300, 0, .18)
    b += plapa(800, 826, .96)
    b += number_man(120, 930, 1.55, 1, "stand", 31, back=True) + number_woman(560, 930, 1.5, 1, "stand", 12, back=True)
    b += d503(340, 940, 1.45, 1, "stand", back=True) + number_man(1080, 930, 1.5, 1, "stand", 41, back=True) + number_woman(1310, 930, 1.5, 1, "stand", 5, back=True) + number_man(1540, 930, 1.55, 1, "stand", 8, back=True)
    return b


def black_dress_piano():
    """111: I-330 in the black ancient dress plays the red piano on the stage; D-503 and numbers watch."""
    b = auditorium() + sunrays(900, 0, .25)
    b += red_piano(1020, 872, 1.05)
    b += i330(770, 872, 1.3, 1, "sit", variant="black") + rect(700, 752, 120, 14, "#4a2a1c", 5) + rect(752, 766, 14, 106, "#4a2a1c")
    b += number_man(210, 930, 1.55, 1, "stand", 33, back=True) + d503(560, 940, 1.5, 1, "stand", back=True) + number_woman(1230, 930, 1.5, 1, "stand", 14, back=True) + number_man(1500, 930, 1.55, -1, "stand", 7, back=True)
    return b


def square_speaks():
    """113: from above: D-503's hand with a pen, a sheet with a square, pink tickets."""
    b = rect(0, 0, W, _HT, "#cfe0ee") + vgrad(0, 0, W, _HT, "#dfeaf4", "#9ab4d0")
    b += "".join(line(0, 80 + k * 120, W, 80 + k * 120, "#ffffff", 2, op(.4)) for k in range(8)) + "".join(line(100 + k * 200, 0, 100 + k * 200, _HT, "#ffffff", 2, op(.3)) for k in range(8))
    b += rect(180, 60, 1240, 780, "#e6f2fa", 18, op(.85)) + rect(180, 60, 1240, 780, "none", 18, 'stroke="#9ec0dc" stroke-width="6"')
    # the sheet with the square
    b += g(rect(-300, -350, 600, 700, "#f8f6ee", 5) + rect(-300, -350, 600, 700, "none", 5, 'stroke="#b8b4a6" stroke-width="3"'), 700, 450, 1.0)
    b += rect(520, 270, 360, 360, "none", 0, 'stroke="#2a2f78" stroke-width="8"') + "".join(path(f"M{x} {y} l{dx*34} 0 l0 {dy*34}", "none", "#d84a3a", 5) for x, y, dx, dy in ((520, 270, 1, 1), (880, 270, -1, 1), (520, 630, 1, -1), (880, 630, -1, -1)))
    b += "".join(line(480, 700 + k * 24, 560 + (k % 2) * 160 + 60, 700 + k * 24, "#9a96a8", 3) for k in range(4)) + "".join(line(480, 160 + k * 24, 700 - (k % 3) * 30, 160 + k * 24, "#9a96a8", 3) for k in range(3))
    # the pink tickets pile on the right
    b += pink_ticket(1190, 250, 1.5, -12) + pink_ticket(1230, 330, 1.5, 8, "O-90") + pink_ticket(1170, 420, 1.5, -4)
    b += rect(1090, 560, 150, 120, "#ef8fae", 6) + rect(1090, 560, 150, 120, "none", 6, 'stroke="#d9628a" stroke-width="3"') + "".join(line(1090, 572 + k * 22, 1240, 572 + k * 22, "#d9628a", 2) for k in range(5))
    # D-503's arm from the bottom left, hairy hand holding the pen
    b += path("M60 900 L330 700 L560 560", "none", UNIF, 88) + circ(580, 548, 46, SK) + "".join(path(f"M{552+i*13} {528+abs(i-2)*3} l{(i-2)*2} -26", "none", "#2a1c14", 3.5) for i in range(5))
    b += path("M580 548 L660 470", "none", "#1c2a4a", 12) + path("M660 470 L690 446", "none", "#e9c24e", 12)
    b += circ(150, 840, 36, BADGE) + circ(150, 840, 29, "none", 'stroke="#a07c1c" stroke-width="3"')
    # the top of his head, the shorn crop and ears, seen from above at the upper left
    b += ell(260, 160, 108, 76, SK) + ell(260, 150, 96, 62, "#3a2a20", op(.9)) + ell(150, 170, 16, 26, SK) + ell(370, 170, 16, 26, SK) + path("M180 130 Q260 90 340 130", "none", "#2a1c14", 6, op(.6))
    return b


def sex_bureau():
    """114: the Sex Bureau laboratory: the doctor draws blood from D-503; a stack of pink little books."""
    b = rect(0, 0, W, 660, "#e9f4fb") + vgrad(0, 0, W, 660, "#f2f9fd", "#dcebf5") + rect(0, 0, W, 26, "#9aa8b8")
    b += "".join(rect(x - 6, 0, 12, 660, "#aab6c4") for x in (0, 520, 1060, 1594)) + "".join(rect(x, 140, 340, 200, "#bfe0f6", 8, op(.6)) + rect(x, 140, 340, 200, "none", 8, 'stroke="#aab6c4" stroke-width="5"') for x in (90, 1160))
    b += path("M250 330 L400 150 L420 150 L270 330 Z", "#ffffff", e=op(.4))
    b += vgrad(0, 660, W, 240, "#dbeaf6", "#8aa8c6") + "".join(line(800 + (x - 800) * .4, 660, x, _HT, "#ffffff", 2, op(.35)) for x in range(-800, 2400, 220))
    # shelf of vials
    b += rect(560, 220, 520, 12, "#8e9aa8") + "".join(rect(580 + k * 48, 170, 24, 50, c, 6, op(.85)) + rect(584 + k * 48, 162, 16, 10, "#6e7884", 3) for k, c in enumerate(("#ef8fae", "#8ed0f0", "#ef8fae", "#f6d070", "#8ed0f0", "#ef8fae", "#f6d070", "#8ed0f0", "#ef8fae", "#8ed0f0")))
    # chart on the wall
    b += rect(620, 290, 400, 170, "#f8f6ee", 6) + path("M640 430 L700 380 L760 410 L840 330 L920 360 L1000 310", "none", "#d9628a", 5) + line(640, 440, 1000, 440, "#7e91ab", 3) + line(640, 300, 640, 440, "#7e91ab", 3)
    # glass bench with tubes and the pink books
    bx, by = 800, 780
    b += glass_table(bx, by + 40, 1.6)
    ty = by + 40 - 140 * 1.6
    b += rect(700, ty - 56, 22, 56, "#ef8fae", 5, op(.9)) + rect(740, ty - 66, 22, 66, "#8ed0f0", 5, op(.9)) + rect(780, ty - 50, 22, 50, "#f6d070", 5, op(.9))
    b += "".join(rect(960, ty - 20 - k * 16, 120, 16, "#ef8fae", 3) + rect(960, ty - 20 - k * 16, 120, 16, "none", 3, 'stroke="#d9628a" stroke-width="2"') for k in range(4))
    b += d503(440, 840, 1.35, 1, "sit") + folding_chair(452, 840, 1.35, -1)
    b += doctor(1150, 870, 1.42, -1, "point")
    return b


def aero_flight():
    """116: the golden aero over the glass city, the Green Wall far ahead; D-503 and I-330 inside."""
    b = sky("noon") + clouds_of(6, 5, 70, 300, "#ffffff", .55) + glow(1400, 120, 380, "#fff6cc", .6)
    b += path("M0 470 Q200 430 400 462 T800 452 T1200 444 T1600 458 L1600 600 L0 600 Z", "#3f7a48") + path("M0 520 Q300 490 600 516 T1200 504 T1600 516 L1600 600 L0 600 Z", "#4a8a50", e=op(.9)) + rect(0, 560, W, 40, "#2a6a46")
    b += _bldgs(740, 13, 120, 240, 60, 130, "#d4e6f4", 20) + pavement(740, "#e4f2fb", "#8fb4d6")
    inner = d503(150, -34, .40, 1, "sit") + i330(20, -34, .42, 1, "sit")
    b += b1_aero(790, 440, 1.75, 1, inner)
    b += wind(seed=3, n=16, col="#ffffff", o=.5, y0=150, y1=520)
    return b


def ancient_apartment():
    """117: the ancient apartment: I-330 shows D-503 the red piano room; he is aghast."""
    b = ancient_room()
    b += i330(980, 830, 1.2, -1, "point") + d503(520, 850, 1.2, 1, "stand")
    return b


def mirror_eyes():
    """118: before the ancient mirror: I-330's dark eyes, D-503 beside her."""
    b = rect(0, 0, W, 700, "#4a9a5a") + "".join(rect(x, 0, 18, 700, "#3a8248", 0, op(.6)) for x in range(20, W, 110)) + vgrad(0, 700, W, 200, "#c47a3a", "#8a4a22") + rect(0, 676, W, 24, "#6a3a1c")
    b += path("M0 0 L260 0 C220 200 270 320 230 700 L0 700 Z", "#ee7a22") + path("M0 0 L120 0 C100 200 140 320 100 700 L0 700 Z", "#c85a10", e=op(.5))
    b += path("M1340 0 L1600 0 L1600 700 L1380 700 C1340 500 1380 200 1340 0 Z", "#8a2a3a", e=op(.9))
    mx, my, mw, mh = 520, 70, 560, 600
    inner, fr, cid = b1_mirror(mx, my, mw, mh)
    b += fr + inner + rect(mx, my, mw, mh, "#dce8e4", 14) + vgrad(mx, my, mw, mh, "#cfe0dc", "#a8c0bc")
    b += f'<g clip-path="url(#{cid})">' + rect(mx, my, mw, mh, "#2a5a46", 0, op(.35)) + i330(mx + 330, my + mh + 420, 2.1, -1, "stand") + d503(mx + 130, my + mh + 340, 1.55, 1, "stand") + path(f"M{mx} {my} L{mx+200} {my} L{mx} {my+260} Z", "#ffffff", e=op(.3)) + "</g>"
    b += "".join(circ(mx - 28 + k * (mw + 56) / 8, my - 28, 9, "#f6dc88") for k in range(9))
    # the viewers' backs, dark, at the foot of the mirror
    b += i330(470, 1165, 1.3, 1, "stand", back=True) + d503(1110, 1185, 1.3, 1, "stand", back=True)
    return b


def yellow_dress():
    """119: I-330 in the short yellow dress and black hat by the poet's bust; D-503 sits stiff."""
    b = ancient_room()
    b += b1_bust(1000, 800, 1.1)
    b += i330(840, 850, 1.3, -1, "arm_up", variant="yellow") + d503(380, 770, 1.15, 1, "sit")
    return b


def old_woman_exit():
    """120: the old woman dozing in the sun at the glass door of the Ancient House; D-503 goes off."""
    b = ancient_house_scene("day") + rect(0, 0, W, _HT, "#ffb060", 0, op(.16)) + glow(1380, 200, 460, "#ffd49a", .5)
    b += old_woman(690, 850, 1.4, 1, "sit")
    b += d503(1180, 800, .95, 1, "walk")
    return b


try:
    import art_1h as H     # the Haiku module for the no-people scenes (written later from plan_1.json)
except ImportError:
    H = None


def _ph():
    return rect(0, 0, W, 900, "#6a9ad0")


def _h(name):
    return getattr(H, name) if H is not None and hasattr(H, name) else _ph


SCENES_1 = [
    ("1", 1, "101_state_gazette", gazette),
    ("1", 8, "102_integral_on_the_dock", _h("integral_dock")),
    ("2", 1, "103_spring_over_green_wall", _h("spring_green_wall")),
    ("2", 11, "104_avenue_four_abreast", avenue_four_abreast),
    ("2", 16, "105_i330_laughs", i330_laughs),
    ("2", 34, "106_hairy_hands", hairy_hands),
    ("3", 1, "107_writing_for_the_unknown_reader", writing_reader),
    ("3", 5, "108_table_of_hours", _h("table_of_hours_wall")),
    ("3", 8, "109_ancient_night_street", _h("ancient_night_street")),
    ("4", 1, "110_auditorium_112", auditorium_112),
    ("4", 9, "111_black_dress_piano", black_dress_piano),
    ("4", 16, "112_pink_ticket_blinds", _h("pink_ticket_blinds")),
    ("5", 1, "113_the_square_speaks", square_speaks),
    ("5", 6, "114_sex_bureau", sex_bureau),
    ("6", 1, "115_cube_square_festival_eve", _h("cube_square_eve")),
    ("6", 10, "116_aero_flight", aero_flight),
    ("6", 27, "117_ancient_apartment", ancient_apartment),
    ("6", 35, "118_mirror_eyes", mirror_eyes),
    ("6", 41, "119_yellow_dress", yellow_dress),
    ("6", 66, "120_old_woman_at_the_exit", old_woman_exit),
]

PART_ART_1 = {"1": "101_state_gazette", "2": "104_avenue_four_abreast", "3": "108_table_of_hours", "4": "110_auditorium_112", "5": "113_the_square_speaks", "6": "117_ancient_apartment"}

FIGURES_1 = [
    {"part": "1", "after": 9, "art": "102_integral_on_the_dock", "caption": "The INTEGRAL on its dock", "caption_ru": "ИНТЕГРАЛ на стапеле"},
    {"part": "2", "after": 21, "art": "105_i330_laughs", "caption": "I-330 laughs on the Avenue", "caption_ru": "I-330 смеётся на проспекте"},
    {"part": "3", "after": 7, "art": "108_table_of_hours", "caption": "The Table of Hours", "caption_ru": "Часовая Скрижаль"},
    {"part": "4", "after": 11, "art": "111_black_dress_piano", "caption": "I-330 at the ancient piano", "caption_ru": "I-330 за древним роялем"},
    {"part": "5", "after": 8, "art": "114_sex_bureau", "caption": "The Sex Bureau", "caption_ru": "Сексуальное Бюро"},
    {"part": "6", "after": 32, "art": "117_ancient_apartment", "caption": "In the Ancient House", "caption_ru": "В Древнем Доме"},
    {"part": "6", "after": 45, "art": "119_yellow_dress", "caption": "The yellow dress", "caption_ru": "Жёлтое платье"},
]

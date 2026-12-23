#!/usr/bin/env python3
"""Tolstoy, "Youth", chapters 16-30: one flat scene each, in the style of production/childhood. Run from the book folder: python3 art_src/b.py"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "childhood", "art_src"))
sys.path.insert(0, os.path.join(HERE, "..", "..", "poor-folk"))
os.chdir(os.path.join(HERE, ".."))
from ep4 import *  # noqa: E402,F401,F403  (R, rect, circ, halo, cand, holder, wall, pane, human, bust, table_cloth, birch ...)

# ---------------------------------------------------------------- the recurring people
UNI, GILT = "#24365e", "#d9b45a"
NH, VH, DH = "#a8784a", "#3a2618", "#c08048"      # Nikolenka, Volodya, Dmitri


def trim(H, sh=0):
    """student coat: red-less blue collar and two rows of gilt buttons, in figure coordinates"""
    g = f'<path d="M-9 {-H*.87} L0 {-H*.8} L9 {-H*.87}" stroke="{GILT}" stroke-width="3" fill="none"/>'
    return g + "".join(circ(x, -H * k, 2.8, GILT) for k in (.74, .66, .58) for x in (-7, 7))


def place(x, y, s, turn, inner): return f'<g transform="translate({x} {y}) scale({s*(-1 if turn else 1)} {s})">{inner}</g>'


def nik(x, y, s=1.4, arms=None, turn=0, col=UNI, hair=NH):
    b = human(x, y, s, "man", col, hair=hair, arms=arms, turn=turn, trou="#232a40")
    return b + (place(x, y, s, turn, trim(168)) if col == UNI else "")


def vol(x, y, s=1.48, **kw): return nik(x, y, s, hair=VH, **kw)


def dmitri(x, y, s=1.62, arms=None, turn=0, col=UNI): return nik(x, y, s, arms=arms, turn=turn, col=col, hair=DH)


def whisk(cy, col): return f'<path d="M-10 {cy+7} Q0 {cy+1} 10 {cy+7} Q0 {cy+6} -10 {cy+7}Z" fill="{col}" stroke="{col}" stroke-width="3" stroke-linejoin="round"/>'
def bald(cy, col): return circ(0, cy, 17, SKIN) + f'<path d="M-17 {cy+2} q-4 -12 5 -13 q-4 8 -1 13Z M17 {cy+2} q4 -12 -5 -13 q4 8 1 13Z" fill="{col}" stroke="{col}" stroke-width="3"/>'


# ---------------------------------------------------------------- seated people, side view
def sit(x, fy, s=1.4, col=UNI, hair=NH, d=1, lady=False, arm=None, uni=False, cap=None, moust=None, isbald=False, girth=1.0, scarf=None, braid=False, legs=True):
    """(x, fy) = hips' x and floor under the feet; faces right when d=1; seat is 62*s above the floor; arm = (x, y) of the hand"""
    g = ""
    if lady:
        g += f'<path d="M-18 -66 Q10 -76 46 -64 Q62 -54 66 0 H-24 Q-30 -40 -18 -66Z" fill="{col}"/>'
    elif legs:
        tc = "#232a40" if col == UNI else "#2e2a2e"
        g += f'<path d="M-4 -64 H44 V-4" stroke="{tc}" stroke-width="17" fill="none" stroke-linejoin="round" stroke-linecap="round"/>' + rect(36, -7, 22, 7, "#14100e")
    w = 20 * girth
    g += f'<path d="M{-w} -60 L{-w+3} -126 Q0 -140 {w-3} -126 L{w} -60Z" fill="{col}"/>' + rect(-5, -146, 10, 12, SKIN) + circ(0, -159, 17, SKIN)
    if braid: g += f'<path d="M-12 -156 Q-30 -130 -24 -84" stroke="{hair}" stroke-width="12" fill="none" stroke-linecap="round"/>'
    if isbald: g += bald(-159, hair)
    else: g += f'<path d="M-18 -156 Q-22 -180 0 -178 Q20 -178 18 -162 Q4 -170 -4 -163 Q-8 -150 -18 -156Z" fill="{hair}"/>'
    if lady and not scarf: g += circ(-15, -172, 9, hair)
    if scarf: g += f'<path d="M-19 -160 Q-20 -184 0 -183 Q20 -182 19 -166 Q4 -176 -8 -168 Q-10 -150 -19 -158Z" fill="{scarf}"/>'
    if moust: g += f'<path d="M7 -152 q5 -4 11 1 q-5 0 -11 -1Z" fill="{moust}" stroke="{moust}" stroke-width="3" stroke-linejoin="round"/>'
    if uni: g += "".join(circ(9, y, 2.8, GILT) for y in (-118, -104, -90, -76)) + f'<path d="M-4 -140 L8 -130" stroke="{GILT}" stroke-width="3"/>'
    hx, hy = arm or (32, -74)
    g += f'<path d="M0 -122 Q{hx*.25} -84 {hx} {hy}" stroke="{col}" stroke-width="13" fill="none" stroke-linecap="round"/><path d="M0 -122 Q{hx*.25} -84 {hx} {hy}" stroke="#00000030" stroke-width="3" fill="none"/>' + circ(hx + 3, hy, 6.5, SKIN)
    return f'<g transform="translate({x} {fy}) scale({s*d} {s})">{g}</g>'


def chair(x, fy, s=1.4, d=1, col="#5a3a2c", seat="#8a4a44"):
    g = rect(-30, -62, 62, 12, seat) + rect(-32, -138, 10, 138, col) + rect(22, -52, 9, 52, col) + rect(-34, -144, 16, 30, col, 'rx="6"')
    return f'<g transform="translate({x} {fy}) scale({s*d} {s})">{g}</g>'


def sofa(x, fy, w, s=1.4, col="#7a3e3a", leg="#3a2420"):
    h = 62 * s
    return (rect(x, fy - h - 90, w, 90, col, 'rx="26"') + rect(x - 24, fy - h - 40, 40, h + 10, col, 'rx="14"') + rect(x + w - 16, fy - h - 40, 40, h + 10, col, 'rx="14"')
            + rect(x, fy - h - 4, w, 34, col, 'rx="10"') + rect(x, fy - h - 4, w, 7, "#ffffff30") + rect(x, fy - 18, 14, 18, leg) + rect(x + w - 14, fy - 18, 14, 18, leg))


def small_table(x, fy, w=220, h=110, cloth=PAPER):
    return rect(x - 8, fy - h, 16, h, "#3a2420") + rect(x - w * .25, fy - 8, w * .5, 8, "#3a2420") + rect(x - w / 2, fy - h - 8, w, 18, "#fff7e6") + rect(x - w / 2 + 6, fy - h + 8, w - 12, 34, cloth)


def frame(x, y, w, h, c="#5a7a6a"): return rect(x, y, w, h, "#c9a050") + rect(x + 12, y + 12, w - 24, h - 24, c)


def door(x, y, w, fy, dark="#1a1210"): return rect(x - 14, y - 14, w + 28, fy - y + 14, "#5a3a2c") + rect(x, y, w, fy - y, dark)


def piano(x, fy, s=1.0, col="#c89a3a"):
    """yellow English grand, keyboard at the left end; (x, fy) = left edge, floor"""
    g = f'<path d="M0 -190 H250 Q330 -196 370 -160 Q410 -130 420 -190 V-190 V-112 H0Z" fill="{col}"/>'
    g += f'<path d="M0 -196 H260 Q340 -200 424 -190" stroke="#8a6420" stroke-width="10" fill="none"/>'
    g += rect(-58, -142, 70, 12, "#fff6e2") + rect(-58, -130, 70, 14, col) + "".join(rect(-54 + i * 11, -144, 5, 6, "#1a1410") for i in range(6))
    g += "".join(rect(px, -112, 16, 112, "#8a6420") for px in (10, 250, 396)) + f'<path d="M40 -196 L90 -262 L150 -250 L120 -196Z" fill="{PAPER}"/>'
    return f'<g transform="translate({x} {fy}) scale({s})">{g}</g>'


def garden_view(x, y, w, h):
    s = rect(x, y, w, h, "#bcd8e6") + f'<path d="M{x} {y+h*.7} Q{x+w*.3} {y+h*.55} {x+w*.6} {y+h*.7} T{x+w} {y+h*.66} V{y+h} H{x}Z" fill="#7a9a4a"/>'
    s += "".join(circ(x + w * px, y + h * py, w * r, c) for px, py, r, c in ((.22, .5, .17, "#5c7048"), (.74, .42, .2, "#6a8a52"), (.55, .58, .12, "#5c7048")))
    s += f'<path d="M{x+w*.35} {y+h} Q{x+w*.5} {y+h*.82} {x+w*.46} {y+h*.7}" stroke="#d8a868" stroke-width="{w*.09}" fill="none"/>'
    s += rect(x, y, w, h, "none", 'stroke="#f4eee0" stroke-width="14"') + rect(x + w / 2 - 4, y, 8, h, "#f4eee0") + rect(x - 16, y + h, w + 32, 16, "#8a6a48")
    return s


# ---------------------------------------------------------------- 16  the quarrel
def a16():
    d, b = wall("#4a2a30", "#6a3a36", 660, "#4a2e22", wains="#3a2224")
    b += parquet(660, "#6a4428", "#553620") + frame(180, 140, 220, 170, "#4a5a5a") + frame(1220, 140, 220, 170, "#6a5a3a") + chandelier(800, 40, 280)
    b += door(690, 250, 220, 660, "#d8a860") + halo(800, 420, 200, .3)
    # the table with the red-moustached diner and his tall dark companion
    b += chair(1160, 830, 1.9, -1) + chair(1430, 830, 1.9, -1)
    b += sit(1420, 830, 1.95, "#2a2a32", "#181210", d=-1, arm=(40, -92))
    b += sit(1150, 830, 1.9, "#5a4a3a", "#a8502a", d=-1, moust="#d0602a", girth=1.45, arm=(52, -150))
    b += table_cloth(800, 1110, 668, 140) + tableware([1040], 670) + goblets([1090, 960], 668) + cand(850, 662, 80, 1.1) + halo(850, 560, 170, .3)
    # Nikolenka lighting a cigarette at their candle
    b += nik(610, 860, 2.0, arms=((-24, -132, -30, -84), (24, -132, 92, -116)))
    b += f'<path d="M800 622 L848 566" stroke="#fff6e2" stroke-width="7" stroke-linecap="round"/><path d="M850 540 q-14 -30 6 -50 q16 -22 0 -46" stroke="#e8e0d8" stroke-width="6" fill="none" opacity=".45"/>'
    return svg(b, d)


# ---------------------------------------------------------------- 17  getting ready for the visits
def a17():
    d, b = wall("#d8c098", "#e8d4ac", 660, "#8a6040", wains="#b08a62")
    b += parquet(660, "#96683e", "#7c5434") + pane(1120, 100, 300, 400, "#cfe4ee", "#6a4a38", curtain="#9a4a40")
    # a standing mirror and a chest of drawers
    b += rect(190, 200, 210, 500, "#6a4430", 'rx="100"') + rect(206, 216, 178, 468, "#bcd0d8", 'rx="88"') + f'<path d="M230 420 L330 270" stroke="#fff" stroke-width="14" opacity=".45"/>' + rect(200, 700, 20, 60, "#4a2e22") + rect(370, 700, 20, 60, "#4a2e22")
    b += nik(520, 850, 1.95, turn=1, arms=((-24, -132, -32, -86), (24, -132, 2, -130)))
    # old Grap with the silver snuff box, following him
    b += human(800, 850, 1.85, "man", "#4a4a40", hair="#b8b0a0", turn=1, trou="#33302c", arms=((-24, -130, -30, -84), (24, -130, 54, -108)))
    b += rect(674, 646, 46, 28, "#d8dce0", 'rx="5" stroke="#8a8e94" stroke-width="3"')
    # Ilenka at the window with the three-cornered hat
    b += chair(1300, 830, 1.7, -1) + sit(1290, 830, 1.65, "#3a5a5a", "#4a3020", d=-1, arm=(42, -82))
    b += f'<path d="M1160 690 Q1215 622 1270 690 Q1215 672 1160 690Z" fill="#14121a"/>' + circ(1215, 668, 7, GILT)
    return svg(b, d)


# ---------------------------------------------------------------- 18  Sonechka Valakhina
def a18():
    d, b = wall("#4a4a44", "#63605a", 660, "#4a3628", wains="#44423c")
    b += parquet(660, "#5a3e2a", "#48301f") + pane(160, 130, 230, 340, "#b8c4bc", "#3a2e26", curtain="#3e4a3a") + frame(690, 130, 180, 150, "#5a5a6a")
    b += door(1240, 200, 220, 690) + human(1350, 830, 1.8, "old", "#24222a", turn=1)
    b += chair(540, 830, 1.9, 1, seat="#5a6a4a") + chair(900, 830, 1.9, -1, seat="#5a6a4a")
    b += sit(540, 830, 1.9, UNI, NH, uni=True, arm=(30, -72))
    b += sit(900, 830, 1.65, "#d8b0b8", "#8a5a30", d=-1, lady=True, arm=(44, -100))
    b += small_table(1100, 830, 150, 130, "#c8bca0") + holder(1100, 690, 70) + halo(1100, 600, 240, .22) + halo(720, 520, 340, .12)
    return svg(b, d)


# ---------------------------------------------------------------- 19  the Kornakovs
def a19():
    d, b = wall("#8aa0a0", "#a8bab4", 660, "#8a6040", wains="#e4d8bc")
    b += parquet(660, "#946840", "#7a5434") + pane(90, 90, 240, 420, "#cfe0e8", "#e8dcc0", curtain="#a8503c") + frame(520, 130, 200, 160, "#7a5a4a") + frame(770, 150, 130, 130, "#4a6a5a")
    b += door(1270, 210, 220, 690, "#3a2a22")
    b += sofa(110, 800, 500, 1.6, "#6a5a7a")
    b += sit(220, 800, 1.6, "#e8d8a8", "#4a2e1a", lady=True, arm=(34, -82)) + sit(420, 800, 1.6, "#a8c0d8", "#6a4020", lady=True, arm=(34, -82))
    # the small dry princess lifts her hand to his lips
    b += place(810, 850, 1.85, 0, '<g transform="rotate(14 0 -60)">' + human(0, 0, 1, "man", UNI, hair=NH, trou="#232a40", arms=((-24, -132, -34, -88), (24, -132, 30, -80))) + trim(168) + '</g>')
    b += human(980, 840, 1.55, "lady", "#5a2e48", hair="#4a3a34", turn=1, arms=((-22, -122, -30, -70), (22, -122, 70, -168)))
    # prince Mikhailo, stout and unshaven, in the doorway
    b += place(1380, 800, 1.75, 1, human(0, 0, 1, "man", "#6a5a44", hair="#8a7a6a") + f'<ellipse cx="0" cy="-106" rx="30" ry="38" fill="#6a5a44"/>' + f'<path d="M-12 -156 Q0 -140 12 -156 Q10 -146 0 -144 Q-10 -146 -12 -156Z" fill="#00000035"/>')
    return svg(b, d)


# ---------------------------------------------------------------- 20  the Ivins
def a20():
    d, b = wall("#5a4a68", "#7a6480", 660, "#6a4a34", wains="#4a3a56")
    b += parquet(660, "#7a5034", "#623e28") + pane(110, 80, 260, 460, "#c8d0dc", "#c9a050", curtain="#3a2a48") + frame(600, 110, 320, 230, "#4a6a7a") + chandelier(460, 40, 220)
    b += door(1250, 160, 230, 690, "#2a1c22")
    b += sofa(420, 810, 480, 1.7, "#3e6a5a")
    # Madame Ivina weeping into her handkerchief; Nikolenka stiff on his chair
    b += sit(590, 810, 1.75, "#ded8e4", "#3a2a20", lady=True, arm=(24, -148))
    b += f'<path d="M610 530 l44 -6 l-4 40 l-18 16 l-14 -24Z" fill="#fff"/>'
    b += chair(1060, 830, 1.8, -1, col="#c9a050") + sit(1060, 830, 1.8, UNI, NH, d=-1, uni=True, arm=(30, -70))
    # old Ivin in a white waistcoat tail-coat with three stars, not looking
    b += human(1360, 820, 1.9, "man", "#e8e4d8", hair="#b8b0a4", trou="#22222a", arms=((-24, -135, -28, -86), (24, -135, 28, -86)))
    for x, y in ((1338, 610), (1382, 610), (1360, 638)):
        b += f'<path d="M{x} {y-12} l4 8 l9 1 l-7 6 l2 9 l-8 -5 l-8 5 l2 -9 l-7 -6 l9 -1Z" fill="#c08a20"/>'
    return svg(b, d)


# ---------------------------------------------------------------- 21  prince Ivan Ivanych
def a21():
    d, b = wall("#3a5a4a", "#56745c", 660, "#6a4428", wains="#2e483a")
    b += parquet(660, "#7a5030", "#62401f") + frame(240, 90, 170, 220, "#6a4a3a") + frame(690, 80, 220, 170, "#4a5a7a") + frame(1190, 90, 170, 220, "#5a3a3a") + chandelier(540, 40, 220) + chandelier(1070, 40, 220)
    # guests watching the heir
    for x, k, c, h in ((150, "lady", "#8a5a7a", "#3a2a1a"), (290, "man", "#3a3a48", "#2a1c14"), (430, "lady", "#b08a5a", "#6a4a30"), (1320, "man", "#4a3a34", "#b8b0a0"), (1460, "lady", "#5a6a8a", "#4a3020")):
        b += human(x, 720, 1.45, k, c, hair=h, turn=x > 800)
    b += sofa(850, 820, 340, 1.8, "#8a3a34", "#c9a050")
    b += sit(1040, 820, 1.85, "#4a4a5a", "#e0d8cc", d=-1, moust="#d8d0c4", arm=(58, -106))
    b += nik(700, 850, 2.0, arms=((-24, -132, -32, -86), (24, -132, 46, -106)))
    return svg(b, d)


# ---------------------------------------------------------------- 22  the phaeton to Kuntsevo
def a22():
    r = R(2201); d, b = sky("#7a90b0", "#f0cc90")
    b += circ(1420, 330, 100, "#ffe2a8", .35) + circ(1420, 330, 54, "#fff0c4")
    b += "".join(f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="#565c7c" opacity=".9"/>' for x, y, rx, ry in ((200, 90, 340, 80), (520, 140, 250, 70), (800, 80, 300, 60), (380, 200, 200, 40)))
    b += f'<path d="M0 560 Q400 480 800 530 T1600 500 V900 H0Z" fill="#6a8050"/>'
    for x, y, rr, c in ((1100, 470, 80, "#4d6440"), (1200, 440, 100, "#42583a"), (1310, 480, 70, "#4d6440"), (1500, 450, 110, "#42583a"), (120, 480, 90, "#4d6440")):
        b += rect(x - 9, y, 18, 90, "#3a2a22") + circ(x, y, rr, c)
    for x, c in ((820, "#a8503c"), (930, "#5a7a5a"), (1370, "#c8803c")):
        b += rect(x, 500, 90, 60, "#e8dcc0") + f'<path d="M{x-14} 504 L{x+45} 456 L{x+104} 504Z" fill="{c}"/>' + rect(x + 36, 522, 18, 38, "#4a3226")
    b += birch(1480, 690, 270, 110, .8, 4) + f'<path d="M0 680 Q600 640 1600 670 V900 H0Z" fill="#b08a5c"/><path d="M0 790 Q700 760 1600 780" stroke="#8a6a44" stroke-width="10" fill="none"/><path d="M0 860 Q700 830 1600 850" stroke="#8a6a44" stroke-width="10" fill="none"/>'
    # horse, trotting right
    hc = "#5a3424"
    b += "".join(f'<path d="M{a} 650 L{m} 710 L{e} 772" stroke="{hc}" stroke-width="20" fill="none" stroke-linejoin="round" stroke-linecap="round"/>' for a, m, e in ((900, 870, 880), (950, 966, 935), (1070, 1112, 1096), (1110, 1128, 1150)))
    b += f'<ellipse cx="1005" cy="630" rx="135" ry="60" fill="{hc}"/><path d="M1070 600 L1150 480 L1200 500 L1135 650Z" fill="{hc}"/><path d="M1150 476 L1205 476 L1262 540 L1232 560 L1185 530Z" fill="{hc}"/><path d="M1160 480 l4 -30 l18 24Z" fill="{hc}"/>'
    b += f'<path d="M1150 484 Q1100 530 1072 602" stroke="#2a1810" stroke-width="16" fill="none"/><path d="M874 610 q-50 20 -46 100" stroke="#2a1810" stroke-width="20" fill="none" stroke-linecap="round"/><circle cx="1198" cy="498" r="4" fill="#14100e"/>'
    # the two friends in the open carriage
    b += f'<path d="M330 600 Q250 560 260 470 Q330 470 350 560Z" fill="#1f2433"/>'
    b += sit(400, 730, 1.65, UNI, DH, uni=True, arm=(40, -82)) + sit(560, 728, 1.5, UNI, NH, uni=True, arm=(44, -92))
    b += f'<path d="M300 590 Q300 680 390 690 H660 Q690 640 730 610 L750 628 Q710 660 690 710 H340 Q290 690 280 590Z" fill="#24303e"/>'
    b += f'<path d="M330 622 Q500 606 700 628 L680 712 H350 Q326 680 330 622Z" fill="#24303e"/><path d="M344 636 Q500 622 684 642" stroke="#c9a050" stroke-width="5" fill="none"/>'
    b += f'<path d="M730 620 L900 640" stroke="#2a1d1a" stroke-width="9"/><path d="M630 605 Q900 570 1185 530" stroke="#2a1d1a" stroke-width="4" fill="none"/>'
    for x, rr in ((390, 74), (660, 62)):
        y = 788 - rr
        b += circ(x, y, rr, "#241a18") + circ(x, y, rr - 12, "#b08a5c") + "".join(f'<path d="M{x} {y} L{x+(rr-8)*math.cos(i*math.pi/4):.0f} {y+(rr-8)*math.sin(i*math.pi/4):.0f}" stroke="#241a18" stroke-width="7"/>' for i in range(8)) + circ(x, y, 12, "#241a18")
    b += "".join(f'<path d="M{r.randint(40,700)} {r.randint(220,420)} l-6 20" stroke="#dce6f4" stroke-width="3" opacity=".7"/>' for _ in range(14))
    return svg(b, d)


# ---------------------------------------------------------------- the Nekhlyudov veranda
def veranda(sky1, sky2, rain=0, seed=1):
    r = R(seed); d, b = sky(sky1, sky2)
    for x, y, rr, c in ((120, 420, 150, "#4d6a3c"), (430, 460, 120, "#5c7048"), (800, 420, 160, "#45603a"), (1180, 450, 130, "#5c7048"), (1500, 410, 170, "#4d6a3c")):
        b += rect(x - 14, y, 28, 220, "#3a2a22") + circ(x, y, rr, c)
    b += rect(0, 540, 1600, 120, "#6a8450") + f'<path d="M0 600 Q500 560 1000 600 T1600 590" stroke="#c8a878" stroke-width="30" fill="none"/>'
    if rain:
        b += "".join(f'<path d="M{r.randint(0,1600)} {r.randint(80,560)} l-7 {r.randint(24,50)}" stroke="#e4ecf8" stroke-width="3" opacity=".55"/>' for _ in range(rain))
        b += "".join(f'<ellipse cx="{r.randint(60,1540)}" cy="{r.randint(590,610)}" rx="16" ry="5" fill="#7a5a40" opacity=".7"/>' for _ in range(18))
    b += rect(0, 660, 1600, 240, "#a8805a") + "".join(f'<line x1="0" y1="{y}" x2="1600" y2="{y}" stroke="#8a6444" stroke-width="4"/>' for y in (710, 770, 840))
    b += "".join(rect(x, 580, 14, 90, "#e8e0cc") for x in range(40, 1600, 70)) + rect(0, 566, 1600, 18, "#f4eee0") + rect(0, 660, 1600, 14, "#e8e0cc")
    b += "".join(rect(x, 0, 40, 670, "#f4eee0") + rect(x - 10, 650, 60, 26, "#d8d0bc") for x in (20, 1540))
    b += rect(0, 0, 1600, 70, "#7a4a3a") + "".join(f'<path d="M{x} 70 q40 44 80 0Z" fill="#7a4a3a"/>' for x in range(0, 1600, 80))
    return d, b


def lapdog(x, y, s=1.0):
    return f'<g transform="translate({x} {y}) scale({s})"><ellipse cx="0" cy="0" rx="30" ry="19" fill="#f4eee4"/><circle cx="28" cy="-14" r="15" fill="#f4eee4"/><path d="M22 -26 q-12 6 -8 24 q10 -6 12 -20Z" fill="#c89a6a"/><circle cx="34" cy="-16" r="3" fill="#1a1410"/><circle cx="43" cy="-10" r="4" fill="#1a1410"/><path d="M-28 -6 q-20 -14 -8 -28" stroke="#f4eee4" stroke-width="10" fill="none" stroke-linecap="round"/><path d="M-16 12 v16 M14 12 v16" stroke="#e4dccc" stroke-width="8" stroke-linecap="round"/></g>'


def book(x, y, w=44, c="#8a3a34"): return f'<path d="M{x-w} {y-12} Q{x-w/2} {y-22} {x} {y-8} Q{x+w/2} {y-22} {x+w} {y-12} V{y+14} Q{x+w/2} {y+4} {x} {y+18} Q{x-w/2} {y+4} {x-w} {y+14}Z" fill="{PAPER}" stroke="{c}" stroke-width="6"/>'


# 23  the Nekhlyudovs
def a23():
    d, b = veranda("#8aa8c0", "#e8d4a8", 0, 23)
    # Dmitri presents his friend
    b += nik(430, 850, 1.75, arms=((-24, -132, -32, -88), (24, -132, 40, -92))) + dmitri(230, 840, 1.95, arms=((-24, -132, -30, -86), (24, -132, 62, -112)))
    # princess Marya Ivanovna, tall, with half-grey curls under a cap
    b += human(760, 850, 2.0, "old", "#4a4a6a", turn=1) + '<path d="M733 540 q-8 14 2 24 M787 540 q8 14 -2 24" stroke="#a8a0a4" stroke-width="8" fill="none" stroke-linecap="round"/>'
    # short fair Sofya Ivanovna
    b += human(970, 845, 1.6, "lady", "#8a9a6a", hair="#e0c078", turn=1, arms=((-22, -122, -28, -76), (22, -122, 30, -100)))
    b += chair(1170, 830, 1.65, -1) + sit(1170, 830, 1.65, "#d8b0a0", "#d0a860", d=-1, lady=True, braid=True, arm=(46, -86)) + book(1096, 690, 36)
    # Lyubov Sergeevna behind with the lapdog
    b += human(1410, 840, 1.6, "lady", "#7a5a4a", hair="#b89060", turn=1, arms=((-22, -122, 6, -96), (22, -122, 34, -98))) + lapdog(1372, 678, 1.15)
    return svg(b, d)


# 24  love: aunt Sofya Ivanovna, whose love shows in every movement
def a24():
    d, b = veranda("#5a6a90", "#e8b078", 0, 24)
    b += small_table(820, 850, 280, 150, "#d8c8a8") + cand(900, 692, 80, 1.1) + halo(900, 590, 340, .25)
    b += f'<path d="M700 690 q50 -30 110 -6 q-20 24 -60 16Z" fill="#c8506a"/><circle cx="770" cy="668" r="15" fill="#d9b45a"/>'
    b += chair(520, 850, 1.9, 1) + sit(520, 850, 1.9, "#8a9a6a", "#e0c078", lady=True, girth=1.25, arm=(64, -112))
    b += f'<path d="M620 620 q60 -10 90 40 q-30 44 -80 20 q-20 -30 -10 -60Z" fill="#f4eee4"/><path d="M662 626 l34 -40" stroke="#c9c6c0" stroke-width="4"/>'
    b += dmitri(1140, 860, 2.0, turn=1, arms=((-24, -132, -30, -86), (24, -132, 40, -96)))
    b += nik(1390, 860, 1.8, turn=1, arms=((-24, -132, -28, -88), (24, -132, 30, -90)))
    b += lapdog(230, 830, 1.4)
    return svg(b, d)


# 25  Varenka reads aloud while it rains
def a25():
    d, b = veranda("#7a8a9a", "#b8c0bc", 260, 25)
    b += chair(230, 840, 1.75, 1) + sit(230, 840, 1.75, "#4a4a6a", "#3a3034", lady=True, scarf="#efe8d8", arm=(48, -92))
    b += chair(480, 850, 1.7, 1) + sit(480, 850, 1.7, "#8a9a6a", "#e0c078", lady=True, girth=1.2, arm=(46, -96)) + f'<path d="M545 690 q50 -10 66 30 q-30 26 -66 6Z" fill="#f4eee4"/>'
    b += chair(900, 850, 1.85, 1) + sit(900, 850, 1.85, "#e4b8a8", "#d0a860", lady=True, braid=True, girth=1.15, arm=(56, -108)) + book(1012, 642, 48)
    b += chair(1300, 850, 1.85, -1) + sit(1300, 850, 1.85, UNI, NH, d=-1, uni=True, arm=(34, -76))
    return svg(b, d)


# 26  the little bridge at the bottom of the garden
def a26():
    d, b = sky("#8aa0b8", "#f4cc98")
    for x, y, rr, c in ((80, 330, 200, "#3e5434"), (330, 390, 140, "#4d6a3c"), (700, 420, 120, "#5c7048"), (1000, 400, 130, "#4d6a3c"), (1350, 350, 190, "#3e5434"), (1560, 420, 150, "#4d6a3c")):
        b += rect(x - 14, y, 28, 260, "#33261e") + circ(x, y, rr, c)
    b += f'<path d="M0 560 Q800 520 1600 560 V900 H0Z" fill="#4a5e38"/><path d="M0 690 Q300 650 800 668 T1600 660 V900 H0Z" fill="#33524e"/>'
    # the leaning birch and its reflection
    b += f'<path d="M1480 640 Q1340 420 1020 330" stroke="#e4dcc8" stroke-width="24" fill="none"/><path d="M1400 530 l20 -16 M1280 436 l14 -20 M1150 374 l10 -22" stroke="#4a3a30" stroke-width="9"/>'
    b += "".join(circ(x, y, 30, "#8aa84a", .75) for x, y in ((1020, 336), (1060, 370), (980, 360), (1120, 340), (1180, 420), (1050, 300)))
    b += "".join(rect(x, y, 90, 4, "#cfe3e8", 'opacity=".4"') for x, y in ((90, 780), (300, 850), (700, 860), (1000, 790), (1240, 730)))
    # bridge deck
    b += rect(200, 690, 1120, 30, "#6a5a4a") + "".join(rect(x, 720, 22, 90, "#4a3c30") for x in (260, 620, 980, 1240))
    b += human(330, 694, 1.55, "old", "#4a4a6a") + human(470, 694, 1.3, "lady", "#8a9a6a", hair="#e0c078", arms=((-22, -122, -28, -76), (22, -122, 46, -110)))
    b += human(800, 694, 1.45, "girl", "#e4b8a8", hair="#d0a860", arms=((-22, -90, -34, -60), (22, -90, 34, -60)))
    b += f'<path d="M786 560 Q760 600 770 646" stroke="#d0a860" stroke-width="14" fill="none" stroke-linecap="round"/>'
    b += nik(1060, 694, 1.55, turn=1, arms=((-24, -132, -30, -90), (24, -132, 50, -116))) + lapdog(636, 668, .95)
    # grey railing with worn paint, in front of the people
    b += rect(200, 606, 1120, 13, "#a8aaa4") + "".join(rect(x, 606, 11, 90, "#989a94") for x in range(206, 1330, 110)) + "".join(rect(x, 606, 24, 5, "#7a6a58") for x in (300, 570, 900, 1180))
    return svg(b, d)


# ---------------------------------------------------------------- 27  friends talking until dawn
def a27():
    d, b = wall("#1e2036", "#33304a", 660, "#3a2a24", wains="#262842")
    d += '<linearGradient id="dawn" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#6a74a0"/><stop offset="1" stop-color="#f0b898"/></linearGradient>'
    b += pane(650, 90, 300, 380, "url(#dawn)", "#2a1c1a", curtain="#5a3a4a")
    b += frame(200, 170, 150, 120, "#3a4a5a") + rect(0, 660, 1600, 240, "#3a2a24") + "".join(f'<line x1="0" y1="{y}" x2="1600" y2="{y}" stroke="#2a1c18" stroke-width="4"/>' for y in (720, 800))
    # Nikolenka in the bed, propped up
    b += rect(80, 470, 40, 320, "#5a3a2c") + rect(100, 650, 520, 90, "#4a3226") + rect(110, 612, 510, 50, "#e8dcc8") + rect(130, 550, 120, 70, PAPER, 'rx="26"')
    b += circ(230, 520, 34, SKIN) + f'<path d="M194 520 Q192 478 232 480 Q272 482 266 514 Q248 496 228 502 Q214 530 194 520Z" fill="{NH}"/>'
    b += f'<path d="M200 560 Q250 540 300 572 Q420 560 610 610 V700 H180Z" fill="#5a6a98"/>' + rect(600, 560, 30, 230, "#5a3a2c") + rect(104, 740, 22, 70, "#3a2420") + rect(600, 740, 22, 70, "#3a2420")
    b += small_table(800, 790, 170, 120, "#8a7a68") + holder(800, 662, 70) + halo(800, 550, 360, .24)
    # Dmitri on his bed, sitting up, in shirt-sleeves
    b += rect(1500, 500, 40, 290, "#5a3a2c") + rect(990, 700, 520, 60, "#4a3226") + rect(980, 662, 520, 48, "#e8dcc8") + rect(1400, 560, 100, 110, PAPER, 'rx="30"') + rect(1010, 750, 22, 50, "#3a2420") + rect(1470, 750, 22, 50, "#3a2420")
    b += sit(1310, 800, 1.9, "#f4eee4", DH, d=-1, arm=(56, -92), legs=False)
    b += f'<path d="M980 650 Q1100 590 1280 640 Q1400 630 1470 670 V726 H980Z" fill="#6a5a88"/>'
    return svg(b, d)


# ---------------------------------------------------------------- 28  morning at Petrovskoe
def a28():
    d, b = wall("#d8c8a0", "#ecdcb4", 660, "#8a6040", wains="#a89068")
    b += parquet(660, "#96683e", "#7c5434") + garden_view(650, 100, 340, 360) + f'<path d="M650 460 L520 660 H900 L990 460Z" fill="#fff6d0" opacity=".22"/>' + frame(250, 160, 150, 180, "#6a5a6a")
    b += door(1420, 240, 150, 690, "#c8a070") + human(1500, 690, 1.45, "girl", "#e8a8b0", hair="#6a4020", turn=1, arms=((-22, -90, -20, -60), (22, -90, 46, -92)))
    # Volodya's bed with Papa on its edge
    b += rect(60, 500, 34, 300, "#5a3a2c") + rect(80, 690, 540, 70, "#5a3a2c") + rect(90, 650, 520, 50, "#f4eee0") + rect(110, 590, 130, 70, PAPER, 'rx="26"')
    b += circ(215, 560, 33, SKIN) + f'<path d="M180 560 Q178 518 218 520 Q256 522 250 556 Q232 536 214 542 Q200 570 180 560Z" fill="{VH}"/>'
    b += f'<path d="M190 602 Q250 576 300 620 Q450 610 610 650 V712 H170Z" fill="#6a7a9a"/>' + rect(84, 750, 22, 50, "#3a2420") + rect(590, 750, 22, 50, "#3a2420")
    b += sit(560, 820, 1.85, "#8a3a3a", "#6a4a34", d=-1, isbald=True, moust="#5a3a28", arm=(52, -128), girth=1.15)
    b += rect(452, 578, 46, 9, "#8a5a30") + circ(452, 582, 5, "#ff9a40") + '<path d="M450 570 q-20 -26 0 -46 q20 -22 4 -44" stroke="#f4f4f0" stroke-width="6" fill="none" opacity=".6"/>'
    # Nikolenka sitting up in the other bed
    b += rect(1330, 500, 34, 300, "#5a3a2c") + rect(820, 690, 520, 70, "#5a3a2c") + rect(830, 650, 510, 50, "#f4eee0") + rect(1220, 560, 110, 110, PAPER, 'rx="30"')
    b += sit(1180, 790, 1.8, "#f4eee4", NH, d=-1, arm=(44, -88), legs=False)
    b += f'<path d="M820 650 Q950 590 1140 636 Q1260 620 1340 660 V714 H820Z" fill="#7a8a5a"/>' + rect(830, 750, 22, 50, "#3a2420") + rect(1300, 750, 22, 50, "#3a2420")
    return svg(b, d)


# ---------------------------------------------------------------- 29  an evening in the drawing room
def a29():
    d, b = wall("#6a5a4a", "#8a7258", 660, "#6a4a30", wains="#5a4636")
    b += parquet(660, "#7a5232", "#604026") + garden_view(150, 110, 270, 400) + rect(150, 110, 270, 400, "#10182a", 'opacity=".55"') + garden_view(690, 110, 270, 400) + rect(690, 110, 270, 400, "#10182a", 'opacity=".55"')
    # Volodya dozing on the sofa
    b += sofa(90, 830, 500, 1.6, "#6a3a40")
    b += rect(132, 668, 90, 62, "#e8d8b0", 'rx="24"')
    b += f'<path d="M230 690 Q300 660 370 682 L390 728 H236Z" fill="{UNI}"/><path d="M372 708 H540" stroke="#232a40" stroke-width="32" stroke-linecap="round"/><ellipse cx="556" cy="704" rx="14" ry="26" fill="#14100e"/>'
    b += "".join(circ(x, 700, 5, GILT) for x in (270, 302, 334)) + circ(196, 662, 32, SKIN) + f'<path d="M164 668 Q156 620 200 628 Q238 632 226 654 Q200 644 188 656 Q184 686 164 668Z" fill="{VH}"/>'
    b += f'<path d="M262 696 Q300 730 350 716" stroke="{UNI}" stroke-width="22" fill="none" stroke-linecap="round"/><path d="M262 696 Q300 730 350 716" stroke="#00000030" stroke-width="4" fill="none"/>' + circ(360, 712, 11, SKIN)
    b += chair(660, 840, 1.7, 1) + sit(660, 840, 1.7, "#a8c0d8", "#d0a860", lady=True, arm=(46, -96)) + f'<path d="M726 678 q40 -12 56 20 q-24 30 -56 10Z" fill="#f4eee4"/>'
    b += nik(910, 850, 1.75, col="#d8ccb0", arms=((-24, -132, -30, -88), (24, -132, 30, -88)))
    # Lyubochka practising at the yellow piano
    b += chair(1090, 840, 1.7, 1) + piano(1230, 840, 1.55)
    b += sit(1080, 840, 1.7, "#e8a8b0", "#6a4020", lady=True, arm=(58, -112))
    b += holder(1500, 536, 80) + halo(1500, 420, 300, .28)
    return svg(b, d)


# ---------------------------------------------------------------- 30  music and French novels
def a30():
    d, b = wall("#e4d0a0", "#f0e0b8", 660, "#96683e", wains="#b89a6a")
    b += parquet(660, "#a07044", "#845a36") + garden_view(150, 90, 330, 450) + garden_view(1130, 90, 330, 450) + f'<path d="M150 540 L60 900 H520 L480 540Z" fill="#fff6d0" opacity=".18"/>'
    b += chair(580, 850, 1.9, 1) + piano(730, 850, 1.7)
    b += sit(570, 850, 1.9, "#d8ccb0", NH, arm=(60, -112))
    # a pile of yellow-backed French novels on a chair, one fallen open
    b += chair(230, 850, 1.7, 1)
    b += "".join(rect(190 + (i % 2) * 14, 745 - (i + 1) * 22, 100, 20, c) + rect(196 + (i % 2) * 14, 750 - (i + 1) * 22, 82, 5, PAPER) for i, c in enumerate(("#d8a830", "#c8682e", "#e0bc48", "#8a3a34", "#d8a830")))
    b += book(370, 860, 50, "#d8a830")
    # music: notes rising from the piano
    b += "".join(f'<ellipse cx="{x}" cy="{y}" rx="11" ry="8" fill="#5a3a2c"/><path d="M{x+10} {y} v-40 q14 6 16 20" stroke="#5a3a2c" stroke-width="4" fill="none"/>' for x, y in ((700, 340), (790, 270), (880, 330), (960, 240)))
    return svg(b, d)


FILES = {"16a_the_quarrel": a16, "17a_morning_of_visits": a17, "18a_sonechka": a18, "19a_the_kornakovs": a19, "20a_the_ivins": a20,
         "21a_the_heir": a21, "22a_the_phaeton": a22, "23a_the_nekhlyudovs": a23, "24a_aunt_sofya": a24, "25a_reading_in_the_rain": a25,
         "26a_the_little_bridge": a26, "27a_talk_until_dawn": a27, "28a_morning_in_the_country": a28, "29a_evening_at_the_piano": a29,
         "30a_music_and_novels": a30}

if __name__ == "__main__":
    os.makedirs("art", exist_ok=True)
    for n, fn in FILES.items():
        open(f"art/{n}.svg", "w", encoding="utf-8").write(fn()); print("wrote", n)

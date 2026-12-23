"""Dark Avenues, illustrator 5: XX  Natalie (1900s Russia; the student Vitaly Meshchersky, Sonya, Natalie, the uhlan Cherkasov, Gasha)."""
import math
from cast import *

SONYA_H, NAT_H, STU = "#7a4630", "#d9a84a", "#2f3a58"
GREEN = "#2f6a4a"


# ------------------------------------------------------------------ people
def vit(x, y, s=1.0, flip=1, coat=STU, cap=False, **k):
    """Vitaly, the student: dark hair, black little moustache; blue-grey tunic (or a red silk shirt)."""
    k.setdefault("moust", "#1c1418")
    k.setdefault("hair", "#1c1418")
    b = man(0, 0, 1, 1, coat=coat, wide=.92, **k)
    if cap:
        sit = k.get("sit", False)
        hy = (-100 if sit else -140) - 122 - 40
        b += g(ell(0, 4, 29, 11, "#2a2a3a") + path("M-27 4 C-27 -22 -10 -34 4 -34 C20 -34 28 -22 28 4 Z", "#34384a") + rect(-27, -6, 55, 11, "#4f7cc0")
               + path("M18 2 L44 8 L40 14 L16 10 Z", "#14141c") + circ(0, -16, 3, GOLD), 6, hy - 8, 1, 1)
    return g(b, x, y, s, flip)


def sonya(x, y, s=1.0, flip=1, dress="#ece4d6", style="bun", **k):
    return woman(x, y, s, flip, dress=dress, hair=SONYA_H, style=style, **k)


def natalie(x, y, s=1.0, flip=1, dress=GREEN, **k):
    k.setdefault("style", "bun")
    b = woman(0, 0, 1, 1, dress=dress, hair=NAT_H, **k)
    b += ell(-14, -4, 18, 6, INK) + ell(20, -3, 18, 6, INK)
    return g(b, x, y, s, flip)


def father(x, y, s=1.0, flip=1, **k):
    k.setdefault("coat", "#4a4a52")
    return man(x, y, s, flip, hair="#d8d4cc", style="short", beard=("#d8d4cc", 36), wide=1.1, **k)


def nurse(x, y, s=1.0, flip=1, **k):
    k.setdefault("dress", "#5a4a58")
    b = ell(-26, -178, 30, 40, "#5a4a58", 'transform="rotate(-20 -26 -178)"') + woman(0, 0, 1, 1, hair="#c8c4c0", style="scarf", tilt=14, **k)
    return g(b, x, y, s, flip, 'transform-origin="0 0"')


def lamp_glass(x, y, s=1.0, moths=True):
    b = glow(0, 0, 200, "#ffd27a", .6) + rect(-18, -6, 36, 60, "#f4efe2", 10, op(.9)) + rect(-12, -40, 24, 40, "#ffe8a0", 12) + path("M0 -50 C8 -34 6 -22 0 -20 C-6 -22 -8 -34 0 -50 Z", "#fff6c8") + rect(-14, 50, 28, 14, "#b58a42", 4)
    if moths:
        r = R(7)
        for _ in range(9):
            a = r.uniform(0, 6.28)
            d = r.uniform(34, 80)
            mx, my = d * math.cos(a), d * math.sin(a) * .9
            b += ell(mx - 4, my, 5, 2.5, "#f0a0b4", f'transform="rotate(-30 {mx-4:.0f} {my:.0f})"') + ell(mx + 4, my, 5, 2.5, "#f0a0b4", f'transform="rotate(30 {mx+4:.0f} {my:.0f})"')
    return g(b, x, y, s)


def sky_clouds(seed, y0, y1, n=9, col="#fff", o=.8, size=1.0):
    r = R(seed)
    b = ""
    for _ in range(n):
        cx, cy = r.uniform(0, W), r.uniform(y0, y1)
        for k in range(5):
            b += ell(cx + k * 46 * size - 90, cy + r.uniform(-8, 8), r.uniform(50, 90) * size, r.uniform(20, 34) * size, col, op(o))
    return b


def balustrade(y, x0=0, x1=W, col="#cdbfa6", dark="#9d8f78", step=70, h=130):
    b = rect(x0, y, x1 - x0, 24, col) + rect(x0, y + 24, x1 - x0, 8, dark) + rect(x0, y + h + 30, x1 - x0, 24, col) + rect(x0, y + h + 54, x1 - x0, 90, dark)
    for x in range(int(x0) + 30, int(x1), step):
        b += path(f"M{x-8} {y+32} L{x+8} {y+32} C{x+22} {y+60} {x+6} {y+70} {x+14} {y+92} C{x+22} {y+110} {x+10} {y+118} {x+12} {y+h+30} L{x-12} {y+h+30} C{x-10} {y+118} {x-22} {y+110} {x-14} {y+92} C{x-6} {y+70} {x-22} {y+60} {x-8} {y+32} Z", col)
        b += rect(x + 4, y + 32, 6, h - 2, "#00000018")
    return b


def night_garden(x, y, w, h, seed=3, sky=("#070b16", "#18243a"), stars_=True):
    b = vgrad(x, y, w, h, *sky)
    r = R(seed)
    if stars_:
        b += "".join(circ(r.uniform(x + 6, x + w - 6), r.uniform(y + 4, y + h * .5), r.uniform(1, 2.2), "#f4efd8", op(f"{r.uniform(.3, .9):.2f}")) for _ in range(int(w * h / 4200)))
    for _ in range(int(w / 38)):
        cx = r.uniform(x - 10, x + w + 10)
        b += ell(cx, y + h - r.uniform(30, h * .42), r.uniform(40, 80), r.uniform(34, 70), r.choice(["#05080c", "#070d0e", "#0a1210"]))
    b += rect(x, y + h - 30, w, 30, "#04070a")
    return b


def back_man(x, y, s=1.0, coat="#b82e36", hair="#1c1418", raised=False, trousers="#201d28"):
    """A young man seen from behind (feet at 0,0): shoulders, dark hair, hands on a rail or one hand raised."""
    b = rect(-30, -150, 24, 146, trousers) + rect(6, -150, 24, 146, trousers) + ell(-18, -4, 24, 9, INK) + ell(20, -4, 24, 9, INK)
    b += path("M-48 -246 C-30 -270 30 -270 48 -246 C54 -200 44 -170 40 -136 L-40 -136 C-44 -170 -54 -200 -48 -246 Z", coat) + path("M0 -262 L0 -140", "none", "#00000026", 3)
    b += rect(-9, -284, 18, 24, SKIN2) + ell(0, -308, 24, 28, hair) + ell(-24, -306, 5, 9, SKIN2) + ell(24, -306, 5, 9, SKIN2) + path("M-14 -276 Q0 -262 14 -276", "none", "#f0e8d8", 7)
    if raised:
        b += path("M-44 -240 C-66 -200 -60 -170 -48 -150", "none", coat, 22) + circ(-46, -144, 10, SKIN) + path("M44 -240 C74 -270 92 -300 90 -350", "none", coat, 22) + circ(90, -358, 11, SKIN)
    else:
        b += path("M-44 -240 C-64 -196 -56 -168 -40 -150", "none", coat, 22) + circ(-40, -146, 10, SKIN) + path("M44 -240 C64 -196 56 -168 40 -150", "none", coat, 22) + circ(40, -146, 10, SKIN)
    return g(b, x, y, s)


# ------------------------------------------------------------------ 20a
def tarantass(x, y, s=1.0, flip=1, rider=None):
    b = ""
    for wx, rr in ((-76, 40), (74, 34)):
        b += circ(wx, -rr, rr, "none", 'stroke="#2a1a14" stroke-width="7"') + circ(wx, -rr, 6, "#2a1a14") + "".join(line(wx, -rr, wx + rr * math.cos(a * .785), -rr + rr * math.sin(a * .785), "#2a1a14", 3) for a in range(8))
    b += path("M-120 -100 L100 -100 L108 -150 L-96 -160 Z", "#2e4a3a")
    b += path("M-130 -100 L112 -100 L100 -64 L-110 -64 Z", "#3a5a46") + rect(-132, -104, 250, 8, "#1e2e26", 3)
    b += path("M-120 -160 C-110 -230 -40 -236 -10 -160 Z", "#5a4630", e=op(.0))
    return g(b, x, y, s, flip)


def p_20a():
    b = vgrad(0, 0, W, 560, "#5f93cc", "#bcd6e6", "#f2e8c4")
    b += sky_clouds(2, 70, 330, 7, "#fff", .85, 1.1) + glow(1250, 230, 260, "#fff6d0", .35)
    b += hill(520, "#a9b48c", 11, 14) + hill(548, "#b9ad6a", 12, 14)
    # ripening fields in bands
    for i, (yy, c1, c2) in enumerate(((545, "#d6bb5c", "#c3a844"), (590, "#bfae4c", "#a89a3c"), (660, "#d9bc58", "#b89a38"), (760, "#c8a63e", "#8a7430"))):
        b += vgrad(0, yy, W, H - yy, c1, c2) if i == 0 else rect(0, yy, W, H - yy, c1 if i % 2 else "#a8a246", 0, op(.55))
    b += tufts(21, 560, 640, 90, "#9a8a38") + tufts(22, 640, 860, 80, "#7a6a2a")
    # manor with old trees
    b += "".join(tree(x, 560, h, leaf=("#3d5a30", "#4c6a38", "#2f4a28"), seed=30 + x // 50) for x, h in ((1020, 150), (1090, 190), (1250, 175), (1330, 140))) + house(1170, 566, .38, "#e8dcc0", "#8a4a38")
    b += "".join(tree(x, 566, h, leaf=("#3d5a30", "#4c6a38", "#2f4a28"), seed=40 + x // 50) for x, h in ((1140, 170), (1200, 120)))
    # road
    b += path("M180 900 L820 900 L1190 566 L1148 566 Z", "#d3bf94") + path("M180 900 L300 900 L1150 566 L1148 566 Z", "#b49e72", e=op(.5))
    b += path("M450 900 C700 760 900 640 1160 570", "none", "#a28c62", 8, op(.5)) + path("M620 900 C820 790 980 680 1170 572", "none", "#a28c62", 8, op(.5))
    b += "".join(ell(560 - i * 90, 800 + i * 12, 130 + i * 20, 34 + i * 4, "#e8d8b0", op(f"{.5 - i * .1:.2f}")) for i in range(4))
    # horse and tarantass
    cartgroup = horse(880, 786, .62, 1, "#5a3220") + line(640, 735, 800, 720, "#2a1a14", 6) + vit(580, 740, .85, 1, sit=True, cap=True, arm=[(14, 50), (40, 44)]) + tarantass(560, 790, .85)
    b += ell(700, 806, 300, 14, "#00000026") + g(cartgroup, -250, -280, 1.35)
    b += glow(1250, 330, 500, "#ffe9a8", .18)
    return b


# ------------------------------------------------------------------ 20c
def p_20c():
    b = wall("#6a4a36", "#5c3e2e", "#2a1810", 660)
    for wx in (210, 1150):
        b += rect(wx - 14, 110, 258, 398, "#2a1a14", 4) + night_garden(wx, 124, 230, 370, 5 + wx) + line(wx + 115, 124, wx + 115, 494, "#2a1a14", 8) + line(wx, 250, wx + 230, 250, "#2a1a14", 7)
        b += path(f"M{wx+230} 124 L{wx+300} 150 L{wx+300} 470 L{wx+230} 494 Z", "#3a281c", e=op(.9)) + rect(wx - 20, 508, 270, 14, "#3a261c")
    b += rect(0, 0, W, 40, "#2a1810")
    b += glow(800, 330, 700, "#ffc873", .5) + line(800, 0, 800, 170, "#17121a", 5)
    b += path("M730 280 L870 280 L930 190 L670 190 Z", "#d8884c") + rect(670, 184, 260, 10, GOLD) + ell(800, 284, 70, 10, "#fff0c0") + circ(800, 170, 12, GOLD)
    b += sonya(1060, 830, 1.5, -1, "#efe6d6", "long", sit=True, seat="#5a3a24", arm=[(20, 52), (14, 40)], arm2=[(-8, 60), (-34, 20)])
    b += vit(430, 870, 1.5, 1, sit=True, seat="#5a3a24", arm=[(30, 60), (70, 60)])
    b += table(800, 610, 720, 190, "#efe9da") + plate(640, 612, "#a8582a", .9) + plate(790, 616, "#b8602c", .8)
    b += path("M880 606 L940 598 L934 582 Z", "#e8c860") + glass_wine(560, 606) + glass_wine(1000, 606) + bottle_red(950, 600) + rect(1080, 590, 32, 8, "#c0c4cc", 2)
    b += glow(1000, 480, 160, "#ffd27a", .18)
    return b


def glass_wine(x, y):
    return rect(x - 2, y - 14, 4, 16, "#e8e4e0", 0, op(.7)) + path(f"M{x-12} {y-48} L{x+12} {y-48} C{x+12} {y-24} {x+4} {y-16} {x} {y-16} C{x-4} {y-16} {x-12} {y-24} {x-12} {y-48} Z", "#e8e0e0", e=op(.55)) + ell(x, y - 30, 9, 7, "#7a1a2a", op(.9)) + ell(x, y, 14, 3, "#e8e4e0", op(.6))


def bottle_red(x, y):
    return rect(x - 15, y - 100, 30, 100, "#2a1418", 6) + rect(x - 6, y - 140, 12, 44, "#2a1418") + rect(x - 15, y - 60, 30, 34, "#e8dcc0", 2) + rect(x - 8, y - 146, 16, 10, "#7a1a2a", 2)


# ------------------------------------------------------------------ 20d
def p_20d():
    b = night_garden(0, 0, W, 900, 9, ("#04070f", "#14223a", "#27384e"))
    b += moon(1180, 140, 0, "#000") if False else ""
    b += "".join(ell(300 + i * 220, 760, 190, 120, "#050b0a") for i in range(8)) + rect(0, 780, W, 120, "#04070a")
    # window frame foreground
    b += rect(0, 0, 150, H, "#3a2a22") + rect(1450, 0, 150, H, "#3a2a22") + rect(0, 0, W, 70, "#3a2a22") + rect(0, 760, W, 140, "#4a3428") + rect(0, 740, W, 26, "#5a4234")
    b += path("M0 70 C130 210 90 440 60 760 L0 760 Z", "#e6dcc8", e=op(.85)) + path("M1600 70 C1470 210 1520 440 1550 760 L1600 760 Z", "#e6dcc8", e=op(.85))
    # table with lamp low
    b += rect(980, 690, 520, 14, "#5a3a24", 3) + rect(1000, 704, 14, 60, "#3a2418") + rect(1470, 704, 14, 60, "#3a2418")
    b += lamp(1180, 690, 1.0, "#c8603c") + glow(1180, 640, 230, "#ffc873", .25)
    b += rect(1290, 660, 70, 30, "#c8c4cc", 5) + ell(1325, 660, 34, 7, "#e4e0e6") + ell(1300, 600, 70, 7, "#ffffff", op(.0))
    b += path("M1330 654 C1300 600 1360 560 1326 500 C1300 460 1350 430 1330 390", "none", "#e8e4e8", 6, op(.55)) + path("M1346 650 C1330 620 1380 590 1356 540", "none", "#e8e4e8", 4, op(.35))
    b += rect(1398, 676, 40, 14, "#a8a4a8", 3) + rect(1403, 672, 30, 5, "#e8e0d0", 2)
    b += glow(500, 300, 500, "#4a6aa0", .08)
    return b


# ------------------------------------------------------------------ 20e
def p_20e():
    b = rect(0, 0, W, H, "#0c0810") + vgrad(0, 0, 700, 900, "#0a0a14", "#14121c")
    # lit room beyond the doorway on the right
    b += rect(700, 60, 900, 840, "#5a3a2a") + "".join(rect(x, 60, 14, 840, "#4a2e22", 0, op(.55)) for x in range(740, 1600, 96)) + vgrad(700, 640, 900, 260, "#3a2418", "#1c120e")
    b += bed(1330, 720, 1.1, "#5a3a4a") + rect(1020, 420, 120, 220, "#241418", 4) + glow(1000, 500, 600, "#ffc873", .35)
    # doorframe and open door
    b += rect(660, 0, 70, H, "#2a1a14") + rect(660, 0, 940, 60, "#2a1a14") + rect(630, 0, 30, H, "#17100e")
    b += path("M0 0 L300 0 L300 900 L0 900 Z", "#0a0710") + path("M300 0 L640 40 L640 880 L300 900 Z", "#33201a")
    b += rect(430, 120, 130, 330, "#2a1810", 3, op(.7)) + rect(430, 500, 130, 280, "#2a1810", 3, op(.7)) + circ(594, 480, 10, GOLD)
    # the girl in a flannel gown, face turned away
    f = sonya(0, 0, 1, 1, "#d8d2e0", "back", arm=[(22, 70), (46, 118)], arm2=[(10, 80), (20, 140)])
    b += g(f, 840, 940, 1.7, 1)
    b += glow(928, 650, 260, "#ffd27a", .6)
    b += candle_drip(940, 705, 1.1)
    return b


def candle_drip(x, y, s=1.0):
    return g(rect(-8, -70, 16, 70, "#efe6d2") + path("M-8 -70 L8 -70 L8 -52 C4 -44 4 -30 6 -10 L2 -10 L-1 -40 L-5 -34 Z", "#fff8e8") + path("M0 -112 C16 -86 10 -76 0 -72 C-10 -76 -14 -90 0 -112 Z", "#ffd04a") + path("M0 -104 C6 -92 4 -86 0 -84 C-4 -86 -5 -94 0 -104 Z", "#fff6c0") + ell(0, 4, 26, 7, "#b58a42")
             + path("M4 -50 C12 -30 14 -10 10 14", "none", "#fff0d0", 4) + circ(11, 16, 5, "#fff0d0"), x, y, s)


# ------------------------------------------------------------------ 20g
def p_20g():
    b = wall("#b8a888", "#a89878", "#6a4228", 640)
    b += rect(0, 0, W, 50, "#8a7a5a") + rect(0, 560, W, 90, "#8a5a38", 0, op(.35))
    # triple Italian window with a silvery poplar
    b += rect(430, 70, 700, 440, "#4a3424", 6) + vgrad(446, 86, 668, 408, "#bfd6e4", "#eef0e0")
    b += "".join(ell(560 + i * 110, 300 + (i % 3) * 30, 52, 190 - (i % 2) * 40, c) for i, c in enumerate(("#a9bfa4", "#c4d4bc", "#9cb398", "#bfd0b4", "#a2b8a0", "#c8d6c0"))) + rect(740, 420, 30, 90, "#6a5a48")
    b += "".join(rect(446 + i * 223, 86, 8, 408, "#4a3424") for i in (1, 2)) + rect(446, 340, 668, 8, "#4a3424")
    b += "".join(path(f"M{446+i*223} 130 C{446+i*223+112} 70 {446+i*223+112} 70 {446+i*223+222} 130", "none", "#4a3424", 7) for i in range(3))
    b += rect(410, 510, 740, 20, "#7a5a3a", 3)
    # light on the floor
    b += path("M470 650 L1080 650 L1330 900 L260 900 Z", "#fff0c0", e=op(.18)) + rug(780, 840, 480, "#7a2a2c")
    # bed with a big dark painting above
    b += rect(40, 110, 330, 270, "#c9a14a", 5) + rect(56, 126, 298, 238, "#1c1612") + path("M70 340 Q150 200 230 280 T340 250 L340 350 L70 350 Z", "#3a2a22") + ell(240, 210, 50, 24, "#4a3a2a", op(.8)) + circ(120, 190, 18, "#6a5040", op(.8))
    b += bed(210, 690, 1.3, "#7a3a34", "#ece4d2") + rect(60, 600, 30, 60, "#4a2e1c")
    # bookcases, clock, pipes, barometer
    b += g(rect(-120, -470, 240, 470, "#5a3a20", 5) + "".join(rect(-108, -450 + k * 90, 216, 6, "#3a2410") for k in range(5)) + "".join(rect(-104 + (j * 17) % 190, -444 + k * 90 + (j % 3) * 5, 14, 80 - (j % 3) * 5, ("#8a3a34", "#34506a", "#6a6a3a", "#9a7a3a", "#4a3a5a")[(j + k) % 5]) for k in range(5) for j in range(11)), 1430, 700, 1)
    b += rect(1180, 470, 120, 200, "#6a3a24", 4) + rect(1170, 662, 140, 20, "#5a2c1a", 3) + circ(1240, 560, 38, "#f2ecd8") + circ(1240, 560, 38, "none", 'stroke="#c8a060" stroke-width="5"') + line(1240, 560, 1240, 532, INK, 3) + line(1240, 560, 1260, 566, INK, 3)
    b += rect(1210, 666, 60, 14, "#7a4a2a", 3)
    for i in range(7):
        b += line(1160 + i * 5, 700 + i * 2, 1290 - i * 8, 716 - i * 6, "#5a3a22", 7) + circ(1160 + i * 5, 700 + i * 2, 9, "#3a2418") + circ(1292 - i * 8, 716 - i * 6, 4, "#c8a860")
    b += rect(1200, 690, 110, 110, "#6a3a24", 5) + rect(1210, 700, 90, 90, "#5a2c1a", 3)
    b += rect(1150, 150, 50, 200, "#8a5a32", 6) + circ(1175, 190, 18, "#e8dcc0") + circ(1175, 290, 12, "#c8b890") + line(1175, 190, 1182, 178, INK, 2)
    b += glow(780, 260, 600, "#fff3c8", .22)
    return b


# ------------------------------------------------------------------ 20h
def p_20h():
    b = wall("#d9c9a2", "#cbb98f", "#6a4a30", 650)
    for wx in (110, 1060):
        b += rect(wx - 12, 90, 320, 420, "#f0ead8", 5) + vgrad(wx + 10, 110, 276, 380, "#cfe4f0", "#e8f0d8")
        b += "".join(ell(wx + 20 + i * 52, 400 + (i % 3) * 14, 56, 90 + (i % 2) * 30, c) for i, c in enumerate(("#5a8a46", "#6a9a50", "#4a7a3a", "#78a85a", "#5e9048"))) + rect(wx + 10, 480, 276, 14, "#4a7a3a")
        b += line(wx + 148, 110, wx + 148, 490, "#f0ead8", 8) + line(wx + 10, 300, wx + 286, 300, "#f0ead8", 8) + rect(wx - 30, 512, 360, 16, "#e4dcc6", 3)
        b += path(f"M{wx-14} 80 C{wx+30} 200 {wx-10} 330 {wx+20} 520 L{wx-40} 520 L{wx-40} 80 Z", "#f6f2e6", e=op(.9))
    # open door at right: a bright hall
    b += rect(1480, 170, 120, 480, "#fff0cc") + rect(1460, 150, 24, 510, "#6a4a30") + glow(1500, 300, 300, "#fff0c0", .25)
    b += path("M0 670 L1600 670 L1600 900 L0 900 Z", "#6a4a30", e=op(.0)) + rug(700, 850, 700, "#8a4a3a")
    b += table(700, 640, 720, 200, "#f8f4ea")
    b += cup(560, 640, 1.2) + plate(860, 640, "#c88a3a", 1.0)
    # silver coffee pot and a glass in a silver holder
    b += g(path("M-30 0 L30 0 L24 -70 L-24 -70 Z", "#d4d8e0") + path("M-26 -70 L26 -70 L16 -92 L-16 -92 Z", "#c0c6d2") + circ(0, -100, 8, "#e4e8ee") + path("M28 -52 q36 -6 30 26", "none", "#c0c6d2", 8) + path("M-26 -50 L-48 -62 L-26 -34 Z", "#c0c6d2") + rect(-24, -60, 8, 50, "#fff", 2, op(.35)), 740, 628, 1.1)
    b += g(rect(-14, -50, 28, 44, "#d8c8a0", 4, op(.8)) + rect(-17, -34, 34, 34, "#d4d8e0", 4) + path("M17 -28 q16 0 12 14", "none", "#d4d8e0", 4), 640, 636, 1.05)
    b += nurse(1000, 840, .9, -1, arm=[(26, 60), (50, 60)])
    b += vit(330, 880, 1.45, 1, coat="#b82e36", sit=True, seat="#7a5a3a", style="short", arm=[(24, 50), (50, 30)], tilt=-6)
    b += g(path("M0 0 L100 0 L88 40 L12 40 Z", "#f0ecde"), 0, 0, 1, 1, op(.0))
    b += glow(800, 300, 700, "#fff3c8", .2)
    return b


# ------------------------------------------------------------------ 20i
def p_20i():
    b = vgrad(0, 0, W, 560, "#4f8ed0", "#a8cce6", "#eaf0e4")
    b += sky_clouds(61, 50, 300, 6, "#fff", .9, 1.25) + glow(1300, 120, 300, "#fff8d8", .4)
    b += hill(420, "#a8b8b0", 62, 14, ) + hill(450, "#b6c0a4", 63, 12)
    # river lowland shimmering in the heat
    b += rect(0, 462, W, 60, "#c4d8c0") + path("M0 500 C300 470 500 520 800 488 C1100 458 1400 500 1600 470 L1600 510 C1300 536 1100 496 800 530 C500 560 300 510 0 540 Z", "#d4e6f0") + path("M0 512 C300 486 500 534 800 502 C1100 474 1400 514 1600 486", "none", "#fff", 5, op(.7))
    b += "".join(ell(200 + i * 190, 470 + (i % 2) * 20, 130, 14, "#fff", op(.28)) for i in range(9))
    b += vgrad(0, 540, W, 360, "#6a9a48", "#2f5a2c")
    b += "".join(tree(x, 640 + (i % 2) * 40, 230 + (i % 3) * 40, leaf=("#2f5a2c", "#3e6e34", "#2a4c28"), seed=70 + i) for i, x in enumerate(range(60, 1600, 170)))
    b += tufts(75, 640, 760, 20, "#8ab060")
    b += rect(0, 840, W, 60, "#b4a58a") + "".join(line(x, 840, x - 40, 900, "#8a7c64", 3) for x in range(0, 1700, 200))
    b += back_man(520, 905, 1.7, "#b82e36")
    b += balustrade(700, 0, W, "#d4c6ac", "#a0927a", 62, 120)
    b += rect(0, 0, W, H, "#ffe9a0", 0, op(.06))
    return b


# ------------------------------------------------------------------ 20j
def p_20j():
    b = wall("#8a7058", "#7c624c", "#4a2a20", 640)
    b += rect(0, 0, W, H, "#1a0e0a", 0, op(.25))
    # shuttered window
    b += rect(440, 60, 520, 480, "#3a2418", 5)
    for i in range(14):
        yy = 76 + i * 33
        b += rect(456, yy, 488, 22, "#a8855a") + rect(456, yy + 22, 488, 11, "#fff3c0") + rect(456, yy, 488, 3, "#c8a470")
    b += rect(446, 60, 10, 480, "#2a1a10") + rect(944, 60, 10, 480, "#2a1a10") + rect(440, 540, 520, 18, "#4a3020")
    # bars of sunlight
    for i in range(9):
        yy = 560 + i * 36
        b += path(f"M{300+i*10} {yy} L{1020+i*20} {yy+10} L{1060+i*20} {yy+38} L{250+i*10} {yy+26} Z", "#ffe9a0", e=op(.22))
    b += rug(800, 790, 640, "#6a2a2c") + ell(800, 790, 400, 40, "#a8683a", op(.35))
    b = b + '<g transform="translate(-210 -70) scale(1.12)">'
    # Turkish divan
    b += rect(1020, 450, 540, 90, "#7a3a3a", 14) + g(rect(-20, -170, 640, 170, "#8a2e34", 20), 960, 640, 1) + "".join(rect(980 + i * 56, 548, 28, 80, "#d8a850", 0, op(.5)) for i in range(10))
    b += rect(960, 600, 650, 50, "#6a2428", 8) + "".join(rect(1000 + i * 58, 610, 8, 30, "#e0b860") for i in range(10))
    b += rect(960, 640, 650, 36, "#3a1a14") + "".join(rect(x, 676, 22, 40, "#3a1a14") for x in (980, 1560))
    b += ell(1090, 530, 80, 28, "#2f5a6a") + ell(1230, 540, 60, 22, "#c89a44")
    # the young man lying with hands behind his head
    b += rect(1090, 540, 20, 8, "#ece4d6", 0, op(.0))
    b += path("M1180 520 C1260 500 1400 504 1470 520 L1470 556 C1400 566 1260 566 1180 556 Z", "#b82e36") + path("M1470 524 L1568 530 L1568 556 L1470 556 Z", "#1f1c26")
    b += path("M1568 524 L1600 520 L1600 556 L1568 556 Z", "#14141a") + ell(1130, 512, 30, 36, SKIN) + path("M1100 500 C1100 470 1156 476 1160 508 C1140 496 1120 498 1100 514 Z", "#1c1418")
    b += path("M1180 520 C1150 470 1110 470 1120 456", "none", "#b82e36", 22) + circ(1124, 452, 14, SKIN) + circ(1142, 520, 5, INK, op(.0))
    b += "</g>"
    b += glow(800, 400, 600, "#ffe0a0", .12)
    return b


# ------------------------------------------------------------------ 20k
def p_20k():
    b = vgrad(0, 0, W, 520, "#a8c8a0", "#e8e8b8")
    # croquet lawn in the distance
    b += vgrad(0, 420, W, 480, "#9cc062", "#4e7a34") + ell(1100, 470, 360, 40, "#c0dc78", op(.8))
    b += "".join(path(f"M{x} 470 q10 -26 20 0", "none", "#f4efe2", 3) for x in (940, 1040, 1160, 1250)) + circ(1000, 478, 6, "#c0392b") + circ(1100, 484, 6, "#3a6ac0") + line(1060, 440, 1060, 476, "#c0392b", 4)
    b += "".join(tree(x, 440, h, leaf=("#4a7a3a", "#5a8a44", "#3a6a30"), seed=90 + x // 80) for x, h in ((760, 160), (880, 190), (1380, 180), (1500, 150)))
    b += glow(1100, 330, 500, "#fff3c0", .35)
    # old oaks
    for x, base, h, sd in ((100, 820, 760, 1), (1480, 860, 820, 2)):
        b += path(f"M{x-70} {base} C{x-50} {base-300} {x-34} {base-480} {x-40} {base-h*.8:.0f} L{x+40} {base-h*.8:.0f} C{x+34} {base-480} {x+60} {base-300} {x+84} {base} Z", "#2e2018")
        r = R(sd)
        b += "".join(ell(x + r.uniform(-340, 340), base - h * .8 + r.uniform(-120, 90), r.uniform(120, 200), r.uniform(70, 120), r.choice(["#2f5a2c", "#3a6a34", "#254a26", "#44763a"])) for _ in range(20))
    b += rect(0, 0, W, 90, "#254a26", 0, op(.7)) + vgrad(0, 0, W, 120, "#1f4022", "#1f402200")
    b += "".join(path(f"M{300+i*140} 0 L{360+i*140} 0 L{200+i*140} 820 L{110+i*140} 820 Z", "#fff3c0", e=op(.07)) for i in range(5))
    # bench with the two girls embroidering
    b += rect(260, 700, 380, 16, "#6a4a2a", 3) + rect(280, 716, 14, 100, "#4a3020") + rect(600, 716, 14, 100, "#4a3020") + rect(260, 610, 380, 12, "#6a4a2a", 3) + rect(280, 622, 12, 80, "#4a3020") + rect(600, 622, 12, 80, "#4a3020")
    b += sonya(370, 810, 1.0, 1, "#d8a4b4", "bun", sit=True, arm=[(20, 70), (40, 108)]) + natalie(520, 810, 1.0, 1, sit=True, arm=[(20, 70), (42, 108)])
    for hx in (410, 562):
        b += circ(hx, 700, 22, "#f6f2e6") + circ(hx, 700, 22, "none", 'stroke="#8a6a3a" stroke-width="3"') + circ(hx - 6, 696, 4, "#c0392b") + circ(hx + 6, 704, 4, "#3a6ac0")
    # the young man with a book on a stool
    b += rect(780, 760, 70, 12, "#6a4a2a", 3) + rect(790, 772, 8, 56, "#4a3020") + rect(832, 772, 8, 56, "#4a3020")
    b += vit(790, 770, .98, 1, coat="#e8e2d2", sit=False, arm=[(22, 54), (46, 30)], arm2=[(20, 60), (56, 40)]) if False else vit(826, 790, .95, 1, coat="#ddd6c4", sit=True, arm=[(24, 58), (54, 34)], arm2=[(20, 66), (60, 44)])
    b += g(rect(-18, -26, 34, 38, "#7a2c30", 3) + rect(-14, -22, 28, 30, "#f0e8d2"), 880, 640, 1, 1, 'transform-origin="0 0"') if False else ""
    # jam pan on a small fire
    b += path("M1090 860 L1120 760 M1190 860 L1160 760 M1140 860 L1140 760", "none", "#2a1a14", 7)
    b += glow(1140, 800, 150, "#ff9a3a", .5) + path("M1112 842 C1110 806 1136 810 1140 780 C1154 806 1172 812 1168 842 Z", "#ff8a28") + path("M1126 842 C1126 822 1140 820 1140 804 C1150 820 1156 826 1154 842 Z", "#ffd04a")
    b += path("M1060 740 C1060 790 1100 806 1140 806 C1180 806 1220 790 1220 740 Z", "#b8602c") + ell(1140, 740, 80, 14, "#d89a58") + ell(1140, 742, 66, 9, "#8a1c2c") + path("M1060 736 q-26 -4 -22 12", "none", "#b8602c", 8)
    b += path("M1140 720 C1120 660 1180 630 1150 560 C1130 520 1180 480 1160 440", "none", "#f4efe8", 18, op(.35))
    return b


# ------------------------------------------------------------------ 20l
def bent_tree(x, base, h, k, seed, lean=-16):
    return f'<g transform="translate({x} {base}) skewX({lean}) translate({-x} {-base})">{tree(x, base, h, leaf=k, seed=seed)}</g>'


def p_20l():
    b = vgrad(0, 0, W, 600, "#1c2430", "#3a4a58", "#a8a068")
    r = R(31)
    for i in range(14):
        b += ell(r.uniform(0, W), r.uniform(40, 300), r.uniform(150, 300), r.uniform(60, 130), r.choice(["#202a38", "#2a3646", "#18202c"]), op(.9))
    b += "".join(ell(200 + i * 220, 330 + (i % 2) * 20, 170, 40, "#d8d4b0", op(.55)) for i in range(8)) + glow(900, 420, 500, "#e8e0a0", .25)
    b += hill(560, "#44563a", 33, 20)
    ks = [("#2f4a2c", "#3a5a34", "#243e24"), ("#34502e", "#44683a", "#2a4428")]
    b += "".join(bent_tree(x, 640, 300 + (i % 3) * 50, ks[i % 2], 40 + i, -14 - (i % 3) * 3) for i, x in enumerate(range(60, 1600, 200)))
    b += "".join(path(f"M{x} {y} q{-r.uniform(30, 60):.0f} 6 {-r.uniform(70, 110):.0f} 30", "none", "#c8d8a0", 2, op(.35)) for x, y in ((r.uniform(200, 1500), r.uniform(450, 600)) for _ in range(30)))
    b += rect(0, 640, W, 260, "#2a2018") + vgrad(0, 640, W, 260, "#3c2c20", "#1a1210")
    b += back_man(420, 905, 1.6, "#e0dacb", raised=True)
    b += balustrade(690, 0, W, "#b0a490", "#7a6e5c", 70, 110)
    b += rect(0, 0, W, H, "#1a2230", 0, op(.15))
    return b


# ------------------------------------------------------------------ 20n
def p_20n():
    b = vgrad(0, 0, W, 600, "#8ab0cc", "#f2d8a8", "#f4b078")
    b += sky_clouds(8, 120, 360, 5, "#f8d8c0", .7, 1.1) + glow(300, 460, 420, "#ffc080", .5)
    b += hill(560, "#6a7a4a", 9, 18) + "".join(tree(x, 640, h, leaf=("#3d5a30", "#4c6a38", "#2f4a28"), seed=100 + i) for i, (x, h) in enumerate(((120, 330), (360, 260), (560, 300), (1500, 330))))
    b += rect(0, 650, W, 250, "#8a6038") + "".join(line(0, 700 + i * 50, W, 700 + i * 50, "#6a4628", 3) for i in range(5))
    # house wall with an open door
    b += rect(980, 0, 620, 650, "#cdb88c") + rect(1004, 150, 250, 500, "#2a1a14") + rect(1020, 166, 218, 484, "#ffd890") + glow(1130, 400, 360, "#ffd890", .5)
    b += rect(1290, 120, 220, 300, "#e8dcc0", 4) + vgrad(1306, 136, 188, 268, "#ffd2a0", "#f0a870") + line(1400, 136, 1400, 404, "#e8dcc0", 7) + line(1306, 270, 1494, 270, "#e8dcc0", 7)
    b += "".join(rect(x, 0, 36, 660, "#f0e8d6", 2) + rect(x - 8, 640, 52, 14, "#d8cfba") for x in (60, 620))
    b += rect(0, 0, W, 60, "#d8cfba") + rect(0, 60, W, 14, "#a89a7c")
    b += natalie(1130, 760, 1.45, 1, arm=[(10, 70), (30, 120)], arm2=[(6, 70), (14, 124)], style="bun")
    # the tea table
    b += table(540, 720, 300, 130, "#f0e8d6") + samovar(480, 724, .75) + cup(580, 724, .9) + cup(630, 730, .8)
    b += chair(300, 880, 1.3, "#8a6a3a", 1) + chair(760, 880, 1.3, "#8a6a3a", -1)
    b += vit(300, 870, 1.25, 1, sit=True, arm=[(30, 60), (60, 40)], arm2=[(20, 70), (50, 50)], tilt=-8) + g(rect(-6, -28, 50, 38, "#ece4d0", 2) + rect(-2, -22, 42, 10, "#c0392b") + rect(-2, -6, 42, 6, "#3a5a8a"), 380, 670, 1.1, 1)
    b += glow(1130, 700, 260, "#ffd890", .25)
    return b


# ------------------------------------------------------------------ 20p
def p_20p():
    b = vgrad(0, 0, W, 560, "#2f6e6c", "#7aa88a", "#f0c880", "#f08a58")
    b += glow(960, 560, 560, "#ff9a50", .55) + "".join(ell(300 + i * 280, 360 + (i % 2) * 70, 200, 12, "#e8a878", op(.5)) for i in range(6))
    b += path("M390 160 A60 60 0 1 0 450 232 A44 52 -20 1 1 390 160 Z", "#f8f0c0") + glow(420, 200, 120, "#f8f0c0", .35)
    b += hill(540, "#6a7a50", 5, 10) + rect(0, 550, W, 350, "#7a7a42")
    b += vgrad(0, 548, W, 352, "#8a8a44", "#3a4a28") + tufts(51, 560, 880, 110, "#5a6a30")
    b += path("M150 900 L620 900 L950 548 L920 548 Z", "#a8a068") + path("M150 900 L250 900 L930 548 L920 548 Z", "#7a7048", e=op(.7))
    b += path("M610 900 L720 900 L960 548 L950 548 Z", "#c88a58", e=op(.5))
    # row of white huts glowing red
    for i, t in enumerate((.2, .35, .52, .72, .95)):
        x, y, w = 940 + 560 * t * 1.0, 548 + 205 * t, 150 * t
        b += g(rect(-w / 2, -w * .5, w, w * .5, "#f6c0a0") + rect(-w / 2, -w * .5, w * .22, w * .5, "#e07a58", 0, op(.8)) + path(f"M{-w*.6:.0f} {-w*.5:.0f} L0 {-w*.9:.0f} L{w*.6:.0f} {-w*.5:.0f} Z", "#6a4a34") + rect(w * .02, -w * .38, w * .22, w * .2, "#4a3a3a") + ell(0, 0, w * .6, w * .05, "#00000030"), x, y, 1)
    b += rect(920, 548, 4, 0, "#000")
    # the walker with a stick
    f = vit(0, 0, 1, 1, coat="#3a4a5a", arm=[(14, 66), (22, 116)], arm2=[(-8, 62), (4, 112)]) + line(22, -146, 46, 2, "#5a3a24", 5)
    b += ell(480, 826, 56, 9, "#00000040") + g(f, 480, 826, .8, -1)
    b += rect(0, 0, W, H, "#ff8a50", 0, op(.05))
    return b


# ------------------------------------------------------------------ 20q
def cloud_heap(cx, cy, s, seed, col="#cfd6d8"):
    r = R(seed)
    b = ""
    for _ in range(14):
        b += ell(cx + r.uniform(-1, 1) * 220 * s, cy + r.uniform(-.8, .5) * 90 * s, r.uniform(70, 130) * s, r.uniform(36, 66) * s, col, op(f"{r.uniform(.5, .85):.2f}"))
    for _ in range(8):
        b += ell(cx + r.uniform(-1, 1) * 200 * s, cy + r.uniform(-.9, 0) * 90 * s - 20 * s, r.uniform(50, 90) * s, r.uniform(20, 36) * s, "#f4f6f0", op(.35))
    return b


def p_20q():
    b = vgrad(0, 0, W, 640, "#0a1220", "#26354a", "#3e5260")
    b += stars(17, 40, 200)
    b += cloud_heap(300, 380, 1.3, 2, "#aab6bc") + cloud_heap(1180, 300, 1.5, 3, "#a2afb6") + cloud_heap(820, 470, 1.1, 4, "#98a6ae")
    b += glow(860, 220, 300, "#d8e8e8", .3)
    b += path("M860 140 A82 82 0 1 0 900 288 A62 76 -8 1 1 860 140 Z", "#e8efe8") + path("M846 196 q-14 10 -4 22 q-8 6 0 12", "none", "#cdd8d4", 4, op(.6)) + circ(870, 220, 3, "#aab6b0")
    b += glow(870, 230, 140, "#e8f0e8", .35)
    b += "".join(ell(60 + i * 150, 640 + (i % 3) * 14, 150, 110 + (i % 2) * 30, c) for i, c in enumerate(("#0c1a18", "#0f2220", "#0a1614", "#102824") * 3))
    r = R(5)
    b += "".join(ell(r.uniform(0, W), r.uniform(560, 700), r.uniform(18, 40), r.uniform(6, 12), "#8ad6c4", op(f"{r.uniform(.1, .35):.2f}")) for _ in range(60))
    b += rect(0, 700, W, 200, "#1c140e") + rect(0, 700, W, 14, "#3a2a1e")
    b += chair(1180, 880, 1.4, "#5a4a36", 1) + vit(1100, 880, 1.4, 1, coat="#1a1a24", sit=True, seat=None, arm=[(30, 70), (60, 80)], tilt=-6) if False else ""
    b += vit(520, 880, 1.45, -1, coat="#0e0e16", sit=True, seat="#3a2c20", arm=[(30, 70), (62, 78)], arm2=[(20, 70), (50, 90)], tilt=-4)
    b += rect(0, 770, W, 130, "#140c08", 0, op(.5)) + balustrade(760, 0, W, "#2e2a30", "#1a181e", 70, 60)[:0]
    b += rect(0, 710, 200, 190, "#0c0806", 0, op(.5))
    return b


# ------------------------------------------------------------------ 20s
def p_20s():
    b = rect(0, 0, W, H, "#0a1420") + vgrad(0, 640, W, 260, "#101c28", "#060a10")
    r = R(66)
    for wx in (130, 610, 1090):
        wy, ww, wh = 110, 380, 460
        b += rect(wx - 18, wy - 18, ww + 36, wh + 36, "#c8f0e8", 4, op(.5)) + vgrad(wx, wy, ww, wh, "#e4fff6", "#8adcd0", "#4aa8a8")
        for _ in range(5):
            tx = r.uniform(wx + 40, wx + ww - 40)
            b += path(f"M{tx:.0f} {wy+wh} C{tx+40:.0f} {wy+wh-180} {tx-60:.0f} {wy+wh-260} {tx+30:.0f} {wy+wh-340}", "none", "#0c2a28", r.uniform(10, 22)) + "".join(ell(tx + r.uniform(-80, 80) + 30, wy + wh - r.uniform(240, 400), r.uniform(36, 64), r.uniform(14, 26), "#0c2a28", f'transform="rotate({r.uniform(-30,10):.0f} {tx:.0f} {wy+wh-300})"') for _ in range(3))
        b += "".join(line(wx + ww * i / 3, wy, wx + ww * i / 3, wy + wh, "#0e1c24", 8) for i in (1, 2)) + "".join(line(wx, wy + wh * j / 4, wx + ww, wy + wh * j / 4, "#0e1c24", 8) for j in (1, 2, 3))
        b += rect(wx - 18, wy - 18, ww + 36, wh + 36, "none", 0, 'stroke="#0e1c24" stroke-width="16"') + rect(wx - 30, wy + wh + 18, ww + 60, 22, "#1a2a34")
    # sheet of light on the floor
    b += "".join(path(f"M{wx} 700 L{wx+380} 700 L{wx+500} 900 L{wx-120} 900 Z", "#7ae0d0", e=op(.10)) for wx in (130, 610, 1090))
    # curtains blown
    b += path("M1480 80 C1380 200 1520 330 1400 500 C1360 600 1440 640 1420 720 L1600 720 L1600 80 Z", "#9ad8cc", e=op(.35))
    b += path("M20 80 C110 190 40 330 150 470 L20 560 Z", "#9ad8cc", e=op(.3))
    # the casement being pulled shut
    b += path("M990 104 L1040 150 L1040 540 L990 584 Z", "#0e1c24") + path("M1000 120 L1030 156 L1030 530 L1000 570 Z", "#8adcd0", e=op(.5))
    b += sofa(1330, 900, 340, "#1a2a34", -1)
    b += vit(790, 900, 1.6, -1, coat="#cfeee6", style="short", arm=[(-30, -10), (-50, -80)], arm2=[(-20, -20), (-44, -90)], moust="#101418") if False else vit(870, 900, 1.6, -1, coat="#9cd8ce", arm=[(20, -10), (50, -70)], arm2=[(10, -4), (40, -84)])
    b += rect(0, 0, W, H, "#0a2030", 0, op(.12))
    return b


# ------------------------------------------------------------------ 20t
def p_20t():
    b = vgrad(0, 0, W, 900, "#171c2a", "#2a3242", "#4a5262")
    b += rect(0, 560, W, 340, "#9aa4b4", 0, op(.55)) + vgrad(0, 560, W, 340, "#8c97aa", "#c8d0dc")
    for x, w, h in ((40, 280, 380), (330, 220, 300), (1230, 250, 350), (1470, 220, 420)):
        b += rect(x, 560 - h, w, h, "#232838", 0, op(.8)) + "".join(rect(x + 24 + (k % 3) * 74, 560 - h + 40 + (k // 3) * 80, 40, 52, "#e8b860", 0, op(.35)) for k in range(0, 9, 2))
    for x, y, sc in ((420, 380, 1.4), (800, 330, 1.0), (1160, 360, 1.3), (1000, 460, 1.8)):
        b += glow(x, y, 120 * sc, "#ffd27a", .75) + rect(x - 3, y, 6, 200 * sc / 1.2, "#2a2a34", 0, op(.5))
    # the cab sleigh
    b += horse(1130, 780, .78, 1, "#4a3022")
    b += path("M560 770 C620 770 840 770 960 770 C990 770 990 740 960 740", "none", "#1c1c24", 9) + path("M880 740 L1020 700", "none", "#1c1c24", 6)
    b += vit(660, 706, 1.0, 1, coat="#6a6a74", sit=True, cap=True, arm=[(18, 60), (30, 50)]) + man(840, 700, .98, 1, coat="#4a3a2c", hair="#8a7a66", style="short", beard=("#8a7a66", 40), sit=True, arm=[(30, 60), (70, 40)])
    b += path("M520 690 C520 640 560 620 600 620 L930 640 L960 700 L960 760 L560 770 C530 770 520 740 520 690 Z", "#1e1e28") + path("M540 690 C545 650 572 634 600 634 L920 652 L944 700 L540 700 Z", "#2c2c3a")
    b += path("M560 760 C640 772 800 772 950 760", "none", "#d8dce4", 10, op(.5))
    # whirling snow
    r = R(88)
    b += "".join(line(x, y, x - r.uniform(30, 90), y + r.uniform(10, 40), "#f0f4fa", r.uniform(2, 5), op(f"{r.uniform(.2, .75):.2f}")) for x, y in ((r.uniform(0, W + 200), r.uniform(0, H)) for _ in range(260)))
    b += snowfall(89, 150, .9) + rect(0, 0, W, H, "#cdd6e4", 0, op(.12))
    return b


# ------------------------------------------------------------------ 20v
def p_20v():
    b = vgrad(0, 0, W, 520, "#6aa4dc", "#c2dcee", "#f4f0d6")
    b += sky_clouds(14, 60, 260, 5, "#fff", .85, 1.1)
    b += hill(470, "#9ab876", 15, 14) + vgrad(0, 500, W, 400, "#90b45a", "#4e7a34") + tufts(16, 640, 860, 40, "#6a9a40")
    b += "".join(tree(x, 700, h, leaf=("#6a9a4a", "#7ab05a", "#4e8038"), seed=110 + i) for i, (x, h) in enumerate(((90, 400), (230, 300), (1500, 360))))
    # house, porch with columns, steps
    b += rect(760, 80, 840, 640, "#e6d8b0") + rect(760, 60, 840, 30, "#7a5a3a") + rect(1010, 190, 190, 440, "#2a1a14") + rect(1024, 204, 162, 420, "#4a3a34") + glow(1105, 400, 140, "#6a5a4a", .5)
    b += rect(1260, 160, 240, 260, "#f6f0e0", 4) + vgrad(1274, 174, 212, 232, "#9ac4dc", "#d8e8e0") + line(1380, 174, 1380, 406, "#f6f0e0", 6)
    b += rect(640, 90, 1000, 36, "#f6f0e0") + "".join(rect(x, 126, 32, 540, "#f6f0e0", 3) + rect(x - 6, 650, 44, 18, "#d8d0bc") for x in (700, 1260)) + rect(620, 660, 1000, 26, "#b8aa88")
    b += rect(620, 686, 1000, 20, "#cdbf9c") + rect(560, 706, 1100, 22, "#d8ccac") + rect(0, 728, W, 172, "#c8b080") + vgrad(0, 728, W, 172, "#cdb88a", "#9a8458")
    # lilacs in bloom
    for x in (560, 1500):
        b += "".join(ell(x + (i % 5 - 2) * 44, 640 - (i // 5) * 40 + (i % 2) * 10, 44, 38, c) for i, c in enumerate(("#a888c8", "#b89ad4", "#8a6aa8", "#c4a8dc") * 3)) + rect(x - 8, 650, 16, 60, "#3a2a1e")
    b += ell(700, 880, 700, 20, "#00000022")
    b += peasant_msg(340, 876, 1.45, 1) + father(760, 740, 1.4, -1, arm=[(20, 50), (6, 24)], arm2=[(-4, 40), (12, 40)])
    b += vit(1110, 640, 1.05, -1, coat=STU, arm=[(10, 70), (4, 110)])
    b += rect(0, 0, W, H, "#fff4c0", 0, op(.06))
    return b


def peasant_msg(x, y, s=1.0, flip=1):
    f = man(0, 0, 1, 1, coat="#7a7a5c", trousers="#3a3a30", hair="#6a4a30", style="short", arm=[(36, 40), (80, 30)], arm2=[(-4, 60), (6, 110)])
    f += path("M-24 -250 C-24 -282 32 -284 34 -250 Z", "#3a3a30") + rect(-28, -256, 66, 10, "#3a3a30", 3) + rect(70, -4, 32, 22, "#f6f2e6", 1) + path("M70 18 L102 18 L102 22 L70 22 Z", "#c8c4b8")
    return g(f.replace("rect", "rect"), x, y, s, flip)


# ------------------------------------------------------------------ 20x
def p_20x():
    b = wall("#e6d8b0", "#dccca0", "#9a7a50", 650)
    b += rect(0, 0, W, 90, "#f0e8d2", 0, op(.5)) + "".join(circ(40 + i * 96, 120 + (i % 2) * 140, 10, "#c8a870", op(.5)) for i in range(17))
    b += rect(1100, 70, 400, 440, "#f6f0e0", 5) + vgrad(1118, 88, 364, 404, "#a8d0ec", "#e8f0dc") + line(1300, 88, 1300, 492, "#f6f0e0", 9) + line(1118, 290, 1482, 290, "#f6f0e0", 9)
    b += "".join(ell(1150 + i * 60, 460 + (i % 2) * 16, 50, 52, c) for i, c in enumerate(("#6a9a50", "#7ab05a", "#5a8a44"))) + rect(1080, 510, 440, 18, "#f0e8d6", 3)
    b += path("M1090 60 C1130 200 1100 330 1120 520 L1030 520 L1030 60 Z", "#f4efe6", e=op(.9)) + glow(1300, 360, 520, "#fff6d0", .35)
    b += path("M1100 520 L1500 520 L1580 900 L1000 900 Z", "#fff0c0", e=op(.22)) + rug(680, 840, 620, "#7a4a3a")
    # door on the left with the old servant
    b += rect(150, 130, 190, 520, "#2a1a14") + rect(166, 146, 158, 504, "#6a4a34") + path("M166 146 L300 170 L300 630 L166 650 Z", "#4a3224")
    b += man(250, 640, 1.18, 1, coat="#4a5a4c", trousers="#2a2a2a", hair="#b8bcb0", style="short", beard=("#b8bcb0", 46), wide=1.05, arm=[(10, 60), (-2, 110)], arm2=[(-6, 60), (4, 114)])
    # cradle
    b += rect(820, 690, 220, 14, "#6a4a2a", 5) + path("M830 690 C830 640 1030 640 1030 690 Z", "#8a6a3a") + path("M846 690 C846 656 1014 656 1014 690 Z", "#f0e8d8") + ell(990, 662, 30, 14, "#f6f2e6") + path("M810 704 Q930 760 1050 704", "none", "#4a2e1c", 10)
    b += vit(570, 900, 1.5, 1, coat=STU, tilt=14, arm=[(10, 70), (4, 118)], arm2=[(8, 64), (2, 116)])
    # Gasha with the baby
    gf = woman(0, 0, 1, 1, dress="#6a5a68", hair="#1c1418", style="bun", sit=True, seat="#8a6a3a", arm=[(26, 50), (42, 70)], arm2=[(22, 56), (40, 82)], collar="#d8d0c0")
    gf += g(ell(0, 0, 40, 18, "#f6f0e2") + circ(-24, -2, 15, "#d8a888") + ell(10, 8, 28, 10, "#e8e0cc"), 38, -156, 1, 1, 'transform-origin="0 0"') if False else ell(44, -138, 40, 20, "#f6f0e2") + circ(14, -144, 15, "#c89878") + path("M2 -150 C6 -160 20 -160 26 -150 Z", "#2a1a14")
    b += g(gf, 1020, 880, 1.45, -1)
    return b


# ------------------------------------------------------------------ 20y
def p_20y():
    b = vgrad(0, 0, W, 520, "#3a4a72", "#8a88a8", "#e8b890")
    b += sky_clouds(18, 90, 300, 6, "#b8a8c0", .6, 1.3)
    b += hill(520, "#2c3a34", 19, 12) + vgrad(0, 520, W, 380, "#1e2c26", "#0c1612")
    b += "".join(tree(x, 640, h, trunk="#1a1210", leaf=("#1f3828", "#26442e", "#183024"), seed=120 + i) for i, (x, h) in enumerate(((100, 420), (330, 330), (1480, 400), (1250, 300))))
    b += rect(440, 40, 1160, 640, "#d0bfa0") + rect(440, 30, 1160, 24, "#7a5a3a")
    b += rect(520, 150, 250, 480, "#2a1a14") + rect(534, 164, 222, 466, "#ffd890") + glow(640, 400, 380, "#ffd890", .45)
    b += rect(1180, 140, 240, 280, "#e8dcc0", 4) + rect(1194, 154, 212, 252, "#ffc878") + line(1300, 154, 1300, 406, "#e8dcc0", 6)
    b += rect(380, 60, 1260, 34, "#ece4d2") + "".join(rect(x, 94, 30, 590, "#ece4d2", 3) for x in (400, 1000, 1580))
    b += rect(340, 680, 1300, 26, "#a89a7c") + vgrad(340, 706, 1300, 200, "#5a4630", "#2a2018") + rect(300, 706, 1300, 20, "#6a5a40")
    b += path("M340 740 C700 720 1100 730 1600 740 L1600 790 C1100 780 700 770 340 790 Z", "#ffd890", e=op(.18))
    b += ell(900, 760, 380, 18, "#f0c070", op(.22)) + path("M300 900 L1600 900 L1600 800 C1100 790 700 800 300 820 Z", "#3a2e22")
    b += maid_lamp(760, 880, 1.5) + natalie(1060, 880, 1.55, 1, dress="#4a8060", arm=[(34, 40), (82, 46)], arm2=[(30, 50), (76, 56)])
    b += glow(1000, 500, 420, "#ffd890", .18)
    return b


def maid_lamp(x, y, s=1.0):
    f = woman(x, y, s, 1, dress="#7a5a4a", hair="#5a3a22", style="scarf", arm=[(22, -24), (40, -64)], arm2=[(-6, 58), (12, 100)])
    return f + lamp_glass(x + 40 * s, y + (-252 - 98) * s, 1.15 * s / 1.5 * 1.5)


# ------------------------------------------------------------------ 20z
def p_20z():
    b = wall("#4a3228", "#402a20", "#2a1810", 660)
    b += rect(0, 0, W, 900, "#1a0e0a", 0, op(.35))
    # corner with the unlit red icon-lamp and a sideboard
    b += rect(1360, 150, 190, 250, "#2a1a14", 4) + rect(1374, 164, 162, 222, "#8a6a22") + circ(1455, 220, 28, "#b8906a") + rect(1428, 250, 54, 100, "#6a2a2c") + ell(1455, 120, 14, 22, "#7a1a1a") + line(1455, 0, 1455, 100, "#2a1a14", 3)
    b += rect(1300, 560, 300, 150, "#3a2216", 5) + "".join(rect(1320 + i * 52, 520, 22, 40, "#c8d8e0", 3, op(.6)) for i in range(5))
    b += glow(800, 330, 760, "#ffc873", .55) + line(800, 0, 800, 150, "#17121a", 5) + path("M730 260 L870 260 L930 160 L670 160 Z", "#d8884c") + rect(670, 154, 260, 10, GOLD) + ell(800, 264, 70, 10, "#fff0c0") + circ(800, 150, 12, GOLD)
    # the man across the table in shadow
    f = man(0, 0, 1, 1, coat="#14121a", trousers="#0e0c12", hair="#0e0a0c", style="short", moust="#0e0a0c", sit=True, arm=[(30, 70), (70, 70)], tilt=6)
    b += g(f, 360, 900, 1.5, 1) + g(path("M-50 -330 C-20 -420 50 -420 70 -330 Z", "#ffd890", e=op(.12)), 360, 900, 1.5, 1)
    # Natalie, in green, raising her face
    nf = woman(0, 0, 1, 1, dress=GREEN, hair=NAT_H, style="bun", sit=True, seat="#5a3a24", arm=[(14, 70), (34, 100)], arm2=[(10, 76), (30, 106)], tilt=-10)
    nf += f'<g transform="rotate(-10 5 -238)">' + ell(19, -262, 3.6, 4.6, INK) + path("M13 -268 q6 -5 12 -1", "none", INK, 2) + ell(14, -250, 9, 2, "#c0786a", op(.55)) + "</g>"
    b += g(nf, 1130, 880, 1.5, -1)
    b += table(790, 640, 800, 230, "#f4eee0") + g(rect(-24, -8, 48, 8, "#8a6a28", 2) + rect(-3, -30, 6, 24, "#8a6a28") + rect(-18, -36, 36, 8, "#8a6a28", 3), 700, 640, 1.2) + glow(700, 600, 80, "#6aa8ff", .35) + path("M692 612 C696 596 704 596 708 612 Z", "#9ac4ff")
    b += g(path("M-40 0 L40 0 L34 -70 L-34 -70 Z", "#b8602c") + ell(0, -72, 34, 8, "#d89a58") + path("M34 -50 q26 -4 22 24", "none", "#b8602c", 8) + path("M-34 -52 L-60 -64", "none", "#b8602c", 8), 700, 600, .9) if False else ""
    b += g(path("M-36 0 L36 0 L30 -64 L-30 -64 Z", "#c88a4a") + ell(0, -66, 30, 8, "#e0a860") + path("M30 -50 q24 -4 20 22", "none", "#c88a4a", 8) + path("M-30 -52 L-54 -62", "none", "#c88a4a", 8), 700, 560, 1)
    b += "".join(cup(x, 660, 1.2) for x in (470, 560, 960)) + "".join(ell(x, 672, 34, 7, "#e8e4ec") for x in (470, 560, 960)) + plate(1090, 660, "#c88a3a", .9)
    return b


# ------------------------------------------------------------------ 20aa
def p_20aa():
    b = vgrad(0, 0, W, 560, "#070c18", "#17243a", "#2a3a50")
    b += stars(19, 70, 360) + glow(360, 540, 520, "#d8e8f0", .3) + circ(360, 540, 80, "#f6f2d8") + circ(360, 540, 80, "none", 'stroke="#fff" stroke-width="4" opacity=".4"')
    b += rect(0, 520, W, 380, "#0c1812") + vgrad(0, 560, W, 340, "#122a1e", "#06100c")
    # moonlit clearing: glassy bright patches and dappled shade
    r = R(23)
    b += "".join(ell(r.uniform(300, 1500), r.uniform(700, 880), r.uniform(70, 200), r.uniform(12, 30), "#c8e4dc", op(f"{r.uniform(.1, .28):.2f}")) for _ in range(18))
    b += "".join(ell(r.uniform(0, W), r.uniform(640, 890), r.uniform(60, 170), r.uniform(14, 34), "#030806", op(f"{r.uniform(.3, .6):.2f}")) for _ in range(18))
    # apple trees behind the moon, blossoming-leafy, silver edges
    for x, h, sd in ((90, 380, 1), (640, 330, 2), (40, 460, 3)):
        b += tree(x, 700, h, trunk="#120c08", leaf=("#0e1e1a", "#14291f", "#0a1814"), seed=sd + 130) + "".join(circ(x + r.uniform(-140, 140), 700 - h * .68 + r.uniform(-90, 90), r.uniform(2, 4), "#cfe8e0", op(.5)) for _ in range(14))
    b += "".join(tree(x, 720, h, trunk="#120c08", leaf=("#0e1e1a", "#14291f", "#0a1814"), seed=sd + 140) for x, h, sd in ((1500, 460, 1), (1380, 330, 2)))
    # the rotunda: wooden columns, a low dome, a window, bed and armchair glimpsed
    cx, base = 1000, 800
    b += ell(cx, base + 10, 380, 26, "#000", op(.5)) + rect(cx - 330, base - 70, 660, 70, "#3a2c22") + rect(cx - 350, base - 80, 700, 18, "#4a3a2e")
    b += rect(cx - 310, base - 360, 620, 290, "#1c1a22") + rect(cx - 150, base - 330, 300, 250, "#e8c880") + glow(cx, base - 220, 340, "#ffd890", .35)
    b += rect(cx - 90, base - 290, 180, 170, "#faf0d0", 3) + line(cx, base - 290, cx, base - 120, "#3a2c22", 6) + line(cx - 90, base - 210, cx + 90, base - 210, "#3a2c22", 6)
    b += path(f"M{cx-60} {base-292} C{cx-30} {base-250} {cx-70} {base-200} {cx-60} {base-120} L{cx-96} {base-120} L{cx-96} {base-292} Z", "#e8e4ea", e=op(.85))
    b += path(f"M{cx-250} {base-120} L{cx-110} {base-120} L{cx-110} {base-72} L{cx-250} {base-72} Z", "#5a3a4a") + rect(cx - 250, base - 100, 40, 28, "#e8e0d2", 6)
    b += path(f"M{cx+110} {base-140} L{cx+230} {base-140} L{cx+230} {base-72} L{cx+110} {base-72} Z", "#4a3a2e") + rect(cx + 110, base - 220, 28, 82, "#4a3a2e", 6)
    b += "".join(rect(cx - 330 + i * 106, base - 372, 22, 304, "#cfc4a8", 3) + rect(cx - 336 + i * 106, base - 76, 34, 12, "#a89c80") for i in range(7))
    b += rect(cx - 360, base - 388, 720, 26, "#a89c80") + path(f"M{cx-380} {base-388} L{cx} {base-520} L{cx+380} {base-388} Z", "#2a2630") + path(f"M{cx-380} {base-388} L{cx} {base-520} L{cx-180} {base-388} Z", "#cfe0e8", e=op(.18)) + rect(cx - 6, base - 560, 12, 50, "#2a2630")
    b += "".join(ell(cx + r.uniform(-340, 340), base + r.uniform(30, 90), r.uniform(50, 130), r.uniform(8, 16), "#c8e4dc", op(.18)) for _ in range(6))
    b += "".join(rect(0, y, W, 6, "#0a0a14", 0, op(.0)) for y in (0,))
    return b


PICS = {
    "20a_student_cap_summer": p_20a, "20c_supper_by_the_lamp": p_20c, "20d_night_at_the_open_window": p_20d, "20e_candle_on_the_threshold": p_20e,
    "20g_the_uhlans_study": p_20g, "20h_breakfast_and_daydream": p_20h, "20i_balcony_in_the_sun": p_20i, "20j_shuttered_afternoon": p_20j,
    "20k_summer_routine": p_20k, "20l_storm_cloud_balcony": p_20l, "20n_green_dress_on_the_balcony": p_20n, "20p_highway_at_sunset": p_20p,
    "20q_moon_and_clouds": p_20q, "20s_green_lightning": p_20s, "20t_blizzard_voronezh": p_20t, "20v_the_telegram": p_20v,
    "20x_gasha_and_the_child": p_20x, "20y_lamp_on_the_porch": p_20y, "20z_the_dining_room_talk": p_20z, "20aa_the_rotunda_at_night": p_20aa,
}
FX = {"20t_blizzard_voronezh": "snow", "20e_candle_on_the_threshold": "flicker", "20d_night_at_the_open_window": "flicker"}

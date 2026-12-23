"""Illustrations K=8 of Dark Avenues: The Swing, Clean Monday, The Chapel, In Judea in Spring, A Night's Lodging."""
import math
from cast import *

FX = {"37a_moscow_winter_dusk": "snow", "37q_convent_procession": "snow", "37n_night_flat_door_ajar": "flicker",
      "37j_egorovs_tavern": "flicker", "37r_chronicle_by_lamplight": "flicker", "40c_smoky_kitchen": "flicker",
      "37h_novodevichy_dusk": "snow"}


# ------------------------------------------------------------ local helpers
def tan(s, col="#b07c58", col2="#946248"):
    return s.replace(SKIN, col).replace(SKIN2, col2)


def haze(seed, n, x0, x1, y0, y1, col="#d8c8b0", o=.07, rx=(80, 200)):
    r = R(seed)
    return "".join(ell(r.uniform(x0, x1), r.uniform(y0, y1), r.uniform(*rx), r.uniform(rx[0] * .2, rx[1] * .35), col, op(f"{r.uniform(o*.5, o):.3f}")) for _ in range(n))


def fireflies(seed, n, x0, x1, y0, y1, cols=("#b890ff", "#ffc040"), s=1.0):
    r = R(seed)
    out = ""
    for _ in range(n):
        x, y, c = r.uniform(x0, x1), r.uniform(y0, y1), r.choice(cols)
        out += glow(x, y, 26 * s, c, .75) + circ(x, y, 3.2 * s, "#fffbe0", op(.9))
    return out


def lit_window(x, y, w, h, col="#ffc873", bars=True, frame="#2a1a14"):
    b = glow(x + w / 2, y + h / 2, max(w, h) * 1.1, col, .35) + rect(x - 5, y - 5, w + 10, h + 10, frame, 3) + vgrad(x, y, w, h, col, "#e89a48")
    if bars:
        b += line(x + w / 2, y, x + w / 2, y + h, frame, 4) + line(x, y + h * .45, x + w, y + h * .45, frame, 4)
    return b


def palm(x, base, h, col="#2e5a3c"):
    b = path(f"M{x-8} {base} Q{x+6} {base-h*.5:.0f} {x} {base-h:.0f} L{x+8} {base-h:.0f} Q{x+16} {base-h*.5:.0f} {x+10} {base} Z", "#4a3426")
    for a in range(-80, 90, 26):
        ex, ey = x + math.sin(math.radians(a)) * h * .55, base - h - math.cos(math.radians(a)) * h * .12 + abs(a) * .5
        b += path(f"M{x+4} {base-h:.0f} Q{x+4+(ex-x)*.5:.0f} {base-h-h*.28:.0f} {ex:.0f} {ey:.0f}", "none", col, 9) + path(f"M{x+4} {base-h:.0f} Q{x+4+(ex-x)*.5:.0f} {base-h-h*.22:.0f} {ex:.0f} {ey-6:.0f}", "none", "#3f7a52", 3)
    return b


def coral_tree(x, base, h, col="#b6b0bc", seed=1, w=14):
    r = R(seed)
    out = []

    def br(x0, y0, ang, ln, wd, d):
        x1, y1 = x0 + math.sin(ang) * ln, y0 - math.cos(ang) * ln
        out.append(line(x0, y0, x1, y1, col, wd))
        if wd > 3.2:
            out.append(line(x0 + 2, y0, x1 + 2, y1, "#f2eef4", max(1, wd * .3), op(.55)))
        if d > 0:
            for _ in range(2 if d > 1 else 3):
                br(x1, y1, ang + r.uniform(-.8, .8), ln * r.uniform(.6, .78), wd * .66, d - 1)
    br(x, base, r.uniform(-.1, .1), h * .32, w, 5)
    return "".join(out)


def snow_roof_dots(seed, n, x0, x1, y0, y1):
    return snowfall(seed, n, .7, x0, x1, y0, y1)


def fig_robe(x, y, s=1.0, flip=1, robe="#efe8d8", cloth="#f2ede0", beard=None, skin="#a8744c", sit=True, arm=None, hat=None):
    """Seated / standing figure in a long robe and a head cloth (Bedouins). Ground at 0."""
    b = ""
    if sit:
        b += path("M-70 0 C-80 -40 -50 -60 -30 -150 C-20 -190 20 -190 30 -150 C50 -60 80 -40 80 0 Z", robe)
        b += path("M-70 0 C-30 -18 40 -18 80 0 Z", "#00000030")
        hy = -214
    else:
        b += path("M-46 0 C-46 -80 -34 -150 -30 -240 C-20 -266 24 -266 30 -240 C40 -150 50 -80 56 0 Z", robe)
        hy = -300
    b += rect(-8, hy + 20, 16, 24, skin) + ell(0, hy, 22, 28, skin) + path(f"M18 {hy-6} L27 {hy+6} L17 {hy+10} Z", skin) + circ(11, hy - 4, 2.4, INK)
    if beard:
        b += path(f"M-4 {hy+10} C0 {hy+20} 14 {hy+18} 22 {hy+14} C28 {hy+38} 14 {hy+44} 6 {hy+46} C-6 {hy+40} -8 {hy+26} -4 {hy+10} Z", beard)
    b += path(f"M-28 {hy+34} C-34 {hy-14} -22 {hy-40} 0 {hy-42} C26 {hy-42} 34 {hy-16} 26 {hy-6} C16 {hy-16} 4 {hy-18} -8 {hy-6} L-12 {hy+34} Z", cloth)
    b += path(f"M-24 {hy-22} Q2 {hy-34} 28 {hy-20}", "none", "#1c1414", 5)
    sy = hy + 60
    a = arm or [(10, 50), (36, 66)]
    b += path(f"M-4 {sy} L{a[0][0]} {sy+a[0][1]} L{a[1][0]} {sy+a[1][1]}", "none", robe, 20) + circ(a[1][0], sy + a[1][1], 9, skin)
    return g(b, x, y, s, flip)


def pour_light(x, y, w, h, col="#ffe6a8", o=.18):
    return path(f"M{x} {y} L{x+w} {y} L{x+w*1.5:.0f} {y+h} L{x-w*.5:.0f} {y+h} Z", col, e=op(o))


# ------------------------------------------------------------ XXXVI  The Swing
def drawing_room_swing():
    b = vgrad(0, 0, W, 700, "#6a5a56", "#8a6a54") + rect(0, 0, W, 700, "#7a5a4a")
    b += "".join(rect(x, 0, 12, 640, "#6c4e40", 0, op(.5)) for x in range(20, W, 90))
    b += rect(0, 570, W, 70, "#00000028") + rect(0, 636, W, 10, "#3a241a")
    b += vgrad(0, 640, W, 260, "#4a2e22", "#1e120e") + "".join(line(800 + (x - 800) * .55, 640, x, H, "#000", 3, op(.25)) for x in range(-600, 2300, 150))
    # open balcony door onto the evening garden
    dx, dy, dw, dh = 920, 70, 330, 570
    b += rect(dx - 22, dy - 22, dw + 44, dh + 22, "#2a1a14", 6)
    b += vgrad(dx, dy, dw, dh - 60, "#e8a060", "#f4cf90", "#b8c0a8")
    b += glow(dx + dw * .6, dy + 330, 300, "#ffd890", .8)
    b += hill(dy + 400, "#5e7a58", 5, 18, W) .replace('<path', '<path clip-path="url(#dclip)"', 1) if False else ""
    b += rect(dx, dy + 340, dw, 230, "#4e6a48") + ell(dx + 80, dy + 340, 130, 90, "#3c5a3c") + ell(dx + 250, dy + 330, 120, 100, "#46624a") + ell(dx + 170, dy + 360, 90, 60, "#5a7650")
    b += ell(dx + 160, dy + 230, 60, 56, "#5a6e46") + rect(dx + 152, dy + 270, 16, 70, "#3a2a20")
    b += rect(dx, dy + dh - 70, dw, 70, "#6a5640") + line(dx + 20, dy + dh - 70, dx + dw - 20, dy + dh - 70, "#9a8460", 4)
    b += path(f"M{dx-22} {dy-22} L{dx+80} {dy-22} L{dx+40} {dy+dh} L{dx-22} {dy+dh} Z", "#d8c8a8", e=op(.9)) + path(f"M{dx+dw+22} {dy-22} L{dx+dw-90} {dy-22} L{dx+dw-50} {dy+dh} L{dx+dw+22} {dy+dh} Z", "#d8c8a8", e=op(.9))
    b += pour_light(dx + 40, dy + dh - 40, 240, 220, "#ffd890", .16)
    # piano with lid up, lamp, painter
    b += piano(500, 760, 1.5)
    b += path("M360 395 L700 395 L760 250 L420 250 Z", "#241a1e") + path("M360 395 L700 395 L700 410 L360 410 Z", "#120c0e")
    b += lamp(380, 380, .6, "#e8a050", True) if False else ""
    b += rect(150, 760, 120, 22, "#2a1a14", 4) + rect(160, 780, 12, 90, "#2a1a14") + rect(250, 780, 12, 90, "#2a1a14")
    b += man(210, 770, 1.3, 1, coat="#8a7458", trousers="#3a3040", hair="#4a2c1c", style="short", moust="#4a2c1c", sit=True, arm=[(38, 62), (118, 84)], arm2=[(20, 70), (104, 90)], seat="#2a1a14")
    # girl in the doorway, seen from behind
    b += g(woman(0, 0, 1, 1, dress="#3f62a8", hair="#241a1c", style="back", arm=[(-6, 70), (-4, 112)], arm2=[(6, 70), (6, 112)]), 1090, 640, 1.65)
    b += g(path("M-8 -300 C-14 -240 -10 -200 -16 -150 M8 -300 C14 -240 10 -200 16 -150", "none", "#241a1c", 9) + path("M-26 -118 q26 22 52 0", "none", "#e86a58", 6), 1090, 640, 1.65)
    # evening room warmth
    b += glow(560, 230, 340, "#ffc070", .25) + vgrad(0, 0, W, 900, "#00000000", "#00000000")
    b += rect(60, 120, 240, 300, "#2a1a14", 4) + rect(72, 132, 216, 276, "#6a7a58") + path("M72 340 Q150 240 220 300 T288 280 L288 408 L72 408 Z", "#46583e") + ell(170, 230, 40, 40, "#e8b878", op(.7))
    return b


# ------------------------------------------------------------ XXXVII  Clean Monday
def moscow_dusk():
    b = vgrad(0, 0, W, 560, "#59607c", "#8b8296", "#d8b8a0")
    b += glow(800, 470, 700, "#f0b890", .35)
    # far skyline
    r = R(37)
    for i in range(20):
        x = 380 + i * 42
        h = r.uniform(70, 150)
        b += rect(x, 520 - h, 46, h, "#4a4a64") + "".join(rect(x + 8 + k * 14, 520 - h + 14 + j * 24, 6, 10, "#ffc873", 0, op(.8)) for k in range(2) for j in range(int(h // 28)) if r.random() < .5)
    b += path("M820 380 L836 330 L852 380 Z", "#3c3c54") + rect(826, 380, 20, 140, "#3c3c54") + circ(836, 322, 8, "#c79a4a")
    # snowy street
    b += vgrad(0, 520, W, 380, "#9a98ac", "#c8c4d0") + path("M560 520 L1040 520 L1600 900 L0 900 Z", "#b6b2c4") + path("M700 520 L900 520 L1100 900 L300 900 Z", "#a8a4b8", e=op(.7))
    # left block with lit shops
    b += path("M0 60 L470 190 L470 560 L0 640 Z", "#4c4660") + path("M0 60 L470 190 L470 215 L0 95 Z", "#6a6280")
    for k in range(3):
        b += rect(30 + k * 12, 130 + k * 10, 70, 56, "#ffc873", 0, op(.35)) if k == 0 else ""
    for k in range(4):
        wx = 40 + k * 108
        b += rect(wx, 150 + k * 6, 56, 80, "#ffb860", 0, op(.55)) + line(wx + 28, 150 + k * 6, wx + 28, 230 + k * 6, "#2a2036", 4)
    b += rect(0, 400, 470, 190, "#3a3248")
    for k, c in enumerate(("#ffd080", "#ffc070", "#ffe090")):
        wx = 20 + k * 150
        b += glow(wx + 60, 500, 150, "#ffc873", .45) + rect(wx, 430, 120, 130, c) + rect(wx, 416, 120, 14, "#8a2a2a") + line(wx + 60, 430, wx + 60, 560, "#2a2036", 4)
        b += "".join(rect(wx + 10 + j * 26, 520, 18, 36, ("#c04040", "#e8d0a0", "#4a6a9a")[j % 3]) for j in range(4))
    # right block
    b += path("M1600 20 L1130 190 L1130 560 L1600 650 Z", "#463e5a") + path("M1600 20 L1130 190 L1130 215 L1600 55 Z", "#686080")
    for k in range(4):
        wx = 1500 - k * 100
        b += rect(wx, 150 + k * 10, 54, 80, "#ffb860" if k % 2 == 0 else "#3a3248", 0, op(.5)) + line(wx + 27, 150 + k * 10, wx + 27, 230 + k * 10, "#2a2036", 4)
    b += rect(1130, 410, 470, 190, "#3a3248")
    for k in range(3):
        wx = 1170 + k * 140
        b += glow(wx + 55, 500, 140, "#ffc873", .45) + rect(wx, 440, 110, 120, "#ffd890") + rect(wx, 426, 110, 14, "#2a5a6a") + line(wx + 55, 440, wx + 55, 560, "#2a2036", 4)
    # tram with green sparks, overhead wire
    b += line(0, 120, W, 190, "#1c1620", 2) + line(0, 138, W, 206, "#1c1620", 2)
    tx = 640
    b += rect(tx, 372, 300, 140, "#7a2a30", 8) + rect(tx, 372, 300, 22, "#3a1c20", 6) + rect(tx + 8, 512, 284, 12, "#1c1418")
    for k in range(6):
        b += rect(tx + 14 + k * 48, 404, 38, 52, "#ffd890") + glow(tx + 33 + k * 48, 430, 50, "#ffc873", .3)
    b += circ(tx + 60, 530, 18, "#1c1418") + circ(tx + 240, 530, 18, "#1c1418") + line(tx + 200, 372, tx + 290, 188, "#2a2026", 5)
    b += glow(tx + 290, 190, 90, "#68ff9a", .8) + circ(tx + 290, 190, 8, "#d8ffe0") + "".join(line(tx + 290, 190, tx + 290 + dx, 190 + dy, "#9affb8", 2.5) for dx, dy in ((26, 20), (-24, 26), (34, -8), (-36, 4), (12, 34)))
    # lamps
    for lx, ly, sc in ((470, 560, 1.2), (1150, 580, 1.2), (330, 800, 1.7), (1330, 820, 1.7)):
        b += glow(lx, ly - 270 * sc, 190 * sc, "#ffd890", .5) + rect(lx - 5 * sc, ly - 260 * sc, 10 * sc, 260 * sc, "#1c1620") + path(f"M{lx-16*sc:.0f} {ly-262*sc:.0f} L{lx+16*sc:.0f} {ly-262*sc:.0f} L{lx+12*sc:.0f} {ly-302*sc:.0f} L{lx-12*sc:.0f} {ly-302*sc:.0f} Z", "#ffe6a0")
    # sleigh and horse
    b += horse(900, 700, .62, -1, "#4a2c20")
    b += path("M980 690 q-20 0 -20 -22 L1160 668 q16 0 10 22 Z", "#2a1a22") + path("M960 700 Q960 726 990 726 L1180 726 Q1200 726 1186 704", "none", "#1c1418", 7) + rect(1040, 636, 70, 32, "#3a2a34", 8)
    b += man(1100, 690, .6, -1, coat="#2a2a38", hair="#2a2020", style="short", beard=("#2a2020", 30), sit=True, arm=[(-20, 70), (-60, 60)], arm2=[(-10, 60), (-40, 70)]).replace('translate(1100 690)', 'translate(1100 668)')
    # pedestrians in the dusk
    for px, py, sc, fl, cc in ((250, 840, 1.0, 1, "#2a2a3a"), (330, 760, .8, -1, "#3a2a34"), (560, 700, .55, 1, "#2a2a3a"), (1450, 860, 1.05, -1, "#2a303a"), (1240, 740, .7, 1, "#34283a"), (1010, 600, .4, -1, "#222")):
        if px in (330, 1240):
            b += woman(px, py, sc, fl, dress=cc, hair="#2a1c1c", style="scarf", arm=[(-4, 50), (-10, 90)])
        else:
            b += man(px, py, sc, fl, coat=cc, trousers="#201d28", hair="#3a2a20", style="short")
    b += snowfall(371, 70, .6)
    return b


def handsome_couple():
    b = vgrad(0, 0, W, 900, "#2a1620", "#4a2a2c", "#1e1016")
    b += glow(800, 80, 700, "#ffc070", .38)
    # chandelier
    b += line(800, 0, 800, 90, "#c79a4a", 4) + ell(800, 100, 120, 14, "#c79a4a") + "".join(glow(800 + k * 40, 90, 60, "#ffd890", .6) + circ(800 + k * 40, 90, 5, "#fff2c0") for k in range(-3, 4))
    # columns and mirrors
    for cx in (210, 1390):
        b += rect(cx - 36, 0, 72, 640, "#c8b090") + rect(cx - 46, 600, 92, 40, "#a89070") + rect(cx - 30, 0, 14, 640, "#e8dcc0", 0, op(.5))
    b += rect(330, 150, 940, 330, "#6a4a3a", 6) + vgrad(342, 162, 916, 306, "#4a3a3a", "#6a5040") + "".join(glow(420 + k * 150, 300, 70, "#ffd890", .35) for k in range(6))
    b += "".join(rect(470 + k * 200, 190, 60, 270, "#ffd890", 0, op(.08)) for k in range(4))
    # floor
    b += vgrad(0, 620, W, 280, "#3a2218", "#160c0a") + ell(800, 700, 700, 40, "#8a5a40", op(.2))
    # tables with diners, candles, palms
    for tx, ty, sc, sd in ((360, 600, .8, 1), (800, 560, .6, 2), (1240, 600, .8, 3), (590, 548, .5, 4), (1020, 548, .5, 5)):
        b += table(tx, ty, 190 * sc * 1.2, 130 * sc, "#e8e0cc") + candle(tx, ty - 6, .5 * sc * 1.2) + circ(tx - 40 * sc, ty - 14, 8 * sc, "#ffd0a0") + rect(tx + 24 * sc, ty - 36 * sc, 8 * sc, 32 * sc, "#2a4a2a")
        b += man(tx - 130 * sc, ty + 90 * sc, sc * .8, 1, coat="#222028", hair="#3a2a20", style="short", sit=True, arm=[(20, 60), (50, 60)], seat="#4a2a2a").replace("scale(", "scale(") if sd % 2 else ""
        b += woman(tx + 120 * sc, ty + 100 * sc, sc * .8, -1, dress=("#3a4a6a", "#6a3a4a", "#4a6a5a")[sd % 3], hair=("#c8a050", "#2a1c1c", "#7a4a2a")[sd % 3], style="bun", sit=True, seat="#4a2a2a")
    for px in (110, 1490, 560, 1060):
        b += palm(px, 700 if px in (110, 1490) else 640, 460 if px in (110, 1490) else 300) + rect(px - 40, 690 if px in (110, 1490) else 630, 80, 60 if px in (110, 1490) else 40, "#6a3a2a", 6)
    b += "".join(glow(x, 560, 100, "#ffc070", .3) for x in (360, 800, 1240))
    # the couple, from behind
    b += g(woman(0, 0, 1, 1, dress="#7a1830", hair="#120d12", style="back", arm=[(-8, 70), (-12, 108)], arm2=[(4, 70), (10, 108)]) + ell(2, -242, 29, 10, "#d9a98a") + path("M-14 -300 C-20 -240 -14 -190 -22 -150", "none", "#120d12", 11), 640, 1010, 2.2)
    b += g(man(0, 0, 1, 1, coat="#1e1e2a", hair="#2a1a14", style="back", arm=[(4, 70), (0, 118)], arm2=[(-6, 70), (-10, 118)], shirt="#d8d2c4"), 940, 1010, 2.2)
    b += rect(0, 0, W, 900, "#00000000")
    return b


def kettle_window():
    # room interior framing a big window; the city beyond
    b = vgrad(0, 0, W, 900, "#5a6888", "#9aa8be", "#cdd4de")
    b += glow(560, 330, 500, "#f2e8d8", .4)
    # Kremlin wall and towers on the left bank
    b += rect(60, 500, 620, 110, "#8a4a40") + "".join(rect(60 + i * 40, 484, 22, 22, "#8a4a40") for i in range(16))
    b += rect(170, 380, 74, 124, "#8a4a40") + path("M158 384 L207 290 L256 384 Z", "#6a4a52") + line(207, 290, 207, 252, "#c79a4a", 4)
    b += rect(420, 410, 60, 94, "#9a5046") + path("M410 414 L450 340 L490 414 Z", "#5a5a6a")
    b += rect(560, 440, 50, 64, "#9a5046") + path("M552 444 L585 392 L618 444 Z", "#5a5a6a")
    b += rect(300, 400, 80, 100, "#c8bca8") + ell(340, 396, 40, 36, "#e2c870") + line(340, 366, 340, 340, "#c79a4a", 4) + circ(340, 336, 6, "#c79a4a")
    b += ell(470, 392, 24, 20, "#d8b858") + ell(250, 450, 26, 22, "#d8b858")
    # frozen river and far bank
    b += vgrad(0, 610, W, 130, "#b8c4d6", "#9aa8c0") + path("M0 640 C400 620 900 660 1600 630 L1600 650 C900 680 400 640 0 664 Z", "#8a98b4", e=op(.6))
    # the white cathedral beyond the river
    b += rect(1010, 330, 330, 300, "#e2e6ee") + rect(1010, 330, 60, 300, "#c6ccda") + rect(1130, 230, 110, 110, "#e8ecf2") + ell(1186, 232, 90, 70, "#e8ecf2") + ell(1186, 176, 54, 44, "#e4c868") + line(1186, 134, 1186, 98, "#c79a4a", 6) + path("M1176 108 h20 M1186 98 v-4", "none", "#c79a4a", 5)
    for cx in (1040, 1336):
        b += ell(cx, 346, 36, 30, "#e8ecf2") + ell(cx, 310, 22, 20, "#e0c060")
    b += "".join(rect(1060 + k * 60, 480, 20, 84, "#c0c8d6") + path(f"M{1060+k*60} 480 q10 -22 20 0", "#c0c8d6") for k in range(5))
    # snowy roofs of the city
    b += "".join(path(f"M{x} 660 L{x+60} 610 L{x+130} 610 L{x+190} 660 Z", c) + rect(x + 10, 660, 170, 90, "#7a8098") for x, c in ((260, "#eef2f8"), (480, "#e6eaf2"), (700, "#f0f4fa")))
    b += rect(0, 740, W, 160, "#e6eaf0") + hill(740, "#dfe4ec", 8, 14)
    b += "".join(path(f"M{1000 + (i * 53) % 400} {200 + (i * 37) % 160} q8 -10 16 0 q8 -10 16 0", "none", "#2a2a38", 2.5) for i in range(14))
    b += rect(0, 700, W, 200, "#00000000")
    # window frame and sill, kettle on the sill
    b += rect(0, 0, W, 60, "#3a281e") + rect(0, 0, 70, 900, "#3a281e") + rect(1530, 0, 70, 900, "#3a281e") + rect(0, 760, W, 140, "#4a3426")
    b += rect(760, 0, 26, 760, "#3a281e") + rect(0, 380, W, 20, "#3a281e", 0, op(.0)) + rect(0, 740, W, 30, "#5a4232")
    b += path("M60 60 L760 60 L760 760 L60 760 Z", "none", "#2a1a14", 8)
    # curtains
    b += path("M0 0 L210 0 C170 260 220 520 150 900 L0 900 Z", "#8a4a58", e=op(.95)) + path("M1600 0 L1440 0 C1480 260 1430 520 1500 900 L1600 900 Z", "#8a4a58", e=op(.95))
    # copper kettle and glass
    k = path("M-70 0 C-84 -50 -60 -96 -20 -108 L30 -108 C70 -96 90 -50 76 0 Z", "#c8803a") + ell(0, -108, 34, 8, "#a8602a") + circ(0, -122, 10, "#4a2c1c") + path("M-60 -80 Q0 -150 70 -80", "none", "#4a2c1c", 8) + path("M70 -60 Q120 -90 104 -120", "none", "#c8803a", 14) + path("M-52 -76 C-60 -50 -52 -30 -44 -12", "none", "#f0c080", 8, op(.7))
    b += g(k, 330, 760, 1.5) + glow(330, 690, 120, "#ffc070", .18)
    b += rect(1100, 740, 130, 30, "#5a4232") + ell(1170, 740, 50, 8, "#e8e4da") + path("M1130 740 L1132 700 L1208 700 L1210 740 Z", "#f4f0e6", e=op(.8))
    return b


def gypsy_room():
    b = vgrad(0, 0, W, 900, "#3a1c1c", "#6a3a2a", "#2a1210")
    b += rect(0, 0, W, 640, "#7a3c2c") + "".join(rect(x, 0, 16, 640, "#6a3224", 0, op(.55)) for x in range(24, W, 100))
    b += rect(0, 590, W, 50, "#00000030") + vgrad(0, 640, W, 260, "#3a2218", "#160c0a")
    b += rect(560, 120, 480, 330, "#2a1a14", 4) + rect(572, 132, 456, 306, "#8a5a3c") + "".join(rect(600 + k * 110, 160, 70, 250, "#ffd890", 0, op(.08)) for k in range(4))
    b += lamp(300, 360, .8, "#d86a3a", True).replace('', '') if False else ""
    for lx in (330, 1270):
        b += glow(lx, 260, 380, "#ffc070", .5) + line(lx, 0, lx, 190, "#c79a4a", 4) + path(f"M{lx-60} 270 L{lx+60} 270 L{lx+30} 190 L{lx-30} 190 Z", "#d86a3a") + ell(lx, 272, 50, 10, "#ffe8a8")
    # chorus along the back wall
    cols = ("#c83a3a", "#2a5a9a", "#e8a838", "#7a3a8a", "#3a8a5a")
    for k in range(6):
        x = 470 + k * 120
        if k % 2 == 0:
            b += woman(x, 640, .86, 1, dress=cols[k % 5], hair="#120c10", style="scarf", arm=[(-4, 50), (10, 80)])
        else:
            b += man(x, 640, .86, 1, coat=("#a83a3a", "#2a3a6a", "#6a2a2a")[k % 3], hair="#120c10", style="short", moust="#120c10", shirt="#e8d8a0", arm=[(10, 60), (26, 82)])
    # old gypsy at the head of the chorus with the guitar
    b += man(330, 780, 1.45, 1, coat="#8a2a2a", trousers="#1c1418", hair="#d8d0c0", style="bald", moust="#d8d0c0", shirt="#e8d8a0", arm=[(34, 70), (90, 66)], arm2=[(30, 60), (60, 30)])
    gt = ell(0, 0, 70, 56, "#b86a2a") + ell(-56, 0, 44, 40, "#b86a2a") + circ(-10, 0, 20, "#2a1a14") + rect(30, -8, 190, 14, "#3a2418", 3) + rect(210, -14, 40, 26, "#2a1a14", 4) + path("M20 -30 Q70 -120 90 -170 M-40 -40 Q30 -120 90 -170", "none", "#3a8ad8", 6)
    b += g(gt, 450, 560, 1.0).replace('translate(450 560) scale(1.000 1.000)', 'translate(280 560) rotate(-26) scale(1.1 1.1)')
    b += woman(560, 790, 1.35, 1, dress="#b82a3a", hair="#120c10", style="scarf", arm=[(14, 50), (40, 70)]) + path("M520 560 Q580 620 640 570", "none", "#e8c040", 8)
    # table, bottles, guest
    b += table(1050, 700, 480, 160, "#e8dcc0") + "".join(rect(920 + k * 90, 596, 22, 100, c, 4) + rect(926 + k * 90, 572, 10, 30, c) for k, c in enumerate(("#2a5a3a", "#d8d0a0", "#2a5a3a"))) + "".join(circ(1140 + k * 60, 684, 11, "#f0e8d0") for k in range(3))
    b += woman(1290, 860, 1.6, -1, dress="#1c1218", hair="#2a1812", style="bun", sit=True, seat="#3a2218", tilt=-6, arm=[(30, 60), (20, 90)]).replace('<g transform="translate(1290 860) scale(-1.600 1.600)"', '<g transform="translate(1290 860) scale(-1.600 1.600)"')
    b += haze(371, 26, 0, W, 60, 700, "#e8d8c0", .09, (120, 340)) + haze(372, 12, 300, 1300, 200, 500, "#fff0d8", .07, (200, 400))
    b += path("M1210 440 q-20 -40 10 -70 q30 -30 0 -80", "none", "#e8e0d0", 6, op(.3))
    return b


def novodevichy_dusk():
    b = vgrad(0, 0, W, 620, "#6a7aa6", "#e8a868", "#ffd890")
    b += glow(1000, 520, 700, "#ffd070", .75) + circ(1000, 540, 56, "#fff0b8")
    b += ell(1000, 540, 300, 18, "#ffe8a0", op(.35))
    # blood-red brick wall with towers
    b += rect(0, 380, 900, 190, "#8a2e2e") + "".join(rect(x, 354, 34, 30, "#8a2e2e") for x in range(0, 900, 66))
    b += "".join(rect(x, 400, 20, 56, "#4a1a1c") + path(f"M{x} 400 q10 -14 20 0", "#4a1a1c") for x in range(60, 880, 130))
    b += rect(560, 230, 170, 340, "#9a3434") + path("M545 236 L645 130 L745 236 Z", "#e8e0d0") + rect(612, 300, 36, 70, "#3a1a1c") + path("M606 300 q24 -30 48 0", "#3a1a1c")
    b += rect(0, 490, 900, 80, "#6a2024", 0, op(.5))
    # golden church dome beyond
    b += rect(230, 270, 120, 140, "#e8dcc4") + ell(290, 260, 56, 52, "#d8b050") + line(290, 210, 290, 176, "#c79a4a", 4) + path("M280 188 h20", "none", "#c79a4a", 4)
    b += "".join(path(f"M{210+k*40} {200+(k%3)*30} q8 -9 16 0 q8 -9 16 0", "none", "#1c1620", 2.5) for k in range(10))
    # snow field
    b += vgrad(0, 560, W, 340, "#d8c6c0", "#8a8aa8", "#4a4a6a") + ell(1000, 590, 520, 30, "#ffe0a0", op(.35))
    # frosted trees
    for tx, tb, th, sd in ((130, 640, 520, 3), (430, 600, 360, 5), (1250, 610, 440, 7), (1480, 650, 560, 9), (880, 600, 260, 11)):
        b += coral_tree(tx, tb, th, "#a8a2b4", sd, 16)
    # crosses and graves with lamps
    r = R(21)
    for k in range(12):
        x = 80 + k * 125 + r.uniform(-20, 20)
        y = 700 + r.uniform(-10, 100) * (1 if k % 2 else .5)
        s = .6 + (y - 650) / 280
        b += g(rect(-5, -90, 10, 90, "#2a2230") + rect(-26, -68, 52, 9, "#2a2230") + ell(0, 4, 30, 8, "#ffffff", op(.5)) + ell(0, -92, 12, 4, "#fff", op(.8)), x, y, s)
        if k % 3 == 0:
            b += glow(x, y - 20 * s, 60 * s, "#ffb040", .8) + circ(x, y - 18 * s, 5 * s, "#ffe08a")
    b += path("M760 900 C800 800 900 740 1010 690 C1060 665 1100 650 1130 640", "none", "#c8c0d0", 70, op(.55))
    b += path("M780 900 C820 800 910 740 1010 690", "none", "#8a86a6", 6, op(.4))
    b += man(1010, 720, .62, 1, coat="#20202c", trousers="#18181e", hair="#2a1c14", style="back", arm=[(6, 60), (4, 100)]) + woman(1062, 722, .62, 1, dress="#1c1824", hair="#15101a", style="back", arm=[(-4, 60), (-6, 100)])
    b += snowfall(55, 60, .6, 0, W, 0, 700)
    return b


def icon_corner(x, y, s=1.0):
    b = rect(-70, -100, 140, 190, "#2a1a14", 6) + rect(-60, -90, 120, 170, "#a8782a", 4) + rect(-50, -80, 100, 150, "#7a5a2a")
    b += ell(0, -34, 20, 24, "#d8b078") + path("M-34 70 C-40 -10 -20 -20 0 -20 C20 -20 40 -10 34 70 Z", "#8a2a30") + path("M-20 -30 C-30 -70 30 -70 20 -30 Z", "#2a3a6a") + ell(0, -8, 34, 8, "#d8b050") + ell(0, -34, 26, 30, "none", f'stroke="{GOLD}" stroke-width="4"')
    b += "".join(circ(a, -86, 3, "#ffd890") for a in (-40, -20, 0, 20, 40))
    b += glow(0, 130, 200, "#ff3a20", .5) + line(0, 100, 0, 128, "#c79a4a", 3) + path("M-14 130 L14 130 L8 154 L-8 154 Z", "#c82a2a") + path("M0 112 C8 120 4 126 0 128 C-4 126 -8 120 0 112 Z", "#ffd040", e='transform="translate(0 18)"')
    return g(b, x, y, s)


def egorov_tavern():
    b = vgrad(0, 0, W, 900, "#4a2a1e", "#5e3a28")
    b += rect(0, 0, W, 130, "#2e1a14") + rect(0, 120, W, 16, "#1c0e0a")   # low ceiling and beam
    b += "".join(rect(x, 136, 14, 520, "#4e2e22", 0, op(.5)) for x in range(18, W, 80))
    b += vgrad(0, 640, W, 260, "#3a2218", "#160c0a")
    b += icon_corner(1380, 300, 1.7) + glow(1300, 360, 520, "#ff5030", .22)
    b += rect(1150, 226, 12, 300, "#2a1a14", 0, op(0))
    # sofa of black leather
    b += g(rect(-210, -170, 420, 150, "#16120e", 26) + rect(-232, -128, 56, 128, "#16120e", 20) + rect(176, -128, 56, 128, "#16120e", 20) + rect(-176, -90, 352, 70, "#20180f", 16) + path("M-160 -150 Q0 -170 160 -150", "none", "#4a4038", 6, op(.6)), 330, 610, 1.15)
    b += rect(60, 250, 250, 170, "#1c0e0a", 4) + rect(70, 260, 230, 150, "#7a5a3a") + path("M70 380 L150 300 L210 350 L260 310 L300 360 L300 410 L70 410 Z", "#5a6a4a")
    # long table
    b += path("M180 560 L1360 560 L1480 660 L90 660 Z", "#e8dfc8") + path("M90 660 L1480 660 L1490 700 L80 700 Z", "#cfc4a8") + rect(150, 700, 20, 190, "#2a1a14") + rect(1400, 700, 20, 190, "#2a1a14")
    b += g("".join(ell(0, -k * 7, 74 - k * 2, 11, "#d8a050" if k % 2 else "#e0b060") for k in range(6)), 560, 620, 1.0) + ell(560, 610, 90, 14, "#f4f0e4", op(.6)) + path("M500 616 q60 -20 120 0", "none", "#f4e8c0", 5, op(.6))
    b += rect(770, 482, 36, 120, "#1c2a1e", 8) + rect(780, 440, 16, 50, "#1c2a1e") + path("M778 436 h20 v10 h-20 Z", "#d8c060")
    b += "".join(path(f"M{900+k*70} 590 L{930+k*70} 590 L{922+k*70} 540 L{908+k*70} 540 Z", "#f4f0e6", e=op(.8)) + ell(915 + k * 70, 592, 16, 5, "#e8e4d8") for k in range(3))
    b += glow(1000, 560, 260, "#ffb060", .25)
    # the woman at the table (garnet velvet), seen three-quarter
    b += woman(690, 800, 1.55, 1, dress="#6a1428", hair="#120d12", style="bun", sit=True, seat="#4a2a1c", arm=[(30, 80), (70, 90)], arm2=[(10, 70), (40, 100)]) + path("M600 440 q10 -30 26 -6", "none", "none")
    b += rect(0, 0, W, 900, "#00000000")
    return b


def chronicle_lamplight():
    b = vgrad(0, 0, W, 900, "#3a2018", "#5a3426")
    b += "".join(rect(x, 0, 14, 650, "#4e2e22", 0, op(.5)) for x in range(18, W, 80))
    b += vgrad(0, 650, W, 250, "#3a2218", "#120a08") + rect(0, 0, W, 90, "#24120e")
    b += icon_corner(260, 270, 1.6) + glow(260, 440, 460, "#ff4020", .3)
    b += glow(800, 520, 600, "#ffc070", .45)
    b += table(800, 640, 760, 220, "#e8dfc8").replace("#e9e2d0", "#e8dfc8") + candle(800, 628, 1.4) + "".join(ell(560 + k * 14, 624 - k * 5, 50, 8, "#d8a050") for k in range(2)) + circ(1040, 612, 12, "#f0e8d0") + circ(1100, 616, 12, "#f0e8d0")
    b += woman(560, 880, 1.7, 1, dress="#6a1428", hair="#120d12", style="bun", sit=True, seat="#3a2218", arm=[(30, 86), (88, 96)], arm2=[(10, 70), (60, 110)], tilt=3)
    b += man(1060, 880, 1.7, -1, coat="#2a2a3a", hair="#4a2c1c", style="short", sit=True, seat="#3a2218", arm=[(30, 80), (60, 100)], tilt=2, shirt="#f0ead8")
    b += glow(800, 460, 220, "#ffe6a0", .45)
    return b


def kapustnik():
    b = vgrad(0, 0, W, 900, "#2a1822", "#4a2a2e", "#1a0e12")
    b += glow(800, 300, 800, "#ffb860", .35)
    # stage at the back with curtain
    b += rect(380, 120, 840, 330, "#2a1218") + path("M380 120 L520 120 C500 260 520 360 470 450 L380 450 Z", "#8a2a3a") + path("M1220 120 L1080 120 C1100 260 1080 360 1130 450 L1220 450 Z", "#8a2a3a") + rect(380, 100, 840, 34, "#c79a4a", 0, op(.8))
    b += rect(380, 450, 840, 50, "#5a3a28") + vgrad(520, 140, 560, 310, "#c8a068", "#6a4a3a")
    b += "".join(glow(420 + k * 120, 482, 60, "#ffd890", .7) + circ(420 + k * 120, 482, 6, "#fff4c8") for k in range(8))
    b += man(690, 470, 1.25, 1, coat="#c8b078", trousers="#4a3a5a", hair="#3a2418", style="short", wide=1.5, arm=[(40, -30), (74, -90)], arm2=[(-40, -20), (-70, -80)], tilt=-8)
    b += man(930, 470, 1.25, -1, coat="#5a8a6a", trousers="#6a3a3a", hair="#6a4a28", style="bald", wide=1.5, beard=("#6a4a28", 20), arm=[(40, -20), (84, -70)], arm2=[(-40, -30), (-60, -90)], tilt=8)
    # audience tables
    for tx, ty, sc, sd in ((280, 600, .7, 1), (700, 580, .62, 2), (1000, 580, .62, 3), (1320, 600, .7, 4), (150, 760, .9, 5), (1450, 770, .9, 6)):
        b += table(tx, ty, 200 * sc * 1.2, 130 * sc, "#ece4d0") + candle(tx, ty - 6, .55 * sc * 1.3) + rect(tx + 40 * sc, ty - 46 * sc, 10 * sc, 44 * sc, "#2a4a2a") + circ(tx - 40 * sc, ty - 14, 8, "#ffe0b0")
        b += man(tx - 130 * sc, ty + 90 * sc, sc * .85, 1, coat="#1e1e28", hair=("#3a2a20", "#8a6a3a", "#222")[sd % 3], style="short", sit=True, arm=[(20, 60), (50, 60)], seat="#3a2020")
        b += woman(tx + 130 * sc, ty + 100 * sc, sc * .85, -1, dress=("#3a4a6a", "#6a3a4a", "#4a6a5a")[sd % 3], hair=("#c8a050", "#2a1c1c", "#7a4a2a")[sd % 3], style="bun", sit=True, seat="#3a2020")
    # woman in black velvet, smoking, foreground
    b += table(520, 790, 420, 150, "#e4dcc8") + candle(500, 780, 1.1) + "".join(rect(560 + k * 24, 700, 12, 66, "#3a5a3a") for k in range(1)) + circ(620, 768, 10, "#f0e8d0") + circ(450, 768, 10, "#f0e8d0")
    b += woman(520, 960, 1.9, 1, dress="#120c14", hair="#15101a", style="bun", sit=True, seat="#3a2020", arm=[(30, 70), (86, 20)], arm2=[(10, 80), (50, 110)], collar="#f4efe2")
    b += path("M612 504 L650 484", "none", "#f4efe2", 5) + circ(652, 482, 4, "#ff6a30") + path("M654 480 C690 440 650 410 690 370 C720 340 700 320 730 290", "none", "#e8e0d8", 8, op(.35))
    # the pale actor with a glass approaching
    b += man(1180, 960, 1.9, -1, coat="#1c1c28", hair="#1c1418", style="short", arm=[(-30, 60), (-80, 40)], shirt="#f4efe2", wide=.9, tall=1.05).replace(SKIN, "#eed0be") + rect(1060, 648, 14, 46, "#e8f0f0", 3, op(.7))
    b += haze(41, 24, 0, W, 60, 620, "#d8c0b0", .09, (140, 360))
    return b


def night_flat():
    b = vgrad(0, 0, W, 900, "#4a3646", "#6a4a52")
    b += "".join(rect(x, 0, 14, 640, "#5c4050", 0, op(.5)) for x in range(24, W, 90)) + rect(0, 610, W, 40, "#00000030")
    b += vgrad(0, 640, W, 260, "#3a2222", "#170c0e")
    # bedroom door ajar with warm glow
    b += rect(740, 130, 250, 520, "#2a1a14", 4) + rect(756, 146, 218, 504, "#ffd890") + glow(865, 400, 380, "#ffc873", .75) + path("M756 146 L880 170 L880 650 L756 650 Z", "#d8b078", e=op(.0))
    b += rect(780, 190, 90, 150, "#ffe9b0", 0, op(.55)) + path("M810 560 L930 560 L930 650 L810 650 Z", "#a85a4a", e=op(.8)) + rect(960, 330, 14, 30, "#ffc873")
    b += path("M756 146 L930 168 L930 650 L756 650 Z", "#b88a58") + rect(760, 150, 14, 500, "#2a1a14") + circ(900, 410, 7, GOLD) + path("M930 168 L990 146 L990 650 L930 650 Z", "#8a5a3c", e=op(.9))
    b += pour_light(820, 650, 120, 240, "#ffd890", .25)
    # window left, night city
    b += rect(160, 130, 340, 420, "#2a1a14", 4) + vgrad(176, 146, 308, 388, "#141c34", "#2a3a5c") + "".join(circ(200 + (k * 67) % 270, 170 + (k * 41) % 280, 2, "#fff4d0", op(.7)) for k in range(14))
    b += "".join(rect(190 + k * 50, 470 - (k * 37) % 60, 34, 70 + (k * 37) % 60, "#10162c") + rect(198 + k * 50, 490 - (k * 37) % 60, 8, 10, "#ffc873") for k in range(6))
    b += line(330, 146, 330, 534, "#2a1a14", 8) + line(176, 270, 484, 270, "#2a1a14", 8) + path("M150 100 L260 100 C240 260 270 400 210 640 L150 640 Z", "#6a2a3a", e=op(.9)) + path("M510 100 L400 100 C420 260 390 400 450 640 L510 640 Z", "#6a2a3a", e=op(.9))
    # lamps, all lit
    b += lamp(1250, 560, 1.2, "#e8984a") + rect(1160, 560, 190, 100, "#4a2a22", 6) + rect(1170, 660, 12, 120, "#3a2018") + rect(1330, 660, 12, 120, "#3a2018")
    b += glow(560, 700, 300, "#ffc070", .25) + line(1040, 0, 1040, 70, "#c79a4a", 3) + path("M980 130 L1100 130 L1070 70 L1010 70 Z", "#e89a4a") + glow(1040, 140, 330, "#ffd890", .6)
    b += glow(160, 110, 100, "#ffd890", .0)
    # Turkish sofa with velvet dress thrown over the arm
    b += rug(560, 840, 560, "#7a2a2a") + g(rect(-230, -160, 460, 140, "#5a4a8a", 18) + rect(-250, -120, 56, 120, "#4a3a7a", 18) + rect(194, -120, 56, 120, "#4a3a7a", 18) + rect(-200, -90, 400, 70, "#6a5a9a", 14) + "".join(rect(-190 + k * 120, -150, 60, 130, "#c8a060", 0, op(.25)) for k in range(3)), 560, 700, 1.0)
    b += path("M300 520 C280 580 300 640 270 710 C320 720 350 700 380 696 C360 640 400 580 380 530 C350 500 320 500 300 520 Z", "#7a1830") + path("M310 540 C300 600 320 650 300 700", "none", "#a8304a", 6, op(.6)) + path("M340 540 C335 600 350 640 345 692", "none", "#4a0c1c", 5, op(.6))
    b += path("M300 520 C330 490 380 500 400 520", "none", "#4a0c1c", 8)
    # swan-down slippers on the floor
    for sx in (610, 700):
        b += g(ell(0, 0, 54, 18, "#f6f2ec") + ell(10, -6, 40, 16, "#ffffff") + "".join(circ(-36 + k * 18, -10 + (k % 2) * 4, 12, "#ffffff", op(.9)) for k in range(5)) + ell(40, -2, 14, 12, "#eeeae4"), sx, 810, 1.0)
    b += circ(560, 790, 0, "#000")
    return b


def convent_procession():
    b = vgrad(0, 0, W, 620, "#0c1228", "#222e56") + stars(7, 70, 400) + snowfall(88, 110, .8, 0, W, 0, 900)
    b += vgrad(0, 560, W, 340, "#3a4468", "#161a30") + ell(800, 640, 900, 70, "#8a96bc", op(.18))
    # convent wall and gate
    b += rect(0, 380, W, 200, "#3a2630") + "".join(rect(x, 354, 40, 34, "#3a2630") for x in range(0, W, 80)) + path("M0 386 L1600 386", "none", "#6a4a52", 6, op(.5))
    b += rect(60, 260, 230, 140, "#4a3040") + path("M40 270 L175 190 L310 270 Z", "#2a1a24") + rect(1310, 260, 230, 140, "#4a3040") + path("M1290 270 L1425 190 L1560 270 Z", "#2a1a24")
    # small lit church with open doors
    b += rect(560, 250, 480, 340, "#c8bca8", 0, op(.85)) + path("M540 260 L800 130 L1060 260 Z", "#4a4a6a") + rect(740, 90, 120, 60, "#d8cdb8") + ell(800, 78, 52, 46, "#e4c868") + line(800, 34, 800, 8, "#c79a4a", 4)
    b += rect(710, 380, 180, 210, "#2a1a14") + rect(722, 392, 156, 198, "#ffd890") + glow(800, 520, 520, "#ffc070", .7) + path("M722 392 L722 590 L700 590 Z", "#6a3a28") + path("M878 392 L878 590 L900 590 Z", "#6a3a28")
    b += "".join(rect(x, 330, 40, 64, "#ffd890") + path(f"M{x} 330 q20 -26 40 0", "#ffd890") for x in (600, 980)) + pour_light(730, 590, 140, 300, "#ffd890", .3)
    # carriages
    for cx, fl in ((200, 1), (1420, -1)):
        b += g(rect(-90, -110, 180, 90, "#14101c", 14) + circ(-60, -8, 34, "#0c0a12") + circ(60, -8, 34, "#0c0a12") + rect(-70, -96, 60, 44, "#2a2a3a", 6) + path("M-60 -110 q60 -50 120 0", "#0c0a12"), cx, 700, 1.3, fl)
        b += glow(cx + 110 * fl, 620, 90, "#ffc070", .6) + circ(cx + 110 * fl, 620, 8, "#fff0c0")
    b += horse(1300, 720, .7, 1, "#2a1a20").replace('<g', '<g opacity=".92"', 1) if False else ""
    # procession of sisters in white
    xs = [380 + k * 85 for k in range(9)]
    for k, x in enumerate(xs):
        y = 690 + (k % 3) * 8 + (x - 380) * 0.02
        sc = .62 + (k % 3) * .04
        b += woman(x, y, sc, 1, dress="#f0ecf4", hair="#f4f0f6", style="scarf", arm=[(8, 60), (22, 70)]) + glow(x + 26 * sc, y - 190 * sc, 60, "#ffd890", .6) + circ(x + 26 * sc, y - 196 * sc, 4, "#ffe9a0") + rect(x + 24 * sc, y - 190 * sc, 4, 36 * sc, "#e8e0d0")
    for bx in (520, 800, 1060):
        b += line(bx, 520, bx, 700, "#3a2a2a", 5) + path(f"M{bx} 524 L{bx+54} 530 L{bx+50} 600 L{bx+27} 620 L{bx+4} 600 Z", "#ecd8c0") + circ(bx + 27, 568, 8, "#c79a4a")
    # one face lifted toward the dark: foreground sister
    b += g(woman(0, 0, 1, 1, dress="#f0ecf4", hair="#f4f0f6", style="scarf", arm=[(8, 60), (26, 74)], tilt=-12), 1190, 900, 1.35) + glow(1224, 640, 120, "#ffd890", .5)
    b += rect(0, 700, 400, 200, "#00000000")
    return b


# ------------------------------------------------------------ XXXVIII  The Chapel
def abandoned_chapel():
    b = vgrad(0, 0, W, 520, "#4a86d0", "#8cc0ec", "#d4e8f4")
    r = R(38)
    for cx, cy, sc in ((260, 150, 1.3), (700, 100, .9), (1180, 180, 1.4), (1450, 90, .8), (980, 300, .7)):
        b += "".join(ell(cx + k * 60 * sc, cy + (k % 2) * 12, 90 * sc, 40 * sc, "#ffffff", op(.95)) for k in (-1, 0, 1)) + ell(cx, cy + 34, 150 * sc, 24 * sc, "#dfe9f2", op(.8))
    # far garden trees and manor
    b += hill(520, "#9ab4a4", 3, 14) + "".join(tree(40 + k * 150, 560, 280 + (k * 53) % 120, "#2a3a2a", ("#3f6a3a", "#4e7a40", "#33582c"), 40 + k) for k in range(0, 4)) + house(300, 520, .5, 1, "#e0d4b8", "#4a6a4a")
    b += hill(580, "#7a9a5a", 4, 22) + vgrad(0, 570, W, 330, "#6a9a48", "#456a30")
    b += rect(0, 560, 1600, 24, "#d8c860", 0, op(.5))
    # flowering rye strip on the right
    b += "".join(path(f"M{1180+k*14} 600 q4 -50 {(k%3)-1} -92", "none", "#c8b050", 4) for k in range(30)) + rect(1180, 560, 420, 40, "#c8b050", 0, op(.35))
    # the chapel
    cx = 730
    b += ell(cx, 780, 340, 30, "#2e4a24", op(.55))
    b += rect(cx - 190, 430, 380, 330, "#a8523a") + "".join(rect(cx - 190, 436 + k * 22, 380, 3, "#8a3e2c", 0, op(.7)) for k in range(14)) + "".join(rect(cx - 190 + (k % 3) * 40 + (k // 3) * 14 % 60, 450 + k * 6 % 280, 34, 12, "#c4694a", 0, op(.6)) for k in range(18))
    b += path(f"M{cx-190} 430 L{cx-150} 370 L{cx+140} 370 L{cx+190} 430 Z", "#7a3a2c") + path(f"M{cx-210} 440 L{cx-30} 330 L{cx-20} 372 L{cx-190} 440 Z", "#6a2e24", e=op(.6))
    b += path(f"M{cx-150} 370 L{cx-100} 340 L{cx-60} 372 Z", "#2a1a14", e=op(.0))
    b += rect(cx - 50, 250, 100, 125, "#a8523a") + path(f"M{cx-66} 260 L{cx} 190 L{cx+66} 260 Z", "#3f4a3a") + line(cx, 190, cx, 138, "#4a3a2a", 6) + line(cx - 24, 158, cx + 24, 158, "#4a3a2a", 6)
    b += path(f"M{cx-190} 430 L{cx-170} 640 L{cx-140} 760 L{cx-190} 760 Z", "#8a3e2c", e=op(.0))
    b += path(f"M{cx+60} 372 L{cx+110} 372 L{cx+90} 440 Z", "#2a1a14", e=op(.55)) + rect(cx - 190, 740, 380, 28, "#6a2e22")
    b += rect(cx - 40, 480, 80, 140, "#1e1612", 0) + path(f"M{cx-40} 480 q40 -60 80 0", "#1e1612")
    # low broken window at ground level
    b += rect(cx - 150, 712, 140, 36, "#5a2a1e", 4) + rect(cx - 142, 718, 124, 24, "#0a0808") + path(f"M{cx-142} 718 L{cx-120} 730 L{cx-112} 718 Z", "#a8523a") + glow(cx - 80, 735, 70, "#9ac0e0", .2)
    # nettles, thistles, flowers
    r = R(5)
    for _ in range(200):
        x, y = r.uniform(0, W), r.uniform(600, 900)
        s = .5 + (y - 600) / 320
        b += path(f"M{x:.0f} {y:.0f} q{r.uniform(-8,8):.0f} {-40*s:.0f} {r.uniform(-12,12):.0f} {-r.uniform(50, 100)*s:.0f}", "none", r.choice(["#3a6a2a", "#4a7a34", "#2e5a28", "#5a8a3a"]), 3)
    for _ in range(90):
        x, y = r.uniform(0, W), r.uniform(600, 880)
        s = .6 + (y - 600) / 280
        c = r.choice(["#f4f0e0", "#e8a8c8", "#e8c840", "#9a78c8", "#d84a4a", "#7a98e0"])
        b += circ(x, y - r.uniform(50, 100) * s, 6 * s, c)
    # burial mounds
    for mx, my, mw in ((260, 800, 220), (1180, 770, 240), (1420, 840, 200)):
        b += ell(mx, my, mw, 40, "#5a8a3a") + "".join(path(f"M{mx+k*18-60} {my+8} q3 -60 {(k%3)-1} -84", "none", "#7aa84a", 3) for k in range(7))
    # children crouching at the window (seen from behind)
    b += g(child(0, 0, 1, 1, "#c8484a", "#e0b868").replace('', ''), 480, 880, 1.95) if False else ""
    b += g(woman(0, 0, 1, 1, dress="#c8484a", hair="#e0b868", style="back", arm=[(14, 70), (40, 90)], arm2=[(10, 80), (30, 100)], tilt=18), 520, 900, .95)
    b += g(man(0, 0, 1, 1, coat="#4a6a9a", trousers="#3a3a4a", hair="#7a4a28", style="back", arm=[(16, 70), (40, 94)], tilt=16), 600, 905, .8)
    b += g(woman(0, 0, 1, 1, dress="#e8d8b0", hair="#4a2c1c", style="back", arm=[(10, 70), (30, 94)], tilt=16), 440, 880, .75)
    b += "".join(path(f"M{300+k*180} {400+k*37%100} q10 -9 20 0 q10 -9 20 0", "none", "#2a2a36", 2.5) for k in range(6))
    return b


# ------------------------------------------------------------ XXXIX  In Judea in Spring
def judean_hill(y, col, seed, amp=40):
    r = R(seed)
    xs = list(range(-100, 1800, 160))
    ys = [y + r.uniform(-amp, amp) for _ in xs]
    d = f"M{xs[0]} 900 L{xs[0]} {ys[0]:.0f} " + " ".join(f"L{xs[i+1]} {ys[i+1]:.0f}" if i % 2 else f"Q{(xs[i]+xs[i+1])/2:.0f} {min(ys[i],ys[i+1])-30:.0f} {xs[i+1]} {ys[i+1]:.0f}" for i in range(len(xs) - 1))
    return path(d + f" L{xs[-1]} 900 Z", col)


def judean_spring():
    b = vgrad(0, 0, W, 480, "#5a9ad8", "#a8d0ec", "#f8e8c8")
    b += ell(1100, 140, 300, 40, "#ffffff", op(.6)) + ell(380, 90, 200, 28, "#ffffff", op(.5))
    b += glow(1300, 120, 360, "#fff0c0", .5)
    b += judean_hill(420, "#8a96b8", 1, 24) + judean_hill(480, "#c8a888", 2, 36) + judean_hill(550, "#d8b88c", 3, 40)
    b += path("M0 450 L1600 430 L1600 470 L0 490 Z", "#8aa0c0", e=op(.4))
    b += judean_hill(640, "#c89c70", 4, 46) + judean_hill(740, "#b88a5e", 5, 40)
    for k in range(40):
        r = R(k)
        x = r.uniform(0, W); y = r.uniform(520, 870)
        b += ell(x, y, r.uniform(8, 30), r.uniform(4, 11), r.choice(["#a07a52", "#d8bc90", "#8a6a48"]))
    b += vgrad(0, 760, W, 140, "#a87a50", "#6a4a2e")
    # pale winding road
    b += path("M1180 480 C1000 520 1160 560 900 600 C640 640 960 700 560 760 C380 790 300 840 200 900 L520 900 C620 850 700 820 960 770 C1180 730 1100 660 1230 620 C1330 590 1280 540 1260 480 Z", "#efdcb8") + path("M1180 480 C1000 520 1160 560 900 600", "none", "#fff2d4", 4, op(.7))
    # flowers of spring (anemones)
    b += "".join(circ(40 + (k * 211) % 1500, 780 + (k * 53) % 110, 5, ("#d83a3a", "#f4f0e0", "#d8c040")[k % 3]) for k in range(36))
    b += "".join(path(f"M{(k*97)%1500+40} {800+(k*31)%90} q4 -16 8 -22", "none", "#5a8a3a", 3) for k in range(30))
    # rider on a mare
    b += horse(780, 680, .62, 1, "#7a4a2c") + g(man(0, 0, 1, 1, coat="#d8cdb0", trousers="#8a7a5a", hair="#e8e0c8", style="short", arm=[(24, 60), (50, 70)], sit=True), 764, 585, .48) + path("M757 580 L800 600", "none", "#fff", 0)
    b += g(path("M-4 -10 L90 90", "none", "#3a2a20", 5) + path("M-14 -14 L8 -8", "none", "#3a2a20", 6), 700, 560, .5)
    b += glow(780, 620, 260, "#fff0d0", .12)
    b += "".join(path(f"M{1100+k*60} {200+k*20} q8 -8 16 0 q8 -8 16 0", "none", "#2a2a36", 2.5) for k in range(3))
    return b


def sheikh_tent():
    b = rect(0, 0, W, 900, "#14100e")
    # the white blaze outside through raised flaps
    b += vgrad(180, 80, 1240, 520, "#b8d8f0", "#fff6d8", "#fffbec") + glow(800, 520, 700, "#ffffff", .9)
    b += path("M180 600 L1420 600 L1420 540 C1100 520 700 560 180 520 Z", "#f8e8c0") + path("M180 520 C500 480 900 540 1420 500 L1420 540 C1100 520 700 560 180 560 Z", "#e8cc98", e=op(.7))
    b += "".join(ell(250 + k * 190, 560 + (k % 2) * 16, 60, 6, "#fff", op(.4)) for k in range(7))
    b += path("M1180 540 l40 -20 l30 20 Z", "#2a2220") + path("M1180 500 l40 -50 l30 50 Z", "#3a2e28", e=op(.0))
    # black tent: roof, poles, raised flaps
    b += path("M0 0 L1600 0 L1600 120 C1200 60 400 60 0 120 Z", "#1c1614") + path("M0 120 C400 60 1200 60 1600 120 L1600 140 C1200 90 400 90 0 140 Z", "#2a2220") + rect(0, 120, 190, 560, "#18120f") + rect(1410, 120, 190, 560, "#18120f")
    b += rect(168, 70, 28, 560, "#4a3426") + rect(1404, 70, 28, 560, "#4a3426") + line(180, 70, 40, 0, "#4a3426", 6) + line(1420, 70, 1560, 0, "#4a3426", 6)
    b += path("M190 90 L300 130 L190 620 Z", "#241c18") + path("M1410 90 L1300 130 L1410 620 Z", "#241c18")
    # carpet and ring of elders
    b += vgrad(0, 640, W, 260, "#3a2a22", "#241812") + path("M120 900 L400 640 L1200 640 L1480 900 Z", "#8a2a2a") + path("M170 880 L420 664 L1180 664 L1430 880 Z", "#2a3a5a", e=op(.6)) + "".join(path(f"M{300+k*190} 900 L{440+k*130} 650", "none", "#e8c870", 4, op(.5)) for k in range(0, 5))
    b += path("M300 830 L520 690 L1080 690 L1300 830 Z", "none", "#e8c870", 4, op(.5))
    cols = ("#efe8d8", "#8a6a48", "#d8d0b8", "#4a3a2e", "#e8dcc4", "#9a7a54")
    for k, (x, y, fl) in enumerate(((330, 800, 1), (480, 720, 1), (1120, 720, -1), (1270, 800, -1), (700, 700, 1), (900, 700, -1))):
        sc = .85 if y > 760 else (.72 if y > 710 else .62)
        b += fig_robe(x, y, sc * 1.1, fl, cols[k % 6], "#f4f0e6" if k % 2 == 0 else "#d8c8a8", ("#d8d2c4" if k % 3 != 1 else "#3a3028"), "#a8744c", True)
    # sheikh in the middle, bigger
    b += fig_robe(800, 840, 1.15, -1, "#6a5238", "#f4f0e6", "#e8e4d8", "#a8744c", True, [(-10, 50), (-40, 66)])
    # coffee pot on embers
    b += glow(800, 770, 160, "#ff9030", .55) + ell(800, 790, 60, 10, "#2a1a12") + "".join(circ(780 + k * 18, 786, 6, "#ff7a2a") for k in range(3))
    b += g(path("M-30 0 C-40 -50 -26 -90 -6 -104 L8 -104 L16 -84 C26 -60 34 -26 30 0 Z", "#c89a3a") + rect(-8, -126, 18, 24, "#a87a2a") + path("M-6 -126 L-52 -138 L-46 -128 L-8 -114 Z", "#c89a3a") + path("M30 -80 Q64 -70 46 -30", "none", "#a87a2a", 8) + path("M-18 -80 C-24 -50 -20 -20 -14 -4", "none", "#f0d070", 6, op(.7)), 800, 792, 1.0)
    b += g("".join(ell(k * 32, 0, 16, 5, "#f0e8d8") + rect(k * 32 - 12, -22, 24, 22, "#e8e0d0", 4) for k in range(3)), 700, 830, 1.0)
    b += rect(0, 0, W, 900, "#00000000") + path("M0 0 L1600 0 L1600 900 L0 900 Z", "none")
    return b


def girl_with_water_tin():
    b = vgrad(0, 0, W, 600, "#5a9ad8", "#bfe0f0", "#fff0cc")
    b += glow(1250, 150, 400, "#fff2c8", .6) + vgrad(0, 560, W, 340, "#f0dcb0", "#c8a66c")
    b += judean_hill(540, "#d0aa80", 7, 30) + judean_hill(590, "#e2c698", 8, 22) + vgrad(0, 640, W, 260, "#f0dcb0", "#d0aa70")
    b += "".join(path(f"M{(k*170)%1600} {700+(k*47)%190} q60 -10 130 0", "none", "#d8b880", 3, op(.7)) for k in range(14))
    # black tent
    b += path("M60 600 L170 400 L1000 380 L1100 600 Z", "#1c1614") + path("M60 600 L170 400 L1000 380 L1100 600", "none", "#3a2e28", 6) + path("M380 600 L420 480 L640 476 L690 600 Z", "#0c0808") + line(150, 408, 150, 640, "#4a3426", 10) + line(1020, 386, 1030, 640, "#4a3426", 10)
    b += "".join(line(60 + k * 90, 600, 40 + k * 100, 660, "#5a4a3a", 3) for k in range(12))
    b += ell(600, 650, 480, 24, "#00000030")
    b += glow(580, 540, 90, "#ff8a30", .3)
    # a goatskin and a few jars
    b += ell(1220, 760, 40, 20, "#7a5a3a") + g(path("M-20 0 C-26 -50 -16 -70 0 -72 C16 -70 26 -50 20 0 Z", "#b86a3a"), 1320, 770, 1.0)
    # girl in an indigo shift with the tin on her head
    gx, gy, sc = 880, 880, 1.7
    gb = path("M-60 0 C-70 -90 -40 -180 -34 -256 L36 -256 C44 -180 74 -90 70 0 Z", "#24306a") + path("M-60 0 C-70 -90 -40 -180 -34 -256 L-10 -256 C-20 -180 -26 -90 -20 0 Z", "#1a2258", e=op(.7))
    gb += path("M-10 -250 L-4 -150 L10 -150 L16 -250 Z", "#3a4a8a") + "".join(circ(-6 + k * 10, -160 - (k % 2) * 24, 3, "#c79a4a") for k in range(3))
    gb += path("M34 -250 C60 -280 56 -330 40 -360 L26 -352 C38 -320 38 -290 22 -262 Z", "#24306a")
    gb += rect(-8, -300, 18, 26, "#b87c58") + ell(2, -326, 22, 28, "#b87c58") + path("M18 -330 L27 -318 L17 -314 Z", "#b87c58") + circ(11, -330, 2.4, INK)
    gb += path("M-24 -312 C-30 -366 -6 -388 18 -380 C34 -372 36 -350 26 -334 C14 -352 0 -350 -6 -330 L-10 -284 Z", "#161228")
    gb += rect(-40, -438, 98, 64, "#cfd4dc", 6) + rect(-40, -438, 98, 10, "#8a909c", 3) + rect(-26, -450, 70, 14, "#a8aeb8", 5) + path("M-40 -420 L58 -420", "none", "#ffffff", 4, op(.6))
    gb += path("M20 -262 C46 -290 54 -350 36 -396", "none", "#b87c58", 14) + path("M-34 -246 C-60 -220 -50 -170 -42 -130", "none", "#b87c58", 12)
    gb += path("M-60 0 L70 0", "none", "#00000040", 8)
    b += ell(gx, gy + 6, 100, 12, "#00000040") + g(gb, gx, gy, sc)
    b += ell(gx + 120, gy + 10, 20, 4, "#00000030") + "".join(circ(gx - 170 + k * 70, 860 + (k % 3) * 14, 5, "#b8946a") for k in range(6))
    return b


def gallop_horse(x, y, s=1.0, flip=1, col="#7a4a2c"):
    b = ""
    for pts in (("-96 -130", "-170 -84", "-236 -50"), ("-70 -130", "-134 -64", "-196 -14"), ("84 -128", "150 -84", "214 -62"), ("108 -126", "150 -62", "206 -10")):
        b += path(f"M{pts[0]} L{pts[1]} L{pts[2]}", "none", col, 20) + circ(float(pts[2].split()[0]), float(pts[2].split()[1]), 11, INK)
    b += path("M-130 -176 C-110 -222 -40 -214 6 -208 C46 -210 70 -214 96 -226 L146 -250 L196 -214 L186 -194 L140 -200 C126 -170 126 -150 94 -126 C40 -100 -60 -100 -116 -126 Z", col)
    b += path("M-126 -176 C-180 -190 -210 -150 -236 -120", "none", INK, 18) + path("M118 -240 C92 -250 60 -226 28 -208", "none", INK, 16) + circ(176, -214, 3, INK)
    return g(b, x, y, s, flip)


def shot_stony_road():
    b = vgrad(0, 0, W, 470, "#7aaee0", "#c8e0f0", "#fff0c8")
    b += glow(1250, 100, 360, "#fff2c8", .6)
    b += judean_hill(380, "#9aa6c4", 11, 22) + judean_hill(450, "#d0aa80", 12, 34) + judean_hill(520, "#c8a074", 13, 36)
    b += vgrad(0, 560, W, 340, "#d8b484", "#a07a50")
    # lone distant figure on the ridge behind
    b += g(rect(-5, -42, 10, 42, "#2a2220") + circ(0, -48, 6, "#2a2220") + line(6, -30, 24, -44, "#2a2220", 3), 280, 470, 1.0) + ell(280, 472, 24, 4, "#00000030")
    # stony road
    b += path("M0 700 C400 640 900 660 1600 600 L1600 900 L0 900 Z", "#e6cca0") + "".join(ell((k * 131) % 1600, 690 + (k * 59) % 190, 22 + (k * 7) % 20, 8 + (k * 3) % 8, ("#a88a64", "#c8a878", "#8a6a48")[k % 3]) for k in range(30))
    # the rock with the white puff of smoke ahead
    b += path("M1180 620 L1230 540 L1300 520 L1340 580 L1360 640 L1180 650 Z", "#7a6048") + path("M1230 540 L1300 520 L1340 580 L1280 566 Z", "#9a8062")
    b += "".join(circ(1280 + dx, 500 + dy, r_, "#f6f2ec", op(.85)) for dx, dy, r_ in ((0, 0, 26), (30, -20, 22), (-20, -26, 18), (14, -48, 14)))
    b += path("M1280 500 C1300 440 1360 420 1380 380", "none", "#f6f2ec", 14, op(.35))
    # dust and the rider flat on the neck of the galloping mare
    b += "".join(ell(300 + k * 70, 780 - k * 5, 90 - k * 5, 28, "#e6d0a8", op(.35 - k * .03)) for k in range(5))
    b += gallop_horse(760, 800, 1.35, 1, "#7a4a2c")
    b += g(path("M-40 -70 C0 -128 90 -160 190 -150 L206 -108 C120 -100 40 -76 6 -30 Z", "#d8cdb0") + path("M-10 -60 C40 -100 120 -128 190 -126", "none", "#b8ac90", 6, op(.6)) + circ(208, -146, 22, "#e0b090") + path("M186 -164 C196 -190 232 -184 232 -160 L204 -154 Z", "#e8dfc8") + path("M170 -130 L252 -116", "none", "#d8cdb0", 14) + path("M-6 -56 L-48 -6 L-6 6", "none", "#8a7a5a", 20), 690, 686, 1.0)
    b += path("M206 -112 L240 -104", "none", INK, 0) if False else ""
    b += g(path("M-30 -14 q40 -18 80 0", "none", "#00000030", 5), 700, 820, 1.0)
    return b


# ------------------------------------------------------------ XL  A Night's Lodging
def moonlit_pass():
    b = vgrad(0, 0, W, 520, "#0a1030", "#1c2c58", "#4a5a88") + stars(40, 60, 300)
    b += glow(1000, 150, 300, "#f0c8d0", .35) + circ(1000, 150, 30, "#f6d8d8") + circ(1008, 146, 26, "#f0c8d0", op(.5))
    # silvered wooded ranges receding
    for y0, col, sd, am in ((330, "#4a5c8a", 1, 36), (400, "#3a4c78", 2, 40), (470, "#2c3c64", 3, 46)):
        b += hill(y0, col, sd, am) + "".join(ell(30 + k * 52, y0 + (k * 37) % 40 - 12, 36, 20, "#7a8cb0", op(.18)) for k in range(32))
    b += hill(430, "#1c2a4a", 6, 30) + rect(0, 540, W, 360, "#161e3a")
    b += vgrad(0, 540, W, 360, "#1a2444", "#0a0e1e")
    # valley with the stream
    b += path("M860 480 C830 560 780 600 700 680 C640 740 600 800 520 900 L760 900 C800 820 860 760 920 700 C1000 630 1010 560 900 480 Z", "#26325a") + path("M880 484 C850 560 800 610 730 690 C680 750 640 810 590 900", "none", "#b8c8e8", 7, op(.55)) + path("M885 486 C860 560 820 610 760 700", "none", "#fff", 2, op(.6))
    # ancient stony road and the stone town
    b += path("M1180 560 C1100 600 1000 640 880 670 C700 710 520 740 300 830 L360 900 C560 820 760 770 960 730 C1100 700 1200 650 1260 590 Z", "#6a7898", e=op(.7))
    r = R(8)
    b += "".join(rect(1160 + k * 54, 470 + (k * 29) % 40, 50, 60 + (k * 13) % 30, "#2a3252") + path(f"M{1160+k*54} {470+(k*29)%40} L{1185+k*54} {452+(k*29)%40} L{1210+k*54} {470+(k*29)%40} Z", "#1c2240") for k in range(6)) + rect(1380, 440, 36, 100, "#2a3252") + path("M1372 444 L1398 410 L1424 444 Z", "#1c2240")
    b += "".join(rect(1180 + k * 54, 500 + (k * 29) % 30, 10, 14, "#ffc873") for k in (0, 2, 4)) + glow(1240, 520, 100, "#ffc873", .3)
    # tall Moroccan in white burnoose on a bay stallion
    b += horse(1060, 668, .5, -1, "#5a3224") + g(man(0, 0, 1, 1, coat="#f0ecdf", trousers="#e8e4d8", hair="#c83a2a", style="short", sit=True, wide=1.4, arm=[(20, 70), (-10, 90)]), 1058, 590, .4)
    b += glow(1050, 560, 120, "#d8e0ff", .15)
    # pine trees in the foreground and fireflies
    for x, bs, h, sd in ((120, 900, 560, 1), (320, 900, 420, 2), (1480, 900, 600, 3), (1330, 900, 400, 4)):
        b += path(f"M{x-12} {bs} L{x-6} {bs-h} L{x+6} {bs-h} L{x+12} {bs} Z", "#0c1020") + "".join(ell(x + (k % 2) * 30 - 15, bs - h + k * 38 - 30, 70 - k * 4, 30, "#0e1a2a") for k in range(8))
    b += fireflies(33, 28, 500, 1300, 520, 850, ("#b890ff", "#ffc040")) + ell(800, 730, 400, 60, "#8a9cc8", op(.07))
    return b


def smoky_kitchen():
    b = vgrad(0, 0, W, 900, "#14100e", "#2a1e16")
    b += rect(0, 0, W, 170, "#0a0807") + haze(51, 30, 0, W, 20, 300, "#6a5a48", .12, (140, 360)) + rect(0, 170, W, 12, "#1e1612")
    b += rect(0, 170, W, 480, "#2e2218") + "".join(rect(x, 170, 10, 480, "#22180f", 0, op(.6)) for x in range(10, W, 70))
    b += vgrad(0, 650, W, 250, "#241810", "#0c0806") + "".join(path(f"M{k*80} {900} Q{k*80+40} {700+(k*37)%100} {k*80+160} 900", "none", "#33261a", 3, op(.7)) for k in range(0, 21))
    # deep windows
    for wx in (330, 1030):
        b += rect(wx - 20, 270, 190, 190, "#0c0806", 6) + rect(wx, 290, 150, 150, "#10183a") + line(wx + 75, 290, wx + 75, 440, "#0c0806", 8) + circ(wx + 110, 340, 4, "#f0d8d8", op(.7))
    # hearth with fire (far corner)
    b += rect(1260, 350, 340, 300, "#241812") + rect(1290, 450, 280, 200, "#0a0605") + path("M1290 450 Q1430 380 1570 450 Z", "#241812") + glow(1430, 600, 400, "#ff7a2a", .7) + path("M1370 640 C1360 590 1400 560 1410 520 C1430 560 1480 580 1490 640 Z", "#ff9a30") + path("M1400 640 C1396 610 1420 596 1430 570 C1440 600 1462 612 1460 640 Z", "#ffe070")
    b += g(path("M-20 0 L-20 -40 L20 -40 L20 0 Z", "#1c1410") + path("M-26 -40 L26 -40 L16 -80 L-16 -80 Z", "#3a2e28") + ell(0, -80, 16, 5, "#6a5848"), 1500, 650, 1.1)
    b += woman(1520, 700, 1.0, -1, dress="#3a3a3a", hair="#cfc8c4", style="scarf", arm=[(-14, 60), (-30, 80)], wide=1.1) if False else ""
    b += woman(1180, 720, 1.05, -1, dress="#2e2a34", hair="#cfc8c4", style="scarf", arm=[(-14, 60), (-34, 84)], wide=.95)
    # hanging lamp on the chain
    b += line(700, 0, 700, 250, "#3a3430", 4) + "".join(ell(700, 30 + k * 28, 6, 10, "none", 'stroke="#3a3430" stroke-width="3"') for k in range(8)) + glow(700, 330, 520, "#ffc070", .6) + path("M668 270 L732 270 L744 330 L656 330 Z", "#d88a3a") + rect(676, 330, 48, 40, "#ffe6a0") + ell(700, 372, 28, 6, "#6a4a2a") + glow(700, 350, 120, "#fff0c0", .8)
    # bare table and slick benches
    b += path("M300 600 L1100 600 L1180 680 L220 680 Z", "#5a4430") + path("M220 680 L1180 680 L1180 706 L220 706 Z", "#3a2a1e") + rect(250, 706, 30, 160, "#2e2218") + rect(1120, 706, 30, 160, "#2e2218")
    b += path("M240 770 L1160 770 L1190 800 L210 800 Z", "#4a3826", e=op(.0)) + rect(180, 800, 1040, 30, "#33261a", 6) + path("M180 806 L1220 806", "none", "#8a6a48", 3, op(.4))
    b += g(ell(0, 0, 70, 14, "#cfd0d6") + ell(0, -4, 52, 9, "#e6e6e8") + ell(-10, -8, 24, 10, "#d8c8a8") + circ(16, -10, 10, "#f4e8b0"), 640, 648, 1.0) + g(ell(0, 0, 40, 9, "#8a6a3a") + rect(-30, -44, 60, 44, "#7a3a2a", 4) + ell(0, -44, 30, 8, "#5a2a1e"), 900, 640, 1.0)
    # the tall Moroccan in white burnoose, eating
    mor = man(0, 0, 1, 1, coat="#ece6d6", trousers="#ece6d6", hair="#c8302a", style="short", moust="#1a1210", sit=True, wide=1.5, tall=1.12, seat="#4a3626", arm=[(46, 70), (86, 80)], arm2=[(30, 80), (64, 90)])
    b += g(tan(mor, "#8a6040", "#6e4a34"), 620, 830, 1.62) 
    # the girl serving him
    b += woman(900, 900, 1.5, -1, dress="#8a78b0", hair="#6a4a2a", style="bun", arm=[(-30, 50), (-60, 76)], arm2=[(-6, 60), (-26, 80)]) + g(rect(-6, -70, 14, 60, "#6a4a30", 3) + ell(0, -78, 20, 8, "#8a6a40"), 810, 690, 1.0)
    b += haze(52, 18, 0, W, 100, 600, "#8a7860", .08, (120, 300))
    return b


def fireflies_passage():
    b = rect(0, 0, W, 900, "#07080f")
    # passage walls converging to the far end (a patch of blue night with stairs)
    b += path("M0 0 L520 250 L520 700 L0 900 Z", "#1c1814") + path("M1600 0 L1080 250 L1080 700 L1600 900 Z", "#14120f") + rect(520, 250, 560, 450, "#0c1428")
    b += path("M0 900 L520 700 L1080 700 L1600 900 Z", "#241e1a") + path("M0 0 L1600 0 L1080 250 L520 250 Z", "#0a0807")
    b += rect(520, 250, 560, 450, "#16244a") + vgrad(560, 270, 480, 380, "#1a2a58", "#2a3c6a") + circ(900, 330, 14, "#f6d8d8", op(.8)) + glow(900, 330, 120, "#f0c8d0", .3)
    b += "".join(path(f"M{560+k*90} 700 L{570+k*88} {640-k*12} L{650+k*80} {640-k*12} L{650+k*90} 700 Z", "#0e1630") for k in range(0, 0))
    # the steep staircase at the end
    for k in range(6):
        b += rect(660 + k * 14, 690 - k * 40, 280 - k * 28, 40, ("#26304e", "#202a44")[k % 2]) + rect(660 + k * 14, 690 - k * 40, 280 - k * 28, 6, "#4a5a82", 0, op(.6))
    b += "".join(rect(530, 270 + k * 80, 24, 6, "#3a3028", 0, op(.5)) for k in range(5))
    # lit kitchen doorway on the left: light spilling onto the floor
    b += path("M0 150 L200 300 L200 640 L0 780 Z", "#ffc873") + glow(60, 500, 420, "#ffc070", .85) + path("M0 780 L200 640 L560 700 L520 760 L360 900 L0 900 Z", "#ffc873", e=op(.45)) + path("M0 150 L0 780 L-30 780 L-30 150 Z", "#000")
    b += path("M0 150 L60 195 L60 740 L0 780 Z", "#2a1a14", e=op(.9)) + path("M200 300 L226 320 L226 620 L200 640 Z", "#1a120e")
    b += path("M0 800 L300 700 L420 900 L0 900 Z", "#ffd890", e=op(.28))
    # girl running with a wine jug
    gx, gy, sc = 470, 760, 1.2
    b += ell(gx + 20, gy + 8, 60, 10, "#ffc87340") + g(woman(0, 0, 1, 1, dress="#8a78b8", hair="#6a4a2a", style="bun", arm=[(40, 20), (70, -30)], arm2=[(-30, 50), (-50, 70)], tilt=6), gx, gy, sc)
    b += g(path("M-14 0 C-24 -30 -16 -60 -4 -70 L8 -70 C20 -60 26 -30 16 0 Z", "#8a3a2a") + rect(-6, -86, 16, 18, "#6a2a20") + path("M16 -50 q20 -2 14 -30", "none", "#6a2a20", 6), gx + 96, gy - 340 * 1.2 + 210, 1.2)
    b += glow(gx, gy - 140, 240, "#ffc070", .3)
    # fireflies
    b += fireflies(44, 40, 560, 1500, 160, 780, ("#b890ff", "#ffc040", "#ff9a30", "#c8a0ff"), 1.3)
    b += path("M0 0 L1600 0 L1600 900 L0 900 Z", "none")
    return b


def howl_dog(x, y, s=1.0, col="#0e0c14"):
    b = ell(-20, -60, 74, 40, col) + ell(-76, -34, 40, 34, col) + path("M30 -80 C44 -130 52 -170 50 -200 L84 -204 C80 -170 82 -120 70 -70 Z", col)
    b += path("M30 -208 C34 -236 54 -252 72 -250 L84 -208 Z", col) + path("M62 -246 C82 -262 100 -290 116 -312 C124 -318 132 -312 128 -302 C118 -276 104 -252 88 -228 Z", col)
    b += path("M66 -250 L60 -280 L82 -256 Z", col) + "".join(rect(a, -52, 18, 52, col, 6) for a in (-6, 18, -70, -48)) + path("M-100 -50 C-130 -60 -150 -90 -146 -110", "none", col, 14)
    b += circ(80, -240, 3, "#e8e0c0")
    return g(b, x, y, s)


def stone_wall(x0, y0, w, h, rows=None, seed=0):
    b = rect(x0, y0, w, h, "#8a94b0")
    for row in range(int(h // 54) + 1):
        off = 0 if row % 2 else 100
        for cx in range(-1, int(w // 200) + 2):
            xa, xb = max(x0 + cx * 200 + off, x0), min(x0 + cx * 200 + off + 190, x0 + w)
            ya, yb = y0 + row * 54, min(y0 + row * 54 + 48, y0 + h)
            if xb > xa and yb > ya:
                b += rect(xa, ya, xb - xa, yb - ya, ("#9aa4c0", "#7e88a6", "#a6b0ca")[(row + cx) % 3], 3, op(.65))
    return b


def upstairs_window_moon():
    b = vgrad(0, 0, W, 900, "#0c1232", "#1c2a58", "#34447a") + stars(60, 40, 340)
    b += stone_wall(300, 90, 1000, 640) + rect(300, 90, 1000, 640, "#10183a", 0, op(.35)) + glow(800, 330, 560, "#e8e8ff", .35)
    b += rect(660, 190, 280, 360, "#1a1020", 6) + rect(676, 206, 248, 328, "#2c3858") + rect(680, 400, 240, 150, "#4a5680", 0, op(.5)) + rect(626, 190, 40, 360, "#4a3a2c") + rect(934, 190, 40, 360, "#4a3a2c") + rect(630, 200, 32, 340, "#5a4a3a")
    b += g(woman(0, 0, 1, 1, dress="#9a88c0", hair="#6a4a2a", style="back", arm=[(30, 90), (60, 134)], arm2=[(20, 100), (50, 144)], tilt=18), 800, 760, 1.2)
    b += stone_wall(620, 548, 360, 182) + rect(620, 548, 360, 182, "#10183a", 0, op(.35))
    b += rect(630, 540, 340, 24, "#aab4d0") + rect(630, 562, 340, 8, "#4a5470")
    b += vgrad(0, 730, W, 170, "#5a688c", "#222c4a") + path("M0 780 C400 760 1000 790 1600 770 L1600 900 L0 900 Z", "#3a4670", e=op(.6)) + ell(800, 860, 520, 40, "#aab8e0", op(.2))
    b += howl_dog(700, 880, 1.7) + ell(700, 880, 170, 14, "#0a0c18", op(.5))
    b += path("M0 900 L0 640 C60 700 80 800 60 900 Z", "#06080e") + path("M1600 900 L1600 600 C1520 680 1500 800 1520 900 Z", "#06080e")
    b += fireflies(5, 6, 200, 1400, 760, 880, ("#b890ff", "#ffc040"), .8)
    return b


def three_beds():
    b = rect(0, 0, W, 900, "#262c4a")
    b += rect(0, 0, W, 660, "#4a5278") + "".join(rect(x, 0, 12, 660, "#3e466a", 0, op(.5)) for x in range(20, 1300, 100))
    b += vgrad(0, 660, W, 240, "#3a3a56", "#14142a") + "".join(line(800 + (x - 800) * .5, 660, x, 900, "#000", 3, op(.3)) for x in range(-500, 2100, 150))
    b += path("M1330 120 L1600 -40 L1600 900 L1330 650 Z", "#343c60") + path("M1330 650 L1600 900", "none", "#10142a", 6) + path("M1330 120 L1330 650", "none", "#242a48", 6)
    for wx in (150, 560):
        b += rect(wx - 14, 120, 250, 420, "#201818", 5) + vgrad(wx, 134, 222, 392, "#1c2c5e", "#4a62a2") + glow(wx + 110, 300, 300, "#cfd8ff", .5) + line(wx + 111, 134, wx + 111, 526, "#201818", 8)
        b += rect(wx - 56, 126, 44, 400, "#5a4636") + rect(wx + 236, 126, 44, 400, "#5a4636")
        b += path(f"M{wx+14} 540 L{wx+210} 540 L{wx+380} 900 L{wx-150} 900 Z", "#d8e4ff", e=op(.14))
    b += circ(310, 214, 20, "#f4e0e0", op(.9))
    pts = lambda *P: "M" + " L".join(f"{p[0]:.0f} {p[1]:.0f}" for p in P) + " Z"
    for t in (0.0, 0.42, 0.86):
        px, py = 1330 + 270 * t, 650 + 250 * t
        sc = .62 + .6 * t
        L, wv, hgt = 440 * sc, (104 * sc, 100 * sc), 58 * sc
        A = (px, py - hgt)
        B = (A[0] - L, A[1] + 48 * sc)
        C = (B[0] + wv[0], B[1] + wv[1])
        D = (A[0] + wv[0], A[1] + wv[1])
        b += path(pts((A[0], A[1] + hgt), (D[0], D[1] + hgt), D, A), "#2a1c18")
        b += path(pts((D[0], D[1] + hgt), (C[0], C[1] + hgt), C, D), "#3a2a22")
        b += path(pts(A, B, C, D), "#dfe4f2") + path(pts(A, B, C, D), "none", "#aab4cc", 3)
        b += path(pts(A, (A[0] - 110 * sc, A[1] + 9 * sc), (D[0] - 110 * sc, D[1] + 9 * sc), D), "#f6f8fe")
        b += rect(px - 14, py - hgt - 70 * sc, 14, 130 * sc, "#2a1c18")
    b += glow(1250, 700, 100, "#40ffc0", .9) + circ(1250, 700, 5, "#d8fff0") + glow(1250, 700, 240, "#40ffc0", .18)
    b += path("M0 0 L260 0 L0 200 Z", "#10142a", e=op(.45))
    return b


def girl_and_dog_threshold():
    b = vgrad(0, 0, W, 900, "#0a1030", "#1c2a58", "#2c3c6a")
    b += glow(1200, 260, 500, "#f0d0d8", .25) + circ(1260, 180, 30, "#f6e0e0", op(.9))
    # moonlit square beyond: far houses and a fountain
    b += "".join(rect(1000 + k * 120, 440 - (k * 37) % 60, 110, 180, "#34406a") + path(f"M{1000+k*120} {440-(k*37)%60} L{1055+k*120} {400-(k*37)%60} L{1110+k*120} {440-(k*37)%60} Z", "#222c50") for k in range(5)) + vgrad(900, 620, 700, 280, "#4a5a88", "#222c4c") + ell(1250, 740, 360, 30, "#aab8e8", op(.25))
    b += hill(620, "#1c2646", 9, 14)
    # the inn wall with a lit window above, a door and a stone threshold
    b += rect(0, 0, 820, 900, "#3a4262") + "".join(rect((k % 3) * 240 + (k // 3 % 2) * 110 - 80, (k // 3) * 62, 230, 56, ("#4a5476", "#3e4868", "#545e80")[k % 3], 3, op(.6)) for k in range(45)) + rect(0, 0, 820, 900, "#0a1030", 0, op(.2))
    b += rect(70, 120, 260, 300, "#1e1218", 6) + vgrad(86, 136, 228, 268, "#ffd890", "#e89a48") + glow(200, 270, 460, "#ffc070", .75) + line(200, 136, 200, 404, "#1e1218", 8) + line(86, 260, 314, 260, "#1e1218", 8) + rect(60, 410, 280, 18, "#6a7298") + path("M110 410 L130 330 L150 330 L130 410 Z", "#6a2a3a", e=op(.0))
    b += rect(420, 330, 260, 480, "#2a1c1c", 6) + path("M420 330 q130 -90 260 0", "#2a1c1c") + rect(436, 346, 228, 460, "#4a3024") + line(550, 346, 550, 806, "#2a1a14", 6) + circ(520, 600, 8, GOLD) + glow(550, 560, 300, "#ffc070", .2)
    # stone steps / threshold
    b += path("M360 810 L760 810 L780 900 L340 900 Z", "#6a729a") + rect(350, 790, 420, 28, "#8a92b8") + rect(350, 790, 420, 6, "#c8d0ea", 0, op(.6)) + path("M0 900 L0 840 L350 840 L330 900 Z", "#4a5278")
    b += glow(500, 800, 360, "#ffc070", .2)
    # huge black dog and the girl embracing its neck
    b += dog(760, 828, 2.3, -1, "#0c0a12") + path("M590 690 C640 650 720 670 790 700", "none", "#8a9cc8", 4, op(.3))
    b += g(woman(0, 0, 1, 1, dress="#9a88c0", hair="#6a4a2a", style="bun", sit=True, arm=[(40, 66), (100, 70)], arm2=[(30, 80), (84, 84)], tilt=-8), 440, 815, 1.15) + ell(436, 820, 20, 6, "#ffc87340")
    b += rect(430, 700, 80, 6, "#00000000")
    b += fireflies(7, 5, 900, 1500, 600, 800, ("#b890ff", "#ffc040"), .8)
    return b


def moonlit_room_revolver():
    b = rect(0, 0, W, 900, "#222a4a")
    b += rect(0, 0, W, 640, "#4a5274") + "".join(rect(x, 0, 12, 640, "#3e466a", 0, op(.5)) for x in range(20, W, 100)) + vgrad(0, 640, W, 260, "#383852", "#12122a")
    # moonlight patch from the open shutters, left
    b += rect(60, 110, 260, 430, "#20181a", 5) + vgrad(76, 126, 228, 398, "#1e2e60", "#5a72b0") + glow(190, 300, 400, "#d8e4ff", .5) + line(190, 126, 190, 524, "#20181a", 8)
    b += path("M76 524 L304 524 L860 760 L260 900 L-260 900 Z", "#e0eaff", e=op(.2)) + path("M76 524 L304 524 L700 700 L420 760 Z", "#ffffff", e=op(.07))
    # open door on a dark staircase
    b += rect(1280, 110, 210, 560, "#1c1210", 6) + rect(1296, 126, 178, 544, "#04050a") + path("M1296 126 L1380 150 L1380 670 L1296 670 Z", "#4a3a30") + "".join(rect(1390 + k * 6, 560 - k * 40, 84 - k * 6, 40, "#0e1220") + rect(1390 + k * 6, 560 - k * 40, 84 - k * 6, 4, "#2a3452", 0, op(.7)) for k in range(0, 3))
    # bed with a pile of white clothes
    b += bed(1000, 760, 1.3, "#5a6a98", "#e8ecf6") if False else ""
    b += path("M640 560 L1130 560 L1130 760 L640 760 Z", "#2a2030") + rect(620, 530, 40, 280, "#2a1c18") + rect(1120, 560, 30, 250, "#2a1c18") + path("M650 610 L1120 610 L1120 700 L650 700 Z", "#c8d0e4") + ell(720, 600, 70, 24, "#e8ecf6")
    b += path("M780 600 C800 540 860 520 900 548 C960 520 1020 540 1040 590 C1070 610 1060 650 1020 660 L800 660 C760 650 756 620 780 600 Z", "#f4f6fc") + path("M850 570 C880 600 900 600 930 570", "none", "#c8d0e4", 6) + path("M960 580 C980 610 1000 612 1020 590", "none", "#c8d0e4", 5) + path("M800 640 C860 630 940 650 1030 640", "none", "#aab4cc", 4, op(.7))
    b += path("M740 530 L760 560", "none", "#f6f8fc", 6)
    # round table with the revolver and the jug
    b += ell(480, 640, 190, 36, "#6a4a38") + rect(470, 640, 20, 160, "#3a2a20") + ell(480, 810, 100, 14, "#3a2a20") + ell(480, 644, 170, 28, "#8a6a52")
    b += g(path("M-90 0 L40 -8 L52 -22 L74 -22 L74 -4 L50 8 L10 8 L-2 40 L-30 40 L-22 6 L-90 6 Z", "#6a707c") + rect(-96, -6, 130, 10, "#aab2c4", 2) + path("M-90 -8 L30 -14", "none", "#e8f0ff", 3, op(.9)) + rect(-12, -22, 30, 22, "#8a929e", 4), 440, 634, 1.8)
    b += glow(470, 620, 120, "#d8e4ff", .5)
    b += g(path("M-24 0 C-34 -40 -28 -80 -12 -96 L12 -96 C28 -80 34 -40 24 0 Z", "#c8d6e8") + path("M24 -70 Q60 -60 40 -20", "none", "#c8d6e8", 8) + ell(0, -96, 14, 5, "#e0eaf8") + path("M-14 -80 C-20 -50 -18 -20 -14 -6", "none", "#ffffff", 5, op(.6)), 640, 632, 1.0)
    b += rect(0, 0, W, 900, "#00000000")
    return b


PICS = {
    "36a_summer_drawing_room": drawing_room_swing,
    "37a_moscow_winter_dusk": moscow_dusk,
    "37c_the_handsome_couple": handsome_couple,
    "37d_kettle_and_the_window": kettle_window,
    "37f_gypsies_in_the_private_room": gypsy_room,
    "37h_novodevichy_dusk": novodevichy_dusk,
    "37j_egorovs_tavern": egorov_tavern,
    "37r_chronicle_by_lamplight": chronicle_lamplight,
    "37l_art_theatre_kapustnik": kapustnik,
    "37n_night_flat_door_ajar": night_flat,
    "37q_convent_procession": convent_procession,
    "38a_abandoned_chapel": abandoned_chapel,
    "39a_judean_spring": judean_spring,
    "39c_sheikhs_tent": sheikh_tent,
    "39d_girl_with_the_water_tin": girl_with_water_tin,
    "39f_shot_on_the_stony_road": shot_stony_road,
    "40a_moonlit_pass": moonlit_pass,
    "40c_smoky_kitchen": smoky_kitchen,
    "40d_fireflies_in_the_passage": fireflies_passage,
    "40f_upstairs_window_moon": upstairs_window_moon,
    "40g_three_beds_and_firefly": three_beds,
    "40h_girl_and_dog_on_the_threshold": girl_and_dog_threshold,
    "40i_moonlit_room_and_revolver": moonlit_room_revolver,
}
